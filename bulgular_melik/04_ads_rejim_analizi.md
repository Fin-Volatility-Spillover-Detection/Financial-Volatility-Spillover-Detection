# 4. ADS ile ekonomik rejim analizi

> Teknik ayrıntılar: `oynaklik_ads_rejim_dy_neural_granger/RAPOR.md`. Veri: `data/raw/ads_index_gunluk.csv` (kaynak ve uyarılar `data/raw/README.md`'de).

## 4.1 ADS nedir, neden FF3'ün yerini tutamaz?

**ADS** (Aruoba–Diebold–Scotti), Philadelphia Fed'in ekonominin genel durumunu günlük ölçen endeksi. 0 ortalama iş koşulları, negatif değerler kötü dönem.

**FF3'ün yerine kullanılamaz.** FF3 piyasanın haftadan haftaya hareketini ayıklıyor. ADS ise yavaş değişen bir ekonomi göstergesi: borsa bir hafta %5 düştüğünde ADS çoğu zaman neredeyse hiç kıpırdamaz. Ham veriyi ADS ile temizlemeye çalışırsak piyasanın ortak hareketi verinin içinde kalır ve sahte ilişkiler artar.

**Geleceğe bakma tuzağı.** ADS geriye dönük olarak düzeltiliyor: bugün indirilen seride 2008 Eylül'ünün değeri, o gün bilinmeyen bilgileri de içeriyor. Bu yüzden ADS hiçbir modele girdi olarak verilmedi, yalnızca haftaları "kötü dönem" ve "iyi dönem" diye etiketlemek için kullanıldı. Testte rejime göre çalışan bir model denendiğinde ise **o gün bilinen** ADS kullanıldı. Kaynak, Philadelphia Fed'in vintage arşivi (2008-12'den itibaren).

**ADS'nin asıl yeri** "kim kimi etkiliyor" değil, **"ne zaman"** sorusu: ekonomi kötüyken yayılma artıyor mu?

| Kullanım | Beklenti (analizden önce) |
|---|---|
| FF3 yerine ADS ile ham veriyi temizlemek | Düşük. Sahte ilişkiler artar. |
| ADS'yi modellere ek girdi olarak vermek | Düşük. Ortak oynaklık bu bilgiyi zaten büyük ölçüde içeriyor. |
| ADS ile kriz ve sakin dönemleri ayırıp yayılmayı karşılaştırmak | **Orta-yüksek.** Yeni ve yorumlanabilir bir soru cevaplanır. |

"Orta-yüksek" ifadesi daha iyi tahmin ihtimalini değil, hangi sonuç çıkarsa çıksın yorumlanabilir bir bulgu elde etme ihtimalini anlatıyordu. Önceden belirlenen üç olası sonuç:
- **A.** Krizlerde kararlı ikili yayılma çıkar (en güçlü bulgu, ihtimali düşük-orta).
- **B.** Krizlerde yalnızca ortak hareket artar (en olası).
- **C.** Fark çıkmaz.

## 4.2 Rejim tanımı (sonuçlara bakmadan sabitlendi)

- **Ana tanım:** haftalık ortalama ADS ≤ −1, "kötü hafta". 1985–2026'da 122 hafta: eğitimde 109, doğrulamada 0, testte 13 (11'i 2020 Şubat–Mayıs, 2'si 2021 Şubat).
- **Sağlamlık tanımları:** ADS < 0 ve NBER resesyon haftaları.

## 4.3 Sonuçlar (beklendiği gibi B çıktı)

**1. Kötü dönemlerde yayılma artıyor (net ve sağlam).**
- Eğitimde (1985–2012) kötü haftalarda standart DY, iyi haftalara göre %65'ten %76'ya (12 grup) ve %66'dan %85'e (49 sektör) çıkıyor. Sahte kötü dönemlerle yapılan plasebo testinde p ≈ 0,02.
- Zaman içinde de ilişki açık: 104 haftalık kayan pencerede yayılmanın ADS ile korelasyonu −0,63, ortak faktör payınınki −0,65.
- Zirveler 2008–09 (%83) ve 2020 sonrası (%75).

**2. Ama artan şey çoğunlukla ortak hareket.**
- Ortak faktör çıkarılınca kötü dönem farkı ana tanımda plasebo testini geçmiyor (p = 0,13–0,26).
- İki sağlamlık tanımında anlamlı çıkıyor (12 grupta ADS < 0, 49 sektörde NBER), ama bu sonuç tanıma bağlı ve 2013–2026'da tekrar etmiyor.

**3. Kriz dönemlerinin ikili ağı bu veriyle güvenilir biçimde tahmin edilemiyor.**
- 1985–2005 krizlerindeki (45 hafta) ikili tablo ile 2006–2026 krizlerindeki (77 hafta) tablo arasında korelasyon 0,04.
- **İlk yorumum yanlıştı.** Önce buradan "kriz ağı krizden krize değişiyor" sonucunu çıkarmıştım. Sonra bir güç kontrolü yaptım (`b_guc.py`): ağ iki dönemde **birebir aynı** olsaydı bile, bu veri miktarıyla beklenen korelasyon yaklaşık 0 çıkıyor ve sonuçlar −0,47 ile +0,50 arasında savruluyor.
- Yani test, "aynı ağ" ile "farklı ağ" durumlarını birbirinden ayıramıyor. Fotoğraflar o kadar bulanık ki, aynı kişinin iki fotoğrafı da farklı görünürdü.
- **Doğru ifade:** Kriz ağının tekrar edip etmediğini bilmiyoruz. Bu kadar az kriz haftasıyla tahmin edilemiyor.

**4. Kriz haftalarında tahmin iyileşmiyor.**
- Sonradan düzeltilmiş ADS'yle seçilen 13 kriz haftasında Neural Granger +%4,6 iyi görünüyor (p = 0,11). Ama gerçek hayatta tahmin yapan biri yalnızca o gün bilinen ADS'yi kullanabilir, ve o etiketle seçilen 11 haftada sonuç −%1,2.
- Kazancı, diğer sektörleri hiç görmeyen sinir ağı da (+%4,0) neredeyse aynen elde ediyor. Yani kazancın kaynağı diğer sektörler değil.
- Yalnızca kriz haftalarıyla eğitilen bir Lasso-VAR yeni krizde çöktü: −%7,5 (12 grup) ve −%58 (49 sektör).
- Bu analizde sinir ağları yeniden eğitilmedi. Önceki eğitimin kaydedilmiş tahminleri kriz ve normal haftalara ayrılarak değerlendirildi. Yalnızca kriz haftalarına özel Lasso-VAR yeniden eğitildi.

## 4.4 Tez için cümle

> Kriz dönemlerinde sektörler arası oynaklık yayılması belirgin biçimde artıyor, ama bu artış büyük ölçüde bütün sektörleri birlikte vuran ortak şokun büyümesinden geliyor. Belirli sektörlerin birbirini sürüklediği bir kriz ağı bu veriyle tespit edilemedi. Bunun sebebi, böyle bir ağın olmaması da olabilir, kriz haftası sayısının çok az olması da.

## 4.5 Sınırlar

- Kriz sayısı az: eğitimde 4 kriz kümesi var (1990–91, 2001, 2005 sonu, 2008–09). Testte yalnızca 2020 ve 2021 Şubat. Doğrulama döneminde hiç kriz haftası yok.
- Az gözlemle kurulan VAR'lar DY yayılmasını mekanik olarak şişirir. Plasebo testi bunu hesaba katıyor, ama tek başına bakılan nokta tahminleri yanıltıcı olabilir.
- Kayan pencere korelasyonları betimleyici. Pencereler örtüştüğü için anlamlılık testi yapılmadı.
