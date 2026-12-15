# CLAUDE.md

This file provides guidance to Codex (claude.ai/code) when working with code in this repository.

GTU bitirme projesi (3 kişilik ekip). Soru: 49 ABD sektörü (Fama–French 49) arasındaki oynaklık yayılımı, tahmini iyileştiriyor mu, özellikle krizlerde? **Hedef: sektörlerin haftalık ve 2 haftalık log gerçekleşen oynaklığı (log RV).** Ana yol **ham veri** (ham getiri ve ham oynaklık). Ekibin dili Türkçe: dosya adları, sütun açıklamaları, docstring'ler ve dokümanlar Türkçe yazılır.

Repo iki parçadır: (1) `data/`, `scripts/`, `src/`, `tests/`: veri hazırlığı ve ortak kod; (2) `bulgular_melik/`: oynaklık deneyleri ve raporları (ana rapor: `bulgular_melik/oynaklik_anlamlilik_testleri/RAPOR.md`). Zero / AR / VAR-Lasso getiri tahmini (FF3 artığı) bu repoda yoktur ve ana hedef değildir.

Bağlam için okunacaklar (tekrar etmek yerine buradan bak):
- `BASLANGIC.md`: ekibin ortak hafızası, kesinleşmiş kararlar. Sadece kesinleşmiş karar ve mevcut durum yazılır; plan/tahmin yazılmaz.
- `docs/is_bolumu.md`: model işlerinin ortak sözleşmesi (girdi, hedef, çıktı formatı, dosya yerleri).
- `docs/kararlar.md`: veri kararlarının gerekçeleri ve değişiklik geçmişi.
- `data/processed/AI_CONTEXT.md`: her CSV'nin şeması, formüller, bilinen tuzaklar.

