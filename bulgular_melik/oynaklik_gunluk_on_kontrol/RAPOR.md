# Ön kontrol: günlük veriye geçmek aynı haftanın yönünü verir mi?

> 29 Kasım 2026. Betik: `gun_ici_hafta_ici.py` (repo kökündeki `.venv` ile, bu klasörün içinden, ~5 sn). Çıktı: `gun_ici_hafta_ici.log`, `gun_ici_hafta_ici_ciftler.csv`.

## Soru

Haftalık veride "aynı hafta" birlikte hareket eden sektörlerin hareketinin ne kadarı **aynı gün** oluyor, ne kadarı **farklı günlerde** ("dün A, bugün B")?

Günlük veri yön bilgisini yalnızca ikinci durumda verir. Aynı gün olan hareketin yönü günlük veride de görünmez; bunun için gün içi veri gerekir.

## Kurulum

- **Veri:** günlük FF3 artıkları (`artik_ff3_gunluk_1985.csv`), yalnızca eğitim dönemi (1985–2012, 7060 gün).
- **Oynaklık vekili:** |günlük artık|. Gün içi veri olmadığı için günlük RV hesaplanamıyor.
- **Ortak faktör:** her gün kesitsel ortalama |artık| ve |piyasa| çıkarılır. Bu ikisi |artık| varyansının %19'unu açıklıyor.
- **Ölçü:** çapraz korelasyonlar c_k = corr(x_t, y_{t+k}). Haftalık kovaryansın gecikme ayrışımından aynı gün payı hesaplanır.

## Sonuçlar

| | Aynı gün payı | 1 gün gecikme (iki yön) | Gecikme 2–4 |
|---|---|---|---|
| Bütün çiftler (ortalama) | **%77** | \|c1\| 0,020 | \|c\| 0,019–0,020, gecikmeyle azalmıyor |
| Hardw–Chips | %41 | +0,113 / +0,118 | +0,084, +0,082, +0,073 |
| Steel–Mines | %50 | +0,043 / +0,064 | +0,060, +0,069, +0,059 |
| Banks–Fin | %52 | +0,052 / +0,040 | +0,019, +0,026, +0,022 |
| MedEq–Drugs | %48 | +0,050 / +0,062 | +0,041, +0,035, +0,039 |

1. **Birlikte hareketin çoğu aynı gün oluyor** (bütün çiftlerde %77). Bu kısmın yönü günlük veride de görünmez.
2. **Farklı günlere yayılan kısım yönsüz ve kalıcı.**
   - Güçlü çiftlerde "A dün → B bugün" ile "B dün → A bugün" neredeyse eşit.
   - Korelasyon 1. günden 4. güne neredeyse azalmıyor.
   - Bu, "dün A'ya gelen şok bugün B'ye geçti" gibi bir **yayılmanın** değil, iki sektörün birlikte yavaşça yükselip alçalan **ortak alt sektör oynaklığının** işareti.
3. **Yön asimetrisi zayıf.** Bütün çiftlerin %11,6'sında 1 günlük asimetri nominal 2 standart hatayı aşıyor (gürültüde %5 beklenir). Ama volatilite kümelenmesi standart hatayı küçük gösterdiği için bu fark güvenilir değil.

## Beklenti

Günlük veriye geçmek yön sorusuna büyük olasılıkla cevap vermez. Birlikte hareketin çoğu aynı gün oluyor, kalan kısım da yönsüz. Yön ancak **gün içi** (dakikalık) veriyle sınanabilir. Bu veri projede yok.

Sınırlı bir günlük test yine de yapılabilir: kendi gecikmeleri ve ortak faktör kontrol edilerek, "dün j → bugün i" Granger testi, plasebo ile. Bu yapılmadı.
