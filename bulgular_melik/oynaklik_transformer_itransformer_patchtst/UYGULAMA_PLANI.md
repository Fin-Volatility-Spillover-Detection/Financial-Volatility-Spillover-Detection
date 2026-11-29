# Transformer analizi: uygulama planı

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** iTransformer, iT-öz ve PatchTST'yi haftalık sektör oynaklığında eğitip M1, M2 ve birbirleriyle karşılaştırmak. Ek olarak zaman kaydırma plasebosu, dikkat grafı analizi ve getiri yan denemesi.

**Architecture:** `modeller.py` saf PyTorch modüllerini içerir. `egitim.py` pencereleri kurar, modeli eğitir ve tahminleri seviyeye çevirir. Veri, ayrım, QLIKE ve DM fonksiyonları `../oynaklik_graf_har_ghar_gnnhar_qlike/ortak.py`'den, M1/M2 fit'i `asama2_ghar.fit_model`'dan gelir. Aşama betikleri CSV'ye yazar. `grafikler.py` ve `RAPOR.md` en son hazırlanır.

**Tech Stack:** Python, PyTorch (kurulu), numpy, pandas, pytest. Yeni paket yok.

**Spec:** `bulgular_melik/14_plan_transformer.md`

## Global Constraints

- Ayrım: eğitim 1985–2012, doğrulama 2013–2018, test 2019–2026 (`ortak.rows`). Ayar ve erken durdurma yalnızca doğrulamada. Test bir kez.
- Ölçekleme istatistikleri yalnızca eğitim satırlarından.
- Girdi penceresi t'de biter, t+1 ve sonrası girmez.
- Izgara: L ∈ {13, 26, 52}, d ∈ {32, 64}, katman ∈ {1, 2}. 4 başlık, dropout 0,2.
- Eğitim: Adam lr 0,001, weight_decay 1e-4, yığın 64, en fazla 200 epoch, sabır 10 (doğrulama QLIKE). Son model 5 tohum ortalaması.
- Kayıp: log hedefte MSE. Seviye = exp(f + s²/2), s² eğitim artık varyansı.
- MKT token girer, tahmin edilmez.
- Plasebo: 10 tekrar, kaydırma ≥ 104 hafta. DM lag: h = 1'de 4, h = 4'te 8.
- Commit yalnızca kullanıcı isteyince.

## Review Focus

1. **Geleceğe bakma:** pencere t'de bitmeli. Test `test_pencere_gelecege_bakmaz`.
2. **iT-öz gerçekten diğer token'ları görmüyor mu:** başka bir token değişince i'nin çıktısı aynı kalmalı. Test `test_oz_mask_diger_tokenlardan_bagimsiz`.
3. **Plasebo akışı:** i'nin çıktısı diğer token'ların gerçek değerlerine değil, yalnızca kaydırılmış değerlerine bağlı olmalı. Test `test_plasebo_gercek_digerlerinden_bagimsiz`.
4. **M2 üstüne kurulumda başlangıç:** çıkış sıfırdan başladığı için ilk tahmin tam olarak f_M2 olmalı. Test `test_sifir_baslangic_m2_verir`.
5. **iTransformer token sırası:** token sırasını karıştırmak çıktıyı aynı biçimde karıştırmalı (eşdeğişkenlik). İsim karıştırma plasebosunun neden kullanılmadığının kanıtı. Test `test_itransformer_permutasyon_esdegisken`.

---

### Task 1: Modeller

**Files:**
- Create: `bulgular_melik/oynaklik_transformer_itransformer_patchtst/modeller.py`
- Test: `bulgular_melik/oynaklik_transformer_itransformer_patchtst/test_modeller.py`

**Interfaces:**
- Produces:
  - `ITransformer(n_tok: int, L: int, d: int, katman: int, bas: int = 4, dropout: float = 0.2, oz: bool = False)`.
    - `forward(x: Tensor[B, L, n_tok], x_kayik: Tensor | None = None, dikkat_don: bool = False) -> Tensor[B, n_tok]`.
    - `dikkat_don=True` ise `(cikti, son_katman_dikkat: Tensor[B, n_tok, n_tok])` döner.
  - `PatchTST(L: int, d: int, katman: int, bas: int = 4, dropout: float = 0.2, yama: int = 4)`.
    - `forward(x: Tensor[B, L, n_tok]) -> Tensor[B, n_tok]`. Kanal bağımsız, ağırlıklar ortak.
  - Her iki modelde `cikis` adlı son `nn.Linear`. Çağıran onu sıfırlayabilir.

