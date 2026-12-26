# LSTM deneyleri: özet

> Otomatik üretildi: `python scripts/13_lstm_report.py`. Elle düzenlemeyin.

Hedef: r[i, t+1] (haftalık FF3 artığı). Ayrım: eğitim 1985–2012, doğrulama 2013–2018, test 2019–2026. Metrikler BASLANGIC.md §6.5. Asıl çıktı: 49×49 etki matrisi.

## Doğrulama döneminde karşılaştırma

| model | dogrulama_r2_oos | dogrulama_yon_isabeti | dogrulama_rmse | dogrulama_dm_zero_p | kararlilik_spearman | kararlilik_jaccard | kararli_kenar | sentetik_kenar_auroc | sentetik_isaret_dogrulugu | sentetik_asimetri_isaret_dogrulugu | sentetik_r2_oos | ag_buluyor | uygun | guvenilirlik_puani |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M1 cLSTM + grup-lasso | 0.0012 | 0.5024 | 1.9219 | 0.0405 | 0.0093 | 0.0344 | 0.0000 | 0.9899 | 0.9898 | 0.7222 | 0.0464 | True | True | 0.4996 |
| M2 IMV-LSTM | 0.0003 | 0.5003 | 1.9228 | 0.0891 | 0.0232 | 0.0350 | 0.0000 | 0.6808 | 0.9286 | 0.4722 | -0.0001 | False | False | 0.3520 |
| M3 LSTM-GVAR | 0.0003 | 0.5029 | 1.9228 | 0.3794 | 0.3990 | 0.2871 | 50.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0666 | True | False | 0.6995 |
| M4 Düz LSTM | 0.0006 | 0.5032 | 1.9225 | 0.2963 | 0.2448 | 0.1539 | 24.0000 | 0.9954 | 1.0000 | 0.7778 | 0.0272 | True | True | 0.6201 |
| M5 Paylaşımlı LSTM (kendi geçmişi) | 0.0004 | 0.5053 | 1.9227 | 0.2988 |  |  |  |  |  |  | 0.0032 | nan | nan |  |

![R²](../../results/lstm/figures/karsilastirma/r2_dogrulama.png)
![yön](../../results/lstm/figures/karsilastirma/yon_dogrulama.png)
![güvenilirlik](../../results/lstm/figures/karsilastirma/guvenilirlik.png)

## Model seçimi

**Seçilen: M3 LSTM-GVAR.** Test öncesi kullanıcı kararı (29 Kasım 2026): öncelik gerçek ilişkileri yakalamaya en yakın model. M3 sentetikte AUROC/işaret/asimetri 1,00 ve gerçek veride en kararlı ağ (Spearman 0,40). M5'i doğrulamada geçemediği için ön koşul esnetildi (kararlar.md 20c).

