# M5 Paylaşımlı LSTM (kendi geçmişi)
> Otomatik üretildi: `python scripts/13_lstm_report.py`. Elle düzenlemeyin.
Ekip planındaki ilk LSTM sürümü (docs/is_bolumu.md §4): bütün sektörler için ağırlıkları paylaşılan tek LSTM, her sektör sadece kendi geçmişini görür. Sektörler arası etki tanım gereği yok; tahmin referansı.
## Seçilen ayarlar (doğrulama döneminde)
| ayar | değer |
|---|---|
| L | 4 |
| hidden | 32 |

Seçim ölçütü: 3 tohum topluluğunun doğrulama R²_oos'u.

### Ayar ızgarası (9 ayar × 3 tohum), ilk 10

| ayar | topluluk_r2_oos | topluluk_yon_isabeti | ort_r2_oos | std_r2_oos | ort_en_iyi_epoch | ort_etkin_kenar |
|---|---|---|---|---|---|---|
| L4_hidden32 | 0.00027 | 0.50482 | 0.00022 | 0.00007 | 1.33333 | 0 |
| L8_hidden64 | 0.00023 | 0.50306 | 0.00010 | 0.00012 | 1.66667 | 0 |
| L8_hidden32 | 0.00022 | 0.50522 | 0.00018 | 0.00011 | 1.66667 | 0 |
| L4_hidden64 | 0.00021 | 0.50691 | 0.00011 | 0.00014 | 2.33333 | 0 |
| L12_hidden32 | 0.00020 | 0.50587 | 0.00018 | 0.00006 | 1.66667 | 0 |
| L12_hidden64 | 0.00016 | 0.50717 | 0.00011 | 0.00008 | 1.66667 | 0 |
| L8_hidden16 | 0.00003 | 0.50391 | -0.00003 | 0.00028 | 2.66667 | 0 |
| L4_hidden16 | 0.00000 | 0.50567 | -0.00006 | 0.00023 | 3.33333 | 0 |
| L12_hidden16 | -0.00001 | 0.50463 | -0.00007 | 0.00031 | 3.66667 | 0 |

![ayar ızgarası](../../results/lstm/figures/shared/izgara.png)

## Eğitim süreci (seçilen ayar, 10 tohum)

![kayıp eğrileri](../../results/lstm/figures/shared/kayip.png)
![öğrenme dinamiği](../../results/lstm/figures/shared/ogrenme.png)

### Tohum bazında

| tohum | en_iyi_epoch | son_epoch | dogrulama_r2_oos | dogrulama_yon | egitim_r2_oos | etkin_kenar | sure_sn |
|---|---|---|---|---|---|---|---|
| 0 | 2 | 32 | 0.00030 | 0.50554 | 0.00048 | 0 | 67.50000 |
| 1 | 1 | 31 | 0.00012 | 0.50365 | 0.00003 | 0 | 64.70000 |
| 2 | 1 | 31 | 0.00025 | 0.50672 | 0.00052 | 0 | 66.00000 |
| 3 | 1 | 31 | 0.00047 | 0.50659 | 0.00064 | 0 | 65.90000 |
| 4 | 1 | 31 | 0.00004 | 0.50554 | 0.00050 | 0 | 64.90000 |
| 5 | 1 | 31 | 0.00036 | 0.50548 | 0.00032 | 0 | 65.20000 |
| 6 | 2 | 32 | 0.00014 | 0.50378 | 0.00005 | 0 | 66.10000 |
| 7 | 3 | 33 | 0.00021 | 0.50483 | 0.00039 | 0 | 74.60000 |
| 8 | 5 | 35 | 0.00060 | 0.50606 | 0.00048 | 0 | 74.70000 |
| 9 | 3 | 33 | 0.00034 | 0.50639 | 0.00061 | 0 | 66.30000 |

## Doğrulama sonuçları (10 tohum topluluğu)

| metrik | değer |
|---|---|
| R²_oos (Zero'ya göre) | +0.0384% |
| yön isabeti | 50.53% |
| RMSE | 1.9227 |

## Etki matrisi

Yok: model her sektör için sadece kendi geçmişini görür (sektörler arası etki tanım gereği sıfır). Tahmin referansıdır.

## Gözlemler (kayıtlardan otomatik)

- 10 tohum topluluğunun doğrulama R²_oos'u +0.038% (Zero geçildi), yön isabeti 50.53%.
- En iyi epoch medyanı 2; tohumlar arası doğrulama R²_oos aralığı [+0.004%, +0.060%].
- Eğitim ile doğrulama R²_oos farkı ortalama 0.01 puan (sınırlı aşırı öğrenme).
