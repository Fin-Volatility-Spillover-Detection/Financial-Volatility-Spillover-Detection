"""Aynı hafta yayılma analizinin grafikleri: out/ → grafikler/*.png. Aşama 0–5 çalışmış olmalı."""

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

HERE = Path(__file__).resolve().parent
OUT, FIG = HERE / "out", HERE / "grafikler"
FIG.mkdir(exist_ok=True)
C1, C2 = "#257de0", "#f47230"
TEXT, TEXT2, GRID, NEUTRAL = "#191919", "#666666", "#e6e6e6", "#9a9a9a"
plt.rcParams.update({
    "figure.facecolor": "white", "axes.facecolor": "white", "savefig.facecolor": "white", "axes.edgecolor": GRID,
    "axes.labelcolor": TEXT2, "axes.titlecolor": TEXT, "xtick.color": TEXT2, "ytick.color": TEXT2, "text.color": TEXT,
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8,
    "font.size": 10, "axes.titlesize": 11, "figure.titlesize": 13, "figure.dpi": 150})


def save(fig, name):
    fig.savefig(FIG / name, bbox_inches="tight")
    plt.close(fig)
    print(f"  {name}")


# 1. Yapı testi (test dönemi): C1'e göre hata değişimi
a3 = pd.read_csv(OUT / "asama3_yapi_testi.csv")
a4 = pd.read_csv(OUT / "asama4_gnn.csv")
a5 = pd.read_csv(OUT / "asama5_ek_grup_faktoru.csv")
fig, axes = plt.subplots(1, 2, figsize=(12, 4.8), sharex=True)
for ax, (p, title) in zip(axes, {"12grup": "12 grup", "49sektor": "49 sektör"}.items()):
    s3 = a3[(a3.panel == p) & (a3.bolum == "test")].set_index("model")
    s4 = a4[(a4.panel == p) & (a4.bolum == "test")].set_index("model")
    items = [
        ("Doğrusal: + LiNGAM ebeveynleri", s3.loc["C2 (LiNGAM ebeveyn)", "oran_C1"], s3.loc["C2 (LiNGAM ebeveyn)", "p_vs_C1"], C1),
        ("Doğrusal: + LiNGAM çocukları (ters yön)", s3.loc["C2r (LiNGAM çocuk)", "oran_C1"], s3.loc["C2r (LiNGAM çocuk)", "p_vs_C1"], C1),
        ("Doğrusal: + yönsüz komşular", s3.loc["C4 (yönsüz komşu)", "oran_C1"], s3.loc["C4 (yönsüz komşu)", "p_vs_C1"], C1),
        ("Doğrusal: + bütün sektörler", s3.loc["C5 (bütün sektörler)", "oran_C1"], s3.loc["C5 (bütün sektörler)", "p_vs_C1"], NEUTRAL),
        ("GNN: LiNGAM grafı", s4.loc["GNN LiNGAM ebeveyn", "oran_C1"], s4.loc["GNN LiNGAM ebeveyn", "p_vs_C1"], C1),
        ("GNN: yönsüz komşu grafı", s4.loc["GNN yönsüz komşu", "oran_C1"], s4.loc["GNN yönsüz komşu", "p_vs_C1"], C1),
        ("GNN: tam graf (ortalama)", s4.loc["GNN tam graf", "oran_C1"], s4.loc["GNN tam graf", "p_vs_C1"], NEUTRAL),
    ]
    if p == "49sektor":
        s5 = a5[a5.bolum == "test"].set_index("model")
        items.append(("Grup ortalaması (sonradan kontrol)", s5.loc["C1g (C1 + grup ortalaması)", "oran_C1"],
                      s5.loc["C1g (C1 + grup ortalaması)", "p_vs_C1"], C2))
        items.append(("Grup ortalaması + LiNGAM ebeveynleri", s5.loc["C2g (C1g + ebeveyn)", "oran_C1"],
                      s5.loc["C2g (C1g + ebeveyn)", "p_vs_C1"], C2))
    else:
        items += [("", np.nan, np.nan, NEUTRAL)] * 2
    y = np.arange(len(items))[::-1]
    vals = np.array([v - 1 for _, v, _, _ in items]) * 100
    ax.barh(y, np.nan_to_num(vals), height=0.55, color=[c for *_, c in items])
    for yi, v, (_, _, pv, _) in zip(y, vals, items):
        if np.isnan(v):
            continue
        lab = f"{v:+.2f}%  (p {pv:.3f})"
        ax.text(max(v, 0) + 0.05, yi, lab, va="center", ha="left", fontsize=8.5)
    ax.axvline(0, color=TEXT2, lw=1)
    ax.set_yticks(y, [n for n, *_ in items], fontsize=9)
    ax.tick_params(axis="y", length=0)
    ax.set_title(title, loc="left")
    ax.set_xlim(-1.6, 2.0)
    ax.grid(axis="y", visible=False)
