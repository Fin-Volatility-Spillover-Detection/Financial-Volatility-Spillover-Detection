# Slayt açıklamaları: her tablo, grafik ve sayı ne demek?

> Güncel deste: `Volatility Spillover – Part 3 (Melik) v2.pptx` (slayt 8–12). Sayılar aksi yazmadıkça **test dönemi 2019–2026** içindir.

## Sunmadan önce: slaytta ve konuşmada düzeltilmesi gerekenler

| Yer | Şu an yazan | Doğrusu |
|---|---|---|
| Slayt 8, "From the papers" satırı | up to 1.0% less error, p > 0.05 | **up to 2.6% less error** (49 sektör, GNNHAR, ortak faktörü çıkarılmış DY grafı, ortak oynaklık girdisi olmadan, p < 0,001). Herkesi bağlayan bilgisiz graf daha iyi: 3,4% |
| Slayt 9, "Only the full graph beats HAR + common" | yalnız full graph geçiyor | **Yanlış.** Bazı gerçek graflar da 49 sektörde geçiyor (2,6% ve 0,9%); full graph hepsinden iyi (3,4%) |
| Slayt 9, konuşma | "the real graphs do no better than graphs with shuffled sector names" | "Some real graphs beat shuffled ones, but their gain over our baseline is small and not significant." (12 grup) |
| Slayt 9, konuşma | "Only a full graph … beats our baseline" | "In 49 sectors the full graph does better than the real graphs: three and a half percent. So the gain does not come from specific links." |

## 0. Önce bunlar

### Neyi tahmin ediyoruz?

- **Oynaklık:** bir sektörün o hafta ne kadar çalkalandığı. Hesabı: sektörün piyasadan arındırılmış (FF3 artığı) günlük getirilerinin karelerinin hafta içindeki toplamı, logaritması alınmış.
- **Hedef:** "1 week ahead" gelecek haftanın oynaklığı. "4 weeks ahead" gelecek 4 haftanın ortalaması.
- **49 sectors / 12 groups:** 49 ABD sektörü, ya da bunların elle 12 ekonomik gruba toplanmış hali (temel tüketim, döngüsel tüketim, sağlık, malzeme, metal ve madencilik, enerji, altyapı ve telekom, sanayi, inşaat, teknoloji, taşıma ve toptan, finans).
- **Dönemler:** model 1985–2012'de öğrenir, ayarları 2013–2018'de seçilir, 2019–2026'da bir kez sınanır. "Unseen data" bu son dönemdir.

### Karşılaştırdığımız referanslar

| Slayttaki ad | Ne yapar |
|---|---|
| **HAR** | Yalnız sektörün kendi son 1, 4 ve 13 haftalık ortalama oynaklığına bakar. Literatürdeki standart basit model |
| **HAR + common** | HAR'a ek olarak bütün piyasanın ortak oynaklığının (49 sektör ortalaması ve piyasa) 1, 4 ve 13 haftalık ortalamalarına bakar. **Bizim çıtamız.** Hiçbir sektör ağı içermez |

Mantık: bir sektör ağının işe yaradığını söylemek için, "herkes birlikte çalkalanıyor" bilgisinin üstüne bir şey katması gerekir.

### "%X less error" nasıl hesaplanıyor?

`1 − (model hatası / referans hatası)`

Gerçek örnek (12 grup): HAR hatası 0,2659; HAR + common hatası 0,2483. `1 − 0,2483 / 0,2659 = %6,6`. Yani "HAR'a göre %6,6 daha az hata".

- **Hata ölçüsü:** çoğunlukla **QLIKE** (oynaklık literatürünün standart ölçüsü; 0 kusursuz, küçük iyi). Slayt 8'in ilk satırı karesel hata (MSE) kullanır.
- **Referansa dikkat:** aynı model HAR'a göre %7, HAR + common'a göre %1 kazanabilir. Her grafiğin başlığındaki "vs …" ifadesine bak.

### p değeri

"Bu fark şans eseri de çıkabilir miydi?" sorusunun cevabı. **p < 0,05** ise farkı gerçek sayıyoruz. p büyükse "fark gösteremedik" demektir, "fark yoktur" demek değildir. Test: Diebold–Mariano (iki modelin haftalık hatalarını karşılaştırır).

### Graf (ağ) ve karıştırılmış graf

