"""Ortak yardımcılar: veri, HAR girdileri, ayrım satırları, QLIKE, DM testi.

Plan: bulgular_melik/07_plan_graf_har_modelleri.md
"""

import importlib.util
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

HERE = Path(__file__).resolve().parent
PREV = HERE.parent / "oynaklik_yayilmasi_neural_granger_var_dy"
_spec = importlib.util.spec_from_file_location("gdy", PREV / "group_dy.py")
gdy = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gdy)

S = gdy.S
PANELS = {"12grup": gdy.Y12, "49sektor": gdy.Y49}
COMMON, MKT = gdy.COMMON, gdy.MKT
har = gdy.har


def target(Y: pd.DataFrame, h: int) -> pd.DataFrame:
    """t satırı: t+1..t+h haftalarının ortalama RV'sinin logu (h=1 → log RV_{t+1})."""
    lv = np.exp(Y)
    fut = sum(lv.shift(-k) for k in range(1, h + 1)) / h
    return np.log(fut)


def rows(Y: pd.DataFrame, h: int):
    """Ayrım satırları. Bir satır, tahmin edilen dönemin SON haftasının tarihine göre bölüme atanır
    (h=4'te hedefin tamamı aynı bölümde kalsın diye)."""
    tg = target(Y, h)
    dt = Y.index.to_series().shift(-h)
    ok = har(Y)[2].notna().all(axis=1) & tg.notna().all(axis=1)

    def r(a, b):
        return (ok & (dt >= a) & (dt <= b)).to_numpy()

    return {"train": r(*S["train"]), "val": r(*S["val"]), "test": r(*S["test"])}, tg


def own_feats(Y):
    """N tane (T × 3) dizi: son 1, 4, 13 haftanın ortalama log RV'si."""
    Yh = har(Y)
    return [np.nan_to_num(np.column_stack([h.iloc[:, k] for h in Yh])) for k in range(Y.shape[1])]


def common_feats():
    return np.nan_to_num(np.column_stack([h.to_numpy() for h in har(COMMON) + har(MKT)]))


def qlike(rv, rv_hat):
    x = rv / rv_hat
    return x - np.log(x) - 1


def level_from_log(f, s2):
    """Log ölçekte MSE ile tahmin edilmiş modelin seviye tahmini (lognormal düzeltme)."""
    return np.exp(f + s2 / 2)


def dm(la, lb, lags=4):
    """Tek yönlü DM: B, A'dan iyi mi? d = L_A − L_B (haftalık, düğüm ortalaması). Newey–West."""
    d = la - lb
    T = len(d)
    dc = d - d.mean()
    v = dc @ dc / T
    for L in range(1, lags + 1):
        v += 2 * (1 - L / (lags + 1)) * (dc[L:] @ dc[:-L]) / T
    st = d.mean() / np.sqrt(v / T)
    return float(st), float(1 - stats.t.cdf(st, T - 1))
