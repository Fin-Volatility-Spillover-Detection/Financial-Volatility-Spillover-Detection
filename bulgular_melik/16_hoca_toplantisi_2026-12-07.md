# Hoca toplantısı notu: 7 Aralık 2026 (Pazartesi)

> Katılanlar: Dr. Burcu Yılmaz, Salih Cengiz, Yusuf Alperen Çelik, Melik Ahmet Caymazoğlu.
> Kaynak: toplantı dökümü ve ara sunum destesi (`Finantial Spilover Detection (1).pptx`, 24 slayt, 02.12.2026).

## 1. Hocanın genel değerlendirmesi

- Ara sunumu beğendi. Kısıtlı zamana rağmen çok iş yapıldığını, olumsuz bir tablo görmediğini söyledi.
- Proje bitmedi, devam ediyor. Sonuçları iyileştirmek ayrı bir konu.
- Çalışma "akademik olarak ilgi çekici, tez çalışması gibi" bir yöne evriliyor. Finansta yüksek sonuç beklemiyor, yöntemin özgünlüğünü önemsiyor.

## 2. Ana yön: ekstrem olaylarda test

- Normal zamanlarda her sektör diğerlerini benzer şekilde etkiliyor olabilir. Orada bir şey bulunamaması normal, belki gerçekten bir şey yok.
- **Ekstrem olay case'leri bulunmalı ve model o dönemlerde test edilmeli.** Hocanın örnekleri:
  - Deli dana hastalığı et sektörünü vurdu.
  - Tavukla ilgili bir salgın restoran sektörünü vurdu.
- Test: **kriz dönemleri için ayrı test case, normal dönem için ayrı test case.** Uzunlukları eşit olmalı. Örneğin kriz dönemleri toplam 1 yıl tutuyorsa normal dönemden de 1 yıl alınıp birebir karşılaştırılır.
- Eğitim yalnız kriz dönemleriyle yapılmaz, veri çok küçülür. Eğitimde bütün veri kullanılır.

## 3. Ekip arkadaşlarının işleri (toplantıdan)

### Alperen: kriz ağırlıklı loss

- Önerisi:
  - Kriz haftaları etiketlenir.
  - Etiket modele **girdi olarak verilmez**; model tahmin yaparken kriz olup olmadığını bilmez.
  - Etiket yalnız loss'ta kullanılır: kriz haftasının hatası daha ağır cezalandırılır.
- Hocanın görüşü:
  - "Özgün bir fikir. Sonuç olumluysa literatüre katkı olur." Kriz olayları veride outlier gibi durur ve eğitimde az etki eder; bu, finansta önemli bir problem.
  - Literatürde daha önce yapılıp yapılmadığına bakılmalı.
  - Loss'u olan modellerden birinde denenmeli.
- Alperen'in diğer konuları:
  - Veriyi 1964'e kadar uzatma fikri: daha çok kriz olur, ama bazı sektörlerin verisi yok.
  - İlişkilerin zamanla değişmesi. Salih'in notu: değişemeyeceksek bile ilişkilerin nasıl değiştiğini belgelemek de bir sonuçtur.

### Salih: FF3 yerine girdi seçenekleri

