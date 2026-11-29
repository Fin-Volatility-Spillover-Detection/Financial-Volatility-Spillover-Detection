"""Aşama 4 / S6: test haftalarında sakin ve çalkantılı dönem değerlendirmesi.

Çalkantılı = test haftalarında gerçekleşen ortak oynaklığın (hedef haftanın düğüm ortalaması log RV) en yüksek %10'u.
Bu etiket SONRADAN bilinir; yalnızca değerlendirme için kullanılır (modele girmez).
Ayrıca: o gün bilinen ADS ≤ −1 (tahmin haftası t), önceki ADS klasöründen.
Kullanılan tahminler: Aşama 2 (GHAR) ve Aşama 3 (GNNHAR) npz dosyaları, h = 1.
"""

import numpy as np
import pandas as pd

from ortak import HERE, PANELS, dm, qlike

OUT = HERE / "out"
ADS = HERE.parent / "oynaklik_ads_rejim_dy_neural_granger" / "out" / "haftalik_ads_rejim.csv"
ads = pd.read_csv(ADS, index_col=0, parse_dates=True)
rows = []
for panel, Y in PANELS.items():
    for loss in ("mse", "qlike"):
        g = np.load(OUT / f"gnnhar_tahmin_{panel}_h1_{loss}.npz")
        a = np.load(OUT / f"ghar_tahmin_{panel}_h1.npz")
        y, te = g["y"], g["rows_test"]
        models = {k: g[k] for k in g.files if not k.startswith("rows_") and k != "y" and ("seçilen" in k or "ortaksız" in k or k in ("M1", "M2"))}
        for k in ("GHAR-kor", "GHAR-glasso", "GHAR-dy_4", "GHAR-dy_ortak"):
            models[k] = a[f"{loss}|{k}"]
        idx = np.where(te)[0]
        common = y[idx].mean(1)
        turb = common >= np.quantile(common, 0.9)
        ads_rt = (ads["ADS_gercek_zamanli"].reindex(Y.index).to_numpy()[idx] <= -1)
        L = {k: qlike(np.exp(y[idx]), v[idx]) for k, v in models.items()}
        for reg, m in (("bütün test", np.ones(len(idx), bool)), ("sakin (%90)", ~turb), ("çalkantılı (%10)", turb),
                       ("ADS ≤ −1 (o gün bilinen)", ads_rt)):
            if m.sum() < 5:
                continue
            for k in models:
                st, pv = dm(L["M2"][m].mean(1), L[k][m].mean(1)) if k != "M2" else (np.nan, np.nan)
                rows.append({"panel": panel, "kayip": loss, "rejim": reg, "hafta": int(m.sum()), "model": k,
                             "oran_M2": L[k][m].mean() / L["M2"][m].mean(), "oran_M1": L[k][m].mean() / L["M1"][m].mean(),
                             "p_vs_M2": pv})
tab = pd.DataFrame(rows)
tab.to_csv(OUT / "asama4_rejim.csv", index=False, float_format="%.5f")
pd.set_option("display.width", 220)
for (panel, loss), g in tab.groupby(["panel", "kayip"], sort=False):
    print(f"\n[{panel} · {loss}] QLIKE oranı M2'ye göre (<1 daha iyi)")
    print(g.pivot_table(index="model", columns="rejim", values="oran_M2", sort=False).round(4).to_string())
