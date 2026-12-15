"""Aşama 5 (koşullu, koşul sağlandı): STG-Spillover — Makale 1 (Son ve ark. 2023; tez Bölüm 3).

DCRNN kodlayıcısı: iki katmanlı diffusion-convolutional GRU (DCGRU), yönlü graf üzerinde K = 2 adım ileri ve geri
yayılma (Li ve ark. 2018). Girdi: düğümlerin son l = 13 haftalık log RV dizisi (eğitimden standartlaştırılmış).
Çıktı: bir sonraki haftanın log RV'si (h = 1). Dropout 0,5, Adam lr 0,001, erken durdurma doğrulama QLIKE'ı.
Graf: DY net ikili yayılma (dy_4, Makale 1'in grafı), karşılaştırma: tam graf (kesitsel ortalama) ve düğüm
etiketleri karıştırılmış plasebo graflar.
İki sürüm:
  "makale gibi"  : yalnızca DCRNN (HAR yok, ortak oynaklık yok) — Makale 1'in kurulumu
  "M2 üstüne"    : f = f_M2 + DCRNN çıktısı (çıkış katmanı sıfırdan başlar, model M2'den başlar)
Kapsam (plan değişiklik kaydında): yalnızca 12 grup ve h = 1; 3 tohum; 10 plasebo; gizli boyut (64, 32).
"""

import sys
import time

import numpy as np
import pandas as pd
import torch

from asama2_ghar import GRAF, fit_model, norm_rows
from ortak import HERE, PANELS, common_feats, dm, own_feats, qlike, rows

OUT = HERE / "out"
torch.set_num_threads(8)
LSEQ, K = 13, 2


def supports(W):
    """Yayılma matrisleri: ileri D_out⁻¹W ve geri D_in⁻¹Wᵀ (satır normalize)."""
    return [torch.tensor(norm_rows(W), dtype=torch.float32), torch.tensor(norm_rows(W.T), dtype=torch.float32)]


class DConv(torch.nn.Module):
    def __init__(self, cin, cout, nsup):
        super().__init__()
        self.lin = torch.nn.Linear(cin * (1 + nsup * K), cout)

    def forward(self, x, sup):  # x: B × N × cin
        outs = [x]
        for A in sup:
            z = x
            for _ in range(K):
                z = torch.einsum("ij,bjc->bic", A, z)
                outs.append(z)
        return self.lin(torch.cat(outs, -1))


class DCGRU(torch.nn.Module):
    def __init__(self, cin, hid, nsup):
        super().__init__()
        self.hid = hid
        self.ru = DConv(cin + hid, 2 * hid, nsup)
        self.c = DConv(cin + hid, hid, nsup)

    def forward(self, x, h, sup):
        r, u = torch.sigmoid(self.ru(torch.cat([x, h], -1), sup)).chunk(2, -1)
        c = torch.tanh(self.c(torch.cat([x, r * h], -1), sup))
        return u * h + (1 - u) * c


class STG(torch.nn.Module):
    def __init__(self, nsup, h1=64, h2=32, drop=0.5):
        super().__init__()
        self.l1, self.l2 = DCGRU(1, h1, nsup), DCGRU(h1, h2, nsup)
        self.drop = torch.nn.Dropout(drop)
        self.out = torch.nn.Linear(h2, 1)

    def forward(self, seq, sup):  # seq: B × L × N
        B, L, N = seq.shape
        h1 = seq.new_zeros(B, N, self.l1.hid)
        h2 = seq.new_zeros(B, N, self.l2.hid)
        for t in range(L):
            h1 = self.l1(seq[:, t, :, None], h1, sup)
            h2 = self.l2(self.drop(h1), h2, sup)
        return self.out(self.drop(h2)).squeeze(-1)  # B × N