fig.suptitle("Aynı hafta yapı testi: graflar ortak ve grup ortalamasının ötesine geçmiyor", x=0.01, ha="left")
fig.supxlabel("Test 2019–2026: çıtaya (piyasa + bütün sektörlerin ortalaması, aynı hafta) göre hata değişimi, %",
              fontsize=10, color=TEXT2)
fig.text(0.01, -0.03, "Negatif = daha az hata. p: çıtaya karşı tek yönlü Diebold–Mariano. Mavi: graf, gri: grafsız "
         "karşılaştırma, turuncu: aynı gruptaki sektörlerin ortalaması.", fontsize=8.5, color=TEXT2)
fig.tight_layout()
save(fig, "01_yapi_testi.png")

# 2. Yönsüz ağın kararlılığı
a1 = pd.read_csv(OUT / "asama1_yonsuz_ag.csv")
fig, ax = plt.subplots(figsize=(9, 3.8))
lab = [f"{'12 grup' if r.panel == '12grup' else '49 sektör'} · {r.varyant}" for r in a1.itertuples()]
y = np.arange(len(a1))[::-1]
ax.barh(y + 0.17, a1.spearman_yarilar, 0.32, color=C1, label="1985–98 ile 1999–2012")
ax.barh(y - 0.17, a1.spearman_egitim_vs_sonra, 0.32, color=C2, label="1985–2012 ile 2013–2026")
for yi, a, b in zip(y, a1.spearman_yarilar, a1.spearman_egitim_vs_sonra):
    ax.text(a + 0.01, yi + 0.17, f"{a:.2f}", va="center", fontsize=8.5)
    ax.text(b + 0.01, yi - 0.17, f"{b:.2f}", va="center", fontsize=8.5)
ax.axvline(0.5, color=TEXT, lw=1, ls="--")
ax.text(0.505, y[0] + 0.55, "önceden belirlenen eşik 0,5", fontsize=8.5, color=TEXT2)
ax.set_yticks(y, lab, fontsize=9)
ax.set_xlim(0, 0.75)
ax.set_xlabel("Kısmi korelasyonların iki dönem arasındaki Spearman uyumu")
ax.grid(axis="y", visible=False)
ax.legend(loc="lower right", frameon=False, fontsize=9)
ax.set_title("Aynı hafta ağı dönemden döneme tutmuyor", loc="left")
save(fig, "02_yonsuz_ag_kararliligi.png")

# 3. Yön: güvenli yön sayısı (12 grup, 35 kenar)
log = (HERE / "loglar" / "asama2_12grup.log").read_text()
cnt = {}
for line in log.splitlines():
    if "güvenli yön:" in line:
        k = line.split("güvenli yön:")[0].strip()
        cnt[k] = int(line.split(":")[-1].split("/")[0])
names = {"LiNGAM [train]": "LiNGAM, 1985–2012", "LiNGAM [yari1]": "LiNGAM, 1985–1998", "LiNGAM [yari2]": "LiNGAM, 1999–2012",
         "Rigobon [ADS ≤ −1]": "Rigobon, ADS rejimi", "Rigobon [oynaklık (MKT_{t−1} > %75)]": "Rigobon, oynaklık rejimi"}
fig, ax = plt.subplots(figsize=(8, 3.2))
ks = [k for k in names if k in cnt]
y = np.arange(len(ks))[::-1]
ax.barh(y, [cnt[k] for k in ks], 0.55, color=[C1 if k.startswith("LiNGAM") else C2 for k in ks])
for yi, k in zip(y, ks):
    ax.text(cnt[k] + 0.3, yi, f"{cnt[k]} / 35", va="center", fontsize=9)
ax.set_yticks(y, [names[k] for k in ks], fontsize=9)
ax.set_xlim(0, 35)
ax.set_xlabel("Yönü önyüklemede ≥ %80 aynı çıkan kenar sayısı (12 grup, 35 anlamlı kenar)")
ax.grid(axis="y", visible=False)
ax.set_title("Aynı haftanın yönü güvenilir biçimde bulunamıyor", loc="left")
save(fig, "03_yon_guvenli_kenar.png")
