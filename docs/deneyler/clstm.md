# M1 cLSTM + grup-lasso
> Otomatik üretildi: `python scripts/13_lstm_report.py`. Elle düzenlemeyin.
Her hedef sektör için ayrı LSTM; kaynak sektörlerin girdi ağırlıklarına grup-lasso. Kaynak: Tank vd. (2022), Neural Granger Causality.
## Seçilen ayarlar (doğrulama döneminde)
| ayar | değer |
|---|---|
| L | 52 |
| hidden | 16 |
| lam | 4.0 |
| cross_init | 0.1 |
| loss | mse |

Seçim ölçütü: 3 tohum topluluğunun doğrulama R²_oos'u.

### Ayar ızgarası (24 ayar × 3 tohum), ilk 10

| ayar | topluluk_r2_oos | topluluk_yon_isabeti | ort_r2_oos | std_r2_oos | ort_en_iyi_epoch | ort_etkin_kenar |
|---|---|---|---|---|---|---|
| L52_cross_init0.1_hidden16_lam4.0_lossmse | 0.00144 | 0.50600 | 0.00074 | 0.00038 | 21.66670 | 384.33300 |
| L52_cross_init0.1_hidden16_lam8.0_losshuber | 0.00142 | 0.50346 | 0.00078 | 0.00029 | 21.00000 | 0.00000 |
| L52_cross_init0.1_hidden16_lam4.0_losshuber | 0.00142 | 0.50267 | 0.00082 | 0.00033 | 31.33330 | 310.66700 |
| L52_cross_init0.1_hidden16_lam8.0_lossmse | 0.00140 | 0.50763 | 0.00072 | 0.00038 | 20.66670 | 0.00000 |
| L52_cross_init0.1_hidden16_lam2.0_losshuber | 0.00139 | 0.50111 | 0.00051 | 0.00037 | 32.33330 | 1420.00000 |
| L13_cross_init0.1_hidden16_lam4.0_losshuber | 0.00129 | 0.50189 | 0.00098 | 0.00045 | 10.33330 | 606.00000 |
| L13_cross_init0.1_hidden16_lam4.0_lossmse | 0.00121 | 0.50000 | 0.00094 | 0.00046 | 8.66667 | 569.33300 |
| L13_cross_init0.1_hidden16_lam8.0_losshuber | 0.00121 | 0.49824 | 0.00096 | 0.00041 | 11.00000 | 0.00000 |
| L13_cross_init0.1_hidden16_lam8.0_lossmse | 0.00106 | 0.50274 | 0.00094 | 0.00044 | 11.66670 | 0.00000 |
| L13_cross_init0.1_hidden16_lam2.0_losshuber | 0.00075 | 0.50209 | 0.00029 | 0.00055 | 2.66667 | 2352.00000 |

![ayar ızgarası](../../results/lstm/figures/clstm/izgara.png)

## Eğitim süreci (seçilen ayar, 10 tohum)

![kayıp eğrileri](../../results/lstm/figures/clstm/kayip.png)
![öğrenme dinamiği](../../results/lstm/figures/clstm/ogrenme.png)
![seyrekleşme](../../results/lstm/figures/clstm/seyreklik.png)

### Tohum bazında

| tohum | en_iyi_epoch | son_epoch | dogrulama_r2_oos | dogrulama_yon | egitim_r2_oos | etkin_kenar | sure_sn |
|---|---|---|---|---|---|---|---|
| 0 | 4 | 34 | 0.00092 | 0.49739 | 0.00155 | 328 | 852.00000 |
| 1 | 31 | 61 | 0.00022 | 0.51187 | 0.00261 | 36 | 1556.80000 |
| 2 | 30 | 60 | 0.00109 | 0.50652 | 0.00355 | 789 | 1528.30000 |
| 3 | 20 | 50 | 0.00069 | 0.50874 | 0.00213 | 172 | 1279.00000 |
| 4 | 11 | 41 | 0.00061 | 0.50535 | 0.00166 | 1280 | 1042.90000 |
| 5 | 27 | 57 | 0.00046 | 0.50932 | 0.00214 | 140 | 1379.00000 |
| 6 | 8 | 38 | 0.00058 | 0.50404 | 0.00154 | 342 | 982.30000 |
| 7 | 28 | 58 | -0.00053 | 0.50646 | 0.00233 | 477 | 1159.90000 |
| 8 | 41 | 71 | 0.00000 | 0.50202 | 0.00369 | 185 | 1017.60000 |
| 9 | 13 | 43 | 0.00048 | 0.50111 | 0.00155 | 52 | 847.60000 |

