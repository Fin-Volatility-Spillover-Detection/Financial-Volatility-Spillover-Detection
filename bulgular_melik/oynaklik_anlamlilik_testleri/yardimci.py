"""Ortak yardımcılar: üç girdi türü (ham, CAPM, FF3), dönem panelleri, QLIKE, DM, Clark–West, BH, kriz etiketi.

Plan: bulgular_melik/18_plan_anlamlilik.md
"""

from functools import lru_cache
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

from sektorgraf.config import load_config
from sektorgraf.data.aggregate import period_keys
from sektorgraf.data.io import load_aligned
from sektorgraf.data.kriz import kriz_etiketi, kriz_kimligi  # noqa: F401  (testli sürüm src'de)
from sektorgraf.data.residuals import rolling_factor_model

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
OUT.mkdir(exist_ok=True)
REPO = HERE.parents[1]

# Bütün tarihler configs/config.yaml'dan gelir (tek kaynak); betiklerde elle tarih yazılmaz.
CFG = load_config()
BASLA = CFG["baslangic"]
EGITIM_SON, VAL, TEST = CFG["split"]["train"][1], tuple(CFG["split"]["val"]), tuple(CFG["split"]["test"])
ISINMA = tuple(CFG["deney"]["faktor_isinma"])
GIRDILER = ("ham", "capm", "ff3")


@lru_cache(maxsize=None)
def gunluk(girdi: str):
    """Günlük seri (ham getiri ya da artık) ve piyasa serisi."""
    sec, ff = load_aligned(CFG)
    if girdi == "ham":
        d = sec.loc[BASLA:]
    else:  # artıklar ısınma süresi kadar sonra başlar: ilk geçerli gün (config'teki başlangıçtan sonra)
        d = rolling_factor_model(sec, ff, girdi, *ISINMA)[0].loc[BASLA:]
        d = d.loc[d.notna().all(axis=1).idxmax():]
    return d, ff["Mkt-RF"].loc[d.index[0]:]


def _donem(df: pd.DataFrame, siklik: str):
    """Dönem içi ortalama günlük kare (×5 = haftalık ölçek) ve dönem sonu tarihi."""
    keys = period_keys(df.index, siklik)
    rv = (df**2).groupby(keys).mean() * 5
    son = pd.Series(df.index, index=keys).groupby(level=0).max()
    anahtar = pd.DatetimeIndex(rv.index)
    rv.index = pd.DatetimeIndex(son.loc[rv.index].values)
    return rv, anahtar


@lru_cache(maxsize=None)
def panel(girdi: str, siklik: str = "haftalik"):
    """Dönüş: Y (T × 49 log RV), MKT (log RV), dönem anahtarı (Cuma). Son kısmi dönem atılır."""
    d, m = gunluk(girdi)
    rv, anahtar = _donem(d, siklik)
    mrv, _ = _donem(m.to_frame("m"), siklik)
    tam = anahtar <= d.index.max()
    Y = np.log(rv[tam].clip(lower=1e-4))
    MKT = np.log(mrv[tam]["m"].clip(lower=1e-4))
    return Y, MKT, anahtar[tam]


def har(x, pencereler):
    return [x.rolling(w).mean() if w > 1 else x for w in pencereler]


def pencereler(siklik: str, uzun: bool = False):
    """HAR pencereleri (dönem sayısı): haftalık 1/4/13 (+26/52), 2 haftalık 1/2/6 (+13/26)."""
    if siklik == "haftalik":
        return (1, 4, 13, 26, 52) if uzun else (1, 4, 13)
    return (1, 2, 6, 13, 26) if uzun else (1, 2, 6)


def kendi(Y, siklik, uzun=False):
    Yh = har(Y, pencereler(siklik, uzun))
    return [np.nan_to_num(np.column_stack([h.iloc[:, k] for h in Yh])) for k in range(Y.shape[1])]


def ortak_ozellik(Y, MKT, siklik):
    c = Y.mean(axis=1)
    return np.nan_to_num(np.column_stack([h.to_numpy() for h in har(c, pencereler(siklik)) + har(MKT, pencereler(siklik))]))


def satirlar(Y, h: int, siklik: str):
    """t satırı: t+1..t+h ortalama RV'sinin logu. Bölüm, hedefin SON döneminin tarihine göre."""
    lv = np.exp(Y)
    hedef = np.log(sum(lv.shift(-k) for k in range(1, h + 1)) / h)
    dt = Y.index.to_series().shift(-h)
    isin_ = np.arange(len(Y)) >= pencereler(siklik, True)[-1]  # bütün modeller aynı satırlar
    ok = isin_ & hedef.notna().all(axis=1).to_numpy() & dt.notna().to_numpy()
    R = {
        "train": ok & (dt <= EGITIM_SON).to_numpy(),
        "val": ok & dt.between(*VAL).to_numpy(),
        "test": ok & dt.between(*TEST).to_numpy(),
    }
    return R, np.nan_to_num(hedef.to_numpy())


