"""S3 ve S5: ham getiri, CAPM ve FF3 artıklarında diğer sektörler tahmine katkı sağlıyor mu?

Bütün doğrusal modeller log hedefte en küçük kareler; ölçü QLIKE; Lasso cezası yalnız doğrulamada seçilir.
Çıktı: out/2_girdi_turu.csv (model × girdi × sıklık × ufuk × test parçası)
"""

import numpy as np
import pandas as pd
from sklearn.linear_model import Lasso

from yardimci import (GIRDILER, OUT, REPO, bh, cw_p, dm_p, fit_hepsi, har, kendi, kriz_etiketi, ortak_ozellik, panel,
                      pencereler, qlike, satirlar, test_parcalari)

ALFALAR = (3e-4, 1e-3, 3e-3, 0.01, 0.03, 0.1)
N_PLASEBO = 50


def satir_normalle(W):
    s = W.sum(1, keepdims=True)
    return np.divide(W, s, out=np.zeros_like(W), where=s > 0)


def graf_korelasyon(X, k=5):
    C = np.corrcoef(X.T)
    np.fill_diagonal(C, -np.inf)
    W = np.zeros_like(C)
    for i in range(len(C)):
        j = np.argsort(C[i])[-k:]
        W[i, j] = np.maximum(C[i, j], 0)
    return satir_normalle(W)


def dy_tablosu(X, H=10):
    """VAR(1) + genelleştirilmiş varyans ayrıştırması. Satır i: i'nin hata varyansında j'nin payı."""
    Z = np.column_stack([np.ones(len(X) - 1), X[:-1]])
    B = np.linalg.lstsq(Z, X[1:], rcond=None)[0]
    U = X[1:] - Z @ B
    S = U.T @ U / len(U)
    A = B[1:].T
    Phi = [np.eye(len(S))]
    for _ in range(H - 1):
        Phi.append(A @ Phi[-1])
    pay = sum((P @ S) ** 2 for P in Phi) / np.diag(S)
    payda = sum(np.einsum("ij,jk,ik->i", P, S, P) for P in Phi)
    T = pay / payda[:, None]
    return T / T.sum(1, keepdims=True)


def graf_feats(lags, W):
    G = [L @ W.T for L in lags]
    return [np.column_stack([g[:, i] for g in G]) for i in range(W.shape[0])]


def lasso_ekle(base, y, R, l1, l4):
    """Taban tahminin artığına diğer sektörlerin gecikmeleri (Lasso). Sabit eklenmez, kalibrasyon korunur."""
    f0, _ = fit_hepsi(base, y, R["train"])
    N, tr = y.shape[1], R["train"]
    Xs = []
    for i in range(N):
        o = np.arange(N) != i
        X = np.column_stack([l1[:, o], l4[:, o]])
        Xs.append(np.asfortranarray((X - X[tr].mean(0)) / (X[tr].std(0) + 1e-12)))
    en = None
    for a in ALFALAR:
        f = f0.copy()
        for i in range(N):
            r = y[tr, i] - f0[tr, i]
            f[:, i] += Xs[i] @ Lasso(alpha=a, max_iter=20000, fit_intercept=False).fit(Xs[i][tr], r - r.mean()).coef_
        s2 = (y - f)[tr].var(axis=0)
        v = qlike(np.exp(y[R["val"]]), np.exp(f + s2 / 2)[R["val"]]).mean()
        if en is None or v < en[0]:
            en = (v, a, f, s2)
    return en[2], en[3], en[1]


