"""Deney A2: hocanın haftalık özet metin embedding'i, HAR + ortak (M2) çıtasının üstüne (plan 17, aşama 4b).

Girdi: embedding_uret.py çıktısı (veri/emb_K{K}.npz). 384 boyut doğrudan eklenmez; hocanın "embedding baskın
çıkarsa boyutu düşür" önerisiyle PCA uygulanır. PCA yalnız eğitim satırlarından kurulur.
Modeller (her düğüm ayrı doğrusal model, QLIKE kaybı; deney_olay_bayrak.py ile aynı kurulum):
  M2+emb_ortak  : haftanın ortak metninin ilk k bileşeni (bütün düğümlerde aynı)
  M2+emb_sektor : düğümün kendi sektör metninin ilk k bileşeni (PCA bütün düğümlerin eğitim satırlarından ortak)
  M2+emb_ikisi  : ikisi birlikte
Havuzlu sürümler (_havuz): önce M2 her düğüm için fit edilir; sonra ek özelliklerin katsayısı BÜTÜN düğümler için
  ortak tek bir vektördür (log tahmine eklenen ofset, QLIKE ile). Düğüm başına ayrı katsayı, eğitimde olay görmemiş
  sektörlerde aşırı uyuyor (49 sektörde sektör embedding'i testte patladı); havuzlama bunu önler.
  M2+emb_ortak_havuz, M2+emb_sektor_havuz, M2+emb_ikisi_havuz
  M2+tur_havuz, M2+bayrak_havuz : deney A1'in 0/1 boyutları, havuzlu katsayıyla (A1'de düğüm başına ayrıydı)
Seçim: K ∈ {1, 4, 13}, k ∈ {2, 4, 8}; yalnız doğrulamada (2013–2018).
Plasebo: embedding 52 hafta kaydırılır, aynı K ve k ile yeniden fit edilir.
Test alt kümeleri deney_olay_bayrak.py ile aynı (tum, kriz, normal, sektor_olay).

Çalıştırma (bu klasörden): ../../.venv/bin/python deney_embedding_m2.py
"""

import numpy as np
import pandas as pd

from scipy.optimize import minimize

from deney_olay_bayrak import OUT, dm_t, go, kriz_haftalari, olay_ozellikleri, tahmin
from ortak import VERI

PENCERELER = (1, 4, 13)
BILESENLER = (2, 4, 8)


def pca(X_egitim, k):
    mu = X_egitim.mean(0)
    _, _, Vt = np.linalg.svd(X_egitim - mu, full_matrices=False)
    return mu, Vt[:k].T


def embedding_ozellikleri(Y, tr, K, k, kaydir=0):
    """Dönüş: ortak (T × k), sektor (N tane T × k). PCA yalnız eğitim satırlarından."""
    z = np.load(VERI / f"emb_K{K}.npz")
    tarih = pd.to_datetime(z["tarih"])
    assert (tarih == Y.index).all()
    E = z["E"]
    O = E[z["ortak"]]
    S_idx = z["grup12"] if Y.shape[1] == 12 else z["sektor49"]
    S = E[S_idx]  # T × N × 384
    mu, V = pca(O[tr], k)
    O = (O - mu) @ V
    mus, Vs = pca(S[tr].reshape(-1, E.shape[1]), k)
    S = (S - mus) @ Vs
    if kaydir:
        O, S = np.roll(O, kaydir, axis=0), np.roll(S, kaydir, axis=0)
    return O, [S[:, i, :] for i in range(Y.shape[1])]


def tahmin_havuz(F, X, y, tr):
    """F: T × N log M2 tahmini (ofset). X: T × N × p ek özellik. Ortak γ ile QLIKE: f = F + Z·γ.
    Ölçekleme, eğitim satırlarındaki bütün (hafta, düğüm) hücrelerinden."""
    Xt = X[tr].reshape(-1, X.shape[2])
    mu, sd = Xt.mean(0), Xt.std(0)
    sd[sd == 0] = 1.0
    Z = (X - mu) / sd
    Zf, Ff, rv = Z[tr].reshape(-1, X.shape[2]), F[tr].ravel(), np.exp(y[tr]).ravel()

    def obj(g):
        f = Ff + Zf @ g
        e = rv * np.exp(-f)
        return np.mean(e + f), Zf.T @ (1 - e) / len(f)

    g = minimize(obj, np.zeros(X.shape[2]), jac=True, method="L-BFGS-B").x
    return np.exp(F + Z @ g)


