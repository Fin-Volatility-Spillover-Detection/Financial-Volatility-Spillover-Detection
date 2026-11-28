"""Neural Granger (cMLP, Tank ve ark. 2021) — haftalık sektöre özgü oynaklık yayılması.

Ayrım BASLANGIC.md / config.yaml ile aynı:
  eğitim 1985–2012 (fit) · doğrulama 2013–2018 (ayar seçimi + erken durdurma) · test 2019–2026 (tek sefer)
Bir dönem, tahmin edilen haftanın (t+1) tarihine göre bölüme atanır.

Hedef: y[i, t+1] = log(RV / n_gun * 5) (kısa hafta düzeltmeli log oynaklık).
Referans modeller (doğrusal, eğitimde fit):
  M0 eğitim ortalaması · M1 HAR (kendi) · M2 HAR + ortak oynaklık (asıl çıta) · M4 Lasso-VAR (M2 artığı üstüne)
Sinir ağları (M2 artığını öğrenir, girdi: son K haftanın log oynaklıkları):
  N2  : MLP, yalnızca kendi + ortak oynaklık (diğer düğümler kapalı)  → doğrusal olmama kazancı
  NG  : Neural Granger, + diğer düğümlerin gecikmeleri, her (i, j) giriş grubunda group lasso
        → kenar j→i = ağ i'nin j girişine ait ilk katman ağırlıklarının normu (0 = kenar yok)
DY modele girmez; eğitimden sonra yalnızca grafları karşılaştırmak için kullanılır.
"""

import argparse
import importlib.util
import json
import time
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from scipy import stats
from sklearn.linear_model import Lasso

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("gdy", HERE / "group_dy.py")
gdy = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gdy)

ap = argparse.ArgumentParser()
ap.add_argument("--panel", choices=["12grup", "49sektor"], default="12grup")
ap.add_argument("--device", default="cpu")
ap.add_argument("--sel-seeds", type=int, default=2)
ap.add_argument("--final-seeds", type=int, default=5)
ap.add_argument("--placebo", type=int, default=20)
ap.add_argument("--half-seeds", type=int, default=3)
ap.add_argument("--Ks", default="2,4")
ap.add_argument("--Hs", default="8,32")
ap.add_argument("--lams", default="0,0.0001,0.0003,0.0006,0.001,0.003")
ap.add_argument("--max-epochs", type=int, default=5000)
ap.add_argument("--lr", type=float, default=0.05)
ap.add_argument("--wd", type=float, default=1e-4)
ap.add_argument("--bench-lams", default="0.01,0.03,0.1")
ap.add_argument("--bench", action="store_true", help="tek eğitimin süresini ölç ve çık")
args = ap.parse_args()

OUT = HERE / "out" / f"ng_{args.panel}"
OUT.mkdir(parents=True, exist_ok=True)
dev = torch.device(args.device)
torch.set_num_threads(8)
t_start = time.time()


def log(*a):
    print(*a, flush=True)


# ------------------------------------------------------------------ veri
S = gdy.S
Y = gdy.Y12 if args.panel == "12grup" else gdy.Y49
names = list(Y.columns)
N, T = len(names), len(Y)
Yh, Ch, Mh = gdy.har(Y), gdy.har(gdy.COMMON), gdy.har(gdy.MKT)
tgt = Y.shift(-1).to_numpy()
dt = Y.index.to_series().shift(-1)
ok = Yh[2].notna().all(axis=1) & Y.shift(-1).notna().all(axis=1)


def rows(a, b):
    return (ok & (dt >= a) & (dt <= b)).to_numpy()


tr, va, te = rows(*S["train"]), rows(*S["val"]), rows(*S["test"])
assert not (tr & va).any() and not (va & te).any()
log(f"[{args.panel}] {N} düğüm · eğitim {tr.sum()} · doğrulama {va.sum()} · test {te.sum()} hafta · cihaz {dev}")

y0 = np.nan_to_num(tgt)
own = [np.nan_to_num(np.column_stack([h.iloc[:, k] for h in Yh])) for k in range(N)]
common = np.nan_to_num(np.column_stack([h.to_numpy() for h in Ch + Mh]))


