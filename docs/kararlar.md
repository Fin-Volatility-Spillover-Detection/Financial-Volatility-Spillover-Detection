# Karar kayıtları

Veri hazırlığıyla ilgili kararlar ve gerekçeleri. Son güncelleme: 28 Kasım 2026.
Ayrıntılı veri sözlüğü: `data/processed/AI_CONTEXT.md`.

## Veri

1. **Kaynak:** Kenneth R. French Data Library. 49 sektörün günlük getirisi (**value-weighted**, teyit edildi; piyasa faktörüyle tutarlı) ve FF3 faktörleri (Mkt-RF, SMB, HML, RF). Birim yüzde.
2. **Dört frekans üretiliyor: günlük, haftalık, 2 haftalık, aylık.** Ana frekans haftalık: eş zamansız işlemden (az işlem gören sektörlerin habere geç tepki vermesi) kaynaklanan sahte bağlantılar ve gürültü azalıyor, yeterli gözlem var (~2.180 hafta). Günlük, sağlamlık kontrolü için. Aylık sadece ~500 gözlem içeriyor.
3. **Birleştirme kuralları:** Getiriler bileşik birleştiriliyor. Haftalar Cuma'da bitiyor, 2 haftalık dönemler 11 Ocak 1985'te biten çifte göre hizalı, dönem etiketi son işlem günü. `Mkt-RF` doğrudan bileşiklenmiyor (Mkt ve RF ayrı bileşiklenip farkı alınıyor). Kod: `src/sektorgraf/data/aggregate.py`.
4. **Dönem: ham veri 1983'ten, işlenmiş veri 1985'ten.** İlk iki yıl beta penceresinin ısınmasına gidiyor. Böylece 1987 krizinin öncesi de artıklarda var. Aylıkta 60 aylık pencere için ısınma 1980'den başlıyor.
5. **Ham birleştirilmiş dosyalar tutuluyor** (`49_sektor_*_1983`, `ff3_*_1983`): ham–artık karşılaştırması, faktörlerin kullanımı ve şeffaflık için.
6. **Ekibin önceki `49_sektor_*_1985.csv` dosyaları kaldırıldı.** 1985+ kısmı yenileriyle aynıydı, ama 4 Ocak 1985 haftası (ve ilk 2 haftalık dönem) 31 Aralık 1984'ü içermiyordu.
7. **Son dönem kısmi:** Veri 30 Eylül 2026 Çarşamba bitiyor. Haftalık, 2 haftalık ve aylık dosyalarda son satır eksik bir dönem. Kullanırken atılmalı veya işaretlenmeli.

8. **Ortak zaman ayrımı: eğitim 1985–2012, doğrulama 2013–2018, test 2019–2026.** Tek kaynak `configs/config.yaml → split`, herkes `sektorgraf.data.splits` üzerinden okur; ayrı ayrı tarih yazılmaz. Zaman sırasına göre, karıştırmadan. Eğitimde 1987, dot-com ve 2008 krizleri, testte 2020, 2022 ve 2025 var. Bir dönem bitiş tarihine göre atanır. Ayrım dosyalara bölünmüyor (aynı verinin kopyalarını önlemek için).

## Ön işleme