def calistir(panel, h):
    Y = go.PANELS[panel]
    R, tg = go.rows(Y, h)
    y = np.nan_to_num(tg.to_numpy())
    own, com = go.own_feats(Y), go.common_feats()
    base = [np.column_stack([o, com]) for o in own]
    tr = R["train"]
    lag = 4 if h == 1 else 8

    def specs(O, S):
        return {"M2+emb_ortak": [np.column_stack([b, O]) for b in base],
                "M2+emb_sektor": [np.column_stack([b, s]) for b, s in zip(base, S)],
                "M2+emb_ikisi": [np.column_stack([b, O, s]) for b, s in zip(base, S)]}

    def havuz_x(O, S):
        N = len(S)
        Ob = np.repeat(O[:, None, :], N, axis=1)
        Sb = np.stack(S, axis=1)
        return {"M2+emb_ortak_havuz": Ob, "M2+emb_sektor_havuz": Sb,
                "M2+emb_ikisi_havuz": np.concatenate([Ob, Sb], axis=2)}

    def bayrak_x(T, Sf):
        N = Sf.shape[1]
        return {"M2+tur_havuz": np.repeat(T[:, None, :], N, axis=1), "M2+bayrak_havuz": Sf[:, :, None]}

    def L(lv, r):
        return go.qlike(np.exp(y[r]), lv[r])

    m2 = tahmin(base, y, tr)
    F2 = np.log(m2)
    sonuc = {"M2": {"ayar": None, "lv": m2}}

    def sec(ad, ayar, lv):
        q = L(lv, R["val"]).mean()
        if ad not in sonuc or q < sonuc[ad]["qval"]:
            sonuc[ad] = {"ayar": ayar, "lv": lv, "qval": q}

    for K in PENCERELER:
        for k in BILESENLER:
            O, S = embedding_ozellikleri(Y, tr, K, k)
            for ad, f in specs(O, S).items():
                sec(ad, (K, k), tahmin(f, y, tr))
            for ad, X in havuz_x(O, S).items():
                sec(ad, (K, k), tahmin_havuz(F2, X, y, tr))
        T, Sf = olay_ozellikleri(Y, K)
        for ad, X in bayrak_x(T, Sf).items():
            sec(ad, (K, None), tahmin_havuz(F2, X, y, tr))
    for ad in list(sonuc):
        if ad == "M2":
            continue
        K, k = sonuc[ad]["ayar"]
        if ad in ("M2+tur_havuz", "M2+bayrak_havuz"):
            X = bayrak_x(*olay_ozellikleri(Y, K, kaydir=52))[ad]
            sonuc[ad]["plasebo"] = tahmin_havuz(F2, X, y, tr)
            continue
        O, S = embedding_ozellikleri(Y, tr, K, k, kaydir=52)
        if ad.endswith("_havuz"):
            sonuc[ad]["plasebo"] = tahmin_havuz(F2, havuz_x(O, S)[ad], y, tr)
        else:
            sonuc[ad]["plasebo"] = tahmin(specs(O, S)[ad], y, tr)

    kriz = kriz_haftalari(Y, h)
    _, S4 = olay_ozellikleri(Y, 4)
    alt = {"tum": R["test"], "kriz": R["test"] & kriz, "normal": R["test"] & ~kriz}
    satirlar = []
    for ad, s in sonuc.items():
        K, k = s["ayar"] or (None, None)
        for parca, r in [("val", R["val"])] + list(alt.items()):
            lm, l2 = L(s["lv"], r), L(m2, r)
            p = go.dm(l2.mean(1), lm.mean(1), lags=lag)[1] if ad != "M2" else np.nan
            satir = {"panel": panel, "h": h, "model": ad, "K": K, "k": k, "parca": parca, "hafta": int(r.sum()),
                     "QLIKE": lm.mean(), "oran_M2": lm.mean() / l2.mean(), "p_vs_M2": p}
            if "plasebo" in s and parca != "val":
                lp = L(s["plasebo"], r)
                satir["oran_plasebo"] = lm.mean() / lp.mean()
                satir["p_vs_plasebo"] = go.dm(lp.mean(1), lm.mean(1), lags=lag)[1]
            satirlar.append(satir)
        hucre = R["test"][:, None] & (S4 > 0)
        if ad != "M2":
            q_m, q_2 = go.qlike(np.exp(y), s["lv"])[hucre], go.qlike(np.exp(y), m2)[hucre]
            satirlar.append({"panel": panel, "h": h, "model": ad, "K": K, "k": k, "parca": "sektor_olay",
                             "hafta": int(hucre.sum()), "QLIKE": q_m.mean(), "oran_M2": q_m.mean() / q_2.mean(),
                             "p_vs_M2": dm_t(q_2 - q_m)[1]})
    return satirlar


def main():
    tum = []
    for panel in ("12grup", "49sektor"):
        for h in (1, 4):
            tum += calistir(panel, h)
            print(f"bitti: {panel} h={h}", flush=True)
    tab = pd.DataFrame(tum)
    tab.to_csv(OUT / "deney_embedding_m2.csv", index=False, float_format="%.5f")
    pd.set_option("display.width", 200)
    for (panel, h), g in tab.groupby(["panel", "h"], sort=False):
        print(f"\n[{panel} · h={h}]  oran < 1: M2'den az hata · p: tek yönlü DM")
        print(g.drop(columns=["panel", "h"]).round(4).to_string(index=False))


if __name__ == "__main__":
    main()
