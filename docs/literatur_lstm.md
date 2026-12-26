# Literatür taraması: LSTM ile sektörler arası etki

> Konu: 49 ABD sektörünün haftalık FF3 artıklarında **hangi sektörün hangisindeki artışı veya düşüşü ne kadar etkilediğini** LSTM tabanlı modellerle bulmak. Modellerin Zero, AR ve VAR-Lasso baseline'larını aynı ayrımda geçmesi gerekiyor.
> Hazırlayan: Salih Cengiz. Tarih: 28 Kasım 2026. Uygulama planı ve kararlar: `docs/kararlar.md`, `BASLANGIC.md`.

**Ana fikir:** Literatür, sektörler arası gecikmeli etkinin var olduğunu, ama zayıf olduğunu gösteriyor. Bu etkiyi doğrusal olmayan bir model ile ölçmenin en doğrudan yolu **neural Granger nedenselliği**: girdi düzeyinde seyreklik cezası uygulanan, her hedef için ayrı LSTM'ler (cLSTM). Etkinin yönü ve asimetrisi (artış ile düşüş arasındaki fark) ise **doğrusal olmayan etki-tepki** (GIRF) ile ölçülüyor. Taramada bu iki adımı sektör getirileri üzerinde birleştiren bir çalışma bulunamadı. Projenin özgün katkısı bu.

---

## 1. Finans: sektörler arası öngörülebilirlik

| Çalışma | Veri ve yöntem | Bulgu | Projeye katkısı |
|---|---|---|---|
| Lo & MacKinlay (1990), *Review of Financial Studies* | Haftalık hisse portföyleri, çapraz otokorelasyon | Büyük şirketlerin getirileri küçüklerin getirilerine öncülük ediyor (lead-lag) | Gecikmeli çapraz etkinin ilk kanıtı |
| Hong, Torous & Valkanov (2007), *Journal of Financial Economics* | 34 sektör, aylık, sektör getirisi ve piyasa | Perakende, hizmetler, ticari gayrimenkul, metal ve petrol piyasaya 2 aya kadar öncülük ediyor | Bilgi sektörler arasında **yavaş yayılıyor** |
| Cohen & Frazzini (2008), *Journal of Finance* | Tedarikçi–müşteri bağlantıları | Müşteri şirketin haberi, tedarikçinin getirisine gecikmeyle yansıyor | Bulunacak kenarların ekonomik yorumu |
| Menzly & Ozbas (2010), *Journal of Finance* | Girdi–çıktı tablosuyla ilişkili sektörler | Tedarik zinciriyle bağlı sektörler birbirinin getirisini öngörüyor. Etki, analist ilgisi ve kurumsal sahiplik azaldıkça büyüyor | Kenarları girdi–çıktı tablosuyla doğrulama fikri |
| Rapach, Strauss, Tu & Zhou (2019), *Journal of Financial Data Science* | 30 sektör, aylık. Bütün sektörlerin gecikmeli getirileriyle LASSO, seçim sonrası çıkarım | Anlamlı çapraz öngörülebilirlik. Sektör rotasyonu portföyünde yıllık %8'in üzerinde alfa | **Ekibin VAR-Lasso yaklaşımının finanstaki doğrudan karşılığı** |
| Zografopoulos, Iannino, Psaradellis & Sermpinis (2025), *European Journal of Operational Research* | ABD sektör portföyleri, LassoNet (seyrek girdili sinir ağı) | En önemli değişkenler değerleme oranları. Ardından kendi ve diğer sektörlerin gecikmeli getirileri geliyor | Sektör getirisinde **yorumlanabilir DL'nin en yakın örneği** |
| Gu, Kelly & Xiu (2020), *Review of Financial Studies* | ABD hisseleri, aylık, çok sayıda ML yöntemi | Sinir ağları ve ağaçlar doğrusal modelleri geçiyor. Kazanç, doğrusal olmayan etkileşimlerden geliyor | R²_oos'u sıfır tahmine göre tanımlıyor (bizim metrik). Tohum topluluğu (ensemble) ve erken durdurma pratiği |
| Fischer & Krauss (2018), *European Journal of Operational Research* | S&P 500 hisseleri, günlük LSTM | LSTM, yön tahmininde rastgele orman ve lojistik regresyonu geçiyor | Finansta LSTM'in standart referansı |

