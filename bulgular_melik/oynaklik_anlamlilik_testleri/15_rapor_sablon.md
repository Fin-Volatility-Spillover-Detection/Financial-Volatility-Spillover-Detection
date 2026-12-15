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

{{KAYIP}}

#### Haftalık, HAR 1/4/13

QLIKE:

{{ANA:haftalik:A}}

MSE'nin aynısı `out/15_ozet.md` ve `out/15_rapor_tablolari.md`'de. Bütün testte MSE ile QLIKE aynı yönü gösteriyor; PatchTST ağırlıksız MSE'de
%1,6 (p = 0,01, q = 0,10) en güçlü iz.

#### Haftalık, HAR 1/4/52

{{ANA:haftalik:B}}

#### 2 haftalık, HAR 1/2/6

{{ANA:2haftalik:A}}

#### 2 haftalık, HAR 1/2/26

{{ANA:2haftalik:B}}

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

{{FF3:haftalik:A}}

#### Haftalık, HAR 1/4/52 (PatchTST)

{{FF3:haftalik:B}}

#### 2 haftalık, HAR 1/2/6 (iTransformer)

{{FF3:2haftalik:A}}

#### 2 haftalık, HAR 1/2/26 (iTransformer)

{{FF3:2haftalik:B}}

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

{{KRIZ:haftalik}}

2 haftalık, 1/2/6:

{{KRIZ:2haftalik}}

Okuma: büyük iki blok olan CR49 ve CR50'de (27'şer hafta) derin modellerin HAR + ortak'a göre farkı sıfıra yakın (−2,4 ile +1,4). Görünürde güçlü iki
satır küçük örneklemlere dayanıyor: CR52 banka krizi, Banks sütununda iTransformer %16,9 (haftalık, 9 hafta, GA [−8,1, +41,9], q = 0,18) ve CR50,
Oil sütununda 2 haftalıkta iTransformer %21,7 (13 dönem, p = 0,03, q = 0,11). İkisi de krizin kaynak sektöründe, ama düzeltmeden sonra anlamlı değil ve
kaynak sektörü seçimi sonuçtan önce belirlendiği için (Alperen'in alanı) yön tutarlı, kanıt değil. CR52 satırındaki PatchTST'nin dar GA'sı (n = 9, haftalık HAC)
güvenilir sayılmamalı. Ayrıca 33–63 haftalık kriz örneklerinde bloklar arası bağımlılık HAC gecikme 4 ile kısmen yakalanıyor.

### 15.6 2015 varyantı

Eğitim ≤ 2015-12-31, doğrulama 2016–2018, test aynı. **Bu varyantın tanımı bir varsayımdır** (eğitim 2015'te bitiyor; doğrulama 2016'dan 2018 sonuna);
istenen başka bir doğrulama aralığı varsa yeniden koşulur. Ana sonuç 2012'dir. Hiperparametre ve W bu varyantta ayrıca (2016–2018 doğrulamasında) seçildi.

{{V2015}}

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

{{BURCU}}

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

{{ADIM5:haftalik:A}}

#### Haftalık, HAR 1/4/52

{{ADIM5:haftalik:B}}

#### 2 haftalık, HAR 1/2/6

{{ADIM5:2haftalik:A}}

#### 2 haftalık, HAR 1/2/26

{{ADIM5:2haftalik:B}}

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
