"""Alperen'in v0 olay listesi MODEL GİRDİSİ olarak (kriz pencereleri değil; yalnız olayın başlangıç tarihi).

Bakılmadan önce sabitlenen kurulum: ham getiri, 1970-07'den; çıta HAR + ortak (M2). t haftasında yalnız tarihi
t haftasının sonuna kadar olan olaylar görülür; bitiş tarihi ve kriz penceresi kullanılmaz.
  M2+tur    : son K haftada başlayan olayların türü (0/1) + piyasa geneli olay
  M2+kaynak : kaynağı Oil / Banks / Fin olan olay (0/1; bütün sektörlerde aynı: başka sektöre yayılma)
  M2+sektor : sektörün kendisi kaynaklı olay (0/1)
  M2+hepsi  : üçü birlikte
_havuz: ek özelliklerin katsayısı bütün sektörlerde ortak. K ∈ {1, 4, 13} yalnız doğrulamada seçilir.
Plasebo: olay özellikleri 52 hafta kaydırılır. Liste: kapsam içi bütün olaylar; ek olarak en az 2 modelin bulduğu.

Uyarı: tarihler olay anında bilinir, ama HANGİ olayların listeye girdiği sonradan bakılarak seçildi.
Önce `6_ham_kosu.py` çalışmış olmalı (ham veri okuyucusu oradan).
"""

import importlib.util
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize

from yardimci import OUT, REPO, bh, kriz_etiketi

GRAF = Path(__file__).resolve().parent / "ham_kosu" / "oynaklik_graf_har_ghar_gnnhar_qlike"
sys.path.insert(0, str(GRAF))
_spec = importlib.util.spec_from_file_location("graf_ham", GRAF / "ortak.py")
go = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(go)

KAYNAKLAR = ("Oil", "Banks", "Fin")
PENCERELER = (1, 4, 13)


def fit_node(X, y, fit):
    X1 = np.column_stack([np.ones(len(X)), X])
    mu, sd = X1[fit].mean(0), X1[fit].std(0)
    mu[0], sd[0] = 0.0, 1.0
    sd[sd == 0] = 1.0
    Z = (X1 - mu) / sd
    b = np.linalg.lstsq(Z[fit], y[fit], rcond=None)[0]
    s2 = (y[fit] - Z[fit] @ b).var()
    rv, Zf = np.exp(y[fit]), Z[fit]

    def obj(c):
        f = Zf @ c
        e = rv * np.exp(-f)
        return np.mean(e + f), Zf.T @ (1 - e) / len(f)

    b[0] += s2 / 2
    return Z @ minimize(obj, b, jac=True, method="L-BFGS-B").x


def tahmin(feats, y, fit):
    return np.exp(np.column_stack([fit_node(feats[i], y[:, i], fit) for i in range(y.shape[1])]))


def tahmin_havuz(F, X, y, tr):
    Xt = X[tr].reshape(-1, X.shape[2])
    mu, sd = Xt.mean(0), Xt.std(0)
    sd[sd == 0] = 1.0
    Z = (X - mu) / sd
    Zf, Ff, rv = Z[tr].reshape(-1, X.shape[2]), F[tr].ravel(), np.exp(y[tr]).ravel()

    def obj(g):
        f = Ff + Zf @ g
        e = rv * np.exp(-f)
        return np.mean(e + f), Zf.T @ (1 - e) / len(f)

    g = minimize(obj, np.zeros(X.shape[2]), jac=True, method="L-BFGS-B").x
    return np.exp(F + Z @ g)


def ozellikler(ev, Y, cuma, K, kaydir=0):
    """tur (T × p), kaynak (T × 3), sektor (T × N). t satırı: (t − K hafta, t] aralığında başlayan olaylar."""
    d = ev.date_consensus.to_numpy()
    aktif = (d[None, :] <= cuma.values[:, None]) & (d[None, :] > cuma.values[:, None] - np.timedelta64(7 * K, "D"))
    turler = sorted(ev.type.unique())
    T = np.column_stack([aktif[:, (ev.type == t).to_numpy()].any(1) for t in turler]
                        + [aktif[:, (ev.origin_sector == "Market").to_numpy()].any(1)])
    S0 = np.column_stack([aktif[:, (ev.origin_sector == k).to_numpy()].any(1) for k in KAYNAKLAR])
    sektor = {c: aktif[:, (ev.origin_sector == c).to_numpy()].any(1) for c in go.gdy.Y49.columns}
    if Y.shape[1] == 49:
        S = np.column_stack([sektor[c] for c in Y.columns])
    else:
        S = np.column_stack([np.any([sektor[c] for c in go.gdy.GROUPS[g]], axis=0) for g in Y.columns])
    out = [T.astype(float), S0.astype(float), S.astype(float)]
    return [np.roll(a, kaydir, axis=0) for a in out] if kaydir else out


