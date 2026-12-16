# Proje özeti: sektör oynaklığı tahmini

Tarih: 16 Aralık 2026. Dal: `melik-iyilestirme`. Bu dosya projeyi hiç bilmeyen biri için yazıldı.
Ayrıntılı tablolar: `bulgular_melik/oynaklik_anlamlilik_testleri/RAPOR.md`.

## Önce: nasıl okunur

- **Yüzde iyileşme:** bir modelin hatası, karşılaştırılan modelden yüzde kaç az. `+%5` daha iyi, `−%5` daha kötü demektir.
- **HAR:** bir sektörün gelecek oynaklığını yalnız kendi geçmiş ortalamalarından (son 1, 4 ve 13 ya da 52 hafta) tahmin eden basit doğrusal model. "Düz HAR" budur.
- **HAR + ortak:** HAR'a bütün sektörlerin ortalama oynaklığı ve piyasanın oynaklığı eklenmiş hali.
- **1/4/13 ve 1/4/52:** HAR'ın baktığı geçmiş pencereler (hafta). Ekip henüz birini seçmedi, ikisi de ayrı yazılır. İki haftalık veride karşılıkları 1/2/6 ve 1/2/26 dönemdir.
- **Log realized volatility (log RV):** bir dönemdeki günlük getirilerin karelerinden hesaplanan oynaklığın logaritması. Tahmin ettiğimiz sayı budur.
- **MSE:** tahmin hatasının karesinin ortalaması (log ölçekte). Küçük olan iyi.
- **QLIKE:** oynaklık tahmininde kullanılan hata ölçüsü; oynaklığı olduğundan düşük tahmin etmeyi daha ağır cezalandırır. Küçük olan iyi. Bu dosyadaki yüzdeler, aksi yazılmadıkça **haftalık veride QLIKE** içindir.
- **Diebold–Mariano (DM) testi:** iki modelin hata farkının şans olup olmadığını ölçer ve bir p değeri verir.
- **p değeri:** gerçekte fark yokken bu kadar büyük bir fark görme olasılığı. 0,05'ten küçükse "anlamlı" diyoruz.
- **BH (Benjamini–Hochberg):** çok sayıda test yapılınca şans eseri "anlamlı" çıkanları ayıklayan düzeltme. Düzeltilmiş değere **q** denir.
- **Holm:** aynı amaçlı, daha sıkı bir düzeltme. Önceden seçilmiş az sayıda ana test için kullandık.
- **MCS (Model Confidence Set):** "en iyi model bunlardan biri" diyebileceğimiz model kümesi. Kümeden düşen model belirgin biçimde daha kötüdür.

## 1. Proje bir paragrafta

ABD borsasındaki 49 sektörün (Fama–French 49 sınıflaması) gelecek hafta ve gelecek iki haftada ne kadar oynak olacağını tahmin ediyoruz. Asıl soru şu: bir sektörün oynaklığı diğerlerine yayılıyor mu, yani **başka sektörlerin bilgisi tahmini iyileştiriyor mu**, özellikle kriz dönemlerinde? Oynaklık risk ölçüsüdür; daha iyi tahmin, risk yönetimi ve portföy kararı için işe yarar.

## 2. Veri ve kurulum

