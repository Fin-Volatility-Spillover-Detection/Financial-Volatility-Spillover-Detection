"""Oynaklık ön kontrolü: sektörler arası oynaklık yayılması var mı?

Hedef: y[i, t+1] = log(haftalık RV / n_gun * 5)  (kısa hafta düzeltmesi)
Değerlendirme SADECE doğrulama döneminde (2013–2018). Test dönemine dokunulmaz.
Ayar (Lasso alpha) eğitim içi doğrulamada (2007–2012) seçilir, sonra bütün eğitimde yeniden fit.

Modeller:
  M0 mean      : sektörün eğitim ortalaması (oynaklıkta "Zero" karşılığı)
  M1 HAR       : sektörün kendi geçmişi (1, 4, 13 haftalık ortalamalar), OLS
  M2 HAR+ortak : M1 + kesitsel ortalama log RV (HAR) + piyasa log RV (HAR), OLS
  M3 VAR(M1)   : M1 artığına diğer 48 sektörün gecikmeleri, Lasso   (saf VAR - AR farkı)
  M4 VAR(M2)   : M2 artığına diğer 48 sektörün gecikmeleri, Lasso   (ortak faktör ötesi ikili yayılma)
Plasebo: M4'teki diğer-sektör gecikmeleri zamanda dairesel kaydırılır (>=104 hafta).
"""

import numpy as np
import pandas as pd
from scipy import stats
from sklearn.linear_model import Lasso

from sektorgraf.config import load_config
from sektorgraf.data.aggregate import realized_variance
from sektorgraf.data.io import load_ff3
from sektorgraf.data.splits import load_processed

cfg = load_config()
s = dict(cfg["split"])
s["train"] = ["1970-07-01", s["train"][1]]
from sektorgraf.data.io import load_aligned
rv = realized_variance(load_aligned(cfg)[0].loc["1970-07-01":], "haftalik").loc[:"2026-09-29"]  # HAM
n = rv.pop("n_gun")
Y = np.log(rv.div(n, axis=0) * 5)
sectors = list(Y.columns)
N = len(sectors)

# Piyasa RV: günlük Mkt-RF karelerinin haftalık toplamı, aynı dönem etiketleri
ff3 = load_ff3(cfg).loc["1970-07-01":]
mrv = realized_variance(ff3[["Mkt-RF"]], "haftalik")
mrv = mrv["Mkt-RF"].reindex(Y.index)
assert mrv.notna().all(), "piyasa RV hizalanamadı"
M = np.log(mrv / n * 5)
C = Y.mean(axis=1)  # kesitsel ortalama (ortak oynaklık seviyesi)


def har(x: pd.DataFrame | pd.Series):
    """t anındaki bilgiyle: son 1, son 4, son 13 haftanın ortalaması."""
    return x, x.rolling(4).mean(), x.rolling(13).mean()


Yh = har(Y)
Ch, Mh = har(C), har(M)

target = Y.shift(-1)  # t satırı: t+1'in hedefi
dates_target = Y.index.to_series().shift(-1)
valid = Yh[2].notna().all(axis=1) & target.notna().all(axis=1)


def mask(a, b):
    d = dates_target
    return (valid & (d >= a) & (d <= b)).to_numpy()


tr = mask(*s["train"])
va = mask(*s["val"])
itr = mask(s["train"][0], "2006-12-31")  # eğitim içi ayar
iva = mask("2007-01-01", s["train"][1])
print(f"eğitim {tr.sum()} · doğrulama {va.sum()} hafta · iç eğitim {itr.sum()} · iç doğrulama {iva.sum()}")

T = len(Y)
own = {c: np.column_stack([h[c].to_numpy() for h in Yh]) for c in sectors}
common = np.column_stack([h.to_numpy() for h in Ch + Mh])
cross_lag1 = Yh[0].to_numpy()
cross_lag4 = Yh[1].to_numpy()
tgt = target.to_numpy()


def ols(X, y, fit_rows):
    X1 = np.column_stack([np.ones(len(X)), X])
    b = np.linalg.lstsq(X1[fit_rows], y[fit_rows], rcond=None)[0]
    return X1 @ b


def base_preds(fit_rows, with_common):
    P = np.full((T, N), np.nan)
    for k, c in enumerate(sectors):
        X = np.column_stack([own[c], common]) if with_common else own[c]
        X = np.nan_to_num(X)
        P[:, k] = ols(X, np.nan_to_num(tgt[:, k]), fit_rows)
    return P


def cross_X(k, shift=0):
    others = [j for j in range(N) if j != k]
    X = np.column_stack([cross_lag1[:, others], cross_lag4[:, others]])
    X = np.nan_to_num(X)
    if shift:
        X = np.roll(X, shift, axis=0)
    return X


def lasso_stage(base, fit_rows, alpha, shift=0, return_coef=False):
    P = base.copy()
    coefs = np.zeros((N, N))  # i <- j, lag1 + 4 haftalık toplam etki
    resid = np.nan_to_num(tgt) - base
    for k in range(N):
        X = cross_X(k, shift)
        mu, sd = X[fit_rows].mean(0), X[fit_rows].std(0) + 1e-12
        Xs = (X - mu) / sd
        m = Lasso(alpha=alpha, max_iter=5000).fit(Xs[fit_rows], resid[fit_rows, k])
        P[:, k] = base[:, k] + m.predict(Xs)
        if return_coef:
            others = [j for j in range(N) if j != k]
            w = m.coef_ / sd
            coefs[k, others] = w[: N - 1] + w[N - 1 :]
    return (P, coefs) if return_coef else P


