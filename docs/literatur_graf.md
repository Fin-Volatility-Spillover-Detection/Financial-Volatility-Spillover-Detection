# Literatür taraması: graf modelleriyle sektörler arası oynaklık yayılımı

> Konu: LSTM ile yaptığımız deneyleri **graf sinir ağlarıyla (GNN)** tekrarlamak: 49 ABD sektörünün haftalık log RV'sinden (oynaklık) **hangi sektörün oynaklığının hangisine geçtiğini** bulmak. Modelin önce, sektörün yalnızca kendi geçmişine bakan HAR'ı geçmesi gerekiyor.
> Hazırlayan: Salih Cengiz. Tarih: 13 Aralık 2026. İlgili: `docs/literatur_lstm.md`, `docs/kararlar.md` (madde 21–25), `docs/raporlar/veri_deneyi_rapor.pdf`, `docs/raporlar/capm_deneyi_rapor.pdf`.

**Ana fikir:** Bizim problemimiz doğal olarak bir graf problemi: her sektör bir **düğüm**, her yayılım ilişkisi bir **kenar**. Graf modelleri iki aileye ayrılıyor:

1. **Grafı dışarıdan verilen modeller** (DCRNN, GConvLSTM, GAT): "Elimizdeki ağ tahmine yardım ediyor mu?" sorusuna cevap veriyor, ama ağı bulmuyor.
2. **Grafı veriden öğrenen modeller** (Graph WaveNet, AGCRN, MTGNN, GTS, NRI): ağı, tahmin modeliyle birlikte veriden çıkarıyor.

**Kural (13 Aralık 2026): modeller hazır graf kullanmaz.** Diebold–Yılmaz, korelasyon, grafiksel LASSO, Granger testi ya da sektör grubu gibi önceden hesaplanmış hiçbir ağ modele kenar olarak verilmez; ağı model eğitim sırasında veriden kendisi öğrenir. Bu yüzden yalnızca ikinci aile kullanılıyor (uygunluk tablosu: §3). Finans literatüründe projeye en yakın çalışma **GNNHAR** (Zhang, Pu, Cucuringu & Dong, 2025): HAR'ı doğrusal kısım olarak tutup üzerine bir GNN katmanı ekliyor. Doğrusal olmayan yayılım, 1 gün–1 hafta ufkunda HAR'ı geçiyor; aylık ufukta geçmiyor. Bu bizim LSTM bulgularımızla da uyumlu.

---

## 1. Problemi graf olarak kurmak

| Öğe | Bizim kurulumumuz |
|---|---|
| Düğüm | 49 sektör (isteğe bağlı 50. düğüm: piyasa, bkz. §6) |
| Düğüm özelliği | Son `L` haftanın log RV'si (haftalık `L` = 13/52, 2 haftalık `L` = 6/26) |
| Hedef | Her düğümün gelecek dönemdeki log RV'si (LSTM ile aynı) |
| Kenar | `W[i, j]` = j sektöründen i sektörüne yayılım (j → i). Ekibin graf kuralıyla aynı: satır etkilenen, sütun etkileyen |
| Asıl çıktı | 49×49 yayılım ağı. Öğrenilen bitişiklik matrisi + modelden bağımsız GIRF etki matrisi |
| Veri ve ayrım | Ham log RV, haftalık ve 2 haftalık (karar 25). Eğitim 1985–2015, doğrulama 2016–2019, test 2020–2026, kriz dönemleri ayrıca (karar 23) |
| Ölçütler | HAR, HAR + piyasa, DM testi, tohumlar arası kararlılık, ablasyon katkı oranı, kriz dönemleri, sentetik veride bilinen ağı bulma |

Böylece graf modelleri, LSTM'lerle aynı veri, ayrım ve ölçütlerle doğrudan karşılaştırılabilir.

## 2. Finans: graf modelleriyle oynaklık tahmini

