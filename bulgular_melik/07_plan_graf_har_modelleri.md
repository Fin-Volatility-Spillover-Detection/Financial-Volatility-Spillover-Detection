# 7. Plan: makalelerden alınan graf modelleri (önceden kayıt)

> **Bu plan, sonuçlara bakılmadan önce yazıldı (29 Kasım 2026).** Hipotezler, karar kuralları ve ayarlar burada sabitlendi. Sonradan yapılan her değişiklik bu dosyanın sonundaki "Değişiklik kaydı" bölümüne tarihiyle ve gerekçesiyle yazılır. Amaç, "sonuca bakıp yöntemi ayarlama" riskini önlemek.
>
> Kod ve sonuçlar: `oynaklik_graf_har_ghar_gnnhar_qlike/`. Makale özetleri: `06_makale_degerlendirmesi.md`.

## 7.1 Soru

Makale 1'in (DY grafı) ve Makale 2'nin (GHAR / GNNHAR, QLIKE) graf modelleri, haftalık sektöre özgü oynaklıkta:
1. HAR'ı geçiyor mu? Bu, makalelerin kurulumunun tekrarı.
2. **"HAR + ortak oynaklık" çıtasını (M2) geçiyor mu?** Bu, bizim asıl sorumuz ve katkımız.
3. Kazanç grafın **içeriğinden** mi geliyor, yoksa sadece "bir graf katmanı eklemekten" mi? Bunu düğüm etiketleri karıştırılmış plasebo graflarla ölçüyoruz.

## 7.2 Sabit kurallar

