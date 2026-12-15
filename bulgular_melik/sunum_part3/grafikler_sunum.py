"""Figures for the Part 3 slides, in Part 1's palette (ink 111111, grey B9B8B3, red C1203B). English only.

Run from this folder: ../../.venv/bin/python grafikler_sunum.py  → png/*.png
Sources: the analysis folders' out/ tables (paths below). Values quoted in comments come from their RAPOR.md files.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

HERE = Path(__file__).resolve().parent
B = HERE.parent
PNG = HERE / "png"
PNG.mkdir(exist_ok=True)
INK, GREY, RED, MUTED, RULE = "#111111", "#B9B8B3", "#C1203B", "#555555", "#DDDDDA"
plt.rcParams.update({
    "font.family": ["Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"], "font.size": 15,
    "axes.edgecolor": RULE, "axes.labelcolor": MUTED, "xtick.color": MUTED, "ytick.color": INK,
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": False, "figure.dpi": 220,
    "savefig.facecolor": "white", "figure.facecolor": "white"})


def save(fig, name):
    fig.savefig(PNG / name, bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)
    print(" ", name)


def hbars(ax, labels, vals, colors, fmt="{:.1f}%", xmax=None):
    y = np.arange(len(vals))[::-1]
    ax.barh(y, vals, height=0.58, color=colors)
    for yi, v in zip(y, vals):
        ax.text(v + (xmax or max(vals)) * 0.015, yi, fmt.format(v), va="center", fontsize=15.6, color=INK)
    ax.set_yticks(y, labels)
    ax.tick_params(axis="y", length=0, labelsize=15.6)
    ax.set_xlim(0, (xmax or max(vals)) * 1.18)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)


# ---------------------------------------------------------------- slide 2a: graph models vs HAR (paper setup)
g = pd.read_csv(B / "oynaklik_graf_har_ghar_gnnhar_qlike/out/asama2_ghar.csv")
g = g[(g.panel == "12grup") & (g.h == 1) & (g.kayip == "qlike") & (g.bolum == "test")].set_index("model")
t8 = pd.read_csv(B / "oynaklik_graf_har_ghar_gnnhar_qlike/out/asama4_tam_graf.csv")
t8 = t8[t8.panel == "12grup"].set_index("model")
sel = [m for m in t8.index if m.startswith("GNNHAR-") and "tam graf" not in m]
gn_paper = [m for m in sel if "ortaksız" in m][0]
gn_common = [m for m in sel if "ortak ile" in m][0]
rows = [("HAR + common  (no network)", 1 - g.loc["M2", "oran_M1"], RED),
        ("GHAR · graphical lasso  (paper setup)", 1 - g.loc["GHAR-glasso (ortaksız)", "oran_M1"], INK),
        ("GNNHAR  (paper setup)", 1 - t8.loc[gn_paper, "oran_M1"], INK),
        ("GNNHAR + common", 1 - t8.loc[gn_common, "oran_M1"], INK),
        ("GNNHAR · full graph  (everyone linked)", 1 - t8.loc["GNNHAR-tam graf (ortaksız)", "oran_M1"], GREY)]
fig, ax = plt.subplots(figsize=(6.6, 3.2))
hbars(ax, [r[0] for r in rows], [r[1] * 100 for r in rows], [r[2] for r in rows], xmax=9)
save(fig, "s2_vs_har.png")

# ---------------------------------------------------------------- slide 2b: real vs shuffled graphs
p = pd.read_csv(B / "oynaklik_graf_har_ghar_gnnhar_qlike/out/asama2_ghar_plasebo.csv")
p = p[(p.panel == "12grup") & (p.h == 1) & (p.kayip == "qlike") & (p.bolum == "test")].set_index("graf")
a3 = pd.read_csv(B / "oynaklik_graf_har_ghar_gnnhar_qlike/out/asama3_gnnhar.csv")
a3 = a3[(a3.panel == "12grup") & (a3.h == 1) & (a3.kayip == "qlike") & (a3.bolum == "test") & (a3.model == "PLASEBO")].iloc[0]
names = {"kor": "Correlation", "glasso": "Graph. lasso", "dy_1": "DY 1 wk", "dy_4": "DY 4 wk", "dy_10": "DY 10 wk",
         "dy_ortak": "DY w/o common"}
items = [(names[k], p.loc[k, "gercek_kazanc"], p.loc[k, "plasebo_ort"], p.loc[k, "plasebo_95"]) for k in names]
items.append(("GNNHAR", a3.gercek_kazanc_tohum0, a3.plasebo_ort, a3.plasebo_95))
fig, ax = plt.subplots(figsize=(5.3, 3.1))
x = np.arange(len(items))
for xi, (_, real, mean, q95) in zip(x, items):
    ax.plot([xi, xi], [mean * 100, q95 * 100], color=GREY, lw=3, solid_capstyle="round", zorder=1)
    ax.scatter(xi, mean * 100, s=46, color=GREY, zorder=2)
    ax.scatter(xi, real * 100, s=70, marker="D", color=INK, zorder=3)
ax.axhline(0, color=MUTED, lw=1)
ax.set_xticks(x, [i[0] for i in items], rotation=35, ha="right", fontsize=14.3)
ax.tick_params(axis="x", length=0)
ax.set_ylabel("gain vs HAR + common (%)", fontsize=14.3)
ax.scatter([], [], marker="D", color=INK, label="real graph")
ax.scatter([], [], color=GREY, label="shuffled sectors (mean → 95%)")
ax.legend(frameon=False, fontsize=14.3, loc="lower left", bbox_to_anchor=(0, 1.0), ncol=2)
save(fig, "s2_placebo.png")

# ---------------------------------------------------------------- slide 3: same-week pairs, two periods
AH = B / "oynaklik_ayni_hafta_lingam_rigobon/out"
K1 = pd.read_csv(AH / "kismi_kor_egitim_49sektor.csv", index_col=0)
K2 = pd.read_csv(AH / "kismi_kor_2013_2026_49sektor.csv", index_col=0).loc[K1.index, K1.columns]
iu = np.triu_indices(len(K1), 1)
xa, ya = K1.to_numpy()[iu], K2.to_numpy()[iu]
pairs = {("Hardw", "Chips"): "Hardware–Chips", ("Steel", "Mines"): "Steel–Mining", ("Banks", "Fin"): "Banks–Finance",
         ("Aero", "Guns"): "Aerospace–Defense"}
fig, ax = plt.subplots(figsize=(5.4, 4.0))
ax.scatter(xa, ya, s=7, color=GREY, alpha=0.6, lw=0)
lim = (-0.12, 0.28)
ax.plot(lim, lim, color=MUTED, lw=1, ls="--")
off = {"Hardware–Chips": (-0.01, -0.03), "Steel–Mining": (0.005, 0.012), "Banks–Finance": (-0.005, 0.012),
       "Aerospace–Defense": (-0.165, 0.004), "Med. equipment–Drugs": (0.006, -0.025)}
for (a, b), lab in pairs.items():
    xv, yv = K1.loc[a, b], K2.loc[a, b]
    ax.scatter(xv, yv, s=46, color=RED, zorder=3)
    ax.text(xv + off[lab][0], yv + off[lab][1], lab, fontsize=13.7, color=INK)
ax.set_xlim(lim)
ax.set_ylim(lim)
ax.set_xlabel("same-week link, 1985–2012", fontsize=14.3)
ax.set_ylabel("same-week link, 2013–2026", fontsize=14.3)
ax.text(0.27, -0.105, "each dot: one pair of 49 sectors\n(partial correlation of shocks, market removed)",
        ha="right", fontsize=12.3, color=MUTED)
save(fig, "s3_pairs.png")

# ---------------------------------------------------------------- slide 4: transformers vs HAR + common, h = 1 and h = 4
t_all = pd.read_csv(B / "oynaklik_transformer_itransformer_patchtst/out/asama1_sonuc.csv")
mods = [("iT|M2", "iTransformer\n(attention across sectors)"), ("iT-oz|M2", "iTransformer\n(attention to itself only)"),
        ("PatchTST|M2", "PatchTST\n(each sector alone)")]
for h, name, size, xmax in ((1, "s4_transformer.png", (6.3, 3.4), 5.2), (4, "s4_transformer_h4.png", (4.7, 3.4), 9.0)):
    t = t_all[(t_all.h == h) & (t_all.bolum == "test")]
    fig, ax = plt.subplots(figsize=size)
    y = np.arange(len(mods))[::-1]
    for panel, col, lab, dy in (("12grup", INK, "12 groups", 0.18), ("49sektor", GREY, "49 sectors", -0.18)):
        v = [(1 - t[(t.panel == panel) & (t.model == m)].oran_M2.iloc[0]) * 100 for m, _ in mods]
        ax.barh(y + dy, v, height=0.34, color=col, label=lab)
        for yi, vi in zip(y + dy, v):
            ax.text(vi + xmax * 0.012, yi, f"{vi:.1f}%", va="center", fontsize=15.0, color=INK)
    ax.set_yticks(y, [m[1] if h == 1 else m[1].split("\n")[0] if m[0] != "iT-oz|M2" else "self-only" for m in mods])
    ax.tick_params(axis="y", length=0, labelsize=15.0)
    ax.set_xlim(0, xmax)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    ax.legend(frameon=False, fontsize=13.7, loc="lower right", ncol=2, bbox_to_anchor=(1.0, -0.14))
    save(fig, name)

# ---------------------------------------------------------------- slide 5: spillover over time vs bad economy
d = pd.read_csv(B / "oynaklik_ads_rejim_dy_neural_granger/out/D_kayan_dy.csv", parse_dates=["Date"])
w = pd.read_csv(B / "oynaklik_ads_rejim_dy_neural_granger/out/haftalik_ads_rejim.csv", parse_dates=["Date"])
bad = w.set_index("Date")["kotu_ana (ADS ≤ −1)"].astype(bool)
fig, ax = plt.subplots(figsize=(6.4, 2.6))
blk = (bad != bad.shift()).cumsum()
for _, s in bad[bad].groupby(blk[bad]):
    ax.axvspan(s.index[0], s.index[-1] + pd.Timedelta(days=7), color=RED, alpha=0.14, lw=0)
ax.plot(d.Date, d.TCI_std, color=INK, lw=1.8)
ax.plot(d.Date, d.TCI_adj, color=GREY, lw=1.8)
ax.text(d.Date.iloc[-1] + pd.Timedelta(days=120), d.TCI_std.iloc[-1], "total spillover", va="center", fontsize=13.0)
ax.text(d.Date.iloc[-1] + pd.Timedelta(days=120), d.TCI_adj.iloc[-1], "after removing\ncommon factor",
        va="center", fontsize=13.0, color=MUTED)
ax.set_ylim(0, 100)
ax.set_ylabel("%", fontsize=13.0)
ax.text(pd.Timestamp("1990-06-01"), 93, "shaded: weak economy (ADS ≤ −1)", fontsize=12.3, color=RED)
ax.tick_params(labelsize=13.0)
save(fig, "s5_dy_ads.png")
