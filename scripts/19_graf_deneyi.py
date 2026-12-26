"""Adım 19: GRAF MODELLERİ DENEYİ — grafı veriden öğrenen 11 model, ham log RV, haftalık ve 2 haftalık.

Kural: hazır graf YOK (docs/literatur_graf.md §3). Modeller: src/sektorgraf/graf/models.py.
Veri, ayrım, kriz dönemleri, ölçütler 16_veri_deneyi.py ile AYNI (eğitim 1985–2015, doğrulama 2016–2019, test 2020–2026).
Piyasa düğümü YOK (kullanıcı kararı; başarılı modellere sonra eklenecek).

Protokol (graf modelleri için, süre nedeniyle LSTM'den kısa; raporda belirtilir):
  ızgara: 2 ayar × 2 tohum (tek ayarlı modellerde ızgara yok), son eğitim: 3 tohum, en fazla 100 epoch, sabır 20,
  kayıp MSE. Pencere L: haftalık 13/26, 2 haftalık 6/13 (NRI, dNRI, GTS yalnızca kısa pencere).
  Eğitim MSE'si (epoch kayıtları) eğitim döneminden eşit aralıklı 512 pencerelik sabit alt örneklemle hesaplanır.
  Sentetik test: haftalıkta seçilen ayarla, bilinen 98 kenarlı sentetik ağda 3 tohum (LSTM'lerle aynı veri).

Çıktılar: results/graf_deneyi/ham_logrv_<frekans>/ (16_veri_deneyi ile aynı düzen) + final/<model>/etki_val/native*.csv,
  final/<model>/sentetik_ozet.json. Genel tablo: results/graf_deneyi/karsilastirma.csv (--rapor).

Çalıştırma:
  python scripts/19_graf_deneyi.py --frekans 2haftalik --model gnnhar
  python scripts/19_graf_deneyi.py --rapor
"""

import argparse
import copy
import importlib.util
import json
import os
import sys
from pathlib import Path

ROOT_ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_ / "src"))
GBASE = ROOT_ / "results" / "graf_deneyi"
VERI, HEDEF = "ham", "logrv"

if "SEKTORGRAF_RESULTS" not in os.environ:
    _a = argparse.ArgumentParser(add_help=False)
    _a.add_argument("--frekans")
    _ns, _ = _a.parse_known_args()
    os.environ["SEKTORGRAF_RESULTS"] = str(GBASE / f"{VERI}_{HEDEF}_{_ns.frekans}") if _ns.frekans else str(GBASE)

_spec = importlib.util.spec_from_file_location("vd16", ROOT_ / "scripts" / "16_veri_deneyi.py")
vd = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(vd)

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import torch  # noqa: E402

from sektorgraf.dl import experiment, interpret  # noqa: E402
from sektorgraf.dl import train as dltrain  # noqa: E402
from sektorgraf.dl.models import TITLES  # noqa: E402
from sektorgraf.dl.tracking import RESULTS, read_json, write_json  # noqa: E402
from sektorgraf.dl.windows import make_windows  # noqa: E402
from sektorgraf.graf import models as G  # noqa: E402

G.register()
MODELS = ("gnnhar", "tgat", "stemgnn", "gts", "gatgru", "agcrn", "mtgnn", "gwnet", "cuts", "nri", "dnri")   # hızlıdan yavaşa
SEEDS_GRID, SEEDS_FINAL, SEEDS_SYN = [0, 1], [0, 1, 2], [0, 1, 2]
MAX_EPOCHS, PATIENCE = 100, 20
HAR_W = {"haftalik": (4, 13), "2haftalik": (2, 6)}
L_GRID = {"haftalik": [13, 26], "2haftalik": [6, 13]}
SYN_DIR = ROOT_ / "results" / "lstm" / "synthetic"                       # LSTM'lerle aynı sentetik veri


