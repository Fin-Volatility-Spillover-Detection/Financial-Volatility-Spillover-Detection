# 2. Getiriden oynaklığa geçiş ve ilk kontroller

## 2.1 Getiride sinyal yok

Ekibin haftalık FF3 getiri artıklarındaki sonucu (Zero ile AR karşılaştırması):

| model | RMSE | R² (Zero'ya göre) | yön isabeti |
|---|---|---|---|
| Zero | 2,6074 | 0 | – |
| AR | 2,6085 | −%0,09 | %50,5 |

Ne sektörün kendi geçmişi ne de (VAR'da) diğer sektörlerin geçmişi gelecek haftanın sektöre özgü getirisini tahmin ettiriyor. Yön isabeti yazı turayla aynı. Bu bulgu finans teorisiyle tutarlı: piyasa sektöre özgü haberi bir hafta içinde fiyatlara yansıtıyor.

Not: Getiri tahmininde örneklem dışı R² için %0,5–1 bile anlamlı kabul edilir (Campbell & Thompson 2008). Burada R² negatif, yani gerçekten sinyal yok.

## 2.2 Neden oynaklık?

- **Getirinin yönü tahmin edilemez, büyüklüğü edilir.** Çalkantılı bir haftanın ardından genellikle yine çalkantılı bir hafta gelir. Bu, finansın en sağlam bulgularından biri.
- **Soru neredeyse aynı kalıyor.** "Banks'te oynaklık arttığında, sonraki hafta RlEst ve Insur'da da artıyor mu?"
- **Veri hazırdı:** `data/processed/oynaklik_rv_ff3_haftalik_1985.csv`. Repo adı da "Volatility Spillover".
- **Hedef:** `log(RV / n_gun × 5)`. Kısa haftalar (4, 3 veya 1 işlem günü) mekanik olarak küçük RV verdiği için günlük ortalamaya çevrilip logaritması alındı.

**Kritik tuzak: oynaklıkta Zero anlamlı bir referans değil.** Oynaklık her zaman pozitif ve kendi geçmişiyle güçlü şekilde ilişkili. Asıl soru "VAR, AR'den iyi mi?" olmalı. Eski analizdeki R² 0,55 / 0,44 bulgusu tam da bu yüzden çökmüştü: her birim kendi eğitim ortalamasıyla kıyaslanmıştı.

## 2.3 İlk kontrol: 49 sektör (yalnızca doğrulama 2013–2018)

Kod: `oynaklik_yayilmasi_neural_granger_var_dy/vol_check.py`

| Model | R² | DM p | Plasebo |
|---|---|---|---|
| Kendi geçmişi (HAR), eğitim ortalamasına göre | %27,9 | <0,0001 | |
| + ortak oynaklık, HAR'a göre | +%1,9 | 0,005 | |
| Saf VAR (Lasso), HAR'a göre | +%0,7 | 0,043 | 20 kaydırmanın hiçbiri geçmedi |
| Ortak oynaklığın üstüne VAR | +%0,16 | 0,079 | 20 kaydırmanın hiçbiri geçmedi |

- HAR: sektörün son 1, 4 ve 13 haftalık oynaklık ortalamaları.
- Ortak oynaklık: bütün sektörlerin ortalama log oynaklığı ve piyasanın log oynaklığı.

**Kenar kararlılığı** (`stability.py`, eğitim iki yarıya bölündü):
- Ortak kenar sayısı 307, rastgele beklenen de 307.
- Ortak kenarlarda işaret uyumu %52.
- En güçlü 50 kenardan yalnızca 1'i iki dönemde de çıktı.
- Listenin başındaki kenarlar ekonomik olarak anlamsız (Steel → Smoke, Ships → Hshld).

**Sonuç:** Yayılma büyük ölçüde sistemik. Ortak faktörün ötesindeki ikili etki çok küçük ve hangi çiftten geldiği belirlenemiyor.

## 2.4 Diebold–Yılmaz (DY) nedir, nasıl kullanıldı?

- **DY bir tahmin modeli değil.** Önce bir VAR kurulur, sonra bu VAR'ın katsayılarından şu hesaplanır: "Trans'ın oynaklığındaki belirsizliğin yüzde kaçı Oil'deki şoklardan geliyor?" (genelleştirilmiş varyans ayrıştırması). DY, VAR'ın bulduğu ağı yüzdelerle okumanın bir yoludur. Termometre gibi düşünün: ateşi ölçer, ama düşürmez.
- **"Başarımız DY'ye mi dayanır?" sorusu.** Dayanmaz, çünkü DY modele girdi olarak verilmedi. İki seçenek konuşuldu:
  - **A (seçilen):** DY yalnızca karşılaştırma ve yorum için kullanılır. Neural Granger grafı yalnızca veriden öğrenir, sonra iki yöntemin aynı ağı bulup bulmadığına bakılır.
  - **B:** DY ağı bir GAT veya GCN'ye hazır graf olarak verilir. Meşru bir yöntem, ama o zaman başarı ölçütü "aynı bilgiyi taşıyan VAR'ı geçiyor mu?" olur.
- **Standart DY'nin iki zaafı:**
  - Ortak faktörü ayırmaz. Bizde yayılmanın çoğu ortak faktör olduğu için yüksek bir yayılma gösterir.
  - Aynı hafta içindeki birlikte hareketi de "yayılma" olarak sayar.

## 2.5 On iki grup ve DY tabloları

Kod: `oynaklik_yayilmasi_neural_granger_var_dy/group_dy.py`. 12 ekonomik grup: temel tüketim, döngüsel tüketim, sağlık, malzeme, metal ve madencilik, enerji, altyapı, sanayi, inşaat, teknoloji, taşıma ve toptan, finans.

- **Tahmin (doğrulama):** HAR, eğitim ortalamasına göre %37,2. Ortak oynaklık +%1,35 (p = 0,11). Ortak oynaklığın üstüne VAR +%0,14 (p = 0,27, plasebo p = 0,26).
- **Kenar kararlılığı:** Ortak kenar sayısı 61 (rastgele beklenen 63), işaret uyumu %49. Gruplamak da kenarları kararlı hâle getirmedi.

DY (eğitim dönemi, 10 haftalık ufuk):

| | Toplam yayılma | Ortak faktörü çıkarılmış |
|---|---|---|
| 12 grup | %68 | %16 |
| 49 sektör | %71 | %20 |

Yayılmanın yaklaşık **dörtte üçü ortak faktör**. Ortak faktörü çıkarılmış ikili tablolar zamanda kararlı değil: iki yarı arasındaki korelasyon 0,03–0,11.

## 2.6 FF3 olmadan ham veriyle yapsak?

Sonuçlar büyük ihtimalle **daha iyi görünür, ama gerçek bir iyileşme olmaz**. FF3 piyasanın genel hareketini ayıklıyor. Ayıklanmazsa bütün sektörler aynı anda sarsılmış görünür, model de bunu "sektörler birbirini etkiliyor" diye okur. Proje bunu zaten bir kez ölçmüş:
- Ham getirilerde ortalama korelasyon 0,54, FF3 sonrası 0,03.
- Ekibin günlük ön denemesinde ham veride 868 Granger kenarı vardı, piyasa etkisi çıkarıldıktan sonra 58.

Yine de bir sağlamlık kontrolü olarak anlamlı olabilir: "FF3 gerçek yayılmayı mı sildi?" (2008'deki bankalar örneği). Adil yapmak için ham oynaklıkta da "ortak oynaklık" çıtası korunmalı. Bu kontrol **henüz yapılmadı**.
