"""Aşama 1: ızgara (doğrulama, 1 tohum) ve son modeller (5 tohum), DM testleri.

Kullanım: python asama1_egitim.py <panel> <h> [--threads 2]
           python asama1_egitim.py --birlestir      # bütün panel/h çıktılarını tek CSV'de toplar
Çıktılar: out/asama1_izgara_<panel>_h<h>.csv, out/asama1_sonuc_<panel>_h<h>.csv,
          out/secilen_ayarlar_<panel>_h<h>.json, out/tahmin_<panel>_h<h>.npz (git dışı)
Colab GPU'da çalıştırıldı; bütün modeller kendi ızgarasını çalıştırır. --patchtst-12den bayrağı (49 sektörde PatchTST
12 grubun ayarını kullanır) yalnızca CPU'da süre kısaltmak içindi, kullanılmadı.
"""

import itertools
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import torch

from egitim import HERE, egit, hazirla
from ortak import dm, qlike

OUT = HERE / "out"
OUT.mkdir(exist_ok=True)
IZGARA = list(itertools.product((13, 26, 52), (32, 64), (1, 2)))  # (L, d, katman)
TURLER = ("iT", "iT-oz", "PatchTST")
KURULUMLAR = ("tek", "M2")
TOHUMLAR = range(5)
PATCHTST_12DEN = "--patchtst-12den" in sys.argv  # yalnızca CPU'da süre için (kullanılmadı, bkz. plan)


def birlestir():
    for ad in ("izgara", "sonuc"):
        fs = sorted(OUT.glob(f"asama1_{ad}_*_h*.csv"))
        pd.concat([pd.read_csv(f) for f in fs]).to_csv(OUT / f"asama1_{ad}.csv", index=False, float_format="%.5f")
    sec = {f.stem.replace("secilen_ayarlar_", ""): json.loads(f.read_text()) for f in OUT.glob("secilen_ayarlar_*.json")}
    (OUT / "secilen_ayarlar.json").write_text(json.dumps(sec, indent=1, ensure_ascii=False))
    print("birleştirildi:", len(sec), "panel/h")


def patchtst_ayari_12grup(h, kurulum, bekle_dk=180):
    f = OUT / f"secilen_ayarlar_12grup_h{h}.json"
    t0 = time.time()
    while True:
        if f.exists():
            s = json.loads(f.read_text())
            if f"PatchTST|{kurulum}" in s:
                return tuple(s[f"PatchTST|{kurulum}"])
        if time.time() - t0 > bekle_dk * 60:
            raise RuntimeError("12 grup PatchTST ayarı bulunamadı")
        time.sleep(30)


def calistir(panel, h):
    t0 = time.time()
    v = hazirla(panel, h)
    y, R = v["y"], v["R"]
    lag = 4 if h == 1 else 8
    izgara, secilen, sev = [], {}, {"M1": v["M1"]["seviye"], "M2": v["M2"]["seviye"]}
    sec_dosya = OUT / f"secilen_ayarlar_{panel}_h{h}.json"
    for tur in TURLER:
        for kur in KURULUMLAR:
            ad = f"{tur}|{kur}"
            if tur == "PatchTST" and panel == "49sektor" and PATCHTST_12DEN:
                secilen[ad] = patchtst_ayari_12grup(h, kur)
            else:
                best = None
                ayar = json.loads((HERE / "ff3_ayar" / f"secilen_ayarlar_{panel}_h{h}.json").read_text())
                for L, d, k in [tuple(ayar[ad])]:
                    r = egit(v, tur, kur, L, d, k, 0)
                    izgara.append({"panel": panel, "h": h, "tur": tur, "kurulum": kur, "L": L, "d": d, "katman": k,
                                   "val_qlike": r["val_qlike"], "en_iyi_epoch": r["en_iyi_epoch"]})
                    if best is None or r["val_qlike"] < best[0]:
                        best = (r["val_qlike"], (L, d, k))
                secilen[ad] = best[1]
            sec_dosya.write_text(json.dumps(secilen))
            L, d, k = secilen[ad]
            sev[ad] = np.mean([egit(v, tur, kur, L, d, k, s)["seviye"] for s in TOHUMLAR], axis=0)
            print(f"  [{panel} h={h}] {ad} L={L} d={d} katman={k} ({(time.time() - t0) / 60:.1f} dk)", flush=True)
            pd.DataFrame(izgara).to_csv(OUT / f"asama1_izgara_{panel}_h{h}.csv", index=False, float_format="%.5f")
    res = []
    for part in ("val", "test"):
        r = R[part]
        q = {n: qlike(np.exp(y[r]), s[r]) for n, s in sev.items()}
        for n in sev:
            p1 = dm(q["M1"].mean(1), q[n].mean(1), lag)[1] if n != "M1" else np.nan
            p2 = dm(q["M2"].mean(1), q[n].mean(1), lag)[1] if n != "M2" else np.nan
            oz = n.replace("iT|", "iT-oz|")
            po = dm(q[oz].mean(1), q[n].mean(1), lag)[1] if n.startswith("iT|") else np.nan
            L, d, k = secilen.get(n, (np.nan,) * 3)
            res.append({"panel": panel, "h": h, "bolum": part, "model": n, "L": L, "d": d, "katman": k,
                        "QLIKE": q[n].mean(), "oran_M1": q[n].mean() / q["M1"].mean(),
                        "oran_M2": q[n].mean() / q["M2"].mean(), "p_vs_M1": p1, "p_vs_M2": p2, "p_vs_oz": po})
    t = pd.DataFrame(res)
    t.to_csv(OUT / f"asama1_sonuc_{panel}_h{h}.csv", index=False, float_format="%.5f")
    np.savez_compressed(OUT / f"tahmin_{panel}_h{h}.npz", y=y, **{k.replace("|", "__"): s for k, s in sev.items()},
                        **{f"rows_{k}": m for k, m in R.items()})
    pd.set_option("display.width", 220)
    print(f"\n[{panel} · h={h}]")
    print(t.pivot_table(index="model", columns="bolum", values=["oran_M1", "oran_M2", "p_vs_M2", "p_vs_oz"],
                        sort=False).round(4).to_string())
    print(f"Bitti: {(time.time() - t0) / 60:.1f} dk")


if __name__ == "__main__":
    if "--birlestir" in sys.argv:
        birlestir()
        raise SystemExit
    th = int(sys.argv[sys.argv.index("--threads") + 1]) if "--threads" in sys.argv else 8
    torch.set_num_threads(th)
    calistir(sys.argv[1], int(sys.argv[2]))
