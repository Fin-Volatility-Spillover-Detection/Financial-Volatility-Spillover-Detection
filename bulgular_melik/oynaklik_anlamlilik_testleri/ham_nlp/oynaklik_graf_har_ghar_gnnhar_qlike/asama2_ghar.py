"""Aşama 2: M1 (HAR), M2 (HAR + ortak), GHAR (Makale 2, doğrusal graf terimi) — MSE ve QLIKE ile.

Özellikler (düğüm i, satır t):
  kendi   : log RV'nin son 1, 4, 13 hafta ortalaması
  ortak   : 49 sektör ortalama log RV + piyasa log RV, aynı HAR biçimi (6 sütun)
  graf    : Ŵ_i · (son 1, 4, 13 hafta), Ŵ satır normalize (3 sütun)
Kayıp:
  MSE   : log hedefte en küçük kareler; seviye = exp(f + s²/2), s² eğitim artık varyansı
  QLIKE : ortalama[RV·e^(−f) + f] en küçüklenir (dışbükey); seviye = exp(f)
Plasebo: grafın düğüm etiketleri karıştırılır (Ŵ → PŴPᵀ), GHAR (ortak ile) yeniden fit edilir.
"""

import sys
import time

import numpy as np
import pandas as pd
from scipy.optimize import minimize

from ortak import HERE, PANELS, common_feats, dm, har, own_feats, qlike, rows

OUT = HERE / "out"
GRAF = OUT / "graflar"
GRAPHS = ["kor", "glasso", "dy_1", "dy_4", "dy_10", "dy_ortak"]
rng = np.random.default_rng(0)


def norm_rows(W):
    s = W.sum(1, keepdims=True)
    return np.divide(W, s, out=np.zeros_like(W), where=s > 0)


def graph_feats(lags, Wn):
    """lags: (L1, L4, L13) her biri T×N. Dönüş: N tane T×3 dizi."""
    G = [L @ Wn.T for L in lags]
    return [np.column_stack([g[:, i] for g in G]) for i in range(Wn.shape[0])]


def fit_node(X, y, fit, loss):
    """Tek düğüm. Dönüş: f (T) log tahmin, s² (MSE için)."""
    X1 = np.column_stack([np.ones(len(X)), X])
    mu, sd = X1[fit].mean(0), X1[fit].std(0)
    mu[0], sd[0] = 0.0, 1.0
    sd[sd == 0] = 1.0
    Z = (X1 - mu) / sd
    b = np.linalg.lstsq(Z[fit], y[fit], rcond=None)[0]
    res = y[fit] - Z[fit] @ b
    s2 = res.var()
    if loss == "mse":
        return Z @ b, s2
    rv = np.exp(y[fit])
    Zf = Z[fit]

    def obj(c):
        f = Zf @ c
        e = rv * np.exp(-f)
        return np.mean(e + f), Zf.T @ (1 - e) / len(f)

    c0 = b.copy()
    c0[0] += s2 / 2
    c = minimize(obj, c0, jac=True, method="L-BFGS-B").x
    return Z @ c, s2


def fit_model(feats, y, fit, loss):
    N = y.shape[1]
    F = np.zeros_like(y)
    s2 = np.zeros(N)
    for i in range(N):
        F[:, i], s2[i] = fit_node(feats[i], y[:, i], fit, loss)
    level = np.exp(F + s2 / 2) if loss == "mse" else np.exp(F)
    return F, level


def evaluate(level, y, r):
    return qlike(np.exp(y[r]), level[r])  # hafta × düğüm