Kural: uygun = doğrulama R²_oos > 0 (Zero'yu geçer) VE > M5 paylaşımlı LSTM VE sentetik veride kenar AUROC ≥ 0,7 (bilinen ağı bulabiliyor); uygunlar arasında puan = 0,5·kararlılık (tohumlar arası Spearman) + 0,5·sentetik kenar AUROC; puanlar 0,01 içindeyse doğrulama R²_oos yüksek olan.

## Test dönemi (2019–2026, bir kez)

|  | rmse | r2_oos | yon_isabeti |
|---|---|---|---|
| gvar | 2.61081 | -0.00265 | 0.49444 |
| clstm | 2.60672 | 0.00049 | 0.50611 |
| imv | 2.60740 | -0.00003 | 0.50626 |
| plain | 2.60998 | -0.00201 | 0.50051 |
| shared | 2.60698 | 0.00029 | 0.50940 |
| zero | 2.60736 | 0.00000 | 0.50000 |

### Diebold–Mariano

|  | dm | p_b_better | p_two | T |
|---|---|---|---|---|
| gvar_vs_zero | -3.1342 | 0.9991 | 0.0017 | 404.0000 |
| clstm_vs_zero | 0.8534 | 0.1967 | 0.3935 | 404.0000 |
| imv_vs_zero | -0.2071 | 0.5820 | 0.8359 | 404.0000 |
| plain_vs_zero | -2.6936 | 0.9965 | 0.0071 | 404.0000 |
| shared_vs_zero | 0.5963 | 0.2755 | 0.5510 | 404.0000 |
| gvar_vs_clstm | -3.5045 | 0.9998 | 0.0005 | 404.0000 |
| gvar_vs_imv | -3.2165 | 0.9994 | 0.0013 | 404.0000 |
| gvar_vs_plain | -0.9440 | 0.8274 | 0.3452 | 404.0000 |
| gvar_vs_shared | -3.2948 | 0.9995 | 0.0010 | 404.0000 |

dm > 0 ve p_b_better < 0,05 → ilk model ikinciden anlamlı derecede iyi (kare hata). Ana model test öncesi ilan edildi; diğerleri ikincil.

![test etki](../../results/lstm/figures/gvar/etki_test.png)
![test ağ](../../results/lstm/figures/gvar/ag_test.png)
![test asimetri](../../results/lstm/figures/gvar/asimetri_test.png)

## Model raporları

- [M1 cLSTM + grup-lasso](clstm.md)
- [M2 IMV-LSTM](imv.md)
- [M3 LSTM-GVAR](gvar.md)
- [M4 Düz LSTM](plain.md)
- [M5 Paylaşımlı LSTM (kendi geçmişi)](shared.md)

## Sunum için grafikler

Bütün grafikler PNG (300 dpi) ve PDF olarak `results/lstm/figures/` altında:

- `results/lstm/figures/clstm/ablasyon_test.png`
- `results/lstm/figures/clstm/ablasyon_val.png`
- `results/lstm/figures/clstm/ag_test.png`
- `results/lstm/figures/clstm/ag_val.png`
- `results/lstm/figures/clstm/asimetri_test.png`
- `results/lstm/figures/clstm/asimetri_val.png`
- `results/lstm/figures/clstm/etki_test.png`
- `results/lstm/figures/clstm/etki_val.png`
- `results/lstm/figures/clstm/izgara.png`
- `results/lstm/figures/clstm/kayip.png`
- `results/lstm/figures/clstm/native_test.png`
- `results/lstm/figures/clstm/native_val.png`
- `results/lstm/figures/clstm/ogrenme.png`
- `results/lstm/figures/clstm/rejim_test.png`
- `results/lstm/figures/clstm/rejim_val.png`
- `results/lstm/figures/clstm/seyreklik.png`
- `results/lstm/figures/clstm/to_from_net_test.png`
- `results/lstm/figures/clstm/to_from_net_val.png`
- `results/lstm/figures/clstm_synthetic/ablasyon_val.png`
- `results/lstm/figures/clstm_synthetic/asimetri_val.png`
- `results/lstm/figures/clstm_synthetic/etki_val.png`
- `results/lstm/figures/clstm_synthetic/native_val.png`
- `results/lstm/figures/clstm_synthetic/sentetik_ag.png`
- `results/lstm/figures/gvar/ablasyon_test.png`
- `results/lstm/figures/gvar/ablasyon_val.png`
- `results/lstm/figures/gvar/ag_test.png`
- `results/lstm/figures/gvar/ag_val.png`
- `results/lstm/figures/gvar/asimetri_test.png`
- `results/lstm/figures/gvar/asimetri_val.png`
- `results/lstm/figures/gvar/etki_test.png`
- `results/lstm/figures/gvar/etki_val.png`
- `results/lstm/figures/gvar/izgara.png`
- `results/lstm/figures/gvar/kayip.png`
- `results/lstm/figures/gvar/native_test.png`
- `results/lstm/figures/gvar/native_val.png`
- `results/lstm/figures/gvar/ogrenme.png`
- `results/lstm/figures/gvar/rejim_test.png`
- `results/lstm/figures/gvar/rejim_val.png`
- `results/lstm/figures/gvar/seyreklik.png`
- `results/lstm/figures/gvar/to_from_net_test.png`
- `results/lstm/figures/gvar/to_from_net_val.png`
- `results/lstm/figures/gvar_synthetic/ablasyon_val.png`
- `results/lstm/figures/gvar_synthetic/asimetri_val.png`
- `results/lstm/figures/gvar_synthetic/etki_val.png`
- `results/lstm/figures/gvar_synthetic/native_val.png`
- `results/lstm/figures/gvar_synthetic/sentetik_ag.png`
- `results/lstm/figures/imv/ablasyon_test.png`
- `results/lstm/figures/imv/ablasyon_val.png`
- `results/lstm/figures/imv/ag_test.png`
- `results/lstm/figures/imv/ag_val.png`
- `results/lstm/figures/imv/asimetri_test.png`
- `results/lstm/figures/imv/asimetri_val.png`
- `results/lstm/figures/imv/etki_test.png`
- `results/lstm/figures/imv/etki_val.png`
- `results/lstm/figures/imv/izgara.png`
- `results/lstm/figures/imv/kayip.png`
- `results/lstm/figures/imv/native_test.png`
- `results/lstm/figures/imv/native_val.png`
- `results/lstm/figures/imv/ogrenme.png`
- `results/lstm/figures/imv/rejim_test.png`
- `results/lstm/figures/imv/rejim_val.png`
- `results/lstm/figures/imv/to_from_net_test.png`
- `results/lstm/figures/imv/to_from_net_val.png`
- `results/lstm/figures/imv_synthetic/ablasyon_val.png`
- `results/lstm/figures/imv_synthetic/asimetri_val.png`
- `results/lstm/figures/imv_synthetic/etki_val.png`
- `results/lstm/figures/imv_synthetic/native_val.png`
- `results/lstm/figures/imv_synthetic/sentetik_ag.png`
- `results/lstm/figures/karsilastirma/guvenilirlik.png`
- `results/lstm/figures/karsilastirma/r2_dogrulama.png`
- `results/lstm/figures/karsilastirma/yon_dogrulama.png`
- `results/lstm/figures/plain/ablasyon_test.png`
- `results/lstm/figures/plain/ablasyon_val.png`
- `results/lstm/figures/plain/ag_test.png`
- `results/lstm/figures/plain/ag_val.png`
- `results/lstm/figures/plain/asimetri_test.png`
- `results/lstm/figures/plain/asimetri_val.png`
- `results/lstm/figures/plain/etki_test.png`
- `results/lstm/figures/plain/etki_val.png`
- `results/lstm/figures/plain/izgara.png`
- `results/lstm/figures/plain/kayip.png`
- `results/lstm/figures/plain/ogrenme.png`
- `results/lstm/figures/plain/rejim_test.png`
- `results/lstm/figures/plain/rejim_val.png`
- `results/lstm/figures/plain/to_from_net_test.png`
- `results/lstm/figures/plain/to_from_net_val.png`
- `results/lstm/figures/plain_synthetic/ablasyon_val.png`
- `results/lstm/figures/plain_synthetic/asimetri_val.png`
- `results/lstm/figures/plain_synthetic/etki_val.png`
- `results/lstm/figures/plain_synthetic/sentetik_ag.png`
- `results/lstm/figures/shared/izgara.png`
- `results/lstm/figures/shared/kayip.png`
- `results/lstm/figures/shared/ogrenme.png`
