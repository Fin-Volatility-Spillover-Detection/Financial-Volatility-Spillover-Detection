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

## 15. Tek tablo: ham veride ana deney, FF3 karşılaştırması ve genişletmeler (15–16 Aralık)

Bu bölüm bölüm 1–14'ün yerine geçen **geçerli ana tablodur**. Önceki bölümlerdeki sayılar tarihsel kayıttır; çelişki varsa bu bölüm geçerlidir.
Kod: `15_ana_deney.py` (ana tek script), `15b_rapor_tablolari.py`, `15c_ozet.py`, `15d_rapor_birlestir.py` (tablolar), `16_genisletme.py` (Adım 5).
Ham çıktılar: `out/15_tablo.csv`, `out/16_tablo.csv`; her hücrenin MSE ve QLIKE, üç taban ve bütün kırılımlarıyla uzun hali `out/15_rapor_tablolari.md`,
`out/16_rapor_tablolari.md`, `out/15_ozet.md`.

### 15.1 Kısa özet

- **Ham veride hiçbir model, HAR + ortak oynaklığı bütün testte anlamlı biçimde geçmiyor.** 118 karşılaştırmanın (modeller × W × MSE/QLIKE × 4
  konfigürasyon) en küçük q değeri bütün testte 0,10, kriz haftalarında 0,14. iTransformer ve PatchTST'nin bütün testte HAR + ortak'a göre QLIKE farkı
  ağırlıksız −2,6 ile +3,8, kriz ağırlıklı −0,0 ile +6,4 puan arasında; güven aralıkları sıfırı içeriyor.
- **Kriz ağırlıklı kayıp kriz haftalarında nokta tahmini iyileştiriyor, normal haftalarda bozuyor.** Aynı modelin ağırlıksız haline göre kriz
  haftalarında QLIKE %0–16 (medyan %8), normal haftalarda %0,6–6,6 (medyan %1,3) kayıp. Kriz haftalarındaki kazançların q değeri 0,11 ile 0,52
  arasında (medyan 0,13); normal haftalardaki kaybın q = 1,00. Yani "krizde kazanç" yönü tutarlı, ama 33–63 kriz haftasıyla kanıt değil.
- **FF3 ve CAPM'de görünen derin model üstünlüğü ham veride yok.** FF3 satırlarında iTransformer ve PatchTST, HAR + ortak'ı normal haftalarda
  anlamlı geçiyor (q < 0,05, çoğu q < 0,001; 12 bütün-test karşılaştırması q < 0,05); ham veride bütün testte hiçbirinin q'su 0,10'dan küçük değil. FF3'te kriz haftalarında
  kazanç yok (en küçük q = 0,35). Bu, FF3'e özgü bulguların ham veriye taşınmadığının doğrudan sınavıdır (bölüm 15.4).
- **Ek sinyaller işe yaramadı:** kriz türü bayrakları, Loughran–McDonald sözlük sayımları ve olay metni embedding'i ne HAR + ortak'ı ne iTransformer'ı
  tutarlı biçimde iyileştiriyor; kaydırılmış (plasebo) özelliklerden de ayrışmıyorlar (bölüm 15.8).
- **HAR gecikmesi 1/4/13 ve 1/4/52 ayrı ayrı raporlandı.** Ekip seçene kadar biri tercih edilmedi. Ham ortalama hatalar tablosu 15.3'te; fark küçük ve
  yön konfigürasyona göre değişiyor.

### 15.2 Kurulum: ne değişti

| Konu | Önceki bölümler | Bu bölüm |
|---|---|---|
| Ana girdi | FF3 artığı ağırlıklı | **Ham getiri ve ham oynaklık.** FF3 ve CAPM yalnız karşılaştırma satırı |
| Başlangıç | 1970-07, 1985 ve 1969-07 karışık | **1969-07-01**, `configs/config.yaml → baslangic` tek kaynak (ham panel ilk gün 1969-07-03; FF3/CAPM 252 günlük ısınmayla 1970-04-17) |
| Ayrım | karışık | Eğitim başlangıç–2012, doğrulama 2013–2018, test 2019–2026-09-30; **ek varyant** eğitim ≤ 2015, doğrulama 2016–2018 (`split_2015`) |
| HAR gecikmesi | tek | **1/4/13 (A) ve 1/4/52 (B)** hafta; 2 haftalıkta 1/2/6 ve 1/2/26 dönem. İkisi ayrı raporlanır |
| Kriz bilgisi | model girdisi olan denemeler vardı | Yalnız **kayıp ağırlığı** `w = 1 + (W − 1)·kriz(hedef hafta)`, W ∈ {1, 2, 3, 5}. Tek istisna: Adım 5'teki ayrı kriz türü bayrağı denemesi |
| W seçimi | testte bakılarak | **Yalnız doğrulamada**, "dengeli hata" = (kriz MSE + normal MSE) / 2. Sonra eğitim + doğrulamada yeniden fit |
| Test | birden çok açılış | Her model için **bir kez**, yalnız W = 1 ve seçilen W için |
| Metrik | MSE, QLIKE, DM | MSE ve QLIKE; DM (HAC, Bartlett, gecikme 4, t dağılımı); **BH düzeltmesi** her tablo × girdi × sıklık × gecikme × ayrım × segment × ölçü ailesinde; yüzde iyileşme ve %95 GA her hücrede |

Modeller (hepsi aynı ham veri, aynı tarihler, aynı ayrım): **HAR**, **HAR + ortak** (sektör ortalaması ve piyasa log RV'si HAR özellikleri),
**HAR + Lasso**, **HAR + ortak + Lasso**, **HAR + DY**, **HAR + ortak + DY** (Diebold–Yılmaz grafı yalnız eğitim satırlarından; komşu sayısı
k ∈ {3, 5, 10, 48}, Lasso alfa ∈ {0,003 … 0,3} doğrulamada seçilir), **iTransformer** ve **PatchTST** (pencere 52 hafta / 26 dönem; HAR + ortak tabanına
düzeltme, çıkış katmanı sıfır başlatılır; ağırlıklı log MSE; erken durdurma doğrulama dengeli hatasıyla).
Her biri ağırlıksız (W = 1) ve kriz ağırlıklı (seçilen W) koşuldu.

Kırılımlar: **bütün test**, **kriz haftaları** (Alperen v0 etiketi; test'te 63 hafta haftalık, 33 dönem 2 haftalık), **normal haftalar**, **eşit uzunlukta
normal** (her kriz bloğu için hemen önceki aynı uzunlukta normal haftalar; 63 ve 33) ve **kriz kimliği bazında**.

Yüzde iyileşme = `1 − (model hatası / taban hatası)`; + işareti model daha az hata veriyor demektir. Taban ağırlıksız HAR + ortak'tır (ek olarak ağırlıksız HAR
ve modelin kendi ağırlıksız hali uzun tablolarda). HAR + ortak'ın kendi ağırlıksız satırı tabanın kendisi olduğu için "–" görünür.

### 15.3 Ana tablo (ham girdi, ayrım 2012)

Test n: haftalık 404, 2 haftalık 202. Seçilen W (doğrulamada): iTransformer her konfigürasyonda 2; PatchTST haftalık 1/4/13'te 3, diğerlerinde 2;
HAR + ortak haftalık 1/4/52'de 3, diğerlerinde 2. Her hücre: yüzde iyileşme [%95 GA] ve tek yönlü DM p'si ve BH q'su.

**Ağırlıksız modellerin ortalama hatası** (düşük iyi; ham hedef, bu yüzden FF3 satırlarıyla mutlak olarak karşılaştırılmaz):

| Sıklık | HAR gecikmesi | Model | MSE bütün test | MSE kriz haftaları | MSE normal haftalar | QLIKE bütün test | QLIKE kriz haftaları | QLIKE normal haftalar |
|---|---|---|---|---|---|---|---|---|
| haftalık | 1/4/13 | HAR | 0,8846 | 1,3793 | 0,7932 | 0,4815 | 1,0436 | 0,3777 |
| haftalık | 1/4/13 | HAR+ortak | 0,8478 | 1,1732 | 0,7877 | 0,4323 | 0,7392 | 0,3756 |
| haftalık | 1/4/13 | HAR+ortak+Lasso | 0,8481 | 1,1729 | 0,7881 | 0,4322 | 0,7389 | 0,3755 |
| haftalık | 1/4/13 | HAR+ortak+DY | 0,8496 | 1,1773 | 0,7890 | 0,4339 | 0,7450 | 0,3765 |
| haftalık | 1/4/13 | iTransformer | 0,8393 | 1,1530 | 0,7813 | 0,4260 | 0,7133 | 0,3729 |
| haftalık | 1/4/13 | PatchTST | 0,8341 | 1,1576 | 0,7743 | 0,4213 | 0,7130 | 0,3674 |
| haftalık | 1/4/52 | HAR | 0,8808 | 1,3401 | 0,7959 | 0,4659 | 0,9332 | 0,3795 |
| haftalık | 1/4/52 | HAR+ortak | 0,8438 | 1,1670 | 0,7840 | 0,4264 | 0,7122 | 0,3736 |
| haftalık | 1/4/52 | HAR+ortak+Lasso | 0,8438 | 1,1670 | 0,7840 | 0,4264 | 0,7122 | 0,3736 |
| haftalık | 1/4/52 | HAR+ortak+DY | 0,8443 | 1,1596 | 0,7860 | 0,4259 | 0,7025 | 0,3749 |
| haftalık | 1/4/52 | iTransformer | 0,8393 | 1,1551 | 0,7810 | 0,4252 | 0,7139 | 0,3719 |
| haftalık | 1/4/52 | PatchTST | 0,8360 | 1,1567 | 0,7768 | 0,4232 | 0,7189 | 0,3685 |
| 2 haftalık | 1/4/13 | HAR | 0,5866 | 1,2146 | 0,4640 | 0,4061 | 1,2786 | 0,2357 |
| 2 haftalık | 1/4/13 | HAR+ortak | 0,5668 | 1,0958 | 0,4635 | 0,3623 | 1,0155 | 0,2347 |
| 2 haftalık | 1/4/13 | HAR+ortak+Lasso | 0,5679 | 1,0937 | 0,4652 | 0,3620 | 1,0091 | 0,2357 |
| 2 haftalık | 1/4/13 | HAR+ortak+DY | 0,5726 | 1,1141 | 0,4668 | 0,3685 | 1,0467 | 0,2361 |
| 2 haftalık | 1/4/13 | iTransformer | 0,5567 | 1,0766 | 0,4551 | 0,3486 | 0,9589 | 0,2294 |
| 2 haftalık | 1/4/13 | PatchTST | 0,5603 | 1,1004 | 0,4548 | 0,3535 | 0,9826 | 0,2306 |
| 2 haftalık | 1/4/52 | HAR | 0,5819 | 1,1846 | 0,4642 | 0,3846 | 1,1433 | 0,2365 |
| 2 haftalık | 1/4/52 | HAR+ortak | 0,5573 | 1,0833 | 0,4546 | 0,3488 | 0,9565 | 0,2302 |
| 2 haftalık | 1/4/52 | HAR+ortak+Lasso | 0,5585 | 1,0827 | 0,4562 | 0,3493 | 0,9550 | 0,2310 |
| 2 haftalık | 1/4/52 | HAR+ortak+DY | 0,5633 | 1,0977 | 0,4590 | 0,3540 | 0,9791 | 0,2319 |
| 2 haftalık | 1/4/52 | iTransformer | 0,5598 | 1,0656 | 0,4611 | 0,3466 | 0,9379 | 0,2311 |
| 2 haftalık | 1/4/52 | PatchTST | 0,5598 | 1,1126 | 0,4519 | 0,3579 | 1,0236 | 0,2279 |

#### Haftalık, HAR 1/4/13

QLIKE:

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | -0,6% [-2,9, +1,7] p=0,71 q=0,98 | -3,6% [-11,6, +4,4] p=0,81 q=0,94 | +0,5% [-0,4, +1,3] p=0,16 q=0,78 | +0,2% [-1,2, +1,7] p=0,38 q=0,97 |
| HAR+DY (kriz ağırlıklı, W=2) | +1,4% [-0,9, +3,6] p=0,11 q=0,44 | +5,8% [-1,8, +13,3] p=0,07 q=0,26 | -0,2% [-1,1, +0,7] p=0,68 q=1,00 | -0,5% [-2,1, +1,1] p=0,72 q=0,97 |
| HAR+Lasso (ağırlıksız) | -4,9% [-13,1, +3,2] p=0,88 q=0,98 | -18,1% [-47,2, +10,9] p=0,89 q=0,94 | -0,2% [-1,3, +1,0] p=0,60 q=1,00 | -0,3% [-2,2, +1,6] p=0,60 q=0,97 |
| HAR+Lasso (kriz ağırlıklı, W=2) | -2,5% [-5,6, +0,6] p=0,94 q=0,98 | -6,3% [-17,2, +4,6] p=0,87 q=0,94 | -1,1% [-2,2, -0,0] p=0,98 q=1,00 | -1,1% [-2,8, +0,6] p=0,89 q=0,97 |
| HAR+ortak+DY (ağırlıksız) | -0,4% [-0,8, -0,0] p=0,98 q=0,98 | -0,8% [-1,8, +0,2] p=0,94 q=0,94 | -0,2% [-0,6, +0,1] p=0,90 q=1,00 | +0,1% [-0,4, +0,6] p=0,34 q=0,97 |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | +1,2% [-2,4, +4,8] p=0,26 q=0,48 | +7,7% [-5,2, +20,7] p=0,12 q=0,26 | -1,2% [-1,7, -0,6] p=1,00 q=1,00 | -0,8% [-2,1, +0,4] p=0,90 q=0,97 |
| HAR+ortak+Lasso (ağırlıksız) | +0,0% [-0,1, +0,2] p=0,41 q=0,69 | +0,0% [-0,4, +0,5] p=0,41 q=0,69 | +0,0% [-0,1, +0,2] p=0,46 q=1,00 | -0,2% [-0,6, +0,2] p=0,85 q=0,97 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=2) | +1,6% [-2,2, +5,3] p=0,21 q=0,44 | +8,3% [-5,1, +21,6] p=0,12 q=0,26 | -0,9% [-1,3, -0,4] p=1,00 q=1,00 | -1,1% [-2,2, +0,1] p=0,97 q=0,97 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | +1,6% [-2,1, +5,3] p=0,20 q=0,44 | +8,2% [-5,0, +21,4] p=0,11 q=0,26 | -0,9% [-1,3, -0,5] p=1,00 q=1,00 | -0,8% [-1,7, +0,2] p=0,93 q=0,97 |
| HAR (ağırlıksız) | -11,4% [-29,7, +6,9] p=0,89 q=0,98 | -41,2% [-106,5, +24,2] p=0,89 q=0,94 | -0,6% [-2,2, +1,1] p=0,75 q=1,00 | +0,4% [-2,8, +3,6] p=0,40 q=0,97 |
| HAR (kriz ağırlıklı, W=2) | -8,7% [-21,5, +4,1] p=0,91 q=0,98 | -28,3% [-74,3, +17,7] p=0,88 q=0,94 | -1,6% [-3,1, -0,0] p=0,98 q=1,00 | -0,3% [-3,2, +2,6] p=0,58 q=0,97 |
| PatchTST (ağırlıksız) | +2,5% [-0,3, +5,4] p=0,04 q=0,37 | +3,5% [-6,4, +13,5] p=0,24 q=0,46 | +2,2% [+1,0, +3,4] p=0,00 q=0,00 | +0,6% [-1,7, +2,9] p=0,30 q=0,97 |
| PatchTST (kriz ağırlıklı, W=3) | +4,3% [-4,5, +13,1] p=0,17 q=0,44 | +18,9% [-12,4, +50,3] p=0,12 q=0,26 | -1,0% [-2,3, +0,3] p=0,94 q=1,00 | -0,6% [-3,9, +2,7] p=0,63 q=0,97 |
| iTransformer (ağırlıksız) | +1,5% [-0,3, +3,2] p=0,05 q=0,37 | +3,5% [-2,2, +9,2] p=0,12 q=0,26 | +0,7% [-0,4, +1,8] p=0,09 q=0,71 | -1,0% [-3,2, +1,2] p=0,81 q=0,97 |
| iTransformer (kriz ağırlıklı, W=2) | +2,5% [-2,2, +7,3] p=0,15 q=0,44 | +10,6% [-6,2, +27,3] p=0,11 q=0,26 | -0,4% [-1,4, +0,6] p=0,79 q=1,00 | -0,9% [-3,2, +1,4] p=0,77 q=0,97 |

MSE'nin aynısı `out/15_ozet.md` ve `out/15_rapor_tablolari.md`'de. Bütün testte MSE ile QLIKE aynı yönü gösteriyor; PatchTST ağırlıksız MSE'de
%1,6 (p = 0,01, q = 0,10) en güçlü iz.

#### Haftalık, HAR 1/4/52

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | +0,2% [-1,5, +1,8] p=0,41 q=0,58 | -0,3% [-5,9, +5,2] p=0,55 q=0,76 | +0,4% [-0,6, +1,4] p=0,24 q=0,85 | +1,0% [-1,1, +3,2] p=0,17 q=0,61 |
| HAR+DY (kriz ağırlıklı, W=3) | +2,0% [-1,9, +5,9] p=0,16 q=0,53 | +10,8% [-2,6, +24,3] p=0,06 q=0,21 | -1,1% [-2,3, +0,1] p=0,97 q=1,00 | -0,5% [-3,3, +2,2] p=0,65 q=0,97 |
| HAR+Lasso (ağırlıksız) | -3,5% [-8,6, +1,6] p=0,91 q=0,94 | -10,9% [-29,5, +7,8] p=0,87 q=0,89 | -0,9% [-2,3, +0,4] p=0,91 q=1,00 | -0,9% [-3,9, +2,0] p=0,74 q=0,97 |
| HAR+Lasso (kriz ağırlıklı, W=3) | -1,3% [-3,1, +0,5] p=0,92 q=0,94 | +3,8% [-0,8, +8,4] p=0,06 q=0,21 | -3,1% [-4,6, -1,5] p=1,00 q=1,00 | -3,2% [-7,2, +0,8] p=0,94 q=0,97 |
| HAR+ortak+DY (ağırlıksız) | +0,1% [-0,5, +0,7] p=0,35 q=0,54 | +1,4% [-0,5, +3,3] p=0,08 q=0,21 | -0,3% [-0,6, -0,0] p=0,97 q=1,00 | +0,4% [-0,3, +1,0] p=0,13 q=0,61 |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | +1,1% [-2,1, +4,4] p=0,24 q=0,53 | +7,8% [-3,8, +19,3] p=0,10 q=0,21 | -1,2% [-1,7, -0,7] p=1,00 q=1,00 | -0,5% [-1,5, +0,5] p=0,83 q=0,97 |
| HAR+ortak+Lasso (ağırlıksız) | +0,0% [+nan, +nan] | +0,0% [+nan, +nan] | +0,0% [+nan, +nan] | +0,0% [+nan, +nan] |
| HAR+ortak+Lasso (kriz ağırlıklı, W=3) | +1,4% [-2,9, +5,7] p=0,27 q=0,53 | +10,0% [-5,6, +25,6] p=0,11 q=0,21 | -1,7% [-2,3, -1,0] p=1,00 q=1,00 | -1,4% [-2,9, +0,0] p=0,97 q=0,97 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=3) | +1,4% [-2,9, +5,7] p=0,27 q=0,53 | +10,0% [-5,6, +25,6] p=0,11 q=0,21 | -1,7% [-2,3, -1,0] p=1,00 q=1,00 | -1,4% [-2,9, +0,0] p=0,97 q=0,97 |
| HAR (ağırlıksız) | -9,3% [-22,7, +4,2] p=0,91 q=0,94 | -31,0% [-80,3, +18,3] p=0,89 q=0,89 | -1,6% [-3,3, +0,2] p=0,96 q=1,00 | -0,5% [-4,6, +3,6] p=0,59 q=0,97 |
| HAR (kriz ağırlıklı, W=2) | -7,4% [-16,7, +2,0] p=0,94 q=0,94 | -20,2% [-54,3, +13,9] p=0,88 q=0,89 | -2,8% [-4,7, -1,0] p=1,00 q=1,00 | -1,6% [-6,0, +2,8] p=0,76 q=0,97 |
| PatchTST (ağırlıksız) | +0,8% [-1,0, +2,5] p=0,20 q=0,53 | -1,0% [-6,9, +5,0] p=0,62 q=0,79 | +1,4% [+0,4, +2,4] p=0,00 q=0,05 | +0,6% [-1,9, +3,1] p=0,32 q=0,75 |
| PatchTST (kriz ağırlıklı, W=2) | +2,2% [-0,9, +5,4] p=0,08 q=0,53 | +6,3% [-5,0, +17,6] p=0,14 q=0,24 | +0,8% [-0,2, +1,8] p=0,05 q=0,37 | +1,4% [-0,4, +3,3] p=0,07 q=0,61 |
| iTransformer (ağırlıksız) | +0,3% [-0,9, +1,5] p=0,32 q=0,54 | -0,2% [-4,5, +4,0] p=0,54 q=0,76 | +0,5% [-0,3, +1,2] p=0,11 q=0,51 | +0,4% [-1,0, +1,8] p=0,30 q=0,75 |
| iTransformer (kriz ağırlıklı, W=2) | +1,5% [-1,2, +4,2] p=0,14 q=0,53 | +7,0% [-2,5, +16,4] p=0,08 q=0,21 | -0,4% [-1,4, +0,5] p=0,82 q=1,00 | +0,7% [-0,7, +2,0] p=0,17 q=0,61 |

#### 2 haftalık, HAR 1/2/6

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | -0,7% [-2,4, +1,1] p=0,77 q=0,96 | -1,2% [-4,4, +1,9] p=0,78 q=0,91 | -0,2% [-1,4, +1,1] p=0,59 q=1,00 | +0,4% [-2,9, +3,8] p=0,40 q=0,82 |
| HAR+DY (kriz ağırlıklı, W=2) | +2,5% [-2,8, +7,8] p=0,18 q=0,48 | +7,0% [-3,9, +17,9] p=0,11 q=0,36 | -1,3% [-2,8, +0,2] p=0,95 q=1,00 | +0,1% [-3,2, +3,3] p=0,48 q=0,82 |
| HAR+Lasso (ağırlıksız) | -5,8% [-16,3, +4,7] p=0,86 q=0,96 | -11,4% [-33,1, +10,4] p=0,84 q=0,91 | -1,0% [-2,3, +0,3] p=0,94 q=1,00 | -0,3% [-5,0, +4,5] p=0,54 q=0,82 |
| HAR+Lasso (kriz ağırlıklı, W=2) | -2,4% [-5,3, +0,4] p=0,95 q=0,96 | -2,0% [-7,6, +3,7] p=0,75 q=0,91 | -2,8% [-4,4, -1,3] p=1,00 q=1,00 | -1,0% [-5,8, +3,8] p=0,66 q=0,82 |
| HAR+ortak+DY (ağırlıksız) | -1,7% [-3,6, +0,2] p=0,96 q=0,96 | -3,1% [-6,8, +0,7] p=0,94 q=0,94 | -0,6% [-1,3, +0,2] p=0,93 q=1,00 | +0,2% [-0,5, +1,0] p=0,29 q=0,82 |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | +1,5% [-3,6, +6,5] p=0,29 q=0,54 | +5,1% [-5,3, +15,5] p=0,17 q=0,36 | -1,6% [-2,5, -0,8] p=1,00 q=1,00 | +0,2% [-1,9, +2,3] p=0,43 q=0,82 |
| HAR+ortak+Lasso (ağırlıksız) | +0,1% [-0,7, +0,9] p=0,43 q=0,71 | +0,6% [-0,8, +2,1] p=0,19 q=0,36 | -0,4% [-0,8, +0,0] p=0,97 q=1,00 | -0,6% [-1,8, +0,6] p=0,83 q=0,83 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=2) | +2,9% [-4,3, +10,1] p=0,22 q=0,48 | +8,4% [-6,3, +23,1] p=0,14 q=0,36 | -1,7% [-2,6, -0,9] p=1,00 q=1,00 | -0,8% [-2,9, +1,3] p=0,77 q=0,82 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | +2,8% [-3,7, +9,3] p=0,20 q=0,48 | +7,6% [-5,8, +21,0] p=0,14 q=0,36 | -1,2% [-2,0, -0,4] p=1,00 q=1,00 | -0,4% [-2,1, +1,4] p=0,66 q=0,82 |
| HAR (ağırlıksız) | -12,1% [-35,5, +11,3] p=0,84 q=0,96 | -25,9% [-74,3, +22,5] p=0,85 q=0,91 | -0,4% [-2,2, +1,4] p=0,68 q=1,00 | +0,6% [-5,8, +7,0] p=0,43 q=0,82 |
| HAR (kriz ağırlıklı, W=2) | -8,2% [-23,7, +7,3] p=0,85 q=0,96 | -15,9% [-48,2, +16,4] p=0,83 q=0,91 | -1,8% [-3,6, +0,0] p=0,97 q=1,00 | +0,1% [-6,2, +6,5] p=0,48 q=0,82 |
| PatchTST (ağırlıksız) | +2,4% [-3,9, +8,7] p=0,22 q=0,48 | +3,2% [-9,2, +15,7] p=0,31 q=0,51 | +1,7% [-0,4, +3,9] p=0,06 q=0,43 | -2,3% [-9,3, +4,7] p=0,74 q=0,82 |
| PatchTST (kriz ağırlıklı, W=2) | +4,7% [-6,3, +15,8] p=0,20 q=0,48 | +11,5% [-10,7, +33,8] p=0,16 q=0,36 | -1,0% [-3,1, +1,1] p=0,82 q=1,00 | -1,7% [-8,2, +4,7] p=0,70 q=0,82 |
| iTransformer (ağırlıksız) | +3,8% [-1,8, +9,3] p=0,09 q=0,48 | +5,6% [-5,3, +16,4] p=0,16 q=0,36 | +2,3% [+0,0, +4,5] p=0,03 q=0,38 | -1,6% [-10,1, +6,9] p=0,64 q=0,82 |
| iTransformer (kriz ağırlıklı, W=2) | +6,4% [-4,8, +17,6] p=0,13 q=0,48 | +13,5% [-9,0, +36,0] p=0,12 q=0,36 | +0,5% [-1,5, +2,5] p=0,32 q=1,00 | -0,1% [-6,5, +6,4] p=0,51 q=0,82 |

#### 2 haftalık, HAR 1/2/26

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | +0,6% [-0,8, +2,0] p=0,20 q=0,80 | +2,1% [-0,4, +4,5] p=0,05 q=0,40 | -0,6% [-1,9, +0,8] p=0,80 q=1,00 | +0,6% [-1,7, +2,9] p=0,30 q=0,97 |
| HAR+DY (kriz ağırlıklı, W=2) | +2,9% [-2,6, +8,3] p=0,15 q=0,80 | +8,9% [-1,7, +19,5] p=0,06 q=0,40 | -2,0% [-3,6, -0,5] p=0,99 q=1,00 | -0,4% [-3,4, +2,6] p=0,60 q=0,97 |
| HAR+Lasso (ağırlıksız) | -4,8% [-11,9, +2,3] p=0,91 q=1,00 | -6,9% [-22,4, +8,6] p=0,80 q=0,96 | -3,1% [-5,1, -1,2] p=1,00 q=1,00 | -3,5% [-8,6, +1,7] p=0,90 q=0,97 |
| HAR+Lasso (kriz ağırlıklı, W=2) | -4,8% [-8,2, -1,4] p=1,00 q=1,00 | +1,6% [-3,8, +6,9] p=0,29 q=0,50 | -9,9% [-13,3, -6,6] p=1,00 q=1,00 | -10,3% [-17,3, -3,3] p=1,00 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | -1,5% [-2,8, -0,1] p=0,98 q=1,00 | -2,4% [-4,9, +0,2] p=0,96 q=0,96 | -0,8% [-1,5, +0,0] p=0,97 q=1,00 | +0,8% [-0,7, +2,3] p=0,16 q=0,97 |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | +1,0% [-3,0, +5,0] p=0,32 q=0,80 | +4,4% [-4,1, +12,8] p=0,16 q=0,40 | -1,8% [-2,7, -0,9] p=1,00 q=1,00 | +0,4% [-1,7, +2,4] p=0,36 q=0,97 |
| HAR+ortak+Lasso (ağırlıksız) | -0,1% [-0,4, +0,2] p=0,76 q=1,00 | +0,2% [-0,3, +0,7] p=0,26 q=0,50 | -0,3% [-0,7, -0,0] p=0,97 q=1,00 | -0,5% [-1,5, +0,5] p=0,82 q=0,97 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=2) | +1,8% [-3,4, +7,0] p=0,25 q=0,80 | +6,5% [-4,3, +17,2] p=0,12 q=0,40 | -2,0% [-3,0, -0,9] p=1,00 q=1,00 | -1,3% [-3,5, +0,8] p=0,88 q=0,97 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | +2,0% [-3,0, +6,9] p=0,22 q=0,80 | +6,2% [-4,1, +16,5] p=0,12 q=0,40 | -1,5% [-2,4, -0,6] p=1,00 q=1,00 | -0,9% [-2,6, +0,9] p=0,83 q=0,97 |
| HAR (ağırlıksız) | -10,3% [-28,4, +7,9] p=0,87 q=1,00 | -19,5% [-58,7, +19,7] p=0,83 q=0,96 | -2,7% [-5,2, -0,3] p=0,99 q=1,00 | -2,7% [-9,2, +3,8] p=0,79 q=0,97 |
| HAR (kriz ağırlıklı, W=2) | -7,2% [-18,8, +4,5] p=0,89 q=1,00 | -10,3% [-35,9, +15,2] p=0,78 q=0,96 | -4,6% [-7,2, -1,9] p=1,00 q=1,00 | -4,1% [-11,3, +3,1] p=0,86 q=0,97 |
| PatchTST (ağırlıksız) | -2,6% [-7,8, +2,6] p=0,84 q=1,00 | -7,0% [-17,5, +3,5] p=0,90 q=0,96 | +1,0% [-0,9, +2,9] p=0,15 q=1,00 | +0,1% [-4,0, +4,2] p=0,48 q=0,97 |
| PatchTST (kriz ağırlıklı, W=2) | +0,7% [-3,0, +4,5] p=0,35 q=0,80 | +4,3% [-3,4, +12,0] p=0,14 q=0,40 | -2,2% [-4,6, +0,3] p=0,96 q=1,00 | +0,4% [-2,6, +3,5] p=0,39 q=0,97 |
| iTransformer (ağırlıksız) | +0,6% [-3,2, +4,5] p=0,37 q=0,80 | +1,9% [-6,7, +10,6] p=0,33 q=0,50 | -0,4% [-3,3, +2,4] p=0,61 q=1,00 | -3,9% [-12,6, +4,7] p=0,81 q=0,97 |
| iTransformer (kriz ağırlıklı, W=2) | -0,0% [-3,8, +3,7] p=0,50 q=0,95 | +1,7% [-6,0, +9,5] p=0,33 q=0,50 | -1,5% [-4,4, +1,5] p=0,83 q=1,00 | -1,5% [-9,2, +6,2] p=0,65 q=0,97 |

