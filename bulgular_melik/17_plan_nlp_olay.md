# Yol haritası: olay veri tabanı, sentiment ve metin embedding'i

> 11 Aralık 2026. 7 Aralık hoca toplantısına (`16_hoca_toplantisi_2026-12-07.md`) ve NLP araştırma raporuna (`nlp_arastirma/NLP_ARASTIRMA_RAPORU.md`) dayanır. Bu bir plandır; sonuçlar ayrı raporlara yazılacak.

## 0. Sabit çerçeve

| Konu | Karar |
|---|---|
| Hedef | Sektöre özgü haftalık log oynaklık (FF3 artıklarından RV) |
| Frekans | Haftalık, W-FRI. Metin özellikleri de haftalık |
| Ölçek | Tahmin (A) için 49 sektör ve 12 grup. Olay çalışması (C) için 12 grup |
| Ayrım | Eğitim 1985–2012 · doğrulama 2013–2018 · test 2019–2026. Ayrıca kriz ve normal test pencereleri ayrı (aşama 5) |
| Çıta | M0 = HAR + ortak oynaklık |
| Asıl model | iTransformer (şu ana kadarki en iyi model). Hocanın önerisi doğrultusunda en iyi 1–2 modelde denenecek |
| Ölçü | QLIKE ve Diebold–Mariano. Plasebo: metin özellikleri zamanda kaydırılır |

Salih CAPM'e geçmeye karar verirse hedef seri değişir. Bu yüzden kod, girdi dosyasını parametre olarak alacak.

## 1. Olay veri tabanı (hoca önerisi 1–2)

**Amaç:** 1985–2026 için büyük olayları ve sektörel olayları içeren, tarihli ve sektörlere eşlenmiş bir olay listesi.

**Şema (bir satır = bir olay):**

