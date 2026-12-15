# Anlamlılık testleri: bütün deneyler ve toplantıdaki iddialar

> 13–14 Aralık 2026, `melik-anlamlilik` dalı. Basit anlatım: `../19_anlamlilik_sonuclari.md`. Plan: `../18_plan_anlamlilik.md`.
> Bu çalışma **keşif amaçlıdır**: test dönemi (2019–2026) daha önce defalarca kullanıldı.
> **15 Aralık notu:** bölüm 1–14 ilk koşulardır (ham ve FF3 satırları 1970-07 başlangıçlı, bölüm 12'de 1969-07). Başlangıç artık tek yerden
> (`configs/config.yaml → baslangic` = 1969-07-01) okunuyor; geçerli ana tablo en sondaki **bölüm 15**'tedir. Bölüm 6'daki FF3 dikkat bulgusu ve
> bölüm 7'deki embedding kriz kazancı **geçersiz sayılır** (ham veride ve Alperen'in kriz etiketiyle yok; bölüm 13.4, 13.6, 15.9).

## Sayılar nasıl okunur

- **Oran:** modelin hatası / karşılaştırılan modelin hatası. 0,96 = %4 daha az hata.
- **p:** gerçekte fark yokken bu kadar büyük bir farkın şansla çıkma olasılığı (tek yönlü Diebold–Mariano). 0,05 altı "anlamlı".
- **q:** p'nin, çok sayıda test yapıldığı için düzeltilmiş hali (Benjamini–Hochberg). Asıl bakılması gereken budur.
- Büyük fark anlamlı olmak zorunda değil, küçük p de büyük fark demek değil. COVID'de hata yarıya inip p = 0,09 kalabiliyor
  (birkaç uç hafta her şeyi belirliyor); tam graf %0,00 iyileştirip p < 0,001 verebiliyor.

## 1. Kısa cevaplar

| Soru / iddia | Sonuç |
|---|---|
| Ham veride sektörler arası anlamlı ilişkiler var | Ortak oynaklık kontrol edilmeden 2352 çiftin 1832'si "anlamlı". Kontrol edilince 28'e iniyor ve testte yalnız 1'i tekrarlıyor |
| FF3 / CAPM ile ağ kayboluyor | Ortak kontrolle evet: tahmine katkı yok. İkili testlerde çok zayıf bir iz var (bölüm 4) |
| Diğer sektörler tahmini iyileştiriyor | Doğrusal modellerde hayır. 36 karşılaştırmanın en iyisi %0,5 |
| Transformer HAR + ortak'ı geçiyor | Evet, üç girdi türünde de. Ham veride daha az: %2 (h=1, p = 0,03), %6 (h=4, p = 0,09) |
| Transformer kazancı yalnız uzun geçmişten | Kısmen. Uzun HAR farkın yaklaşık yarısını alıyor, gerisi kalıyor |
| COVID'de HAR açık farkla geçiliyor | Bunu HAR + ortak da yapıyor: hata %38–49 daha az (p ≈ 0,09–0,11). Ağ kanıtı değil |
| Olay metni embedding'i işe yarıyor | Bütün testte anlamlı değil (p = 0,11–0,25). FF3'teki kriz kazancı kriz tanımına bağlı (bölüm 13.6) |
| 0/1 olay bayrakları | İşe yaramıyor (%5–6 daha kötü) |
| ADS girdisi | Anlamlı kazanç yok (look-ahead içerdiği halde) |
| Kriz haftalarına ağırlık vermek | Kriz hatası %4–8 az, anlamlı değil; normal haftalar kötü (bölüm 12) |
| Alperen'in olay listesi (olay çalışması ve model girdisi) | Sektörler arası yayılma ve tahmin kazancı gösterilemedi (bölüm 11, 14) |
| Haftalık mı, 2 haftalık mı | İkisinde de aynı tablo: diğer sektörlerden kazanç yok |
| Aynı hafta içinde sektörler birlikte hareket ediyor mu (öngörü değil) | Ham veride 49 sektörde evet, plaseboyu geçiyor; yönü belirlenemiyor (bölüm 13) |

## 2. Üç girdi türü, aynı kurallar

Kurulum (ilk koşu): 49 sektör, haftalık log oynaklık, eğitim 1970-07 – 2012, doğrulama 2013–2018, test 2019–2026.

**HAR + ortak, düz HAR'a karşı (h=1):**

| Girdi | Bütün test | Kriz haftaları | COVID |
|---|---|---|---|
| Ham | 0,906 (p = 0,12) | 0,720 (p = 0,11) | 0,620 (p = 0,11) |
| CAPM | 0,946 (p = 0,15) | 0,756 (p = 0,13) | 0,527 (p = 0,09) |
| FF3 | 0,938 (p = 0,10) | 0,750 (p = 0,12) | 0,508 (p = 0,09) |

