"""Adım 16: VERİ SETİ DENEYİ — hangi veri sürümü × frekans × hedef en iyi ilişki ağını veriyor?

Mevcut kod ve ekibin ortak ayrımı (configs/config.yaml) DEĞİŞMEZ. Bu deneyin kendi ayrımı (jüri önerisiyle, Aralık 2026):
  eğitim     1985-01-01 – 2015-12-31   ağırlıkların öğrenilmesi
  doğrulama  2016-01-01 – 2019-12-31   ayar seçimi, erken durdurma ve VERİ SETİ SEÇİMİ (yalnızca bu dönem)
  test       2020-01-01 – 2026-09-30   bütün test + içindeki kriz dönemleri ayrıca (aşağıda)
Kriz dönemleri (sonuçlar görülmeden ÖNCE sabitlendi; bir dönem, dönem sonu tarihi aralıktaysa krize sayılır):
  covid_2020   2020-02-20 – 2020-04-30   Covid çöküşü
  faiz_2022    2022-01-03 – 2022-10-14   2022 enflasyon / faiz şoku (ayı piyasası)
  svb_2023     2023-03-08 – 2023-05-05   SVB / bölgesel banka krizi
  tarife_2025  2025-04-02 – 2025-05-16   2025 gümrük tarifesi şoku
  kriz_donemleri  piyasa geneli oynaklığın eğitim döneminin en yüksek %10'unda olduğu test dönemleri (kural tabanlı)
    piyasa oynaklığı: ham günlük getirilerde log(49 sektörün ortalama getiri karesi, 5 günlük ortalama), dönem içi ortalama

Veri sürümleri (--veri):
  ham    data/processed/49_sektor_<frekans>_1983.csv   (ham sektör getirileri; günlük RV için 49_sektor_gunluk_1983.csv)
  ff3    artik_ff3_<frekans>_1985.csv                  (FF3 artıkları)
  capm   artik_capm_<frekans>_1985.csv                 (00_build_processed_data.py --capm ile üretilmeli)
Hedef (--hedef):
  getiri  dönem getirisi
  logrv   log gerçekleşen varyans: log(Σ günlük getiri² · n_medyan / n_gun). Günlük frekansta TANIMSIZ (gün içi veri yok).
Ön işlem: 1985'ten itibaren; her sektörden eğitim ortalaması çıkarılır → R² = "eğitim ortalamasına göre R²".

Ortak, hızlı protokol (bütün birleşimlerde aynı → karşılaştırılabilir):
  ızgara 3 tohum, son eğitim 5 tohum, en fazla 200 epoch (sabır 30), kayıp MSE, sentetik test yok (mimari aynı).
  L (pencere): günlük 22/66, haftalık 13/52, 2 haftalık 6/26, aylık 3/12 dönem.
  LSTM-own ızgara yapmaz: aynı birleşimdeki cLSTM'in seçilen ayarını kullanır (önce cLSTM eğitilmeli).
  Son modeller sadece eğitim döneminde eğitilir (doğrulama erken durdurma için); test tahmini aynı modellerle.

Ölçütler: Eğitim ortalaması, HAR (kendi geçmişi; günlük 1/5/22, haftalık 1/4/13, 2 haftalık 1/2/6, aylık 1/3/12),
  HAR + piyasa (geçen dönemin 49 sektör ortalaması). Ağın kanıtı: modelin HAR'ı DM testiyle geçmesi
  + etki matrisinin tohumlar arası kararlılığı + tahmine katkı sağlayan ilişki oranı (ablasyon, doğrulamada).

Çıktılar: results/veri_deneyi/<veri>_<hedef>_<frekans>/
  runs/<model>/{grid,final}/<run>/epochs.csv …   final/<model>/ (grid_results, best_hp, final_*, etki_val/)
  figures/<model>/   olcutler.csv (her model × bölüm)
Genel: results/veri_deneyi/karsilastirma.csv, RAPOR.md, figures/  (python scripts/16_veri_deneyi.py --rapor)

Çalıştırma:
  python scripts/16_veri_deneyi.py --veri ham --frekans haftalik --hedef logrv --model gvar
  python scripts/16_veri_deneyi.py --rapor
"""

import argparse
import copy
import json
import os
import sys
from pathlib import Path