Okuma:

- **Tek anlamlı hücre:** haftalık 1/4/13'te ağırlıksız PatchTST'nin **normal haftalarda** HAR + ortak'ı geçmesi (QLIKE %2,2, q = 0,002; MSE %1,7, q = 0,015).
  Aynı model aynı konfigürasyonda eşit uzunlukta normal pencerede (63 hafta) q = 0,97; yani kazanç normal haftaların uzun kuyruğundan geliyor, kriz öncesi
  kısa pencerelerde görünmüyor. Haftalık 1/4/52'de normal hafta kazancı %1,4, q = 0,05 sınırında; 2 haftalıkta yok. Tek konfigürasyonda çıkan bir sonuç
  olarak ihtiyatla okunmalı.
- **Kriz ağırlığı:** kriz haftalarında nokta tahmin her konfigürasyonda iyileşiyor (ağırlıksız HAR + ortak'a göre: HAR + ortak %6–10, iTransformer %2–14,
  PatchTST %4–19), normal haftalarda çoğunlukla kötüleşiyor (HAR + ortak %0,9–1,7). Kazanç büyük ama belirsiz (kriz haftaları GA'ları sıfırı içeriyor ve 25–35
  puan genişliğinde); normal haftalardaki kayıp küçük ama bütün konfigürasyonlarda aynı yönde.
- **Graf ve Lasso:** HAR + Lasso (ortak faktörsüz) HAR + ortak'tan %3,5–5,8 kötü; HAR + DY ağırlıksız hemen hemen eşit (−0,7 ile +0,6): komşu ortalaması ortak faktör
  gibi çalışıyor (bölüm 13.5). Ortak faktörle birlikte (HAR + ortak + DY / Lasso) ağırlıksız hallerin farkı −1,7 ile +0,1. HAR + ortak + Lasso ağırlıksız
  koşuda iki konfigürasyonda (haftalık ve 2 haftalık 1/4/52) bütün ek katsayıları sıfırlıyor ve tahmin HAR + ortak ile özdeş oluyor (tabloda boş hücre: fark
  sıfır, DM hesaplanamaz). Sektörler arası ek bilgi için kanıt yok; bölüm 3 ve 13.5 ile uyumlu.
- **HAR tek başına** ortak oynaklık olmadan HAR + ortak'tan %9–12 kötü (QLIKE), kriz haftalarında %20–41. Bu fark ham veride ortak etkinin baskınlığıdır.
- Hiçbir modelin kriz haftalarındaki q'su 0,13'ten küçük değil.

### 15.4 FF3 artığıyla karşılaştırma (ayrı satırlar)

Aynı betik, aynı ayrım ve test haftaları; hedef FF3 artığının log RV'si (ilk geçerli gün 1970-04-17). Hedefler farklı olduğundan MSE ve QLIKE'nin mutlak
değerleri ham satırlarla karşılaştırılmaz; yalnız **kendi HAR + ortak'ına göre** yüzde iyileşme karşılaştırılır. Koşulan modeller: HAR, HAR + ortak ve her
konfigürasyonda ham doğrulamada en iyi çıkan derin model (iTransformer: haftalık 1/4/13, 2 haftalık ikisi; PatchTST: haftalık 1/4/52).

#### Haftalık, HAR 1/4/13 (iTransformer)

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | +0,2% [-0,4, +0,8] p=0,24 q=0,40 | +1,8% [-1,1, +4,7] p=0,12 q=0,59 | -0,1% [-0,3, +0,0] p=0,96 q=0,96 | -0,3% [-0,6, +0,1] p=0,94 q=0,94 |
| HAR (ağırlıksız) | -7,3% [-17,8, +3,2] p=0,91 q=0,91 | -34,4% [-89,4, +20,6] p=0,89 q=0,89 | -1,3% [-3,1, +0,5] p=0,93 q=0,96 | +0,9% [-3,9, +5,7] p=0,36 q=0,45 |
| HAR (kriz ağırlıklı, W=2) | -6,4% [-16,1, +3,2] p=0,90 q=0,91 | -30,9% [-81,5, +19,7] p=0,88 q=0,89 | -1,0% [-2,7, +0,6] p=0,89 q=0,96 | +1,3% [-3,3, +5,8] p=0,29 q=0,45 |
| iTransformer (ağırlıksız) | +3,8% [+1,9, +5,6] p=0,00 q=0,00 | -0,1% [-5,5, +5,3] p=0,52 q=0,86 | +4,6% [+2,8, +6,5] p=0,00 q=0,00 | +5,3% [+1,2, +9,3] p=0,01 q=0,03 |
| iTransformer (kriz ağırlıklı, W=2) | +3,4% [+1,3, +5,5] p=0,00 q=0,00 | +0,7% [-6,7, +8,1] p=0,43 q=0,86 | +4,0% [+2,1, +5,9] p=0,00 q=0,00 | +3,2% [-0,9, +7,2] p=0,06 q=0,16 |

#### Haftalık, HAR 1/4/52 (PatchTST)

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | +0,1% [-0,3, +0,5] p=0,34 q=0,56 | +1,2% [-0,6, +3,1] p=0,09 q=0,37 | -0,2% [-0,3, +0,0] p=0,97 q=1,00 | -0,4% [-0,7, -0,1] p=1,00 q=1,00 |
| HAR (ağırlıksız) | -8,1% [-17,5, +1,4] p=0,95 q=0,95 | -34,0% [-84,8, +16,8] p=0,90 q=0,90 | -2,5% [-4,3, -0,7] p=1,00 q=1,00 | +1,4% [-3,1, +5,9] p=0,28 q=0,46 |
| HAR (kriz ağırlıklı, W=2) | -7,1% [-15,7, +1,5] p=0,95 q=0,95 | -29,8% [-75,8, +16,3] p=0,90 q=0,90 | -2,2% [-3,9, -0,5] p=0,99 q=1,00 | +1,5% [-3,1, +6,1] p=0,26 q=0,46 |
| PatchTST (ağırlıksız) | +1,3% [+0,4, +2,2] p=0,00 q=0,01 | +0,1% [-2,2, +2,3] p=0,48 q=0,80 | +1,6% [+0,6, +2,5] p=0,00 q=0,00 | +0,6% [-1,0, +2,1] p=0,25 q=0,46 |
| PatchTST (kriz ağırlıklı, W=2) | +1,4% [+0,4, +2,4] p=0,00 q=0,01 | +1,6% [-1,3, +4,5] p=0,15 q=0,37 | +1,4% [+0,3, +2,4] p=0,00 q=0,01 | +0,0% [-1,5, +1,6] p=0,49 q=0,62 |

#### 2 haftalık, HAR 1/2/6 (iTransformer)

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | +0,7% [-0,4, +1,7] p=0,12 q=0,19 | +2,8% [-1,3, +6,9] p=0,10 q=0,49 | -0,0% [-0,3, +0,3] p=0,58 q=0,58 | +0,1% [-0,4, +0,6] p=0,29 q=0,36 |
| HAR (ağırlıksız) | -7,4% [-21,3, +6,5] p=0,85 q=0,85 | -29,7% [-83,8, +24,4] p=0,86 q=0,86 | -0,2% [-2,9, +2,4] p=0,57 q=0,58 | +1,0% [-5,2, +7,2] p=0,38 q=0,38 |
| HAR (kriz ağırlıklı, W=2) | -6,0% [-18,7, +6,7] p=0,82 q=0,85 | -25,9% [-75,4, +23,5] p=0,84 q=0,86 | +0,4% [-2,1, +3,0] p=0,37 q=0,58 | +1,8% [-4,2, +7,8] p=0,28 q=0,36 |
| iTransformer (ağırlıksız) | +7,6% [+4,0, +11,2] p=0,00 q=0,00 | -0,0% [-8,4, +8,3] p=0,50 q=0,84 | +10,0% [+6,2, +13,8] p=0,00 q=0,00 | +12,3% [+6,3, +18,4] p=0,00 q=0,00 |
| iTransformer (kriz ağırlıklı, W=2) | +7,9% [+5,0, +10,9] p=0,00 q=0,00 | +2,2% [-3,4, +7,8] p=0,23 q=0,56 | +9,8% [+6,4, +13,2] p=0,00 q=0,00 | +11,9% [+5,9, +17,9] p=0,00 q=0,00 |

#### 2 haftalık, HAR 1/2/26 (iTransformer)

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | +0,5% [-0,3, +1,2] p=0,10 q=0,25 | +2,1% [-0,6, +4,9] p=0,07 q=0,35 | -0,0% [-0,4, +0,3] p=0,58 q=0,88 | -0,1% [-0,6, +0,3] p=0,73 q=0,73 |
| HAR (ağırlıksız) | -9,3% [-23,5, +5,0] p=0,90 q=0,90 | -33,8% [-91,0, +23,5] p=0,87 q=0,87 | -1,7% [-4,7, +1,2] p=0,88 q=0,88 | +0,6% [-7,1, +8,2] p=0,44 q=0,55 |
| HAR (kriz ağırlıklı, W=2) | -7,6% [-20,3, +5,2] p=0,88 q=0,90 | -28,7% [-80,2, +22,8] p=0,86 q=0,87 | -1,1% [-3,8, +1,7] p=0,78 q=0,88 | +0,8% [-6,9, +8,5] p=0,42 q=0,55 |
| iTransformer (ağırlıksız) | +3,1% [-2,7, +8,9] p=0,15 q=0,25 | -10,5% [-31,6, +10,7] p=0,83 q=0,87 | +7,3% [+4,1, +10,4] p=0,00 q=0,00 | +8,3% [+4,7, +11,9] p=0,00 q=0,00 |
| iTransformer (kriz ağırlıklı, W=2) | +3,9% [-0,5, +8,4] p=0,04 q=0,21 | -5,9% [-20,9, +9,0] p=0,78 q=0,87 | +7,0% [+3,8, +10,2] p=0,00 q=0,00 | +8,9% [+4,6, +13,2] p=0,00 q=0,00 |

Okuma: FF3'te derin model HAR + ortak'ı bütün testte ve normal haftalarda anlamlı geçiyor (iTransformer: haftalık 1/4/13'te %3,8, 2 haftalık 1/2/6'da %7,6, q < 0,001;
PatchTST haftalık 1/4/52'de %1,3, q = 0,01; 2 haftalık 1/2/26'da %3,1 ama q = 0,25), kriz haftalarında ise geçmiyor (kriz farkı −10,5 ile +2,2 arası, q ≥ 0,35).
Ham veride aynı modeller bütün testte −2,6 ile +3,8 arasında, hiçbirinde q < 0,10. İki
farklı okuma mümkün: (1) FF3 artığında HAR + ortak piyasa faktörü düzeltmesinden sonra kalan hedefi iyi yakalayamıyor ve derin modelin doğrusal olmayan
yapısı normal dönemde bunu bir miktar kapatıyor; (2) ham veride ortak oynaklık o kadar baskın ki geri kalan fark gürültüde kalıyor. Bu veriyle ikisi
ayırt edilemez. İki durumda da **kriz haftalarında derin model kazancı yok**, bu da bölüm 7'deki "embedding'in kriz kazancı" ve bölüm 6'daki dikkat bulgusunun
ham veriye taşınmadığını destekliyor (bölüm 15.9).

### 15.5 Kriz kimliği bazında kırılım

Kriz kimlikleri Alperen v0 (`crisis_intervals_v0.csv`) kümeleridir; örtüşen etiketler ("CR46|CR47") atomik kimliklere ayrıldı. Test dönemindeki krizler:
CR46 COVID-19 çöküşü, CR47 2020 petrol fiyat savaşı, CR49 2022 enflasyon ayı piyasası, CR50 Rusya–Ukrayna enerji şoku, CR52 2023 ABD bölgesel banka
krizi, CR54 2025 gümrük vergisi şoku, CR57 2026 yapay zeka yazılım satışı, CR58 2026 İran savaşı. **n < 8 hafta olan satırlarda p ve GA yok** (CR46, CR47,
CR54, CR57, CR58; 2 haftalıkta CR52 de); bunlar için yalnız kayıp ortalaması `out/15_tablo.csv`'de.

**Etkilenen sektör notu:** Alperen'in dosyalarında "krizin vurduğu sektörler" listesi **yok**; yalnız tek değerli `origin_sector` (kaynak sektör) var.
Kaynak sektörü bir FF49 sektörü olan krizlerde (CR47/CR50/CR58 Oil, CR52 Banks, CR57 Softw) `kaynak` etiketli satır yalnız o sektör sütununun hatasını
kullanır. `Market` kaynaklı krizlerde (CR46, CR49, CR54) sektör sütunu seçilemediği için 49 sektörün ortalaması alınır. `kaynak` satırlarındaki q
yalnız o satırdaki modeller arasındadır; krizler arasında çoklu karşılaştırma düzeltmesi **yapılmadı**.

Haftalık, 1/4/13:

| Kriz | hafta | HAR+ortak (ağırlıksız) | HAR+ortak (kriz ağırlıklı, W=2) | PatchTST (ağırlıksız) | PatchTST (kriz ağırlıklı, W=3) | iTransformer (ağırlıksız) | iTransformer (kriz ağırlıklı, W=2) |
|---|---|---|---|---|---|---|---|
| CR46 | 6 | – | – | – | – | – | – |
| CR47 | 6 | – | – | – | – | – | – |
| CR47 / kaynak sütunu: Oil | 6 | – | – | – | – | – | – |
| CR49 | 27 | – | -1,2% [-3,0, +0,5] p=0,91 q=0,95 | -0,6% [-6,0, +4,8] p=0,59 q=0,95 | -2,4% [-5,5, +0,8] p=0,92 q=0,95 | +1,4% [-0,6, +3,4] p=0,09 q=0,73 | -0,3% [-2,7, +2,0] p=0,61 q=0,95 |
| CR50 | 27 | – | -0,4% [-2,2, +1,4] p=0,67 q=0,89 | -1,8% [-7,2, +3,6] p=0,74 q=0,89 | -1,0% [-3,7, +1,6] p=0,77 q=0,89 | +0,5% [-1,6, +2,6] p=0,32 q=0,89 | -0,4% [-2,4, +1,6] p=0,65 q=0,89 |
| CR50 / kaynak sütunu: Oil | 27 | – | +0,0% [-3,4, +3,4] p=0,49 q=0,97 | +6,1% [-0,9, +13,0] p=0,05 q=0,61 | +5,3% [-6,1, +16,7] p=0,18 q=0,61 | +7,2% [-8,8, +23,2] p=0,19 q=0,61 | +4,2% [-10,2, +18,6] p=0,28 q=0,71 |
| CR52 | 9 | – | -0,9% [-2,7, +0,9] p=0,82 q=0,82 | +5,5% [+4,1, +6,9] p=0,00 q=0,00 | +1,3% [-5,6, +8,1] p=0,36 q=0,63 | +1,2% [-8,3, +10,7] p=0,41 q=0,63 | -0,3% [-9,0, +8,4] p=0,52 q=0,65 |
| CR52 / kaynak sütunu: Banks | 9 | – | +2,3% [-0,1, +4,8] p=0,05 q=0,18 | +6,2% [-2,3, +14,8] p=0,10 q=0,18 | +11,6% [-1,9, +25,1] p=0,06 q=0,18 | +16,9% [-8,1, +41,9] p=0,11 q=0,18 | +14,5% [-5,6, +34,5] p=0,10 q=0,18 |
| CR54 | 5 | – | – | – | – | – | – |
| CR57 | 4 | – | – | – | – | – | – |
| CR57 / kaynak sütunu: Softw | 4 | – | – | – | – | – | – |
| CR58 | 6 | – | – | – | – | – | – |
| CR58 / kaynak sütunu: Oil | 6 | – | – | – | – | – | – |

2 haftalık, 1/2/6:

| Kriz | hafta | HAR+ortak (ağırlıksız) | HAR+ortak (kriz ağırlıklı, W=2) | PatchTST (ağırlıksız) | PatchTST (kriz ağırlıklı, W=2) | iTransformer (ağırlıksız) | iTransformer (kriz ağırlıklı, W=2) |
|---|---|---|---|---|---|---|---|
| CR46 | 3 | – | – | – | – | – | – |
| CR47 | 3 | – | – | – | – | – | – |
| CR47 / kaynak sütunu: Oil | 3 | – | – | – | – | – | – |
| CR49 | 14 | – | +0,4% [-2,9, +3,7] p=0,41 q=0,90 | -6,3% [-15,7, +3,1] p=0,89 q=0,98 | -3,3% [-8,7, +2,1] p=0,87 q=0,98 | -0,6% [-5,2, +4,0] p=0,60 q=0,98 | +0,5% [-2,7, +3,7] p=0,39 q=0,90 |
| CR50 | 13 | – | +0,8% [-2,7, +4,4] p=0,33 q=0,96 | -10,3% [-24,4, +3,7] p=0,91 q=0,98 | -6,0% [-14,1, +2,1] p=0,91 q=0,98 | -1,9% [-8,3, +4,5] p=0,72 q=0,98 | -0,3% [-3,5, +2,9] p=0,58 q=0,96 |
| CR50 / kaynak sütunu: Oil | 13 | – | +2,9% [-1,2, +7,0] p=0,09 q=0,18 | +10,1% [-0,4, +20,6] p=0,04 q=0,11 | +12,9% [-0,7, +26,4] p=0,04 q=0,11 | +21,7% [+1,1, +42,4] p=0,03 q=0,11 | +16,5% [-0,3, +33,2] p=0,04 q=0,11 |
| CR52 | 5 | – | – | – | – | – | – |
| CR52 / kaynak sütunu: Banks | 5 | – | – | – | – | – | – |
| CR54 | 3 | – | – | – | – | – | – |
| CR57 | 2 | – | – | – | – | – | – |
| CR57 / kaynak sütunu: Softw | 2 | – | – | – | – | – | – |
| CR58 | 3 | – | – | – | – | – | – |
| CR58 / kaynak sütunu: Oil | 3 | – | – | – | – | – | – |

Okuma: büyük iki blok olan CR49 ve CR50'de (27'şer hafta) derin modellerin HAR + ortak'a göre farkı sıfıra yakın (−2,4 ile +1,4). Görünürde güçlü iki
satır küçük örneklemlere dayanıyor: CR52 banka krizi, Banks sütununda iTransformer %16,9 (haftalık, 9 hafta, GA [−8,1, +41,9], q = 0,18) ve CR50,
Oil sütununda 2 haftalıkta iTransformer %21,7 (13 dönem, p = 0,03, q = 0,11). İkisi de krizin kaynak sektöründe, ama düzeltmeden sonra anlamlı değil ve
kaynak sektörü seçimi sonuçtan önce belirlendiği için (Alperen'in alanı) yön tutarlı, kanıt değil. CR52 satırındaki PatchTST'nin dar GA'sı (n = 9, haftalık HAC)
güvenilir sayılmamalı. Ayrıca 33–63 haftalık kriz örneklerinde bloklar arası bağımlılık HAC gecikme 4 ile kısmen yakalanıyor.

### 15.6 2015 varyantı

Eğitim ≤ 2015-12-31, doğrulama 2016–2018, test aynı. **Bu varyantın tanımı bir varsayımdır** (eğitim 2015'te bitiyor; doğrulama 2016'dan 2018 sonuna);
istenen başka bir doğrulama aralığı varsa yeniden koşulur. Ana sonuç 2012'dir. Hiperparametre ve W bu varyantta ayrıca (2016–2018 doğrulamasında) seçildi.


**haftalık, HAR 1/4/13 (2 haftalıkta 1/2/6), ayrım 2015 (eğitim 2015 sonuna kadar, doğrulama 2016–2018)**

QLIKE, ağırlıksız HAR+ortak'a göre

| Model | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|
| HAR+DY (ağırlıksız) | -0,6% [-2,9, +1,7] p=0,70 q=1,00 | -3,6% [-11,7, +4,4] p=0,81 q=0,98 | +0,5% [-0,4, +1,3] p=0,15 q=0,77 |
| HAR+DY (kriz ağırlıklı, W=5) | +3,1% [-3,6, +9,8] p=0,18 q=0,65 | +15,6% [-8,1, +39,3] p=0,10 q=0,31 | -1,5% [-2,6, -0,4] p=1,00 q=1,00 |
| HAR+Lasso (ağırlıksız) | -4,3% [-9,0, +0,4] p=0,96 q=1,00 | -12,6% [-28,8, +3,5] p=0,93 q=0,98 | -1,3% [-2,8, +0,2] p=0,95 q=1,00 |
| HAR+Lasso (kriz ağırlıklı, W=5) | -9,6% [-14,8, -4,5] p=1,00 q=1,00 | -1,1% [-17,2, +15,0] p=0,55 q=0,83 | -12,7% [-16,4, -9,1] p=1,00 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | -0,6% [-1,1, -0,2] p=1,00 q=1,00 | -1,4% [-2,6, -0,1] p=0,98 q=0,98 | -0,3% [-0,7, +0,0] p=0,97 q=1,00 |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | +2,0% [-5,5, +9,4] p=0,30 q=0,65 | +15,7% [-10,9, +42,4] p=0,13 q=0,31 | -3,0% [-4,0, -2,1] p=1,00 q=1,00 |
| HAR+ortak+Lasso (ağırlıksız) | +0,0% [-0,1, +0,2] p=0,39 q=0,73 | +0,1% [-0,4, +0,5] p=0,40 q=0,75 | +0,0% [-0,1, +0,2] p=0,44 q=1,00 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=3) | -5,8% [-10,7, -0,9] p=0,99 q=1,00 | +0,4% [-15,9, +16,6] p=0,48 q=0,80 | -8,1% [-11,1, -5,1] p=1,00 q=1,00 |
| HAR+ortak (ağırlıksız) | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=5) | +2,5% [-5,2, +10,3] p=0,26 q=0,65 | +16,6% [-10,9, +44,1] p=0,12 q=0,31 | -2,6% [-3,5, -1,6] p=1,00 q=1,00 |
| HAR (ağırlıksız) | -11,4% [-29,7, +6,9] p=0,89 q=1,00 | -41,2% [-106,5, +24,2] p=0,89 q=0,98 | -0,6% [-2,2, +1,1] p=0,75 q=1,00 |
| HAR (kriz ağırlıklı, W=5) | -6,0% [-12,1, -0,0] p=0,97 q=1,00 | -12,7% [-34,2, +8,8] p=0,87 q=0,98 | -3,6% [-5,2, -2,1] p=1,00 q=1,00 |
| PatchTST (ağırlıksız) | +3,3% [-0,9, +7,6] p=0,06 q=0,47 | +8,2% [-7,0, +23,3] p=0,15 q=0,32 | +1,6% [+0,5, +2,6] p=0,00 q=0,04 |
| PatchTST (kriz ağırlıklı, W=2) | +3,1% [-4,7, +10,9] p=0,22 q=0,65 | +18,1% [-9,4, +45,7] p=0,10 q=0,31 | -2,4% [-4,1, -0,6] p=1,00 q=1,00 |
| iTransformer (ağırlıksız) | +1,4% [-0,0, +2,7] p=0,03 q=0,38 | +3,0% [-1,4, +7,5] p=0,09 q=0,31 | +0,8% [-0,1, +1,6] p=0,04 q=0,29 |
| iTransformer (kriz ağırlıklı, W=2) | +4,9% [-4,9, +14,7] p=0,16 q=0,65 | +21,0% [-13,7, +55,7] p=0,12 q=0,31 | -1,0% [-2,9, +1,0] p=0,84 q=1,00 |


**haftalık, HAR 1/4/52 (2 haftalıkta 1/2/26), ayrım 2015 (eğitim 2015 sonuna kadar, doğrulama 2016–2018)**

QLIKE, ağırlıksız HAR+ortak'a göre

| Model | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|
| HAR+DY (ağırlıksız) | +0,2% [-1,5, +1,8] p=0,41 q=0,72 | -0,3% [-5,9, +5,3] p=0,54 q=0,84 | +0,4% [-0,6, +1,4] p=0,24 q=1,00 |
| HAR+DY (kriz ağırlıklı, W=5) | +2,3% [-3,4, +7,9] p=0,22 q=0,72 | +14,6% [-5,2, +34,4] p=0,08 q=0,22 | -2,1% [-3,5, -0,7] p=1,00 q=1,00 |
| HAR+Lasso (ağırlıksız) | -3,5% [-8,6, +1,6] p=0,91 q=1,00 | -10,8% [-29,4, +7,7] p=0,87 q=0,89 | -0,9% [-2,3, +0,4] p=0,91 q=1,00 |
| HAR+Lasso (kriz ağırlıklı, W=5) | -3,4% [-7,4, +0,5] p=0,96 q=1,00 | +6,2% [-6,8, +19,2] p=0,18 q=0,31 | -6,8% [-9,0, -4,7] p=1,00 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | +0,1% [-0,5, +0,7] p=0,38 q=0,72 | +1,3% [-0,6, +3,2] p=0,10 q=0,22 | -0,3% [-0,7, -0,0] p=0,98 q=1,00 |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | +1,2% [-4,8, +7,3] p=0,34 q=0,72 | +13,8% [-8,0, +35,6] p=0,11 q=0,22 | -3,2% [-4,2, -2,1] p=1,00 q=1,00 |
| HAR+ortak+Lasso (ağırlıksız) | +0,0% [+nan, +nan] | +0,0% [+nan, +nan] | +0,0% [+nan, +nan] |
| HAR+ortak+Lasso (kriz ağırlıklı, W=3) | -6,6% [-10,0, -3,1] p=1,00 q=1,00 | -2,7% [-13,1, +7,7] p=0,69 q=0,89 | -7,9% [-10,8, -5,1] p=1,00 q=1,00 |
| HAR+ortak (ağırlıksız) | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=5) | +1,4% [-4,5, +7,3] p=0,32 q=0,72 | +13,3% [-8,0, +34,6] p=0,11 q=0,22 | -2,8% [-3,8, -1,8] p=1,00 q=1,00 |
| HAR (ağırlıksız) | -9,3% [-22,7, +4,2] p=0,91 q=1,00 | -31,0% [-80,3, +18,3] p=0,89 q=0,89 | -1,6% [-3,3, +0,2] p=0,96 q=1,00 |
| HAR (kriz ağırlıklı, W=5) | -6,1% [-10,6, -1,5] p=1,00 q=1,00 | -8,0% [-24,2, +8,2] p=0,83 q=0,89 | -5,4% [-7,5, -3,3] p=1,00 q=1,00 |
| PatchTST (ağırlıksız) | -0,1% [-2,9, +2,6] p=0,54 q=0,84 | -5,0% [-14,4, +4,4] p=0,85 q=0,89 | +1,6% [+0,3, +2,9] p=0,01 q=0,12 |
| PatchTST (kriz ağırlıklı, W=2) | +1,4% [-2,9, +5,7] p=0,26 q=0,72 | +9,9% [-5,4, +25,2] p=0,10 q=0,22 | -1,6% [-2,9, -0,3] p=0,99 q=1,00 |
| iTransformer (ağırlıksız) | +1,4% [-0,4, +3,3] p=0,07 q=0,72 | +4,0% [-2,3, +10,3] p=0,11 q=0,22 | +0,5% [-0,4, +1,4] p=0,15 q=1,00 |
| iTransformer (kriz ağırlıklı, W=5) | +2,9% [-4,4, +10,2] p=0,22 q=0,72 | +16,7% [-9,6, +43,0] p=0,11 q=0,22 | -2,0% [-3,4, -0,7] p=1,00 q=1,00 |


**2 haftalık, HAR 1/4/13 (2 haftalıkta 1/2/6), ayrım 2015 (eğitim 2015 sonuna kadar, doğrulama 2016–2018)**

QLIKE, ağırlıksız HAR+ortak'a göre

