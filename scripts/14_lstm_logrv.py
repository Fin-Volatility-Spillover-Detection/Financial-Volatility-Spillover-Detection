"""Adım 14 (deneme): M3 LSTM-GVAR ve M2 IMV-LSTM'i GETİRİ yerine LOG RV ile eğitir.

Amaç: hedef değişkeni değiştirmenin (artık getirisi → artıkların log oynaklığı) farkını hızlıca görmek.
Mevcut kod DEĞİŞMEZ: bu betik veri yükleyiciyi kendi içinde değiştirir ve çıktıları ayrı klasöre yazar.

Veri:   data/processed/oynaklik_rv_ff3_haftalik_1985.csv
        y[i, t] = log(RV[i, t] · 5 / n_gun[t]) − (sektör i'nin eğitim dönemi ortalaması)
        Girdi = son L haftanın 49 sektör log RV'si, hedef = gelecek haftanın log RV'si.
        Ortalama çıkarıldığı için R²_oos burada "eğitim ortalamasına göre R²" demektir.
Ayrım:  eğitim 1985–2012, doğrulama 2013–2018. TEST KULLANILMAZ.
Ölçüt:  HAR (sektörün kendi 1/4/13 haftalık ortalamaları) ve HAR + piyasa ortalaması (49 sektörün ortalama log RV'si).
        Ağ ancak "HAR + piyasa" geçilirse anlamlı: ortak piyasa şokundan öte sektörden sektöre yayılım.
Hızlı:  küçük ızgara (3 tohum), son eğitim 5 tohum, en fazla 200 epoch. Sentetik test yok (mimari aynı).

Çıktılar (hepsi results/lstm_logrv/ altında):
  runs/<model>/grid_logrv|final_logrv/<run>/     epoch kayıtları (epochs.csv), config.json, model.pt
  final/<model>_logrv_haftalik/                  grid_results.csv, best_hp.json, final_logrv_*.csv/json, etki_val_logrv/
  figures/<model>_logrv/                         etki, ablasyon, ağ, kayıp eğrisi grafikleri
  figures/karsilastirma_logrv/                   R² grafiği
  karsilastirma_logrv.csv, ozet_logrv.json

Çalıştırma:
  python scripts/14_lstm_logrv.py                    # gvar + imv: ızgara → son eğitim → etki → karşılaştırma
  python scripts/14_lstm_logrv.py --model gvar
  python scripts/14_lstm_logrv.py --only-report      # eğitim yok, sadece etki + karşılaştırma
"""

import argparse
import copy
import json
import os
import sys
from pathlib import Path

ROOT_ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_ / "src"))
# Çıktı klasörü: sektorgraf.dl içe aktarılmadan ÖNCE ayarlanmalı (tracking.RESULTS buradan okunur)
os.environ.setdefault("SEKTORGRAF_RESULTS", str(ROOT_ / "results" / "lstm_logrv"))

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from sektorgraf.config import load_config  # noqa: E402
from sektorgraf.data.splits import load_processed  # noqa: E402
from sektorgraf.dl import experiment, interpret, metrics, plots  # noqa: E402
from sektorgraf.dl.models import TITLES  # noqa: E402
from sektorgraf.dl.tracking import RESULTS, read_json, write_json  # noqa: E402
from sektorgraf.dl.windows import assign_parts, make_windows  # noqa: E402

SOURCE = "logrv"
STAGE = "final_logrv"
FREQ = "haftalik"
DATA_FILE = f"oynaklik_rv_ff3_{FREQ}_1985.csv"
MODELS = ("gvar", "imv")
GRID = {
    "gvar": {"L": [13, 52], "hidden": [16], "lags": [1, 2], "lam": [0.003, 0.03], "lam_dyn": [1.0], "loss": ["mse"]},
    "imv": {"L": [13, 52], "hidden": [8], "dropout": [0.2], "loss": ["mse"]},
}
SEEDS_GRID = [0, 1, 2]
SEEDS_FINAL = [0, 1, 2, 3, 4]
MAX_EPOCHS = 200
RETURNS_RESULTS = ROOT_ / "results" / "lstm"     # getiri sürümünün sonuçları (karşılaştırma için, sadece okunur)


