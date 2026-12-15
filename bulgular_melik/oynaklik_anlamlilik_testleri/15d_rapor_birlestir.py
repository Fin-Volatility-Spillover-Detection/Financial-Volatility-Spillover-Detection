"""15_rapor_sablon.md içindeki {{...}} yer tutucularını out/ tablolarından doldurur → out/15_rapor_bolumu.md.

RAPOR.md bölüm 15'in metni elle yazılır (15_rapor_sablon.md); sayı tabloları buradan gelir ki rapor ile out/*.csv ayrışmasın.
Yer tutucular:
  {{ANA:siklik:lag}}      ham girdi, QLIKE, ağırlıksız HAR+ortak'a göre (tüm modeller, W=1 ve seçilen W)
  {{ANAMSE:siklik:lag}}   aynısı MSE
  {{FF3:siklik:lag}}      FF3 artığı satırları, QLIKE
  {{KAYIP}}               ağırlıksız modellerin ortalama hatası (4 konfigürasyon)
  {{KRIZ:siklik}}         kriz kimliği bazında
  {{V2015}}               2015 varyantı
  {{BURCU}}               Burcu Hoca tablosu (+ ham ile ham+ADS arası doğrudan test)
  {{ADIM5:siklik:lag}}    Adım 5, QLIKE: HAR+ortak'a, özelliksiz tabana, plaseboya göre
Kullanım: python 15d_rapor_birlestir.py
"""

import importlib
import re

import numpy as np
import pandas as pd

from yardimci import OUT, CFG

A = importlib.import_module("15_ana_deney")
B = importlib.import_module("15b_rapor_tablolari")
C = importlib.import_module("15c_ozet")

T = pd.read_csv(OUT / "15_tablo.csv")
T16 = pd.read_csv(OUT / "16_tablo.csv")


def ana(siklik, lag, olcu, girdi="ham", varyant="2012"):
    x = C.konf(T, girdi, siklik, lag, varyant)
    return B.tablo_md(x, "HARortak", olcu)


def kayip():
    sat = []
    for siklik in ("haftalik", "2haftalik"):
        for lag in ("A", "B"):
            x = C.konf(T, "ham", siklik, lag, "2012")
            x = x[(x.W == 1) & (x.segment.isin(["tum", "kriz", "normal"]))]
            for m in ("HAR", "HAR+ortak", "HAR+ortak+Lasso", "HAR+ortak+DY", "iTransformer", "PatchTST"):
                r = {"Sıklık": C.SIKLIK_AD[siklik], "HAR gecikmesi": "1/4/13" if lag == "A" else "1/4/52", "Model": m}
                for olcu in ("MSE", "QLIKE"):
                    for s in ("tum", "kriz", "normal"):
                        y = x[(x.model == m) & (x.olcu == olcu) & (x.segment == s)]
                        r[f"{olcu} {B.AD[s]}"] = f"{y.kayip.iloc[0]:.4f}".replace(".", ",") if len(y) else ""
                sat.append(r)
    return B.md(pd.DataFrame(sat))


def burcu():
    s = [B.burcu_md(T)]
    # ham ile ham+ADS: aynı model, aynı test haftaları, doğrudan Diebold–Mariano
    z0 = np.load(A.KOS / "ham_haftalik_A_2012.npz", allow_pickle=True)
    z1 = np.load(A.KOS / "ham+ads_haftalik_A_2012_burcu.npz", allow_pickle=True)
    assert z0["kriz"].shape == z1["kriz"].shape and (z0["kriz"] == z1["kriz"]).all()
    sat = []
    for olcu, ad in (("ql", "QLIKE"), ("mse", "MSE")):
        r = {"Ölçü": ad}
        for sad, m in (("tum", np.ones(len(z0["kriz"]), bool)), ("kriz", z0["kriz"]), ("normal", ~z0["kriz"])):
            k0 = z0[f"iTransformer__1__{olcu}"][m].mean(axis=1)
            k1 = z1[f"iTransformer__1__{olcu}"][m].mean(axis=1)
            iy, lo, hi, p = A.karsilastir(k0, k1, 4)
            r[B.AD[sad]] = f"{iy * 100:+.1f}% [{lo * 100:+.1f}, {hi * 100:+.1f}] p={p:.2f}".replace(".", ",")
        sat.append(r)
    s.append("\n**Doğrudan karşılaştırma: iTransformer, ham + ADS ham'a göre (aynı hedef, aynı haftalar; + = ADS ile daha az hata)**\n\n" + B.md(pd.DataFrame(sat)))
    return "\n".join(s)


def adim5(siklik, lag):
    x = T16[(T16.siklik == siklik) & (T16.lag == lag)]
    s = [f"QLIKE, ağırlıksız HAR+ortak'a göre:\n\n{B.tablo_md(x, 'HARortak', 'QLIKE', parcalar=('tum', 'kriz', 'normal'))}",
         f"\nQLIKE, özelliksiz aynı modelin aynı W halinden iyi mi:\n\n{B.tablo_md(x[x.W == 1], 'tabanW', 'QLIKE', parcalar=('tum', 'kriz', 'normal'))}",
         f"\nQLIKE, aynı özelliğin kaydırılmış (plasebo) halinden iyi mi:\n\n{B.tablo_md(x[x.W == 1], 'plasebo', 'QLIKE', parcalar=('tum', 'kriz', 'normal'))}"]
    return "\n".join(s)


def doldur(m):
    ad, *a = m.group(1).split(":")
    if ad == "ANA":
        return ana(a[0], a[1], "QLIKE")
    if ad == "ANAMSE":
        return ana(a[0], a[1], "MSE")
    if ad == "FF3":
        return ana(a[0], a[1], "QLIKE", girdi="ff3")
    if ad == "KAYIP":
        return kayip()
    if ad == "KRIZ":
        x = C.konf(T, "ham", a[0], "A", "2012")
        return B.kriz_md(x, "HARortak", "QLIKE", modeller=["HAR+ortak", "iTransformer", "PatchTST"])
    if ad == "V2015":
        return C.varyant_2015(T)
    if ad == "BURCU":
        return burcu()
    if ad == "ADIM5":
        return adim5(a[0], a[1])
    raise ValueError(ad)


def main():
    sablon = (OUT.parent / "15_rapor_sablon.md").read_text(encoding="utf-8")
    cikti = re.sub(r"\{\{([^}]+)\}\}", doldur, sablon)
    (OUT / "15_rapor_bolumu.md").write_text(cikti, encoding="utf-8")
    print(len(cikti), "karakter")


if __name__ == "__main__":
    main()
