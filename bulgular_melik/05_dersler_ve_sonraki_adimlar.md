# 5. Dersler, açık sorular ve sonraki adımlar

## 5.1 Yöntem dersleri (ekipteki herkes için)

1. **Oynaklıkta Zero veya eğitim ortalaması referans olamaz.** Asıl çıta "HAR + ortak oynaklık". Her yeni model bunu **test döneminde** geçmeli.
2. **Doğrulama skoru şişebilir.** Ayar seçimi ve erken durdurma doğrulamaya göre yapıldığında, doğrulamada "anlamlı" görünen kazanç plasebo modellerde de çıkabiliyor. Dürüst ölçüt test dönemi ve plasebo testi. LSTM için de geçerli.
3. **Plasebo testi şart.** Kaynak sektörlerin girdileri zamanda kaydırılıp model yeniden eğitilir. Gerçek kazanç plasebodan belirgin biçimde büyük değilse bulgu gerçek değildir.
4. **Kenar kararlılığı kontrol edilmeli.** Eğitimin iki yarısında aynı kenarlar çıkmıyorsa, öğrenilen graf yorumlanmamalı.
5. **Bir testin gücü kontrol edilmeli.** "Fark yok" veya "değişiyor" demeden önce testin o farkı görebilecek kadar güçlü olup olmadığına bakılmalı. Kriz ağı sonucu bu yüzden düzeltildi (bkz. `04_ads_rejim_analizi.md`).
6. **Sonradan düzeltilen veriler** (ADS gibi) modele girdi olarak verilmez. Yalnızca etiketleme ve yorum için kullanılır. Tahminde o gün bilinen sürüm kullanılır.
7. **Standart DY'nin yayılması** ortak faktör ayrılmadan yorumlanmamalı. Yaklaşık %70'in dörtte üçü ortak faktör.

## 5.2 Açık sorular (henüz yapılmadı)

- **Ham veriyle sağlamlık kontrolü:** FF3 gerçek yayılmayı mı sildi? Adil yapmak için "ortak oynaklık" çıtası korunmalı.
- **Ortak faktörü çıkarılmış DY'de kalan %16–20'nin ne kadarı gerçek?** Tamamen ilişkisiz verilerde de DY sıfırdan büyük çıkar. Bunun için bir plasebo referansı hesaplanmadı.
- **Tedarik zinciri grafı (GAT ve BEA girdi-çıktı tabloları):** "Şoklar tedarik zinciri boyunca mı yayılıyor?" hipotezi test edilmedi.
- **Neural Granger'ı yalnızca kriz haftalarıyla eğitmek:** Doğrusal model bile ezberleyip çöktüğü için olumlu sonuç beklenmiyor.

## 5.3 Ekip kararı gerektirenler

- **Hedefin getiriden oynaklığa çevrilmesi** ve bunun `BASLANGIC.md`'ye işlenmesi. Şu an dokunulmadı.
- **Yeni referans modelin ("HAR + ortak oynaklık") ortak sözleşmeye eklenmesi.** `docs/is_bolumu.md`'deki Zero'nun oynaklıktaki karşılığı bu.
- **ADS'nin veri kaynağı olarak kabul edilmesi.** `data/raw/`'a eklendi, ama `BASLANGIC.md`'deki "veri kaynağı: French Data Library" kararı güncellenmedi.
- **Kodun repo düzenine taşınması.** Buradaki betikler keşif amaçlı. Kalıcı olacaksa `src/sektorgraf/models/` ve `scripts/run_<model>.py` düzenine taşınmalı.

## 5.4 Önerilen sıra

1. Ekiple bu bulguların paylaşılması ve hedef (oynaklık) kararı.
2. Ortak faktörü çıkarılmış DY için plasebo referansı. Hızlı bir hesap.
3. Ham veriyle sağlamlık kontrolü.
4. İstenirse tedarik zinciri grafıyla GAT. Ekonomik bir hipotezi test eden, farklı bir graf modeli.
