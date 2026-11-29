"""Aşama 4: aynı hafta graf modeli (GNN). TAHMİN DEĞİL, yapı testi (Aşama 3'ün doğrusal olmayan sürümü).

f_i(t) = C1_i(t) + Σ_k γ_ik · H2_ik(t)
  H1 = ReLU(x_i Θ1 + b1), H2 = ReLU(H1 Θ2 + b2), gizli boyut 16; Θ ortak, γ düğüme özgü (sıfırdan başlar)
  x_i(t) = [Σ_j Ŵ_ij u_j,t ; MKT şoku ; diğer sektörlerin ortalama şoku]  (Ŵ satır normalize)
  C1_i: Aşama 3'ün doğrusal çıtası (eğitimden OLS, sabit)
MSE, Adam (lr 0,01), doğrulama MSE'sine göre erken durdurma, 5 tohum ortalaması.
Graflar: LiNGAM ebeveyn, Aşama 1 yönsüz komşu, tam graf; plasebo: LiNGAM grafı düğüm etiketleri karıştırılmış (20, tohum 0).
Başarı: gerçek graf testte C1'den (DM p < 0,05) ve tam graftan iyi, plasebo p < 0,05.
"""

import os
import sys

import numpy as np
import pandas as pd
import torch

from asama3_yapi_testi import run_graph
from temel import OUT, PIYASA, dm, masks, panel, var_shocks

torch.set_num_threads(8)
NPLAC = int(os.environ.get("NPLAC", 20))  # 100: sonradan eklenen hassas plasebo (plan değişiklik kaydı)


def norm_rows(W):
    s = W.sum(1, keepdims=True)
    return np.divide(W, s, out=np.zeros_like(W, dtype=float), where=s > 0)


def train(Xf, base, y, M, seed, k=16, lr=0.01, max_ep=3000, check=10, patience=30):
    torch.manual_seed(seed)
    X = torch.tensor(Xf, dtype=torch.float32)
    bt, yt = torch.tensor(base, dtype=torch.float32), torch.tensor(y, dtype=torch.float32)
    N = y.shape[1]
    T1 = torch.nn.Parameter(torch.randn(X.shape[-1], k) / np.sqrt(X.shape[-1]))
    b1 = torch.nn.Parameter(torch.zeros(k))
    T2 = torch.nn.Parameter(torch.randn(k, k) / np.sqrt(k))
    b2 = torch.nn.Parameter(torch.zeros(k))
    g = torch.nn.Parameter(torch.zeros(N, k))
    ps = [T1, b1, T2, b2, g]
    opt = torch.optim.Adam(ps, lr=lr)
    tr, va = torch.tensor(np.where(M["train"])[0]), torch.tensor(np.where(M["val"])[0])

    def f(idx):
        H = torch.relu(torch.relu(X[idx] @ T1 + b1) @ T2 + b2)
        return bt[idx] + (H * g).sum(-1)

    best, state, bad = np.inf, None, 0
    for ep in range(max_ep):
        opt.zero_grad()
        l = ((f(tr) - yt[tr]) ** 2).mean()
        l.backward()
        opt.step()
        if ep % check == 0:
            with torch.no_grad():
                v = ((f(va) - yt[va]) ** 2).mean().item()
            if v < best - 1e-8:
                best, bad, state = v, 0, [p.detach().clone() for p in ps]
            else:
                bad += 1
                if bad >= patience:
                    break
    with torch.no_grad():
        for p, s in zip(ps, state):
            p.copy_(s)
        return f(torch.arange(len(y))).numpy()


