"""Deney A1: hocanın 0/1 olay boyutları, HAR + ortak (M2) çıtasının üstüne (plan 17, aşama 4a).

Modeller (her düğüm ayrı doğrusal model, QLIKE kaybı; önceki graf çalışmalarıyla aynı kurulum):
  M2        : kendi HAR (1, 4, 13 hafta) + ortak oynaklık (49 sektör ortalaması ve piyasa, HAR biçimi)
  M2+tur    : + olay türü 0/1 boyutları (savaş, finansal kriz, ...; bütün düğümlerde aynı) + piyasa geneli olay
  M2+sektor : + düğümün kendi sektörünü vuran aktif olay var mı (0/1)
  M2+ikisi  : ikisi birlikte
Aktif pencere K ∈ {1, 4, 13} hafta; her model için K yalnız doğrulamada (2013–2018) seçilir.
Plasebo: olay özellikleri 52 hafta kaydırılır (np.roll), aynı K ile yeniden fit edilir.

Test (2019–2026) üç alt kümede raporlanır (hocanın kriz / normal ayrımı; tanım geçicidir, Alperen'le ortaklaşacak):
  tum       : bütün test haftaları
  kriz      : hedef dönemi, piyasa geneli ya da finansal kriz türünde bir olayın başlangıcından sonraki 13 hafta
              içinde kalan haftalar
  normal    : geri kalan haftalar
  sektor_olay : (hafta, düğüm) hücreleri; düğümün sektörü son 4 hafta içinde başlayan bir olayla vurulmuş

Çalıştırma (bu klasörden): ../../.venv/bin/python deney_olay_bayrak.py
"""

import importlib.util
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
from scipy.optimize import minimize

from ortak import GRUPLAR, VERI

KLASOR = Path(__file__).resolve().parent
OUT = KLASOR / "out"
OUT.mkdir(exist_ok=True)

_spec = importlib.util.spec_from_file_location(
    "graf_ortak", KLASOR.parent / "oynaklik_graf_har_ghar_gnnhar_qlike" / "ortak.py")
go = importlib.util.module_from_spec(_spec)
sys.path.insert(0, str(KLASOR.parent / "oynaklik_graf_har_ghar_gnnhar_qlike"))
_spec.loader.exec_module(go)

PENCERELER = (1, 4, 13)
GRUP_SEKTOR = {ad: ss for _, (ad, ss) in GRUPLAR.items()}


def fit_node(X, y, fit):
    """Tek düğüm, QLIKE kaybı (asama2_ghar.fit_node ile aynı). Dönüş: log tahmin f (T)."""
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

    c0 = b.copy()
    c0[0] += s2 / 2
    return Z @ minimize(obj, c0, jac=True, method="L-BFGS-B").x


def tahmin(feats, y, fit):
    return np.exp(np.column_stack([fit_node(feats[i], y[:, i], fit) for i in range(y.shape[1])]))


def olay_ozellikleri(Y, K, kaydir=0):
    tur = pd.read_csv(VERI / f"hafta_tur_K{K}.csv", index_col=0, parse_dates=True).reindex(Y.index)
    sek = pd.read_csv(VERI / f"hafta_sektor_K{K}.csv", index_col=0, parse_dates=True).reindex(Y.index)
    if Y.shape[1] != 49:  # 12 grup paneli: gruptaki herhangi bir sektör
        sek = pd.DataFrame({g: sek[GRUP_SEKTOR[g]].max(axis=1) for g in Y.columns}, index=Y.index)
    else:
        sek = sek.reindex(columns=Y.columns, fill_value=0)  # Other: hiçbir olay yok
    T, S = tur.to_numpy(float), sek.to_numpy(float)
    if kaydir:
        T, S = np.roll(T, kaydir, axis=0), np.roll(S, kaydir, axis=0)
    return T, S


def kriz_haftalari(Y, h):
    """Satır t: hedef dönemi (t+1..t+h) bir kriz penceresine değiyor mu?"""
    o = pd.read_csv(VERI / "olaylar.csv", dtype=str).fillna("")
    o = o[(o.kapsam == "piyasa") | (o.tur == "finansal_kriz")]
    idx = np.searchsorted(Y.index.values, pd.to_datetime(o.baslangic).values, side="left")
    k = np.zeros(len(Y), bool)
    for b in idx:
        k[b:b + 13] = True
    hedef = np.zeros(len(Y), bool)
    for j in range(1, h + 1):
        hedef |= np.roll(k, -j)
    return hedef