# ---------- veri: log RV (mevcut kod değişmeden, yükleyici burada değiştirilir) ----------
def load_logrv(cfg, freq: str = FREQ):
    """Ortalaması çıkarılmış log RV ve çıkarılan eğitim ortalamaları."""
    rv = load_processed(cfg, f"oynaklik_rv_ff3_{freq}_1985.csv")
    n = rv.pop("n_gun")
    lr = np.log(rv.mul(5 / n, axis=0).clip(lower=1e-4))        # kısmi haftalar 5 güne ölçeklenir
    mu = lr.loc[assign_parts(lr.index, cfg) == "train"].mean()
    return lr - mu, mu


_orig_get_data = experiment.get_data


def _get_data(source: str, freq: str, L: int):
    if source != SOURCE:
        return _orig_get_data(source, freq, L)
    key = (source, freq, L)
    if key not in experiment._CACHE:
        cfg = load_config()
        df, _ = load_logrv(cfg, freq)
        experiment._CACHE[key] = make_windows(df, cfg, L)
    return experiment._CACHE[key]


# Modül düzeyinde: paralel işçiler (spawn) bu dosyayı yeniden içe aktarınca onlarda da geçerli olur
experiment.get_data = _get_data


def _label_runs():
    """Kayıtlardaki veri dosyası alanını düzeltir (çekirdek kod gerçek olmayan veriye 'sentetik' yazar)."""
    for f in RESULTS.glob("runs/*/*_logrv/*/config.json"):
        c = json.loads(f.read_text(encoding="utf-8"))
        if c.get("veri_dosyasi") != DATA_FILE:
            c["veri_dosyasi"], c["hedef"] = DATA_FILE, "log RV (eğitim ortalaması çıkarılmış)"
            f.write_text(json.dumps(c, ensure_ascii=False, indent=2), encoding="utf-8")


# ---------- eğitim ----------
def train(model: str, workers: int, threads: int):
    lcfg = copy.deepcopy(experiment.load_lstm_config())
    lcfg["grid"] = {model: GRID[model]}
    lcfg["seeds_grid"] = SEEDS_GRID
    lcfg["train"] = {**lcfg["train"], "max_epochs": MAX_EPOCHS}
    best = experiment.grid_stage(model, lcfg, source=SOURCE, freq=FREQ, workers=workers, threads=threads)
    _label_runs()
    experiment.final_stage(model, lcfg, best, source=SOURCE, freq=FREQ, workers=workers, threads=threads,
                           seeds=SEEDS_FINAL, stage=STAGE)
    _label_runs()


# ---------- etki matrisi ----------
def influence(model: str) -> dict:
    icfg = experiment.load_lstm_config()["interpret"]
    models, data, hp = experiment.load_final_models(model, SOURCE, FREQ, stage=STAGE)
    P, sectors = data.parts["val"], data.sectors
    Ep, Em, per = interpret.girf_ensemble(models, P.X, icfg["shock"])
    effect, mag = (Ep - Em) / 2, (np.abs(Ep) + np.abs(Em)) / 2
    per_mag = [(np.abs(a) + np.abs(b)) / 2 for a, b in per]
    stab = interpret.stability(per_mag, icfg["top_share"])
    stable = interpret.selection_share(per_mag, icfg["top_share"]) >= icfg["stable_share"]
    abl = interpret.ablation(models, P.X, P.y)
    nat, _ = interpret.native(models, P.X)
    off = ~np.eye(len(sectors), dtype=bool)

    out = experiment.final_dir(model, SOURCE, FREQ) / "etki_val_logrv"
    out.mkdir(parents=True, exist_ok=True)
    files = {"etki": effect, "buyukluk": mag, "asimetri": Ep + Em, "ablasyon": abl}
    if nat is not None:
        files["native"] = nat
    for k, M in files.items():
        pd.DataFrame(M, index=pd.Index(sectors, name="etkilenen_i"),
                     columns=pd.Index(sectors, name="etkileyen_j")).to_csv(out / f"{k}.csv", float_format="%.6g")
    interpret.connectedness(mag, sectors).to_csv(out / "connectedness.csv", float_format="%.6g")
    summ = {"model": model, "hedef": "log RV", "ayarlar": hp, "n_tohum": len(models), "kararlilik": stab,
            "kararli_kenar": int(stable.sum()), "katki_saglayan_kenar": float((abl[off] > 0).mean()),
            "birimler": "etki: j'nin log RV'sine ±1σ şok → i'nin log RV'sindeki tepki (σ_i cinsinden)"}
    write_json(out / "ozet.json", summ)

    t, sub = f"{TITLES[model]} (log RV)", f"{model}_logrv"
    plots.plot_heatmap(effect, sectors, f"{t}: sektörler arası oynaklık etkisi (doğrulama 2013–2018)",
                       "etki_val_logrv", "Satır: etkilenen i (t+1), sütun: etkileyen j (t). j'nin log RV'sine ±1σ şoka "
                       "i'nin log RV'sinin ortalama tepkisi (σ_i). Mavi = artırır, kırmızı = azaltır",
                       cbar_label="etki (σ_i / σ_j)", sub=sub)
    plots.plot_heatmap(abl * 100, sectors, f"{t}: tahmine katkı (doğrulama 2013–2018)", "ablasyon_val_logrv",
                       "j'nin girdisi silinince i'nin MSE'sindeki göreli artış (%). Pozitif = j, i'yi tahmine yardım ediyor",
                       cbar_label="ΔMSE / MSE (%)", sub=sub)
    plots.plot_network(effect, sectors, f"{t}: en güçlü kararlı oynaklık etkileri (doğrulama)", "ag_val_logrv",
                       keep=stable if stable.any() else None, sub=sub)
    _loss_plot(model)
    return summ


