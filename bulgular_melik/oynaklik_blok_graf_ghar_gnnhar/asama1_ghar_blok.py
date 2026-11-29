"""Aşama 1: blok graflar ve GHAR-blok (doğrusal), 49 sektör. Plan: bulgular_melik/12_plan_blok_graf.md

blok_el  : aynı elle kurulmuş grupta olan sektörler (group_dy.GROUPS); Other grupsuz
blok_veri: eğitim M2 artıklarının (h = 1) korelasyonundan ortalama bağlantılı hiyerarşik kümeleme, 12 küme
GHAR-blok = M2 girdileri + Ŵ · (son 1, 4, 13 hafta log RV). MSE ve QLIKE kaybı, h = 1 ve 4.
Plasebo: blok_el, düğüm etiketleri karıştırılmış (100).
"""

import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.cluster.hierarchy import fcluster, linkage
from scipy.spatial.distance import squareform

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "oynaklik_graf_har_ghar_gnnhar_qlike"))
from asama2_ghar import evaluate, fit_model, graph_feats, norm_rows  # noqa: E402
from ortak import PANELS, common_feats, dm, gdy, har, own_feats, rows  # noqa: E402

OUT = HERE / "out"
OUT.mkdir(exist_ok=True)
Y = PANELS["49sektor"]
NAMES = list(Y.columns)


def blocks_hand():
    grp = {s: g for g, ss in gdy.GROUPS.items() for s in ss}
    N = len(NAMES)
    W = np.zeros((N, N))
    for i, a in enumerate(NAMES):
        for j, b in enumerate(NAMES):
            if i != j and a in grp and b in grp and grp[a] == grp[b]:
                W[i, j] = 1
    return W


def blocks_data(n_clusters=12):
    R, tg = rows(Y, 1)
    y = np.nan_to_num(tg.to_numpy())
    F, _ = fit_model([np.column_stack([o, common_feats()]) for o in own_feats(Y)], y, R["train"], "mse")
    res = (y - F)[R["train"]]
    C = np.corrcoef(res.T)
    D = 1 - C
    np.fill_diagonal(D, 0)
    lab = fcluster(linkage(squareform(D, checks=False), "average"), n_clusters, "maxclust")
    W = (lab[:, None] == lab[None, :]).astype(float)
    np.fill_diagonal(W, 0)
    return W, lab


def graphs():
    Wh = blocks_hand()
    Wd, lab = blocks_data()
    pd.DataFrame(Wh, NAMES, NAMES).to_csv(OUT / "graf_blok_el.csv")
    pd.DataFrame(Wd, NAMES, NAMES).to_csv(OUT / "graf_blok_veri.csv")
    cl = pd.Series(lab, NAMES, name="kume")
    cl.to_csv(OUT / "blok_veri_kumeler.csv")
    return {"blok_el": Wh, "blok_veri": Wd}, cl


if __name__ == "__main__":
    t0 = time.time()
    rng = np.random.default_rng(0)
    G, cl = graphs()
    print("blok_veri kümeleri:")
    for k, g in cl.groupby(cl):
        print(f"  {k:2d}: {', '.join(g.index)}")
    own, com = own_feats(Y), common_feats()
    lags = [np.nan_to_num(x.to_numpy()) for x in har(Y)]
    res, plac = [], []
    for h in (1, 4):
        R, tg = rows(Y, h)
        y = np.nan_to_num(tg.to_numpy())
        lag = 4 if h == 1 else 8
        for loss in ("qlike", "mse"):
            specs = {"M1": own, "M2": [np.column_stack([o, com]) for o in own]}
            for g, W in G.items():
                gf = graph_feats(lags, norm_rows(W))
                specs[f"GHAR-{g}"] = [np.column_stack([o, com, q]) for o, q in zip(own, gf)]
            lv = {n: fit_model(f, y, R["train"], loss)[1] for n, f in specs.items()}
            for part in ("val", "test"):
                q = {n: evaluate(v, y, R[part]) for n, v in lv.items()}
                for n in lv:
                    _, pv = dm(q["M2"].mean(1), q[n].mean(1), lag) if n != "M2" else (np.nan, np.nan)
                    res.append({"h": h, "kayip": loss, "bolum": part, "model": n, "QLIKE": q[n].mean(),
                                "oran_M1": q[n].mean() / q["M1"].mean(), "oran_M2": q[n].mean() / q["M2"].mean(),
                                "p_vs_M2": pv})
            m2 = {p: evaluate(lv["M2"], y, R[p]).mean() for p in ("val", "test")}
            real = {p: 1 - evaluate(lv["GHAR-blok_el"], y, R[p]).mean() / m2[p] for p in m2}
            gains = {"val": [], "test": []}
            for _ in range(100):
                P = rng.permutation(len(NAMES))
                gf = graph_feats(lags, norm_rows(G["blok_el"][np.ix_(P, P)]))
                lvp = fit_model([np.column_stack([o, com, qq]) for o, qq in zip(own, gf)], y, R["train"], loss)[1]
                for p in m2:
                    gains[p].append(1 - evaluate(lvp, y, R[p]).mean() / m2[p])
            for p in m2:
                a = np.array(gains[p])
                plac.append({"h": h, "kayip": loss, "bolum": p, "gercek_kazanc": real[p], "plasebo_ort": a.mean(),
                             "plasebo_95": np.quantile(a, .95), "plasebo_p": ((a >= real[p]).sum() + 1) / (len(a) + 1)})
            print(f"[h={h} {loss}] bitti ({time.time() - t0:.0f} sn)", flush=True)
    r, pl = pd.DataFrame(res), pd.DataFrame(plac)
    r.to_csv(OUT / "asama1_ghar_blok.csv", index=False, float_format="%.5f")
    pl.to_csv(OUT / "asama1_ghar_blok_plasebo.csv", index=False, float_format="%.5f")
    pd.set_option("display.width", 220)
    for (h, loss), g in r.groupby(["h", "kayip"], sort=False):
        print(f"\n[49 sektör · h={h} · {loss}]")
        print(g.pivot_table(index="model", columns="bolum", values=["oran_M1", "oran_M2", "p_vs_M2"], sort=False)
              .round(4).to_string())
    print("\nPlasebo (GHAR-blok_el vs rastgele bloklar):")
    print(pl.round(4).to_string(index=False))
