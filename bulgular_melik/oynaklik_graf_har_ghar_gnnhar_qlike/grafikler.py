"""Graf-HAR analizinin grafikleri: out/ → grafikler/*.png. Aşama 0–4 (ve varsa 5) çalışmış olmalı."""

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
PANELS = {"12grup": "12 grup", "49sektor": "49 sektör"}


def save(fig, name):
    fig.savefig(FIG / name, bbox_inches="tight")
    plt.close(fig)
    print(f"  {name}")


def pct(v):
    return f"{(v - 1) * 100:+.1f}%"


# 1. Makale kurulumu vs bizim çıta (h=1, QLIKE eğitimi, test; HAR'a göre hata değişimi)
g2 = pd.read_csv(OUT / "asama2_ghar.csv")
s8 = pd.read_csv(OUT / "asama4_tam_graf.csv")
fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.4), sharex=True)
for ax, (p, title) in zip(axes, PANELS.items()):
    gh = g2[(g2.panel == p) & (g2.h == 1) & (g2.kayip == "qlike") & (g2.bolum == "test")].set_index("model")
    s = s8[s8.panel == p].set_index("model")
    sel = [m for m in s.index if m.startswith("GNNHAR-") and "tam graf" not in m and "ortak ile" in m][0]
    gname = sel.split("GNNHAR-")[1].split(" (")[0]
    items = [
        ("HAR + ortak oynaklık (M2, bizim çıta)", gh.loc["M2", "oran_M1"], C2),
        ("GHAR-glasso, ortaksız (Makale 2 gibi)", gh.loc["GHAR-glasso (ortaksız)", "oran_M1"], C1),
        (f"GNNHAR-{gname}, ortaksız (Makale 2 gibi)", s.loc[f"GNNHAR-{gname} (ortaksız)", "oran_M1"], C1),
        (f"GNNHAR-{gname}, ortak ile", s.loc[f"GNNHAR-{gname} (ortak ile)", "oran_M1"], C1),
        ("GNNHAR-tam graf, ortaksız (yalnızca ortalama)", s.loc["GNNHAR-tam graf (ortaksız)", "oran_M1"], NEUTRAL),
        ("GNNHAR-tam graf, ortak ile", s.loc["GNNHAR-tam graf (ortak ile)", "oran_M1"], NEUTRAL)]
    y = np.arange(len(items))[::-1]
    vals = [v - 1 for _, v, _ in items]
    ax.barh(y, vals, height=0.55, color=[c for *_, c in items])
    for yi, v in zip(y, vals):
        ax.text(v - 0.002, yi, f"{v * 100:+.1f}%", va="center", ha="right", fontsize=9)
    ax.axvline(0, color=TEXT2, lw=1)
    ax.set_yticks(y, [n for n, *_ in items] if ax is axes[0] else [""] * len(items), fontsize=9)
    ax.set_title(title, loc="left")
    ax.grid(axis="y", visible=False)
    ax.xaxis.set_major_formatter(lambda v, _: f"{v * 100:.0f}%")
axes[0].set_xlim(-0.11, 0.01)
fig.suptitle("Test 2019–2026, h = 1 hafta, QLIKE: HAR'a göre hata değişimi (negatif = daha iyi)", x=0.01, ha="left", y=1.02)
fig.text(0.01, -0.05, "Turuncu: yalnızca ortak oynaklık eklemek. Mavi: makalelerin graf modelleri. Gri: belirli bağlantı "
         "içermeyen 'tam graf' (her düğüme diğerlerinin ortalaması). Graf kazancı, ortak oynaklık kazancıyla aynı büyüklükte.",
         color=TEXT2, fontsize=8.5)
save(fig, "01_makale_kurulumu_vs_bizim_cita.png")

