# 14. Plan: transformer modelleri, iTransformer ve PatchTST (önceden kayıtlı)

> 29 Kasım 2026. Bu plan sonuçlara bakmadan önce yazıldı. Sonradan yapılan her değişiklik en alttaki değişiklik kaydına yazılır. Kod ve sonuçlar: `oynaklik_transformer_itransformer_patchtst/`.

## Neden bu analiz?

- **Hocanın isteği:** Hoca toplantıda zaman serisi transformer'larını önerdi. Ara sunum için de "bir LSTM, bir transformer, bir graf modeli" beklentisi var.
- **Bizim soruya uygunluk:** iTransformer (Liu ve ark. 2024) her sektörü ayrı bir token olarak ele alıyor ve dikkat mekanizması **sektörler arasında** çalışıyor. Model kendi içinde "kim kime ne kadar dikkat ediyor" tablosu, yani **kendi kendine öğrenilen bir graf** üretiyor. Bu, şimdiye kadar denemediğimiz tek graf türü (`GRAF_CALISMALARI_RAPORU.md`, bölüm 5).

**Soru:** Sektörler arası dikkat, "HAR + ortak oynaklık" (M2) çıtasının ötesinde gelecek haftanın oynaklığını tahmin etmeye yardım ediyor mu?

## Hedefler, hedef olmayanlar, kaçınılacaklar

- **Hedefler:**
  - Sunum tablosuna adil karşılaştırılmış bir transformer sonucu.
  - Kazancın kaynağını (sektörler arası bilgi mi, yalnızca güçlü bir zaman modeli mi) ayırt etmek.
  - Dikkat tablosunu bir graf olarak sınamak.
- **Hedef olmayanlar:** Büyük transformer'lar (Informer, TFT, Autoformer). Hazır kütüphaneler.
- **Kaçınılacaklar:**
  - Teste bakarak ayar seçmek.
  - Doğrulamadaki kazancı başarı diye sunmak.
  - Dikkat ağırlıklarını "nedensellik" diye yorumlamak.

## Veri ve ayrım

Altyapı önceki analizlerle aynı: `oynaklik_graf_har_ghar_gnnhar_qlike/ortak.py`.

- **Hedef:** haftalık log oynaklık `log(RV / n_gun × 5)`.
  - h = 1 (ana).
  - h = 4: gelecek 4 haftanın ortalama RV'sinin logu.
- **Paneller:** 12 grup (ana) ve 49 sektör.
- **Ayrım:** eğitim 1985–2012, doğrulama 2013–2018, test 2019–2026.
  - Bir satır, tahmin edilen son haftanın tarihine göre bölüme atanır (`rows`).
  - Katsayılar eğitimde, ayar ve erken durdurma doğrulamada belirlenir. Test bir kez çalıştırılır.
- **Girdi:** her serinin son L haftalık log oynaklığı.
  - Seriler eğitim ortalaması ve standart sapmasıyla ölçeklenir.
  - Piyasa log oynaklığı (MKT) ek bir token olarak girer. Bu token tahmin edilmez.
  - İlk L − 1 haftada eksik geçmiş, ilk değer tekrarlanarak doldurulur.

## Modeller

| Kod | Model | Sektörler arası bilgi |
|---|---|---|
| **iT** | iTransformer: her token, L haftalık serinin doğrusal gömmesi (L → d). Encoder (çok başlı dikkat + ileri besleme + LayerNorm), sonra d → 1 izdüşüm. Token sırası için konum kodlaması yok | Var (dikkat) |
| **iT-öz** | Aynı model, dikkat maskesiyle her token yalnızca kendine bakıyor | Yok (kontrol) |
| **PatchTST** | Her sektör ayrı (kanal bağımsız), ortak ağırlıklar. Geçmiş 4 haftalık yamalara bölünür, yamalar arasında zamansal dikkat çalışır (Nie ve ark. 2023) | Yok (standart transformer kontrolü) |

Her model iki kurulumda eğitilir:
- **Makale gibi (tek başına):** Çıktı, sektörün ölçeklenmiş hedefi. Sonra eğitim ölçeğine geri çevrilir.
- **M2 üstüne:** f = f_M2 + model çıktısı. Çıkış katmanı sıfırdan başlar, yani model M2 tahminiyle başlar. GNNHAR ve STG ile aynı tasarım.

**Eğitim:**
- Kayıp: log hedefte MSE. QLIKE ile eğitim önceki analizde kazanç vermedi (`08`, S5).
- Seviyeye dönüşüm exp(f + s²/2). s², eğitim artıklarının varyansı.
- Adam (lr 0,001), ağırlık azaltma 1e-4, yığın 64, en fazla 200 epoch.
- Erken durdurma: doğrulama QLIKE'ı, sabır 10 epoch.

**Ayar ızgarası** (her model ve kurulum kendi ayarını doğrulamada seçer, 1 tohum):

| Ayar | Değerler |
|---|---|
| Geçmiş uzunluğu L | 13, 26, 52 |
| Gizli boyut d | 32, 64 |
| Katman sayısı | 1, 2 |

- Sabit: 4 dikkat başlığı, dropout 0,2.
- Son model, seçilen ayarla 5 tohumun ortalaması.

## Değerlendirme

- **Ölçü:** QLIKE (seviye).
- **Testler:** M1 (HAR), M2 ve iT-öz'e karşı tek yönlü Diebold–Mariano (Newey–West; h = 1'de 4 gecikme, h = 4'te 8).
- **Zaman kaydırma plasebosu** (12 grup ve 49 sektör, h = 1, iT M2 üstüne, 10 tekrar):
  - Her token için iki akış var: gerçek seriyle ve zamanda dairesel kaydırılmış seriyle (rastgele, en az 104 hafta).
  - Token i kendi bilgisini gerçek akıştan, diğer token'ların bilgisini kaydırılmış akıştan alır. Model aynı kapasiteyle ve senkronu bozulmuş bilgiyle yeniden eğitilir.
  - Düğüm isimlerini karıştırmak burada anlamsız, çünkü iTransformer token sırasından etkilenmiyor.

