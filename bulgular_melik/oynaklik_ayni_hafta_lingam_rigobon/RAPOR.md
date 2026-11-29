# Aynı hafta içindeki yayılma: kısmi korelasyon, VAR-LiNGAM, Rigobon, yapı testi, GNN

> 29 Kasım 2026. Önceden kayıtlı plan: `../10_plan_ayni_hafta_yayilma.md`. Basit anlatım: `../11_ayni_hafta_sonuclari.md`.

## Soru

Önceki bütün modeller yalnızca geçmiş haftalara baktı. Bu analizin sorusu: **Ortak faktör kontrol edildikten sonra, aynı hafta içinde şoklar sektörden sektöre geçiyor mu, hangi yönde?**

Burada tahmin yapılmıyor. Aşama 3 ve 4, "diğer sektörlerin bu haftaki şoku bilinirken i'nin şoku" üzerine kurulu bir yapı testi.

## Kurulum

- **Şoklar:** log RV üzerinde VAR(p), BIC ile p = 1 seçildi.
  - Katsayılar yalnızca eğitimden (1985–2012). Doğrulama ve test şokları bu sabit katsayılarla hesaplandı.
  - Ölçek, eğitim standart sapması.
- **Ortak faktör:** piyasa log oynaklığı (MKT) ayrı bir düğüm olarak eklendi (12 + 1 ve 49 + 1 düğüm).
- **Rejimler:**
  - Ana rejim: ADS ≤ −1. Eğitimde 109 kötü hafta var.
  - Sağlamlık rejimi: bir önceki haftanın MKT oynaklığı %75'lik dilimin üstünde (365 hafta).

## Sonuçlar

### Aşama 0: ön koşullar (`out/asama0_on_kosullar.json`)

| Kontrol | 12 grup | 49 sektör | Ölçüt |
|---|---|---|---|
| JB p < 0,01 olan şok | 10 / 13 | 48 / 50 | ≥ N − 1, **sağlanmadı** (12 grupta Altyapı, İnşaat ve Enerji normale yakın) |
| Medyan fazla basıklık | 0,55 | 0,66 | Normal dışılık zayıf |
| Box M (ADS rejimi) | p = 0,008 | — | Sağlandı |
| Box M (oynaklık rejimi) | p = 0,005 | — | Sağlandı |
| Rigobon özdeğerleri (ADS) | 0,36 … 1,96, birbirine yakın | — | — |
| Önyüklemede şok–değişken eşleşmesinin aynı kalma oranı | ADS 0,25 · oynaklık 0,31 | — | **Zayıf tanımlama** |
| Kesitsel ortalama şokun MKT ile R²'si | 0,12 | 0,14 | MKT ortak şokun ancak küçük bir kısmını yakalıyor |
| Kesitsel ortalamanın sektör şoku varyansındaki payı | %29 | %13 | — |

İki yöntemin varsayımı da zayıf: LiNGAM için normal dışılık eşiğin bir iki şok altında, Rigobon için rejimler arasındaki değişim tanımlama için yetersiz. Plan gereği iki yöntem de çalıştırıldı, ama yön sonuçları "varsayım tam sağlanmadı" notuyla okunmalı.

### Aşama 1: yönsüz aynı hafta ağı (`out/asama1_yonsuz_ag.csv`)

| Panel · varyant | Anlamlı kenar | Spearman (yarılar) | Spearman (eğitim vs 2013–26) |
|---|---|---|---|
| 12 grup · ana | 35 / 66 | 0,23 | 0,44 |
| 12 grup · MKT yok | 37 / 66 | 0,23 | 0,43 |
| 12 grup · M2 artıkları | 36 / 66 | 0,15 | 0,38 |
| 49 sektör · ana (glasso) | 671 / 1176 | 0,18 | 0,24 |
| 49 sektör · M2 artıkları (glasso) | 682 / 1176 | 0,06 | 0,16 |

- **H1′ sağlanmadı.** Kenarlar var, ama sıralamaları dönemden döneme tutmuyor (eşik 0,5).
- **Kenarların büyüklüğü:** 12 grupta anlamlı kenarlarda ortalama |kısmi korelasyon| 0,10. Neredeyse hepsi pozitif. Bu, MKT'nin yakalayamadığı ortak faktörle uyumlu.
- **En güçlü kenarlar alt sektör çiftleri.** 49 sektör, kısmi korelasyon, eğitim → 2013–2026:

