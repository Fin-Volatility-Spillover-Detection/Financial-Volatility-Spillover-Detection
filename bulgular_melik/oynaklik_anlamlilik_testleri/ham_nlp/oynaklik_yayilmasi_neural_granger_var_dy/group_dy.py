"""Grup düzeyinde oynaklık yayılması + Diebold–Yılmaz tabloları (ön kontrol).

SADECE eğitim (1985–2012) ve doğrulama (2013–2018). Test dönemine dokunulmaz.
Repoya bir şey yazılmaz; çıktılar scratchpad/out/ altına.

Bölüm A — Tahmin (12 ekonomik grup, log oynaklık, haftalık):
  M0 eğitim ortalaması · M1 HAR (kendi) · M2 HAR + ortak oynaklık
  M3 VAR üstü M1 · M4 VAR üstü M2 (diğer grupların gecikmeleri, Lasso; alpha eğitim içi 2007–2012'de seçilir)
  + Diebold–Mariano, 50 plasebo kaydırması, iki yarı arasında kenar kararlılığı

Bölüm B — Diebold–Yılmaz (genelleştirilmiş varyans ayrıştırması, H = 10 hafta), eğitim dönemi:
  standart (log oynaklık seviyeleri) ve ortak faktörü ayrılmış (eğitimden tahmin edilen 1. temel bileşen çıkarılmış)
  12 grup ve 49 sektör için. Toplam bağlantılılık + iki yarı arasında ikili tablo kararlılığı.
"""

from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
from sklearn.linear_model import Lasso

from sektorgraf.config import load_config
from sektorgraf.data.aggregate import realized_variance
from sektorgraf.data.io import load_ff3
from sektorgraf.data.splits import load_processed

OUT = Path(__file__).resolve().parent / "out"
OUT.mkdir(exist_ok=True)
rng = np.random.default_rng(0)

GROUPS = {
    "Temel tüketim": ["Agric", "Food", "Soda", "Beer", "Smoke", "Hshld"],
    "Tüketim (döngüsel)": ["Toys", "Fun", "Books", "Clths", "Txtls", "PerSv", "Rtail", "Meals", "Autos"],
    "Sağlık": ["Hlth", "MedEq", "Drugs"],
    "Malzeme": ["Chems", "Rubbr", "Paper", "Boxes"],
    "Metal/madencilik": ["Steel", "Gold", "Mines"],
    "Enerji": ["Coal", "Oil"],
    "Altyapı (Util/Telcm)": ["Util", "Telcm"],
    "Sanayi": ["FabPr", "Mach", "ElcEq", "Aero", "Ships", "Guns"],
    "İnşaat": ["BldMt", "Cnstr"],
    "Teknoloji": ["Hardw", "Softw", "Chips", "LabEq", "BusSv"],
    "Taşıma/toptan": ["Trans", "Whlsl"],
    "Finans": ["Banks", "Insur", "RlEst", "Fin"],
}  # "Other" (sınıflandırılamayan) dışarıda

cfg = load_config()
S = cfg["split"]
from sektorgraf.data.io import load_aligned
_ref = load_processed(cfg, "oynaklik_rv_ff3_haftalik_1985.csv")
rv = realized_variance(load_aligned(cfg)[0].loc["1984-12-24":], "haftalik").loc[_ref.index]  # HAM
assert list(rv.columns) == list(_ref.columns) and (rv["n_gun"] == _ref["n_gun"]).all()
n_gun = rv.pop("n_gun")
rv_day = rv.div(n_gun, axis=0) * 5  # kısa hafta düzeltmesi
assert sorted(sum(GROUPS.values(), [])) == sorted(c for c in rv.columns if c != "Other")

Y49 = np.log(rv_day)
Y12 = pd.DataFrame({g: np.log(rv_day[m].mean(axis=1)) for g, m in GROUPS.items()})

ff3 = load_ff3(cfg).loc["1984-12-24":]
mrv = realized_variance(ff3[["Mkt-RF"]], "haftalik")["Mkt-RF"].reindex(Y49.index)
assert mrv.notna().all()
MKT = np.log(mrv / n_gun * 5)
COMMON = Y49.mean(axis=1)  # 49 sektörün ortalama log oynaklığı


def har(x):
    return x, x.rolling(4).mean(), x.rolling(13).mean()


