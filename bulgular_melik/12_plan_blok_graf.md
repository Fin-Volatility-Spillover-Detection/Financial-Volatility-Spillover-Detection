# 12. Plan: sektör kümeleri (blok) grafı ile tahmin (önceden kayıtlı)

> 29 Kasım 2026. Bu plan sonuçlara bakmadan önce yazıldı. Sonradan yapılan her değişiklik en alttaki değişiklik kaydına yazılır. Kod ve sonuçlar: `oynaklik_blok_graf_ghar_gnnhar/`.

## Neden bu analiz?

Aynı hafta analizinde (`11`), 49 sektörde "aynı gruptaki diğer sektörlerin ortalama şoku", piyasa ve bütün sektörlerin ortalamasının ötesinde testte %1,3 kazandırdı (p < 0,001). Ama bu sonuç aynı haftanın bilgisini kullanıyor, tahmin değil. Sonradan eklenen bir kontroldü.

Gecikmeli tahmin modellerinde (`08`) grup bilgisi hiç denenmedi. Denenen graflar korelasyon, Graphical Lasso, DY ve tam graftı.

Bu analizin sorusu: **Kendi grubunun geçmiş haftaları, "HAR + ortak oynaklık" (M2) çıtasının ötesinde gelecek haftanın oynaklığını tahmin etmeye yardım ediyor mu?**

Graf diliyle: her sektörü yalnızca kendi grubundaki sektörlere bağlayan bir **blok grafı.**

## Grupların kaynağı (önceden belgelenmemişti)

12 grup, 28 Kasım'daki ilk analizde (`oynaklik_yayilmasi_neural_granger_var_dy/group_dy.py`, `GROUPS`) Fama–French 49 sektörü ekonomik benzerliğe göre **elle** gruplanarak kuruldu. Bölünme borsa endekslerinin sektör sınıflamasına (GICS benzeri) yakın. Veriye ya da sonuçlara bakılarak seçilmedi ve o günden beri değişmedi. Fama–French'in resmî 12 sektör tanımıyla aynı değil.

| Grup | Sektörler |
|---|---|
| Temel tüketim | Agric, Food, Soda, Beer, Smoke, Hshld |
| Tüketim (döngüsel) | Toys, Fun, Books, Clths, Txtls, PerSv, Rtail, Meals, Autos |
| Sağlık | Hlth, MedEq, Drugs |
| Malzeme | Chems, Rubbr, Paper, Boxes |
| Metal/madencilik | Steel, Gold, Mines |
| Enerji | Coal, Oil |
| Altyapı (Util/Telcm) | Util, Telcm |
| Sanayi | FabPr, Mach, ElcEq, Aero, Ships, Guns |
| İnşaat | BldMt, Cnstr |
| Teknoloji | Hardw, Softw, Chips, LabEq, BusSv |
| Taşıma/toptan | Trans, Whlsl |
| Finans | Banks, Insur, RlEst, Fin |
| (grupsuz) | Other: komşusu yok, graf terimi 0 |

## Veri ve ayrım

