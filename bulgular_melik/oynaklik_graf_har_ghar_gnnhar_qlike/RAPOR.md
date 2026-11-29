# Makalelerden alınan graf modelleri: GHAR, GNNHAR, STG-Spillover ve QLIKE

> 29 Kasım 2026. Keşif amaçlı analiz, ekip kararı değildir.
> **Önceden kayıtlı plan:** `../07_plan_graf_har_modelleri.md`. Plandan sapmalar o dosyanın değişiklik kaydında.
> Makale özetleri: `../06_makale_degerlendirmesi.md`. Basit anlatım: `../08_graf_har_sonuclari.md`.

## 1. Kurulum (özet)

- **Veri ve hedef:** Haftalık sektöre özgü log oynaklık, `log(RV / n_gun × 5)`. 12 grup ana panel, 49 sektör ikincil panel.
- **Ayrım:** Eğitim 1985–2012, doğrulama 2013–2018, test 2019–2026. Katsayılar eğitimde sabitlendi, makalelerdeki gibi aylık yeniden eğitim yapılmadı. Test tek sefer.
- **Tahmin ufukları:** h = 1 hafta (ana) ve h = 4 hafta (gelecek 4 haftanın ortalama RV'si).
- **Hata ölçüleri:** **QLIKE** (ana, RV seviyesinde) ve log RV'de MSE. Modeller hem MSE hem QLIKE ile eğitildi.
- **Referanslar:** M1 = HAR (makalelerin referansı), **M2 = HAR + ortak oynaklık (bizim çıtamız)**.
- **Graflar** (yalnızca eğitimden, `out/graflar/`):
  - `kor`: korelasyon.
  - `glasso`: Graphical Lasso.
  - `dy_1`, `dy_4`, `dy_10`: DY net ikili yayılma, Makale 1'in grafı, farklı ufuklarla.
  - `dy_ortak`: ortak faktörü çıkarılmış DY.
- **Plasebo:** Düğüm etiketleri karıştırılmış graflar (W → PWPᵀ). GHAR'da 100 (49 sektörde 50), GNNHAR'da 20 karıştırma.

## 2. Sonuçlar

### Aşama 0: QLIKE ile önceki modeller (test, h = 1)

| | 12 grup | 49 sektör |
|---|---|---|
| M2'nin M1'e (HAR) göre QLIKE değişimi | **−%7,8** | **−%4,7** |
| Neural Granger'ın M2'ye göre değişimi | −%0,3 (p = 0,26) | −%0,4 (p = 0,07) |

**Yalnızca ortak oynaklığı eklemek, makalelerin graf modelleriyle raporladığı kazanç kadar (QLIKE'ta yaklaşık %4, ortalama mutlak hatada %3–4) kazandırıyor.**

### Aşama 1: Grafların kararlılığı (eğitimin iki yarısı arasında Spearman)

| | kor | glasso | dy_1 | dy_4 | dy_10 | dy_ortak |
|---|---|---|---|---|---|---|
| 12 grup | 0,12 | −0,07 | 0,48 | 0,25 | 0,26 | −0,01 |
| 49 sektör | 0,27 | 0,09 | 0,39 | 0,25 | 0,27 | 0,02 |

Standart DY grafı orta düzeyde kararlı. Ortak faktör çıkarılınca kararlılık kayboluyor, önceki analizle tutarlı.

### Ana hipotez (H1): reddedildi

12 grup, h = 1, QLIKE ile eğitim. Doğrulamada seçilen graf `dy_1`, gizli boyut k = 6.

| Koşul | Sonuç | Sağlandı mı |
|---|---|---|
| 1. Testte M2'yi geçiyor, DM p < 0,05 | −%1,0, p = 0,24 | Hayır |
| 2. Gerçek graf, plasebo grafların %95'lik diliminin üstünde | Gerçek kazanç %0,34, plasebo ortalaması %0,34, p = 0,62 | Hayır |
| 3. 49 sektörde aynı işaret | −%0,5 (p = 0,055, plasebo p = 0,33) | Evet |

**Karar:** "Graf işe yarıyor" denemez.

### İkincil sorular (keşif amaçlı)

**S1: Makalelerin kurulumu ve bizim çıtamız** (test, h = 1, QLIKE; `grafikler/01_...`)

| HAR'a göre QLIKE değişimi | 12 grup | 49 sektör |
|---|---|---|
| M2: yalnızca ortak oynaklık | −%6,6 | −%4,0 |
| GHAR-glasso, ortaksız (Makale 2 gibi) | −%7,2 | −%3,2 |
| GNNHAR, ortaksız (Makale 2 gibi) | −%5,2 | −%6,5 |
| GNNHAR, ortak ile | −%7,6 | −%4,5 |
| GNNHAR, **tam graf** (yalnızca kesitsel ortalama), ortaksız | −%7,1 | −%7,3 |

Makale kurulumunda (referans HAR) graf modelleri %3–7 kazanç gösteriyor, ama aynı büyüklükte kazanç yalnızca ortak oynaklığı eklemekle de elde ediliyor.

**S2: GHAR** (doğrusal; test, h = 1, QLIKE; M2'ye göre)

| Graf | 12 grup | 49 sektör |
|---|---|---|
| kor | −%0,4 (DM p = 0,24 · plasebo p = 0,01) | +%0,6 |
| glasso | −%0,6 (0,18 · 0,03) | +%3,0 |
| dy_1 / dy_4 / dy_10 | +%1,5 … +%1,7 (plasebodan kötü) | +%2,2 … +%3,3 |
| dy_ortak | −%0,5 (0,13 · 0,02) | +%1,1 |

- 12 grupta korelasyon, Graphical Lasso ve ortak faktörü çıkarılmış DY grafları plasebodan iyi, ama M2'den farkları anlamlı değil.
- **Makale 1'in grafı (standart DY), her iki panelde de M2'yi kötüleştiriyor.**
- 49 sektörde ortak oynaklıkla birlikte bütün GHAR modelleri kötü.

**S3: h = 4 hafta.** 12 grupta GHAR (korelasyon, Graphical Lasso, ortak faktörü çıkarılmış DY) M2'ye göre −%1,2 ile −%1,5 arasında kazanç sağlıyor (DM p = 0,08–0,12). GNNHAR'ın seçilen modeli ise testte kazanç sağlamıyor: QLIKE ile eğitilen −%0,1, MSE ile eğitilen +%2,1. 49 sektörde GNNHAR −%0,5 (p = 0,23). Anlamlı bir sonuç yok.

**S4: Hangi graf en iyi?** Tutarlı bir kazanan yok. Doğrulamada seçilen graf, panele, ufka ve kayıp fonksiyonuna göre değişiyor (dy_1, kor, dy_ortak). Testteki sıralama da doğrulamadakinden farklı.

**S5: QLIKE ile eğitmek.** QLIKE ile eğitilen modelin test QLIKE'ı, MSE ile eğitilene göre:
- M1 için −%1,1 ile +%0,3 arası,
- M2 için +%0,6 ile +%1,1 arası, yani biraz daha kötü.

Tutarlı bir kazanç yok. Makale 2'nin "QLIKE ile eğitmek büyük katkı sağlar" bulgusu burada tekrarlanmadı. Muhtemel sebep: biz zaten log ölçeğinde çalışıyoruz ve seviyeye dönüşümde yanlılık düzeltmesi uyguluyoruz. (Tablo: `out/asama2_ghar.csv`.)

**S6: Sakin ve çalkantılı dönem** (`grafikler/03_...`). GNNHAR, gerçekleşen oynaklığın en yüksek %10'luk test haftalarında M2'den iyi: 12 grupta −%7,8, 49 sektörde −%2,7. Sakin haftalarda ise biraz kötü. O gün bilinen ADS ≤ −1 olan 11 haftada M2'den kötü: 12 grupta +%3,6. Makale 2'nin "doğrusal olmayan yayılma çalkantılı dönemde işe yarar" bulgusuyla uyumlu. Ama çalkantılı dönem etiketi sonradan bilinen bir bilgi.

**S7: Bir düğümü çıkarma deneyi (Makale 1).** Net yayıcı en güçlü grup (döngüsel tüketim) çıkarılınca kalanların hatası %0,46 artıyor. En büyük net alıcı (metal/madencilik) çıkarılınca hata %0,08 azalıyor. Makale 1'deki yönle aynı, ama etki çok küçük.

**S8: Tam graf (sonradan eklenen kontrol)** (`out/asama4_tam_graf.csv`)

| Test, h = 1, QLIKE, M2'ye göre | 12 grup | 49 sektör |
|---|---|---|
| GNNHAR, seçilen graf, ortak ile | −%1,0 (p = 0,24) | −%0,5 (p = 0,055) |
| GNNHAR, **tam graf**, ortak ile | −%1,2 (p = 0,19) | −%0,7 (p = 0,051) |
| GNNHAR, tam graf, **ortaksız** | −%0,5 (p = 0,34) | **−%3,4 (p < 0,001)** |

- **Belirli bağlantılar içermeyen tam graf, seçilen graf kadar ya da ondan daha iyi.** GNNHAR'ın kazancı "kim kime bağlı" bilgisinden değil, komşuların oynaklığının doğrusal olmayan bir ortalamasından geliyor. Bu da ortak faktörün daha esnek bir biçimi.
- 49 sektörde bu esnek ortak faktör, bizim doğrusal ortak oynaklık çıtamızı anlamlı biçimde geçiyor (−%3,4). **Graf modellerinin işe yarayan tek parçası bu.**

### Aşama 5: STG-Spillover (Makale 1)

**Kurulum:** 12 grup, h = 1. 2 katmanlı DCGRU (64 ve 32), dropout 0,5, 3 tohum. Graf: DY net ikili yayılma (`dy_4`). Kapsam daraltmasının gerekçesi plan değişiklik kaydında. Test, M2'ye göre QLIKE (`grafikler/05_stg_spillover.png`):

| Sürüm | QLIKE ile eğitim | MSE ile eğitim |
|---|---|---|
| Makale gibi (yalnızca DCRNN), DY grafı | +%4,1 (HAR'a göre −%2,8) | +%1,4 (HAR'a göre −%6,5) |
| Makale gibi, tam graf | eğitilemedi* | eğitilemedi* |
| M2 üstüne, DY grafı | +%0,6 (doğrulamada −%1,7, p = 0,03) | +%0,3 (doğrulamada −%1,8) |
| M2 üstüne, **tam graf** | **−%1,1** (p = 0,058) | −%0,3 (p = 0,17) |
| Plasebo (M2 üstüne, DY; testte gerçek kazanç) | −%2,0 · plasebo ortalaması +%1,3 · p = 1,00 | −%1,3 · +%0,1 · p = 0,91 |

\* Hiç kenar ayrımı olmayan tam grafla saf DCRNN, doğrulamada başlangıç tahmininin (eğitim ortalaması) ötesine geçemedi. Hata, eğitim ortalaması modeline (M0) yakın. Bu bir eğitim başarısızlığı, raporlanıyor ama yorumlanmıyor.

**Yorum:**
- **Makale 1'in kurulumu tekrarlandı.** Saf DCRNN ve DY grafı, HAR'a göre %2,8 (QLIKE ile eğitim) ve %6,5 (MSE ile eğitim) kazanç sağlıyor. Bu, Makale 1'deki %3–4'lük kazançla uyumlu.
- **Ama ortak oynaklık çıtasının (M2) altında kalıyor:** M2'den +%1,4 ile +%4,1 daha kötü.
- **M2 üstüne kurulduğunda DY grafı testte bir şey katmıyor**, ve düğümleri karıştırılmış plasebo graflar gerçek DY grafından daha iyi (p = 0,91–1,00).
- **En iyi STG yine tam graflı sürüm** (−%1,1, p = 0,058). GNNHAR'daki (S8) bulguyla aynı: kazanç, belirli bağlantılardan değil ortak faktörün esnek modellenmesinden geliyor.
- **Doğrulama yine yanıltıcı.** DY grafı doğrulamada M2'yi %1,7 geçip (p = 0,03) testte geride kaldı.

## 3. Sonuç

1. **Ana hipotez reddedildi.** Makalelerden alınan graf modelleri, haftalık sektöre özgü oynaklıkta "HAR + ortak oynaklık" çıtasını testte anlamlı biçimde geçmiyor. Kazançları, düğüm etiketleri karıştırılmış graflardan da ayırt edilemiyor.
2. **Makalelerin raporladığı türden kazanç bizde de var, ama kaynağı ortak oynaklık.** Referans HAR olduğunda graf modelleri %3–7 kazanç gösteriyor. Aynı kazancı ortak oynaklık tek başına sağlıyor.
3. **Makale 1'in grafı (standart DY) tahmini kötüleştiriyor.** Doğrusal GHAR'da M2'ye göre +%1,5 ile +%3,3 arası. Makale 1'in kendi modelinde (STG-Spillover) de HAR'ı geçiyor ama M2'nin altında kalıyor, ve M2 üstüne kurulduğunda plasebodan kötü. Bu, önceki bulguyla tutarlı: standart DY'nin "yayılması" büyük ölçüde ortak faktör.
4. **İşe yarayan tek yön: ortak faktörü doğrusal olmayan biçimde modellemek.** Tam graflı GNNHAR, 49 sektörde M2'yi %3,4 geçiyor (p < 0,001). Tam graflı STG de 12 grupta en iyi STG sürümü. Kazanç en çok çalkantılı haftalarda. Bu, tez için yeni ve sağlam bir yön, ama bir "ağ" bulgusu değil.
5. **Doğrulama skoru yine şişkin.** Doğrulamada %1–2 olan kazançlar testte %0–1'e iniyor. Plasebo testleri de doğrulamada geçip testte geçmiyor.

## 4. Dosyalar

| Dosya | İçerik |
|---|---|
| `ortak.py` | Veri, HAR girdileri, ayrım, QLIKE, DM testi |
| `asama0_qlike.py` | Önceki modellerin QLIKE ile değerlendirilmesi |
| `asama1_graflar.py` | Graflar ve kararlılık → `out/graflar/` |
| `asama2_ghar.py` | M1, M2, GHAR ve plasebo → `out/asama2_*.csv`, `out/ghar_tahmin_*.npz` (git'te yok, yeniden üretilir) |
| `asama3_gnnhar.py` | GNNHAR → `out/asama3_*.csv`, `out/gnnhar_tahmin_*.npz` (git'te yok) |
| `asama4_rejim.py`, `asama4_ek_kontroller.py` | S6, S7, S8 |
| `asama5_stg.py` | STG-Spillover (DCRNN) |
| `grafikler.py` → `grafikler/` | Grafikler |
| `loglar/` | Ekran çıktıları |

Çalıştırma sırası: klasörün içinden `python asama0_qlike.py`, sonra 1, 2, 3, 4 ve 5, en son `grafikler.py`. Önceki iki klasörün çıktılarını kullanır.
