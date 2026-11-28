# Ekonomik rejimlere göre oynaklık yayılması: ADS, Diebold–Yılmaz, Neural Granger

> Tarih: 28 Kasım 2026. Keşif amaçlı ön analiz, ekibin kesinleşmiş kararı değildir. `BASLANGIC.md` güncellenmedi.
> Önceki adım: `bulgular_melik/oynaklik_yayilmasi_neural_granger_var_dy/`. Oradaki modellerin tahminleri burada yeniden kullanıldı.

## 1. Soru

Önceki analizin sonucu şuydu: ortalamada, ortak oynaklığın ötesinde kararlı bir ikili (sektörden sektöre) yayılma bulunamadı. Bu analiz şunu soruyor:

> Ekonomi kötüyken yayılma değişiyor mu? İkili etkiler belki yalnızca kriz dönemlerinde var, ve bütün dönemlerin ortalaması bunu gizliyor olabilir.

## 2. Veri ve rejim tanımı

- **ADS:** Aruoba–Diebold–Scotti iş koşulları endeksi, Philadelphia Fed. `data/raw/ads_index_gunluk.csv` (kaynak ve uyarılar `data/raw/README.md`'de). Haftalık değer, haftanın 7 takvim gününün ortalaması.
- **Rejim tanımı, sonuçlara bakılmadan sabitlendi:**
  - **Ana tanım:** haftalık ADS ≤ −1, "kötü hafta". 1985–2026'da 122 hafta: eğitimde 109, doğrulamada 0, testte 13 (11'i 2020 Şubat–Mayıs, 2'si 2021 Şubat).
  - **Sağlamlık tanımları:** ADS < 0 (haftaların %54'ü) ve NBER resesyon haftası (176 hafta).
- **Geleceğe bakma önlemi:** Güncel ADS sonradan düzeltilir. Bu yüzden yalnızca haftaları etiketlemek için kullanıldı, hiçbir modele girdi olmadı.
  - Testte rejime göre çalışan bir model denendiğinde (C2), etiket **o gün bilinen** ADS'den alındı. Kaynak, Philadelphia Fed'in vintage arşivi (2008-12'den itibaren haftalık yayınlar).
  - `veri/ads_gercek_zamanli.csv`, her yayın tarihinde bilinen son 7 günün ADS ortalaması. Üreten betik `veri/ads_vintage_ozet.py`.
  - O gün bilinen ve sonradan düzeltilmiş etiketler haftaların %98,1'inde aynı. Ama testteki kötü haftalar farklı: o gün bilinen etikete göre 11, düzeltilmiş etikete göre 13 hafta, ve bunlar kısmen farklı haftalar.
- **Oynaklık serileri ve ayrım** önceki analizle aynı: log(RV / n_gun × 5), 12 grup ve 49 sektör; eğitim 1985–2012, doğrulama 2013–2018, test 2019–2026.
- **Yayılmanın başladığı hafta:** Bir haftanın rejimi, yayılmanın başladığı haftanın (VAR'da t → t+1 geçişinde t'nin) rejimidir.

## 3. Yöntemler

- **A. Rejime göre DY.** Yalnızca kötü haftalardan başlayan (y_t → y_t+1) çiftlerle bir VAR(1) kurulur, bunun üzerinden genelleştirilmiş varyans ayrıştırmasıyla DY hesaplanır (10 haftalık ufuk). İyi haftalar için de aynısı yapılır.
  - Hem standart hem ortak faktörü çıkarılmış DY hesaplandı. Ortak faktör, eğitimden tahmin edilen 1. temel bileşen. Ayrıca bu bileşenin rejim içindeki varyans payı ölçüldü.
  - **Plasebo:** Rejim etiketleri zamanda dairesel kaydırılır. Böylece aynı sayıda ve aynı şekilde kümelenmiş sahte "kötü haftalar" oluşur: 12 grupta 300, 49 sektörde 120 kaydırma. Bu önemli, çünkü az gözlemle kurulan bir VAR yayılmayı mekanik olarak şişirir.
- **B. Krizler arası tekrar.** Kötü dönemin ortak faktörü çıkarılmış ikili DY tablosu iki kez hesaplandı: 1985–2005 krizlerinden (45 hafta) ve 2006–2026 krizlerinden (77 hafta). İki tablo karşılaştırıldı.
- **C. Tahmin.** Önceki analizdeki modellerin (Lasso-VAR, sinir ağı, Neural Granger) kötü ve iyi haftalardaki başarısı, "HAR + ortak oynaklık" (M2) modeline göre ölçüldü.
- **C2. Kötü haftalara özel Lasso-VAR.** Yalnızca eğitimdeki 109 kötü haftayla fit edildi. Ceza katsayısı önceki analizde seçilen değer, yeniden seçilmedi. Testte yalnızca o gün bilinen ADS ≤ −1 olan haftalarda uygulandı, diğer haftalarda M2 kullanıldı.
- **D. Kayan pencereli DY.** 12 grup, 104 haftalık pencere, 4 haftada bir. Her pencerede standart DY, pencereye özgü 1. temel bileşen çıkarılmış DY, ortak faktör payı ve pencerenin ortalama ADS'si hesaplandı.

## 4. Sonuçlar

### A. Kötü dönemlerde toplam yayılma (eğitim 1985–2012)

| | Standart DY: kötü / iyi | p | Ortak faktörü çıkarılmış DY: kötü / iyi | p |
|---|---|---|---|---|
| 12 grup, ADS ≤ −1 | %76 / %65 | **0,02** | %30 / %15 | 0,26 |
| 49 sektör, ADS ≤ −1 | %85 / %66 | **0,02** | %71 / %19 | 0,13 |
| 12 grup, ADS < 0 | %72 / %61 | **0,02** | %19 / %15 | **0,01** |
| 49 sektör, ADS < 0 | %75 / %64 | **0,02** | %26 / %23 | 0,12 |
| 12 grup, NBER resesyonu | %71 / %65 | 0,27 | %28 / %15 | 0,18 |
| 49 sektör, NBER resesyonu | %77 / %66 | 0,12 | %56 / %19 | **0,02** |

- **Standart DY**, kötü dönemlerde açıkça daha yüksek (p ≈ 0,02). Ortak faktörün payı da kötü dönemlerde daha büyük: ADS < 0 tanımında 12 grupta 0,63'e karşı 0,52 (p = 0,06), 49 sektörde 0,40'a karşı 0,30 (p = 0,05).
- **Ortak faktörü çıkarılmış DY**, kötü dönemlerde nokta tahmini olarak hep daha yüksek. Ama ana tanımda bu fark plasebonun içinde kalıyor (p = 0,13–0,26). Çok az kötü hafta olduğu için büyük görünen farkların bir kısmı tahmin gürültüsü. Örneğin 49 sektörde %71, 109 haftayla 49 değişkenli bir VAR'dan geliyor.
- **2013–2026'da tekrar etmiyor.** ADS < 0 tanımıyla 2013–2026'da kötü ve iyi dönem arasında fark yok (p = 0,34–0,68). Ana tanımla bu dönemde yalnızca 13 kötü hafta var, VAR kurulamadı.

### B. Kötü dönem ikili tablosu krizler arasında tekrar ediyor mu?

12 grup, ortak faktörü çıkarılmış DY. 1985–2005 krizleri ile 2006–2026 krizleri arasındaki Spearman korelasyonu **0,04**. Plasebo ortalaması 0,00, p = 0,40. Karşılaştırma için, iyi dönem tablosu kendi yarıları arasında 0,21 korelasyon gösteriyor.

**Düzeltme: bu test kararsız, iki ağın farklı olduğunu göstermiyor.** İlk sürümde buradan "kriz ağı krizden krize değişiyor" sonucu çıkarılmıştı. Bu yanlıştı. Testin gücü sonradan şöyle kontrol edildi (`b_guc.py`):

- Bütün kötü haftalardan tek bir VAR tahmin edildi.
- Bu VAR'dan, **iki yarıda birebir aynı ağa sahip** sahte kriz haftaları üretildi, 500 kez.
- Her seferinde aynı 45 ve 77 haftalık yarılarla aynı karşılaştırma yapıldı.

Sonuç: ağ iki yarıda aynı olsa bile beklenen korelasyon **0,00**, %90 aralığı **[−0,47, 0,50]**. Gözlenen 0,04 bu dağılımın tam ortasında.

Yani 45 ve 77 kriz haftasıyla, ortak faktörü çıkarılmış ikili tablolardaki gerçek farklar tahmin gürültüsünün yanında görünmez kalıyor. Bu test "aynı ağ" ile "farklı ağ" arasında **ayrım yapamıyor**. Doğru ifade şu: **"Bu veriyle kriz dönemlerinin ikili yayılma ağı güvenilir biçimde tahmin edilemiyor."** Ağın tekrar edip etmediği bilinmiyor.

### C. Kötü haftalarda tahmin (test 2019–2026)

R², M2'ye göre.

| | 12 grup NG | 12 grup N2 | 49 sektör NG | 49 sektör N2 |
|---|---|---|---|---|
| Düzeltilmiş ADS, 13 kötü hafta | +%4,6 (p = 0,11) | +%4,0 (p = 0,12) | +%3,7 (p = 0,10) | +%3,0 (p = 0,10) |
| O gün bilinen ADS, 11 kötü hafta | −%1,2 (p = 0,74) | −%1,5 (p = 0,79) | −%0,5 (p = 0,72) | −%0,3 (p = 0,66) |
| İyi haftalar (391–393) | ≈ 0 | ≈ 0 | +%0,04 – +%0,20 | ≈ 0 |

- **Sonucun işareti, hangi haftaların "kötü" sayıldığına göre tersine dönüyor.** Gerçekte tahmin yapan biri yalnızca o gün bilinen etiketi kullanabilir, ve o etiketle kazanç yok.
- **Kazancın kaynağı diğer sektörler değil.** Neural Granger'ın (NG) kazancı, diğer sektörleri hiç görmeyen sinir ağınınkiyle (N2) neredeyse aynı. Kazanç, kriz haftalarında doğrusal olmayan modellerin oynaklık sıçramasını biraz daha iyi izlemesinden geliyor.
- **Doğrulamada kötü hafta yok**, dolayısıyla bu dönemde rejime göre değerlendirme yapılamadı.

**C2. Kötü haftalara özel Lasso-VAR:** Testin o gün bilinen kötü haftalarında M2'ye göre −%7,5 (12 grup) ve −%58 (49 sektör). 109 haftayla fit edilen çapraz katsayılar ezberleniyor ve yeni krizde işe yaramıyor.

### D. Zaman içinde yayılma

12 grup, 104 haftalık pencere:

- **Standart DY**, pencerenin ortalama ADS'si ile **−0,63** korelasyonlu: ekonomi kötüleştikçe yayılma artıyor. Ortak faktör payının korelasyonu da **−0,65**.
- **En yüksek yayılma** 2008-11 ile 2009-04 arasında biten pencerelerde, %82–83. 2020 sonrası pencerelerde de %75'e çıkıyor.
- **Ortak faktörü çıkarılmış DY** neredeyse düz seyrediyor (%23–33). ADS ile korelasyonu yalnızca **−0,28**.
- Pencereler örtüştüğü için bu korelasyonların anlamlılığı test edilmedi. Sonuç betimleyici.

## 5. Sonuç

Önceden "en olası" diye beklenen sonuç çıktı: **B. Krizlerde ortak hareket artıyor.**

1. **Ekonomi kötüleştiğinde sektör oynaklıkları daha çok birlikte hareket ediyor.** Standart DY yayılması ve ortak faktörün payı belirgin biçimde artıyor: eğitimde plasebo p ≈ 0,02, zaman içinde korelasyon yaklaşık −0,6. Bu "ne zaman" sorusuna net bir cevap.
2. **Krizlerde ortak hareketin ötesinde ikili yayılmanın arttığına dair kanıt zayıf ve tutarsız.**
   - Nokta tahminleri yüksek, ama ana tanımda plasebo testinden geçmiyor.
   - Anlamlı çıkan iki durum var (12 grupta ADS < 0, 49 sektörde NBER), ama bunlar tanıma bağlı.
   - 2013–2026'da tekrar etmiyor.
3. **Kriz dönemlerinin ikili yayılma ağı bu veriyle güvenilir biçimde tahmin edilemiyor.** Krizler arası korelasyon 0,04, ama güç kontrolü gösterdi ki ağ aynı olsaydı da beklenen değer yaklaşık 0. Ağın krizden krize değişip değişmediği bilinmiyor (bkz. B).
4. **Kriz haftalarında da diğer sektörlere bakmak tahmini iyileştirmiyor**, özellikle o gün bilinen etiketlerle. Kriz haftalarına özel bir model ise ciddi biçimde kötüleşiyor.

Tez için anlamı: Kriz dönemlerinde sektörler arası "yayılma" artıyor gibi görünüyor, ama bu artış büyük ölçüde bütün sektörleri birlikte vuran ortak şokun büyümesi. Belirli sektörlerin birbirini sürüklediği bir kriz ağı bu veriyle tespit edilemedi. Bunun sebebi, böyle bir ağın olmaması da olabilir, kriz haftası sayısının çok az olması da.

## 6. Sınırlılıklar

- **Kriz sayısı az.** Ana tanımla 4 kriz kümesi var (1990–91, 2001, 2005 sonu, 2008–09); testte 2020 ve 2021 Şubat. Testte kötü hafta sayısı 11–13, istatistiksel güç çok düşük.
- **Ortak faktör tanımı.** Rejim DY'sinde ortak faktör, bütün eğitimden tahmin edilen 1. temel bileşen. Kayan pencerede ise her pencereye özgü. Bu yüzden iki analizin "ortak faktörü çıkarılmış" değerleri doğrudan karşılaştırılamaz.
- **Gözlem sayısı ve sahte yayılma.** Kötü dönem VAR'ları az gözlemle kurulduğu için DY yayılması mekanik olarak şişer. Plasebo testi bunu hesaba katıyor, ama tek başına bakılan nokta tahminleri yanıltıcı olabilir.
- **Vintage arşivinde ölçek.** Arşivin ilk sürümlerinde endeksin ölçeği güncel sürümden farklı (örneğin 1960 değerleri). Yine de 2008 sonrasındaki yıllık ortalamalar birbirine yakın, bu yüzden aynı −1 eşiği kullanıldı.
- **Plasebo sayısı.** Plasebo testlerinde 120–300 kaydırma kullanıldı. Ana tanım dışındaki satırlarda kaydırma sayısı üçte bire indi (12 grupta 100, 49 sektörde 40).

## 7. Dosyalar ve yeniden üretme

Repo kökünden çalıştırılır. Önceki klasörün çıktılarını kullanır.

```bash
python bulgular_melik/oynaklik_ads_rejim_dy_neural_granger/ads_rejim.py      # ~10 sn
python bulgular_melik/oynaklik_ads_rejim_dy_neural_granger/grafikler.py
python bulgular_melik/oynaklik_ads_rejim_dy_neural_granger/b_guc.py         # B testinin gücü (ağ aynı olsaydı beklenen korelasyon)
# veri/ads_gercek_zamanli.csv'yi yeniden üretmek için (openpyxl gerekir, arşiv ~200 MB):
python bulgular_melik/oynaklik_ads_rejim_dy_neural_granger/veri/ads_vintage_ozet.py ADS_All_Vintages-zip.xlsx veri/ads_gercek_zamanli.csv
```

| Yol | İçerik |
|---|---|
| `out/haftalik_ads_rejim.csv` | Haftalık ADS (düzeltilmiş ve o gün bilinen), NBER etiketi ve üç rejim etiketi |
| `out/A_rejim_dy.csv` | Rejime göre DY, ortak faktör payı ve plasebo p-değerleri |
| `out/B_kriz_tekrari.csv`, `out/B_dy_adj_kotu_*.csv` | Kriz dönemi ikili tablolar ve krizler arası korelasyon |
| `out/C_rejim_tahmin.csv` | Modellerin kötü ve iyi haftalardaki başarısı (doğrulama, test; iki etiket türü) |
| `out/C2_kotu_donem_lasso_var.csv` | Kötü haftalara özel Lasso-VAR |
| `out/D_kayan_dy.csv` | Kayan pencereli DY, ortak faktör payı ve ADS |
| `grafikler/01_ads_rejimler.png` | ADS, kötü haftalar ve NBER resesyonları |
| `grafikler/02_rejim_dy.png` | Kötü ve iyi dönemlerde toplam yayılma |
| `grafikler/03_kayan_dy_ads.png` | Zaman içinde yayılma, ortak faktör payı ve ADS |
| `grafikler/04_kotu_hafta_tahmin.png` | Test dönemindeki kötü haftalarda tahmin başarısı |
| `b_guc.py`, `loglar/b_guc.log` | B testinin güç kontrolü: ağ iki yarıda aynı olsaydı beklenen korelasyon |
| `loglar/ads_rejim.log` | Tam ekran çıktısı |