- **Graf:** "hangi sektör hangisine bağlı" tablosu. Model, bağlı sektörlerin oynaklığını da girdi olarak kullanır.
- **Shuffled graph (karıştırılmış):** aynı bağlantı deseni, sektör isimleri rastgele dağıtılmış. Gerçek graf bundan iyi değilse "kimin kime bağlı olduğu" bilgisi işe yaramıyor demektir.

### Model sözlüğü

| Ad | Kısaca |
|---|---|
| Lasso-VAR | Doğrusal model; diğer sektörlerin geçmişinden yalnız işe yarayanları seçer |
| Neural Granger | Aynı işi küçük sinir ağlarıyla yapar, bağlantıları veriden öğrenir |
| DY (Diebold–Yılmaz) | Bir sektörün tahmin belirsizliğinin ne kadarının diğerlerinden geldiğini ölçen yöntem; Makale 1'in grafı |
| Correlation / graphical lasso | Birlikte hareket eden sektörleri bağlayan graflar; ikincisi dolaylı bağları ayıklar |
| GHAR | HAR + komşuların ortalama oynaklığı (doğrusal) |
| GNNHAR | GHAR'ın sinir ağlı (doğrusal olmayan) hali; Makale 2 |
| DCRNN | Graf üzerinde çalışan yinelemeli sinir ağı; Makale 1 |
| Partial correlation | Diğer sektörlerin etkisi çıkarıldıktan sonra iki sektör arasında kalan ilişki |
| LiNGAM, Rigobon | Aynı hafta içindeki bağın **yönünü** bulmaya çalışan iki yöntem |
| Block graph | Aynı alt sektördekileri birbirine bağlayan graf |
| iTransformer | Her sektörün diğerlerine "dikkat" edebildiği transformer |
| Self-only | Aynı model, her sektör yalnız kendine bakıyor |
| PatchTST | Her sektöre ayrı ayrı, yalnız kendi geçmişiyle bakan standart transformer |

---

## Slayt 8: Graph models (ne denedik)

**Tek cümle:** farklı yollarla sektör ağı kurduk ve hepsini aynı çıtayla ölçtük.

### Tablo

Sütunlar: **Network** ağın nasıl kurulduğu, **Model** o ağı kullanan yöntem, **Result** sonuç.

| Satır | Sayı | Ne demek |
|---|---|---|
| Learned from past weeks | up to 0.2% less error, p > 0.1 | Geçen haftalardan öğrenilen ağ, çıtaya en iyi durumda %0,2 ekledi. Anlamlı değil. (49 sektörde Neural Granger %0,18; diğer sürümler sıfır civarı ya da eksi) |
| From the papers | up to 1.0% less error, p > 0.05 | **Bu hücre yanlış** (yukarıdaki tablo). %1,0 yalnız ana testimizin sonucu (12 grup, GNNHAR, p = 0,24). En iyi gerçek graf 49 sektörde %2,6 ekliyor (p < 0,001), bilgisiz full graph ise %3,4. Bazı graflar hatayı artırıyor |
| Same-week links | 35 of 66 links, significant | **Hata sayısı değil.** 12 grubun 66 olası çiftinden 35'i aynı hafta içinde anlamlı biçimde bağlı |
| Sector clusters | up to 0.4% less error, p > 0.1 | Alt sektör grupları, 1 hafta ileride en iyi %0,4 ekledi (p = 0,11) |
| Learned by attention | 3.6–4.1% less error, whole model | iTransformer'ın **tamamının** kazancı (12 grup %3,6; 49 sektör %4,1). Ağın tek başına katkısı **değil** |

"Up to" = o satırdaki modellerin en iyisi.

### Fair test (alttaki 1-2-3)

Bir ağın "işe yarıyor" sayılması için: (1) görülmemiş 2019–26 verisinde HAR + common'ı geçmeli, (2) bu fark p < 0,05 olmalı, (3) gerçek ağ karıştırılmış ağdan iyi olmalı. Hiçbir gerçek graf için üçünün birlikte sağlandığı gösterilemedi (49 sektörde çıtayı geçen graflarda karıştırma testi bu sürüm için yapılmadı ve bilgisiz full graph onlardan iyi). Dikkat tabanlı model ilk ikisini sağladı; üçüncüsü onun için güvenilir biçimde sınanamadı.

---

## Slayt 9: Graph models from the literature

**Tek cümle:** makalelerin graf modelleri HAR'ı geçiyor, ama ağ içermeyen "HAR + common" da hemen hemen aynısını yapıyor.

### Sol grafik: HAR'a göre hata azalması (12 grup)

![Sol grafik](png/s2_vs_har.png)

