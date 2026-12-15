"""FF3'te görülen "dikkat açık, dikkat kapalıdan iyi" farkının zaman kaydırma plasebosu (49 sektör).

Plasebo: her token kendi serisini gerçek, diğer token'ların anahtar/değerlerini en az 104 hafta kaydırılmış alır
(asama2_plasebo.py ile aynı). 3 ayrı kaydırma çekilişi × 5 tohum. Gerçek model, plasebodan iyiyse fark
diğer sektörlerin EŞ ZAMANLI bilgisinden geliyor demektir.
Çıktı: out/4b_plasebo.csv
"""

import importlib.util

import numpy as np
import pandas as pd

from yardimci import HERE, OUT, dm_p, kriz_etiketi, qlike, test_parcalari

_spec = importlib.util.spec_from_file_location("tr4", HERE / "4_transformer_girdi.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

if __name__ == "__main__":
    rng = np.random.default_rng(1)
    sat = []
    for h in (1, 4):
        Y, anahtar, veri, _ = m.hazirla("ff3", h)
        y, R = veri["y"], veri["R"]
        T, n_tok = veri["Zs"].shape
        lag = 4 if h == 1 else 8
        parcalar = test_parcalari(Y.index, R["test"], kriz_etiketi(anahtar, h))
        L, d, katman = m.AYAR[f"49sektor_h{h}"]["iT|M2"]

        def kos(tur, kaydirma=None):
            L_, d_, k_ = m.AYAR[f"49sektor_h{h}"][f"{tur}|M2"]
            koş = [m.egit(veri, tur, "M2", L_, d_, k_, t, kaydirma=kaydirma) for t in range(5)]
            return qlike(np.exp(y), np.mean([k["seviye"] for k in koş], axis=0))

        gercek, oz = kos("iT"), kos("iT-oz")
        sahte = []
        for i in range(3):
            sahte.append(kos("iT", rng.integers(104, T - 104, size=n_tok)))
            print(f"  h={h} plasebo {i + 1}/3", flush=True)
        for parca in ("tum", "normal", "kriz"):
            r = parcalar[parca]
            ort = np.mean([s[r] for s in sahte], axis=0)
            sat.append({"h": h, "parca": parca, "iT_bolu_oz": gercek[r].mean() / oz[r].mean(),
                        "p_vs_oz": dm_p(oz[r], gercek[r], lag),
                        "iT_bolu_plasebo": gercek[r].mean() / ort.mean(), "p_vs_plasebo": dm_p(ort, gercek[r], lag),
                        "plasebo_bolu_oz_min": min(s[r].mean() / oz[r].mean() for s in sahte),
                        "plasebo_bolu_oz_max": max(s[r].mean() / oz[r].mean() for s in sahte)})
        pd.DataFrame(sat).to_csv(OUT / "4b_plasebo.csv", index=False, float_format="%.5f")
    print(pd.DataFrame(sat).round(4).to_string(index=False))
