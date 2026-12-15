# Anlamlılık testleri ve ham veri tekrarı: basit anlatım

> 13–14 Aralık 2026, `melik-anlamlilik` dalı. Ayrıntılı tablolar: `oynaklik_anlamlilik_testleri/RAPOR.md`.
> Hepsi keşif amaçlıdır: test dönemi (2019–2026) daha önce de kullanıldı. Ekip kararı değildir.

## Ne sorduk

1. Diğer sektörleri bilmek, bir sektörün gelecek haftaki oynaklığını daha iyi tahmin ettiriyor mu?
2. Aynı hafta içinde sektörler piyasanın ötesinde birlikte hareket ediyor mu?
3. Kriz dönemlerinde durum değişiyor mu?

Karşılaştırma çoğunlukla "HAR + ortak"a karşıdır: sektörün kendi geçmişi ve genel piyasa oynaklığı. p değeri 0,05'in
altındaysa fark "anlamlı" sayıldı.

## Kısa cevaplar

1. **Tahmin:** Hayır. Belirli sektör bağlantıları ne ham veride ne FF3'te tahmine katkı veriyor.
2. **Aynı hafta:** Ham veride, 49 sektörde evet. Yönü belirlenemiyor. FF3 verisinde neredeyse yok.
3. **Kriz:** Krize özel bir kazanç kanıtlanamadı. Test döneminde yalnız 63–78 kriz haftası var.

## Ne denedik

| Deney | Sonuç (ağırlıklı olarak ham veri) | Anlamlı mı |
|---|---|---|
| 2352 sektör çifti tek tek | Ortak kontrolsüz 1832 çift "anlamlı"; kontrollü 28; testte tekrarlayan 1 | Hayır |
| Doğrusal modeller ve graflar (Lasso, korelasyon, Diebold–Yılmaz) | En iyi fark %0,5 | Hayır |
| Neural Granger, graf sinir ağları | En çok %2,4 iyi (p = 0,18) | Hayır |
| Kenarların dönemden döneme tutması | Lasso şans düzeyinde, Neural Granger zayıf | Kararsız |
| Transformer, 1 ve 4 hafta | %2 ve %4–6 iyi (p = 0,03; 0,07–0,09) | 1 haftada evet; kazanç diğer sektörlerden gelmiyor |
| Aynı hafta yapısı, 49 sektör | %4–8 iyi (p < 0,001; karıştırılmış grafa karşı p = 0,01) | **Evet** (tahmin değil) |
| Haber metni, olay bayrağı, SF Fed sentiment | Bütün testte ve krizde kazanç yok | Hayır (istisna: 12 grup, olaylı sektör haftaları, %1,1) |
| Ağırlıklı loss | Krizde %4–8 iyi (p = 0,07–0,11), normal haftalarda kötü | Hayır |
| Alperen'in olay listesi model girdisi olarak | 64 karşılaştırmada HAR + ortak'ı anlamlı geçen yok | Hayır |

FF3 verisinde iki zayıf iz vardı: transformer'ın sektörler arası dikkati (normal haftalarda) ve metin embedding'inin
kriz haftalarındaki %1–2 kazancı. İkisi de ham veride görülmedi. Embedding'in kriz kazancı ayrıca kriz
tanımına bağlı: Alperen'in etiketiyle FF3'te de anlamlı değil.

## Aynı hafta bulgusu

Piyasa şoku ve diğer sektörlerin ortalaması bilindikten sonra, belirli sektörleri bilmek o haftaki şokun hatasını
azaltıyor. Grup ortalaması ile büyüklük ve değer faktörleri (SMB, HML) eklenince de %3–4 kazanç kalıyor.

Öne çıkan çiftler: Hardw–Chips, Banks–Fin, MedEq–Drugs, Steel–Mines, Banks–Insur, Food–Beer.

- Bu bir tahmin değildir: aynı haftanın bilgisi kullanılıyor.
- Yön yoktur: "Banks, Fin'i etkiliyor" denemez.
- 12 grup düzeyinde görülmüyor.
- FF3 ile farkın nedeni belirlenmedi; ham koşu 1970'ten, eski FF3 koşusu 1985'ten başlıyor.

## Alperen'in verisini nasıl kullandık

Kriz pencereleri hiçbir zaman model girdisi olmadı (sonradan belirlendikleri için look-ahead olur).

1. **Sonuçları bölmek:** haftalık kriz etiketiyle "kriz / normal" ayrı raporlandı.
2. **Ağırlıklı loss:** eğitimde kriz haftalarındaki hataya 2, 3, 5 kat ağırlık. HAR gecikmesi açık karar olduğu için
   1/4/13 ve 1/4/52 ikisi de koşuldu.
3. **Olay çalışması:** petrol, banka ve finans kaynaklı olaylardan sonra diğer sektörler beklenenden fazla oynuyor mu?
   Banka olaylarında bankaların kendisi tepki veriyor (p = 0,004); diğer sektörlere yayılma ham veride şans düzeyinde.
4. **Olay listesi girdi olarak:** yalnız başlangıç tarihleriyle (o gün bilinen). İşe yaramadı.

Haber metni yok, yalnız olay ve tarih listesi. Etiketler v0 ve doğrulanmamış.

## Sunumda ne söylenebilir

> "Sektör oynaklığı tahmin edilebiliyor, ama belirli bir sektörün diğerini tahmin etmeye yardım ettiğini gösteremedik.
> Aynı hafta içinde bazı sektör çiftleri birlikte hareket ediyor; yönü belli değil."

Söylenmemesi gerekenler: "ham veride anlamlı yayılma ağı bulduk", "HAR'ı geçtik, demek ki sektörler arası etki var".

## Denenmeyenler ve açık konular

- Loughran–McDonald ve FinBERT: haber metni gerekiyor (öneri: Guardian API, ücretsiz anahtar, 1999'dan itibaren).
- Salih'in LSTM, CAPM ve ADS sonuçları: tahmin dosyaları repoda yok, aynı testlere sokulamadı.
- VIX, Graph WaveNet, günlük tahmin modeli, yeni test tarihleri.
- Ekip kararı bekleyenler: haftalık HAR gecikmeleri, günlük hedef (Alperen'in README'sindeki açık kararlar).
- Bu klasördeki dosyalar henüz commit edilmedi; `crisis_labels_v0/` de repoda değil.
- Commit sırasında `oynaklik_anlamlilik_testleri/ham_kosu/` (148 MB) ve `ham_nlp/` (20 MB) dışarıda bırakılmalı; `6_ham_kosu.py` ve
  `10_ham_nlp.py` bunları yeniden üretir. Ham sonuçların logları da bu klasörlerin içindedir.