def mse(P, rows):
    return float(np.mean((P[rows] - tgt[rows]) ** 2))


def weekly_loss(P, rows):
    return ((P[rows] - tgt[rows]) ** 2).mean(axis=1)


def dm(PA, PB, rows, lags=4):
    """DM: A'nın kaybı B'den büyük mü? d = L_A - L_B. Newey-West, t dağılımı."""
    d = weekly_loss(PA, rows) - weekly_loss(PB, rows)
    Tn = len(d)
    dc = d - d.mean()
    v = dc @ dc / Tn
    for L in range(1, lags + 1):
        v += 2 * (1 - L / (lags + 1)) * (dc[L:] @ dc[:-L]) / Tn
    stat = d.mean() / np.sqrt(v / Tn)
    return stat, 1 - stats.t.cdf(stat, Tn - 1)


ALPHAS = [0.0003, 0.001, 0.003, 0.01, 0.03, 0.1]


def pick_alpha(with_common):
    base_in = base_preds(itr, with_common)
    scores = {a: mse(lasso_stage(base_in, itr, a), iva) for a in ALPHAS}
    return min(scores, key=scores.get), scores


# --- modeller (fit: eğitim, skor: doğrulama)
mean_pred = np.tile(np.nanmean(tgt[tr], axis=0), (T, 1))
P1 = base_preds(tr, False)
P2 = base_preds(tr, True)
a3, sc3 = pick_alpha(False)
a4, sc4 = pick_alpha(True)
P3 = lasso_stage(P1, tr, a3)
P4, A = lasso_stage(P2, tr, a4, return_coef=True)
print(f"seçilen alpha: VAR(M1) {a3}, VAR(M2) {a4}")
print("  iç doğrulama MSE (M2 üstü):", {k: round(v, 4) for k, v in sc4.items()})

models = {"M0 mean": mean_pred, "M1 HAR (kendi)": P1, "M2 HAR+ortak": P2,
          "M3 VAR üstü M1": P3, "M4 VAR üstü M2": P4}
base_mse = mse(P1, va)
rows = []
for name, P in models.items():
    e = mse(P, va)
    rows.append({"model": name, "MSE_log": round(e, 4),
                 "R2_vs_mean": round(1 - e / mse(mean_pred, va), 4),
                 "R2_vs_HAR": round(1 - e / base_mse, 4)})
print("\nDoğrulama dönemi (2013–2018), log oynaklık:")
print(pd.DataFrame(rows).to_string(index=False))

print("\nDiebold–Mariano (tek yönlü: sağdaki model daha iyi mi?), Newey-West 4 gecikme:")
for a, b in [("M0 mean", "M1 HAR (kendi)"), ("M1 HAR (kendi)", "M2 HAR+ortak"),
             ("M1 HAR (kendi)", "M3 VAR üstü M1"), ("M2 HAR+ortak", "M4 VAR üstü M2")]:
    st, p = dm(models[a], models[b], va)
    print(f"  {a:16s} vs {b:16s}  DM={st:6.2f}  p={p:.4f}")

# Sektör bazında: M4, M2'yi kaç sektörde geçiyor
per = ((P2[va] - tgt[va]) ** 2).mean(0) - ((P4[va] - tgt[va]) ** 2).mean(0)
print(f"\nM4 > M2 olan sektör sayısı: {(per > 0).sum()}/{N}")
per3 = ((P1[va] - tgt[va]) ** 2).mean(0) - ((P3[va] - tgt[va]) ** 2).mean(0)
print(f"M3 > M1 olan sektör sayısı: {(per3 > 0).sum()}/{N}")

# --- plasebo: diğer-sektör gecikmeleri zamanda kaydırılır
rng = np.random.default_rng(0)
shifts = rng.integers(104, T - 104, size=20)
real_gain = 1 - mse(P4, va) / mse(P2, va)
real_gain3 = 1 - mse(P3, va) / mse(P1, va)
plac, plac3 = [], []
for sh in shifts:
    plac.append(1 - mse(lasso_stage(P2, tr, a4, shift=int(sh)), va) / mse(P2, va))
    plac3.append(1 - mse(lasso_stage(P1, tr, a3, shift=int(sh)), va) / mse(P1, va))
plac, plac3 = np.array(plac), np.array(plac3)
print(f"\nPlasebo (20 kaydırma) — doğrulama R² kazancı:")
print(f"  M3 vs M1: gerçek {real_gain3:.4f} | plasebo ort {plac3.mean():.4f}, max {plac3.max():.4f}, "
      f"gerçekten büyük olan: {(plac3 >= real_gain3).sum()}/20")
print(f"  M4 vs M2: gerçek {real_gain:.4f} | plasebo ort {plac.mean():.4f}, max {plac.max():.4f}, "
      f"gerçekten büyük olan: {(plac >= real_gain).sum()}/20")

# --- graf: M4 katsayıları (eğitimde fit), sıfırdan farklı kenarlar
nz = int((np.abs(A) > 0).sum())
print(f"\nM4 sıfırdan farklı kenar: {nz} / {N * (N - 1)}")
edges = pd.Series({f"{sectors[j]:>6s} -> {sectors[i]}": A[i, j]
                   for i in range(N) for j in range(N) if A[i, j] != 0})
print("En güçlü 12 kenar (etkileyen -> etkilenen, toplam etki):")
print(edges.reindex(edges.abs().sort_values(ascending=False).index).head(12).round(3).to_string())
out_deg = pd.Series((np.abs(A) > 0).sum(0), index=sectors).sort_values(ascending=False)
print("\nEn çok sektörü etkileyen (çıkış derecesi):", out_deg.head(8).to_dict())