9. **Ana veri FF3 artıkları, ham getiri değil.** *(LSTM ağ analizi için güncellendi, bkz. madde 25: ana veri ham log RV.)* Ham veride sektörler arası ortalama korelasyon 0,54, FF3 artıklarında 0,03 (haftalık). Ortak piyasa hareketi çıkarılmazsa sektörler birbirini etkiliyormuş gibi görünür. (Günlük ön denemede ham Granger grafında 868, CAPM sonrası 58 kenar vardı.)
10. **Betalar kayan pencereyle, sadece geçmişten.** Haftalık 104 hafta, 2 haftalık 52 dönem, aylık 60 ay, günlük 252 gün. t döneminin betası [t − pencere, t − 1] aralığından tahmin ediliyor. Look-ahead yok (`tests/test_aggregate.py`).
11. **FF3 seçildi, CAPM varsayılan olarak üretilmiyor.** FF3, CAPM'nin piyasa etkisini zaten içeriyor ve ek olarak küçük şirket (SMB) ve value/growth (HML) etkilerini çıkarıyor. CAPM artıkları gerekirse: `00_build_processed_data.py --capm`.
12. **Oynaklık serisi:** Günlük FF3 artıklarının dönem içi kareleri toplamı (gerçekleşen varyans, %²). Haftalık, 2 haftalık ve aylık.
13. **Bilinen sınırlılıklar:**
    - FF3, büyük sektörlerden yayılan gerçek etkinin bir kısmını "piyasa" olarak silebilir (ör. 2008'de bankalar). Bu veriden bulunacak etkiler alt sınır olarak yorumlanmalı.
    - FF3'te faiz faktörü yok. Faize duyarlı sektörler (Banks, RlEst, Util) arasında ortak faiz şokundan kalan birlikte hareket olabilir.
    - SMB ve HML günlük değerlerinden bileşikleniyor (uzun ve kısa bacakları ayrı bileşiklemeye çok yakın bir yaklaşım).

## Doğrulama ve gözlemler (28 Kasım 2026)

- Haftalık FF3 artıkları ve betaları, rastgele haftalarda bağımsız bir regresyonla (scikit-learn) yeniden hesaplandı. Sonuçlar aynı. Gerçekleşen varyans elle hesaplananla aynı.
- Sektörler arası ortalama korelasyon (1985–2026, haftalık): ham 0,536 → CAPM artığı 0,059 → FF3 artığı 0,029. Günlük 0,543 → 0,021, aylık 0,522 → 0,041.
- Medyan FF3 piyasa betası 1,00 (haftalık). Gold piyasaya en az duyarlı (0,39). Banks ve Oil value tarafında (hml +0,76 / +0,70), Softw ve Chips growth tarafında (hml −0,67 / −0,47).
- Kısa haftalar: 382 hafta 4 gün, 3 hafta 3 gün (2007-01-05, 2012-11-02, kısmi 2026-09-30), 1 hafta 1 gün (2001-09-10, 11 Eylül sonrası borsa kapanışı).

## LSTM modelleri (Salih, 28 Kasım 2026)

14. **Asıl çıktı etki matrisi, tahmin başarısı ön koşul.** Soru "kim kimi ne kadar etkiliyor?"; tahminde Zero'yu ve LSTM-own'u geçemeyen bir modelin etki matrisine güvenilmez. Literatür: `docs/literatur_lstm.md`.
15. **Dört aday aynı çerçevede denenir:** cLSTM + grup-lasso (VAR-Lasso'nun doğrusal olmayan karşılığı), IMV-LSTM (dikkat), LSTM-GVAR (işaretli, zamanla değişen katsayılar), düz LSTM (referans). Ablasyon LSTM-own, VAR–AR karşılaştırmasının doğrusal olmayan hali.
16. **Ölçekleme:** sektör başına eğitim std'sine bölme, ortalama çıkarılmaz. Böylece 0 tahmini Zero modeline eşit ve GIRF şoku "1σ".
17. **cLSTM'de kendi geçmişi cezalanmaz** (`penalize_self=False`), sektörler arası ağırlıklar küçük başlatılır (`cross_init=0.1`). Gerekçe: AR modeli iç içe kalır, seyreklik sadece sektörler arası kenarlarda olur; yoğun başlangıçta model seyrekleşmeden önce aşırı öğreniyordu (deneme: λ=1'de 40 epoch sonunda bütün 2352 kenar açık ve doğrulama R²_oos −%7,8).
18. **Etki ölçüsü GIRF (Koop–Pesaran–Potter):** ±1σ şokla `etki = (E⁺ − E⁻)/2`, `asimetri = E⁺ + E⁻`. Modelden bağımsız olduğu için dört aday aynı ölçüyle karşılaştırılır. Ek olarak ablasyon ΔMSE ve modele özgü ölçüler.
19. **Model seçimi test görülmeden yapılır:** ön koşul doğrulama R²_oos > 0, > LSTM-own ve sentetik veride kenar AUROC ≥ 0,7; puan 0,5·kararlılık + 0,5·sentetik AUROC. Sentetik AUROC şartı, hızlı denemede neredeyse hep 0 tahmin eden bir modelin şans eseri R²_oos > 0 ile seçilmesi üzerine, gerçek doğrulama sonuçları görülmeden eklendi.
20a. **Ekip planındaki LSTM (is_bolumu.md §4) M5 olarak birebir eklendi** ve tek seferlik teste referans olarak girer. Sözleşmedeki `lstm_val/test.csv` dosyalarına seçilen etki matrisi modeli yazılır, bütün varyantlar `lstm_<varyant>_*.csv` olarak da kaydedilir.
20b. **LSTM-own kendi ızgarasıyla değil, M1'in seçilen ayarlarıyla eğitilir** (`--hp-from clstm`). Gerekçe: M1 ile tek farkı sektörler arası ağırlıklar olur, karşılaştırma temizleşir; ~1 saat tasarruf. LSTM-own'un ayar seçememesinden doğabilecek dezavantaj, kendi ızgarasıyla ayarlanan M5 ile dengelenir: M1, hem LSTM-own'a hem M5'e karşı raporlanır.
20c. **Seçim ve test kararı (29 Kasım 2026, test görülmeden):** ön koşuldaki "LSTM-own'u geçme" şartı "M5 paylaşımlı LSTM'i geçme" ile değiştirildi (LSTM-own eğitilmedi). Doğrulamada hiçbir modelin sektörler arası kenarları tahmine katkı sağlamadı (katkı oranı %42–52). Öncelik "gerçek ilişkileri yakalamaya en yakın model" olduğu için **ana model M3 LSTM-GVAR** seçildi: sentetik veride kenar AUROC, işaret ve asimetri doğruluğu 1,00; gerçek veride en kararlı ağ (Spearman 0,40, 50 kararlı kenar). M3, M5'i doğrulamada geçemediği için (+%0,029 < +%0,038) ön koşul onun için **esnetildi**. Beş model (M1–M5) aynı tek test çalıştırmasında değerlendirilir; ana model test sonucuna göre değiştirilmez, diğerleri ikincil sonuç olarak raporlanır.
20. **Test bir kez.** `scripts/12_lstm_select.py --run-test` kilit dosyası yazar; yeniden çalıştırmak `--force` ve buraya gerekçe yazmayı gerektirir.

## Hedef değişken ve veri deneyi (Salih, 10 Aralık 2026)

21. **Hedef değişken getiri değil, oynaklık (log RV).** Bundan sonra bütün modeller getiri yerine log gerçekleşen varyansı tahmin eder: `log(Σ dönem içi günlük getiri² · n_medyan / n_gun)`, her sektörden eğitim ortalaması çıkarılır. Gerekçe:
    - Getiri neredeyse tahmin edilemiyor. FF3 artık getirilerinde 5 LSTM'in hiçbiri Zero'yu testte anlamlı geçmedi, ikisi anlamlı kötüydü. Ham getirilerde de doğrulama R² %0–9, testte negatif.
    - Log RV kalıcı ve tahmin edilebilir: aynı modeller ham veride doğrulamada %25–35 R² alıyor (ortalama otokorelasyon ~0,45).
    - Projenin sorusu risk yayılımı: yönün değil oynaklığın sektörden sektöre geçmesi.
    - Günlük frekansta log RV tanımsız (gün içi veri yok); günlük frekans bu yüzden ana analizde kullanılmaz.
22. **Ana amaç değişmedi: sektörler arası oynaklık yayılım ağını bulmak.** Değişen yalnızca tahmin aracı (getiri yerine oynaklık). HAR (sektörün kendi geçmişi) bir amaç değil, **ön koşul ve kanıt**: diğer sektörlerin bilgisini kullanan bir model HAR'ı geçemiyorsa, bulduğu "etki ağı" tahmine katkı sağlamıyor demektir ve ona güvenilmez (madde 14'ün oynaklıktaki karşılığı). HAR: sektörün kendi log RV'sinin 1 dönem, kısa ve uzun ortalamaları (haftalık 1/4/13, 2 haftalık 1/2/6, aylık 1/3/12). Ek kontrol HAR + piyasa (geçen dönemin 49 sektör ortalaması): bunu da geçen model, ortak piyasa şokunun ötesinde sektörden sektöre yayılımı yakalıyor demektir. Ağın kendisi etki matrisiyle (GIRF), tohumlar arası kararlılıkla ve tahmine katkı sağlayan ilişki oranıyla (ablasyon) değerlendirilir.
23. **Veri seti deneyi (`scripts/16_veri_deneyi.py`), jüri önerisiyle ayrı zaman ayrımı:** eğitim 1985–2015, doğrulama 2016–2019, test 2020–2026. Test içinde kriz dönemleri ayrıca raporlanır (sonuçlar görülmeden sabitlendi): Covid (20.02–30.04.2020), 2022 faiz şoku (03.01–14.10.2022), SVB (08.03–05.05.2023), 2025 tarife şoku (02.04–16.05.2025) ve kural tabanlı kriz dönemleri (piyasa oynaklığı eğitimin en yüksek %10'unda). Veri sürümü (ham / CAPM / FF3) × frekans seçimi yalnızca doğrulamaya göre yapılır. Ortak ayrım (madde 8) bu deney için değiştirilmedi; ekip geneline taşınıp taşınmayacağı ekip kararı. Rapor: `results/veri_deneyi/RAPOR.md`.
24. **Ortak faktör testi (`scripts/15_logrv_ortak_faktor.py`, eski ayrımla):** FF3 artık log RV'sinden piyasa ortalaması çıkarılınca sektörler arası korelasyon 0,34 → −0,02 oldu; kalan seride diğer 48 sektör tahmine katkı sağlamadı (MSE −%0,02, DM p = 0,36). Haftalık FF3 oynaklığında yayılımın neredeyse tamamı ortak piyasa şoku üzerinden.
25. **Ağ analizi için ana veri: ham log RV, haftalık ve 2 haftalık frekans** (Salih, 11 Aralık 2026; veri seti deneyi, madde 23). Gerekçe (doğrulama 2016–2019):
    - Ham veride M1 cLSTM, HAR'ı haftalıkta %3,3 (DM p < 0,001), 2 haftalıkta %3,4 (p = 0,014) geçiyor ve tohumlar arası çok kararlı bir ağ buluyor (Spearman 0,80–0,82). Aylıkta (48 doğrulama ayı) fark anlamlı değil.
    - CAPM artıklarında cLSTM'in grup-lasso'su haftalık ve 2 haftalıkta bütün sektörler arası bağlantıları kapattı; ağ kullanan hiçbir model HAR'ı geçemedi. FF3, piyasa etkisini CAPM'den de fazla sildiği için (korelasyon 0,059 → 0,029) **FF3 adımı (4. adım) çalıştırılmadı**; eski ayrımla yapılan FF3 log RV denemesi (madde 24 ve `results/lstm_logrv/`) de aynı yönde.
    - Yorum ve sınırlılık: ham verideki ağın kazancı büyük ölçüde ortak piyasa oynaklığından geliyor (cLSTM, HAR + piyasa'yı anlamlı geçemiyor). Ham veri ağı "piyasa üzerinden yayılım dahil" olarak sunulur; CAPM ve FF3 sonuçları, piyasa etkisi çıkınca sektörden sektöre yayılımın ölçülemediğini gösteren tamamlayıcı bulgu olarak raporlanır.
    - Raporlar: `docs/raporlar/veri_deneyi_rapor.pdf` (ham), `docs/raporlar/capm_deneyi_rapor.pdf` (CAPM).

## Değişiklik geçmişi

- Beta penceresi önce sadece günlük (252 gün, 1999'dan başlayan veri) için tanımlıydı. Frekansa göre ayrıldı ve başlangıç 1983'e çekildi.
- CAPM önce her seferinde üretiliyordu, isteğe bağlı oldu.
- Eski `scripts/01_make_residuals.py` kaldırıldı, yerini `00_build_processed_data.py` aldı.
- Henüz başlanmamış analiz aşamasına ait taslak kod ve kararlar repodan çıkarıldı; repo şu an sadece veri hazırlığını içeriyor.
- LSTM modelleri, deney kaydı ve raporlama eklendi (`src/sektorgraf/dl/`, `scripts/10–13`).
- 10 Aralık 2026: hedef değişken getiriden log RV'ye çevrildi (madde 21–22); veri seti deneyi ve ayrımı eklendi (madde 23, `scripts/14–16`).
- 11 Aralık 2026: CAPM artıkları üretildi (`scripts/18_capm_artiklari.py`); ağ analizi için ana veri ham log RV, haftalık ve 2 haftalık olarak belirlendi, FF3 adımı çalıştırılmadı (madde 25).