def dm(la, lb, lags=4):
    """Tek yönlü DM: B, A'dan daha mı iyi? d = L_A − L_B, Newey-West."""
    d = la - lb
    T = len(d)
    dc = d - d.mean()
    v = dc @ dc / T
    for L in range(1, lags + 1):
        v += 2 * (1 - L / (lags + 1)) * (dc[L:] @ dc[:-L]) / T
    st = d.mean() / np.sqrt(v / T)
    return st, 1 - stats.t.cdf(st, T - 1)


# ============================================================ Bölüm A: tahmin
def prediction_block(Y: pd.DataFrame, label: str, n_placebo=50):
    names = list(Y.columns)
    N, T = len(names), len(Y)
    Yh, Ch, Mh = har(Y), har(COMMON), har(MKT)
    tgt = Y.shift(-1).to_numpy()
    dtgt = Y.index.to_series().shift(-1)
    ok = Yh[2].notna().all(axis=1) & Y.shift(-1).notna().all(axis=1)

    def rows(a, b):
        return (ok & (dtgt >= a) & (dtgt <= b)).to_numpy()

    tr, va = rows(*S["train"]), rows(*S["val"])
    itr, iva = rows(S["train"][0], "2006-12-31"), rows("2007-01-01", S["train"][1])
    own = [np.nan_to_num(np.column_stack([h.iloc[:, k] for h in Yh])) for k in range(N)]
    common = np.nan_to_num(np.column_stack([h.to_numpy() for h in Ch + Mh]))
    lag1, lag4 = np.nan_to_num(Yh[0].to_numpy()), np.nan_to_num(Yh[1].to_numpy())
    y = np.nan_to_num(tgt)

    def ols_pred(X, k, fit):
        X1 = np.column_stack([np.ones(T), X])
        return X1 @ np.linalg.lstsq(X1[fit], y[fit, k], rcond=None)[0]

    def base(fit, with_common):
        return np.column_stack([ols_pred(np.column_stack([own[k], common]) if with_common else own[k], k, fit)
                                for k in range(N)])

    def cross(k, shift):
        o = [j for j in range(N) if j != k]
        X = np.column_stack([lag1[:, o], lag4[:, o]])
        return np.roll(X, shift, axis=0) if shift else X

    def stage(B, fit, alpha, shift=0):
        P, A = B.copy(), np.zeros((N, N))
        r = y - B
        for k in range(N):
            X = cross(k, shift)
            mu, sd = X[fit].mean(0), X[fit].std(0) + 1e-12
            Xs = (X - mu) / sd
            m = Lasso(alpha=alpha, max_iter=20000).fit(Xs[fit], r[fit, k])
            P[:, k] = B[:, k] + m.predict(Xs)
            o = [j for j in range(N) if j != k]
            w = m.coef_ / sd
            A[k, o] = w[: N - 1] + w[N - 1:]
        return P, A

    mse = lambda P, r: float(np.mean((P[r] - tgt[r]) ** 2))
    wl = lambda P, r: ((P[r] - tgt[r]) ** 2).mean(axis=1)
    alphas = [1e-5, 1e-4, 3e-4, 1e-3, 3e-3, 0.01, 0.03, 0.1]

    def pick(with_common):
        Bi = base(itr, with_common)
        sc = {a: mse(stage(Bi, itr, a)[0], iva) for a in alphas}
        return min(sc, key=sc.get), sc

    P0 = np.tile(np.nanmean(tgt[tr], axis=0), (T, 1))
    P1, P2 = base(tr, False), base(tr, True)
    a3, _ = pick(False)
    a4, sc4 = pick(True)
    P3, _ = stage(P1, tr, a3)
    P4, A4 = stage(P2, tr, a4)

    print(f"\n{'=' * 70}\n[{label}] {N} düğüm · eğitim {tr.sum()} · doğrulama {va.sum()} hafta")
    print(f"seçilen alpha: M3 {a3}, M4 {a4}  (kenarda mı? {a4 in (alphas[0], alphas[-1])})")
    models = {"M0 ortalama": P0, "M1 HAR": P1, "M2 HAR+ortak": P2, "M3 VAR|M1": P3, "M4 VAR|M2": P4}
    tab = pd.DataFrame([{"model": k, "MSE": mse(P, va), "R2_vs_ort": 1 - mse(P, va) / mse(P0, va),
                         "R2_vs_HAR": 1 - mse(P, va) / mse(P1, va),
                         "R2_vs_M2": 1 - mse(P, va) / mse(P2, va)} for k, P in models.items()])
    print(tab.round(4).to_string(index=False))
    tab.to_csv(OUT / f"tahmin_{label}.csv", index=False)

    print("DM (tek yönlü, sağdaki daha iyi mi):")
    for a, b in [("M0 ortalama", "M1 HAR"), ("M1 HAR", "M2 HAR+ortak"),
                 ("M1 HAR", "M3 VAR|M1"), ("M2 HAR+ortak", "M4 VAR|M2")]:
        st, p = dm(wl(models[a], va), wl(models[b], va))
        print(f"  {a:13s} → {b:13s}  DM={st:6.2f}  p={p:.4f}")
    per = ((P2[va] - tgt[va]) ** 2).mean(0) - ((P4[va] - tgt[va]) ** 2).mean(0)
    print(f"M4, M2'yi {(per > 0).sum()}/{N} düğümde geçiyor")

    g3, g4 = 1 - mse(P3, va) / mse(P1, va), 1 - mse(P4, va) / mse(P2, va)
    shifts = rng.integers(104, T - 104, size=n_placebo)
    pl3 = np.array([1 - mse(stage(P1, tr, a3, int(s))[0], va) / mse(P1, va) for s in shifts])
    pl4 = np.array([1 - mse(stage(P2, tr, a4, int(s))[0], va) / mse(P2, va) for s in shifts])
    print(f"Plasebo ({n_placebo} kaydırma), doğrulama R² kazancı:")
    for nm, g, pl in [("M3|M1", g3, pl3), ("M4|M2", g4, pl4)]:
        p = ((pl >= g).sum() + 1) / (n_placebo + 1)
        print(f"  {nm}: gerçek {g:.4f} | plasebo ort {pl.mean():.4f}, %95 {np.quantile(pl, .95):.4f}, "
              f"max {pl.max():.4f} | plasebo p ≈ {p:.3f}")

    # kenar kararlılığı: iki yarı, aynı alpha
    def half(a, b):
        r = rows(a, b)
        return stage(base(r, True), r, a4)[1]

    H1, H2 = half("1985-01-01", "1998-12-31"), half("1999-01-01", "2012-12-31")
    off = ~np.eye(N, dtype=bool)
    x, z = H1[off], H2[off]
    n1, n2 = x != 0, z != 0
    both = n1 & n2
    print(f"Kenar kararlılığı (M4, 1985–98 vs 1999–2012): kenar {n1.sum()} / {n2.sum()}, "
          f"ortak {both.sum()} (rastgele beklenen {n1.sum() * n2.sum() / off.sum():.1f}), "
          f"işaret uyumu {np.mean(np.sign(x[both]) == np.sign(z[both])) if both.any() else float('nan'):.2f}, "
          f"katsayı korelasyonu {np.corrcoef(x, z)[0, 1]:.3f}")

    E = pd.DataFrame(A4, index=names, columns=names)  # satır: etkilenen, sütun: etkileyen
    E.to_csv(OUT / f"kenarlar_M4_{label}.csv")
    s = E.stack()
    s = s[(s != 0) & (s.index.get_level_values(0) != s.index.get_level_values(1))]
    s = s.reindex(s.abs().sort_values(ascending=False).index)
    print("En güçlü kenarlar (etkileyen → etkilenen):")
    for (i, j), v in s.head(10).items():
        print(f"  {j:22s} → {i:22s} {v:+.3f}")


