"""out/15_tablo.csv (ve 16_tablo.csv) → RAPOR.md bölüm 15 için sıkıştırılmış tablolar (out/15_ozet.md).

15b_rapor_tablolari.py her konfigürasyon için ayrıntılı (uzun) tablo üretir. Bu betik raporda görünecek özeti çıkarır:
  A. ana tablo: ham girdi, ayrım 2012, 4 konfigürasyon (haftalık/2 haftalık × HAR 1/4/13 ve 1/4/52), ölçü QLIKE ve MSE
  B. FF3 karşılaştırma satırları (aynı konfigürasyonlar)
  C. kriz kimliği bazında kırılım (ham, 2012)
  D. 2015 varyantı (yalnız bütün test ve kriz haftaları)
  E. Burcu Hoca tablosu
  F. (varsa) Adım 5 tablosu
Kullanım: python 15c_ozet.py
"""

import numpy as np
import pandas as pd

from yardimci import OUT
import importlib

B = importlib.import_module("15b_rapor_tablolari")

LAG_AD = {"A": "HAR 1/4/13 (2 haftalıkta 1/2/6)", "B": "HAR 1/4/52 (2 haftalıkta 1/2/26)"}
SIKLIK_AD = {"haftalik": "haftalık", "2haftalik": "2 haftalık"}


def konf(t, girdi, siklik, lag, varyant, tablo="ana"):
    return t[(t.tablo == tablo) & (t.girdi == girdi) & (t.siklik == siklik) & (t.lag == lag) & (t.varyant.astype(str) == varyant) & (t.h == 1)]


def ana_bolum(t, girdi, baslik, varyant="2012"):
    s = []
    for siklik in ("haftalik", "2haftalik"):
        for lag in ("A", "B"):
            x = konf(t, girdi, siklik, lag, varyant)
            if x.empty:
                continue
            n = x[(x.segment == "tum") & (x.olcu == "QLIKE")].n.iloc[0]
            nk = x[(x.segment == "kriz") & (x.olcu == "QLIKE")].n.iloc[0]
            s.append(f"\n**{baslik}, {SIKLIK_AD[siklik]}, {LAG_AD[lag]}, ayrım {varyant}** (test n={n}, kriz n={nk})\n")
            for olcu in ("QLIKE", "MSE"):
                s.append(f"\n{olcu}: yüzde iyileşme, ağırlıksız HAR+ortak'a göre (+ = daha az hata) [%95 GA] p, q\n\n{B.tablo_md(x, 'HARortak', olcu)}\n")
    return "\n".join(s)


def kriz_bolumu(t):
    s = []
    for siklik in ("haftalik", "2haftalik"):
        x = konf(t, "ham", siklik, "A", "2012")
        if x.empty:
            continue
        s.append(f"\n**{SIKLIK_AD[siklik]}, HAR 1/4/13, QLIKE, ağırlıksız HAR+ortak'a göre** (n < 8 ise p ve GA yok)\n\n"
                 + B.kriz_md(x, "HARortak", "QLIKE", modeller=["HAR+ortak", "iTransformer", "PatchTST"]) + "\n")
    return "\n".join(s)


def varyant_2015(t):
    s = []
    for siklik in ("haftalik", "2haftalik"):
        for lag in ("A", "B"):
            x = konf(t, "ham", siklik, lag, "2015")
            if x.empty:
                continue
            s.append(f"\n**{SIKLIK_AD[siklik]}, {LAG_AD[lag]}, ayrım 2015 (eğitim 2015 sonuna kadar, doğrulama 2016–2018)**\n\n"
                     f"QLIKE, ağırlıksız HAR+ortak'a göre\n\n{B.tablo_md(x, 'HARortak', 'QLIKE', parcalar=('tum', 'kriz', 'normal'))}\n")
    return "\n".join(s)


def adim5(t16):
    s = []
    for siklik in ("haftalik", "2haftalik"):
        for lag in ("A", "B"):
            x = t16[(t16.siklik == siklik) & (t16.lag == lag)]
            if x.empty:
                continue
            s.append(f"\n**{SIKLIK_AD[siklik]}, {LAG_AD[lag]}, ayrım 2012**\n")
            for olcu in ("QLIKE", "MSE"):
                s.append(f"\n{olcu}: yüzde iyileşme, ağırlıksız HAR+ortak'a göre\n\n{B.tablo_md(x, 'HARortak', olcu)}\n")
            s.append(f"\nQLIKE: yüzde iyileşme, özelliksiz aynı modelin aynı W halinden (özellik işe yarıyor mu)\n\n{B.tablo_md(x, 'tabanW', 'QLIKE')}\n")
            s.append(f"\nQLIKE: yüzde iyileşme, aynı özelliğin kaydırılmış (plasebo) halinden (özelliğin içeriği işe yarıyor mu)\n\n{B.tablo_md(x, 'plasebo', 'QLIKE')}\n")
    return "\n".join(s)


def main():
    t = pd.read_csv(OUT / "15_tablo.csv")
    c = ["## A. Ana tablo (ham girdi)\n", ana_bolum(t, "ham", "ham"),
         "\n## B. FF3 artığıyla karşılaştırma satırları (ayrı satır; FF3 ve ham hedefleri farklı olduğu için yalnız kendi HAR+ortak'ına göre iyileşme karşılaştırılır)\n",
         ana_bolum(t, "ff3", "FF3 artığı"),
         "\n## C. Kriz kimliği bazında\n", kriz_bolumu(t),
         "\n## D. 2015 varyantı\n", varyant_2015(t),
         "\n## E. Burcu Hoca tablosu\n", B.burcu_md(t)]
    p16 = OUT / "16_tablo.csv"
    if p16.exists():
        c += ["\n## F. Adım 5: kriz türü bayrakları, sözlük, embedding\n", adim5(pd.read_csv(p16))]
    (OUT / "15_ozet.md").write_text("\n".join(c), encoding="utf-8")
    print(len("".join(c)), "karakter")


if __name__ == "__main__":
    main()
