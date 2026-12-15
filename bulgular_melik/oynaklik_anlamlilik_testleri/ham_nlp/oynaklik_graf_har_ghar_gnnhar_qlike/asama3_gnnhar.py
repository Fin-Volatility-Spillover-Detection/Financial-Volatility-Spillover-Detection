"""Aşama 3: GNNHAR (Makale 2, tek katman) — MSE ve QLIKE ile.

f_i(t) = f_M2,i(t) + Σ_k γ_ik · ReLU( [Σ_j Ŵ_ij X_j(t)] Θ + b )_k
  f_M2  : aynı kayıpla eğitilmiş M2'nin (HAR + ortak) log tahmini, SABİT (ağ M2'den başlar, γ = 0)
  X_j(t): düğüm j'nin son 1, 4, 13 hafta ortalama log RV'si (eğitimden standartlaştırılmış)
  Θ (3×k), b: bütün düğümlerde ortak; γ: her düğümde ayrı
"ortaksız" sürüm: f_M2 yerine f_M1 (yalnızca HAR) — makalelerin kurulumu (S1).
Seçim: graf ve gizli boyut k doğrulama QLIKE'ına göre. Erken durdurma doğrulamada. Son model 5 tohum ortalaması.
Plasebo: seçilen grafın düğüm etiketleri karıştırılır (20 kez, tohum 0), gerçek model tohum 0 ile karşılaştırılır.
"""

import sys
import time

import numpy as np
import pandas as pd
import torch

from asama2_ghar import GRAF, GRAPHS, fit_model, norm_rows
from ortak import HERE, PANELS, common_feats, dm, har, own_feats, qlike, rows

OUT = HERE / "out"
torch.set_num_threads(8)
KS = [3, 6, 9, 16, 32]
rng = np.random.default_rng(0)


def train_gnn(base_f, s2, Xs, Wn, y, R, loss, k, seed, lr=0.01, max_ep=3000, check=10, patience=30):
    torch.manual_seed(seed)
    T, N, _ = Xs.shape
    agg = torch.tensor(np.einsum("ij,tjc->tic", Wn, Xs), dtype=torch.float32)
    base = torch.tensor(base_f, dtype=torch.float32)
    yt = torch.tensor(y, dtype=torch.float32)
    rv = torch.exp(yt)
    Th = torch.nn.Parameter(torch.randn(3, k) / np.sqrt(3))
    b = torch.nn.Parameter(torch.zeros(k))
    g = torch.nn.Parameter(torch.zeros(N, k))
    opt = torch.optim.Adam([Th, b, g], lr=lr)
    fi, vi = torch.tensor(np.where(R["train"])[0]), torch.tensor(np.where(R["val"])[0])
    s2t = torch.tensor(s2, dtype=torch.float32)

    def f_of(idx):
        H = torch.relu(agg[idx] @ Th + b)
        return base[idx] + (H * g).sum(-1)

    def lossf(idx):
        f = f_of(idx)
        if loss == "mse":
            return ((f - yt[idx]) ** 2).mean()
        return (rv[idx] * torch.exp(-f) + f).mean()

    def val_qlike():  # seçim ve erken durdurma ölçütü: doğrulama QLIKE (seviye)
        f = f_of(vi)
        lvl = torch.exp(f + s2t / 2) if loss == "mse" else torch.exp(f)
        x = rv[vi] / lvl
        return (x - torch.log(x) - 1).mean().item()

    best, state, bad, best_ep = np.inf, None, 0, 0
    for ep in range(max_ep):
        opt.zero_grad()
        l = lossf(fi)
        l.backward()
        opt.step()
        if ep % check == 0:
            with torch.no_grad():
                v = val_qlike()
            if v < best - 1e-7:
                best, bad, best_ep = v, 0, ep
                state = [Th.detach().clone(), b.detach().clone(), g.detach().clone()]
            else:
                bad += 1
                if bad >= patience:
                    break
    with torch.no_grad():
        Th.copy_(state[0]); b.copy_(state[1]); g.copy_(state[2])
        f = f_of(torch.arange(T)).numpy()
    level = np.exp(f + s2 / 2) if loss == "mse" else np.exp(f)
    return level, best, best_ep


def qmean(level, y, r):
    return qlike(np.exp(y[r]), level[r])


