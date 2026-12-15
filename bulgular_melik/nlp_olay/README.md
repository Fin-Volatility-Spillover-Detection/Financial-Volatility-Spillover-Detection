# Olay veri tabanı (aşama 1)

> **15 Aralık 2026 güncellemesi (bu klasördeki sayılar eski FF3 koşusundandır).** Aşağıdaki embedding ve sentiment deney tabloları
> FF3 artığıyla, 1985 başlangıcıyla ve **kendi LLM olay listemizden tanımlanan kriz haftalarıyla** üretildi. Sonradan yapılan kontroller
> (`../oynaklik_anlamlilik_testleri/RAPOR.md`, bölüm 13.4 ve 13.6):
> - **Embedding'in kriz kazancı geçersizdir.** Ham veride yok (kriz haftalarında oran 1,017–1,024, p = 0,87–0,99); FF3'te de Alperen'in v0 kriz etiketiyle
>   kayboluyor (32 karşılaştırmanın hiçbiri p < 0,05). Sentiment için de aynı: ham veride kazanç yok.
> - Tek küçük olumlu satır (iT + metin, 12 grup h=1, olay vuran hücreler) onlarca testten biridir; kanıt sayılmaz.
> - **Ağırlıklı loss eklendi** (RAPOR bölüm 12): kriz haftalarına W = 2, 3, 5 ağırlık, kriz etiketi yalnız kayıp ağırlığı; kriz hatası %4–8 azalıyor, anlamlı değil.
> - Bu klasördeki "kriz haftaları" tanımı (piyasa geneli ya da finansal kriz olayından sonraki 13 hafta) yerine ekip etiketi olarak Alperen'in `crisis_labels_v0` listesi kullanılır.
> - Olay listesi ve embedding hattı (Alperen'in `events_merged.csv` listesiyle, ham veride, 1969 ayrımıyla) yeniden koşulacaksa
>   güncel hali `../oynaklik_anlamlilik_testleri/RAPOR.md`'nin son bölümündedir.

> 11 Aralık 2026. Plan: `../17_plan_nlp_olay.md`, aşama 1. Hoca önerisi (7 Aralık): olay listesini LLM ile zenginleştirmek, sektörel olayları da eklemek.

## Ne var?

| Dosya | İçerik |
|---|---|
| `ortak.py` | 12 grup, 48 sektörün adları, olay türleri, şema |
| `istem_uret.py` | Grup başına LLM istemini üretir → `istemler/` |
| `istemler/*.md` | 13 istem: 12 grup ve piyasa geneli (`genel.md`). İngilizce |
| `ham_cevaplar/*.json` | İstemlere LLM cevabı (bir dosya = bir istem) |
| `birlestir.py` | Cevapları denetler ve birleştirir; doğrulama sonucunu uygular |
| `veri/olaylar_aday.csv` | 185 aday olay (doğrulanmamış) |
| `dogrulama/dogrulama_tur1.csv`, `_tur2.csv` | Doğrulama turlarının ham sonuçları |
| `dogrulama/dogrulama.csv` | Son durum: olay başına tek satır |
| `veri/olaylar.csv` | **144 doğrulanmış olay**, modelde kullanılacak liste |

Yeniden üretmek için (bu klasörden):

```bash
../../.venv/bin/python istem_uret.py
../../.venv/bin/python birlestir.py --son
```

## Nasıl üretildi?

1. **İstemler.** Her grup için sektör listesi, kurallar ve JSON şeması içeren bir istem yazıldı.
   - Olayın yalnız kendisi anlatılır. Piyasa tepkisi istenmez; bilanço, analist notu ve fiyat hareketi olay sayılmaz.
   - `baslangic`, olayın kamuya ilk duyurulduğu gündür.
2. **Cevaplar.** İstemleri Claude (claude-opus-5-5) bu sohbetin içinde cevapladı; API çağrısı yapılmadı.
   - Aynı istem yeniden çalıştırılırsa birebir aynı cevap gelmez. Bu yüzden cevaplar dosyada saklanır.
   - Aynı istemler GPT ile de çalıştırılabilir; iki listeyi karşılaştırmak, LLM'e bağımlılığı ölçmenin bir yolu olur.
3. **Denetim.** `birlestir.py` alanları, tarihleri, sektör kodlarını, türleri ve tekrar eden olayları denetler.
4. **Doğrulama.** Her olayın tarihi, LLM'in kendi bilgisi kullanılmadan, getirilen web sayfalarından kontrol edildi.
   - **Tur 1:** Wikipedia. 185 olayın 137'si doğrulandı (11'inin tarihi düzeltildi).
   - **Tur 2:** Gün bilgisi bulunamayan 48 olay için resmî siteler, haber siteleri ve Wikipedia'nın "<yıl> in the United States" sayfaları. 7 olay daha doğrulandı.
   - **Kalan 41 olay** `dogrulanamadi` durumunda. Çoğu gerçek olay, ama sayfalarda yalnız ay ya da yıl yazıyordu veya haber siteleri otomatik erişimi engelledi. Bu olaylar `olaylar.csv`'ye girmez.

