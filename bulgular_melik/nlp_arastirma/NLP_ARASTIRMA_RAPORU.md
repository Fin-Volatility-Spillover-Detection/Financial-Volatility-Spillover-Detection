# NLP araştırma raporu: metin verisi projede nasıl kullanılabilir?

> Hazırlayan: Melik · 7 Aralık 2026 · Araştırma seviyesinde, henüz hiçbir şey uygulanmadı.
>
> **Doğrulama durumu:** Rapor yazılırken web araması çalışmadı. Dış kaynaklarla ilgili bütün bilgiler (kapsam yılları, erişim koşulları, adresler, olay tarihleri) yapay zekâ asistanının hafızasından gelir ve **doğrulanmamıştır**. Projeyle ilgili sayılar repodaki notlardan alınmıştır. Kontrol listesi en sondadır.

## 1. Özet

- NLP'den iki şey bekliyoruz:
  - **A. Daha iyi tahmin:** haberlerden çıkan sayılar oynaklık modeline girdi olur.
  - **C. Kim kimi etkiliyor:** şokun hangi sektörde başladığını haberden öğrenip diğerlerinin tepkisini ölçeriz.
- **Veri önerisi:** A için New York Times arşiv başlıkları, C için elle hazırlanan küçük bir olay listesi.
- **Yöntem önerisi:** sektör ataması anahtar kelime ve embedding ile; sentiment için FinBERT ve Loughran–McDonald sözlüğü karşılaştırmalı.
- **Ölçek önerisi:** 49 sektör yerine 12 grup.
- Yapılabilir görünüyor ve alan uzmanlığı gerektirmiyor. Tahmini iyileştireceği **garanti değil**; bunu ölçecek bir deney planı aşağıda.

## 2. Neden metin verisi?

Şu ana kadar yalnız fiyat verisiyle çalıştık (hedef: sektöre özgü haftalık oynaklık):

- Sektörün kendi geçmişi (HAR) test döneminde oynaklık değişiminin %35–44'ünü açıklıyor.
- Graf modellerinin kazancı büyük ölçüde ortak oynaklıktan geliyor. Dönemden döneme tekrar eden ikili bir sektör bağı gösterilemedi.
- Aynı haftadaki bağların yönü fiyat verisiyle bulunamadı. Birlikte hareketin ortalama %77'si aynı gün içinde oluyor.

Metin iki yeni bilgi getirebilir: fiyat geçmişinde olmayan **olay bilgisi** ve bir şokun **nerede başladığı**. İkincisi bir varsayımdır: haberin "kaynak" dediği sektörün gerçekten kaynak olduğunu kabul etmiş oluruz.

## 3. Temel kavramlar

### 3.1 Anahtar kelime eşleştirme

Her grup için bir kelime listesi yazılır. Başlıkta kelime geçerse haber o gruba atanır. Örnek: `oil`, `crude`, `OPEC` geçerse Enerji.

Basit ve açıklanabilirdir. Listede olmayan kelimeyi kaçırır ve çok anlamlı kelimelerde yanılır (`bank` her zaman banka değildir).

### 3.2 Word embedding

Her kelime bir sayı dizisine çevrilir; anlamı yakın kelimelerin dizileri de birbirine yakın olur. `oil` ile `crude` yakın, `oil` ile `software` uzaktır. Bilinen hazır modeller: word2vec, GloVe. Kendimiz model eğitmemize gerek yoktur.

### 3.3 Keyword embedding

Anahtar kelime listesini embedding ile büyütmektir. Birkaç tohum kelime (`oil`, `drilling`) verilir, embedding uzayında en yakın kelimeler (`crude`, `rig`, `refinery`) listeye eklenir. Böylece listeyi elle yazmak için sektör bilgisi gerekmez. Eklenen kelimeler gözle kontrol edilmelidir.

### 3.4 Cümle embedding

Aynı fikrin cümle düzeyindeki halidir. Başlığın dizisi, her grubun kısa tanımının dizisiyle karşılaştırılır ve en yakın gruba atanır (örneğin Sentence-BERT ailesi). Kelime listesine takılmaz, ama neden o gruba atadığını açıklamak daha zordur.

### 3.5 Sentiment analysis

Bir yazıyı "iyi haber mi, kötü haber mi" diye sayıya çevirmektir.

**Sözlük yöntemi.** İyi ve kötü kelime listeleri sayılır.

