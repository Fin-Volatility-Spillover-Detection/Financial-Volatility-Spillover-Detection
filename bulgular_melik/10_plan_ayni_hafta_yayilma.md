# 10. Plan: aynı hafta içindeki yayılma (önceden kayıtlı)

> 29 Kasım 2026. Bu plan sonuçlara bakmadan önce yazıldı. Sonradan yapılan her değişiklik en alttaki değişiklik kaydına yazılır. Kod ve sonuçlar: `oynaklik_ayni_hafta_lingam_rigobon/`.

## Neden bu analiz?

Şimdiye kadarki bütün tahmin modelleri yalnızca **geçmiş haftalara** baktı ("j'nin geçen haftası → i'nin gelecek haftası"). Hiçbiri, ortak oynaklık çıtasını anlamlı biçimde geçemedi (`03`, `08`).

Haftalık veride yayılma hafta içinde oluyorsa gecikmeli modeller onu göremez. Aynı haftanın birlikte hareketi DY'de var, ama yönsüz ve çoğu ortak faktör (`02`).

Bu analizin sorusu: **Ortak faktör kontrol edildikten sonra, aynı hafta içinde şok hangi sektörden hangisine geçiyor?** Bu bir tahmin sorusu değil, yapı sorusu.

Aynı haftanın değerleri gelecek haftayı tahmin eden bir modele girdi yapılmaz, çünkü bu geleceğe bakmak olur. Aşama 3 ve 4'teki modeller "diğer sektörlerin bu haftaki şoku bilinirken i'nin bu haftaki şoku ne olur?" sorusunu cevaplar. Bu bir **yapı testidir**, tahmin modeli değildir.

## Veri ve şoklar

- **Paneller:**
  - **Ana panel 12 grup**, aynı gruplar (`group_dy.py`).
  - **İkincil panel 49 sektör.** Rigobon 49 sektörde uygulanmaz (aşağıda).
- **Ortak faktör düğümü:** piyasa log oynaklığı (MKT) ayrı bir düğüm olarak eklenir. 12 grupta 13 düğüm, 49 sektörde 50 düğüm olur.
  - Kesitsel ortalama düğüm olarak kullanılmaz: sektörlerin doğrusal bir bileşimi olduğu için LiNGAM'ı bozar.
  - MKT'nin ortak şokun ne kadarını yakaladığı Aşama 0'da raporlanır.
- **Şoklar:**
  - Log RV üzerinde VAR(p) kurulur. p, BIC ile en fazla 4 seçilir (DY ile aynı kural).
  - Katsayılar **yalnızca eğitimden** (1985–2012) tahmin edilir.
  - Doğrulama ve test haftalarının şokları bu sabit katsayılarla hesaplanır.
  - Şoklar eğitim standart sapmasıyla ölçeklenir.
- **Ayrım** config ile aynı: eğitim 1985–2012, doğrulama 2013–2018, test 2019–2026. Test bir kez, en sonda çalıştırılır.
- **Rejimler:**
  - Ana rejim: haftalık ADS ≤ −1 (`oynaklik_ads_rejim_dy_neural_granger/out/haftalik_ads_rejim.csv`). Eğitimde 109 kötü hafta var. ADS yalnızca etiket olarak kullanılır.
  - Sağlamlık rejimi: bir önceki haftanın MKT log oynaklığı eğitimin %75'lik diliminin üstünde.

## Aşama 0: ön koşullar