| Model | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|
| HAR+DY (ağırlıksız) | -0,7% [-2,4, +1,1] p=0,77 q=0,98 | -1,3% [-4,4, +1,9] p=0,78 q=0,91 | -0,1% [-1,4, +1,1] p=0,59 q=1,00 |
| HAR+DY (kriz ağırlıklı, W=5) | +3,4% [-7,0, +13,8] p=0,26 q=0,62 | +13,3% [-7,7, +34,4] p=0,11 q=0,41 | -5,0% [-7,2, -2,8] p=1,00 q=1,00 |
| HAR+Lasso (ağırlıksız) | -5,7% [-16,2, +4,7] p=0,86 q=0,98 | -11,3% [-33,0, +10,3] p=0,84 q=0,91 | -1,0% [-2,3, +0,2] p=0,94 q=1,00 |
| HAR+Lasso (kriz ağırlıklı, W=5) | -13,1% [-26,1, -0,1] p=0,98 q=0,98 | +4,5% [-21,0, +30,1] p=0,36 q=0,55 | -28,0% [-34,5, -21,5] p=1,00 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | -1,6% [-3,1, +0,0] p=0,97 q=0,98 | -2,6% [-5,7, +0,4] p=0,95 q=0,95 | -0,7% [-1,4, +0,1] p=0,96 q=1,00 |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | +4,1% [-9,1, +17,2] p=0,27 q=0,62 | +14,2% [-13,0, +41,4] p=0,16 q=0,41 | -4,5% [-6,3, -2,7] p=1,00 q=1,00 |
| HAR+ortak+Lasso (ağırlıksız) | +0,1% [-0,7, +0,9] p=0,42 q=0,79 | +0,7% [-0,8, +2,1] p=0,19 q=0,41 | -0,4% [-0,8, +0,0] p=0,97 q=1,00 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=5) | -11,9% [-27,7, +3,8] p=0,93 q=0,98 | +6,0% [-25,3, +37,3] p=0,35 q=0,55 | -27,1% [-34,1, -20,2] p=1,00 q=1,00 |
| HAR+ortak (ağırlıksız) | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=5) | +5,2% [-8,8, +19,1] p=0,23 q=0,62 | +15,8% [-13,1, +44,7] p=0,15 q=0,41 | -3,8% [-5,6, -2,0] p=1,00 q=1,00 |
| HAR (ağırlıksız) | -12,1% [-35,5, +11,3] p=0,84 q=0,98 | -25,9% [-74,3, +22,5] p=0,85 q=0,91 | -0,4% [-2,2, +1,4] p=0,68 q=1,00 |
| HAR (kriz ağırlıklı, W=5) | -4,1% [-9,7, +1,5] p=0,92 q=0,98 | -3,2% [-14,8, +8,3] p=0,71 q=0,91 | -4,8% [-7,0, -2,5] p=1,00 q=1,00 |
| PatchTST (ağırlıksız) | +3,4% [-2,7, +9,4] p=0,14 q=0,62 | +5,0% [-6,8, +16,9] p=0,21 q=0,41 | +1,9% [-0,3, +4,2] p=0,05 q=0,69 |
| PatchTST (kriz ağırlıklı, W=5) | +6,1% [-14,7, +26,9] p=0,28 q=0,62 | +23,8% [-18,0, +65,6] p=0,14 q=0,41 | -8,8% [-12,6, -5,1] p=1,00 q=1,00 |
| iTransformer (ağırlıksız) | +5,1% [-3,0, +13,2] p=0,11 q=0,62 | +9,8% [-6,0, +25,6] p=0,12 q=0,41 | +1,1% [-1,5, +3,8] p=0,20 q=1,00 |
| iTransformer (kriz ağırlıklı, W=2) | +4,3% [-10,9, +19,4] p=0,29 q=0,62 | +12,4% [-18,8, +43,6] p=0,22 q=0,41 | -2,6% [-6,9, +1,8] p=0,88 q=1,00 |


**2 haftalık, HAR 1/4/52 (2 haftalıkta 1/2/26), ayrım 2015 (eğitim 2015 sonuna kadar, doğrulama 2016–2018)**

QLIKE, ağırlıksız HAR+ortak'a göre

| Model | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|
| HAR+DY (ağırlıksız) | +0,6% [-0,8, +2,0] p=0,20 q=0,80 | +2,1% [-0,4, +4,6] p=0,05 q=0,28 | -0,6% [-1,9, +0,8] p=0,80 q=1,00 |
| HAR+DY (kriz ağırlıklı, W=5) | +2,2% [-6,6, +11,1] p=0,31 q=0,80 | +13,0% [-4,2, +30,3] p=0,07 q=0,28 | -6,5% [-9,1, -3,9] p=1,00 q=1,00 |
| HAR+Lasso (ağırlıksız) | -4,8% [-11,9, +2,2] p=0,91 q=1,00 | -6,8% [-22,3, +8,6] p=0,80 q=0,87 | -3,2% [-5,2, -1,2] p=1,00 q=1,00 |
| HAR+Lasso (kriz ağırlıklı, W=5) | -16,7% [-26,2, -7,3] p=1,00 q=1,00 | +1,5% [-15,6, +18,5] p=0,43 q=0,65 | -31,5% [-39,1, -23,9] p=1,00 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | +0,1% [-0,8, +0,9] p=0,43 q=0,80 | +1,0% [-0,5, +2,4] p=0,10 q=0,28 | -0,7% [-1,2, -0,1] p=0,99 q=1,00 |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | +2,0% [-8,2, +12,2] p=0,35 q=0,80 | +12,0% [-9,0, +32,9] p=0,14 q=0,28 | -6,0% [-8,5, -3,5] p=1,00 q=1,00 |
| HAR+ortak+Lasso (ağırlıksız) | +0,0% [+nan, +nan] | +0,0% [+nan, +nan] | +0,0% [+nan, +nan] |
| HAR+ortak+Lasso (kriz ağırlıklı, W=5) | -15,4% [-25,1, -5,7] p=1,00 q=1,00 | -0,2% [-18,7, +18,3] p=0,51 q=0,65 | -27,7% [-34,7, -20,7] p=1,00 q=1,00 |
| HAR+ortak (ağırlıksız) | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=5) | +2,7% [-7,7, +13,1] p=0,31 q=0,80 | +12,2% [-9,5, +33,9] p=0,14 q=0,28 | -5,0% [-7,3, -2,8] p=1,00 q=1,00 |
| HAR (ağırlıksız) | -10,3% [-28,4, +7,9] p=0,87 q=1,00 | -19,5% [-58,7, +19,7] p=0,83 q=0,87 | -2,7% [-5,2, -0,3] p=0,99 q=1,00 |
| HAR (kriz ağırlıklı, W=5) | -4,7% [-9,6, +0,3] p=0,97 q=1,00 | +0,4% [-9,4, +10,2] p=0,47 q=0,65 | -8,8% [-12,3, -5,2] p=1,00 q=1,00 |
| PatchTST (ağırlıksız) | -2,0% [-6,4, +2,3] p=0,82 q=1,00 | -5,3% [-14,1, +3,6] p=0,87 q=0,87 | +0,6% [-1,4, +2,6] p=0,28 q=1,00 |
| PatchTST (kriz ağırlıklı, W=5) | +0,7% [-10,9, +12,4] p=0,45 q=0,80 | +14,1% [-9,5, +37,7] p=0,13 q=0,28 | -10,1% [-13,9, -6,3] p=1,00 q=1,00 |
| iTransformer (ağırlıksız) | +0,2% [-4,2, +4,7] p=0,46 q=0,80 | +1,9% [-8,0, +11,7] p=0,36 q=0,62 | -1,1% [-4,4, +2,2] p=0,74 q=1,00 |
| iTransformer (kriz ağırlıklı, W=2) | +1,6% [-2,6, +5,7] p=0,23 q=0,80 | +4,8% [-3,8, +13,3] p=0,14 q=0,28 | -1,1% [-3,3, +1,1] p=0,83 q=1,00 |


Okuma: 2012 ve 2015 varyantları aynı şeyi söylüyor. Bütün testte en küçük q = 0,053; tek q < 0,05 haftalık 1/4/13'te PatchTST'nin normal haftalarda kazancı (q = 0,037),
yani 2012 varyantındaki tek hücrenin tekrarı. Kriz haftalarında en küçük q = 0,21. Doğrusal modellerde kriz ağırlığı 2015'te daha yüksek W seçiyor (HAR + ortak ve DY için çoğunlukla 5; derin modellerde 2–5);
kriz haftalarındaki nokta kazancı %5–24, normal haftalardaki kayıp %1–10 (Lasso'lu ağırlıklı sürümlerde %8–28).

### 15.7 Burcu Hoca tablosu: piyasa etkisini ele alma yolları

Tek model: **iTransformer**, haftalık, HAR 1/4/13, ağırlıksız (W = 1), ayrım 2012, 4 yol: (1) ham, (2) FF3 artığı, (3) CAPM artığı, (4) ham +
**ADS** (Aruoba–Diebold–Scotti iş koşulları endeksi, repodaki `data/raw/ads_index_gunluk.csv`, haftanın son gününe taşınmış) iTransformer'a 50. değişken
sütunu olarak. **VIX repoda yok**; yerine ADS kullanıldı. **ADS geriye dönük düzeltilen bir seridir**, bu yüzden gerçek zamanlı bilgi değildir (look-ahead
içerir) ve bu satır yalnız bir üst sınır göstergesidir. Her satır iTransformer'ın **aynı girdinin HAR + ortak'ına** göre iyileşmesidir (hedefler farklı olduğu
için mutlak hatalar karşılaştırılmaz; ham ve ham + ADS aynı hedeftir). q'lar her satırın kendi tablosundaki (7 model) ailedendir, ham satırının q'su bütün
ana tablo ailesinden olduğu için daha büyüktür.

| Girdi | Ölçü | iT / HAR+ortak, bütün test | iT / HAR+ortak, kriz haftaları | iT / HAR+ortak, normal haftalar |
|---|---|---|---|---|
| ham | QLIKE | +1,5% [-0,3, +3,2] p=0,05 q=0,37 | +3,5% [-2,2, +9,2] p=0,12 q=0,26 | +0,7% [-0,4, +1,8] p=0,09 q=0,71 |
| ham | MSE | +1,0% [+0,1, +1,9] p=0,01 q=0,11 | +1,7% [-0,4, +3,9] p=0,06 q=0,23 | +0,8% [-0,2, +1,8] p=0,06 q=0,43 |
| FF3 artığı | QLIKE | +3,8% [+1,9, +5,6] p=0,00 q=0,00 | -0,1% [-5,5, +5,3] p=0,52 q=0,89 | +4,6% [+2,8, +6,5] p=0,00 q=0,00 |
| FF3 artığı | MSE | +2,8% [+1,5, +4,1] p=0,00 q=0,00 | -0,0% [-4,0, +3,9] p=0,51 q=0,92 | +3,4% [+2,2, +4,7] p=0,00 q=0,00 |
| CAPM artığı | QLIKE | +2,5% [+1,2, +3,8] p=0,00 q=0,00 | +0,1% [-3,0, +3,2] p=0,47 q=0,88 | +3,1% [+1,7, +4,4] p=0,00 q=0,00 |
| CAPM artığı | MSE | +2,2% [+1,2, +3,2] p=0,00 q=0,00 | +0,3% [-2,1, +2,8] p=0,40 q=0,80 | +2,6% [+1,6, +3,7] p=0,00 q=0,00 |
| ham + ADS (50. sütun) | QLIKE | +2,6% [-0,4, +5,5] p=0,04 q=0,26 | +5,9% [-4,4, +16,2] p=0,13 q=0,80 | +1,4% [+0,3, +2,5] p=0,01 q=0,05 |
| ham + ADS (50. sütun) | MSE | +1,5% [+0,3, +2,7] p=0,01 q=0,05 | +2,8% [-1,1, +6,6] p=0,08 q=0,49 | +1,1% [-0,0, +2,3] p=0,03 q=0,15 |

**Doğrudan karşılaştırma: iTransformer, ham + ADS ham'a göre (aynı hedef, aynı haftalar; + = ADS ile daha az hata)**

| Ölçü | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|
| QLIKE | +1,1% [-0,4, +2,6] p=0,07 | +2,5% [-2,8, +7,7] p=0,18 | +0,7% [+0,0, +1,3] p=0,02 |
| MSE | +0,5% [-0,3, +1,2] p=0,10 | +1,1% [-1,4, +3,5] p=0,20 | +0,3% [-0,3, +1,0] p=0,16 |

Okuma: FF3 ve CAPM'de iTransformer'ın HAR + ortak'a göre kazancı (%3,8 ve %2,5, q < 0,001) ham veridekinden (%1,5, q = 0,37) büyük ve anlamlı, ama
tamamı normal haftalardan geliyor; kriz haftalarında ikisinde de sıfır. Olası okuma: piyasa etkisini çıkarmak derin modelin doğrusal olmayan yapısını normal
dönemde görünür kılıyor, krizlerde yardım etmiyor; bu veriyle kanıtlanmadı. ADS 50. sütun olarak ham veride küçük bir iyileşme veriyor (QLIKE %1,1 [−0,4, +2,6], p = 0,07;
normal haftalarda %0,7, p = 0,02); gerçek zamanlı olmadığı ve etki küçük olduğu için sonuç olarak kullanılmaz. VIX ile yapılmadı.

### 15.8 Adım 5: kriz türü bayrakları, sözlük, embedding

Hepsi ham girdi, ayrım 2012, 4 konfigürasyon (haftalık/2 haftalık × HAR A/B). Her özellik ailesi **HAR + ortak'a ortak (havuzlu) katsayılı ek sütun**
olarak eklendi (Frisch–Waugh ile) ve ayrıca iTransformer'a ek token olarak verildi. Ailelerin ayarı (geri bakış penceresi K, PCA boyutu) yalnız
doğrulamada seçildi. **Her özellik için aynı özelliğin 52 hafta (2 haftalıkta 26 dönem) kaydırılmış plasebosu** koşuldu; gerçek özellik hem HAR + ortak'a
hem özelliksiz tabana hem de plaseboya göre sınandı.

| Aile | İçerik | Look-ahead önlemi |
|---|---|---|
| **Kriz türü bayrakları** (5.1) | `crisis_intervals_v0.csv`'deki 8 `type` değeri için 0/1; kriz başlangıcından itibaren K ∈ {4, 13, 26} dönem boyunca 1 | Yalnız o hafta bilinen: başlamış mı, türü ne. **Bitiş tarihi kullanılmaz**; kriz bitişi bayrağı kapatmaz, K dönemlik sabit pencere kapatır. Alperen'in dalında kriz türü kodu yok (`origin/alperen` yalnız getiri modelleri), kendi kodumla kuruldu |
| **Sözlük sayımları** (5.2) | **Loughran–McDonald finans sözlüğünün 5 kategorisi** (negatif, pozitif, belirsizlik, davacı, kısıtlayıcı); metin = o haftalarda aktif olay adları (Alperen `events_merged.csv`, kapsam içi ve tarihli 152 olay), log1p sayım, K ∈ {1, 4, 13} | Olay yalnız tarihinden itibaren |
| **Embedding** (5.3) | `all-MiniLM-L6-v2` metin vektörü, **PCA yalnız eğitimden** k ∈ {4, 8}; olay yoksa `"No major event this week."` metni | PCA ve standartlaştırma eğitimden |

**Sözlük hakkında not (5.2):** 11 Aralık toplantısında söz verilen sözlük, oturum kayıtlarında ve `16_hoca_toplantisi_2026-12-07.md` /
`NLP_ARASTIRMA_RAPORU.md`'de "Loughran–McDonald finans sözlüğü" (sentiment için iyi/kötü kelime listeleri; FinBERT ve LLM yanında) olarak geçiyor.
Toplantıda hangi kelime gruplarının kullanılacağı belirtilmemiş, yalnız pozitif/negatif geçiyor; bu yüzden LM'nin standart 5 kategorisi alındı
(karar benim; ekip istediği grupları belirtirse yeniden koşulur). Burcu Hoca'nın önerdiği keyword tabanlı 0/1 boyut (savaş, finansal kriz) bu koşuda
**kriz türü bayraklarıyla büyük ölçüde karşılanıyor** (geopolitical_war, financial vb.), ayrıca kelime listesi yazılmadı. LM dosyası (`LM.csv`) PyPI'daki `pysentiment2` paketinin veri dosyasından alındı ve
yeniden dağıtım koşulları nedeniyle repoya eklenmedi (`nlp_olay/ham_veri/lm/`, .gitignore).

**"No major event this week." oranı** (olay bulunmayan hafta oranı; K = geriye bakış penceresi): haftalıkta K = 1 için bütün örneklemde %95,2 (eğitim %96,4,
doğrulama %95,5, test %88,4), K = 4 için %83,3 (test %63,4), K = 13 için %58,2 (test %18,8). 2 haftalıkta K = 1: %90,9 (test %79,2), K = 4: %83,3 (test %64,4),
K = 13: %60,4 (test %22,3). Yani metin özelliklerinin çoğu hafta için boş metin olduğu, test döneminde daha dolu olduğu bir veri var; bu eğitim ve test dağılımları
arasında kayma demektir ve embedding ile sözlük özelliklerinin kazanç üretmemesinin olası bir nedeni.

**Sonuç, özet:** a) HAR + ortak'a eklenen havuzlu özellikler **kötüleştiriyor** (ağırlıksız QLIKE: bayrak %−4 ile %−13, embedding %−1 ile %−4, sözlük %−0,2 ile
%−1,7, bütün test; plasebolar ≈ %0) ve kriz haftalarında en çok bayrak kötüleştiriyor (eğitimdeki kriz türü etkileri test krizlerine taşınmıyor).
b) iTransformer'a verilen aynı özellikler yalnız haftalık 1/4/13'te özelliksiz iTransformer'a göre bir miktar iyileştiriyor (QLIKE %1,1–1,5, q = 0,20 bütün testte; normal
haftalarda %0,6–0,8, q = 0,03–0,05) ve diğer üç konfigürasyonda bütün testte sıfıra yakın ya da negatif (q ≥ 0,49). Tutarlı bir kanıt yok. c) Plasebo karşılaştırması yalnız
HAR + ortak + özellik modelleri için koşuldu (iTransformer + kaydırılmış özellik koşulmadı); orada hiçbir özellik ailesi plaseboyu bütün testte geçmiyor (q ≥ 0,96).
d) Kriz ağırlıklı HAR + ortak'ın kriz haftası kazancı (%6–10) bayrak eklenince negatife dönüyor (−%5 ile −%30), embedding eklenince %0–8'e, sözlük eklenince haftalık 1/4/13'te aynı (%8), diğer üç konfigürasyonda %3–6'ya iniyor.

Aşağıda her konfigürasyon için üç taban; QLIKE; W = 1 satırları ve seçilen W:

#### Haftalık, HAR 1/4/13

QLIKE, ağırlıksız HAR+ortak'a göre:

| Model | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|
| HAR+ortak+bayrak(plasebo) (ağırlıksız) | -0,0% [-0,4, +0,3] p=0,56 q=0,88 | +0,3% [-1,0, +1,7] p=0,31 q=0,42 | -0,2% [-0,5, +0,2] p=0,83 q=1,00 |
| HAR+ortak+bayrak(plasebo) (kriz ağırlıklı, W=2) | +1,6% [-2,0, +5,2] p=0,19 q=0,52 | +8,8% [-3,9, +21,5] p=0,09 q=0,23 | -1,0% [-1,5, -0,5] p=1,00 q=1,00 |
| HAR+ortak+bayrak (ağırlıksız) | -4,0% [-8,5, +0,5] p=0,96 q=0,99 | -16,1% [-31,0, -1,3] p=0,98 q=1,00 | +0,4% [-0,0, +0,8] p=0,03 q=0,13 |
| HAR+ortak+bayrak (kriz ağırlıklı, W=2) | -3,2% [-5,8, -0,5] p=0,99 q=0,99 | -11,4% [-19,6, -3,2] p=1,00 q=1,00 | -0,1% [-0,4, +0,1] p=0,84 q=1,00 |
| HAR+ortak+emb(plasebo) (ağırlıksız) | -0,1% [-0,4, +0,2] p=0,80 q=0,99 | +0,4% [-0,0, +0,8] p=0,04 q=0,23 | -0,3% [-0,6, +0,0] p=0,97 q=1,00 |
| HAR+ortak+emb(plasebo) (kriz ağırlıklı, W=5) | +2,6% [-5,2, +10,3] p=0,26 q=0,52 | +16,5% [-11,2, +44,2] p=0,12 q=0,23 | -2,5% [-3,5, -1,5] p=1,00 q=1,00 |
| HAR+ortak+emb (ağırlıksız) | -1,2% [-2,7, +0,4] p=0,93 q=0,99 | -1,9% [-6,2, +2,5] p=0,80 q=0,95 | -0,9% [-2,3, +0,5] p=0,89 q=1,00 |
| HAR+ortak+emb (kriz ağırlıklı, W=5) | -2,1% [-7,6, +3,5] p=0,77 q=0,99 | +7,6% [-11,6, +26,9] p=0,22 q=0,32 | -5,6% [-7,5, -3,7] p=1,00 q=1,00 |
| HAR+ortak+sozluk(plasebo) (ağırlıksız) | +0,0% [-0,1, +0,1] p=0,27 q=0,52 | +0,2% [-0,0, +0,4] p=0,05 q=0,23 | -0,0% [-0,1, +0,1] p=0,62 q=1,00 |
| HAR+ortak+sozluk(plasebo) (kriz ağırlıklı, W=3) | +2,1% [-3,6, +7,7] p=0,24 q=0,52 | +12,4% [-7,7, +32,4] p=0,12 q=0,23 | -1,7% [-2,4, -1,0] p=1,00 q=1,00 |
| HAR+ortak+sozluk (ağırlıksız) | -0,2% [-0,6, +0,2] p=0,87 q=0,99 | -0,2% [-1,1, +0,7] p=0,68 q=0,86 | -0,2% [-0,6, +0,2] p=0,86 q=1,00 |
| HAR+ortak+sozluk (kriz ağırlıklı, W=3) | -0,3% [-4,6, +4,1] p=0,55 q=0,88 | +8,3% [-6,8, +23,4] p=0,14 q=0,23 | -3,4% [-4,6, -2,2] p=1,00 q=1,00 |
| HAR+ortak (ağırlıksız) | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | +1,6% [-2,1, +5,3] p=0,20 q=0,52 | +8,2% [-5,0, +21,4] p=0,11 q=0,23 | -0,9% [-1,3, -0,5] p=1,00 q=1,00 |
| HAR (ağırlıksız) | -11,4% [-29,7, +6,9] p=0,89 q=0,99 | -41,2% [-106,5, +24,2] p=0,89 q=0,99 | -0,6% [-2,2, +1,1] p=0,75 q=1,00 |
| iTransformer+bayrak (ağırlıksız) | +2,9% [-0,3, +6,2] p=0,04 q=0,24 | +7,0% [-4,5, +18,4] p=0,12 q=0,23 | +1,5% [+0,4, +2,5] p=0,00 q=0,04 |
| iTransformer+emb (ağırlıksız) | +2,6% [-0,3, +5,4] p=0,04 q=0,24 | +5,4% [-4,6, +15,5] p=0,15 q=0,23 | +1,5% [+0,5, +2,6] p=0,00 q=0,04 |
| iTransformer+sozluk (ağırlıksız) | +2,8% [-0,3, +6,0] p=0,04 q=0,24 | +6,9% [-4,2, +17,9] p=0,11 q=0,23 | +1,4% [+0,2, +2,5] p=0,01 q=0,06 |
| iTransformer (ağırlıksız) | +1,5% [-0,3, +3,2] p=0,05 q=0,24 | +3,5% [-2,2, +9,2] p=0,12 q=0,23 | +0,7% [-0,4, +1,8] p=0,09 q=0,36 |
| iTransformer (kriz ağırlıklı, W=2) | +2,5% [-2,2, +7,3] p=0,15 q=0,52 | +10,6% [-6,2, +27,3] p=0,11 q=0,23 | -0,4% [-1,4, +0,6] p=0,79 q=1,00 |

QLIKE, özelliksiz aynı modelin aynı W halinden iyi mi:

| Model | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|
| HAR+ortak+bayrak(plasebo) (ağırlıksız) | -0,0% [-0,4, +0,3] p=0,56 q=0,96 | +0,3% [-1,0, +1,7] p=0,31 q=0,49 | -0,2% [-0,5, +0,2] p=0,83 q=0,97 |
| HAR+ortak+bayrak (ağırlıksız) | -4,0% [-8,5, +0,5] p=0,96 q=0,96 | -16,1% [-31,0, -1,3] p=0,98 q=0,98 | +0,4% [-0,0, +0,8] p=0,03 q=0,06 |
| HAR+ortak+emb(plasebo) (ağırlıksız) | -0,1% [-0,4, +0,2] p=0,80 q=0,96 | +0,4% [-0,0, +0,8] p=0,04 q=0,29 | -0,3% [-0,6, +0,0] p=0,97 q=0,97 |
| HAR+ortak+emb (ağırlıksız) | -1,2% [-2,7, +0,4] p=0,93 q=0,96 | -1,9% [-6,2, +2,5] p=0,80 q=0,97 | -0,9% [-2,3, +0,5] p=0,89 q=0,97 |
| HAR+ortak+sozluk(plasebo) (ağırlıksız) | +0,0% [-0,1, +0,1] p=0,27 q=0,75 | +0,2% [-0,0, +0,4] p=0,05 q=0,29 | -0,0% [-0,1, +0,1] p=0,62 q=0,97 |
| HAR+ortak+sozluk (ağırlıksız) | -0,2% [-0,6, +0,2] p=0,87 q=0,96 | -0,2% [-1,1, +0,7] p=0,68 q=0,93 | -0,2% [-0,6, +0,2] p=0,86 q=0,97 |
| HAR+ortak (ağırlıksız) | – | – | – |
| HAR (ağırlıksız) | – | – | – |
| iTransformer+bayrak (ağırlıksız) | +1,5% [-0,3, +3,2] p=0,05 q=0,20 | +3,6% [-2,7, +9,9] p=0,13 q=0,37 | +0,7% [+0,1, +1,4] p=0,01 q=0,05 |
| iTransformer+emb (ağırlıksız) | +1,1% [-0,3, +2,5] p=0,06 q=0,20 | +2,0% [-2,9, +6,9] p=0,21 q=0,39 | +0,8% [+0,2, +1,4] p=0,00 q=0,03 |
| iTransformer+sozluk (ağırlıksız) | +1,4% [-0,3, +3,0] p=0,05 q=0,20 | +3,5% [-2,4, +9,4] p=0,13 q=0,37 | +0,6% [+0,0, +1,2] p=0,02 q=0,05 |
| iTransformer (ağırlıksız) | – | – | – |

QLIKE, aynı özelliğin kaydırılmış (plasebo) halinden iyi mi:

| Model | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|
| HAR+ortak+bayrak(plasebo) (ağırlıksız) | – | – | – |
| HAR+ortak+bayrak (ağırlıksız) | -4,0% [-8,4, +0,4] p=0,96 q=1,00 | -16,5% [-30,8, -2,2] p=0,99 q=0,99 | +0,6% [+0,0, +1,1] p=0,02 q=0,06 |
| HAR+ortak+emb(plasebo) (ağırlıksız) | – | – | – |
| HAR+ortak+emb (ağırlıksız) | -1,0% [-2,7, +0,6] p=0,89 q=1,00 | -2,3% [-6,7, +2,2] p=0,84 q=0,99 | -0,6% [-2,1, +0,9] p=0,79 q=1,00 |
| HAR+ortak+sozluk(plasebo) (ağırlıksız) | – | – | – |
| HAR+ortak+sozluk (ağırlıksız) | -0,3% [-0,7, +0,2] p=0,88 q=1,00 | -0,4% [-1,4, +0,7] p=0,76 q=0,99 | -0,2% [-0,6, +0,2] p=0,83 q=1,00 |
| HAR+ortak (ağırlıksız) | – | – | – |
| HAR (ağırlıksız) | – | – | – |
| iTransformer+bayrak (ağırlıksız) | – | – | – |
| iTransformer+emb (ağırlıksız) | – | – | – |
| iTransformer+sozluk (ağırlıksız) | – | – | – |
| iTransformer (ağırlıksız) | – | – | – |

#### Haftalık, HAR 1/4/52

QLIKE, ağırlıksız HAR+ortak'a göre:

