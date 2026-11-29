# 9. Hoca toplantısı için hazırlık notu

> 29 Kasım 2026. Toplantıda anlatmak için kısa özet. Ayrıntılar ilgili dosyalarda.

## 1 dakikalık hikâye

1. Soru: hangi sektör hangisini etkiliyor?
2. **Getiride** tahmin edilebilir sinyal yok. AR, Zero'yu geçemiyor (R² −%0,09, yön isabeti %50,5). Bu yüzden hedefi **oynaklığa** çevirdik.
3. Oynaklık iyi tahmin ediliyor (HAR test R² 12 grupta %44, 49 sektörde %35). Ama bu tahminin neredeyse tamamı iki kaynaktan geliyor:
   - sektörün **kendi geçmişi**,
   - bütün sektörlerin **ortak oynaklığı**.
4. Sektörler arası bağlantı kuran her model denendi: Neural Granger, Lasso-VAR, Diebold–Yılmaz grafı, GHAR, GNNHAR, STG-Spillover (DCRNN). Hiçbiri "HAR + ortak oynaklık" çıtasını test döneminde anlamlı biçimde geçmedi.
5. Literatürdeki "graf modeli HAR'ı geçiyor" sonucunu biz de bulduk (%3–7). Ama aynı kazancı yalnızca ortak oynaklık da veriyor, sahte graflar da veriyor.
6. **Tıkandığımız yer:** projenin asıl sorusu olan "j → i" kenarları, ortak faktör kontrol edilince tahmin açısından bulunamıyor ve zamanda kararlı değil.

## Dünden beri yapılanlar (sırayla)

| # | Ne yaptık | Sonuç | Dosya |
|---|---|---|---|
| 1 | Graf modellerini inceledik | Neural Granger en uygun aday | `01` |
| 2 | Getiri yerine oynaklık | Getiride sinyal yok, oynaklıkta var ama "kendi + ortak" | `02` |
| 3 | Neural Granger eğittik | Çıtaya göre 12 grupta −%0,02, 49 sektörde +%0,18. Anlamsız, kenarlar kararsız | `03` |
| 4 | ADS ile rejim analizi | Kötü dönemde yayılma artıyor (p ≈ 0,02), ama artış ortak şoktan. Kriz ağı tahmin edilemiyor (test gücü yok) | `04` |
| 5 | İki makaleyi inceledik | İkisi de ortak faktör çıtası ve plasebo graf kullanmıyor | `06` |
| 6 | Önceden kayıtlı plan yazdık | Hipotez ve karar kuralları sonuçlardan önce | `07` |
| 7 | GHAR, GNNHAR, STG-Spillover | Ana hipotez reddedildi. Tek işe yarayan: ortak faktörün doğrusal olmayan modeli (49 sektörde −%3,4, p < 0,001) | `08` |
| 8 | Aynı hafta içindeki yayılma: LiNGAM, Rigobon, GNN (önceden kayıtlı plan) | Ağ dönemden döneme tutmuyor, yön bulunamıyor (Rigobon 0/35 güvenli yön). 49 sektördeki küçük yapı, aynı alt sektör grubunun ortak oynaklığı. Pivot koşulu sağlanmadı | `10`, `11` |
| 9 | Sektör kümeleri (blok) grafı ile tahmin: GHAR-blok, GNNHAR-blok | Grubun geçmişi gelecek haftayı ortak oynaklığın ötesinde tahmin etmiyor. GNN'deki küçük kazanç grupsuz tam graf ve rastgele gruplarla da çıkıyor | `12`, `13` |
| 10 | Transformer: iTransformer, dikkati kapatılmış iTransformer, PatchTST (Colab GPU) | **M2'yi ilk kez anlamlı biçimde geçti: %3–8.** Kaynak sektörler arası dikkat değil, sektörün kendi 52 haftalık geçmişi. Dikkat ağırlıkları neredeyse eşit | `14`, `15` |

## Gösterilecek grafikler (4 tane yeter)

