"""Aşama 0: önceki modellerin (oynaklik_yayilmasi_neural_granger_var_dy) tahminlerini QLIKE ile yeniden değerlendirir.

Önceki modeller log RV'de MSE ile eğitildi. Seviye tahmini: exp(f + s²/2), s² = her düğüm için o modelin
DOĞRULAMA dönemindeki log hata varyansı (eğitim dönemi tahminleri kayıtlı değil; doğrulama ayar dönemi olduğu
için kullanılabilir). Test tek sefer.
"""

import json

import numpy as np
import pandas as pd

from ortak import HERE, PANELS, PREV, dm, level_from_log, qlike

OUT = HERE / "out"
OUT.mkdir(exist_ok=True)
MODELS = {"M0": "eğitim ortalaması", "M1": "HAR", "M2": "HAR + ortak", "M4": "Lasso-VAR",
          "N2": "sinir ağı (kendi + ortak)", "NG": "Neural Granger"}
rows, summary = [], {}
for panel, Y in PANELS.items():
    P = {p: {m: pd.read_csv(PREV / "out" / f"ng_{panel}" / f"tahmin_{m}_{p}.csv", index_col=0, parse_dates=True)
             for m in MODELS} for p in ("val", "test")}
    act = {p: Y.loc[P[p]["M2"].index].to_numpy() for p in P}
    s2 = {m: np.var(P["val"][m].to_numpy() - act["val"], axis=0) for m in MODELS}
    L = {}
    for p in ("val", "test"):
        for m in MODELS:
            f = P[p][m].to_numpy()
            L[(p, m)] = qlike(np.exp(act[p]), level_from_log(f, s2[m]))  # hafta × düğüm
    for p in ("val", "test"):
        base2, base1 = L[(p, "M2")].mean(), L[(p, "M1")].mean()
        for m, name in MODELS.items():
            q = L[(p, m)].mean()
            mse = float(np.mean((P[p][m].to_numpy() - act[p]) ** 2))
            st, pv = dm(L[(p, "M2")].mean(1), L[(p, m)].mean(1)) if m != "M2" else (np.nan, np.nan)
            rows.append({"panel": panel, "bolum": p, "model": m, "ad": name, "QLIKE": q,
                         "QLIKE_oran_M2": q / base2, "QLIKE_oran_M1": q / base1, "MSE_log": mse,
                         "DM_vs_M2": st, "p_vs_M2": pv})
tab = pd.DataFrame(rows)
tab.to_csv(OUT / "asama0_qlike.csv", index=False, float_format="%.5f")
for (panel, p), g in tab.groupby(["panel", "bolum"], sort=False):
    print(f"\n[{panel} · {p}]  QLIKE oranı < 1 = daha iyi; DM: tek yönlü, model M2'den iyi mi")
    print(g[["model", "ad", "QLIKE", "QLIKE_oran_M1", "QLIKE_oran_M2", "MSE_log", "DM_vs_M2", "p_vs_M2"]]
          .round(4).to_string(index=False))
