# 11. Aynı hafta içinde yayılma var mı? (basit anlatım)

> 29 Kasım 2026. Teknik ayrıntılar: `oynaklik_ayni_hafta_lingam_rigobon/RAPOR.md`. Önceden kayıtlı plan: `10_plan_ayni_hafta_yayilma.md`. Grafikler: `oynaklik_ayni_hafta_lingam_rigobon/grafikler/`.

## Kısaca

**Hayır, ortak faktörün ötesinde bulunamadı.** Şimdiye kadarki modeller yalnızca geçmiş haftalara bakıyordu. Bu sefer aynı hafta içindeki etkiye baktık. Sonuç aynı: işe yarayan şey belirli "j → i" bağlantıları değil, ortak oynaklık.

Bu kez ortak oynaklığın iki katmanı var:
- bütün piyasanın ortak oynaklığı,
- aynı alt sektördeki şirketlerin (örneğin donanım ve çip) ortak oynaklığı.

## Ne yaptık?

1. **Şokları ayırdık.** Her sektörün bu haftaki oynaklığından, geçmiş haftalardan tahmin edilebilen kısmı çıkardık. Geriye kalan "sürpriz" kısma **şok** diyoruz.
2. **Yönsüz ağ:** Ortak faktör (piyasa) verilmişken hangi sektörlerin şokları aynı hafta birlikte hareket ediyor?
3. **Yön:** İki farklı yöntemle "kim kimi etkiliyor" sorusuna baktık.
   - **LiNGAM:** Şokların dağılımının şeklinden yönü çıkarır.
   - **Rigobon:** Kötü dönemlerde şokların büyümesinden yönü çıkarır (ADS rejimleriyle).
4. **Yapı testi:** Eğitimde bulunan ağ, 2019–2026'da da işe yarıyor mu? Ağı kullanan model ile yalnızca "piyasa + bütün sektörlerin ortalaması" çıtasını karşılaştırdık.
   - Hem doğrusal model hem graf modeli (GNN) kurduk.
   - İsimleri karıştırılmış sahte graflarla da karşılaştırdık.

Bu bir tahmin değil. "Diğer sektörlerin bu haftaki şokunu bilseydik" diye soruyoruz. Amaç yapıyı sınamak.

## Ne bulduk?

**1. Ağ dönemden döneme tutmuyor.**
Birlikte hareket eden sektör çiftleri var. Ama 1985–98'de güçlü olan çiftler, 1999–2012'de güçlü değil. Önceden belirlediğimiz eşik 0,5'ti, uyum 0,18–0,44 arasında kaldı.

**2. Yön bulunamıyor.**
- **Rigobon:** 35 bağlantının hiçbirinde güvenilir bir yön vermedi. Kötü dönemlerde bütün şoklar benzer oranda büyüyor, bu da yönü ayırt etmeyi imkânsız kılıyor.
- **LiNGAM:** Birkaç bağlantıda yön verdi. Ama verinin iki yarısında aynı yönü bulmadı.

**3. 12 grupta ağ hiçbir şey katmıyor.**
Ağı kullanan bütün modeller (doğrusal, GNN, sahte graf) testte çıtayla aynı ya da biraz kötü. GNN doğrulamada %1,9 kazandırdı, testte bu kazanç kayboldu. Bunu önceki analizlerde de görmüştük.

**4. 49 sektörde küçük bir yapı var, ama kaynağı "aynı gruptaki sektörler".**
- GNN, çıtayı %0,4 geçti ve sahte grafların hepsinden iyiydi.
- En güçlü bağlantılara baktığımızda hepsi aynı alt sektördendi: donanım–çip, çelik–madencilik, ilaç–tıbbi cihaz, banka–finans.
- Çıtaya yalnızca "aynı gruptaki diğer sektörlerin ortalamasını" ekledik. Bu tek başına %1,3 kazandırdı, yani grafın üç katı.
- Grup ortalaması eklendikten sonra graf hiçbir şey katmadı.

## Benzetme

Sınıf örneğine dönersek: Bir öğrencinin bugünkü ruh hâlini sınıfın genel havası açıklıyor. Bunun üstüne, **aynı sıradaki arkadaşlarının** havası da biraz açıklıyor.

Ama "Ali'nin keyfi kaçınca Ayşe'nin de kaçıyor" gibi belirli, yönlü bir etki bulamadık. Aynı sıradakiler birlikte iyi ya da kötü oluyor, o kadar.

## Tez için anlamı

> Haftalık sektöre özgü oynaklıkta, ne gecikmeli ne de aynı hafta içinde, ortak faktörlerin ötesinde kararlı ve yönlü bir sektörler arası yayılma ağı bulunamadı. Aynı hafta yapısı iki katmanlı bir ortak faktörle açıklanıyor: piyasa geneli ve alt sektör grubu.

Bu "pivot" için gereken koşul sağlanmadı. Ama tezin ana bulgusunu güçlendiriyor: hem gecikmeli hem aynı hafta etkisine bakıldı, ikisinde de sonuç aynı.

## Sonraki adım önerisi

- **Hiyerarşik ortak faktör modeli.** Piyasa artı alt sektör grubu: hem gecikmeli tahminde hem aynı hafta yapısında işe yarayan tek parça bu. Graf olarak ifade edilirse bir **küme (blok) grafı**. "Graf modeli" çizgisinden devam edilecekse en savunulabilir yön bu.
- **Günlük veri.** Hafta içindeki yön ancak günlük veriyle gecikmeye dönüşür. Bu analizin varsayımlara dayanan yöntemleri (LiNGAM, Rigobon) haftalık veride yön veremedi.