1. `oynaklik_graf_har_ghar_gnnhar_qlike/grafikler/01_makale_kurulumu_vs_bizim_cita.png`: makalelerin çıtasına göre kazanç var, bizim çıtamıza göre yok. **Ana mesaj bu.**
2. `oynaklik_graf_har_ghar_gnnhar_qlike/grafikler/02_plasebo_graflar.png`: gerçek graf, sahte graftan iyi değil.
3. `oynaklik_yayilmasi_neural_granger_var_dy/grafikler/05_kenar_kararliligi.png`: kenarlar eğitimin iki yarısında tutmuyor.
4. `oynaklik_ads_rejim_dy_neural_granger/grafikler/03_kayan_dy_ads.png`: yayılma kötü dönemde artıyor. Olumlu, betimsel bir bulgu.

## Ezberlenecek sayılar

- Standart DY toplam yayılma yaklaşık **%70**. Ortak faktör çıkarılınca **%16–20**.
- Ortak oynaklık HAR'a göre QLIKE hatasını **%6,6 (12 grup)** ve **%4,0 (49 sektör)** azaltıyor. Graf modellerinin kazancı da bu kadar.
- En iyi graf modeli çıtayı **%1,0** geçiyor, **p = 0,24**, plasebo p = 0,62.
- Kenar kararlılığı (iki yarı arası Spearman): en iyisi DY h=1 için **0,48**. Ortak faktörü çıkarılmış DY'de **≈ 0**.

## Hocaya sorulacaklar (destek istenecek yerler)

1. **Olumsuz sonuç tez için yeterli mi?** "Ortak faktör kontrol edilince sektörler arası tahmin katkısı yok" sonucu ve iki yeni kontrol (ortak faktör çıtası, plasebo graf) bir katkı olarak sunulabilir mi?
2. **Soruyu yeniden çerçevelemek:** "Tahmin" yerine "betimsel bağlantılılık" (DY, rejime göre değişim) ana soru olabilir mi? Bu kısımda olumlu bulgu var.
3. **Hedef değişikliği:** getiriden oynaklığa geçiş onaylanıyor mu? Ekibin ortak kararına (`BASLANGIC.md`) işlenmesi gerekiyor.
4. **FF3 sorunu:** FF3 artıkları, yayılmanın bir kısmını "piyasa" olarak silmiş olabilir. Ham veriyle denemek mantıklı mı?
5. **Veri sıklığı:** haftalık veriyle test gücü düşük olabilir. Makaleler günlük 5 dakikalık RV kullanıyor. Günlük veriye geçmeli miyiz?
6. **Ekonomik graf:** istatistiksel graf yerine tedarik zinciri grafı (BEA girdi–çıktı tabloları) denenmeli mi?
7. **Değerlendirme yöntemi:** QLIKE, Diebold–Mariano ve plasebo testi yeterli mi, eksik bir kontrol var mı?
8. **Aynı hafta içindeki etkiler:** Bütün tahmin modellerimiz yalnızca geçmiş haftalara baktı ("j'nin geçen haftası → i'nin gelecek haftası"). Aynı haftanın etkisi yalnızca DY'de (artık kovaryansı Σ) ve korelasyon / Graphical Lasso graflarında var, ama yönsüz. Haftalık veride yayılma hafta içinde oluyorsa gecikmeli modeller onu göremez. Bu sonucumuzun bir sınırı.
   - Aynı haftadaki etkinin yönünü bulmak için hangi yöntemi önerirsiniz?
     - **ADS rejimleriyle belirleme (Rigobon):** sakin ve kötü dönemde şok büyüklüğünün değişmesinden yön çıkarılır.
     - **LiNGAM:** şokların normal dağılmamasından yön çıkarılır.
     - **Günlük veri:** hafta içindeki etki günlük veride gecikmeye dönüşür.
   - Not: aynı haftanın değerlerini tahmin modeline girdi yapmak geleceğe bakmak olur. Bu yüzden ayrı bir **betimsel** analiz olarak düşünüyoruz, tahmin modeli olarak değil.
   - **Cevap (`11`, "Asıl soruya cevap" bölümü):** **Kim kiminle** birlikte şok alıyor sorusunun cevabı var: aynı alt sektördekiler (Donanım–Çip, Çelik–Madencilik, Banka–Finans). Bu çiftler iki dönemde de tutuyor. **Hangi yönde** sorusunun haftalık veriyle cevabı yok.
   - **Denedik (`11`):** LiNGAM'ın normal dışılık varsayımı sınırda kaldı. Rigobon'da kötü dönemde bütün şoklar benzer oranda büyüdüğü için yön tanımlanamadı. Hiçbir yöntem kararlı bir yön vermedi.
   - **Soru:** Haftalık veride aynı hafta yönü için başka bir yöntem var mı (örneğin dışsal olay günleri)? Yoksa günlük veri şart mı?
