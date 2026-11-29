"""Ortak yardımcılar: şoklar (VAR artıkları), rejimler, ayrım, kısmi korelasyon, DirectLiNGAM, Rigobon, DM.

Plan: bulgular_melik/10_plan_ayni_hafta_yayilma.md
"""

import importlib.util
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import linalg, stats
from scipy.optimize import linear_sum_assignment
from sklearn.linear_model import LassoLarsIC, LinearRegression

HERE = Path(__file__).resolve().parent
ROOT_B = HERE.parent
_spec = importlib.util.spec_from_file_location("gdy", ROOT_B / "oynaklik_yayilmasi_neural_granger_var_dy" / "group_dy.py")
gdy = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gdy)

S = gdy.S
OUT = HERE / "out"
OUT.mkdir(exist_ok=True)
PIYASA = "Piyasa (MKT)"


def panel(name, with_mkt=True):
    Y = {"12grup": gdy.Y12, "49sektor": gdy.Y49}[name].copy()
    if with_mkt:
        Y[PIYASA] = gdy.MKT
    return Y


def masks(idx):
    def m(a, b):
        return np.asarray((idx >= a) & (idx <= b))

    return {"train": m(*S["train"]), "val": m(*S["val"]), "test": m(*S["test"]),
            "yari1": m(S["train"][0], "1998-12-31"), "yari2": m("1999-01-01", S["train"][1]),
            "sonra": m(S["val"][0], S["test"][1])}


def var_shocks(Y: pd.DataFrame, pmax=4):
    """VAR(p): p BIC ile (≤ pmax), katsayılar yalnızca eğitimden. Bütün haftaların şokları sabit katsayılarla.
    Şoklar eğitim standart sapmasıyla ölçeklenir. İlk p hafta düşer."""
    X = Y.to_numpy()
    M = masks(Y.index)
    tr = np.where(M["train"])[0]
    Xtr = X[tr[0]: tr[-1] + 1]
    p = gdy.bic_order(Xtr, pmax=pmax)
    T, N = X.shape
    Z = np.column_stack([np.ones(T - p)] + [X[p - l - 1: T - l - 1] for l in range(p)])
    Yt = X[p:]
    ztr = M["train"][p:]
    B = np.linalg.lstsq(Z[ztr], Yt[ztr], rcond=None)[0]
    U = Yt - Z @ B
    U = U / U[ztr].std(0)
    return pd.DataFrame(U, Y.index[p:], Y.columns), p


def m2_shocks(Y: pd.DataFrame):
    """Sağlamlık: 'HAR + ortak oynaklık' (M2) artıkları, katsayılar eğitimden, h = 1."""
    own = gdy.har(Y)
    com = list(gdy.har(gdy.COMMON)) + list(gdy.har(gdy.MKT))
    out = {}
    for c in Y.columns:
        F = pd.concat([o[c] for o in own] + com, axis=1)
        F.columns = range(F.shape[1])
        y = Y[c].shift(-1)
        ok = F.notna().all(1) & y.notna()
        M = masks(Y.index)
        fit = ok & M["train"]
        lr = LinearRegression().fit(F[fit], y[fit])
        r = (y - lr.predict(F.fillna(0)))[ok]
        out[c] = r
    U = pd.DataFrame(out)
    M = masks(U.index)
    return U / U[M["train"]].std(0)


def regimes(idx):
    d = pd.read_csv(ROOT_B / "oynaklik_ads_rejim_dy_neural_granger/out/haftalik_ads_rejim.csv",
                    parse_dates=["Date"], index_col="Date")
    ads = d["kotu_ana (ADS ≤ −1)"].reindex(idx)
    assert ads.notna().all()
    mk = gdy.MKT.shift(1).reindex(idx)
    thr = mk[masks(idx)["train"]].quantile(0.75)
    return {"ADS ≤ −1": ads.to_numpy().astype(bool), "oynaklık (MKT_{t−1} > %75)": (mk > thr).to_numpy()}


# ------------------------------------------------------------------ kısmi korelasyon
def partial_corr(U):
    P = np.linalg.inv(np.cov(U.T))
    d = np.sqrt(np.diag(P))
    R = -P / np.outer(d, d)
    np.fill_diagonal(R, 1)
    return R


def pc_pvalues(R, T):
    N = len(R)
    z = np.arctanh(np.clip(R, -0.999999, 0.999999)) * np.sqrt(T - (N - 2) - 3)
    return 2 * (1 - stats.norm.cdf(np.abs(z)))