def run(panel, h, sel_seeds, final_seeds, n_plac):
    Y = PANELS[panel]
    R, tg = rows(Y, h)
    y = np.nan_to_num(tg.to_numpy())
    own, com = own_feats(Y), common_feats()
    L = np.stack([np.nan_to_num(x.to_numpy()) for x in har(Y)], axis=-1)  # T × N × 3
    mu, sd = L[R["train"]].mean(0), L[R["train"]].std(0)
    Xs = (L - mu) / sd
    W = {g: norm_rows(pd.read_csv(GRAF / f"{g}_{panel}.csv", index_col=0).to_numpy()) for g in GRAPHS}
    out, grid = [], []
    lag = 4 if h == 1 else 8
    for loss in ("mse", "qlike"):
        bases = {}
        for bname, feats in (("M1", own), ("M2", [np.column_stack([o, com]) for o in own])):
            F, lvl = fit_model(feats, y, R["train"], loss)
            s2 = np.var((y - F)[R["train"]], axis=0) if loss == "mse" else np.zeros(y.shape[1])
            bases[bname] = (F, s2, lvl)
        # ızgara: graf × k (M2 tabanı)
        for g in GRAPHS:
            for k in KS:
                vals = [train_gnn(bases["M2"][0], bases["M2"][1], Xs, W[g], y, R, loss, k, s)[1:] for s in range(sel_seeds)]
                grid.append({"panel": panel, "h": h, "kayip": loss, "graf": g, "k": k,
                             "val_QLIKE": np.mean([v[0] for v in vals]), "en_iyi_epoch": int(np.mean([v[1] for v in vals]))})
        G = pd.DataFrame([r for r in grid if r["kayip"] == loss and r["panel"] == panel and r["h"] == h])
        bsel = G.loc[G.val_QLIKE.idxmin()]
        gs, ks = bsel.graf, int(bsel.k)
        best_per_graph = G.loc[G.groupby("graf").val_QLIKE.idxmin()].set_index("graf")
        # son modeller
        fin = {}
        fin["M1"], fin["M2"] = bases["M1"][2], bases["M2"][2]
        fin[f"GNNHAR-{gs} (seçilen)"] = np.mean([train_gnn(bases["M2"][0], bases["M2"][1], Xs, W[gs], y, R, loss, ks, s)[0]
                                              for s in range(final_seeds)], axis=0)
        fin[f"GNNHAR-{gs} ortaksız"] = np.mean([train_gnn(bases["M1"][0], bases["M1"][1], Xs, W[gs], y, R, loss, ks, s)[0]
                                              for s in range(final_seeds)], axis=0)
        for g in GRAPHS:  # S4: her grafın doğrulamada en iyi k'sı, tek tohum (keşif)
            fin[f"GNNHAR-{g} (k={int(best_per_graph.loc[g, 'k'])}, 1 tohum)"] = train_gnn(
                bases["M2"][0], bases["M2"][1], Xs, W[g], y, R, loss, int(best_per_graph.loc[g, "k"]), 0)[0]
        for part in ("val", "test"):
            q = {n: qmean(v, y, R[part]) for n, v in fin.items()}
            for n in fin:
                st, pv = dm(q["M2"].mean(1), q[n].mean(1), lag) if n != "M2" else (np.nan, np.nan)
                st1, pv1 = dm(q["M1"].mean(1), q[n].mean(1), lag) if n != "M1" else (np.nan, np.nan)
                out.append({"panel": panel, "h": h, "kayip": loss, "bolum": part, "model": n, "graf": gs, "k": ks,
                            "QLIKE": q[n].mean(), "oran_M1": q[n].mean() / q["M1"].mean(),
                            "oran_M2": q[n].mean() / q["M2"].mean(), "p_vs_M2": pv, "p_vs_M1": pv1})
        # plasebo (seçilen graf ve k, tohum 0)
        real0 = train_gnn(bases["M2"][0], bases["M2"][1], Xs, W[gs], y, R, loss, ks, 0)[0]
        m2q = {p: qmean(fin["M2"], y, R[p]).mean() for p in ("val", "test")}
        realg = {p: 1 - qmean(real0, y, R[p]).mean() / m2q[p] for p in m2q}
        pg = {"val": [], "test": []}
        for _ in range(n_plac):
            P = rng.permutation(Y.shape[1])
            lv = train_gnn(bases["M2"][0], bases["M2"][1], Xs, W[gs][np.ix_(P, P)], y, R, loss, ks, 0)[0]
            for p in m2q:
                pg[p].append(1 - qmean(lv, y, R[p]).mean() / m2q[p])
        for p in m2q:
            a = np.array(pg[p])
            out.append({"panel": panel, "h": h, "kayip": loss, "bolum": p, "model": "PLASEBO", "graf": gs, "k": ks,
                        "gercek_kazanc_tohum0": realg[p], "plasebo_ort": a.mean(), "plasebo_95": np.quantile(a, .95),
                        "plasebo_p": ((a >= realg[p]).sum() + 1) / (len(a) + 1)})
        np.savez_compressed(OUT / f"gnnhar_tahmin_{panel}_h{h}_{loss}.npz", y=y,
                            **{n: v for n, v in fin.items()}, **{f"rows_{kk}": v for kk, v in R.items()})
    return out, grid


if __name__ == "__main__":
    t0 = time.time()
    cfg = {"12grup": (2, 5, 20), "49sektor": (1, 5, 20)}
    allo, allg = [], []
    for panel in PANELS:
        for h in (1, 4):
            o, g = run(panel, h, *cfg[panel])
            allo += o
            allg += g
            print(f"[{panel} h={h}] bitti ({(time.time() - t0) / 60:.1f} dk)", flush=True)
            pd.DataFrame(allo).to_csv(OUT / "asama3_gnnhar.csv", index=False, float_format="%.5f")
            pd.DataFrame(allg).to_csv(OUT / "asama3_gnnhar_izgara.csv", index=False, float_format="%.5f")
    res = pd.DataFrame(allo)
    pd.set_option("display.width", 220)
    for (panel, h, loss), g in res.groupby(["panel", "h", "kayip"], sort=False):
        sel = g[g.model != "PLASEBO"]
        print(f"\n[{panel} · h={h} · {loss}] seçilen graf {sel.graf.iloc[0]}, k={sel.k.iloc[0]}")
        print(sel.pivot_table(index="model", columns="bolum", values=["oran_M1", "oran_M2", "p_vs_M2"], sort=False)
              .round(4).to_string())
        pl = g[g.model == "PLASEBO"][["bolum", "gercek_kazanc_tohum0", "plasebo_ort", "plasebo_95", "plasebo_p"]]
        print("plasebo:\n" + pl.round(4).to_string(index=False))
    print(f"\nBitti: {(time.time() - t0) / 60:.1f} dk")
