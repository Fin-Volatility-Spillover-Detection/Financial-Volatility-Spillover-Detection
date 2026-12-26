"""Adım 20: graf modelleri deneyinin rapor grafikleri ve özet sayıları (ham log RV, haftalık + 2 haftalık).

Eğitim yapmaz; 19_graf_deneyi.py çıktılarını okur. LSTM sonuçları (karşılaştırma için) results/veri_deneyi'den.
Test ve kriz sonuçları yalnızca betimleyici (seçim doğrulamaya göre).

Çıktılar: results/graf_deneyi/figures/rapor/*.png|pdf, results/graf_deneyi/rapor_sayilar.json
Çalıştırma: python scripts/20_graf_grafikler.py
Rapor: docs/raporlar/graf_deneyi_rapor.tex
"""

import importlib.util
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GBASE = ROOT / "results" / "graf_deneyi"
os.environ["SEKTORGRAF_RESULTS"] = str(GBASE)
sys.argv = [sys.argv[0]]                                                    # 19'un argüman ayrıştırmasını etkilemesin


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


m19 = _load("g19", ROOT / "scripts" / "19_graf_deneyi.py")
g17 = _load("g17", ROOT / "scripts" / "17_veri_deneyi_grafikler.py")
vd = m19.vd

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from sektorgraf.dl import experiment, interpret, plots  # noqa: E402
from sektorgraf.dl.tracking import read_json, write_json  # noqa: E402

FREQS = ["haftalik", "2haftalik"]
FREQ_AD = {"haftalik": "Haftalık", "2haftalik": "2 haftalık"}
MODELS = list(m19.MODELS)
SHORT = {"gnnhar": "G1 GNNHAR", "agcrn": "G2 AGCRN", "gwnet": "Graph WaveNet", "mtgnn": "G3 MTGNN",
         "stemgnn": "StemGNN", "gts": "G4 GTS", "gatgru": "G5 GAT+GRU", "tgat": "Temporal GAT", "nri": "NRI",
         "dnri": "dNRI (sade)", "cuts": "CUTS+", "har": "HAR", "har_piyasa": "HAR + piyasa", "lstm": "M1 cLSTM (LSTM)"}
_pal = ["#257de0", "#f47230", "#00b894", "#9b59b6", "#e84393", "#fdcb6e", "#00cec9", "#6c5ce7", "#d63031",
        "#2d3436", "#a0522d"]
COLORS = {**dict(zip(MODELS, _pal)), "har": "#191919", "har_piyasa": "#b8860b", "lstm": "#7f8c8d"}
SUB = "rapor"
CRISIS_SHOW = ["covid_2020", "faiz_2022", "svb_2023"]
CRISIS_AD = g17.CRISIS_AD


def root(freq):
    return GBASE / f"ham_logrv_{freq}"


def use(freq):
    m19.install(freq)
    vd.RESULTS = root(freq)


def save(fig, name):
    return plots.save(fig, name, SUB)


def done(freq, m):
    return (root(freq) / "final" / m / "final_summary.json").exists()


def models_done(freq):
    return [m for m in MODELS if done(freq, m)]


def lstm_rows():
    """LSTM karşılaştırması: ham log RV'de M1 cLSTM (veri deneyi, aynı ayrım)."""
    t = pd.read_csv(ROOT / "results" / "veri_deneyi" / "karsilastirma.csv")
    t = t[(t.veri == "ham") & (t.hedef == "logrv") & (t.model == "clstm")].copy()
    t["model"] = "lstm"
    return t


