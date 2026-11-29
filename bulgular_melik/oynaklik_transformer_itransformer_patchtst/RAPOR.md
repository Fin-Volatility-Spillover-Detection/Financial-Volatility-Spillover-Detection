# Transformer modelleri: iTransformer, iT-öz, PatchTST

> 29 Kasım 2026. Önceden kayıtlı plan: `../14_plan_transformer.md`. Uygulama planı: `UYGULAMA_PLANI.md`. Basit anlatım: `../15_transformer_sonuclari.md`.
> Eğitim Google Colab'da (T4 GPU) yapıldı. Yerel bilgisayar 4 paralel işte dondu, yarım kalan sonuçlar silindi.

## Kurulum (özet)

- **Hedef:** haftalık log oynaklık. h = 1 (ana) ve h = 4.
- **Paneller:** 12 grup (ana) ve 49 sektör. Piyasa oynaklığı ek bir token olarak giriyor.
- **Modeller:**
  - **iT:** iTransformer. Her sektör bir token, dikkat sektörler arasında çalışıyor.
  - **iT-öz:** Aynı model, ama dikkat maskeyle yalnızca token'ın kendisine bakıyor.
  - **PatchTST:** Kanal bağımsız, zamansal dikkat, 4 haftalık yamalar.
- **Kurulumlar:** "tek" (tek başına) ve "M2" (M2 tahmininin üstüne, çıkış sıfırdan başlar).
- **Ayar seçimi:** L ∈ {13, 26, 52}, d ∈ {32, 64}, katman ∈ {1, 2}. Doğrulama QLIKE'ına göre seçildi. Son model 5 tohumun ortalaması.
- **Seçilen geçmiş uzunluğu:** bütün modellerde **L = 52 hafta** (`out/secilen_ayarlar.json`).

## Sonuçlar

### Aşama 1: test, M2'ye göre QLIKE değişimi (`out/asama1_sonuc.csv`)

| Model | 12 grup, h=1 | 12 grup, h=4 | 49 sektör, h=1 | 49 sektör, h=4 |
|---|---|---|---|---|
| HAR (M1) | +%8,5 | +%10,6 | +%5,0 | +%4,3 |
| iT, tek başına | −%0,6 (p 0,40) | −%2,6 (p 0,22) | **−%5,1 (p < 0,001)** | **−%8,3 (p < 0,001)** |
| iT-öz, tek başına | +%4,2 | +%3,8 | +%0,3 | −%0,4 |
| PatchTST, tek başına | +%5,7 | +%4,8 | +%1,5 | −%0,1 |
| **iT, M2 üstüne** | **−%3,6 (p < 0,001)** | **−%6,7 (p < 0,001)** | **−%4,1 (p < 0,001)** | **−%7,3 (p < 0,001)** |
| iT-öz, M2 üstüne | −%3,7 (p < 0,001) | −%6,5 (p < 0,001) | −%2,9 (p < 0,001) | −%5,7 (p < 0,001) |
| PatchTST, M2 üstüne | −%4,2 (p 0,003) | −%7,3 (p 0,014) | −%3,3 (p < 0,001) | −%6,3 (p < 0,001) |
| iT, iT-öz'den iyi mi? (tek / M2, p) | 0,12 / 0,56 | 0,15 / 0,43 | 0,089 / 0,058 | 0,12 / 0,097 |

- **Ana hipotez H4 reddedildi.**
  - (i) iT (M2 üstüne), 12 grup ve h = 1'de M2'yi geçiyor: −%3,6, p = 0,0008.
  - (ii) Ama dikkati kapatılmış hâlinden iyi değil: p = 0,56.
- **Kazanç sektörler arası bilgiden gelmiyor.** M2 üstüne kurulan üç model de M2'yi %3–7 geçiyor. Diğer sektörleri görmeyen iT-öz ve PatchTST de aynı kazancı sağlıyor. Ortak nokta, 52 haftalık geçmiş ve doğrusal olmayan modelleme. M2 ise yalnızca 13 haftaya bakan doğrusal bir model.
- **"Tek başına" kurulumda sektörler arası dikkat işe yarıyor gibi görünüyor, ama nedeni ortak faktör.**
  - 49 sektörde iT −%5,1, iT-öz +%0,3.
  - "Tek başına" modellerin elinde M2'nin ortak oynaklık girdileri yok. iT bu bilgiyi diğer token'lara dikkat ederek kendisi kuruyor, iT-öz kuramıyor.
  - M2 üstüne kurulunca, yani ortak oynaklık verilince, fark küçülüyor ve anlamlılığını kaybediyor (p = 0,058–0,56).
- **Doğrulama şişmesi bu kez daha küçük.** Doğrulamadaki kazanç %5–12, testteki %3–7. İlk kez doğrulamadaki kazanç testte de büyük ölçüde korunuyor.

### Aşama 2: zaman kaydırma plasebosu (`out/asama2_plasebo.csv`)

iT, M2 üstüne, h = 1. Plasebo modelinde her token kendi geçmişini gerçek seriden, diğer token'ları zamanda kaydırılmış serilerden görüyor. 10 tekrar yapıldı.

| | Gerçek kazanç (test) | Plasebo ortalaması | Plasebo %95 | p |
|---|---|---|---|---|
| 12 grup | %3,56 | %3,12 | %3,52 | 0,18 |
| 49 sektör | %3,09 | %2,94 | %3,41 | 0,36 |

