"""Aşama 2: zaman kaydırma plasebosu. iT, M2 üstüne, h = 1, seçilen ayar, tohum 0.

Plasebo modelinde token i kendi bilgisini gerçek seriden, diğer token'ların anahtar/değerlerini zamanda dairesel
kaydırılmış serilerden alır (her token için rastgele ≥ 104 hafta). Aynı kapasite, senkronu bozulmuş bilgi. 10 tekrar.
Kullanım: python asama2_plasebo.py [panel ...] [--threads 4]
"""

import json
import sys

import numpy as np
import pandas as pd
import torch

from egitim import HERE, egit, hazirla
from ortak import qlike

OUT = HERE / "out"

if __name__ == "__main__":
    th = int(sys.argv[sys.argv.index("--threads") + 1]) if "--threads" in sys.argv else 8
    torch.set_num_threads(th)
    paneller = [a for a in sys.argv[1:] if a in ("12grup", "49sektor")] or ["12grup", "49sektor"]
    rng = np.random.default_rng(0)
    res = []
    for panel in paneller:
        L, d, k = json.loads((OUT / f"secilen_ayarlar_{panel}_h1.json").read_text())["iT|M2"]
        v = hazirla(panel, 1)
        y, R = v["y"], v["R"]
        T, n_tok = v["Zs"].shape
        m2 = {p: qlike(np.exp(y[R[p]]), v["M2"]["seviye"][R[p]]).mean() for p in ("val", "test")}
        gercek = egit(v, "iT", "M2", L, d, k, 0)["seviye"]
        rg = {p: 1 - qlike(np.exp(y[R[p]]), gercek[R[p]]).mean() / m2[p] for p in m2}
        pg = {"val": [], "test": []}
        for i in range(10):
            kay = rng.integers(104, T - 104, size=n_tok)
            s = egit(v, "iT", "M2", L, d, k, 0, kaydirma=kay)["seviye"]
            for p in pg:
                pg[p].append(1 - qlike(np.exp(y[R[p]]), s[R[p]]).mean() / m2[p])
            print(f"  [{panel}] plasebo {i + 1}/10", flush=True)
        for p in pg:
            a = np.array(pg[p])
            res.append({"panel": panel, "bolum": p, "L": L, "d": d, "katman": k, "gercek_kazanc_tohum0": rg[p],
                        "plasebo_ort": a.mean(), "plasebo_95": np.quantile(a, .95),
                        "plasebo_p": ((a >= rg[p]).sum() + 1) / (len(a) + 1)})
    t = pd.DataFrame(res)
    eski = OUT / "asama2_plasebo.csv"
    if eski.exists():
        t = pd.concat([pd.read_csv(eski).query("panel not in @paneller"), t])
    t.to_csv(eski, index=False, float_format="%.5f")
    print(t.round(4).to_string(index=False))