def grid_for(model: str, freq: str) -> dict:
    L, Ls = L_GRID[freq], L_GRID[freq][:1]
    w, m = HAR_W[freq]
    return {
        "gnnhar": {"L": [m], "hidden": [8, 16], "har_w": [w], "har_m": [m], "loss": ["mse"]},
        "agcrn": {"L": L, "rnn_units": [32], "emb": [10], "cheb_k": [2], "num_layers": [2], "directed": [True], "loss": ["mse"]},
        "gwnet": {"L": L, "emb": [10], "dropout": [0.3], "weight_decay": [1e-4], "loss": ["mse"]},
        "mtgnn": {"L": L, "subgraph_size": [10], "node_dim": [16], "dropout": [0.3], "weight_decay": [1e-4], "loss": ["mse"]},
        "stemgnn": {"L": L, "units": [16], "multi": [3], "loss": ["mse"]},
        "gts": {"L": Ls, "rnn_units": [16, 32], "temperature": [0.5], "feats": ["real"], "loss": ["mse"]},
        "gatgru": {"L": L, "hidden": [16], "heads": [2], "loss": ["mse"]},
        "tgat": {"L": L, "hidden": [16], "heads": [2], "loss": ["mse"]},
        "nri": {"L": Ls, "n_hid": [16], "loss": ["mse"]},
        "dnri": {"L": Ls, "n_hid": [8], "batch_size": [32], "loss": ["mse"]},
        "cuts": {"L": Ls, "hidden": [32], "lam": [0.03, 0.1], "loss": ["mse"]},
    }[model]


# ---------- 16_veri_deneyi'nin değerlendirme kodunu graf modellerine yönlendir ----------
vd.BASE = GBASE
vd.MODELS = MODELS
vd.NO_NETWORK = ()

_orig_split = experiment.split_hp


def _split_hp(hp):
    L, model_hp, train_hp = _orig_split(hp)
    return L, {**model_hp, "seq": L}, train_hp                             # graf modelleri pencere uzunluğunu bilmeli


experiment.split_hp = _split_hp


def _synthetic():
    df = pd.read_csv(SYN_DIR / "data.csv", index_col="Date", parse_dates=True)
    t = np.load(SYN_DIR / "truth.npz", allow_pickle=True)
    return df, {k: t[k] for k in t.files}


def _series(source):
    cfg = vd.load_cfg()
    if source == "sentetik":
        return _synthetic()[0], cfg
    return vd.load_centered(cfg, VERI, HEDEF, vd.Combo.freq), cfg


def _get_data(source, freq, L):
    key = ("graf", source, vd.Combo.freq, L)
    if key not in experiment._CACHE:
        df, cfg = _series(source)
        experiment._CACHE[key] = make_windows(df, cfg, L)
    return experiment._CACHE[key]


def _node_feats(source):
    """GTS: eğitim dönemi serileri (eğitim std'sine bölünmüş), [T_train, N]."""
    df, cfg = _series("sentetik" if source == "sentetik" else "real")
    tr = df[vd.assign_parts(df.index, cfg) == "train"]
    return (tr / tr.std(ddof=0)).to_numpy()


G.NODE_FEATS_PROVIDER = _node_feats

_orig_eval = dltrain._eval


def _eval_sub(model, data, part):
    if part != "train":
        return _orig_eval(model, data, part)
    p = data.parts["train"]
    idx = np.unique(np.linspace(0, len(p.X) - 1, 512).astype(int))
    sub = copy.copy(data)
    sub.parts = {**data.parts, "train": type(p)(p.X[idx], p.y[idx], p.dates[idx])}
    return _orig_eval(model, sub, "train")


dltrain._eval = _eval_sub


def install(freq):
    vd._install(VERI, HEDEF, freq)
    experiment.get_data = _get_data                                         # _install'ı sentetik destekli olanla değiştir


if Path(os.environ.get("SEKTORGRAF_RESULTS", "")).name.startswith(f"{VERI}_{HEDEF}_"):
    install(Path(os.environ["SEKTORGRAF_RESULTS"]).name.split("_")[2])     # paralel işçiler (spawn) için


# ---------- eğitim ----------
def _lcfg():
    lcfg = copy.deepcopy(experiment.load_lstm_config())
    lcfg["train"] = {**lcfg["train"], "max_epochs": MAX_EPOCHS, "patience": PATIENCE}
    lcfg["seeds_grid"] = SEEDS_GRID
    return lcfg


def train(model, freq, workers, threads):
    lcfg = _lcfg()
    grid = grid_for(model, freq)
    combos = experiment.expand_grid(grid)
    if len(combos) == 1:                                                    # tek ayar: ızgara gereksiz
        best = combos[0]
        write_json(vd._final_dir(model) / "best_hp.json", {"ayarlar": best, "secim": "tek ayar (ızgara yok)"})
    else:
        lcfg["grid"] = {model: grid}
        best = experiment.grid_stage(model, lcfg, source="deney", freq=freq, workers=workers, threads=threads)
    vd._label_runs(VERI, HEDEF, freq)
    experiment.final_stage(model, lcfg, best, source="deney", freq=freq, workers=workers, threads=threads,
                           seeds=SEEDS_FINAL, stage="final")
    vd._label_runs(VERI, HEDEF, freq)
    return best


