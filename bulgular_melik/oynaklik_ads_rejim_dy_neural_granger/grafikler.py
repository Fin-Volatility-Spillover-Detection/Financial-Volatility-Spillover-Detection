"""ADS rejim analizinin grafikleri: out/ → grafikler/*.png.  Önce ads_rejim.py çalışmış olmalı."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

HERE = Path(__file__).resolve().parent
OUT, FIG = HERE / "out", HERE / "grafikler"
FIG.mkdir(exist_ok=True)
C1, C2 = "#257de0", "#f47230"  # doğrulanmış palet; turuncu < 3:1 → değerler çubuklarda yazılı
TEXT, TEXT2, GRID, NEUTRAL, SHADE = "#191919", "#666666", "#e6e6e6", "#4d4d4d", "#ececec"
plt.rcParams.update({
    "figure.facecolor": "white", "axes.facecolor": "white", "savefig.facecolor": "white",
    "axes.edgecolor": GRID, "axes.labelcolor": TEXT2, "axes.titlecolor": TEXT, "xtick.color": TEXT2,
    "ytick.color": TEXT2, "text.color": TEXT, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8, "font.size": 10, "axes.titlesize": 11,
    "figure.titlesize": 13, "figure.dpi": 150,
})
SPLITS = [("2013-01-01", "doğrulama"), ("2019-01-01", "test")]


def save(fig, name):
    fig.savefig(FIG / name, bbox_inches="tight")
    plt.close(fig)
    print(f"  {name}")


W = pd.read_csv(OUT / "haftalik_ads_rejim.csv", index_col=0, parse_dates=True)


def shade_nber(ax):
    rec = W["NBER"].astype(bool)
    starts = rec.index[rec & ~rec.shift(1, fill_value=False)]
    ends = rec.index[rec & ~rec.shift(-1, fill_value=False)]
    for s, e in zip(starts, ends):
        ax.axvspan(s, e, color=SHADE, zorder=0, lw=0)


def split_lines(ax, label=True):
    for d, name in SPLITS:
        ax.axvline(pd.Timestamp(d), color=TEXT2, lw=0.8, ls=":")
        if label:
            ax.text(pd.Timestamp(d), 1.0, f" {name} →", transform=ax.get_xaxis_transform(), color=TEXT2,
                    fontsize=8, va="top")


# 1. ADS ve rejimler
fig, ax = plt.subplots(figsize=(11, 3.6))
shade_nber(ax)
ax.plot(W.index, W["ADS_haftalik"], color=NEUTRAL, lw=1)
bad = W["ADS_haftalik"] <= -1
ax.scatter(W.index[bad], W["ADS_haftalik"][bad], s=10, color=C2, zorder=3, label=f"kötü hafta (ADS ≤ −1): {bad.sum()}")
ax.axhline(-1, color=C2, lw=1, ls="--")
ax.axhline(0, color=TEXT2, lw=0.8)
split_lines(ax)
ax.set_ylim(-6, 3)  # 2020'deki en uç değerler (−20'nin altı) kesildi
ax.set_ylabel("haftalık ortalama ADS")
ax.legend(frameon=False, loc="lower left", fontsize=9)
ax.grid(axis="x", visible=False)
fig.suptitle("ADS iş koşulları endeksi, 1985–2026 (gri bant = NBER resesyonu; 2020'nin en uç değerleri kesildi)",
             x=0.01, ha="left", y=1.02)
fig.text(0.01, -0.04, f"Kötü haftaların {int(bad[:'2012'].sum())}'i eğitimde; doğrulamada hiç yok, testte yalnızca "
         f"{int(bad['2019':].sum())} hafta (2020 ve 2021 Şubat).", color=TEXT2, fontsize=9)
save(fig, "01_ads_rejimler.png")

# 2. rejime göre DY (ana tanım, eğitim)
A = pd.read_csv(OUT / "A_rejim_dy.csv")
A = A[(A.rejim == "ana (ADS ≤ −1)") & (A.donem == "eğitim 1985–2012")].set_index("panel")
fig, axes = plt.subplots(1, 2, figsize=(10, 3.8), sharey=True)
for ax, (p, title) in zip(axes, {"12grup": "12 grup", "49sektor": "49 sektör"}.items()):
    r = A.loc[p]
    x = np.arange(2)
    w = 0.34
    good = [r.TCI_std_iyi, r.TCI_adj_iyi]
    badv = [r.TCI_std_kotu, r.TCI_adj_kotu]
    b1 = ax.bar(x - w / 2 - 0.01, good, w, color=C1, label=f"iyi haftalar ({int(r.n_iyi)})")
    b2 = ax.bar(x + w / 2 + 0.01, badv, w, color=C2, label=f"kötü haftalar ({int(r.n_kotu)})")
    for bars in (b1, b2):
        for b in bars:
            ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 1, f"%{b.get_height():.0f}", ha="center",
                    va="bottom", fontsize=9)
    ax.set_xticks(x, [f"Standart DY\nplasebo p={r.TCI_std_p:.2f}", f"Ortak faktör çıkarılmış\nplasebo p={r.TCI_adj_p:.2f}"])
    ax.set_title(title, loc="left")
    ax.set_ylim(0, 100)
    ax.grid(axis="x", visible=False)
axes[0].set_ylabel("toplam yayılma (%)")
fig.legend(handles=[b1, b2], labels=["iyi haftalar", "kötü haftalar (ADS ≤ −1)"], loc="upper left",
           bbox_to_anchor=(0.01, 1.04), ncol=2, frameon=False, fontsize=9)
fig.suptitle("Eğitim 1985–2012: kötü dönemlerde toplam yayılma artıyor; ortak faktör çıkarılınca fark anlamlı değil",
             x=0.01, ha="left", y=1.11)
fig.text(0.01, -0.06, "p: rejim etiketleri zamanda kaydırılarak oluşturulan sahte kötü dönemlerde farkın en az bu "
         "kadar büyük çıkma oranı. Az gözlemli VAR yayılmayı mekanik olarak şişirir; plasebo bunu hesaba katar.",
         color=TEXT2, fontsize=8.5)
save(fig, "02_rejim_dy.png")

# 3. kayan pencereli DY
D = pd.read_csv(OUT / "D_kayan_dy.csv", index_col=0, parse_dates=True)
fig, axes = plt.subplots(3, 1, figsize=(11, 7.6), sharex=True, gridspec_kw={"height_ratios": [1.3, 1, 1]})
for ax in axes:
    shade_nber(ax)
    ax.grid(axis="x", visible=False)
ax = axes[0]
ax.plot(D.index, D.TCI_std, color=C1, lw=2, label="standart DY")
ax.plot(D.index, D.TCI_adj, color=C2, lw=2, label="ortak faktör çıkarılmış DY")
ax.text(D.index[-1], D.TCI_std.iloc[-1], "  standart", color=TEXT, fontsize=9, va="center")
ax.text(D.index[-1], D.TCI_adj.iloc[-1], "  ortak faktör\n  çıkarılmış", color=TEXT, fontsize=9, va="center")
ax.set_ylabel("toplam yayılma (%)")
ax.set_ylim(0, 100)
ax.legend(frameon=False, loc="upper left", ncol=2, fontsize=9)
ax.set_title(f"Toplam yayılma (korelasyon ADS ile: standart {D.TCI_std.corr(D.ADS_ort):+.2f}, "
             f"ortak faktör çıkarılmış {D.TCI_adj.corr(D.ADS_ort):+.2f})", loc="left")
axes[1].plot(D.index, D.PC1_payi * 100, color=C1, lw=2)
axes[1].set_ylabel("ortak faktör payı (%)")
axes[1].set_title(f"Ortak faktörün (1. temel bileşen) varyans payı (korelasyon ADS ile: "
                  f"{D.PC1_payi.corr(D.ADS_ort):+.2f})", loc="left")
axes[2].plot(D.index, D.ADS_ort, color=NEUTRAL, lw=2)
axes[2].axhline(0, color=TEXT2, lw=0.8)
axes[2].set_ylabel("ortalama ADS")
axes[2].set_title("Pencerenin ortalama ADS'si (düşük = kötü ekonomi)", loc="left")
for ax in axes:
    split_lines(ax, label=ax is axes[0])
fig.suptitle("12 grup, 104 haftalık kayan pencere (tarih = pencerenin sonu; gri bant = NBER resesyonu)",
             x=0.01, ha="left", y=1.0)
fig.text(0.01, -0.02, "Pencereler örtüştüğü için korelasyonlar için anlamlılık testi yapılmadı; betimleyici.",
         color=TEXT2, fontsize=9)
fig.tight_layout()
save(fig, "03_kayan_dy_ads.png")

# 4. kötü haftalarda tahmin (test)
C = pd.read_csv(OUT / "C_rejim_tahmin.csv")
C = C[(C.bolum == "test") & (C.rejim == "kötü")]
MODELS = [("M4", "Lasso-VAR"), ("N2", "Sinir ağı\n(kendi + ortak)"), ("NG", "Neural Granger")]
fig, axes = plt.subplots(1, 2, figsize=(10, 3.8), sharey=True)
for ax, (p, title) in zip(axes, {"12grup": "12 grup", "49sektor": "49 sektör"}.items()):
    x = np.arange(len(MODELS))
    w = 0.34
    bars_all = []
    for off, (lab, col) in zip((-1, 1), (("sonradan ADS", C1), ("gerçek zamanlı ADS", C2))):
        g = C[(C.panel == p) & (C.etiket == lab)].set_index("model")
        vals = [g.loc[m, "R2_vs_M2"] for m, _ in MODELS]
        n = int(g.hafta.iloc[0])
        bars = ax.bar(x + off * (w / 2 + 0.01), vals, w, color=col,
                      label=f"{'sonradan düzeltilmiş' if lab == 'sonradan ADS' else 'o gün bilinen'} ADS ({n} hafta)")
        bars_all.append(bars)
        for b, m in zip(bars, MODELS):
            v = b.get_height()
            ax.text(b.get_x() + b.get_width() / 2, v + (0.002 if v >= 0 else -0.002),
                    f"{v * 100:+.1f}%\np={g.loc[m[0], 'p']:.2f}", ha="center", va="bottom" if v >= 0 else "top",
                    fontsize=8)
    ax.axhline(0, color=TEXT2, lw=1)
    ax.set_xticks(x, [lbl for _, lbl in MODELS])
    ax.set_title(title, loc="left")
    ax.grid(axis="x", visible=False)
    ax.yaxis.set_major_formatter(lambda v, _: f"{v * 100:.0f}%")
    ax.legend(frameon=False, fontsize=8.5, loc="upper left")
axes[0].set_ylim(-0.035, 0.075)
axes[0].set_ylabel("ek R² (\"HAR + ortak\"a göre)")
fig.suptitle("Test 2019–2026, yalnızca kötü haftalar: sonuç hangi haftaların \"kötü\" sayıldığına göre tersine dönüyor",
             x=0.01, ha="left", y=1.03)
fig.text(0.01, -0.05, "11–13 haftalık örneklem; hiçbir fark anlamlı değil (p ≥ 0,10). Tahmin yapan biri yalnızca "
         "\"o gün bilinen\" ADS'yi kullanabilir.", color=TEXT2, fontsize=9)
save(fig, "04_kotu_hafta_tahmin.png")
print(f"Grafikler: {FIG}")
