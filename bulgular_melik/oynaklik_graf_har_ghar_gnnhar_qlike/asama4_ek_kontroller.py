"""Aşama 4 ek kontroller (h = 1, QLIKE ile eğitim, 5 tohum).

S8 (SONRADAN EKLENDİ, Aşama 3 sonuçlarına bakıldıktan sonra; plan değişiklik kaydında):
   GNNHAR'ın kazancı grafın İÇERİĞİNDEN mi geliyor? Seçilen graf yerine "tam graf" (her düğüme diğer bütün
   düğümler eşit ağırlıkla, yani kesitsel ortalama) kullanılır. Aynı kazanç çıkarsa kazanç, komşu oynaklıklarının
   doğrusal olmayan bir ortalamasından (ortak faktörün esnek bir biçimi) gelir, belirli bağlantılardan değil.
S7 (planlı, Makale 1'in bir düğümü çıkarma deneyi): 12 grupta net DY yayılması (dy_4) en yüksek ve en düşük grup
   graftan çıkarılır; kalan grupların tahmin hatası tam modelle karşılaştırılır.
"""

import numpy as np
import pandas as pd

from asama2_ghar import GRAF, fit_model, norm_rows
from asama3_gnnhar import train_gnn
from ortak import HERE, PANELS, common_feats, dm, har, own_feats, qlike, rows

OUT = HERE / "out"
SEL = pd.read_csv(OUT / "asama3_gnnhar.csv")
SEEDS = 5


def setup(panel):
    Y = PANELS[panel]
    R, tg = rows(Y, 1)
    y = np.nan_to_num(tg.to_numpy())
    own, com = own_feats(Y), common_feats()
    L = np.stack([np.nan_to_num(x.to_numpy()) for x in har(Y)], axis=-1)
    Xs = (L - L[R["train"]].mean(0)) / L[R["train"]].std(0)
    b = {}
    for name, feats in (("M1", own), ("M2", [np.column_stack([o, com]) for o in own])):
        F, lvl = fit_model(feats, y, R["train"], "qlike")
        b[name] = (F, np.zeros(y.shape[1]), lvl)
    return Y, R, y, Xs, b


def ens(base, Xs, W, y, R, k):
    return np.mean([train_gnn(base[0], base[1], Xs, W, y, R, "qlike", k, s)[0] for s in range(SEEDS)], axis=0)


rows_out = []
for panel in PANELS:
    Y, R, y, Xs, b = setup(panel)
    N = Y.shape[1]
    sel = SEL[(SEL.panel == panel) & (SEL.h == 1) & (SEL.kayip == "qlike") & (SEL.model != "PLASEBO")].iloc[0]
    g, k = sel.graf, int(sel.k)
    Wsel = norm_rows(pd.read_csv(GRAF / f"{g}_{panel}.csv", index_col=0).to_numpy())
    Wfull = norm_rows(np.ones((N, N)) - np.eye(N))
    te = R["test"]
    q = lambda lv: qlike(np.exp(y[te]), lv[te])
    L = {"M1": q(b["M1"][2]), "M2": q(b["M2"][2])}
    for base in ("M2", "M1"):
        L[f"GNNHAR-{g} ({'ortak ile' if base == 'M2' else 'ortaksız'})"] = q(ens(b[base], Xs, Wsel, y, R, k))
        L[f"GNNHAR-tam graf ({'ortak ile' if base == 'M2' else 'ortaksız'})"] = q(ens(b[base], Xs, Wfull, y, R, k))
    for name, l in L.items():
        st, pv = dm(L["M2"].mean(1), l.mean(1)) if name != "M2" else (np.nan, np.nan)
        rows_out.append({"panel": panel, "kontrol": "S8 tam graf", "model": name, "graf": g, "k": k,
                         "oran_M1": l.mean() / L["M1"].mean(), "oran_M2": l.mean() / L["M2"].mean(), "p_vs_M2": pv})
    print(f"\n[{panel}] S8 — test, QLIKE eğitimi, h=1, seçilen graf {g}, k={k}")
    print(pd.DataFrame([r for r in rows_out if r["panel"] == panel]).round(4).to_string(index=False))

# S7: bir düğümü çıkarma (12 grup)
panel = "12grup"
Y, R, y, Xs, b = setup(panel)
sel = SEL[(SEL.panel == panel) & (SEL.h == 1) & (SEL.kayip == "qlike") & (SEL.model != "PLASEBO")].iloc[0]
g, k = sel.graf, int(sel.k)
Wraw = pd.read_csv(GRAF / f"{g}_{panel}.csv", index_col=0)
dy4 = pd.read_csv(GRAF / f"dy_4_{panel}.csv", index_col=0)
net = (dy4.sum(0) - dy4.sum(1)).sort_values()
te = R["test"]
full = ens(b["M2"], Xs, norm_rows(Wraw.to_numpy()), y, R, k)
s7 = []
for label, node in (("en büyük net yayıcı", net.index[-1]), ("en büyük net alıcı", net.index[0])):
    keep = [i for i, n in enumerate(Y.columns) if n != node]
    Wk = norm_rows(Wraw.to_numpy()[np.ix_(keep, keep)])
    Rk = {kk: v for kk, v in R.items()}
    lv = ens((b["M2"][0][:, keep], b["M2"][1][keep], None), Xs[:, keep], Wk, y[:, keep], Rk, k)
    l_full = qlike(np.exp(y[te][:, keep]), full[te][:, keep]).mean()
    l_loo = qlike(np.exp(y[te][:, keep]), lv[te]).mean()
    s7.append({"cikarilan": node, "tur": label, "net_dy4": float(net[node]), "QLIKE_tam": l_full, "QLIKE_cikarilmis": l_loo,
               "fark_%": (l_loo / l_full - 1) * 100})
s7 = pd.DataFrame(s7)
print(f"\n[12grup] S7 bir düğümü çıkarma (graf {g}, k={k}); fark > 0 = çıkarınca kalanların tahmini kötüleşti")
print(s7.round(4).to_string(index=False))
pd.DataFrame(rows_out).to_csv(OUT / "asama4_tam_graf.csv", index=False, float_format="%.5f")
s7.to_csv(OUT / "asama4_dugum_cikarma.csv", index=False, float_format="%.5f")
