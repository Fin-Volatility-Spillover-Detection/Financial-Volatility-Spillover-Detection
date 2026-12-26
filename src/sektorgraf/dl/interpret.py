"""Etki matrisleri: "hangi sektör, hangisindeki artışı veya düşüşü ne kadar etkiliyor?"

Kural: matris[i, j] → j (etkileyen, sütun) → i (etkilenen, satır).

1. GIRF (Koop–Pesaran–Potter tarzı, bir adım):
   Her gerçek geçmiş için j'nin SON değerine ±shock (σ_j cinsinden) eklenir, i'nin t+1 tahminindeki
   değişimin ortalaması alınır.
     E⁺[i, j], E⁻[i, j]   (σ_i cinsinden; yüzde için × σ_i)
     etki    = (E⁺ − E⁻) / 2       işaretli ortalama etki (doğrusal modelde katsayı)
     asimetri = E⁺ + E⁻            0 → simetrik. < 0: düşüş şoku daha güçlü aktarılıyor (işarete göre yorum)
     büyüklük = (|E⁺| + |E⁻|) / 2
2. Ablasyon (Granger anlamında tahmine katkı): j'nin bütün girdisi 0 yapılır (artık ortalaması ≈ 0),
   i'nin MSE'sindeki göreli artış: ΔMSE[i, j] / MSE[i]. Pozitif = j, i'yi tahmin etmeye yardım ediyor.
3. Modele özgü ölçü (model.native_influence).
4. Kararlılık: tohumlar arası Spearman korelasyonu ve en güçlü kenarların Jaccard benzerliği.
5. TO / FROM / NET (Diebold–Yilmaz dili), büyüklük matrisinden.
"""

import numpy as np
import pandas as pd
import torch

from sektorgraf.dl.train import predict


def _offdiag(M):
    N = M.shape[0]
    return M[~np.eye(N, dtype=bool)]


def girf(model, X, shock: float = 1.0):
    """Tek model. Dönüş: (E⁺, E⁻) [N_i, N_j], σ_i cinsinden."""
    X = torch.as_tensor(X)
    base = predict(model, X)
    N = X.shape[2]
    Ep, Em = np.zeros((N, N)), np.zeros((N, N))
    for j in range(N):
        for s, E in ((shock, Ep), (-shock, Em)):
            Xs = X.clone()
            Xs[:, -1, j] += s
            E[:, j] = (predict(model, Xs) - base).mean(0)
    return Ep, Em


def girf_ensemble(models, X, shock=1.0):
    per = [girf(m, X, shock) for m in models]
    Ep = np.mean([p[0] for p in per], axis=0)
    Em = np.mean([p[1] for p in per], axis=0)
    return Ep, Em, per


def ablation(models, X, y):
    """Topluluk tahmini üzerinden göreli ΔMSE[i, j] (ölçeklenmiş uzay)."""
    X = torch.as_tensor(X)
    ens = lambda Z: np.mean([predict(m, Z) for m in models], axis=0)
    base = np.mean((y - ens(X)) ** 2, axis=0)
    N = X.shape[2]
    D = np.zeros((N, N))
    for j in range(N):
        Xz = X.clone()
        Xz[:, :, j] = 0.0
        D[:, j] = np.mean((y - ens(Xz)) ** 2, axis=0) - base
    return D / base[:, None]


def native(models, X):
    mats = [m.native_influence(torch.as_tensor(X)) for m in models]
    if mats[0] is None:
        return None, None
    return np.mean(mats, axis=0), mats


def _spearman(a, b):
    ra, rb = pd.Series(a).rank().to_numpy(), pd.Series(b).rank().to_numpy()
    if ra.std() == 0 or rb.std() == 0:
        return np.nan
    return float(np.corrcoef(ra, rb)[0, 1])


def stability(mats, top_share=0.05) -> dict:
    """Tohum matrisleri arasında: ortalama Spearman (köşegen dışı) ve en güçlü %top_share kenarın Jaccard'ı."""
    vecs = [np.abs(_offdiag(M)) for M in mats]
    k = max(1, int(round(top_share * len(vecs[0]))))
    tops = [set(np.argsort(-v)[:k]) for v in vecs]
    sp, jac = [], []
    for a in range(len(vecs)):
        for b in range(a + 1, len(vecs)):
            sp.append(_spearman(vecs[a], vecs[b]))
            jac.append(len(tops[a] & tops[b]) / len(tops[a] | tops[b]))
    return {"spearman": float(np.nanmean(sp)) if sp else np.nan, "jaccard_top": float(np.mean(jac)) if jac else np.nan,
            "k_top": k, "n_tohum": len(mats)}