| Model | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|
| HAR+ortak+bayrak(plasebo) (ağırlıksız) | -0,2% [-0,6, +0,2] p=0,81 q=1,00 | +0,0% [-1,4, +1,4] p=0,49 q=0,80 | -0,3% [-0,6, +0,1] p=0,90 q=1,00 |
| HAR+ortak+bayrak(plasebo) (kriz ağırlıklı, W=5) | +1,5% [-3,9, +7,0] p=0,29 q=0,70 | +12,6% [-7,1, +32,3] p=0,11 q=0,33 | -2,4% [-3,4, -1,3] p=1,00 q=1,00 |
| HAR+ortak+bayrak (ağırlıksız) | -5,3% [-12,4, +1,7] p=0,93 q=1,00 | -21,9% [-46,8, +3,1] p=0,95 q=0,95 | +0,5% [+0,1, +0,8] p=0,00 q=0,05 |
| HAR+ortak+bayrak (kriz ağırlıklı, W=5) | -3,1% [-5,4, -0,8] p=1,00 q=1,00 | -5,4% [-12,9, +2,2] p=0,92 q=0,95 | -2,3% [-3,8, -0,8] p=1,00 q=1,00 |
| HAR+ortak+emb(plasebo) (ağırlıksız) | -0,1% [-0,4, +0,1] p=0,79 q=1,00 | +0,3% [-0,0, +0,7] p=0,05 q=0,33 | -0,3% [-0,6, +0,1] p=0,95 q=1,00 |
| HAR+ortak+emb(plasebo) (kriz ağırlıklı, W=5) | +1,3% [-4,5, +7,1] p=0,33 q=0,70 | +12,8% [-8,4, +34,0] p=0,12 q=0,33 | -2,8% [-3,8, -1,8] p=1,00 q=1,00 |
| HAR+ortak+emb (ağırlıksız) | -1,1% [-2,5, +0,3] p=0,93 q=1,00 | -1,7% [-5,5, +2,2] p=0,80 q=0,95 | -0,9% [-2,2, +0,5] p=0,90 q=1,00 |
| HAR+ortak+emb (kriz ağırlıklı, W=5) | -2,6% [-7,2, +2,1] p=0,86 q=1,00 | +6,4% [-10,0, +22,9] p=0,22 q=0,47 | -5,7% [-7,6, -3,9] p=1,00 q=1,00 |
| HAR+ortak+sozluk(plasebo) (ağırlıksız) | +0,1% [-0,1, +0,2] p=0,17 q=0,70 | +0,3% [-0,1, +0,6] p=0,06 q=0,33 | -0,0% [-0,1, +0,0] p=0,81 q=1,00 |
| HAR+ortak+sozluk(plasebo) (kriz ağırlıklı, W=3) | +1,4% [-3,0, +5,8] p=0,27 q=0,70 | +10,3% [-5,5, +26,1] p=0,10 q=0,33 | -1,8% [-2,5, -1,0] p=1,00 q=1,00 |
| HAR+ortak+sozluk (ağırlıksız) | -1,6% [-2,7, -0,6] p=1,00 q=1,00 | -2,9% [-6,4, +0,5] p=0,95 q=0,95 | -1,2% [-1,9, -0,5] p=1,00 q=1,00 |
| HAR+ortak+sozluk (kriz ağırlıklı, W=3) | -1,1% [-4,2, +2,0] p=0,75 q=1,00 | +5,6% [-5,3, +16,5] p=0,16 q=0,38 | -3,4% [-4,7, -2,2] p=1,00 q=1,00 |
| HAR+ortak (ağırlıksız) | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=3) | +1,4% [-2,9, +5,7] p=0,27 q=0,70 | +10,0% [-5,6, +25,6] p=0,11 q=0,33 | -1,7% [-2,3, -1,0] p=1,00 q=1,00 |
| HAR (ağırlıksız) | -9,3% [-22,7, +4,2] p=0,91 q=1,00 | -31,0% [-80,3, +18,3] p=0,89 q=0,95 | -1,6% [-3,3, +0,2] p=0,96 q=1,00 |
| iTransformer+bayrak (ağırlıksız) | +0,4% [-0,8, +1,6] p=0,25 q=0,70 | +0,1% [-3,9, +4,1] p=0,48 q=0,80 | +0,5% [-0,3, +1,4] p=0,12 q=0,45 |
| iTransformer+emb (ağırlıksız) | +0,2% [-1,1, +1,5] p=0,39 q=0,74 | -1,0% [-5,6, +3,6] p=0,67 q=0,91 | +0,6% [-0,1, +1,3] p=0,05 q=0,45 |
| iTransformer+sozluk (ağırlıksız) | +0,3% [-0,9, +1,5] p=0,30 q=0,70 | -0,2% [-4,3, +3,9] p=0,53 q=0,80 | +0,5% [-0,2, +1,2] p=0,09 q=0,45 |
| iTransformer (ağırlıksız) | +0,3% [-0,9, +1,5] p=0,32 q=0,70 | -0,2% [-4,5, +4,0] p=0,54 q=0,80 | +0,5% [-0,3, +1,2] p=0,11 q=0,45 |
| iTransformer (kriz ağırlıklı, W=2) | +1,5% [-1,2, +4,2] p=0,14 q=0,70 | +7,0% [-2,5, +16,4] p=0,08 q=0,33 | -0,4% [-1,4, +0,5] p=0,82 q=1,00 |

QLIKE, özelliksiz aynı modelin aynı W halinden iyi mi:

| Model | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|
| HAR+ortak+bayrak(plasebo) (ağırlıksız) | -0,2% [-0,6, +0,2] p=0,81 q=1,00 | +0,0% [-1,4, +1,4] p=0,49 q=0,90 | -0,3% [-0,6, +0,1] p=0,90 q=1,00 |
| HAR+ortak+bayrak (ağırlıksız) | -5,3% [-12,4, +1,7] p=0,93 q=1,00 | -21,9% [-46,8, +3,1] p=0,95 q=0,95 | +0,5% [+0,1, +0,8] p=0,00 q=0,02 |
| HAR+ortak+emb(plasebo) (ağırlıksız) | -0,1% [-0,4, +0,1] p=0,79 q=1,00 | +0,3% [-0,0, +0,7] p=0,05 q=0,23 | -0,3% [-0,6, +0,1] p=0,95 q=1,00 |
| HAR+ortak+emb (ağırlıksız) | -1,1% [-2,5, +0,3] p=0,93 q=1,00 | -1,7% [-5,5, +2,2] p=0,80 q=0,95 | -0,9% [-2,2, +0,5] p=0,90 q=1,00 |
| HAR+ortak+sozluk(plasebo) (ağırlıksız) | +0,1% [-0,1, +0,2] p=0,17 q=0,66 | +0,3% [-0,1, +0,6] p=0,06 q=0,23 | -0,0% [-0,1, +0,0] p=0,81 q=1,00 |
| HAR+ortak+sozluk (ağırlıksız) | -1,6% [-2,7, -0,6] p=1,00 q=1,00 | -2,9% [-6,4, +0,5] p=0,95 q=0,95 | -1,2% [-1,9, -0,5] p=1,00 q=1,00 |
| HAR+ortak (ağırlıksız) | – | – | – |
| HAR (ağırlıksız) | – | – | – |
| iTransformer+bayrak (ağırlıksız) | +0,1% [-0,1, +0,3] p=0,17 q=0,66 | +0,3% [-0,3, +1,0] p=0,16 q=0,45 | +0,0% [-0,2, +0,2] p=0,35 q=0,96 |
| iTransformer+emb (ağırlıksız) | -0,1% [-0,4, +0,2] p=0,77 q=1,00 | -0,8% [-1,7, +0,1] p=0,95 q=0,95 | +0,1% [+0,0, +0,2] p=0,00 q=0,02 |
| iTransformer+sozluk (ağırlıksız) | +0,0% [-0,0, +0,1] p=0,18 q=0,66 | +0,1% [-0,1, +0,2] p=0,25 q=0,56 | +0,0% [-0,0, +0,1] p=0,26 q=0,96 |
| iTransformer (ağırlıksız) | – | – | – |

QLIKE, aynı özelliğin kaydırılmış (plasebo) halinden iyi mi:

| Model | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|
| HAR+ortak+bayrak(plasebo) (ağırlıksız) | – | – | – |
| HAR+ortak+bayrak (ağırlıksız) | -5,1% [-12,0, +1,7] p=0,93 q=1,00 | -21,9% [-45,9, +2,2] p=0,96 q=0,98 | +0,7% [+0,2, +1,2] p=0,00 q=0,01 |
| HAR+ortak+emb(plasebo) (ağırlıksız) | – | – | – |
| HAR+ortak+emb (ağırlıksız) | -1,0% [-2,5, +0,5] p=0,90 q=1,00 | -2,0% [-5,9, +2,0] p=0,83 q=0,98 | -0,6% [-2,0, +0,8] p=0,81 q=1,00 |
| HAR+ortak+sozluk(plasebo) (ağırlıksız) | – | – | – |
| HAR+ortak+sozluk (ağırlıksız) | -1,7% [-2,8, -0,5] p=1,00 q=1,00 | -3,2% [-7,0, +0,5] p=0,95 q=0,98 | -1,1% [-1,8, -0,5] p=1,00 q=1,00 |
| HAR+ortak (ağırlıksız) | – | – | – |
| HAR (ağırlıksız) | – | – | – |
| iTransformer+bayrak (ağırlıksız) | – | – | – |
| iTransformer+emb (ağırlıksız) | – | – | – |
| iTransformer+sozluk (ağırlıksız) | – | – | – |
| iTransformer (ağırlıksız) | – | – | – |

#### 2 haftalık, HAR 1/2/6

QLIKE, ağırlıksız HAR+ortak'a göre:

| Model | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|
| HAR+ortak+bayrak(plasebo) (ağırlıksız) | +0,1% [-0,5, +0,7] p=0,35 q=0,55 | +0,1% [-1,1, +1,4] p=0,43 q=0,60 | +0,1% [-0,1, +0,4] p=0,14 q=0,51 |
| HAR+ortak+bayrak(plasebo) (kriz ağırlıklı, W=2) | +3,1% [-3,2, +9,4] p=0,17 q=0,37 | +7,9% [-5,0, +20,9] p=0,12 q=0,29 | -1,0% [-1,8, -0,3] p=1,00 q=1,00 |
| HAR+ortak+bayrak (ağırlıksız) | -9,3% [-21,9, +3,3] p=0,93 q=0,99 | -20,6% [-45,2, +3,9] p=0,95 q=0,96 | +0,2% [-0,7, +1,1] p=0,33 q=0,90 |
| HAR+ortak+bayrak (kriz ağırlıklı, W=2) | -8,6% [-18,8, +1,5] p=0,95 q=0,99 | -18,2% [-37,4, +1,0] p=0,96 q=0,96 | -0,5% [-1,2, +0,1] p=0,94 q=1,00 |
| HAR+ortak+emb(plasebo) (ağırlıksız) | +0,3% [-0,4, +1,0] p=0,20 q=0,37 | +0,6% [-0,7, +1,9] p=0,19 q=0,31 | +0,1% [-0,5, +0,6] p=0,41 q=0,98 |
| HAR+ortak+emb(plasebo) (kriz ağırlıklı, W=2) | +3,1% [-4,0, +10,2] p=0,20 q=0,37 | +8,2% [-6,5, +22,9] p=0,14 q=0,29 | -1,2% [-2,1, -0,3] p=0,99 q=1,00 |
| HAR+ortak+emb (ağırlıksız) | -4,2% [-8,8, +0,5] p=0,96 q=0,99 | -5,7% [-14,5, +3,2] p=0,89 q=0,96 | -2,9% [-5,4, -0,4] p=0,99 q=1,00 |
| HAR+ortak+emb (kriz ağırlıklı, W=2) | -2,5% [-4,7, -0,3] p=0,99 q=0,99 | +0,2% [-2,8, +3,3] p=0,44 q=0,60 | -4,9% [-7,8, -2,0] p=1,00 q=1,00 |
| HAR+ortak+sozluk(plasebo) (ağırlıksız) | +0,1% [-0,2, +0,5] p=0,22 q=0,38 | +0,5% [-0,1, +1,1] p=0,06 q=0,29 | -0,1% [-0,5, +0,2] p=0,76 q=1,00 |
| HAR+ortak+sozluk(plasebo) (kriz ağırlıklı, W=2) | +3,0% [-3,8, +9,7] p=0,20 q=0,37 | +8,0% [-5,9, +21,9] p=0,13 q=0,29 | -1,3% [-2,2, -0,4] p=1,00 q=1,00 |
| HAR+ortak+sozluk (ağırlıksız) | -1,7% [-3,7, +0,4] p=0,94 q=0,99 | -2,0% [-5,5, +1,5] p=0,87 q=0,96 | -1,4% [-3,6, +0,8] p=0,89 q=1,00 |
| HAR+ortak+sozluk (kriz ağırlıklı, W=2) | +0,4% [-4,0, +4,9] p=0,42 q=0,62 | +4,5% [-4,4, +13,3] p=0,17 q=0,29 | -3,0% [-5,8, -0,2] p=0,98 q=1,00 |
| HAR+ortak (ağırlıksız) | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | +2,8% [-3,7, +9,3] p=0,20 q=0,37 | +7,6% [-5,8, +21,0] p=0,14 q=0,29 | -1,2% [-2,0, -0,4] p=1,00 q=1,00 |
| HAR (ağırlıksız) | -12,1% [-35,5, +11,3] p=0,84 q=0,99 | -25,9% [-74,3, +22,5] p=0,85 q=0,96 | -0,4% [-2,2, +1,4] p=0,68 q=1,00 |
| iTransformer+bayrak (ağırlıksız) | +4,3% [-2,2, +10,7] p=0,10 q=0,37 | +6,8% [-5,9, +19,5] p=0,15 q=0,29 | +2,2% [-0,0, +4,4] p=0,03 q=0,18 |
| iTransformer+emb (ağırlıksız) | +5,1% [-2,6, +12,9] p=0,10 q=0,37 | +8,7% [-6,5, +23,9] p=0,14 q=0,29 | +2,1% [-0,5, +4,7] p=0,06 q=0,28 |
| iTransformer+sozluk (ağırlıksız) | +3,8% [-1,7, +9,3] p=0,09 q=0,37 | +5,6% [-5,1, +16,3] p=0,16 q=0,29 | +2,2% [-0,0, +4,5] p=0,03 q=0,18 |
| iTransformer (ağırlıksız) | +3,8% [-1,8, +9,3] p=0,09 q=0,37 | +5,6% [-5,3, +16,4] p=0,16 q=0,29 | +2,3% [+0,0, +4,5] p=0,03 q=0,18 |
| iTransformer (kriz ağırlıklı, W=2) | +6,4% [-4,8, +17,6] p=0,13 q=0,37 | +13,5% [-9,0, +36,0] p=0,12 q=0,29 | +0,5% [-1,5, +2,5] p=0,32 q=0,90 |

QLIKE, özelliksiz aynı modelin aynı W halinden iyi mi:

| Model | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|
| HAR+ortak+bayrak(plasebo) (ağırlıksız) | +0,1% [-0,5, +0,7] p=0,35 q=0,65 | +0,1% [-1,1, +1,4] p=0,43 q=0,73 | +0,1% [-0,1, +0,4] p=0,14 q=0,70 |
| HAR+ortak+bayrak (ağırlıksız) | -9,3% [-21,9, +3,3] p=0,93 q=0,97 | -20,6% [-45,2, +3,9] p=0,95 q=0,95 | +0,2% [-0,7, +1,1] p=0,33 q=1,00 |
| HAR+ortak+emb(plasebo) (ağırlıksız) | +0,3% [-0,4, +1,0] p=0,20 q=0,49 | +0,6% [-0,7, +1,9] p=0,19 q=0,53 | +0,1% [-0,5, +0,6] p=0,41 q=1,00 |
| HAR+ortak+emb (ağırlıksız) | -4,2% [-8,8, +0,5] p=0,96 q=0,97 | -5,7% [-14,5, +3,2] p=0,89 q=0,95 | -2,9% [-5,4, -0,4] p=0,99 q=1,00 |
| HAR+ortak+sozluk(plasebo) (ağırlıksız) | +0,1% [-0,2, +0,5] p=0,22 q=0,49 | +0,5% [-0,1, +1,1] p=0,06 q=0,43 | -0,1% [-0,5, +0,2] p=0,76 q=1,00 |
| HAR+ortak+sozluk (ağırlıksız) | -1,7% [-3,7, +0,4] p=0,94 q=0,97 | -2,0% [-5,5, +1,5] p=0,87 q=0,95 | -1,4% [-3,6, +0,8] p=0,89 q=1,00 |
| HAR+ortak (ağırlıksız) | – | – | – |
| HAR (ağırlıksız) | – | – | – |
| iTransformer+bayrak (ağırlıksız) | +0,5% [-0,4, +1,5] p=0,14 q=0,49 | +1,3% [-0,8, +3,3] p=0,11 q=0,43 | -0,1% [-0,3, +0,2] p=0,71 q=1,00 |
| iTransformer+emb (ağırlıksız) | +1,4% [-1,0, +3,8] p=0,13 q=0,49 | +3,3% [-1,6, +8,2] p=0,10 q=0,43 | -0,1% [-0,9, +0,6] p=0,64 q=1,00 |
| iTransformer+sozluk (ağırlıksız) | +0,0% [-0,2, +0,2] p=0,49 q=0,81 | +0,0% [-0,4, +0,5] p=0,44 q=0,73 | -0,0% [-0,2, +0,1] p=0,62 q=1,00 |
| iTransformer (ağırlıksız) | – | – | – |

QLIKE, aynı özelliğin kaydırılmış (plasebo) halinden iyi mi:

| Model | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|
| HAR+ortak+bayrak(plasebo) (ağırlıksız) | – | – | – |
| HAR+ortak+bayrak (ağırlıksız) | -9,5% [-21,9, +2,9] p=0,93 q=0,96 | -20,8% [-44,7, +3,2] p=0,95 q=0,95 | +0,1% [-0,9, +1,1] p=0,43 q=1,00 |
| HAR+ortak+emb(plasebo) (ağırlıksız) | – | – | – |
| HAR+ortak+emb (ağırlıksız) | -4,5% [-9,7, +0,8] p=0,95 q=0,96 | -6,3% [-16,5, +3,9] p=0,88 q=0,95 | -2,9% [-5,5, -0,4] p=0,99 q=1,00 |
| HAR+ortak+sozluk(plasebo) (ağırlıksız) | – | – | – |
| HAR+ortak+sozluk (ağırlıksız) | -1,8% [-4,1, +0,4] p=0,94 q=0,96 | -2,5% [-6,5, +1,5] p=0,88 q=0,95 | -1,3% [-3,4, +0,9] p=0,87 q=1,00 |
| HAR+ortak (ağırlıksız) | – | – | – |
| HAR (ağırlıksız) | – | – | – |
| iTransformer+bayrak (ağırlıksız) | – | – | – |
| iTransformer+emb (ağırlıksız) | – | – | – |
| iTransformer+sozluk (ağırlıksız) | – | – | – |
| iTransformer (ağırlıksız) | – | – | – |

#### 2 haftalık, HAR 1/2/26

QLIKE, ağırlıksız HAR+ortak'a göre:

| Model | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|
| HAR+ortak+bayrak(plasebo) (ağırlıksız) | +0,2% [-0,3, +0,6] p=0,22 q=0,79 | +0,1% [-0,6, +0,9] p=0,34 q=0,59 | +0,2% [-0,4, +0,8] p=0,25 q=1,00 |
| HAR+ortak+bayrak(plasebo) (kriz ağırlıklı, W=2) | +2,0% [-2,7, +6,8] p=0,20 q=0,79 | +6,2% [-3,7, +16,1] p=0,11 q=0,45 | -1,4% [-2,3, -0,5] p=1,00 q=1,00 |
| HAR+ortak+bayrak (ağırlıksız) | -12,7% [-32,3, +6,9] p=0,90 q=0,98 | -26,1% [-67,2, +15,1] p=0,89 q=0,92 | -1,8% [-5,1, +1,4] p=0,86 q=1,00 |
| HAR+ortak+bayrak (kriz ağırlıklı, W=2) | -13,7% [-33,5, +6,1] p=0,91 q=0,98 | -30,1% [-70,4, +10,3] p=0,92 q=0,92 | -0,4% [-0,9, +0,1] p=0,93 q=1,00 |
| HAR+ortak+emb(plasebo) (ağırlıksız) | +0,4% [-0,4, +1,1] p=0,16 q=0,79 | +0,8% [-0,6, +2,2] p=0,14 q=0,45 | +0,0% [-0,5, +0,6] p=0,45 q=1,00 |
| HAR+ortak+emb(plasebo) (kriz ağırlıklı, W=3) | +2,8% [-5,3, +10,9] p=0,25 q=0,79 | +9,8% [-7,2, +26,9] p=0,13 q=0,45 | -2,9% [-4,4, -1,4] p=1,00 q=1,00 |
| HAR+ortak+emb (ağırlıksız) | -3,6% [-7,2, -0,1] p=0,98 q=0,98 | -4,8% [-11,6, +2,0] p=0,91 q=0,92 | -2,7% [-4,9, -0,6] p=0,99 q=1,00 |
| HAR+ortak+emb (kriz ağırlıklı, W=3) | -2,9% [-6,5, +0,7] p=0,94 q=0,98 | +2,1% [-4,6, +8,8] p=0,27 q=0,59 | -7,0% [-10,1, -3,9] p=1,00 q=1,00 |
| HAR+ortak+sozluk(plasebo) (ağırlıksız) | +0,1% [-0,4, +0,7] p=0,29 q=0,80 | +0,7% [-0,1, +1,5] p=0,05 q=0,45 | -0,3% [-0,9, +0,3] p=0,81 q=1,00 |
| HAR+ortak+sozluk(plasebo) (kriz ağırlıklı, W=2) | +2,1% [-3,2, +7,4] p=0,22 q=0,79 | +6,8% [-4,2, +17,7] p=0,12 q=0,45 | -1,7% [-2,9, -0,6] p=1,00 q=1,00 |
| HAR+ortak+sozluk (ağırlıksız) | -1,5% [-3,3, +0,2] p=0,96 q=0,98 | -1,8% [-4,6, +1,0] p=0,89 q=0,92 | -1,3% [-3,3, +0,7] p=0,90 q=1,00 |
| HAR+ortak+sozluk (kriz ağırlıklı, W=2) | -0,2% [-3,8, +3,4] p=0,54 q=0,86 | +3,4% [-3,6, +10,5] p=0,17 q=0,47 | -3,1% [-5,8, -0,5] p=0,99 q=1,00 |
| HAR+ortak (ağırlıksız) | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | +2,0% [-3,0, +6,9] p=0,22 q=0,79 | +6,2% [-4,1, +16,5] p=0,12 q=0,45 | -1,5% [-2,4, -0,6] p=1,00 q=1,00 |
| HAR (ağırlıksız) | -10,3% [-28,4, +7,9] p=0,87 q=0,98 | -19,5% [-58,7, +19,7] p=0,83 q=0,92 | -2,7% [-5,2, -0,3] p=0,99 q=1,00 |
| iTransformer+bayrak (ağırlıksız) | -0,0% [-3,3, +3,3] p=0,50 q=0,86 | +0,1% [-7,2, +7,3] p=0,49 q=0,78 | -0,1% [-2,8, +2,7] p=0,52 q=1,00 |
| iTransformer+emb (ağırlıksız) | -1,0% [-5,8, +3,7] p=0,67 q=0,97 | -2,6% [-13,3, +8,1] p=0,68 q=0,92 | +0,2% [-2,6, +3,0] p=0,44 q=1,00 |
| iTransformer+sozluk (ağırlıksız) | -0,2% [-4,0, +3,7] p=0,53 q=0,86 | -0,4% [-9,1, +8,3] p=0,54 q=0,78 | +0,0% [-2,8, +2,8] p=0,49 q=1,00 |
| iTransformer (ağırlıksız) | +0,6% [-3,2, +4,5] p=0,37 q=0,86 | +1,9% [-6,7, +10,6] p=0,33 q=0,59 | -0,4% [-3,3, +2,4] p=0,61 q=1,00 |
| iTransformer (kriz ağırlıklı, W=2) | -0,0% [-3,8, +3,7] p=0,50 q=0,86 | +1,7% [-6,0, +9,5] p=0,33 q=0,59 | -1,5% [-4,4, +1,5] p=0,83 q=1,00 |

QLIKE, özelliksiz aynı modelin aynı W halinden iyi mi:

| Model | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|
| HAR+ortak+bayrak(plasebo) (ağırlıksız) | +0,2% [-0,3, +0,6] p=0,22 q=0,93 | +0,1% [-0,6, +0,9] p=0,34 q=0,94 | +0,2% [-0,4, +0,8] p=0,25 q=0,55 |
| HAR+ortak+bayrak (ağırlıksız) | -12,7% [-32,3, +6,9] p=0,90 q=0,98 | -26,1% [-67,2, +15,1] p=0,89 q=0,94 | -1,8% [-5,1, +1,4] p=0,86 q=0,99 |
| HAR+ortak+emb(plasebo) (ağırlıksız) | +0,4% [-0,4, +1,1] p=0,16 q=0,93 | +0,8% [-0,6, +2,2] p=0,14 q=0,62 | +0,0% [-0,5, +0,6] p=0,45 q=0,83 |
| HAR+ortak+emb (ağırlıksız) | -3,6% [-7,2, -0,1] p=0,98 q=0,98 | -4,8% [-11,6, +2,0] p=0,91 q=0,94 | -2,7% [-4,9, -0,6] p=0,99 q=0,99 |
| HAR+ortak+sozluk(plasebo) (ağırlıksız) | +0,1% [-0,4, +0,7] p=0,29 q=0,93 | +0,7% [-0,1, +1,5] p=0,05 q=0,32 | -0,3% [-0,9, +0,3] p=0,81 q=0,99 |
| HAR+ortak+sozluk (ağırlıksız) | -1,5% [-3,3, +0,2] p=0,96 q=0,98 | -1,8% [-4,6, +1,0] p=0,89 q=0,94 | -1,3% [-3,3, +0,7] p=0,90 q=0,99 |
| HAR+ortak (ağırlıksız) | – | – | – |
| HAR (ağırlıksız) | – | – | – |
| iTransformer+bayrak (ağırlıksız) | -0,6% [-2,7, +1,4] p=0,73 q=0,98 | -1,9% [-6,1, +2,3] p=0,81 q=0,94 | +0,3% [-0,5, +1,2] p=0,21 q=0,54 |
| iTransformer+emb (ağırlıksız) | -1,7% [-4,5, +1,1] p=0,88 q=0,98 | -4,6% [-10,5, +1,2] p=0,94 q=0,94 | +0,6% [-0,2, +1,5] p=0,07 q=0,43 |
| iTransformer+sozluk (ağırlıksız) | -0,8% [-2,6, +1,0] p=0,81 q=0,98 | -2,4% [-6,0, +1,2] p=0,90 q=0,94 | +0,4% [-0,4, +1,3] p=0,16 q=0,52 |
| iTransformer (ağırlıksız) | – | – | – |

QLIKE, aynı özelliğin kaydırılmış (plasebo) halinden iyi mi:

| Model | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|
| HAR+ortak+bayrak(plasebo) (ağırlıksız) | – | – | – |
| HAR+ortak+bayrak (ağırlıksız) | -12,9% [-32,3, +6,6] p=0,90 q=0,98 | -26,2% [-66,9, +14,4] p=0,89 q=0,92 | -2,0% [-5,6, +1,6] p=0,87 q=1,00 |
| HAR+ortak+emb(plasebo) (ağırlıksız) | – | – | – |
| HAR+ortak+emb (ağırlıksız) | -4,0% [-8,2, +0,2] p=0,97 q=0,98 | -5,6% [-13,8, +2,6] p=0,90 q=0,92 | -2,8% [-4,9, -0,6] p=0,99 q=1,00 |
| HAR+ortak+sozluk(plasebo) (ağırlıksız) | – | – | – |
| HAR+ortak+sozluk (ağırlıksız) | -1,7% [-3,7, +0,3] p=0,95 q=0,98 | -2,5% [-6,0, +1,0] p=0,92 q=0,92 | -1,0% [-3,0, +0,9] p=0,85 q=1,00 |
| HAR+ortak (ağırlıksız) | – | – | – |
| HAR (ağırlıksız) | – | – | – |
| iTransformer+bayrak (ağırlıksız) | – | – | – |
| iTransformer+emb (ağırlıksız) | – | – | – |
| iTransformer+sozluk (ağırlıksız) | – | – | – |
| iTransformer (ağırlıksız) | – | – | – |

**5.4 Tek tablo:** bayrak, sözlük ve embedding yukarıdaki tablolarda aynı test (DM, HAC), aynı BH ailesi (her konfigürasyon × segment × ölçü içindeki bütün
modeller) ve aynı kırılımlarla yan yana. Ayrıntılı MSE ve diğer kırılımlar `out/16_rapor_tablolari.md`.

**5.5 Ağırlıklı loss, Salih'in graf modeli ve sinir ağlarına:** `origin/salih` dalında yalnız veri hazırlığı var, **graf modeli ve sinir ağı kodu repoda yok**;
erişimim yok, bu yüzden onun modeline uygulanmadı. Kendi graf modelim (HAR + DY, HAR + ortak + DY) ve sinir ağlarım (iTransformer, PatchTST) ağırlıklı
kayıpla ana tabloda koşuldu (15.3). Eski GNNHAR kodu (bölüm 13) ağırlıklandırılmadı.

### 15.9 Geçersiz sayılan eski bulgular

Aşağıdakiler raporda ve sunumda **geçerli sonuç olarak kullanılmaz**:

1. **Transformer'ın sektörler arası dikkat (attention) bulgusu** (bölüm 6): FF3 artığında görülüyordu, ham veride ve kriz etiketiyle yok. Bölüm 15.4'teki
   FF3 satırları da kriz haftalarında kazanç göstermiyor.
2. **Embedding'in kriz kazancı** (bölüm 7, FF3'te p = 0,02–0,06): Alperen'in v0 etiketiyle kayboluyor (32 kriz karşılaştırmasının hiçbiri p < 0,05, bölüm 13.6)
   ve ham veride yok (68 karşılaştırma). Bölüm 15.8'deki embedding sınaması da kazanç göstermiyor.
3. **FF3 ile ham arasındaki farkı gösteren "derin model üstünlüğü"** FF3'e özgü (bölüm 15.4); ham veride bütün testte anlamlı değil.
4. **1970-07 başlangıçlı ham ve FF3 koşuları** (bölüm 1–14, bölüm 12 hariç): başlangıç tek kaynaktan okunmuyordu. Yerlerini bu bölümün satırları aldı;
   önceki oranlar tarihsel kayıttır.
5. **Ortak faktörsüz graf (GHAR, DY) kazancı** (bölüm 13.5): kazanç komşu ortalamasının ortak faktör gibi çalışmasındandı; ortak faktörle birlikte
   kazanç yok (15.3).
6. **Tutmayan iddia:** toplantıdaki "diğer sektörler tahmini iyileştiriyor" doğrusal modeller ve graf için tutmuyor (15.3); sinir ağlarında da bütün testte
   anlamlı değil.

### 15.10 Sınırlılıklar ve bu bölümde yapılan her sapma

- **Test dönemi keşif amaçlıdır** (2019–2026 daha önce defalarca kullanıldı); her model için bu koşuda bir kez açıldı, ama genel tasarım test sonuçlarından
  tamamen bağımsız değil.
- **Duman testi:** Adım 4'ün hızlı (kısaltılmış) koşusunda ve Adım 5'in bir 2 haftalık duman koşusunda test kayıpları basıldı. Tasarım ve ayarlar bunlara bakılarak
  değiştirilmedi; nihai koşular sıfırdan tam ayarla yapıldı ve duman çıktıları silindi. Adım 5'te sonuçları gördükten sonra **iki karşılaştırma sütunu ekledim**
  (özelliksiz taban ve plasebo); model, ayar ve test dönemi değişmedi, yalnız ek istatistiksel karşılaştırma.
