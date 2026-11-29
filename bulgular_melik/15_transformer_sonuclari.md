# 15. Transformer modelleri ne verdi? (basit anlatım)

> 29 Kasım 2026. Teknik ayrıntılar: `oynaklik_transformer_itransformer_patchtst/RAPOR.md`. Önceden kayıtlı plan: `14_plan_transformer.md`. Grafikler: `oynaklik_transformer_itransformer_patchtst/grafikler/`.

## Kısaca

**Transformer'lar "HAR + ortak oynaklık" (M2) çıtasını ilk kez anlamlı biçimde geçti.** Hatayı 1 hafta sonrası için %3–5, 4 hafta sonrası için %6–8 azalttılar.

**Ama kazanç sektörler arası bilgiden gelmiyor.** Kaynağı, her sektörün **kendi uzun geçmişinin** (52 hafta) daha esnek modellenmesi. Bu yüzden ana hipotez ("sektörler arası dikkat bilgi taşıyor") reddedildi.

## Ne yaptık?

Üç transformer'ı aynı kurallarla eğittik:

| Model | Neye bakıyor |
|---|---|
| **iTransformer** | Her sektöre ve diğer sektörlere. Dikkat mekanizması sektörler arasında çalışıyor |
| **Dikkati kapatılmış iTransformer** | Aynı model, ama her sektör yalnızca kendine bakıyor |
| **PatchTST** | Her sektörün yalnızca kendi geçmişine. Standart bir zaman serisi transformer'ı |

- **Kurulum:** Her model iki şekilde eğitildi: tek başına ve M2'nin üstüne.
- **Ayar seçimi:** Ayarlar doğrulama döneminde seçildi, test bir kez yapıldı.
- **Nerede çalıştı:** Eğitim Colab'da GPU ile yapıldı, yaklaşık 40 dakika sürdü.

Mantık şu: iTransformer, dikkati kapatılmış hâlinden ve PatchTST'den iyiyse, fark diğer sektörlerin bilgisinden gelir. Değilse kazancın kaynağı sektörün kendi geçmişidir.

## Ne bulduk?

**1. Transformer'lar M2'yi geçiyor.** Test dönemi (2019–2026), M2'ye göre hata değişimi:

| | 12 grup | 49 sektör |
|---|---|---|
| iTransformer, M2 üstüne | −%3,6 | −%4,1 |
| Dikkati kapatılmış iTransformer, M2 üstüne | −%3,7 | −%2,9 |
| PatchTST, M2 üstüne | −%4,2 | −%3,3 |

Hepsi anlamlı (p < 0,01). 4 hafta sonrası için kazanç daha da büyük: %6–8.

**2. Kazanç diğer sektörlerden gelmiyor.** Diğer sektörleri hiç görmeyen iki model de aynı kazancı sağlıyor. Ayrıca diğer sektörlerin serilerini zamanda kaydırıp senkronu bozduk (plasebo). Model yine aynı kazancı verdi: 12 grupta p = 0,18, 49 sektörde p = 0,36.

**3. Dikkat neredeyse eşit dağılıyor.** iTransformer'ın dikkat tablosunda her sektör, diğer bütün sektörlere aşağı yukarı aynı ağırlığı veriyor. 12 grupta ağırlıklar 0,075 ile 0,080 arasında, eşit dağılımda beklenen değer 0,077. Yani model "kim kime bağlı" demiyor, herkesin ortalamasını alıyor. GNNHAR'daki tam graf bulgusunun aynısı: işe yarayan şey ortak oynaklık.

**4. Kazancın asıl kaynağı uzun geçmiş.** Bütün modeller doğrulamada 52 haftalık geçmişi seçti. M2 ise yalnızca son 13 haftaya bakıyor ve doğrusal. Transformer, sektörün son bir yılındaki oynaklık örüntüsünden ek bilgi çıkarıyor.

**5. Getiride yine sinyal yok.** Transformer'lar getiriyi tahmin etmeye çalışınca R² yaklaşık 0, yön isabeti %51 çıktı. Ekibin Zero ve AR sonucuyla aynı.

## Benzetme

Sınıf örneğiyle: Transformer, bir öğrencinin yarınki ruh hâlini "sınıfın havası + son 3 ayı" (M2) yerine **"son 1 yılı"** inceleyerek daha iyi tahmin ediyor. Diğer öğrencilere baktığında ise hepsine eşit bakıyor, yani yine sınıfın genel havasını kullanıyor. Kimin kimin arkadaşı olduğu bilgisi yine bir şey katmıyor.

## Tez için anlamı

> Transformer modelleri, haftalık sektöre özgü oynaklıkta "HAR + ortak oynaklık" çıtasını test döneminde anlamlı biçimde geçiyor (1 hafta için %3–5, 4 hafta için %6–8). Ancak kontrol modelleri ve plasebo testleri, bu kazancın sektörler arası bilgiden değil, sektörün kendi uzun dönemli geçmişinin doğrusal olmayan modellenmesinden geldiğini gösteriyor. iTransformer'ın dikkat ağırlıkları neredeyse eşit dağılıyor, yani sektörler arası kısım ortak faktör gibi çalışıyor.

Bu, ara sunum için gösterilebilir **olumlu** bir sonuç: projede çıtayı anlamlı biçimde geçen ilk model ailesi. Kazancın nereden geldiği de dürüstçe açıklanmış oluyor.

## Sonraki adım önerisi

- **Uzun HAR kontrolü:** M2'ye 26 ve 52 haftalık ortalamaları eklemek. Kazancın ne kadarı yalnızca daha uzun geçmişten geliyor, ne kadarı doğrusal olmayan modellemeden? Dakikalar süren bir hesap.
- **Transformer + olay çalışması:** Hocanın önerdiği olay günlerinde iTransformer'ın dikkati değişiyor mu?
