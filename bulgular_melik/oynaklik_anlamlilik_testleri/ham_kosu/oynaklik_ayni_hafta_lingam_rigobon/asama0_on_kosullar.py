"""Aşama 0: ön koşullar (yalnızca eğitim şokları).

- Normal dışılık (LiNGAM): Jarque–Bera, çarpıklık, basıklık
- Rejimler arası değişen varyans (Rigobon): Box M testi
- Rigobon özdeğerleri ve önyüklemede şok–değişken eşleşmesinin kararlılığı (12 grup)
- MKT düğümünün ortak şoku yakalaması: kesitsel ortalama şokun MKT şokuyla R²'si
"""

import json

import numpy as np
import pandas as pd
from scipy import stats
from scipy.optimize import linear_sum_assignment
from scipy import linalg

from temel import OUT, PIYASA, block_boot, masks, panel, regimes, var_shocks


def box_m(U, bad):
    g = [U[~bad], U[bad]]
    k = U.shape[1]
    n = [len(x) for x in g]
    Si = [np.cov(x.T) for x in g]
    Sp = sum((ni - 1) * s for ni, s in zip(n, Si)) / (sum(n) - 2)
    M = (sum(n) - 2) * np.linalg.slogdet(Sp)[1] - sum((ni - 1) * np.linalg.slogdet(s)[1] for ni, s in zip(n, Si))
    c = (sum(1 / (ni - 1) for ni in n) - 1 / (sum(n) - 2)) * (2 * k * k + 3 * k - 1) / (6 * (k + 1))
    df = k * (k + 1) / 2
    return float(M * (1 - c)), float(1 - stats.chi2.cdf(M * (1 - c), df))


def assignment(U, bad):
    S1, S2 = np.cov(U[~bad].T), np.cov(U[bad].T)
    lam, V = linalg.eigh(S2, S1)
    B = np.linalg.inv(V).T
    C = np.abs(B) / np.abs(B).max(0, keepdims=True)
    r, c = linear_sum_assignment(-C)
    return lam, lam[c[np.argsort(r)]]  # değişkene eşlenen şokun özdeğeri


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    res = {}
    for pn in ("12grup", "49sektor"):
        Y = panel(pn)
        U, p = var_shocks(Y)
        M = masks(U.index)
        Ut = U[M["train"]]
        jb = {c: stats.jarque_bera(Ut[c]) for c in U.columns}
        jbp = np.array([v.pvalue for v in jb.values()])
        sec = Ut.drop(columns=PIYASA)
        r2 = np.corrcoef(sec.mean(axis=1), Ut[PIYASA])[0, 1] ** 2
        r2_ort = 1 - ((sec.sub(sec.mean(axis=1), axis=0)) ** 2).to_numpy().sum() / (sec ** 2).to_numpy().sum()
        d = {"VAR_p": p, "N": U.shape[1], "T_egitim": int(M["train"].sum()),
             "JB_p<0.01_sayisi": int((jbp < 0.01).sum()), "kosul_N-1": int((jbp < 0.01).sum()) >= U.shape[1] - 1,
             "carpiklik_medyan": float(Ut.skew().median()), "basiklik_fazlasi_medyan": float(Ut.kurt().median()),
             "en_normal_sok": {c: float(v.pvalue) for c, v in sorted(jb.items(), key=lambda x: -x[1].pvalue)[:3]},
             "ortalama_sok_vs_MKT_R2": float(r2), "ortak_ortalamanin_sektor_sok_payi": float(r2_ort)}
        print(f"\n[{pn}] VAR p={p}, N={U.shape[1]}, T={d['T_egitim']}")
        print(f"  JB p<0,01: {d['JB_p<0.01_sayisi']}/{U.shape[1]} (koşul ≥ N−1: {d['kosul_N-1']}) · "
              f"medyan çarpıklık {d['carpiklik_medyan']:.2f}, medyan fazla basıklık {d['basiklik_fazlasi_medyan']:.2f}")
        print(f"  en normal 3 şok (JB p): {d['en_normal_sok']}")
        print(f"  sektör şoklarının kesitsel ortalaması ~ MKT şoku R² = {r2:.3f}; "
              f"kesitsel ortalamanın sektör şoku varyansındaki payı = {r2_ort:.3f}")
        if pn == "12grup":
            R = regimes(U.index)
            for rn, bad in R.items():
                b = bad[M["train"]]
                st, pv = box_m(Ut.to_numpy(), b)
                lam, lam_v = assignment(Ut.to_numpy(), b)
                # önyükleme: eşleşmenin kararlılığı
                X = Ut.to_numpy()
                base = assignment(X, b)
                same = []
                S1, S2 = np.cov(X[~b].T), np.cov(X[b].T)
                lam0, V0 = linalg.eigh(S2, S1)
                B0 = np.linalg.inv(V0).T
                C0 = np.abs(B0) / np.abs(B0).max(0, keepdims=True)
                r0, c0 = linear_sum_assignment(-C0)
                for _ in range(200):
                    ix = block_boot(len(X), 13, rng)
                    Xb, bb = X[ix], b[ix]
                    lamb, Vb = linalg.eigh(np.cov(Xb[bb].T), np.cov(Xb[~bb].T))
                    Bb = np.linalg.inv(Vb).T
                    # bootstrap şoklarını nokta tahmini şoklarına en yakın sütunla eşle (işaret ve ölçek bağımsız)
                    cs = np.abs((Bb / np.linalg.norm(Bb, axis=0)).T @ (B0 / np.linalg.norm(B0, axis=0)))
                    rb, cb = linear_sum_assignment(-cs)
                    Cb = np.abs(Bb) / np.abs(Bb).max(0, keepdims=True)
                    r1, c1 = linear_sum_assignment(-Cb)
                    # değişken → bootstrap şoku → nokta şoku; nokta eşleşmesiyle aynı mı?
                    to_point = dict(zip(rb, cb))
                    same.append(np.mean([to_point[c1[k]] == c0[k] for k in range(len(c0))]))
                d[f"rigobon[{rn}]"] = {"kotu_hafta": int(b.sum()), "BoxM_p": pv, "ozdegerler": np.round(lam, 3).tolist(),
                                       "esleme_kararliligi_ort": float(np.mean(same))}
                print(f"  Rigobon [{rn}]: kötü hafta {int(b.sum())}, Box M p = {pv:.2e}")
                print(f"    özdeğerler (σ²_kötü/σ²_sakin): {np.round(lam, 2).tolist()}")
                print(f"    önyüklemede şok–değişken eşleşmesinin aynı kalma oranı: {np.mean(same):.2f}")
        res[pn] = d
    (OUT / "asama0_on_kosullar.json").write_text(json.dumps(res, ensure_ascii=False, indent=2))