# ---------- 1) eğitim eğrileri ----------
def fig_training(nums):
    for freq in FREQS:
        ms = models_done(freq)
        if not ms:
            continue
        nr = int(np.ceil(len(ms) / 4))
        fig, axes = plt.subplots(nr, 4, figsize=(15, 3.1 * nr), squeeze=False)
        for ax in axes.flat[len(ms):]:
            ax.axis("off")
        for ax, m in zip(axes.flat, ms):
            s = read_json(root(freq) / "final" / m / "final_summary.json")
            eps = plots.load_epochs([ROOT / d for d in s["run_dirs"]])
            for e in eps:
                ax.plot(e["epoch"], e["egitim_mse"], color="#999999", lw=0.8, alpha=0.7)
                ax.plot(e["epoch"], e["dogrulama_mse"], color=COLORS[m], lw=1.0)
                b = e.loc[e["dogrulama_r2_oos"].idxmax()]
                ax.plot(b["epoch"], b["dogrulama_mse"], "o", color=COLORS[m], ms=3)
            ax.set_title(f"{SHORT[m]} (L={s['ayarlar']['L']})", loc="left", fontsize=9)
            ax.tick_params(labelsize=7)
            ax.set_xlabel("epoch", fontsize=7)
        fig.suptitle(f"{FREQ_AD[freq]} log RV: eğitim (gri) ve doğrulama (renkli) hatası, her çizgi bir tohum",
                     x=0.01, ha="left", fontsize=12, fontweight="bold")
        fig.tight_layout(rect=(0, 0, 1, 0.95))
        save(fig, f"kayip_{freq}")

        har = _scaled_har(freq)
        fig, ax = plt.subplots(figsize=(10, 4.6))
        for m in ms:
            s = read_json(root(freq) / "final" / m / "final_summary.json")
            eps = plots.load_epochs([ROOT / d for d in s["run_dirs"]])
            M = pd.concat([e.set_index("epoch")["dogrulama_r2_oos"] for e in eps], axis=1)
            ax.plot(M.index, M.mean(axis=1) * 100, color=COLORS[m], lw=1.5, label=SHORT[m])
        for k, ls in (("har", "--"), ("har_piyasa", ":")):
            ax.axhline(har[k] * 100, color=COLORS[k], ls=ls, lw=1.2, label=f"{SHORT[k]} ({har[k] * 100:.1f})")
        ax.set_ylim(min(har.values()) * 100 - 12, max(har.values()) * 100 + 4)
        ax.set_xlabel("epoch")
        ax.set_ylabel("doğrulama R² (%)")
        ax.legend(frameon=False, fontsize=7, ncol=3, loc="lower right")
        ax.set_title(f"{FREQ_AD[freq]} log RV: epoch başına doğrulama R² (tohum ortalaması, ölçeklenmiş)", loc="left")
        fig.tight_layout()
        save(fig, f"ogrenme_r2_{freq}")
        nums.setdefault("har_r2_olcekli", {})[freq] = har


def _scaled_har(freq):
    use(freq)
    cfg = vd.load_cfg()
    df = vd.load_centered(cfg, "ham", "logrv", freq)
    part = vd.assign_parts(df.index, cfg)
    sd = df[part == "train"].std(ddof=0)
    val = df.index[part == "val"]
    out = {}
    for k, mk in (("har", False), ("har_piyasa", True)):
        p = vd.har_predictions(df, val, cfg, freq, mk)
        y, e = df.loc[val] / sd, (df.loc[val] - p) / sd
        out[k] = float(1 - (e ** 2).to_numpy().sum() / (y ** 2).to_numpy().sum())
    return out


# ---------- 2) doğrulama karşılaştırması + kararlılık + sentetik ----------
def table(t):
    v = t[(t.bolum == "dogrulama")]
    return pd.concat([v, lstm_rows().query("bolum == 'dogrulama'")], ignore_index=True)


def fig_compare(t, nums):
    v = table(t)
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.2), sharey=True)
    for ax, freq in zip(axes, FREQS):
        d = v[v.frekans == freq].set_index("model")
        order = ["har_piyasa", "lstm"] + [m for m in MODELS if m in d.index]
        d = d.reindex(order)
        vals = d["har_mse_degisim"] * 100
        ax.barh(range(len(order)), vals, color=[COLORS[m] for m in order])
        for k, (val, p) in enumerate(zip(vals, d["har_dm_p_iyi"])):
            if np.isnan(val):
                continue
            ax.text(val + (0.3 if val >= 0 else -0.3), k, f"{val:+.1f}{'*' if p < 0.05 else ''}", va="center",
                    ha="left" if val >= 0 else "right", fontsize=7.5)
        ax.axvline(0, color=plots.INK, lw=1)
        ax.set_yticks(range(len(order)))
        ax.set_yticklabels([SHORT[m] for m in order], fontsize=8)
        ax.set_title(FREQ_AD[freq], loc="left")
        ax.set_xlabel("MSE değişimi (%), HAR'a göre")
        lim = np.nanmax(np.abs(vals)) * 1.35
        ax.set_xlim(-lim, lim)
        ax.grid(axis="y", visible=False)
    fig.suptitle("Doğrulama 2016–2019: graf modelleri, HAR'a göre hata (negatif = HAR'dan iyi, * = DM p < 0,05)",
                 x=0.01, ha="left", fontsize=12, fontweight="bold")
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    save(fig, "karsilastirma_dogrulama")
    cols = ["frekans", "model", "r2", "har_mse_degisim", "har_dm_p_iyi", "har_iyi_sektor", "harp_mse_degisim",
            "harp_dm_p_iyi", "kararlilik", "kararli_kenar", "katki_orani"]
    nums["dogrulama"] = v[[c for c in cols if c in v]].to_dict(orient="records")


