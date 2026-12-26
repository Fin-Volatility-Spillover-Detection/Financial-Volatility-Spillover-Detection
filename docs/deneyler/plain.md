# M4 Düz LSTM
> Otomatik üretildi: `python scripts/13_lstm_report.py`. Elle düzenlemeyin.
Ortak gövdeli çok değişkenli LSTM, 49 çıktı. Yorumlanabilirlik yapısı yok; referans model.
## Seçilen ayarlar (doğrulama döneminde)
| ayar | değer |
|---|---|
| L | 52 |
| hidden | 64 |
| dropout | 0.3 |
| weight_decay | 0.001 |
| loss | huber |

Seçim ölçütü: 3 tohum topluluğunun doğrulama R²_oos'u.

### Ayar ızgarası (32 ayar × 3 tohum), ilk 10

| ayar | topluluk_r2_oos | topluluk_yon_isabeti | ort_r2_oos | std_r2_oos | ort_en_iyi_epoch | ort_etkin_kenar |
|---|---|---|---|---|---|---|
| L52_dropout0.3_hidden64_losshuber_weight_decay0.001 | 0.00097 | 0.50554 | 0.00022 | 0.00049 | 50.66670 |  |
| L52_dropout0.0_hidden64_losshuber_weight_decay0.001 | 0.00094 | 0.50437 | 0.00017 | 0.00036 | 51.33330 |  |
| L13_dropout0.0_hidden64_losshuber_weight_decay0.001 | 0.00041 | 0.50352 | 0.00005 | 0.00055 | 14.66670 |  |
| L13_dropout0.3_hidden64_losshuber_weight_decay0.001 | 0.00035 | 0.50267 | 0.00011 | 0.00060 | 15.66670 |  |
| L52_dropout0.0_hidden16_losshuber_weight_decay0.001 | 0.00023 | 0.50150 | -0.00021 | 0.00033 | 103.00000 |  |
| L13_dropout0.3_hidden16_losshuber_weight_decay0.001 | 0.00007 | 0.50319 | -0.00011 | 0.00033 | 34.66670 |  |
| L13_dropout0.0_hidden16_losshuber_weight_decay0.001 | -0.00001 | 0.50385 | -0.00022 | 0.00043 | 31.00000 |  |
| L52_dropout0.3_hidden16_losshuber_weight_decay0.001 | -0.00019 | 0.50215 | -0.00047 | 0.00053 | 104.00000 |  |
| L52_dropout0.3_hidden64_losshuber_weight_decay0.0 | -0.00028 | 0.50737 | -0.00272 | 0.00204 | 7.00000 |  |
| L52_dropout0.3_hidden64_lossmse_weight_decay0.001 | -0.00036 | 0.50202 | -0.00238 | 0.00198 | 7.66667 |  |

![ayar ızgarası](../../results/lstm/figures/plain/izgara.png)

## Eğitim süreci (seçilen ayar, 10 tohum)

![kayıp eğrileri](../../results/lstm/figures/plain/kayip.png)
![öğrenme dinamiği](../../results/lstm/figures/plain/ogrenme.png)

### Tohum bazında

| tohum | en_iyi_epoch | son_epoch | dogrulama_r2_oos | dogrulama_yon | egitim_r2_oos | etkin_kenar | sure_sn |
|---|---|---|---|---|---|---|---|
| 0 | 65 | 95 | 0.00028 | 0.50346 | 0.00860 | None | 51.40000 |
| 1 | 9 | 39 | 0.00078 | 0.51200 | 0.00443 | None | 21.00000 |
| 2 | 78 | 108 | -0.00041 | 0.49974 | 0.00864 | None | 79.70000 |
| 3 | 31 | 61 | -0.00073 | 0.49602 | 0.00942 | None | 32.70000 |
| 4 | 39 | 69 | 0.00003 | 0.50561 | 0.00806 | None | 36.80000 |
| 5 | 91 | 121 | -0.00040 | 0.50443 | 0.00856 | None | 82.40000 |
| 6 | 28 | 58 | -0.00044 | 0.49980 | 0.00800 | None | 53.20000 |
| 7 | 28 | 58 | -0.00050 | 0.50059 | 0.00724 | None | 53.10000 |
| 8 | 42 | 72 | 0.00038 | 0.49941 | 0.00863 | None | 54.00000 |
| 9 | 61 | 91 | -0.00037 | 0.49961 | 0.00747 | None | 33.40000 |