ROOT_ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_ / "src"))
BASE = ROOT_ / "results" / "veri_deneyi"


def _combo(veri, hedef, freq):
    return f"{veri}_{hedef}_{freq}"


# Çıktı klasörü sektorgraf.dl içe aktarılmadan ÖNCE ayarlanmalı (tracking.RESULTS ortam değişkeninden okunur).
if "--rapor" not in sys.argv and "SEKTORGRAF_RESULTS" not in os.environ:
    _a = argparse.ArgumentParser(add_help=False)
    for k in ("--veri", "--frekans", "--hedef"):
        _a.add_argument(k)
    _ns, _ = _a.parse_known_args()
    if _ns.veri:
        os.environ["SEKTORGRAF_RESULTS"] = str(BASE / _combo(_ns.veri, _ns.hedef, _ns.frekans))

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from sektorgraf.config import load_config  # noqa: E402
from sektorgraf.data.aggregate import realized_variance  # noqa: E402
from sektorgraf.data.splits import load_processed  # noqa: E402
from sektorgraf.dl import experiment, interpret, metrics, plots  # noqa: E402
from sektorgraf.dl.models import TITLES  # noqa: E402
from sektorgraf.dl.tracking import RESULTS, read_json, write_json  # noqa: E402
from sektorgraf.dl.train import predict  # noqa: E402
from sektorgraf.dl.windows import assign_parts, make_windows  # noqa: E402

SPLIT = {"train": ["1985-01-01", "2015-12-31"], "val": ["2016-01-01", "2019-12-31"], "test": ["2020-01-01", "2026-09-30"]}
CRISES = {
    "covid_2020": ("2020-02-20", "2020-04-30", "Covid çöküşü"),
    "faiz_2022": ("2022-01-03", "2022-10-14", "2022 enflasyon / faiz şoku"),
    "svb_2023": ("2023-03-08", "2023-05-05", "SVB / bölgesel banka krizi"),
    "tarife_2025": ("2025-04-02", "2025-05-16", "2025 gümrük tarifesi şoku"),
}
STRESS_Q = 0.90
SUBSETS = ["dogrulama", "test", "kriz_donemleri"] + list(CRISES)
SUBSET_NAMES = {"dogrulama": "Doğrulama 2016–2019", "test": "Test 2020–2026",
                "kriz_donemleri": f"Test: kriz dönemleri (piyasa oynaklığı eğitimin en yüksek %{int(round((1 - STRESS_Q) * 100))}'unda)",
                **{k: f"Test: {v[2]} ({v[0]} – {v[1]})" for k, v in CRISES.items()}}

FREQS = ("gunluk", "haftalik", "2haftalik", "aylik")
L_GRID = {"gunluk": [22, 66], "haftalik": [13, 52], "2haftalik": [6, 26], "aylik": [3, 12]}
HAR_W = {"gunluk": (5, 22), "haftalik": (4, 13), "2haftalik": (2, 6), "aylik": (3, 12)}
RET_FILE = {"ham": "49_sektor_{f}_1983.csv", "ff3": "artik_ff3_{f}_1985.csv", "capm": "artik_capm_{f}_1985.csv"}
SEEDS_GRID, SEEDS_FINAL, MAX_EPOCHS = [0, 1, 2], [0, 1, 2, 3, 4], 200
MODELS = ("gvar", "plain", "imv", "shared", "clstm", "own")
NO_NETWORK = ("own", "shared")          # sadece kendi geçmişi: etki matrisi yok
BASELINES = {"egitim_ort": "Eğitim ortalaması", "har": "HAR (kendi geçmişi)", "har_piyasa": "HAR + piyasa"}


def load_cfg() -> dict:
    cfg = load_config()
    cfg["split"] = copy.deepcopy(SPLIT)
    return cfg


def grid_for(model: str, freq: str) -> dict:
    L = L_GRID[freq]
    return {
        "gvar": {"L": L, "hidden": [16], "lags": [1, 2], "lam": [0.003, 0.03], "lam_dyn": [1.0], "loss": ["mse"]},
        "plain": {"L": L, "hidden": [16, 64], "dropout": [0.3], "weight_decay": [1e-3], "loss": ["mse"]},
        "imv": {"L": L, "hidden": [8], "dropout": [0.2], "loss": ["mse"]},
        "shared": {"L": L, "hidden": [32], "loss": ["mse"]},
        "clstm": {"L": L, "hidden": [16], "lam": [2.0, 8.0], "cross_init": [0.1], "loss": ["mse"]},
    }[model]