def ols(X, k, fit):
    X1 = np.column_stack([np.ones(T), X])
    return X1 @ np.linalg.lstsq(X1[fit], y0[fit, k], rcond=None)[0]


P0 = np.tile(np.nanmean(tgt[tr], axis=0), (T, 1))
P1 = np.column_stack([ols(own[k], k, tr) for k in range(N)])
P2 = np.column_stack([ols(np.column_stack([own[k], common]), k, tr) for k in range(N)])


def mse(P, r):
    return float(np.mean((P[r] - tgt[r]) ** 2))


# M4: Lasso-VAR, M2 artığı üstüne; alpha doğrulamada seçilir
lag1, lag4 = np.nan_to_num(Yh[0].to_numpy()), np.nan_to_num(Yh[1].to_numpy())


def lasso_var(alpha):
    P, A = P2.copy(), np.zeros((N, N))
    r = y0 - P2
    for k in range(N):
        o = [j for j in range(N) if j != k]
        X = np.column_stack([lag1[:, o], lag4[:, o]])
        mu, sd = X[tr].mean(0), X[tr].std(0) + 1e-12
        m = Lasso(alpha=alpha, max_iter=20000).fit((X[tr] - mu) / sd, r[tr, k])
        P[:, k] += m.predict((X - mu) / sd)
        w = m.coef_ / sd
        A[k, o] = np.abs(w[: N - 1]) + np.abs(w[N - 1:])
    return P, A


lasso_scores = {a: mse(lasso_var(a)[0], va) for a in [1e-5, 1e-4, 3e-4, 1e-3, 3e-3, 0.01, 0.03, 0.1]}
a4 = min(lasso_scores, key=lasso_scores.get)
P4, A4 = lasso_var(a4)
log(f"M4 Lasso-VAR alpha (doğrulamada seçildi): {a4}")

# ------------------------------------------------------------------ sinir ağı girdileri
series = np.column_stack([Y.to_numpy(), gdy.COMMON.to_numpy(), gdy.MKT.to_numpy()])  # T × (N+2)
NS = N + 2
R_raw = y0 - P2
r_mu, r_sd = R_raw[tr].mean(0), R_raw[tr].std(0)
R_std = torch.tensor((R_raw - r_mu) / r_sd, dtype=torch.float32, device=dev)


def lag_matrix(K):
    # sütun sırası: seri s, gecikme k → s*K + k ; satır t: değer(t − k)
    X = np.column_stack([np.roll(series[:, s], k) for s in range(NS) for k in range(K)])
    mu, sd = X[tr].mean(0), X[tr].std(0) + 1e-12
    return (X - mu) / sd


def cross_mask(K):
    m = np.zeros((N, 1, NS * K), dtype=np.float32)
    for n in range(N):
        for j in range(N):
            if j != n:
                m[n, 0, j * K:(j + 1) * K] = 1
    return torch.tensor(m, device=dev)


class CMLP(torch.nn.Module):
    """N ayrı MLP, tek tensörde. Ağ n: girdi = bütün serilerin son K değeri, çıktı = n'nin M2 artığı."""

    def __init__(self, K, H):
        super().__init__()
        D = NS * K
        self.K, self.H = K, H
        # diğer düğümlerin giriş ağırlıkları SIFIRDAN başlar: kenar ancak veri gerektirirse oluşur
        self.W1 = torch.nn.Parameter(torch.randn(N, H, D, device=dev) / np.sqrt(D) * (1 - cross_mask(K)))
        self.b1 = torch.nn.Parameter(torch.zeros(N, H, device=dev))
        self.W2 = torch.nn.Parameter(torch.zeros(N, H, device=dev))  # sıfır başlangıç: ağ M2 tahminiyle başlar
        self.b2 = torch.nn.Parameter(torch.zeros(N, device=dev))
        self.register_buffer("cm", cross_mask(K))
        pen = torch.zeros(N, NS, dtype=torch.bool, device=dev)
        for n in range(N):
            for j in range(N):
                pen[n, j] = j != n
        self.register_buffer("pen", pen)

    def forward(self, Xo, Xc, use_cross):
        pre = torch.einsum("td,nhd->tnh", Xo, self.W1 * (1 - self.cm))
        if use_cross:
            pre = pre + torch.einsum("td,nhd->tnh", Xc, self.W1 * self.cm)
        return torch.einsum("tnh,nh->tn", torch.relu(pre + self.b1), self.W2) + self.b2

    def group_norms(self):
        W = self.W1.detach().view(N, self.H, NS, self.K)
        return W.pow(2).sum(dim=(1, 3)).sqrt()  # N × NS

    @torch.no_grad()
    def prox(self, step):
        W = self.W1.data.view(N, self.H, NS, self.K)
        nrm = W.pow(2).sum(dim=(1, 3)).sqrt()
        scale = torch.clamp(1 - step / (nrm + 1e-12), min=0)
        scale = torch.where(self.pen, scale, torch.ones_like(scale))
        W.mul_(scale[:, None, :, None])


