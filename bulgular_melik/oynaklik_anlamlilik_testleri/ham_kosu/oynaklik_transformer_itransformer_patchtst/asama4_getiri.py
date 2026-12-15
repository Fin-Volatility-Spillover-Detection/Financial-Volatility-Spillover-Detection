"""Aşama 4: getiri yan denemesi. iT ve PatchTST, haftalık FF3 getiri artıkları, 49 sektör, h = 1, tek başına.

Hedef: t+1 haftasının artığı (%); girdi: son L haftanın artıkları (eğitimden ölçeklenmiş). Satır, hedef haftasının
tarihine göre bölüme atanır. Erken durdurma doğrulama MSE'si. Izgara: L ∈ {13, 26}, d = 32, 1 katman; 3 tohum.
Ölçüler (Zero'ya göre, ekibin ölçüsü): R² = 1 − SSE / Σy², yön isabeti.
Kullanım: python asama4_getiri.py [--threads 4]
"""

import sys

import numpy as np
import pandas as pd
import torch

from egitim import HERE, egit
from sektorgraf.config import load_config
from sektorgraf.data.splits import load_processed

OUT = HERE / "out"

if __name__ == "__main__":
    th = int(sys.argv[sys.argv.index("--threads") + 1]) if "--threads" in sys.argv else 8
    torch.set_num_threads(th)
    cfg = load_config()
    S = cfg["split"]
    from sektorgraf.data.aggregate import compound
    from sektorgraf.data.io import load_aligned
    r = compound(load_aligned(cfg)[0].loc["1970-07-01":], "haftalik").loc[:"2026-09-29"].dropna()  # HAM
    S = dict(S)
    S["train"] = ["1970-07-01", S["train"][1]]
    X = r.to_numpy()
    y = np.vstack([X[1:], np.full((1, X.shape[1]), np.nan)])  # satır t → t+1 hedefi
    hedef_tarih = r.index.to_series().shift(-1)
    ok = ~np.isnan(y).any(1)

    def m(a, b):
        return (ok & (hedef_tarih >= a) & (hedef_tarih <= b)).to_numpy()

    R = {p: m(*S[p]) for p in ("train", "val", "test")}
    tr = R["train"]
    Zs = (X - X[tr].mean(0)) / X[tr].std(0)
    y = np.nan_to_num(y)
    v = {"Zs": Zs, "y": y, "R": R, "mu_y": y[tr].mean(0), "sd_y": y[tr].std(0), "isimler": list(r.columns)}
    res = []
    for tur in ("iT", "PatchTST"):
        best = min(((egit(v, tur, "tek", L, 32, 1, 0, olcut="mse")["val_qlike"], L) for L in (13, 26)))
        L = best[1]
        f = np.mean([egit(v, tur, "tek", L, 32, 1, s, olcut="mse")["f"] for s in range(3)], axis=0)
        for p in ("val", "test"):
            yy, ff = y[R[p]], f[R[p]]
            res.append({"model": tur, "L": L, "bolum": p, "R2_vs_zero": 1 - ((yy - ff) ** 2).sum() / (yy ** 2).sum(),
                        "yon_isabeti": float((np.sign(ff) == np.sign(yy)).mean())})
        print(f"  {tur} L={L} bitti", flush=True)
    t = pd.DataFrame(res)
    t.to_csv(OUT / "asama4_getiri.csv", index=False, float_format="%.5f")
    print(t.round(4).to_string(index=False))
