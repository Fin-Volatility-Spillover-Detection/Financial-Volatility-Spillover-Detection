"""Panel Diebold–Mariano, blok kümeli p, Holm ve Model Confidence Set."""

import numpy as np
from scipy import stats

from sektorgraf.evaluation.testler import holm, kume_p, mcs, panel_dm


def test_panel_dm_sektorleri_hafta_icinde_ortalar():
    rng = np.random.default_rng(0)
    taban = rng.gamma(2, 1, (300, 5))
    model = taban - 0.1 + rng.normal(0, 0.05, (300, 5))
    r = panel_dm(taban, model, lag=0)
    d = (taban - model).mean(axis=1)
    se = np.sqrt(((d - d.mean()) ** 2).mean() / len(d))
    assert r["n"] == 300
    assert np.isclose(r["iyilesme"], d.mean() / taban.mean())
    assert np.isclose(r["ga_alt"], (d.mean() - 1.96 * se) / taban.mean())
    assert np.isclose(r["p"], 1 - stats.t.cdf(d.mean() / se, 299))
    assert np.isclose(r["p_iki"], 2 * (1 - stats.t.cdf(abs(d.mean() / se), 299)))


def test_panel_dm_maske_ve_az_gozlem():
    taban, model = np.arange(20.0) + 1, np.arange(20.0)
    assert panel_dm(taban, model, maske=np.arange(20) < 10)["n"] == 10
    assert np.isnan(panel_dm(taban, model, maske=np.arange(20) < 5)["p"])


def test_hac_pozitif_otokorelasyonda_standart_hata_buyur():
    rng = np.random.default_rng(1)
    e = rng.normal(0, 1, 2000)
    d = np.convolve(e, np.ones(5) / 5, mode="same") + 0.05
    taban, model = d + 10, np.full(len(d), 10.0)
    assert panel_dm(taban, model, lag=8)["p"] > panel_dm(taban, model, lag=0)["p"]


def test_kume_p_ardisik_kriz_haftalarini_tek_kume_sayar():
    maske = np.zeros(30, bool)
    maske[[2, 3, 4, 10, 11, 20, 21, 22, 23]] = True
    d = np.zeros(30)
    d[maske] = [1, 1, 1, 2, 2, 0, 0, 1, 1]
    p, g = kume_p(d, np.zeros(30), maske)
    x = d[maske]
    toplam = np.array([3, 4, 2]) - x.mean() * np.array([3, 2, 4])
    se = np.sqrt(3 / 2 * (toplam**2).sum()) / len(x)
    assert g == 3
    assert np.isclose(p, 1 - stats.t.cdf(x.mean() / se, 2))


def test_holm():
    assert np.allclose(holm([0.01, 0.04, 0.03, np.nan])[:3], [0.03, 0.06, 0.06])
    assert np.isnan(holm([0.01, np.nan])[1])
    assert holm([0.6, 0.9]).max() <= 1


def test_mcs_kotu_modeli_eler_esit_modelleri_tutar():
    rng = np.random.default_rng(2)
    ortak = rng.gamma(2, 1, 600)
    L = np.column_stack([ortak + rng.normal(0, 0.1, 600), ortak + rng.normal(0, 0.1, 600),
                         ortak + 0.5 + rng.normal(0, 0.1, 600)])
    p = mcs(L, blok=5, B=500, tohum=0)
    assert p[2] < 0.01
    assert p[0] > 0.10 and p[1] > 0.10
    assert p.max() == 1.0                      # son kalan modelin p'si 1
