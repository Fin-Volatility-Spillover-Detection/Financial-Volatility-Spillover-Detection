"""Ek kontrol (SONRADAN eklendi, plan değişiklik kaydında): 49 sektörde bulunan aynı hafta yapısı
belirli sektör çiftlerinden mi, yoksa alt sektör (grup) ortak faktöründen mi geliyor?

C1g = C1 + aynı gruptaki diğer sektörlerin ortalama şoku (i hariç, aynı hafta; 12 grup tanımı group_dy.GROUPS)
C2g = C1g + LiNGAM ebeveynleri · C2g_dis = C1g + yalnızca BAŞKA gruptaki LiNGAM ebeveynleri
Plasebo: C2g, karıştırılmış LiNGAM grafı (100).
"""

import numpy as np
import pandas as pd

from temel import OUT, PIYASA, dm, gdy, masks, panel, var_shocks

if __name__ == "__main__":
    rng = np.random.default_rng(0)
    Ud, _ = var_shocks(panel("49sektor"))
    cols = list(Ud.columns)
    U, M = Ud.to_numpy(), masks(Ud.index)
    grp = {s: g for g, ss in gdy.GROUPS.items() for s in ss} | {"Other": "Other"}
    sec = [k for k, c in enumerate(cols) if c != PIYASA]
    B = pd.read_csv(OUT / "lingam_B_49sektor.csv", index_col=0).to_numpy()
    Bs = np.abs(B) > 0
    mk = U[:, cols.index(PIYASA)]

    def pred(i, extra, use_group=True):
        others = [k for k in sec if k != i]
        same = [k for k in others if grp[cols[k]] == grp[cols[i]]]
        Z = [np.ones(len(U)), mk, U[:, others].mean(1)]
        if use_group and same:
            Z.append(U[:, same].mean(1))
        X = np.column_stack(Z + ([U[:, extra]] if len(extra) else []))
        b = np.linalg.lstsq(X[M["train"]], U[M["train"], i], rcond=None)[0]
        return X @ b

    def run(W, use_group=True, only_out=False):
        out = []
        for i in sec:
            par = [j for j in sec if j != i and W[i, j]]
            if only_out:
                par = [j for j in par if grp[cols[j]] != grp[cols[i]]]
            out.append(pred(i, par, use_group))
        return np.column_stack(out)

    Z0 = np.zeros((len(cols), len(cols)), bool)
    P = {"C1 (MKT + ortalama)": run(Z0, False), "C2 (C1 + ebeveyn)": run(Bs, False),
         "C1g (C1 + grup ortalaması)": run(Z0), "C2g (C1g + ebeveyn)": run(Bs),
         "C2g_dis (C1g + başka gruptaki ebeveyn)": run(Bs, only_out=True)}
    us = U[:, sec]
    res = []
    for part in ("val", "test"):
        r = M[part]
        L = {k: ((us[r] - v[r]) ** 2).mean(1) for k, v in P.items()}
        for k in P:
            ref = "C1g (C1 + grup ortalaması)"
            _, pv = dm(L[ref], L[k]) if k != ref else (np.nan, np.nan)
            _, p1 = dm(L["C1 (MKT + ortalama)"], L[k]) if k != "C1 (MKT + ortalama)" else (np.nan, np.nan)
            res.append({"bolum": part, "model": k, "R2_vs_sifir": 1 - L[k].mean() / (us[r] ** 2).mean(),
                        "oran_C1": L[k].mean() / L["C1 (MKT + ortalama)"].mean(),
                        "oran_C1g": L[k].mean() / L[ref].mean(), "p_vs_C1": p1, "p_vs_C1g": pv})
    sub = Bs[np.ix_(sec, sec)]
    c1g = {p: ((us[M[p]] - P["C1g (C1 + grup ortalaması)"][M[p]]) ** 2).mean() for p in ("val", "test")}
    real = {p: 1 - ((us[M[p]] - P["C2g (C1g + ebeveyn)"][M[p]]) ** 2).mean() / c1g[p] for p in c1g}
    pg = {"val": [], "test": []}
    for _ in range(100):
        perm = rng.permutation(len(sec))
        W = np.zeros_like(Bs)
        W[np.ix_(sec, sec)] = sub[np.ix_(perm, perm)]
        Pp = run(W)
        for p in pg:
            pg[p].append(1 - ((us[M[p]] - Pp[M[p]]) ** 2).mean() / c1g[p])
    for p in pg:
        a = np.array(pg[p])
        res.append({"bolum": p, "model": "PLASEBO (C2g, karıştırılmış)", "gercek_kazanc": real[p], "plasebo_ort": a.mean(),
                    "plasebo_95": np.quantile(a, .95), "plasebo_p": ((a >= real[p]).sum() + 1) / (len(a) + 1)})
    t = pd.DataFrame(res)
    t.to_csv(OUT / "asama5_ek_grup_faktoru.csv", index=False, float_format="%.5f")
    pd.set_option("display.width", 250)
    s = t[~t.model.str.startswith("PLASEBO")]
    print(s.pivot_table(index="model", columns="bolum", values=["R2_vs_sifir", "oran_C1g", "p_vs_C1", "p_vs_C1g"],
                        sort=False).round(4).to_string())
    print(t[t.model.str.startswith("PLASEBO")][["bolum", "gercek_kazanc", "plasebo_ort", "plasebo_95", "plasebo_p"]]
          .round(4).to_string(index=False))
    n_in = sum(1 for i in sec for j in sec if i != j and Bs[i, j] and grp[cols[i]] == grp[cols[j]])
    print(f"\nLiNGAM ebeveyn kenarı: {int(sub.sum())}, aynı grup içinde: {n_in} "
          f"(rastgele beklenen ≈ {sub.sum() * np.mean([grp[cols[i]] == grp[cols[j]] for i in sec for j in sec if i != j]):.0f})")