| Çubuk | Sayı | Ne demek |
|---|---|---|
| HAR + common (kırmızı) | 6.6% | Ağ yok, yalnız ortak oynaklık |
| GHAR · graphical lasso (paper setup) | 7.2% | Makaledeki gibi: ortak oynaklık verilmeden, doğrusal graf modeli |
| GNNHAR (paper setup) | 5.2% | Makaledeki gibi, sinir ağlı sürüm |
| GNNHAR + common | 7.6% | GNNHAR'a ortak oynaklık da verilmiş. Ana testimizdeki model bu |
| GNNHAR · full graph (gri) | 7.1% | Herkes herkese bağlı; "kim kime" bilgisi yok |

Okuma: kırmızı çubuk (ağsız) diğerleriyle aynı boyda. Gri çubuk (bilgisiz ağ) da öyle.

### Sağ grafik: gerçek ağ ve karıştırılmış ağ (referans HAR + common)

![Sağ grafik](png/s2_placebo.png)

- **Dikey eksen:** HAR + common'a göre kazanç (%). Sıfırın üstü iyi, altı kötü.
- **Siyah elmas:** gerçek graf.
- **Gri nokta:** karıştırılmış grafların ortalaması. **Gri çizginin ucu:** karıştırılmışların %95'inin altında kaldığı sınır.
- Elmas çizginin **üstündeyse** gerçek graf karıştırılmışlardan iyi.

| Graf | Sonuç |
|---|---|
| Correlation, Graph. lasso, DY w/o common | Karıştırılmıştan **iyi** (p = 0,01–0,03), ama kazanç yalnız %0,4–0,6 ve HAR + common'a karşı anlamlı değil |
| DY 1 / 4 / 10 wk | Eksi: tahmini bozuyor (yaklaşık %1,5–1,7 daha kötü). Sayılar DY grafının kaç haftalık ufukla kurulduğunu gösterir |
| GNNHAR | Karıştırılmışla aynı (p = 0,62) |

### Alttaki yazılar

| İfade | Ne demek |
|---|---|
| Only the full graph beats HAR + common: 3.4% … 49 sectors (p < 0.001) | Sayı doğru, "only" **yanlış**. 49 sektörde herkesi bağlayan graf çıtayı 3,4% geçiyor ve en iyisi bu. Gerçek graflardan GNNHAR (ortak faktörü çıkarılmış DY, ortak girdisiz) 2,6%, GHAR korelasyon 0,9% geçiyor. Bilgisiz graf daha iyi olduğu için kazanç belirli bağlantılardan değil, ortak oynaklığın esnek bir ortalamasından geliyor |
| MAIN TEST: 1.0% less error, p = 0.24 | Sonuçlara bakmadan önce yazdığımız ana iddia: GNNHAR çıtayı geçecek. %1 iyi çıktı ama şans olabilir |
| SHUFFLED GRAPH: p = 0.62 | Aynı model karıştırılmış graflarla da aynı kazancı alıyor |
| PAPER 1'S GRAPH: 1.5–3.3% worse | Makale 1'in DY grafı, **doğrusal GHAR modelinde** iki panelde de hatayı artırıyor. Sinir ağlı GNNHAR'da aynı grafla bu kötüleşme yok |
| Papers report ~3.6% and ~4% over HAR | Makalelerin kendi veri ve ölçülerinde bildirdikleri kazanç (Makale 1 ülke endeksleri ve ortalama mutlak hata; Makale 2 hisseler ve QLIKE). Birebir karşılaştırma değil, büyüklük fikri verir |

---

## Slayt 10: Same-week links

**Tek cümle:** akraba sektörler aynı hafta birlikte hareket ediyor, ama hangisinin önce başladığı bu veriyle bulunamıyor.

### Grafik

![Aynı hafta](png/s3_pairs.png)

- **Her nokta:** 49 sektörden bir çift.
- **Yatay eksen:** 1985–2012'deki bağ gücü. **Dikey eksen:** 2013–2026'daki bağ gücü.
- **Bağ gücü (partial correlation of shocks):** "shock" oynaklığın geçmişten tahmin edilemeyen kısmı. Piyasanın ve diğer sektörlerin etkisi çıkınca iki sektörün shock'ları ne kadar birlikte hareket ediyor. 0 bağ yok; bu veride 0,2 güçlü sayılır.
- **Kesikli çizgi:** iki dönemde eşit güç. Üstündekiler güçlenmiş, altındakiler zayıflamış.
- **Eksenlere yapışık noktalar:** bağ yalnız bir dönemde var.