# ============================================================ Bölüm B: Diebold–Yılmaz
def var_ols(X: np.ndarray, p: int):
    T, N = X.shape
    Z = np.column_stack([np.ones(T - p)] + [X[p - l - 1: T - l - 1] for l in range(p)])
    Yt = X[p:]
    B = np.linalg.lstsq(Z, Yt, rcond=None)[0]
    U = Yt - Z @ B
    Sig = U.T @ U / (T - p - Z.shape[1])
    A = [B[1 + l * N: 1 + (l + 1) * N].T for l in range(p)]
    return A, Sig


def bic_order(X, pmax=6):
    T, N = X.shape
    best = None
    for p in range(1, pmax + 1):
        Xc = X[pmax - p:]  # aynı örneklem
        _, Sig = var_ols(Xc, p)
        Te = len(Xc) - p
        bic = np.linalg.slogdet(Sig)[1] + np.log(Te) * p * N * N / Te
        if best is None or bic < best[0]:
            best = (bic, p)
    return best[1]


def gfevd(A, Sig, H=10):
    N = Sig.shape[0]
    p = len(A)
    Psi = [np.eye(N)]
    for h in range(1, H):
        Psi.append(sum(A[l] @ Psi[h - l - 1] for l in range(min(p, h))))
    num = np.zeros((N, N))
    den = np.zeros(N)
    for P in Psi:
        PS = P @ Sig
        num += PS ** 2
        den += np.einsum("ij,jk,ik->i", P, Sig, P)
    th = num / np.diag(Sig)[None, :] / den[:, None]
    return th / th.sum(axis=1, keepdims=True)


