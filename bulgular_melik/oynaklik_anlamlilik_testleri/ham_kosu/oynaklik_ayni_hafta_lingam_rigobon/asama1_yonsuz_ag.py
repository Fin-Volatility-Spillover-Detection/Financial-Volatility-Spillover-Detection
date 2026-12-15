"""Aşama 1: yönsüz aynı hafta ağı (şokların kısmi korelasyonu), anlamlılık ve kararlılık.

12 grup: örnek kovaryansın tersi, Fisher z + Benjamini–Hochberg (%5), MKT düğümü dahil.
49 sektör: Graphical Lasso (eğitim içi 5 katlı çapraz doğrulama), MKT düğümü dahil.
Kararlılık: kısmi korelasyonların köşegen dışı elemanları; Spearman (a) 1985–98 vs 1999–2012, (b) eğitim vs 2013–2026.
Kaydedilen komşuluk (yalnızca sektör düğümleri, eğitimden): out/komsu_{panel}.csv (simetrik 0/1).
"""

import numpy as np
import pandas as pd
from scipy import stats
from sklearn.covariance import GraphicalLassoCV

from temel import OUT, PIYASA, bh, m2_shocks, masks, offdiag, panel, partial_corr, pc_pvalues, var_shocks


def pcorr(U, method):
    if method == "tam":
        return partial_corr(U)
    m = GraphicalLassoCV(cv=5, max_iter=500).fit((U - U.mean(0)) / U.std(0))
    P = m.precision_
    d = np.sqrt(np.diag(P))
    R = -P / np.outer(d, d)
    np.fill_diagonal(R, 1)
    return R


def block(pn, shocks, with_mkt, method, label, save=False):
    Y = panel(pn, with_mkt)
    U = var_shocks(Y)[0] if shocks == "VAR" else m2_shocks(Y)
    M = masks(U.index)
    X = {k: U[M[k]].to_numpy() for k in ("train", "yari1", "yari2", "sonra")}
    R = {k: pcorr(v, method) for k, v in X.items()}
    cols = list(U.columns)
    sec = [i for i, c in enumerate(cols) if c != PIYASA]
    Rs = {k: v[np.ix_(sec, sec)] for k, v in R.items()}
    if method == "tam":
        pv = offdiag(pc_pvalues(R["train"], len(X["train"])))
        iu = np.triu_indices(len(cols), 1)
        sig = bh(pv)
        A = np.zeros((len(cols), len(cols)))
        A[iu[0][sig], iu[1][sig]] = 1
        A = A + A.T
    else:
        A = (np.abs(R["train"]) > 1e-8).astype(float)
        np.fill_diagonal(A, 0)
    As = A[np.ix_(sec, sec)]
    n_edge = int(offdiag(As).sum())
    rho_a = stats.spearmanr(offdiag(Rs["yari1"]), offdiag(Rs["yari2"]))[0]
    rho_b = stats.spearmanr(offdiag(Rs["train"]), offdiag(Rs["sonra"]))[0]
    # anlamlı kenarlarda işaret uyumu (eğitim vs sonra)
    e = offdiag(As) > 0
    sign_b = float(np.mean(np.sign(offdiag(Rs["train"])[e]) == np.sign(offdiag(Rs["sonra"])[e]))) if e.any() else np.nan
    mkt_edges = int(A[cols.index(PIYASA)].sum()) if with_mkt else np.nan
    row = {"panel": pn, "varyant": label, "kenar_sayisi(sektor)": n_edge, "olasi_kenar": len(offdiag(As)),
           "MKT_kenari": mkt_edges, "spearman_yarilar": rho_a, "spearman_egitim_vs_sonra": rho_b,
           "isaret_uyumu_anlamli_kenar(egitim_vs_sonra)": sign_b,
           "ort_|kismi_kor|_anlamli": float(np.abs(offdiag(Rs["train"])[e]).mean()) if e.any() else np.nan}
    if save:
        names = [cols[i] for i in sec]
        pd.DataFrame(As, names, names).to_csv(OUT / f"komsu_{pn}.csv")
        pd.DataFrame(Rs["train"], names, names).to_csv(OUT / f"kismi_kor_egitim_{pn}.csv", float_format="%.4f")
        pd.DataFrame(Rs["sonra"], names, names).to_csv(OUT / f"kismi_kor_2013_2026_{pn}.csv", float_format="%.4f")
        top = sorted(((abs(Rs["train"][i, j]), names[i], names[j], Rs["train"][i, j], Rs["sonra"][i, j])
                      for i in range(len(names)) for j in range(i + 1, len(names)) if As[i, j]), reverse=True)[:12]
        print(f"\n  [{pn}] en güçlü anlamlı kenarlar (eğitim kısmi kor. → 2013–2026):")
        for _, a, b, r1, r2 in top:
            print(f"    {a:22s} – {b:22s} {r1:+.3f} → {r2:+.3f}")
    return row


if __name__ == "__main__":
    rows = [
        block("12grup", "VAR", True, "tam", "ana (VAR şokları + MKT)", save=True),
        block("12grup", "VAR", False, "tam", "MKT yok"),
        block("12grup", "M2", True, "tam", "M2 artıkları + MKT"),
        block("49sektor", "VAR", True, "glasso", "ana (VAR şokları + MKT, glasso)", save=True),
        block("49sektor", "M2", True, "glasso", "M2 artıkları + MKT, glasso"),
    ]
    t = pd.DataFrame(rows)
    t.to_csv(OUT / "asama1_yonsuz_ag.csv", index=False, float_format="%.4f")
    pd.set_option("display.width", 250)
    print("\n" + t.round(3).to_string(index=False))
    a = t.iloc[0]
    ok = a["kenar_sayisi(sektor)"] >= 5 and a["spearman_yarilar"] >= 0.5 and a["spearman_egitim_vs_sonra"] >= 0.5
    print(f"\nH1′ (12 grup, ana): {'SAĞLANDI' if ok else 'SAĞLANMADI'}")
