# Bulgular (Melik)

> **16 Aralık 2026:** geçerli ana tablo `oynaklik_anlamlilik_testleri/RAPOR.md` bölüm 15'tedir (ham veri ana yol, FF3 karşılaştırma satırı). Aşağıdaki özet 28 Kasım tarihli ilk keşiftir.

> 28 Kasım 2026. Bu klasör keşif amaçlı analizlerin bulgularını, kodunu, sonuç tablolarını ve grafiklerini içerir. **Ekibin kesinleşmiş kararı değildir.** `BASLANGIC.md` güncellenmedi.

## Tek paragrafta

Haftalık **getiri** artıklarında sektörler arası (ve sektörün kendi geçmişinden gelen) tahmin edilebilirlik yok: AR, Zero'yu geçemiyor. Bu yüzden hedef sektöre özgü **oynaklığa** çevrildi. Oynaklık güçlü biçimde tahmin edilebiliyor, ama bunun neredeyse hepsi sektörün **kendi geçmişinden** ve bütün sektörleri birlikte etkileyen **ortak oynaklıktan** geliyor.

Graf modeli olarak **Neural Granger** eğitildi. Lasso-VAR ve Diebold–Yılmaz ile birlikte hiçbiri test döneminde "HAR + ortak oynaklık" çıtasını anlamlı biçimde geçemedi. Öğrenilen "j → i" kenarları da zamanda kararlı değil.

Makalelerden alınan **GHAR, GNNHAR ve STG-Spillover** graf modelleri de HAR'ı geçiyor ama ortak oynaklık çıtasını anlamlı biçimde geçmiyor. İşe yarayan tek parça, ortak oynaklığın doğrusal olmayan modellenmesi (`08_graf_har_sonuclari.md`).

**Aynı hafta içindeki** etkilere (LiNGAM, Rigobon, GNN) bakıldığında da ortak faktörün ötesinde kararlı ve yönlü bir ağ bulunamadı. Aynı hafta yapısı, piyasa ve alt sektör grubunun ortak oynaklığıyla açıklanıyor (`11_ayni_hafta_sonuclari.md`). Grubun geçmiş haftaları ise gelecek haftayı ortak oynaklığın ötesinde tahmin etmiyor (`13_blok_graf_sonuclari.md`).

**Transformer'lar** (iTransformer, PatchTST) M2 çıtasını ilk kez anlamlı biçimde geçti (%3–8). Ama kazanç sektörler arası dikkatten değil, sektörün kendi 52 haftalık geçmişinden geliyor. Dikkat ağırlıkları neredeyse eşit (`15_transformer_sonuclari.md`).

**ADS** ile yapılan rejim analizinde, ekonomi kötüleştiğinde yayılmanın belirgin biçimde arttığı, ama bu artışın büyük ölçüde ortak şokun büyümesinden geldiği görüldü. Kriz dönemlerine özgü ikili ağ ise bu kadar az kriz haftasıyla güvenilir biçimde tahmin edilemiyor.

**Hepsi tek dokümanda:** [`GRAF_CALISMALARI_RAPORU.md`](GRAF_CALISMALARI_RAPORU.md). Bütün graf yöntemleri, modeller, sonuçlar, 21 grafik, literatür karşılaştırması, zorluklar ve sonraki adımlar.

## Okuma sırası

| Dosya | İçerik |
|---|---|
| [`01_graf_modelleri_genel_bakis.md`](01_graf_modelleri_genel_bakis.md) | Graf modelleri ne, hangileri kullanılabilir, neden Neural Granger |
| [`02_getiriden_oynakliga_ve_ilk_kontroller.md`](02_getiriden_oynakliga_ve_ilk_kontroller.md) | Getiride sinyal olmaması, oynaklığa geçiş, ilk kontroller, DY'nin rolü, FF3 ve ham veri |
| [`03_neural_granger_sonuclari.md`](03_neural_granger_sonuclari.md) | Neural Granger eğitimi, düzeltilen sorunlar, test sonuçları, basit anlatım |
| [`04_ads_rejim_analizi.md`](04_ads_rejim_analizi.md) | ADS nedir, rejim analizi, sonuçlar ve bir yorumun düzeltilmesi |
| [`05_dersler_ve_sonraki_adimlar.md`](05_dersler_ve_sonraki_adimlar.md) | Yöntem dersleri, açık sorular, ekip kararı gerektirenler |
| [`06_makale_degerlendirmesi.md`](06_makale_degerlendirmesi.md) | Son ve ark. (2023, DY grafı + DCRNN) ve Zhang ve ark. (2025, GHAR / GNNHAR, QLIKE) makalelerinin değerlendirmesi ve alınacak özellikler |
| [`07_plan_graf_har_modelleri.md`](07_plan_graf_har_modelleri.md) | **Önceden kayıtlı plan:** makalelerden alınan graf modellerinin hipotezleri, karar kuralları ve aşamaları |
| [`08_graf_har_sonuclari.md`](08_graf_har_sonuclari.md) | **Basit anlatım:** makalelerin graf modelleri (GHAR, GNNHAR, STG-Spillover) bizim veride işe yaradı mı? |
| [`09_hoca_toplantisi_hazirlik.md`](09_hoca_toplantisi_hazirlik.md) | Hoca toplantısı için kısa özet: hikâye, gösterilecek grafikler, sayılar, sorulacaklar |
| [`10_plan_ayni_hafta_yayilma.md`](10_plan_ayni_hafta_yayilma.md) | **Önceden kayıtlı plan:** aynı hafta içindeki yayılma (LiNGAM, Rigobon, yapı testi, GNN) |
| [`11_ayni_hafta_sonuclari.md`](11_ayni_hafta_sonuclari.md) | **Basit anlatım:** aynı hafta içinde yayılma var mı? |
| [`12_plan_blok_graf.md`](12_plan_blok_graf.md) | **Önceden kayıtlı plan:** sektör kümeleri (blok) grafı ile tahmin; 12 grubun tanımı |
| [`13_blok_graf_sonuclari.md`](13_blok_graf_sonuclari.md) | **Basit anlatım:** sektör grupları gelecek haftayı tahmin ediyor mu? |
| [`14_plan_transformer.md`](14_plan_transformer.md) | **Önceden kayıtlı plan:** iTransformer, dikkati kapatılmış iTransformer, PatchTST |
| [`15_transformer_sonuclari.md`](15_transformer_sonuclari.md) | **Basit anlatım:** transformer'lar M2'yi geçti mi, kazanç nereden geliyor? |

