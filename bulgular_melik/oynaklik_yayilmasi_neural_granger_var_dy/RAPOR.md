# Oynaklık yayılması ön analizi: VAR, Diebold–Yılmaz, Neural Granger

> Tarih: 28 Kasım 2026. Bu klasör **keşif amaçlı bir ön analizdir**, ekibin kesinleşmiş kararı değildir.
> `BASLANGIC.md` henüz güncellenmedi. Sonuç başarısız olsa da kayıt için tutuluyor.

## 1. Soru ve neden oynaklık

- Ekibin sonucu: haftalık FF3 getiri artıklarında AR, Zero'yu geçemiyor (test R² −%0,09, yön isabeti %50,5). Getiri yönünde öngörülebilirlik yok.
- Proje hedefi bu yüzden **sektöre özgü oynaklık** olarak ele alındı. Soru: "Bir sektörde (veya grupta) oynaklık arttığında, ertesi hafta başka bir sektörde de artıyor mu?"

## 2. Veri ve kurallar

- Girdi: `data/processed/oynaklik_rv_ff3_haftalik_1985.csv` (günlük FF3 artıklarının haftalık kareleri toplamı).
- Hedef: `log(RV / n_gun × 5)`. Kısa haftalar (4, 3 veya 1 işlem günü) günlük ortalamaya çevrilerek düzeltildi.
- Ortak oynaklık: 49 sektörün ortalama log oynaklığı + piyasanın (Mkt-RF) log gerçekleşen varyansı.
- İki düzey:
  - 49 sektör.
  - 12 ekonomik grup. Grup oynaklığı, üye sektörlerin RV ortalamasının logaritması. `Other` dışarıda.
- Ayrım `configs/config.yaml` ile aynı: eğitim 1985–2012, doğrulama 2013–2018, test 2019–2026. Bir hafta, tahmin edilen haftanın (t+1) tarihine göre bölüme atanır.
- Katsayılar ve ağırlıklar yalnızca eğitimde öğrenildi. Ayarlar ve erken durdurma doğrulamada seçildi. Test seçilen ayarlarla bir kez çalıştırıldı.

## 3. Modeller

| Kod | Model | Ne ölçer |
|---|---|---|
| M0 | Eğitim ortalaması | Oynaklıkta "Zero" karşılığı |
| M1 | HAR: kendi son 1, 4 ve 13 haftalık ortalaması (en küçük kareler) | Sektörün kendi geçmişi |
| M2 | HAR + ortak oynaklık | **Asıl çıta** |
| M4 | M2 + diğer düğümlerin gecikmeleri (Lasso-VAR) | Doğrusal ikili yayılma |
| N2 | Sinir ağı: kendi geçmişi + ortak oynaklık, diğer düğümler kapalı | Doğrusal olmamanın katkısı |
| NG | Neural Granger (cMLP, Tank ve ark. 2021) | Doğrusal olmayan ikili yayılma ve öğrenilen graf |

Neural Granger ayrıntıları:
- Her düğüm için ayrı bir küçük ağ (tek gizli katman, ReLU). Ağ, M2'nin artığını öğrenir.
- Diğer düğümlerden gelen her girişte group lasso cezası var. Kenar j → i, ağ i'nin j girişine ait ilk katman ağırlıklarının normu.
- Eğitim: düz gradyan inişi ve ardından ceza adımı (ISTA). Diğer düğümlerin giriş ağırlıkları ve çıkış katmanı sıfırdan başlar, böylece ağ M2 tahminiyle başlar.
- Ayar ızgarası: gecikme sayısı K ∈ {2, 4}, gizli katman boyutu H ∈ {8, 32}, ceza katsayısı λ ∈ {0; 0,0001; 0,0003; 0,0006; 0,001; 0,003}.
- Son model 5 tohumla eğitildi, tahminleri ortalandı.

**Diebold–Yılmaz (DY)** modele girmedi. Yalnızca öğrenilen grafları karşılaştırmak için kullanıldı:
- Yöntem: VAR(1) ve genelleştirilmiş varyans ayrıştırması, 10 haftalık ufuk.
- İki biçim: standart, ve ortak faktör (eğitimden tahmin edilen 1. temel bileşen) çıkarılmış.
- Tablolar eğitim ve test dönemleri için ayrı hesaplandı.

## 4. Sonuçlar

### 4.1 Tahmin: test 2019–2026 (404 hafta)

R², M2'ye göre hesaplandı. Pozitif değer M2'den iyi demek. p-değerleri tek yönlü Diebold–Mariano testinden (Newey-West, 4 gecikme).

| Model | 12 grup | 49 sektör |
|---|---|---|
| M1 HAR, eğitim ortalamasına göre R² | %44,2 | %34,7 |
| M2, HAR'a göre R² | +%5,2 (p = 0,04) | +%2,8 (p = 0,10) |
| M4 Lasso-VAR | +%0,07 (p = 0,32) | −%0,14 |
| N2 kendi + ortak sinir ağı | −%0,09 | +%0,13 (p = 0,14) |
| **NG Neural Granger** | **−%0,02** (p = 0,52) | **+%0,18** (p = 0,12) |
| NG plasebo p-değeri (20 kaydırma) | 0,43 | 0,095 |