- **Panel:** yalnızca 49 sektör. 12 grup panelinde "kendi grubunun ortalaması" düğümün kendisi olur.
- **Hedef:** haftalık log RV. Ufuk h = 1 (ana) ve h = 4.
- **Ayrım** config ile aynı: eğitim 1985–2012, doğrulama 2013–2018, test 2019–2026.
  - Katsayılar eğitimden tahmin edilir.
  - Ayar (GNNHAR'da k) doğrulamada seçilir.
  - Test bir kez çalıştırılır.
- **Altyapı:** önceki analizle (`oynaklik_graf_har_ghar_gnnhar_qlike/`) aynı kod: `fit_model`, `graph_feats`, `train_gnn`, QLIKE, DM.

## Graflar

| Graf | Tanım |
|---|---|
| `blok_el` (ana) | W_ij = 1, i ve j aynı elle kurulmuş grupta ise (i ≠ j) |
| `blok_veri` | Eğitim dönemindeki M2 artıklarının (h = 1) korelasyonundan kümeleme: ortalama bağlantılı hiyerarşik kümeleme, uzaklık 1 − korelasyon, 12 küme |
| `tam` (karşılaştırma) | Bütün diğer sektörler (yalnızca GNNHAR'da, doğrusal olmayan ortak faktörü ayırmak için) |
| Plasebo | `blok_el` grafının düğüm etiketleri karıştırılır (W → PWPᵀ). Grup büyüklükleri korunur, üyeler rastgele olur. GHAR'da 100, GNNHAR'da 20 kez |

## Modeller

- **GHAR-blok:** M2 girdileri, artı grubun 1, 4 ve 13 haftalık ortalama log RV'si (satır normalize Ŵ). Doğrusal.
  - Eğitim kaybı MSE ve QLIKE.
- **GNNHAR-blok:** M2'nin üstüne kurulur, γ sıfırdan başlar.
  - Gizli boyut k ∈ {3, 6, 9, 16, 32}, doğrulama QLIKE'ına göre 1 tohumla seçilir. Son model 5 tohumun ortalaması.
  - Graflar `blok_el`, `blok_veri` ve `tam`.

Değerlendirme: QLIKE (seviye). M2'ye karşı tek yönlü Diebold–Mariano testi, Newey–West (h = 1'de 4 gecikme, h = 4'te 8).

## Hipotez ve karar kuralı

- **Ana hipotez H3:** GHAR-`blok_el`, h = 1, QLIKE ile eğitilmiş, testte:
  - (i) M2'den iyi: DM p < 0,05.
  - (ii) Rastgele bloklardan iyi: plasebo p < 0,05 (100 plasebo).
- **İkincil sonuçlar** (yalnızca destekleyici, ana karar H3):
  - S1: MSE ile eğitilmiş GHAR-`blok_el`.
  - S2: h = 4.
  - S3: `blok_veri`. Elle yapılan gruplamaya bağımlılığı sınar.
  - S4: GNNHAR-`blok_el`. Hem M2'den hem GNNHAR-`tam`'dan iyi mi? İkincisi, kazancın doğrusal olmayan ortak faktörden değil gruptan geldiğini gösterir.
- **Yorum kuralı:**
  - H3 sağlanırsa: "sektör kümeleri grafı, ortak oynaklığın ötesinde tahmin gücü taşıyor".
  - Bulgu S3'te de tutarsa, elle yapılan gruplamaya bağlı değil demektir.
  - H3 sağlanmazsa: grup bilgisi aynı hafta yapısında var, ama gelecek haftayı tahmin etmiyor.

## Durum

| Adım | Durum |
|---|---|
| Graflar (`blok_el`, `blok_veri`) | ✓ `blok_veri` düzgün gruplar vermedi: 31 sektör tek kümede, 7 sektör tek başına |
| GHAR-blok ve plasebo | ✓ **H3 reddedildi.** h = 1 QLIKE, test +%0,62 (kötü), plasebo p 0,46. S1, S2 ve S3 de kötüleşme gösteriyor |
| GNNHAR-blok | ✓ **S4 sağlanmadı.** M2'ye göre −%0,4 ile −%0,9 arası, ama tam graftan (p 0,10–0,83) ve rastgele gruplardan (plasebo p 0,14–0,43) iyi değil |

**Sonuç:** Grubun geçmiş haftaları, ortak oynaklığın ötesinde tahmin gücü taşımıyor. Ayrıntılar: `oynaklik_blok_graf_ghar_gnnhar/RAPOR.md`, `13_blok_graf_sonuclari.md`.

## Değişiklik kaydı

- Planda değişiklik yapılmadı.
- `blok_veri`'nin dengesiz kümeler vermesi sonuç görüldükten sonra fark edildi. Yöntem (ortalama bağlantı) önceden belirlendiği için değiştirilmedi.
