"""Transformer analizinin grafikleri: out/ → grafikler/*.png. Aşama 1 (birleştirilmiş) ve 3 çalışmış olmalı."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402

HERE = Path(__file__).resolve().parent
OUT, FIG = HERE / "out", HERE / "grafikler"
FIG.mkdir(exist_ok=True)
C1, C2 = "#257de0", "#f47230"
TEXT, TEXT2, GRID, NEUTRAL = "#191919", "#666666", "#e6e6e6", "#9a9a9a"
SEQ = LinearSegmentedColormap.from_list("mavi", ["#f4f8fe", "#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd",
                                                 "#1757ac", "#0e3d7e"])
plt.rcParams.update({
    "figure.facecolor": "white", "axes.facecolor": "white", "savefig.facecolor": "white", "axes.edgecolor": GRID,
    "axes.labelcolor": TEXT2, "axes.titlecolor": TEXT, "xtick.color": TEXT2, "ytick.color": TEXT2, "text.color": TEXT,
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8,
    "font.size": 10, "axes.titlesize": 11, "figure.titlesize": 13, "figure.dpi": 150})
AD = {"iT": "iTransformer", "iT-oz": "iTransformer, dikkat yalnızca kendine", "PatchTST": "PatchTST"}
KUR = {"tek": "tek başına", "M2": "M2 üstüne"}

# 1. Test, h = 1: M2'ye göre QLIKE değişimi
t = pd.read_csv(OUT / "asama1_sonuc.csv")
fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.6), sharex=True)
for ax, (p, title) in zip(axes, {"12grup": "12 grup", "49sektor": "49 sektör"}.items()):
    g = t[(t.panel == p) & (t.h == 1) & (t.bolum == "test")].set_index("model")
    items = [("HAR (M1)", g.loc["M1", "oran_M2"], g.loc["M1", "p_vs_M2"], NEUTRAL)]
    for kur in ("tek", "M2"):
        for tur in ("iT", "iT-oz", "PatchTST"):
            n = f"{tur}|{kur}"
            items.append((f"{AD[tur]}, {KUR[kur]}", g.loc[n, "oran_M2"], g.loc[n, "p_vs_M2"], C1 if tur == "iT" else C2))
    y = np.arange(len(items))[::-1]
    v = np.array([x[1] - 1 for x in items]) * 100
    ax.barh(y, v, 0.55, color=[x[3] for x in items])
    for yi, vi, it in zip(y, v, items):
        ax.text(max(vi, 0) + 0.15, yi, f"{vi:+.2f}%" + ("" if np.isnan(it[2]) else f"  (p {it[2]:.3f})"),
                va="center", fontsize=8.5)
    ax.axvline(0, color=TEXT2, lw=1)
    ax.set_yticks(y, [x[0] for x in items], fontsize=9)
    ax.tick_params(axis="y", length=0)
    ax.grid(axis="y", visible=False)
    ax.set_title(title, loc="left")
for ax in axes:
    ax.set_xlim(-7, 12)
fig.supxlabel("Test 2019–2026, 1 hafta sonrası: HAR + ortak oynaklık (M2) çıtasına göre QLIKE değişimi, %",
              fontsize=10, color=TEXT2)
fig.suptitle("Transformer modelleri ve M2 çıtası", x=0.01, ha="left")
fig.text(0.01, -0.04, "Negatif = daha az hata. p: M2'ye karşı tek yönlü Diebold–Mariano. Mavi: iTransformer (sektörler "
         "arası dikkat), turuncu: sektörler arası bilgisi olmayan kontroller, gri: HAR.", fontsize=8.5, color=TEXT2)
fig.tight_layout()
fig.savefig(FIG / "01_transformer_test.png", bbox_inches="tight")
plt.close(fig)
print("  01_transformer_test.png")

# 2. 12 grup dikkat ısı haritası
A = pd.read_csv(OUT / "asama3_dikkat_12grup.csv", index_col=0)
M = A.to_numpy().copy()
np.fill_diagonal(M, np.nan)
fig, ax = plt.subplots(figsize=(7.6, 6.4))
im = ax.imshow(M, cmap=SEQ)
ax.set_xticks(range(len(A)), A.columns, rotation=60, ha="right", fontsize=8.5)
ax.set_yticks(range(len(A)), A.index, fontsize=8.5)
ax.grid(False)
ax.set_xlabel("dikkat edilen (j)")
ax.set_ylabel("dikkat eden (i)")
cb = fig.colorbar(im, ax=ax, shrink=0.8)
cb.set_label("ortalama dikkat ağırlığı (test, 5 tohum)", color=TEXT2)
ax.set_title("iTransformer (M2 üstüne) dikkat tablosu, 12 grup\nAğırlıklar neredeyse eşit (1/13 ≈ 0,077): model herkese yaklaşık aynı dikkati veriyor", loc="left", fontsize=10)
fig.tight_layout()
fig.savefig(FIG / "02_dikkat_12grup.png", bbox_inches="tight")
plt.close(fig)
print("  02_dikkat_12grup.png")
