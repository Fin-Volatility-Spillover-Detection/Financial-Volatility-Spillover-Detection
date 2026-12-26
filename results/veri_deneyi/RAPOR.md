# Veri seti deneyi: hangi veri en iyi ilişki ağını veriyor?

> Otomatik üretildi: `python scripts/16_veri_deneyi.py --rapor`. Elle düzenlemeyin.

## Zaman ayrımı (bu deneye özel; jüri önerisiyle)

| Bölüm | Dönem | Kullanım |
|---|---|---|
| Eğitim | 1985-01-01 – 2015-12-31 | modelin öğrenmesi; HAR, ölçekleme ve ortalama da sadece buradan |
| Doğrulama | 2016-01-01 – 2019-12-31 | ayar seçimi, erken durdurma, **veri seti seçimi** |
| Test | 2020-01-01 – 2026-09-30 | tek seferlik değerlendirme; kriz dönemleri ayrıca |

Ekibin ortak ayrımı (configs/config.yaml: 1985–2012 / 2013–2018 / 2019–2026) bu deneyde KULLANILMADI.

### Kriz dönemleri (sonuçlar görülmeden önce sabitlendi)

| Ad | Dönem | Açıklama |
|---|---|---|
| covid_2020 | 2020-02-20 – 2020-04-30 | Covid çöküşü |
| faiz_2022 | 2022-01-03 – 2022-10-14 | 2022 enflasyon / faiz şoku |
| svb_2023 | 2023-03-08 – 2023-05-05 | SVB / bölgesel banka krizi |
| tarife_2025 | 2025-04-02 – 2025-05-16 | 2025 gümrük tarifesi şoku |
| kriz_donemleri | test içinde, kural tabanlı | piyasa geneli oynaklık eğitim döneminin en yüksek %10'unda (ham günlük getiriler, 49 sektör ortalaması) |

Bir dönem (gün/hafta/ay), dönem sonu tarihi kriz aralığına düşüyorsa krize sayılır. Aylık ve 2 haftalık frekansta kısa krizler çok az gözlem içerir (`n` sütunu); bu sonuçlar sadece betimleyicidir.

## Protokol

Her birleşimde aynı: ızgara 3 tohum, son eğitim 5 tohum, en fazla 200 epoch, kayıp MSE. Hedef her sektörde eğitim ortalaması çıkarılmış seri; `r2` eğitim ortalamasına göre. `har_mse_degisim` < 0 → model HAR'ı geçiyor; `har_dm_p_iyi` tek yönlü DM p değeri (model daha iyi). `ort_*` eğitim ortalamasına göre (getiri hedefinde asıl ölçüt), `harp_*` HAR + piyasa'ya göre. `kararlilik` = tohumlar arası Spearman, `katki_orani` = tahmini iyileştiren ilişki oranı (%50 = rastgele).

## 1) Doğrulama: her birleşimde en iyi model (seçim yalnızca buna göre)

| veri | hedef | frekans | model | n | r2 | ort_dm_p_iyi | har_mse_degisim | har_dm_p_iyi | har_iyi_sektor | harp_mse_degisim | kararlilik | katki_orani |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ham | getiri | aylik | plain | 48 | 0.0922 | 0.1234 | -0.1150 | 0.0781 | 41.0000 | -0.1261 | 0.5883 | 0.5986 |
| ham | logrv | 2haftalik | clstm | 104 | 0.3528 | 0.0000 | -0.0343 | 0.0145 | 41.0000 | -0.0129 | 0.8217 | 0.5591 |
| ham | logrv | haftalik | clstm | 208 | 0.2944 | 0.0000 | -0.0329 | 0.0000 | 44.0000 | -0.0006 | 0.8006 | 0.6246 |
| capm | logrv | 2haftalik | shared | 104 | 0.2467 | 0.0000 | -0.0193 | 0.0064 | 42.0000 | -0.0099 |  |  |
| ham | getiri | haftalik | gvar | 208 | 0.0151 | 0.0837 | -0.0167 | 0.0763 | 43.0000 | -0.0176 | 0.5031 | 0.5965 |
| ham | logrv | aylik | gvar | 48 | 0.3395 | 0.0000 | -0.0161 | 0.3491 | 33.0000 | -0.0078 | 0.2519 | 0.5629 |
| ham | getiri | 2haftalik | gvar | 104 | 0.0118 | 0.1561 | -0.0155 | 0.1556 | 40.0000 | -0.0204 | 0.4069 | 0.5642 |
| capm | logrv | haftalik | shared | 208 | 0.1949 | 0.0000 | -0.0062 | 0.0694 | 40.0000 | 0.0086 |  |  |
| ham | getiri | gunluk | plain | 1006 | 0.0003 | 0.4406 | -0.0030 | 0.0639 | 40.0000 | -0.0039 | 0.1417 | 0.5791 |
| capm | logrv | aylik | shared | 48 | 0.3143 | 0.0000 | 0.0199 | 0.9827 | 14.0000 | 0.0191 |  |  |