# 2. Plasebo: gerçek graf vs düğüm etiketleri karıştırılmış graflar (test, h=1, QLIKE eğitimi)
pl2 = pd.read_csv(OUT / "asama2_ghar_plasebo.csv")
g3 = pd.read_csv(OUT / "asama3_gnnhar.csv")
fig, axes = plt.subplots(1, 2, figsize=(11, 4), sharey=False)
for ax, (p, title) in zip(axes, PANELS.items()):
    d = pl2[(pl2.panel == p) & (pl2.h == 1) & (pl2.kayip == "qlike") & (pl2.bolum == "test")]
    labels = [f"GHAR-{g}" for g in d.graf]
    real = list(d.gercek_kazanc)
    pm, p95 = list(d.plasebo_ort), list(d.plasebo_95)
    pp = list(d.plasebo_p)
    q = g3[(g3.panel == p) & (g3.h == 1) & (g3.kayip == "qlike") & (g3.bolum == "test") & (g3.model == "PLASEBO")].iloc[0]
    labels.append(f"GNNHAR-{q.graf} (seçilen)")
    real.append(q.gercek_kazanc_tohum0); pm.append(q.plasebo_ort); p95.append(q.plasebo_95); pp.append(q.plasebo_p)
    x = np.arange(len(labels))
    ax.scatter(x, np.array(pm) * 100, s=60, color=NEUTRAL, label="plasebo ortalaması", zorder=3)
    ax.vlines(x, np.array(pm) * 100, np.array(p95) * 100, color=NEUTRAL, lw=2)
    ax.scatter(x, np.array(real) * 100, s=70, color=C1, marker="D", label="gerçek graf", zorder=4)
    for xi, r, pv in zip(x, real, pp):
        ax.text(xi + 0.12, r * 100, f"p={pv:.2f}", fontsize=8, va="center")
    ax.axhline(0, color=TEXT2, lw=1)
    ax.set_xticks(x, labels, rotation=35, ha="right", fontsize=8.5)
    ax.set_title(title, loc="left")
    ax.set_ylabel("M2'ye göre kazanç (%)" if ax is axes[0] else "")
    ax.grid(axis="x", visible=False)
h_, l_ = axes[0].get_legend_handles_labels()
fig.legend(h_, l_, loc="upper left", bbox_to_anchor=(0.01, 1.03), ncol=2, frameon=False, fontsize=8.5)
fig.suptitle("Test, h = 1, QLIKE: gerçek graf, düğümleri karıştırılmış graflardan iyi mi? (gri çizgi: plasebo ort. → %95)",
             x=0.01, ha="left", y=1.09)
save(fig, "02_plasebo_graflar.png")

# 3. Sakin / çalkantılı (QLIKE eğitimi)
rj = pd.read_csv(OUT / "asama4_rejim.csv")
REG = ["sakin (%90)", "çalkantılı (%10)", "ADS ≤ −1 (o gün bilinen)"]
fig, axes = plt.subplots(1, 2, figsize=(11, 3.8), sharey=True)
for ax, (p, title) in zip(axes, PANELS.items()):
    d = rj[(rj.panel == p) & (rj.kayip == "qlike")]
    sel = [m for m in d.model.unique() if "seçilen" in m][0]
    x = np.arange(len(REG))
    w = 0.36
    for off, (m, col, lab) in zip((-1, 1), ((sel, C1, sel.replace(" (seçilen)", "")), ("GHAR-glasso", C2, "GHAR-glasso"))):
        v = [d[(d.model == m) & (d.rejim == r)].oran_M2.iloc[0] - 1 for r in REG]
        n = [int(d[(d.model == m) & (d.rejim == r)].hafta.iloc[0]) for r in REG]
        bars = ax.bar(x + off * (w / 2 + 0.01), v, w, color=col, label=lab)
        for b_, vi in zip(bars, v):
            ax.text(b_.get_x() + b_.get_width() / 2, vi + (0.002 if vi >= 0 else -0.002), f"{vi * 100:+.1f}%",
                    ha="center", va="bottom" if vi >= 0 else "top", fontsize=8.5)
    ax.axhline(0, color=TEXT2, lw=1)
    ax.set_xticks(x, [f"{r}\n({c} hf)" for r, c in zip(REG, n)], fontsize=8.5)
    ax.set_title(title, loc="left")
    ax.grid(axis="x", visible=False)
    ax.yaxis.set_major_formatter(lambda v, _: f"{v * 100:.0f}%")
    ax.legend(frameon=False, fontsize=8.5, loc="lower left")