- **Hiperparametreler:** iTransformer ve PatchTST mimari ayarları `secilen_ayarlar.json`'dan, yani **FF3 doğrulamasında seçilmiş** haliyle kullanıldı; ham veri için
  yeniden aranmadı. W, erken durdurma epoch'u, k (DY) ve alfa (Lasso) ham doğrulamada seçildi.
- **Tohum:** iTransformer 3, PatchTST 2 tohum ortalaması. Tohum belirsizliği güven aralıklarına yansımaz (GA zaman serisi belirsizliğidir).
- **n < 8 olan segmentlerde** p ve GA yok. Kriz kimliği bazında q'lar yalnız segment içindeki modeller arasındadır.
- **2015 varyantının tanımı varsayımdır** (15.6).
- **h = 4** koşulmadı (bu görevde haftalık ve 2 haftalık h = 1 istenmişti; kod `--h 4` ile hazır).
- **ADS** look-ahead içerir; VIX repoda yok (15.7).
- **Etkilenen sektör listesi** yok, yalnız kaynak sektör (15.5).
- **LM kategorileri** seçimi benim, toplantı notlarında grup yok (15.8).
- **Salih'in modeli** repoda yok (15.8).
- Bulunan sektörler arası etkiler alt sınır olarak yorumlanır; her karşılaştırmada çıta HAR + ortak'tır.
- **Süre (yaklaşık, makine başka işlerle de yoğundu):** ham 8 iş 4 paralel ~3 saat (haftalık işler 2,5–2,7 saat, 2 haftalık işler 20–45 dk; PatchTST baskın), FF3 4 iş ~1 saat,
  Burcu 3 iş ~30 dk, Adım 5 dört konfigürasyon ~2,5 saat.

### 15.11 Yeniden üretme

```bash
cd bulgular_melik/oynaklik_anlamlilik_testleri
export PYTHONPATH=../../src:.
python 15_ana_deney.py --hepsi --paralel 4     # ham: 8 iş (2012 ve 2015 × haftalık ve 2 haftalık × HAR A ve B), out/15_kos/
python 15_ana_deney.py --ff3                   # FF3 karşılaştırma işleri (ham doğrulamada en iyi derin model)
python 15_ana_deney.py --burcu                 # piyasa etkisi tablosu: ff3, capm, ham+ads
python 16_genisletme.py haftalik A             # Adım 5 (haftalik|2haftalik × A|B), out/16_kos/; ardından --tablo
python 15_ana_deney.py --tablo; python 15b_rapor_tablolari.py 15; python 15c_ozet.py; python 15d_rapor_birlestir.py
```

Hızlı deneme için `--hizli` (kısaltılmış; sonuç olarak kullanılmaz). Ham tahmin dizileri `out/15_kos/*.npz` repoya eklenmez (`.gitignore`).

## 16. Ön kayıt: genişleyen pencere testi ve ana karşılaştırmalar (16 Aralık, sonuçlardan önce)

Bu bölüm, bölüm 17 ve sonrasındaki koşular **başlamadan önce** yazılıp commit edildi. Amaç: hangi karşılaştırmaların sonuç sayılacağını sayıları görmeden sabitlemek.

### 16.1 Test tasarımı

- **Genişleyen pencere.** Y = 1990, …, 2025 için model Y sonuna kadarki veriyle kurulur, Y+1 yılı tahmin edilir. Test 1991 – 2026-09-30.
- Ayarlar (W, erken durdurma epoch'u, birleştirme ağırlığı) her yıl eğitim penceresinin **son 5 yılında** (Y−4 … Y) seçilir; seçim için model ≤ Y−5 ile kurulur, sonra ≤ Y ile yeniden fit edilir. Ölçekleme istatistikleri ≤ Y−5'ten.
- Ham veri, h = 1, haftalık ve 2 haftalık, HAR 1/4/13 (A) ve 1/4/52 (B) ayrı ayrı. Kriz ve normal ayrımı Alperen v0 etiketiyle (hedef haftanın etiketi).

### 16.2 Ana karşılaştırmalar (4 adet)

| No | Karşılaştırma | Hafta kümesi |
|---|---|---|
| K1 | iTransformer (ağırlıksız) − HAR + ortak (ağırlıksız) | bütün test |
| K2 | HAR + ortak, kriz ağırlıklı − HAR + ortak, ağırlıksız | kriz haftaları |
| K3 | iTransformer, kriz ağırlıklı − iTransformer, ağırlıksız | kriz haftaları |
| K4 | Eşit ağırlıklı ortalama (HAR + ortak, iTransformer) − HAR + ortak | bütün test |

- **Ana ölçü QLIKE, ana sıklık haftalık.** K1–K4 iki HAR gecikmesinde ayrı ayrı sınanır: 8 test, **Holm düzeltmesi** bu 8 testin üzerinde. MSE ve 2 haftalık ikincildir.
- **Panel Diebold–Mariano:** her hafta 49 sektörün kayıp farkı ortalanır, ortalama serisine HAC (Bartlett, gecikme 4) t testi; tek yönlü p (beklenen yön: ilk model daha az hata). Kriz haftaları için ek sağlamlık: kriz bloğuna göre kümelenmiş standart hata.
- **Model Confidence Set** (Hansen, Lunde, Nason 2011; T_max, hareketli blok bootstrap, %90 güven) bütün, kriz ve normal haftalarda ayrı ayrı.
- Bunların dışındaki her karşılaştırma (sektöre özel ağırlık, QLIKE ile eğitim, seçilmiş ağırlıklı ortalama, kriz özellikleri, MSE, 2 haftalık) **keşif amaçlıdır**.

### 16.3 Baştan bilinen sınırlar

- "En iyi derin model" olarak adıyla **iTransformer** sabitlendi. PatchTST bu testte koşulmuyor: epoch başına ~6 sn (iTransformer ~0,4 sn); 36 yıllık yeniden eğitim 4 konfigürasyonda günler sürer.
- 2019–2026 dönemi önceki koşularda test olarak görüldü; 1991–2018 hiç test olarak kullanılmadı ama eğitim ve doğrulama verisiydi, mimari ayarı da FF3 doğrulamasında (2013–2018) seçilmişti. Bu yüzden ana karşılaştırmalar **1991–2018 ve 2019–2026 için ayrıca** da verilir.
- Bölüm 15'teki 118'lik BH tablosu geçerliliğini korur; bu tasarım onun yerine geçmez, yanına eklenir.
- Bölüm 15'teki DM testi de sektörleri hafta içinde ortalıyordu, yani zaten panel havuzluydu. Güçteki artış havuzlamadan değil, **daha uzun testten** (kriz haftası 63'ten 322'ye) ve **daha az karşılaştırmadan** gelir.

## 17. Adım 1: genişleyen pencere testi (1991–2026)

Kod: `17_yuruyen.py temel` (çıktı `out/17_yuruyen/temel/`), tablolar `18_analiz.py 17`. Modeller HAR, HAR + ortak ve iTransformer (HAR + ortak üstüne düzeltme, 3 tohum). 36 yıllık kat × 4 konfigürasyon, 8 paralel süreçte **116 dakika** sürdü. PatchTST süre nedeniyle koşulmadı (bölüm 16.3).

Bu bölümdeki p ve q değerleri **keşif amaçlıdır** (q, her konfigürasyon, ölçü ve hafta kümesi içindeki 5 seri üzerinden BH). Ön kayıtlı testler bölüm 18'de.

### 17.1 Ne görülüyor

- Test haftası sayısı 404'ten **1865**'e, kriz haftası 63'ten **322**'ye çıktı (2 haftalıkta 202 → 933 ve 33 → 171). Güven aralıkları buna göre daraldı.
- 2019–2026 kısmı bölüm 15 ile tutarlı: haftalık 1/4/13'te QLIKE HAR 0,4814 (bölüm 15: 0,4815), HAR + ortak 0,4296 (0,4323), iTransformer 0,4187 (0,4260). Fark, modellerin artık her yıl yeniden kurulmasından.
- Ağırlıksız iTransformer, HAR + ortak'tan bütün testte haftalıkta QLIKE'ta %1,4 (1/4/13, q=0,003) ve %0,7 (1/4/52, q=0,109) daha az hata veriyor. Kazanç küçük. 2 haftalıkta QLIKE'ta anlamlı değil.
- Kriz ağırlıklı kayıp kriz haftalarında haftalıkta %5,5–6,2, 2 haftalıkta %5,2–5,7 QLIKE iyileşmesi veriyor (haftalık q≈0,15–0,17; 2 haftalık q=0,05–0,09). Bedeli normal haftalarda %1,1–2,4 kayıp.
- HAR tek başına HAR + ortak'tan bütün testte %5–6 kötü.

### 17.2 Varsayımlar ve sınırlar

- W, {2, 3, 5} arasından her katta doğrulamanın dengeli (kriz + normal)/2 hatasıyla seçildi; W = 1 ayrı referanstır (bölüm 15 ile aynı kural).
- iTransformer erken durdurması hâlâ çok erken (medyan 4–6 epoch): ağ tabandan az sapıyor.
- v0 kriz başlangıç tarihleri geriye dönük belirlendi; ağırlıklı serilerin eğitim ağırlığı bu bilgiyi taşır.

### 17.3 Tablolar

**Test haftası sayıları**

| Konfigürasyon | Dönem | bütün | kriz | normal |
|---|---|---|---|---|
| haftalık 1/4/13 | 1991–2026 | 1865 | 322 | 1543 |
| haftalık 1/4/13 | 1991–2018 | 1461 | 259 | 1202 |
| haftalık 1/4/13 | 2019–2026 | 404 | 63 | 341 |
| haftalık 1/4/52 | 1991–2026 | 1865 | 322 | 1543 |
| haftalık 1/4/52 | 1991–2018 | 1461 | 259 | 1202 |
| haftalık 1/4/52 | 2019–2026 | 404 | 63 | 341 |
| 2 haftalık 1/2/6 | 1991–2026 | 933 | 171 | 762 |
| 2 haftalık 1/2/6 | 1991–2018 | 731 | 138 | 593 |
| 2 haftalık 1/2/6 | 2019–2026 | 202 | 33 | 169 |
| 2 haftalık 1/2/26 | 1991–2026 | 933 | 171 | 762 |
| 2 haftalık 1/2/26 | 1991–2018 | 731 | 138 | 593 |
| 2 haftalık 1/2/26 | 2019–2026 | 202 | 33 | 169 |

**Ortalama hata (düşük iyi), 1991–2026**

| Konfigürasyon | Seri | QLIKE bütün | QLIKE kriz | QLIKE normal | MSE bütün | MSE kriz | MSE normal |
|---|---|---|---|---|---|---|---|
| haftalık 1/4/13 | HAR | 0,4142 | 0,6011 | 0,3752 | 0,8319 | 1,0433 | 0,7878 |
| haftalık 1/4/13 | HAR (ağ.) | 0,4101 | 0,5464 | 0,3817 | 0,8310 | 0,9949 | 0,7968 |
| haftalık 1/4/13 | HAR+ortak | 0,3929 | 0,5051 | 0,3695 | 0,8072 | 0,9450 | 0,7784 |
| haftalık 1/4/13 | HAR+ortak (ağ.) | 0,3908 | 0,4735 | 0,3735 | 0,8066 | 0,9112 | 0,7848 |
| haftalık 1/4/13 | iT | 0,3874 | 0,4900 | 0,3659 | 0,7990 | 0,9314 | 0,7714 |
| haftalık 1/4/13 | iT (ağ.) | 0,3893 | 0,4707 | 0,3723 | 0,8063 | 0,9159 | 0,7834 |
| haftalık 1/4/52 | HAR | 0,4129 | 0,5755 | 0,3789 | 0,8371 | 1,0406 | 0,7947 |
| haftalık 1/4/52 | HAR (ağ.) | 0,4120 | 0,5279 | 0,3878 | 0,8397 | 0,9891 | 0,8085 |
| haftalık 1/4/52 | HAR+ortak | 0,3916 | 0,4950 | 0,3700 | 0,8052 | 0,9400 | 0,7770 |
| haftalık 1/4/52 | HAR+ortak (ağ.) | 0,3913 | 0,4680 | 0,3753 | 0,8068 | 0,9067 | 0,7860 |
| haftalık 1/4/52 | iT | 0,3887 | 0,4903 | 0,3675 | 0,8000 | 0,9295 | 0,7730 |
| haftalık 1/4/52 | iT (ağ.) | 0,3893 | 0,4661 | 0,3733 | 0,8045 | 0,9105 | 0,7824 |
| 2 haftalık 1/2/6 | HAR | 0,3051 | 0,5800 | 0,2434 | 0,5348 | 0,7968 | 0,4760 |
| 2 haftalık 1/2/6 | HAR (ağ.) | 0,3020 | 0,5415 | 0,2482 | 0,5362 | 0,7665 | 0,4845 |
| 2 haftalık 1/2/6 | HAR+ortak | 0,2887 | 0,5011 | 0,2410 | 0,5221 | 0,7347 | 0,4744 |
| 2 haftalık 1/2/6 | HAR+ortak (ağ.) | 0,2866 | 0,4725 | 0,2449 | 0,5249 | 0,7138 | 0,4826 |
| 2 haftalık 1/2/6 | iT | 0,2836 | 0,4813 | 0,2392 | 0,5157 | 0,7201 | 0,4698 |
| 2 haftalık 1/2/6 | iT (ağ.) | 0,2808 | 0,4429 | 0,2444 | 0,5182 | 0,6897 | 0,4797 |
| 2 haftalık 1/2/26 | HAR | 0,3029 | 0,5537 | 0,2467 | 0,5402 | 0,7985 | 0,4822 |
| 2 haftalık 1/2/26 | HAR (ağ.) | 0,3004 | 0,5070 | 0,2541 | 0,5446 | 0,7586 | 0,4965 |
| 2 haftalık 1/2/26 | HAR+ortak | 0,2855 | 0,4842 | 0,2409 | 0,5192 | 0,7279 | 0,4723 |
| 2 haftalık 1/2/26 | HAR+ortak (ağ.) | 0,2855 | 0,4588 | 0,2467 | 0,5251 | 0,7063 | 0,4844 |
| 2 haftalık 1/2/26 | iT | 0,2834 | 0,4869 | 0,2377 | 0,5131 | 0,7210 | 0,4664 |
| 2 haftalık 1/2/26 | iT (ağ.) | 0,2865 | 0,4631 | 0,2469 | 0,5241 | 0,7069 | 0,4831 |

**HAR + ortak'a göre iyileşme** (+ = daha az hata; %95 GA; tek yönlü panel DM p; BH q)

**haftalık 1/4/13** (QLIKE)

| Seri | Taban | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|---|
| HAR | HAR+ortak | -5,4% [-10,0%, -0,8%] p=0,989 q=1,000 | -19,0% [-39,3%, +1,2%] p=0,967 q=0,986 | -1,5% [-2,4%, -0,7%] p=1,000 q=1,000 |
| HAR (ağ.) | HAR+ortak | -4,4% [-6,1%, -2,7%] p=1,000 q=1,000 | -8,2% [-15,5%, -0,9%] p=0,986 q=0,986 | -3,3% [-3,9%, -2,6%] p=1,000 q=1,000 |
| HAR+ortak (ağ.) | HAR+ortak | +0,5% [-1,4%, +2,5%] p=0,291 q=0,484 | +6,2% [-2,2%, +14,6%] p=0,073 q=0,173 | -1,1% [-1,6%, -0,6%] p=1,000 q=1,000 |
| iT | HAR+ortak | +1,4% [+0,6%, +2,3%] p=<0,001 q=0,003 | +3,0% [-0,3%, +6,3%] p=0,039 q=0,173 | +1,0% [+0,4%, +1,5%] p=<0,001 q=0,002 |
| iT (ağ.) | HAR+ortak | +0,9% [-1,5%, +3,4%] p=0,231 q=0,484 | +6,8% [-3,8%, +17,4%] p=0,104 q=0,173 | -0,8% [-1,7%, +0,2%] p=0,948 q=1,000 |

**haftalık 1/4/52** (QLIKE)

| Seri | Taban | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|---|
| HAR | HAR+ortak | -5,4% [-8,9%, -1,9%] p=0,999 q=1,000 | -16,3% [-31,7%, -0,8%] p=0,980 q=0,988 | -2,4% [-3,3%, -1,5%] p=1,000 q=1,000 |
| HAR (ağ.) | HAR+ortak | -5,2% [-6,7%, -3,8%] p=1,000 q=1,000 | -6,7% [-12,4%, -0,9%] p=0,988 q=0,988 | -4,8% [-5,7%, -3,9%] p=1,000 q=1,000 |
| HAR+ortak (ağ.) | HAR+ortak | +0,1% [-1,5%, +1,6%] p=0,464 q=0,774 | +5,5% [-1,4%, +12,3%] p=0,060 q=0,149 | -1,4% [-1,9%, -1,0%] p=1,000 q=1,000 |
| iT | HAR+ortak | +0,7% [+0,0%, +1,4%] p=0,022 q=0,109 | +0,9% [-1,5%, +3,4%] p=0,225 q=0,375 | +0,7% [+0,1%, +1,3%] p=0,016 q=0,078 |
| iT (ağ.) | HAR+ortak | +0,6% [-1,1%, +2,2%] p=0,246 q=0,616 | +5,8% [-1,1%, +12,7%] p=0,049 q=0,149 | -0,9% [-1,7%, -0,1%] p=0,984 q=1,000 |

**2 haftalık 1/2/6** (QLIKE)

| Seri | Taban | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|---|
| HAR | HAR+ortak | -5,7% [-12,5%, +1,1%] p=0,949 q=0,976 | -15,7% [-36,5%, +5,0%] p=0,931 q=0,931 | -1,0% [-2,1%, +0,1%] p=0,959 q=1,000 |
| HAR (ağ.) | HAR+ortak | -4,6% [-9,2%, -0,0%] p=0,976 q=0,976 | -8,1% [-22,0%, +5,9%] p=0,870 q=0,931 | -3,0% [-4,0%, -2,0%] p=1,000 q=1,000 |
| HAR+ortak (ağ.) | HAR+ortak | +0,7% [-1,4%, +2,8%] p=0,252 q=0,421 | +5,7% [-0,3%, +11,7%] p=0,032 q=0,088 | -1,6% [-2,7%, -0,6%] p=0,999 q=1,000 |
| iT | HAR+ortak | +1,8% [-0,6%, +4,2%] p=0,076 q=0,289 | +4,0% [-3,1%, +11,0%] p=0,135 q=0,225 | +0,7% [-0,5%, +2,0%] p=0,118 q=0,591 |
| iT (ağ.) | HAR+ortak | +2,7% [-1,7%, +7,2%] p=0,116 q=0,289 | +11,6% [-0,9%, +24,1%] p=0,035 q=0,088 | -1,4% [-3,7%, +0,9%] p=0,880 q=1,000 |

**2 haftalık 1/2/26** (QLIKE)

| Seri | Taban | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|---|
| HAR | HAR+ortak | -6,1% [-11,4%, -0,8%] p=0,988 q=1,000 | -14,4% [-31,0%, +2,2%] p=0,954 q=0,954 | -2,4% [-3,7%, -1,1%] p=1,000 q=1,000 |
| HAR (ağ.) | HAR+ortak | -5,2% [-8,0%, -2,5%] p=1,000 q=1,000 | -4,7% [-12,8%, +3,3%] p=0,873 q=0,954 | -5,5% [-7,1%, -3,8%] p=1,000 q=1,000 |
| HAR+ortak (ağ.) | HAR+ortak | -0,0% [-1,7%, +1,7%] p=0,514 q=1,000 | +5,2% [+0,3%, +10,1%] p=0,019 q=0,050 | -2,4% [-3,3%, -1,5%] p=1,000 q=1,000 |
| iT | HAR+ortak | +0,7% [-1,0%, +2,5%] p=0,208 q=1,000 | -0,6% [-5,6%, +4,4%] p=0,588 q=0,954 | +1,3% [+0,1%, +2,5%] p=0,014 q=0,071 |
| iT (ağ.) | HAR+ortak | -0,4% [-2,8%, +2,1%] p=0,615 q=1,000 | +4,3% [+0,2%, +8,5%] p=0,020 q=0,050 | -2,5% [-5,4%, +0,4%] p=0,955 q=1,000 |

**haftalık 1/4/13** (MSE)

| Seri | Taban | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|---|
| HAR | HAR+ortak | -3,1% [-4,7%, -1,4%] p=1,000 q=1,000 | -10,4% [-17,8%, -3,0%] p=0,997 q=0,998 | -1,2% [-1,9%, -0,5%] p=0,999 q=1,000 |
| HAR (ağ.) | HAR+ortak | -3,0% [-3,8%, -2,1%] p=1,000 q=1,000 | -5,3% [-8,8%, -1,8%] p=0,998 q=0,998 | -2,4% [-2,9%, -1,8%] p=1,000 q=1,000 |
| HAR+ortak (ağ.) | HAR+ortak | +0,1% [-0,8%, +0,9%] p=0,435 q=0,725 | +3,6% [-0,0%, +7,2%] p=0,026 q=0,129 | -0,8% [-1,3%, -0,3%] p=1,000 q=1,000 |
| iT | HAR+ortak | +1,0% [+0,5%, +1,6%] p=<0,001 q=<0,001 | +1,4% [-0,3%, +3,2%] p=0,057 q=0,142 | +0,9% [+0,4%, +1,5%] p=<0,001 q=0,003 |
| iT (ağ.) | HAR+ortak | +0,1% [-1,1%, +1,3%] p=0,428 q=0,725 | +3,1% [-1,7%, +7,8%] p=0,103 q=0,171 | -0,6% [-1,5%, +0,2%] p=0,924 q=1,000 |

**haftalık 1/4/52** (MSE)

| Seri | Taban | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|---|
| HAR | HAR+ortak | -4,0% [-5,5%, -2,5%] p=1,000 q=1,000 | -10,7% [-17,2%, -4,2%] p=0,999 q=0,999 | -2,3% [-3,1%, -1,4%] p=1,000 q=1,000 |
| HAR (ağ.) | HAR+ortak | -4,3% [-5,3%, -3,3%] p=1,000 q=1,000 | -5,2% [-8,8%, -1,7%] p=0,998 q=0,999 | -4,0% [-4,9%, -3,2%] p=1,000 q=1,000 |
| HAR+ortak (ağ.) | HAR+ortak | -0,2% [-0,9%, +0,5%] p=0,710 q=1,000 | +3,5% [+0,6%, +6,5%] p=0,010 q=0,052 | -1,1% [-1,6%, -0,7%] p=1,000 q=1,000 |
| iT | HAR+ortak | +0,6% [+0,1%, +1,2%] p=0,015 q=0,075 | +1,1% [-0,7%, +2,9%] p=0,114 q=0,190 | +0,5% [-0,0%, +1,1%] p=0,036 q=0,181 |
| iT (ağ.) | HAR+ortak | +0,1% [-0,8%, +1,0%] p=0,432 q=1,000 | +3,1% [-0,3%, +6,6%] p=0,038 q=0,094 | -0,7% [-1,5%, +0,1%] p=0,958 q=1,000 |

**2 haftalık 1/2/6** (MSE)

| Seri | Taban | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|---|
| HAR | HAR+ortak | -2,4% [-4,6%, -0,3%] p=0,986 q=1,000 | -8,4% [-16,1%, -0,8%] p=0,984 q=0,984 | -0,4% [-1,3%, +0,6%] p=0,758 q=1,000 |
| HAR (ağ.) | HAR+ortak | -2,7% [-4,2%, -1,2%] p=1,000 q=1,000 | -4,3% [-9,4%, +0,8%] p=0,951 q=0,984 | -2,1% [-3,1%, -1,2%] p=1,000 q=1,000 |
| HAR+ortak (ağ.) | HAR+ortak | -0,5% [-1,6%, +0,5%] p=0,837 q=1,000 | +2,8% [-0,3%, +6,0%] p=0,040 q=0,101 | -1,7% [-2,7%, -0,7%] p=1,000 q=1,000 |
| iT | HAR+ortak | +1,2% [+0,0%, +2,4%] p=0,021 q=0,107 | +2,0% [-1,0%, +5,0%] p=0,100 q=0,167 | +1,0% [-0,2%, +2,1%] p=0,057 q=0,286 |
| iT (ağ.) | HAR+ortak | +0,7% [-1,4%, +2,8%] p=0,244 q=0,611 | +6,1% [+1,2%, +11,1%] p=0,008 q=0,039 | -1,1% [-3,2%, +1,0%] p=0,854 q=1,000 |

**2 haftalık 1/2/26** (MSE)

| Seri | Taban | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|---|
| HAR | HAR+ortak | -4,0% [-6,2%, -1,9%] p=1,000 q=1,000 | -9,7% [-17,1%, -2,2%] p=0,994 q=0,994 | -2,1% [-3,3%, -0,8%] p=0,999 q=1,000 |
| HAR (ağ.) | HAR+ortak | -4,9% [-6,6%, -3,2%] p=1,000 q=1,000 | -4,2% [-8,8%, +0,4%] p=0,963 q=0,994 | -5,1% [-6,7%, -3,5%] p=1,000 q=1,000 |
| HAR+ortak (ağ.) | HAR+ortak | -1,1% [-2,2%, -0,1%] p=0,982 q=1,000 | +3,0% [+0,1%, +5,8%] p=0,022 q=0,093 | -2,6% [-3,5%, -1,6%] p=1,000 q=1,000 |
| iT | HAR+ortak | +1,2% [+0,0%, +2,3%] p=0,023 q=0,113 | +0,9% [-1,8%, +3,7%] p=0,254 q=0,423 | +1,3% [+0,1%, +2,4%] p=0,018 q=0,090 |
| iT (ağ.) | HAR+ortak | -1,0% [-2,6%, +0,7%] p=0,868 q=1,000 | +2,9% [-0,3%, +6,0%] p=0,037 q=0,093 | -2,3% [-4,2%, -0,4%] p=0,990 q=1,000 |

**Doğrulamada seçilen W (36 kat) ve medyan erken durdurma epoch'u**

| Konfigürasyon | Model | Seçilen W | epoch |
|---|---|---|---|
| haftalık 1/4/13 | HAR | W=2: 11, W=3: 4, W=5: 21 | – |
| haftalık 1/4/13 | HAR+ortak | W=2: 11, W=3: 8, W=5: 17 | – |
| haftalık 1/4/13 | iT | W=2: 17, W=3: 7, W=5: 12 | 4 |
| haftalık 1/4/52 | HAR | W=2: 9, W=3: 6, W=5: 21 | – |
| haftalık 1/4/52 | HAR+ortak | W=2: 13, W=3: 7, W=5: 16 | – |
| haftalık 1/4/52 | iT | W=2: 17, W=3: 9, W=5: 10 | 4 |
| 2 haftalık 1/2/6 | HAR | W=2: 15, W=5: 21 | – |
| 2 haftalık 1/2/6 | HAR+ortak | W=2: 16, W=3: 1, W=5: 19 | – |
| 2 haftalık 1/2/6 | iT | W=2: 21, W=3: 4, W=5: 11 | 6 |
| 2 haftalık 1/2/26 | HAR | W=2: 13, W=3: 7, W=5: 16 | – |
| 2 haftalık 1/2/26 | HAR+ortak | W=2: 18, W=3: 6, W=5: 12 | – |
| 2 haftalık 1/2/26 | iT | W=2: 18, W=3: 5, W=5: 13 | 6 |

## 18. Adım 2: ön kayıtlı testler, panel DM ve Model Confidence Set

Tasarım bölüm 16'da, sonuçlar görülmeden sabitlendi. Kod: `18_analiz.py 18`, testler `src/sektorgraf/evaluation/testler.py` (`tests/test_testler.py`). Eski 118'lik BH tablosu (bölüm 15) ek olarak duruyor.

### 18.1 Ana sonuç (haftalık, QLIKE, 1991–2026, Holm)

| Karşılaştırma | HAR 1/4/13 | HAR 1/4/52 |
|---|---|---|
| K1: iTransformer, HAR + ortak'tan iyi mi | **evet**, +%1,4 (Holm 0,003) | hayır, +%0,7 (Holm 0,109) |
| K2: ağırlık, HAR + ortak'ın kriz hatasını azaltıyor mu | hayır, +%6,2 (Holm 0,238) | hayır, +%5,5 (Holm 0,238) |
| K3: ağırlık, iTransformer'ın kriz hatasını azaltıyor mu | hayır, +%4,0 (Holm 0,238) | hayır, +%4,9 (Holm 0,238) |
| K4: eşit ağırlıklı ortalama, HAR + ortak'tan iyi mi | **evet**, +%1,1 (Holm <0,001) | **evet**, +%0,7 (Holm <0,001) |

### 18.2 Yorum

- **En sağlam bulgu K4.** İki HAR gecikmesinde anlamlı, 1991–2018 ve 2019–2026'da aynı yönde (1/4/52'de 2019–2026 tek başına p=0,079), MSE'de de aynı. Etki küçük (%0,7–1,1).
- **K1 gecikme seçimine bağlı.** 1/4/13'te anlamlı, 1/4/52'de Holm sonrası değil.
- **Kriz ağırlığı anlamlı değil.** Yön her yerde pozitif, ama büyük kazanç son döneme ait: 2019–2026'da %12–16, 1991–2018'de yalnız %1–2,3. Bölüm 15'te görülen kriz kazancının büyüklüğü 2019 sonrasına özgü görünüyor. Test 63'ten 322 kriz haftasına çıktı; kanıt yine yetmiyor (kriz bloğu sayısı G=19).
- **MCS DM'den daha temkinli.** Haftalıkta bütün haftalarda HAR + ortak %90 güven kümesinde kalıyor (p=0,19 ve 0,34), yani "en iyi modellerden biri değil" denemiyor. Normal haftalarda yalnız iTransformer ve eşit ortalama kalıyor. Kriz haftalarında en düşük hata ağırlıklı serilerde; 1/4/52'de ağırlıksız HAR ve HAR + ortak kümeden düşüyor (p=0,093), 1/4/13'te hiçbiri düşmüyor.

