# M2 IMV-LSTM
> Otomatik üretildi: `python scripts/13_lstm_report.py`. Elle düzenlemeyin.
Her sektörün kendi gizli durumu; hedef bazında değişken dikkati. Kaynak: Guo vd. (2019), IMV-LSTM.
## Seçilen ayarlar (doğrulama döneminde)
| ayar | değer |
|---|---|
| L | 52 |
| hidden | 8 |
| dropout | 0.2 |
| loss | mse |

Seçim ölçütü: 3 tohum topluluğunun doğrulama R²_oos'u.

### Ayar ızgarası (16 ayar × 3 tohum), ilk 10

| ayar | topluluk_r2_oos | topluluk_yon_isabeti | ort_r2_oos | std_r2_oos | ort_en_iyi_epoch | ort_etkin_kenar |
|---|---|---|---|---|---|---|
| L52_dropout0.2_hidden8_lossmse | 0.00034 | 0.50150 | 0.00018 | 0.00008 | 32.33330 |  |
| L52_dropout0.0_hidden8_lossmse | 0.00032 | 0.50261 | 0.00019 | 0.00008 | 24.00000 |  |
| L52_dropout0.0_hidden8_losshuber | 0.00028 | 0.50496 | 0.00018 | 0.00001 | 10.66670 |  |
| L52_dropout0.0_hidden4_losshuber | 0.00027 | 0.50509 | 0.00017 | 0.00001 | 10.66670 |  |
| L52_dropout0.2_hidden4_losshuber | 0.00027 | 0.50463 | 0.00018 | 0.00000 | 10.66670 |  |
| L52_dropout0.2_hidden8_losshuber | 0.00027 | 0.50489 | 0.00017 | 0.00001 | 10.66670 |  |
| L52_dropout0.2_hidden4_lossmse | 0.00024 | 0.50241 | 0.00015 | 0.00005 | 20.33330 |  |
| L52_dropout0.0_hidden4_lossmse | 0.00023 | 0.50372 | 0.00015 | 0.00005 | 16.66670 |  |
| L13_dropout0.0_hidden8_losshuber | 0.00016 | 0.50065 | 0.00015 | 0.00001 | 3.66667 |  |
| L13_dropout0.2_hidden8_losshuber | 0.00016 | 0.50052 | 0.00015 | 0.00001 | 3.66667 |  |

![ayar ızgarası](../../results/lstm/figures/imv/izgara.png)

## Eğitim süreci (seçilen ayar, 10 tohum)

![kayıp eğrileri](../../results/lstm/figures/imv/kayip.png)
![öğrenme dinamiği](../../results/lstm/figures/imv/ogrenme.png)

### Tohum bazında

| tohum | en_iyi_epoch | son_epoch | dogrulama_r2_oos | dogrulama_yon | egitim_r2_oos | etkin_kenar | sure_sn |
|---|---|---|---|---|---|---|---|
| 0 | 3 | 33 | 0.00009 | 0.50228 | 0.00009 | None | 133.10000 |
| 1 | 31 | 61 | 0.00015 | 0.50274 | 0.00076 | None | 235.50000 |
| 2 | 63 | 93 | 0.00028 | 0.50274 | 0.00398 | None | 358.90000 |
| 3 | 5 | 35 | 0.00003 | 0.50632 | 0.00011 | None | 139.40000 |
| 4 | 11 | 41 | 0.00019 | 0.49720 | 0.00020 | None | 165.90000 |
| 5 | 8 | 38 | 0.00011 | 0.50091 | 0.00009 | None | 151.40000 |
| 6 | 38 | 68 | 0.00027 | 0.50385 | 0.00197 | None | 242.00000 |
| 7 | 12 | 42 | 0.00006 | 0.50072 | 0.00016 | None | 169.70000 |
| 8 | 5 | 35 | 0.00016 | 0.50170 | 0.00010 | None | 132.40000 |
| 9 | 5 | 35 | 0.00011 | 0.49922 | 0.00009 | None | 101.10000 |