| Çalışma | Veri ve yöntem | Bulgu | Projeye katkısı |
|---|---|---|---|
| Zhang, Pu, Cucuringu & Dong (2025), *Journal of Financial Econometrics* 23(2), **GHAR** | ABD hisseleri, gerçekleşen kovaryans. HAR'a **komşuluk toplaması** ekleniyor: her hissenin tahminine komşularının geçmiş oynaklık ortalaması giriyor. Graflar: sektör üyeliği, grafiksel LASSO, line graph | Graf bilgisi HAR'ı iyileştiriyor | Doğrusal "HAR + graf". GNN'in kazancını ölçmek için doğal ara basamak |
| Zhang, Pu, Cucuringu & Dong (2025), *International Journal of Forecasting* 41(1):377–397, **GNNHAR** | 27 DJIA hissesi, 2007–2021, 5 dakikalık veriden günlük RV. HAR'ın günlük/haftalık/aylık terimleri doğrusal kalıyor; komşu etkisi GCN benzeri bir katmanla **doğrusal olmayan** biçimde ekleniyor. Graf: getirilerden grafiksel LASSO (önceden kestirilen, öğrenilmiyor) | QLIKE kaybıyla eğitilen GNN, HAR'a göre MSE'de yaklaşık %13, QLIKE'ta %4 daha düşük hata (ön baskı). Kazanç 1 gün–1 hafta ufkunda; **aylık ufukta kayboluyor**. Çok adımlı komşuluk (2–3 katman) ek fayda sağlamıyor, 3 katman en kötü (aşırı düzleşme). MCS ve DM testleriyle | **En yakın çalışma.** HAR'ı modelin içine gömmek, "HAR'ı geçme" ön koşulunu doğrudan hedefliyor. QLIKE kaybı fikri. Aylıkta kazanç olmaması bizim bulgumuzla aynı |
| Brini & Toscano (2025), *International Journal of Forecasting* 41(3):1093–1111, **SpotV2Net** | 30 DJIA hissesi, 30 dakikalık spot oynaklık. **GAT** (grafik dikkat ağı): düğüm özelliği spot oynaklık, kenar özelliği oynaklığın oynaklığı ve ortak oynaklık | Panel HAR'ı ve diğer ML modellerini anlamlı biçimde geçiyor. GNNExplainer ile her tahmin için kritik alt-graf çıkarılıyor | Dikkat ağırlıklarıyla ve GNNExplainer ile yorumlanabilir ağ örneği |
| Chi, Gao & Wang (2024–2025), arXiv 2409.15320, **DCRNN-HAR** | Küresel borsa endeksleri. Zamanla değişen oynaklık ağı **Diebold–Yılmaz yayılım endeksinden** kuruluyor, DCRNN ile işleniyor | Bütün senaryolarda karşılaştırma modelini geçiyor | Dinamik graf fikri. Ama graf DY'den geldiği için bizim kararımıza göre modelde kullanılamaz; yalnızca doğrulamada |
| Chi, Gao & Wang (2024–2025), arXiv 2410.22706, **GSP-HAR** | Aynı veri. Yayılım HAR'a graf Fourier dönüşümüyle (spektral alan) ekleniyor | HAR türü modelleri ve GNN-HAR'ı geçiyor. Ağ kurma yöntemlerini "graf sinyal enerjisi" ile karşılaştırıyor | Farklı ağları tahmin dışında bir ölçüyle kıyaslama fikri |
| Wade (2026), arXiv 2605.19278 | 465 S&P 500 hissesi, **haftalık RV**, 2015–2025, test 2024–2025 (103 hafta). Aynı **GraphSAGE** gövdesi, üç farklı graf: dinamik getiri korelasyonu (\|ρ\| ≥ 0,3), GICS sektör, Granger. HAR ve LSTM karşılaştırma | Test MSE: HAR 0,0329, LSTM 0,0324, korelasyon grafı 0,0322; **sektör (0,0336) ve Granger (0,0337) grafları HAR'dan kötü.** Makro değişkenler (VIX, SPY oynaklığı, faiz farkları) eklenince en iyi model 0,0298 (HAR'dan yaklaşık %9 düşük). İstatistiksel test yok | Haftalık RV'de graf kazancı küçük. Sabit sektör grafı tek başına yetmiyor. **En büyük kazanç piyasa/makro değişkenlerden geliyor** (bizim ertelenen "ek piyasa verisi" deneyleriyle doğrudan ilişkili) |
| Boetti & Nunes (2026), arXiv 2606.03828, **GNHAR** | Ağ zaman serisi modeli (GNAR) + HAR. Yönlü graf Granger testlerinden veya bağlantılılık endekslerinden | — | İstatistiksel "ağ + HAR" karşılığı. Gerekirse baseline |
| Feng vd. (2019), *ACM TOIS* 37(2); Kim vd. (2019), **HATS** | Hisse getirisi sıralaması ve yön tahmini. Açık ilişkiler (tedarikçi–müşteri, sektör) üzerinde zamansal graf konvolüsyonu ve ilişki türlerine dikkat | HATS: yalnızca ilgili ilişkiler işe yarıyor; ilgisiz ilişkiler performansı **düşürüyor** | Hazır (verilen) graf seçiminin önemi. Getiri tahmini olduğu için bize dolaylı |