### 18.3 Sınırlar

- Mimari ayarı FF3 doğrulamasında (2013–2018) seçilmişti; bu yıllar burada test sayılıyor. 2019–2026 da önceki koşularda görülmüştü (bölüm 16.3).
- İkincil ve dönem ayrımlı tablolar düzeltmesizdir; oradaki küçük p değerleri (örneğin 2 haftalık K2 ve K3) tek başına bulgu sayılmaz.

### 18.4 Tablolar

**Ana test: haftalık, QLIKE, 1991–2026, Holm (8 test)**

| No | Karşılaştırma | Hafta | Konfigürasyon | n | İyileşme [%95 GA] | DM p (tek yönlü) | Holm p | p çift yönlü | p (HAC 8) | p (kriz bloğu kümeli) |
|---|---|---|---|---|---|---|---|---|---|---|
| K1 | iT − HAR+ortak | bütün | haftalık 1/4/13 | 1865 | +1,4% [+0,6%, +2,3%] | <0,001 | **0,003** | 0,001 | <0,001 | – |
| K1 | iT − HAR+ortak | bütün | haftalık 1/4/52 | 1865 | +0,7% [+0,0%, +1,4%] | 0,022 | 0,109 | 0,044 | 0,018 | – |
| K2 | HAR+ortak (ağ.) − HAR+ortak | kriz | haftalık 1/4/13 | 322 | +6,2% [-2,2%, +14,6%] | 0,073 | 0,238 | 0,146 | 0,078 | 0,101 (G=19) |
| K2 | HAR+ortak (ağ.) − HAR+ortak | kriz | haftalık 1/4/52 | 322 | +5,5% [-1,4%, +12,3%] | 0,060 | 0,238 | 0,119 | 0,062 | 0,081 (G=19) |
| K3 | iT (ağ.) − iT | kriz | haftalık 1/4/13 | 322 | +4,0% [-5,3%, +13,3%] | 0,203 | 0,238 | 0,406 | 0,209 | 0,229 (G=19) |
| K3 | iT (ağ.) − iT | kriz | haftalık 1/4/52 | 322 | +4,9% [-2,1%, +12,0%] | 0,085 | 0,238 | 0,170 | 0,093 | 0,118 (G=19) |
| K4 | Ortalama eşit − HAR+ortak | bütün | haftalık 1/4/13 | 1865 | +1,1% [+0,6%, +1,5%] | <0,001 | **<0,001** | <0,001 | <0,001 | – |
| K4 | Ortalama eşit − HAR+ortak | bütün | haftalık 1/4/52 | 1865 | +0,7% [+0,3%, +1,0%] | <0,001 | **<0,001** | <0,001 | <0,001 | – |

**Aynı dört karşılaştırma, dönemlere ayrılmış (haftalık, QLIKE; Holm yok, keşif)**

| No | Konfigürasyon | 1991–2018 | 2019–2026 |
|---|---|---|---|
| K1 | haftalık 1/4/13 | +1,1% [+0,3%, +1,9%] p=0,004 | +2,5% [-0,0%, +5,1%] p=0,025 |
| K1 | haftalık 1/4/52 | +0,8% [+0,0%, +1,5%] p=0,019 | +0,6% [-1,3%, +2,5%] p=0,260 |
| K2 | haftalık 1/4/13 | +2,3% [-1,5%, +6,1%] p=0,122 | +16,2% [-10,8%, +43,3%] p=0,122 |
| K2 | haftalık 1/4/52 | +2,3% [-1,6%, +6,1%] p=0,123 | +13,6% [-8,0%, +35,2%] p=0,110 |
| K3 | haftalık 1/4/13 | +1,0% [-3,2%, +5,2%] p=0,318 | +11,8% [-20,1%, +43,7%] p=0,235 |
| K3 | haftalık 1/4/52 | +2,3% [-0,8%, +5,4%] p=0,076 | +11,9% [-11,8%, +35,5%] p=0,165 |
| K4 | haftalık 1/4/13 | +0,8% [+0,4%, +1,3%] p=<0,001 | +1,8% [+0,4%, +3,2%] p=0,006 |
| K4 | haftalık 1/4/52 | +0,6% [+0,3%, +1,0%] p=<0,001 | +0,7% [-0,3%, +1,7%] p=0,079 |

**İkincil: haftalık MSE ve 2 haftalık QLIKE / MSE, 1991–2026 (keşif, düzeltmesiz)**

| No | Konfigürasyon | Ölçü | İyileşme [%95 GA], p |
|---|---|---|---|
| K1 | haftalık 1/4/13 | MSE | +1,0% [+0,5%, +1,6%] p=<0,001 |
| K1 | haftalık 1/4/52 | MSE | +0,6% [+0,1%, +1,2%] p=0,015 |
| K1 | 2 haftalık 1/2/6 | QLIKE | +1,8% [-0,6%, +4,2%] p=0,076 |
| K1 | 2 haftalık 1/2/6 | MSE | +1,2% [+0,0%, +2,4%] p=0,021 |
| K1 | 2 haftalık 1/2/26 | QLIKE | +0,7% [-1,0%, +2,5%] p=0,208 |
| K1 | 2 haftalık 1/2/26 | MSE | +1,2% [+0,0%, +2,3%] p=0,023 |
| K2 | haftalık 1/4/13 | MSE | +3,6% [-0,0%, +7,2%] p=0,026 |
| K2 | haftalık 1/4/52 | MSE | +3,5% [+0,6%, +6,5%] p=0,010 |
| K2 | 2 haftalık 1/2/6 | QLIKE | +5,7% [-0,3%, +11,7%] p=0,032 |
| K2 | 2 haftalık 1/2/6 | MSE | +2,8% [-0,3%, +6,0%] p=0,040 |
| K2 | 2 haftalık 1/2/26 | QLIKE | +5,2% [+0,3%, +10,1%] p=0,019 |
| K2 | 2 haftalık 1/2/26 | MSE | +3,0% [+0,1%, +5,8%] p=0,022 |
| K3 | haftalık 1/4/13 | MSE | +1,7% [-2,6%, +5,9%] p=0,219 |
| K3 | haftalık 1/4/52 | MSE | +2,0% [-1,4%, +5,5%] p=0,125 |
| K3 | 2 haftalık 1/2/6 | QLIKE | +8,0% [+0,9%, +15,1%] p=0,015 |
| K3 | 2 haftalık 1/2/6 | MSE | +4,2% [+1,0%, +7,5%] p=0,006 |
| K3 | 2 haftalık 1/2/26 | QLIKE | +4,9% [-0,8%, +10,5%] p=0,046 |
| K3 | 2 haftalık 1/2/26 | MSE | +2,0% [-1,2%, +5,1%] p=0,110 |
| K4 | haftalık 1/4/13 | MSE | +0,9% [+0,6%, +1,1%] p=<0,001 |
| K4 | haftalık 1/4/52 | MSE | +0,6% [+0,3%, +0,9%] p=<0,001 |
| K4 | 2 haftalık 1/2/6 | QLIKE | +1,6% [+0,1%, +3,0%] p=0,015 |
| K4 | 2 haftalık 1/2/6 | MSE | +1,2% [+0,6%, +1,8%] p=<0,001 |
| K4 | 2 haftalık 1/2/26 | QLIKE | +0,9% [+0,1%, +1,8%] p=0,012 |
| K4 | 2 haftalık 1/2/26 | MSE | +1,1% [+0,5%, +1,7%] p=<0,001 |

**Model Confidence Set, 1991–2026**

MCS p değerleri (QLIKE, panel ortalaması, blok bootstrap). **Kalın** = %90 güven kümesinde (p ≥ 0,10).

| Konfigürasyon | Seri | bütün | kriz | normal |
|---|---|---|---|---|
| haftalık 1/4/13 | HAR | 0,071 | **0,148** | 0,003 |
| haftalık 1/4/13 | HAR+ortak | **0,191** | **0,148** | 0,003 |
| haftalık 1/4/13 | HAR+ortak (ağ.) | **0,418** | **0,722** | 0,002 |
| haftalık 1/4/13 | iT | **1,000** | **0,544** | **1,000** |
| haftalık 1/4/13 | iT (ağ.) | **0,837** | **1,000** | 0,003 |
| haftalık 1/4/13 | Ortalama eşit | **0,837** | **0,388** | **0,223** |
| haftalık 1/4/52 | HAR | 0,017 | 0,093 | <0,001 |
| haftalık 1/4/52 | HAR+ortak | **0,335** | 0,093 | 0,005 |
| haftalık 1/4/52 | HAR+ortak (ağ.) | **0,486** | **0,682** | <0,001 |
| haftalık 1/4/52 | iT | **1,000** | **0,281** | **1,000** |
| haftalık 1/4/52 | iT (ağ.) | **0,955** | **1,000** | 0,001 |
| haftalık 1/4/52 | Ortalama eşit | **0,955** | **0,204** | **0,635** |
| 2 haftalık 1/2/6 | HAR | **0,182** | **0,186** | **0,319** |
| 2 haftalık 1/2/6 | HAR+ortak | **0,296** | **0,186** | **0,319** |
| 2 haftalık 1/2/6 | HAR+ortak (ağ.) | **0,296** | **0,186** | 0,032 |
| 2 haftalık 1/2/6 | iT | **0,595** | **0,186** | **0,471** |
| 2 haftalık 1/2/6 | iT (ağ.) | **1,000** | **1,000** | **0,319** |
| 2 haftalık 1/2/6 | Ortalama eşit | **0,595** | **0,186** | **1,000** |
| 2 haftalık 1/2/26 | HAR | 0,081 | **0,133** | 0,024 |
| 2 haftalık 1/2/26 | HAR+ortak | **0,759** | **0,162** | 0,027 |
| 2 haftalık 1/2/26 | HAR+ortak (ağ.) | **0,759** | **1,000** | 0,006 |
| 2 haftalık 1/2/26 | iT | **0,759** | **0,162** | **1,000** |
| 2 haftalık 1/2/26 | iT (ağ.) | **0,759** | **0,560** | 0,027 |
| 2 haftalık 1/2/26 | Ortalama eşit | **1,000** | **0,162** | **0,541** |

## 19. Adım 3: sektöre özel kriz ağırlığı

Soru: kriz ağırlığını bütün sektörlere vermek yerine yalnız o krizden etkilenen sektörlere vermek daha mı iyi? Kod: `17_yuruyen.py sektor` (144 kat, 83 dk), tablolar `18_analiz.py 19`, maske `src/sektorgraf/data/kriz_sektor.py` (`tests/test_kriz_sektor.py`). Bu bölümün tamamı **keşif amaçlıdır** (bölüm 16.2); p değerleri tek yönlü panel DM, q her konfigürasyon, ölçü ve hafta kümesi içindeki 9 seri üzerinden BH.

### 19.1 Sonuç

**Hayır. Sektöre özel ağırlık, piyasa geneli ağırlıktan daha iyi değil; kriz haftalarında daha zayıf.** Haftalık, QLIKE, kriz haftaları, kendi ağırlıksız haline göre (1/4/13 ; 1/4/52):

| Model | piyasa geneli ağırlık | sektör ağırlığı | sektör ağırlığı, W=1 dahil |
|---|---|---|---|
| HAR | +%9,1 ; +%8,3 | +%5,6 ; +%5,2 | +%5,2 ; +%4,4 |
| HAR + ortak | +%6,2 ; +%5,5 | +%4,1 ; +%3,8 | +%3,6 ; +%3,0 |
| iTransformer | +%4,0 ; +%4,9 | +%0,8 ; +%1,4 | +%0,5 ; +%1,1 |

- **Doğrudan karşılaştırma** (sektör − piyasa geneli): kriz haftalarında 12 satırın hepsi eksi (−%1,8 ile −%4,1). Yalnız etkilenen sektör hücrelerine bakınca da eksi (−%1,6 ile −%4,6). Yani dar ağırlık, hedeflediği sektörlerde bile piyasa geneli ağırlığı geçemiyor.
- **Normal haftalarda** sektör ağırlığı daha ucuz: piyasa geneline göre %0,4 – 2,2 daha az hata (haftalık 1/4/13 iTransformer hariç, −%0,1). Bütün testte ikisi neredeyse aynı (HAR + ortak, haftalık: piyasa geneli +%0,5 / +%0,1; sektör +%0,4 / +%0,2).
- **Etkilenen hücrelerde** iki ağırlık da hatayı azaltıyor (HAR + ortak, haftalık: sektör +%6,0 / +%6,1, piyasa geneli +%8,1 / +%7,6; p 0,007 – 0,026, düzeltmesiz).
- BH sonrası q < 0,05 olan 21 kriz satırı var (72 içinde). Bunlar ağırlıklı modelin **kendi ağırlıksız haline** karşı, dar bir ailede; haftalık QLIKE'ta hiçbiri yok. Ön kayıtlı değiller, bulgu olarak sunulmamalı.

Olası açıklama (sınanmadı): piyasa dışı krizlerde oynaklık listedeki sektörlerin dışına da taşıyor, dar ağırlık bunu kaçırıyor. Ayrıca ağırlık alan hücre payı yalnız %56 ve 322 kriz haftasının 175'i zaten "Market" krizi (iki yöntem orada aynı).

### 19.2 Varsayımlar ve sınırlar

- Etiketlerde "etkilenen sektörler" listesi yok. Krizin sektör kümesi: `origin_sector` "Market" ise 49 sektörün hepsi; değilse `origin_sector` ile o krize bağlı olayların "Market" dışındaki `origin_sector`'leri. `events_merged.csv`'deki `candidate_sectors` sütunu kullanılmadı: etkilenen sektör listesi değil, üç LLM'in olay bazında **köken** sektör önerileri.
- Aynı haftada birden çok kriz varsa kümeler birleştirilir. Ağırlık hedef haftanın (T+1) etiketinden gelir, model girdisi değildir; fit satırlarında ağırlık ortalaması 1'e ölçeklenir.
- W her katta doğrulamanın dengeli (kriz + normal)/2 hatasıyla (49 sektörün hepsi üzerinden) seçildi. "Sektör ağ." {2, 3, 5} arasından; "W=1 dahil" {1, 2, 3, 5} arasından seçer (görevdeki tanım). W = 1'in seçildiği kat sayısı 36'da 1 – 12. HAR'da ve haftalık HAR + ortak'ta en sık W = 5, yani ızgaranın sınırı.
- Bir krizin sektör kümesi etiket dosyasının tamamından kurulur; eğitim penceresinin sonunda süren bir krizde sonraki yıla ait olaylar kümeye katılabilir. Etki yalnız kayıp ağırlığında. v0 etiketleri zaten geriye dönük belirlendi.

### 19.3 Tablolar

**Ağırlık alan hücrelerin payı (test kriz haftaları)**

| Konfigürasyon | kriz haftası | ağırlık alan sektör payı | bütün sektörlerin ağırlık aldığı hafta |
|---|---|---|---|
| haftalık 1/4/13 | 322 | 56,0% | 175 |
| haftalık 1/4/52 | 322 | 56,0% | 175 |
| 2 haftalık 1/2/6 | 171 | 56,6% | 94 |
| 2 haftalık 1/2/26 | 171 | 56,6% | 94 |

**Kendi ağırlıksız haline göre iyileşme (QLIKE)**

**haftalık 1/4/13** (QLIKE)

| Seri | Taban | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|---|
| HAR (ağ.) | HAR | +1,0% [-1,9%, +3,9%] p=0,251 q=0,508 | +9,1% [-2,1%, +20,3%] p=0,057 q=0,132 | -1,7% [-2,3%, -1,1%] p=1,000 q=1,000 |
| HAR (sektör ağ.) | HAR | +0,5% [-1,2%, +2,3%] p=0,285 q=0,508 | +5,6% [-1,2%, +12,4%] p=0,053 q=0,132 | -1,2% [-1,6%, -0,7%] p=1,000 q=1,000 |
| HAR (sektör ağ., W=1 dahil) | HAR | +0,4% [-1,3%, +2,2%] p=0,315 q=0,508 | +5,2% [-1,6%, +12,0%] p=0,067 q=0,132 | -1,2% [-1,6%, -0,7%] p=1,000 q=1,000 |
| HAR+ortak (ağ.) | HAR+ortak | +0,5% [-1,4%, +2,5%] p=0,291 q=0,508 | +6,2% [-2,2%, +14,6%] p=0,073 q=0,132 | -1,1% [-1,6%, -0,6%] p=1,000 q=1,000 |
| HAR+ortak (sektör ağ.) | HAR+ortak | +0,4% [-0,9%, +1,6%] p=0,287 q=0,508 | +4,1% [-1,3%, +9,5%] p=0,069 q=0,132 | -0,7% [-1,1%, -0,3%] p=1,000 q=1,000 |
| HAR+ortak (sektör ağ., W=1 dahil) | HAR+ortak | +0,3% [-1,0%, +1,5%] p=0,339 q=0,508 | +3,6% [-1,8%, +9,0%] p=0,095 q=0,142 | -0,7% [-1,1%, -0,3%] p=1,000 q=1,000 |
| iT (ağ.) | iT | -0,5% [-2,6%, +1,6%] p=0,678 q=0,872 | +4,0% [-5,3%, +13,3%] p=0,203 q=0,261 | -1,7% [-2,4%, -1,1%] p=1,000 q=1,000 |
| iT (sektör ağ.) | iT | -1,2% [-2,6%, +0,1%] p=0,967 q=0,967 | +0,8% [-4,6%, +6,2%] p=0,384 q=0,430 | -1,8% [-2,6%, -1,0%] p=1,000 q=1,000 |
| iT (sektör ağ., W=1 dahil) | iT | -1,2% [-2,5%, +0,1%] p=0,967 q=0,967 | +0,5% [-4,9%, +5,8%] p=0,430 q=0,430 | -1,7% [-2,5%, -0,9%] p=1,000 q=1,000 |

**haftalık 1/4/52** (QLIKE)

| Seri | Taban | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|---|
| HAR (ağ.) | HAR | +0,2% [-2,0%, +2,5%] p=0,425 q=0,732 | +8,3% [-0,7%, +17,2%] p=0,036 q=0,114 | -2,3% [-2,9%, -1,7%] p=1,000 q=1,000 |
| HAR (sektör ağ.) | HAR | +0,2% [-1,3%, +1,6%] p=0,408 q=0,732 | +5,2% [-0,4%, +10,8%] p=0,035 q=0,114 | -1,4% [-1,8%, -1,0%] p=1,000 q=1,000 |
| HAR (sektör ağ., W=1 dahil) | HAR | -0,1% [-1,5%, +1,3%] p=0,535 q=0,732 | +4,4% [-1,2%, +9,9%] p=0,064 q=0,114 | -1,5% [-1,9%, -1,1%] p=1,000 q=1,000 |
| HAR+ortak (ağ.) | HAR+ortak | +0,1% [-1,5%, +1,6%] p=0,464 q=0,732 | +5,5% [-1,4%, +12,3%] p=0,060 q=0,114 | -1,4% [-1,9%, -1,0%] p=1,000 q=1,000 |
| HAR+ortak (sektör ağ.) | HAR+ortak | +0,2% [-0,9%, +1,3%] p=0,358 q=0,732 | +3,8% [-0,9%, +8,5%] p=0,057 q=0,114 | -0,8% [-1,2%, -0,4%] p=1,000 q=1,000 |
| HAR+ortak (sektör ağ., W=1 dahil) | HAR+ortak | +0,0% [-1,0%, +1,1%] p=0,488 q=0,732 | +3,0% [-1,6%, +7,6%] p=0,103 q=0,133 | -0,8% [-1,2%, -0,5%] p=1,000 q=1,000 |
| iT (ağ.) | iT | -0,2% [-1,8%, +1,5%] p=0,572 q=0,732 | +4,9% [-2,1%, +12,0%] p=0,085 q=0,127 | -1,6% [-2,3%, -0,9%] p=1,000 q=1,000 |
| iT (sektör ağ.) | iT | -0,3% [-1,3%, +0,8%] p=0,695 q=0,732 | +1,4% [-2,7%, +5,5%] p=0,250 q=0,281 | -0,7% [-1,4%, -0,1%] p=0,982 q=1,000 |
| iT (sektör ağ., W=1 dahil) | iT | -0,3% [-1,4%, +0,7%] p=0,732 q=0,732 | +1,1% [-3,0%, +5,2%] p=0,297 q=0,297 | -0,7% [-1,4%, -0,0%] p=0,981 q=1,000 |

**2 haftalık 1/2/6** (QLIKE)

| Seri | Taban | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|---|
| HAR (ağ.) | HAR | +1,0% [-1,4%, +3,5%] p=0,209 q=0,466 | +6,6% [+0,2%, +13,1%] p=0,022 q=0,042 | -2,0% [-3,1%, -0,9%] p=1,000 q=1,000 |
| HAR (sektör ağ.) | HAR | +0,5% [-0,8%, +1,9%] p=0,214 q=0,466 | +4,0% [+0,6%, +7,3%] p=0,010 q=0,042 | -1,3% [-2,2%, -0,4%] p=0,997 q=1,000 |
| HAR (sektör ağ., W=1 dahil) | HAR | +0,2% [-1,1%, +1,5%] p=0,357 q=0,466 | +3,1% [-0,1%, +6,4%] p=0,030 q=0,042 | -1,3% [-2,2%, -0,4%] p=0,998 q=1,000 |
| HAR+ortak (ağ.) | HAR+ortak | +0,7% [-1,4%, +2,8%] p=0,252 q=0,466 | +5,7% [-0,3%, +11,7%] p=0,032 q=0,042 | -1,6% [-2,7%, -0,6%] p=0,999 q=1,000 |
| HAR+ortak (sektör ağ.) | HAR+ortak | +0,2% [-1,0%, +1,4%] p=0,363 q=0,466 | +3,2% [+0,1%, +6,3%] p=0,021 q=0,042 | -1,2% [-2,1%, -0,2%] p=0,993 q=1,000 |
| HAR+ortak (sektör ağ., W=1 dahil) | HAR+ortak | -0,3% [-1,2%, +0,5%] p=0,789 q=0,852 | +1,3% [-0,4%, +3,0%] p=0,064 q=0,072 | -1,1% [-2,0%, -0,2%] p=0,991 q=1,000 |
| iT (ağ.) | iT | +1,0% [-1,7%, +3,7%] p=0,235 q=0,466 | +8,0% [+0,9%, +15,1%] p=0,015 q=0,042 | -2,2% [-4,0%, -0,3%] p=0,988 q=1,000 |
| iT (sektör ağ.) | iT | +0,4% [-1,5%, +2,2%] p=0,353 q=0,466 | +4,2% [-0,2%, +8,6%] p=0,033 q=0,042 | -1,4% [-3,0%, +0,3%] p=0,948 q=1,000 |
| iT (sektör ağ., W=1 dahil) | iT | -0,7% [-2,0%, +0,6%] p=0,852 q=0,852 | +1,2% [-1,0%, +3,3%] p=0,140 q=0,140 | -1,5% [-3,1%, +0,1%] p=0,969 q=1,000 |

**2 haftalık 1/2/26** (QLIKE)

| Seri | Taban | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|---|
| HAR (ağ.) | HAR | +0,8% [-2,2%, +3,9%] p=0,299 q=0,925 | +8,4% [-0,0%, +16,9%] p=0,026 q=0,073 | -3,0% [-4,3%, -1,8%] p=1,000 q=1,000 |
| HAR (sektör ağ.) | HAR | +0,9% [-1,8%, +3,5%] p=0,262 q=0,925 | +6,4% [-1,1%, +13,9%] p=0,048 q=0,073 | -1,9% [-2,9%, -1,0%] p=1,000 q=1,000 |
| HAR (sektör ağ., W=1 dahil) | HAR | +0,5% [-2,2%, +3,1%] p=0,357 q=0,925 | +5,5% [-2,0%, +13,0%] p=0,075 q=0,097 | -2,0% [-3,0%, -1,1%] p=1,000 q=1,000 |
| HAR+ortak (ağ.) | HAR+ortak | -0,0% [-1,7%, +1,7%] p=0,514 q=0,925 | +5,2% [+0,3%, +10,1%] p=0,019 q=0,073 | -2,4% [-3,3%, -1,5%] p=1,000 q=1,000 |
| HAR+ortak (sektör ağ.) | HAR+ortak | +0,0% [-1,1%, +1,1%] p=0,472 q=0,925 | +3,2% [+0,3%, +6,1%] p=0,017 q=0,073 | -1,4% [-2,2%, -0,5%] p=0,999 q=1,000 |
| HAR+ortak (sektör ağ., W=1 dahil) | HAR+ortak | -0,6% [-1,3%, +0,2%] p=0,926 q=0,999 | +1,4% [-0,1%, +3,0%] p=0,038 q=0,073 | -1,5% [-2,3%, -0,7%] p=1,000 q=1,000 |
| iT (ağ.) | iT | -1,1% [-3,7%, +1,5%] p=0,799 q=0,999 | +4,9% [-0,8%, +10,5%] p=0,046 q=0,073 | -3,9% [-6,4%, -1,3%] p=0,998 q=1,000 |
| iT (sektör ağ.) | iT | -0,8% [-2,4%, +0,8%] p=0,834 q=0,999 | +1,0% [-2,7%, +4,7%] p=0,300 q=0,338 | -1,6% [-3,1%, -0,1%] p=0,984 q=1,000 |
| iT (sektör ağ., W=1 dahil) | iT | -1,8% [-2,9%, -0,7%] p=0,999 q=0,999 | -2,0% [-3,6%, -0,3%] p=0,990 q=0,990 | -1,7% [-3,1%, -0,3%] p=0,991 q=1,000 |

**Yalnız etkilenen sektör × kriz haftası hücreleri (QLIKE, kendi ağırlıksız haline göre)**

| Konfigürasyon | Seri | İyileşme [%95 GA], p |
|---|---|---|
| haftalık 1/4/13 | HAR (ağ.) | +10,8% [-0,2%, +21,7%] p=0,028 |
| haftalık 1/4/13 | HAR (sektör ağ.) | +7,2% [+0,3%, +14,0%] p=0,020 |
| haftalık 1/4/13 | HAR+ortak (ağ.) | +8,1% [-0,0%, +16,2%] p=0,026 |
| haftalık 1/4/13 | HAR+ortak (sektör ağ.) | +6,0% [+0,4%, +11,5%] p=0,018 |
| haftalık 1/4/13 | iT (ağ.) | +6,5% [-2,2%, +15,2%] p=0,071 |
| haftalık 1/4/13 | iT (sektör ağ.) | +3,1% [-2,3%, +8,5%] p=0,132 |
| haftalık 1/4/52 | HAR (ağ.) | +10,3% [+1,5%, +19,2%] p=0,011 |
| haftalık 1/4/52 | HAR (sektör ağ.) | +7,1% [+1,4%, +12,8%] p=0,008 |
| haftalık 1/4/52 | HAR+ortak (ağ.) | +7,6% [+1,0%, +14,2%] p=0,013 |
| haftalık 1/4/52 | HAR+ortak (sektör ağ.) | +6,1% [+1,3%, +11,0%] p=0,007 |
| haftalık 1/4/52 | iT (ağ.) | +6,4% [-0,3%, +13,2%] p=0,032 |
| haftalık 1/4/52 | iT (sektör ağ.) | +3,4% [-1,1%, +7,9%] p=0,068 |
| 2 haftalık 1/2/6 | HAR (ağ.) | +8,9% [+2,2%, +15,5%] p=0,005 |
| 2 haftalık 1/2/6 | HAR (sektör ağ.) | +6,2% [+2,0%, +10,5%] p=0,002 |
| 2 haftalık 1/2/6 | HAR+ortak (ağ.) | +8,4% [+2,0%, +14,8%] p=0,005 |
| 2 haftalık 1/2/6 | HAR+ortak (sektör ağ.) | +6,0% [+1,3%, +10,8%] p=0,007 |
| 2 haftalık 1/2/6 | iT (ağ.) | +8,6% [+1,4%, +15,9%] p=0,011 |
| 2 haftalık 1/2/6 | iT (sektör ağ.) | +6,4% [+1,3%, +11,6%] p=0,008 |
| 2 haftalık 1/2/26 | HAR (ağ.) | +10,9% [+2,4%, +19,3%] p=0,006 |
| 2 haftalık 1/2/26 | HAR (sektör ağ.) | +9,1% [+1,3%, +17,0%] p=0,012 |
| 2 haftalık 1/2/26 | HAR+ortak (ağ.) | +7,5% [+2,5%, +12,6%] p=0,002 |
| 2 haftalık 1/2/26 | HAR+ortak (sektör ağ.) | +6,0% [+1,9%, +10,1%] p=0,002 |
| 2 haftalık 1/2/26 | iT (ağ.) | +6,4% [+0,8%, +11,9%] p=0,013 |
| 2 haftalık 1/2/26 | iT (sektör ağ.) | +2,0% [-3,5%, +7,5%] p=0,234 |

**Doğrudan: sektör ağırlığı − piyasa geneli ağırlık (+ = sektör ağırlığı daha iyi; QLIKE; p tek yönlü)**

