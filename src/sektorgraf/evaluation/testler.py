"""Model karşılaştırma testleri: panel Diebold–Mariano, blok kümeli p, Holm düzeltmesi, Model Confidence Set.

Kayıp dizileri (T,) ya da (T, N) biçimindedir; N sektör varsa her hafta önce sektörler ortalanır (panel havuzlama).
"""

import numpy as np
from scipy import stats


def _haftalik(x) -> np.ndarray:
    x = np.asarray(x, float)
    return x.mean(axis=1) if x.ndim == 2 else x


def _hac_se(d: np.ndarray, lag: int) -> float:
    T = len(d)
    dc = d - d.mean()
    v = dc @ dc / T
    for L in range(1, min(lag, T - 1) + 1):
        v += 2 * (1 - L / (lag + 1)) * (dc[L:] @ dc[:-L]) / T
    return float(np.sqrt(v / T)) if v > 0 else np.nan


def panel_dm(taban, model, maske=None, lag: int = 4) -> dict:
    """Model tabandan daha az hata veriyor mu? p tek yönlü, p_iki çift yönlü; iyilesme ve GA tabana orandır.

    maske verilirse yalnız o haftalar kullanılır (haftalar art arda dizilir). 8 gözlemden azsa sonuç NaN.
    """
    taban, model = _haftalik(taban), _haftalik(model)
    if maske is not None:
        taban, model = taban[maske], model[maske]
    d = taban - model
    n = len(d)
    bos = dict(iyilesme=np.nan, ga_alt=np.nan, ga_ust=np.nan, p=np.nan, p_iki=np.nan, n=n)
    if n < 8:
        return bos
    se = _hac_se(d, lag)
    m = taban.mean()
    bos.update(iyilesme=float(d.mean() / m), ga_alt=float((d.mean() - 1.96 * se) / m),
               ga_ust=float((d.mean() + 1.96 * se) / m))
    if np.isfinite(se) and se > 0:
        t = d.mean() / se
        bos.update(p=float(stats.t.sf(t, n - 1)), p_iki=float(2 * stats.t.sf(abs(t), n - 1)))
    return bos


def kume_p(taban, model, maske) -> tuple[float, int]:
    """maske içindeki her ardışık blok (kriz dönemi) bir küme: tek yönlü p (t, G−1 serbestlik) ve küme sayısı G."""
    maske = np.asarray(maske, bool)
    idx = np.flatnonzero(maske)
    if len(idx) == 0:
        return np.nan, 0
    d = (_haftalik(taban) - _haftalik(model))[idx]
    bloklar = np.split(d - d.mean(), np.flatnonzero(np.diff(idx) > 1) + 1)
    G = len(bloklar)
    if G < 2:
        return np.nan, G
    se = np.sqrt(G / (G - 1) * sum(b.sum() ** 2 for b in bloklar)) / len(d)
    return (float(stats.t.sf(d.mean() / se, G - 1)) if se > 0 else np.nan), G


def holm(p) -> np.ndarray:
    """Holm düzeltilmiş p değerleri (NaN korunur, aile büyüklüğüne sayılmaz)."""
    p = np.asarray(p, float)
    out = np.full(p.shape, np.nan)
    ok = np.flatnonzero(np.isfinite(p))
    sira = ok[np.argsort(p[ok])]
    m = len(sira)
    onceki = 0.0
    for j, i in enumerate(sira):
        onceki = max(onceki, (m - j) * p[i])
        out[i] = min(onceki, 1.0)
    return out


def _blok_indeks(T: int, blok: int, B: int, rng) -> np.ndarray:
    """Döngüsel hareketli blok bootstrap: (B, T) indeks."""
    k = int(np.ceil(T / blok))
    bas = rng.integers(0, T, (B, k))
    return ((bas[:, :, None] + np.arange(blok)) % T).reshape(B, -1)[:, :T]


def mcs(kayiplar, blok: int = 10, B: int = 2000, tohum: int = 0) -> np.ndarray:
    """Model Confidence Set (Hansen, Lunde, Nason 2011), T_max istatistiği. kayiplar: (T, M) hafta × model.

    Dönüş: her modelin MCS p değeri. p >= alfa olan modeller (1 − alfa) güven kümesindedir.
    """
    L = np.asarray(kayiplar, float)
    T, M = L.shape
    idx = _blok_indeks(T, blok, B, np.random.default_rng(tohum))
    ort = L.mean(axis=0)
    ort_b = np.stack([L[i].mean(axis=0) for i in idx])          # B × M
    kalan = list(range(M))
    p = np.ones(M)
    en_buyuk = 0.0
    while len(kalan) > 1:
        d = ort[kalan] - ort[kalan].mean()
        d_b = ort_b[:, kalan] - ort_b[:, kalan].mean(axis=1, keepdims=True) - d
        se = np.sqrt((d_b**2).mean(axis=0))
        se = np.where(se > 1e-12, se, np.inf)
        t = d / se
        p_adim = float(((d_b / se).max(axis=1) >= t.max()).mean())
        en_buyuk = max(en_buyuk, p_adim)
        cikan = kalan[int(np.argmax(t))]
        p[cikan] = en_buyuk
        kalan.remove(cikan)
    return p