- [ ] **Step 1: Testleri yaz.** Hepsi `torch.manual_seed(0)`, B = 3, L = 13, n_tok = 5:
  - `test_sekiller`: iki model de `[3, 5]` döndürür. `dikkat_don=True` ile dikkat `[3, 5, 5]` olur ve satırları 1'e toplanır (tol 1e-5).
  - `test_oz_mask_diger_tokenlardan_bagimsiz`: `oz=True` için x'in 2. token'ını değiştirmek, 0. token'ın çıktısını değiştirmez (tol 1e-6). `oz=False` iken değiştirir (fark > 1e-6).
  - `test_itransformer_permutasyon_esdegisken`: P = [4, 0, 3, 1, 2]. `model(x[..., P]) == model(x)[..., P]` (eval modunda, tol 1e-5).
  - `test_plasebo_gercek_digerlerinden_bagimsiz`: `x_kayik` verilince, x'in 2. token'ını değiştirmek 0. token'ın çıktısını değiştirmez. `x_kayik`'in 2. token'ını değiştirmek ise değiştirir.
  - `test_patchtst_kanal_bagimsiz`: x'in 2. token'ını değiştirmek 0. token'ın çıktısını değiştirmez.
- [ ] **Step 2: Çalıştır, başarısız olduklarını gör.** `cd bulgular_melik/oynaklik_transformer_itransformer_patchtst && ../../.venv/bin/python -m pytest test_modeller.py -q`. Beklenen: ImportError.
- [ ] **Step 3: `modeller.py`'yi yaz.**
  - Dikkat katmanını kendin yaz (Q, K, V doğrusal; çok başlı). Ağırlıklar dışarı alınabilsin diye `nn.MultiheadAttention` kullanma.
  - Encoder bloğu: `x + Dropout(Dikkat(LN(x)))`, ardından `x + Dropout(FFN(LN(x)))`. FFN boyutu 2d, GELU.
  - `oz=True`: skor matrisinin köşegen dışı −∞.
  - Plasebo akışı: her katmanda iki akış (gerçek, kayık) aynı ağırlıklarla ilerler. Kayık akış normal öz-dikkat yapar. Gerçek akışta token i için anahtar ve değer köşegende gerçek akıştan, köşegen dışında kayık akıştan alınır.
  - PatchTST: L sondan yama boyuna kırpılır, sonra L//4 yama → Linear(4, d) + öğrenilebilir konum. Encoder (aynı blok), düzleştirme → `cikis`. Çıktı token başına tek değer.
- [ ] **Step 4: Çalıştır, geçtiklerini gör.** Aynı komut. Beklenen: 5 passed.

### Task 2: Pencereler ve eğitim

**Files:**
- Create: `.../egitim.py`
- Test: `.../test_egitim.py`

**Interfaces:**
- Consumes: Task 1 modelleri. `ortak.PANELS, rows, own_feats, common_feats, qlike, gdy` ve `asama2_ghar.fit_model`.
- Produces:
  - `pencereler(Z: np.ndarray[T, n], L: int) -> np.ndarray[T, L, n]`. Satır t = Z[t−L+1 .. t]. Başta eksik kısım Z[0] tekrarıyla doldurulur.
  - `hazirla(panel: str, h: int) -> dict`. Anahtarlar:
    - `Zs` (ölçeklenmiş log RV + MKT, `[T, N+1]`),
    - `y` (`[T, N]`, log hedef), `R` (rows sözlüğü),
    - `mu_y`, `sd_y` (eğitim, `[N]`),
    - `M1`, `M2`: her biri `{"F": [T, N], "s2": [N], "seviye": [T, N]}`, MSE fit,
    - `isimler`.
  - `egit(veri: dict, tur: str, kurulum: str, L: int, d: int, katman: int, tohum: int, kaydirma: np.ndarray | None = None) -> dict`.
    - `tur` ∈ {"iT", "iT-oz", "PatchTST"}. `kurulum` ∈ {"tek", "M2"}.
    - Döner: `{"seviye": [T, N], "val_qlike": float, "en_iyi_epoch": int, "model": nn.Module}`.
    - "tek": hedef `(y − mu_y)/sd_y`, çıktı geri ölçeklenir.
    - "M2": f = F_M2 + çıktı, `cikis` sıfırdan başlar.
    - s² eğitim artıklarından. `kaydirma` (token başına hafta sayısı) verilirse `x_kayik = np.roll`'lanmış Zs pencereleri kullanılır (yalnızca iT).