def run(panel, h, n_plac):
    Y = PANELS[panel]
    R, tg = rows(Y, h)
    y = np.nan_to_num(tg.to_numpy())
    own = own_feats(Y)
    com = common_feats()
    Yh = har(Y)
    lags = [np.nan_to_num(L.to_numpy()) for L in Yh]
    names = list(Y.columns)
    W = {g: norm_rows(pd.read_csv(GRAF / f"{g}_{panel}.csv", index_col=0).to_numpy()) for g in GRAPHS}
    out, preds = [], {}
    for loss in ("mse", "qlike"):
        specs = {"M1": own, "M2": [np.column_stack([o, com]) for o in own]}
        for g in GRAPHS:
            gf = graph_feats(lags, W[g])
            specs[f"GHAR-{g} (ortaksız)"] = [np.column_stack([o, q]) for o, q in zip(own, gf)]
            specs[f"GHAR-{g}"] = [np.column_stack([o, com, q]) for o, q in zip(own, gf)]
        lv = {}
        for name, feats in specs.items():
            _, lv[name] = fit_model(feats, y, R["train"], loss)
            preds[(loss, name)] = lv[name]
        for part in ("val", "test"):
            Lq = {k: evaluate(v, y, R[part]) for k, v in lv.items()}
            for name in specs:
                st, pv = dm(Lq["M2"].mean(1), Lq[name].mean(1), lags=4 if h == 1 else 8) if name != "M2" else (np.nan, np.nan)
                out.append({"panel": panel, "h": h, "kayip": loss, "bolum": part, "model": name,
                            "QLIKE": Lq[name].mean(), "oran_M1": Lq[name].mean() / Lq["M1"].mean(),
                            "oran_M2": Lq[name].mean() / Lq["M2"].mean(), "DM_vs_M2": st, "p_vs_M2": pv})
    # plasebo: GHAR-G (ortak ile), her iki kayıp
    plac = []
    for loss in ("mse", "qlike"):
        m2 = {p: evaluate(preds[(loss, "M2")], y, R[p]).mean() for p in ("val", "test")}
        for g in GRAPHS:
            real = {p: 1 - evaluate(preds[(loss, f"GHAR-{g}")], y, R[p]).mean() / m2[p] for p in m2}
            gains = {"val": [], "test": []}
            for _ in range(n_plac):
                P = rng.permutation(len(names))
                Wp = W[g][np.ix_(P, P)]
                gf = graph_feats(lags, Wp)
                _, lvp = fit_model([np.column_stack([o, com, q]) for o, q in zip(own, gf)], y, R["train"], loss)
                for p in m2:
                    gains[p].append(1 - evaluate(lvp, y, R[p]).mean() / m2[p])
            for p in m2:
                a = np.array(gains[p])
                plac.append({"panel": panel, "h": h, "kayip": loss, "graf": g, "bolum": p, "gercek_kazanc": real[p],
                             "plasebo_ort": a.mean(), "plasebo_95": np.quantile(a, 0.95),
                             "plasebo_p": ((a >= real[p]).sum() + 1) / (len(a) + 1)})
    return out, plac, preds, R, y


if __name__ == "__main__":
    t0 = time.time()
    n_plac = {"12grup": 100, "49sektor": 50}
    allres, allplac = [], []
    for panel in PANELS:
        for h in (1, 4):
            res, plac, preds, R, y = run(panel, h, n_plac[panel])
            allres += res
            allplac += plac
            np.savez_compressed(OUT / f"ghar_tahmin_{panel}_h{h}.npz", y=y,
                                **{f"{l}|{n}": v for (l, n), v in preds.items()},
                                **{f"rows_{k}": v for k, v in R.items()})
            print(f"[{panel} h={h}] bitti ({time.time() - t0:.0f} sn)", flush=True)
    res = pd.DataFrame(allres)
    plac = pd.DataFrame(allplac)
    res.to_csv(OUT / "asama2_ghar.csv", index=False, float_format="%.5f")
    plac.to_csv(OUT / "asama2_ghar_plasebo.csv", index=False, float_format="%.5f")
    pd.set_option("display.width", 200)
    for (panel, h, part), g in res.groupby(["panel", "h", "bolum"], sort=False):
        print(f"\n[{panel} · h={h} · {part}] QLIKE oranı (<1 daha iyi); p: tek yönlü DM, M2'den (aynı kayıp) iyi mi")
        t = g.pivot_table(index="model", columns="kayip", values=["oran_M1", "oran_M2", "p_vs_M2"], sort=False)
        print(t.round(4).to_string())
    print("\nPlasebo (GHAR ortak ile): gerçek kazanç vs düğüm etiketleri karıştırılmış graflar")
    print(plac.round(4).to_string(index=False))
    print(f"\nBitti: {(time.time() - t0) / 60:.1f} dk")
