"""Aşama 3: yapı testi (doğrusal, dönem dışı). TAHMİN DEĞİL: aynı haftanın diğer şokları verilmişken i'nin şoku.

Hedef: sektör i'nin aynı hafta şoku u_i,t (VAR artığı, katsayılar eğitimden). Bütün katsayılar eğitimden (OLS).
C0 sıfır · C1 MKT şoku + diğer sektör şoklarının ortalaması (i hariç)
C2 C1 + LiNGAM ebeveynleri · C2r C1 + LiNGAM çocukları · C4 C1 + Aşama 1 komşuları · C5 C1 + bütün diğer sektörler
Plasebo: C2, düğüm etiketleri karıştırılmış LiNGAM grafı (W → PWPᵀ), 100 tekrar.
H2b: C2 testte C1'den iyi (DM p < 0,05) ve plasebo p < 0,05.
"""

import sys

import numpy as np
import pandas as pd

from temel import OUT, PIYASA, dm, masks, panel, var_shocks


def fit_predict(U, M, i, others, cols):
    sec = [k for k, c in enumerate(cols) if c != PIYASA and k != i]
    base = np.column_stack([U[:, cols.index(PIYASA)], U[:, sec].mean(1)])
    X = np.column_stack([np.ones(len(U)), base] + ([U[:, others]] if len(others) else []))
    tr = M["train"]
    b = np.linalg.lstsq(X[tr], U[tr, i], rcond=None)[0]
    return X @ b


def run_graph(U, M, cols, sec_idx, parents):
    """parents: {i: [j, ...]} (sütun indeksleri). Dönüş: T × N_sec tahmin."""
    return np.column_stack([fit_predict(U, M, i, parents.get(i, []), cols) for i in sec_idx])


def losses(U, P, sec_idx, part, M):
    r = M[part]
    return ((U[r][:, sec_idx] - P[r]) ** 2).mean(1)


if __name__ == "__main__":
    panels = sys.argv[1:] or ["12grup", "49sektor"]
    rng = np.random.default_rng(0)
    res = []
    for pn in panels:
        Ud, _ = var_shocks(panel(pn))
        cols = list(Ud.columns)
        U, M = Ud.to_numpy(), masks(Ud.index)
        sec_idx = [k for k, c in enumerate(cols) if c != PIYASA]
        B = pd.read_csv(OUT / f"lingam_B_{pn}.csv", index_col=0).to_numpy()
        Bs = (np.abs(B) > 0)
        A = pd.read_csv(OUT / f"komsu_{pn}.csv", index_col=0)
        Aful = np.zeros((len(cols), len(cols)))
        ii = [cols.index(c) for c in A.columns]
        Aful[np.ix_(ii, ii)] = A.to_numpy()

        def from_adj(W):
            return {i: [j for j in sec_idx if j != i and W[i, j]] for i in sec_idx}

        graphs = {
            "C1 (çıta: MKT + ortalama)": {},
            "C2 (LiNGAM ebeveyn)": from_adj(Bs),
            "C2r (LiNGAM çocuk)": from_adj(Bs.T),
            "C4 (yönsüz komşu)": from_adj(Aful),
            "C5 (bütün sektörler)": {i: [j for j in sec_idx if j != i] for i in sec_idx},
        }
        print(f"\n[{pn}] ebeveyn sayısı ort. {np.mean([len(v) for v in graphs['C2 (LiNGAM ebeveyn)'].values()]):.2f}, "
              f"komşu ort. {np.mean([len(v) for v in graphs['C4 (yönsüz komşu)'].values()]):.2f}", flush=True)
        P = {k: run_graph(U, M, cols, sec_idx, g) for k, g in graphs.items()}
        P["C0 (sıfır)"] = np.zeros((len(U), len(sec_idx)))
        for part in ("val", "test"):
            L = {k: losses(U, v, sec_idx, part, M) for k, v in P.items()}
            for k in P:
                st, pv = dm(L["C1 (çıta: MKT + ortalama)"], L[k]) if not k.startswith("C1") else (np.nan, np.nan)
                res.append({"panel": pn, "bolum": part, "model": k, "MSE": L[k].mean(),
                            "R2_vs_sifir": 1 - L[k].mean() / L["C0 (sıfır)"].mean(),
                            "oran_C1": L[k].mean() / L["C1 (çıta: MKT + ortalama)"].mean(), "p_vs_C1": pv})
        # plasebo
        sub = Bs[np.ix_(sec_idx, sec_idx)]
        real = {p: 1 - losses(U, P["C2 (LiNGAM ebeveyn)"], sec_idx, p, M).mean()
                / losses(U, P["C1 (çıta: MKT + ortalama)"], sec_idx, p, M).mean() for p in ("val", "test")}
        pg = {"val": [], "test": []}
        for _ in range(100):
            perm = rng.permutation(len(sec_idx))
            W = np.zeros_like(Bs)
            W[np.ix_(sec_idx, sec_idx)] = sub[np.ix_(perm, perm)]
            Pp = run_graph(U, M, cols, sec_idx, from_adj(W))
            for p in pg:
                pg[p].append(1 - losses(U, Pp, sec_idx, p, M).mean()
                             / losses(U, P["C1 (çıta: MKT + ortalama)"], sec_idx, p, M).mean())
        for p in pg:
            a = np.array(pg[p])
            res.append({"panel": pn, "bolum": p, "model": "PLASEBO (C2, karıştırılmış)", "gercek_kazanc": real[p],
                        "plasebo_ort": a.mean(), "plasebo_95": np.quantile(a, .95),
                        "plasebo_p": ((a >= real[p]).sum() + 1) / (len(a) + 1)})
    t = pd.DataFrame(res)
    old = OUT / "asama3_yapi_testi.csv"
    if old.exists() and len(panels) == 1:
        t = pd.concat([pd.read_csv(old).query("panel not in @panels"), t])
    t.to_csv(old, index=False, float_format="%.5f")
    pd.set_option("display.width", 250)
    for pn, g in t.groupby("panel", sort=False):
        s = g[~g.model.str.startswith("PLASEBO")]
        print(f"\n[{pn}]")
        print(s.pivot_table(index="model", columns="bolum", values=["R2_vs_sifir", "oran_C1", "p_vs_C1"], sort=False)
              .round(4).to_string())
        print(g[g.model.str.startswith("PLASEBO")][["bolum", "gercek_kazanc", "plasebo_ort", "plasebo_95", "plasebo_p"]]
              .round(4).to_string(index=False))
