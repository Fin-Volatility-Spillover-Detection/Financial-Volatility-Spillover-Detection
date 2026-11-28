# Ham veri

Bu klasöre şu dosyalar konur (değiştirilmez, sadece okunur):

| Dosya | İçerik | Kaynak |
|---|---|---|
| `49_sektor_gunluk_getiri_temiz.csv` | 49 sektörün günlük getirisi (%), **value-weighted**, 1926-07 – 2026-09 | Kenneth R. French Data Library |
| `ff3_daily_clean.csv` | Mkt-RF, SMB, HML, RF (%) | Kenneth R. French Data Library |
| `Siccodes49.txt` (repoda yok) | SIC kodu → sektör eşlemesi | Kenneth R. French Data Library |
| `ads_index_gunluk.csv` | Aruoba–Diebold–Scotti iş koşulları endeksi (günlük, takvim günü, 1960-03-01 – 2026-11-21) ve `RECBARS` (NBER resesyon günü = 1) | Federal Reserve Bank of Philadelphia, "Most Current Vintage", 25 Kasım 2026'da indirildi |

Notlar:
- Birim yüzde: `0.45` = %0,45. Bileşik hesapta `(1 + r/100)`.
- Sektör dosyasının ilk sütun adında gizli bir BOM karakteri var; `data/io.py` bunu temizliyor.
- Erken dönemde bazı sektörler boş (henüz yoklar). 1979 sonrası eksik değer yok.
- Sektör getirileri value-weighted (teyit edildi); piyasa faktörü (Mkt-RF) de value-weighted olduğu için tutarlı.

ADS notları (henüz ekip kararıyla `BASLANGIC.md`'ye işlenmedi; ön analiz: `bulgular_melik/oynaklik_ads_rejim_dy_neural_granger/`):
- Kaynak: https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/ads (xlsx → CSV; değerler 6 ondalığa yuvarlandı, başka değişiklik yok; tarih biçimi `YYYY:MM:DD` → `YYYY-MM-DD`).
- 0 = ortalama iş koşulları; negatif = ortalamanın altı. Hafta sonları da dahil (takvim günü).
- **Geriye dönük düzeltilir.** Bu dosya en güncel sürümdür; geçmiş değerler o gün bilinmeyen bilgileri içerir. Tahmin modeline girdi olarak kullanılırsa look-ahead olur. Sadece dönem etiketlemek / yorum için kullanılmalı.
- Gerçek zamanlı sürümler (vintage arşivi, 2008-12'den itibaren haftalık, ~200 MB) repoda yok; aynı sayfadan `ADS_All_Vintages-zip.zip`.