| Konfigürasyon | Model | kriz haftaları, bütün sektörler | kriz haftaları, etkilenen sektörler | normal haftalar |
|---|---|---|---|---|
| haftalık 1/4/13 | HAR | -3,9% [-8,8%, +1,1%] p=0,937 | -4,0% [-8,8%, +0,8%] p=0,949 | +0,5% [+0,3%, +0,7%] p=<0,001 |
| haftalık 1/4/13 | HAR+ortak | -2,3% [-5,5%, +0,9%] p=0,917 | -2,3% [-5,4%, +0,8%] p=0,926 | +0,4% [+0,2%, +0,6%] p=<0,001 |
| haftalık 1/4/13 | iT | -3,3% [-8,1%, +1,5%] p=0,910 | -3,7% [-8,4%, +1,0%] p=0,937 | -0,1% [-0,7%, +0,6%] p=0,586 |
| haftalık 1/4/52 | HAR | -3,3% [-7,1%, +0,4%] p=0,959 | -3,6% [-7,3%, +0,1%] p=0,972 | +0,9% [+0,7%, +1,1%] p=<0,001 |
| haftalık 1/4/52 | HAR+ortak | -1,8% [-4,1%, +0,6%] p=0,928 | -1,6% [-4,0%, +0,8%] p=0,904 | +0,6% [+0,4%, +0,8%] p=<0,001 |
| haftalık 1/4/52 | iT | -3,7% [-7,8%, +0,3%] p=0,963 | -3,2% [-7,5%, +1,1%] p=0,929 | +0,8% [+0,3%, +1,4%] p=0,001 |
| 2 haftalık 1/2/6 | HAR | -2,9% [-6,3%, +0,6%] p=0,948 | -2,9% [-6,1%, +0,4%] p=0,955 | +0,7% [+0,4%, +1,0%] p=<0,001 |
| 2 haftalık 1/2/6 | HAR+ortak | -2,7% [-6,0%, +0,7%] p=0,939 | -2,6% [-5,8%, +0,6%] p=0,945 | +0,4% [-0,0%, +0,9%] p=0,037 |
| 2 haftalık 1/2/6 | iT | -4,1% [-7,8%, -0,5%] p=0,987 | -2,4% [-6,3%, +1,5%] p=0,889 | +0,8% [-0,3%, +1,8%] p=0,070 |
| 2 haftalık 1/2/26 | HAR | -2,2% [-4,0%, -0,4%] p=0,992 | -2,0% [-3,9%, -0,1%] p=0,980 | +1,1% [+0,7%, +1,4%] p=<0,001 |
| 2 haftalık 1/2/26 | HAR+ortak | -2,2% [-4,5%, +0,1%] p=0,970 | -1,7% [-4,3%, +0,9%] p=0,900 | +1,0% [+0,6%, +1,4%] p=<0,001 |
| 2 haftalık 1/2/26 | iT | -4,1% [-7,0%, -1,1%] p=0,996 | -4,6% [-8,9%, -0,4%] p=0,982 | +2,2% [+0,7%, +3,7%] p=0,002 |

**BH özeti (QLIKE + MSE, bütün konfigürasyonlar)**

| Hafta | karşılaştırma | q < 0,05 | en küçük q |
|---|---|---|---|
| bütün | 72 | 0 | 0,466 |
| kriz | 72 | 21 | 0,017 |
| normal | 72 | 0 | 1,000 |

## 20. Adım 4: derin modeli QLIKE kaybıyla eğitmek

Kod: `17_yuruyen.py qlike` (144 kat, 114 dk), tablolar `18_analiz.py 20`. iTransformer ve tabanındaki HAR + ortak log MSE yerine QLIKE ile eğitildi; ağırlıksız ve kriz ağırlıklı. Bölümün tamamı **keşif amaçlıdır**.

### 20.1 Sonuç

**QLIKE ile eğitmek genel olarak bir şey kazandırmıyor.**