def native_and_stability(model):
    """Öğrenilen ağ (modele özgü): tohum başına, ortalama ve tohumlar arası kararlılık."""
    models, data, _ = experiment.load_final_models(model, "deney", vd.Combo.freq, stage="final")
    X = data.parts["val"].X
    mats = [m.native_influence(X) for m in models]
    if mats[0] is None:
        return None
    out = vd._final_dir(model) / "etki_val"
    mean = np.mean(mats, axis=0)
    pd.DataFrame(mean, index=pd.Index(data.sectors, name="etkilenen_i"),
                 columns=pd.Index(data.sectors, name="etkileyen_j")).to_csv(out / "native.csv", float_format="%.6g")
    for k, M in enumerate(mats):
        np.save(out / f"native_tohum{k}.npy", M)
    stab = interpret.stability(mats, experiment.load_lstm_config()["interpret"]["top_share"])
    s = read_json(out / "ozet.json")
    s["native_ad"] = getattr(models[0], "native_name", "")
    s["kararlilik_native"] = stab
    write_json(out / "ozet.json", s)
    return stab


def synthetic(model, best, workers, threads):
    """Bilinen 98 kenarlı ağ: seçilen ayarla 3 tohum; GIRF ve öğrenilen ağın kenar AUROC'u."""
    lcfg = _lcfg()
    hp = {**best, **({"feats": "sentetik"} if "feats" in best else {})}
    experiment.final_stage(model, lcfg, hp, source="sentetik", freq=vd.Combo.freq, workers=workers, threads=threads,
                           seeds=SEEDS_SYN, stage="sentetik")
    models, data, _ = experiment.load_final_models(model, "sentetik", vd.Combo.freq, stage="sentetik")
    _, truth = _synthetic()
    X = data.parts["val"].X
    Ep, Em, _ = interpret.girf_ensemble(models, X, 1.0)
    rec = interpret.synthetic_recovery(Ep, Em, truth)
    mats = [m.native_influence(X) for m in models]
    if mats[0] is not None:
        off = ~np.eye(len(truth["adj"]), dtype=bool)
        nat = np.mean(mats, axis=0)
        rec["native_kenar_auroc"] = interpret.auroc(nat[off], truth["adj"][off])
        rec["native_kenar_auroc_ters"] = interpret.auroc(nat.T[off], truth["adj"][off])   # yön kontrolü
    summ = read_json(vd._final_dir(model) / "sentetik_summary.json")
    rec["sentetik_r2"] = summ["topluluk_dogrulama"]["r2_oos"]
    write_json(vd._final_dir(model) / "sentetik_ozet.json", rec)
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frekans", choices=list(L_GRID))
    ap.add_argument("--model", choices=list(MODELS))
    ap.add_argument("--workers", type=int, default=5)
    ap.add_argument("--threads", type=int, default=2)
    ap.add_argument("--sentetik", action="store_true", help="eğitimden sonra sentetik test (haftalıkta)")
    ap.add_argument("--rapor", action="store_true")
    a = ap.parse_args()
    if a.rapor:
        vd.report()
        return
    install(a.frekans)
    title = f"{TITLES[a.model]} · {VERI} {HEDEF} {a.frekans}"
    print(f"=== {title}  →  {RESULTS}", flush=True)
    best = train(a.model, a.frekans, a.workers, a.threads)
    vd.test_predictions(a.model)
    vd.loss_plot(a.model, title)
    print(f"[{a.model}] etki matrisi…", flush=True)
    vd.influence(a.model, title)
    stab = native_and_stability(a.model)
    if stab:
        print(f"[{a.model}] öğrenilen ağ kararlılığı (Spearman) {stab['spearman']:.3f}", flush=True)
    if a.sentetik:
        print(f"[{a.model}] sentetik test…", flush=True)
        rec = synthetic(a.model, best, a.workers, a.threads)
        print(f"[{a.model}] sentetik: GIRF AUROC {rec['kenar_auroc']:.3f}  öğrenilen ağ AUROC "
              f"{rec.get('native_kenar_auroc', float('nan')):.3f}", flush=True)
    rows = vd.evaluate_combo(VERI, HEDEF, a.frekans)
    r = next(x for x in rows if x["model"] == a.model and x["bolum"] == "dogrulama")
    print(f"[{a.model}] doğrulama R² {r['r2']:+.4f}  HAR'a göre MSE {r['har_mse_degisim']:+.2%} "
          f"(DM p {r['har_dm_p_iyi']:.3f}, {r['har_iyi_sektor']}/49 sektör)", flush=True)


if __name__ == "__main__":
    main()
