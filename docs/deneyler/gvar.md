# M3 LSTM-GVAR
> Otomatik üretildi: `python scripts/13_lstm_report.py`. Elle düzenlemeyin.
LSTM, her hafta için 49×49 işaretli katsayı matrisi üretir (sabit A + duruma bağlı D). Kaynak: Marcinkevičs & Vogt (2021), GVAR; LSTM uyarlaması.
## Seçilen ayarlar (doğrulama döneminde)
| ayar | değer |
|---|---|
| L | 13 |
| hidden | 16 |
| lags | 1 |
| lam | 0.03 |
| lam_dyn | 1.0 |
| loss | huber |

Seçim ölçütü: 3 tohum topluluğunun doğrulama R²_oos'u.

### Ayar ızgarası (48 ayar × 3 tohum), ilk 10

| ayar | topluluk_r2_oos | topluluk_yon_isabeti | ort_r2_oos | std_r2_oos | ort_en_iyi_epoch | ort_etkin_kenar |
|---|---|---|---|---|---|---|
| L13_hidden16_lags1_lam0.03_lam_dyn1.0_losshuber | 0.00025 | 0.50026 | -0.00028 | 0.00094 | 1.33333 | 0.66667 |
| L13_hidden16_lags1_lam0.03_lam_dyn0.1_losshuber | 0.00001 | 0.50261 | -0.00040 | 0.00088 | 1.00000 | 0.00000 |
| L52_hidden16_lags1_lam0.03_lam_dyn1.0_losshuber | -0.00043 | 0.50039 | -0.00085 | 0.00057 | 1.00000 | 0.00000 |
| L52_hidden16_lags1_lam0.03_lam_dyn0.1_losshuber | -0.00057 | 0.50183 | -0.00101 | 0.00064 | 1.00000 | 0.00000 |
| L13_hidden16_lags2_lam0.03_lam_dyn1.0_losshuber | -0.00067 | 0.50163 | -0.00159 | 0.00018 | 1.00000 | 0.00000 |
| L13_hidden16_lags1_lam0.01_lam_dyn1.0_losshuber | -0.00069 | 0.50326 | -0.00121 | 0.00060 | 1.00000 | 0.00000 |
| L13_hidden16_lags2_lam0.03_lam_dyn0.1_losshuber | -0.00081 | 0.50170 | -0.00179 | 0.00016 | 1.00000 | 0.00000 |
| L13_hidden16_lags1_lam0.01_lam_dyn0.1_losshuber | -0.00086 | 0.50157 | -0.00145 | 0.00053 | 1.00000 | 0.00000 |
| L13_hidden16_lags1_lam0.003_lam_dyn1.0_losshuber | -0.00118 | 0.50078 | -0.00186 | 0.00047 | 1.00000 | 0.00000 |
| L13_hidden16_lags1_lam0.003_lam_dyn0.1_losshuber | -0.00141 | 0.50039 | -0.00221 | 0.00045 | 1.00000 | 0.00000 |

![ayar ızgarası](../../results/lstm/figures/gvar/izgara.png)

## Eğitim süreci (seçilen ayar, 10 tohum)

![kayıp eğrileri](../../results/lstm/figures/gvar/kayip.png)
![öğrenme dinamiği](../../results/lstm/figures/gvar/ogrenme.png)
![seyrekleşme](../../results/lstm/figures/gvar/seyreklik.png)

### Tohum bazında

| tohum | en_iyi_epoch | son_epoch | dogrulama_r2_oos | dogrulama_yon | egitim_r2_oos | etkin_kenar | sure_sn |
|---|---|---|---|---|---|---|---|
| 0 | 1 | 31 | 0.00032 | 0.49922 | 0.03741 | 0 | 3.70000 |
| 1 | 1 | 31 | -0.00160 | 0.49909 | 0.03684 | 0 | 3.70000 |
| 2 | 2 | 32 | 0.00044 | 0.50209 | 0.06140 | 2 | 3.80000 |
| 3 | 1 | 31 | -0.00158 | 0.50150 | 0.03771 | 0 | 3.70000 |
| 4 | 1 | 31 | -0.00090 | 0.50496 | 0.03933 | 0 | 3.70000 |
| 5 | 3 | 33 | 0.00018 | 0.50469 | 0.08957 | 11 | 3.60000 |
| 6 | 1 | 31 | -0.00067 | 0.50502 | 0.03839 | 0 | 3.50000 |
| 7 | 1 | 31 | -0.00080 | 0.49948 | 0.04047 | 0 | 3.50000 |
| 8 | 1 | 31 | -0.00174 | 0.49315 | 0.03849 | 0 | 3.50000 |
| 9 | 3 | 33 | 0.00033 | 0.50952 | 0.08456 | 10 | 3.60000 |