def train_stg(seqs, base, s2, W, y, R, loss, seed, from_m2, lr=1e-3, max_ep=200, check=5, patience=6, bs=128):
    torch.manual_seed(seed)
    sup = supports(W)
    m = STG(len(sup))
    if from_m2:
        torch.nn.init.zeros_(m.out.weight)
        torch.nn.init.zeros_(m.out.bias)
    else:  # makale gibi: çıktı hedefin eğitim ortalamasından başlar
        torch.nn.init.constant_(m.out.bias, float(y[R["train"]].mean()))
    opt = torch.optim.Adam(m.parameters(), lr=lr)
    X = torch.tensor(seqs, dtype=torch.float32)
    yt = torch.tensor(y, dtype=torch.float32)
    bt = torch.tensor(base if from_m2 else np.zeros_like(y), dtype=torch.float32)
    s2t = torch.tensor(s2, dtype=torch.float32)
    tr, va = np.where(R["train"])[0], torch.tensor(np.where(R["val"])[0])
    g = np.random.default_rng(seed)

    def pred(idx):
        return bt[idx] + m(X[idx], sup)

    def vq():
        m.eval()
        with torch.no_grad():
            f = pred(va)
            lvl = torch.exp(f + s2t / 2) if loss == "mse" else torch.exp(f)
            x = torch.exp(yt[va]) / lvl
            v = (x - torch.log(x) - 1).mean().item()
        m.train()
        return v

    best, state, bad, best_ep = vq(), {k: v.clone() for k, v in m.state_dict().items()}, 0, 0
    for ep in range(max_ep):
        for i in range(0, len(tr), bs):
            idx = torch.tensor(g.permutation(tr)[: bs] if False else tr[g.permutation(len(tr))][i:i + bs])
            f = pred(idx)
            l = ((f - yt[idx]) ** 2).mean() if loss == "mse" else (torch.exp(yt[idx]) * torch.exp(-f) + f).mean()
            opt.zero_grad()
            l.backward()
            opt.step()
        if ep % check == 0:
            v = vq()
            if v < best - 1e-7:
                best, bad, best_ep = v, 0, ep
                state = {k: v_.clone() for k, v_ in m.state_dict().items()}
            else:
                bad += 1
                if bad >= patience:
                    break
    m.load_state_dict(state)
    m.eval()
    with torch.no_grad():
        f = (bt + torch.cat([m(X[i:i + 512], sup) for i in range(0, len(X), 512)])).numpy()
    lvl = np.exp(f + s2 / 2) if loss == "mse" else np.exp(f)
    return lvl, best, best_ep


def prepare(panel):
    Y = PANELS[panel]
    R, tg = rows(Y, 1)
    y = np.nan_to_num(tg.to_numpy())
    Z = Y.to_numpy()
    tr_idx = np.where(R["train"])[0]
    mu, sd = Z[tr_idx].mean(0), Z[tr_idx].std(0)
    Zs = np.nan_to_num((Z - mu) / sd)
    seqs = np.stack([Zs[max(0, t - LSEQ + 1): t + 1] if t >= LSEQ - 1 else
                     np.vstack([np.repeat(Zs[:1], LSEQ - 1 - t, 0), Zs[: t + 1]]) for t in range(len(Z))])
    own, com = own_feats(Y), common_feats()
    bases = {}
    for loss in ("mse", "qlike"):
        F, lvl = fit_model([np.column_stack([o, com]) for o in own], y, R["train"], loss)
        s2 = np.var((y - F)[R["train"]], axis=0) if loss == "mse" else np.zeros(y.shape[1])
        F1, lvl1 = fit_model(own, y, R["train"], loss)
        bases[loss] = {"F": F, "s2": s2, "M2": lvl, "M1": lvl1}
    return Y, R, y, seqs, bases


