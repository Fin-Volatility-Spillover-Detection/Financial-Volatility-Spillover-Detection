"""Kriz etiketinin hedef haftalara doğru düştüğü: bir hafta ileri, 104 hafta (ya da başka) kayma yok."""

import numpy as np
import pandas as pd

from sektorgraf.data.kriz import kriz_etiketi, kriz_kimligi


def _etiket(kriz_haftalari, bas="2000-01-07", n=60):
    idx = pd.date_range(bas, periods=n, freq="W-FRI")
    e = pd.DataFrame({"crisis": 0, "crisis_id": np.nan}, index=idx)
    e["crisis_id"] = e["crisis_id"].astype(object)
    for i in kriz_haftalari:
        e.iloc[i, 0] = 1
        e.iloc[i, 1] = "CR99"
    e.index.name = "week_end"
    return e


def test_satir_t_hedef_haftanin_etiketini_alir():
    e = _etiket([30, 31, 32])
    anahtar = e.index
    k = kriz_etiketi(anahtar, 1, e)
    assert list(np.where(k)[0]) == [29, 30, 31]          # tam 1 hafta önce; 0 ya da 104 hafta değil
    k4 = kriz_etiketi(anahtar, 4, e)
    assert list(np.where(k4)[0]) == [26, 27, 28, 29, 30, 31]   # t+1..t+4 içinde kriz varsa
    assert kriz_kimligi(anahtar, 1, e)[29] == "CR99" and kriz_kimligi(anahtar, 1, e)[28] == ""


def test_panel_isinma_payi_birakmasa_da_tarihe_gore_hizalanir():
    """Panel 104 hafta geç başlasa bile (beta ısınması) aynı takvim haftası aynı etiketi alır."""
    e = _etiket([30, 31, 32], n=200)
    tam = kriz_etiketi(e.index, 1, e)
    kesik = kriz_etiketi(e.index[104:], 1, e)
    assert np.array_equal(tam[104:], kesik)


def test_son_satirlar_basa_sarilmaz():
    e = _etiket([0, 1], n=10)                           # kriz yalnız ilk iki hafta
    k = kriz_etiketi(e.index, 3, e)
    assert not k[-3:].any()                             # np.roll olsaydı sondaki satırlar True olurdu


def test_iki_haftalik_donem_iki_haftadan_biri_krizse_kriz():
    e = _etiket([31], n=60)                             # tek kriz haftası
    anahtar = e.index[1::2]                             # iki haftada bir dönem sonu (1, 3, 5, ...)
    k = kriz_etiketi(anahtar, 1, e)
    hedef = np.where(k)[0]
    assert list(anahtar[hedef + 1]) == [e.index[31]] or list(anahtar[hedef + 1]) == [e.index[32]]
    assert len(hedef) == 1


def test_gercek_etiket_covid_ve_2008_dogru_haftalara_duser():
    anahtar = pd.date_range("1969-07-04", "2026-09-25", freq="W-FRI")
    k = kriz_etiketi(anahtar, 1)
    lab = pd.read_csv("crisis_labels_v0/data/labels/weekly_crisis_labels_v0.csv", parse_dates=["week_end"]).set_index("week_end")
    # COVID (CR46) 2020-02-20 başlar: 21 Şubat haftası kriz, bu yüzden 14 Şubat satırı işaretli, 7 Şubat değil
    assert lab.loc["2020-02-21", "crisis"] == 1
    assert k[anahtar == "2020-02-14"][0] and not k[anahtar == "2020-02-07"][0]
    # GFC (CR34) 2008-09-09 başlar: 12 Eylül haftası kriz → 5 Eylül satırı
    assert k[anahtar == "2008-09-05"][0] and not k[anahtar == "2008-08-29"][0]
    # her işaretli satırın ertesi haftası etikette kriz
    assert (lab["crisis"].reindex(anahtar[1:]).to_numpy()[k[:-1]] == 1).all()
    assert k.sum() == lab["crisis"].reindex(anahtar[1:]).fillna(0).sum()   # 104 kayma olsaydı toplam tutmazdı