- [ ] **Step 1: Testleri yaz.**
  - `test_pencere_gelecege_bakmaz`: Z = arange(20) tek sütun, L = 4. `pencereler(Z, 4)[10, :, 0] == [7, 8, 9, 10]` ve `[1, :, 0] == [0, 0, 0, 1]`.
  - `test_sifir_baslangic_m2_verir`: Küçük sentetik veri sözlüğü (T = 300, N = 3, R'de train/val/test maskeleri). `egit(..., kurulum="M2", ...)` max_ep = 0 ile çağrılınca `seviye == exp(F_M2 + s2/2)` (tol 1e-5). Bunun için `egit`'e `max_ep: int = 200` parametresi eklenir.
  - `test_olcekleme_yalnizca_egitim`: `hazirla("12grup", 1)` için `Zs[R["train"]]` ortalaması yaklaşık 0 (|.| < 1e-6), standart sapması yaklaşık 1.
- [ ] **Step 2: Çalıştır, başarısız olduklarını gör.**
- [ ] **Step 3: `egitim.py`'yi yaz.** Erken durdurma: her epoch sonunda doğrulama QLIKE, en iyi durum saklanır, sabır 10. `torch.set_num_threads(8)`.
- [ ] **Step 4: Çalıştır, geçtiklerini gör.** Ek olarak hız ölçümü: `python -c "..."` ile 12 grup, iT, L = 26, d = 32, 1 katman, 5 epoch süresini yazdır. Tam ızgaranın süresi buradan kestirilir.

### Task 3: Aşama 1, ızgara ve son modeller

**Files:**
- Create: `.../asama1_egitim.py`

**Interfaces:**
- Consumes: `hazirla`, `egit`, `ortak.qlike`, `ortak.dm`.
- Produces:
  - `out/asama1_izgara.csv`: panel, h, tur, kurulum, L, d, katman, val_qlike, en_iyi_epoch.
  - `out/asama1_sonuc.csv`: panel, h, bolum, model, L, d, katman, QLIKE, oran_M1, oran_M2, p_vs_M1, p_vs_M2, p_vs_oz. `p_vs_oz` yalnızca iT için, aynı kurulumdaki iT-öz'e karşı.
  - `out/secilen_ayarlar.json` (Task 4 ve 5 kullanır).
  - `out/tahmin_<panel>_h<h>.npz` (git dışı, `.gitignore`).
  - Komut satırı: `python asama1_egitim.py [panel ...] [--h 1 4]`.

- [ ] **Step 1:** Betiği yaz. Her panel × h × tur × kurulum için 12 ayar 1 tohumla eğitilir, en düşük val_qlike seçilir, 5 tohum ortalaması alınır, val ve test için DM hesaplanır.
- [ ] **Step 2:** `.gitignore` dosyasına `out/*.npz` ekle.
- [ ] **Step 3:** Rex arka plan sekmesinde çalıştır: `python asama1_egitim.py 12grup 49sektor --h 1 4 | tee loglar/asama1.log`. Beklenen: iki CSV ve JSON oluşur, log sonunda pivot tablolar basılır.
- [ ] **Step 4:** H4'ü yaz: 12 grup, h = 1, iT M2 üstüne. p_vs_M2 < 0,05 ve p_vs_oz < 0,05 mi? `14_plan_transformer.md` Durum tablosu güncellenir.

### Task 4: Aşama 2, plasebo

**Files:** Create `.../asama2_plasebo.py`

**Interfaces:**
- Consumes: `secilen_ayarlar.json`, `egit(..., kaydirma=...)`.
- Produces: `out/asama2_plasebo.csv`: panel, bolum, gercek_kazanc_tohum0, plasebo_ort, plasebo_95, plasebo_p.

- [ ] **Step 1:** Betiği yaz. Panel 12 grup ve 49 sektör, h = 1, iT M2 üstüne, seçilen ayar, tohum 0.
  - Gerçek model bir kez eğitilir.
  - Her plaseboda her token için `rng.integers(104, T−104)` kadar dairesel kaydırma yapılır (`np.random.default_rng(0)`), model 10 kez yeniden eğitilir.
  - Kazanç = 1 − QLIKE / QLIKE_M2.
- [ ] **Step 2:** Rex'te çalıştır, logu `loglar/asama2.log`'a yaz. Beklenen: 4 satırlı CSV (2 panel × val/test).

### Task 5: Aşama 3 dikkat grafı ve Aşama 4 getiri

**Files:** Create `.../asama3_dikkat_grafi.py`, `.../asama4_getiri.py`

**Interfaces:**
- Consumes: `secilen_ayarlar.json`, `egit` (model döndürür), `ITransformer.forward(..., dikkat_don=True)`. Aynı hafta kısmi korelasyonları `../oynaklik_ayni_hafta_lingam_rigobon/out/kismi_kor_egitim_{panel}.csv`. `gdy.GROUPS`.
- Produces:
  - `out/asama3_dikkat_{panel}.csv`: MKT hariç N × N, test ortalaması, 5 tohum ortalaması.
  - `out/asama3_ozet.csv`: panel, spearman_tohumlar (tohum çiftlerinin ortalaması), spearman_val_test, spearman_kismi_kor, grup_ici_ort, gruplar_arasi_ort, grup_ici_p (1000 rastgele etiket permütasyonu).
  - `out/asama4_getiri.csv`: model, R2_vs_zero, yon_isabeti. Test, 49 sektör, h = 1, "tek" kurulum.

- [ ] **Step 1:** `asama3_dikkat_grafi.py`'yi yaz. 12 grup ve 49 sektör, h = 1, iT M2 üstüne, seçilen ayar, 5 tohum. Dikkat köşegeni (kendine dikkat) Spearman'dan çıkarılır, simetrik kısmi korelasyonla karşılaştırmada (A + Aᵀ)/2 kullanılır.
- [ ] **Step 2:** `asama4_getiri.py`'yi yaz.
  - Hedef `artik_ff3_haftalik_1985.csv`'nin t+1 değeri, girdi aynı dosyanın ölçeklenmiş penceresi. Kayıp MSE, "tek" kurulum. M1 ve M2 yok.
  - iT ve PatchTST için küçük ızgara (L ∈ {13, 26}, d = 32, 1 katman), 3 tohum.
  - Zero'ya göre R² = 1 − SSE / Σy², yön isabeti = mean(sign(tahmin) == sign(gerçek)).
  - Veri `sektorgraf.data.splits.load_processed` ve `split` ile yüklenir.
- [ ] **Step 3:** İkisini de çalıştır, logları `loglar/` altına yaz.

### Task 6: Grafikler, rapor ve doküman güncellemeleri

**Files:**
- Create: `.../grafikler.py`, `.../RAPOR.md`, `bulgular_melik/15_transformer_sonuclari.md`
- Modify: `bulgular_melik/14_plan_transformer.md` (Durum ve değişiklik kaydı), `bulgular_melik/README.md`, `bulgular_melik/GRAF_CALISMALARI_RAPORU.md` (bölüm 5, 6, 8 ve yeni 7.8), `bulgular_melik/09_hoca_toplantisi_hazirlik.md`

- [ ] **Step 1:** `grafikler.py` yaz (dataviz paleti #257de0 / #f47230, önceki grafiklerle aynı stil):
  - `01_transformer_test.png`: test, h = 1, M2'ye göre QLIKE değişimi. Satırlar iT, iT-öz ve PatchTST × iki kurulum, iki panel yan yana, p etiketli.
  - `02_dikkat_12grup.png`: 12 grup dikkat ısı haritası.
- [ ] **Step 2:** Çalıştır ve PNG'lere bakarak çakışma olup olmadığını kontrol et.
- [ ] **Step 3:** `RAPOR.md` ve `15_transformer_sonuclari.md`'yi yaz (basit anlatım, benzetmeyle). Sonra plan Durumu, README, kapsamlı rapor ve toplantı notunu güncelle.
- [ ] **Step 4:** Kullanıcıya sonucu basitçe anlat. Commit'i öner.