## Komutlar

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt && pip install -e .     # paket: sektorgraf (src/ düzeni)
pytest                                                   # 15 test, <1 sn
pytest tests/test_aggregate.py::test_biweekly_anchor     # tek test
python scripts/00_build_processed_data.py                # data/processed/ altındaki 19 CSV'yi yeniden üretir (~15 sn)
python scripts/00_build_processed_data.py --capm         # + artik_capm_*, beta_capm_* (varsayılan olarak üretilmez)
```

`pip install -e .` yapılmadıysa testler için `PYTHONPATH=src pytest`. Betik `src/`'yi kendisi `sys.path`'e ekler. `tests/test_splits.py` gerçek `data/processed/` dosyalarını okur; veri yeniden üretilince bu test de etkilenir. Linter/formatter yapılandırması yok.

## Mimari

Tek yönlü akış: `data/raw/` (French Data Library, değiştirilmez) → `scripts/00_build_processed_data.py` → `data/processed/*.csv` → `sektorgraf.data.splits` ile modeller.

- `config.py`: `load_config()` `configs/config.yaml`'ı okur, `paths` altındaki yolları repo köküne göre mutlak `Path`'e çevirir. **Bütün deneylerin başlangıç tarihi (`baslangic`, 1969-07-01) ve ortak ayrım tek kaynak olarak buradadır**; `cfg["split"]["train"][0]` buradan gelir. `data_prep` bölümü yalnız eski getiri CSV'lerinin (`_1983`/`_1985`) hazırlığı içindir, deney başlangıcı değildir.
- `data/io.py`: ham CSV'leri okur (`utf-8-sig`, sektör dosyasında BOM var), sektörleri ve faktörleri ortak günlere hizalar.
- `data/aggregate.py`: günlükten `gunluk / haftalik / 2haftalik / aylik` dönemlere birleştirme. `period_keys` dönem kimliğini üretir, `_relabel` dönem etiketini **son işlem günü** yapar. Haftalar W-FRI; 2 haftalık dönemler `BIWEEK_ANCHOR = 1985-01-11`'e hizalı. `Mkt-RF` fazla getiri olduğu için doğrudan bileşiklenmez: Mkt ve RF ayrı bileşiklenip farkı alınır.
- `data/residuals.py`: `rolling_factor_model` kayan pencereli FF3/CAPM regresyonu. t'nin katsayısı sadece `[t−window, t−1]`'den gelir. Artıkları ve bütün katsayıları döndürür. `rolling_residuals` geriye uyumluluk için tutulan kısa yol.
- `data/splits.py`: `load_processed` haftalık/2 haftalık/aylık dosyalarda son kısmi dönemi (2026-09-30) otomatik atar (dosya adında `_gunluk_` yoksa). `split(df, cfg, varyant=None)` config'teki tarihlerle eğitim/doğrulama/test böler; `varyant="2015"` eğitimin 2015'te bittiği ayrımı verir.
- `data/kriz.py`: Alperen'in kriz etiketlerini (`crisis_labels_v0/`) satırlara tarihe göre hizalar (`kriz_etiketi`, `kriz_kimligi`). Satır t'nin etiketi hedef dönemden (t+1…t+h) gelir. Testi: `tests/test_kriz.py`.
- Oynaklık (RV) dosyaları, birleştirilmiş artıklardan değil **günlük** FF3 artıklarının dönem içi kareleri toplamından üretilir.

Planlanan model kodu yeri (`docs/is_bolumu.md`): `src/sektorgraf/models/<model>.py`, `scripts/run_<model>.py`, `src/sektorgraf/evaluation/metrics.py`, `scripts/evaluate.py`. Tahminler `results/<frekans>/predictions/<model>_{val,test}.csv` (Date + 49 sektör, aynı sütun sırası, eksik değer yok; repoya commit edilir), ayarlar `results/<frekans>/params/<model>.json`.

## Kurallar (ihlali sonucu sessizce bozar)

- **Birim yüzde:** `0.45` = %0,45. Bileşik getiri `(1 + r/100)` ile.
- **Ana yol ham veridir:** ham getiri ve ham oynaklık. FF3 ve CAPM artıkları yalnız **karşılaştırma satırı** olarak kullanılır; hiçbir sonuç FF3 üzerinden raporlanmaz. `data/processed/` altındaki `artik_ff3_*_1985.csv` dosyaları eski getiri hazırlığıdır, oynaklık deneylerinin girdisi değildir.
- **Look-ahead yok.** Betalar sadece geçmişten; t+1 tahmini sadece t ve öncesinin gerçek değerleriyle; model kendi tahminini girdi yapmaz. Ölçekleme istatistikleri, DY grafı ve PCA yalnız eğitimden.
- **Başlangıç ve ayrım tek yerden:** başlangıç **1969-07-01** (`configs/config.yaml → baslangic`; 49 sektörün hepsinin verisi olan ilk gün). Eğitim başlangıç–2012 · doğrulama 2013–2018 · test 2019 ve sonrası (2026-09-30'a kadar). Ek olarak eğitimin 2015'te bittiği varyant (`split_2015`, doğrulama 2016–2018) raporlanır; **ana sonuç 2012'dir.** FF3/CAPM artıkları 252 günlük ısınma ister, bu satırlar ilk geçerli günden başlar (yaklaşık 1970-04). Tarihler koda elle yazılmaz: `load_config()` ve `split(df, cfg)`.
- **Ayarlar sadece doğrulamada seçilir** (hiperparametre, kriz ağırlığı W). Sonra model eğitim + doğrulamada yeniden fit edilir. **Test dönemi her model için bir kez açılır;** sonuca bakıp analiz derinleştirilmez.
- **HAR gecikmesi 1/4/13 ve 1/4/52 (hafta) ayrı ayrı raporlanır;** ekip birini seçene kadar biri tercih edilmez.
- **Kriz bilgisi model girdisi değildir; yalnız kayıp ağırlığıdır** (`w = 1 + (W−1)·kriz`, ağırlık hedef haftanın etiketinden). Tek istisna, ayrı deney olarak yapılan kriz türü bayrağı denemesidir (yalnız o hafta bilinen bilgi: kriz başlamış mı, türü ne; bitiş tarihi girdi olamaz). Etiketler `crisis_labels_v0/` (Alperen, v0, doğrulanmamış).
- **Metrikler:** MSE ve QLIKE; Diebold–Mariano (HAC) + Benjamini–Hochberg düzeltmesi. p değeri tek başına verilmez: yüzde iyileşme ve güven aralığı da yazılır.
- **Geçersiz sayılan bulgular:** Transformer sektörler arası dikkat bulgusu ve embedding'in kriz kazancı FF3'e özgüydü (ham veride ve Alperen'in kriz etiketiyle yok); raporda geçerli sonuç olarak kullanılmaz.
- **`data/processed/` CSV'leri elle düzenlenmez.** Kod değiştirilip betik yeniden çalıştırılır. Bir birleştirme veya regresyon kuralı değişirse `docs/kararlar.md`, `BASLANGIC.md` ve `AI_CONTEXT.md` güncellenir.
- Ekipte herkes kendi dalında, sadece kendi dosyalarında çalışır, `main`'e PR ile birleşir. `config.yaml`'a model ayarı eklenecekse kendi bölümüne (`models: <model>: ...`) eklenir.
- Bulunan sektörler arası etkiler alt sınır olarak yorumlanır; ham veride ortak oynaklık (piyasa) etkisi baskındır, bu yüzden her karşılaştırmada çıta HAR + ortak oynaklıktır.