**Not:** Bu çalışmaların hepsi hazır graf kullanıyor (grafiksel LASSO, sektör, korelasyon, Granger, DY). Kuralımız gereği bunlardan yalnızca fikirler alınıyor (HAR'ı modelin içinde tutmak, QLIKE kaybı, dikkat ve GNNExplainer ile yorumlama); graf her zaman öğreniliyor.

**Beklenti:** Finans literatüründe GNN'lerin HAR'a göre kazancı küçük (%2–13). Kazanç çoğunlukla günlük ufukta ve gün içi veriyle elde edilmiş. Haftalık sektör verisinde (49 düğüm, yaklaşık 1560 eğitim haftası) büyük bir kazanç beklememeliyiz. Bizim ham veri bulgumuz (kazancın büyük kısmı ortak piyasa etkisi) ve Wade'in makro değişken bulgusu aynı yönü gösteriyor: graf modellerinin öğrendiği ağ da büyük olasılıkla birkaç "yayıcı" düğümde toplanacak. Bu yüzden §6'daki piyasa düğümü önerisi önemli.

## 3. Graf modelleri

**Kural: hazır graf yok.** Önceden hesaplanmış hiçbir ağ (Diebold–Yılmaz, korelasyon, grafiksel LASSO, Granger testi, sektör grubu) modele kenar olarak verilmez. Model kenarları eğitim sırasında veriden kendisi öğrenir. Önceden hesaplanan ağlar yalnızca sonradan karşılaştırma (doğrulama) için kullanılabilir.

| Model | Kurala uygun mu? | Neden |
|---|---|---|
| GNN (genel terim) | Duruma bağlı | Her GNN bir komşuluk grafı ister. Graf öğreniliyorsa uygun, dışarıdan veriliyorsa değil |
| Spatial-temporal GNN (genel terim) | Duruma bağlı | Şemsiye terim. Graph WaveNet, MTGNN, AGCRN ve GTS uygun; STGCN ve DCRNN (tek başına) değil |
| GNN-HAR (Zhang vd.) | Orijinali hayır, uyarlaması evet | Orijinalde graf grafiksel LASSO ile önceden kestiriliyor. Bizim uyarlamamızda (G1) graf öğreniliyor |
| DCRNN | Hayır (tek başına) | Önceden verilen yönlü graf ister. Öğrenilen grafla kullanılırsa uygun; GTS tam olarak bunu yapıyor |
| MTGNN | Evet | Graf öğrenme katmanı var. İsteğe bağlı hazır graf girişi kapalı tutulmalı |
| Graph WaveNet | Evet (yalnızca öğrenilen matrisle) | Orijinali hazır grafı ve öğrenilen matrisi birlikte kullanabiliyor. Makalede yalnızca öğrenilen matrisle çalışan sürüm de var; o kullanılmalı |
| AGCRN | Evet | Graf düğüm gömmelerinden öğreniliyor; hazır graf hiç kullanmıyor |
| GTS | Evet | Kenar olasılıkları veriden öğreniliyor (önsel graf düzenlileştirmesi kapalı tutulmalı) |
| StemGNN | Evet | Gizli korelasyon katmanı öğreniliyor. Ama simetrik: yayılımın yönünü vermiyor |
| NRI / dNRI, CUTS+ | Evet | Etkileşim grafı modelin gizli değişkeni ya da öğrenilen nedensel matris |
| GAT + GRU, Temporal GAT | Evet (tam bağlantılı grafla) | Her sektör bütün sektörlere bağlı başlar; dikkat her çiftin ağırlığını öğrenir. Komşuluk korelasyon veya sektör grafından gelirse hayır |
| Temporal GraphSAGE | Hayır | Komşulardan özet (ortalama veya havuzlama) alır, her çift için ağırlık öğrenmez; komşuluk dışarıdan verilmeli. Tam bağlantılı grafta 49 sektörün ortalamasını almaya döner ("HAR + piyasa" gibi), ağ öğrenmez |
| STGCN, GCN, GConvLSTM (tek başına) | Hayır | Önceden verilen graf ister. Katmanları öğrenilen bir grafla birlikte kullanılabilir |
| Grafiksel LASSO (GLASSO) | Hayır | Model değil, istatistiksel bir ağ kestiricisi: hazır grafın kendisi. Üstelik aynı dönemdeki kısmi korelasyonu ölçer, yönsüzdür; gecikmeli yayılımı değil. En fazla DY gibi doğrulama için |

### 3.1 Grafı dışarıdan verilen modeller (kural gereği tek başına kullanılmıyor)

| Model | Nasıl çalışıyor | Projede rolü |
|---|---|---|
| **GCN** (Kipf & Welling, ICLR 2017), **GraphSAGE** (Hamilton vd., NeurIPS 2017) | Her düğüm, komşularının özelliklerini (ağırlıklı) ortalayıp kendi özelliğiyle birleştiriyor | Temel mesaj iletme katmanı |
| **GAT** (Veličković vd., ICLR 2018) | Komşuların ağırlıklarını **dikkat** ile öğreniyor | Dikkat ağırlıkları kenar önemi gibi okunabilir. Ama IMV-LSTM'deki gibi negatif olamaz, etkinin yönünü (artırır/azaltır) vermez |
| **STGCN** (Yu, Yin & Zhu, IJCAI 2018) | Graf konvolüsyonu + zamansal konvolüsyon blokları | Sabit graf üzerinde hızlı tahmin |
| **DCRNN** (Li, Yu, Shahabi & Liu, ICLR 2018) | **Yönlü** grafta difüzyon (rastgele yürüyüş) konvolüsyonu. GRU'nun içindeki matris çarpımları bu konvolüsyonla değiştiriliyor (DCGRU) | Yönlü yayılımı doğal olarak modelliyor. GTS'in tahmin gövdesi de bu |
| **GCRN / GConvLSTM** (Seo, Defferrard, Vandergheynst & Bresson, ICONIP 2018) | LSTM kapılarındaki matris çarpımları yerine graf konvolüsyonu | **LSTM deneylerimizin doğrudan graf karşılığı** |

Bu modeller kural gereği hazır bir grafla kullanılmıyor. Katmanları (GCN, GAT, difüzyon konvolüsyonu, GConvLSTM) yalnızca **öğrenilen bir grafla** birlikte kullanılabilir; örneğin GTS, DCRNN gövdesini öğrenilen grafla çalıştırıyor. GAT ise tam bağlantılı grafta dikkatle her çiftin ağırlığını kendisi öğrendiği için kurala uyuyor.

**Kontroller (hazır graf kullanmadan):**
- **Boş graf:** kenar yok, her sektör yalnızca kendi geçmişini görür. LSTM-own ve M5'in karşılığı.
- **Karıştırılmış graf:** modelin öğrendiği grafta sektör etiketleri rastgele karıştırılır. Dışarıdan bilgi taşımadan "kazanç grafın yapısından mı, yoksa yalnızca diğer düğümlere bakmaktan mı geliyor?" sorusunu cevaplar.

### 3.2 Grafı veriden öğrenen modeller (ana adaylar)

| Model | Graf nasıl öğreniliyor | Zaman kısmı | Yön ve seyreklik | Kod |
|---|---|---|---|---|
| **Graph WaveNet** (Wu, Pan, Long, Jiang & Zhang, IJCAI 2019) | İki düğüm gömmesinden: `A = SoftMax(ReLU(E₁E₂ᵀ))`. Orijinalde hazır grafla birlikte de kullanılabiliyor; bizde yalnızca bu öğrenilen matris | Genişletilmiş (dilated) nedensel 1B konvolüsyon | Yönlü (`E₁ ≠ E₂`). Yoğun graf, seyreklik yok | `nnzhan/Graph-WaveNet` |
| **AGCRN** (Bai, Yao, Li, Wang & Wang, NeurIPS 2020) | Tek düğüm gömmesinden: `A = SoftMax(ReLU(EEᵀ))`. Ayrıca her düğüme kendi parametreleri (NAPL) | **GRU** | Benzerlik tabanlı, yön bilgisi zayıf. Yönlü sürüm için `E₁E₂ᵀ` kullanılabilir | `LeiBAI/AGCRN` |
| **MTGNN** (Wu, Pan, Long, Jiang, Chang & Zhang, KDD 2020) | İki gömmeden **tek yönlü** ilişki: `A = ReLU(tanh(α(M₁M₂ᵀ − M₂M₁ᵀ)))`, sonra her düğüm için en güçlü `k` komşu tutuluyor. Hazır graf girişi kapalı | Genişletilmiş inception konvolüsyonu + çok adımlı (mix-hop) yayılım | **Yönlü ve seyrek.** Bir çift için yalnızca tek yön olabilir (j → i varsa i → j sıfır). Çift yönlü yayılımı gösteremez | `nnzhan/MTGNN` |
| **StemGNN** (Cao vd., NeurIPS 2020) | Öz-dikkat ile "gizli korelasyon" matrisi | Spektral: graf Fourier + ayrık Fourier dönüşümü | Simetrik (korelasyon). Yayılımın yönü için uygun değil | `microsoft/StemGNN` |
| **GTS** (Shang, Chen & Bi, ICLR 2021) | Her serinin bütün eğitim geçmişinden özellik çıkarılıyor; her çift için **kenar olasılığı** öğreniliyor; Gumbel-softmax ile 0/1 graflar örnekleniyor. Önsel graf düzenlileştirmesi kapalı | DCRNN | Yönlü, **ayrık** (kenar var/yok). Kenar olasılığı doğrudan "ilişki var mı?" cevabı | `chaoshangcs/GTS` |
| **NRI** (Kipf vd., ICML 2018); **dNRI** (Graber & Schwing, CVPR 2020) | Değişken otokodlayıcı (VAE): gizli değişken etkileşim grafının kendisi. dNRI her zaman adımı için ayrı graf | GNN tabanlı kod çözücü | Yönlü, ayrık. dNRI **zamanla değişen** ağ veriyor (kriz analizi için çekici) | `ethanfetaya/NRI` |
| **CUTS / CUTS+** (Cheng vd., ICLR 2023; AAAI 2024) | Seyrek **nedensel** bitişiklik matrisi + GNN ile tahmin; Granger mantığı | GNN | Yönlü, seyrek (Granger ağı) | Makalelerde |

**cLSTM ve GVAR ile ilişkisi:** Bu modellerin graf öğrenme parçası, LSTM deneylerimizdeki iki fikrin graf karşılığı. MTGNN'in "en güçlü k komşu" seyrekliği, cLSTM'deki grup-lasso'ya benziyor. GTS'in kenar olasılıkları ise "bu ilişki var mı?" sorusuna cLSTM'in sıfırlanan bağlantılarından daha doğrudan cevap veriyor.

### 3.3 Bilinen zayıflıklar

- **Öğrenilen graf nedensel değil, tahmine yardımcı.** Bu modellerde graf, tahmin hatasını düşürmek için öğreniliyor. Bir kenarın gerçek bir yayılım olduğunu göstermek için ek kanıt gerekiyor: sentetik test, kararlılık, ablasyon, ekonomik anlam.
- **Rastgele başlatma → kararsız graf.** Graph WaveNet, MTGNN ve AGCRN'nin bitişiklik matrisleri rastgele başlatılan gömmelerden geliyor. Farklı tohumlar farklı graflar verebilir; yorumlanabilirlikleri literatürde de tartışmalı. Tohumlar arası kararlılık ölçümümüz bu yüzden şart.
- **Basit modeller yetişebiliyor.** STID (Shao vd., CIKM 2022) yalnızca düğüm kimliği gömmesi ve çok katmanlı algılayıcı (MLP) ile birçok veri setinde graf modelleriyle yarışıyor. Bizdeki karşılığı: graf modeli boş grafla (yalnızca kendi geçmişi) ve karıştırılmış grafla karşılaştırılmalı.
- **Aşırı düzleşme:** Katman sayısı arttıkça düğümlerin temsilleri birbirine benziyor. GNNHAR'da 3 katman en kötüydü; 1–2 katman yeterli.
- **Veri azlığı:** Bu modeller trafik verisi için geliştirildi (yüzlerce düğüm, on binlerce zaman adımı). Bizde 49 düğüm ve yaklaşık 1560 eğitim haftası var. Küçük gömme boyutu (8–16), güçlü düzenlileştirme ve tohum topluluğu gerekiyor.

## 4. Yorumlanabilirlik: yayılım ağını nasıl okuyacağız?

| Ölçü | Nereden | Ne veriyor |
|---|---|---|
| Öğrenilen bitişiklik `A` | Graph WaveNet, MTGNN, AGCRN, GTS (kenar olasılığı), GAT (dikkat) | Kenarın varlığı ve gücü. Negatif olamaz, etkinin yönünü (artırır/azaltır) vermez. LSTM'deki "modele özgü ölçü"nün karşılığı |
| **GIRF** (Koop, Pesaran & Potter, 1996) | Modelden bağımsız: j'ye ±1σ şok, i'nin tahmindeki değişim | İşaretli etki ve asimetri. **LSTM'lerle aynı ölçü**, doğrudan karşılaştırma imkânı |
| Ablasyon | j'nin girdisi silinince i'nin hatası ne kadar artıyor | Kenarın tahmine katkısı (Granger tanımı) |
| GNNExplainer (Ying vd., NeurIPS 2019) | Tek bir tahmin için kritik alt-graf ve özellikler | Belirli bir haftada (ör. bir kriz haftasında) hangi sektörlerin etkili olduğu. SpotV2Net'te kullanıldı |
| Kararlılık | 5 tohumun `A` ve GIRF matrisleri arası Spearman | Ağın tesadüf olmadığının kanıtı |
| Diebold–Yılmaz, grafiksel LASSO, korelasyon | Eğitim döneminden; DY için Melik'in dalındaki kod (`src/sektorgraf/graphs/dy.py`) | **Yalnızca doğrulama, modelde asla:** öğrenilen ağ bu istatistiksel ağlara ne kadar benziyor? |

## 5. Önerilen model seti

| Kod | Model | Neden | Graf | Öncelik |
|---|---|---|---|---|
| **G1** | **GNNHAR uyarlaması:** doğrusal HAR + öğrenilen graf üzerinde 1 GNN katmanı (grafiksel LASSO grafı yerine Graph WaveNet tarzı yönlü öğrenilen `A`, isteğe bağlı en güçlü `k` komşu) | HAR'ı içerdiği için ön koşula en yakın model. GNN kısmı sıfıra giderse model HAR'a iner; graf katmanının katkısı doğrudan ölçülür. GVAR'ın (M3) graf karşılığı | Öğrenilen, yönlü | **1** |
| **G2** | **AGCRN** (GRU + öğrenilen graf), yönlü gömme sürümüyle | LSTM ailesinin graf karşılığı; LSTM sonuçlarıyla en doğrudan karşılaştırma | Öğrenilen | **1** |
| **G3** | **MTGNN** | Yönlü ve seyrek graf. cLSTM'deki seyrekliğin graf karşılığı | Öğrenilen, yönlü, seyrek | 2 |
| **G4** | **GTS** | Kenar olasılıkları ("ilişki var mı?"). Daha ağır (DCRNN gövdesi) | Öğrenilen, ayrık | 2 |
| **G5** | **GAT + GRU** (tam bağlantılı graf) | Dikkat ağırlıkları her çiftin önemini doğrudan veriyor; SpotV2Net'teki yorumlanabilirlik yaklaşımı | Öğrenilen (dikkat) | 2 |
| Kontrol | Boş graf ve karıştırılmış graf | Hazır graf kullanmadan "kazanç grafın yapısından mı geliyor?" sorusu (§3.1) | — | Her modelle |
| — | NRI / dNRI, CUTS+ | Zamanla değişen ağ (kriz analizi için çekici) ve Granger odaklı graf. Veri azlığı nedeniyle riskli | Öğrenilen | İleride |

**Graf modelleri için karşılaştırma ölçütleri:** HAR, HAR + piyasa, ayrıca LSTM'lerin en iyisi (ham haftalık M1 cLSTM). Graf modeli bunları geçmiyorsa bulduğu ağ ön koşulu sağlamıyor.

## 6. Deney tasarımına öneriler

- **Aynı çerçeve:** Modeller mevcut `src/sektorgraf/dl/` arayüzüne (`forward(x[B, L, N]) → ŷ[B, N]`) uyacak şekilde yazılırsa, bütün değerlendirme kodu (GIRF, ablasyon, kararlılık, kriz dönemleri, raporlar) aynen kullanılır. 49 düğüm küçük olduğu için modelleri kendimiz yazmak, hazır kütüphanelere uyarlamaktan daha kolay. Referans için: PyTorch Geometric Temporal (Rozemberczki vd., CIKM 2021; hazır graf zaman serisi katmanları) ve BasicTS (Shao vd.; birçok modelin karşılaştırmalı uygulaması).
- **Sentetik test şart:** Bilinen 98 kenarlı sentetik ağda (`src/sektorgraf/dl/synthetic.py`) öğrenilen `A`'nın gerçek ağı bulup bulmadığı (kenar AUROC) ölçülmeli. Graf öğrenen modeller için bu, "öğrenilen graf anlamlı mı?" sorusunun en temiz cevabı.
- **Piyasa düğümü:** Ham veride kazancın büyük kısmının ortak piyasa oynaklığından geldiğini biliyoruz. Grafa 50. düğüm olarak piyasayı (49 sektörün ortalama log RV'si) eklemek, sektörler arası kenarların piyasanın ötesindeki yayılımı temsil etmesini sağlar. Kurala uygun: piyasa yalnızca bir düğüm olarak eklenir, onun kenarları da öğrenilir. Aksi halde model piyasa bilgisini birkaç "yayıcı" sektör üzerinden taşır (IMV'de Util'de gördüğümüz gibi). Bu fikir, ertelenen "ek piyasa verisi" deneyleriyle de bağlantılı.
- **Kayıp fonksiyonu:** Mevcut MSE'ye ek olarak **QLIKE** denenebilir. Zhang vd.'de QLIKE ile eğitilen modeller belirgin biçimde daha iyiydi; özellikle krizlerde eksik tahmini daha çok cezalandırıyor. Log RV hedefiyle şöyle yazılır: `QLIKE = exp(y − ŷ) − (y − ŷ) − 1` (`y` gerçek, `ŷ` tahmin log RV).
- **Model boyutu:** 1–2 graf katmanı, düğüm gömmesi 8–16, gizli boyut 16–32. Önce 2 haftalıkta (yaklaşık yarı süre) denenip umut verenler haftalıkta çalıştırılmalı.
- **Süre:** Her model için 1 epoch ölçülüp 30 dakikayı geçecek eğitimler için önceden onay alınmalı (ekip pratiği).

---

## Kaynaklar

**Finans ve oynaklık**
- Zhang, C., Pu, X., Cucuringu, M. & Dong, X. (2025). Graph-based methods for forecasting realized covariances. *Journal of Financial Econometrics*, 23(2). https://ideas.repec.org/a/oup/jfinec/v23y2025i2p1977-2016..html
- Zhang, C., Pu, X., Cucuringu, M. & Dong, X. (2025). Forecasting realized volatility with spillover effects: Perspectives from graph neural networks. *International Journal of Forecasting*, 41(1), 377–397. Ön baskı: https://arxiv.org/abs/2308.01419
- Brini, A. & Toscano, G. (2025). SpotV2Net: Multivariate intraday spot volatility forecasting via vol-of-vol-informed graph attention networks. *International Journal of Forecasting*, 41(3), 1093–1111. https://arxiv.org/abs/2401.06249
- Chi, Z., Gao, J. & Wang, C. Global stock market volatility forecasting incorporating dynamic graphs and all trading days. arXiv 2409.15320. https://arxiv.org/abs/2409.15320
- Chi, Z., Gao, J. & Wang, C. Graph signal processing for global stock market realized volatility forecasting. arXiv 2410.22706. https://arxiv.org/abs/2410.22706
- Wade, R. (2026). Do better volatility forecasts lead to better portfolios? Evidence from graph neural networks. arXiv 2605.19278. https://arxiv.org/abs/2605.19278
- Boetti, C. & Nunes, M. A. (2026). Network time series models for multivariate volatility forecasting. arXiv 2606.03828. https://arxiv.org/abs/2606.03828
- Feng, F. vd. (2019). Temporal relational ranking for stock prediction. *ACM TOIS*, 37(2). https://arxiv.org/abs/1809.09441
- Kim, R. vd. (2019). HATS: A hierarchical graph attention network for stock movement prediction. https://arxiv.org/abs/1908.07999
- Wang, J., Zhang, S., Xiao, Y. & Song, R. (2022). A review on graph neural network methods in financial applications. *Journal of Data Science*, 20(2), 111–134. https://arxiv.org/abs/2111.15367

**Graf modelleri**
- Jin, M. vd. (2024). A survey on graph neural networks for time series: forecasting, classification, imputation, and anomaly detection. *IEEE TPAMI*. https://arxiv.org/abs/2307.03759
- Kipf, T. & Welling, M. (2017). Semi-supervised classification with graph convolutional networks. *ICLR*.
- Hamilton, W., Ying, R. & Leskovec, J. (2017). Inductive representation learning on large graphs (GraphSAGE). *NeurIPS*.
- Veličković, P. vd. (2018). Graph attention networks. *ICLR*.
- Yu, B., Yin, H. & Zhu, Z. (2018). Spatio-temporal graph convolutional networks (STGCN). *IJCAI*.
- Li, Y., Yu, R., Shahabi, C. & Liu, Y. (2018). Diffusion convolutional recurrent neural network (DCRNN). *ICLR*. https://arxiv.org/abs/1707.01926
- Seo, Y., Defferrard, M., Vandergheynst, P. & Bresson, X. (2018). Structured sequence modeling with graph convolutional recurrent networks. *ICONIP*. https://arxiv.org/abs/1612.07659
- Wu, Z., Pan, S., Long, G., Jiang, J. & Zhang, C. (2019). Graph WaveNet for deep spatial-temporal graph modeling. *IJCAI*. https://www.ijcai.org/proceedings/2019/0264
- Bai, L., Yao, L., Li, C., Wang, X. & Wang, C. (2020). Adaptive graph convolutional recurrent network (AGCRN). *NeurIPS*. https://arxiv.org/abs/2007.02842
- Wu, Z. vd. (2020). Connecting the dots: Multivariate time series forecasting with graph neural networks (MTGNN). *KDD*. https://arxiv.org/abs/2005.11650
- Cao, D. vd. (2020). Spectral temporal graph neural network for multivariate time-series forecasting (StemGNN). *NeurIPS*. https://arxiv.org/abs/2103.07719
- Shang, C., Chen, J. & Bi, J. (2021). Discrete graph structure learning for forecasting multiple time series (GTS). *ICLR*. https://arxiv.org/abs/2101.06861
- Kipf, T. vd. (2018). Neural relational inference for interacting systems. *ICML*. https://arxiv.org/abs/1802.04687
- Graber, C. & Schwing, A. (2020). Dynamic neural relational inference. *CVPR*.
- Cheng, Y. vd. (2023). CUTS: Neural causal discovery from irregular time-series data. *ICLR*. https://arxiv.org/abs/2302.07458
- Shao, Z. vd. (2022). Spatial-temporal identity: A simple yet effective baseline for multivariate time series forecasting (STID). *CIKM*. https://arxiv.org/abs/2208.05233
- Ying, R. vd. (2019). GNNExplainer: Generating explanations for graph neural networks. *NeurIPS*. https://arxiv.org/abs/1903.03894
- Rozemberczki, B. vd. (2021). PyTorch Geometric Temporal: Spatiotemporal signal processing with neural machine learning models. *CIKM*. https://arxiv.org/abs/2104.07788

Zhang vd., GNNHAR (IJF 2025)
Zhang vd., GHAR (JFEC 2025)
Wade (2026)
SpotV2Net (IJF 2025)
Chi vd., DCRNN-HAR
MTGNN
AGCRN
GTS
Graph WaveNet
NRI
STID
GNN zaman serisi taraması (TPAMI 2024)
GAT + GRU
Temporal GAT

G