def fig_stability_synthetic(nums):
    rows = []
    for freq in FREQS:
        for m in models_done(freq):
            o = root(freq) / "final" / m / "etki_val" / "ozet.json"
            if not o.exists():
                continue
            s = read_json(o)
            row = {"frekans": freq, "model": m, "girf_kararlilik": s["kararlilik"]["spearman"],
                   "native_kararlilik": s.get("kararlilik_native", {}).get("spearman", np.nan),
                   "kararli_kenar": s["kararli_kenar"], "katki_orani": s["katki_saglayan_kenar"],
                   "native_ad": s.get("native_ad", "")}
            sy = root(freq) / "final" / m / "sentetik_ozet.json"
            if sy.exists():
                y = read_json(sy)
                row.update({"sentetik_girf_auroc": y["kenar_auroc"], "sentetik_native_auroc": y.get("native_kenar_auroc"),
                            "sentetik_native_auroc_ters": y.get("native_kenar_auroc_ters"),
                            "sentetik_isaret": y["isaret_dogrulugu"], "sentetik_r2": y["sentetik_r2"]})
            rows.append(row)
    st = pd.DataFrame(rows)
    nums["kararlilik_sentetik"] = st.to_dict(orient="records")
    if st.empty:
        return st
    w = st[st.frekans == "haftalik"].set_index("model").reindex([m for m in MODELS if m in set(st.model)])
    fig, axes = plt.subplots(1, 2, figsize=(13, 4.2))
    x = np.arange(len(w))
    axes[0].bar(x - 0.2, w["girf_kararlilik"], 0.4, color="#257de0", label="GIRF etki matrisi")
    axes[0].bar(x + 0.2, w["native_kararlilik"], 0.4, color="#f47230", label="öğrenilen ağ (modele özgü)")
    axes[0].axhline(0.80, color=plots.INK, ls="--", lw=1)
    axes[0].text(len(w) - 0.5, 0.81, "M1 cLSTM (LSTM) 0,80", fontsize=7, ha="right")
    axes[0].set_title("Haftalık: tohumlar arası kararlılık (Spearman)", loc="left", fontsize=10)
    axes[0].legend(frameon=False, fontsize=8)
    if "sentetik_girf_auroc" in w:
        axes[1].bar(x - 0.2, w["sentetik_girf_auroc"], 0.4, color="#257de0", label="GIRF")
        axes[1].bar(x + 0.2, w["sentetik_native_auroc"], 0.4, color="#f47230", label="öğrenilen ağ")
        axes[1].axhline(0.5, color=plots.INK, ls=":", lw=1)
        axes[1].axhline(0.99, color=plots.INK, ls="--", lw=1)
        axes[1].text(len(w) - 0.5, 0.965, "M1 cLSTM 0,99", fontsize=7, ha="right")
        axes[1].set_ylim(0.3, 1.05)
        axes[1].set_title("Sentetik veri: bilinen 98 kenarı bulma (kenar AUROC, 0,5 = rastgele)", loc="left", fontsize=10)
        axes[1].legend(frameon=False, fontsize=8)
    for ax in axes:
        ax.set_xticks(x)
        ax.set_xticklabels([SHORT[m] for m in w.index], rotation=45, ha="right", fontsize=8)
    fig.tight_layout()
    save(fig, "kararlilik_sentetik")
    return st