def remove_pc1(X: pd.DataFrame, fit: pd.Index) -> pd.DataFrame:
    """Eğitimden tahmin edilen 1. temel bileşeni (ortak oynaklık) çıkarır."""
    mu, sd = X.loc[fit].mean(), X.loc[fit].std()
    Z = (X - mu) / sd
    _, _, Vt = np.linalg.svd(Z.loc[fit].to_numpy(), full_matrices=False)
    f = Z.to_numpy() @ Vt[0]
    m = X.index.isin(fit)
    b = np.linalg.lstsq(f[m, None], Z.to_numpy()[m], rcond=None)[0]
    R = Z.to_numpy() - f[:, None] @ b
    share = 1 - (R[m] ** 2).sum() / (Z.to_numpy()[m] ** 2).sum()
    return pd.DataFrame(R, X.index, X.columns), share


def dy_table(X: pd.DataFrame, p=None):
    p = p or bic_order(X.to_numpy())
    A, Sig = var_ols(X.to_numpy(), p)
    th = gfevd(A, Sig) * 100
    N = len(th)
    off = th.sum() - np.trace(th)
    to = th.sum(axis=0) - np.diag(th)
    frm = th.sum(axis=1) - np.diag(th)
    tbl = pd.DataFrame(th, X.columns, X.columns)
    summ = pd.DataFrame({"kime_yayilan(TO)": to, "kimden_gelen(FROM)": frm, "net": to - frm}, index=X.columns)
    return tbl, summ, off / N, p


def dy_block(Y: pd.DataFrame, label: str, p_fixed=None):
    tr_idx = Y.loc[S["train"][0]: S["train"][1]].index
    Yc, share = remove_pc1(Y, tr_idx)
    print(f"\n{'=' * 70}\n[DY {label}] eğitim dönemi, H = 10 hafta · ortak faktör (PC1) varyans payı: {share:.1%}")
    res = {}
    for kind, X in [("standart", Y), ("ortak_ayrilmis", Yc)]:
        Xt = X.loc[tr_idx]
        tbl, summ, tci, p = dy_table(Xt, p_fixed)
        tbl.round(2).to_csv(OUT / f"dy_{kind}_{label}.csv")
        summ.round(2).to_csv(OUT / f"dy_ozet_{kind}_{label}.csv")
        h1, _, tci1, _ = dy_table(X.loc["1985-01-01":"1998-12-31"], p)
        h2, _, tci2, _ = dy_table(X.loc["1999-01-01":"2012-12-31"], p)
        off = ~np.eye(len(tbl), dtype=bool)
        rho = np.corrcoef(h1.to_numpy()[off], h2.to_numpy()[off])[0, 1]
        rho_s = stats.spearmanr(h1.to_numpy()[off], h2.to_numpy()[off])[0]
        net_rho = np.corrcoef(h1.sum(0) - h1.sum(1), h2.sum(0) - h2.sum(1))[0, 1]
        print(f"  {kind:15s} VAR({p})  toplam bağlantılılık {tci:5.1f}%  "
              f"(1985–98 {tci1:4.1f}%, 1999–2012 {tci2:4.1f}%) | ikili tablo yarılar arası korelasyon "
              f"{rho:.2f} (Spearman {rho_s:.2f}), net yayıcı sıralaması korelasyonu {net_rho:.2f}")
        res[kind] = summ
    for kind, summ in res.items():
        top = summ["net"].sort_values(ascending=False)
        print(f"  {kind}: en büyük net yayıcılar {top.head(4).round(1).to_dict()}")
        print(f"  {kind}: en büyük net alıcılar  {top.tail(3).round(1).to_dict()}")


if __name__ == "__main__":
    prediction_block(Y12, "12grup")
    dy_block(Y12, "12grup")
    dy_block(Y49, "49sektor", p_fixed=1)
    print(f"\nÇıktılar: {OUT}")