| Sütun | Açıklama |
|---|---|
| `olay_id` | Kısa kimlik |
| `ad` | Olayın adı |
| `baslangic` | Kamuya ilk duyurulduğu gün. Olay model girdisine en erken bu haftadan itibaren girer |
| `bitis` | Yaklaşık bitiş (bilinmiyorsa boş) |
| `tur` | Savaş/jeopolitik · finansal kriz · salgın · hayvan/gıda hastalığı · enerji arzı · doğal afet · düzenleme/hukuk · teknoloji · şirket skandalı · diğer |
| `kapsam` | Bütün piyasa / birkaç sektör / tek sektör |
| `sektorler` | Doğrudan etkilenen sektörlerin kodları (49'luk listeden) |
| `kaynak_grup` | Olayın başladığı 12 gruptan biri (C için) |
| `kaynak_url` | Doğrulama kaynağı |
| `dogrulandi` | Tarih ve içerik bağımsız bir kaynaktan kontrol edildi mi |
| `uretim` | El ile mi, LLM ile mi, CrisisDB'den mi geldi |

**Adımlar:**

1. **Tohum liste.** NLP raporundaki 9 olay, ABD'yi etkileyen büyük olaylar (savaşlar, krizler) ve hocanın örnekleri (deli dana hastalığı, kuş gribi).
2. **LLM ile zenginleştirme.**
   - Her 12 grup için ayrı bir istem yazılır. İsteme o grubun sektörleri, tohum örnekleri ve sabit bir JSON şeması konur.
   - İstem şudur: "Bu sektörleri doğrudan etkileyen olayları listele."
   - **Piyasa etkisi sorulmaz.**
   - İstemler ve ham cevaplar dosyada saklanır, böylece üretim tekrarlanabilir olur.
3. **Doğrulama.** LLM tarih ve olay uydurabilir. Her olayın tarihi bağımsız bir kaynaktan kontrol edilir (haber arşivi, resmî kaynak). Doğrulanamayan olay listeden çıkar.
4. **Listeyi dondurma.** Liste, oynaklık tepkilerine bakılmadan sabitlenir.

**Look-ahead riski:** LLM, olayların sonunu ve piyasaya etkisini bildiği için "önemli" olayları sonradan seçer. Bu yüzden:

- Model girdisinde olay yalnız `baslangic` haftasından itibaren görünür.
- Seçim kuralı yazılı olur: "sektörü doğrudan ilgilendiren, tarihi belli olay".
- Sonuç yazılırken bu sınırlılık belirtilir.

**Ortak kullanım:** Bu liste Alperen'in kriz ağırlıklı loss'u ve kriz/normal test pencereleri için de etiket kaynağı olabilir. Pencere tanımı onunla birlikte yapılmalı.

**Çıktı:** `bulgular_melik/nlp_olay/veri/olaylar.csv`, istem ve ham cevap klasörü, doğrulama notları.

## 2. Haftalık metin

Her hafta için tek bir metin oluşturulur (hocanın "dönemin bütün olayları tek cümlede" önerisi). Üç kaynak, sızıntı riski artan sırayla:

1. **Şablon metin (ilk tercih).** O hafta aktif olan bütün olaylar olay listesinden şablonla birleştirilir. Örnek: "Aktif olaylar: deli dana hastalığı (gıda), Körfez savaşı (enerji)." LLM yok; içeriği yalnız olay listesi belirler.
2. **Haber başlıkları.** NYT Archive API'den o haftanın iş ve ekonomi başlıkları. Gerçek zamanlı metindir. API anahtarını senin alman gerekiyor.
3. **LLM özeti.** LLM'e yalnız o haftanın başlıkları verilip özet yazdırılır. Model geçmişi bildiği için sızıntı riski en yüksek yol bu. Yalnız karşılaştırma için kullanılacak.

## 3. Özellikler

| Kod | Özellik | Boyut | Not |
|---|---|---|---|
| F1 | Haftalık metnin cümle embedding'i (Sentence-BERT ailesi, örneğin all-MiniLM-L6-v2) | 384 | Hocanın birinci önerisi |
| F1-k | F1'in PCA ile k boyuta indirilmiş hali (k ∈ {4, 8, 16, 32}) | k | PCA yalnız eğitim döneminden; k doğrulamada seçilir |
| F2 | Olay türü 0/1 (savaş, finansal kriz, salgın …) | ~10 | Hocanın alternatifi. Bütün sektörlere ortak |
| F2-s | Sektörde aktif olay var mı (sektör × hafta 0/1) | 1 / sektör | Sektöre özgü tek bilgi kaynağı |
| F3 | Grup bazında sentiment: Loughran–McDonald ve FinBERT | 2 / grup | Haber başlıkları gelince |

Önemli ayrım: F1 ve F2 her hafta bütün sektörler için aynıdır. Yani ortak faktör gibi çalışırlar ve "bu hafta piyasada ne oluyor" bilgisini taşırlar. Sektöre özgü bilgi yalnız F2-s'den ve grup bazlı F3'ten gelir. Sektörler arası soru için bu ayrım raporda ayrıca gösterilecek.

## 4. Modeller (hocanın sırası: önce düz ekleme, sonra ağırlık)

| Adım | Model | Soru |
|---|---|---|
| 4a | M0 + F2, M0 + F2-s | Basit olay bayrakları çıtaya bir şey katıyor mu? |
| 4b | M0 + F1-k | Embedding'in birkaç bileşeni doğrusal modelde işe yarıyor mu? |
| 4c | iTransformer + F1, düz ekleme | Hocanın birinci önerisi |
| 4d | iTransformer + F1-k (PCA) | Boyut düşürmek, metnin sayısal girdiyi bastırmasını engelliyor mu? |
| 4e | iTransformer + metin kolu (ayrı küçük projeksiyon ve öğrenilen kapı) | "Bütün ağırlığı metin almasın": metnin katkısı öğrenilen bir katsayıyla sınırlanır |
| 4f | iTransformer + F2 / F2-s | Embedding işe yaramazsa hocanın alternatifi |

Her adımda:

- Ayarlar yalnız doğrulamada seçilir.
- Plasebo: metin özellikleri 52 hafta kaydırılır; gerçek metin bundan iyi olmalı.
- Test dönemine önceki çalışmalarda defalarca bakıldı; bu, sonuçlarda belirtilir.

## 5. Değerlendirme: kriz ve normal ayrı (hocanın ana önerisi)

- Test dönemi (2019–2026) içindeki kriz haftaları, olay listesinden ve ADS'den işaretlenir. Örnekler: COVID, 2020 petrol fiyat savaşı, 2022 enflasyon ve faiz şoku, 2023 SVB.
- Kriz haftalarıyla **aynı uzunlukta** normal hafta pencereleri seçilir.
- Her model iki grupta ayrı ayrı raporlanır: QLIKE, M0'a göre kazanç, DM testi.
- Pencere tanımı Alperen'le ortak olmalı, böylece ikimizin sonuçları karşılaştırılabilir.

## 6. Olay çalışması (C: kim kimi etkiliyor)

Hocanın deli dana örneği tam bu soruya karşılık geliyor:

1. Olay listesinden **tek sektörlü** olaylar seçilir. Örnek: deli dana → gıda ve restoranlar, Deepwater Horizon → enerji, SVB → bankalar.
2. Her olay için her grubun "sürpriz oynaklığı" hesaplanır: gerçekleşen oynaklık − M0 tahmini, olaydan 0–4 hafta sonrası.
3. Ortak kısım çıkarılır. Kaynak grubun ve diğer grupların tepkisi karşılaştırılır.
4. Aynı hesap rastgele seçilmiş olaysız haftalarla tekrarlanır (plasebo).

Olay sayısı az olduğu için sonuç betimleyici okunur, genel bir sektör ağı kanıtı sayılmaz.

## 7. Sıra ve bağımlılıklar

| Sıra | İş | Gerekli olan |
|---|---|---|
| 1 | Olay veri tabanı: tohum + LLM ile zenginleştirme + doğrulama | LLM erişimi (aşağıya bak) |
| 2 | F2, F2-s ve şablon metin; aşama 4a | 1 |
| 3 | F1 ve F1-k; aşama 4b–4e | 2, embedding modeli |
| 4 | Kriz/normal değerlendirme | Alperen ile ortak pencere tanımı |
| 5 | Olay çalışması (C) | 1 |
| 6 | NYT başlıkları ve sentiment (F3) | NYT API anahtarı |

## 8. Açık kararlar

1. **LLM:** Hoca GPT dedi. Zenginleştirmeyi Claude da yapabilir; önemli olan, istemlerin ve cevapların kayıtlı ve tekrarlanabilir olması. Hangisini kullanacağımıza sen karar vereceksin.
2. **NYT API anahtarı:** Hesabı ve anahtarı senin alman gerekiyor. 1–5. adımlar anahtar olmadan yürüyebilir.
3. **Kriz pencere tanımı:** Alperen'le birlikte belirlenecek.