**Beklenti:** Aylık sektör verisinde bile R²_oos tipik olarak %1'in altında. Haftalık ve FF3'ten arındırılmış veride sinyal daha zayıf olacak. Bu yüzden baseline'ları geçmek büyük olasılıkla küçük farklarla olacak. Farkın anlamlılığı Diebold–Mariano testiyle hem sektör bazında hem havuzlanmış olarak gösterilmeli.

## 2. Ekonometri: "ne kadar etkiliyor" nasıl ölçülür?

- **Diebold & Yilmaz (2009, 2012, 2014):** VAR'ın tahmin hata varyansı ayrıştırmasıyla (FEVD) bağlantılılık ölçüyorlar. Her değişken için **TO** (başkalarına verdiği), **FROM** (başkalarından aldığı) ve **NET** değerleri hesaplanıyor. Yayılma (spillover) literatürünün standart dili bu.
- **Demirer, Diebold, Liu & Yilmaz (2018),** *Journal of Applied Econometrics*: Değişken sayısı çok olduğunda VAR'ı LASSO ile tahmin edip bağlantılılık ağını çıkarıyorlar (150 küresel banka). Ekibin VAR-Lasso modeli bu yaklaşımın haftalık sektör artıklarına uygulanmış hali.
- **Koop, Pesaran & Potter (1996),** *Journal of Econometrics*: Doğrusal olmayan modeller için **genelleştirilmiş etki-tepki fonksiyonu (GIRF)**. Tepki, şokun işaretine, büyüklüğüne ve o anki duruma göre değişebiliyor. Bir LSTM'den işaretli ve asimetrik etki matrisi çıkarmanın ekonometrik temeli bu.
- **Baruník, Kočenda & Vácha (2016),** *Journal of Financial Markets*: ABD hisse sektörlerinde iyi ve kötü yöndeki yayılmanın simetrik olmadığını gösteriyorlar. Çalışma oynaklık üzerine, ama "artış ile düşüş aynı şekilde yayılmıyor" fikrinin dayanağı.
- **Boşluk:** Neural ağ kullanan güncel yayılma çalışmaları, doğrusal VAR'dan hesaplanan GFEVD ağını ağa girdi olarak veriyor. Örnekler: arXiv 2608.14171 ve 2608.25369 (2026), Diebold–Yilmaz matrisini gömen bir DL tahmin modeli (Annals of Operations Research, 2026). Etki ağını doğrudan doğrusal olmayan bir modelden çıkaran bir sektör çalışması bulunamadı.

## 3. Makine öğrenmesi: yorumlanabilir LSTM ve neural Granger nedenselliği

### 3.1 Neural Granger nedenselliği

- **cLSTM: Tank, Covert, Foti, Shojaie & Fox (2022), "Neural Granger Causality", *IEEE TPAMI* 44(8).**
  - **Yöntem:** Her hedef seri için ayrı bir LSTM kuruluyor. Her girdi serisinin LSTM'e giden bütün ağırlıkları tek bir grup oluşturuyor ve bu gruplara **grup-lasso** cezası uygulanıyor. Ceza bir grubu tamamen sıfıra çektiyse, "j, i'nin Granger nedeni değil" deniyor. Proksimal gradyan adımı tam sıfırlar üretiyor.
  - **Avantajı:** LSTM uzun bağımlılıkları kendisi öğrendiği için gecikme sayısı seçimi gerekmiyor.
  - **Neden en uygun:** VAR-Lasso'nun doğrusal olmayan karşılığı. Mantık (seyreklik + Granger) ve çıktı (49×49 ağ) aynı. Kodu açık (`iancovert/Neural-GC`).