def selection_share(mats, top_share=0.05, exact_zero: bool = False):
    """Her kenarın tohumların kaçında seçildiği (0–1). exact_zero: seçim = sıfırdan farklı (grup-lasso);
    değilse: o tohumun en güçlü %top_share kenarı arasında olmak."""
    N = mats[0].shape[0]
    off = ~np.eye(N, dtype=bool)
    share = np.zeros((N, N))
    for M in mats:
        A = np.abs(M) * off
        if exact_zero:
            sel = A > 0
        else:
            k = max(1, int(round(top_share * off.sum())))
            thr = np.sort(A[off])[-k]
            sel = (A >= thr) & off & (A > 0)
        share += sel
    return share / len(mats)


def connectedness(S: np.ndarray, sectors) -> pd.DataFrame:
    """S[i, j] ≥ 0 (j → i). TO_j = Σ_{i≠j} S_ij, FROM_i = Σ_{j≠i} S_ij, NET = TO − FROM."""
    A = np.abs(S) * (1 - np.eye(len(S)))
    to, frm = A.sum(0), A.sum(1)
    return pd.DataFrame({"TO_verilen": to, "FROM_alinan": frm, "NET": to - frm}, index=pd.Index(sectors, name="sektor"))


def market_stress(cfg, freq="haftalik") -> pd.Series:
    """Hedef tarihi t+1 için, t haftasındaki piyasa geneli sektöre özgü oynaklık: ortalama log RV (5 güne ölçekli)."""
    from sektorgraf.data.splits import load_processed
    rv = load_processed(cfg, f"oynaklik_rv_ff3_{freq}_1985.csv")
    n = rv.pop("n_gun")
    stress = np.log(rv.mul(5 / n, axis=0).clip(lower=1e-4)).mean(axis=1)
    return stress.shift(1)


def regime_masks(cfg, dates_part, dates_train, q=0.75):
    st = market_stress(cfg)
    thr = st.loc[dates_train].quantile(q)
    s = st.reindex(dates_part).to_numpy()
    return {"sakin": s <= thr, "stresli": s > thr, "esik": float(thr)}


def integrated_gradients(models, X, steps=8, max_models=3):
    """Ortalama |IG|[i, j]: i tahmininin j'nin bütün gecikmelerine atfı (σ_i cinsinden). Taban = 0."""
    X = torch.as_tensor(X)
    N = X.shape[2]
    out = []
    for m in models[:max_models]:
        m.eval()
        A = np.zeros((N, N))
        alphas = (torch.arange(steps) + 0.5) / steps
        for i in range(N):
            grad = torch.zeros_like(X)
            for a in alphas:
                Z = (a * X).requires_grad_(True)
                m(Z)[:, i].sum().backward()
                grad += Z.grad
            attr = (X * grad / steps).sum(1)          # [n, N_j]
            A[i] = attr.abs().mean(0).detach().numpy()
        out.append(A)
    return np.mean(out, axis=0)


# ---------- sentetik veride doğruluk ----------
def auroc(score, label) -> float:
    score, label = np.asarray(score, float), np.asarray(label, bool)
    pos, neg = label.sum(), (~label).sum()
    if pos == 0 or neg == 0:
        return np.nan
    r = pd.Series(score).rank().to_numpy()
    return float((r[label].sum() - pos * (pos + 1) / 2) / (pos * neg))


def synthetic_recovery(Ep, Em, truth) -> dict:
    adj, C, kind = truth["adj"], truth["coef"], truth["kind"]
    off = ~np.eye(len(adj), dtype=bool)
    S = (np.abs(Ep) + np.abs(Em)) / 2
    effect = (Ep - Em) / 2
    asym = Ep + Em
    lin = (kind == "dogrusal") & adj
    nonlin = ((kind == "sadece_dusus") | (kind == "sadece_artis")) & adj
    expected_asym = np.where(kind == "sadece_dusus", -np.sign(C), np.where(kind == "sadece_artis", np.sign(C), 0))
    return {
        "kenar_auroc": auroc(S[off], adj[off]),
        "isaret_dogrulugu": float(np.mean(np.sign(effect[adj]) == np.sign(C[adj]))),
        "asimetri_isaret_dogrulugu": float(np.mean(np.sign(asym[nonlin]) == expected_asym[nonlin])),
        "asimetri_auroc": auroc(np.abs(asym[adj]), nonlin[adj]),   # doğrusal olmayan kenarları ayırt etme
        "gercek_kenar": int(adj.sum()), "dogrusal_kenar": int(lin.sum()), "dogrusal_olmayan_kenar": int(nonlin.sum()),
    }
