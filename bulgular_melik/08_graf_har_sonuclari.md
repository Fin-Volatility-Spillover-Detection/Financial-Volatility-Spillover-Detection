# 8. Makalelerin graf modelleri bizim veride işe yaradı mı? (basit anlatım)

> 29 Kasım 2026. Teknik ayrıntılar: `oynaklik_graf_har_ghar_gnnhar_qlike/RAPOR.md`. Önceden kayıtlı plan: `07_plan_graf_har_modelleri.md`. Grafikler: `oynaklik_graf_har_ghar_gnnhar_qlike/grafikler/`.

## Kısaca

**Hayır.** İki makalenin graf modellerini kurduk:
- **GHAR ve GNNHAR** (Makale 2),
- **STG-Spillover** (Makale 1, DY grafı ve DCRNN).

Hepsi makalelerdeki gibi HAR'ı geçiyor. Ama **"HAR + ortak oynaklık" çıtamızı anlamlı biçimde geçemiyorlar.** Kazançlarının kaynağı belirli sektör bağlantıları değil, bütün sektörlerin ortak oynaklığı.

## Ne yaptık?

1. Makalelerdeki graf türlerini yalnızca eğitim döneminden (1985–2012) kurduk: korelasyon, Graphical Lasso, DY yayılma grafı, ortak faktörü çıkarılmış DY.
2. Makalelerin modellerini kurduk ve iki ayrı kayıp fonksiyonuyla eğittik: MSE ve oynaklıkta standart olan QLIKE.
3. Her modeli iki çıtaya karşı test ettik:
   - **HAR**, makalelerin kullandığı çıta,
   - **HAR + ortak oynaklık**, bizim çıtamız.
4. Her gerçek graf için **plasebo graf** kurduk. Aynı graf, ama sektör isimleri karıştırılmış: "Banka → Gayrimenkul" bağı, rastgele "Sağlık → Enerji" gibi olur. Gerçek graf plasebodan iyi değilse, grafın içindeki bilgi işe yaramıyor demektir.
5. Bütün kuralları sonuçlara bakmadan önce yazdık. Sonradan eklenen tek kontrol (tam graf) açıkça işaretlendi.

## Ne bulduk?

**1. Makalelerin kazancı bizde de var, ama kaynağı başka.**
HAR'a göre graf modelleri test döneminde %3–7 daha az hata yapıyor, makalelerdeki gibi. Ama **yalnızca ortak oynaklığı eklemek de aynı kazancı sağlıyor**: 12 grupta %6,6, 49 sektörde %4,0. Yani makalelerin "yayılma" diye ölçtüğü kazancın büyük kısmı, bütün sektörlerin birlikte çalkalanması.

**2. Ana hipotez reddedildi.**
En iyi graf modeli (GNNHAR) bizim çıtamızı 12 grupta yalnızca %1,0 geçti. Bu fark anlamlı değil (p = 0,24). Sektör isimleri karıştırılmış plasebo graflar da aynı kazancı sağladı.

**3. Makale 1'in grafı (DY) tahmini kötüleştiriyor.**
Doğrusal modelde DY grafı, ortak oynaklıklı çıtaya göre hatayı %1,5–3,3 artırıyor. Makale 1'in kendi modelinde (STG-Spillover) de HAR'ı geçiyor ama bizim çıtamızın altında kalıyor.

**4. İşe yarayan şey "ağ" değil, "ortalama".**
Grafı tamamen kaldırıp her sektöre "diğer bütün sektörlerin ortalamasını" verdik (tam graf). Sonuç seçilen graf kadar, hatta daha iyi çıktı. 49 sektörde bu yöntem çıtamızı **%3,4 anlamlı biçimde** geçti (p < 0,001).

Yani graf modellerinin işe yarayan tek parçası, ortak oynaklığı doğrusal olmayan biçimde, daha esnek modellemeleri. Bu kazanç en çok çalkantılı haftalarda görülüyor.

**5. Doğrulama sonuçları yine yanıltıcıydı.**
Birçok model doğrulamada çıtayı %1–2 geçti, plasebo testini de geçti. Testte bu kazançlar kayboldu. Bu yüzden ayar seçimi ve erken durdurma doğrulamaya göre yapılan modellerde test dönemine ve plasebo testine bakmak şart.

## Benzetme

Bir sınıfta öğrencilerin ruh hâlini tahmin ediyoruz. Makaleler şöyle diyor: "Arkadaşlık ağını kullanınca tahmin iyileşiyor."

Biz şunu gördük: arkadaşlık ağını kullanmak, "sınıfın genel havasını" kullanmakla aynı kazancı veriyor. İsimleri karıştırılmış sahte bir arkadaşlık ağı da aynı işi görüyor. Asıl bilgi sınıfın genel havasında. Bu havayı daha esnek ölçmek tahmini biraz daha iyileştiriyor, ama "kim kimin arkadaşı" bilgisi bir şey katmıyor.

## Tez için anlamı

> Literatürdeki graf tabanlı oynaklık modellerinin raporladığı kazanç, haftalık sektöre özgü oynaklıkta büyük ölçüde ortak oynaklık faktöründen kaynaklanıyor. Ortak faktör kontrol edildiğinde ve plasebo graflarla karşılaştırıldığında, belirli sektör bağlantılarının tahmine katkısı bulunamıyor. Ortak faktörün doğrusal olmayan modellenmesi ise anlamlı bir kazanç sağlıyor.

Bu sonuç, iki makalenin de yapmadığı iki kontrolü ekliyor: ortak faktör çıtası ve plasebo graf. Bu yüzden tezin özgün katkısı olarak sunulabilir.

## Sonraki adım önerisi

- **Doğrusal olmayan ortak faktör modeli.** En umut verici yön bu. Tam graflı GNNHAR'ın sade bir sürümü, yani "ortalama oynaklığın doğrusal olmayan bir fonksiyonu", ayrıca kurulup test edilebilir.
- **Ekip kararı.** Hedefin oynaklık olması ve yeni çıtanın ("HAR + ortak oynaklık") ortak sözleşmeye eklenmesi.
