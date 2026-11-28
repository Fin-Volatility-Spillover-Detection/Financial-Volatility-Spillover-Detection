"""Sonuç grafikleri: out/ altındaki tablolardan grafikler/ klasörüne PNG üretir.

Çalıştırma (repo kökünden):
    python bulgular_melik/oynaklik_yayilmasi_neural_granger_var_dy/grafikler.py
Önce neural_granger.py, group_dy.py ve ng_stability.py çalışmış olmalı.
"""

import importlib.util
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402
from scipy import stats  # noqa: E402

HERE = Path(__file__).resolve().parent
OUT, FIG = HERE / "out", HERE / "grafikler"
FIG.mkdir(exist_ok=True)

# Renkler (doğrulanmış palet: ilk iki kategorik dilim; turuncu < 3:1 → değerler her çubukta yazılı)
C1, C2 = "#257de0", "#f47230"
TEXT, TEXT2, GRID, NEUTRAL = "#191919", "#666666", "#e6e6e6", "#9a9a9a"
SEQ = LinearSegmentedColormap.from_list(
    "mavi", ["#f4f8fe", "#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd", "#1757ac", "#0e3d7e"])
PANELS = {"12grup": "12 grup", "49sektor": "49 sektör"}

plt.rcParams.update({
    "figure.facecolor": "white", "axes.facecolor": "white", "savefig.facecolor": "white",
    "axes.edgecolor": GRID, "axes.labelcolor": TEXT2, "axes.titlecolor": TEXT,
    "xtick.color": TEXT2, "ytick.color": TEXT2, "text.color": TEXT,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8,
    "font.size": 10, "axes.titlesize": 11, "figure.titlesize": 13, "figure.dpi": 150,
})


def save(fig, name):
    fig.savefig(FIG / name, bbox_inches="tight")
    plt.close(fig)
    print(f"  {name}")


def pct(x):
    return f"{x * 100:+.2f}%"


res = {p: {"test": pd.read_csv(OUT / f"ng_{p}" / "sonuc_test.csv").set_index("model"),
           "val": pd.read_csv(OUT / f"ng_{p}" / "sonuc_dogrulama.csv").set_index("model"),
           "dm": pd.read_csv(OUT / f"ng_{p}" / "diebold_mariano.csv"),
           "ozet": json.load(open(OUT / f"ng_{p}" / "ozet.json"))} for p in PANELS}

# ---------------------------------------------------------------- 1. test kazancı
MODELS = [("M4 Lasso-VAR", "Lasso-VAR"), ("N2 MLP kendi+ortak", "Sinir ağı\n(kendi + ortak)"),
          ("NG Neural Granger", "Neural Granger")]
fig, axes = plt.subplots(1, 2, figsize=(10, 3.4), sharex=True)
for ax, (p, title) in zip(axes, PANELS.items()):
    t, dm = res[p]["test"], res[p]["dm"]
    vals = [t.loc[m, "R2_vs_M2"] for m, _ in MODELS]
    pvals = [dm[(dm.A == "M2 HAR+ortak") & (dm.B == m)].p_test.iloc[0] for m, _ in MODELS]
    y = np.arange(len(MODELS))[::-1]
    ax.barh(y, vals, height=0.5, color=C1)
    ax.axvline(0, color=TEXT2, lw=1)
    for yi, v, pv in zip(y, vals, pvals):
        ax.text(v + (0.0002 if v >= 0 else -0.0002), yi, f"{pct(v)}  (p={pv:.2f})",
                va="center", ha="left" if v >= 0 else "right", fontsize=9, color=TEXT)
    ax.set_yticks(y, [lbl for _, lbl in MODELS])
    ax.set_title(title, loc="left")
    ax.grid(axis="y", visible=False)
    ax.xaxis.set_major_formatter(lambda v, _: f"{v * 100:.1f}%")
axes[0].set_xlim(-0.006, 0.006)
fig.suptitle("Test 2019–2026: \"HAR + ortak oynaklık\" modeline göre ek R² (0 = çıtayı geçemedi)", x=0.01, ha="left", y=1.04)
fig.text(0.01, -0.04, "p: tek yönlü Diebold–Mariano testi. Hiçbir model çıtayı anlamlı biçimde (p < 0,05) geçmiyor.",
         color=TEXT2, fontsize=9)
save(fig, "01_test_kazanci.png")