def qlike(rv, rv_hat):
    x = rv / rv_hat
    return x - np.log(x) - 1


def ols(X, y, fit):
    """Tek düğüm, log hedefte en küçük kareler. Dönüş: log tahmin (T), eğitim artık varyansı."""
    X1 = np.column_stack([np.ones(len(X)), X])
    b = np.linalg.lstsq(X1[fit], y[fit], rcond=None)[0]
    f = X1 @ b
    return f, (y - f)[fit].var()


def fit_hepsi(feats, y, fit):
    """Bütün düğümler. Dönüş: f (T × N), s² (N). Seviye tahmini = exp(f + s²/2)."""
    sonuc = [ols(feats[i], y[:, i], fit) for i in range(y.shape[1])]
    return np.column_stack([f for f, _ in sonuc]), np.array([s for _, s in sonuc])


def _nw_t(d, lags):
    T = len(d)
    if T < 8:
        return np.nan
    dc = d - d.mean()
    v = dc @ dc / T
    for L in range(1, min(lags, T - 1) + 1):
        v += 2 * (1 - L / (lags + 1)) * (dc[L:] @ dc[:-L]) / T
    return d.mean() / np.sqrt(v / T) if v > 0 else np.nan


def dm_p(kayip_taban, kayip_model, lags=4):
    """Tek yönlü DM p'si: model tabandan iyi mi? Kayıplar hafta (× düğüm) dizisi."""
    a = np.asarray(kayip_taban)
    b = np.asarray(kayip_model)
    d = (a - b).mean(axis=1) if a.ndim == 2 else a - b
    st = _nw_t(d, lags)
    return float(1 - stats.t.cdf(st, len(d) - 1)) if np.isfinite(st) else np.nan


def cw_p(y, f_taban, f_model, lags=4):
    """Clark–West (iç içe modeller, log ölçekte MSE): büyük model küçükten iyi mi? Tek yönlü p."""
    d = ((y - f_taban) ** 2 - ((y - f_model) ** 2 - (f_taban - f_model) ** 2)).mean(axis=1)
    st = _nw_t(d, lags)
    return float(1 - stats.norm.cdf(st)) if np.isfinite(st) else np.nan


def bh(p):
    """Benjamini–Hochberg q değerleri (NaN'lar korunur)."""
    p = np.asarray(p, float)
    q = np.full(p.shape, np.nan)
    ok = np.isfinite(p)
    v = p[ok]
    if v.size == 0:
        return q
    sira = np.argsort(v)
    ham = v[sira] * v.size / np.arange(1, v.size + 1)
    ham = np.minimum.accumulate(ham[::-1])[::-1]
    geri = np.empty_like(ham)
    geri[sira] = np.clip(ham, 0, 1)
    q[ok] = geri
    return q


def test_parcalari(tarih_index, test, kriz):
    """Test alt kümeleri: tümü, kriz, normal, eşit uzunlukta normal, ve adlı krizler."""
    parca = {"tum": test, "kriz": test & kriz, "normal": test & ~kriz}
    # eşit uzunlukta normal: her kriz bloğu için hemen önceki aynı sayıda kriz dışı test haftası
    esit = np.zeros_like(test)
    idx = np.where(parca["kriz"])[0]
    bloklar = np.split(idx, np.where(np.diff(idx) > 1)[0] + 1) if len(idx) else []
    for b in bloklar:
        aday = [t for t in range(b[0] - 1, -1, -1) if test[t] and not kriz[t] and not esit[t]]
        if len(aday) < len(b):
            aday += [t for t in range(b[-1] + 1, len(test)) if test[t] and not kriz[t] and not esit[t]]
        esit[aday[: len(b)]] = True
    parca["normal_esit"] = esit
    hedef_tarih = pd.Series(tarih_index).shift(-1)
    for ad, (a, b) in {
        "covid_2020": ("2020-02-20", "2020-06-30"),
        "faiz_2022": ("2022-02-24", "2022-09-16"),
        "banka_2023": ("2023-03-08", "2023-05-05"),
        "tarife_2025": ("2025-04-02", "2025-05-30"),
    }.items():
        parca[ad] = test & hedef_tarih.between(a, b).to_numpy()
    return parca