Ortak oynaklık kriz dışında hiçbir şey katmıyor (oran ≈ 1,00); kazancın tamamı kriz haftalarından.

**iTransformer, HAR + ortak'a karşı (bütün test):**

| Girdi | h=1 | h=4 | Uzun HAR'a karşı (h=1 / h=4) |
|---|---|---|---|
| Ham | 0,983 (p = 0,03) | 0,943 (p = 0,09) | 0,989 (p = 0,09) / 0,967 (p = 0,09) |
| CAPM | 0,972 (p < 0,001) | 0,949 (p < 0,001) | 0,990 (p = 0,09) / 0,992 (p = 0,24) |
| FF3 | 0,958 (p < 0,001) | 0,927 (p < 0,001) | 0,978 (p = 0,002) / 0,973 (p = 0,06) |

Eski kurulumda (FF3, 1985'ten itibaren) iTransformer en iyi uzun HAR'ı 1–4 haftada %3–6 geçiyordu (p < 0,01).
Eğitim 1970'e uzayınca fark küçülüyor.

## 3. Diğer sektörler, doğrusal modeller

Lasso, korelasyon grafı, Diebold–Yılmaz grafı ve tam graf; hepsi HAR + ortak'ın üstüne.

- Hiçbiri HAR + ortak'ı %0,5'ten fazla geçmiyor.
- DY ve korelasyon grafları çoğunlukla hatayı artırıyor (FF3'te %1–7).
- Karıştırılmış (plasebo) graflardan ayırt edilemiyorlar (plasebo p 0,18–1,00).
- Clark–West testi bazı satırlarda p < 0,05 veriyor, ama kazanç binde birkaç; pratikte yok.
- Tam graf her yerde q < 0,05 verebiliyor, çünkü her hafta aynı yönde sıfıra çok yakın bir fark üretiyor (oran 1,0000).

Tam tablo: `out/2_girdi_turu.csv`.

## 4. İkili çiftler: "anlamlı ilişki"lerin kaçı gerçek

Her sıralı çift (j → i, 2352 çift) için doğrusal Granger testi. Plasebo: j serisi zamanda kaydırılmış (gerçek ilişki olamaz).

| Girdi | Ortak kontrolü | Eğitimde q < 0,05 | Plasebo | Testte de iyileşen (p < 0,05) | Plasebo |
|---|---|---|---|---|---|
| Ham | yok | **1832** | 1 | 365 (355'i testte **kötüleşiyor**) | 0 |
| Ham | var | 28 | 0–1 | 1 | 0 |
| CAPM | yok | 1994 | 0 | 518 (501 kötüleşiyor) | 0 |
| CAPM | var | 82 | ort. 42, en çok 105 | 6 | ort. 2, en çok 6 |
| FF3 | yok | 1921 | 0 | 538 (467 kötüleşiyor) | 0 |
| FF3 | var | 85 | ort. 42, en çok 106 | 8 | ort. 4, en çok 6 |

(Ortak kontrollü plasebo: 5 farklı kaydırma, `out/3_plasebo_kaydirmalar.csv`.)

- **Ham veride "bulunan" ilişkilerin neredeyse tamamı ortak oynaklık.** Kontrol eklenince şans düzeyine iniyor.
- **CAPM ve FF3'te** ortak kontrolden sonra plasebo ortalamasının yaklaşık iki katı çift kalıyor, ama plasebonun en yükseğini
  geçmiyor. Testte q < 0,05 ile ayakta kalan çift yok. Zayıf bir iz; kanıt sayılmaz. FF3'te kalan 8 çiftin 6'sında kaynak Software.
- Testler çiftler arasında bağımlı olduğu için q değerleri yaklaşık okunmalı; asıl ölçü plasebo karşılaştırması.

**Toplantıda örnek verilen çiftler** (ham veri):

| Çift | Ortak kontrolsüz: eğitim p / test p | Ortak kontrollü: eğitim q / test p |
|---|---|---|
| Drugs → Hlth | 0,0001 / 0,36 | 0,64 / 0,83 |
| Drugs → MedEq | <0,0001 / 0,30 | 0,24 / 0,71 |
| Aero → Ships | 0,001 / 0,29 | 0,99 / 0,83 |
| Aero → Guns | <0,0001 / 0,79 | 0,24 / 0,96 |
| Steel → FabPr | <0,0001 / 0,32 | 0,24 / 0,82 |
| Steel → Autos | <0,0001 / 1,00 | 0,25 / 1,00 |
| Oil → Mines | 0,003 / 0,26 | 0,78 / 0,26 |
| Soda → Autos ("saçma" olan) | <0,0001 / 1,00 | 0,63 / 1,00 |

Mantıklı görünen çiftlerle saçma olan, kontrolsüz testte aynı derecede "anlamlı". Bu testler Salih'in LSTM modeli değil;
onun sonuçları repoda olmadığı için yeniden test edilemedi.

FF3 ve CAPM'de Steel → FabPr testte tekrarlıyor (p ≤ 0,01), ama eğitimde q < 0,05 değil.

**Diebold–Yılmaz toplam yayılma** (eğitim): ham %91, CAPM %70, FF3 %66. Ham veride ilk temel bileşen varyansın %53'ü
(CAPM %34, FF3 %33). Ham veride ağın daha "güçlü" görünmesinin sebebi bu.

## 5. Kriz ve normal dönem

Kriz etiketi: Alperen'in v0 listesi (doğrulanmamış). Ayrıca eşit uzunlukta normal haftalar (`normal_esit`).

- Eski 77 modelin 200 karşılaştırmasında, **kriz haftalarında** q < 0,05 ile HAR + ortak'ı geçen **yok** (0 / 200);
  normal haftalarda 39, bütün testte 31.
- Sebep: kriz haftaları az ve hataları çok oynak. "Krizde daha iyi" demek için test gücü yetmiyor.
- iTransformer kriz haftalarında 0,93–0,98 oranında (p = 0,04–0,17): yön olumlu, kanıt zayıf.
- 2025 tarife döneminde h=1'de transformer HAR + ortak'tan kötü (ham 1,02, CAPM 1,09, FF3 1,10).

## 6. Sektörler arası dikkat (transformer)

| Girdi, h | Dikkat açık / kapalı, bütün test | Normal haftalar |
|---|---|---|
| Ham, 1 / 4 | 1,002 (p = 0,73) / 1,004 (p = 0,68) | 0,998 (p = 0,08) / 0,989 (p = 0,008) |
| CAPM, 1 / 4 | 1,000 (p = 0,52) / 1,009 (p = 0,71) | 0,997 (p = 0,28) / 0,984 (p = 0,09) |
| FF3, 1 / 4 | **0,988 (p = 0,02; q = 0,15)** / 0,991 (p = 0,32) | **0,984 (p = 0,002; q = 0,01)** / **0,958 (p = 0,006; q = 0,02)** |

FF3'te, normal haftalarda, dikkat açık model kapalıdan iyi. Bu, eğitim 1970'e uzayınca ortaya çıktı.
Kriz haftalarında ise dikkat açık model daha kötü (1,01–1,05).

**Zaman kaydırma plasebosu** (diğer sektörlerin serileri kaydırılır; 3 kaydırma × 5 tohum, FF3):

| | h=1, bütün test | h=1, normal | h=4, bütün test | h=4, normal | Kriz (h=1 / h=4) |
|---|---|---|---|---|---|
| Gerçek / plasebo | 0,986 (p = 0,011) | 0,982 (p = 0,001) | 0,989 (p = 0,27) | 0,960 (p = 0,007) | 1,001 / 1,045 (yok) |

Plasebo modeller dikkati kapalı modelle aynı düzeyde (oran 0,99–1,02), gerçek model ise onlardan iyi. Projede
**diğer sektörlerin bilgisinin plaseboyu geçtiği ilk sonuç** bu. Ama:
- yalnız FF3'te (ham ve CAPM'de dikkat açık / kapalı farkı yok),
- h=1'de ve normal haftalarda; kriz haftalarında yok,
- dikkat açık / kapalı karşılaştırması bütün testte q = 0,15,
- sonuçlara bakıldıktan sonra bulundu ve test dönemi tekrar kullanıldı,
- hangi sektörün hangisini etkilediğini söylemiyor.

Bağımsız bir tekrar (başka tohumlar, başka eğitim başlangıcı) yapılmadan kanıt sayılmamalı.
**15 Aralık: bu bulgu geçersiz sayılır.** FF3'e özgüydü: ham veride dikkat açık / kapalı farkı yok ve plasebo ayrımı tutmuyor (bölüm 13.1, `ham_kosu/`).

Not: 1 Aralık'taki yapay veri kontrolü, bu transformer kurulumunun sektörler arası etkiyi yakalayamayabileceğini
göstermişti. "Fark yok" satırları etki olmadığının kanıtı değildir.

## 7. Olay, embedding ve sentiment (önceki NLP deneyleri)

| Deney | Karşılaştırma | Bütün test | Kriz haftaları |
|---|---|---|---|
| 0/1 olay türü | HAR + ortak | %5–6 kötü | – |
| 0/1 sektör bayrağı | HAR + ortak | ≈ 0 (p = 0,22–0,94) | – |
| Olay metni embedding'i | HAR + ortak | %0,2–0,6 (p = 0,11–0,25) | %1–2 (p = 0,02–0,06) |
| aynısı | plasebo embedding | %0,4–1 (p = 0,03–0,07) | %2–3 (p = 0,01–0,02) |
| iT + embedding | iT | 12 grup h=4: %3 (p = 0,14); diğerleri ≈ 0 | 12 grup: %1–7 (p = 0,02–0,09) |
| SF Fed sentiment | HAR + ortak | h=4: %0,7 (p = 0,08–0,12); h=1 ≈ 0 | – |
| iT + sentiment + embedding | iT + embedding | h=4: %1–1,5 (p = 0,07–0,09) | – |

Toplantıdaki "%0,5 ve %3" bu satırlar. Hiçbiri bütün testte p < 0,05 değil. ~~Kriz haftalarındaki embedding kazancı küçük ama
plaseboya karşı tutarlı.~~ **Geçersiz (15 Aralık):** kriz haftaları kendi LLM listemizden tanımlanmıştı ve yalnız FF3'te vardı;
ham veride yok (bölüm 13.4), Alperen'in etiketiyle FF3'te de kayboluyor (bölüm 13.6).

## 8. Eski deneylerin dökümü

`out/1_eski_modeller.csv`: kayıtlı tahmini olan 77 model, her test parçasında oran, p ve q.

- Bütün test döneminde 200 karşılaştırmanın 31'i HAR + ortak'ı q < 0,05 ile geçiyor. Neredeyse hepsi transformer ailesi
  (embedding'li sürümler dahil); dikkati kapalı olanlar da aynı listede.
- Düz HAR'a karşı yalnız 5'i q < 0,05.
- Neural Granger, Lasso-VAR, aynı hafta ve rejim analizlerinin p değerleri kendi klasörlerinde
  (`GRAF_CALISMALARI_RAPORU.md`, bölüm 8).

## 9. Sunum için ne söylenebilir

**Sağlam:**
1. Sektör oynaklığı güçlü biçimde tahmin edilebiliyor.
2. Transformer, HAR + ortak oynaklığı anlamlı biçimde geçiyor (FF3 ve CAPM'de p < 0,001).
3. Ham veride görünen ağın neredeyse tamamı ortak oynaklık; kontrol edilince şans düzeyine iniyor. Bu, gösterilebilir bir bulgu.

**Söylenmemesi gereken:**
- "Ham veride anlamlı sektör ağı bulduk." Plasebo ve ortak kontrolle tutmuyor.
- "HAR'ı geçtik, demek ki sektörler arası etki var." HAR + ortak aynı kazancı veriyor.

**Geçersiz sayılanlar (15 Aralık):** FF3'te dikkat kazancı (bölüm 6) ve embedding'in kriz kazancı (bölüm 7) yalnız FF3'e özgüydü;
ham veride ve Alperen'in kriz etiketiyle yok, sunumda kullanılmaz.

## 10. Yapılamayanlar ve sınırlılıklar

- Salih'in LSTM, CAPM, ADS sonuçları repoda yok. Aynı testlere sokmak için tahmin dosyaları gerekiyor
  (`docs/is_bolumu.md` biçiminde: tarih + 49 sütun).
- VIX, Loughran–McDonald, FinBERT (veri ya da haber metni yok), günlük hedef ve yeni test tarihleri denenmedi.
- Aylık veri toplantı kararıyla bırakıldı.
- 1 Aralık'ta önerilen "sektör kimlikli" transformer henüz gerçek veride koşulmadı.
- Başlangıç: ham satırlar 1969-07'den, FF3/CAPM satırları 252 günlük ısınma yüzünden ilk geçerli günden (yaklaşık 1970-04) başlar. İlk koşular tüm satırlar için 1970-07 kullanmıştı.

## Bütün sayılar tek dosyada

`out/5_hepsi.csv`: 6462 karşılaştırma (taban, oran, p, q, p < 0,05 mi). `out/5_ozet.csv`: özet satırlar.
p ölçüye de bağlı: ham veride transformer h=4, QLIKE ile p = 0,09, log hata ile p = 0,03.

## Çalıştırma

```bash
cd bulgular_melik/oynaklik_anlamlilik_testleri
export PYTHONPATH=../../src:.
../../.venv/bin/python 1_eski_deneyler.py        # eski tahminler + uzun HAR
../../.venv/bin/python 2_girdi_turu.py           # ham / CAPM / FF3, ~5 dk
../../.venv/bin/python 3_ikili_ciftler.py        # ikili çiftler
../../.venv/bin/python 3b_kalan_ciftler.py       # ek plasebolar
../../.venv/bin/python 4_transformer_girdi.py    # ~17 dk
../../.venv/bin/python 4b_transformer_plasebo.py  # ~20 dk
../../.venv/bin/python 5_tek_tablo.py
../../.venv/bin/python 6_ham_kosu.py             # eski deneyler ham veride, ~4 saat
../../.venv/bin/python 7_olay_calismasi.py       # olay çalışması
../../.venv/bin/python 8_agirlikli_loss.py       # ağırlıklı loss
../../.venv/bin/python 9_ham_ayni_hafta_faktor.py  # aynı hafta, SMB/HML kontrolü
../../.venv/bin/python 10_ham_nlp.py             # olay, embedding, sentiment ham veride, ~20 dk
../../.venv/bin/python 11_alperen_olay_girdi.py  # olay listesi girdi olarak
```

Kriz etiketleri `crisis_labels_v0/` klasöründen okunur (Alperen'den, henüz commit edilmedi).

## 11. Olay çalışması (Alperen'in v0 olay listesi, 14 Aralık)

`7_olay_calismasi.py`; tablolar `out/7_olay.csv`, `out/7_olay_ozet.csv`. Kaynağı Oil (24 olay haftası), Banks (16) ve
Fin (15) olan olaylardan sonra diğer 48 sektörün, HAR + ortak beklentisinin ve haftanın genel hareketinin üstünde ne
kadar oynadığı; ±2 yıl içinden 20 000 rastgele hafta kümesiyle karşılaştırma.

- **Yöntem kaynağı yakalıyor:** banka olaylarının haftasında bankalar beklenenden oynak (ham p = 0,004, FF3 p = 0,011).
  Petrol olaylarında Oil ham veride zayıf (p = 0,09), FF3'te p = 0,005.
- **Ham veri:** hiçbir kaynakta anlamlı çıkan sektör sayısı şans düzeyini aşmıyor (0–4 sektör, şansla 2,4; p_genel ≥ 0,2).
  En güçlü tek çift Banks → FabPr (olay haftası, p < 0,001, q = 0,06); keşifte de tekrarda da p < 0,01, ama tekrar
  döneminde yalnız 4 olay haftası var.
- **FF3:** banka olaylarının haftasında 6 sektör (BusSv, FabPr, ElcEq, RlEst, Mach, Fin; p_genel = 0,02).
- **Sonraki hafta (h=1):** hiçbir kaynakta şans düzeyinin üstünde yayılma yok.
- Hiçbir çift q < 0,05 değil. Onlarca testte birkaç p_genel < 0,05 şansla da çıkar.

Sınırlılıklar: liste v0 ve doğrulanmamış; olaylar sonradan bakılarak seçildiği için kaynak tepkisi şişik olabilir;
az olayla yalnız büyük etkiler yakalanabilir.

## 12. Ağırlıklı loss testi (14 Aralık)

`8_agirlikli_loss.py`; tablolar `out/8_agirlik.csv`, `out/8_agirlik_secim.csv`. `crisis_labels_v0/README.md` kuralları:
ham haftalık veri, 1969-07'den; kriz haftalarına ağırlık 1, 2, 3, 5 (bütün modellere aynı; etiket girdi değil); ayar
doğrulamada, sonra eğitim + doğrulamada yeniden fit. HAR gecikmesi açık karar olduğu için ikisi de koşuldu.
Test döneminde 63 kriz haftası var. Hata log ölçekte MSE; eksi daha iyi; parantezde tek yönlü DM p'si.

| Karşılaştırma | HAR | Kriz | Normal | Bütün test |
|---|---|---|---|---|
| Ağırlık 2 / ağırlıksız (HAR+ortak) | 1/4/13 | −4,0% (0,09) | +0,8% (1,00) | −0,3% (0,35) |
| | 1/4/52 | −3,5% (0,07) | +0,8% (1,00) | −0,1% (0,41) |
| Ağırlık 3 / ağırlıksız | 1/4/13 | −6,1% (0,10) | +1,4% (1,00) | −0,2% (0,42) |
| | 1/4/52 | −5,2% (0,08) | +1,5% (1,00) | 0,0% (0,52) |
| Ağırlık 5 / ağırlıksız | 1/4/13 | −8,1% (0,11) | +2,3% (1,00) | +0,1% (0,52) |
| | 1/4/52 | −6,8% (0,09) | +2,6% (1,00) | +0,5% (0,67) |
| HAR+ortak+DY / HAR+ortak | 1/4/13 | +0,3% (0,86) | +0,2% (0,82) | +0,2% (0,89) |
| | 1/4/52 | −0,6% (0,07) | +0,3% (0,93) | +0,1% (0,65) |
| aynısı / karıştırılmış graf (yalnız p) | 1/4/13 | 0,75 | 0,41 | 0,65 |
| | 1/4/52 | 0,08 | 0,55 | 0,22 |
| HAR+DY / HAR | 1/4/13 | −13,6% (0,07) | −0,9% (0,07) | −4,0% (0,049) |
| | 1/4/52 | −13,2% (0,049) | −1,8% (0,001) | −4,5% (0,014) |
| HAR+ortak / HAR | 1/4/13 | −14,9% (0,085) | −0,7% (0,19) | −4,2% (0,07) |
| | 1/4/52 | −12,9% (0,078) | −1,5% (0,027) | −4,2% (0,035) |
| HAR+Lasso / HAR | 1/4/13 | −7,9% (0,083) | −0,2% (0,29) | −2,1% (0,079) |
| | 1/4/52 | −8,1% (0,064) | −0,5% (0,09) | −2,3% (0,045) |

p 1,00'e yakınsa model karşılaştırılandan açıkça daha kötü.

- Ağırlık kriz hatasını %4–8 düşürüyor, anlamlı değil (p = 0,07–0,11; q ≈ 0,11); normal haftaları kötüleştiriyor;
  bütün testte fark yok. Doğrulama çoğu modelde W = 2 veya 3 seçiyor.
- DY grafı HAR+ortak'ın üstüne bir şey katmıyor. HAR'ı geçmesi ortak oynaklığı taşımasından; doğrulama 48 komşunun
  hepsini seçiyor ve HAR+DY'de karıştırılmış graf aynı sonucu veriyor (plasebo p ≈ 1).
- README'deki başarı ölçütü (kriz sütununda DY grafı HAR'ı, grafsız modeli ve rastgele grafı anlamlı geçsin)
  sağlanmıyor.

Koşulmayanlar: Graph WaveNet (repoda yok), günlük veri (hedef kararı bekliyor). Etiketler v0.

## 13. Eski deneyler ham veride (14 Aralık)

Graf, aynı hafta, ADS rejimi ve transformer deneyleri daha önce yalnız FF3 artığıyla koşulmuştu. `6_ham_kosu.py`
aynı kodu ham getiriyle yeniden koşar (kopyalar `ham_kosu/` altında, loglar `ham_kosu/loglar/`). Başlangıç ham koşuda
1970-07, eski FF3 koşularında 1985: iki sütun arasındaki fark yalnız girdiden gelmiyor.

### 13.1 Öngörü (geçmiş haftalardan gelecek hafta), 49 sektör, test, HAR + ortak'a göre

| Model | FF3 (eski) | Ham |
|---|---|---|
| Neural Granger, h=1 | −0,4% (p = 0,07) | −1,6% (p = 0,17) |
| GNNHAR seçilen graf, h=1 | −0,5% (p = 0,055; graf plasebosu p = 0,33) | −2,4% (p = 0,18; plasebo p = 0,095) |
| GNNHAR seçilen graf, h=4 | −0,5% (p = 0,23) | +14,5% (p = 0,90) |
| iTransformer, h=1 / h=4 | −4,1% / −7,3% (p < 0,001) | −2,0% (p = 0,03) / −4,3% (p = 0,07) |
| iTransformer, dikkat kapalı, h=1 / h=4 | −2,9% / −5,7% (p < 0,001) | −1,8% (p = 0,05) / −6,0% (p = 0,10) |
| PatchTST (diğer sektörleri görmez), h=1 / h=4 | −3,3% / −6,3% (p < 0,001) | −4,1% (p = 0,06) / −6,0% (p = 0,11) |
| Dikkat açık, kapalıdan iyi mi (h=1 / h=4) | p = 0,06 / 0,10 | p = 0,048 / 0,81 |
| Transformer zaman kaydırma plasebosu, h=1 | p = 0,36 | p = 0,09 (doğrulamada 0,55) |

- GHAR (doğrusal graflar) ve blok graflar ham veride de kazanç vermiyor. Tek istisna h=4 korelasyon grafı: testte
  plasebo p = 0,04–0,08, doğrulamada 0,55–0,84.
- STG-Spillover (12 grup): DY grafı +0,7% (p = 0,76), tam graf −0,9% (p = 0,21).
- **Öngörüde sonuç FF3 ile aynı: belirli sektör bağlantıları tahmine katkı vermiyor.**

### 13.2 Aynı hafta (ÖNGÖRÜ DEĞİL): diğer sektörlerin o haftaki şoku biliniyorken

Test hatasındaki azalma. Çıta: piyasa şoku + diğer sektörlerin ortalama şoku. Plasebo: düğüm etiketleri karıştırılmış
graf (100 tekrar). Ek kontroller `9_ham_ayni_hafta_faktor.py`, `out/9_ham_ayni_hafta.csv`.

| Panel · çıta | Graf | Kazanç | p (DM) | Plasebo p |
|---|---|---|---|---|
| 49, FF3 (eski) | LiNGAM ebeveyn | 0,5% | 0,005 | 0,059 |
| 49, FF3 (eski), + grup ortalaması | LiNGAM ebeveyn | yok (−0,1%) | 0,77 | 0,47 |
| 49, ham | LiNGAM ebeveyn | 4,2% | < 0,001 | 0,01 |
| 49, ham | yönsüz komşu | 7,8% | < 0,001 | 0,01 |
| 49, ham, + grup ort. | yönsüz komşu | 3,8% | < 0,001 | 0,01 |
| 49, ham, + SMB/HML + grup ort. | LiNGAM ebeveyn | 2,6% | < 0,001 | 0,02 |
| 49, ham, + SMB/HML + grup ort. | yönsüz komşu | 4,3% | < 0,001 | 0,01 |
| 49, ham, GNN | yönsüz komşu | 5,7% | < 0,001 | 0,048 (20 tekrar) |
| 12 grup, ham | yönsüz komşu | 1,1% | 0,13 | 0,92 |

- **Ham veride 49 sektörde, ortak faktörlerin ötesinde birlikte hareket eden belirli çiftler var.** Doğrulamada da
  testte de görülüyor. 12 grup düzeyinde yok.
- En güçlü çiftler (kısmi korelasyon, eğitim → 2013–2026): Hardw–Chips 0,25 → 0,19 · Banks–Fin 0,23 → 0,37 ·
  MedEq–Drugs 0,20 → 0,10 · Steel–Mines 0,17 → 0,21 · Banks–Insur 0,16 → 0,13 · Food–Beer 0,15 → 0,18.
- Karıştırılmış graf da kazancın yarısından fazlasını alıyor: kazancın bir bölümü yalnızca "daha çok sektör" etkisi.
- **Yön belirlenemiyor.** LiNGAM eğitimde 531 kenarın 37'sinde güvenli yön veriyor, iki yarıda birlikte güvenli kenar
  yalnız 1. 12 grupta iki yarıda güvenli 5 kenarın 5'i uyuşuyor (p = 0,03), ama Rigobon 36 kenarın hiçbirinde bunu
  doğrulamıyor ve LiNGAM'ın normal dışılık koşulu sağlanmıyor.
- FF3 artığında bu yapı neredeyse yok. SMB ve HML oynaklığını çıtaya eklemek farkı açıklamıyor; farkın sebebi
  belirlenmedi (FF3 artığı günlük betalarla çıkarılıyor; başlangıç tarihi de farklı).
- Bu bulgu sonuçlara bakıldıktan sonra ayrıntılandırıldı ve test dönemi daha önce kullanılmıştı.

### 13.3 Diğer ham sonuçlar

- **ADS rejimi (eğitim dönemi):** ortak faktör ayrıldıktan sonra toplam yayılma kötü haftalarda 56,6%, diğerlerinde
  29,1% (p = 0,008). 2013–2026'da tekrarlamıyor (ADS < 0: 41,4% ve 47,8%).
- **Getiri tahmini (49 sektör):** test R² +0,1% (iTransformer), +0,4% (PatchTST), yön isabeti 52–53%. Anlamlılık testi
  yapılmadı.
- **Günlük öncü-gecikme:** 1 gün gecikmeli artık korelasyonu ortalama |0,029|; haftalık birlikte hareketin 69%'u aynı gün.

- **Kenar kararlılığı (1970–1991 ile 1992–2012):**
  - Lasso-VAR, 49 sektör: iki yarıda ortak 1084 kenar, rastgele beklenen 1078; katsayı korelasyonu 0,01. Kararsız.
  - Neural Granger: kenar gücü sıra korelasyonu 0,23 (12 grup) ve 0,15 (49 sektör). En güçlü kenarlarda örtüşme
    12 grupta 3 (beklenen 1,3), 49 sektörde 42 (beklenen 23,5): şansın üstünde ama zayıf.
  - Kriz ağı, 12 grup: iki yarıda aynı olsaydı Spearman ortalama 0,30 beklenirdi, gözlenen 0,06 (dağılımın %1,2'sinde).
- Kod çıktılarındaki "1985–98 / 1999–2012" yazıları sabit metindir; ham koşuda yarılar 1970–1991 / 1992–2012'dir.

### 13.4 Olay, embedding ve sentiment deneyleri ham veride

`10_ham_nlp.py` (kopyalar `ham_nlp/` altında). Haftalar, ayrım (1985'ten) ve ayarlar FF3 koşusuyla aynı; değişen tek
şey girdi. Test dönemi; oran < 1 daha iyi.

| Deney (karşılaştırılan) | FF3, kriz | Ham, kriz | FF3, bütün test | Ham, bütün test |
|---|---|---|---|---|
| 0/1 olay türü (HAR+ortak) | 1,03–1,19 | 1,03–1,22 | 1,05–1,06 | 1,02–1,08 |
| Ortak metin embedding'i, havuzlu (HAR+ortak) | 0,982–0,990 (p 0,02–0,06) | 1,017–1,024 (p 0,87–0,99) | 0,994–0,998 (p 0,11–0,25) | 1,005–1,014 |
| SF Fed sentiment, havuzlu, h=4 (HAR+ortak) | 0,982–0,983 (p 0,04–0,08) | 1,003–1,004 (p 0,74–0,75) | 0,993 (p 0,08–0,12) | 1,009–1,013 |
| iT + embedding, 12 grup h=4 (iT) | 0,933 (p 0,09) | 0,954 (p 0,11) | 0,972 (p 0,14) | 0,968 (p 0,13) |
| iT + sentiment + embedding, h=4 (iT + embedding) | 0,985–0,990 | 1,010–1,025 | 0,985–0,991 (p 0,07–0,09) | 1,006–1,017 |

- **FF3'te görülen küçük kriz kazançları ham veride yok oluyor.** HAR+ortak üstüne kurulan 212 ham karşılaştırmada
  p < 0,05 ile tek kazanç var (12 grup, normal haftalar, %0,5).
- **Tek küçük olumlu satır:** iT + ortak metin, 12 grup, h=1, sektörü son 4 haftada bir olaydan etkilenen hücreler:
  hata %1,1 az (haftaya göre kümelenmiş test p < 0,001; plasebo embedding'e karşı p = 0,001). 49 sektörde yok, FF3'te
  anlamlı değil (p = 0,15). Onlarca testten biri ve olay listesi sonradan bakılarak seçildi.
- `deney_embedding_it.py` olay hücrelerinin p'sini hücreleri bağımsız sayarak hesaplar; bu p'ler iyimserdir, kullanılmamalı.

## 14. Alperen'in olay listesi model girdisi olarak (14 Aralık)

`11_alperen_olay_girdi.py`; tablo `out/11_alperen_olay_girdi.csv`. Ham veri, 1970'ten; çıta HAR + ortak. Yalnız olayın
başlangıç tarihi kullanıldı (bitiş ve kriz penceresi yok). Girdiler: olay türü, kaynağı Oil/Banks/Fin olan olay,
sektörün kendi kaynaklı olayı, hepsi; ayrı ve ortak katsayılı; 155 olay (kapsam içi) ve en az 2 modelin bulduğu 71
olay; 12 grup ve 49 sektör, h = 1 ve 4.

- Bütün testte 64 karşılaştırmanın hiçbiri HAR + ortak'ı p < 0,05 ile geçmiyor (oran 0,998–1,075).
- Kriz haftalarında da yok (oran 0,919–1,147).
- Normal haftalarda tek satır (%0,06 kazanç); q = 1,0, plaseboyu geçmiyor.
- Listedeki olayların hangileri olduğu sonradan bakılarak seçildi; kazanç çıksaydı da ihtiyatla okunmalıydı.

### 13.5 Ortak faktörsüz graf satırlarının kontrolü

`12_ortaksiz_graf_plasebo.py`. Ham veride ortak faktörsüz GHAR grafları HAR+ortak'ı p < 0,05 ile geçen satırlar
verdi (12 grup h=1: %3,1, p = 0,002–0,003; 12 grup h=4: %3,2, p = 0,045; 49 sektör h=4: %2,8, p = 0,036). Aynı
kurulumda bütün komşulara eşit ağırlık veren sürüm %3,2–3,3 kazandırıyor ve karıştırılmış graflar aynı sonucu veriyor
(plasebo p = 0,30–0,97). Kazanç graftan değil, komşu ortalamasının ortak faktör gibi çalışmasından geliyor.

### 13.6 Metin deneylerinde kriz sütunu Alperen'in etiketiyle

`13_nlp_alperen_kriz.py`; tablolar `out/13_alperen_kriz/`. Eski metin deneyleri krizi kendi LLM olay listemizden
tanımlıyordu. Aynı modeller, yalnız test alt kümesi Alperen'in v0 etiketiyle (63 hafta h=1, 78 hafta h=4).

- **FF3'teki kriz embedding kazancı (p = 0,02–0,06) bu tanımla kayboluyor:** 32 kriz karşılaştırmasının hiçbiri
  p < 0,05 değil. FF3'te sentiment'te tek satır var (12 grup h=4, p = 0,02; plasebo p = 0,08).
- Ham veride 68 kriz karşılaştırmasının hiçbiri p < 0,05 ile kazanç vermiyor.
- SF Fed'in iTransformer sürümü tahmin kaydetmediği için yeniden hesaplanmadı.

