# Bulgular (Melik)

> 28 Kasım 2026. Bu klasör keşif amaçlı analizlerin bulgularını, kodunu, sonuç tablolarını ve grafiklerini içerir. **Ekibin kesinleşmiş kararı değildir.** `BASLANGIC.md` güncellenmedi.

## Tek paragrafta

Haftalık **getiri** artıklarında sektörler arası (ve sektörün kendi geçmişinden gelen) tahmin edilebilirlik yok: AR, Zero'yu geçemiyor. Bu yüzden hedef sektöre özgü **oynaklığa** çevrildi. Oynaklık güçlü biçimde tahmin edilebiliyor, ama bunun neredeyse hepsi sektörün **kendi geçmişinden** ve bütün sektörleri birlikte etkileyen **ortak oynaklıktan** geliyor.

Graf modeli olarak **Neural Granger** eğitildi. Lasso-VAR ve Diebold–Yılmaz ile birlikte hiçbiri test döneminde "HAR + ortak oynaklık" çıtasını anlamlı biçimde geçemedi. Öğrenilen "j → i" kenarları da zamanda kararlı değil.

**ADS** ile yapılan rejim analizinde, ekonomi kötüleştiğinde yayılmanın belirgin biçimde arttığı, ama bu artışın büyük ölçüde ortak şokun büyümesinden geldiği görüldü. Kriz dönemlerine özgü ikili ağ ise bu kadar az kriz haftasıyla güvenilir biçimde tahmin edilemiyor.

## Okuma sırası

| Dosya | İçerik |
|---|---|
| [`01_graf_modelleri_genel_bakis.md`](01_graf_modelleri_genel_bakis.md) | Graf modelleri ne, hangileri kullanılabilir, neden Neural Granger |
| [`02_getiriden_oynakliga_ve_ilk_kontroller.md`](02_getiriden_oynakliga_ve_ilk_kontroller.md) | Getiride sinyal olmaması, oynaklığa geçiş, ilk kontroller, DY'nin rolü, FF3 ve ham veri |
| [`03_neural_granger_sonuclari.md`](03_neural_granger_sonuclari.md) | Neural Granger eğitimi, düzeltilen sorunlar, test sonuçları, basit anlatım |
| [`04_ads_rejim_analizi.md`](04_ads_rejim_analizi.md) | ADS nedir, rejim analizi, sonuçlar ve bir yorumun düzeltilmesi |
| [`05_dersler_ve_sonraki_adimlar.md`](05_dersler_ve_sonraki_adimlar.md) | Yöntem dersleri, açık sorular, ekip kararı gerektirenler |

## Kod ve sonuç klasörleri

| Klasör | İçerik |
|---|---|
| [`oynaklik_yayilmasi_neural_granger_var_dy/`](oynaklik_yayilmasi_neural_granger_var_dy/RAPOR.md) | İlk oynaklık kontrolleri, 12 grup ve DY tabloları, Neural Granger eğitimi, kararlılık testleri. `RAPOR.md`, betikler, `out/` (tahminler, kenarlar, tablolar), `grafikler/` (6 PNG), `loglar/` |
| [`oynaklik_ads_rejim_dy_neural_granger/`](oynaklik_ads_rejim_dy_neural_granger/RAPOR.md) | ADS rejim analizi. `RAPOR.md`, betikler, güç kontrolü (`b_guc.py`), `veri/` (o gün bilinen ADS özeti), `out/`, `grafikler/` (4 PNG), `loglar/` |

Bütün betikler repo kökünden çalıştırılır. Komutlar her klasörün `RAPOR.md` dosyasında. Sıra önemli: ADS analizi, ilk klasörün çıktılarını kullanıyor.

## Kurallar (bütün analizlerde)

- **Ayrım `configs/config.yaml` ile aynı:** eğitim 1985–2012, doğrulama 2013–2018, test 2019–2026. Test dönemine ayar seçerken bakılmadı.
- **Diebold–Yılmaz modele girdi olarak verilmedi.** Yalnızca karşılaştırma ve yorum için kullanıldı.
- **ADS modele girdi olarak verilmedi.** Yalnızca haftaları etiketlemek için kullanıldı. Testte rejime göre çalışan modelde o gün bilinen sürüm kullanıldı.
- **Bulgular plasebo testi, iki yarı arasında kararlılık testi ve gerektiğinde güç kontrolüyle sınandı.**