if __name__ == "__main__":
    panels = sys.argv[1:] or ["12grup", "49sektor"]
    rng = np.random.default_rng(0)
    res = []
    for pn in panels:
        Ud, _ = var_shocks(panel(pn))
        cols = list(Ud.columns)
        U, M = Ud.to_numpy(), masks(Ud.index)
        sec = [k for k, c in enumerate(cols) if c != PIYASA]
        N = len(sec)
        us, mk = U[:, sec], U[:, cols.index(PIYASA)]
        loo = (us.sum(1, keepdims=True) - us) / (N - 1)
        base = run_graph(U, M, cols, sec, {})
        B = pd.read_csv(OUT / f"lingam_B_{pn}.csv", index_col=0).to_numpy()[np.ix_(sec, sec)]
        Wl = (np.abs(B) > 0).astype(float)
        Wk = pd.read_csv(OUT / f"komsu_{pn}.csv", index_col=0).to_numpy().astype(float)
        Wf = np.ones((N, N)) - np.eye(N)

        def feats(W):
            agg = us @ norm_rows(W).T  # T × N
            return np.stack([agg, np.repeat(mk[:, None], N, 1), loo], -1)

        def model(W, seeds):
            return np.mean([train(feats(W), base, us, M, s) for s in seeds], axis=0)

        P = {"C1 (çıta)": base}
        for name, W in (("GNN LiNGAM ebeveyn", Wl), ("GNN yönsüz komşu", Wk), ("GNN tam graf", Wf)):
            P[name] = model(W, range(5))
            print(f"  [{pn}] {name} bitti", flush=True)
        for part in ("val", "test"):
            r = M[part]
            L = {k: ((us[r] - v[r]) ** 2).mean(1) for k, v in P.items()}
            for k in P:
                st, pv = dm(L["C1 (çıta)"], L[k]) if k != "C1 (çıta)" else (np.nan, np.nan)
                st2, pv2 = dm(L["GNN tam graf"], L[k]) if k not in ("GNN tam graf", "C1 (çıta)") else (np.nan, np.nan)
                res.append({"panel": pn, "bolum": part, "model": k, "MSE": L[k].mean(),
                            "oran_C1": L[k].mean() / L["C1 (çıta)"].mean(), "p_vs_C1": pv, "p_vs_tam": pv2})
        real = train(feats(Wl), base, us, M, 0)
        c1 = {p: ((us[M[p]] - base[M[p]]) ** 2).mean() for p in ("val", "test")}
        rg = {p: 1 - ((us[M[p]] - real[M[p]]) ** 2).mean() / c1[p] for p in c1}
        pg = {"val": [], "test": []}
        for _ in range(NPLAC):
            perm = rng.permutation(N)
            pr = train(feats(Wl[np.ix_(perm, perm)]), base, us, M, 0)
            for p in pg:
                pg[p].append(1 - ((us[M[p]] - pr[M[p]]) ** 2).mean() / c1[p])
        for p in pg:
            a = np.array(pg[p])
            res.append({"panel": pn, "bolum": p, "model": "PLASEBO (GNN LiNGAM, karıştırılmış)",
                        "gercek_kazanc_tohum0": rg[p], "plasebo_ort": a.mean(), "plasebo_95": np.quantile(a, .95),
                        "plasebo_p": ((a >= rg[p]).sum() + 1) / (len(a) + 1)})
        print(f"  [{pn}] plasebo bitti", flush=True)
    t = pd.DataFrame(res)
    old = OUT / ("asama4_gnn.csv" if NPLAC == 20 else f"asama4_gnn_plasebo{NPLAC}.csv")
    if old.exists() and len(panels) == 1:
        t = pd.concat([pd.read_csv(old).query("panel not in @panels"), t])
    t.to_csv(old, index=False, float_format="%.5f")
    pd.set_option("display.width", 250)
    for pn, g in t.groupby("panel", sort=False):
        s = g[~g.model.str.startswith("PLASEBO")]
        print(f"\n[{pn}]")
        print(s.pivot_table(index="model", columns="bolum", values=["oran_C1", "p_vs_C1", "p_vs_tam"], sort=False)
              .round(4).to_string())
        print(g[g.model.str.startswith("PLASEBO")][["bolum", "gercek_kazanc_tohum0", "plasebo_ort", "plasebo_95",
                                                     "plasebo_p"]].round(4).to_string(index=False))
