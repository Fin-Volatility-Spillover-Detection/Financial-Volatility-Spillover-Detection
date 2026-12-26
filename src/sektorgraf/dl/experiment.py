"""Ayar ızgarası, son eğitim (10 tohum) ve paralel yürütme.

Aşamalar (results/lstm/runs/<model>/<asama>/…):
  grid       her ayar × seeds_grid; seçim: 3 tohum topluluğunun doğrulama R²_oos'u
  final      seçilen ayar × seeds_final (10 tohum)
  synthetic  seçilen ayar, sentetik veride (bilinen ağ) × synthetic.seeds

Özet çıktılar: results/lstm/final/<model>/
"""

import itertools
import multiprocessing as mp
import time
from pathlib import Path

import numpy as np
import pandas as pd
import torch
import yaml

from sektorgraf.config import ROOT, load_config
from sektorgraf.dl import metrics
from sektorgraf.dl.models import build
from sektorgraf.dl.tracking import RESULTS, Run, read_json, write_json
from sektorgraf.dl.train import DEFAULT_TRAIN, fit, predict
from sektorgraf.dl.windows import load_residuals, make_windows

TRAIN_KEYS = set(DEFAULT_TRAIN)


def load_lstm_config(path="configs/lstm.yaml") -> dict:
    with open(ROOT / path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def expand_grid(grid: dict) -> list[dict]:
    keys = list(grid)
    return [dict(zip(keys, vals)) for vals in itertools.product(*(grid[k] for k in keys))]


def hp_tag(hp: dict) -> str:
    return "_".join(f"{k}{v}" for k, v in sorted(hp.items()))


def split_hp(hp: dict):
    """(L, model ayarları, eğitim ayarları)"""
    model_hp = {k: v for k, v in hp.items() if k not in TRAIN_KEYS and k != "L"}
    train_hp = {k: v for k, v in hp.items() if k in TRAIN_KEYS}
    return int(hp["L"]), model_hp, train_hp


def final_dir(model: str, source: str = "real", freq: str = "haftalik") -> Path:
    sub = model if (source == "real" and freq == "haftalik") else f"{model}_{source}_{freq}"
    d = RESULTS / "final" / sub
    d.mkdir(parents=True, exist_ok=True)
    return d


def _rel(p) -> str:
    p = Path(p)
    return str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p)


# ---------- veri (süreç içi önbellek) ----------
_CACHE = {}


def get_data(source: str, freq: str, L: int):
    key = (source, freq, L)
    if key not in _CACHE:
        cfg = load_config()
        if source == "real":
            df = load_residuals(cfg, freq)
        else:
            from sektorgraf.dl.synthetic import load_or_make
            df, _ = load_or_make(cfg, load_lstm_config()["synthetic"])
        _CACHE[key] = make_windows(df, cfg, L)
    return _CACHE[key]


# ---------- tek iş ----------
def _job(job: dict) -> dict:
    torch.set_num_threads(job.get("threads", 2))
    L, model_hp, train_hp = split_hp(job["hp"])
    data = get_data(job["source"], job["freq"], L)
    tcfg = {**job["train"], **train_hp}
    stage = job["stage"]
    run_id = f"{hp_tag(job['hp'])}_s{job['seed']}"
    run = Run(job["model"], stage, run_id, {
        "ayarlar": job["hp"], "model_ayarlari": model_hp, "egitim_ayarlari": tcfg, "tohum": job["seed"],
        "frekans": job["freq"], "veri": job["source"], "L": L,
        "veri_dosyasi": f"artik_ff3_{job['freq']}_1985.csv" if job["source"] == "real" else "sentetik",
    })
    model, summary = fit(job["model"], model_hp, data, job["seed"], tcfg, run=run)
    return {**job, "run_dir": str(run.dir), "summary": summary,
            "val_pred": predict(model, data.parts["val"].X)}


def run_jobs(jobs: list[dict], workers: int, threads: int) -> list[dict]:
    for j in jobs:
        j["threads"] = threads
    out, t0 = [], time.time()
    if workers <= 1:
        for k, j in enumerate(jobs, 1):
            out.append(_job(j))
            print(f"  [{k}/{len(jobs)}] {j['model']} {hp_tag(j['hp'])} s{j['seed']}  "
                  f"R²oos {out[-1]['summary']['dogrulama']['r2_oos']:+.5f}  ({time.time() - t0:.0f} sn)", flush=True)
        return out
    with mp.get_context("spawn").Pool(workers) as pool:
        for k, r in enumerate(pool.imap_unordered(_job, jobs), 1):
            out.append(r)
            print(f"  [{k}/{len(jobs)}] {r['model']} {hp_tag(r['hp'])} s{r['seed']}  "
                  f"R²oos {r['summary']['dogrulama']['r2_oos']:+.5f}  ep {r['summary']['en_iyi_epoch']}  "
                  f"({time.time() - t0:.0f} sn)", flush=True)
    return out


def _ensemble_val(results, data) -> dict:
    yhat = np.mean([r["val_pred"] for r in results], axis=0)
    y = data.unscale(data.parts["val"].y)
    return {**metrics.summarize(y, data.unscale(yhat)), "yhat": yhat}