## Kurallar ve dikkat edilecekler

- **Look-ahead.** Olay model girdisine en erken `baslangic` haftasından itibaren girer (hafta W-FRI). Cuma kapanışından sonra duyurulan olaylar (örneğin S&P'nin 2011'deki not indirimi) sonraki haftaya yazılmalı; bunu özellik kodu yapacak.
- **Sonradan seçim.** Olayları, sonuçlarını bilen bir LLM seçti. Liste, oynaklık tepkilerine bakılmadan donduruldu, ama "önemli olay" seçimi kaçınılmaz olarak sonradan yapıldı. Sonuçlar yazılırken bu sınırlılık belirtilmeli.
- **Düzeltilen tarihler.** `olaylar.csv`'de `llm_baslangic` (LLM'in tarihi) ve `baslangic` (doğrulanmış tarih) ayrı sütunlardır.
- **Kanıtın gücü.** Bazı `dogru` kararları makalenin kendisine değil, arama sonucu özetine dayanıyor; bu durum `dogrulama_notu` sütununda yazıyor. Seçilen gün ile gerçek gün arasında bir günlük fark çoğunlukla aynı haftaya düşer.
- **`data/raw/` dokunulmadı.** Liste ekipçe benimsenirse kalıcı yere taşınabilir.

## Özet sayılar (`olaylar.csv`, 144 olay)

| | |
|---|---|
| Kapsam | 103 tek grup · 19 birkaç sektör · 22 piyasa geneli |
| Dönem | eğitim 89 · doğrulama 17 · test 38 |
| Tek grup olaylarının kaynak grubu | döngüsel tüketim 20 · finans 18 · temel tüketim 10 · sağlık 10 · enerji 8 · altyapı 8 · sanayi 7 · metal 7 · teknoloji 6 · taşıma 6 · inşaat 2 · malzeme 1 |
| En sık türler | şirket skandalı/iflas 24 · finansal kriz 23 · düzenleme/hukuk 22 · ticaret 13 · kaza 12 |

## Deney A1: 0/1 olay boyutları, HAR + ortak (M2) üstüne

`ozellik_uret.py` haftalık özellikleri üretir (`veri/hafta_*`). `deney_olay_bayrak.py` deneyi çalıştırır; sonuç tablosu `out/deney_olay_bayrak.csv`.

- Kurulum: her düğüm için ayrı doğrusal model, QLIKE kaybı (graf çalışmasıyla aynı). Aktif pencere K ∈ {1, 4, 13}, yalnız doğrulamada seçildi; dört durumun hepsinde K = 1 seçildi.
- Plasebo: olay özellikleri 52 hafta kaydırılıp model yeniden fit edildi.
- Kriz haftaları: piyasa geneli ya da finansal kriz türündeki bir olaydan sonraki 13 hafta. Bu tanım geçici; hocanın önerdiği eşit uzunluklu kriz/normal pencereleri henüz kurulmadı.

