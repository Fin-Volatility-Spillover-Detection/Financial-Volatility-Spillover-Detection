"""Aşama 2: GNNHAR-blok (49 sektör), M2'nin üstüne. Plan: bulgular_melik/12_plan_blok_graf.md

Graflar: blok_el, blok_veri, tam (karşılaştırma). k ∈ {3, 6, 9, 16, 32} doğrulama QLIKE'ına göre (1 tohum), son model 5 tohum.
Plasebo: blok_el, düğüm etiketleri karıştırılmış (20, tohum 0). h = 1 ve 4, MSE ve QLIKE kaybı.
"""

import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "oynaklik_graf_har_ghar_gnnhar_qlike"))
from asama2_ghar import fit_model, norm_rows  # noqa: E402
from asama3_gnnhar import KS, qmean, train_gnn  # noqa: E402
from ortak import PANELS, common_feats, dm, har, own_feats, rows  # noqa: E402

OUT = HERE / "out"

if __name__ == "__main__":
    t0 = time.time()
    rng = np.random.default_rng(0)
    Y = PANELS["49sektor"]
    N = Y.shape[1]
    G = {g: pd.read_csv(OUT / f"graf_{g}.csv", index_col=0).to_numpy() for g in ("blok_el", "blok_veri")}
    G["tam"] = np.ones((N, N)) - np.eye(N)
    W = {g: norm_rows(v) for g, v in G.items()}
    own, com = own_feats(Y), common_feats()
    L = np.stack([np.nan_to_num(x.to_numpy()) for x in har(Y)], axis=-1)
    out, grid = [], []
    for h in (1, 4):
        R, tg = rows(Y, h)
        y = np.nan_to_num(tg.to_numpy())
        mu, sd = L[R["train"]].mean(0), L[R["train"]].std(0)
        Xs = (L - mu) / sd
        lag = 4 if h == 1 else 8
        for loss in ("qlike", "mse"):
            F, lvl = fit_model([np.column_stack([o, com]) for o in own], y, R["train"], loss)
            s2 = np.var((y - F)[R["train"]], axis=0) if loss == "mse" else np.zeros(N)
            fin = {"M2": lvl}
            ksel = {}
            for g in W:
                vals = {k: train_gnn(F, s2, Xs, W[g], y, R, loss, k, 0)[1] for k in KS}
                ksel[g] = min(vals, key=vals.get)
                for k, v in vals.items():
                    grid.append({"h": h, "kayip": loss, "graf": g, "k": k, "val_QLIKE": v})
                fin[f"GNNHAR-{g}"] = np.mean([train_gnn(F, s2, Xs, W[g], y, R, loss, ksel[g], s)[0] for s in range(5)], 0)
                print(f"  [h={h} {loss}] {g} k={ksel[g]} ({(time.time() - t0) / 60:.1f} dk)", flush=True)
            for part in ("val", "test"):
                q = {n: qmean(v, y, R[part]) for n, v in fin.items()}
                for n in fin:
                    _, pv = dm(q["M2"].mean(1), q[n].mean(1), lag) if n != "M2" else (np.nan, np.nan)
                    _, pt = dm(q["GNNHAR-tam"].mean(1), q[n].mean(1), lag) if n not in ("M2", "GNNHAR-tam") \
                        else (np.nan, np.nan)
                    out.append({"h": h, "kayip": loss, "bolum": part, "model": n, "k": ksel.get(n.split("-")[-1]),
                                "QLIKE": q[n].mean(), "oran_M2": q[n].mean() / q["M2"].mean(), "p_vs_M2": pv,
                                "oran_tam": q[n].mean() / q["GNNHAR-tam"].mean(), "p_vs_tam": pt})
            m2q = {p: qmean(lvl, y, R[p]).mean() for p in ("val", "test")}
            real0 = train_gnn(F, s2, Xs, W["blok_el"], y, R, loss, ksel["blok_el"], 0)[0]
            rg = {p: 1 - qmean(real0, y, R[p]).mean() / m2q[p] for p in m2q}
            pg = {"val": [], "test": []}
            for _ in range(20):
                P = rng.permutation(N)
                lv = train_gnn(F, s2, Xs, norm_rows(G["blok_el"][np.ix_(P, P)]), y, R, loss, ksel["blok_el"], 0)[0]
                for p in pg:
                    pg[p].append(1 - qmean(lv, y, R[p]).mean() / m2q[p])
            for p in pg:
                a = np.array(pg[p])
                out.append({"h": h, "kayip": loss, "bolum": p, "model": "PLASEBO (blok_el)", "k": ksel["blok_el"],
                            "gercek_kazanc_tohum0": rg[p], "plasebo_ort": a.mean(), "plasebo_95": np.quantile(a, .95),
                            "plasebo_p": ((a >= rg[p]).sum() + 1) / (len(a) + 1)})
            print(f"  [h={h} {loss}] plasebo bitti ({(time.time() - t0) / 60:.1f} dk)", flush=True)
            pd.DataFrame(out).to_csv(OUT / "asama2_gnnhar_blok.csv", index=False, float_format="%.5f")
            pd.DataFrame(grid).to_csv(OUT / "asama2_gnnhar_blok_izgara.csv", index=False, float_format="%.5f")
    t = pd.DataFrame(out)
    pd.set_option("display.width", 220)
    for (h, loss), g in t.groupby(["h", "kayip"], sort=False):
        s = g[~g.model.str.startswith("PLASEBO")]
        print(f"\n[49 sektör · h={h} · {loss}]")
        print(s.pivot_table(index="model", columns="bolum", values=["oran_M2", "p_vs_M2", "p_vs_tam"], sort=False)
              .round(4).to_string())
        print(g[g.model.str.startswith("PLASEBO")][["bolum", "gercek_kazanc_tohum0", "plasebo_ort", "plasebo_95",
                                                     "plasebo_p"]].round(4).to_string(index=False))
    print(f"\nBitti: {(time.time() - t0) / 60:.1f} dk")