> "Bank reports heavy **losses** and **layoffs**"
> 0 iyi, 2 kötü kelime. Skor = (iyi − kötü) / (iyi + kötü) = −1

Finans için hazır liste **Loughran–McDonald** sözlüğüdür. Genel amaçlı sözlükler `tax`, `cost`, `liability` gibi sıradan finans kelimelerini kötü sayabilir. Zayıf yanı bağlamdır: "losses narrow" (zarar azaldı) iyi haberdir, sözlük kötü sayabilir.

**FinBERT.** Finans cümleleriyle eğitilmiş hazır bir dil modelidir. Cümlenin bütününü okur ve iyi / nötr / kötü olasılıkları verir. Skor = P(iyi) − P(kötü). Eğitmeye gerek yoktur. NYT başlıklarıyla eğitilmediği için bizim veride ne kadar doğru olduğu ölçülmelidir.

**LLM'e sormak.** En esnek yoldur; sektör ve sentiment birlikte sorulabilir. Maliyetlidir, tekrar üretmesi zordur ve model geçmiş olayların sonunu bildiği için geleceğin bilgisi sızabilir.

### 3.6 Konu modelleme

Haberleri önceden etiket vermeden konulara ayırır (LDA, BERTopic). "Bu hafta ne konuşuluyor" sorusuna yarar. Konuları sektörlere eşlemek ek iş ister; ilk aşama için gerekli değildir. Konular bütün dönemden öğrenilirse look-ahead olur; yalnız eğitim döneminden öğrenilmelidir.

## 4. Hangi yöntem projeye uyar?

Emek ve hesap sütunları kaba tahmindir.

| Yöntem | Ne işe yarar | Emek | Hesap | Öneri |
|---|---|---|---|---|
| Anahtar kelime | Sektör ataması | Düşük | Dizüstü yeter | **Kullan** (ilk adım) |
| Keyword embedding | Kelime listesini büyütme | Düşük | Dizüstü yeter | **Kullan** |
| Cümle embedding | Sektör ataması | Orta | Colab GPU rahatlatır | Karşılaştırma için |
| Loughran–McDonald | Sentiment | Düşük | Dizüstü yeter | **Kullan** |
| FinBERT | Sentiment | Orta | Colab GPU | **Kullan** |
| LLM etiketleme | Sektör ve sentiment | Orta | Ücretli olabilir | Yalnız küçük kontrol için |
| Konu modelleme | Gündem özeti | Orta | Orta | Sonraya bırak |
| 10-K benzerlik grafı | Metinden sektör ağı | Yüksek | Orta | Sonraya bırak |
| Kendi modelimizi eğitmek | | Çok yüksek | Yüksek | Yapma |

**10-K benzerlik grafı:** şirketlerin yıllık faaliyet raporlarındaki iş tanımları benzer olan sektörler birbirine bağlanır (Hoberg–Phillips bu tür bir hazır veri yayımlıyor). Mevcut graf kodumuzla sınanabilir, ama yön vermez ve şu ana kadarki graf testlerinde belirli bağlantıların katkısı gösterilemedi.

## 5. Metin verisi nereden gelir?

Bizim dönem: eğitim 1985–2012, doğrulama 2013–2018, test 2019–2026.

