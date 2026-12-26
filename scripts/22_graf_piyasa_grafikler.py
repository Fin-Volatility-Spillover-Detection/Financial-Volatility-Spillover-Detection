"""Adım 22: piyasa düğümü deneyinin rapor grafikleri (results/graf_piyasa → figures/rapor). Eğitim yapmaz."""
import json, sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from sektorgraf.dl import plots  # noqa: E402
B = ROOT / "results" / "graf_piyasa"
plots.FIG_DIR = B / "figures"
BASES = ["gts", "gatgru", "tgat", "stemgnn"]
AD = {"gts": "GTS", "gatgru": "GAT + GRU", "tgat": "Temporal GAT", "stemgnn": "StemGNN"}
FR = {"haftalik": "Haftalık", "2haftalik": "2 haftalık"}
t = pd.read_csv(B / "karsilastirma.csv")
v = t[t.bolum == "dogrulama"].set_index(["frekans", "model"])
fig, axes = plt.subplots(1, 2, figsize=(13, 4))
for ax, f in zip(axes, FR):
    x = np.arange(len(BASES))
    for k, (suf, lab, col) in enumerate([("_p", "piyasa düğümlü", "#257de0"), ("", "düğümsüz", "#9aa5b1")]):
        for j, (met, hatch) in enumerate([("har_mse_degisim", None), ("harp_mse_degisim", "//")]):
            vals = [v.loc[(f, b + suf), met] * 100 for b in BASES]
            ax.bar(x + (k * 2 + j - 1.5) * 0.2, vals, 0.2, color=col, hatch=hatch, edgecolor="white",
                   label=f"{lab}, {'HAR' if j == 0 else 'HAR + piyasa'}'a göre")
    hp = v.loc[(f, "har_piyasa"), "har_mse_degisim"] * 100
    ax.axhline(hp, color="#b8860b", ls=":", lw=1.2)
    ax.axhline(0, color="k", lw=1)
    ax.set_xticks(x); ax.set_xticklabels([AD[b] for b in BASES])
    ax.set_title(f"{FR[f]} (noktalı: HAR + piyasa'nın HAR'a göre kazancı)", loc="left", fontsize=10)
    ax.set_ylabel("MSE değişimi (%)")
axes[0].legend(frameon=False, fontsize=7, loc="lower left")
fig.suptitle("Doğrulama 2016–2019: piyasa düğümlü ve düğümsüz sürümler (10 tohum)", x=0.01, ha="left", fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.92)); plots.save(fig, "karsilastirma_dogrulama", "rapor")
rows = []
for f in FR:
    for b in BASES:
        for suf in ("_p", ""):
            d = B / f"ham_logrv_{f}" / "final" / (b + suf)
            o = json.load(open(d / "etki_val" / "ozet.json"))
            r = {"frekans": f, "model": b + suf, "girf_kar": o["kararlilik"]["spearman"],
                 "ag_kar": o.get("kararlilik_native", {}).get("spearman"), "kararli": o["kararli_kenar"],
                 "katki": o["katki_saglayan_kenar"]}
            s = d / "sentetik_ozet.json"
            if s.exists():
                s = json.load(open(s)); r.update(syn_girf=s["kenar_auroc"], syn_ag=s.get("native_kenar_auroc"))
            rows.append(r)
st = pd.DataFrame(rows)
w = st[(st.frekans == "haftalik") & st.model.str.endswith("_p")].set_index("model")
fig, axes = plt.subplots(1, 2, figsize=(12, 3.6)); x = np.arange(len(w))
axes[0].bar(x - .2, w.girf_kar, .4, color="#257de0", label="GIRF"); axes[0].bar(x + .2, w.ag_kar, .4, color="#f47230", label="öğrenilen ağ")
axes[0].set_title("Haftalık: tohumlar arası kararlılık (10 tohum)", loc="left", fontsize=10)
axes[1].bar(x - .2, w.syn_girf, .4, color="#257de0", label="GIRF"); axes[1].bar(x + .2, w.syn_ag, .4, color="#f47230", label="öğrenilen ağ")
axes[1].axhline(.5, color="k", ls=":"); axes[1].set_ylim(.3, 1.02)
axes[1].set_title("Sentetik veri: bilinen ağı bulma (AUROC, 0,5 = rastgele)", loc="left", fontsize=10)
for ax in axes:
    ax.set_xticks(x); ax.set_xticklabels([AD[m[:-2]] for m in w.index]); ax.legend(frameon=False, fontsize=8)
fig.tight_layout(); plots.save(fig, "kararlilik_sentetik", "rapor")
k = t[(t.frekans == "haftalik") & t.model.isin([b + "_p" for b in BASES] + ["har_piyasa"])]
bols = ["test", "kriz_donemleri", "covid_2020", "faiz_2022", "svb_2023"]
names = {"test": "Bütün test", "kriz_donemleri": "Kriz haftaları", "covid_2020": "Covid 2020", "faiz_2022": "Faiz 2022", "svb_2023": "SVB 2023"}
fig, ax = plt.subplots(figsize=(12, 3.8)); ms = ["har_piyasa"] + [b + "_p" for b in BASES]
cols = ["#b8860b", "#257de0", "#00b894", "#9b59b6", "#f47230"]
for i, m in enumerate(ms):
    vals = [float(k[(k.bolum == b) & (k.model == m)].har_mse_degisim.iloc[0]) * 100 for b in bols]
    ax.bar(np.arange(len(bols)) + (i - 2) * .16, vals, .16, color=cols[i], label="HAR + piyasa" if m == "har_piyasa" else AD[m[:-2]])
ax.axhline(0, color="k", lw=1); ax.set_xticks(range(len(bols))); ax.set_xticklabels([names[b] for b in bols])
ax.set_ylabel("MSE değişimi (%), HAR'a göre"); ax.legend(frameon=False, fontsize=8, ncol=5)
ax.set_title("Haftalık, piyasa düğümlü modeller: test ve kriz dönemleri (negatif = HAR'dan iyi)", loc="left")
fig.tight_layout(); plots.save(fig, "kriz_performans", "rapor")
st.to_csv(B / "kararlilik_sentetik.csv", index=False, float_format="%.4g")
pd.set_option("display.width", 220)
print(st.round(3).to_string(index=False))
vv = t[t.bolum == "dogrulama"][["frekans", "model", "r2", "har_mse_degisim", "har_dm_p_iyi", "harp_mse_degisim", "harp_dm_p_iyi"]]
print(vv[~vv.model.isin(["egitim_ort"])].round(4).to_string(index=False))
