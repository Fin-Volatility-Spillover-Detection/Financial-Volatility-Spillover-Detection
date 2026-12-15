# Plan: bütün deneylerin anlamlılık testleri ve karşılaştırması

> 13 Aralık 2026, `melik-anlamlilik` dalı. Bu plan yeni sonuçlara bakılmadan önce yazıldı.
> Kaynak: 13 Aralık ekip toplantısı ve 7 Aralık hoca toplantısı.

## Uyarı: bu çalışma keşif amaçlıdır

Test dönemine (2019–2026) önceki çalışmalarda defalarca bakıldı. Bu yüzden buradaki hiçbir sonuç
"ilk kez açılan test" sayılmaz. Çoklu test sorununa karşı her aileye Benjamini–Hochberg (BH) düzeltmesi uygulanır.

## Sorular ve karar kuralları

| # | Soru | Nereden | "Evet" demek için |
|---|---|---|---|
| S1 | Önceki her modelin p değeri ne? | Toplantı | – (döküm) |
| S2 | Transformer kazancı yalnız uzun geçmişten mi geliyor? | 15 numaralı raporun açık işi | Uzun HAR (26 ve 52 hafta), iT ile arayı kapatıyorsa evet |
| S3 | Ham veri / CAPM / FF3'te diğer sektörler tahmine katkı sağlıyor mu? | Toplantı | Test döneminde HAR + ortak'a karşı DM, BH q < 0,05 ve plasebo graftan iyi |
| S4 | Ham veride "anlamlı" bulunan ikili ilişkilerin kaçı tesadüf? | Toplantı | Anlamlı çift sayısı, zaman kaydırma plasebosunun sayısından belirgin fazla ve testte tekrarlıyor |
| S5 | Kazanç kriz ve normal dönemde farklı mı? | Hoca, 7 Aralık | Kriz haftaları ve eşit uzunlukta normal haftalar ayrı raporlanır |

## Kurulum

- Hedef: sektörün haftalık log oynaklığı. Üç girdi türü: ham getiri, CAPM artığı, FF3 artığı
  (artıklar 252 günlük kayan pencereyle, yalnız geçmişten).
- Başlangıç: bu plan yazılırken 1970-07-01'di (artık hesaplanabilen ilk dönem). **15 Aralık'ta tek başlangıç `configs/config.yaml → baslangic` = 1969-07-01 oldu**
  (ham veri tam bu tarihten; FF3/CAPM artıkları 252 günlük ısınma yüzünden ilk geçerli günden, yaklaşık 1970-04). Aşağıdaki RAPOR.md bölüm 1–11'deki ilk koşular 1970-07 ile yapıldı.
  Eğitim 2012 sonuna kadar, doğrulama 2013–2018, test 2019 ve sonrası; ek varyant: eğitim 2015'te biter.
- Sıklık: haftalık (1 ve 4 hafta ileri) ve 2 haftalık (1 dönem ileri). Aylık bırakıldı (toplantı).
- Modeller: HAR, uzun HAR, HAR + ortak (M2), uzun HAR + ortak, Lasso ile diğer sektörler,
  korelasyon / Diebold–Yılmaz / tam graf, karıştırılmış graf (plasebo).
- ADS girdisi ayrı satırdır ve **look-ahead içerir** (seri geriye dönük düzeltiliyor).
- Ölçü: QLIKE. Test: tek yönlü Diebold–Mariano (Newey–West). İç içe doğrusal modeller için ayrıca Clark–West.
- Kriz etiketi: Alperen'in `crisis_labels_v0` listesi (doğrulanmamış). Ağırlıklı loss bu planın ilk halinde yoktu (Alperen'in işi); sonradan eklendi ve `RAPOR.md` bölüm 12'de raporlandı (kriz etiketi yalnız kayıp ağırlığı ve kırılım için; model girdisi değil).
- **Geçersiz sayılan bulgular (15 Aralık):** transformer sektörler arası dikkat kazancı ve metin embedding'inin kriz kazancı yalnız FF3 artığında görülmüştü. Ham veride yok (`RAPOR.md` bölüm 13.4), Alperen'in kriz etiketiyle de yok (13.6). Geçerli sonuç olarak kullanılmaz.

## Kapsam dışı

- Salih'in LSTM ve ağ sonuçları: kod ve tahminler repoda yok, yeniden test edilemiyor.
- VIX: veri repoda yok.
- Loughran–McDonald ve FinBERT: haber metni yok.
- Günlük hedef: Alperen'in açık kararı.