def bh(pv, q=0.05):
    p = np.asarray(pv)
    n = len(p)
    o = np.argsort(p)
    th = q * np.arange(1, n + 1) / n
    ok = p[o] <= th
    k = np.max(np.where(ok)[0]) + 1 if ok.any() else 0
    rej = np.zeros(n, bool)
    rej[o[:k]] = True
    return rej


def offdiag(A):
    return A[np.triu_indices(len(A), 1)]


# ------------------------------------------------------------------ DirectLiNGAM (Shimizu ve ark. 2011)
def _entropy(u):
    k1, k2, gamma = 79.047, 7.4129, 0.37457
    return (1 + np.log(2 * np.pi)) / 2 - k1 * (np.mean(np.log(np.cosh(u))) - gamma) ** 2 \
        - k2 * (np.mean(u * np.exp(-(u ** 2) / 2))) ** 2


def _resid(xi, xj):
    return xi - (np.cov(xi, xj, bias=True)[0, 1] / np.var(xj)) * xj


def causal_order(X):
    X = X.copy()
    U = list(range(X.shape[1]))
    K = []
    while len(U) > 1:
        Xs = (X[:, U] - X[:, U].mean(0)) / X[:, U].std(0)
        H = np.array([_entropy(Xs[:, a]) for a in range(len(U))])
        M = np.zeros(len(U))
        for a in range(len(U)):
            for b in range(len(U)):
                if a == b:
                    continue
                xi, xj = Xs[:, a], Xs[:, b]
                ri, rj = _resid(xi, xj), _resid(xj, xi)
                d = (H[b] + _entropy(ri / ri.std())) - (H[a] + _entropy(rj / rj.std()))
                M[a] += min(0.0, d) ** 2
        m = U[int(np.argmin(M))]
        K.append(m)
        U.remove(m)
        for j in U:
            X[:, j] = _resid(X[:, j], X[:, m])
    K.append(U[0])
    return K


def lingam_B(X, order=None):
    """B[i, j]: j'nin i üzerindeki aynı hafta etkisi (j nedensel sırada i'den önce). Uyarlamalı Lasso (BIC)."""
    order = order or causal_order(X)
    N = X.shape[1]
    B = np.zeros((N, N))
    for k in range(1, N):
        i, pred = order[k], order[:k]
        Xp, y = X[:, pred], X[:, i]
        w = np.abs(LinearRegression().fit(Xp, y).coef_)
        m = LassoLarsIC(criterion="bic").fit(Xp * w, y)
        B[i, pred] = m.coef_ * w
    return B, order


def block_boot(T, block, rng):
    n = int(np.ceil(T / block))
    st = rng.integers(0, T - block + 1, n)
    return np.concatenate([np.arange(s, s + block) for s in st])[:T]


# ------------------------------------------------------------------ Rigobon (değişen varyansla tanımlama)
def rigobon_B(U, bad):
    """Σ_sakin = B Bᵀ, Σ_kötü = B Λ Bᵀ. Sütunlar Macar algoritmasıyla değişkenlere eşlenir, köşegen 1.
    B̂[i, j]: j'nin şokunun i üzerindeki aynı hafta etkisi (j'nin kendi etkisi 1)."""
    S1, S2 = np.cov(U[~bad].T), np.cov(U[bad].T)
    lam, V = linalg.eigh(S2, S1)  # Vᵀ S1 V = I, Vᵀ S2 V = Λ
    B = np.linalg.inv(V).T
    C = np.abs(B) / np.abs(B).max(0, keepdims=True)
    r, c = linear_sum_assignment(-C)  # değişken r ↔ şok c
    Bp = B[:, c[np.argsort(r)]]
    Bp = Bp / np.diag(Bp)[None, :]
    return Bp, lam


# ------------------------------------------------------------------ DM
def dm(la, lb, lags=4):
    """Tek yönlü DM: B, A'dan iyi mi? d = L_A − L_B. Newey–West."""
    d = la - lb
    T = len(d)
    dc = d - d.mean()
    v = dc @ dc / T
    for L in range(1, lags + 1):
        v += 2 * (1 - L / (lags + 1)) * (dc[L:] @ dc[:-L]) / T
    st = d.mean() / np.sqrt(v / T)
    return float(st), float(1 - stats.t.cdf(st, T - 1))