| Kaynak | Ne verir | Dönem (doğrulanacak) | Sektöre ayrılır mı | Not |
|---|---|---|---|---|
| [NYT Archive API](https://developer.nytimes.com) | Başlık, özet, tarih, bölüm, anahtar kelimeler | 1985–2026'yı kapsar | Biz ayırırız | Ücretsiz anahtar. Her istek bir ay; 42 yıl yaklaşık 500 istek. Tam metin yok |
| [Guardian Open Platform](https://open-platform.theguardian.com) | Tam metin | yaklaşık 1999'dan | Biz ayırırız | İngiltere ağırlıklı |
| [GDELT](https://www.gdeltproject.org) | Haber tonu ve temaları | Ton ve tema 2013–2015'ten | Kısmen | Çok büyük; eğitim dönemini kapsamaz |
| [FNSPID](https://github.com/Zdong104/FNSPID_Financial_News_Dataset) | Şirket etiketli haber | 1999–2023 | Evet, şirketten | Testin sonunu kapsamaz |
| [SEC EDGAR](https://www.sec.gov/edgar) | Şirket raporları (10-K) | 1990'lardan | Evet, SIC kodu | Yıllık; haftalık sinyal değil |
| [SF Fed Daily News Sentiment](https://www.frbsf.org) | Hazır günlük sentiment skoru | 1980'den | Hayır | Bütün ekonomi için tek sayı |
| [policyuncertainty.com](https://www.policyuncertainty.com) | Haber tabanlı belirsizlik endeksleri | 1985'ten | Hayır | Bir kısmı aylık |
| [Structure of News](http://structureofnews.com) | WSJ haber konularının payları | 1984–2017 | Kısmen | Aylık; test dönemini kapsamaz |

**Neden NYT:** eğitim döneminin başından bugüne uzanan, ücretsiz erişilebilen ve metni kendimizin işleyebileceği tek aday olarak görünüyor. Zayıf yanı genel gazete olmasıdır: küçük sektörlerde haber seyrek kalabilir. Henüz sayım yapılmadı.

**Hazır endeksler** (SF Fed, belirsizlik endeksleri) NLP işi gerektirmediği için ucuz bir ek karşılaştırma olabilir. Sektör ayırmadıkları için C'ye yaramazlar.

### 5.1 Kriz veritabanları

| Veritabanı | Ne tutar | Bize uygun mu |
|---|---|---|
| [Seshat CrisisDB](https://seshatdatabank.info) (Complexity Science Hub Vienna) | Antik çağdan itibaren toplumsal krizler: iç savaş, devlet çöküşü, salgın, kıtlık | **Hayır.** Haftalık değil, borsa sektörü yok |
| Laeven–Valencia | Ülke düzeyinde bankacılık, döviz ve borç krizleri | Yetmez. Sektör bilgisi yok, ABD için çok az olay |
| Reinhart–Rogoff | Uzun dönem ülke düzeyinde finansal krizler | Yetmez. Aynı sebep |

"Viyana'daki milattan önceye uzanan veri seti" büyük ihtimalle CrisisDB'dir; bu eşleştirme de doğrulanmadı.

### 5.2 Kendi olay listemiz (taslak)

| Olay | Yaklaşık tarih | Kaynak grup | Not |
|---|---|---|---|
| Irak'ın Kuveyt'i işgali | Ağustos 1990 | Enerji | Sektör dışından gelen şok |
| LTCM çöküşü | Eylül 1998 | Finans | Rusya krizi ile iç içe |
| Dot-com çöküşü | Mart 2000 | Teknoloji | Tek bir başlangıç günü yok |
| 11 Eylül | Eylül 2001 | Taşıma | Bütün piyasayı da vurdu |
| Lehman iflası | Eylül 2008 | Finans | Kriz 2007'de başladı |
| Deepwater Horizon | Nisan 2010 | Enerji | Temiz, sektöre özgü olay |
| Petrol fiyatı düşüşü | 2014 ikinci yarı | Enerji | Yavaş yayılan şok |
| Petrol fiyat savaşı | Mart 2020 | Enerji | COVID ile karışıyor |
| SVB iflası | Mart 2023 | Finans | Temiz, sektöre özgü olay |

1987 çöküşü gibi tek bir kaynak sektörü olmayan olaylar listeye alınmaz.

## 6. Önerilen işlem hattı

```text
NYT başlıkları
   │  1. iş ve ekonomi haberlerini süz
   │  2. her haberi 12 gruptan birine ata (veya hiçbirine)
   │  3. her habere sentiment skoru ver (sözlük, FinBERT)
   ▼
Haftalık tablo: Date · grup · haber payı · sentiment (sözlük) · sentiment (FinBERT)
   ├── A: oynaklık modeline girdi
   └── C: haber patlamaları, olay listesini kontrol etmek ve genişletmek için
```

Dikkat edilecekler:

- **Look-ahead yok.** Hafta Cuma kapanışında biter. Kapanıştan sonra yayımlanan haber sonraki haftaya yazılır (New York saatiyle).
- **Haber sayısı yerine pay.** Gazetenin toplam yazı sayısı yıllar içinde değişir; o haftaki grup haberi / toplam haber kullanılır.
- **Bölüm etiketleri** onlarca yıl içinde değişmiş olabilir; süzme kuralı eski yıllarda ayrıca kontrol edilir.
- **Boş haftalar** "haber yok" olarak işaretlenir, sentiment sıfır sayılır.
- **Ölçekleme** istatistikleri yalnız eğitim döneminden alınır.

## 7. Deney planı

### 7.1 Önce yöntemin kendisini ölçmek

200 kadar başlığı iki kişi birbirinden bağımsız olarak "grup" ve "iyi / kötü / nötr" diye etiketler. Sektör ataması ve iki sentiment yöntemi bu etiketlere karşı ölçülür. Bu yapılmazsa, tahmin iyileşmediğinde sorunun yöntemde mi haberde mi olduğu anlaşılamaz.

### 7.2 A: tahmin

| Model | Girdi | Cevapladığı soru |
|---|---|---|
| M0 | HAR + ortak oynaklık | Habersiz çıta |
| M1 | M0 + haber payı | Haber yoğunluğu yetiyor mu? |
| M2 | M1 + sözlük sentiment | İyi/kötü bilgisi katkı veriyor mu? |
| M3 | M1 + FinBERT sentiment | FinBERT sözlükten iyi mi? |

- Ölçü: QLIKE. Farkın anlamlılığı: Diebold–Mariano testi. Ufuk: 1 ve 4 hafta.
- Plasebo: haber tablosu zamanda kaydırılır; gerçek haber bundan iyi olmalıdır.
- Ayarlar yalnız doğrulamada seçilir. Test dönemine önceki çalışmalarda defalarca bakıldı; bu, sonuç yazılırken belirtilmelidir. Hipotez ve plan sonuçlara bakmadan yazılır.

### 7.3 C: olay incelemesi

1. Olay listesi ve kaynak gruplar, tepkilere bakmadan **önce** sabitlenir.
2. Her olay için her grubun gerçekleşen oynaklığı ile M0'ın geçmişe dayalı tahmini arasındaki fark hesaplanır (0 ile 4 hafta sonrası).
3. Bütün gruplara ortak olan kısım çıkarılır; kalan, hangi grubun diğerlerinden fazla etkilendiğini gösterir.
4. Aynı hesap rastgele seçilmiş olaysız haftalarla tekrarlanır ve karşılaştırılır.

Sınırlılıklar: olay sayısı azdır, bu yüzden küçük etkiler görünmez. Olayları sonradan biz seçeriz. Bazı olaylar başka şoklarla karışır. Sonuç "bu olaylarda şöyle oldu" diye betimleyici okunur, genel bir sektör ağı kanıtı sayılmaz.

## 8. Yapılabilirlik

Süreler tek kişi için kaba tahmindir.

| İş | Süre | Ana risk |
|---|---|---|
| NYT verisini indirmek ve temizlemek | 1–2 gün | İstek sınırı, kullanım şartları |
| Sektör ataması | 3–5 gün | Yanlış atama; en belirsiz adım |
| Sentiment (sözlük ve FinBERT) | 2–3 gün | FinBERT başlıklarda zayıf kalabilir |
| Elle etiketleme | 1 gün | İki kişinin uyuşmaması |
| A deneyi | 3–4 gün | Kazanç çıkmayabilir |
| C olay incelemesi | 3–4 gün | Az olay |

Toplam yaklaşık 2–3 hafta.

## 9. Ekibin karar vermesi gerekenler

1. NLP kısmı uygulanacak mı, araştırma olarak mı kalacak?
2. 12 grupla çalışmak uygun mu?
3. Olay listesine hangi olaylar girecek?
4. Alperen'in ayrım ve kısa pencere çalışmasının sonucu: kısa dönemlere geçilirse GDELT ve FNSPID de seçenek olur.
5. Salih'in veri ve frekans çalışmasının sonucu: haber tablosunun frekansı ana frekansla aynı olmalıdır.

## 10. Doğrulanacaklar

- [ ] NYT Archive API: istek sınırı, metin işleme için kullanım şartları, eski yıllarda özet ve bölüm alanlarının doluluğu
- [ ] Tablodaki bütün kaynakların başlangıç ve bitiş yılları, erişim koşulları ve adresleri
- [ ] Loughran–McDonald sözlüğü ve FinBERT (`ProsusAI/finbert`) kullanım lisansları
- [ ] CrisisDB eşleştirmesi ve kapsamı
- [ ] Olay tarihleri
- [ ] Literatür taraması: haber ve sentiment ile sektör oynaklığı tahmini üzerine çalışmalar (bu raporda **yapılmadı**)