## Doğrulama sonuçları (10 tohum topluluğu)

| metrik | değer |
|---|---|
| R²_oos (Zero'ya göre) | +0.0289% |
| yön isabeti | 50.29% |
| RMSE | 1.9228 |

## Etki matrisi (doğrulama dönemi)

Etki = ±1σ_j şoka i'nin gelecek haftaki ortalama tepkisi. Asimetri = E⁺ + E⁻ (0 = simetrik).

### En güçlü 12 kenar

| etkileyen → etkilenen | etki (σ) | etki (% puan, 1σ şok) | asimetri E⁺+E⁻ | tahmine katkı ΔMSE % | tohumlarda seçilme |
|---|---|---|---|---|---|
| Rtail → Rubbr | 0.0192 | 0.0314 | -0.0012 | 0.2739 | 1.0000 |
| Fun → Cnstr | -0.0156 | -0.0367 | 0.0005 | -0.0197 | 1.0000 |
| Autos → Mines | 0.0151 | 0.0413 | -0.0005 | 0.1218 | 1.0000 |
| Cnstr → Paper | -0.0128 | -0.0201 | -0.0005 | -0.3071 | 1.0000 |
| Guns → Meals | -0.0127 | -0.0213 | -0.0005 | -0.0188 | 1.0000 |
| RlEst → Soda | 0.0124 | 0.0375 | 0.0004 | -0.2403 | 1.0000 |
| MedEq → Ships | -0.0121 | -0.0331 | -0.0007 | -0.0489 | 1.0000 |
| Autos → BusSv | 0.0120 | 0.0109 | -0.0003 | 0.2144 | 1.0000 |
| Fun → Soda | 0.0119 | 0.0361 | -0.0006 | -0.0459 | 1.0000 |
| Fun → Beer | 0.0116 | 0.0244 | -0.0003 | -0.0861 | 0.9000 |
| Smoke → Banks | -0.0115 | -0.0183 | 0.0015 | 0.2657 | 0.8000 |
| Util → Fun | -0.0113 | -0.0280 | 0.0001 | -0.1175 | 0.8000 |

![etki](../../results/lstm/figures/gvar/etki_val.png)
![asimetri](../../results/lstm/figures/gvar/asimetri_val.png)
![ablasyon](../../results/lstm/figures/gvar/ablasyon_val.png)
![modele özgü](../../results/lstm/figures/gvar/native_val.png)
![ağ](../../results/lstm/figures/gvar/ag_val.png)
![TO/FROM/NET](../../results/lstm/figures/gvar/to_from_net_val.png)
![rejim](../../results/lstm/figures/gvar/rejim_val.png)

## Sentetik veride bilinen ağı geri bulma

| ölçüt | değer |
|---|---|
| kenar_auroc | 1.0000 |
| isaret_dogrulugu | 1.0000 |
| asimetri_isaret_dogrulugu | 1.0000 |
| asimetri_auroc | 0.9946 |
| gercek_kenar | 98.0000 |
| dogrusal_kenar | 62.0000 |
| dogrusal_olmayan_kenar | 36.0000 |

![sentetik](../../results/lstm/figures/gvar_synthetic/sentetik_ag.png)

## Gözlemler (kayıtlardan otomatik)

- 10 tohum topluluğunun doğrulama R²_oos'u +0.029% (Zero geçildi), yön isabeti 50.29%.
- En iyi epoch medyanı 1; tohumlar arası doğrulama R²_oos aralığı [-0.174%, +0.044%].
- Eğitim ile doğrulama R²_oos farkı ortalama 5.10 puan (belirgin aşırı öğrenme).
- Etkin sektörler arası kenar sayısı (tohum ortalaması): 2 / 2352.
- Etki matrisinin tohumlar arası kararlılığı: Spearman 0.399, en güçlü %5 kenarda Jaccard 0.287; kararlı kenar 50.
- Sentetik veride (98 bilinen kenar) kenar AUROC 1.000, işaret doğruluğu 1.000, asimetri işareti doğruluğu 1.000.
