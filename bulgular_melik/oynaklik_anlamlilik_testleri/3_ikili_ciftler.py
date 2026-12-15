"""S4: "j sektörü i'yi etkiliyor" denen çiftlerin kaçı tesadüf?

Her sıralı çift (j → i, 49 × 48 = 2352) için: i'nin HAR'ına (isteğe bağlı ortak oynaklık) j'nin 1 ve 4 haftalık
gecikmesi eklenir (doğrusal Granger testi).
  - Eğitimde: HAC (Newey–West) Wald testi → p; aile içi BH → q
  - Testte (2019–2026): j eklenince tahmin iyileşiyor mu (DM, log hata) → p
  - Plasebo: j serisi 104 hafta kaydırılır (gerçek ilişki olamaz); aynı sayımlar yanlış pozitif oranını verir
Ek olarak Diebold–Yılmaz toplam yayılması ve tablonun eğitimin iki yarısındaki uyumu.
Çıktı: out/3_cift_ozet.csv, out/3_toplantidaki_ciftler.csv, out/3_dy.csv, out/3_ciftler_<girdi>.csv
"""

import importlib.util

import numpy as np
import pandas as pd
from scipy import stats

from yardimci import GIRDILER, HERE, OUT, bh, dm_p, har, kendi, ortak_ozellik, panel, pencereler, satirlar

_spec = importlib.util.spec_from_file_location("girdi", HERE / "2_girdi_turu.py")
girdi_turu = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(girdi_turu)

TOPLANTI = [("Drugs", "Hlth"), ("Drugs", "MedEq"), ("Aero", "Ships"), ("Aero", "Guns"), ("Steel", "FabPr"),
            ("Steel", "Autos"), ("Oil", "Mines"), ("Soda", "Autos")]
L_NW = 4


def wald_p(X, y):
    """Son iki katsayı sıfır mı? HAC kovaryansı, ki-kare(2)."""
    XtX = np.linalg.inv(X.T @ X)
    b = XtX @ (X.T @ y)
    u = X * (y - X @ b)[:, None]
    S = u.T @ u
    for L in range(1, L_NW + 1):
        G = u[L:].T @ u[:-L]
        S += (1 - L / (L_NW + 1)) * (G + G.T)
    V = XtX @ S @ XtX
    R = b[-2:]
    return float(stats.chi2.sf(R @ np.linalg.solve(V[-2:, -2:], R), 2))


def cift_testleri(girdi, ortakli, kaydir=0):
    Y, MKT, _ = panel(girdi)
    R, y = satirlar(Y, 1, "haftalik")
    tr, te = R["train"], R["test"]
    own = kendi(Y, "haftalik")
    com = ortak_ozellik(Y, MKT, "haftalik")
    l1, l4 = (np.nan_to_num(L.to_numpy()) for L in har(Y, pencereler("haftalik")[:2]))
    adlar = list(Y.columns)
    sat = []
    for i, hedef in enumerate(adlar):
        B = np.column_stack([np.ones(len(Y)), own[i]] + ([com] if ortakli else []))
        b0 = np.linalg.lstsq(B[tr], y[tr, i], rcond=None)[0]
        k0 = (y[te, i] - B[te] @ b0) ** 2
        for j, kaynak in enumerate(adlar):
            if i == j:
                continue
            ek = np.column_stack([l1[:, j], l4[:, j]])
            if kaydir:
                ek = np.roll(ek, kaydir, axis=0)
            X = np.column_stack([B, ek])
            b1 = np.linalg.lstsq(X[tr], y[tr, i], rcond=None)[0]
            k1 = (y[te, i] - X[te] @ b1) ** 2
            sat.append({"kaynak": kaynak, "hedef": hedef, "p_egitim": wald_p(X[tr], y[tr, i]),
                        "oran_test": k1.mean() / k0.mean(), "p_test": dm_p(k0, k1, L_NW)})
    t = pd.DataFrame(sat)
    t["q_egitim"] = bh(t.p_egitim)
    t["q_test"] = bh(t.p_test)
    return t


def say(t):
    anlamli = t.q_egitim < 0.05
    tekrar = anlamli & (t.p_test < 0.05) & (t.oran_test < 1)
    return {"cift": len(t), "egitim_p05": int((t.p_egitim < 0.05).sum()), "egitim_q05": int(anlamli.sum()),
            "bunlardan_testte_p05": int(tekrar.sum()), "bunlardan_testte_kotulesen": int((anlamli & (t.oran_test > 1)).sum()),
            "testte_q05": int(((t.q_test < 0.05) & (t.oran_test < 1)).sum())}


def yayilma():
    sat = []
    for g in GIRDILER:
        Y, _, _ = panel(g)
        R, _ = satirlar(Y, 1, "haftalik")
        X = Y.to_numpy()[R["train"]]
        yari = len(X) // 2
        kosegen = ~np.eye(49, dtype=bool)
        tam, a, b = (girdi_turu.dy_tablosu(v) for v in (X, X[:yari], X[yari:]))
        sat.append({"girdi": g, "toplam_yayilma_%": 100 * (1 - np.trace(tam) / 49),
                    "iki_yari_spearman": stats.spearmanr(a[kosegen], b[kosegen]).statistic,
                    "ilk_bilesen_varyans_%": 100 * np.linalg.eigvalsh(np.corrcoef(X.T))[-1] / 49})
    return pd.DataFrame(sat)


if __name__ == "__main__":
    pd.set_option("display.width", 220)
    ozet, secili = [], []
    for girdi in GIRDILER:
        for ortakli in (False, True):
            for kaydir, tur in ((0, "gercek"), (104, "plasebo")):
                t = cift_testleri(girdi, ortakli, kaydir)
                ek = {"girdi": girdi, "ortak_kontrol": ortakli, "tur": tur}
                ozet.append({**ek, **say(t)})
                if tur == "gercek":
                    t.assign(ortak_kontrol=ortakli).to_csv(
                        OUT / f"3_ciftler_{girdi}_{'ortakli' if ortakli else 'ortaksiz'}.csv", index=False,
                        float_format="%.6f")
                    ci = t.set_index(["kaynak", "hedef"]).loc[TOPLANTI].reset_index()
                    secili.append(ci.assign(girdi=girdi, ortak_kontrol=ortakli))
                print("bitti", girdi, ortakli, tur, flush=True)
    o, s, d = pd.DataFrame(ozet), pd.concat(secili), yayilma()
    o.to_csv(OUT / "3_cift_ozet.csv", index=False)
    s.to_csv(OUT / "3_toplantidaki_ciftler.csv", index=False, float_format="%.6f")
    d.to_csv(OUT / "3_dy.csv", index=False, float_format="%.4f")
    print(o.to_string(index=False))
    print(s[["girdi", "ortak_kontrol", "kaynak", "hedef", "p_egitim", "q_egitim", "oran_test", "p_test"]]
          .round(4).to_string(index=False))
    print(d.round(3).to_string(index=False))