| Çift | 1985–2012 | 2013–2026 |
|---|---|---|
| Hardw – Chips | +0,186 | +0,119 |
| Steel – Mines | +0,176 | +0,192 |
| MedEq – Drugs | +0,149 | +0,131 |
| Chems – Paper | +0,149 | +0,041 |
| Steel – Mach | +0,145 | +0,025 |
| Gold – Mines | +0,131 | +0,117 |
| Hardw – Softw | +0,123 | +0,039 |
| Aero – Guns | +0,119 | +0,218 |
| Banks – Fin | +0,117 | +0,247 |
| Food – Beer | +0,113 | +0,194 |

Aynı alt sektörden en güçlü çiftler tutuyor, diğerleri (Chems–Paper, Steel–Mach) zayıflıyor.

### Aşama 2: yön (`out/asama2_yon.csv`)

| Test | Sonuç |
|---|---|
| LiNGAM, güvenli yön (12 grup, 35 kenar) | Eğitim 8, 1985–98 3, 1999–2012 10 |
| LiNGAM yarı1 vs yarı2 (12 grup) | İki yarıda da güvenli 2 kenar, 1'i uyuşuyor (binom p = 0,75) |
| Rigobon, güvenli yön (iki rejim) | **0 / 35** |
| LiNGAM vs Rigobon | Karşılaştırılacak kenar yok |
| LiNGAM, 49 sektör (671 kenar) | Güvenli yön: eğitim 6, yarı1 1, yarı2 10. İki yarıda da güvenli kenar yok |

- LiNGAM'ın eğitimde güvenli bulduğu yönler (12 grup, `out/lingam_guvenli_yonler_12grup.csv`):
  - Sanayi → Temel tüketim, Tüketim (döngüsel), Malzeme, İnşaat, Finans
  - Finans → Tüketim (döngüsel)
  - Teknoloji → Sağlık
  - Temel tüketim → Sağlık

  İki yarıda tekrarlanmadıkları için bulgu sayılmaz.
- LiNGAM nedensel sırasında MKT 12 grupta 6. sırada, 49 sektörde 35. sırada. Yani piyasa oynaklığı "kök" çıkmıyor.
- **H2a sağlanmadı: aynı haftanın yönü bu veriyle tanımlanamıyor.**

### Aşama 3: doğrusal yapı testi (`out/asama3_yapi_testi.csv`)

C1 çıtası: MKT şoku ve diğer sektörlerin ortalama şoku (aynı hafta). Test R²'si (sıfıra göre): 12 grupta %24,1, 49 sektörde %13,5.

| Model, test (çıtaya göre hata) | 12 grup | 49 sektör |
|---|---|---|
| C2 + LiNGAM ebeveynleri | +%0,37 (p 0,89) | −%0,52 (p 0,005) |
| C2r + LiNGAM çocukları | +%0,48 | −%0,61 (p 0,002) |
| C4 + yönsüz komşular | +%0,53 | −%0,42 (p 0,20) |
| C5 + bütün sektörler | +%0,80 | −%0,04 |
| Plasebo p (C2), test | 0,75 | 0,059 |

- **H2b sağlanmadı.** 12 grupta graf bir şey katmıyor. 49 sektörde C2 çıtadan anlamlı biçimde iyi, ama plasebo p = 0,059 (ölçüt < 0,05).
- Ters graf (çocuklar) da aynı kazancı veriyor. Bu doğrusal modelde beklenen bir durum, yön kanıtı değil.

### Aşama 4: GNN (`out/asama4_gnn.csv`, `out/asama4_gnn_plasebo100.csv`)

