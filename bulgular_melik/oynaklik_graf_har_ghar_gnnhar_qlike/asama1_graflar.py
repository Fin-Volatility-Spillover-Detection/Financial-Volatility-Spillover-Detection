"""Aşama 1: graflar (yalnızca eğitim dönemi 1985–2012, bir kez) ve iki yarı arasında kararlılık.

kor      : |Pearson korelasyonu| (log RV), köşegen 0                       — Makale 1 (korelasyon grafı)
glasso   : Graphical Lasso (ceza eğitim içi çapraz doğrulamayla), kenar 0/1 — Makale 2
dy_H     : DY net ikili yayılma, W[i, j] = max(θ̃_ij − θ̃_ji, 0) (j → i), VAR(p) p BIC ile ≤ 4, H ∈ {1, 4, 10}
dy_ortak : dy_4, ortak faktör (eğitimden 1. temel bileşen) çıkarılmış seride
Kaydedilen matrisler HAM ağırlıklardır (satır: etkilenen i, sütun: etkileyen j); normalizasyon modelde yapılır.
"""

import numpy as np
import pandas as pd
from scipy import stats
from sklearn.covariance import GraphicalLassoCV

from ortak import HERE, PANELS, S, gdy

OUT = HERE / "out" / "graflar"
OUT.mkdir(parents=True, exist_ok=True)


def kor(X):
    C = np.abs(np.corrcoef(X.T))
    np.fill_diagonal(C, 0)
    return C


def glasso(X):
    Z = (X - X.mean(0)) / X.std(0)
    m = GraphicalLassoCV(cv=5, max_iter=500).fit(Z)
    A = (np.abs(m.precision_) > 1e-8).astype(float)
    np.fill_diagonal(A, 0)
    return A, m.alpha_


def dy_net(X, H, p=None):
    p = p or gdy.bic_order(X, pmax=4)
    A, Sig = gdy.var_ols(X, p)
    th = gdy.gfevd(A, Sig, H)  # satır i: i'nin varyansının j'den gelen payı
    W = np.clip(th - th.T, 0, None)
    np.fill_diagonal(W, 0)
    return W, p


def build(Y, idx, Yc):
    X = Y.loc[idx].to_numpy()
    G = {"kor": kor(X)}
    G["glasso"], alpha = glasso(X)
    p = gdy.bic_order(X, pmax=4)
    for H in (1, 4, 10):
        G[f"dy_{H}"], _ = dy_net(X, H, p)
    G["dy_ortak"], _ = dy_net(Yc.loc[idx].to_numpy(), 4)
    return G, {"glasso_alpha": float(alpha), "var_p": int(p)}


if __name__ == "__main__":
    for panel, Y in PANELS.items():
        tr = Y.loc[S["train"][0]:S["train"][1]].index
        Yc = gdy.remove_pc1(Y, tr)[0]
        G, info = build(Y, tr, Yc)
        names = list(Y.columns)
        for k, M in G.items():
            pd.DataFrame(M, names, names).to_csv(OUT / f"{k}_{panel}.csv", float_format="%.6f")
        h1 = Y.loc["1985-01-01":"1998-12-31"].index
        h2 = Y.loc["1999-01-01":"2012-12-31"].index
        G1, _ = build(Y, h1, Yc)
        G2, _ = build(Y, h2, Yc)
        off = ~np.eye(len(names), dtype=bool)
        print(f"\n[{panel}] VAR derecesi {info['var_p']}, glasso ceza {info['glasso_alpha']:.4f}")
        for k, M in G.items():
            dens = (M[off] > 0).mean()
            rho = stats.spearmanr(G1[k][off], G2[k][off])[0]
            print(f"  {k:9s} kenar yoğunluğu {dens:5.1%} · iki yarı arası Spearman {rho:+.3f}")
        net = pd.Series(G["dy_4"].sum(0) - G["dy_4"].sum(1), index=names).sort_values(ascending=False)
        print(f"  dy_4 net yayıcılar: {net.head(3).round(2).to_dict()} · net alıcılar: {net.tail(3).round(2).to_dict()}")