# ---------- veri ----------
def _returns(cfg, veri, freq) -> pd.DataFrame:
    df = load_processed(cfg, RET_FILE[veri].format(f=freq))
    return df[[c for c in df.columns if not c.endswith(("_min", "_max"))]]


def load_series(cfg, veri: str, hedef: str, freq: str) -> pd.DataFrame:
    """Ortalaması ÇIKARILMAMIŞ seri (1985+)."""
    if hedef == "getiri":
        df = _returns(cfg, veri, freq)
    elif hedef == "logrv":
        if freq == "gunluk":
            raise ValueError("Günlük log RV tanımsız: gün içi veri yok.")
        daily = _returns(cfg, veri, "gunluk")
        rv = realized_variance(daily, freq).iloc[:-1]            # son dönem kısmi → atılır
        n = rv.pop("n_gun")
        df = np.log(rv.mul(n.median() / n, axis=0).clip(lower=1e-4))
    else:
        raise ValueError(hedef)
    return df.loc["1985-01-01":].astype(float)


def load_centered(cfg, veri, hedef, freq):
    df = load_series(cfg, veri, hedef, freq)
    mu = df.loc[assign_parts(df.index, cfg) == "train"].mean()
    return df - mu


def stress_flags(cfg, dates: pd.DatetimeIndex, freq: str) -> pd.Series:
    """Her hedef tarihi için: o dönemin piyasa geneli oynaklığı eğitimin en yüksek %10'unda mı?"""
    d = _returns(cfg, "ham", "gunluk")
    s = np.log((d ** 2).mean(axis=1).rolling(5).mean())
    if freq == "gunluk":
        per = s.reindex(dates)
    else:
        pid = np.searchsorted(dates.values, s.index.values, side="left")   # gün → içinde olduğu dönem
        ok = pid < len(dates)
        per = s[ok].groupby(pid[ok]).mean().reindex(range(len(dates)))
        per.index = dates
    thr = per[assign_parts(dates, cfg) == "train"].quantile(STRESS_Q)
    return per > thr


class Combo:
    veri = hedef = freq = None


def _get_data(source, freq, L):
    key = (Combo.veri, Combo.hedef, Combo.freq, L)
    if key not in experiment._CACHE:
        cfg = load_cfg()
        experiment._CACHE[key] = make_windows(load_centered(cfg, Combo.veri, Combo.hedef, Combo.freq), cfg, L)
    return experiment._CACHE[key]


def _final_dir(model, source="real", freq="haftalik"):
    d = RESULTS / "final" / model
    d.mkdir(parents=True, exist_ok=True)
    return d


def _install(veri, hedef, freq):
    Combo.veri, Combo.hedef, Combo.freq = veri, hedef, freq
    experiment.get_data = _get_data
    experiment.final_dir = _final_dir


# Paralel işçiler bu dosyayı yeniden içe aktarınca da geçerli olsun (spawn): birleşim ortamdan okunur
if os.environ.get("SEKTORGRAF_RESULTS", "").startswith(str(BASE)) and "--rapor" not in sys.argv:
    _parts = Path(os.environ["SEKTORGRAF_RESULTS"]).name.split("_")
    if len(_parts) == 3:
        _install(*_parts)


def _label_runs(veri, hedef, freq):
    for f in RESULTS.glob("runs/*/*/*/config.json"):
        c = json.loads(f.read_text(encoding="utf-8"))
        if c.get("veri") == "deney":
            c.update({"veri": veri, "hedef": hedef, "frekans": freq, "ayrim": SPLIT,
                      "veri_dosyasi": RET_FILE[veri].format(f=freq if hedef == "getiri" else "gunluk")})
            f.write_text(json.dumps(c, ensure_ascii=False, indent=2), encoding="utf-8")