Plasebo testinde diğer düğümlerin girdileri zamanda dairesel olarak kaydırılır (en az 104 hafta). Model bu sahte girdilerle yeniden eğitilir ve kazancı gerçek modelinkiyle karşılaştırılır.

### 4.2 Doğrulama sonuçları neden yanıltıcı

Doğrulama döneminde NG, M2'yi geçmiş görünüyordu: 12 grupta +%0,76 (DM p = 0,001), 49 sektörde +%0,22 (p = 0,003). Ama 12 grupta plasebo modeller de doğrulamada ortalama +%0,98 kazanç sağladı (plasebo p = 0,33). Sebep, ayar seçiminin ve erken durdurmanın doğrulama dönemine göre yapılması: bu ikisi doğrulama skorunu yapay olarak şişiriyor. Dürüst ölçüt test dönemi ve plasebo testi. Aynı uyarı, doğrulamada erken durdurma kullanan bütün sinir ağları (LSTM dahil) için geçerli.

### 4.3 Öğrenilen grafın kararlılığı

Aynı ayarlarla eğitimin iki yarısında (1985–1998 ve 1999–2012) ayrı graflar öğrenildi. Sabit epoch sayısı kullanıldı, erken durdurma yok.

| | 12 grup | 49 sektör |
|---|---|---|
| Kenar gücü korelasyonu (Spearman) | −0,07 | −0,005 |
| En güçlü kenarların örtüşmesi | 13 kenardan 2'si (rastgele beklenen 1,3) | 235 kenardan 32'si (rastgele beklenen 23,5) |
| Net yayıcı sıralaması korelasyonu | −0,22 | 0,06 |

Lasso-VAR'da da sonuç aynı: 12 grupta işaret uyumu %49, katsayı korelasyonu −0,05. 49 sektörde işaret uyumu %52, en güçlü 50 kenardan yalnızca 1'i iki yarıda da çıktı.

### 4.4 Diebold–Yılmaz

Eğitim dönemi:

| | Toplam yayılma | 1985–98 → 1999–2012 | İkili tablo, yarılar arası korelasyon |
|---|---|---|---|
| 12 grup, standart | %68 | %51 → %73 | 0,20 |
| 12 grup, ortak faktör çıkarılmış | %16 | %13 → %18 | 0,03 |
| 49 sektör, standart | %71 | %51 → %77 | 0,29 |
| 49 sektör, ortak faktör çıkarılmış | %20 | %20 → %25 | 0,11 |

- Ortak faktör (1. temel bileşen), log oynaklık varyansının %59'unu (12 grup) ve %36'sını (49 sektör) açıklıyor.
- Eğitim ile test DY tablolarının ikili korelasyonu: standart 0,29–0,32, ortak faktör çıkarılmış 0,07–0,25.
- NG ve Lasso-VAR grafları, eğitimdeki ortak faktörü çıkarılmış DY ile biraz örtüşüyor (49 sektörde Spearman 0,25–0,30). Bu örtüşme test dönemi DY tablosuyla sıfıra iniyor, yani aynı verideki aynı rastlantısal korelasyonları yakalıyorlar.

## 5. Sonuç

1. Haftalık sektöre özgü oynaklık **güçlü biçimde tahmin edilebilir**, ama bunun neredeyse tamamı sektörün **kendi geçmişinden** ve **ortak oynaklıktan** geliyor.
2. Ortak oynaklığın ötesinde, diğer sektörlerin geçmişi test döneminde anlamlı bir katkı sağlamıyor. Bu doğrusal (Lasso-VAR) ve doğrusal olmayan (Neural Granger) modellerin ikisi için de geçerli.
3. Öğrenilen "j → i" kenarları zamanda kararlı değil, ne 49 sektörde ne 12 grupta.
4. Standart DY yaklaşık %70 yayılma gösteriyor, ama bunun yaklaşık dörtte üçü ortak faktör.
5. Haftalık veride yayılma, belirli sektör çiftleri arasında değil, bütün sektörleri birlikte vuran ortak şoklar üzerinden gerçekleşiyor.

## 6. Sınırlılıklar

- Bütün sonuçlar tek bir ayrımdan (tek bir test dönemi) geliyor.
- Plasebo testi 20 kaydırmayla yapıldı, ulaşılabilecek en küçük p-değeri yaklaşık 0,048.
- FF3, büyük sektör şoklarının bir kısmını "piyasa" olarak çıkarabilir. Bulunan etkiler alt sınır olarak yorumlanmalı.
- DY'nin genelleştirilmiş varyans ayrıştırması, aynı hafta içindeki birlikte hareketi de yayılma olarak sayar. Ortak faktör çıkarıldıktan sonra kalan %16–20 için bir plasebo referansı henüz hesaplanmadı.
- 49 sektörde en iyi epoch 5.000 sınırına dayanmıştı. 20.000 epoch'a kadar eğitildiğinde sonuç değişmedi (doğrulama MSE'si 0,8698, en iyi epoch 5.760).
- Grup tanımları elle yapıldı. `GROUPS` sözlüğü `group_dy.py` içinde.

