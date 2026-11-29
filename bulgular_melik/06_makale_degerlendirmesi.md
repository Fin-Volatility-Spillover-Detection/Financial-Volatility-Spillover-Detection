# 6. İki makalenin değerlendirmesi ve projeye alınabilecek özellikler

> 29 Kasım 2026. Kaynaklar ve erişim durumu her makalenin başında yazılı. Yazarların ifadeleri tırnak içinde değil, özet olarak verildi. Sayılar kaynak metinden.

## 6.1 Makale 1: Son, Lee, Park, Lee (2023), Journal of Forecasting 42(7)

**"Forecasting global stock market volatility: The impact of volatility spillover index in spatial-temporal graph-based model"**

**Erişim:**
- Wiley tam metni erişime kapalı.
- Ayrıntılar, yazarın aynı çalışmayı içeren doktora tezinden okundu: Bumho Son, *Graph-based Empirical Asset Pricing*, Seul Ulusal Üniversitesi, 2022, Bölüm 3. Tez, SNU dCollection'dan indirildi ve repoya eklenmedi.
- Yayımlanan makale tezden farklı olabilir. Örneğin makalenin özetinde ortalama-varyans portföyüyle ekonomik kazanç analizi var, tezde yok.
- Makalenin GitHub deposunda (bumhoson/SpilloverVolPrediction) yalnızca veri var, kod yok.

**Veri ve kurulum (tez):**
- 8 endeks: S&P 500, DAX, CAC 40, FTSE 100, OMX Stockholm, Nikkei 225, KOSPI, Hang Seng.
- Günlük gerçekleşen varyans, 5 dakikalık verilerden (Oxford-Man). Hedef √RV.
- Örneklem Ekim 2006 – Aralık 2018. Eğitim Ekim 2006 – Kasım 2012, doğrulama Kasım 2012 – Aralık 2014, test Aralık 2014 – Aralık 2018. Tek ayrım, yeniden eğitim yok.

**Graf:**
- **DY yayılma endeksi** (Diebold–Yılmaz 2012, genelleştirilmiş varyans ayrıştırması). VAR(4) ve H = 5 gün.
- Kenar ağırlığı **net ikili yayılma**: θ̃ⱼᵢ − θ̃ᵢⱼ. Graf yönlü.
- **Yalnızca eğitim döneminden**, bir kez hesaplanıyor (sabit graf). Geleceğe bakma yok.
- Alternatif graf: eğitim dönemindeki Pearson korelasyonu (yönsüz).

**Model:**
- DCRNN: yayılan graf konvolüsyonu ve GRU'dan oluşan kodlayıcı-çözücü.
- 1 filtre, 128 ve 64 nöron, dropout 0,5, öğrenme hızı 0,001.
- Doğrulama erken durdurma ve ayar seçimi için kullanılıyor.
- Çok adımlı tahmin, bir adımlık modelin tekrar tekrar uygulanmasıyla yapılıyor.