- **Veri:** `oynaklik_rv_ff3_haftalik_1985.csv`. Hedef `log(RV / n_gun × 5)`. 12 grup ana panel, 49 sektör ikincil panel. Grup tanımı önceki analizle aynı.
- **Ayrım:** `configs/config.yaml` ile aynı. Eğitim 1985–2012, doğrulama 2013–2018, test 2019–2026. Katsayılar eğitimde öğrenilir ve sabit kalır, makalelerdeki gibi aylık yeniden eğitim yapılmaz. Ayar seçimi ve erken durdurma yalnızca doğrulamada. Test tek sefer.
- **Tahmin ufukları:**
  - h = 1 hafta (ana).
  - h = 4 hafta (ikincil). Hedef log(gelecek 4 haftanın ortalama RV'si), doğrudan tahmin.
- **Girdiler:**
  - Kendi geçmişi (HAR): son 1, 4 ve 13 haftanın ortalama log RV'si.
  - Ortak oynaklık: 49 sektörün ortalama log RV'si ve piyasanın log RV'si, aynı HAR biçiminde.
- **Hata ölçüleri:**
  - **Ana ölçü QLIKE**, RV seviyesinde: RV/RV̂ − log(RV/RV̂) − 1.
  - İkincil: log RV'de MSE.
  - Log ölçeğinde MSE ile eğitilen modellerde seviye tahmini exp(f + s²/2) olarak alınır. s², her düğüm için o modelin eğitim artıklarının varyansı.
- **Anlamlılık:** Tek yönlü Diebold–Mariano testi. Haftalık kayıp, düğümler üzerinden ortalanır. Newey–West düzeltmesi 4 gecikmeyle (h = 4'te 8 gecikmeyle).

## 7.3 Graflar (yalnızca eğitim döneminden, bir kez)

| Kod | Graf | Kaynak |
|---|---|---|
| `kor` | Log RV'ler arasındaki Pearson korelasyonunun mutlak değeri, köşegen 0 | Makale 1, korelasyon grafı |
| `glasso` | Graphical Lasso (ceza katsayısı eğitim içi çapraz doğrulamayla), kenar 0/1, yönsüz | Makale 2 |
| `dy` | DY net ikili yayılma. W[i, j] = max(θ̃ᵢⱼ − θ̃ⱼᵢ, 0): j, i'ye net yayıcıysa kenar var. VAR derecesi BIC ile (en fazla 4). DY ufku **H = 4 hafta (ana)**, H = 1 ve H = 10 (duyarlılık). Bkz. değişiklik kaydı | Makale 1 |
| `dy_ortak` | Aynı hesap, ortak faktör (eğitimden tahmin edilen 1. temel bileşen) çıkarıldıktan sonra | Bizim ekimiz |

- Bütün graflar satır bazında normalize edilir: her düğümün gelen ağırlıklarının toplamı 1.
- **Plasebo graflar:** Her grafın düğüm etiketleri rastgele karıştırılır (W → PWPᵀ). Grafın yapısı aynı kalır (kaç kenar, ağırlık dağılımı), ama "kim kime bağlı" bilgisi bozulur. GHAR için 100, GNNHAR için 20 karıştırma.

## 7.4 Modeller

Her model iki şekilde eğitilir: log RV'de MSE ile ve QLIKE ile.

| Kod | Model | Not |
|---|---|---|
| M1 | HAR (kendi geçmişi) | Makalelerin referansı |
| M2 | HAR + ortak oynaklık | **Bizim çıtamız** |
| GHAR-G | HAR (+ ortak) + W·(son 1, 4, 13 hafta), doğrusal | Makale 2. Hem ortak oynaklıklı hem ortak oynaklıksız (makaledeki gibi) kurulur |
| GNNHAR-G | Kendi geçmişi ve ortak oynaklık doğrusal + ReLU(W·X·Θ)·γ. Θ bütün düğümlerde ortak, γ her düğümde ayrı | Makale 2, tek katman. Gizli boyut {3, 6, 9, 16, 32} arasından doğrulamada seçilir. 5 tohum |
| STG-Spillover | DCRNN + DY grafı | Makale 1. **Koşullu**, bkz. 7.6 |

## 7.5 Hipotezler ve karar kuralları

**Ana hipotez (H1):** 12 grup, h = 1 hafta. Doğrulamada seçilen graf ve ayarlarla, QLIKE ile eğitilmiş GNNHAR, QLIKE ile eğitilmiş M2'yi testte QLIKE'ta geçer.

"Graf işe yarıyor" demek için **üç koşulun hepsi** sağlanmalı:
1. Testte DM p < 0,05 (tek yönlü).
2. Gerçek grafın kazancı, plasebo grafların kazançlarının %95'lik diliminin üstünde.
3. Kazancın işareti 49 sektörde de aynı.

**İkincil sorular (keşif amaçlı, çoklu karşılaştırma olduğu için tek başına kanıt sayılmaz):**
- S1: Aynı modeller M2 yerine M1'e (yalnızca HAR) karşı ne kadar kazanç sağlıyor? Makalelerin raporladığı türden "graf kazancının" ne kadarının ortak oynaklıktan geldiği, iki kazanç arasındaki farktan okunur.
- S2: GHAR (doğrusal) için aynı test.
- S3: h = 4 hafta.
- S4: Hangi graf en iyi? Korelasyon, Graphical Lasso, DY ve ortak faktörü çıkarılmış DY karşılaştırılır.
- S5: QLIKE ile eğitmenin katkısı. M2 için QLIKE eğitimi ve MSE eğitimi karşılaştırılır.
- S6: Sakin ve çalkantılı dönem. Çalkantılı dönem, test haftalarında gerçekleşen ortak oynaklığın en yüksek %10'luk dilimi (sonradan etiket, yalnızca değerlendirme için). Ayrıca o gün bilinen ADS etiketiyle.
- S7: Bir düğümü çıkarma deneyi (Makale 1). 12 grupta net DY yayılması en yüksek ve en düşük düğüm çıkarılıp yeniden eğitilir.

## 7.6 Aşamalar

| Aşama | İş | Bitti mi |
|---|---|---|
| 0 | QLIKE altyapısı. Önceki modellerin (M0, M1, M2, Lasso-VAR, sinir ağı, Neural Granger) doğrulama ve test tahminleri QLIKE ile yeniden değerlendirilir. Seviyeye dönüşümde s², doğrulama artıklarından (yalnızca doğrulama ve test tahminleri kayıtlı olduğu için) | ✓ 29.11 |
| 1 | Grafların kurulması ve kaydedilmesi. Eğitimin iki yarısı arasında graf kararlılığı (Spearman) | ✓ 29.11 |
| 2 | M1, M2, GHAR (MSE ve QLIKE). Plasebo graflar | ✓ 29.11 |
| 3 | GNNHAR (MSE ve QLIKE), ayar seçimi, 5 tohum, plasebo graflar | ✓ 29.11 |
| 4 | H1 kararı ve ikincil sorular (S1–S7), grafikler, rapor | ✓ 29.11 |
| 5 (koşullu) | STG-Spillover (DCRNN). **Yalnızca** doğrulamada herhangi bir graf modeli M2'yi QLIKE'ta %0,5'ten fazla geçerse ve doğrulamada plasebo p < 0,10 ise kurulur. Aksi halde kurulmaz, gerekçesi raporlanır | ✓ 29.11 (koşul sağlandı, kuruldu) |
| 6 (isteğe bağlı) | Ekonomik değer: tahminlerle kurulan portföy (Makale 1) | |

## 7.7 Değişiklik kaydı

- **29.11.2026, Aşama 1'den önce, graflar hesaplanmadan:** DY ana ufku H = 1'den H = 4 haftaya çevrildi, H = 1 ve H = 10 duyarlılık olarak eklendi.
  - **Gerekçe:** H = 1'de genelleştirilmiş varyans ayrıştırması yalnızca aynı haftanın kalıntı kovaryansından oluşur. Bu durumda net ikili yayılma, gecikmeli (yönlü) etkiyi hiç içermez, yalnızca satır toplamı farklarını yansıtır.
  - Makale 1'in günlük verideki H = 5 gün tercihi, gecikmeli dinamiği içeriyordu. Haftalık veride bunun karşılığı H ≥ 2.
  - Bu karar Aşama 0'ın sonucundan bağımsız. Aşama 0 graf kullanmıyor.
- **29.11.2026, Aşama 3 sonuçları görüldükten SONRA eklendi (S8, sonradan eklenen kontrol):** GNNHAR'ın seçilen grafının yerine "tam graf" (her düğüme diğer bütün düğümler eşit ağırlıkla, yani kesitsel ortalama) konarak kazancın grafın içeriğinden gelip gelmediği test edildi.
  - **Gerekçe:** Plasebo graflar (düğüm etiketleri karıştırılmış) gerçek grafla aynı kazancı veriyordu.
  - Önceden kayıtlı bir hipotez değildir, bu yüzden açıklayıcı bir kontrol olarak raporlanır.
- **29.11.2026, Aşama 5 başlamadan önce:** Aşama 5 koşulu sağlandı. Doğrulamada M2'yi %0,5'ten fazla geçen ve doğrulama plasebo p < 0,10 olan modeller var: örneğin 12 grup, h = 4, MSE ile eğitilen GNNHAR (%2,1, p = 0,095) ve 49 sektör, h = 1 GNNHAR (p = 0,048).
  - **Kapsam hesaplama süresi yüzünden daraltıldı:** yalnızca 12 grup (ana hipotezin paneli) ve h = 1; gizli boyut 128 ve 64 yerine 64 ve 32; 3 tohum; 10 plasebo; erken durdurma 5 epoch'ta bir kontrol, 6 kontrol sabır.
  - Makale 1'in diğer ayarları korundu: 2 katmanlı DCGRU, dropout 0,5, öğrenme hızı 0,001.
  - Grafı DY dy_4. Karşılaştırma: tam graf ve plasebo graflar.
  - İki sürüm kuruldu: "makale gibi" (yalnızca DCRNN) ve "M2 üstüne".
- **29.11.2026, sonuç:** H1 reddedildi (bkz. `08_graf_har_sonuclari.md`). Aşama 6 (ekonomik değer) yapılmadı. Graf modelleri çıtayı geçmediği için önceliği düşük.