def calistir(ev, liste, panel, h):
    Y = go.PANELS[panel]
    R, tg = go.rows(Y, h)
    y = np.nan_to_num(tg.to_numpy())
    tr, N = R["train"], Y.shape[1]
    cuma = Y.index + pd.to_timedelta((4 - Y.index.dayofweek) % 7, unit="D")
    base = [np.column_stack([o, go.common_feats()]) for o in go.own_feats(Y)]
    m2 = tahmin(base, y, tr)
    F2 = np.log(m2)

    def modeller(T, S0, S):
        rep = lambda a: np.repeat(a[:, None, :], N, axis=1)  # noqa: E731
        ek = {"tur": [T] * N, "kaynak": [S0] * N, "sektor": [S[:, [i]] for i in range(N)],
              "hepsi": [np.column_stack([T, S0, S[:, i]]) for i in range(N)]}
        havuz = {"tur": rep(T), "kaynak": rep(S0), "sektor": S[:, :, None],
                 "hepsi": np.concatenate([rep(T), rep(S0), S[:, :, None]], axis=2)}
        out = {f"M2+{a}": lambda a=a: tahmin([np.column_stack([b, e]) for b, e in zip(base, ek[a])], y, tr) for a in ek}
        out.update({f"M2+{a}_havuz": lambda a=a: tahmin_havuz(F2, havuz[a], y, tr) for a in havuz})
        return {k: f() for k, f in out.items()}

    en = {}
    for K in PENCERELER:
        for ad, lv in modeller(*ozellikler(ev, Y, cuma, K)).items():
            q = go.qlike(np.exp(y[R["val"]]), lv[R["val"]]).mean()
            if ad not in en or q < en[ad][0]:
                en[ad] = (q, K, lv)
    plasebo = {K: modeller(*ozellikler(ev, Y, cuma, K, kaydir=52)) for K in {v[1] for v in en.values()}}

    kriz = kriz_etiketi(cuma, h)
    lag = 4 if h == 1 else 8
    q2 = go.qlike(np.exp(y), m2)
    satirlar = []
    for ad, (_, K, lv) in en.items():
        q, qp = go.qlike(np.exp(y), lv), go.qlike(np.exp(y), plasebo[K][ad])
        for parca, r in (("tum", R["test"]), ("kriz", R["test"] & kriz), ("normal", R["test"] & ~kriz)):
            satirlar.append({"liste": liste, "panel": panel, "h": h, "model": ad, "K": K, "parca": parca,
                             "hafta": int(r.sum()), "oran_M2": q[r].mean() / q2[r].mean(),
                             "p_vs_M2": go.dm(q2[r].mean(1), q[r].mean(1), lags=lag)[1],
                             "oran_plasebo": q[r].mean() / qp[r].mean(),
                             "p_vs_plasebo": go.dm(qp[r].mean(1), q[r].mean(1), lags=lag)[1]})
    return satirlar


def main():
    e = pd.read_csv(REPO / "crisis_labels_v0/data/merged/events_merged.csv", parse_dates=["date_consensus"])
    e = e[e.scope == "in_scope"]
    satirlar = []
    for liste, ev in (("hepsi", e), ("en az 2 model", e[e.n_models >= 2])):
        print(f"{liste}: {len(ev)} olay", flush=True)
        for panel in ("12grup", "49sektor"):
            for h in (1, 4):
                satirlar += calistir(ev, liste, panel, h)
                print(f"bitti: {liste} {panel} h={h}", flush=True)
    t = pd.DataFrame(satirlar)
    t["q"] = t.groupby("parca").p_vs_M2.transform(lambda s: bh(s.to_numpy()))
    t.to_csv(OUT / "11_alperen_olay_girdi.csv", index=False, float_format="%.5f")
    pd.set_option("display.width", 220)
    for parca, g in t.groupby("parca"):
        iyi = g[(g.oran_M2 < 1) & (g.p_vs_M2 < 0.05)]
        print(f"\n== {parca}: {len(g)} karşılaştırma · M2'den iyi ve p<0,05: {len(iyi)} · q<0,05: {(iyi.q < 0.05).sum()}"
              f" · plaseboyu da geçen: {(iyi.p_vs_plasebo < 0.05).sum()} · oran aralığı {g.oran_M2.min():.3f}–{g.oran_M2.max():.3f}")
        if len(iyi):
            print(iyi.drop(columns="parca").round(4).to_string(index=False))


if __name__ == "__main__":
    main()
