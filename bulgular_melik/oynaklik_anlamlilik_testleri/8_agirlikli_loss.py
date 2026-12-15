"""Ağırlıklı loss testi (crisis_labels_v0 README, deney 1 ve 2). Haftalık, ham veri, 1 adım ileri.

Ağırlık: w = 1 + (W − 1)·kriz (hedef haftanın etiketi); W ∈ {1, 2, 3, 5}; bütün modellere aynı W.
Etiket hiçbir modele girdi değildir. Başlangıç config'ten (baslangic); DY grafı yalnız eğitimden; ayar (Lasso alpha, grafta
komşu sayısı k) doğrulamada seçilir, sonra eğitim + doğrulamada yeniden fit edilip test edilir (docs/split.md).
HAR gecikmesi açık karar olduğu için ikisi de koşulur: 1/4/13 ve 1/4/52 hafta.

Modeller: HAR · HAR+ortak · HAR+Lasso(diğer sektörler) · HAR+DY grafı · aynıları HAR+ortak üstünde ·
karıştırılmış graf plasebosu (50 permütasyon). README'deki Graph WaveNet repoda yok, koşulmadı.

Çıktı: out/8_agirlik.csv, out/8_agirlik_secim.csv.
"""

import numpy as np
import pandas as pd
from sklearn.linear_model import Lasso

from sektorgraf.config import load_config
from sektorgraf.data.io import load_aligned
from yardimci import BASLA, EGITIM_SON, OUT, TEST, VAL, _donem, bh, dm_p, kriz_etiketi, qlike, test_parcalari

AGIRLIKLAR = (1, 2, 3, 5)
GECIKMELER = {"1/4/13": (1, 4, 13), "1/4/52": (1, 4, 52)}
ALFALAR = (0.003, 0.01, 0.03, 0.1, 0.3)
KOMSU = (3, 5, 10, 48)
N_PLASEBO = 50

sec, ff = load_aligned(load_config())
sec, mkt = sec.loc[BASLA:], ff["Mkt-RF"].loc[BASLA:]
rv, anahtar = _donem(sec, "haftalik")
mrv, _ = _donem(mkt.to_frame("m"), "haftalik")
tam = anahtar <= sec.index.max()
rv, mrv, anahtar = rv[tam], mrv[tam], anahtar[tam]
Y = np.log(rv.clip(lower=1e-4)).to_numpy()
MKT = np.log(mrv["m"].clip(lower=1e-4)).to_numpy()
T, N = Y.shape
y = np.nan_to_num(np.vstack([Y[1:], np.full((1, N), np.nan)]))  # satır t → t+1
hedef_tarih = pd.Series(rv.index).shift(-1)
ok = (np.arange(T) >= 51) & hedef_tarih.notna().to_numpy()
EGITIM = ok & (hedef_tarih <= EGITIM_SON).to_numpy()
DOGRU = ok & hedef_tarih.between(*VAL).to_numpy()
DENEME = ok & hedef_tarih.between(*TEST).to_numpy()
KRIZ = kriz_etiketi(anahtar)


def ort(x, w):
    return np.nan_to_num(pd.DataFrame(x).rolling(w).mean().to_numpy()) if w > 1 else x


def dy_grafi(H=10):
    """VAR(1) genelleştirilmiş varyans ayrıştırması, yalnız eğitim. Satır i: j'nin i'ye payı, köşegen 0."""
    X = Y[(rv.index <= EGITIM_SON)]
    Z = np.column_stack([np.ones(len(X) - 1), X[:-1]])
    b = np.linalg.lstsq(Z, X[1:], rcond=None)[0]
    U = X[1:] - Z @ b
    S, A = U.T @ U / len(U), b[1:].T
    pay, payda, F = np.zeros((N, N)), np.zeros(N), np.eye(N)
    for _ in range(H):
        FS = F @ S
        pay += FS**2 / np.diag(S)
        payda += np.einsum("ij,ij->i", FS, F)
        F = A @ F
    th = pay / payda[:, None]
    th /= th.sum(1, keepdims=True)
    np.fill_diagonal(th, 0)
    return th