axes[0].set_ylabel("M2'ye göre hata değişimi")
fig.suptitle("Test, h = 1, QLIKE: graf modelleri en çok çalkantılı haftalarda yardım ediyor; o gün bilinen ADS kötü haftalarında değil",
             x=0.01, ha="left", y=1.03)
save(fig, "03_sakin_calkantili.png")

# 4. Graflar (12 grup)
names = pd.read_csv(OUT / "graflar" / "kor_12grup.csv", index_col=0).index.tolist()
fig, axes = plt.subplots(1, 4, figsize=(20, 5.4))
for ax, (g, title) in zip(axes, [("kor", "Korelasyon |r|"), ("glasso", "Graphical Lasso (0/1)"),
                                 ("dy_4", "DY net ikili yayılma (H=4)"), ("dy_ortak", "DY, ortak faktör çıkarılmış")]):
    A = pd.read_csv(OUT / "graflar" / f"{g}_12grup.csv", index_col=0).to_numpy().astype(float)
    np.fill_diagonal(A, np.nan)
    cm = SEQ.copy()
    cm.set_bad("#f0f0f0")
    im = ax.imshow(A, cmap=cm)
    ax.set_xticks(range(len(names)), names, rotation=60, ha="right", fontsize=7.5)
    ax.set_yticks(range(len(names)), names if ax is axes[0] else [""] * len(names), fontsize=7.5)
    ax.grid(False)
    ax.set_title(title, loc="left")
    ax.set_xlabel("etkileyen (j)")
    cb = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.03)
    cb.outline.set_visible(False)
axes[0].set_ylabel("etkilenen (i)")
fig.suptitle("12 grup: eğitim döneminden (1985–2012) kurulan graflar", x=0.01, ha="left")
save(fig, "04_graflar_12grup.png")

# 5. STG-Spillover (varsa)
p5 = OUT / "asama5_stg.csv"
if p5.exists():
    s5 = pd.read_csv(p5)
    s5 = s5[(s5.bolum == "test") & ~s5.model.str.startswith("PLASEBO")]
    if len(s5) and s5.kayip.nunique() == 2:
        fig, ax = plt.subplots(figsize=(10, 4.2))
        order = [m for m in s5[s5.kayip == "qlike"].model if m != "M2" and m != "STG makale gibi, tam graf"]  # eğitilemedi, bkz. RAPOR
        x = np.arange(len(order))
        w = 0.38
        for off, (loss, col) in zip((-1, 1), (("qlike", C1), ("mse", C2))):
            d = s5[s5.kayip == loss].set_index("model")
            v = [d.loc[m, "oran_M2"] - 1 for m in order]
            bars = ax.bar(x + off * (w / 2 + 0.01), v, w, color=col, label=f"{loss.upper()} ile eğitim")
            for b_, vi in zip(bars, v):
                ax.text(b_.get_x() + b_.get_width() / 2, vi + (0.003 if vi >= 0 else -0.003), f"{vi * 100:+.1f}%",
                        ha="center", va="bottom" if vi >= 0 else "top", fontsize=8)
        ax.axhline(0, color=TEXT2, lw=1)
        ax.set_xticks(x, [m.replace("STG ", "STG\n") for m in order], fontsize=8.5)
        ax.yaxis.set_major_formatter(lambda v, _: f"{v * 100:.0f}%")
        ax.set_ylabel("M2'ye göre QLIKE değişimi")
        ax.grid(axis="x", visible=False)
        ax.legend(frameon=False, fontsize=9)
        ax.set_title("12 grup, test, h = 1: STG-Spillover (Makale 1, DCRNN + DY grafı) — negatif = M2'den iyi", loc="left")
        fig.text(0.01, -0.06, "M1 = HAR. 'makale gibi, tam graf' sürümü eğitilemedi (başlangıç tahmininde kaldı), grafikte yok.", color=TEXT2, fontsize=8.5)
        save(fig, "05_stg_spillover.png")
print(f"Grafikler: {FIG}")
