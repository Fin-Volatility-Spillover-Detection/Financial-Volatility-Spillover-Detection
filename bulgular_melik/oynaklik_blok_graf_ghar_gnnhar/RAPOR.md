# Sektör kümeleri (blok) grafı ile tahmin: GHAR-blok ve GNNHAR-blok (49 sektör)

> 29 Kasım 2026. Önceden kayıtlı plan: `../12_plan_blok_graf.md`. Basit anlatım: `../13_blok_graf_sonuclari.md`.

## Soru

Aynı hafta analizinde (`../11_ayni_hafta_sonuclari.md`) aynı gruptaki sektörlerin ortalama şoku bir yapı gösterdi. Bu analizin sorusu: **Kendi grubunun geçmiş haftaları, "HAR + ortak oynaklık" (M2) çıtasının ötesinde gelecek haftanın oynaklığını tahmin ediyor mu?** Bu gerçek bir tahmin testi: yalnızca geçmiş haftalar kullanılıyor.

## Graflar

- **`blok_el` (ana graf):** `group_dy.GROUPS`'taki 12 elle kurulmuş grup. Grup tablosu plandadır. Other grupsuz.
- **`blok_veri`:** eğitim dönemi M2 artıklarının korelasyonundan, ortalama bağlantılı hiyerarşik kümeleme, 12 küme.
  - **Düzgün gruplar çıkmadı:** 31 sektör tek kümede toplandı. Steel–Gold–Mines ve Clths–Txtls–Rtail–Meals gibi birkaç anlamlı küme dışında 7 sektör tek başına kaldı.
  - Yöntem önceden belirlendiği için değiştirilmedi.
  - Kümeler: `out/blok_veri_kumeler.csv`.

## Sonuçlar (test 2019–2026, M2'ye göre QLIKE değişimi)

### Doğrusal GHAR-blok (`out/asama1_ghar_blok.csv`, `out/asama1_ghar_blok_plasebo.csv`)

| | h=1 QLIKE | h=1 MSE | h=4 QLIKE | h=4 MSE |
|---|---|---|---|---|
| GHAR-`blok_el` | **+%0,62** (p 1,00) | +%0,36 | +%1,26 | +%0,76 |
| GHAR-`blok_veri` | +%1,29 | +%1,10 | +%3,13 | +%2,51 |
| Plasebo p (`blok_el`, 100 rastgele blok) | 0,46 | 0,18 | 0,38 | 0,27 |

- **Ana hipotez H3 reddedildi.** Grup terimi eklemek tahmini kötüleştiriyor. Doğrulamada da kötüleştiriyor (+%0,77).
- Rastgele bloklar da aynı ölçüde kötüleştiriyor. Plasebo ortalaması −%0,79, yani gerçek gruplar rastgele gruplardan farklı değil.

### GNNHAR-blok, M2'nin üstüne (`out/asama2_gnnhar_blok.csv`)

| | h=1 QLIKE | h=1 MSE | h=4 QLIKE | h=4 MSE |
|---|---|---|---|---|
| GNNHAR-`blok_el` | −%0,38 (p 0,11) | −%0,39 (p 0,037) | −%0,73 (p 0,035) | −%0,93 (p 0,032) |
| GNNHAR-`blok_veri` | −%0,21 (p 0,024) | −%0,28 (p 0,036) | −%0,12 (p 0,14) | −%0,65 (p 0,050) |
| GNNHAR-`tam` (grupsuz) | −%0,66 (p 0,051) | −%0,63 (p 0,074) | −%0,23 (p 0,094) | −%0,02 (p 0,48) |
| `blok_el`, `tam`'dan iyi mi (p) | 0,83 | 0,81 | 0,097 | 0,098 |
| Plasebo p (`blok_el`, 20) | 0,43 | 0,19 | 0,33 | 0,14 |

- GNNHAR-`blok_el` M2'yi biraz geçiyor (%0,4–0,9). Üç kurulumda bu fark anlamlı (p < 0,05).
- **S4 sağlanmadı.** Kazanç ne grupsuz tam graftan ne de rastgele gruplardan anlamlı biçimde büyük. Yani kazanç grup bilgisinden değil, önceki analizde (`08`) bulunan doğrusal olmayan ortak faktörden geliyor.
- h = 4'te `blok_el` tam graftan daha iyi görünüyor (−%0,73'e karşı −%0,23). Ama p = 0,097 ve plasebo p = 0,33. Bulgu sayılmaz, yalnızca not edilir.
- Eğitim süresi: 4 kurulum × 3 graf için gizli boyut ızgarası, 5 tohum ve 20 plasebo toplam 3,8 dakika sürdü. 49 düğümlü, tek katmanlı ve tam yığın (full-batch) eğitilen küçük bir ağ olduğu için hızlı. Erken durdurma doğrulamada.

## Sonuç

Alt sektör grubunun **aynı hafta** birlikte hareketi var (`11`). Ama grubun **geçmiş haftaları**, ortak oynaklığın ötesinde gelecek haftayı tahmin etmiyor. Doğrusal modelde grup terimi tahmini kötüleştiriyor. GNN'deki küçük kazanç ise grupsuz tam graf ve rastgele gruplarla da elde ediliyor.

Sektör kümeleri grafı, projenin tahmin sorusuna katkı vermiyor.

## Dosyalar ve çalıştırma

| Dosya | İçerik |
|---|---|
| `asama1_ghar_blok.py` | Blok graflar (`out/graf_blok_*.csv`, `out/blok_veri_kumeler.csv`), GHAR-blok, 100 plasebo (~30 sn) |
| `asama2_gnnhar_blok.py` | GNNHAR-blok, `blok_veri` ve `tam`, k ızgarası, 5 tohum, 20 plasebo (~4 dk) |
| `grafikler.py` | `grafikler/01_blok_graf_test.png` |
| `loglar/` | Çalıştırma çıktıları |

Betikler `oynaklik_graf_har_ghar_gnnhar_qlike/` klasöründeki kodu (`ortak.py`, `asama2_ghar.py`, `asama3_gnnhar.py`) kullanıyor. Bu klasörün içinden çalıştırılır:

```bash
cd bulgular_melik/oynaklik_blok_graf_ghar_gnnhar
../../.venv/bin/python asama1_ghar_blok.py
../../.venv/bin/python asama2_gnnhar_blok.py
../../.venv/bin/python grafikler.py
```
