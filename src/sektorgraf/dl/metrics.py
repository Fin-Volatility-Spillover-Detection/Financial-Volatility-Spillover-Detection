"""Ortak metrikler (BASLANGIC.md §6.5). Bütün girdiler yüzde biriminde: y, yhat [T, N].

- RMSE
- R²_oos (Zero'ya göre): 1 − SSE_model / SSE_Zero = 1 − Σ(y − ŷ)² / Σy²
- Yön isabeti: sign(ŷ) = sign(y) oranı. ŷ = 0 (yön yok) yarım puan sayılır → Zero = %50.
- Diebold–Mariano: kare hata farkı, Harvey–Leybourne–Newbold düzeltmesi, Newey–West varyans.
"""

import math

import numpy as np
import pandas as pd


def rmse(y, yhat, axis=None):
    return np.sqrt(np.mean((y - yhat) ** 2, axis=axis))


def r2_oos(y, yhat, axis=None):
    return 1.0 - np.sum((y - yhat) ** 2, axis=axis) / np.sum(y ** 2, axis=axis)


def direction_accuracy(y, yhat, axis=None):
    s_y, s_h = np.sign(y), np.sign(yhat)
    score = np.where(s_h == 0, 0.5, (s_y == s_h).astype(float))
    valid = s_y != 0
    return np.sum(score * valid, axis=axis) / np.sum(valid, axis=axis)


def _norm_sf(z):
    return 0.5 * math.erfc(z / math.sqrt(2))


def diebold_mariano(e_a, e_b, h: int = 1, nw_lags: int | None = None) -> dict:
    """H0: iki modelin beklenen kare hatası eşit. d_t = e_a² − e_b² (çok sektörlüyse sektör ortalaması).

    stat > 0 → B modeli daha iyi. p_b_better: tek yönlü p (B daha iyi), p_two: çift yönlü.
    """
    e_a, e_b = np.asarray(e_a, float), np.asarray(e_b, float)
    d = e_a ** 2 - e_b ** 2
    if d.ndim == 2:
        d = d.mean(axis=1)
    T = len(d)
    lags = (h - 1) if nw_lags is None else nw_lags
    dc = d - d.mean()
    var = np.dot(dc, dc) / T
    for k in range(1, lags + 1):
        var += 2 * (1 - k / (lags + 1)) * np.dot(dc[k:], dc[:-k]) / T
    if var <= 0:
        return {"dm": 0.0, "p_b_better": 0.5, "p_two": 1.0, "T": T}
    stat = d.mean() / math.sqrt(var / T)
    stat *= math.sqrt((T + 1 - 2 * h + h * (h - 1) / T) / T)  # HLN düzeltmesi
    return {"dm": float(stat), "p_b_better": _norm_sf(stat), "p_two": 2 * _norm_sf(abs(stat)), "T": T}


def summarize(y, yhat) -> dict:
    """Havuzlanmış metrikler (bütün sektörler ve dönemler birlikte)."""
    return {
        "rmse": float(rmse(y, yhat)),
        "r2_oos": float(r2_oos(y, yhat)),
        "yon_isabeti": float(direction_accuracy(y, yhat)),
    }


def per_sector(y, yhat, sectors) -> pd.DataFrame:
    return pd.DataFrame({
        "rmse": rmse(y, yhat, axis=0),
        "r2_oos": r2_oos(y, yhat, axis=0),
        "yon_isabeti": direction_accuracy(y, yhat, axis=0),
    }, index=pd.Index(sectors, name="sektor"))