## Doğrulama sonuçları (10 tohum topluluğu)

| metrik | değer |
|---|---|
| R²_oos (Zero'ya göre) | +0.0557% |
| yön isabeti | 50.32% |
| RMSE | 1.9225 |

## Etki matrisi (doğrulama dönemi)

Etki = ±1σ_j şoka i'nin gelecek haftaki ortalama tepkisi. Asimetri = E⁺ + E⁻ (0 = simetrik).

### En güçlü 12 kenar

| etkileyen → etkilenen | etki (σ) | etki (% puan, 1σ şok) | asimetri E⁺+E⁻ | tahmine katkı ΔMSE % | tohumlarda seçilme |
|---|---|---|---|---|---|
| Paper → Mach | 0.0137 | 0.0218 | 0.0001 | -0.0603 | 1.0000 |
| Rtail → Rubbr | 0.0131 | 0.0215 | -0.0001 | 0.3330 | 0.9000 |
| Hshld → Boxes | 0.0111 | 0.0229 | 0.0002 | 0.0903 | 0.8000 |
| Hshld → Mach | 0.0106 | 0.0169 | 0.0001 | 0.1334 | 0.8000 |
| Rtail → Txtls | 0.0105 | 0.0252 | 0.0000 | -0.0852 | 0.8000 |
| Rtail → Books | 0.0105 | 0.0172 | 0.0000 | -0.0249 | 0.8000 |
| Rtail → Boxes | 0.0103 | 0.0213 | -0.0000 | 0.1947 | 0.8000 |
| Smoke → Fin | -0.0098 | -0.0162 | 0.0001 | 0.2056 | 0.8000 |
| Autos → Mach | 0.0098 | 0.0156 | 0.0000 | 0.0927 | 0.8000 |
| Meals → Rubbr | 0.0095 | 0.0156 | -0.0001 | 0.2848 | 0.9000 |
| Rtail → Fun | 0.0095 | 0.0235 | 0.0000 | -0.0922 | 0.7000 |
| Fun → Cnstr | -0.0092 | -0.0216 | 0.0000 | -0.0763 | 0.7000 |

![etki](../../results/lstm/figures/plain/etki_val.png)
![asimetri](../../results/lstm/figures/plain/asimetri_val.png)
![ablasyon](../../results/lstm/figures/plain/ablasyon_val.png)
![ağ](../../results/lstm/figures/plain/ag_val.png)
![TO/FROM/NET](../../results/lstm/figures/plain/to_from_net_val.png)
![rejim](../../results/lstm/figures/plain/rejim_val.png)

## Sentetik veride bilinen ağı geri bulma

| ölçüt | değer |
|---|---|
| kenar_auroc | 0.9954 |
| isaret_dogrulugu | 1.0000 |
| asimetri_isaret_dogrulugu | 0.7778 |
| asimetri_auroc | 0.5341 |
| gercek_kenar | 98.0000 |
| dogrusal_kenar | 62.0000 |
| dogrusal_olmayan_kenar | 36.0000 |

![sentetik](../../results/lstm/figures/plain_synthetic/sentetik_ag.png)

## Gözlemler (kayıtlardan otomatik)

- 10 tohum topluluğunun doğrulama R²_oos'u +0.056% (Zero geçildi), yön isabeti 50.32%.
- En iyi epoch medyanı 40; tohumlar arası doğrulama R²_oos aralığı [-0.073%, +0.078%].
- Eğitim ile doğrulama R²_oos farkı ortalama 0.80 puan (sınırlı aşırı öğrenme).
- Etki matrisinin tohumlar arası kararlılığı: Spearman 0.245, en güçlü %5 kenarda Jaccard 0.154; kararlı kenar 24.
- Sentetik veride (98 bilinen kenar) kenar AUROC 0.995, işaret doğruluğu 1.000, asimetri işareti doğruluğu 0.778.