| Kırmızı çift | 1985–2012 | 2013–2026 |
|---|---|---|
| Hardware – Chips | 0,19 | 0,12 |
| Steel – Mining | 0,18 | 0,19 |
| Banks – Finance | 0,12 | 0,25 |
| Aerospace – Defense | 0,12 | 0,22 |

### Büyük sayılar

| Sayı | Ne demek |
|---|---|
| **35 of 66** | 12 grupta 66 çiftin 35'i anlamlı biçimde bağlı (1985–2012) |
| **77%** | Çiftlerin haftalık birlikte hareketinin ortalama %77'si **aynı gün** oluyor (günlük veride, 1985–2012, günlük oynaklık yerine mutlak getiri artığı kullanılarak). Aynı gün olan şeyde kimin önce olduğu görünmez. En güçlü çiftlerde pay daha düşük (%41–52), ama orada da iki yön neredeyse eşit |
| LiNGAM, Rigobon: no stable direction | Rigobon 35 bağın hiçbirinde güvenilir yön vermedi. LiNGAM'ın bulduğu yönler verinin iki yarısında tekrarlanmadı |
| **1.3% better (p < 0.001)** | Bir sektörün bu haftaki shock'unu açıklarken, aynı alt gruptaki sektörlerin **aynı haftaki** ortalamasını eklemek hatayı %1,3 azaltıyor (49 sektör, 2019–26). Aynı haftanın bilgisi kullanıldığı için **gelecek tahmini değil**, yapının gerçek olduğunun kanıtı |

---

## Slayt 11: Transformers

**Tek cümle:** üç transformer sürümü de HAR + common'ı geçiyor.

### İki grafik: HAR + common'a göre hata azalması

![1 hafta](png/s4_transformer.png)
![4 hafta](png/s4_transformer_h4.png)

| Model | 12 grup, 1 hafta | 49 sektör, 1 hafta | 12 grup, 4 hafta | 49 sektör, 4 hafta |
|---|---|---|---|---|
| iTransformer | 3,6% | 4,1% | 6,7% | 7,3% |
| Self-only | 3,7% | 2,9% | 6,5% | 5,7% |
| PatchTST | 4,2% | 3,3% | 7,3% | 6,3% |

Bu modeller HAR + common tahmininin **üstüne** kurulu: onun hatasını düzeltmeyi öğreniyorlar.

| İfade | Ne demek |
|---|---|
| 3–4% less error, 6–7% four weeks ahead | Tablonun yuvarlanmış özeti |
| Best single model: … without the HAR base, 49 sectors, 5.1% (8.3%) | HAR + common üstüne değil, tek başına eğitilen iTransformer 49 sektörde en yüksek kazancı veriyor. 12 grupta aynı kurulum anlamlı kazanç vermedi |
| THREE VARIANTS: p < 0.01 / p < 0.05 | Altı karşılaştırmanın hepsi 1 haftada p < 0,01, 4 haftada p < 0,05 |
| 52 WEEKS | Model geçmişte kaç haftaya baksın diye 13, 26 ve 52 denendi; doğrulamada hep 52 seçildi. HAR + common 13 haftaya bakıyor |
| NEXT: SECTOR-AWARE ATTENTION | Modele "hangi sektör olduğu" bilgisi verilecek, böylece belirli çiftleri öğrenebilecek |

> **Söyleme:** "diğer sektörler fayda sağlamıyor" ya da "sağlıyor". Mevcut kurulum bunu güvenilir biçimde sınayamıyor: dikkat mekanizması hangi sektörün hangisi olduğunu bilmiyor ve 1 Aralık'taki yapay veri kontrolünde bilerek konan bir sektör etkisini bulamadı. Kazancın uzun geçmişten mi yoksa modelin doğrusal olmamasından mı geldiği de henüz ayrılmadı.

---

## Slayt 12: Conclusion

**Tek cümle:** sektörler oynaklığı paylaşıyor, ama kararlı bir "sektörden sektöre" kanalı bulamadık.

### Grafik: zaman içinde toplam yayılma (DY, 12 grup)

![Yayılma](png/s5_dy_ads.png)

