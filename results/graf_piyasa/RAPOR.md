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
| ham | logrv | 2haftalik | gts | 104 | 0.3753 | 0.0000 | -0.0680 | 0.0003 | 45.0000 | -0.0473 | 0.5028 | 0.7738 |
| ham | logrv | haftalik | gatgru_p | 208 | 0.3076 | 0.0000 | -0.0510 | 0.0000 | 47.0000 | -0.0193 | 0.9259 | 0.7117 |

## 2) Test ve kriz dönemleri (yukarıda seçilen modeller)

| veri | hedef | frekans | model | bolum | n | r2 | ort_mse_degisim | har_mse_degisim | har_dm_p_iyi | har_iyi_sektor |
|---|---|---|---|---|---|---|---|---|---|---|
| ham | logrv | 2haftalik | gts | test | 176 | 0.4744 | -0.4744 | -0.0256 | 0.2752 | 42.0000 |
| ham | logrv | 2haftalik | gts | kriz_donemleri | 24 | 0.6224 | -0.6224 | -0.0882 | 0.2279 | 47.0000 |
| ham | logrv | 2haftalik | gts | covid_2020 | 5 | 0.5279 | -0.5279 | -0.1627 |  |  |
| ham | logrv | 2haftalik | gts | faiz_2022 | 21 | 0.6883 | -0.6883 | 0.0120 | 0.5513 | 20.0000 |
| ham | logrv | 2haftalik | gts | svb_2023 | 4 | 0.4269 | -0.4269 | 0.0312 |  |  |
| ham | logrv | 2haftalik | gts | tarife_2025 | 3 | 0.1473 | -0.1473 | 0.1727 |  |  |
| ham | logrv | haftalik | gatgru_p | test | 352 | 0.4234 | -0.4234 | -0.0587 | 0.0254 | 47.0000 |
| ham | logrv | haftalik | gatgru_p | kriz_donemleri | 57 | 0.6961 | -0.6961 | -0.2110 | 0.0330 | 49.0000 |
| ham | logrv | haftalik | gatgru_p | covid_2020 | 10 | 0.7336 | -0.7336 | -0.4163 | 0.0158 | 49.0000 |
| ham | logrv | haftalik | gatgru_p | faiz_2022 | 41 | 0.6195 | -0.6195 | -0.0108 | 0.4020 | 25.0000 |
| ham | logrv | haftalik | gatgru_p | svb_2023 | 9 | 0.2987 | -0.2987 | -0.0163 |  |  |
| ham | logrv | haftalik | gatgru_p | tarife_2025 | 7 | 0.3400 | -0.3400 | 0.0219 |  |  |

Bütün modeller ve bölümler: `karsilastirma.csv`.