# ---------- eğitim ----------
def train(model, veri, hedef, freq, workers, threads):
    lcfg = copy.deepcopy(experiment.load_lstm_config())
    lcfg["train"] = {**lcfg["train"], "max_epochs": MAX_EPOCHS}
    lcfg["seeds_grid"] = SEEDS_GRID
    if model == "own":
        best = read_json(_final_dir("clstm") / "best_hp.json")["ayarlar"]
        best = {k: v for k, v in best.items() if k not in ("lam", "cross_init")}
    else:
        lcfg["grid"] = {model: grid_for(model, freq)}
        best = experiment.grid_stage(model, lcfg, source="deney", freq=freq, workers=workers, threads=threads)
        _label_runs(veri, hedef, freq)
    experiment.final_stage(model, lcfg, best, source="deney", freq=freq, workers=workers, threads=threads,
                           seeds=SEEDS_FINAL, stage="final")
    _label_runs(veri, hedef, freq)


def test_predictions(model):
    """Son modellerin (5 tohum) test dönemi topluluk tahmini → final_test_predictions.csv"""
    models, data, _ = experiment.load_final_models(model, "deney", Combo.freq, stage="final")
    T = data.parts["test"]
    yhat = np.mean([predict(m, T.X) for m in models], axis=0)
    pd.DataFrame(data.unscale(yhat), index=T.dates, columns=data.sectors).rename_axis("Date").to_csv(
        _final_dir(model) / "final_test_predictions.csv", float_format="%.6f")


# ---------- etki matrisi (doğrulama) ----------
def influence(model, title):
    icfg = experiment.load_lstm_config()["interpret"]
    models, data, hp = experiment.load_final_models(model, "deney", Combo.freq, stage="final")
    P, sectors = data.parts["val"], data.sectors
    Ep, Em, per = interpret.girf_ensemble(models, P.X, icfg["shock"])
    effect, mag = (Ep - Em) / 2, (np.abs(Ep) + np.abs(Em)) / 2
    per_mag = [(np.abs(a) + np.abs(b)) / 2 for a, b in per]
    stab = interpret.stability(per_mag, icfg["top_share"])
    stable = interpret.selection_share(per_mag, icfg["top_share"]) >= icfg["stable_share"]
    abl = interpret.ablation(models, P.X, P.y)
    off = ~np.eye(len(sectors), dtype=bool)
    out = _final_dir(model) / "etki_val"
    out.mkdir(parents=True, exist_ok=True)
    for k, M in {"etki": effect, "buyukluk": mag, "asimetri": Ep + Em, "ablasyon": abl}.items():
        pd.DataFrame(M, index=pd.Index(sectors, name="etkilenen_i"),
                     columns=pd.Index(sectors, name="etkileyen_j")).to_csv(out / f"{k}.csv", float_format="%.6g")
    summ = {"model": model, "ayarlar": hp, "n_tohum": len(models), "kararlilik": stab, "kararli_kenar": int(stable.sum()),
            "katki_saglayan_kenar": float((abl[off] > 0).mean())}
    write_json(out / "ozet.json", summ)
    plots.plot_heatmap(effect, sectors, f"{title}: sektörler arası etki (doğrulama 2016–2019)", "etki_val",
                       "Satır: etkilenen i (t+1), sütun: etkileyen j (t). j'ye ±1σ şoka i'nin ortalama tepkisi (σ_i)",
                       cbar_label="etki (σ_i / σ_j)", sub=model)
    plots.plot_heatmap(abl * 100, sectors, f"{title}: tahmine katkı (doğrulama 2016–2019)", "ablasyon_val",
                       "j'nin girdisi silinince i'nin MSE'sindeki göreli artış (%)", cbar_label="ΔMSE / MSE (%)", sub=model)
    plots.plot_network(effect, sectors, f"{title}: en güçlü kararlı etkiler (doğrulama)", "ag_val",
                       keep=stable if stable.any() else None, sub=model)
    return summ