- **Siyah çizgi (total spillover):** grupların 10 hafta sonrasına ait tahmin belirsizliğinin yüzde kaçı **diğer** gruplardan geliyor. Her nokta son 104 haftadan hesaplanır.
- **Gri çizgi:** herkesi birlikte etkileyen ortak faktör çıkarıldıktan sonra kalan.
- **Basamak gibi sıçramalar:** büyük bir şok 104 haftalık pencereye girince çizgi bir anda yükselir, iki yıl sonra pencereden çıkınca düşer. Ekim 1987'de 37'den 60'a çıkıyor, Ekim 1989'da 36'ya dönüyor; Nisan 2020'de 51'den 72'ye çıkıyor, Nisan 2022'de 55'e iniyor. Yani yüksek değer, o iki yıl boyunca krizin sürdüğü anlamına gelmez.
- **"Spillover" adına dikkat:** bu ölçü aynı haftadaki birlikte hareketi de sayar. Yön göstermez.
- **Pembe şeritler:** ekonominin kötü olduğu haftalar. **ADS** ekonomik faaliyet endeksi: 0 normal, eksi kötü; eşik −1.

| Sayı | Ne demek |
|---|---|
| **65% → 76% (p ≈ 0.02)** | İyi haftalarda yayılma %65, kötü haftalarda %76. 1985–2012 verisinden ayrı bir hesap, grafikten okunmuyor |
| **−0.63** | Siyah çizgi ile ADS arasındaki korelasyon: ekonomi kötüleştikçe yayılma artıyor (betimleyici, anlamlılığı test edilmedi) |
| Without the common factor it stays flat | Gri çizgi yaklaşık %23–33 arasında kalıyor: artış büyük ölçüde ortak şoktan |

### What works

| Sayı | Ne demek |
|---|---|
| **HAR explains 35–44% of test variance** | Yalnız kendi geçmişiyle, test dönemindeki oynaklık değişiminin %35'i (49 sektör) ile %44'ü (12 grup) açıklanıyor. Referans: hep eğitim ortalamasını tahmin etmek |
| **Common volatility: 4–8% less error than HAR** | Ortak oynaklığı eklemenin kazancı (panel ve eğitim ayarına göre 4,0–7,8) |
| **Transformers: 9–11% less error than HAR** | iTransformer, 1 hafta ileri (49 sektör yaklaşık %9, 12 grup %11). Diğer iki sürüm 49 sektörde %7,5–7,9 |

### What we did not find

- **Stable pairwise links:** dönemden döneme tekrar eden "A, B'yi etkiliyor" bağlantısı.
- **Direction of same-week effects:** aynı haftadaki bağın yönü.
- **A crisis-specific network:** yalnız krizlerde ortaya çıkan ayrı bir ağ. Kriz haftası çok az olduğu için "yoktur" da denemiyor.

### Next ve challenges

| İfade | Ne demek |
|---|---|
| Event study | Kaynağı baştan belli olaylar (örneğin bir sektörü vuran bir kriz) sonrası diğer sektörlerin tepkisini ölçmek |
| Long-HAR baseline | HAR'a 26 ve 52 haftalık ortalamalar eklemek; transformer kazancının ne kadarı uzun geçmişten, görmek için |
| News and text features | Fiyatlarda henüz görünmeyen olay bilgisini haber metninden almak |
| Low signal-to-noise | Veride rastlantısal gürültü, sinyale göre çok büyük |
| A dominant common factor | Hareketin büyük kısmı herkeste ortak; ikili etkiler yanında küçük kalıyor |
| Few crises | Krize özel davranışı öğrenecek az örnek |
| Weekly resolution | Etkiler hafta (hatta gün) içinde olup bitiyor |

---

## Olası sorular

**"Makaleler graf modellerinin işe yaradığını söylüyor, sizde neden yaramadı?"**
Onlarda olduğu gibi HAR'ı geçiyorlar. Biz daha güçlü bir çıta (HAR + common) ve karıştırılmış graf testi ekledik.

**"Transformer'lar diğer sektörlerin bilgisini kullanıyor mu?"**
Henüz söyleyemiyoruz. Mevcut kurulumda dikkat mekanizması hangi sektörün hangisi olduğunu bilmiyor; sıradaki işimiz bu.

**"Graf modellerinden hiçbiri çıtayı geçmedi mi?"**
49 sektörde bazıları geçti, ama herkesi bağlayan bilgisiz graf onlardan iyi. Bu yüzden kazancı belirli sektör bağlantılarına bağlamıyoruz.

**"Neden günlük veri değil?"**
Birlikte hareketin çoğu aynı gün içinde oluyor. Yönü görmek için gün içi (dakikalık) veri gerekir.

**"p > 0.05 ne demek, etki yok mu?"**
Etki gösteremedik demek. Küçük bir etki bu veriyle görünmüyor olabilir.
