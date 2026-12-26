"""Sunuma hazır grafikler (PNG 300 dpi + PDF, Türkçe etiketler). Hepsi kayıtlardan (runs/, final/) üretilir.

Renk kuralları (dataviz referans paleti, açık mod, beyaz zemin):
  - Kategorik kimlik sabit: eğitim = mavi (slot 1), doğrulama = turuncu (slot 2), üçüncü seri = aqua (slot 3).
  - Tek serili çubuklar tek renk; vurgulanan (seçilen) model mavi, diğerleri gri.
  - İşaretli etki (diverging): mavi = pozitif, kırmızı = negatif, gri orta nokta = 0.
  - Büyüklük (sequential): tek ton mavi, açıktan koyuya.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm  # noqa: E402

from sektorgraf.dl.tracking import RESULTS  # noqa: E402

FIG_DIR = RESULTS / "figures"

INK, INK2, GRID, AXIS, NEUTRAL = "#191919", "#666666", "#e7e7e7", "#c2c2c2", "#b5b5b5"
SERIES = ["#257de0", "#f47230", "#00b894"]          # slot 1–3 (her çiftte doğrulanmış)
TRAIN_C, VAL_C, THIRD_C = SERIES
DIVERGING = LinearSegmentedColormap.from_list("mavi_kirmizi", ["#d33a3b", "#f3b6b0", "#efefef", "#9dc8f7", "#1757ac"])
SEQUENTIAL = LinearSegmentedColormap.from_list("mavi", ["#ffffff", "#cce3fd", "#6aabf1", "#2370cd", "#0e3d7e"])


def setup_style():
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["DejaVu Sans", "Arial"],   # →, ⁺, ⁻ ve Türkçe karakterler
        "font.size": 10, "axes.titlesize": 12, "axes.titleweight": "bold", "axes.labelsize": 10,
        "axes.edgecolor": AXIS, "axes.labelcolor": INK2, "axes.titlecolor": INK, "text.color": INK,
        "xtick.color": INK2, "ytick.color": INK2, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
        "axes.spines.top": False, "axes.spines.right": False, "axes.axisbelow": True,
        "legend.frameon": False, "legend.fontsize": 9, "lines.linewidth": 2,
        "figure.facecolor": "white", "axes.facecolor": "white", "savefig.facecolor": "white",
    })


setup_style()


def save(fig, name: str, sub: str = "") -> Path:
    d = FIG_DIR / sub if sub else FIG_DIR
    d.mkdir(parents=True, exist_ok=True)
    fig.savefig(d / f"{name}.png", dpi=300, bbox_inches="tight")
    fig.savefig(d / f"{name}.pdf", bbox_inches="tight")
    plt.close(fig)
    return d / f"{name}.png"


def _subtitle(ax, text):
    ax.text(0, 1.02, text, transform=ax.transAxes, fontsize=9, color=INK2, va="bottom")


# ---------- eğitim süreci ----------
def load_epochs(run_dirs) -> list[pd.DataFrame]:
    out = []
    for rd in run_dirs:
        f = Path(rd) / "epochs.csv"
        if f.exists():
            df = pd.read_csv(f)
            df["tohum"] = Path(rd).name.rsplit("_s", 1)[-1]
            out.append(df)
    return out


def _seed_lines(ax, eps, col, color, label):
    for df in eps:
        ax.plot(df["epoch"], df[col], color=color, alpha=0.25, linewidth=0.8)
    wide = pd.concat([df.set_index("epoch")[col] for df in eps], axis=1)
    mean = wide.mean(axis=1)
    ax.plot(mean.index, mean.values, color=color, linewidth=2, label=label)
    return mean


def _best_marks(ax, eps, summaries):
    if summaries:
        best = [s["en_iyi_epoch"] for s in summaries]
        ax.axvline(np.median(best), color=INK2, linestyle="--", linewidth=1)
        ax.text(np.median(best), ax.get_ylim()[1], f" en iyi epoch (medyan {np.median(best):.0f})",
                color=INK2, fontsize=8, va="top")


def plot_loss_curves(eps, summaries, title, name, sub):
    fig, axes = plt.subplots(1, 2, figsize=(11, 3.8))
    for ax, col, color, lab in ((axes[0], "egitim_mse", TRAIN_C, "Eğitim MSE"),
                                (axes[1], "dogrulama_mse", VAL_C, "Doğrulama MSE")):
        m = _seed_lines(ax, eps, col, color, lab)
        ax.set_xlabel("epoch")
        ax.set_ylabel("MSE (ölçeklenmiş, 1 = eğitim varyansı)")
        ax.set_title(lab, loc="left")
        ax.text(m.index[-1], m.values[-1], f"  {lab.split()[0]}", color=INK2, fontsize=8, va="center")
        _best_marks(ax, eps, summaries)
    fig.tight_layout(rect=(0, 0, 1, 0.84))
    fig.suptitle(title, x=0.01, y=0.99, ha="left", fontsize=13, fontweight="bold")
    fig.text(0.01, 0.905, f"İnce çizgi: her tohum ({len(eps)} tohum), kalın çizgi: ortalama. "
                          "Doğrulama MSE'si daha düşük çünkü 2013–2018 eğitim döneminden daha sakin.",
             fontsize=9, color=INK2)
    return save(fig, name, sub)


def plot_learning(eps, summaries, title, name, sub):
    fig, axes = plt.subplots(1, 2, figsize=(11, 3.8))
    ax = axes[0]
    _seed_lines(ax, eps, "egitim_r2_oos", TRAIN_C, "Eğitim")
    _seed_lines(ax, eps, "dogrulama_r2_oos", VAL_C, "Doğrulama")
    ax.axhline(0, color=INK, linewidth=1)
    ax.text(ax.get_xlim()[0], 0, " Zero (R²=0)", color=INK, fontsize=8, va="bottom")
    ax.set_title("R²_oos (Zero'ya göre)", loc="left")
    ax.set_xlabel("epoch")
    ax.set_ylabel("R²_oos")
    ax.legend(loc="lower left")
    _best_marks(ax, eps, summaries)
    ax = axes[1]
    _seed_lines(ax, eps, "dogrulama_yon_isabeti", VAL_C, "Doğrulama")
    ax.axhline(0.5, color=INK, linewidth=1)
    ax.text(ax.get_xlim()[0], 0.5, " yazı-tura (%50)", color=INK, fontsize=8, va="bottom")
    ax.set_title("Yön isabeti", loc="left")
    ax.set_xlabel("epoch")
    ax.set_ylabel("oran")
    ax.legend(loc="lower left")
    fig.suptitle(title, x=0.01, ha="left", fontsize=13, fontweight="bold")
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    return save(fig, name, sub)


def plot_sparsity(eps, title, name, sub):
    if all(df["etkin_kenar"].isna().all() or (df["etkin_kenar"].fillna(0) == 0).all() for df in eps):
        return None                      # kenar kavramı yok veya hep 0 (referans modeller)
    fig, ax = plt.subplots(figsize=(6.5, 3.6))
    _seed_lines(ax, eps, "etkin_kenar", TRAIN_C, "etkin kenar")
    ax.set_xlabel("epoch")
    ax.set_ylabel("sektörler arası etkin kenar sayısı")
    ax.set_title(title, loc="left", pad=20)
    _subtitle(ax, "Grup-lasso / L1 cezası önemsiz kenarları sıfıra çekiyor (en fazla 49×48 = 2352)")
    fig.tight_layout()
    return save(fig, name, sub)


def plot_grid(table: pd.DataFrame, title, name, sub, top=20):
    t = table.head(top).iloc[::-1]
    fig, ax = plt.subplots(figsize=(8, 0.28 * len(t) + 1.2))
    colors = [NEUTRAL] * (len(t) - 1) + [TRAIN_C]
    ax.barh(range(len(t)), t["topluluk_r2_oos"] * 100, color=colors, height=0.7)
    ax.set_yticks(range(len(t)))
    ax.set_yticklabels(t["ayar"], fontsize=7)
    ax.axvline(0, color=INK, linewidth=1)
    ax.set_xlabel("doğrulama R²_oos (%), 3 tohum topluluğu")
    ax.set_title(title, loc="left", pad=20)
    _subtitle(ax, f"En iyi {len(t)} ayar; seçilen ayar mavi. 0 çizgisi = Zero")
    ax.grid(axis="y", visible=False)
    fig.tight_layout()
    return save(fig, name, sub)


# ---------- karşılaştırma ----------
def plot_model_bars(df: pd.DataFrame, col: str, xlabel: str, title: str, name: str, highlight=None,
                    ref: float | None = None, ref_label="", pct=True, sub=""):
    d = df.sort_values(col)
    fig, ax = plt.subplots(figsize=(7.5, 0.42 * len(d) + 1.3))
    vals = d[col] * (100 if pct else 1)
    colors = [TRAIN_C if (highlight and idx == highlight) else NEUTRAL for idx in d.index]
    ax.barh(range(len(d)), vals, color=colors, height=0.65)
    r0 = (ref or 0) * (100 if pct else 1)
    for k, v in enumerate(vals):                 # değer etiketi: çubuk ucu ile referans çizgisinin sağında
        ax.text(max(v, r0), k, f" {v:.3f}", va="center", ha="left", fontsize=8, color=INK)
    lo, hi = min(vals.min(), r0), max(vals.max(), r0)
    ax.set_xlim(lo - 0.02 * (hi - lo or 1), hi + 0.18 * (hi - lo or 1))
    ax.set_yticks(range(len(d)))
    ax.set_yticklabels(d.index)
    if ref is not None:
        r = ref * (100 if pct else 1)
        ax.axvline(r, color=INK, linewidth=1)
        ax.text(r, len(d) - 0.4, f" {ref_label}", fontsize=8, color=INK)
    ax.set_xlabel(xlabel)
    ax.set_title(title, loc="left")
    ax.grid(axis="y", visible=False)
    fig.tight_layout()
    return save(fig, name, sub)


def plot_sector_r2(a: pd.Series, b: pd.Series, la: str, lb: str, title: str, name: str, sub=""):
    order = a.sort_values().index
    fig, ax = plt.subplots(figsize=(7, 10))
    y = np.arange(len(order))
    ax.scatter(b[order] * 100, y, color=VAL_C, s=28, label=lb, zorder=3, edgecolor="white", linewidth=1)
    ax.scatter(a[order] * 100, y, color=TRAIN_C, s=28, label=la, zorder=4, edgecolor="white", linewidth=1)
    ax.axvline(0, color=INK, linewidth=1)
    ax.set_yticks(y)
    ax.set_yticklabels(order, fontsize=7)
    ax.set_xlabel("R²_oos (%)")
    ax.set_title(title, loc="left")
    ax.legend(loc="lower right")
    ax.grid(axis="y", visible=False)
    fig.tight_layout()
    return save(fig, name, sub)


# ---------- etki matrisleri ----------
def plot_heatmap(M: np.ndarray, sectors, title: str, name: str, subtitle="", diverging=True,
                 cbar_label="", sub="", mask_diag=True):
    M = np.array(M, dtype=float)
    if mask_diag:
        M = M.copy()
        np.fill_diagonal(M, np.nan)
    fig, ax = plt.subplots(figsize=(10.5, 9.5))
    if diverging:
        v = np.nanmax(np.abs(M)) if np.isfinite(M).any() else 0.0
        v = v if v > 0 else 1.0
        im = ax.imshow(M, cmap=DIVERGING, norm=TwoSlopeNorm(0, -v, v), interpolation="nearest")
    else:
        vmax = np.nanmax(M) if np.isfinite(M).any() else 0.0
        im = ax.imshow(M, cmap=SEQUENTIAL, vmin=0, vmax=vmax if vmax > 0 else 1.0, interpolation="nearest")
    cmap = im.get_cmap().copy()
    cmap.set_bad("#f9f9f9")
    im.set_cmap(cmap)
    ax.set_xticks(range(len(sectors)))
    ax.set_xticklabels(sectors, rotation=90, fontsize=6)
    ax.set_yticks(range(len(sectors)))
    ax.set_yticklabels(sectors, fontsize=6)
    ax.set_xlabel("etkileyen sektör (j, t haftası)")
    ax.set_ylabel("etkilenen sektör (i, t+1 haftası)")
    ax.grid(False)
    ax.set_title(title, loc="left", pad=22)
    if subtitle:
        ax.text(0, 1.01, subtitle, transform=ax.transAxes, fontsize=9, color=INK2, va="bottom")
    cb = fig.colorbar(im, ax=ax, fraction=0.035, pad=0.02)
    cb.set_label(cbar_label, color=INK2)
    cb.outline.set_visible(False)
    fig.tight_layout()
    return save(fig, name, sub)


def _vmax(*Ms):
    v = np.nanmax(np.abs(np.concatenate([np.ravel(M) for M in Ms])))
    return v if np.isfinite(v) and v > 0 else 1.0


def plot_side_by_side(A, B, sectors, ta, tb, title, name, sub="", cbar_label="", shared=True):
    """shared=True: ortak renk ölçeği (rejim karşılaştırması); False: her panel kendi ölçeği (desen karşılaştırması)."""
    fig, axes = plt.subplots(1, 2, figsize=(16, 8))
    v_all = _vmax(A, B)
    for ax, M, t in ((axes[0], A, ta), (axes[1], B, tb)):
        M = np.array(M, float).copy()
        np.fill_diagonal(M, np.nan)
        v = v_all if shared else _vmax(M[np.isfinite(M)])
        im = ax.imshow(M, cmap=DIVERGING, norm=TwoSlopeNorm(0, -v, v), interpolation="nearest")
        if not shared:
            cb = fig.colorbar(im, ax=ax, fraction=0.04, pad=0.01)
            cb.outline.set_visible(False)
        ax.set_title(t, loc="left")
        ax.set_xticks(range(len(sectors)))
        ax.set_xticklabels(sectors, rotation=90, fontsize=5)
        ax.set_yticks(range(len(sectors)))
        ax.set_yticklabels(sectors, fontsize=5)
        ax.grid(False)
    axes[0].set_ylabel("etkilenen (i)")
    for ax in axes:
        ax.set_xlabel("etkileyen (j)")
    if shared:
        cb = fig.colorbar(im, ax=axes, fraction=0.02, pad=0.01)
        cb.set_label(cbar_label, color=INK2)
        cb.outline.set_visible(False)
    fig.suptitle(title, x=0.01, ha="left", fontsize=13, fontweight="bold")
    return save(fig, name, sub)


def plot_network(effect: np.ndarray, sectors, title: str, name: str, keep: np.ndarray | None = None,
                 top: int = 40, sub="", subtitle=""):
    import networkx as nx
    N = len(sectors)
    A = np.array(effect, float)
    off = ~np.eye(N, dtype=bool)
    cand = off & (keep if keep is not None else True)
    idx = np.argwhere(cand)
    if len(idx) == 0:
        return None
    mags = np.abs(A[cand])
    if not (mags > 0).any():
        return None
    order = [k for k in np.argsort(-mags)[:top] if mags[k] > 0]
    G = nx.DiGraph()
    for k in order:
        i, j = idx[k]
        G.add_edge(sectors[j], sectors[i], w=A[i, j])
    pos = nx.circular_layout([s_ for s_ in sectors if s_ in G])   # French sırası: ilişkili sektörler yan yana
    fig, ax = plt.subplots(figsize=(10, 10))
    ws = np.array([abs(d["w"]) for *_, d in G.edges(data=True)])
    wmax = ws.max()
    for (u, v, d) in G.edges(data=True):
        nx.draw_networkx_edges(G, pos, edgelist=[(u, v)], ax=ax, width=0.8 + 3.2 * abs(d["w"]) / wmax,
                               edge_color="#1757ac" if d["w"] > 0 else "#d33a3b", alpha=0.8,
                               arrows=True, arrowsize=12, connectionstyle="arc3,rad=0.12",
                               node_size=900)
    outdeg = dict(G.out_degree(weight=None))
    nx.draw_networkx_nodes(G, pos, ax=ax, node_size=[500 + 120 * outdeg.get(n, 0) for n in G.nodes()],
                           node_color="#f9f9f9", edgecolors=INK2, linewidths=1)
    nx.draw_networkx_labels(G, pos, ax=ax, font_size=8, font_color=INK)
    ax.set_title(title, loc="left", pad=26)
    ax.text(0, 1.01, subtitle or f"En güçlü {len(order)} kenar. Ok: etkileyen → etkilenen. "
            "Mavi = pozitif etki, kırmızı = negatif etki, kalınlık = büyüklük. Düğüm boyu = verdiği kenar sayısı",
            transform=ax.transAxes, fontsize=9, color=INK2)
    ax.axis("off")
    fig.tight_layout()
    return save(fig, name, sub)


def plot_connectedness(df: pd.DataFrame, title: str, name: str, sub=""):
    d = df.sort_values("NET")
    fig, axes = plt.subplots(1, 3, figsize=(14, 9), sharey=False)
    for ax, col, lab in ((axes[0], "TO_verilen", "TO: başkalarına verdiği"),
                         (axes[1], "FROM_alinan", "FROM: başkalarından aldığı")):
        s = d[col].sort_values()
        ax.barh(range(len(s)), s.values, color=TRAIN_C if col.startswith("TO") else VAL_C, height=0.7)
        ax.set_yticks(range(len(s)))
        ax.set_yticklabels(s.index, fontsize=7)
        ax.set_title(lab, loc="left")
        ax.grid(axis="y", visible=False)
    ax = axes[2]
    colors = ["#1757ac" if v > 0 else "#d33a3b" for v in d["NET"]]
    ax.barh(range(len(d)), d["NET"].values, color=colors, height=0.7)
    ax.axvline(0, color=INK, linewidth=1)
    ax.set_yticks(range(len(d)))
    ax.set_yticklabels(d.index, fontsize=7)
    ax.set_title("NET = TO − FROM (mavi: net verici)", loc="left")
    ax.grid(axis="y", visible=False)
    fig.suptitle(title, x=0.01, ha="left", fontsize=13, fontweight="bold")
    fig.tight_layout(rect=(0, 0, 1, 0.96))
    return save(fig, name, sub)


def plot_two_panel_bars(left: pd.Series, right: pd.Series, lt: str, rt: str, xlabel: str, title: str, name: str,
                        ref: float = 0.0, ref_label: str = "", highlight: str | None = None, pct: bool = True,
                        order: list | None = None, sub: str = "karsilastirma", note: str = "", fmt: str = "{:+.3f}"):
    """İki dönemi (ör. doğrulama | test) yan yana gösteren yatay çubuklar. Model sırası iki panelde aynı."""
    order = order or list(left.index)
    k = 100 if pct else 1
    fig, axes = plt.subplots(1, 2, figsize=(11, 0.45 * len(order) + 1.6), sharey=True)
    allv = np.r_[left.reindex(order).to_numpy(), right.reindex(order).to_numpy()] * k
    lo, hi = min(np.nanmin(allv), ref * k), max(np.nanmax(allv), ref * k)
    pad = 0.08 * (hi - lo or 1)
    for ax, s, t in ((axes[0], left, lt), (axes[1], right, rt)):
        v = s.reindex(order) * k
        y = np.arange(len(order))[::-1]
        colors = [TRAIN_C if m == highlight else NEUTRAL for m in order]
        ax.barh(y, v.to_numpy(), color=colors, height=0.62)
        for yy, val in zip(y, v.to_numpy()):
            if np.isfinite(val):
                ax.text(max(val, ref * k) + pad * 0.15, yy, fmt.format(val), va="center",
                        fontsize=8, color=INK)
        ax.axvline(ref * k, color=INK, linewidth=1)
        ax.text(ref * k, len(order) - 0.45, f" {ref_label}", fontsize=8, color=INK)
        ax.set_xlim(lo - pad, hi + 4 * pad)
        ax.set_title(t, loc="left")
        ax.set_xlabel(xlabel)
        ax.grid(axis="y", visible=False)
    axes[0].set_yticks(np.arange(len(order))[::-1])
    axes[0].set_yticklabels(order)
    fig.suptitle(title, x=0.01, ha="left", fontsize=13, fontweight="bold")
    if note:
        fig.text(0.01, 0.005, note, fontsize=8.5, color=INK2)
    fig.tight_layout(rect=(0, 0.04 if note else 0, 1, 0.93))
    return save(fig, name, sub)