def loss_plot(model, title):
    summ = read_json(_final_dir(model) / "final_summary.json")
    eps = plots.load_epochs([ROOT_ / d for d in summ["run_dirs"]])
    fig, axes = plt.subplots(1, 2, figsize=(11, 3.8))
    for ax, col, lab in ((axes[0], "egitim_mse", "Eğitim MSE (1985–2015)"), (axes[1], "dogrulama_mse",
                                                                              "Doğrulama MSE (2016–2019)")):
        for e in eps:
            ax.plot(e["epoch"], e[col], linewidth=1, alpha=0.6)
        ax.set_xlabel("epoch")
        ax.set_ylabel("MSE (ölçeklenmiş)")
        ax.set_title(lab, loc="left")
    fig.tight_layout(rect=(0, 0, 1, 0.88))
    fig.suptitle(f"{title}: eğitim eğrileri, {len(eps)} tohum", x=0.01, ha="left", fontsize=13, fontweight="bold")
    plots.save(fig, "kayip", model)


# ---------- ölçütler ----------
def har_predictions(df, dates, cfg, freq, market):
    """Sektör başına OLS, SADECE eğitim döneminde kestirilir."""
    w, m = HAR_W[freq]
    mkt = df.mean(axis=1).shift(1)
    part = assign_parts(df.index, cfg)
    out = {}
    for c in df:
        X = pd.concat([df[c].shift(1), df[c].shift(1).rolling(w).mean(), df[c].shift(1).rolling(m).mean()]
                      + ([mkt] if market else []), axis=1)
        d = pd.concat([df[c].rename("y"), X], axis=1).dropna()
        a = d[part[df.index.get_indexer(d.index)] == "train"]
        wts = np.linalg.lstsq(np.c_[np.ones(len(a)), a.iloc[:, 1:].to_numpy()], a["y"].to_numpy(), rcond=None)[0]
        b = d.loc[dates]
        out[c] = np.c_[np.ones(len(b)), b.iloc[:, 1:].to_numpy()] @ wts
    return pd.DataFrame(out, index=dates)


def _vs(e, ref):
    if len(e) < 10:                                   # çok az gözlem: DM testi anlamsız
        return {"mse_degisim": float((e ** 2).sum() / (ref ** 2).sum() - 1), "dm_p_iyi": np.nan, "iyi_sektor": np.nan}
    return {"mse_degisim": float((e ** 2).sum() / (ref ** 2).sum() - 1),
            "dm_p_iyi": metrics.diebold_mariano(ref, e)["p_b_better"],
            "iyi_sektor": int(((e ** 2).mean(0) < (ref ** 2).mean(0)).sum())}


def subset_dates(cfg, df, freq) -> dict:
    part = assign_parts(df.index, cfg)
    test = df.index[part == "test"]
    stress = stress_flags(cfg, df.index, freq)
    out = {"dogrulama": df.index[part == "val"], "test": test, "kriz_donemleri": test[stress.reindex(test).to_numpy()]}
    for k, (a, b, _) in CRISES.items():
        out[k] = test[(test >= pd.Timestamp(a)) & (test <= pd.Timestamp(b))]
    return out


def evaluate_combo(veri, hedef, freq) -> list[dict]:
    root = BASE / _combo(veri, hedef, freq)
    cfg = load_cfg()
    df = load_centered(cfg, veri, hedef, freq)
    subsets = subset_dates(cfg, df, freq)
    part_dates = {"val": subsets["dogrulama"], "test": subsets["test"]}
    preds = {p: {"egitim_ort": pd.DataFrame(0.0, index=d, columns=df.columns),
                 "har": har_predictions(df, d, cfg, freq, False),
                 "har_piyasa": har_predictions(df, d, cfg, freq, True)} for p, d in part_dates.items()}
    for m in MODELS:
        for p, d in part_dates.items():
            f = root / "final" / m / f"final_{p}_predictions.csv"
            if f.exists():
                preds[p][m] = pd.read_csv(f, index_col="Date", parse_dates=True).reindex(d)[df.columns]
    etki = {}
    for m in MODELS:
        s = root / "final" / m / "etki_val" / "ozet.json"
        if s.exists():
            o = read_json(s)
            etki[m] = {"kararlilik": o["kararlilik"]["spearman"], "kararli_kenar": o["kararli_kenar"],
                       "katki_orani": o["katki_saglayan_kenar"]}
    rows = []
    for sub, dates in subsets.items():
        p = "val" if sub == "dogrulama" else "test"
        if len(dates) == 0:
            continue
        y = df.loc[dates]
        e_ref = {k: (y - preds[p][k].loc[dates]).to_numpy() for k in BASELINES}
        for name, pr in preds[p].items():
            e = (y - pr.loc[dates]).to_numpy()
            row = {"veri": veri, "hedef": hedef, "frekans": freq, "bolum": sub, "model": name,
                   "model_adi": TITLES.get(name, BASELINES.get(name, name)), "n": len(dates),
                   "r2": float(1 - (e ** 2).sum() / (y.to_numpy() ** 2).sum())}
            for k, pre in (("egitim_ort", "ort"), ("har", "har"), ("har_piyasa", "harp")):
                if name != k:
                    row.update({f"{pre}_{kk}": v for kk, v in _vs(e, e_ref[k]).items()})
            if sub == "dogrulama":
                row.update(etki.get(name, {}))
            rows.append(row)
    pd.DataFrame(rows).to_csv(root / "olcutler.csv", index=False, float_format="%.6g")
    return rows