def _loss_plot(model: str):
    summ = read_json(experiment.final_dir(model, SOURCE, FREQ) / f"{STAGE}_summary.json")
    eps = plots.load_epochs([ROOT_ / d for d in summ["run_dirs"]])
    fig, axes = plt.subplots(1, 2, figsize=(11, 3.8))
    for ax, col, lab in ((axes[0], "egitim_mse", "Eğitim MSE"), (axes[1], "dogrulama_mse", "Doğrulama MSE")):
        for e in eps:
            ax.plot(e["epoch"], e[col], linewidth=1, alpha=0.6)
        ax.set_xlabel("epoch")
        ax.set_ylabel("MSE (ölçeklenmiş log RV)")
        ax.set_title(lab, loc="left")
    fig.tight_layout(rect=(0, 0, 1, 0.88))
    fig.suptitle(f"{TITLES[model]} (log RV): eğitim eğrileri, {len(eps)} tohum", x=0.01, ha="left",
                 fontsize=13, fontweight="bold")
    plots.save(fig, "kayip_logrv", f"{model}_logrv")


# ---------- ölçütler ve karşılaştırma ----------
def har_predictions(df: pd.DataFrame, dates: pd.DatetimeIndex, cfg, market: bool) -> pd.DataFrame:
    """Sektör başına OLS, eğitim döneminde kestirilir. market=True: piyasa ortalaması log RV (t) eklenir."""
    mkt = df.mean(axis=1).shift(1)
    part = assign_parts(df.index, cfg)
    out = {}
    for c in df:
        X = pd.concat([df[c].shift(1), df[c].shift(1).rolling(4).mean(), df[c].shift(1).rolling(13).mean()]
                      + ([mkt] if market else []), axis=1)
        d = pd.concat([df[c].rename("y"), X], axis=1).dropna()
        a = d[part[df.index.get_indexer(d.index)] == "train"]
        Xa = np.c_[np.ones(len(a)), a.iloc[:, 1:].to_numpy()]
        w = np.linalg.lstsq(Xa, a["y"].to_numpy(), rcond=None)[0]
        b = d.loc[dates]
        out[c] = np.c_[np.ones(len(b)), b.iloc[:, 1:].to_numpy()] @ w
    return pd.DataFrame(out, index=dates)