# ---------- 3) ağlar ----------
def stable_edges(freq, model, X=None):
    use(freq)
    icfg = experiment.load_lstm_config()["interpret"]
    models, data, _ = experiment.load_final_models(model, "deney", freq, stage="final")
    X = data.parts["val"].X if X is None else X
    Ep, Em, per = interpret.girf_ensemble(models, X, icfg["shock"])
    per_mag = [(np.abs(a) + np.abs(b)) / 2 for a, b in per]
    share = interpret.selection_share(per_mag, icfg["top_share"])
    return (Ep - Em) / 2, share >= icfg["stable_share"], data, models


def fig_networks(t, nums):
    v = t[t.bolum == "dogrulama"]
    out = {}
    for freq in FREQS:
        d = v[(v.frekans == freq) & v.model.isin(MODELS)].sort_values("har_mse_degisim")
        top = list(d["model"].head(2))
        out[freq] = {}
        for m in top:
            eff, keep, data, models = stable_edges(freq, m)
            sec = data.sectors
            edges = g17.top_edges(eff, keep, sec)
            st = g17.within_group_stats(edges, sec)
            nat = pd.read_csv(root(freq) / "final" / m / "etki_val" / "native.csv", index_col=0).to_numpy() \
                if (root(freq) / "final" / m / "etki_val" / "native.csv").exists() else None
            nat_edges = g17.top_edges(nat, np.ones_like(nat, dtype=bool), sec) if nat is not None else []
            out[freq][m] = {"girf_kenar": [{"etkileyen": j, "etkilenen": i, "etki": w} for j, i, w in edges],
                            "girf_grup": st, "n_kararli": int(keep.sum()),
                            "native_kenar": [{"etkileyen": j, "etkilenen": i, "agirlik": w} for j, i, w in nat_edges],
                            "native_grup": g17.within_group_stats(nat_edges, sec) if nat_edges else None}
            if edges:
                g17.draw_group_network(edges, f"{SHORT[m]} · {FREQ_AD[freq]} log RV: en güçlü {len(edges)} kararlı etki "
                                              "(GIRF, doğrulama)", f"ag_girf_{freq}_{m}")
            if nat_edges:
                g17.draw_group_network(nat_edges, f"{SHORT[m]} · {FREQ_AD[freq]}: modelin öğrendiği ağ, en güçlü "
                                                  f"{len(nat_edges)} kenar", f"ag_ogrenilen_{freq}_{m}",
                                       subtitle="Öğrenilen bitişiklik matrisi (3 tohum ortalaması). Ok: etkileyen → "
                                                "etkilenen. Bu ağırlıklar negatif olamaz; etkinin yönünü GIRF verir.")
    nums["aglar"] = out


