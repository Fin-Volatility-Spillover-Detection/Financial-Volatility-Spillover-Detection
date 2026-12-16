"""Genişleyen pencere katları, birleştirme ağırlığı seçimi ve QLIKE ile doğrusal fit."""

import numpy as np
import pandas as pd

from sektorgraf.evaluation.yuruyen import katlar, lambda_sec, qlike_fit


def test_katlar_egitim_dogrulama_test_sirasi():
    dt = pd.Series(pd.date_range("1980-01-04", "1993-06-25", freq="W-FRI"))
    ok = np.ones(len(dt), bool)
    ok[:3] = False
    k = list(katlar(dt, ok, ilk=1990, val_yil=5))
    assert [y for y, _ in k] == [1990, 1991, 1992]
    y, m = k[0]
    yil = dt.dt.year.to_numpy()
    assert set(yil[m["sec"]]) == set(range(1980, 1986)) and not m["sec"][:3].any()
    assert set(yil[m["val"]]) == set(range(1986, 1991))
    assert np.array_equal(m["tam"], m["sec"] | m["val"])
    assert set(yil[m["test"]]) == {1991}
    assert not (m["tam"] & m["test"]).any()


def test_katlar_test_haftalari_ortusmez_ve_hepsini_kapsar():
    dt = pd.Series(pd.date_range("1980-01-04", "1993-06-25", freq="W-FRI"))
    ok = np.ones(len(dt), bool)
    toplam = sum(m["test"].astype(int) for _, m in katlar(dt, ok, ilk=1990))
    assert np.array_equal(toplam, (dt >= "1991-01-01").astype(int).to_numpy())


def test_lambda_sec_iyi_tahmine_agirlik_verir():
    y = np.linspace(0, 1, 50)
    mse = lambda f: ((y - f) ** 2).mean()  # noqa: E731
    assert lambda_sec(y + 1, y, mse) == 1.0
    assert lambda_sec(y, y + 1, mse) == 0.0
    assert lambda_sec(y - 1, y + 1, mse) == 0.5


def test_qlike_fit_kosullu_ortalamayi_bulur():
    """QLIKE'yi en aza indiren log tahmin, log E[RV]'dir; log OLS + s²/2 değil."""
    rng = np.random.default_rng(3)
    x = rng.normal(0, 1, 20000)
    rv = np.exp(0.2 + 0.5 * x) * rng.gamma(2.0, 0.5, 20000)     # E[RV | x] = exp(0.2 + 0.5 x)
    Z = np.column_stack([np.ones_like(x), x])
    b = qlike_fit(Z, np.log(rv), np.ones_like(x))
    assert np.allclose(b, [0.2, 0.5], atol=0.02)


def test_qlike_fit_agirlik_gradyani_sifirlar():
    rng = np.random.default_rng(4)
    Z = np.column_stack([np.ones(500), rng.normal(0, 1, (500, 3))])
    y = Z @ [0.1, 0.3, -0.2, 0.4] + rng.normal(0, 1.2, 500)
    w = rng.uniform(0.5, 3, 500)
    b = qlike_fit(Z, y, w)
    g = Z.T @ (w * (1 - np.exp(y - Z @ b)))
    assert np.abs(g).max() < 1e-6 * w.sum()