## Hipotez ve karar kuralı

**Ana hipotez H4:** 12 grup, h = 1, iT M2 üstüne, testte:
- (i) M2'den iyi: DM p < 0,05.
- (ii) iT-öz (M2 üstüne) hâlinden iyi: DM p < 0,05.

İkisi birden sağlanırsa: "sektörler arası dikkat, ortak oynaklığın ötesinde tahmin bilgisi taşıyor". Plasebo p ayrıca raporlanır, destekleyici.

**İkincil sorular** (yalnızca destekleyici):
- **S1, makale gibi kurulum:** iT, PatchTST ve iT-öz, HAR ve M2'ye göre. Sunum tablosunun ana satırları bunlar.
- **S2:** 49 sektör.
- **S3:** h = 4.
- **S4, dikkat grafı:** Son modellerin son katmanındaki dikkat ağırlıkları (başlıkların ortalaması, test haftalarının ortalaması).
  - (a) Tohumlar arasında Spearman.
  - (b) Doğrulama ve test dönemlerinin ortalamaları arasında Spearman.
  - (c) Aynı hafta kısmi korelasyon tablosuyla Spearman (`oynaklik_ayni_hafta_lingam_rigobon/out/kismi_kor_egitim_*.csv`).
  - (d) Aynı gruptaki çiftlerin ortalama dikkati ile farklı gruptakilerin karşılaştırması (49 sektör).

  Betimseldir, nedensellik değildir.
- **S5, getiri yan denemesi:** iT ve PatchTST, haftalık FF3 getiri artıkları (`artik_ff3_haftalik_1985.csv`), 49 sektör, h = 1, tek başına. Zero'ya göre R² ve yön isabeti. Ekibin Zero ve AR sonuçlarıyla aynı ölçü.

## Kısıtlar

- Yeni paket kurulmaz. PyTorch zaten kurulu, CPU'da eğitilir.
- Hesap süresi tahmini 30–90 dakika. Uzun adımlar Rex sekmesinde arka planda çalışır.
- Eğitim verisi yaklaşık 1.460 hafta. Modeller bilerek küçük tutuldu.

## Uygulayıcıya bırakılanlar (benim kararlarım)

- PatchTST: yama uzunluğu 4, adım 4. Yamalar için öğrenilebilir konum kodlaması.
- iT-öz: dikkat maskesi köşegen dışını −∞ yapar. Dikkat katmanı yerinde kalır, böylece parametre sayısı iT ile aynıdır.
- Plasebo akışı: aynı katmanlar kaydırılmış veriye de uygulanır. Gerçek akış, köşegende kendi anahtar ve değerini, köşegen dışında kaydırılmış akışınkini kullanır.

## Dosyalar

`oynaklik_transformer_itransformer_patchtst/`:
- `modeller.py`: iT, iT-öz, PatchTST, plasebo akışı.
- `asama1_egitim.py`: ızgara, son modeller, DM.
- `asama2_plasebo.py`
- `asama3_dikkat_grafi.py`
- `asama4_getiri.py`
- `grafikler.py`
- `RAPOR.md`
- `loglar/`

## Durum

| Adım | Durum |
|---|---|
| 1 Eğitim (iT, iT-öz, PatchTST; 2 kurulum; 2 panel; h = 1, 4) | ✓ **H4 reddedildi.** (i) iT (M2 üstüne), M2'ye göre −%3,6 (p 0,0008), sağlandı. (ii) iT-öz'den iyi değil (p 0,56). Üç model de M2'yi %3–8 geçiyor |
| 2 Plasebo | ✓ 12 grup p 0,18, 49 sektör p 0,36. Kazanç senkronu bozulmuş bilgiyle de elde ediliyor |
| 3 Dikkat grafı | ✓ Dikkat neredeyse eşit dağılıyor (12 grupta 0,075–0,080, eşit dağılımda 0,077). Dönemler arası 0,19–0,39, kısmi korelasyonla −0,33/−0,07, grup içi = gruplar arası |
| 4 Getiri yan denemesi | ✓ R² yaklaşık 0, yön isabeti %51 |

**Sonuç:** Transformer'lar M2'yi anlamlı biçimde geçen ilk model ailesi. Kazancın kaynağı sektörün kendi uzun geçmişi (L = 52), sektörler arası dikkat değil. Ayrıntılar: `oynaklik_transformer_itransformer_patchtst/RAPOR.md`, `15_transformer_sonuclari.md`.

## Değişiklik kaydı

1. **Çalıştırma ortamı.** Yerel bilgisayar 4 paralel işte dondu ve yeniden başladı. Yarım kalan sonuçlar silindi, bütün eğitim Google Colab'da (T4 GPU) baştan yapıldı. Koda GPU desteği eklendi, testler değişmedi.
2. **PatchTST 49 sektör ızgarası.** CPU'da süre yüzünden "49 sektörde 12 grubun ayarını kullan" kuralı düşünülmüştü. GPU'da gerek kalmadı, plan aynen uygulandı (her model kendi ızgarası).
3. **Getiri için erken durdurma ölçütü.** Plan, getiri denemesinde erken durdurmanın neye göre yapılacağını belirtmiyordu. Doğrulama MSE'si kullanıldı (`egit(..., olcut="mse")`).