def dm_t(d):
    """Hücre farkları için basit tek yönlü t testi (bağımsızlık varsayımı)."""
    st = d.mean() / (d.std(ddof=1) / np.sqrt(len(d)))
    return float(st), float(1 - stats.t.cdf(st, len(d) - 1))


def calistir(panel, h):
    Y = go.PANELS[panel]
    R, tg = go.rows(Y, h)
    y = np.nan_to_num(tg.to_numpy())
    own, com = go.own_feats(Y), go.common_feats()
    base = [np.column_stack([o, com]) for o in own]
    N = Y.shape[1]

    def specs(T, S):
        return {"M2+tur": [np.column_stack([b, T]) for b in base],
                "M2+sektor": [np.column_stack([b, S[:, i]]) for i, b in enumerate(base)],
                "M2+ikisi": [np.column_stack([b, T, S[:, i]]) for i, b in enumerate(base)]}

    L = lambda lv, r: go.qlike(np.exp(y[r]), lv[r])  # noqa: E731
    m2 = tahmin(base, y, R["train"])
    sonuc = {"M2": {"K": None, "lv": m2, "plasebo": None}}
    for K in PENCERELER:
        T, S = olay_ozellikleri(Y, K)
        for ad, f in specs(T, S).items():
            lv = tahmin(f, y, R["train"])
            q = L(lv, R["val"]).mean()
            if ad not in sonuc or q < sonuc[ad]["qval"]:
                sonuc[ad] = {"K": K, "lv": lv, "qval": q}
    for ad in ("M2+tur", "M2+sektor", "M2+ikisi"):
        T, S = olay_ozellikleri(Y, sonuc[ad]["K"], kaydir=52)
        sonuc[ad]["plasebo"] = tahmin(specs(T, S)[ad], y, R["train"])

    kriz = kriz_haftalari(Y, h)
    _, S4 = olay_ozellikleri(Y, 4)
    alt = {"tum": R["test"], "kriz": R["test"] & kriz, "normal": R["test"] & ~kriz}
    satirlar = []
    for ad, s in sonuc.items():
        for parca, r in [("val", R["val"])] + list(alt.items()):
            lm, l2 = L(s["lv"], r), L(m2, r)
            st, p = go.dm(l2.mean(1), lm.mean(1), lags=4 if h == 1 else 8) if ad != "M2" else (np.nan, np.nan)
            satir = {"panel": panel, "h": h, "model": ad, "K": s["K"], "parca": parca, "hafta": int(r.sum()),
                     "QLIKE": lm.mean(), "oran_M2": lm.mean() / l2.mean(), "p_vs_M2": p}
            if s.get("plasebo") is not None and parca != "val":
                lp = L(s["plasebo"], r)
                satir["oran_plasebo"] = lm.mean() / lp.mean()
                satir["p_vs_plasebo"] = go.dm(lp.mean(1), lm.mean(1), lags=4 if h == 1 else 8)[1]
            satirlar.append(satir)
        # sektör olay hücreleri (yalnız test)
        hucre = R["test"][:, None] & (S4 > 0)
        if ad != "M2" and hucre.sum() > 1:
            d = go.qlike(np.exp(y), m2)[hucre] - go.qlike(np.exp(y), s["lv"])[hucre]
            satirlar.append({"panel": panel, "h": h, "model": ad, "K": s["K"], "parca": "sektor_olay",
                             "hafta": int(hucre.sum()),
                             "QLIKE": go.qlike(np.exp(y), s["lv"])[hucre].mean(),
                             "oran_M2": go.qlike(np.exp(y), s["lv"])[hucre].mean()
                             / go.qlike(np.exp(y), m2)[hucre].mean(),
                             "p_vs_M2": dm_t(d)[1]})
    return satirlar


def main():
    tum = []
    for panel in ("12grup", "49sektor"):
        for h in (1, 4):
            tum += calistir(panel, h)
            print(f"bitti: {panel} h={h}", flush=True)
    tab = pd.DataFrame(tum)
    tab.to_csv(OUT / "deney_olay_bayrak.csv", index=False, float_format="%.5f")
    pd.set_option("display.width", 200)
    for (panel, h), g in tab.groupby(["panel", "h"], sort=False):
        print(f"\n[{panel} · h={h}]  oran < 1: M2'den az hata · p: tek yönlü DM")
        print(g.drop(columns=["panel", "h"]).round(4).to_string(index=False))


if __name__ == "__main__":
    main()
