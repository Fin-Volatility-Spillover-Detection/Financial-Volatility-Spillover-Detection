# 13. Sektör grupları gelecek haftayı tahmin ediyor mu? (basit anlatım)

> 29 Kasım 2026. Teknik ayrıntılar: `oynaklik_blok_graf_ghar_gnnhar/RAPOR.md`. Önceden kayıtlı plan: `12_plan_blok_graf.md`. Grafik: `oynaklik_blok_graf_ghar_gnnhar/grafikler/01_blok_graf_test.png`.

## Kısaca

**Hayır.** Aynı gruptaki sektörler aynı hafta içinde birlikte hareket ediyor (`11`). Ama grubun geçmiş haftaları, gelecek haftanın oynaklığını "HAR + ortak oynaklık" çıtasından daha iyi tahmin etmiyor.

## Ne yaptık?

Chips örneğiyle anlatalım. Chips'in gelecek haftaki oynaklığını tahmin ederken çıtaya (Chips'in kendi geçmişi, bütün sektörlerin ortalaması ve piyasa), Teknoloji grubundaki diğer sektörlerin (Hardw, Softw, LabEq, BusSv) son 1, 4 ve 13 haftalık ortalama oynaklığını ekledik.

- **Gruplar:** İlk günden beri kullandığımız, elle kurulmuş 12 grup (tablo `12_plan_blok_graf.md`'de). Karşılaştırma için bir de veriden kümeleme yaptık.
- **Modeller:** Doğrusal model (GHAR) ve graf sinir ağı (GNNHAR).
- **Kontroller:**
  - **Rastgele gruplar:** Aynı büyüklükte, üyeleri rastgele seçilmiş gruplar, örneğin Chips + Beer + Gold.
  - **Grupsuz tam graf:** Her sektör bütün sektörlere bağlı.

## Ne bulduk?

**1. Doğrusal modelde grup terimi tahmini kötüleştiriyor.**
Test döneminde hata %0,6 arttı, doğrulamada da arttı. Rastgele gruplar da aynı ölçüde kötüleştirdi.

**2. GNNHAR'da küçük bir kazanç var, ama gruptan gelmiyor.**
- GNNHAR, gerçek gruplarla çıtayı %0,4–0,9 geçti.
- Ama grupsuz tam graf da benzer kazancı verdi (%0,7'ye kadar). Rastgele gruplar da gerçek gruplar kadar iyiydi.
- Yani kazanç "kimin hangi grupta olduğu" bilgisinden değil, önceki analizde bulduğumuz doğrusal olmayan ortak faktörden geliyor (`08`).

**3. Veriden kümeleme düzgün gruplar vermedi.**
31 sektörü tek kümeye topladı. Bu da sektörlerin geçmişten gelen ortak hareketinin büyük ölçüde "herkes birlikte" olduğunu gösteriyor.

## Benzetme

Aynı sıradaki öğrenciler bugün birlikte iyi ya da kötü oluyor. Ama "dün senin sıranın havası nasıldı" bilgisi, "dün sınıfın havası nasıldı" bilgisinin ötesinde, yarınki ruh hâlini tahmin etmeye yardım etmiyor.

## Tez için anlamı

> Alt sektör grupları aynı hafta içinde ortak faktörün ötesinde birlikte hareket ediyor, ama bu bilgi ileriye dönük tahmin gücüne dönüşmüyor. Gecikmeli tahminde yararlı olan tek bilgi, sektörün kendi geçmişi ve piyasa genelindeki ortak oynaklık.

Bununla projede denenen graf türleri tamamlandı:
- korelasyon,
- Graphical Lasso,
- DY,
- ortak faktörü çıkarılmış DY,
- Neural Granger,
- LiNGAM,
- tam graf,
- sektör kümeleri.

Hiçbiri, ortak oynaklığın ötesinde kararlı bir tahmin katkısı vermedi.
