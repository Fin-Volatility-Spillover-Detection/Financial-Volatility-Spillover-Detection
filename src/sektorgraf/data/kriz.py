"""Kriz etiketleri (Alperen v0, crisis_labels_v0) → deney satırlarına hizalama.

Kural: kriz bilgisi MODEL GİRDİSİ DEĞİLDİR; yalnızca kayıp ağırlığı ve kırılım (kriz / normal) içindir.
Satır t, t dönemi sonunda yapılan tahmindir; ağırlık ve kırılım HEDEF dönemin (t+1 … t+h) etiketinden gelir.

Hizalama tarihe göre yapılır (etiket dosyası `week_end` Cuma'sıyla birleştirilir), konuma göre değil;
bu yüzden panelin kaç hafta ısınma payı bıraktığından (ör. 104 haftalık beta penceresi) etkilenmez.
"""

import numpy as np
import pandas as pd

from sektorgraf.config import load_config


def _etiket(cfg=None) -> pd.DataFrame:
    cfg = cfg or load_config()
    return pd.read_csv(cfg["paths"]["kriz_haftalik"], parse_dates=["week_end"]).set_index("week_end")


def _donem_kriz(anahtar, etiket: pd.DataFrame, sutun: str) -> pd.Series:
    """Her dönem için o dönemin etiketi. anahtar: dönem sonu Cuma'ları. 2 haftalıkta iki haftadan biri kriz ise kriz."""
    anahtar = pd.DatetimeIndex(anahtar)
    s = etiket[sutun].astype(object)
    cur = s.reindex(anahtar)
    iki_haftalik = len(anahtar) > 1 and np.median(np.diff(anahtar.values)) > np.timedelta64(10, "D")
    if iki_haftalik:
        onceki = s.reindex(anahtar - pd.Timedelta(days=7))
        onceki.index = anahtar
        if sutun == "crisis_id":
            return cur.where(cur.notna(), onceki)
        return pd.Series(np.maximum(cur.fillna(0).astype(int), onceki.fillna(0).astype(int)), index=anahtar)
    return cur


def kriz_etiketi(anahtar, h: int = 1, etiket: pd.DataFrame | None = None) -> np.ndarray:
    """Satır t için bool: hedef dönemlerinden (t+1 … t+h) biri kriz mi? anahtar: dönem sonu Cuma'ları (artan)."""
    etiket = _etiket() if etiket is None else etiket
    k = _donem_kriz(anahtar, etiket, "crisis").fillna(0).to_numpy().astype(bool)
    hedef = np.zeros(len(k), bool)
    for j in range(1, h + 1):
        hedef[:-j] |= k[j:]          # kaydırma; baştaki değerler sona sarılmaz
    return hedef


def kriz_kimligi(anahtar, h: int = 1, etiket: pd.DataFrame | None = None) -> np.ndarray:
    """Satır t için hedef dönemlerinin (t+1 … t+h) ilk kriz kimliği (crisis_id), yoksa ''. Kriz dışı hafta '' döner."""
    etiket = _etiket() if etiket is None else etiket
    kid = _donem_kriz(anahtar, etiket, "crisis_id").fillna("").astype(str).to_numpy()
    out = np.full(len(kid), "", dtype=object)
    for j in range(h, 0, -1):          # en yakın hedef dönem en son yazılır, yani önceliklidir
        out[:-j] = np.where(kid[j:] != "", kid[j:], out[:-j])
    return out


def kriz_araliklari(cfg=None) -> pd.DataFrame:
    """crisis_intervals_v0: kriz başına tür (type), kaynak sektör (origin_sector), tarihler. Etiketli kriz = label 'crisis'."""
    cfg = cfg or load_config()
    return pd.read_csv(cfg["paths"]["kriz_araliklari"], parse_dates=["start", "end"])