Senkronu bozulmuş "diğer sektörler" bilgisiyle eğitilen model de aynı kazancı sağlıyor. **Kazancın kaynağı, sektörün kendi geçmişi.**

### Aşama 3: dikkat grafı (`out/asama3_ozet.csv`, `out/asama3_dikkat_*.csv`)

| | 12 grup | 49 sektör |
|---|---|---|
| Ortalama dikkat, köşegen dışı (min / ort / maks) | 0,075 / 0,077 / 0,080 | 0,018 / 0,020 / 0,025 |
| Eşit dağılımda beklenen değer (1/token sayısı) | 0,077 | 0,020 |
| Tohumlar arası Spearman | 0,35 | 0,78 |
| Doğrulama ve test arası Spearman | 0,39 | 0,19 |
| Aynı hafta kısmi korelasyonuyla Spearman | −0,33 | −0,07 |
| Grup içi / gruplar arası ortalama dikkat | — | 0,020 / 0,020 (p 0,63) |

- **Dikkat neredeyse eşit dağılıyor.** Model her sektöre yaklaşık aynı ağırlığı veriyor. Yani dikkat mekanizması bir "ortalama" alıyor. Bu, GNNHAR'daki tam graf bulgusunun (`08`) transformer'daki karşılığı: ortak faktör.
- **Küçük farklar kararlı değil ve alt sektör yapısıyla örtüşmüyor.**
  - 49 sektörde tohumlar arası uyum yüksek (0,78), ama doğrulama ve test dönemleri arasında tutmuyor (0,19).
  - Aynı hafta kısmi korelasyonuyla ilişkisi yok ya da ters yönde.
  - Aynı gruptaki sektörlere daha fazla dikkat edilmiyor.

### Aşama 4: getiri yan denemesi (`out/asama4_getiri.csv`)

Haftalık FF3 getiri artıkları, 49 sektör, h = 1, test:

| Model | Zero'ya göre R² | Yön isabeti |
|---|---|---|
| iTransformer | −%0,14 | %51,2 |
| PatchTST | −%0,06 | %51,1 |

Ekibin Zero ve AR sonucuyla aynı (AR: R² −%0,09, yön %50,5). Getiride transformer da sinyal bulmuyor.

## Sonuç

1. **Transformer'lar M2 çıtasını testte anlamlı biçimde geçen ilk model ailesi.** Kazanç 1 haftalık ufukta %3–5, 4 haftalık ufukta %6–8. HAR'a göre %9–16.
2. **Kazancın kaynağı sektörler arası bilgi değil, sektörün kendi uzun geçmişinin doğrusal olmayan modellenmesi.** Bunu üç ayrı kontrol gösteriyor:
   - dikkati kapatılmış iTransformer,
   - PatchTST,
   - zaman kaydırma plasebosu.
3. **Dikkat ağırlıkları neredeyse eşit.** iTransformer'ın sektörler arası kısmı bir ortalama gibi çalışıyor, yani yine ortak faktör.
4. **Ana hipotez reddedildi.** Ama tez için yeni ve olumlu bir bulgu çıktı: sektöre özgü oynaklığın tahmininde, HAR'ın 13 haftalık penceresinin ötesindeki uzun geçmiş bilgi taşıyor.

## Önerilen sonraki kontrol

**Uzun HAR:** M2'ye 26 ve 52 haftalık ortalamaları ekleyen doğrusal bir model. Kazancın ne kadarı yalnızca daha uzun geçmişten geliyor, ne kadarı doğrusal olmayan modellemeden? Hesaplaması ucuz, dakikalar sürer.

## Dosyalar

| Dosya | İçerik |
|---|---|
| `modeller.py`, `test_modeller.py` | iT, iT-öz, PatchTST, plasebo akışı ve 5 test |
| `egitim.py`, `test_egitim.py` | Veri, pencereler, eğitim (CPU/GPU) ve 4 test |
| `asama1_egitim.py` | Izgara, son modeller ve DM testi. `--birlestir` panel/h çıktılarını tek dosyada toplar |
| `asama2_plasebo.py`, `asama3_dikkat_grafi.py`, `asama4_getiri.py` | Plasebo, dikkat grafı, getiri |
| `grafikler.py` | `grafikler/01_transformer_test.png`, `02_dikkat_12grup.png` |
| `colab_kosucu.py` | Colab'da bütün aşamaları sırayla çalıştıran betik (`colab exec -f colab_kosucu.py`; proje `/content/proje` altına yüklenmiş olmalı) |
| `UYGULAMA_PLANI.md` | Adım adım uygulama planı (testler, arayüzler) |
| `out/` | Sonuç tabloları. `tahmin_*.npz` git dışı |
| `loglar/` | Colab çalıştırma çıktıları |

**Çalıştırma** (bu klasörün içinden; GPU varsa otomatik kullanılır):

```bash
../../.venv/bin/python -m pytest -q                      # 9 test
../../.venv/bin/python asama1_egitim.py 12grup 1         # sonra 12grup 4, 49sektor 1, 49sektor 4
../../.venv/bin/python asama1_egitim.py --birlestir
../../.venv/bin/python asama2_plasebo.py
../../.venv/bin/python asama3_dikkat_grafi.py
../../.venv/bin/python asama4_getiri.py
../../.venv/bin/python grafikler.py
```

Colab T4'te toplam süre yaklaşık 41 dakika (iki paralel işle). Yerel CPU'da 4 paralel iş çalıştırmayın, bilgisayar donabilir.