- Adaylar: ADS, VIX, CAPM.
- ADS'yi modele ek değişken olarak verdi; ham veriyle bulunan ağdan pek farklı bir şey çıkmadı.
- Sıradaki: CAPM (FF3'ten daha az şey çıkarır), sonra VIX.
- VIX'in başlangıç tarihi sorun olabilir. Salih 1995 dedi; CBOE VIX serisi 1990'dan başlıyor diye biliyoruz, bu kontrol edilmeli.

### Hocanın model seçimi hakkındaki cevabı (Salih'in sorusu)

- Bitirme projesi için yeni bir fikri **en iyi 1–2 modelde** denemek yeterli. En iyi ikisi çok yakınsa ikisinde de denenir.
- Bir yöntem bir modelde etki göstermeyip diğerinde gösterebilir. Birinde etki yoksa ikinci modelde de denenmeli.
- İlk iki modelde sonuç yoksa üçüncüde çıkma ihtimali düşük. Yayın aşamasında hepsi denenir.

## 4. Benim kısmım: NLP (sentiment + olay)

Durumu anlattım: NYT Archive API gibi kaynaklar buldum. Asıl sorun sentiment için doğru sözlüğü bulmak. Üç yol düşünüyorum: finans sözlüğü (Loughran–McDonald), hazır model (FinBERT) ve LLM.

Hocanın önerileri:

1. **Sentiment'e ek olarak olay bilgisi de girilmeli:** o dönemde hangi kriz ya da olay vardı.
2. **Olay listesi GPT ile zenginleştirilmeli.**
   - Fatih Hoca'nın önerdiği veri tabanında (muhtemelen Seshat CrisisDB) yalnız büyük olaylar var: savaşlar, iç savaşlar, büyük krizler.
   - Sektörel olaylar (deli dana, tavukçuluk krizi vb.) orada yok.
   - Önerilen yöntem: GPT'ye sektör listesini ve birkaç örnek verilir. "Bu sektörleri etkileyen, savaşlar dışında hangi olaylar oldu, ekler misin?" diye sorulur. "Bizim bildiğimiz birkaç tane var, bilmediğimiz çok fazla vardır."
3. **Dönem özet cümlesi ve cümle embedding'i.**
   - Her dönem (hafta ya da ay) için o dönemdeki **bütün olaylar tek bir özet metne** girer. Tek bir tarih ya da olay olmamalı.
   - Bu metnin cümle embedding'i çıkarılır.
   - Embedding vektörü, modelin sayısal girdisinin yanına eklenir (örnek olarak LSTM'i söyledi).
4. **Ölçek sorunu:** bir yanda uzun bir embedding vektörü, bir yanda sektörel sayısal değerler var. Bütün ağırlığı metin almamalı.
   - Önce **düz yan yana ekleyip** eğitmek.
   - İşe yaramazsa embedding'in boyutunu düşürmek ya da ona ağırlık vermek. Hangi yöntemin uygun olduğu araştırılmalı ("GPT'ye soralım").
5. **Alternatif: keyword tabanlı 0/1 boyutlar.**
   - Her önemli olay türü bir boyut olur (savaş = 1/0, finansal kriz = 1/0 …).
   - Aynı olay tekrar ediyorsa 1, 0, 1, 0 gibi değerler alır.
   - Hocaya göre cümle daha iyi olur. Cümle embedding'i sonuç vermezse bu yol denenir.

Ekipten "mantıklı, deneyebiliriz" cevabı verildi.

## 5. Ara sunumdan özet (son durum)

| Bölüm | Ana mesaj |
|---|---|
| Veri ve FF3 | 49 sektör, 2.178 hafta (1985–2026). FF3 sonrası getiri korelasyonu 0,54'ten 0,03'e düşüyor, oynaklık korelasyonu 0,52'den 0,33'e. Ortak oynaklık kısmen kalıyor |
| İstatistiksel modeller | Getiride AR ve VAR-Lasso, Zero'yu geçemedi. Oynaklıkta HAR %27,4, HAR + ortak %28,9. Diğer sektörleri eklemek ek kazanç sağlamadı (fair VHAR p = 0,18) |
| LSTM (5 mimari) | Gerçek veride R²oos en fazla %0,12. Sentetik veride bilinen ağı neredeyse kusursuz buldular (AUROC ≈ 0,99). En iyisi M1 cLSTM |
| Graf modelleri (benim) | Kazanç ortak oynaklıktan geliyor, belirli bağlardan değil. Aynı haftada 66 grup çiftinin 35'i anlamlı, ama hareketin %77'si aynı gün olduğu için yön yok |
| Transformer (benim) | HAR + ortak'a göre 1 hafta ileride %3–4, 4 hafta ileride %6–7 daha az hata |
| Sonuç | Sektörler oynaklığı paylaşıyor; kararlı bir sektörden sektöre kanal bulunmadı. Ekonomi zayıfken yayılma artıyor (%65'ten %76'ya), ama bu artış ortak faktörden |
| Sonraki adımlar (sunumda) | Kısa kriz pencerelerinde test, FF3 yerine CAPM, sentiment analizi. Başarı ölçütü: üç yöntem ailesinin her biri HAR'ı geçmeli |

Not: Destenin 16. slaytında "Only the full graph beats HAR + common" yazıyor. `sunum_part3/ACIKLAMA.md`'ye göre bu ifade eksik: 49 sektörde bazı gerçek graflar da çıtayı geçiyor (%2,6 ve %0,9), full graph ise hepsinden iyi (%3,4). İleride bu sonuç yazılırken düzeltilmeli.

## 6. Bu toplantıdan çıkan işler

| Kim | İş |
|---|---|
| Alperen | Kriz ağırlıklı loss (literatür ve yöntemler), ilişkilerin zamanla değişmesi |
| Salih | Girdi seçenekleri: CAPM, VIX |
| Melik | Olay veri tabanı (GPT ile zenginleştirilmiş, sektörel olaylar dahil), sentiment, dönem özet embedding'i, 0/1 olay boyutları. Plan: `17_plan_nlp_olay.md` |
| Ortak | Kriz ve normal dönem için ayrı, eşit uzunlukta test case'ler |
