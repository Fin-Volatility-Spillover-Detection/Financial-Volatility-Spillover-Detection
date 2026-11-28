# 1. Graf modelleri: genel bakış ve bu proje için seçim

> Projenin sorusu zaten bir graf sorusu. Bu dosya, hangi graf modellerinin kullanılabileceğini ve neden Neural Granger'ın seçildiğini basitçe anlatıyor.

## 1.1 Graf bu projede ne demek?

- **Düğüm:** 49 sektörün her biri (Oil, Banks, Chips...). Grup düzeyinde çalışırken 12 ekonomik grup.
- **Kenar (ok):** "j'nin geçen haftaki sektöre özgü hareketi, bu hafta i'yi etkiliyor." Yönlüdür: j → i.
- **Kenar ağırlığı:** etkinin ne kadar güçlü olduğu.

Örnek: Oil'de geçen hafta sektöre özgü %3 düşüş oldu. Bu hafta Trans (taşımacılık) sektöründe ne olur? Bir etki varsa Oil'den Trans'a bir ok çizilir.

Planlanan VAR modelinin `A₁` matrisi (49×49) zaten böyle bir graftır: `A₁[i, j] ≠ 0` ise j'den i'ye bir kenar var demektir. Graf ML modelleri bunun iki eksiğini kapatır:
- **Doğrusal olmayan etkiler.** Örneğin Oil yalnızca büyük düştüğünde Trans'ı etkiliyor olabilir.
- **Zamanla değişen etkiler.** 2008'deki ağ ile 2015'teki ağ farklı olabilir.

Akılda tutmak için: **LSTM, AR'nin doğrusal olmayan karşılığıdır. Graf modeli de VAR'ın doğrusal olmayan karşılığıdır.**

## 1.2 GNN (graf sinir ağı) nasıl çalışır?

Temel fikre "mesaj geçirme" denir. Her sektör komşu sektörlerin geçen haftaki değerlerini okur, kendi geçmişiyle birleştirir ve gelecek haftayı tahmin eder. Örneğin Banks, RlEst ve Insur'un geçen haftasına bakar.

Kritik soru şu: komşuları kim belirliyor? Modeller bu soruya göre iki aileye ayrılır.

## 1.3 Birinci aile: grafı biz veririz, model kullanır

**GCN ve GAT (önceden verilmiş grafla)**
- **Ne yapar:** GCN komşuları sabit ağırlıkla ortalar. GAT "dikkat" mekanizmasıyla her komşuya ayrı bir ağırlık öğrenir.
- **En anlamlı kullanım:** Gerçek bir ekonomik graf vermek. Örneğin ABD girdi-çıktı tabloları (BEA): Steel'den Autos'a, Chips'ten Hardw'a giden tedarik bağları. Literatürde tedarikçi ve müşteri sektörler arasında gecikmeli etki bulunmuş (Cohen & Frazzini 2008, Menzly & Ozbas 2010).
- **Zaaf:** "Kim kimi etkiliyor" cevabını biz veriyoruz, model yeni bir ilişki keşfetmiyor. BEA sınıflandırmasını French'in 49 sektörüne eşlemek de elle yapılacak bir iş.

## 1.4 İkinci aile: model grafı kendisi öğrenir (soruya en doğrudan cevap)

| Model | Ne yapar | Fayda | Zaaf |
|---|---|---|---|
| **Neural Granger** (cMLP/cLSTM, Tank ve ark. 2021) | Her sektör için ayrı küçük bir ağ kurar. Bir ceza terimi (group lasso), gereksiz sektörlerin girişini tamamen sıfırlar. | VAR-Lasso'nun birebir doğrusal olmayan versiyonu. Yorumlanabilirliği en yüksek model. | 49 ayrı ağ eğittiği için yavaş. Ceza katsayısı ayarlanmalı. |
| **MTGNN / Graph WaveNet** (Wu ve ark. 2019, 2020) | Her sektöre öğrenilebilir bir "kimlik vektörü" atar, grafı tahmin hatasından öğrenir. | Hazır graf gerekmez, tahminde güçlü. | Öğrenilen graf nedensel değil, "tahmine yardım eden" bir graf. |
| **AGCRN** (Bai ve ark. 2020) | MTGNN'ye benzer, her sektöre ayrı parametre öğrenir. | Sektör farklılıklarını iyi yakalar. | Parametre sayısı fazla, ezberleme riski yüksek. |
| **NRI / GTS** (Kipf ve ark. 2018, Shang ve ark. 2021) | Her kenar için "var mı, yok mu" kararını olasılıksal olarak öğrenir. | Teoride zarif. | Çok veri ister, eğitmesi zor. |

## 1.5 Karşılaştırma

| Model | Grafı kim belirler | Yorumlanabilirlik | Veri ihtiyacı | Zorluk | Projeye uygunluk |
|---|---|---|---|---|---|
| VAR-Lasso (planlı) | model, doğrusal | çok yüksek | az | kolay | temel referans |
| Neural Granger (cMLP) | model | yüksek | orta | orta | **çok yüksek** |
| MTGNN / Graph WaveNet | model | orta | orta-yüksek | orta | yüksek (tahmin için) |
| GAT + tedarik zinciri grafı | biz (BEA) | orta-yüksek | orta | orta | yüksek (hipotez için) |
| GCN + korelasyon grafı | biz | düşük | orta | kolay | düşük |
| AGCRN | model | düşük | yüksek | orta | orta |
| NRI / GTS | model | yüksek | çok yüksek | zor | düşük |

## 1.6 Neden Neural Granger?

- **Soruyla birebir örtüşüyor.** Çıktısı doğrudan bir yönlü matris: "j, i'yi etkiliyor mu, ne kadar güçlü?"
- **VAR'ın devamı.** Mantık ve yorum aynı. İki modelin kenarları yan yana konup "doğrusal olmayan kısım yeni ilişki ekledi mi?" diye bakılabilir.
- **Veri boyutuna uygun.** 1.461 haftalık eğitim verisi MTGNN veya AGCRN için az, Neural Granger için yeterli.

**Sınırları:**
- **"Ne kadar" sorusunun tam cevabı değil.** Kenar gücü göreli bir skor, birimi yok. Yüzdelik cevabı ("Oil'deki şok Trans'taki belirsizliğin %4'ünü açıklıyor") Diebold–Yılmaz verir.
- **Granger nedensellik, gerçek nedensellik değil.** "j'nin geçmişi, i'nin tahminini iyileştiriyor" demek. FF3'te faiz faktörü olmadığı için Banks, RlEst ve Util arasında sahte kenarlar çıkabilir.
- **Doğrusal sinyal yoksa o da bir şey bulamaz.** Bulduğu kenarlar büyük ihtimalle gürültü olur.

## 1.7 Her graf modeli için uyarılar

- **Sinyal çok zayıf olabilir.** FF3 artıklarında sektörler arası ortalama korelasyon 0,03.
- **Plasebo testi şart.** Kaynak sektörün serisi zamanda kaydırılıp model yeniden eğitilir. Gerçek graf plasebodan belirgin biçimde iyi değilse bulgu gerçek değildir. Eski analizdeki "53 anlamlı çift" bulgusu tam bu testte çürümüştü.
- **Dikkat ağırlıkları neden-sonuç göstermez.**
- **Bulunan etkiler alt sınırdır.** FF3, büyük sektör şoklarının bir kısmını "piyasa" diye çıkarır.
- **Her yeni model** en güçlü basit modeli (oynaklıkta "HAR + ortak oynaklık") **test döneminde** geçmeli, plasebo testini ve iki yarı arasındaki kararlılık testini de geçmeli.