## Doğrulama sonuçları (10 tohum topluluğu)

| metrik | değer |
|---|---|
| R²_oos (Zero'ya göre) | +0.1210% |
| yön isabeti | 50.24% |
| RMSE | 1.9219 |

## Etki matrisi (doğrulama dönemi)

Etki = ±1σ_j şoka i'nin gelecek haftaki ortalama tepkisi. Asimetri = E⁺ + E⁻ (0 = simetrik).

### En güçlü 12 kenar

| etkileyen → etkilenen | etki (σ) | etki (% puan, 1σ şok) | asimetri E⁺+E⁻ | tahmine katkı ΔMSE % | tohumlarda seçilme |
|---|---|---|---|---|---|
| Toys → FabPr | 0.0010 | 0.0024 | -0.0000 | 0.0013 | 0.4000 |
| Rtail → Rubbr | 0.0009 | 0.0015 | -0.0000 | 0.0244 | 0.2000 |
| Fun → Beer | 0.0007 | 0.0014 | 0.0000 | -0.0080 | 0.4000 |
| Fun → Cnstr | -0.0007 | -0.0016 | -0.0000 | -0.0038 | 0.3000 |
| Cnstr → Books | -0.0006 | -0.0010 | 0.0000 | -0.0072 | 0.5000 |
| PerSv → MedEq | -0.0006 | -0.0010 | 0.0000 | 0.0079 | 0.5000 |
| Clths → Smoke | -0.0006 | -0.0018 | 0.0000 | -0.0070 | 0.3000 |
| Oil → Drugs | -0.0006 | -0.0010 | 0.0000 | 0.0181 | 0.3000 |
| Banks → BldMt | -0.0006 | -0.0009 | -0.0000 | 0.0013 | 0.3000 |
| Hshld → Coal | 0.0006 | 0.0025 | -0.0000 | -0.0001 | 0.3000 |
| Steel → LabEq | 0.0005 | 0.0009 | -0.0000 | 0.0120 | 0.4000 |
| Toys → BusSv | 0.0005 | 0.0005 | 0.0000 | 0.0131 | 0.4000 |

![etki](../../results/lstm/figures/clstm/etki_val.png)
![asimetri](../../results/lstm/figures/clstm/asimetri_val.png)
![ablasyon](../../results/lstm/figures/clstm/ablasyon_val.png)
![modele özgü](../../results/lstm/figures/clstm/native_val.png)
![ağ](../../results/lstm/figures/clstm/ag_val.png)
![TO/FROM/NET](../../results/lstm/figures/clstm/to_from_net_val.png)
![rejim](../../results/lstm/figures/clstm/rejim_val.png)

## Sentetik veride bilinen ağı geri bulma

| ölçüt | değer |
|---|---|
| kenar_auroc | 0.9899 |
| isaret_dogrulugu | 0.9898 |
| asimetri_isaret_dogrulugu | 0.7222 |
| asimetri_auroc | 0.5636 |
| gercek_kenar | 98.0000 |
| dogrusal_kenar | 62.0000 |
| dogrusal_olmayan_kenar | 36.0000 |

![sentetik](../../results/lstm/figures/clstm_synthetic/sentetik_ag.png)

## Gözlemler (kayıtlardan otomatik)

- 10 tohum topluluğunun doğrulama R²_oos'u +0.121% (Zero geçildi), yön isabeti 50.24%.
- En iyi epoch medyanı 24; tohumlar arası doğrulama R²_oos aralığı [-0.053%, +0.109%].
- Eğitim ile doğrulama R²_oos farkı ortalama 0.18 puan (sınırlı aşırı öğrenme).
- Etkin sektörler arası kenar sayısı (tohum ortalaması): 380 / 2352.
- Etki matrisinin tohumlar arası kararlılığı: Spearman 0.009, en güçlü %5 kenarda Jaccard 0.034; kararlı kenar 0.
- Sentetik veride (98 bilinen kenar) kenar AUROC 0.990, işaret doğruluğu 0.990, asimetri işareti doğruluğu 0.722.