# ---------------------------------------------------------------- 2. doğrulama vs test vs plasebo
fig, axes = plt.subplots(1, 2, figsize=(10, 3.6), sharey=True)
for ax, (p, title) in zip(axes, PANELS.items()):
    pl = res[p]["ozet"]["plasebo"]
    x = np.arange(2)
    real = [pl["val"]["gercek"], pl["test"]["gercek"]]
    plac = [pl["val"]["plasebo_ort"], pl["test"]["plasebo_ort"]]
    w = 0.34
    b1 = ax.bar(x - w / 2 - 0.01, real, w, color=C1, label="Neural Granger (gerçek veri)")
    b2 = ax.bar(x + w / 2 + 0.01, plac, w, color=C2, label="Plasebo ortalaması (karıştırılmış veri)")
    for bars in (b1, b2):
        for b in bars:
            v = b.get_height()
            ax.text(b.get_x() + b.get_width() / 2, v + (0.0004 if v >= 0 else -0.0004), pct(v),
                    ha="center", va="bottom" if v >= 0 else "top", fontsize=9)
    ax.axhline(0, color=TEXT2, lw=1)
    ax.set_xticks(x, [f"Doğrulama 2013–18\nplasebo p={pl['val']['p']:.2f}",
                      f"Test 2019–26\nplasebo p={pl['test']['p']:.2f}"])
    ax.set_title(title, loc="left")
    ax.grid(axis="x", visible=False)
    ax.yaxis.set_major_formatter(lambda v, _: f"{v * 100:.1f}%")
axes[0].set_ylabel("ek R² (\"HAR + ortak\"a göre)")
fig.legend(handles=[b1, b2], loc="upper left", bbox_to_anchor=(0.01, 1.04), ncol=2, frameon=False, fontsize=9)
fig.suptitle("Gerçek kazanç, sahte (zamanda kaydırılmış) girdilerle elde edilenden belirgin biçimde büyük değil",
             x=0.01, ha="left", y=1.11)
fig.text(0.01, -0.06, "Tek tohum (0), 20 plasebo kaydırması. Doğrulamadaki kazanç, ayar seçimi ve erken durdurma "
         "doğrulamaya göre yapıldığı için şişkin.", color=TEXT2, fontsize=9)
save(fig, "02_dogrulama_test_plasebo.png")


# ---------------------------------------------------------------- 3. DY toplam yayılma
def tci(path):
    M = pd.read_csv(path, index_col=0).to_numpy()
    return (M.sum() - np.trace(M)) / len(M)


fig, ax = plt.subplots(figsize=(7, 3.6))
x = np.arange(2)
std = [tci(OUT / f"dy_standart_{p}.csv") for p in PANELS]
adj = [tci(OUT / f"dy_ortak_ayrilmis_{p}.csv") for p in PANELS]
w = 0.34
b1 = ax.bar(x - w / 2 - 0.01, std, w, color=C1, label="Standart DY")
b2 = ax.bar(x + w / 2 + 0.01, adj, w, color=C2, label="Ortak faktör çıkarılmış")
for bars in (b1, b2):
    for b in bars:
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 1, f"%{b.get_height():.1f}".replace(".", ","),
                ha="center", va="bottom", fontsize=10)
ax.set_xticks(x, list(PANELS.values()))
ax.set_ylim(0, 100)
ax.set_ylabel("toplam yayılma (%)")
ax.grid(axis="x", visible=False)
ax.legend(frameon=False, loc="upper right")
ax.set_title("Diebold–Yılmaz toplam yayılma, eğitim 1985–2012:\nyayılmanın yaklaşık dörtte üçü ortak faktör",
             loc="left")
save(fig, "03_dy_toplam_yayilma.png")


# ---------------------------------------------------------------- 4. kenar haritaları (12 grup)
def offdiag(path):
    M = pd.read_csv(path, index_col=0)
    A = M.to_numpy().astype(float)
    np.fill_diagonal(A, np.nan)
    return M.index.tolist(), A


maps = [("Neural Granger kenar gücü", OUT / "ng_12grup" / "kenarlar_NG.csv", "ağırlık normu"),
        ("DY standart (%)", OUT / "dy_standart_12grup.csv", "%"),
        ("DY ortak faktör çıkarılmış (%)", OUT / "dy_ortak_ayrilmis_12grup.csv", "%")]