## Kod ve sonuç klasörleri

| Klasör | İçerik |
|---|---|
| [`oynaklik_yayilmasi_neural_granger_var_dy/`](oynaklik_yayilmasi_neural_granger_var_dy/RAPOR.md) | İlk oynaklık kontrolleri, 12 grup ve DY tabloları, Neural Granger eğitimi, kararlılık testleri. `RAPOR.md`, betikler, `out/` (tahminler, kenarlar, tablolar), `grafikler/` (6 PNG), `loglar/` |
| [`oynaklik_ads_rejim_dy_neural_granger/`](oynaklik_ads_rejim_dy_neural_granger/RAPOR.md) | ADS rejim analizi. `RAPOR.md`, betikler, güç kontrolü (`b_guc.py`), `veri/` (o gün bilinen ADS özeti), `out/`, `grafikler/` (4 PNG), `loglar/` |
| [`oynaklik_graf_har_ghar_gnnhar_qlike/`](oynaklik_graf_har_ghar_gnnhar_qlike/RAPOR.md) | Makalelerden alınan graf modelleri: graflar, GHAR, GNNHAR, STG-Spillover (DCRNN), QLIKE, plasebo graflar, sakin/çalkantılı dönem. `RAPOR.md`, `asama0–5` betikleri, `out/`, `grafikler/` (5 PNG), `loglar/` |
| [`oynaklik_transformer_itransformer_patchtst/`](oynaklik_transformer_itransformer_patchtst/RAPOR.md) | Transformer'lar: iTransformer, iT-öz, PatchTST (Colab GPU), plasebo, dikkat grafı, getiri. `RAPOR.md`, `UYGULAMA_PLANI.md`, modeller + testler, `asama1–4`, `out/`, `grafikler/` (2 PNG), `loglar/` |
| [`oynaklik_blok_graf_ghar_gnnhar/`](oynaklik_blok_graf_ghar_gnnhar/RAPOR.md) | Sektör kümeleri grafı: GHAR-blok ve GNNHAR-blok (49 sektör), elle kurulmuş ve veriden çıkan gruplar, rastgele grup plasebosu. `RAPOR.md`, 2 betik, `out/`, `grafikler/` (1 PNG), `loglar/` |
| [`oynaklik_gunluk_on_kontrol/`](oynaklik_gunluk_on_kontrol/RAPOR.md) | Ön kontrol: aynı hafta birlikte hareketin ne kadarı aynı gün (günlük veriye geçmek yön verir mi?). `RAPOR.md`, 1 betik, log |
| [`oynaklik_ayni_hafta_lingam_rigobon/`](oynaklik_ayni_hafta_lingam_rigobon/RAPOR.md) | Aynı hafta içindeki yayılma: kısmi korelasyon ağı, VAR-LiNGAM, Rigobon, doğrusal yapı testi, GNN, grup ortak faktörü. `RAPOR.md`, `asama0–5` betikleri, `out/`, `grafikler/` (3 PNG), `loglar/` |

İlk iki klasörün betikleri repo kökünden, son dört klasörün betikleri kendi klasörlerinin içinden çalıştırılır. Komutlar her klasörün `RAPOR.md` dosyasında. Sıra önemli: sonraki klasörler önceki klasörlerin çıktılarını kullanıyor.

## Kurallar (bütün analizlerde)

- **Ayrım `configs/config.yaml` ile aynı:** eğitim 2012'ye kadar, doğrulama 2013–2018, test 2019–2026. Başlangıç: eski FF3 çalışmalarında 1985 (işlenmiş CSV'ler), `oynaklik_anlamlilik_testleri/` altındaki ham veri çalışmalarında config'teki `baslangic` (1969-07-01; ilk koşular 1970-07'ydi). Eski FF3 sonuçları geçerli ana sonuç değildir. Test dönemine ayar seçerken bakılmadı.
- **Diebold–Yılmaz modele girdi olarak verilmedi.** Yalnızca karşılaştırma ve yorum için kullanıldı.
- **ADS modele girdi olarak verilmedi.** Yalnızca haftaları etiketlemek için kullanıldı. Testte rejime göre çalışan modelde o gün bilinen sürüm kullanıldı.
- **Bulgular plasebo testi, iki yarı arasında kararlılık testi ve gerektiğinde güç kontrolüyle sınandı.**