- **GVAR: Marcinkevičs & Vogt (2021), "Interpretable Models for Granger Causality Using Self-explaining Neural Networks", *ICLR*.**
  - **Yöntem:** Ağ, her an için bir VAR katsayı matrisi `Ψ_t` üretiyor. Böylece etkinin **işareti** ve **zamanla değişimi** doğrudan okunabiliyor. Seyreklik ve zaman içinde düzgünlük için cezalar kullanılıyor.
  - **Bulgu:** Etkileşim işaretlerini cLSTM'den daha iyi buluyor.
  - **Projede:** Katsayıları üreten ağ olarak LSTM kullanılıyor ("LSTM-GVAR"). Ağın ürettiği kısım sıfır olursa model VAR'a indirgeniyor.
- **Diğer neural Granger yöntemleri:** eSRU (Khanna & Tan, ICLR 2020), TCDF (Nauta vd., 2019). Finans verisinde neural Granger ve NRI denemeleri de var (Radboud yüksek lisans tezi, 2023). Bunlarda doğrusal yöntemler çoğu zaman güçlü rakip olarak kalıyor. Bu da dürüst bir karşılaştırmanın önemini gösteriyor.

### 3.2 Dikkat (attention) tabanlı yorumlanabilir LSTM

- **IMV-LSTM: Guo, Lin & Antulov-Fantulin (2019), *ICML*.**
  - **Yöntem:** Her değişkenin kendi gizli durumu var. Zamansal dikkat ve değişken dikkati birlikte değişken önemini veriyor.
  - **Bulgu:** Gerçek veride değişken önemleri Granger testiyle uyumlu çıkıyor.
  - **Projede:** 49 çıktılı uyarlama. Önem matrisi `β[i, j]` dikkat ağırlıklarından geliyor. Dikkat ağırlıkları etkinin yönünü vermiyor. Yön ve asimetri GIRF ile ölçülüyor.
- **Diğer dikkat tabanlı modeller:** DA-RNN (Qin vd., IJCAI 2017) ve Temporal Fusion Transformer (Lim vd., 2021) girdi dikkati veya değişken seçim ağlarıyla önem veriyor, ama etkinin işaretini vermiyor.
- **DeltaLag (2025, arXiv 2511.00390):** Seyrek çapraz dikkatle (cross-attention) her çift için dinamik lead-lag ilişkisini ve gecikmesini öğreniyor. Güncel ve ilgili, ama LSTM değil.

### 3.3 Modelden bağımsız açıklama

- **Integrated Gradients** (Sundararajan vd., ICML 2017) ve **SHAP** (Lundberg & Lee, NeurIPS 2017): tahmini girdilere paylaştırıyor. Projede etki matrisinin ikinci ölçümü (sağlamlık kontrolü) olarak kullanılıyor.
- **Girdi ablasyonu:** j'nin girdisi sıfırlandığında i'nin hatasının ne kadar arttığı. Granger nedenselliğinin "tahmine katkı" tanımıyla birebir örtüşüyor.

### 3.4 Kapsam dışı (ileride)

Graf sinir ağları, örneğin MTGNN (Wu vd., KDD 2020) ve GTS (Shang vd., ICLR 2021), bitişiklik matrisini veriden öğreniyor. LSTM şartı dışında kaldıkları için şimdilik denenmiyor.

---

## 4. Projeye yansıması

| Literatürden | Projede |
|---|---|
| cLSTM + grup-lasso (Tank vd.) | **M1**: ana aday. Seyrek 49×49 Granger ağı |
| IMV-LSTM (Guo vd.) | **M2**: dikkat tabanlı önem matrisi |
| GVAR (Marcinkevičs & Vogt) | **M3 LSTM-GVAR**: işaretli ve zamanla değişen katsayılar |
| Gu vd., Fischer & Krauss | **M4 düz LSTM**: yorumlanabilirlik yapısı olmayan referans. Tohum topluluğu |
| VAR karşısında AR | **LSTM-own**: her sektör sadece kendi geçmişiyle. LSTM-all ile LSTM-own karşılaştırması, VAR ile AR karşılaştırmasının doğrusal olmayan hali |
| Koop–Pesaran–Potter GIRF | ±1σ şokla `E⁺[i, j]` ve `E⁻[i, j]`. **Asimetri: `E⁺ + E⁻`** |
| Diebold–Yilmaz | TO, FROM ve NET tabloları |
| Gu vd. R²_oos | Zero'ya göre R²_oos (ekibin ortak metriği) |