def en_yakin(W, k):
    """Her satırda en büyük k ağırlık, satır toplamı 1."""
    M = np.zeros_like(W)
    for i in range(N):
        j = np.argsort(W[i])[::-1][:k]
        M[i, j] = W[i, j]
    return M / M.sum(1, keepdims=True)


def agirlikli_ols(Z, yk, fit, w):
    sw = np.sqrt(w[fit])
    return Z @ np.linalg.lstsq(Z[fit] * sw[:, None], yk[fit] * sw, rcond=None)[0]


def lasso_fit(Z, X, yk, fit, w, alfa):
    sw = np.sqrt(w[fit])
    Zs, Xs, ys = Z[fit] * sw[:, None], X[fit] * sw[:, None], yk[fit] * sw
    Xr = Xs - Zs @ np.linalg.lstsq(Zs, Xs, rcond=None)[0]
    yr = ys - Zs @ np.linalg.lstsq(Zs, ys, rcond=None)[0]
    beta = Lasso(alpha=alfa, fit_intercept=False, max_iter=5000).fit(Xr, yr).coef_
    gama = np.linalg.lstsq(Zs, ys - Xs @ beta, rcond=None)[0]
    return Z @ gama + X @ beta


def agirlik(W, fit):
    w = 1.0 + (W - 1.0) * KRIZ
    return w / w[fit].mean()


def cikti(f, fit):
    """log tahmin → (log tahmin, seviye tahmini)."""
    return f, np.exp(f + (y - f)[fit].var(axis=0) / 2)


def mse_l(f, m):
    return (y[m] - f[0][m]) ** 2


def ql_l(f, m):
    return qlike(np.exp(y[m]), f[1][m])


def dengeli(f, m):
    return (mse_l(f, m & KRIZ).mean() + mse_l(f, m & ~KRIZ).mean()) / 2


def calistir(gec, lags, DY, permler):
    har = [ort(Y, k) for k in lags]
    kendi = [np.column_stack([h[:, i] for h in har]) for i in range(N)]
    ortak = np.column_stack([ort(Y.mean(1), k) for k in lags] + [ort(MKT, k) for k in lags])
    tabanlar = {"HAR": [np.column_stack([np.ones(T), o]) for o in kendi],
                "HAR+ortak": [np.column_stack([np.ones(T), o, ortak]) for o in kendi]}
    diger = np.column_stack([ort(Y, 1), ort(Y, 4)])
    diger = (diger - diger[EGITIM].mean(0)) / diger[EGITIM].std(0)
    Xo = [diger[:, [j for j in range(2 * N) if j % N != i]] for i in range(N)]

    def dogrusal(Z, fit, w):
        return cikti(np.column_stack([agirlikli_ols(Z[i], y[:, i], fit, w) for i in range(N)]), fit)

    def graf(taban, G, fit, w):
        n = [h @ G.T for h in har]
        Z = [np.column_stack([tabanlar[taban][i]] + [a[:, i] for a in n]) for i in range(N)]
        return dogrusal(Z, fit, w)

    def lasso(taban, alfa, fit, w):
        return cikti(np.column_stack([lasso_fit(tabanlar[taban][i], Xo[i], y[:, i], fit, w, alfa)
                                      for i in range(N)]), fit)

    tahmin, secim = {}, []
    for W in AGIRLIKLAR:
        wd, wt = agirlik(W, EGITIM), agirlik(W, EGITIM | DOGRU)
        hata = (lambda f: mse_l(f, DOGRU).mean()) if W == 1 else (lambda f: dengeli(f, DOGRU))
        son = EGITIM | DOGRU
        for taban in tabanlar:
            ek = "" if taban == "HAR" else "+ortak"
            d = {f"HAR{ek}": dogrusal(tabanlar[taban], EGITIM, wd)}
            t = {f"HAR{ek}": dogrusal(tabanlar[taban], son, wt)}
            alfa = min(ALFALAR, key=lambda a: hata(lasso(taban, a, EGITIM, wd)))
            d[f"HAR{ek}+Lasso"] = lasso(taban, alfa, EGITIM, wd)
            t[f"HAR{ek}+Lasso"] = lasso(taban, alfa, son, wt)
            k = min(KOMSU, key=lambda k: hata(graf(taban, en_yakin(DY, k), EGITIM, wd)))
            G = en_yakin(DY, k)
            d[f"HAR{ek}+DY"] = graf(taban, G, EGITIM, wd)
            t[f"HAR{ek}+DY"] = graf(taban, G, son, wt)
            for i, p in enumerate(permler):
                t[f"HAR{ek}+DY|plasebo{i}"] = graf(taban, G[np.ix_(p, p)], son, wt)
            for ad in d:
                tahmin[(ad, W)] = t[ad]
                secim.append({"gecikme": gec, "model": ad, "W": W, "val_mse": mse_l(d[ad], DOGRU).mean(),
                              "val_dengeli": dengeli(d[ad], DOGRU), "alfa": alfa if "Lasso" in ad else np.nan,
                              "k": k if "DY" in ad else np.nan})
            for ad in t:
                tahmin[(ad, W)] = t[ad]
        print(f"  [{gec}] W={W} bitti", flush=True)
    return tahmin, secim