fig, axes = plt.subplots(1, 3, figsize=(17, 5.8))
for ax, (title, path, unit) in zip(axes, maps):
    names, A = offdiag(path)
    cm = SEQ.copy()
    cm.set_bad("#f0f0f0")
    im = ax.imshow(A, cmap=cm)
    ax.set_xticks(range(len(names)), names, rotation=60, ha="right", fontsize=8)
    ax.set_yticks(range(len(names)), names if ax is axes[0] else [""] * len(names), fontsize=8)
    ax.grid(False)
    ax.set_title(title, loc="left")
    ax.set_xlabel("etkileyen (j)")
    cb = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.03)
    cb.set_label(unit, color=TEXT2)
    cb.outline.set_visible(False)
axes[0].set_ylabel("etkilenen (i)")
fig.suptitle("12 grup, eğitim 1985–2012: öğrenilen graflar (koyu = güçlü etki; gri köşegen = kendisi). "
             "Üç harita birbirine benzemiyor.", x=0.01, ha="left", y=0.98)
save(fig, "04_kenar_haritalari_12grup.png")

# ---------------------------------------------------------------- 5. kenar kararlılığı (iki yarı)
fig, axes = plt.subplots(1, 2, figsize=(10, 4.4))
for ax, (p, title) in zip(axes, PANELS.items()):
    _, A1 = offdiag(OUT / f"ng_{p}" / "kenarlar_NG_1985_1998.csv")
    _, A2 = offdiag(OUT / f"ng_{p}" / "kenarlar_NG_1999_2012.csv")
    m = ~np.isnan(A1)
    r1 = stats.rankdata(A1[m]) / m.sum() * 100
    r2 = stats.rankdata(A2[m]) / m.sum() * 100
    rho = stats.spearmanr(A1[m], A2[m])[0]
    ax.scatter(r1, r2, s=18 if p == "12grup" else 5, color=C1, alpha=0.85 if p == "12grup" else 0.35,
               linewidths=0)
    ax.plot([0, 100], [0, 100], color=NEUTRAL, lw=1, ls="--")
    ax.text(3, 95, "kararlı bir graf bu çizgi\nboyunca dizilirdi", color=TEXT2, fontsize=8, va="top",
            bbox=dict(facecolor="white", edgecolor="none", alpha=0.9, pad=2))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.set_aspect("equal")
    ax.set_title(f"{title} — Spearman ρ = {rho:.2f}", loc="left")
    ax.set_xlabel("1985–1998'de kenar gücü sırası (yüzdelik)")
axes[0].set_ylabel("1999–2012'de kenar gücü sırası (yüzdelik)")
fig.suptitle("Neural Granger kenarları iki dönemde tekrar etmiyor: noktalar rastgele dağılıyor", x=0.01, ha="left", y=1.02)
save(fig, "05_kenar_kararliligi.png")

# ---------------------------------------------------------------- 6. tahmin örneği (test)
spec = importlib.util.spec_from_file_location("gdy", HERE / "group_dy.py")
gdy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gdy)
m2 = pd.read_csv(OUT / "ng_12grup" / "tahmin_M2_test.csv", index_col=0, parse_dates=True)
ng = pd.read_csv(OUT / "ng_12grup" / "tahmin_NG_test.csv", index_col=0, parse_dates=True)
actual = gdy.Y12.loc[m2.index]
groups = ["Finans", "Enerji"]
fig, axes = plt.subplots(len(groups), 1, figsize=(11, 5.6), sharex=True)
for ax, gname in zip(axes, groups):
    ax.plot(actual.index, actual[gname], color=NEUTRAL, lw=1.0, label="Gerçekleşen")
    ax.plot(m2.index, m2[gname], color=C1, lw=1.6, label="HAR + ortak oynaklık")
    ax.plot(ng.index, ng[gname], color=C2, lw=1.2, ls="--", label="Neural Granger")
    ax.set_title(gname, loc="left")
    ax.set_ylabel("log oynaklık")
    ax.grid(axis="x", visible=False)
axes[0].legend(frameon=False, ncol=3, loc="upper right", fontsize=9)
fig.suptitle("Test 2019–2026, haftalık tahminler: iki model neredeyse üst üste; ikisi de oynaklığın seviyesini "
             "izliyor ama sıçramaları önceden göremiyor", x=0.01, ha="left", y=1.02)
save(fig, "06_tahmin_ornegi_test.png")
print(f"Grafikler: {FIG}")