def train(K, H, lam, seed, use_cross=True, fit=tr, stop=va, shift=0, lr=None, check=20, patience=25, wd=None):
    lr = args.lr if lr is None else lr
    wd = args.wd if wd is None else wd
    torch.manual_seed(seed)
    X = lag_matrix(K)
    Xc = np.roll(X, shift, axis=0) if shift else X
    Xo_t = torch.tensor(X, dtype=torch.float32, device=dev)
    Xc_t = torch.tensor(Xc, dtype=torch.float32, device=dev)
    fi = torch.tensor(np.where(fit)[0], device=dev)
    si = torch.tensor(np.where(stop)[0], device=dev)
    m = CMLP(K, H)
    opt = torch.optim.SGD(m.parameters(), lr=lr, weight_decay=wd)  # düz gradyan + prox = ISTA (Tank ve ark.)
    best, best_state, bad, ep, best_ep = np.inf, None, 0, 0, 0
    for ep in range(args.max_epochs):
        opt.zero_grad()
        loss = ((m(Xo_t[fi], Xc_t[fi], use_cross) - R_std[fi]) ** 2).mean()
        loss.backward()
        opt.step()
        if use_cross and lam > 0:
            m.prox(lr * lam)
        if ep % check == 0:
            with torch.no_grad():
                vl = ((m(Xo_t[si], Xc_t[si], use_cross) - R_std[si]) ** 2).mean().item()
            if vl < best - 1e-6:
                best, bad, best_ep = vl, 0, ep
                best_state = {k: v.clone() for k, v in m.state_dict().items()}
            else:
                bad += 1
                if bad >= patience:
                    break
    m.load_state_dict(best_state)
    with torch.no_grad():
        out = m(Xo_t, Xc_t, use_cross).cpu().numpy()
    pred = P2 + r_mu + r_sd * out
    G = m.group_norms().cpu().numpy()[:, :N] if use_cross else np.zeros((N, N))
    np.fill_diagonal(G, 0)
    return pred, G, best_ep


if args.bench:
  for bl in [float(x) for x in args.bench_lams.split(",")]:
    t0 = time.time()
    P, Gb, ep = train(4, 32, bl, 0)
    log(f"bench lr={args.lr} λ={bl}: K=4 H=32 tek eğitim {time.time() - t0:.1f} sn, en iyi epoch {ep}, kenar {(Gb > 0).sum()}, "
        f"doğrulama MSE {mse(P, va):.4f} (M2 {mse(P2, va):.4f})")
  raise SystemExit

# ------------------------------------------------------------------ ayar seçimi (doğrulama)
Ks = [int(x) for x in args.Ks.split(",")]
Hs = [int(x) for x in args.Hs.split(",")]
lams = [float(x) for x in args.lams.split(",")]


def evaluate_grid(cfgs, use_cross):
    res = []
    for K, H, lam in cfgs:
        t0 = time.time()
        outs = [train(K, H, lam, s, use_cross) for s in range(args.sel_seeds)]
        P = np.mean([o[0] for o in outs], axis=0)
        res.append({"K": K, "H": H, "lam": lam, "val_MSE": mse(P, va), "en_iyi_epoch": int(np.mean([o[2] for o in outs])), "kenar": int(np.mean([(o[1] > 0).sum() for o in outs])), "sn": round(time.time() - t0, 1)})
        log(f"  {'NG' if use_cross else 'N2'} K={K} H={H:3d} λ={lam:<6g} doğrulama MSE {res[-1]['val_MSE']:.5f}"
            f"  en iyi epoch {res[-1]['en_iyi_epoch']:4d}  kenar {res[-1]['kenar']:4d}  ({res[-1]['sn']} sn)")
    return pd.DataFrame(res)