- **Veri:** Kenneth French veri kütüphanesinden 49 sektörün günlük getirileri. Başlangıç **1 Temmuz 1969** (49 sektörün hepsinin verisi olan ilk gün), bitiş 30 Eylül 2026.
- **Ana yol ham veridir:** getiriler olduğu gibi kullanılır.
- **FF3 ve CAPM** yalnız karşılaştırmadır. FF3, getiriden üç genel piyasa etkisini (piyasa, şirket büyüklüğü, değer) çıkarır; geriye sektöre özgü kısım kalır. CAPM yalnız piyasa etkisini çıkarır.
- **ADS:** Philadelphia Fed'in günlük ekonomi durumu endeksi. Sonradan düzeltilen bir seri olduğu için geleceğin bilgisini taşır (look-ahead); sonuç olarak kullanılmaz.
- **Kriz etiketi:** Alperen'in hazırladığı kriz listesi (`crisis_labels_v0/`, henüz elle doğrulanmadı). Ana modeller ve kriz ağırlıklı loss etiketi **girdi olarak görmez**; etiket eğitimde hangi haftaların ağır sayılacağını belirlemek ve sonuçları kriz / normal / kaynak sektör diye ayırmak için kullanılır. 3.12–3.14'teki NLP denemelerinde (ve 3.20'deki kriz özelliklerinde) ise etiket setinden gelen bilgi girdi olarak kullanıldı.
- **Sabit ayrım (eski test):** eğitim 1969–2012, doğrulama 2013–2018, test 2019–2026. Ayarlar doğrulamada seçilir, test bir kez açılır. Testte 404 hafta, bunun 63'ü kriz haftası.
- **Ufuklar:** haftalık ve iki haftalık. Aylık ufuk 11 Aralık ekip toplantısında çıkarıldı. 1969 başlangıcı aynı toplantıda kararlaştırıldı, 14 Aralık'ta hoca uygun buldu.
- **Genişleyen pencere (yeni test):** her yıl için model, o yıla kadarki bütün veriyle yeniden kurulur ve ertesi yılı tahmin eder (1990'a kadar eğit, 1991'i tahmin et; 1991'e kadar eğit, 1992'yi tahmin et; …). Test 1991–2026: **1865 hafta, 322'si kriz haftası**.

## 3. Denenen her şey

"Kim" satırlarındaki toplantı bilgisi Melik'in toplantı notlarındandır. Kayıt yoksa "kayıtta yok" yazıldı. Sonuç sayıları "1/4/13 / 1/4/52" sırasıyla verilir.

### 3.1 Önceki aşamalar (tarihsel; eski kurulum)

Bunlar çoğunlukla FF3 verisiyle ve 1985 başlangıcıyla yapıldı. Güncel sonuç sayılmaz. Çoğunda düz HAR'a göre yüzde kayıtta yok; karşılaştırma HAR + ortak ile yapılmış.

| Deney | Sonuç | Anlamlı mı |
|---|---|---|
| Getiri tahmini (AR, VAR-Lasso, LSTM) | "Hep sıfır" tahmini pratikte geçilemedi | Hayır |
| Sektör çiftlerini tek tek sınama | Ortak etki kontrol edilince 2352 çiftten 28'i kaldı; testte tekrarlayan 1 | Hayır |
| Neural Granger ve Lasso-VAR (ilişki ağı öğrenen modeller) | Katkı yok, bulunan bağlantılar kararsız | Hayır (p 0,12–0,52) |
| Literatürdeki graf modelleri (GHAR, GNNHAR, STG-Spillover) | Düz HAR'a göre %3–7 iyi; ama HAR + ortak da aynı kazancı veriyor | Belirli bağlantılar için hayır |
| Bütün sektörleri birbirine bağlayan graf ağı (GNNHAR tam graf) | HAR + ortak'a göre +%3,4 | Evet (p<0,001); kazanç belirli bağlantıdan gelmiyor |
| Transformer (iTransformer, PatchTST), FF3 verisi | HAR + ortak'a göre +%3–4 | Evet; ama sektörler arası dikkat kapatılınca kazanç sürüyor |
| Transformer'ın "sektörler arası dikkat" bulgusu | FF3'e özgü çıktı | **Geçersiz sayıldı** |
| Aynı hafta ilişkileri (tahmin değil) | Aynı alt sektör grubu birlikte hareket ediyor (+%1,3); yön belirlenemiyor | Evet (p<0,001) |
| Haber sentimenti (SF Fed endeksi) | 1 hafta için katkı yok; 4 hafta için %1–2 | Ham veride kazanç yok |
| Kendi olay listemiz (144 olay), olay bayrakları | Olay türü bayrakları hatayı %5–6 artırdı; sektör bayrağı değiştirmedi | Hayır (p≥0,19) |

Salih'in graf modeliyle ilgili toplantıda söylenen: "graf tahminde HAR + piyasa'yı geçiyor, ama anlamlı ilişki ağı bulmakta LSTM daha iyi". Kodu ve tahminleri repoda olmadığı için bu sonuç burada doğrulanmadı.

### 3.2 HAR (düz HAR)

- **Ne:** yukarıda tanımlandı.
- **Kim:** literatürdeki standart model. Başarı ölçütünün "düz HAR'ı geçmek" olması: **Salih**, 11 Aralık (gerekçe: HAR + piyasa bazen modelleri de geçiyor).
- **Ölçek:** log RV'nin basit mutlak oynaklıktan iyi olduğu: **Salih**, 11 Aralık.
- **Sonuç:** karşılaştırma tabanı. Haftalık test QLIKE'ı 0,4815 / 0,4659.

### 3.3 HAR + ortak

- **Ne:** HAR + genel piyasa ve sektör ortalaması oynaklığı.
- **Kim:** kimin önerdiği kayıtta yok. Repo kuralı: her modelin geçmesi gereken çıta bu.
- **Sonuç, eski test:** düz HAR'a göre +%10,2 / +%8,5 (q=0,14 / 0,14). Anlamlı değil.
- **Sonuç, genişleyen pencere:** düz HAR'a göre +%5,1 / +%5,2 (q=0,044 / 0,005). Anlamlı.

### 3.4 Lasso

- **Ne:** modele diğer 48 sektörü de ekler; gereksiz olanların katsayısını sıfıra çeker.
- **Kim:** ekip iş bölümünde VAR-Lasso ayrı bir iş olarak var (`docs/is_bolumu.md`); ilk kimin önerdiği kayıtta yok.
- **Sonuç (eski test):** düz HAR'a göre +%5,8 / +%5,2 (q=0,14). HAR + ortak'a göre −%4,9 / −%3,5.
- HAR + ortak'ın üstüne Lasso: düz HAR'a göre +%10,2 / +%8,5; HAR + ortak'a göre %0,0 / %0,0 (ek katsayılar neredeyse hep sıfır).
- **Anlamlı mı:** hayır.

### 3.5 DY (Diebold–Yılmaz ağı)

- **Ne:** "bir sektördeki sürprizin yüzde kaçı diğerinden geliyor" sorusuna dayanan bir ağ. Her sektöre en bağlı komşularının ortalaması eklenir.
- **Kim:** literatürdeki yöntem (incelenen makale 1); ilk kimin önerdiği kayıtta yok.
- **Sonuç (eski test):** düz HAR'a göre +%9,7 / +%8,6 (q=0,14). HAR + ortak'a göre −%0,6 / +%0,2. HAR + ortak + DY: HAR + ortak'a göre −%0,4 / +%0,1.
- **Anlamlı mı:** hayır. Seçilen komşu sayısı çoğunlukla 48 (yani hepsi); DY komşuları pratikte ortak oynaklık gibi çalışıyor.

### 3.6 iTransformer

- **Ne:** her sektörü bir "kelime" gibi işleyen sinir ağı. Son 52 haftaya bakar ve HAR + ortak tahminine küçük bir düzeltme ekler.
- **Kim:** kayıtta yok (Melik'in yürüttüğü iş). Hoca (7 Aralık): yeni fikri en iyi 1–2 modelde denemek yeterli.
- **Sonuç, eski test:** düz HAR'a göre +%11,5 / +%8,7 (q=0,14); HAR + ortak'a göre +%1,5 / +%0,3. Anlamlı değil.
- **Sonuç, genişleyen pencere:** düz HAR'a göre +%6,5 / +%5,9 (q=0,025 / 0,002). HAR + ortak'a göre **+%1,4 (Holm 0,003, anlamlı) / +%0,7 (Holm 0,109, anlamlı değil)**.

### 3.7 PatchTST

- **Ne:** her sektörün geçmişini parçalara bölüp ayrı ayrı işleyen sinir ağı.
- **Kim:** kayıtta yok (Melik'in yürüttüğü iş).
- **Sonuç (eski test):** düz HAR'a göre +%12,5 / +%9,2 (q=0,14); HAR + ortak'a göre +%2,5 / +%0,8 (q=0,37 / 0,53).
- **Anlamlı mı:** bütün testte hayır. Tek anlamlı hücre: normal haftalarda 1/4/13 (HAR + ortak'a göre +%2,2, q=0,002); kriz haftalarıyla eşit sayıda normal haftada bu fark kayboluyor (+%0,6, q=0,97).
- Genişleyen pencerede koşulmadı (çok yavaş: epoch başına yaklaşık 6 saniye; iTransformer 0,4 saniye).

### 3.8 FF3, CAPM ve ADS karşılaştırması

- **Ne:** piyasa etkisini ele almanın yolları: silmek (FF3, CAPM) ya da ek bilgi olarak vermek (ADS sütunu).
- **Kim:** FF3 yerine ADS/VIX/CAPM seçenekleri **Salih** (7 Aralık). Ham veri ana yol, FF3 yalnız ham başarısız olursa: 11 Aralık ekip toplantısı. Silmek yerine bilgi olarak eklemek ve hepsini tek modelde tabloda göstermek: **Burcu Yılmaz** (14 Aralık).
- Tek model iTransformer, haftalık, 1/4/13. FF3 ve CAPM'de hedef farklıdır; mutlak hatalar ham veriyle karşılaştırılmaz, her biri kendi HAR'ına göre okunur.

| Girdi | Kendi düz HAR'ına göre | Kendi HAR + ortak'ına göre | Kriz haftaları (HAR + ortak'a göre) |
|---|---|---|---|
| Ham | +%11,5 (q=0,14) | +%1,5 (q=0,37) | +%3,5 (q=0,26) |
| Ham + ADS | +%12,5 (q=0,12) | +%2,6 (q=0,26) | +%5,9 (q=0,80) |
| FF3 | +%10,3 (q=0,05) | +%3,8 (q<0,001) | −%0,1 (q=0,86) |
| CAPM | +%8,5 (q=0,11) | +%2,5 (q<0,001) | +%0,1 (q=0,88) |

- **Okuma:** FF3 ve CAPM'deki anlamlı kazanç tamamen normal haftalardan geliyor. ADS'nin ham veriye kattığı küçük (+%1,1, p=0,07) ve look-ahead'li. VIX repoda yok, denenmedi.

### 3.9 Kriz ağırlıklı loss

- **Ne:** eğitimde kriz haftasındaki hata W kat ağır sayılır (W = 1, 2, 3, 5; W=1 ağırlıksız). Model kriz olduğunu girdi olarak görmez. W doğrulamada seçilir.
- **Kim:** **Alperen** (7 Aralık), hoca "özgün fikir" dedi. 11 Aralık: yalnız etkilenen sektörlerde ağırlık artırma fikri; denemek **Melik**'in görevi. 14 Aralık hoca: krizi girdi vermek sızıntı riski, loss yaklaşımıyla devam.
- **Seçilen W (eski test):** iTransformer hep 2; PatchTST ve HAR + ortak çoğunlukla 2, bir yerde 3. Eğitimin 2015'te bittiği varyantta doğrusal modeller çoğunlukla 5 seçti.
- **Seçilen W (genişleyen pencere):** yıldan yıla değişiyor, çoğunlukla 2 ya da 5.
- **Sonuç, eski test:** kriz haftalarında aynı modelin ağırlıksız haline göre %0–16 (ortanca %8) daha iyi, normal haftalarda ortanca %1,3 daha kötü. q=0,11–0,52: anlamlı değil. Bütün haftalarda düz HAR'a göre: HAR + ortak (ağırlıklı) +%11,6 / +%9,7.
- **Sonuç, genişleyen pencere (ön kayıtlı ana test):** kriz haftalarında HAR + ortak +%6,2 / +%5,5, iTransformer +%4,0 / +%4,9 (hepsi Holm 0,238): **anlamlı değil**. Kazancın büyüğü 2019 sonrasında (%12–16); 1991–2018'de %1–2.
- 14 Aralık ekip toplantısında da not edildi: ağırlıklı loss beklenen iyileşmeyi vermedi.

### 3.10 Kriz, normal ve eşit uzunluklu pencereler

- **Ne:** sonuçları kriz haftaları, normal haftalar ve kriz sayısı kadar normal hafta ("eşit pencere": her krizden hemen önceki aynı uzunlukta dönem) için ayrı raporlamak.
- **Kim:** **Burcu Yılmaz**, 7 Aralık.
- **Sonuç (eski test, 1/4/13, düz HAR'a göre):**

| Model | Kriz (63 hafta) | Normal (341) | Eşit normal (63) |
|---|---|---|---|
| HAR + ortak | +%29,2 (q=0,12) | +%0,6 (q=0,63) | −%0,4 (q=0,88) |
| iTransformer | +%31,6 (q=0,12) | +%1,3 (q=0,56) | −%1,4 (q=0,88) |
| PatchTST | +%31,7 (q=0,12) | +%2,7 (q=0,09) | +%0,2 (q=0,88) |

- **Okuma:** ortak oynaklık bilgisi en çok krizde işe yarıyor. Yüzdeler büyük ama 63 hafta anlamlılık için az.
- **Genişleyen pencerede** (322 kriz haftası, düz HAR'a göre): HAR + ortak +%16,0 / +%14,0 (q=0,059 / 0,039), iTransformer +%18,5 / +%14,8 (q=0,059 / 0,039), ağırlıklı iTransformer +%21,7 / +%19,0 (q=0,059 / 0,039). Yani 1/4/52'de anlamlı, 1/4/13'te sınırda.

### 3.11 Kaynak sektör analizi

- **Ne:** bir kriz belli bir sektörden başladıysa (petrol, banka, yazılım) hatayı yalnız o sektörde ölçmek.
- **Kim:** **Burcu Yılmaz** (14 Aralık): başarı krizin vurduğu sektörde de ölçülmeli.
- **Sınır:** etiketlerde "etkilenen sektörler" listesi yok, yalnız kaynak sektör var.
- **Sonuç (1/4/13, iTransformer):**

| Kriz ve sektör | Hafta | Düz HAR'a göre | HAR + ortak'a göre |
|---|---|---|---|
| Rusya–Ukrayna enerji şoku, petrol | 27 | +%23,0 (q=0,045) | +%7,2 (q=0,61) |
| Aynısı, iki haftalık | 13 | +%31,9 (q=0,047) | +%21,7 (q=0,11) |
| 2023 bölgesel banka krizi, bankalar | 9 | +%12,6 (q=0,14) | +%16,9 (q=0,19) |

- **Okuma:** petrol sektöründe düz HAR'a göre anlamlı, ama HAR + ortak'a göre değil. Krizler arası düzeltme yapılmadı; 8 haftadan kısa krizlerde test verilemiyor.

### 3.11a NLP denemelerinde metin nereden geldi

3.12–3.14 için ortak bilgi (kod: `16_genisletme.py`).

- **Kaynak (sözlük ve embedding):** `crisis_labels_v0` olay listesindeki kapsam içi ve tarihi netleşmiş **152 olay** (listede 166 olay var, 155'i kapsam içi). **Haber metni yok**; her olayın yalnız adı, türü ve kaynak sektörü var.
- **Haftalık metin:** o hafta aktif olayların cümlesi: `Events: <ad> (<tür>; origin: <sektör>); ….` Aktif olay yoksa `No major event this week.` yazılır.
- **K (aktiflik penceresi):** bir olay, tarihinin düştüğü haftadan başlayarak K hafta "aktif" sayılır. İki haftalık veride K'nın yarısı dönem kullanılır (en az 1). K doğrulamada seçilir.
- **Olaysız haftaların oranı** (haftalık veri, bütün dönem): K=1'de %95, K=4'te %83, K=13'te %58. Test döneminde (2019–2026) daha düşük: %88, %63, %19.
- **Sözlük:** Loughran–McDonald finans sözlüğünden 5 kategori (olumsuz, olumlu, belirsizlik, davacı, kısıtlayıcı). Yalnız **olay adındaki** kelimeler sayılır (tür ve sektör sayılmaz). Aktif olayların sayıları toplanıp log1p alınır (log(1 + sayı)): **5 sütun**. Sayım çok seyrek: 152 adın 98'inde sözlükten hiç kelime yok; toplamda olumsuz 47, davacı 4, olumlu 3, belirsizlik 1, kısıtlayıcı 0 kelime.
  - K adayları 1, 4, 13. Ağırlıksız modelde seçilen: haftalık 1 (1/4/13) ve 13 (1/4/52); iki haftalıkta 1.
- **Embedding:** haftalık metin `all-MiniLM-L6-v2` modeliyle sayı vektörüne çevrilir. PCA (vektörü az sayıda sütuna özetleme yöntemi) **yalnız eğitim döneminde** kurulur; k = 4 ya da 8 bileşen alınır ve her sütun eğitimdeki standart sapmasına bölünür (standartlaştırma).
  - K adayları 1, 4, 13. Ağırlıksız modelde seçilen: haftalık K=1, k=8; iki haftalık K=1, k=4.
- **Bayrak:** kaynağı olay listesi değil, etiketlerdeki **30 kriz aralığı**. **8 kriz türü** için 8 adet 0/1 sütun; yalnız başlangıç tarihi kullanılır, bitiş tarihi kullanılmaz.
  - K adayları 4, 13, 26. Ağırlıksız modelde seçilen: 4 (yalnız 2 haftalık 1/2/26'da 26).
- Üç ek de HAR + ortak'a bütün sektörlerde ortak katsayıyla eklenir; iTransformer'a ek sütun olarak verilir.

### 3.12 Kriz türü bayrağı

- **Ne:** modele "şu türde bir kriz yakın zamanda başladı" diye 0/1 sütun eklemek (8 tür). Yalnız başlangıç tarihi kullanılır.
- **Kim:** **Burcu Yılmaz** (14 Aralık; 7 Aralık'ta 0/1 anahtar kelime boyutu olarak da geçti).
- **Sonuç:** HAR + ortak + bayrak, düz HAR'a göre +%6,6 / +%3,6; HAR + ortak'a göre **−%4,0 / −%5,3** (krizde −%16 / −%22). iTransformer + bayrak: düz HAR'a göre +%12,8 / +%8,8; HAR + ortak'a göre +%2,9 / +%0,4 (q=0,24 / 0,70).
- **Anlamlı mı:** hayır. Kaydırılmış sahte bayrağı (plasebo) geçmiyor.

### 3.13 Sözlük

- **Ne:** olay adlarındaki olumsuz, belirsizlik gibi kelimeleri sayan finans sözlüğü (Loughran–McDonald, 5 kategori).
- **Kim:** sentiment Melik'in NLP görevi (7 Aralık). 11 Aralık: sentiment sözlükleri kriz metninde zayıf bulundu. 5 kategori seçimi uygulayanındır.
- **Sonuç:** HAR + ortak + sözlük, düz HAR'a göre +%10,0 / +%7,0; HAR + ortak'a göre −%0,2 / −%1,6. iTransformer + sözlük: düz HAR'a göre +%12,8 / +%8,8 (q=0,18).
- **Anlamlı mı:** hayır.

### 3.14 Embedding

- **Ne:** o dönemdeki olay metnini bir sayı vektörüne çevirip (cümle embedding'i) modele eklemek.
- **Kim:** **Burcu Yılmaz** (7 Aralık, ana NLP önerisi). 14 Aralık: Melik embedding'leri yeniden yapacak.
- **Sonuç (ham veri, Alperen'in olay listesi):** HAR + ortak + embedding, düz HAR'a göre +%9,2 / +%7,5; HAR + ortak'a göre −%1,2 / −%1,1. iTransformer + embedding: düz HAR'a göre +%12,5 / +%8,6 (q=0,18).
- **Anlamlı mı:** hayır. Daha önce FF3'te görülen kriz kazancı **geçersiz sayıldı** (ham veride ve Alperen'in etiketiyle yok).

### 3.15 Genişleyen pencere testi

- **Ne:** bölüm 2'deki yeni test. Amaç: kriz haftası sayısını artırmak (63'ten 322'ye).
- **Kim:** **Melik**, 16 Aralık.
- **Sonuç:** güven aralıkları daraldı ve bazı küçük farklar anlamlı hale geldi (bkz. 3.3, 3.6, 3.9, 3.16). Düz HAR'a göre yüzdeler eski testten küçük (yaklaşık %5–6, eskisinde %9–14). Bunun bir nedeni ortak oynaklığın katkısının 2019–2026'da bütün döneme göre daha büyük olması.
- **Sınır:** 1991–2018 daha önce test olarak kullanılmadı, ama modelin yapısı 2013–2018 verisine bakılarak seçilmişti.

### 3.16 Panel DM ve MCS

- **Ne:** sonuçlar görülmeden 4 ana karşılaştırma yazılıp commit edildi. Her hafta 49 sektörün hatası ortalanıp DM testi yapıldı (panel DM), Holm düzeltmesi uygulandı, ayrıca MCS hesaplandı.
- **Kim:** **Melik**, 16 Aralık.
- **Sonuç (genişleyen pencere, haftalık, QLIKE):**

| No | Soru | 1/4/13 | 1/4/52 |
|---|---|---|---|
| K1 | iTransformer, HAR + ortak'tan iyi mi? | **Evet** +%1,4 (Holm 0,003) | Hayır +%0,7 (0,109) |
| K2 | Kriz ağırlığı HAR + ortak'ın kriz hatasını azaltıyor mu? | Hayır +%6,2 (0,238) | Hayır +%5,5 (0,238) |
| K3 | Kriz ağırlığı iTransformer'ın kriz hatasını azaltıyor mu? | Hayır +%4,0 (0,238) | Hayır +%4,9 (0,238) |
| K4 | İkisinin eşit ortalaması HAR + ortak'tan iyi mi? | **Evet** +%1,1 (<0,001) | **Evet** +%0,7 (<0,001) |

- **MCS:** bütün haftalarda HAR + ortak hâlâ "en iyiler" kümesinde. Yani DM'de anlamlı olan fark, MCS'ye göre HAR + ortak'ı elemeye yetmiyor. Normal haftalarda yalnız iTransformer ve ortalama kümede kalıyor.

### 3.17 Tahmin birleştirme

- **Ne:** iki modelin tahminini ortalamak.
- **Kim:** **Melik**, 16 Aralık.
- **Eşit ağırlıklı ortalama (HAR + ortak ve iTransformer):** düz HAR'a göre +%6,2 / +%5,8 (q=0,025 / 0,002); HAR + ortak'a göre +%1,1 / +%0,7 (Holm <0,001). Anlamlı.
- **Ağırlığı doğrulamada seçilen ortalama:** iki modele verilen ağırlık her yıl doğrulamada seçilir. Seçim neredeyse her yıl bütün ağırlığı iTransformer'a verdi (haftalık 1/4/13'te 36 yılın 34'ünde), yani pratikte iTransformer'ın kendisi oldu. Düz HAR'a göre +%6,5 / +%5,9 (q=0,025 / 0,002); HAR + ortak'a göre +%1,4 / +%0,7. Eşit ortalamadan daha sağlam değil.

### 3.18 Sektöre özel kriz ağırlığı

- **Ne:** kriz ağırlığı bütün sektörlere değil, yalnız o krizin vurduğu sektörlere verilir. Etiketlerde bu liste yok; kaynak sektör ile o krize bağlı olayların sektörleri alındı. Kaynağı "piyasa" olan krizde 49 sektörün hepsi.
- **Kim:** fikir 11 Aralık ekip toplantısı; uygulayan **Melik**, 16 Aralık.
- **Sonuç (kriz haftaları, aynı modelin ağırlıksız haline göre):** HAR + ortak'ta sektör ağırlığı +%3,6 / +%3,0, bütün sektörlere ağırlık +%6,2 / +%5,5. iTransformer'da +%0,5 / +%1,1'e karşı +%4,0 / +%4,9 (W=1 de aday iken).
- **Okuma:** dar ağırlık daha iyi değil. Kriz haftalarında, hedeflediği sektörlerde bile, bütün sektörlere ağırlık vermekten zayıf. Normal haftalarda bedeli biraz daha az. Bütün haftalarda ikisi neredeyse aynı.
- **Anlamlı mı:** hayır (haftalık).

### 3.19 QLIKE ile eğitim

- **Ne:** ağı ve tabanını MSE yerine QLIKE hatasını küçültecek şekilde eğitmek.
- **Kim:** **Melik**, 16 Aralık.
- **Sonuç:** aynı modelin MSE ile eğitilmiş haline göre bütün haftalarda −%0,3 ile +%0,1 (haftalık). Krizde yön olumlu (+%0,7 – 2,3), anlamlı değil. MSE ölçüsünde biraz daha kötü. Düz HAR'a göre: iTransformer (QLIKE) +%6,2 / +%5,7 (q=0,044 / 0,008).
- **Anlamlı mı:** QLIKE ile eğitmenin kendisi anlamlı bir kazanç getirmiyor.

### 3.20 Kriz özellikleri

- **Ne:** modele o hafta bilinen basit bilgiler eklemek: yakın zamanda başlayan krizin türü (0/1) ve "krizin kaçıncı haftası". Bitiş tarihi kullanılmaz; sızıntı testi yazıldı.
- **Kim:** **Melik**, 16 Aralık (14 Aralık'taki hoca önerisinin devamı).
- **Sonuç:** HAR + ortak'a göre −%0,1 / −%0,8 (bütün haftalar); krizde +%1,6 / −%1,1. Sahte (bir yıl kaydırılmış) özellikten anlamlı farkı yok.
- **Anlamlı mı:** hayır.

## 4. Özet tablo

Haftalık, QLIKE, bütün test haftaları, **düz HAR'a göre** yüzde iyileşme. Parantezde q (düzeltilmiş p). "Anlamlı" sütunu q<0,05 demektir.

### 4.1 Genişleyen pencere (1991–2026, 1865 hafta)

Bu tablodaki q değerleri sonuçlar görüldükten sonra hesaplandı (keşif). Ön kayıtlı testler HAR + ortak'a karşıdır (bölüm 3.16).

| Yöntem | 1/4/13 | 1/4/52 | Anlamlı |
|---|---|---|---|
| iTransformer | +%6,5 (0,025) | +%5,9 (0,002) | Evet |
| Seçilmiş ağırlıklı ortalama | +%6,5 (0,025) | +%5,9 (0,002) | Evet |
| Eşit ortalama, kriz ağırlıklı | +%6,3 (0,049) | +%5,9 (0,013) | Evet |
| iTransformer, QLIKE eğitimi | +%6,2 (0,044) | +%5,7 (0,008) | Evet |
| Eşit ortalama | +%6,2 (0,025) | +%5,8 (0,002) | Evet |
| iTransformer, kriz ağırlıklı | +%6,0 (0,049) | +%5,7 (0,013) | Evet |
| Seçilmiş ağırlıklı ortalama, kriz ağırlıklı | +%6,0 (0,049) | +%5,7 (0,013) | Evet |
| HAR + ortak, kriz ağırlıklı | +%5,7 (0,049) | +%5,2 (0,020) | Evet |
| HAR + ortak, sektöre özel ağırlık | +%5,4 (0,049) | +%5,2 (0,013) | Evet |
| iTransformer, sektöre özel ağırlık | +%5,3 (0,049) | +%5,6 (0,010) | Evet |
| HAR + ortak, QLIKE eğitimi | +%5,3 (0,049) | +%5,3 (0,013) | Evet |
| HAR + ortak | +%5,1 (0,044) | +%5,2 (0,005) | Evet |
| HAR + ortak + kriz özellikleri | +%5,1 (0,049) | +%4,5 (0,008) | Evet |
| iTransformer, QLIKE eğitimi, kriz ağırlıklı | +%4,8 (0,083) | +%4,8 (0,032) | Yalnız 1/4/52 |
| HAR + ortak, QLIKE eğitimi, kriz ağırlıklı | +%4,4 (0,091) | +%4,2 (0,053) | Hayır |
| HAR, kriz ağırlıklı | +%1,0 (0,27) | +%0,2 (0,45) | Hayır |
| HAR, sektöre özel ağırlık | +%0,4 (0,32) | −%0,1 (0,54) | Hayır |

Buradaki "Anlamlı" düz HAR'a göredir; kazancın çoğu ortak oynaklıktan gelir. Bir yöntemin HAR + ortak'a bir şey ekleyip eklemediği için bölüm 3'e bakın.

### 4.2 Eski test (2019–2026, 404 hafta)

| Yöntem | 1/4/13 | 1/4/52 | Anlamlı |
|---|---|---|---|
| PatchTST, kriz ağırlıklı | +%14,1 (0,14) | +%10,5 (0,14) | Hayır |
| iTransformer + bayrak | +%12,8 (0,18) | +%8,8 (0,18) | Hayır |
| iTransformer + sözlük | +%12,8 (0,18) | +%8,8 (0,18) | Hayır |
| PatchTST | +%12,5 (0,14) | +%9,2 (0,14) | Hayır |
| iTransformer, kriz ağırlıklı | +%12,5 (0,14) | +%9,8 (0,14) | Hayır |
| iTransformer + embedding | +%12,5 (0,18) | +%8,6 (0,18) | Hayır |
| iTransformer + ADS (look-ahead'li) | +%12,5 (0,12) | koşulmadı | Hayır |
| HAR + ortak, kriz ağırlıklı | +%11,6 (0,14) | +%9,7 (0,14) | Hayır |
| iTransformer | +%11,5 (0,14) | +%8,7 (0,14) | Hayır |
| HAR + ortak | +%10,2 (0,14) | +%8,5 (0,14) | Hayır |
| HAR + ortak + Lasso | +%10,2 (0,14) | +%8,5 (0,14) | Hayır |
| HAR + ortak + sözlük | +%10,0 (0,18) | +%7,0 (0,18) | Hayır |
| HAR + ortak + DY | +%9,9 (0,14) | +%8,6 (0,14) | Hayır |
| HAR + DY | +%9,7 (0,14) | +%8,6 (0,14) | Hayır |
| HAR + ortak + embedding | +%9,2 (0,18) | +%7,5 (0,18) | Hayır |
| HAR + ortak + bayrak | +%6,6 (0,18) | +%3,6 (0,18) | Hayır |
| HAR + Lasso | +%5,8 (0,14) | +%5,2 (0,14) | Hayır |
| HAR, kriz ağırlıklı | +%2,4 (0,17) | +%1,7 (0,19) | Hayır |

İki tablo farklı test dönemleridir; yüzdeler birbiriyle doğrudan karşılaştırılmaz.

İki haftalık veride, genişleyen pencerede düz HAR'a göre en yüksek yüzdeler: 1/2/6'da kriz ağırlıklı iTransformer +%8,0 (q=0,13, anlamlı değil), 1/2/26'da eşit ortalama +%6,7 (q=0,023).

## 5. Ne işe yaradı, ne yaramadı, neden

"Neden" satırları en olası açıklamalardır, ayrıca sınanmış değildir.

**İşe yarayanlar**

- **Ortak oynaklık bilgisi.** Kazancın büyük kısmı bundan: düz HAR'a göre %6,5'lik en iyi sonucun %5,1'ini HAR + ortak tek başına veriyor. Neden: sektörler aynı piyasa şoklarını birlikte yaşıyor.
- **Sinir ağının küçük düzeltmesi.** HAR + ortak'ın üstüne %0,7–1,4. Neden: uzun geçmişteki doğrusal olmayan örüntü.
- **Basit ortalama.** İki HAR gecikmesinde de anlamlı. Neden: iki modelin hataları kısmen birbirini götürüyor.

**İşe yaramayanlar**

- **Belirli sektör bağlantıları** (Lasso, DY, graf). Ortak oynaklık bilindikten sonra ek bilgi yok.
- **Kriz ağırlığı** (anlamlılık açısından). Krizde yön olumlu, normal haftalarda bedeli var; bağımsız kriz sayısı az (19 kriz bloğu).
- **Sektöre özel ağırlık, QLIKE ile eğitim.** Bütün sektörlere ağırlık veren ve MSE ile eğitilen hallerine üstünlük yok.
- **Metin ve kriz bayrakları.** Haftaların çoğunda olay yok; eğitimde az sayıda kriz var; öğrenilen tür etkisi yeni krizlere taşınmıyor. Metin yalnız olay adı, türü ve kaynak sektörü (sözlükte yalnız adı) olduğu için embedding ve sözlük pratikte kriz türü bayrağının dolaylı halidir; bu yüzden bayrakla benzer sonuç vermesi beklenir.

## 6. Toplantıda söylenecek 5 cümle

1. "Testi 1991–2026'ya genişlettik: 404 yerine 1865 hafta, 63 yerine 322 kriz haftası."
2. "Bu testte ortak oynaklığı kullanan modeller düz HAR'dan yaklaşık %5–6,5 daha az hata yapıyor ve fark anlamlı; bu karşılaştırmayı sonradan hesapladık."
3. "Önceden yazdığımız ana testlerde, HAR + ortak ile iTransformer'ın ortalaması HAR + ortak'ı iki gecikmede de anlamlı geçiyor; fark küçük, %0,7–1,1."
4. "Kriz ağırlıklı loss kriz haftalarında %4–6 iyileşme gösteriyor ama anlamlı değil; büyük kazanç yalnız 2019 sonrasında."
5. "Belirli sektörler arası etki, sözlük, embedding ve kriz bayrağı ek katkı göstermedi; sektöre özel ağırlık ve QLIKE eğitimi de kazanç getirmedi."

## 7. Açık konular ve kimde

| Konu | Kimde |
|---|---|
| Ağırlıklı loss'un nasıl uygulandığını ekibe anlatmak (14 Aralık görevi) | Melik |
| Embedding'leri yeniden yapmak: ham veride Alperen'in olay listesiyle yapıldı, kazanç yok; başka bir yol istenirse | Melik |
| Graf modelinde önce ağırlıksız iyileştirme, sonra ağırlıklı loss; kodu repoya koymak | Salih |
| Ağırlıklandırma yöntemlerini araştırmak | Alperen |
| Kriz etiketlerini doğrulamak (v0), etkilenen sektör listesi eklemek | Alperen (etiketler onun; liste için ayrıca karar kaydı yok) |
| HAR gecikmesi: 1/4/13 mü 1/4/52 mi | Ekip |
| Teknoloji krizlerinin az temsil edildiğini tartışma bölümüne kısıt olarak yazmak (hoca, 14 Aralık) | Ekip |
| Hoca: "p sınırdaysa ve test iyileşiyorsa sorun değil" sözünün tezde nasıl kullanılacağı | Ekip |
| NLP girdilerinde sızıntı riski: olay adı ve türü sonradan kondu. Daha anlamlı bir NLP denemesi için o tarihte yayımlanmış gerçek haber metni gerekir | Ekip |
| VIX verisi (repoda yok) | Sahibi kayıtta yok |
| `melik-anlamlilik` (HANDOFF.md) ve `melik-iyilestirme` dallarını birleştirip `main`'e PR açmak; hiçbiri push edilmedi | Melik |