def calistir(girdi, siklik, h):
    rng = np.random.default_rng(0)
    Y, MKT, anahtar = panel(girdi, siklik)
    R, y = satirlar(Y, h, siklik)
    tr = R["train"]
    own, uzun = kendi(Y, siklik), kendi(Y, siklik, uzun=True)
    com = ortak_ozellik(Y, MKT, siklik)
    lags = [np.nan_to_num(L.to_numpy()) for L in har(Y, pencereler(siklik))]
    b1 = own
    b2 = [np.column_stack([o, com]) for o in own]
    M = {}  # ad -> (f, s2)

    def ekle(ad, feats):
        M[ad] = fit_hepsi(feats, y, tr)

    ekle("M1 HAR", b1)
    ekle("M1U uzun HAR", uzun)
    ekle("M2 HAR+ortak", b2)
    ekle("M2U uzun HAR+ortak", [np.column_stack([u, com]) for u in uzun])
    alfa = {}
    for ad, base in (("M1+Lasso(diger sektorler)", b1), ("M2+Lasso(diger sektorler)", b2)):
        f, s2, alfa[ad] = lasso_ekle(base, y, R, lags[0], lags[1])
        M[ad] = (f, s2)
    egitim = Y.to_numpy()[tr]
    W = {"kor": graf_korelasyon(egitim), "dy": dy_tablosu(egitim) * (1 - np.eye(49)),
         "tam": np.ones((49, 49)) - np.eye(49)}
    W = {k: satir_normalle(v) for k, v in W.items()}
    for g, w in W.items():
        gf = graf_feats(lags, w)
        for on, base in (("M1", b1), ("M2", b2)):
            ekle(f"{on}+graf_{g}", [np.column_stack([b, q]) for b, q in zip(base, gf)])
    if siklik == "haftalik":
        ads = pd.read_csv(REPO / "data/raw/ads_index_gunluk.csv", parse_dates=[0], index_col=0).iloc[:, 0]
        a = ads.reindex(Y.index, method="ffill")
        A = np.nan_to_num(np.column_stack([a, a.rolling(4).mean()]))
        ekle("M2+ADS (look-ahead var)", [np.column_stack([b, A]) for b in b2])

    seviye = {ad: np.exp(f + s2 / 2) for ad, (f, s2) in M.items()}
    q = {ad: qlike(np.exp(y), v) for ad, v in seviye.items()}
    mse = {ad: (y - f) ** 2 for ad, (f, _) in M.items()}  # log ölçekte hata; uç haftalara daha az duyarlı
    lag = 4 if h == 1 else 8

    plas = {}
    for g in ("kor", "dy"):
        for on, base in (("M1", b1), ("M2", b2)):
            ad = f"{on}+graf_{g}"
            gercek = q[ad][R["test"]].mean()
            sahte = []
            for _ in range(N_PLASEBO):
                P = rng.permutation(49)
                gf = graf_feats(lags, W[g][np.ix_(P, P)])
                f, s2 = fit_hepsi([np.column_stack([b, x]) for b, x in zip(base, gf)], y, tr)
                sahte.append(qlike(np.exp(y), np.exp(f + s2 / 2))[R["test"]].mean())
            sahte = np.array(sahte)
            plas[ad] = ((sahte <= gercek).sum() + 1) / (N_PLASEBO + 1)

    parcalar = test_parcalari(Y.index, R["test"], kriz_etiketi(anahtar, h))
    sat = []
    for ad in M:
        for parca, r in parcalar.items():
            if r.sum() == 0:
                continue
            s = {"girdi": girdi, "siklik": siklik, "h": h, "model": ad, "parca": parca, "hafta": int(r.sum()),
                 "QLIKE": q[ad][r].mean(), "alfa": alfa.get(ad), "plasebo_p": plas.get(ad) if parca == "tum" else None}
            for kisa, taban in (("M1", "M1 HAR"), ("M2", "M2 HAR+ortak"), ("M2U", "M2U uzun HAR+ortak")):
                if ad != taban:
                    s[f"oran_{kisa}"] = q[ad][r].mean() / q[taban][r].mean()
                    s[f"p_{kisa}"] = dm_p(q[taban][r], q[ad][r], lag)
                    s[f"mse_oran_{kisa}"] = mse[ad][r].mean() / mse[taban][r].mean()
                    s[f"mse_p_{kisa}"] = dm_p(mse[taban][r], mse[ad][r], lag)
            icice = ad.startswith("M2+") and "Lasso" not in ad
            if icice or ad.startswith("M2+Lasso"):
                s["cw_p_M2"] = cw_p(y[r], M["M2 HAR+ortak"][0][r], M[ad][0][r], lag)
            sat.append(s)
    return sat


if __name__ == "__main__":
    sat = []
    for siklik, h in (("haftalik", 1), ("haftalik", 4), ("2haftalik", 1)):
        for girdi in GIRDILER:
            sat += calistir(girdi, siklik, h)
            print("bitti", girdi, siklik, h, flush=True)
    t = pd.DataFrame(sat)
    for _, g in t.groupby("parca"):
        for k in ("M1", "M2", "M2U"):
            t.loc[g.index, f"q_{k}"] = bh(g[f"p_{k}"])
            t.loc[g.index, f"mse_q_{k}"] = bh(g[f"mse_p_{k}"])
    t.to_csv(OUT / "2_girdi_turu.csv", index=False, float_format="%.5f")
    pd.set_option("display.width", 220)
    g = t[t.parca == "tum"]
    for (s, h), x in g.groupby(["siklik", "h"], sort=False):
        print(f"\n== {s} h={h} (test tümü)")
        print(x[["girdi", "model", "oran_M1", "p_M1", "oran_M2", "p_M2", "mse_oran_M2", "mse_p_M2", "mse_q_M2", "cw_p_M2", "plasebo_p"]]
              .round(4).to_string(index=False))