**Model seçimi:** Sadece doğrulama dönemi verisi kullanılıyor.
1. **Ön koşul:** Zero'yu ve LSTM-own'u geçmek.
2. **Asıl ölçüt:** Etki matrisinin tohumlar arasında kararlı olması ve bilinen ağla üretilmiş sentetik veride doğru ağı bulabilmesi.

Test dönemi sadece seçilen model için, bir kez çalıştırılıyor.

## Kaynaklar

- Tank, A., Covert, I., Foti, N., Shojaie, A., Fox, E. (2022). Neural Granger Causality. *IEEE TPAMI*. https://arxiv.org/abs/1802.05842
- Marcinkevičs, R., Vogt, J. E. (2021). Interpretable Models for Granger Causality Using Self-explaining Neural Networks. *ICLR*. https://arxiv.org/abs/2101.07600
- Guo, T., Lin, T., Antulov-Fantulin, N. (2019). Exploring Interpretable LSTM Neural Networks over Multi-Variable Data. *ICML*. https://proceedings.mlr.press/v97/guo19b.html
- Rapach, D., Strauss, J., Tu, J., Zhou, G. (2019). Industry Return Predictability: A Machine Learning Approach. *J. Financial Data Science*. https://profiles.wustl.edu/en/publications/industry-return-predictability-a-machine-learning-approach/
- Zografopoulos, L., Iannino, M. C., Psaradellis, I., Sermpinis, G. (2025). Industry return prediction via interpretable deep learning. *EJOR* 321(1). https://ideas.repec.org/a/eee/ejores/v321y2025i1p257-268.html
- Gu, S., Kelly, B., Xiu, D. (2020). Empirical Asset Pricing via Machine Learning. *RFS* 33(5). https://www.nber.org/papers/w25398
- Fischer, T., Krauss, C. (2018). Deep learning with long short-term memory networks for financial market predictions. *EJOR* 270(2).
- Demirer, M., Diebold, F. X., Liu, L., Yilmaz, K. (2018). Estimating Global Bank Network Connectedness. *J. Applied Econometrics* 33(1). https://www.nber.org/papers/w23140
- Diebold, F. X., Yilmaz, K. (2012). Better to give than to receive. *Int. J. Forecasting* 28(1). (2014): On the network topology of variance decompositions. *J. Econometrics* 182(1).
- Koop, G., Pesaran, M. H., Potter, S. M. (1996). Impulse response analysis in nonlinear multivariate models. *J. Econometrics* 74(1).
- Baruník, J., Kočenda, E., Vácha, L. (2016). Asymmetric connectedness on the U.S. stock market. *J. Financial Markets* 27. https://arxiv.org/abs/1308.1221
- Hong, H., Torous, W., Valkanov, R. (2007). Do industries lead stock markets? *JFE* 83(2). https://escholarship.org/content/qt6x49x543/qt6x49x543.pdf
- Menzly, L., Ozbas, O. (2010). Market Segmentation and Cross-predictability of Returns. *J. Finance* 65(4). https://ideas.repec.org/a/bla/jfinan/v65y2010i4p1555-1580.html
- Cohen, L., Frazzini, A. (2008). Economic Links and Predictable Returns. *J. Finance* 63(4).
- Lo, A., MacKinlay, A. C. (1990). When are contrarian profits due to stock market overreaction? *RFS* 3(2).
- Sundararajan, M., Taly, A., Yan, Q. (2017). Axiomatic Attribution for Deep Networks. *ICML*.
- Qin, Y. vd. (2017). A Dual-Stage Attention-Based Recurrent Neural Network for Time Series Prediction. *IJCAI*.
- Lim, B. vd. (2021). Temporal Fusion Transformers. *Int. J. Forecasting* 37(4).
- DeltaLag: Learning Dynamic Lead-Lag Patterns in Financial Markets (2025). https://arxiv.org/abs/2511.00390
- Spillover-Informed Network Architecture for Global Volatility Forecasting (2026). https://arxiv.org/abs/2608.14171
- Wu, Z. vd. (2020). Connecting the Dots: Multivariate Time Series Forecasting with Graph Neural Networks. *KDD*.