## 2) Test ve kriz dönemleri (yukarıda seçilen modeller)

| veri | hedef | frekans | model | bolum | n | r2 | ort_mse_degisim | har_mse_degisim | har_dm_p_iyi | har_iyi_sektor |
|---|---|---|---|---|---|---|---|---|---|---|
| capm | logrv | 2haftalik | shared | test | 176 | 0.5539 | -0.5539 | -0.0122 | 0.0286 | 35.0000 |
| capm | logrv | 2haftalik | shared | kriz_donemleri | 24 | 0.5842 | -0.5842 | 0.0038 | 0.5694 | 24.0000 |
| capm | logrv | 2haftalik | shared | covid_2020 | 5 | 0.3913 | -0.3913 | 0.0239 |  |  |
| capm | logrv | 2haftalik | shared | faiz_2022 | 21 | 0.5716 | -0.5716 | 0.0086 | 0.7387 | 20.0000 |
| capm | logrv | 2haftalik | shared | svb_2023 | 4 | 0.3934 | -0.3934 | -0.0485 |  |  |
| capm | logrv | 2haftalik | shared | tarife_2025 | 3 | 0.5204 | -0.5204 | 0.0552 |  |  |
| capm | logrv | aylik | shared | test | 80 | 0.6212 | -0.6212 | 0.0207 | 0.9345 | 10.0000 |
| capm | logrv | aylik | shared | kriz_donemleri | 10 | 0.5351 | -0.5351 | 0.0539 | 0.8996 | 14.0000 |
| capm | logrv | aylik | shared | covid_2020 | 3 | 0.2437 | -0.2437 | 0.0734 |  |  |
| capm | logrv | aylik | shared | faiz_2022 | 9 | 0.6707 | -0.6707 | 0.0201 |  |  |
| capm | logrv | aylik | shared | svb_2023 | 2 | 0.5322 | -0.5322 | -0.0046 |  |  |
| capm | logrv | aylik | shared | tarife_2025 | 1 | 0.6891 | -0.6891 | -0.0150 |  |  |
| capm | logrv | haftalik | shared | test | 352 | 0.4529 | -0.4529 | -0.0128 | 0.0066 | 38.0000 |
| capm | logrv | haftalik | shared | kriz_donemleri | 57 | 0.5956 | -0.5956 | -0.0456 | 0.0179 | 38.0000 |
| capm | logrv | haftalik | shared | covid_2020 | 10 | 0.5128 | -0.5128 | -0.1107 | 0.0041 | 41.0000 |
| capm | logrv | haftalik | shared | faiz_2022 | 41 | 0.4721 | -0.4721 | 0.0112 | 0.9026 | 15.0000 |
| capm | logrv | haftalik | shared | svb_2023 | 9 | 0.2579 | -0.2579 | -0.0160 |  |  |
| capm | logrv | haftalik | shared | tarife_2025 | 7 | 0.4665 | -0.4665 | 0.0195 |  |  |
| ham | getiri | 2haftalik | gvar | test | 176 | -0.0083 | 0.0083 | 0.0138 | 0.7380 | 13.0000 |
| ham | getiri | 2haftalik | gvar | kriz_donemleri | 24 | -0.0257 | 0.0257 | 0.0471 | 0.8273 | 8.0000 |
| ham | getiri | 2haftalik | gvar | covid_2020 | 5 | -0.0063 | 0.0063 | 0.0457 |  |  |
| ham | getiri | 2haftalik | gvar | faiz_2022 | 21 | 0.0080 | -0.0080 | -0.0066 | 0.4039 | 31.0000 |
| ham | getiri | 2haftalik | gvar | svb_2023 | 4 | 0.1335 | -0.1335 | -0.1558 |  |  |
| ham | getiri | 2haftalik | gvar | tarife_2025 | 3 | 0.0585 | -0.0585 | -0.0652 |  |  |
| ham | getiri | aylik | plain | test | 80 | 0.0371 | -0.0371 | -0.0515 | 0.2141 | 36.0000 |
| ham | getiri | aylik | plain | kriz_donemleri | 10 | 0.2990 | -0.2990 | -0.3029 | 0.0604 | 48.0000 |
| ham | getiri | aylik | plain | covid_2020 | 3 | 0.0492 | -0.0492 | -0.0506 |  |  |
| ham | getiri | aylik | plain | faiz_2022 | 9 | -0.0289 | 0.0289 | 0.0007 |  |  |
| ham | getiri | aylik | plain | svb_2023 | 2 | -0.0342 | 0.0342 | 0.0478 |  |  |
| ham | getiri | aylik | plain | tarife_2025 | 1 | 0.0527 | -0.0527 | -0.0276 |  |  |
| ham | getiri | gunluk | plain | test | 1695 | -0.0011 | 0.0011 | -0.0040 | 0.0757 | 38.0000 |
| ham | getiri | gunluk | plain | kriz_donemleri | 259 | 0.0003 | -0.0003 | -0.0082 | 0.0798 | 40.0000 |
| ham | getiri | gunluk | plain | covid_2020 | 50 | 0.0047 | -0.0047 | -0.0238 | 0.0139 | 44.0000 |
| ham | getiri | gunluk | plain | faiz_2022 | 198 | -0.0009 | 0.0009 | 0.0031 | 0.7831 | 13.0000 |
| ham | getiri | gunluk | plain | svb_2023 | 42 | -0.0085 | 0.0085 | 0.0040 | 0.7494 | 17.0000 |
| ham | getiri | gunluk | plain | tarife_2025 | 32 | -0.0072 | 0.0072 | 0.0003 | 0.5078 | 18.0000 |
| ham | getiri | haftalik | gvar | test | 352 | -0.0180 | 0.0180 | 0.0167 | 0.7925 | 8.0000 |
| ham | getiri | haftalik | gvar | kriz_donemleri | 57 | -0.0275 | 0.0275 | 0.0271 | 0.7231 | 6.0000 |
| ham | getiri | haftalik | gvar | covid_2020 | 10 | -0.0087 | 0.0087 | 0.0040 | 0.5176 | 23.0000 |
| ham | getiri | haftalik | gvar | faiz_2022 | 41 | -0.0152 | 0.0152 | 0.0161 | 0.7099 | 16.0000 |
| ham | getiri | haftalik | gvar | svb_2023 | 9 | -0.0064 | 0.0064 | 0.0087 |  |  |
| ham | getiri | haftalik | gvar | tarife_2025 | 7 | 0.0307 | -0.0307 | -0.0189 |  |  |
| ham | logrv | 2haftalik | clstm | test | 176 | 0.4273 | -0.4273 | 0.0616 | 0.9949 | 21.0000 |
| ham | logrv | 2haftalik | clstm | kriz_donemleri | 24 | 0.5844 | -0.5844 | 0.0036 | 0.5239 | 30.0000 |
| ham | logrv | 2haftalik | clstm | covid_2020 | 5 | 0.5120 | -0.5120 | -0.1345 |  |  |
| ham | logrv | 2haftalik | clstm | faiz_2022 | 21 | 0.5989 | -0.5989 | 0.3025 | 0.9989 | 7.0000 |
| ham | logrv | 2haftalik | clstm | svb_2023 | 4 | 0.3765 | -0.3765 | 0.1218 |  |  |
| ham | logrv | 2haftalik | clstm | tarife_2025 | 3 | 0.2065 | -0.2065 | 0.0913 |  |  |
| ham | logrv | aylik | gvar | test | 80 | 0.3838 | -0.3838 | 0.2424 | 1.0000 | 14.0000 |
| ham | logrv | aylik | gvar | kriz_donemleri | 10 | 0.5255 | -0.5255 | 0.0571 | 0.7366 | 24.0000 |
| ham | logrv | aylik | gvar | covid_2020 | 3 | 0.4154 | -0.4154 | -0.1391 |  |  |
| ham | logrv | aylik | gvar | faiz_2022 | 9 | 0.5699 | -0.5699 | 0.8798 |  |  |
| ham | logrv | aylik | gvar | svb_2023 | 2 | 0.3464 | -0.3464 | 0.3061 |  |  |
| ham | logrv | aylik | gvar | tarife_2025 | 1 | 0.3316 | -0.3316 | 0.0426 |  |  |
| ham | logrv | haftalik | clstm | test | 352 | 0.3927 | -0.3927 | -0.0084 | 0.3435 | 39.0000 |
| ham | logrv | haftalik | clstm | kriz_donemleri | 57 | 0.6568 | -0.6568 | -0.1089 | 0.0801 | 46.0000 |
| ham | logrv | haftalik | clstm | covid_2020 | 10 | 0.6680 | -0.6680 | -0.2724 | 0.0229 | 49.0000 |
| ham | logrv | haftalik | clstm | faiz_2022 | 41 | 0.5809 | -0.5809 | 0.0896 | 0.9875 | 20.0000 |
| ham | logrv | haftalik | clstm | svb_2023 | 9 | 0.2766 | -0.2766 | 0.0147 |  |  |
| ham | logrv | haftalik | clstm | tarife_2025 | 7 | 0.3260 | -0.3260 | 0.0436 |  |  |

Bütün modeller ve bölümler: `karsilastirma.csv`.