if __name__ == "__main__":
    DY = dy_grafi()
    rng = np.random.default_rng(0)
    permler = [rng.permutation(N) for _ in range(N_PLASEBO)]
    parcalar = test_parcalari(rv.index, DENEME, KRIZ)
    satir, secim = [], []
    for gec, lags in GECIKMELER.items():
        tahmin, s = calistir(gec, lags, DY, permler)
        secim += s
        for (ad, W), f in tahmin.items():
            if "plasebo" in ad:
                continue
            for pa, m in parcalar.items():
                if m.sum() < 5:
                    continue
                r = {"gecikme": gec, "model": ad, "W": W, "parca": pa, "hafta": int(m.sum()),
                     "mse": mse_l(f, m).mean(), "qlike": ql_l(f, m).mean()}
                for kisa, taban in (("har", ("HAR", W)), ("ortak", ("HAR+ortak", W)), ("w1", (ad, 1))):
                    if taban == (ad, W):
                        continue
                    b = tahmin[taban]
                    for olcu, kayip in (("mse", mse_l), ("ql", ql_l)):
                        a, c = kayip(b, m), kayip(f, m)
                        r[f"oran_{olcu}_{kisa}"] = c.mean() / a.mean()
                        r[f"p_{olcu}_{kisa}"] = dm_p(a, c)
                if ad.endswith("+DY"):
                    sahte = np.array([mse_l(tahmin[(f"{ad}|plasebo{i}", W)], m).mean() for i in range(N_PLASEBO)])
                    r["plasebo_p"] = (1 + (sahte <= r["mse"]).sum()) / (N_PLASEBO + 1)
                satir.append(r)
    t = pd.DataFrame(satir)
    for c in [c for c in t.columns if c.startswith("p_")]:
        t["q" + c[1:]] = t.groupby("parca")[c].transform(lambda s: bh(s.to_numpy()))
    t.to_csv(OUT / "8_agirlik.csv", index=False, float_format="%.5f")
    sc = pd.DataFrame(secim)
    sc.to_csv(OUT / "8_agirlik_secim.csv", index=False, float_format="%.5f")

    pd.set_option("display.width", 220)
    print("\nDoğrulamada dengeli hataya göre seçilen W:")
    print(sc.loc[sc.groupby(["gecikme", "model"]).val_dengeli.idxmin()][["gecikme", "model", "W", "val_dengeli", "alfa", "k"]]
          .round(4).to_string(index=False))
    for pa in ("tum", "kriz", "normal"):
        print(f"\n=== test: {pa} ===")
        g = t[t.parca == pa]
        kol = ["gecikme", "model", "W", "mse", "oran_mse_har", "p_mse_har", "oran_mse_ortak", "p_mse_ortak",
               "oran_mse_w1", "p_mse_w1", "plasebo_p"]
        print(g[kol].round(4).to_string(index=False))
