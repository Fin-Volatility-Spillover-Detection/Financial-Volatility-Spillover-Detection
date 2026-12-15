"""iTransformer üç girdi türünde: ham, CAPM, FF3 (49 sektör, haftalık). Sektörler arası dikkat açık ve kapalı.

Kurulum ve eğitim kuralları oynaklik_transformer_itransformer_patchtst ile aynı (HAR+ortak üstüne düzeltme, MSE,
erken durdurma doğrulamada, 5 tohum ortalaması). Ayarlar (L, d, katman) o çalışmada FF3 üzerinde doğrulamada
seçilen değerlerdir; burada yeniden seçilmez.
Uyarı: aynı kurulumun sektörler arası etkiyi yakalayamadığı 1 Aralık'taki yapay veri kontrolünde görüldü; bu yüzden
"dikkat açık = dikkat kapalı" sonucu, etki olmadığının kanıtı değildir.
Çıktı: out/4_transformer.csv
"""

import json
import sys
import time

import numpy as np
import pandas as pd

from yardimci import (GIRDILER, HERE, OUT, dm_p, fit_hepsi, kendi, kriz_etiketi, ortak_ozellik, panel, qlike,
                      satirlar, test_parcalari)

TR = HERE.parent / "oynaklik_transformer_itransformer_patchtst"
sys.path[:0] = [str(TR), str(HERE.parent / "oynaklik_graf_har_ghar_gnnhar_qlike")]
from egitim import egit  # noqa: E402

AYAR = json.loads((TR / "out" / "secilen_ayarlar.json").read_text())


def hazirla(girdi, h):
    Y, MKT, anahtar = panel(girdi)
    R, y = satirlar(Y, h, "haftalik")
    tr = R["train"]
    com = ortak_ozellik(Y, MKT, "haftalik")
    Z = np.column_stack([Y.to_numpy(), MKT.to_numpy()])
    veri = {"Zs": np.nan_to_num((Z - Z[tr].mean(0)) / Z[tr].std(0)), "y": y, "R": R,
            "mu_y": y[tr].mean(0), "sd_y": y[tr].std(0)}
    taban = {}
    for ad, uzun in (("M2", False), ("M2U", True)):
        f, s2 = fit_hepsi([np.column_stack([o, com]) for o in kendi(Y, "haftalik", uzun)], y, tr)
        taban[ad] = (f, s2)
    veri["M2"] = {"F": taban["M2"][0]}
    return Y, anahtar, veri, taban


if __name__ == "__main__":
    t0 = time.time()
    sat = []
    for h in (1, 4):
        for girdi in GIRDILER:
            Y, anahtar, veri, taban = hazirla(girdi, h)
            y, R = veri["y"], veri["R"]
            lag = 4 if h == 1 else 8
            sev = {ad: np.exp(f + s2 / 2) for ad, (f, s2) in taban.items()}
            f_log = {ad: f for ad, (f, _) in taban.items()}
            for tur in ("iT", "iT-oz"):
                L, d, katman = AYAR[f"49sektor_h{h}"][f"{tur}|M2"]
                koşu = [egit(veri, tur, "M2", L, d, katman, t) for t in range(5)]
                sev[tur] = np.mean([k["seviye"] for k in koşu], axis=0)
                f_log[tur] = np.mean([k["f"] for k in koşu], axis=0)
                print(f"  {girdi} h={h} {tur} ({(time.time() - t0) / 60:.1f} dk)", flush=True)
            q = {n: qlike(np.exp(y), v) for n, v in sev.items()}
            mse = {n: (y - f) ** 2 for n, f in f_log.items()}
            for parca, r in test_parcalari(Y.index, R["test"], kriz_etiketi(anahtar, h)).items():
                if r.sum() == 0:
                    continue
                for n in ("M2U", "iT", "iT-oz"):
                    s = {"girdi": girdi, "h": h, "model": n, "parca": parca, "hafta": int(r.sum())}
                    for kisa, t_ad in (("M2", "M2"), ("M2U", "M2U"), ("oz", "iT-oz")):
                        if n == t_ad or (kisa == "oz" and n != "iT"):
                            continue
                        s[f"oran_{kisa}"] = q[n][r].mean() / q[t_ad][r].mean()
                        s[f"p_{kisa}"] = dm_p(q[t_ad][r], q[n][r], lag)
                        s[f"mse_oran_{kisa}"] = mse[n][r].mean() / mse[t_ad][r].mean()
                        s[f"mse_p_{kisa}"] = dm_p(mse[t_ad][r], mse[n][r], lag)
                    sat.append(s)
            pd.DataFrame(sat).to_csv(OUT / "4_transformer.csv", index=False, float_format="%.5f")
    t = pd.DataFrame(sat)
    pd.set_option("display.width", 220)
    print(t[t.parca == "tum"].round(4).to_string(index=False))
    print(f"Bitti: {(time.time() - t0) / 60:.1f} dk")