- Aynı modelin log MSE ile eğitilmiş haline göre, QLIKE ölçüsünde, bütün testte: HAR + ortak +%0,1 / +%0,1 (haftalık), +%0,8 / +%0,6 (2 haftalık); iTransformer −%0,3 / −%0,1 (haftalık), +%0,5 / −%0,9 (2 haftalık). Hiçbiri anlamlı değil.
- Kriz haftalarında yön artı (+%0,7 ile +%6,3), ama hiçbiri anlamlı değil (en küçük p = 0,089).
- MSE ölçüsünde bütün testte %0,4 – 2,2 daha kötü (beklenen: model artık başka bir ölçüyü küçültüyor).
- QLIKE kaybına kriz ağırlığı eklemek en "krize yatık" modeli veriyor: 2 haftalıkta log MSE'li HAR + ortak'a göre kriz haftalarında +%8,8 ile +%14,4, normal haftalarda −%6 ile −%7. Güven aralıkları geniş (q 0,11 – 0,135), bütün testte kazanç yok.
- MCS: haftalıkta ağırlıklı QLIKE'lı HAR + ortak bütün haftalar için %90 güven kümesinden düşüyor.
- BH sonrası q < 0,05 olan satırların (144'te 5) hepsi log MSE ile eğitilmiş iTransformer'a ait; QLIKE ile eğitilen hiçbir seri geçmiyor.
- iTransformer'ın HAR + ortak'a üstünlüğü ikisi de QLIKE ile eğitilince de haftalıkta duruyor, ama küçük: +%1,0 (p = 0,011) ve +%0,5 (p = 0,088).

### 20.2 Varsayımlar

- Model log varyans g üretir; kayıp exp(y − g) − (y − g) − 1. MSE ölçüsü için log tahmin g − var/2 olarak geri çevrilir. Sayısal taşmaya karşı y − g eğitimde 12 ile sınırlandı.
- HAR + ortak QLIKE fit'i Newton yöntemiyle (`evaluation/yuruyen.py: qlike_fit`). iTransformer bu tabana düzeltme ekler; erken durdurma ve W seçimi doğrulama QLIKE'ı ile.
- Düz HAR QLIKE ile eğitilmedi (görev derin modeller içindi; HAR + ortak adil taban olsun diye eklendi). PatchTST süre nedeniyle yok (bölüm 16.3).

### 20.3 Tablolar

**Log MSE ile eğitilmiş HAR + ortak'a göre**

**haftalık 1/4/13** (QLIKE)

| Seri | Taban | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|---|
| HAR+ortak [QLIKE] | HAR+ortak | +0,1% [-0,9%, +1,1%] p=0,413 q=0,619 | +2,3% [-2,0%, +6,6%] p=0,145 q=0,149 | -0,5% [-1,0%, +0,0%] p=0,975 q=1,000 |
| HAR+ortak [QLIKE] (ağ.) | HAR+ortak | -0,7% [-2,9%, +1,4%] p=0,753 q=0,753 | +5,3% [-3,8%, +14,4%] p=0,126 q=0,149 | -2,5% [-3,4%, -1,5%] p=1,000 q=1,000 |
| iT [QLIKE] | HAR+ortak | +1,1% [-0,3%, +2,4%] p=0,056 q=0,169 | +3,6% [-1,7%, +9,0%] p=0,091 q=0,149 | +0,4% [-0,5%, +1,2%] p=0,197 q=0,590 |
| iT [QLIKE] (ağ.) | HAR+ortak | -0,4% [-2,6%, +1,8%] p=0,639 q=0,753 | +4,9% [-4,3%, +14,0%] p=0,149 q=0,149 | -1,9% [-3,0%, -0,8%] p=0,999 q=1,000 |
| iT | HAR+ortak | +1,4% [+0,6%, +2,3%] p=<0,001 q=0,003 | +3,0% [-0,3%, +6,3%] p=0,039 q=0,149 | +1,0% [+0,4%, +1,5%] p=<0,001 q=0,003 |
| iT (ağ.) | HAR+ortak | +0,9% [-1,5%, +3,4%] p=0,231 q=0,461 | +6,8% [-3,8%, +17,4%] p=0,104 q=0,149 | -0,8% [-1,7%, +0,2%] p=0,948 q=1,000 |

**haftalık 1/4/52** (QLIKE)

| Seri | Taban | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|---|
| HAR+ortak [QLIKE] | HAR+ortak | +0,1% [-0,9%, +1,1%] p=0,421 q=0,631 | +1,9% [-2,1%, +6,0%] p=0,174 q=0,209 | -0,4% [-0,9%, +0,1%] p=0,956 q=1,000 |
| HAR+ortak [QLIKE] (ağ.) | HAR+ortak | -1,0% [-2,9%, +0,8%] p=0,860 q=0,860 | +5,2% [-2,6%, +13,1%] p=0,096 q=0,209 | -2,8% [-3,6%, -1,9%] p=1,000 q=1,000 |
| iT [QLIKE] | HAR+ortak | +0,6% [-0,5%, +1,7%] p=0,138 q=0,413 | +2,1% [-1,9%, +6,1%] p=0,156 q=0,209 | +0,2% [-0,6%, +1,0%] p=0,321 q=0,962 |
| iT [QLIKE] (ağ.) | HAR+ortak | -0,4% [-2,2%, +1,5%] p=0,658 q=0,790 | +4,3% [-3,4%, +12,0%] p=0,137 q=0,209 | -1,7% [-2,7%, -0,7%] p=0,999 q=1,000 |
| iT | HAR+ortak | +0,7% [+0,0%, +1,4%] p=0,022 q=0,131 | +0,9% [-1,5%, +3,4%] p=0,225 q=0,225 | +0,7% [+0,1%, +1,3%] p=0,016 q=0,094 |
| iT (ağ.) | HAR+ortak | +0,6% [-1,1%, +2,2%] p=0,246 q=0,493 | +5,8% [-1,1%, +12,7%] p=0,049 q=0,209 | -0,9% [-1,7%, -0,1%] p=0,984 q=1,000 |

**2 haftalık 1/2/6** (QLIKE)

| Seri | Taban | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|---|
| HAR+ortak [QLIKE] | HAR+ortak | +0,8% [-2,2%, +3,8%] p=0,298 q=0,447 | +5,9% [-3,1%, +14,9%] p=0,100 q=0,135 | -1,6% [-2,6%, -0,5%] p=0,998 q=1,000 |
| HAR+ortak [QLIKE] (ağ.) | HAR+ortak | -1,0% [-6,1%, +4,2%] p=0,643 q=0,643 | +9,9% [-5,3%, +25,0%] p=0,101 q=0,135 | -6,0% [-8,1%, -3,9%] p=1,000 q=1,000 |
| iT [QLIKE] | HAR+ortak | +2,3% [-3,5%, +8,0%] p=0,218 q=0,437 | +10,0% [-7,0%, +27,1%] p=0,125 q=0,135 | -1,3% [-3,3%, +0,6%] p=0,907 q=1,000 |
| iT [QLIKE] (ağ.) | HAR+ortak | +0,4% [-6,5%, +7,4%] p=0,452 q=0,543 | +14,4% [-5,8%, +34,6%] p=0,082 q=0,135 | -6,1% [-9,1%, -3,1%] p=1,000 q=1,000 |
| iT | HAR+ortak | +1,8% [-0,6%, +4,2%] p=0,076 q=0,347 | +4,0% [-3,1%, +11,0%] p=0,135 q=0,135 | +0,7% [-0,5%, +2,0%] p=0,118 q=0,710 |
| iT (ağ.) | HAR+ortak | +2,7% [-1,7%, +7,2%] p=0,116 q=0,347 | +11,6% [-0,9%, +24,1%] p=0,035 q=0,135 | -1,4% [-3,7%, +0,9%] p=0,880 q=1,000 |

**2 haftalık 1/2/26** (QLIKE)

| Seri | Taban | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|---|
| HAR+ortak [QLIKE] | HAR+ortak | +0,6% [-1,8%, +2,9%] p=0,314 q=0,806 | +4,9% [-2,2%, +12,1%] p=0,089 q=0,107 | -1,4% [-2,3%, -0,5%] p=0,998 q=1,000 |
| HAR+ortak [QLIKE] (ağ.) | HAR+ortak | -1,8% [-5,8%, +2,3%] p=0,806 q=0,806 | +8,8% [-3,3%, +20,9%] p=0,079 q=0,107 | -6,6% [-8,5%, -4,7%] p=1,000 q=1,000 |
| iT [QLIKE] | HAR+ortak | -0,2% [-2,5%, +2,2%] p=0,550 q=0,806 | +4,5% [-1,9%, +10,8%] p=0,084 q=0,107 | -2,2% [-4,0%, -0,5%] p=0,994 q=1,000 |
| iT [QLIKE] (ağ.) | HAR+ortak | -1,7% [-6,4%, +3,0%] p=0,763 q=0,806 | +10,7% [-3,0%, +24,4%] p=0,064 q=0,107 | -7,3% [-9,8%, -4,9%] p=1,000 q=1,000 |
| iT | HAR+ortak | +0,7% [-1,0%, +2,5%] p=0,208 q=0,806 | -0,6% [-5,6%, +4,4%] p=0,588 q=0,588 | +1,3% [+0,1%, +2,5%] p=0,014 q=0,085 |
| iT (ağ.) | HAR+ortak | -0,4% [-2,8%, +2,1%] p=0,615 q=0,806 | +4,3% [+0,2%, +8,5%] p=0,020 q=0,107 | -2,5% [-5,4%, +0,4%] p=0,955 q=1,000 |

**Doğrudan karşılaştırmalar**

| Konfigürasyon | Karşılaştırma | Ölçü | bütün | kriz | normal |
|---|---|---|---|---|---|
| haftalık 1/4/13 | HAR+ortak [QLIKE] − HAR+ortak | QLIKE | +0,1% [-0,9%, +1,1%] p=0,413 | +2,3% [-2,0%, +6,6%] p=0,145 | -0,5% [-1,0%, +0,0%] p=0,975 |
| haftalık 1/4/13 | HAR+ortak [QLIKE] − HAR+ortak | MSE | -0,5% [-1,0%, -0,0%] p=0,979 | +0,6% [-1,1%, +2,3%] p=0,252 | -0,8% [-1,3%, -0,3%] p=1,000 |
| haftalık 1/4/13 | iT [QLIKE] − iT | QLIKE | -0,3% [-1,3%, +0,6%] p=0,753 | +0,7% [-3,2%, +4,6%] p=0,366 | -0,6% [-1,3%, +0,0%] p=0,965 |
| haftalık 1/4/13 | iT [QLIKE] − iT | MSE | -1,0% [-1,7%, -0,4%] p=0,999 | -0,5% [-2,4%, +1,3%] p=0,716 | -1,2% [-1,8%, -0,5%] p=1,000 |
| haftalık 1/4/13 | iT [QLIKE] − HAR+ortak [QLIKE] | QLIKE | +1,0% [+0,1%, +1,8%] p=0,011 | +1,3% [-1,7%, +4,4%] p=0,191 | +0,9% [+0,2%, +1,5%] p=0,005 |
| haftalık 1/4/13 | iT [QLIKE] − HAR+ortak [QLIKE] | MSE | +0,5% [-0,1%, +1,1%] p=0,048 | +0,3% [-1,3%, +1,9%] p=0,353 | +0,5% [-0,1%, +1,2%] p=0,042 |
| haftalık 1/4/13 | HAR+ortak [QLIKE] (ağ.) − HAR+ortak [QLIKE] | QLIKE | -0,9% [-2,1%, +0,3%] p=0,923 | +3,1% [-2,0%, +8,1%] p=0,119 | -2,0% [-2,5%, -1,4%] p=1,000 |
| haftalık 1/4/13 | HAR+ortak [QLIKE] (ağ.) − HAR+ortak [QLIKE] | MSE | -0,9% [-1,6%, -0,2%] p=0,996 | +2,0% [-0,5%, +4,6%] p=0,061 | -1,7% [-2,2%, -1,1%] p=1,000 |
| haftalık 1/4/13 | iT [QLIKE] (ağ.) − iT [QLIKE] | QLIKE | -1,5% [-2,8%, -0,2%] p=0,987 | +1,3% [-4,2%, +6,7%] p=0,325 | -2,3% [-3,0%, -1,5%] p=1,000 |
| haftalık 1/4/13 | iT [QLIKE] (ağ.) − iT [QLIKE] | MSE | -1,2% [-2,0%, -0,5%] p=0,999 | +1,3% [-1,5%, +4,0%] p=0,180 | -1,9% [-2,5%, -1,2%] p=1,000 |
| haftalık 1/4/52 | HAR+ortak [QLIKE] − HAR+ortak | QLIKE | +0,1% [-0,9%, +1,1%] p=0,421 | +1,9% [-2,1%, +6,0%] p=0,174 | -0,4% [-0,9%, +0,1%] p=0,956 |
| haftalık 1/4/52 | HAR+ortak [QLIKE] − HAR+ortak | MSE | -0,4% [-0,9%, +0,0%] p=0,964 | +0,6% [-1,1%, +2,2%] p=0,251 | -0,7% [-1,1%, -0,3%] p=0,999 |
| haftalık 1/4/52 | iT [QLIKE] − iT | QLIKE | -0,1% [-1,1%, +0,9%] p=0,598 | +1,1% [-2,9%, +5,1%] p=0,289 | -0,5% [-1,1%, +0,2%] p=0,928 |
| haftalık 1/4/52 | iT [QLIKE] − iT | MSE | -0,7% [-1,3%, -0,0%] p=0,979 | -0,1% [-2,2%, +2,1%] p=0,524 | -0,8% [-1,4%, -0,2%] p=0,996 |
| haftalık 1/4/52 | iT [QLIKE] − HAR+ortak [QLIKE] | QLIKE | +0,5% [-0,2%, +1,2%] p=0,088 | +0,1% [-2,2%, +2,5%] p=0,459 | +0,6% [-0,1%, +1,3%] p=0,036 |
| haftalık 1/4/52 | iT [QLIKE] − HAR+ortak [QLIKE] | MSE | +0,4% [-0,2%, +1,0%] p=0,099 | +0,5% [-1,3%, +2,3%] p=0,297 | +0,4% [-0,2%, +1,0%] p=0,114 |
| haftalık 1/4/52 | HAR+ortak [QLIKE] (ağ.) − HAR+ortak [QLIKE] | QLIKE | -1,1% [-2,1%, -0,1%] p=0,987 | +3,3% [-0,8%, +7,4%] p=0,056 | -2,3% [-2,8%, -1,8%] p=1,000 |
| haftalık 1/4/52 | HAR+ortak [QLIKE] (ağ.) − HAR+ortak [QLIKE] | MSE | -1,1% [-1,8%, -0,5%] p=1,000 | +2,4% [+0,1%, +4,7%] p=0,021 | -2,0% [-2,5%, -1,5%] p=1,000 |
| haftalık 1/4/52 | iT [QLIKE] (ağ.) − iT [QLIKE] | QLIKE | -1,0% [-2,1%, +0,1%] p=0,967 | +2,3% [-2,2%, +6,7%] p=0,159 | -1,9% [-2,5%, -1,3%] p=1,000 |
| haftalık 1/4/52 | iT [QLIKE] (ağ.) − iT [QLIKE] | MSE | -1,0% [-1,6%, -0,3%] p=0,998 | +1,5% [-0,8%, +3,8%] p=0,098 | -1,6% [-2,2%, -1,0%] p=1,000 |
| 2 haftalık 1/2/6 | HAR+ortak [QLIKE] − HAR+ortak | QLIKE | +0,8% [-2,2%, +3,8%] p=0,298 | +5,9% [-3,1%, +14,9%] p=0,100 | -1,6% [-2,6%, -0,5%] p=0,998 |
| 2 haftalık 1/2/6 | HAR+ortak [QLIKE] − HAR+ortak | MSE | -0,8% [-2,1%, +0,5%] p=0,894 | +2,2% [-1,9%, +6,3%] p=0,150 | -1,9% [-2,8%, -0,9%] p=1,000 |
| 2 haftalık 1/2/6 | iT [QLIKE] − iT | QLIKE | +0,5% [-3,3%, +4,4%] p=0,394 | +6,3% [-5,3%, +17,9%] p=0,143 | -2,1% [-3,7%, -0,5%] p=0,994 |
| 2 haftalık 1/2/6 | iT [QLIKE] − iT | MSE | -1,1% [-2,7%, +0,5%] p=0,918 | +2,0% [-2,6%, +6,7%] p=0,196 | -2,2% [-3,5%, -0,9%] p=0,999 |
| 2 haftalık 1/2/6 | iT [QLIKE] − HAR+ortak [QLIKE] | QLIKE | +1,5% [-1,6%, +4,6%] p=0,176 | +4,4% [-4,9%, +13,8%] p=0,178 | +0,2% [-1,4%, +1,8%] p=0,398 |
| 2 haftalık 1/2/6 | iT [QLIKE] − HAR+ortak [QLIKE] | MSE | +0,9% [-0,5%, +2,3%] p=0,096 | +1,8% [-1,9%, +5,5%] p=0,167 | +0,6% [-0,7%, +1,9%] p=0,180 |
| 2 haftalık 1/2/6 | HAR+ortak [QLIKE] (ağ.) − HAR+ortak [QLIKE] | QLIKE | -1,8% [-4,0%, +0,4%] p=0,942 | +4,2% [-2,4%, +10,9%] p=0,108 | -4,4% [-5,6%, -3,2%] p=1,000 |
| 2 haftalık 1/2/6 | HAR+ortak [QLIKE] (ağ.) − HAR+ortak [QLIKE] | MSE | -3,2% [-4,6%, -1,9%] p=1,000 | +0,6% [-3,3%, +4,6%] p=0,375 | -4,5% [-5,8%, -3,3%] p=1,000 |
| 2 haftalık 1/2/6 | iT [QLIKE] (ağ.) − iT [QLIKE] | QLIKE | -1,9% [-3,9%, +0,1%] p=0,968 | +4,9% [-0,2%, +10,0%] p=0,032 | -4,7% [-6,4%, -3,0%] p=1,000 |
| 2 haftalık 1/2/6 | iT [QLIKE] (ağ.) − iT [QLIKE] | MSE | -3,0% [-4,6%, -1,3%] p=1,000 | +2,0% [-1,8%, +5,7%] p=0,150 | -4,6% [-6,4%, -2,8%] p=1,000 |
| 2 haftalık 1/2/26 | HAR+ortak [QLIKE] − HAR+ortak | QLIKE | +0,6% [-1,8%, +2,9%] p=0,314 | +4,9% [-2,2%, +12,1%] p=0,089 | -1,4% [-2,3%, -0,5%] p=0,998 |
| 2 haftalık 1/2/26 | HAR+ortak [QLIKE] − HAR+ortak | MSE | -0,7% [-1,8%, +0,5%] p=0,875 | +2,2% [-1,5%, +5,9%] p=0,124 | -1,7% [-2,6%, -0,8%] p=1,000 |
| 2 haftalık 1/2/26 | iT [QLIKE] − iT | QLIKE | -0,9% [-3,8%, +2,0%] p=0,726 | +5,0% [-3,6%, +13,6%] p=0,127 | -3,6% [-5,1%, -2,1%] p=1,000 |
| 2 haftalık 1/2/26 | iT [QLIKE] − iT | MSE | -2,2% [-3,7%, -0,7%] p=0,998 | +1,7% [-2,7%, +6,1%] p=0,223 | -3,5% [-4,9%, -2,2%] p=1,000 |
| 2 haftalık 1/2/26 | iT [QLIKE] − HAR+ortak [QLIKE] | QLIKE | -0,7% [-2,0%, +0,6%] p=0,866 | -0,5% [-3,4%, +2,4%] p=0,633 | -0,8% [-2,1%, +0,5%] p=0,891 |
| 2 haftalık 1/2/26 | iT [QLIKE] − HAR+ortak [QLIKE] | MSE | -0,3% [-1,3%, +0,7%] p=0,721 | +0,4% [-1,5%, +2,4%] p=0,334 | -0,6% [-1,7%, +0,6%] p=0,823 |
| 2 haftalık 1/2/26 | HAR+ortak [QLIKE] (ağ.) − HAR+ortak [QLIKE] | QLIKE | -2,4% [-4,2%, -0,5%] p=0,994 | +4,0% [-1,4%, +9,5%] p=0,072 | -5,1% [-6,2%, -4,0%] p=1,000 |
| 2 haftalık 1/2/26 | HAR+ortak [QLIKE] (ağ.) − HAR+ortak [QLIKE] | MSE | -3,8% [-5,1%, -2,4%] p=1,000 | +0,9% [-2,7%, +4,5%] p=0,309 | -5,3% [-6,6%, -4,0%] p=1,000 |
| 2 haftalık 1/2/26 | iT [QLIKE] (ağ.) − iT [QLIKE] | QLIKE | -1,6% [-4,4%, +1,2%] p=0,864 | +6,5% [-2,0%, +15,1%] p=0,068 | -5,0% [-6,3%, -3,7%] p=1,000 |
| 2 haftalık 1/2/26 | iT [QLIKE] (ağ.) − iT [QLIKE] | MSE | -3,6% [-5,2%, -2,1%] p=1,000 | +1,6% [-2,7%, +6,0%] p=0,232 | -5,4% [-6,8%, -3,9%] p=1,000 |

**BH özeti**

| Hafta | karşılaştırma | q < 0,05 | en küçük q |
|---|---|---|---|
| bütün | 48 | 2 | 0,001 |
| kriz | 48 | 1 | 0,047 |
| normal | 48 | 2 | 0,003 |

**Model Confidence Set**

MCS p değerleri (QLIKE, panel ortalaması, blok bootstrap). **Kalın** = %90 güven kümesinde (p ≥ 0,10).

| Konfigürasyon | Seri | bütün | kriz | normal |
|---|---|---|---|---|
| haftalık 1/4/13 | HAR+ortak | **0,363** | **0,381** | 0,048 |
| haftalık 1/4/13 | HAR+ortak (ağ.) | **0,363** | **0,827** | <0,001 |
| haftalık 1/4/13 | iT | **1,000** | **0,827** | **1,000** |
| haftalık 1/4/13 | iT (ağ.) | **0,876** | **1,000** | 0,026 |
| haftalık 1/4/13 | HAR+ortak [QLIKE] | **0,234** | **0,381** | 0,026 |
| haftalık 1/4/13 | HAR+ortak [QLIKE] (ağ.) | 0,075 | **0,827** | <0,001 |
| haftalık 1/4/13 | iT [QLIKE] | **0,876** | **0,694** | 0,063 |
| haftalık 1/4/13 | iT [QLIKE] (ağ.) | **0,234** | **0,827** | <0,001 |
| haftalık 1/4/52 | HAR+ortak | **0,596** | **0,298** | **0,256** |
| haftalık 1/4/52 | HAR+ortak (ağ.) | **0,596** | **0,915** | <0,001 |
| haftalık 1/4/52 | iT | **1,000** | **0,535** | **1,000** |
| haftalık 1/4/52 | iT (ağ.) | **0,978** | **1,000** | 0,012 |
| haftalık 1/4/52 | HAR+ortak [QLIKE] | **0,596** | **0,235** | 0,012 |
| haftalık 1/4/52 | HAR+ortak [QLIKE] (ağ.) | 0,064 | **0,915** | <0,001 |
| haftalık 1/4/52 | iT [QLIKE] | **0,978** | **0,298** | **0,256** |
| haftalık 1/4/52 | iT [QLIKE] (ağ.) | **0,453** | **0,535** | <0,001 |
| 2 haftalık 1/2/6 | HAR+ortak | **0,721** | **0,301** | **0,235** |
| 2 haftalık 1/2/6 | HAR+ortak (ağ.) | **0,721** | **0,517** | **0,214** |
| 2 haftalık 1/2/6 | iT | **0,800** | **0,301** | **1,000** |
| 2 haftalık 1/2/6 | iT (ağ.) | **1,000** | **0,517** | **0,214** |
| 2 haftalık 1/2/6 | HAR+ortak [QLIKE] | **0,688** | **0,287** | **0,214** |
| 2 haftalık 1/2/6 | HAR+ortak [QLIKE] (ağ.) | **0,116** | **0,517** | <0,001 |
| 2 haftalık 1/2/6 | iT [QLIKE] | **0,800** | **0,517** | **0,214** |
| 2 haftalık 1/2/6 | iT [QLIKE] (ağ.) | **0,721** | **1,000** | <0,001 |
| 2 haftalık 1/2/26 | HAR+ortak | **0,900** | **0,262** | **0,125** |
| 2 haftalık 1/2/26 | HAR+ortak (ağ.) | **0,900** | **0,448** | 0,054 |
| 2 haftalık 1/2/26 | iT | **1,000** | **0,414** | **1,000** |
| 2 haftalık 1/2/26 | iT (ağ.) | **0,900** | **0,448** | **0,125** |
| 2 haftalık 1/2/26 | HAR+ortak [QLIKE] | **0,924** | **0,414** | **0,125** |
| 2 haftalık 1/2/26 | HAR+ortak [QLIKE] (ağ.) | **0,554** | **0,449** | <0,001 |
| 2 haftalık 1/2/26 | iT [QLIKE] | **0,900** | **0,414** | 0,054 |
| 2 haftalık 1/2/26 | iT [QLIKE] (ağ.) | **0,692** | **1,000** | <0,001 |

## 21. Adım 5: tahmin birleştirme

Kod: `18_analiz.py 21` (yeni eğitim yok, bölüm 17'nin tahminleri). HAR + ortak ile iTransformer'ın (i) eşit ağırlıklı ortalaması ve (ii) ağırlığı λ doğrulamada seçilen ortalaması. Eşit ortalama ön kayıtlı K4'tür (bölüm 18); diğer her şey keşif amaçlıdır.

### 21.1 Sonuç

- **Eşit ağırlıklı ortalama işe yarıyor ve en sağlam kazanç bu.** HAR + ortak'a göre bütün testte QLIKE: haftalık +%1,1 / +%0,7 (ön kayıtlı, Holm < 0,001), 2 haftalık +%1,6 (q = 0,092) / +%0,9 (q = 0,069). MSE'de dört konfigürasyonun dördünde anlamlı (+%0,6 – 1,2). Etki küçük.
- **Ağırlığı doğrulamada seçmek eşit ortalamadan iyi değil.** λ neredeyse hep 1'e gidiyor (haftalık 1/4/13'te 36 katın 34'ünde), yani "seçilmiş ortalama" pratikte iTransformer'ın kendisi: nokta tahmini benzer veya biraz yüksek (+%1,4 / +%0,7), güven aralığı daha geniş.
- Olası neden: iTransformer'ın erken durdurması aynı doğrulama yıllarını kullanıyor, bu yüzden doğrulama hatası ona lehte. Testte sızıntı yok, ama λ seçimi bu yönde yanlı.
- **Ağırlıklı üyelerin ortalaması** kriz haftalarında haftalıkta +%5,8 – 7,2 (q ≈ 0,1), normal haftalarda %0,4 – 0,8 kayıp; bütün testte anlamlı değil.

### 21.2 Varsayımlar

- Ortalama log tahminde ve varyans tahmininde ayrı ayrı alınır. λ, ölçüye göre ayrı seçilir (MSE için doğrulama MSE'si, QLIKE için doğrulama QLIKE'ı), bütün sektörlerde ortaktır ve her katta yeniden seçilir.
- "En iyi derin model" adıyla iTransformer'dır (bölüm 16.3).

### 21.3 Tablolar

**HAR + ortak'a (ağırlıksız) göre**

**haftalık 1/4/13** (QLIKE)

| Seri | Taban | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|---|
| iT | HAR+ortak | +1,4% [+0,6%, +2,3%] p=<0,001 q=0,002 | +3,0% [-0,3%, +6,3%] p=0,039 q=0,079 | +1,0% [+0,4%, +1,5%] p=<0,001 q=0,001 |
| Ortalama eşit | HAR+ortak | +1,1% [+0,6%, +1,5%] p=<0,001 q=<0,001 | +2,0% [+0,2%, +3,8%] p=0,013 q=0,079 | +0,8% [+0,5%, +1,1%] p=<0,001 q=<0,001 |
| Ortalama seçilmiş | HAR+ortak | +1,4% [+0,5%, +2,2%] p=<0,001 q=0,002 | +3,0% [-0,3%, +6,3%] p=0,039 q=0,079 | +0,9% [+0,4%, +1,5%] p=<0,001 q=0,002 |
| iT (ağ.) | HAR+ortak | +0,9% [-1,5%, +3,4%] p=0,231 q=0,231 | +6,8% [-3,8%, +17,4%] p=0,104 q=0,104 | -0,8% [-1,7%, +0,2%] p=0,948 q=0,948 |
| Ortalama eşit (ağ.) | HAR+ortak | +1,3% [-0,9%, +3,5%] p=0,128 q=0,192 | +7,2% [-2,3%, +16,7%] p=0,069 q=0,104 | -0,4% [-1,0%, +0,2%] p=0,916 q=0,948 |
| Ortalama seçilmiş (ağ.) | HAR+ortak | +0,9% [-1,3%, +3,1%] p=0,209 q=0,231 | +6,4% [-3,0%, +15,8%] p=0,090 q=0,104 | -0,7% [-1,5%, +0,1%] p=0,945 q=0,948 |

**haftalık 1/4/52** (QLIKE)

| Seri | Taban | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|---|
| iT | HAR+ortak | +0,7% [+0,0%, +1,4%] p=0,022 q=0,044 | +0,9% [-1,5%, +3,4%] p=0,225 q=0,225 | +0,7% [+0,1%, +1,3%] p=0,016 q=0,031 |
| Ortalama eşit | HAR+ortak | +0,7% [+0,3%, +1,0%] p=<0,001 q=<0,001 | +0,9% [-0,4%, +2,1%] p=0,083 q=0,124 | +0,6% [+0,3%, +0,9%] p=<0,001 q=<0,001 |
| Ortalama seçilmiş | HAR+ortak | +0,7% [+0,0%, +1,4%] p=0,020 q=0,044 | +1,0% [-1,5%, +3,4%] p=0,221 q=0,225 | +0,7% [+0,1%, +1,3%] p=0,014 q=0,031 |
| iT (ağ.) | HAR+ortak | +0,6% [-1,1%, +2,2%] p=0,246 q=0,246 | +5,8% [-1,1%, +12,7%] p=0,049 q=0,098 | -0,9% [-1,7%, -0,1%] p=0,984 q=0,997 |
| Ortalama eşit (ağ.) | HAR+ortak | +0,8% [-0,8%, +2,3%] p=0,167 q=0,246 | +6,2% [-0,7%, +13,0%] p=0,039 q=0,098 | -0,7% [-1,3%, -0,2%] p=0,997 q=0,997 |
| Ortalama seçilmiş (ağ.) | HAR+ortak | +0,6% [-1,0%, +2,2%] p=0,224 q=0,246 | +5,8% [-1,0%, +12,5%] p=0,047 q=0,098 | -0,8% [-1,5%, -0,1%] p=0,988 q=0,997 |

**2 haftalık 1/2/6** (QLIKE)

| Seri | Taban | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|---|
| iT | HAR+ortak | +1,8% [-0,6%, +4,2%] p=0,076 q=0,117 | +4,0% [-3,1%, +11,0%] p=0,135 q=0,136 | +0,7% [-0,5%, +2,0%] p=0,118 q=0,250 |
| Ortalama eşit | HAR+ortak | +1,6% [+0,1%, +3,0%] p=0,015 q=0,092 | +2,8% [-1,4%, +7,0%] p=0,096 q=0,136 | +1,0% [+0,4%, +1,6%] p=<0,001 q=0,003 |
| Ortalama seçilmiş | HAR+ortak | +1,7% [-0,7%, +4,2%] p=0,078 q=0,117 | +4,0% [-3,1%, +11,0%] p=0,136 q=0,136 | +0,7% [-0,5%, +1,9%] p=0,125 q=0,250 |
| iT (ağ.) | HAR+ortak | +2,7% [-1,7%, +7,2%] p=0,116 q=0,118 | +11,6% [-0,9%, +24,1%] p=0,035 q=0,071 | -1,4% [-3,7%, +0,9%] p=0,880 q=0,890 |
| Ortalama eşit (ağ.) | HAR+ortak | +2,6% [-0,7%, +5,9%] p=0,062 q=0,117 | +9,4% [-0,1%, +19,0%] p=0,027 q=0,071 | -0,6% [-2,0%, +0,9%] p=0,785 q=0,890 |
| Ortalama seçilmiş (ağ.) | HAR+ortak | +2,7% [-1,8%, +7,2%] p=0,118 q=0,118 | +11,6% [-0,9%, +24,2%] p=0,036 q=0,071 | -1,4% [-3,8%, +0,9%] p=0,890 q=0,890 |

**2 haftalık 1/2/26** (QLIKE)

| Seri | Taban | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|---|
| iT | HAR+ortak | +0,7% [-1,0%, +2,5%] p=0,208 q=0,399 | -0,6% [-5,6%, +4,4%] p=0,588 q=0,610 | +1,3% [+0,1%, +2,5%] p=0,014 q=0,042 |
| Ortalama eşit | HAR+ortak | +0,9% [+0,1%, +1,8%] p=0,012 q=0,069 | +0,5% [-1,7%, +2,8%] p=0,322 q=0,483 | +1,1% [+0,6%, +1,7%] p=<0,001 q=<0,001 |
| Ortalama seçilmiş | HAR+ortak | +0,6% [-1,1%, +2,3%] p=0,240 q=0,399 | -0,7% [-5,4%, +4,0%] p=0,610 q=0,610 | +1,2% [+0,0%, +2,4%] p=0,022 q=0,044 |
| iT (ağ.) | HAR+ortak | -0,4% [-2,8%, +2,1%] p=0,615 q=0,615 | +4,3% [+0,2%, +8,5%] p=0,020 q=0,042 | -2,5% [-5,4%, +0,4%] p=0,955 q=0,990 |
| Ortalama eşit (ağ.) | HAR+ortak | +0,5% [-1,2%, +2,2%] p=0,266 q=0,399 | +5,3% [+1,0%, +9,6%] p=0,008 q=0,042 | -1,6% [-3,0%, -0,3%] p=0,990 q=0,990 |
| Ortalama seçilmiş (ağ.) | HAR+ortak | +0,0% [-2,0%, +2,0%] p=0,487 q=0,585 | +4,2% [+0,2%, +8,2%] p=0,021 q=0,042 | -1,8% [-4,0%, +0,3%] p=0,951 q=0,990 |

**haftalık 1/4/13** (MSE)

| Seri | Taban | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|---|
| iT | HAR+ortak | +1,0% [+0,5%, +1,6%] p=<0,001 q=<0,001 | +1,4% [-0,3%, +3,2%] p=0,057 q=0,075 | +0,9% [+0,4%, +1,5%] p=<0,001 q=0,001 |
| Ortalama eşit | HAR+ortak | +0,9% [+0,6%, +1,1%] p=<0,001 q=<0,001 | +1,1% [+0,2%, +2,0%] p=0,008 q=0,046 | +0,8% [+0,5%, +1,1%] p=<0,001 q=<0,001 |
| Ortalama seçilmiş | HAR+ortak | +1,0% [+0,5%, +1,6%] p=<0,001 q=<0,001 | +1,4% [-0,3%, +3,2%] p=0,057 q=0,075 | +0,9% [+0,3%, +1,5%] p=<0,001 q=0,001 |
| iT (ağ.) | HAR+ortak | +0,1% [-1,1%, +1,3%] p=0,428 q=0,428 | +3,1% [-1,7%, +7,8%] p=0,103 q=0,103 | -0,6% [-1,5%, +0,2%] p=0,924 q=0,924 |
| Ortalama eşit (ağ.) | HAR+ortak | +0,6% [-0,3%, +1,6%] p=0,096 q=0,144 | +3,9% [-0,2%, +8,0%] p=0,031 q=0,075 | -0,2% [-0,8%, +0,4%] p=0,742 q=0,924 |
| Ortalama seçilmiş (ağ.) | HAR+ortak | +0,4% [-0,7%, +1,4%] p=0,235 q=0,282 | +3,3% [-0,9%, +7,6%] p=0,062 q=0,075 | -0,4% [-1,1%, +0,4%] p=0,824 q=0,924 |

**haftalık 1/4/52** (MSE)

| Seri | Taban | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|---|
| iT | HAR+ortak | +0,6% [+0,1%, +1,2%] p=0,015 q=0,030 | +1,1% [-0,7%, +2,9%] p=0,114 q=0,114 | +0,5% [-0,0%, +1,1%] p=0,036 q=0,073 |
| Ortalama eşit | HAR+ortak | +0,6% [+0,3%, +0,9%] p=<0,001 q=<0,001 | +0,9% [-0,0%, +1,8%] p=0,032 q=0,056 | +0,5% [+0,3%, +0,8%] p=<0,001 q=<0,001 |
| Ortalama seçilmiş | HAR+ortak | +0,7% [+0,1%, +1,2%] p=0,010 q=0,030 | +1,1% [-0,6%, +2,9%] p=0,104 q=0,114 | +0,5% [-0,0%, +1,1%] p=0,026 q=0,073 |
| iT (ağ.) | HAR+ortak | +0,1% [-0,8%, +1,0%] p=0,432 q=0,432 | +3,1% [-0,3%, +6,6%] p=0,038 q=0,056 | -0,7% [-1,5%, +0,1%] p=0,958 q=0,961 |
| Ortalama eşit (ağ.) | HAR+ortak | +0,4% [-0,3%, +1,1%] p=0,146 q=0,182 | +3,8% [+0,7%, +6,9%] p=0,008 q=0,031 | -0,5% [-1,0%, +0,1%] p=0,961 q=0,961 |
| Ortalama seçilmiş (ağ.) | HAR+ortak | +0,4% [-0,4%, +1,2%] p=0,152 q=0,182 | +3,8% [+0,6%, +6,9%] p=0,010 q=0,031 | -0,4% [-1,0%, +0,2%] p=0,903 q=0,961 |

**2 haftalık 1/2/6** (MSE)

| Seri | Taban | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|---|
| iT | HAR+ortak | +1,2% [+0,0%, +2,4%] p=0,021 q=0,043 | +2,0% [-1,0%, +5,0%] p=0,100 q=0,100 | +1,0% [-0,2%, +2,1%] p=0,057 q=0,114 |
| Ortalama eşit | HAR+ortak | +1,2% [+0,6%, +1,8%] p=<0,001 q=<0,001 | +1,4% [-0,1%, +3,0%] p=0,036 q=0,055 | +1,1% [+0,6%, +1,7%] p=<0,001 q=<0,001 |
| Ortalama seçilmiş | HAR+ortak | +1,2% [+0,0%, +2,4%] p=0,021 q=0,043 | +2,0% [-1,0%, +5,0%] p=0,100 q=0,100 | +1,0% [-0,2%, +2,1%] p=0,057 q=0,114 |
| iT (ağ.) | HAR+ortak | +0,7% [-1,4%, +2,8%] p=0,244 q=0,244 | +6,1% [+1,2%, +11,1%] p=0,008 q=0,020 | -1,1% [-3,2%, +1,0%] p=0,854 q=0,854 |
| Ortalama eşit (ağ.) | HAR+ortak | +1,1% [-0,4%, +2,5%] p=0,074 q=0,111 | +5,1% [+1,2%, +9,0%] p=0,006 q=0,020 | -0,3% [-1,7%, +1,0%] p=0,697 q=0,854 |
| Ortalama seçilmiş (ağ.) | HAR+ortak | +1,1% [-0,9%, +3,0%] p=0,139 q=0,166 | +5,9% [+1,0%, +10,8%] p=0,010 q=0,020 | -0,6% [-2,5%, +1,3%] p=0,730 q=0,854 |

**2 haftalık 1/2/26** (MSE)

| Seri | Taban | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|---|
| iT | HAR+ortak | +1,2% [+0,0%, +2,3%] p=0,023 q=0,045 | +0,9% [-1,8%, +3,7%] p=0,254 q=0,254 | +1,3% [+0,1%, +2,4%] p=0,018 q=0,036 |
| Ortalama eşit | HAR+ortak | +1,1% [+0,5%, +1,7%] p=<0,001 q=<0,001 | +1,0% [-0,4%, +2,4%] p=0,085 q=0,127 | +1,1% [+0,6%, +1,7%] p=<0,001 q=<0,001 |
| Ortalama seçilmiş | HAR+ortak | +1,2% [+0,1%, +2,3%] p=0,019 q=0,045 | +0,9% [-1,8%, +3,6%] p=0,249 q=0,254 | +1,3% [+0,1%, +2,4%] p=0,015 q=0,036 |
| iT (ağ.) | HAR+ortak | -1,0% [-2,6%, +0,7%] p=0,868 q=0,868 | +2,9% [-0,3%, +6,0%] p=0,037 q=0,074 | -2,3% [-4,2%, -0,4%] p=0,990 q=0,997 |
| Ortalama eşit (ağ.) | HAR+ortak | -0,4% [-1,6%, +0,8%] p=0,737 q=0,868 | +3,4% [+0,6%, +6,2%] p=0,010 q=0,061 | -1,7% [-2,9%, -0,5%] p=0,997 q=0,997 |
| Ortalama seçilmiş (ağ.) | HAR+ortak | -0,3% [-1,7%, +1,1%] p=0,670 q=0,868 | +2,9% [-0,1%, +6,0%] p=0,031 q=0,074 | -1,4% [-2,9%, +0,0%] p=0,972 q=0,997 |

**Doğrulamada seçilen iTransformer ağırlığı λ (36 kat)**

| Konfigürasyon | Üyeler | ortalama λ (QLIKE) | ortalama λ (MSE) | λ=0 / λ=1 seçilen kat (QLIKE) |
|---|---|---|---|---|
| haftalık 1/4/13 | ağırlıksız üyeler | 0,97 | 1,00 | 0 / 34 |
| haftalık 1/4/13 | ağırlıklı üyeler | 0,87 | 0,84 | 1 / 21 |
| haftalık 1/4/52 | ağırlıksız üyeler | 0,94 | 0,98 | 1 / 28 |
| haftalık 1/4/52 | ağırlıklı üyeler | 0,85 | 0,82 | 1 / 19 |
| 2 haftalık 1/2/6 | ağırlıksız üyeler | 0,98 | 1,00 | 0 / 33 |
| 2 haftalık 1/2/6 | ağırlıklı üyeler | 0,93 | 0,92 | 0 / 28 |
| 2 haftalık 1/2/26 | ağırlıksız üyeler | 0,86 | 0,98 | 3 / 26 |
| 2 haftalık 1/2/26 | ağırlıklı üyeler | 0,88 | 0,81 | 1 / 23 |

**BH özeti**

| Hafta | karşılaştırma | q < 0,05 | en küçük q |
|---|---|---|---|
| bütün | 48 | 18 | <0,001 |
| kriz | 48 | 9 | 0,020 |
| normal | 48 | 18 | <0,001 |

**Model Confidence Set**

MCS p değerleri (QLIKE, panel ortalaması, blok bootstrap). **Kalın** = %90 güven kümesinde (p ≥ 0,10).

| Konfigürasyon | Seri | bütün | kriz | normal |
|---|---|---|---|---|
| haftalık 1/4/13 | HAR+ortak | **0,223** | **0,147** | <0,001 |
| haftalık 1/4/13 | HAR+ortak (ağ.) | **0,254** | **0,794** | <0,001 |
| haftalık 1/4/13 | iT | **1,000** | **0,586** | **1,000** |
| haftalık 1/4/13 | Ortalama eşit | **0,789** | **0,383** | **0,338** |
| haftalık 1/4/13 | Ortalama seçilmiş | **0,902** | **0,533** | **0,338** |
| haftalık 1/4/13 | iT (ağ.) | **0,789** | **0,794** | <0,001 |
| haftalık 1/4/13 | Ortalama eşit (ağ.) | **0,902** | **1,000** | <0,001 |
| haftalık 1/4/13 | Ortalama seçilmiş (ağ.) | **0,709** | **0,794** | <0,001 |
| haftalık 1/4/52 | HAR+ortak | **0,330** | 0,076 | 0,011 |
| haftalık 1/4/52 | HAR+ortak (ağ.) | **0,354** | **0,769** | <0,001 |
| haftalık 1/4/52 | iT | **0,970** | **0,268** | **1,000** |
| haftalık 1/4/52 | Ortalama eşit | **0,957** | **0,187** | **0,679** |
| haftalık 1/4/52 | Ortalama seçilmiş | **0,970** | **0,309** | **0,941** |
| haftalık 1/4/52 | iT (ağ.) | **0,938** | **0,769** | <0,001 |
| haftalık 1/4/52 | Ortalama eşit (ağ.) | **1,000** | **1,000** | <0,001 |
| haftalık 1/4/52 | Ortalama seçilmiş (ağ.) | **0,957** | **0,769** | <0,001 |
| 2 haftalık 1/2/6 | HAR+ortak | **0,244** | 0,093 | **0,127** |
| 2 haftalık 1/2/6 | HAR+ortak (ağ.) | **0,130** | 0,093 | 0,026 |
| 2 haftalık 1/2/6 | iT | **0,629** | 0,093 | **0,471** |
| 2 haftalık 1/2/6 | Ortalama eşit | **0,629** | 0,093 | **1,000** |
| 2 haftalık 1/2/6 | Ortalama seçilmiş | **0,597** | 0,093 | **0,396** |
| 2 haftalık 1/2/6 | iT (ağ.) | **1,000** | **1,000** | 0,097 |
| 2 haftalık 1/2/6 | Ortalama eşit (ağ.) | **0,893** | **0,155** | **0,103** |
| 2 haftalık 1/2/6 | Ortalama seçilmiş (ağ.) | **0,893** | **0,884** | 0,076 |
| 2 haftalık 1/2/26 | HAR+ortak | **0,719** | **0,155** | 0,023 |
| 2 haftalık 1/2/26 | HAR+ortak (ağ.) | **0,719** | **0,917** | 0,004 |
| 2 haftalık 1/2/26 | iT | **0,956** | **0,183** | **1,000** |
| 2 haftalık 1/2/26 | Ortalama eşit | **1,000** | **0,155** | **0,815** |
| 2 haftalık 1/2/26 | Ortalama seçilmiş | **0,956** | **0,155** | **0,815** |
| 2 haftalık 1/2/26 | iT (ağ.) | **0,687** | **0,568** | 0,023 |
| 2 haftalık 1/2/26 | Ortalama eşit (ağ.) | **0,956** | **1,000** | 0,002 |
| 2 haftalık 1/2/26 | Ortalama seçilmiş (ağ.) | **0,719** | **0,322** | 0,011 |

## 22. Adım 6: metin yerine basit kriz özellikleri

Kod: `17_yuruyen.py ozellik`, tablolar `18_analiz.py 22`. HAR + ortak'a, bütün sektörlerde ortak katsayılı ek sütunlar: kriz türü bayrakları (0/1) ve "en son başlayan krizin kaçıncı haftası" (26 haftaya, 2 haftalıkta 13 döneme bölünmüş). Karşılaştırma için aynı sütunların bir yıl kaydırılmış plasebosu. Bölümün tamamı **keşif amaçlıdır**. Proje kuralındaki "kriz bilgisi girdi olamaz" maddesinin ayrı deney istisnasıdır.

### 22.1 Sonuç

**Kazanç yok.**

- Bütün testte QLIKE: HAR + ortak'tan −%0,1 ile −%2,5 (hepsi kötü yönde). MSE'de de aynı.
- Kriz haftalarında −%2,9 ile +%2,7; hiçbiri anlamlı değil.
- Normal haftalarda %0,5 – 2,3 daha kötü.
- Gerçek özellikler plaseboyu hiçbir yerde anlamlı geçmiyor (en küçük p = 0,15).
- BH sonrası 48 karşılaştırmada q < 0,05 yok.

Bu, yalnız bu basit biçimin (doğrusal, ortak katsayı, 26 haftalık pencere) yardım etmediğini gösterir; kriz bilgisinin hiçbir biçimde işe yaramayacağını göstermez.

### 22.2 Sızıntı kontrolü

- Kod yalnız `start`, `type`, `label` okur; `end` hiç kullanılmaz (`test_ozellikler_yalniz_baslangic_ve_turu_kullanir`).
- t satırının bayrağı yalnız başlangıcı t tarihine kadar olan krizlerden gelir; gelecekteki krizleri eklemek veya değiştirmek geçmiş satırları değiştirmez (`test_ozelliklerde_sizinti_yok_gelecek_krizler_gecmisi_degistirmez`). İkisi de `tests/test_kriz_sektor.py` içinde.
- **Testin kapatamadığı sızıntı:** v0 başlangıç tarihleri ve türleri sonradan belirlendi. Bir krizin o gün "kriz" olarak bilineceği garanti değil. Bu, sonucu olsa olsa iyimser yapar; sonuç yine de olumsuz.

### 22.3 Tablolar

**HAR + ortak'a göre**

**haftalık 1/4/13** (QLIKE)

| Seri | Taban | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|---|
| HAR+ortak+kriz | HAR+ortak | -0,1% [-1,3%, +1,2%] p=0,534 q=0,953 | +1,6% [-3,3%, +6,4%] p=0,263 q=0,526 | -0,5% [-1,0%, +0,0%] p=0,972 q=0,972 |
| HAR+ortak+kriz(plasebo) | HAR+ortak | -0,2% [-0,4%, +0,0%] p=0,953 q=0,953 | -0,7% [-1,5%, +0,1%] p=0,965 q=0,965 | -0,1% [-0,3%, +0,2%] p=0,706 q=0,972 |

**haftalık 1/4/52** (QLIKE)

| Seri | Taban | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|---|
| HAR+ortak+kriz | HAR+ortak | -0,8% [-2,1%, +0,6%] p=0,857 q=0,978 | -1,1% [-6,7%, +4,5%] p=0,649 q=0,932 | -0,7% [-1,3%, -0,0%] p=0,977 q=0,977 |
| HAR+ortak+kriz(plasebo) | HAR+ortak | -0,4% [-0,7%, -0,0%] p=0,978 q=0,978 | -1,0% [-2,3%, +0,3%] p=0,932 q=0,932 | -0,2% [-0,5%, +0,1%] p=0,918 q=0,977 |

**2 haftalık 1/2/6** (QLIKE)

| Seri | Taban | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|---|
| HAR+ortak+kriz | HAR+ortak | -0,5% [-2,9%, +2,0%] p=0,649 q=0,950 | +2,7% [-3,9%, +9,3%] p=0,211 q=0,421 | -2,0% [-3,2%, -0,7%] p=0,999 q=0,999 |
| HAR+ortak+kriz(plasebo) | HAR+ortak | -0,4% [-0,8%, +0,1%] p=0,950 q=0,950 | -1,1% [-2,3%, +0,0%] p=0,970 q=0,970 | -0,0% [-0,3%, +0,3%] p=0,522 q=0,999 |

**2 haftalık 1/2/26** (QLIKE)

| Seri | Taban | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|---|
| HAR+ortak+kriz | HAR+ortak | -2,5% [-6,1%, +1,2%] p=0,909 q=0,965 | -2,9% [-13,8%, +8,1%] p=0,696 q=0,905 | -2,3% [-4,0%, -0,6%] p=0,996 q=0,996 |
| HAR+ortak+kriz(plasebo) | HAR+ortak | -0,7% [-1,4%, +0,1%] p=0,965 q=0,965 | -1,4% [-3,4%, +0,7%] p=0,905 q=0,905 | -0,4% [-0,9%, +0,1%] p=0,938 q=0,996 |

**haftalık 1/4/13** (MSE)

| Seri | Taban | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|---|
| HAR+ortak+kriz | HAR+ortak | -0,6% [-1,3%, +0,2%] p=0,923 q=0,923 | +0,2% [-2,8%, +3,2%] p=0,451 q=0,903 | -0,7% [-1,2%, -0,3%] p=0,999 q=0,999 |
| HAR+ortak+kriz(plasebo) | HAR+ortak | -0,1% [-0,3%, +0,1%] p=0,909 q=0,923 | -0,5% [-1,2%, +0,2%] p=0,925 q=0,925 | -0,0% [-0,2%, +0,1%] p=0,668 q=0,999 |

**haftalık 1/4/52** (MSE)

| Seri | Taban | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|---|
| HAR+ortak+kriz | HAR+ortak | -0,8% [-1,7%, +0,1%] p=0,963 q=0,976 | -0,5% [-3,8%, +2,9%] p=0,604 q=0,906 | -0,9% [-1,5%, -0,3%] p=0,998 q=0,998 |
| HAR+ortak+kriz(plasebo) | HAR+ortak | -0,3% [-0,5%, -0,0%] p=0,976 q=0,976 | -0,7% [-1,7%, +0,3%] p=0,906 q=0,906 | -0,2% [-0,4%, +0,0%] p=0,941 q=0,998 |

**2 haftalık 1/2/6** (MSE)

| Seri | Taban | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|---|
| HAR+ortak+kriz | HAR+ortak | -1,6% [-3,4%, +0,2%] p=0,963 q=0,963 | -0,3% [-5,4%, +4,8%] p=0,545 q=0,952 | -2,1% [-3,4%, -0,8%] p=0,999 q=0,999 |
| HAR+ortak+kriz(plasebo) | HAR+ortak | -0,2% [-0,5%, +0,2%] p=0,829 q=0,963 | -0,9% [-1,9%, +0,1%] p=0,952 q=0,952 | +0,1% [-0,3%, +0,4%] p=0,344 q=0,688 |

**2 haftalık 1/2/26** (MSE)

| Seri | Taban | bütün test | kriz haftaları | normal haftalar |
|---|---|---|---|---|
| HAR+ortak+kriz | HAR+ortak | -2,2% [-4,4%, +0,1%] p=0,971 q=0,971 | -1,6% [-8,2%, +5,0%] p=0,681 q=0,887 | -2,4% [-4,2%, -0,6%] p=0,995 q=0,995 |
| HAR+ortak+kriz(plasebo) | HAR+ortak | -0,5% [-1,1%, +0,1%] p=0,952 q=0,971 | -1,1% [-2,8%, +0,6%] p=0,887 q=0,887 | -0,3% [-0,8%, +0,2%] p=0,897 q=0,995 |

**Gerçek özellik − kaydırılmış plasebo (+ = gerçek daha iyi)**

| Konfigürasyon | Ölçü | bütün | kriz | normal |
|---|---|---|---|---|
| haftalık 1/4/13 | QLIKE | +0,2% [-1,1%, +1,5%] p=0,409 | +2,3% [-2,8%, +7,4%] p=0,192 | -0,5% [-1,0%, +0,1%] p=0,944 |
| haftalık 1/4/13 | MSE | -0,4% [-1,2%, +0,4%] p=0,851 | +0,7% [-2,5%, +3,8%] p=0,338 | -0,7% [-1,2%, -0,2%] p=0,997 |
| haftalık 1/4/52 | QLIKE | -0,4% [-1,8%, +1,0%] p=0,704 | -0,1% [-5,7%, +5,4%] p=0,517 | -0,5% [-1,2%, +0,3%] p=0,894 |
| haftalık 1/4/52 | MSE | -0,5% [-1,4%, +0,4%] p=0,868 | +0,2% [-3,3%, +3,8%] p=0,449 | -0,7% [-1,4%, -0,1%] p=0,983 |
| 2 haftalık 1/2/6 | QLIKE | -0,1% [-2,7%, +2,5%] p=0,535 | +3,8% [-3,4%, +10,9%] p=0,150 | -2,0% [-3,3%, -0,7%] p=0,998 |
| 2 haftalık 1/2/6 | MSE | -1,4% [-3,3%, +0,4%] p=0,933 | +0,6% [-4,9%, +6,1%] p=0,419 | -2,2% [-3,5%, -0,8%] p=0,999 |
| 2 haftalık 1/2/26 | QLIKE | -1,8% [-5,5%, +1,9%] p=0,825 | -1,5% [-12,5%, +9,6%] p=0,604 | -1,9% [-3,7%, -0,1%] p=0,981 |
| 2 haftalık 1/2/26 | MSE | -1,7% [-4,0%, +0,7%] p=0,917 | -0,5% [-7,5%, +6,5%] p=0,558 | -2,1% [-3,9%, -0,2%] p=0,985 |

**BH özeti**

| Hafta | karşılaştırma | q < 0,05 | en küçük q |
|---|---|---|---|
| bütün | 16 | 0 | 0,923 |
| kriz | 16 | 0 | 0,421 |
| normal | 16 | 0 | 0,688 |