| Model, test (C1'e göre) | 12 grup | 49 sektör |
|---|---|---|
| GNN LiNGAM grafı | +%0,30 (p 0,95) | −%0,43 (p 0,002; tam grafa göre p 0,0003) |
| GNN yönsüz komşu grafı | +%0,24 | −%0,22 (p 0,003) |
| GNN tam graf | +%0,08 | +%0,09 |
| Plasebo p (LiNGAM grafı) | 0,76 | 0,048 (20 plasebo) · **0,0099 (100 plasebo, sonradan)** |

- 12 grupta doğrulamada yönsüz komşu GNN'i %1,9 kazandırdı (p 0,0008). Testte bu kazanç kayboldu. Önceki analizlerdeki "doğrulama şişmesi" burada da görüldü.
- 49 sektörde Aşama 4'ün başarı ölçütü sağlandı. Ama kazanç küçük: aynı hafta şoku hatasının yaklaşık %0,4'ü.

### Ek kontrol (sonradan): grup ortak faktörü (`out/asama5_ek_grup_faktoru.csv`)

49 sektörde bulunan yapı belirli sektör çiftlerinden mi geliyor, yoksa alt sektör ortak faktöründen mi? Bunu sınamak için C1'e aynı gruptaki diğer sektörlerin ortalama şoku eklendi (C1g).

| Model, test | C1'e göre | C1g'ye göre |
|---|---|---|
| C1g (C1 + grup ortalaması) | **−%1,31 (p < 0,001)** | — |
| C2g (C1g + LiNGAM ebeveynleri) | −%1,18 | +%0,14 (p 0,77) |
| C2g_dış (C1g + yalnızca başka gruptaki ebeveynler) | — | +%0,39 (p 0,99) |
| Plasebo p (C2g) | — | 0,47 |

- **Grup ortalaması, LiNGAM grafının sağladığı kazancın iki katından fazlasını tek başına veriyor.**
- Grup ortalaması eklendikten sonra graf bir şey katmıyor.
- LiNGAM'ın 344 ebeveyn kenarından 48'i aynı grup içinde. Rastgele bir grafta beklenen yaklaşık 29.

Yani 49 sektördeki yapı, **alt sektörlerin ortak oynaklığı.** Belirli "j → i" çiftlerinden gelmiyor.

GNN'i grup ortalamasının üstüne kuran test yapılmadı. Ama GNN'in kazancı (−%0,43), grup ortalamasının kazancının (−%1,31) çok altında.

## Sonuç

1. Aynı hafta içinde de ortak faktörün ötesinde kararlı, yönlü bir sektörden sektöre yayılma ağı bulunamadı.
   - Yönsüz ağ dönemden döneme tutmuyor.
   - Yön, LiNGAM ile de Rigobon ile de güvenilir biçimde belirlenemiyor.
   - Pivot koşulu (H2a ve H2b birlikte) sağlanmadı.
2. Aynı hafta yapısında işe yarayan şey iki katmanlı bir **ortak faktör**: piyasa ve bütün sektörler, artı alt sektör grubu. Bu, gecikmeli modellerdeki bulguyla (`08`) aynı.
3. Pozitif ama küçük bir bulgu: 49 sektörde aynı gruptaki sektörler, aynı hafta içinde ortak faktörün ötesinde birlikte hareket ediyor. Bu yapı dönem dışında da görülüyor. Graf olarak ifade edilirse bir "**küme / blok grafı**".

## Dosyalar

| Dosya | İçerik |
|---|---|
| `temel.py` | Şoklar, rejimler, kısmi korelasyon, DirectLiNGAM (kendi kodumuz, benzetimle doğrulandı), Rigobon, DM |
| `asama0_on_kosullar.py` | Normal dışılık, Box M, Rigobon eşleşme kararlılığı, MKT payı |
| `asama1_yonsuz_ag.py` | Kısmi korelasyon ağı, BH, kararlılık; `out/komsu_*.csv`, `out/kismi_kor_*.csv` |
| `asama2_yon.py` | VAR-LiNGAM ve Rigobon önyüklemesi; `out/lingam_B_*.csv`, `out/lingam_guvenli_yonler_*.csv` |
| `asama3_yapi_testi.py` | Doğrusal yapı testi ve plasebo |
| `asama4_gnn.py` | GNN yapı testi. `NPLAC=100` ile 100 plasebo (sonradan) |
| `asama5_ek_grup_faktoru.py` | Grup ortak faktörü kontrolü (sonradan) |
| `grafikler.py` | `grafikler/01_yapi_testi.png`, `02_yonsuz_ag_kararliligi.png`, `03_yon_guvenli_kenar.png` |
| `loglar/` | Çalıştırma çıktıları |

## Çalıştırma

Bu klasörün içinden, repo kökündeki `.venv` ile çalıştırılır. Bütün süre yaklaşık 20 dakika; en uzun adım 49 sektörün LiNGAM önyüklemesi (~10 dk).

```bash
cd bulgular_melik/oynaklik_ayni_hafta_lingam_rigobon
../../.venv/bin/python asama0_on_kosullar.py
../../.venv/bin/python asama1_yonsuz_ag.py
../../.venv/bin/python asama2_yon.py
../../.venv/bin/python asama3_yapi_testi.py
../../.venv/bin/python asama4_gnn.py
NPLAC=100 ../../.venv/bin/python asama4_gnn.py 49sektor
../../.venv/bin/python asama5_ek_grup_faktoru.py
../../.venv/bin/python grafikler.py
```

Önce `oynaklik_ads_rejim_dy_neural_granger/` çalışmış olmalı, çünkü bu klasör oradaki `out/haftalik_ads_rejim.csv` dosyasını kullanıyor.