## 7. Dosyalar ve yeniden üretme

Betikler kendi klasörlerindeki `out/` dizinine yazar. Paket kurulu olmalı (`pip install -e .`). Repo kökünden:

```bash
python bulgular_melik/oynaklik_yayilmasi_neural_granger_var_dy/vol_check.py                       # 49 sektör ilk kontrol (sadece doğrulama, ekrana yazar)
python bulgular_melik/oynaklik_yayilmasi_neural_granger_var_dy/stability.py bulgular_melik/oynaklik_yayilmasi_neural_granger_var_dy/vol_check.py   # 49 sektör Lasso-VAR iki yarı kararlılığı
python bulgular_melik/oynaklik_yayilmasi_neural_granger_var_dy/group_dy.py                        # 12 grup tahmin + DY tabloları (eğitim/doğrulama)
python bulgular_melik/oynaklik_yayilmasi_neural_granger_var_dy/neural_granger.py --panel 12grup   # ~2,5 dk (Apple M3, CPU)
python bulgular_melik/oynaklik_yayilmasi_neural_granger_var_dy/neural_granger.py --panel 49sektor --sel-seeds 1   # ~20 dk
python bulgular_melik/oynaklik_yayilmasi_neural_granger_var_dy/ng_stability.py 12grup 2 8 0.0001 2010   # sabit epoch iki yarı kararlılığı
python bulgular_melik/oynaklik_yayilmasi_neural_granger_var_dy/ng_stability.py 49sektor 2 32 0 5000      # sona --uzun eklenirse 20000 epoch kontrolü de yapılır
python bulgular_melik/oynaklik_yayilmasi_neural_granger_var_dy/grafikler.py                               # grafikler/ altındaki PNG'ler
```

| Yol | İçerik |
|---|---|
| `out/ng_<panel>/sonuc_dogrulama.csv`, `sonuc_test.csv` | Bütün modellerin MSE ve R² değerleri |
| `out/ng_<panel>/diebold_mariano.csv` | İkili DM testleri (doğrulama ve test) |
| `out/ng_<panel>/tahmin_<model>_{val,test}.csv` | Haftalık tahminler (log oynaklık; Date + düğümler) |
| `out/ng_<panel>/kenarlar_NG.csv` | NG kenar güçleri (satır: etkilenen, sütun: etkileyen) |
| `out/ng_<panel>/kenarlar_NG_1985_1998.csv`, `kenarlar_NG_1999_2012.csv` | Eğitimin iki yarısında öğrenilen NG kenarları (kararlılık testi) |
| `grafikler/*.png` | Sonuç grafikleri (bkz. bölüm 8) |
| `out/ng_<panel>/izgara_NG.csv`, `izgara_N2.csv` | Ayar ızgarasının doğrulama sonuçları |
| `out/ng_<panel>/graf_karsilastirma.csv` | NG, Lasso-VAR ve DY graflarının karşılaştırması |
| `out/ng_<panel>/ozet.json` | Seçilen ayarlar, tohum sonuçları, plasebo, kararlılık |
| `out/dy_*.csv` | DY tabloları ve net yayıcı özetleri (eğitim dönemi) |
| `out/tahmin_12grup.csv`, `out/kenarlar_M4_12grup.csv` | `group_dy.py` çıktıları (yalnızca doğrulama) |
| `loglar/` | Çalıştırmaların tam ekran çıktıları |

## 8. Grafikler

Analizler sırasında grafik üretilmedi. Aşağıdakiler, kaydedilen tablolardan sonradan `grafikler.py` ile üretildi.

| Dosya | Ne gösteriyor |
|---|---|
| `grafikler/01_test_kazanci.png` | Test döneminde Lasso-VAR, sinir ağı ve Neural Granger'ın "HAR + ortak oynaklık" modeline göre ek R²'si ve DM p-değerleri. Hiçbiri çıtayı anlamlı biçimde geçmiyor. |
| `grafikler/02_dogrulama_test_plasebo.png` | Neural Granger'ın gerçek kazancı ile plasebo (kaydırılmış girdi) ortalamasının doğrulama ve testte karşılaştırması. Doğrulamadaki kazancın şişkin olduğunu gösteriyor. |
| `grafikler/03_dy_toplam_yayilma.png` | DY toplam yayılma: standart ve ortak faktör çıkarılmış hali. |
| `grafikler/04_kenar_haritalari_12grup.png` | 12 grup için Neural Granger, standart DY ve ortak faktörü çıkarılmış DY kenar ısı haritaları. |
| `grafikler/05_kenar_kararliligi.png` | Neural Granger kenar güçlerinin 1985–98 ve 1999–2012 arasındaki sıra karşılaştırması. Noktalar köşegen etrafında değil, rastgele dağılıyor. |
| `grafikler/06_tahmin_ornegi_test.png` | Test döneminde Finans ve Enerji grupları için gerçekleşen oynaklık, "HAR + ortak oynaklık" ve Neural Granger tahminleri. |