| Kontrol | Ölçüt | Sağlanmazsa |
|---|---|---|
| Normal dışılık (LiNGAM'ın varsayımı) | Şokların en fazla biri normal dağılıyor olabilir: Jarque–Bera p < 0,01 olan şok sayısı ≥ N − 1 | LiNGAM sonuçları "varsayım sağlanmadı" notuyla raporlanır, yön kanıtı sayılmaz |
| Rejimler arası değişen varyans (Rigobon'un varsayımı) | Σ_kötü ≠ Σ_sakin, Box M testi p < 0,05 | Rigobon yorumlanmaz |
| Rigobon özdeğerlerinin ayrışması (zayıf tanımlama) | Önyüklemede (200 tekrar) şok–değişken eşleşmesinin nokta tahminiyle aynı kalma oranı raporlanır. Kenar yönü yalnızca önyükleme yön olasılığı ≥ 0,8 ise sayılır | Kenar "belirsiz" sayılır |
| MKT düğümünün ortak şoku yakalaması | Sektör şoklarının kesitsel ortalamasının MKT şokuyla R²'si raporlanır | Yalnızca raporlanır. Düşükse kenarlar ortak faktörü taşıyor olabilir, yorumda belirtilir |

## Aşama 1: yönsüz aynı hafta ağı ("kim kiminle birlikte hareket ediyor")

- **Kısmi korelasyon:** diğer bütün düğümler ve MKT verilmişken, şoklar arasındaki kısmi korelasyon.
  - 12 grupta örnek kovaryansın tersinden hesaplanır, Fisher z testi ve Benjamini–Hochberg (%5) uygulanır.
  - 49 sektörde Graphical Lasso (eğitim içi 5 katlı çapraz doğrulama) kullanılır.
- **Kararlılık:** kısmi korelasyonların köşegen dışı elemanları arasındaki Spearman korelasyonu.
  - (a) 1985–1998 ile 1999–2012 arasında,
  - (b) eğitim ile 2013–2026 arasında. Bu, yapının eğitimden sonra da tutup tutmadığını gösterir. Burada yalnızca yapıya bakılır, tahmin yapılmaz.
- **H1′ (yönsüz yapı var):** ölçütün üç koşulu var.
  - 12 grupta BH sonrası en az 5 anlamlı kenar var.
  - (a) Spearman ≥ 0,5.
  - (b) Spearman ≥ 0,5.
- **Sağlamlık:**
  - MKT düğümü olmadan.
  - Şok olarak "HAR + ortak oynaklık" (M2) artıkları.

## Aşama 2: yön

- **VAR-LiNGAM (ana yöntem):**
  - DirectLiNGAM (Shimizu ve ark. 2011, Hyvärinen–Smith ikili ölçüsü) eğitim şoklarına uygulanır. Kendi kodumuzla yazılır.
  - Etki matrisi B₀, nedensel sırada öncekilere uyarlamalı Lasso (BIC) ile tahmin edilir.
  - Yön olasılığı, 13 haftalık bloklarla yapılan önyüklemeden hesaplanır: 12 grupta 200 tekrar, 49 sektörde 100 tekrar.
- **Rigobon (bağımsız kontrol, yalnızca 12 grup):**
  - Σ_sakin = BBᵀ ve Σ_kötü = BΛBᵀ kabul edilir. B, genelleştirilmiş özdeğer ayrışmasıyla bulunur.
  - Şoklar değişkenlere Macar algoritmasıyla eşlenir (en büyük tepki). Köşegen 1'e normalize edilir.
  - Yön: |B̂_ij| > |B̂_ji| ise j → i.
  - Önyükleme 200 tekrar.
- **Kenar kümesi:** Aşama 1'de anlamlı çıkan kenarlar. Yön yalnızca önyükleme yön olasılığı ≥ 0,8 ise "güvenli" sayılır.
- **H2a (yön tanımlanabiliyor):** iki koşulun ikisi de sağlanmalı.
  - (i) İki yöntemin de güvenli olduğu kenarlarda LiNGAM ve Rigobon yön uyuşma oranı şans düzeyinin (%50) üstünde. Tek yönlü binom testi p < 0,05, en az 10 kenar.
  - (ii) LiNGAM'ın 1985–1998 ve 1999–2012 yarılarındaki yönleri, iki yarıda da güvenli olan kenarlarda şanstan fazla uyuşuyor (binom p < 0,05).
- **Sağlamlık:** Rigobon'da sağlamlık rejimi (oynaklık rejimi).

## Aşama 3: yapı testi (doğrusal, dönem dışı)

Hedef: i'nin bu haftaki şoku u_i,t. Bütün katsayılar eğitimden tahmin edilir. Doğrulamada ayar seçilmez (seçilecek ayar yok). Doğrulama ve test raporlanır.

| Model | Girdiler (hepsi aynı hafta) |
|---|---|
| C1 (çıta) | MKT şoku + diğer düğümlerin şoklarının ortalaması (i hariç) |
| C2 (yönlü graf) | C1 + LiNGAM grafındaki ebeveynlerin şokları |
| C2r (ters graf) | C1 + LiNGAM grafındaki çocukların şokları |
| C4 (yönsüz graf) | C1 + Aşama 1'deki komşuların şokları |
| C5 (tam) | C1 + diğer bütün düğümlerin şokları (kısıtsız) |
| Plasebo | C2, düğüm etiketleri karıştırılmış graf (W → PWPᵀ), 100 tekrar |

- **Ölçüt:** C1'e göre MSE oranı ve tek yönlü Diebold–Mariano testi (Newey–West, 4 gecikme). Kayıp, haftalık düğüm ortalamasıdır.
- **H2b (yapı dönem dışında işe yarıyor):** iki koşul da sağlanmalı.
  - C2, testte C1'den iyi: DM p < 0,05.
  - Gerçek graf plasebodan iyi: plasebo p < 0,05.
- **Yorum kuralı:**
  - H2a ve H2b birlikte sağlanırsa: "yönlü aynı hafta yayılma ağı var ve dönem dışında tutuyor". **Pivot koşulu bu.**
  - Yalnızca C4 sağlanırsa: "yönsüz yapı var, yön kanıtlanamadı".
  - C2r'nin C2'ye yakın olması doğrusal modelde beklenir. Bu yüzden yön kanıtı sayılmaz, yalnızca raporlanır.

## Aşama 4: graf modeli (GNN, koşulsuz çalıştırılır)

- **Yapı:** GNNHAR ile aynı tasarım (`asama3_gnnhar.py`).
  - Girdi: komşu şoklarının normalize edilmiş toplamı (Âu_t) ve C1 girdileri.
  - İki katmanlı, gizli boyut 16, ReLU, ortak Θ, düğüme özgü γ.
  - C1'in üstüne kurulur, γ sıfırdan başlar.
- **Eğitim:** MSE, Adam, doğrulamaya göre erken durdurma, 5 tohum.
- **Graflar:** LiNGAM (ebeveyn), Aşama 1 (yönsüz), tam graf, 20 plasebo.
- **Başarı:** gerçek graf hem C1'den (DM p < 0,05) hem tam graftan iyi, plasebo p < 0,05.
- **Neden koşulsuz:** Aşama 3 başarısız olsa bile graf modeli eğitilir ve sonucu kaydedilir.

## Sınırlar (önceden)

- LiNGAM gizli ortak neden olmadığını varsayar. Petrol fiyatı gibi ortak bir neden iki sektörü birlikte etkiliyorsa, bu bir "yayılma" kenarı gibi görünebilir.
- Rigobon, şokların yapısının (B) rejimler arasında sabit kaldığını varsayar.
- Aşama 3 ve 4 tahmin değildir. Çıkacak sonuç "bu yapı dönem dışında da görülüyor" diye okunur.
- Bulunan kenarlar FF3 artıkları üzerinde olduğu için alt sınır olarak yorumlanır.

## Durum

| Aşama | Durum |
|---|---|
| 0 Ön koşullar | ✓ Normal dışılık eşiğin altında (12 grupta 10/13, 49 sektörde 48/50). Box M sağlandı, ama Rigobon tanımlaması zayıf (eşleşme kararlılığı 0,25–0,31). MKT, ortak şokun yalnızca %12–14'ünü yakalıyor |
| 1 Yönsüz ağ | ✓ **H1′ sağlanmadı.** Spearman 0,23 / 0,44 (12 grup), 0,18 / 0,24 (49 sektör) |
| 2 Yön | ✓ **H2a sağlanmadı.** Rigobon 0/35 güvenli yön, LiNGAM yarılar arasında uyuşmuyor |
| 3 Yapı testi | ✓ **H2b sağlanmadı.** 12 grupta kazanç yok. 49 sektörde −%0,52 (DM p 0,005), plasebo p 0,059 |
| 4 GNN | ✓ 12 grupta başarısız. 49 sektörde ölçüt sağlandı (−%0,43, plasebo p 0,048 → 100 plaseboyla 0,0099), ama ek kontrol bu kazancın grup ortak faktöründen geldiğini gösterdi |

**Sonuç:** Pivot koşulu (H2a ve H2b) sağlanmadı. Ayrıntılar: `oynaklik_ayni_hafta_lingam_rigobon/RAPOR.md`, `11_ayni_hafta_sonuclari.md`.

## Değişiklik kaydı

1. **Ön koşul sağlanmadığında yine de çalıştırma.** LiNGAM ve Rigobon ön koşulları tam sağlanmadı. Plan gereği iki yöntem de çalıştırıldı, sonuçlar yön kanıtı sayılmadı.
2. **GNN plasebosu 20'den 100'e çıkarıldı (sonradan, sonuç görüldükten sonra).** 20 plaseboyla ulaşılabilecek en küçük p değeri 0,048. 49 sektörde gerçek graf bütün plasebolardan iyi çıktığı için, p'yi daha hassas ölçmek amacıyla 100 plaseboyla tekrarlandı. Ana tablo 20 plaseboyla kaldı.
3. **Grup ortak faktörü kontrolü (sonradan eklendi).** 49 sektörde bulunan kenarlar alt sektör çiftleriydi (Hardw–Chips, Steel–Mines). Bunun "çift" mi "grup ortak faktörü" mü olduğunu ayırmak için `asama5_ek_grup_faktoru.py` eklendi. Sonuca bakıldıktan sonra eklendiği için doğrulayıcı değil, açıklayıcı kontroldür.