if __name__ == "__main__":
    t0 = time.time()
    if "--bench" in sys.argv:
        Y, R, y, seqs, bases = prepare("12grup")
        W = pd.read_csv(GRAF / "dy_4_12grup.csv", index_col=0).to_numpy()
        b = bases["qlike"]
        lv, v, ep = train_stg(seqs, b["F"], b["s2"], W, y, R, "qlike", 0, True, max_ep=10)
        print(f"10 epoch: {time.time() - t0:.1f} sn, val {v:.5f}")
        raise SystemExit
    panel, SEEDS, NPLAC = "12grup", 3, 10
    Y, R, y, seqs, bases = prepare(panel)
    N = Y.shape[1]
    Wdy = pd.read_csv(GRAF / f"dy_4_{panel}.csv", index_col=0).to_numpy()
    Wfull = np.ones((N, N)) - np.eye(N)
    res = []
    rng = np.random.default_rng(0)
    for loss in ("qlike", "mse"):
        b = bases[loss]
        models = {"M1": b["M1"], "M2": b["M2"]}
        for vname, from_m2 in (("makale gibi", False), ("M2 üstüne", True)):
            for gname, W in (("DY (dy_4)", Wdy), ("tam graf", Wfull)):
                lv = [train_stg(seqs, b["F"], b["s2"], W, y, R, loss, s, from_m2)[0] for s in range(SEEDS)]
                models[f"STG {vname}, {gname}"] = np.mean(lv, axis=0)
                print(f"  [{loss}] STG {vname}, {gname} bitti ({(time.time() - t0) / 60:.1f} dk)", flush=True)
        for part in ("val", "test"):
            r = R[part]
            L = {k: qlike(np.exp(y[r]), v[r]) for k, v in models.items()}
            for k in models:
                st, pv = dm(L["M2"].mean(1), L[k].mean(1)) if k != "M2" else (np.nan, np.nan)
                st1, pv1 = dm(L["M1"].mean(1), L[k].mean(1)) if k != "M1" else (np.nan, np.nan)
                res.append({"panel": panel, "kayip": loss, "bolum": part, "model": k, "QLIKE": L[k].mean(),
                            "oran_M1": L[k].mean() / L["M1"].mean(), "oran_M2": L[k].mean() / L["M2"].mean(),
                            "p_vs_M2": pv, "p_vs_M1": pv1})
        # plasebo: M2 üstüne, DY grafı, tohum 0
        real = train_stg(seqs, b["F"], b["s2"], Wdy, y, R, loss, 0, True)[0]
        m2q = {p: qlike(np.exp(y[R[p]]), b["M2"][R[p]]).mean() for p in ("val", "test")}
        rg = {p: 1 - qlike(np.exp(y[R[p]]), real[R[p]]).mean() / m2q[p] for p in m2q}
        pg = {"val": [], "test": []}
        for _ in range(NPLAC):
            P = rng.permutation(N)
            lv = train_stg(seqs, b["F"], b["s2"], Wdy[np.ix_(P, P)], y, R, loss, 0, True)[0]
            for p in m2q:
                pg[p].append(1 - qlike(np.exp(y[R[p]]), lv[R[p]]).mean() / m2q[p])
        for p in m2q:
            a = np.array(pg[p])
            res.append({"panel": panel, "kayip": loss, "bolum": p, "model": "PLASEBO (M2 üstüne, DY)",
                        "gercek_kazanc_tohum0": rg[p], "plasebo_ort": a.mean(), "plasebo_95": np.quantile(a, .95),
                        "plasebo_p": ((a >= rg[p]).sum() + 1) / (len(a) + 1)})
        pd.DataFrame(res).to_csv(OUT / "asama5_stg.csv", index=False, float_format="%.5f")
        print(f"  [{loss}] plasebo bitti ({(time.time() - t0) / 60:.1f} dk)", flush=True)
    t = pd.DataFrame(res)
    pd.set_option("display.width", 220)
    for loss, g in t.groupby("kayip", sort=False):
        s = g[~g.model.str.startswith("PLASEBO")]
        print(f"\n[{panel} · h=1 · {loss}]")
        print(s.pivot_table(index="model", columns="bolum", values=["oran_M1", "oran_M2", "p_vs_M2"], sort=False)
              .round(4).to_string())
        print(g[g.model.str.startswith("PLASEBO")][["bolum", "gercek_kazanc_tohum0", "plasebo_ort", "plasebo_95",
                                                     "plasebo_p"]].round(4).to_string(index=False))
    print(f"\nBitti: {(time.time() - t0) / 60:.1f} dk")