# ---------- aşamalar ----------
def grid_stage(model: str, lcfg: dict, source="real", freq="haftalik", workers=5, threads=2) -> dict:
    grid = expand_grid(lcfg["grid"][model])
    jobs = [{"model": model, "hp": hp, "seed": s, "stage": "grid" if source == "real" else f"grid_{source}",
             "source": source, "freq": freq, "train": lcfg["train"]}
            for hp in grid for s in lcfg["seeds_grid"]]
    print(f"[{model}] ızgara: {len(grid)} ayar × {len(lcfg['seeds_grid'])} tohum = {len(jobs)} eğitim")
    res = run_jobs(jobs, workers, threads)
    rows = []
    for hp in grid:
        rs = [r for r in res if r["hp"] == hp]
        L = int(hp["L"])
        ens = _ensemble_val(rs, get_data(source, freq, L))
        r2s = [r["summary"]["dogrulama"]["r2_oos"] for r in rs]
        rows.append({"ayar": hp_tag(hp), **{f"hp_{k}": v for k, v in hp.items()},
                     "topluluk_r2_oos": ens["r2_oos"], "topluluk_yon_isabeti": ens["yon_isabeti"],
                     "topluluk_rmse": ens["rmse"], "ort_r2_oos": float(np.mean(r2s)), "std_r2_oos": float(np.std(r2s)),
                     "ort_en_iyi_epoch": float(np.mean([r["summary"]["en_iyi_epoch"] for r in rs])),
                     "ort_etkin_kenar": (float(np.mean([r["summary"]["etkin_kenar"] for r in rs]))
                                         if rs[0]["summary"]["etkin_kenar"] is not None else None)})
    table = pd.DataFrame(rows).sort_values("topluluk_r2_oos", ascending=False)
    out = final_dir(model, source, freq)
    table.to_csv(out / "grid_results.csv", index=False, float_format="%.6g")
    best_hp = grid[[hp_tag(h) for h in grid].index(table.iloc[0]["ayar"])]
    write_json(out / "best_hp.json", {"ayarlar": best_hp, "secim": "3 tohum topluluğunun doğrulama R²_oos'u",
                                      "dogrulama_r2_oos": table.iloc[0]["topluluk_r2_oos"]})
    print(f"[{model}] en iyi ayar: {hp_tag(best_hp)}  topluluk R²oos {table.iloc[0]['topluluk_r2_oos']:+.5f}")
    return best_hp


def final_stage(model: str, lcfg: dict, best_hp: dict | None = None, source="real", freq="haftalik",
                workers=5, threads=2, seeds=None, stage="final") -> list[dict]:
    out = final_dir(model, source, freq)
    if best_hp is None:
        best_hp = read_json(out / "best_hp.json")["ayarlar"]
    seeds = seeds if seeds is not None else lcfg["seeds_final"]
    jobs = [{"model": model, "hp": best_hp, "seed": s, "stage": stage, "source": source, "freq": freq,
             "train": lcfg["train"]} for s in seeds]
    print(f"[{model}] {stage}: {hp_tag(best_hp)} × {len(seeds)} tohum ({source})")
    res = run_jobs(jobs, workers, threads)
    res.sort(key=lambda r: r["seed"])
    data = get_data(source, freq, int(best_hp["L"]))
    ens = _ensemble_val(res, data)
    sectors = data.sectors
    val = data.parts["val"]
    pd.DataFrame(data.unscale(ens["yhat"]), index=val.dates, columns=sectors).rename_axis("Date").to_csv(
        out / f"{stage}_val_predictions.csv", float_format="%.6f")
    y = data.unscale(val.y)
    metrics.per_sector(y, data.unscale(ens["yhat"]), sectors).to_csv(out / f"{stage}_val_per_sector.csv",
                                                                      float_format="%.6g")
    write_json(out / f"{stage}_summary.json", {
        "model": model, "ayarlar": best_hp, "tohumlar": seeds, "veri": source, "frekans": freq,
        "topluluk_dogrulama": {k: v for k, v in ens.items() if k != "yhat"},
        "tohum_dogrulama_r2_oos": [r["summary"]["dogrulama"]["r2_oos"] for r in res],
        "run_dirs": [_rel(r["run_dir"]) for r in res],
    })
    print(f"[{model}] {stage} topluluk R²oos {ens['r2_oos']:+.5f}  yön {ens['yon_isabeti']:.4f}")
    return res


def load_final_models(model: str, source="real", freq="haftalik", stage="final"):
    """Kaydedilmiş tohum modellerini yükler. Dönüş: (modeller, WindowData, ayarlar)."""
    summ = read_json(final_dir(model, source, freq) / f"{stage}_summary.json")
    hp = summ["ayarlar"]
    L, model_hp, _ = split_hp(hp)
    data = get_data(source, freq, L)
    models = []
    for rd in summ["run_dirs"]:
        m = build(model, len(data.sectors), **model_hp)
        m.load_state_dict(torch.load(ROOT / rd / "model.pt", weights_only=True))
        m.eval()
        models.append(m)
    return models, data, hp