Test QLIKE oranı (M2 = 1; 1'in altı daha az hata):

| | 12 grup h=1 | 12 grup h=4 | 49 sektör h=1 | 49 sektör h=4 |
|---|---|---|---|---|
| M2 + olay türü (15 boyut) | 1.060 | 1.053 | 1.061 | 1.056 |
| M2 + kendi sektörüne olay (1 boyut) | 0.9995 | 0.9996 | 1.002 | 1.0005 |
| aynısı, yalnız olay vuran (hafta, sektör) hücreleri | 0.991 | 0.984 | 1.188 | 0.983 |

- Olay türü boyutları testte hatayı %5–6 artırdı; en çok kriz haftalarında (%9–19). Eğitimde 15 seyrek boyutun her düğüm için ayrı katsayısı aşırı uyum gösteriyor.
- Sektör bayrağı ortalamayı değiştirmedi. Olay vuran hücrelerde 4 ölçümün 3'ünde %1–2 daha az hata var, fark anlamlı değil (p ≥ 0.19).

## Deney A2: haftalık özet metin embedding'i, M2 üstüne

Hocanın önerisi: her hafta o haftanın aktif olaylarını içeren tek bir metin (`embedding_uret.py`) → all-MiniLM-L6-v2 embedding'i (384 boyut) → PCA (yalnız eğitimden; hocanın "boyutu düşür" önerisi) → modele ek girdi. Deney: `deney_embedding_m2.py`, tablo `out/deney_embedding_m2.csv`.

- Metne yalnız olay adı, türü ve etkilediği sektörler girer. `aciklama` girmez, çünkü bazı açıklamalar olayın sonucunu anlatıyor (look-ahead).
- **ortak** metin: haftanın bütün olayları, bütün düğümlerde aynı. **sektör** metni: yalnız o düğümün sektörünü vuran olaylar.
- K (aktif pencere) ve k (PCA bileşeni) doğrulamada seçildi; ortak metin için çoğunlukla K = 4, k = 4.
- **Havuzlu katsayı:** düğüm başına ayrı katsayı, eğitimde olay görmemiş sektörlerde aşırı uydu; 49 sektörde sektör embedding'i testte patladı (QLIKE ×40). Havuzlu sürümde M2 düğüm başına fit edilir, ek özelliğin katsayısı bütün düğümler için ortaktır. Asıl sonuçlar havuzlu sürümden.

Test QLIKE oranı, havuzlu modeller (M2 = 1):

| | 12 grup h=1 | 12 grup h=4 | 49 sektör h=1 | 49 sektör h=4 |
|---|---|---|---|---|
| ortak embedding, bütün test | 0.998 | 0.994 | 0.998 | 0.995 |
| ortak embedding, kriz haftaları | 0.985 | 0.982 | 0.990 | 0.984 |
| ortak embedding, normal haftalar | 1.003 | 1.004 | 1.001 | 1.002 |
| ortak embedding, olay vuran (hafta, sektör) | 0.976 | 0.952 | 0.989 | 0.962 |
| sektör embedding, olay vuran (hafta, sektör) | 0.978 | 0.991 | 0.988 | 0.938 |
| 0/1 olay türü (havuzlu), bütün test | 1.016 | 1.019 | 1.013 | 1.021 |

- Ortak embedding kriz haftalarında M2'yi %1–2 geçiyor (p = 0.02–0.06). 52 hafta kaydırılmış embedding'i (plasebo) dört durumda da %2–3 geçiyor (p = 0.01–0.02): kazanç olayın zamanından geliyor, fazladan girdi sayısından değil.
- Normal haftalarda fark yok (+%0.1–0.4).
- 0/1 olay türü boyutları havuzlu katsayıyla da M2'nin gerisinde. Metin embedding'i aynı bilgiyi daha iyi taşıyor: hocanın sıralamasındaki gibi, 0/1 boyutlar yalnız yedek yol.
- Dikkat: kriz haftaları ve olay vuran hücreler aynı olay listesinden tanımlandı, ve listeyi sonucu bilen bir LLM seçti. Bu yüzden kazanç "olay listesi doğruysa" kazancıdır.

## Deney A3: embedding, iTransformer (M2 kurulumu) üstüne

`deney_embedding_it.py`, tablo `out/deney_embedding_it.csv`, loglar `out/deney_embedding_it_*.log`. Temel model, transformer çalışmasındaki iT|M2 (aynı L, d, katman), aynı makinede yeniden eğitildi; 5 tohum ortalaması. Embedding ayarı K = 4, k = 4 sabit (A2'de doğrulamada en sık seçilen).

- **ortak:** ortak metnin 4 bileşeni 4 ek token olarak (iTransformer'ın dış değişken biçimi).
- **sektör:** her sektör token'ına kendi sektör metninin bileşenleri doğrusal izdüşümle eklenir (sıfırdan başlatılır).

Test QLIKE oranı, yeniden eğitilen iTransformer = 1 (M2'ye göre iTransformer: 0.963 / 0.940 / 0.958 / 0.932):

| | 12 grup h=1 | 12 grup h=4 | 49 sektör h=1 | 49 sektör h=4 |
|---|---|---|---|---|
| iT + ortak + sektör, bütün test | 1.001 | 0.972 | 1.001 | 1.003 |
| iT + ortak + sektör, kriz haftaları | 0.990 (p = 0.02) | 0.933 (p = 0.09) | 1.002 | 1.001 |
| iT + sektör, olay vuran (hafta, sektör) | 0.975 (p = 0.03) | 0.854 (p < 0.001) | 0.999 | 0.929 (p = 0.007) |

- iTransformer'ın M2'ye karşı kazancı yeniden üretildi (%4–7).
- Embedding, iTransformer'ın üstüne bütün test ortalamasında yalnız 12 grup h=4'te bir şey ekliyor (−%2.8; M2'ye göre toplam 0.914, bu çalışmanın en iyi sonucu).
- Kriz haftalarında 12 grupta ek kazanç var (h=1: −%1, h=4: −%7); 49 sektörde yok.
- Sektör metni, olayın vurduğu sektör-haftalarda h=4'te hatayı %7–15 azaltıyor. Bu hücrelerin p değeri hücreleri bağımsız sayan t testinden; hücreler aynı haftada ilişkili olduğu için iyimser.
- Normal haftalarda fark yok (±%1).

## Deney B1: SF Fed günlük haber sentiment endeksi

`deney_sentiment.py`; tablolar `out/deney_sentiment_m2.csv`, `out/deney_sentiment_it.csv`. Veri `ham_veri/sffed/news_sentiment_data.xlsx` (frbsf.org, 11.12.2026'da indirildi). Shapiro, Sudhof ve Wilson'ın endeksi: 24 ABD gazetesinin ekonomi haberleri, finans sözlükleri ve yazarların haber sözlüğüyle puanlanıyor; günlük değer geriye dönük ağırlıklı ortalama. Bütün ekonomi için tek seri.

- Haftalık özellik: hafta etiketinden bir gün önceki değer, 1 haftalık değişim ve 4 haftalık değişim.
- Küçük look-ahead riski: endeks bütün örneklemle birlikte tahmin ediliyor ve 2021'de geriye doğru yeniden hesaplandı.

Test QLIKE oranı (1'in altı daha az hata):

| | 12 grup h=1 | 12 grup h=4 | 49 sektör h=1 | 49 sektör h=4 |
|---|---|---|---|---|
| M2 + sentiment (havuzlu), M2 = 1 | 1.001 | 0.993 | 1.000 | 0.993 |
| M2 + sentiment + embedding, kriz haftaları, M2 = 1 | 0.987 | 0.966 (p = 0.02) | 0.989 (p = 0.03) | 0.968 (p = 0.03) |
| iT + sentiment, iT = 1 | 1.003 | 0.981 (p = 0.07) | 1.006 | 0.993 (p = 0.05) |
| iT + sentiment + embedding, iT = 1 | 0.999 | 0.957 | 1.004 | 0.994 |
| iT + sentiment + embedding, M2 = 1 | 0.962 | **0.900** | 0.962 | 0.926 |

- Sentiment 1 hafta sonrası için bir şey katmıyor; 4 hafta sonrası için %1–2 katıyor. 52 hafta kaydırılmış sentiment'i h=4'te geçiyor (p = 0.01–0.05).
- M2'de sentiment ve embedding birbirini tamamlıyor: kriz haftalarında birlikte %3, embedding tek başına %1,5–2.
- En iyi sonuç: 12 grup h=4'te iTransformer + sentiment + embedding, M2'ye göre 0.900. iT + embedding'e göre ek kazanç %1,5 (p = 0.07).
- 49 sektörde iTransformer'ın üstüne ikisi de belirgin bir şey katmıyor.

## Açık işler

- **Elle doğrulanması öncelikli olaylar** (`dogrulama/dogrulama.csv`, durum `dogrulanamadi`):
  - Hocanın örneğine en yakın olaylar: kuş gribi 2015 ve 2022, H1N1 2009, yumurta geri çağırma 2010.
  - Ayrıca: Pfizer aşı duyurusu 2020, Amazon–Whole Foods 2017, OPEC kararları 2014/2016/2023.
- İnşaat ve malzeme gruplarında az olay var. İstem bu iki grup için yeniden çalıştırılıp liste genişletilebilir.
- Alperen'in kriz etiketleri ve kriz/normal test pencereleri bu listeden üretilebilir; tanım birlikte yapılmalı.
