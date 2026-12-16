"""Genişleyen pencere ile geriye dönük test: katlar, birleştirme ağırlığı ve QLIKE ile doğrusal fit."""

import numpy as np
import pandas as pd


def katlar(hedef_tarih, ok, ilk: int = 1990, val_yil: int = 5):
    """Her Y yılı için satır maskeleri: sec (≤ Y−val_yil), val (son val_yil yıl), tam (≤ Y), test (Y+1).

    hedef_tarih: her satırın HEDEF döneminin tarihi. ok: kullanılabilir satırlar.
    """
    yil = pd.DatetimeIndex(hedef_tarih).year.to_numpy()
    ok = np.asarray(ok, bool) & pd.notna(pd.DatetimeIndex(hedef_tarih))
    for Y in range(ilk, int(yil[ok].max())):
        yield Y, {"sec": ok & (yil <= Y - val_yil), "val": ok & (yil > Y - val_yil) & (yil <= Y),
                  "tam": ok & (yil <= Y), "test": ok & (yil == Y + 1)}


def lambda_sec(a, b, kayip, izgara=tuple(np.round(np.linspace(0, 1, 11), 1))) -> float:
    """(1 − λ)·a + λ·b birleşiminin kaybını en aza indiren λ (λ = 1: yalnız b). kayip: tahmin → sayı."""
    return float(min(izgara, key=lambda s: kayip((1 - s) * a + s * b)))


def qlike_fit(Z, y, w, adim: int = 50) -> np.ndarray:
    """Ağırlıklı QLIKE'yi en aza indiren katsayılar: log tahmin g = Z b, kayıp exp(y − g) − (y − g) − 1.

    y log RV'dir. Dışbükey problem; Newton adımı (gerekirse yarılanarak). Başlangıç: ağırlıklı en küçük kareler.
    """
    sw = np.sqrt(w)
    b = np.linalg.lstsq(Z * sw[:, None], y * sw, rcond=None)[0]
    b[0] += np.log(np.average(np.exp(np.clip(y - Z @ b, -30, 30)), weights=w))   # seviye düzeltmesi (Z[:, 0] sabit)

    def kayip(b):
        e = y - Z @ b
        return np.sum(w * (np.exp(np.clip(e, -30, 30)) - e))

    for _ in range(adim):
        u = np.exp(np.clip(y - Z @ b, -30, 30))
        g = Z.T @ (w * (1 - u))
        H = (Z * (w * u)[:, None]).T @ Z
        yon = np.linalg.solve(H + 1e-10 * np.eye(len(b)), g)
        boy, eski = 1.0, kayip(b)
        while boy > 1e-6 and kayip(b - boy * yon) > eski:
            boy /= 2
        b = b - boy * yon
        if np.abs(boy * yon).max() < 1e-10:
            break
    return b
