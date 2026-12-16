"""Genişleyen pencere serilerinin düz HAR'a göre farkları (DOKUMAN_OZET.md için).

Kullanım:  python 19_har_farklari.py          → out/19_har_farklari.csv

Keşif amaçlıdır: ön kayıtlı karşılaştırmalar (RAPOR bölüm 16) HAR + ortak'a karşıdır; bu tablo sonuçlar
görüldükten sonra hesaplandı. p tek yönlü panel DM, q her (sıklık, gecikme, ölçü, hafta kümesi) içinde BH.
"""

import importlib

from yardimci import OUT

A = importlib.import_module("18_analiz")

SERILER = ["HAR (ağ.)", "HAR+ortak", "HAR+ortak (ağ.)", "iT", "iT (ağ.)", "Ortalama eşit", "Ortalama eşit (ağ.)",
           "Ortalama seçilmiş", "Ortalama seçilmiş (ağ.)",
           "HAR (sektör ağ., W=1 dahil)", "HAR+ortak (sektör ağ., W=1 dahil)", "iT (sektör ağ., W=1 dahil)",
           "HAR+ortak [QLIKE]", "HAR+ortak [QLIKE] (ağ.)", "iT [QLIKE]", "iT [QLIKE] (ağ.)", "HAR+ortak+kriz"]

if __name__ == "__main__":
    t = A.karsilastirmalar(["temel", "ortalama", "sektor", "qlike", "ozellik"], SERILER, lambda ad: "HAR")
    t.to_csv(OUT / "19_har_farklari.csv", index=False, float_format="%.6f")
    print(len(t), "satır →", OUT / "19_har_farklari.csv")