log("\nN2 (kendi + ortak, doğrusal olmayan) ayar ızgarası:")
g2 = evaluate_grid([(K, H, 0.0) for K in Ks for H in Hs], use_cross=False)
b2 = g2.loc[g2.val_MSE.idxmin()]
log("\nNG (Neural Granger) ayar ızgarası:")
gng = evaluate_grid([(K, H, lam) for K in Ks for H in Hs for lam in lams], use_cross=True)
bng = gng.loc[gng.val_MSE.idxmin()]
if bng.lam == max(lams) and bng.lam > 0:  # ızgaranın kenarı → genişlet
    log("  seçilen λ ızgaranın kenarında, genişletiliyor")
    ext = evaluate_grid([(int(bng.K), int(bng.H), bng.lam * f) for f in (3, 10, 30)], use_cross=True)
    gng = pd.concat([gng, ext], ignore_index=True)
    bng = gng.loc[gng.val_MSE.idxmin()]
g2.to_csv(OUT / "izgara_N2.csv", index=False)
gng.to_csv(OUT / "izgara_NG.csv", index=False)
K2, H2 = int(b2.K), int(b2.H)
Kn, Hn, lamn = int(bng.K), int(bng.H), float(bng.lam)
log(f"\nSeçilen: N2 K={K2} H={H2} · NG K={Kn} H={Hn} λ={lamn}")
# Graf için λ: seçilen modelde kenar yoksa, aynı K/H ile hâlâ kenar bırakan en büyük λ ("keşif grafı")
sub = gng[(gng.K == Kn) & (gng.H == Hn)]
if int(bng.kenar) >= N:
    lam_g, graf_tipi = lamn, "seçilen model"
else:
    cand = sub[sub.kenar >= N]
    lam_g = float(cand.lam.max()) if len(cand) else 0.0
    graf_tipi = "KEŞİF GRAFI (seçilen modelde kenar yok)"
log(f"Graf analizi: λ={lam_g} · {graf_tipi}")

# ------------------------------------------------------------------ son modeller (5 tohum)
fin2 = [train(K2, H2, 0.0, s, use_cross=False)[0] for s in range(args.final_seeds)]
finng = [train(Kn, Hn, lamn, s) for s in range(args.final_seeds)]
fing = finng if lam_g == lamn else [train(Kn, Hn, lam_g, s) for s in range(args.final_seeds)]
PN2 = np.mean(fin2, axis=0)
PNG = np.mean([f[0] for f in finng], axis=0)
Gs = np.stack([f[1] for f in fing])
G = Gs.mean(0)
present = (Gs > 0).mean(0) >= 0.5
seed_mse = {"val": [mse(f[0], va) for f in finng], "test": [mse(f[0], te) for f in finng]}

models = {"M0 ortalama": P0, "M1 HAR": P1, "M2 HAR+ortak": P2, "M4 Lasso-VAR": P4,
          "N2 MLP kendi+ortak": PN2, "NG Neural Granger": PNG}


def table(r):
    return pd.DataFrame([{"model": k, "MSE": mse(P, r), "R2_vs_ort": 1 - mse(P, r) / mse(P0, r),
                          "R2_vs_HAR": 1 - mse(P, r) / mse(P1, r),
                          "R2_vs_M2": 1 - mse(P, r) / mse(P2, r)} for k, P in models.items()])


def wl(P, r):
    return ((P[r] - tgt[r]) ** 2).mean(axis=1)


tab_va, tab_te = table(va), table(te)
log(f"\n{'=' * 72}\nDOĞRULAMA 2013–2018 ({va.sum()} hafta), log oynaklık")
log(tab_va.round(4).to_string(index=False))
log(f"\nTEST 2019–2026 ({te.sum()} hafta) — tek sefer, seçilen ayarlarla")
log(tab_te.round(4).to_string(index=False))
log(f"NG tohumlar arası test MSE: ort {np.mean(seed_mse['test']):.4f}, "
    f"min {np.min(seed_mse['test']):.4f}, max {np.max(seed_mse['test']):.4f}")