**Referans modeller ve ölçüt:**
- Referanslar: HAR-RV (√RV), HAR-RV-KS (diğer piyasaların dünkü RV'si eklenmiş), RNN, korelasyon grafıyla aynı model.
- Hata ölçüsü MAFE: √RV'de ortalama mutlak hata.
- Diebold–Mariano testi mutlak hata ile.

**Sonuçlar (8 piyasanın ortalama MAFE'si, tez Tablo 3.2):**

| ufuk (gün) | HAR | HAR-KS | RNN | Korelasyon grafı | **DY grafı** |
|---|---|---|---|---|---|
| 1 | 0,168 | 0,167 | 0,189 | 0,164 | **0,162** |
| 5 | 0,203 | 0,206 | 0,214 | 0,218 | **0,194** |
| 10 | 0,220 | 0,220 | 0,225 | 0,263 | **0,211** |
| 22 | 0,245 | 0,244 | **0,237** | 0,371 | 0,240 |

- **Kazanç:** DY grafı HAR'a göre 1 günde yaklaşık %3,6, 5 günde %4,4, 10 günde %4,1 daha az hata yapıyor. 22 günde fark anlamlı değil (DM p = 0,40).
- **Bir piyasayı çıkarma deneyi:** S&P 500 modelden çıkarılınca diğer piyasaların hatası 1 günlük ufukta %4,4, 22 günlük ufukta %30 artıyor. Net yayılması en düşük olan Hang Seng çıkarılınca ise hata azalıyor.
- **DY ufku (H):** Kısa H, kısa vadeli tahminde en iyi. Orta ve uzun vadede H = 5 en iyi.

**Değerlendirme (zaaflar ve bizim için anlamı):**
1. **Ortak faktör kontrol edilmiyor.** Referans HAR'da piyasa veya ortak oynaklık yok. Bir piyasayı çıkarma deneyinde en büyük kaybın S&P 500'den gelmesi, bizim bulgumuzla tutarlı: "merkez düğüm" fiilen ortak şokun taşıyıcısı. Bizdeki karşılığı ortak oynaklık.
2. **Anlamlılık büyük olasılıkla abartılı.** DM testi otokorelasyon düzeltmesi olmadan t dağılımıyla yapılıyor. Çok adımlı (tekrarlanan) tahmin hataları güçlü otokorelasyonlu. DM istatistikleri −17,6 gibi çok büyük, ama ortalama MAFE farkı yalnızca %1–4. Ayrıca DY grafı korelasyon grafını 22 günlük ufukta bile p < 0,01 ile geçiyor, oysa korelasyon grafı orada çok kötü (0,371).
3. **Tek test dönemi, plasebo graf yok, grafın kararlılığına bakılmıyor.**
4. **Kazanç küçük:** HAR'a göre %3–4. Bizim "HAR + ortak oynaklık" çıtamıza karşı ne kalacağı bilinmiyor.
5. **Olumlu yanlar:** Graf yalnızca eğitimden kuruluyor (geleceğe bakma yok). Korelasyon grafı ve DY grafı karşılaştırılıyor. H duyarlılığı inceleniyor.

**Alınacak özellikler:**
- Net ikili DY yayılmasından yönlü graf.
- Korelasyon grafıyla karşılaştırma.
- Bir düğümü çıkarma deneyi.
- DY ufku H'nin duyarlılığı.
- (İsteğe bağlı) DCRNN yapısı.

## 6.2 Makale 2: Zhang, Pu, Cucuringu, Dong (2025), International Journal of Forecasting

**"Forecasting Realized Volatility with Spillover Effects: Perspectives from Graph Neural Networks"**

**Erişim:** arXiv 2308.01419 v1 (Mayıs 2023) okundu. Yayımlanan sürüm farklı olabilir. Denklemler ve ana sonuç birebir metinden, tablo değerleri daha düşük güvenilirlikte.

**Kurulum:**
- Dow Jones'taki 27 hisse, 2007–2021. Günlük RV, 5 dakikalık verilerden.
- Her ay yeniden kalibrasyon, kayan pencere.
- Tahmin ufukları 1 gün, 1 hafta, 1 ay.

**Graf:** Graphical Lasso, yani kısmi korelasyondan. Kenar 0 veya 1, yönsüz, öz-döngü yok.

**Modeller:**
- **GHAR:** HAR + W·(günlük, haftalık, aylık RV). Doğrusal.
- **GNNHAR:** Kendi geçmişi doğrusal kalıyor, yalnızca komşulardan gelen yayılma ReLU'lu bir graf katmanından geçiyor. 1–3 katman.

**Kayıp fonksiyonu:** MSE ve QLIKE. QLIKE, oynaklıkta standart olan ve düşük tahmini daha ağır cezalandıran hata ölçüsü.

**Sonuçlar:**
- En iyi model (QLIKE ile eğitilmiş, tek katmanlı GNNHAR), HAR'a göre MSE'de yaklaşık %13, QLIKE'ta yaklaşık %4 daha az hata yapıyor.
- Kazanç 1 gün ve 1 haftada var, 1 ayda kayboluyor.
- Daha uzak komşulara bakmak (çok katman) işe yaramıyor.
- QLIKE ile eğitmek büyük katkı sağlıyor.
- Doğrusal olmayan yayılmanın katkısı çalkantılı dönemlerde daha belirgin.

**Değerlendirme:**
- Ortak faktör yine kontrol edilmiyor (referans HAR).
- Graf yönsüz bir kısmi korelasyon, yani yönlü "yayılma" değil.
- Plasebo graf yok.
- Olumlu yanlar: model güven kümesi (MCS), DM testi Harvey düzeltmesiyle, sakin ve çalkantılı dönemde ayrı değerlendirme.

**Alınacak özellikler:** GHAR ve GNNHAR yapısı, QLIKE ile eğitim ve değerlendirme, sakin ve çalkantılı dönem değerlendirmesi, Graphical Lasso grafı.

## 6.3 Bağlam: Makale 1'i geliştiren bir çalışma

Chi, Gao ve Wang, arXiv 2409.15320 (DCRNN-HAR; aynı 8 endeks, 2006–2022):
- **Model:** DY grafını her 22 günlük geriye bakış penceresinden yeniden kuruyor, yanına paralel doğrusal bir HAR terimi ekliyor.
- **Sonuç:** S&P 500 için 1 günlük MSE 0,144'ten (HAR) 0,125'e iniyor. Makale 1'in modeli 0,140, Makale 2'nin GNNHAR'ı 0,136.
- **Eksikleri:** Grafın katkısı ayrıca test edilmiyor (grafsız ya da başka grafla karşılaştırma yok). QLIKE yok, DM testi raporlanmıyor.

## 6.4 Ortak sonuç

Üç çalışma da graf modellerinin HAR'a göre %3–13 kazanç sağladığını raporluyor. Ama hiçbiri:
- piyasanın ve ortak oynaklığın etkisini ayrı bir referans modelle kontrol etmiyor,
- plasebo (rastgele veya karıştırılmış) bir grafla karşılaştırma yapmıyor,
- grafın zaman içindeki kararlılığına bakmıyor.

Bizim önceki bulgularımız tam da bu noktada önemli: haftalık sektör oynaklığında "yayılma" diye görünen tahmin gücünün büyük kısmı ortak oynaklık. **Projenin katkısı, bu modelleri makalelerdeki gibi kurup hem HAR'a hem "HAR + ortak oynaklık" çıtasına ve plasebo graflara karşı test etmek.** Plan: `07_plan_graf_har_modelleri.md`.