def compare(models) -> pd.DataFrame:
    cfg = load_config()
    df, _ = load_logrv(cfg)
    val_dates = df.index[assign_parts(df.index, cfg) == "val"]
    y = df.loc[val_dates]
    preds = {"Eğitim ortalaması": pd.DataFrame(0.0, index=val_dates, columns=df.columns),
             "HAR (kendi geçmişi)": har_predictions(df, val_dates, cfg, market=False),
             "HAR + piyasa ortalaması": har_predictions(df, val_dates, cfg, market=True)}
    for m in models:
        f = experiment.final_dir(m, SOURCE, FREQ) / f"{STAGE}_val_predictions.csv"
        if f.exists():
            preds[f"{TITLES[m]} (log RV)"] = pd.read_csv(f, index_col="Date", parse_dates=True).reindex(val_dates)
    ref = (y - preds["HAR + piyasa ortalaması"]).to_numpy()
    ref_sec = (ref ** 2).mean(0)
    rows = {}
    for name, p in preds.items():
        e = (y - p[y.columns]).to_numpy()
        row = {"dogrulama_r2_egitim_ort": float(metrics.r2_oos(y.to_numpy(), p[y.columns].to_numpy())),
               "dogrulama_rmse": float(metrics.rmse(y.to_numpy(), p[y.columns].to_numpy()))}
        if name != "HAR + piyasa ortalaması":
            row["har_piyasaya_gore_mse"] = float((e ** 2).sum() / (ref ** 2).sum() - 1)
            row["dm_p_har_piyasadan_iyi"] = metrics.diebold_mariano(ref, e)["p_b_better"]
            row["har_piyasadan_iyi_sektor"] = int(((e ** 2).mean(0) < ref_sec).sum())
        rows[name] = row
    for m in models:
        e = experiment.final_dir(m, SOURCE, FREQ) / "etki_val_logrv" / "ozet.json"
        r = RETURNS_RESULTS / "final" / m
        if e.exists():
            s = read_json(e)
            rows[f"{TITLES[m]} (log RV)"].update({"kararlilik_spearman": s["kararlilik"]["spearman"],
                                                 "kararli_kenar": s["kararli_kenar"],
                                                 "katki_saglayan_kenar": s["katki_saglayan_kenar"]})
        if (r / "final_summary.json").exists():           # aynı model, getiri hedefiyle (önceki deney)
            row = {"dogrulama_r2_egitim_ort": np.nan,
                   "getiri_r2_oos_zeroya_gore": read_json(r / "final_summary.json")["topluluk_dogrulama"]["r2_oos"]}
            if (r / "etki_val" / "ozet.json").exists():
                s = read_json(r / "etki_val" / "ozet.json")
                abl = pd.read_csv(r / "etki_val" / "ablasyon.csv", index_col=0).to_numpy()
                row.update({"kararlilik_spearman": s["kararlilik"]["spearman"], "kararli_kenar": s["kararli_kenar"],
                            "katki_saglayan_kenar": float((abl[~np.eye(len(abl), dtype=bool)] > 0).mean())})
            rows[f"{TITLES[m]} (getiri, önceki)"] = row
    table = pd.DataFrame.from_dict(rows, orient="index")
    table.to_csv(RESULTS / "karsilastirma_logrv.csv", float_format="%.6g")
    write_json(RESULTS / "ozet_logrv.json", {
        "hedef": "log RV (haftalık FF3 artıklarının gerçekleşen varyansı, 5 güne ölçekli, eğitim ortalaması çıkarılmış)",
        "veri_dosyasi": DATA_FILE, "donem": "doğrulama 2013–2018 (test kullanılmadı)",
        "izgara": GRID, "tohum_izgara": SEEDS_GRID, "tohum_son": SEEDS_FINAL, "en_fazla_epoch": MAX_EPOCHS,
        "tablo": table.reset_index(names="model").to_dict(orient="records")})
    bars = table["dogrulama_r2_egitim_ort"].dropna().to_frame()
    plots.plot_model_bars(bars, "dogrulama_r2_egitim_ort", "doğrulama R² (%), eğitim ortalamasına göre",
                          "Log RV tahmini: doğrulama 2013–2018", "r2_dogrulama_logrv",
                          ref=float(table.loc["HAR + piyasa ortalaması", "dogrulama_r2_egitim_ort"]),
                          ref_label="HAR + piyasa", sub="karsilastirma_logrv")
    return table


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", nargs="+", default=list(MODELS), choices=list(MODELS))
    ap.add_argument("--only-report", action="store_true", help="eğitim yok: etki + karşılaştırma")
    ap.add_argument("--workers", type=int, default=5)
    ap.add_argument("--threads", type=int, default=2)
    args = ap.parse_args()
    print(f"Çıktı klasörü: {RESULTS}")
    for m in args.model:
        if not args.only_report:
            train(m, args.workers, args.threads)
        print(f"[{m}] etki matrisi (doğrulama)…", flush=True)
        influence(m)
    table = compare(args.model)
    with pd.option_context("display.width", 200, "display.max_columns", 20, "display.float_format", "{:.4f}".format):
        print(table)


if __name__ == "__main__":
    main()
