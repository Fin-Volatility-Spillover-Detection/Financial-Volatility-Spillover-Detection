"""Doğrulanmış olay listesinden haftalık özellikler üretir (plan 17, aşama 2–3).

Çıktılar (veri/):
  hafta_tur_K{K}.csv       F2: olay türü başına 0/1 (o hafta bu türden aktif olay var mı) + piyasa geneli olay
  hafta_sektor_K{K}.csv    F2-s: 48 sektör başına 0/1 (sektörü doğrudan vuran aktif olay var mı)
  hafta_metin_K{K}.csv     Hocanın "dönem özet cümlesi": o hafta aktif bütün olaylar tek metinde

Zamanlama (look-ahead yok):
  - Hafta etiketleri oynaklık dosyasındaki son işlem günüdür (W-FRI).
  - Olay, başlangıç tarihi ≤ hafta etiketi olan ilk haftadan itibaren görünür. Hafta sonu duyurulan olay
    sonraki haftaya yazılır (ihtiyatlı seçim).
  - Aktif pencere: başlangıç haftası dahil K hafta. Bitiş tarihi kullanılmaz: bazı olayların süresi yıllarca
    (örneğin 10 yıllık silah yasağı); bayrak şokun kendisini işaretlemeli, düzenlemenin yürürlük süresini değil.
  - t satırındaki özellik, t sonunda bilinen bilgidir; model bunu t+1..t+h hedefi için kullanır.

Çalıştırma (bu klasörden): ../../.venv/bin/python ozellik_uret.py
"""

import numpy as np
import pandas as pd

from ortak import SEKTOR_ADI, TURLER, VERI
from sektorgraf.config import load_config
from sektorgraf.data.splits import load_processed

PENCERELER = (1, 4, 13)


def hafta_etiketleri():
    rv = load_processed(load_config(), "oynaklik_rv_ff3_haftalik_1985.csv")
    return rv.index


def aktif_matris(olaylar, etiketler, K):
    """olay × hafta boolean matrisi."""
    bas = np.searchsorted(etiketler.values, pd.to_datetime(olaylar.baslangic).values, side="left")
    A = np.zeros((len(olaylar), len(etiketler)), dtype=bool)
    for i, b in enumerate(bas):
        A[i, b:b + K] = True  # b = len(etiketler) ise (veri sonrası olay) boş kalır
    return A


def ozet_metin(aktif_olaylar):
    if aktif_olaylar.empty:
        return "No major event this week."
    parcalar = [f"{r.ad} ({r.tur.replace('_', ' ')}; sectors: {r.sektorler.replace(';', ', ') or 'whole market'})"
                for r in aktif_olaylar.itertuples()]
    return "Active events this week: " + "; ".join(parcalar) + "."


def main():
    olaylar = pd.read_csv(VERI / "olaylar.csv", dtype=str).fillna("")
    etiketler = hafta_etiketleri()
    for K in PENCERELER:
        A = aktif_matris(olaylar, etiketler, K)
        tur = pd.DataFrame({t: A[(olaylar.tur == t).to_numpy()].any(0) for t in TURLER}, index=etiketler)
        tur["kapsam_piyasa"] = A[(olaylar.kapsam == "piyasa").to_numpy()].any(0)
        sek = pd.DataFrame({s: A[olaylar.sektorler.str.split(";").apply(lambda x, s=s: s in x).to_numpy()].any(0)
                            for s in SEKTOR_ADI}, index=etiketler)
        metin = pd.Series([ozet_metin(olaylar[A[:, j]]) for j in range(len(etiketler))],
                          index=etiketler, name="metin")
        tur.astype(int).to_csv(VERI / f"hafta_tur_K{K}.csv", index_label="Date")
        sek.astype(int).to_csv(VERI / f"hafta_sektor_K{K}.csv", index_label="Date")
        metin.to_csv(VERI / f"hafta_metin_K{K}.csv", index_label="Date")
        print(f"K={K:2d}: en az bir aktif olay olan hafta {int(A.any(0).sum())}/{len(etiketler)}, "
              f"sektör-hafta bayrağı oranı {sek.to_numpy().mean():.3f}")


if __name__ == "__main__":
    main()