pairs = [("M0 ortalama", "M1 HAR"), ("M1 HAR", "M2 HAR+ortak"), ("M2 HAR+ortak", "M4 Lasso-VAR"),
         ("M2 HAR+ortak", "N2 MLP kendi+ortak"), ("M2 HAR+ortak", "NG Neural Granger"),
         ("N2 MLP kendi+ortak", "NG Neural Granger"), ("M4 Lasso-VAR", "NG Neural Granger")]
dm_rows = []
log("\nDiebold–Mariano (tek yönlü: sağdaki daha iyi mi), Newey-West 4 gecikme:")
for a, b in pairs:
    sv, pv = gdy.dm(wl(models[a], va), wl(models[b], va))
    st, pt = gdy.dm(wl(models[a], te), wl(models[b], te))
    dm_rows.append({"A": a, "B": b, "DM_val": sv, "p_val": pv, "DM_test": st, "p_test": pt})
    log(f"  {a:20s} → {b:20s}  doğrulama DM={sv:6.2f} p={pv:.4f} | test DM={st:6.2f} p={pt:.4f}")
wins = (((P2[te] - tgt[te]) ** 2).mean(0) > ((PNG[te] - tgt[te]) ** 2).mean(0)).sum()
log(f"NG, M2'yi testte {wins}/{N} düğümde geçiyor")

# ------------------------------------------------------------------ plasebo (diğer düğüm girdileri zamanda kaydırılır)
rng = np.random.default_rng(0)
shifts = rng.integers(104, T - 104, size=args.placebo)
real0 = finng[0][0]
g_real = {"val": 1 - mse(real0, va) / mse(P2, va), "test": 1 - mse(real0, te) / mse(P2, te)}
pl = {"val": [], "test": []}
log(f"\nPlasebo ({args.placebo} kaydırma, tohum 0):")
for i, s in enumerate(shifts):
    P = train(Kn, Hn, lamn, 0, shift=int(s))[0]
    pl["val"].append(1 - mse(P, va) / mse(P2, va))
    pl["test"].append(1 - mse(P, te) / mse(P2, te))
placebo = {}
for part in ("val", "test"):
    arr = np.array(pl[part])
    p = ((arr >= g_real[part]).sum() + 1) / (len(arr) + 1)
    placebo[part] = {"gercek": g_real[part], "plasebo_ort": arr.mean(), "plasebo_max": arr.max(), "p": p}
    log(f"  {part:5s}: gerçek kazanç (M2'ye göre R²) {g_real[part]:.4f} | plasebo ort {arr.mean():.4f}, "
        f"max {arr.max():.4f} | p ≈ {p:.3f}")

# ------------------------------------------------------------------ kenar kararlılığı (eğitimin iki yarısı)
off = ~np.eye(N, dtype=bool)


def half_graph(a, b):
    fit = tr & (dt >= a).to_numpy() & (dt <= b).to_numpy()
    return np.mean([train(Kn, Hn, lam_g, s, fit=fit)[1] for s in range(args.half_seeds)], axis=0)


