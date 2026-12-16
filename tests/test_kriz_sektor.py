"""Sektöre özel kriz ağırlığı maskesi ve t anında bilinen kriz özellikleri (sızıntı kontrolü dahil)."""

import numpy as np
import pandas as pd

from sektorgraf.config import load_config
from sektorgraf.data.kriz import kriz_araliklari, kriz_etiketi, kriz_kimligi
from sektorgraf.data.kriz_sektor import kriz_ozellikleri, kriz_sektorleri, sektor_maskesi

SEKTOR = ["Food", "Banks", "Oil", "Softw"]


def _aralik():
    return pd.DataFrame({
        "crisis_cluster_id": ["CR1", "CR2", "CR3"], "label": ["crisis", "crisis", "background_stress"],
        "type": ["energy_oil", "financial", "financial"], "origin_sector": ["Oil", "Market", "Banks"],
        "start": pd.to_datetime(["2000-02-01", "2000-06-01", "2000-01-01"]),
        "end": pd.to_datetime(["2000-03-01", "2000-07-01", "2000-12-01"])})


def _olay():
    return pd.DataFrame({"related_crisis_cluster": ["CR1", "CR1|CR2", np.nan],
                         "origin_sector": ["Banks", "Market", "Food"]})


def test_sektor_kumesi_origin_ve_olay_sektorleri_market_hepsi():
    s = kriz_sektorleri(_aralik(), _olay(), SEKTOR)
    assert s["CR1"] == {"Oil", "Banks"}            # origin + bağlı olayın sektörü; olayın "Market"i eklenmez
    assert s["CR2"] == set(SEKTOR)                 # kriz kaynağı Market: bütün sektörler
    assert "CR3" not in s                          # background_stress kriz sayılmaz


def test_maske_yalniz_kriz_haftasinda_ve_ortusen_krizlerin_birlesimi():
    s = {"CR1": {"Oil"}, "CR2": {"Banks"}}
    kid = np.array(["", "CR1", "CR1|CR2", "CR1", "CR3"], dtype=object)
    kriz = np.array([False, True, True, False, False])
    M = sektor_maskesi(kid, kriz, s, SEKTOR)
    assert M.shape == (5, 4)
    assert not M[[0, 3, 4]].any()
    assert list(M[1]) == [False, False, True, False]
    assert list(M[2]) == [False, True, True, False]


def test_kimligi_bulunamayan_kriz_haftasi_hata_verir():
    try:
        sektor_maskesi(np.array(["CR9"], dtype=object), np.array([True]), {"CR1": {"Oil"}}, SEKTOR)
    except ValueError:
        return
    raise AssertionError("ValueError bekleniyordu")


def test_gercek_etikette_her_kriz_haftasinin_sektor_kumesi_var():
    cfg = load_config()
    iv = kriz_araliklari(cfg)
    olay = pd.read_csv(cfg["paths"]["olay_listesi"])
    anahtar = pd.date_range("1969-07-04", "2026-09-25", freq="W-FRI")
    k, kid = kriz_etiketi(anahtar, 1), kriz_kimligi(anahtar, 1)
    hepsi = sorted({"Food", "Banks", "Oil", "Softw", "Fin", "Insur", "RlEst"})
    M = sektor_maskesi(kid, k, kriz_sektorleri(iv, olay, hepsi), hepsi)
    assert np.array_equal(M.any(axis=1), k)


def test_ozellikler_yalniz_baslangic_ve_turu_kullanir():
    anahtar = pd.date_range("2000-01-07", periods=40, freq="W-FRI")
    F, ad = kriz_ozellikleri(anahtar, _aralik(), pencere=8)
    assert ad == ["tur:energy_oil", "tur:financial", "kacinci_hafta"]
    i = anahtar.get_loc(pd.Timestamp("2000-02-04"))        # CR1 1 Şubat'ta başladı: ilk hafta
    assert list(F[i]) == [1, 0, 1 / 8]
    assert list(F[i - 1]) == [0, 0, 0]                     # background_stress (CR3) bayrak açmaz
    assert list(F[i + 7]) == [1, 0, 1.0] and list(F[i + 8]) == [0, 0, 0]
    bitis = _aralik().assign(end=pd.Timestamp("2030-01-01"))
    assert np.array_equal(F, kriz_ozellikleri(anahtar, bitis, pencere=8)[0])


def test_ozelliklerde_sizinti_yok_gelecek_krizler_gecmisi_degistirmez():
    iv = kriz_araliklari()
    anahtar = pd.date_range("1969-07-04", "2026-09-25", freq="W-FRI")
    F, ad = kriz_ozellikleri(anahtar, iv)
    for t in (500, 1500, 2600):
        bilinen = iv[iv.start <= anahtar[t]]
        G, ad2 = kriz_ozellikleri(anahtar[: t + 1], bilinen)
        for j, a in enumerate(ad2):
            assert np.array_equal(G[:, j], F[: t + 1, ad.index(a)])
