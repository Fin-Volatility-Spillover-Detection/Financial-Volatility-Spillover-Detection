"""Ek kontrol (SONRADAN): ham veride ortak faktörsüz GHAR grafları M2'yi p < 0,05 ile geçen satırlar verdi.
Bu sürümün karıştırılmış graf plasebosu koşulmamıştı; ayrıca grafsız "eşit ağırlık" sürümüyle karşılaştırılır.
Önce `6_ham_kosu.py` çalışmış olmalı."""

import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "ham_kosu" / "oynaklik_graf_har_ghar_gnnhar_qlike"))
import asama2_ghar as G  # noqa: E402

PLASEBO = 200
SATIRLAR = [("12grup", 1, "kor"), ("12grup", 1, "glasso"), ("12grup", 4, "kor"), ("49sektor", 4, "kor")]

rng = np.random.default_rng(0)
out = []
for panel, h, g in SATIRLAR:
    Y = G.PANELS[panel]
    R, tg = G.rows(Y, h)
    y = np.nan_to_num(tg.to_numpy())
    own, com = G.own_feats(Y), G.common_feats()
    lags = [np.nan_to_num(L.to_numpy()) for L in G.har(Y)]
    W = G.norm_rows(pd.read_csv(G.GRAF / f"{g}_{panel}.csv", index_col=0).to_numpy())
    N = y.shape[1]

    def fit(Wn):
        feats = [np.column_stack([o, q]) for o, q in zip(own, G.graph_feats(lags, Wn))]
        return G.fit_model(feats, y, R["train"], "qlike")[1]

    m2 = G.fit_model([np.column_stack([o, com]) for o in own], y, R["train"], "qlike")[1]
    gercek = fit(W)
    esit = fit(G.norm_rows(1.0 - np.eye(N)))
    sahte = [fit(W[np.ix_(p, p)]) for p in (rng.permutation(N) for _ in range(PLASEBO))]
    for part in ("val", "test"):
        L = lambda lv: G.evaluate(lv, y, R[part])  # noqa: E731
        lag = 4 if h == 1 else 8
        k = 1 - L(gercek).mean() / L(m2).mean()
        pl = np.array([1 - L(s).mean() / L(m2).mean() for s in sahte])
        out.append({"panel": panel, "h": h, "graf": g, "bolum": part, "kazanc_M2_%": 100 * k,
                    "p_vs_M2": G.dm(L(m2).mean(1), L(gercek).mean(1), lags=lag)[1],
                    "plasebo_ort_%": 100 * pl.mean(), "plasebo_p": ((pl >= k).sum() + 1) / (PLASEBO + 1),
                    "esit_agirlik_%": 100 * (1 - L(esit).mean() / L(m2).mean()),
                    "p_vs_esit": G.dm(L(esit).mean(1), L(gercek).mean(1), lags=lag)[1]})

t = pd.DataFrame(out)
t.to_csv(HERE / "out" / "12_ortaksiz_graf.csv", index=False, float_format="%.5f")
pd.set_option("display.width", 220)
print(t.round(4).to_string(index=False))