## Doğrulama sonuçları (10 tohum topluluğu)

| metrik | değer |
|---|---|
| R²_oos (Zero'ya göre) | +0.0276% |
| yön isabeti | 50.03% |
| RMSE | 1.9228 |

## Etki matrisi (doğrulama dönemi)

Etki = ±1σ_j şoka i'nin gelecek haftaki ortalama tepkisi. Asimetri = E⁺ + E⁻ (0 = simetrik).

### En güçlü 12 kenar

| etkileyen → etkilenen | etki (σ) | etki (% puan, 1σ şok) | asimetri E⁺+E⁻ | tahmine katkı ΔMSE % | tohumlarda seçilme |
|---|---|---|---|---|---|
| Paper → Hardw | 0.0008 | 0.0019 | -0.0001 | 0.0221 | 0.3000 |
| Paper → Drugs | -0.0007 | -0.0012 | 0.0001 | -0.0274 | 0.1000 |
| Hshld → Hardw | 0.0006 | 0.0014 | -0.0003 | -0.0070 | 0.1000 |
| Steel → LabEq | 0.0006 | 0.0010 | -0.0001 | -0.0521 | 0.3000 |
| Chems → Cnstr | -0.0006 | -0.0013 | 0.0002 | -0.0088 | 0.2000 |
| Paper → Mach | 0.0005 | 0.0009 | -0.0000 | 0.0147 | 0.3000 |
| Autos → Hardw | 0.0005 | 0.0012 | -0.0003 | 0.0034 | 0.2000 |
| BldMt → Txtls | 0.0005 | 0.0012 | 0.0001 | -0.0053 | 0.4000 |
| Hshld → Drugs | -0.0005 | -0.0008 | 0.0003 | -0.0115 | 0.1000 |
| BldMt → Rubbr | 0.0005 | 0.0008 | 0.0001 | 0.0160 | 0.4000 |
| Chips → Hardw | -0.0005 | -0.0011 | -0.0003 | -0.0031 | 0.1000 |
| Hshld → Mach | 0.0004 | 0.0007 | -0.0002 | 0.0081 | 0.2000 |

![etki](../../results/lstm/figures/imv/etki_val.png)
![asimetri](../../results/lstm/figures/imv/asimetri_val.png)
![ablasyon](../../results/lstm/figures/imv/ablasyon_val.png)
![modele özgü](../../results/lstm/figures/imv/native_val.png)
![ağ](../../results/lstm/figures/imv/ag_val.png)
![TO/FROM/NET](../../results/lstm/figures/imv/to_from_net_val.png)
![rejim](../../results/lstm/figures/imv/rejim_val.png)

## Sentetik veride bilinen ağı geri bulma

| ölçüt | değer |
|---|---|
| kenar_auroc | 0.6808 |
| isaret_dogrulugu | 0.9286 |
| asimetri_isaret_dogrulugu | 0.4722 |
| asimetri_auroc | 0.3651 |
| gercek_kenar | 98.0000 |
| dogrusal_kenar | 62.0000 |
| dogrusal_olmayan_kenar | 36.0000 |

![sentetik](../../results/lstm/figures/imv_synthetic/sentetik_ag.png)

## Gözlemler (kayıtlardan otomatik)

- 10 tohum topluluğunun doğrulama R²_oos'u +0.028% (Zero geçildi), yön isabeti 50.03%.
- En iyi epoch medyanı 10; tohumlar arası doğrulama R²_oos aralığı [+0.003%, +0.028%].
- Eğitim ile doğrulama R²_oos farkı ortalama 0.06 puan (sınırlı aşırı öğrenme).
- Etki matrisinin tohumlar arası kararlılığı: Spearman 0.023, en güçlü %5 kenarda Jaccard 0.035; kararlı kenar 0.
- Sentetik veride (98 bilinen kenar) kenar AUROC 0.681, işaret doğruluğu 0.929, asimetri işareti doğruluğu 0.472.