H1, H2_ = half_graph("1985-01-01", "1998-12-31"), half_graph("1999-01-01", "2012-12-31")
k_top = max(10, off.sum() // 10)


def topk(M, k):
    return set(np.argsort(-M[off])[:k])


rho_half = stats.spearmanr(H1[off], H2_[off])[0]
ov = len(topk(H1, k_top) & topk(H2_, k_top))
log(f"\nKenar kararlılığı (1985–98 vs 1999–2012): güç Spearman {rho_half:.3f} · "
    f"en güçlü {k_top} kenar örtüşmesi {ov} (rastgele beklenen {k_top * k_top / off.sum():.1f}) · "
    f"kenar sayısı {(H1[off] > 0).sum()} / {(H2_[off] > 0).sum()}")

# ------------------------------------------------------------------ DY ile karşılaştırma (DY modele girmedi)
tr_idx = Y.loc[S["train"][0]:S["train"][1]].index
te_idx = Y.loc[S["test"][0]:S["test"][1]].index
Yc, _ = gdy.remove_pc1(Y, tr_idx)
p_dy = 1
dy = {}
for kind, X in [("standart", Y), ("ortak_ayrilmis", Yc)]:
    dy[(kind, "egitim")] = gdy.dy_table(X.loc[tr_idx], p_dy)[0].to_numpy()
    dy[(kind, "test")] = gdy.dy_table(X.loc[te_idx], p_dy)[0].to_numpy()


def net(M):  # sütun = etkileyen; net = verdiği − aldığı
    M = M.copy()
    np.fill_diagonal(M, 0)
    return M.sum(0) - M.sum(1)


comp = []
graphs = {f"NG λ={lam_g} (eğitim)": G, "Lasso-VAR M4 (eğitim)": A4}
for gname, M in graphs.items():
    for kind in ("standart", "ortak_ayrilmis"):
        for per in ("egitim", "test"):
            D = dy[(kind, per)]
            comp.append({"graf": gname, "DY": f"{kind}/{per}",
                         "kenar_Spearman": stats.spearmanr(M[off], D[off])[0],
                         f"top{k_top}_ortusme": len(topk(M, k_top) & topk(D, k_top)),
                         "net_yayici_Spearman": stats.spearmanr(net(M), net(D))[0]})
for kind in ("standart", "ortak_ayrilmis"):
    a, b = dy[(kind, "egitim")], dy[(kind, "test")]
    comp.append({"graf": f"DY {kind}/eğitim", "DY": f"{kind}/test",
                 "kenar_Spearman": stats.spearmanr(a[off], b[off])[0],
                 f"top{k_top}_ortusme": len(topk(a, k_top) & topk(b, k_top)),
                 "net_yayici_Spearman": stats.spearmanr(net(a), net(b))[0]})
comp = pd.DataFrame(comp)
log(f"\nGraf karşılaştırması (rastgele beklenen top{k_top} örtüşme ≈ {k_top * k_top / off.sum():.1f}):")
log(comp.round(3).to_string(index=False))

E = pd.DataFrame(G, index=names, columns=names)  # satır: etkilenen, sütun: etkileyen
s = E.where(present).stack()
s = s[s > 0].sort_values(ascending=False)
log(f"\nNG grafı ({graf_tipi}, λ={lam_g}) kenar sayısı (tohumların en az yarısında): {int(present[off].sum())} / {off.sum()}")
log("En güçlü NG kenarları (etkileyen → etkilenen, giriş ağırlığı normu):")
for (i, j), v in s.head(12).items():
    log(f"  {j:22s} → {i:22s} {v:.3f}")
nt = pd.Series(net(G), index=names).sort_values(ascending=False)
log(f"NG net yayıcılar: {nt.head(4).round(3).to_dict()}")
log(f"NG net alıcılar : {nt.tail(3).round(3).to_dict()}")

# ------------------------------------------------------------------ kayıt
for part, r in (("val", va), ("test", te)):
    idx = pd.DatetimeIndex(dt[r].values, name="Date")
    for k, P in models.items():
        pd.DataFrame(P[r], idx, names).to_csv(OUT / f"tahmin_{k.split()[0]}_{part}.csv", float_format="%.5f")
E.to_csv(OUT / "kenarlar_NG.csv", float_format="%.5f")
tab_va.to_csv(OUT / "sonuc_dogrulama.csv", index=False)
tab_te.to_csv(OUT / "sonuc_test.csv", index=False)
pd.DataFrame(dm_rows).to_csv(OUT / "diebold_mariano.csv", index=False)
comp.to_csv(OUT / "graf_karsilastirma.csv", index=False)
json.dump({"panel": args.panel, "secilen": {"N2": {"K": K2, "H": H2}, "NG": {"K": Kn, "H": Hn, "lam": lamn}, "graf": {"lam": lam_g, "tip": graf_tipi},
                                             "M4_alpha": a4},
           "NG_tohum_mse": seed_mse, "plasebo": placebo,
           "kararlilik": {"spearman": rho_half, f"top{k_top}_ortusme": ov},
           "sure_dk": (time.time() - t_start) / 60}, open(OUT / "ozet.json", "w"), indent=2, ensure_ascii=False)
log(f"\nBitti: {(time.time() - t_start) / 60:.1f} dk · çıktılar {OUT}")
