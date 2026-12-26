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
| ham | logrv | 2haftalik | gts | 104 | 0.3658 | 0.0000 | -0.0537 | 0.0004 | 44.0000 | -0.0328 | 0.1688 | 0.6152 |
| ham | logrv | haftalik | gatgru | 208 | 0.3056 | 0.0000 | -0.0482 | 0.0000 | 47.0000 | -0.0164 | 0.8597 | 0.6990 |

## 2) Test ve kriz dönemleri (yukarıda seçilen modeller)

| veri | hedef | frekans | model | bolum | n | r2 | ort_mse_degisim | har_mse_degisim | har_dm_p_iyi | har_iyi_sektor |
|---|---|---|---|---|---|---|---|---|---|---|
| ham | logrv | 2haftalik | gts | test | 176 | 0.4759 | -0.4759 | -0.0285 | 0.2252 | 40.0000 |
| ham | logrv | 2haftalik | gts | kriz_donemleri | 24 | 0.6280 | -0.6280 | -0.1018 | 0.1621 | 47.0000 |
| ham | logrv | 2haftalik | gts | covid_2020 | 5 | 0.5398 | -0.5398 | -0.1838 |  |  |
| ham | logrv | 2haftalik | gts | faiz_2022 | 21 | 0.6826 | -0.6826 | 0.0306 | 0.6387 | 20.0000 |
| ham | logrv | 2haftalik | gts | svb_2023 | 4 | 0.4264 | -0.4264 | 0.0320 |  |  |
| ham | logrv | 2haftalik | gts | tarife_2025 | 3 | 0.2336 | -0.2336 | 0.0541 |  |  |
| ham | logrv | haftalik | gatgru | test | 352 | 0.4247 | -0.4247 | -0.0607 | 0.0209 | 47.0000 |
| ham | logrv | haftalik | gatgru | kriz_donemleri | 57 | 0.6996 | -0.6996 | -0.2199 | 0.0276 | 49.0000 |
| ham | logrv | haftalik | gatgru | covid_2020 | 10 | 0.7347 | -0.7347 | -0.4185 | 0.0161 | 49.0000 |
| ham | logrv | haftalik | gatgru | faiz_2022 | 41 | 0.6206 | -0.6206 | -0.0137 | 0.3744 | 27.0000 |
| ham | logrv | haftalik | gatgru | svb_2023 | 9 | 0.2984 | -0.2984 | -0.0159 |  |  |
| ham | logrv | haftalik | gatgru | tarife_2025 | 7 | 0.3386 | -0.3386 | 0.0240 |  |  |

Bütün modeller ve bölümler: `karsilastirma.csv`.