9. **Hiyerarşik ortak faktör / blok grafı:** Aynı hafta yapısında işe yarayan tek şey piyasa ve alt sektör grubunun ortak oynaklığı. Tezi "graf = sektör kümeleri" çizgisine çekmek savunulabilir mi?
   - **Denedik (`13`):** Grup bilgisi aynı hafta içinde var, ama gelecek haftayı tahmin etmiyor. Tahmin tarafında bu çizgi de sonuç vermedi.
   - **Soru:** Bu durumda tez "tahmin" yerine "betimsel bağlantılılık + ortak faktörün rolü" olarak mı çerçevelenmeli?

## Hocanın sorabileceği sorular ve kısa cevaplar

- **"Model yeterince eğitilmedi mi?"** Neural Granger, GNNHAR ve DCRNN gerçekten eğitildi: erken durdurma, birkaç tohum ve ayar ızgarası kullanıldı. Doğrulamada kazanç görüldü, testte kayboldu. Sorun eğitim değil, sinyalin olmaması.
- **"Test dönemine bakarak ayar seçtiniz mi?"** Hayır. Ayarlar yalnızca doğrulamada seçildi, test bir kez çalıştırıldı, plan önceden yazıldı (`07`).
- **"Makaleler neden kazanç buluyor?"** Çıtaları yalnızca HAR. Ortak oynaklık eklenince o kazanç bizde kayboluyor. Ayrıca Makale 1 günlük ve 8 ülke endeksiyle çalışıyor, biz haftalık ve sektörlerle.
- **"Sahte graf testi ne?"** Aynı graf, sektör isimleri karıştırılmış hâli. Gerçek graf bundan iyi değilse, grafın içindeki "kim kime" bilgisi kullanılmıyor demektir.
- **"Aynı haftadaki etkiye neden bakmadınız?"** Tahminde bakamayız: bu hafta tahmin yaparken diğer sektörlerin o haftaki değeri henüz bilinmiyor. DY'de aynı hafta hesaba giriyor ve %70 yayılmanın büyük kısmı bu. Ama çoğu ortak faktör (çıkarılınca %16–20) ve DY aynı haftanın yönünü vermiyor. Ayrıca LiNGAM, Rigobon ve aynı hafta GNN'iyle de baktık: ortak ve alt sektör faktörünün ötesinde kararlı, yönlü bir ağ çıkmadı (soru 8, `11`).
- **"Kriz dönemi ağı?"** Çok az kriz haftası var. Aynı ağdan üretilmiş verilerle bile test farkı göremiyor, yani bu soruya bu veriyle cevap verilemez.

## Dosyaları okuma sırası (toplantıdan önce, ~20 dk)

1. `README.md`: tek paragraflık özet.
2. `08_graf_har_sonuclari.md`: son ve en önemli sonuç, benzetmesiyle.
3. `02_getiriden_oynakliga_ve_ilk_kontroller.md`: neden oynaklık.
4. `04_ads_rejim_analizi.md`: tek olumlu betimsel bulgu.
5. `05_dersler_ve_sonraki_adimlar.md`: açık sorular. Hocaya sorulacakların kaynağı.
6. İstenirse: `06` (makaleler) ve `07` (plan). Teknik sorular için her klasörün `RAPOR.md` dosyası.
