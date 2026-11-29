"""Blok graf analizinin grafiği: out/ → grafikler/01_blok_graf_test.png. Aşama 1 ve 2 çalışmış olmalı."""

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

a1 = pd.read_csv(OUT / "asama1_ghar_blok.csv")
a2 = pd.read_csv(OUT / "asama2_gnnhar_blok.csv")
fig, axes = plt.subplots(1, 2, figsize=(12, 4.2), sharex=True)
for ax, h in zip(axes, (1, 4)):
    g1 = a1[(a1.h == h) & (a1.kayip == "qlike") & (a1.bolum == "test")].set_index("model")
    g2 = a2[(a2.h == h) & (a2.kayip == "qlike") & (a2.bolum == "test")].set_index("model")
    items = [("Doğrusal GHAR, elle kurulmuş gruplar", g1.loc["GHAR-blok_el", "oran_M2"], g1.loc["GHAR-blok_el", "p_vs_M2"], C1),
             ("Doğrusal GHAR, veriden kümeler", g1.loc["GHAR-blok_veri", "oran_M2"], g1.loc["GHAR-blok_veri", "p_vs_M2"], C1),
             ("GNNHAR, elle kurulmuş gruplar", g2.loc["GNNHAR-blok_el", "oran_M2"], g2.loc["GNNHAR-blok_el", "p_vs_M2"], C1),
             ("GNNHAR, veriden kümeler", g2.loc["GNNHAR-blok_veri", "oran_M2"], g2.loc["GNNHAR-blok_veri", "p_vs_M2"], C1),
             ("GNNHAR, tam graf (grup yok, karşılaştırma)", g2.loc["GNNHAR-tam", "oran_M2"], g2.loc["GNNHAR-tam", "p_vs_M2"], C2)]
    y = np.arange(len(items))[::-1]
    v = np.array([x[1] - 1 for x in items]) * 100
    ax.barh(y, v, 0.55, color=[x[3] for x in items])
    for yi, vi, it in zip(y, v, items):
        ax.text(max(vi, 0) + 0.05, yi, f"{vi:+.2f}%  (p {it[2]:.3f})", va="center", fontsize=8.5)
    ax.axvline(0, color=TEXT2, lw=1)
    ax.set_yticks(y, [x[0] for x in items], fontsize=9)
    ax.tick_params(axis="y", length=0)
    ax.grid(axis="y", visible=False)
    ax.set_xlim(-1.5, 4.2)
    ax.set_title(f"{'1 hafta' if h == 1 else '4 hafta'} sonrası", loc="left")
fig.supxlabel("Test 2019–2026: HAR + ortak oynaklık (M2) çıtasına göre QLIKE değişimi, % (QLIKE ile eğitim)",
              fontsize=10, color=TEXT2)
fig.suptitle("49 sektör: grup bilgisi, grupsuz tam graftan ve rastgele gruplardan anlamlı biçimde iyi değil", x=0.01, ha="left")
fig.text(0.01, -0.04, "Negatif = daha az hata. p: M2'ye karşı tek yönlü Diebold–Mariano. Mavi: blok graf, turuncu: "
         "bütün sektörlere bağlı tam graf (doğrusal olmayan ortak faktör).", fontsize=8.5, color=TEXT2)
fig.tight_layout()
fig.savefig(FIG / "01_blok_graf_test.png", bbox_inches="tight")
print("  01_blok_graf_test.png")