# ---------- 4) kriz dönemleri (haftalık) ----------
def fig_crisis(t, nums):
    freq = "haftalik"
    v = pd.concat([t[t.frekans == freq], lstm_rows().query("frekans == @freq")], ignore_index=True)
    bols = ["test", "kriz_donemleri"] + CRISIS_SHOW
    ms = ["har_piyasa", "lstm"] + models_done(freq)
    fig, ax = plt.subplots(figsize=(14, 4.6))
    wbar = 0.85 / len(ms)
    for k, m in enumerate(ms):
        vals = []
        for b in bols:
            r = v[(v.bolum == b) & (v.model == m)]
            vals.append(float(r["har_mse_degisim"].iloc[0]) * 100 if len(r) else np.nan)
        ax.bar(np.arange(len(bols)) + (k - len(ms) / 2 + 0.5) * wbar, vals, width=wbar, color=COLORS[m], label=SHORT[m])
    ax.axhline(0, color=plots.INK, lw=1)
    ns = [int(v[(v.bolum == b) & (v.model == "har_piyasa")]["n"].iloc[0]) for b in bols]
    ax.set_xticks(range(len(bols)))
    ax.set_xticklabels([f"{CRISIS_AD[b]}\n(n={n} hafta)" for b, n in zip(bols, ns)], fontsize=8)
    ax.set_ylabel("MSE değişimi (%), HAR'a göre")
    ax.legend(frameon=False, fontsize=7, ncol=7, loc="upper center", bbox_to_anchor=(0.5, -0.14))
    ax.set_title("Haftalık graf modelleri kriz dönemlerinde: HAR'a göre hata (negatif = HAR'dan iyi)", loc="left")
    fig.tight_layout()
    save(fig, "kriz_performans")
    nums["kriz"] = v[v.bolum.isin(bols + ["tarife_2025"])][["bolum", "model", "n", "r2", "har_mse_degisim",
                                                           "har_dm_p_iyi", "har_iyi_sektor", "harp_mse_degisim",
                                                           "harp_dm_p_iyi"]].to_dict(orient="records")

    # zaman serisi + yakın çekim: doğrulamada en iyi graf modeli
    d = t[(t.frekans == freq) & (t.bolum == "dogrulama") & t.model.isin(MODELS)].sort_values("har_mse_degisim")
    best = d["model"].iloc[0]
    use(freq)
    cfg = vd.load_cfg()
    df = vd.load_centered(cfg, "ham", "logrv", freq)
    mu = vd.load_series(cfg, "ham", "logrv", freq)[vd.assign_parts(df.index, cfg) == "train"].mean()
    test = df.index[vd.assign_parts(df.index, cfg) == "test"]
    preds = {"har": vd.har_predictions(df, test, cfg, freq, False), "har_piyasa": vd.har_predictions(df, test, cfg, freq, True),
             best: pd.read_csv(root(freq) / "final" / best / "final_test_predictions.csv", index_col="Date",
                               parse_dates=True).reindex(test)[df.columns]}
    lvl = lambda x: (x + mu).mean(axis=1)
    y = df.loc[test]
    sty = {"har": dict(color="#8a8a8a", ls="--"), "har_piyasa": dict(color=COLORS["har_piyasa"]), best: dict(color=COLORS[best])}
    fig, axes = plt.subplots(1, 3, figsize=(13, 3.6))
    for ax, k in zip(axes, CRISIS_SHOW):
        a, b, _ = vd.CRISES[k]
        lo, hi = pd.Timestamp(a) - pd.Timedelta(weeks=8), pd.Timestamp(b) + pd.Timedelta(weeks=8)
        w = test[(test >= lo) & (test <= hi)]
        ax.axvspan(pd.Timestamp(a), pd.Timestamp(b), color="#f4a261", alpha=0.18)
        ax.plot(w, lvl(y.loc[w]), color=plots.INK, lw=1.5, marker="o", ms=2.5, label="gerçekleşen")
        for m in ["har", "har_piyasa", best]:
            ax.plot(w, lvl(preds[m].loc[w]), lw=1.2, label=SHORT[m], **sty[m])
        ax.set_title(CRISIS_AD[k], loc="left", fontsize=10)
        ax.tick_params(axis="x", labelsize=7, rotation=30)
    axes[0].set_ylabel("ortalama log RV")
    axes[0].legend(frameon=False, fontsize=7)
    fig.suptitle(f"Kriz dönemlerine yakından bakış (haftalık; doğrulamada en iyi graf modeli: {SHORT[best]})",
                 x=0.01, ha="left", fontsize=12, fontweight="bold")
    fig.tight_layout(rect=(0, 0, 1, 0.92))
    save(fig, "kriz_yakin")
    nums["kriz_en_iyi_model"] = best


def main():
    plots.FIG_DIR = GBASE / "figures"
    vd.report()                                                            # karsilastirma.csv güncel olsun
    t = pd.read_csv(GBASE / "karsilastirma.csv")
    nums = {"ayrim": vd.SPLIT, "krizler": vd.CRISES, "modeller": {m: SHORT[m] for m in MODELS}}
    fig_training(nums)
    print("eğitim eğrileri tamam", flush=True)
    fig_compare(t, nums)
    fig_stability_synthetic(nums)
    fig_networks(t, nums)
    print("ağlar tamam", flush=True)
    fig_crisis(t, nums)
    write_json(GBASE / "rapor_sayilar.json", nums)
    print(f"Bitti: {GBASE / 'figures' / SUB}", flush=True)


if __name__ == "__main__":
    main()