# ---------- rapor ----------
def _md(df: pd.DataFrame) -> str:
    def f(v):
        if isinstance(v, float):
            return "" if np.isnan(v) else f"{v:.4f}"
        return str(v)
    lines = ["| " + " | ".join(df.columns) + " |", "|" + "---|" * len(df.columns)]
    lines += ["| " + " | ".join(f(v) for v in r) + " |" for r in df.itertuples(index=False)]
    return "\n".join(lines)


def report():
    rows = []
    for d in sorted(BASE.glob("*_*_*")):
        if d.is_dir() and len(d.name.split("_")) == 3 and (d / "final").exists():
            rows += evaluate_combo(*d.name.split("_"))
    if not rows:
        print("Sonuç yok.")
        return None
    t = pd.DataFrame(rows)
    t.to_csv(BASE / "karsilastirma.csv", index=False, float_format="%.6g")
    mdl = t[~t["model"].isin(list(BASELINES))]
    keys = ["veri", "hedef", "frekans"]

    # seçim: YALNIZCA doğrulama → her birleşimde HAR'a göre en iyi model
    val = mdl[mdl["bolum"] == "dogrulama"].dropna(subset=["har_mse_degisim"])
    best = val.loc[val.groupby(keys)["har_mse_degisim"].idxmin()].sort_values("har_mse_degisim")
    cols_v = keys + ["model", "n", "r2", "ort_dm_p_iyi", "har_mse_degisim", "har_dm_p_iyi", "har_iyi_sektor",
                     "harp_mse_degisim", "kararlilik", "katki_orani"]
    best_v = best[[c for c in cols_v if c in best]]
    # aynı (birleşim, model) çiftleri için test ve kriz sonuçları
    sel = best[keys + ["model"]]
    tst = mdl.merge(sel, on=keys + ["model"])
    cols_t = keys + ["model", "bolum", "n", "r2", "ort_mse_degisim", "har_mse_degisim", "har_dm_p_iyi", "har_iyi_sektor"]
    tst = tst[tst["bolum"] != "dogrulama"][[c for c in cols_t if c in tst]]

    lines = [
        "# Veri seti deneyi: hangi veri en iyi ilişki ağını veriyor?",
        "",
        "> Otomatik üretildi: `python scripts/16_veri_deneyi.py --rapor`. Elle düzenlemeyin.",
        "",
        "## Zaman ayrımı (bu deneye özel; jüri önerisiyle)",
        "",
        "| Bölüm | Dönem | Kullanım |", "|---|---|---|",
        f"| Eğitim | {SPLIT['train'][0]} – {SPLIT['train'][1]} | modelin öğrenmesi; HAR, ölçekleme ve ortalama da sadece buradan |",
        f"| Doğrulama | {SPLIT['val'][0]} – {SPLIT['val'][1]} | ayar seçimi, erken durdurma, **veri seti seçimi** |",
        f"| Test | {SPLIT['test'][0]} – {SPLIT['test'][1]} | tek seferlik değerlendirme; kriz dönemleri ayrıca |",
        "",
        "Ekibin ortak ayrımı (configs/config.yaml: 1985–2012 / 2013–2018 / 2019–2026) bu deneyde KULLANILMADI.",
        "",
        "### Kriz dönemleri (sonuçlar görülmeden önce sabitlendi)",
        "",
        "| Ad | Dönem | Açıklama |", "|---|---|---|",
        *[f"| {k} | {a} – {b} | {n} |" for k, (a, b, n) in CRISES.items()],
        f"| kriz_donemleri | test içinde, kural tabanlı | piyasa geneli oynaklık eğitim döneminin en yüksek "
        f"%{int(round((1 - STRESS_Q) * 100))}'unda (ham günlük getiriler, 49 sektör ortalaması) |",
        "",
        "Bir dönem (gün/hafta/ay), dönem sonu tarihi kriz aralığına düşüyorsa krize sayılır. Aylık ve 2 haftalık "
        "frekansta kısa krizler çok az gözlem içerir (`n` sütunu); bu sonuçlar sadece betimleyicidir.",
        "",
        "## Protokol",
        "",
        f"Her birleşimde aynı: ızgara {len(SEEDS_GRID)} tohum, son eğitim {len(SEEDS_FINAL)} tohum, en fazla "
        f"{MAX_EPOCHS} epoch, kayıp MSE. Hedef her sektörde eğitim ortalaması çıkarılmış seri; `r2` eğitim ortalamasına göre. "
        "`har_mse_degisim` < 0 → model HAR'ı geçiyor; `har_dm_p_iyi` tek yönlü DM p değeri (model daha iyi). "
        "`ort_*` eğitim ortalamasına göre (getiri hedefinde asıl ölçüt), `harp_*` HAR + piyasa'ya göre. "
        "`kararlilik` = tohumlar arası Spearman, `katki_orani` = tahmini iyileştiren ilişki oranı (%50 = rastgele).",
        "",
        "## 1) Doğrulama: her birleşimde en iyi model (seçim yalnızca buna göre)",
        "",
        _md(best_v),
        "",
        "## 2) Test ve kriz dönemleri (yukarıda seçilen modeller)",
        "",
        _md(tst),
        "",
        "Bütün modeller ve bölümler: `karsilastirma.csv`.",
    ]
    (BASE / "RAPOR.md").write_text("\n".join(lines), encoding="utf-8")
    if len(best):
        lab = best.assign(etiket=best["veri"] + " · " + best["hedef"] + " · " + best["frekans"] + " (" + best["model"] + ")")
        plots.FIG_DIR = BASE / "figures"
        plots.plot_model_bars(lab.set_index("etiket"), "har_mse_degisim",
                              "MSE değişimi (%), HAR'a göre  (negatif = HAR'ı geçiyor)",
                              "Her veri birleşiminde en iyi model, doğrulama 2016–2019", "en_iyi_har_karsi", ref=0.0,
                              ref_label="HAR")
    with pd.option_context("display.width", 220, "display.max_rows", 500, "display.float_format", "{:.4f}".format):
        print(best_v.to_string(index=False))
    return t


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--veri", choices=list(RET_FILE))
    ap.add_argument("--hedef", choices=["getiri", "logrv"])
    ap.add_argument("--frekans", choices=FREQS)
    ap.add_argument("--model", choices=MODELS)
    ap.add_argument("--workers", type=int, default=5)
    ap.add_argument("--threads", type=int, default=2)
    ap.add_argument("--rapor", action="store_true")
    a = ap.parse_args()
    if a.rapor:
        report()
        return
    _install(a.veri, a.hedef, a.frekans)
    title = f"{TITLES[a.model]} · {a.veri} {a.hedef} {a.frekans}"
    print(f"=== {title}  →  {RESULTS}\nAyrım: {SPLIT}", flush=True)
    train(a.model, a.veri, a.hedef, a.frekans, a.workers, a.threads)
    test_predictions(a.model)
    loss_plot(a.model, title)
    if a.model not in NO_NETWORK:
        print(f"[{a.model}] etki matrisi…", flush=True)
        influence(a.model, title)
    rows = evaluate_combo(a.veri, a.hedef, a.frekans)
    r = next(x for x in rows if x["model"] == a.model and x["bolum"] == "dogrulama")
    print(f"[{a.model}] doğrulama R² {r['r2']:+.4f}  HAR'a göre MSE {r['har_mse_degisim']:+.2%} "
          f"(DM p {r['har_dm_p_iyi']:.3f}, {r['har_iyi_sektor']}/49 sektör)", flush=True)


if __name__ == "__main__":
    main()
