"""Task 2 testleri: pencereler, M2 üstüne sıfır başlangıç, ölçeklemenin yalnızca eğitimden yapılması."""

import numpy as np

from egitim import egit, hazirla, pencereler


def test_pencere_gelecege_bakmaz():
    Z = np.arange(20, dtype=float)[:, None]
    W = pencereler(Z, 4)
    assert W.shape == (20, 4, 1)
    assert W[10, :, 0].tolist() == [7, 8, 9, 10]
    assert W[1, :, 0].tolist() == [0, 0, 0, 1]


def _sentetik(T=300, N=3, seed=0):
    rng = np.random.default_rng(seed)
    y = rng.normal(size=(T, N))
    Zs = rng.normal(size=(T, N + 1))
    idx = np.arange(T)
    R = {"train": idx < 200, "val": (idx >= 200) & (idx < 250), "test": idx >= 250}
    F = 0.5 * y + rng.normal(scale=0.5, size=(T, N))
    s2 = np.var((y - F)[R["train"]], axis=0)
    m = {"F": F, "s2": s2, "seviye": np.exp(F + s2 / 2)}
    return {"Zs": Zs, "y": y, "R": R, "mu_y": y[R["train"]].mean(0), "sd_y": y[R["train"]].std(0),
            "M1": m, "M2": m, "isimler": [f"s{i}" for i in range(N)]}


def test_sifir_baslangic_m2_verir():
    v = _sentetik()
    for tur in ("iT", "iT-oz", "PatchTST"):
        r = egit(v, tur, "M2", L=8, d=16, katman=1, tohum=0, max_ep=0)
        assert np.allclose(r["seviye"], v["M2"]["seviye"], rtol=1e-5, atol=1e-6), tur


def test_olcekleme_yalnizca_egitim():
    v = hazirla("12grup", 1)
    Zt = v["Zs"][v["R"]["train"]]
    assert np.abs(Zt.mean(0)).max() < 1e-6
    assert np.abs(Zt.std(0) - 1).max() < 1e-6
    assert v["Zs"].shape[1] == v["y"].shape[1] + 1


def test_mse_olcutu_getiri_icin():
    v = _sentetik()
    r = egit(v, "iT", "tek", L=8, d=16, katman=1, tohum=0, max_ep=2, olcut="mse")
    val = v["R"]["val"]
    assert np.isclose(r["val_qlike"], ((v["y"][val] - r["f"][val]) ** 2).mean(), rtol=1e-5)
