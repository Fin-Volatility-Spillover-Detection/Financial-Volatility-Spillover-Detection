# Sektörler Arası Oynaklık Yayılması: Graf Tabanlı Çalışmaların Kapsamlı Raporu

> Hazırlanma: 29 Kasım 2026 · Kapsam: 28–29 Kasım 2026 arasındaki bütün graf ve transformer çalışmaları (`bulgular_melik/`).
> Bu rapor keşif amaçlı analizleri tek yerde toplar. Ekibin kesinleşmiş kararı değildir; `BASLANGIC.md` güncellenmedi.
> Her bölümün sonunda, ayrıntıların ve kodun bulunduğu klasör verilmiştir.

---

## İçindekiler

1. [Özet](#1-özet)
2. [Soru ve neden graf](#2-soru-ve-neden-graf)
3. [Veri, hedef ve kurallar](#3-veri-hedef-ve-kurallar)
4. [Değerlendirme çerçevesi](#4-değerlendirme-çerçevesi)
5. [Denenen graf kurma yöntemleri](#5-denenen-graf-kurma-yöntemleri)
6. [Denenen modeller](#6-denenen-modeller)
7. [Sonuçlar](#7-sonuçlar)
   - 7.1 [Getiriden oynaklığa](#71-getiriden-oynaklığa)
   - 7.2 [Neural Granger, Lasso-VAR ve Diebold–Yılmaz](#72-neural-granger-lasso-var-ve-dieboldyılmaz)
   - 7.3 [Ekonomik rejimlere göre yayılma (ADS)](#73-ekonomik-rejimlere-göre-yayılma-ads)
   - 7.4 [Makalelerden alınan graf modelleri: GHAR, GNNHAR, STG-Spillover](#74-makalelerden-alınan-graf-modelleri-ghar-gnnhar-stg-spillover)
   - 7.5 [Aynı hafta içindeki yayılma: kısmi korelasyon, LiNGAM, Rigobon, GNN](#75-aynı-hafta-içindeki-yayılma-kısmi-korelasyon-lingam-rigobon-gnn)
   - 7.6 [Sektör kümeleri (blok) grafı](#76-sektör-kümeleri-blok-grafı)
   - 7.7 [Günlük veri ön kontrolü](#77-günlük-veri-ön-kontrolü)
   - 7.8 [Transformer modelleri: iTransformer ve PatchTST](#78-transformer-modelleri-itransformer-ve-patchtst)
8. [Bütün sonuçlar tek tabloda](#8-bütün-sonuçlar-tek-tabloda)
9. [Literatürle karşılaştırma](#9-literatürle-karşılaştırma)
10. [Bulgular: ne öğrendik?](#10-bulgular-ne-öğrendik)
11. [Problemin zorlukları](#11-problemin-zorlukları)
12. [Sonraki adımlar](#12-sonraki-adımlar)
13. [Dosya dizini](#13-dosya-dizini)
14. [Kaynaklar](#14-kaynaklar)

---

## 1. Özet

**Soru:** 49 ABD sektöründen hangisi, hangisindeki hareketi ne kadar etkiliyor?

**Yaklaşım:**
- Haftalık sektöre özgü getiride (FF3 artıkları) tahmin edilebilir bir sinyal bulunmadı. Bu yüzden hedef sektöre özgü **oynaklık** olarak değiştirildi.
- Bu hedef üzerinde 10 farklı graf kurma yöntemi ve 6 graf/ağ modeli denendi. Her sonuç aynı sınavlardan geçirildi:
  - "HAR + ortak oynaklık" çıtası,
  - tek seferlik test dönemi,
  - Diebold–Mariano testi,
  - düğüm isimleri karıştırılmış plasebo graflar,
  - bilgisiz "tam graf",
  - zaman içinde kararlılık.

**Ana sonuçlar:**

1. **Oynaklık güçlü biçimde tahmin edilebiliyor.** Sektörün kendi geçmişi (HAR), test döneminde varyansın %35–44'ünü açıklıyor.
2. **Literatürdeki graf modellerinin kazancını yeniden ürettik.** Graf modelleri HAR'a göre test hatasını %3–7 azaltıyor. Bu, makalelerdeki düzeyle aynı.
3. **Bu kazancın kaynağı ortak oynaklık.** Bütün sektörleri birlikte vuran ortak oynaklık, HAR'a tek başına eklendiğinde aynı büyüklükte kazanç veriyor. Ortak oynaklık hesaba katıldıktan sonra belirli "j → i" bağlantıları:
   - tahmine anlamlı bir katkı sağlamıyor,
   - sahte graflardan ayırt edilemiyor,
   - zaman içinde kararlı değil.
4. **İşe yarayan parçalar:**
   - Ortak oynaklığın doğrusal olmayan modellenmesi (tam graflı GNNHAR): 49 sektörde çıtaya göre **−%3,4** hata, p < 0,001.
   - Ekonomi kötüleştiğinde yayılmanın belirgin artması (DY, plasebo p ≈ 0,02).
   - Aynı alt sektördeki sektörlerin aynı hafta birlikte hareket etmesi: çıtaya göre **−%1,3** hata, p < 0,001.
5. **Yön** (kimin kimi etkilediği) haftalık veriyle belirlenemiyor. İki farklı yöntem (LiNGAM, Rigobon) denendi, ikisi de tutarlı bir yön vermedi.
6. **Transformer'lar M2 çıtasını anlamlı biçimde geçen ilk model ailesi:** 1 hafta için %3–5, 4 hafta için %6–8. Ama kazanç sektörler arası dikkatten değil, sektörün kendi 52 haftalık geçmişinin doğrusal olmayan modellenmesinden geliyor. iTransformer'ın dikkat ağırlıkları neredeyse eşit, yani yine ortak faktör.

---

## 2. Soru ve neden graf

Projenin sorusu doğası gereği bir **graf sorusu**:
- **Düğümler** sektörler.
- **Kenarlar** sektörler arası etkiler: j → i, "j'deki hareket i'yi etkiliyor".
- **Kenar ağırlığı** etkinin gücü.

Çıktı 49 × 49'luk bir tablo, yani yönlü ve ağırlıklı bir graf. Graf çalışmalarının üç amacı vardı:

1. **Grafı veriden öğrenmek:** Neural Granger, Lasso-VAR, LiNGAM.
2. **Hazır bir grafı tahmin modeline vermek:** GHAR, GNNHAR, DCRNN.
3. **Grafın gerçekten bilgi taşıyıp taşımadığını sınamak:** plasebo, tam graf, kararlılık.

Model seçiminin gerekçeleri: `01_graf_modelleri_genel_bakis.md`.

---

## 3. Veri, hedef ve kurallar

| Konu | Karar |
|---|---|
| Kaynak | Kenneth French Data Library: 49 sektör, değer ağırlıklı, günlük; Fama–French 3 faktör |
| Piyasa etkisinin ayıklanması | Kayan pencereli FF3 regresyonu, artıklar (yalnızca geçmiş verilerle) |
| Hedef | Haftalık sektöre özgü **log oynaklık**: `log(RV / n_gun × 5)`. RV, günlük FF3 artıklarının hafta içi kareleri toplamı. Kısa haftalar düzeltildi |
| Paneller | **49 sektör** ve **12 ekonomik grup** (elle kurulmuş, GICS benzeri; tablo `12_plan_blok_graf.md`'de) |
| Ortak oynaklık | 49 sektörün ortalama log oynaklığı + piyasanın (Mkt-RF) log oynaklığı |
| Ayrım | Eğitim 1985–2012 (1.461 hafta) · Doğrulama 2013–2018 · Test 2019–2026 (404 hafta) |
| Kurallar | Katsayılar yalnızca eğitimden. Ayar seçimi ve erken durdurma yalnızca doğrulamada. Test bir kez. Geleceğe bakma yok |
| Ek veri | ADS iş koşulları endeksi (Philadelphia Fed), **yalnızca haftaları etiketlemek için**, model girdisi değil |

**Önceden kayıtlı planlar.** Son üç analiz için hipotezler ve karar kuralları sonuçlara bakmadan önce yazıldı:
- `07_plan_graf_har_modelleri.md`,
- `10_plan_ayni_hafta_yayilma.md`,
- `12_plan_blok_graf.md`.

Sonradan yapılan her değişiklik bu dosyaların değişiklik kayıtlarında.

---

## 4. Değerlendirme çerçevesi

### 4.1 Çıtalar

| Kod | Model | Neden |
|---|---|---|
| Zero / M0 | Sıfır (getiri) ya da eğitim ortalaması (oynaklık) | En basit referans. Oynaklıkta anlamlı değil, çünkü oynaklık kendi geçmişiyle çok ilişkili |
| **M1 = HAR** | Sektörün kendi son 1, 4 ve 13 haftalık ortalama oynaklığı (Corsi 2009) | Makalelerin referansı |
| **M2 = HAR + ortak oynaklık** | M1 + ortak oynaklığın 1, 4 ve 13 haftalık ortalaması | **Bizim asıl çıtamız.** Bir grafın "yayılma" bilgisi taşıdığını söylemek için bu çıtayı geçmesi gerekir |

### 4.2 Hata ölçüleri ve testler

- **R²** (log oynaklıkta MSE) ve **QLIKE** (oynaklık literatüründe standart, Patton 2011): `RV/RV̂ − log(RV/RV̂) − 1`.
- **Diebold–Mariano testi:** tek yönlü, Newey–West düzeltmeli. Soru: "Yeni model çıtadan anlamlı biçimde iyi mi?"

### 4.3 Grafın gerçek olup olmadığını sınayan kontroller

| Kontrol | Soru | Geçmezse anlamı |
|---|---|---|
| **Plasebo graf** | Gerçek graf, düğüm isimleri karıştırılmış aynı graftan (W → PWPᵀ) iyi mi? | "Kim kime bağlı" bilgisi işe yaramıyor |
| **Zaman kaydırma plasebosu** | Gerçek girdiler, zamanda kaydırılmış girdilerden iyi mi? | Kazanç tesadüf |
| **Tam graf** | Seçilen graf, herkesin herkese bağlı olduğu bilgisiz graftan iyi mi? | İşe yarayan şey bağlantılar değil, ortalama (ortak faktör) |
| **Kararlılık** | 1985–1998 ile 1999–2012'de aynı bağlantılar çıkıyor mu? | Graf gürültü |
| **Güç kontrolü** | Test, gerçek bir farkı görebilecek kadar güçlü mü? | "Fark yok" denemez |
| **Doğrulama ve test karşılaştırması** | Doğrulamadaki kazanç testte de var mı? | Doğrulama skoru ayar seçimi yüzünden şişmiş |

---

## 5. Denenen graf kurma yöntemleri

| # | Yöntem | Zaman ölçeği | Yön | Kaynak / tür |
|---|---|---|---|---|
| 1 | **Lasso-VAR** | Gecikmeli (geçen hafta → bu hafta) | Yönlü | Veriden, doğrusal |
| 2 | **Neural Granger** (cMLP + group lasso; Tank ve ark. 2021) | Gecikmeli | Yönlü | Veriden öğrenen, doğrusal olmayan |
| 3 | **Diebold–Yılmaz net ikili yayılma** (1, 4, 10 haftalık ufuk; Diebold & Yılmaz 2012, 2014) | Gecikmeli ve aynı hafta | Net yönlü | VAR + varyans ayrıştırması |
| 4 | **Ortak faktörü çıkarılmış DY** | Gecikmeli ve aynı hafta | Net yönlü | 1. temel bileşen çıkarılmış |
| 5 | **Korelasyon grafı** | Aynı hafta | Yönsüz | Veriden |
| 6 | **Graphical Lasso** (Friedman ve ark. 2008) | Aynı hafta | Yönsüz, koşullu | Veriden, seyrek |
| 7 | **Kısmi korelasyon ağı** (VAR şokları, piyasa verilmişken) | Aynı hafta | Yönsüz | Veriden, Fisher z + Benjamini–Hochberg |
| 8 | **VAR-LiNGAM** (Shimizu ve ark. 2011; Hyvärinen ve ark. 2010) | Aynı hafta | Yönlü | Normal dışılıktan |
| 9 | **Rigobon** (değişen varyansla tanımlama; Rigobon 2003) | Aynı hafta | Yönlü | Kötü/sakin rejimlerden |
| 10 | **Blok graf** (elle kurulmuş gruplar + veriden kümeleme) | Gecikmeli ve aynı hafta | Yönsüz | Ekonomik sınıflama |
| 11 | **iTransformer dikkat tablosu** (Liu ve ark. 2024) | Gecikmeli (son 52 hafta) | Yönlü (kim kime dikkat ediyor) | Tahminle birlikte kendi kendine öğrenilen |
| – | **Tam graf** (karşılaştırma) | – | – | Herkes herkese bağlı |
| – | **Plasebo graflar** (karşılaştırma) | – | – | Gerçek grafın isimleri karıştırılmış |

Denenmeyenler:
- **Grafı tahminle birlikte öğrenen GNN'ler** (MTGNN, Graph WaveNet, AGCRN). Bu ailenin bir temsilcisi olarak iTransformer'ın dikkat tablosu denendi (bölüm 7.8): dikkat neredeyse eşit dağıldı.
- **Tedarik zinciri (BEA girdi–çıktı) grafı.**

Bu ikisi sonraki adımlar arasında (bölüm 12).

---

## 6. Denenen modeller

| Model | Grafı nasıl kullanıyor | Kaynak | Panel ve ufuk |
|---|---|---|---|
| **Lasso-VAR** (M2 üstüne) | Diğer sektörlerin gecikmeleri, Lasso cezasıyla | Klasik | 12 grup, 49 sektör; h=1 |
| **Neural Granger (cMLP)** | Her sektöre ayrı ağ, gereksiz girdiler group lasso ile sıfırlanıyor | Tank ve ark. 2021 | 12, 49; h=1 |
| **GHAR** | HAR + komşuların ağırlıklı ortalama oynaklığı (doğrusal) | Zhang ve ark. 2025 (Makale 2) | 12, 49; h=1, 4 |
| **GNNHAR** | HAR + komşulardan doğrusal olmayan mesaj (tek katmanlı GNN) | Zhang ve ark. 2025 | 12, 49; h=1, 4 |
| **STG-Spillover** | 2 katmanlı DCGRU (difüzyon evrişimli GRU, Li ve ark. 2018) + DY grafı | Son ve ark. 2023 (Makale 1) | 12 grup; h=1 |
| **Aynı hafta GNN'i** | 2 katmanlı GNN, komşuların aynı hafta şoklarıyla | Bizim | 12, 49 |
| **GNNHAR-blok** | GNNHAR, grup içi bağlantılarla | Bizim | 49; h=1, 4 |
| **iTransformer** | Her sektör bir token, dikkat sektörler arasında | Liu ve ark. 2024 | 12, 49; h=1, 4 |
| **iTransformer, dikkat yalnızca kendine** | Kontrol: sektörler arası bilgi yok | Bizim | 12, 49; h=1, 4 |
| **PatchTST** | Kontrol: kanal bağımsız, zamansal dikkat | Nie ve ark. 2023 | 12, 49; h=1, 4 |

- Bütün sinir ağları için ayarlar doğrulamada seçildi, erken durdurma doğrulamada yapıldı. Son modeller 3–5 farklı tohumun ortalaması.
- Modeller MSE ve QLIKE ile ayrı ayrı eğitildi.

---

## 7. Sonuçlar

### 7.1 Getiriden oynaklığa

| Hedef | Model | Test sonucu |
|---|---|---|
| Haftalık FF3 getiri artığı | AR, Zero'ya göre | R² **−%0,09**, yön isabeti **%50,5** |
| Haftalık log oynaklık | HAR, eğitim ortalamasına göre | R² **%44,2** (12 grup), **%34,7** (49 sektör) |
| | HAR + ortak oynaklık, HAR'a göre | R² +%5,2 (p = 0,04), +%2,8 (p = 0,10) |

- **Getiri:** sektöre özgü getirinin yönü tahmin edilemiyor. Bu, piyasanın haberi bir hafta içinde fiyatlara yansıttığını söyleyen finans teorisiyle uyumlu.
- **Oynaklık:** büyüklüğü tahmin edilebiliyor. Çalkantılı bir haftanın ardından genellikle yine çalkantılı bir hafta geliyor.

Ayrıntı: `02_getiriden_oynakliga_ve_ilk_kontroller.md`.

### 7.2 Neural Granger, Lasso-VAR ve Diebold–Yılmaz

**Tahmin (test, M2'ye göre ek R²):**

| Model | 12 grup | 49 sektör |
|---|---|---|
| Lasso-VAR | +%0,07 (p = 0,32) | −%0,14 |
| Sinir ağı (kendi + ortak, diğer sektörler kapalı) | −%0,09 | +%0,13 (p = 0,14) |
| **Neural Granger** | **−%0,02** (p = 0,52) | **+%0,18** (p = 0,12) |
| Neural Granger plasebo p (20 zaman kaydırma) | 0,43 | 0,095 |

![Test kazancı](oynaklik_yayilmasi_neural_granger_var_dy/grafikler/01_test_kazanci.png)

*Şekil 1. Test döneminde Lasso-VAR, sinir ağı ve Neural Granger'ın "HAR + ortak oynaklık" çıtasına göre ek R²'si. Hiçbiri çıtayı anlamlı biçimde geçmiyor.*

**Doğrulama şişmesi:** Neural Granger doğrulamada M2'yi geçmiş görünüyordu: 12 grupta +%0,76 (p = 0,001). Ama zaman kaydırılmış plasebo modeller de doğrulamada ortalama +%0,98 kazandı. Ayar seçimi ve erken durdurma doğrulamaya göre yapıldığı için doğrulama skoru şişiyor. Bu ders bütün sinir ağları için geçerli, LSTM dahil.

![Doğrulama, test ve plasebo](oynaklik_yayilmasi_neural_granger_var_dy/grafikler/02_dogrulama_test_plasebo.png)

*Şekil 2. Neural Granger'ın gerçek kazancı ve plasebo ortalaması, doğrulamada ve testte. Doğrulamadaki kazanç plaseboda da var.*

**Bağlantıların kararlılığı** (eğitimin iki yarısı, 1985–98 ve 1999–2012):

| | 12 grup | 49 sektör |
|---|---|---|
| Neural Granger kenar gücü korelasyonu (Spearman) | −0,07 | −0,005 |
| En güçlü kenarların örtüşmesi | 13 kenardan 2'si (rastgele beklenen 1,3) | 235 kenardan 32'si (rastgele beklenen 23,5) |
| Lasso-VAR işaret uyumu | %49 | %52 |

![Kenar kararlılığı](oynaklik_yayilmasi_neural_granger_var_dy/grafikler/05_kenar_kararliligi.png)

*Şekil 3. Neural Granger kenar güçlerinin iki dönemdeki sıra karşılaştırması. Noktalar köşegen etrafında toplanmıyor, rastgele dağılıyor.*

**Diebold–Yılmaz** (eğitim, 10 haftalık ufuk):

| | Toplam yayılma | Ortak faktörü çıkarılmış | İkili tablo, yarılar arası korelasyon (standart / çıkarılmış) |
|---|---|---|---|
| 12 grup | **%68** | **%16** | 0,20 / 0,03 |
| 49 sektör | **%71** | **%20** | 0,29 / 0,11 |

Yayılmanın yaklaşık **dörtte üçü ortak faktör**. Ortak faktör, log oynaklık varyansının %59'unu (12 grup) ve %36'sını (49 sektör) açıklıyor.

![DY toplam yayılma](oynaklik_yayilmasi_neural_granger_var_dy/grafikler/03_dy_toplam_yayilma.png)

*Şekil 4. DY toplam yayılma: standart ve ortak faktörü çıkarılmış.*

![Kenar haritaları](oynaklik_yayilmasi_neural_granger_var_dy/grafikler/04_kenar_haritalari_12grup.png)

*Şekil 5. 12 grup için Neural Granger, standart DY ve ortak faktörü çıkarılmış DY kenar ısı haritaları.*

![Tahmin örneği](oynaklik_yayilmasi_neural_granger_var_dy/grafikler/06_tahmin_ornegi_test.png)

*Şekil 6. Test döneminde Finans ve Enerji grupları için gerçekleşen oynaklık ile "HAR + ortak oynaklık" ve Neural Granger tahminleri. İki tahmin neredeyse üst üste.*

Ayrıntı: `03_neural_granger_sonuclari.md`, `oynaklik_yayilmasi_neural_granger_var_dy/RAPOR.md`.

### 7.3 Ekonomik rejimlere göre yayılma (ADS)

**Soru:** Bağlantılar belki yalnızca kriz dönemlerinde var ve bütün dönemlerin ortalaması bunu gizliyor olabilir.

- **Rejim tanımı:** haftalık ADS ≤ −1 ise "kötü hafta". Eğitimde 109, testte 13 kötü hafta var.
- **Sağlamlık için iki tanım daha:** ADS < 0 ve NBER resesyonu.

![ADS rejimleri](oynaklik_ads_rejim_dy_neural_granger/grafikler/01_ads_rejimler.png)

*Şekil 7. ADS endeksi, kötü haftalar ve NBER resesyonları.*

| | Standart DY: kötü / iyi | p | Ortak faktörü çıkarılmış: kötü / iyi | p |
|---|---|---|---|---|
| 12 grup, ADS ≤ −1 | %76 / %65 | **0,02** | %30 / %15 | 0,26 |
| 49 sektör, ADS ≤ −1 | %85 / %66 | **0,02** | %71 / %19 | 0,13 |

![Rejime göre DY](oynaklik_ads_rejim_dy_neural_granger/grafikler/02_rejim_dy.png)

*Şekil 8. Kötü ve iyi dönemlerde toplam yayılma.*

- **Kayan pencere (104 hafta):** standart DY'nin ADS ile korelasyonu **−0,63**, ortak faktör payınınki **−0,65**. Ekonomi kötüleştikçe yayılma artıyor. Ortak faktörü çıkarılmış DY ise neredeyse düz (%23–33).

![Kayan DY ve ADS](oynaklik_ads_rejim_dy_neural_granger/grafikler/03_kayan_dy_ads.png)

*Şekil 9. Zaman içinde yayılma, ortak faktör payı ve ADS. En yüksek yayılma 2008–09'da (%82–83).*

**Sonuçlar:**
1. Kriz dönemlerinde yayılma artıyor, ama bu artış büyük ölçüde ortak şokun büyümesi.
2. Kriz dönemine özgü ikili ağ bu veriyle tahmin edilemiyor:
   - Krizler arası korelasyon 0,04 çıktı.
   - Güç kontrolü gösterdi ki ağ iki krizde birebir aynı olsaydı bile beklenen değer yaklaşık 0 olurdu ([−0,47, 0,50]).
3. Kriz haftalarına özel bir Lasso-VAR testte ciddi biçimde kötüleşti: M2'ye göre R² 12 grupta −%7,5, 49 sektörde −%58.

![Kötü haftalarda tahmin](oynaklik_ads_rejim_dy_neural_granger/grafikler/04_kotu_hafta_tahmin.png)

*Şekil 10. Test dönemindeki kötü haftalarda tahmin. Sonucun işareti, kötü haftaların sonradan düzeltilmiş ADS'ye mi yoksa o gün bilinen ADS'ye mi göre seçildiğine bağlı.*

Ayrıntı: `04_ads_rejim_analizi.md`, `oynaklik_ads_rejim_dy_neural_granger/RAPOR.md`.

### 7.4 Makalelerden alınan graf modelleri: GHAR, GNNHAR, STG-Spillover

İki makalenin yöntemleri kuruldu:
- **Son ve ark. (2023):** DY grafı ve DCRNN.
- **Zhang ve ark. (2025):** GHAR, GNNHAR ve QLIKE.

Makale 1'in yöntem ayrıntıları yazarın doktora tezinden alındı.

**Ana hipotez (önceden kayıtlı):** "GNNHAR, test döneminde M2'yi anlamlı biçimde geçer ve gerçek graf plasebo graflardan iyidir." → **Reddedildi:** −%1,0, p = 0,24, plasebo p = 0,62.

**Makalelerin kurulumu ve bizim çıtamız** (test, h = 1, QLIKE, HAR'a göre değişim):

| | 12 grup | 49 sektör |
|---|---|---|
| **Yalnızca ortak oynaklık (M2)** | **−%6,6** | **−%4,0** |
| GHAR-glasso, ortaksız (Makale 2 gibi) | −%7,2 | −%3,2 |
| GNNHAR, ortaksız (Makale 2 gibi) | −%5,2 | −%6,5 |
| GNNHAR, ortak ile | −%7,6 | −%4,5 |
| GNNHAR, **tam graf**, ortaksız | −%7,1 | −%7,3 |

![Makale kurulumu ve bizim çıta](oynaklik_graf_har_ghar_gnnhar_qlike/grafikler/01_makale_kurulumu_vs_bizim_cita.png)

*Şekil 11. Makalelerin referansı (HAR) ile karşılaştırıldığında graf modelleri %3–7 kazanç gösteriyor. Aynı kazancı yalnızca ortak oynaklık da veriyor.*

**Plasebo graflar** (test, M2'ye göre kazanç):

![Plasebo graflar](oynaklik_graf_har_ghar_gnnhar_qlike/grafikler/02_plasebo_graflar.png)

*Şekil 12. Gerçek graf (mavi) ve isimleri karıştırılmış grafların ortalaması (gri).*
- 12 grupta korelasyon, glasso ve ortak faktörü çıkarılmış DY plasebodan iyi, ama M2'den farkları anlamlı değil.
- Standart DY grafları (Makale 1'in grafı) iki panelde de M2'nin hatasını %1,5–3,3 artırıyor.

**Graflar ve kararlılıkları** (iki yarı arasında Spearman):

| | kor | glasso | dy_1 | dy_4 | dy_10 | dy_ortak |
|---|---|---|---|---|---|---|
| 12 grup | 0,12 | −0,07 | 0,48 | 0,25 | 0,26 | −0,01 |
| 49 sektör | 0,27 | 0,09 | 0,39 | 0,25 | 0,27 | 0,02 |

![12 grup grafları](oynaklik_graf_har_ghar_gnnhar_qlike/grafikler/04_graflar_12grup.png)

*Şekil 13. 12 grup için eğitimden kurulan graflar.*

**Tam graf (önemli kontrol):**

| Test, h=1, QLIKE, M2'ye göre | 12 grup | 49 sektör |
|---|---|---|
| GNNHAR, seçilen graf, ortak ile | −%1,0 (p = 0,24) | −%0,5 (p = 0,055) |
| GNNHAR, tam graf, ortak ile | −%1,2 (p = 0,19) | −%0,7 (p = 0,051) |
| GNNHAR, tam graf, ortaksız | −%0,5 (p = 0,34) | **−%3,4 (p < 0,001)** |

Bilgisiz tam graf, seçilmiş graflar kadar iyi. GNNHAR'ın kazancı, komşuların oynaklığının **doğrusal olmayan bir ortalamasından** geliyor, yani ortak faktörün daha esnek bir biçiminden. 49 sektörde bu esnek ortak faktör çıtayı anlamlı biçimde geçiyor.

**Sakin ve çalkantılı haftalar:**

![Sakin ve çalkantılı](oynaklik_graf_har_ghar_gnnhar_qlike/grafikler/03_sakin_calkantili.png)

*Şekil 14. Graf modelleri en çalkantılı %10'luk haftalarda yardım ediyor (12 grupta −%7,8). Ama "çalkantılı hafta" bilgisi önceden bilinmiyor. O gün bilinen ADS'ye göre kötü haftalarda yardım etmiyor.*

**STG-Spillover (Makale 1'in modeli)** (12 grup, h = 1, M2'ye göre QLIKE):

![STG-Spillover](oynaklik_graf_har_ghar_gnnhar_qlike/grafikler/05_stg_spillover.png)

*Şekil 15. Makale gibi kurulduğunda HAR'ı geçiyor (QLIKE ile eğitim −%2,8, MSE ile −%6,5), ama M2'nin altında kalıyor. M2'nin üstüne kurulduğunda DY grafı bir şey katmıyor, plasebo p = 0,91–1,00. En iyi sürüm yine tam graflı olan: −%1,1, p = 0,058.*

**Diğer ikincil sonuçlar:**
- **QLIKE ile eğitim** tutarlı bir kazanç sağlamadı.
- **4 haftalık ufukta** anlamlı bir sonuç yok.
- **Düğüm çıkarma deneyi:** en güçlü net yayıcı (döngüsel tüketim) çıkarılınca kalanların hatası %0,46 arttı. Makale 1 ile aynı yön, ama etki çok küçük.

Ayrıntı: `06_makale_degerlendirmesi.md`, `07_plan_graf_har_modelleri.md`, `08_graf_har_sonuclari.md`, `oynaklik_graf_har_ghar_gnnhar_qlike/RAPOR.md`.

### 7.5 Aynı hafta içindeki yayılma: kısmi korelasyon, LiNGAM, Rigobon, GNN

**Neden:** Önceki bütün modeller yalnızca **gecikmeli** etkiye bakıyordu ("j'nin geçen haftası → i'nin bu haftası"). Haftalık veride yayılma hafta içinde oluyorsa bu modeller onu göremez.

**Soru:** Ortak faktör kontrol edildikten sonra, aynı hafta içinde şok hangi sektörden hangisine geçiyor?

**Kurulum:**
- **Şoklar:** VAR(1) artıkları. Katsayılar eğitimden.
- **Ortak faktör:** piyasa oynaklığı ayrı bir düğüm olarak modele girdi.
- **Kapsam:** Burada tahmin yapılmadı. Tahmin modeline aynı haftanın bilgisi verilemez, çünkü bu geleceğe bakmak olur. Yapılan bir yapı testi.

**Ön koşullar:**
- **LiNGAM:** şokların normal dışılığı gereken eşiğin biraz altında. 12 grupta 13 şoktan 10'u, 49 sektörde 50 şoktan 48'i normal dışı.
- **Rigobon:** rejimler arasında varyans değişiyor (Box M p < 0,01), ama tanımlama zayıf. Önyüklemede şok–sektör eşleşmesi tekrarlarda yalnızca %25–31 oranında aynı kaldı.

**Kim kiminle birlikte hareket ediyor? Cevabı var.**

12 grupta 66 bağlantıdan 35'i anlamlı. En güçlü çiftler aynı alt sektörden (49 sektör, kısmi korelasyon):

| Çift | 1985–2012 | 2013–2026 |
|---|---|---|
| Donanım – Çip | 0,19 | 0,12 |
| Çelik – Madencilik | 0,18 | 0,19 |
| Tıbbi cihaz – İlaç | 0,15 | 0,13 |
| Altın – Madencilik | 0,13 | 0,12 |
| Havacılık – Savunma | 0,12 | 0,22 |
| Banka – Finans | 0,12 | 0,25 |
| Gıda – Bira | 0,11 | 0,19 |

Ağın tamamı ise dönemden döneme tutmuyor. Önceden belirlenen eşik 0,5'ti, uyum 0,18–0,44 arasında kaldı.

![Yönsüz ağ kararlılığı](oynaklik_ayni_hafta_lingam_rigobon/grafikler/02_yonsuz_ag_kararliligi.png)

*Şekil 16. Aynı hafta kısmi korelasyon ağının iki dönem arasındaki uyumu. Hiçbir varyant önceden belirlenen 0,5 eşiğine ulaşmıyor.*

**Hangi yönde? Bu veriyle cevabı yok.**

![Yön](oynaklik_ayni_hafta_lingam_rigobon/grafikler/03_yon_guvenli_kenar.png)

*Şekil 17. Yönü önyüklemede en az %80 aynı çıkan kenar sayısı (12 grup, 35 kenar).*
- Rigobon hiçbir kenarda güvenilir yön vermedi.
- LiNGAM'ın verdiği yönler (örneğin Sanayi → Finans, Teknoloji → Sağlık) verinin iki yarısında tekrarlanmadı: iki yarıda da güvenilir 2 kenar var, yalnızca 1'i uyuşuyor.

**Yapı testi (2019–2026):**

![Yapı testi](oynaklik_ayni_hafta_lingam_rigobon/grafikler/01_yapi_testi.png)

*Şekil 18. Aynı haftanın bilgisiyle sektör şoklarını açıklama.*
- **12 grup:** hiçbir graf (doğrusal ya da GNN) çıtaya bir şey katmıyor.
- **49 sektör:** LiNGAM graflı GNN çıtayı %0,4 geçiyor (100 plaseboyla p = 0,01).
- **Turuncu çubuklar:** yalnızca "aynı gruptaki sektörlerin ortalaması" %1,3 kazandırıyor. Bunun üstüne graf bir şey katmıyor.

**Sonuç:** Aynı hafta içinde de ortak faktörün ötesinde kararlı, yönlü bir ağ yok. Var olan yapı **iki katmanlı bir ortak faktör**: piyasa geneli ve alt sektör grubu.

Ayrıntı: `10_plan_ayni_hafta_yayilma.md`, `11_ayni_hafta_sonuclari.md`, `oynaklik_ayni_hafta_lingam_rigobon/RAPOR.md`.

### 7.6 Sektör kümeleri (blok) grafı

**Soru:** Aynı hafta görülen grup hareketi, gelecek haftayı tahmin etmek için kullanılabilir mi? Kendi grubunun geçmiş haftaları M2'yi geçiyor mu?

| Test, M2'ye göre QLIKE | h=1 | h=4 |
|---|---|---|
| GHAR-blok, elle kurulmuş gruplar (ana hipotez) | **+%0,62** (daha kötü), plasebo p = 0,46 | +%1,26 |
| GHAR-blok, veriden kümeler | +%1,29 | +%3,13 |
| GNNHAR-blok, elle kurulmuş gruplar | −%0,38 (p = 0,11) | −%0,73 (p = 0,035) |
| GNNHAR, tam graf (grupsuz) | −%0,66 (p = 0,051) | −%0,23 |
| GNNHAR-blok, tam graftan iyi mi? (p) | 0,83 | 0,097 |

![Blok graf](oynaklik_blok_graf_ghar_gnnhar/grafikler/01_blok_graf_test.png)

*Şekil 19. Grup bilgisi; grupsuz tam graftan ve rastgele kurulmuş gruplardan anlamlı biçimde iyi değil.*

**Sonuç:** Ana hipotez reddedildi. Grup bilgisi aynı hafta içinde var, ama ileriye dönük tahmine dönüşmüyor. Veriden kümeleme de düzgün gruplar vermedi: 31 sektör tek kümeye düştü.

Ayrıntı: `12_plan_blok_graf.md`, `13_blok_graf_sonuclari.md`, `oynaklik_blok_graf_ghar_gnnhar/RAPOR.md`.

### 7.7 Günlük veri ön kontrolü

**Soru:** Günlük veriye geçmek yön sorusunu çözer mi? Bu ancak birlikte hareketin bir kısmı farklı günlerde oluyorsa mümkün ("dün A, bugün B").

| | Aynı gün payı | "A dün → B bugün" / "B dün → A bugün" |
|---|---|---|
| Bütün çiftler | **%77** | — |
| Donanım – Çip | %41 | 0,113 / 0,118 |
| Çelik – Madencilik | %50 | 0,043 / 0,064 |
| Banka – Finans | %52 | 0,052 / 0,040 |

- **Birlikte hareketin çoğu aynı gün oluyor.** Bu kısmın yönü günlük veride de görünmez.
- **Kalan kısım yönsüz ve kalıcı.** İki yön neredeyse eşit, ilişki 1. günden 4. güne azalmıyor. Bu bir şok geçişi değil, ortak alt sektör oynaklığı.
- **Yön için gün içi (dakikalık) veri gerekir.**

Ayrıntı: `oynaklik_gunluk_on_kontrol/RAPOR.md`.

### 7.8 Transformer modelleri: iTransformer ve PatchTST

**Soru:** Sektörler arası dikkat, M2'nin ötesinde gelecek haftanın oynaklığını tahmin etmeye yardım ediyor mu? iTransformer'da her sektör bir token ve dikkat mekanizması sektörler arasında çalışıyor. Model kendi içinde "kim kime ne kadar dikkat ediyor" tablosu, yani kendi kendine öğrenilen bir graf üretiyor.

**Kontroller:**
- Aynı model, dikkati yalnızca kendine bakacak şekilde kapatılmış hâliyle.
- PatchTST: her sektöre yalnızca kendi geçmişiyle bakan standart transformer.
- Zaman kaydırma plasebosu: diğer sektörlerin serileri zamanda kaydırılıyor.

Eğitim Google Colab'da (T4 GPU) yapıldı. Bütün modeller doğrulamada 52 haftalık geçmişi seçti.

| Test, M2'ye göre QLIKE | 12 grup, h=1 | 12 grup, h=4 | 49 sektör, h=1 | 49 sektör, h=4 |
|---|---|---|---|---|
| iTransformer, M2 üstüne | **−%3,6** (p < 0,001) | **−%6,7** | **−%4,1** (p < 0,001) | **−%7,3** |
| Dikkati kapatılmış iTransformer, M2 üstüne | −%3,7 | −%6,5 | −%2,9 | −%5,7 |
| PatchTST, M2 üstüne | −%4,2 | −%7,3 | −%3,3 | −%6,3 |
| iTransformer, dikkati kapatılmış hâlinden iyi mi? (p) | 0,56 | 0,43 | 0,058 | 0,097 |

![Transformer test](oynaklik_transformer_itransformer_patchtst/grafikler/01_transformer_test.png)

*Şekil 20. Transformer modelleri M2'yi geçiyor. Sektörler arası bilgisi olmayan kontroller (turuncu) da aynı kazancı veriyor.*

- **Ana hipotez reddedildi.** iTransformer M2'yi geçiyor, ama dikkati kapatılmış hâlinden iyi değil.
- **Plasebo:** diğer sektörlerin senkronu bozulduğunda da kazanç korunuyor (12 grupta p = 0,18, 49 sektörde p = 0,36).
- **Dikkat ağırlıkları neredeyse eşit:** 12 grupta 0,075–0,080, eşit dağılımda beklenen değer 0,077. Ağırlıklar dönemden döneme tutmuyor ve alt sektör yapısıyla örtüşmüyor.

![Dikkat tablosu](oynaklik_transformer_itransformer_patchtst/grafikler/02_dikkat_12grup.png)

*Şekil 21. iTransformer'ın 12 grup için dikkat tablosu. Bütün ağırlıklar birbirine çok yakın.*

**Sonuç:**
- Kazancın kaynağı, sektörün kendi uzun geçmişinin doğrusal olmayan modellenmesi. M2 yalnızca son 13 haftaya bakıyor ve doğrusal.
- Sektörler arası kısım ortalama gibi çalışıyor, yani yine ortak faktör.
- Getiride transformer'lar da sinyal bulmadı: R² yaklaşık 0, yön isabeti %51.

Ayrıntı: `14_plan_transformer.md`, `15_transformer_sonuclari.md`, `oynaklik_transformer_itransformer_patchtst/RAPOR.md`.

---

## 8. Bütün sonuçlar tek tabloda

Test dönemi 2019–2026. Değerler, "HAR + ortak oynaklık" (M2) çıtasına göre hata değişimi (negatif = daha iyi). Aksi belirtilmedikçe h = 1.

| # | Model | Graf | Panel | Ölçü | M2'ye göre | DM p | Plasebo / tam graf | Karar |
|---|---|---|---|---|---|---|---|---|
| 1 | Lasso-VAR | Veriden (gecikmeli) | 12 / 49 | R² | +%0,07 / −%0,14 | 0,32 / – | – | Katkı yok |
| 2 | Neural Granger | Veriden öğrenen | 12 / 49 | R² | −%0,02 / +%0,18 | 0,52 / 0,12 | Plasebo p 0,43 / 0,095 | Katkı yok, kenarlar kararsız |
| 3 | GHAR | Korelasyon | 12 | QLIKE | −%0,4 | 0,24 | Plasebo p 0,01 | Plasebodan iyi, M2'den anlamlı değil |
| 4 | GHAR | Graphical Lasso | 12 / 49 | QLIKE | −%0,6 / +%3,0 | 0,18 / – | Plasebo p 0,03 / – | Katkı yok |
| 5 | GHAR | DY (1, 4, 10) | 12 / 49 | QLIKE | +%1,5…1,7 / +%2,2…3,3 | – | Plasebodan kötü | Kötüleştiriyor |
| 6 | GHAR | Ortak faktörü çıkarılmış DY | 12 | QLIKE | −%0,5 | 0,13 | Plasebo p 0,02 | Katkı yok |
| 7 | GNNHAR (ana hipotez) | dy_1 (seçilen) | 12 | QLIKE | −%1,0 | 0,24 | Plasebo p 0,62 | **Reddedildi** |
| 8 | GNNHAR | Tam graf, ortaksız | 49 | QLIKE | **−%3,4** | **< 0,001** | – | **İşe yarıyor (doğrusal olmayan ortak faktör)** |
| 9 | STG-Spillover, makale gibi | DY (dy_4) | 12 | QLIKE | +%4,1 (HAR'a göre −%2,8) | – | – | HAR'ı geçiyor, M2'yi geçmiyor |
| 10 | STG-Spillover, M2 üstüne | DY / tam | 12 | QLIKE | +%0,6 / −%1,1 | – / 0,058 | Plasebo p 1,00 (DY) | Katkı yok |
| 11 | Kısmi korelasyon ağı | Aynı hafta | 12 / 49 | Kararlılık | Spearman 0,23–0,44 / 0,18–0,24 | – | Eşik 0,5 | Kararsız |
| 12 | LiNGAM / Rigobon | Aynı hafta, yönlü | 12 | Yön | 8 / 0 güvenli kenar | – | Yarılar arasında 1/2 uyum | Yön belirlenemiyor |
| 13 | Aynı hafta GNN'i | LiNGAM | 12 / 49 | MSE (aynı hafta) | +%0,30 / −%0,43 | 0,95 / 0,002 | Plasebo p 0,76 / 0,01 | 49'da küçük yapı, grup ortalamasından geliyor |
| 14 | Grup ortalaması (aynı hafta) | Blok | 49 | MSE (aynı hafta) | **−%1,31** | **< 0,001** | Graf ekleyince +%0,14 (p 0,77) | Yapısal bulgu, tahmin değil |
| 15 | GHAR-blok (ana hipotez) | Blok | 49 | QLIKE | +%0,62 | 1,00 | Plasebo p 0,46 | **Reddedildi** |
| 16 | GNNHAR-blok | Blok | 49 | QLIKE | −%0,38 (h=4: −%0,73) | 0,11 (0,035) | Tam graftan iyi değil | Katkı gruptan değil |
| 17 | iTransformer, M2 üstüne (ana hipotez) | Dikkat (öğrenilen) | 12 / 49 | QLIKE | **−%3,6 / −%4,1** | **< 0,001** | Dikkati kapalı hâlinden iyi değil (p 0,56 / 0,058); plasebo p 0,18 / 0,36 | **M2'yi geçiyor, kaynak sektörler arası değil. Hipotez reddedildi** |
| 18 | Dikkati kapatılmış iTransformer / PatchTST, M2 üstüne | Yok | 12 / 49 | QLIKE | −%3,7 / −%2,9 · −%4,2 / −%3,3 | < 0,01 | – | **İşe yarıyor (uzun geçmiş, doğrusal olmayan)** |
| 19 | iTransformer / PatchTST, getiri | – | 49 | R² | −%0,14 / −%0,06 | – | – | Getiride sinyal yok |

---

## 9. Literatürle karşılaştırma

| Çalışma | Veri | Model | Referansa göre kazanç |
|---|---|---|---|
| Son ve ark. (2023), Makale 1 | 8 ülke endeksi, günlük 5 dakikalık RV | STG-Spillover (DCRNN + DY grafı) | HAR'a göre yaklaşık %3,6 (MAFE 0,168 → 0,162) |
| Zhang ve ark. (2025), Makale 2 | Hisse senetleri, günlük RV | GNNHAR (QLIKE ile eğitim) | HAR'a göre MSE'de yaklaşık %13, QLIKE'ta yaklaşık %4 |
| **Bu çalışma** | 49 ABD sektörü, haftalık, sektöre özgü RV | GHAR, GNNHAR, STG-Spillover | **HAR'a göre %3–7 (QLIKE).** Makalelerle aynı düzey |
| **Bu çalışma, ek kontrolle** | Aynı | Aynı | **"HAR + ortak oynaklık"a göre anlamlı kazanç yok.** Tam graflı GNNHAR hariç: −%3,4 |
| **Bu çalışma, transformer** | Aynı | iTransformer, PatchTST (M2 üstüne) | **HAR'a göre %9–16, M2'ye göre %3–8 (anlamlı).** Kaynak: sektörün kendi uzun geçmişi |

**Katkımız:** Makalelerin graf modelleri, bizim veride de makalelerdeki düzeyde kazanç veriyor. Biz iki makalede de bulunmayan iki kontrolü ekledik:
1. ortak oynaklık çıtası,
2. plasebo ve tam graf karşılaştırması.

Bu kontroller kazancın kaynağının belirli sektör bağlantıları değil, ortak oynaklık olduğunu gösteriyor.

**Getiri tahmini:** Hisse getirisi tahmininde örneklem dışı R² genellikle sıfıra yakın. Literatürde %0,5–1 bile ekonomik olarak anlamlı kabul ediliyor (Welch & Goyal 2008; Campbell & Thompson 2008). Bizim getiri sonucumuz (R² ≈ 0) bu literatürle uyumlu.

---

## 10. Bulgular: ne öğrendik?

**Olumlu ve sağlam bulgular:**
1. **Sektöre özgü oynaklık güçlü biçimde tahmin edilebiliyor.** HAR test R²'si %35–44.
2. **Ortak oynaklık önemli bir bilgi.** HAR'a göre QLIKE hatasını %4–8 azaltıyor. Literatürdeki graf modellerinin kazancıyla aynı büyüklükte.
3. **Ortak oynaklığın doğrusal olmayan modellenmesi daha da iyi.** Tam graflı GNNHAR, 49 sektörde çıtaya göre −%3,4 (p < 0,001). Kazanç en çok çalkantılı haftalarda.
4. **Ekonomi kötüleştiğinde sektörler daha çok birlikte hareket ediyor.** DY yayılması ve ortak faktör payı artıyor: plasebo p ≈ 0,02, ADS ile korelasyon yaklaşık −0,6.
5. **Aynı alt sektördeki sektörler, piyasa genelinin ötesinde birlikte hareket ediyor.** Donanım–Çip, Çelik–Madencilik, Banka–Finans gibi. Bu yapı 2013–2026'da da tutuyor: çıtaya göre −%1,3, p < 0,001.
6. **Sektörün kendi uzun geçmişi (52 hafta) HAR'ın 13 haftalık penceresinin ötesinde bilgi taşıyor.** Transformer'lar bu bilgiyi doğrusal olmayan biçimde kullanıp M2'yi %3–8 geçiyor. Projede M2'yi geçen en güçlü sonuç bu.

**Bulunamayanlar:**
- Ortak faktörün ötesinde, zaman içinde kararlı belirli "j → i" bağlantıları:
  - ne gecikmeli ne aynı hafta,
  - ne doğrusal ne doğrusal olmayan,
  - ne veriden öğrenilen ne hazır grafla.
- Haftalık veride aynı hafta etkisinin yönü.
- Kriz dönemine özgü bir ikili ağ. Bunun nedeni kısmen veri azlığı: test gücü yok.

**Yöntem dersleri:**
- Oynaklıkta doğru referans "HAR + ortak oynaklık". Yalnızca HAR'la karşılaştırmak graf modellerinin katkısını abartıyor.
- Doğrulama skoru ayar seçimi yüzünden şişiyor. Test dönemi ve plasebo şart.
- Bir grafın bilgi taşıdığını göstermek için tam graf ve plasebo graf karşılaştırması gerekli.

---

## 11. Problemin zorlukları

1. **Finansal veride sinyal/gürültü oranı çok düşük.** Fiyatlar haberleri hızla yansıtıyor. Sektöre özgü getirinin yönü tahmin edilemiyor.
2. **Ortak faktörün baskınlığı.** Sektörlerin birlikte hareketinin yaklaşık dörtte üçü ortak faktör. İkili etkiler bunun yanında çok küçük. Ortak faktör ayıklanmazsa her model sahte bir "yayılma" bulur.
3. **Zaman ölçeği.** Etkilerin çoğu aynı gün içinde oluyor. Haftalık veride bu, yönü belirlenemeyen bir aynı hafta birlikte hareketine dönüşüyor.
4. **Az sayıda kriz.** Eğitimde yaklaşık 4 kriz kümesi ve 109 kötü hafta var. Kriz dönemine özgü bir ağı tahmin etmek için yeterli değil.
5. **Dış etkenler.** Savaşlar, politika açıklamaları ve sektöre özgü olaylar gibi modele girmeyen etkenler sonucu güçlü biçimde etkiliyor.
6. **Rejim değişikliği.** Eğitim döneminde bulunan ilişkiler (1985–2012) test döneminde (2019–2026) tutmayabiliyor.
7. **Ezberleme riski.** Yaklaşık 1.460 haftalık eğitim verisi, çok parametreli derin modeller için az.

---

## 12. Sonraki adımlar

| Öncelik | Adım | Hangi zorluğa cevap | Açıklama |
|---|---|---|---|
| 1 | **Olay çalışması (event study)** | Yön, dış etkenler | Sektöre özgü belirli olaylarda şokun kaynağı baştan biliniyor: deli dana hastalığı (gıda), depremler (inşaat), savaş (enerji). İlgili sektörlerin tepkisi olay dışı rastgele tarihlerle karşılaştırılır. Olay listesi veriye bakılmadan önce yazılmalı |
| 2 | **Uzun HAR kontrolü** | – | M2'ye 26 ve 52 haftalık ortalamaları eklemek: transformer kazancının ne kadarı uzun geçmişten, ne kadarı doğrusal olmayan modellemeden geliyor? (Transformer'lar denendi, bölüm 7.8) |
| 3 | **Grafı kendisi öğrenen GNN'ler** | – | AGCRN ve Graph WaveNet: öğrenilen grafın kararlılığı ve alt sektör yapısıyla örtüşmesi |
| 4 | **Haber ve metin verisi** | Dış etkenler | Haftalık olay özetlerinden anahtar kelime ya da embedding girdileri |
| 5 | **Tedarik zinciri grafı** | Ekonomik hipotez | BEA girdi–çıktı tablolarından graf: "şok tedarikçiden müşteriye geçiyor mu?" |
| 6 | **Ham veri sağlamlık kontrolü** | FF3 etkisi | FF3 uygulanmadan, ama ortak oynaklık çıtası korunarak |
| 7 | **Günlük Granger testi** | Zaman ölçeği | Ön kontrol olumlu sonuç beklenmediğini gösteriyor. "Günlükte de baktık" demek için |
| 8 | **Doğrusal olmayan ortak faktör modeli** | – | Projede işe yarayan en güçlü parça. Ayrı ve sade bir model olarak geliştirilebilir |

---

## 13. Dosya dizini

| Dosya / klasör | İçerik |
|---|---|
| `README.md` | `bulgular_melik/` okuma rehberi |
| `01_graf_modelleri_genel_bakis.md` | Graf modelleri ve Neural Granger seçimi |
| `02_getiriden_oynakliga_ve_ilk_kontroller.md` | Getiri → oynaklık, ilk kontroller, DY |
| `03_neural_granger_sonuclari.md` | Neural Granger |
| `04_ads_rejim_analizi.md` | ADS rejim analizi |
| `05_dersler_ve_sonraki_adimlar.md` | Yöntem dersleri |
| `06_makale_degerlendirmesi.md` | İki makalenin değerlendirmesi |
| `07`, `10`, `12` `_plan_*.md` | Önceden kayıtlı planlar |
| `08`, `11`, `13` `_sonuclari.md` | Basit anlatımlar |
| `09_hoca_toplantisi_hazirlik.md` | Toplantı hazırlık notu |
| `oynaklik_yayilmasi_neural_granger_var_dy/` | Neural Granger, Lasso-VAR, DY (6 grafik) |
| `oynaklik_ads_rejim_dy_neural_granger/` | ADS rejim analizi (4 grafik) |
| `oynaklik_graf_har_ghar_gnnhar_qlike/` | GHAR, GNNHAR, STG-Spillover (5 grafik) |
| `oynaklik_ayni_hafta_lingam_rigobon/` | Aynı hafta: kısmi korelasyon, LiNGAM, Rigobon, GNN (3 grafik) |
| `oynaklik_blok_graf_ghar_gnnhar/` | Blok graf (1 grafik) |
| `oynaklik_gunluk_on_kontrol/` | Günlük veri ön kontrolü |
| `14_plan_transformer.md`, `15_transformer_sonuclari.md` | Transformer planı ve basit anlatım |
| `oynaklik_transformer_itransformer_patchtst/` | iTransformer, PatchTST (2 grafik) |

Her klasörün `RAPOR.md` dosyasında yöntem, tam sonuç tabloları ve çalıştırma komutları bulunur.

---

## 14. Kaynaklar

- Aruoba, S. B., Diebold, F. X., & Scotti, C. (2009). Real-time measurement of business conditions. *Journal of Business & Economic Statistics*.
- Campbell, J. Y., & Thompson, S. B. (2008). Predicting excess stock returns out of sample. *Review of Financial Studies*.
- Corsi, F. (2009). A simple approximate long-memory model of realized volatility. *Journal of Financial Econometrics*.
- Diebold, F. X., & Mariano, R. S. (1995). Comparing predictive accuracy. *Journal of Business & Economic Statistics*.
- Diebold, F. X., & Yılmaz, K. (2012). Better to give than to receive: Predictive directional measurement of volatility spillovers. *International Journal of Forecasting*.
- Diebold, F. X., & Yılmaz, K. (2014). On the network topology of variance decompositions. *Journal of Econometrics*.
- Fama, E. F., & French, K. R. (1993). Common risk factors in the returns on stocks and bonds. *Journal of Financial Economics*.
- Friedman, J., Hastie, T., & Tibshirani, R. (2008). Sparse inverse covariance estimation with the graphical lasso. *Biostatistics*.
- Hyvärinen, A., Zhang, K., Shimizu, S., & Hoyer, P. O. (2010). Estimation of a structural vector autoregression model using non-Gaussianity. *Journal of Machine Learning Research*.
- Liu, Y., Hu, T., Zhang, H., Wu, H., Wang, S., Ma, L., & Long, M. (2024). iTransformer: Inverted transformers are effective for time series forecasting. *ICLR*.
- Li, Y., Yu, R., Shahabi, C., & Liu, Y. (2018). Diffusion convolutional recurrent neural network: Data-driven traffic forecasting. *ICLR*.
- Nie, Y., Nguyen, N. H., Sinthong, P., & Kalagnanam, J. (2023). A time series is worth 64 words: Long-term forecasting with transformers. *ICLR*.
- Patton, A. J. (2011). Volatility forecast comparison using imperfect volatility proxies. *Journal of Econometrics*.
- Rigobon, R. (2003). Identification through heteroskedasticity. *Review of Economics and Statistics*.
- Shimizu, S. ve ark. (2011). DirectLiNGAM: A direct method for learning a linear non-Gaussian structural equation model. *Journal of Machine Learning Research*.
- Son ve ark. (2023). *Journal of Forecasting*. (Makale 1: STG-Spillover, DY grafı + DCRNN; yöntem ayrıntıları yazarın Seul Ulusal Üniversitesi doktora tezi, Bölüm 3.)
- Tank, A., Covert, I., Foti, N., Shojaie, A., & Fox, E. B. (2021). Neural Granger causality. *IEEE Transactions on Pattern Analysis and Machine Intelligence*.
- Welch, I., & Goyal, A. (2008). A comprehensive look at the empirical performance of equity premium prediction. *Review of Financial Studies*.
- Zhang, Pu, Cucuringu, & Dong (2025). *International Journal of Forecasting*. (Makale 2: GHAR, GNNHAR, QLIKE.)
