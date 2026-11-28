# 3. Neural Granger eğitimi ve sonuçları

> Teknik ayrıntılar, bütün tablolar ve yeniden üretme komutları: `oynaklik_yayilmasi_neural_granger_var_dy/RAPOR.md`. Grafikler aynı klasörün `grafikler/` alt klasöründe.

## 3.1 Kısaca

Sektörlerin oynaklığı tahmin edilebiliyor, ama bunun neredeyse hepsi **sektörün kendi geçmişinden** ve **bütün piyasanın ortak havasından** geliyor. "Şu sektör şu sektörü etkiliyor" diyebileceğimiz güvenilir bir ilişki bulunamadı.

**Benzetme:** Bir sınıfta öğrencilerin ruh hâline bakıyorsunuz.
1. Bir öğrencinin bugünkü ruh hâli büyük ölçüde dünkü hâline benziyor. Bu, sektörün kendi geçmişi.
2. Sınav haftası gelince herkes birlikte geriliyor. Bu, ortak oynaklık.
3. Ama "Ali gerilince ertesi gün Ayşe de geriliyor" diye bir kalıp aradığımızda bulamıyoruz. Bulduğumuz kalıplar tesadüf çıkıyor.

## 3.2 Kurulum

- **Bölme `BASLANGIC.md` ile aynı.** Eğitim 1985–2012 (ağırlıklar burada öğrenilir). Doğrulama 2013–2018 (ayar seçimi ve erken durdurma). Test 2019–2026 (seçilen ayarlarla tek sefer).
- **Model:** Neural Granger (cMLP). Her düğüm için ayrı bir küçük ağ, ağ "HAR + ortak oynaklık" (M2) modelinin artığını öğrenir. Diğer düğümlerden gelen her girişte group lasso cezası var. Kenar j → i, ağ i'nin j girişine ait ilk katman ağırlıklarının normu.
- **Ayar ızgarası:** gecikme sayısı K ∈ {2, 4}, gizli katman boyutu H ∈ {8, 32}, 6 farklı ceza değeri. Son model 5 tohumla eğitildi.
- **Karşılaştırılan modeller:**
  - Eğitim ortalaması
  - HAR
  - HAR + ortak oynaklık (asıl çıta)
  - Lasso-VAR
  - Yalnızca kendi geçmişini ve ortak oynaklığı gören bir sinir ağı. Bu, kazancın doğrusal olmamaktan mı yoksa diğer sektörlerden mi geldiğini ayırmak için.
- **Donanım:** Yerelde eğitildi, Apple M3 CPU. 12 grup 2,4 dakika, 49 sektör 20 dakika sürdü. CPU, bu boyuttaki ağlar için MPS'ten (Mac GPU'su) hızlı çıktı, Colab'e gerek olmadı.
- **DY modele girmedi**, yalnızca grafları karşılaştırmak için kullanıldı.

## 3.3 Eğitim sırasında bulunan ve düzeltilen sorunlar

1. **Ezberleme ve kötü başlangıç.** İlk denemede ağ hemen ezberliyordu: eğitim kaybı 1,59'dan 0,05'e indi, doğrulama kaybı hiç düşmedi. Rastgele başlatma yüzünden ağ M2'den kötü bir tahminle başlıyordu. **Çözüm:** çıkış katmanı sıfırdan başlatıldı, böylece ağ M2 ile aynı tahminden başlıyor.
2. **Adam optimizasyonu lasso cezasını bozuyordu.** Adam, gradyan ne kadar küçük olursa olsun her ağırlığı her adımda aynı miktarda kıpırdatıyor. Bu yüzden "işe yaramayan girişi sıfırla" mantığı çalışmıyordu. **Çözüm:** makaledeki gibi düz gradyan inişi ve ardından ceza adımı (ISTA). Diğer düğümlerin giriş ağırlıkları sıfırdan başlıyor, böylece bir kenar ancak veri gerektiriyorsa oluşuyor.
3. **Kararlılık testi boş kaldı.** Erken durdurmalı ilk denemede, eğitimin yarılarıyla eğitilen ağlar hiç öğrenmedi ve kenar sayısı 0 çıktı. **Çözüm:** yarılar sabit epoch sayısıyla eğitildi.
4. **49 sektörde yakınsama.** En iyi epoch 5.000 sınırına dayanmıştı. 20.000 epoch'a kadar eğitildiğinde sonuç değişmedi.

## 3.4 Test sonuçları (2019–2026, tek sefer)

R², "HAR + ortak oynaklık" modeline göre. Pozitif değer bu modelden iyi demek.

| Model | 12 grup | 49 sektör |
|---|---|---|
| Lasso-VAR | +%0,07 (p = 0,32) | −%0,14 |
| Sinir ağı, yalnızca kendi + ortak | −%0,09 | +%0,13 (p = 0,14) |
| **Neural Granger** | **−%0,02** (p = 0,52) | **+%0,18** (p = 0,12) |
| Neural Granger plasebo p | 0,43 | 0,095 |

Referans olarak: kendi geçmişi (HAR), eğitim ortalamasına göre oynaklığın %44'ünü (12 grup) ve %35'ini (49 sektör) açıklıyor. Ortak oynaklık bunun üstüne %3–5 ekliyor.

## 3.5 Öğrenilen graf

- **Zamanda kararlı değil.** 1985–98 ile 1999–2012 arasında kenar gücü korelasyonu −0,07 (12 grup) ve −0,005 (49 sektör). En güçlü kenarların örtüşmesi rastgele düzeyde: 13 kenardan 2'si (beklenen 1,3), 235 kenardan 32'si (beklenen 23,5).
- **DY ile yalnızca eğitim verisinde örtüşüyor.** Test dönemi DY tablosuyla örtüşme sıfıra iniyor.
- **Görece kararlı tek yapı standart DY tablosu.** Eğitim ile test arasında korelasyonu yaklaşık 0,3. Bu kararlılık da büyük ölçüde ortak faktörün yapısından geliyor.

## 3.6 Önemli ders: doğrulama sonuçları yanıltıcıydı

Doğrulama döneminde Neural Granger, M2'yi anlamlı biçimde geçmiş görünüyordu: 12 grupta +%0,76, DM p = 0,001. Ama zamanda kaydırılmış sahte girdilerle eğitilen plasebo modeller de aynı kazancı sağladı.

Sebep: **ayar seçimi ve erken durdurma doğrulamaya göre yapıldığında doğrulama skoru şişer.** Dürüst ölçüt test dönemi ve plasebo testidir. Bu uyarı, doğrulamada erken durdurma kullanan bütün sinir ağları (LSTM dahil) için geçerli.

## 3.7 Bu bir başarısızlık mı?

Hayır. Bu **sağlam bir negatif bulgu**: dört farklı yöntem (VAR, DY, sinir ağı ve Neural Granger) üç ayrı kontrolden (test dönemi, plasebo, iki yarı) geçirildi ve hepsi aynı sonuca vardı:

> Haftalık veride sektörler arasındaki oynaklık yayılması, belirli sektör çiftleri arasında değil, bütün piyasayı birlikte vuran ortak şoklar üzerinden gerçekleşiyor.

Ayrıca standart yöntemin (DY) yayılmayı abartılı gösterdiği de ortaya çıkıyor: yaklaşık %70'in dörtte üçü ortak faktör.
