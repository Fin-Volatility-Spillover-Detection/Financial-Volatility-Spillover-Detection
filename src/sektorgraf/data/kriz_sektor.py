"""Kriz etiketinden (a) sektöre özel kayıp ağırlığı maskesi ve (b) t anında bilinen basit kriz özellikleri.

Etiketlerde "etkilenen sektörler" listesi yoktur. Bir krizin sektör kümesi şöyle kurulur: krizin origin_sector'ü
"Market" ise bütün sektörler; değilse origin_sector ile o krize bağlı olayların (related_crisis_cluster) "Market"
dışındaki origin_sector'leri. Maske yalnız KAYIP AĞIRLIĞINDA kullanılır, model girdisi değildir.
"""

import numpy as np
import pandas as pd


def kriz_sektorleri(araliklar: pd.DataFrame, olaylar: pd.DataFrame, sektorler) -> dict:
    """Dönüş: {kriz kimliği: sektör adları kümesi}, yalnız label == 'crisis' aralıkları için."""
    bagli: dict[str, set] = {}
    for _, o in olaylar.dropna(subset=["related_crisis_cluster", "origin_sector"]).iterrows():
        for cid in str(o["related_crisis_cluster"]).split("|"):
            bagli.setdefault(cid, set()).add(o["origin_sector"])
    out = {}
    for _, r in araliklar[araliklar["label"] == "crisis"].iterrows():
        cid, o = r["crisis_cluster_id"], r["origin_sector"]
        out[cid] = set(sektorler) if o == "Market" else ({o} | bagli.get(cid, set())) & set(sektorler)
    return out


def sektor_maskesi(kid, kriz, kumeler: dict, sektorler) -> np.ndarray:
    """(T × N) bool: satır t'nin hedef haftası kriz VE sektör o haftanın krizlerinden birinin kümesinde.

    kid: hedef haftanın kriz kimliği ("CR46|CR47" olabilir); kriz: hedef haftanın kriz etiketi (bool).
    """
    sutun = {s: j for j, s in enumerate(sektorler)}
    M = np.zeros((len(kriz), len(sektorler)), bool)
    for t in np.flatnonzero(kriz):
        secili = set().union(*(kumeler.get(c, set()) for c in str(kid[t]).split("|")))
        if not secili:
            raise ValueError(f"kriz haftasının sektör kümesi bulunamadı: satır {t}, kimlik {kid[t]!r}")
        M[t, [sutun[s] for s in secili]] = True
    return M


def kriz_ozellikleri(anahtar, araliklar: pd.DataFrame, pencere: int = 26):
    """t haftası sonunda bilinen kriz özellikleri (T × (tür sayısı + 1)) ve sütun adları.

    Yalnız `start`, `type`, `label` kullanılır; `end` hiç kullanılmaz. Bayrak, kriz başladıktan sonra `pencere`
    dönem açık kalır. Son sütun: en son başlayan krizin kaçıncı dönemi / pencere (pencere dışında 0).
    Uyarı: v0 başlangıç tarihleri sonradan belirlenmiştir (bkz. RAPOR); "o gün biliniyordu" garantisi vermez.
    """
    anahtar = pd.DatetimeIndex(anahtar)
    iv = araliklar[araliklar["label"] == "crisis"]
    turler = sorted(iv["type"].unique())
    F = np.zeros((len(anahtar), len(turler) + 1))
    yas = np.full(len(anahtar), np.inf)
    for _, r in iv.iterrows():
        ilk = anahtar.searchsorted(r["start"])                 # start <= anahtar[t] olan ilk dönem
        for t in range(ilk, min(ilk + pencere, len(anahtar))):
            F[t, turler.index(r["type"])] = 1
            yas[t] = min(yas[t], t - ilk + 1)
    F[:, -1] = np.where(np.isfinite(yas), yas / pencere, 0.0)
    return F, [f"tur:{t}" for t in turler] + ["kacinci_hafta"]
