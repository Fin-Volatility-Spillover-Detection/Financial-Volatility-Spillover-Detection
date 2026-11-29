"""Aşama 2: yön. VAR-LiNGAM (ana) ve Rigobon (bağımsız kontrol, yalnızca 12 grup).

Kenar kümesi: Aşama 1'de anlamlı çıkan sektör–sektör kenarları (out/komsu_{panel}.csv).
Yön olasılığı: 13 haftalık blok önyüklemesi (12 grup 200, 49 sektör 100 tekrar).
"Güvenli" yön: P(yön) ≥ 0,8.
H2a: (i) LiNGAM–Rigobon uyuşması > %50 (binom p < 0,05, ≥ 10 kenar);
     (ii) LiNGAM 1985–98 ve 1999–2012 yönleri uyuşuyor (binom p < 0,05).
Kaydedilen: out/lingam_B_{panel}.csv (eğitim nokta tahmini; satır i etkilenen, sütun j etkileyen).
"""

import sys

import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from scipy import stats

from temel import OUT, PIYASA, block_boot, lingam_B, masks, panel, regimes, rigobon_B, var_shocks

CONF = 0.8


def dir_counts(B, edges):
    """Her kenar (i, j) için: +1 j → i, −1 i → j, 0 yok."""
    out = np.zeros(len(edges))
    for k, (i, j) in enumerate(edges):
        a, b = abs(B[i, j]), abs(B[j, i])
        out[k] = 0 if a == b else (1 if a > b else -1)
    return out


def boot_dirs(X, edges, fn, n, seed):
    def one(s):
        rng = np.random.default_rng(seed + s)
        ix = block_boot(len(X), 13, rng)
        return dir_counts(fn(ix), edges)

    D = np.array(Parallel(n_jobs=8)(delayed(one)(s) for s in range(n)))
    return (D == 1).mean(0), (D == -1).mean(0)


def summarize(p_ji, p_ij):
    """Güvenli yön: +1 (j → i), −1 (i → j), 0 belirsiz."""
    return np.where(p_ji >= CONF, 1, np.where(p_ij >= CONF, -1, 0))


def binom(agree, n):
    return float(stats.binomtest(agree, n, 0.5, alternative="greater").pvalue) if n else np.nan


if __name__ == "__main__":
    panels = sys.argv[1:] or ["12grup", "49sektor"]
    rows = []
    for pn in panels:
        nb = 200 if pn == "12grup" else 100
        U, p = var_shocks(panel(pn))
        M = masks(U.index)
        cols = list(U.columns)
        A = pd.read_csv(OUT / f"komsu_{pn}.csv", index_col=0)
        idx = {c: cols.index(c) for c in A.columns}
        edges = [(idx[a], idx[b]) for ii, a in enumerate(A.columns) for b in A.columns[ii + 1:] if A.loc[a, b]]
        X = {k: U[M[k]].to_numpy() for k in ("train", "yari1", "yari2")}
        B, order = lingam_B(X["train"])
        pd.DataFrame(B, cols, cols).to_csv(OUT / f"lingam_B_{pn}.csv", float_format="%.5f")
        print(f"\n[{pn}] LiNGAM nedensel sıra (ilk 6): {[cols[k] for k in order[:6]]} · "
              f"MKT sırası: {order.index(cols.index(PIYASA)) + 1}/{len(cols)} · kenar: {len(edges)}", flush=True)
        L = {}
        for part in ("train", "yari1", "yari2"):
            Xp = X[part]
            n = nb if part == "train" else nb // 2
            L[part] = summarize(*boot_dirs(Xp, edges, lambda ix, Xp=Xp: lingam_B(Xp[ix])[0], n, 1))
            print(f"  LiNGAM [{part}] güvenli yön: {int((L[part] != 0).sum())}/{len(edges)}", flush=True)
        both = (L["yari1"] != 0) & (L["yari2"] != 0)
        ag = int((L["yari1"][both] == L["yari2"][both]).sum())
        rows.append({"panel": pn, "test": "LiNGAM yarı1 vs yarı2", "kenar": len(edges), "ikisi_de_guvenli": int(both.sum()),
                     "uyusan": ag, "oran": ag / both.sum() if both.sum() else np.nan, "binom_p": binom(ag, int(both.sum()))})
        if pn == "12grup":
            Xt = X["train"]
            for rn, bad in regimes(U.index).items():
                b = bad[M["train"]]
                Rg = summarize(*boot_dirs(Xt, edges, lambda ix: rigobon_B(Xt[ix], b[ix])[0], nb, 2))
                both = (L["train"] != 0) & (Rg != 0)
                ag = int((L["train"][both] == Rg[both]).sum())
                rows.append({"panel": pn, "test": f"LiNGAM vs Rigobon [{rn}]", "kenar": len(edges),
                             "rigobon_guvenli": int((Rg != 0).sum()), "ikisi_de_guvenli": int(both.sum()), "uyusan": ag,
                             "oran": ag / both.sum() if both.sum() else np.nan, "binom_p": binom(ag, int(both.sum()))})
                print(f"  Rigobon [{rn}] güvenli yön: {int((Rg != 0).sum())}/{len(edges)}", flush=True)
        # güvenli LiNGAM yönleri (eğitim)
        dl = [(cols[j], cols[i]) if d == 1 else (cols[i], cols[j]) for (i, j), d in zip(edges, L["train"]) if d != 0]
        pd.DataFrame(dl, columns=["etkileyen", "etkilenen"]).to_csv(OUT / f"lingam_guvenli_yonler_{pn}.csv", index=False)
        if pn == "12grup":
            print("  güvenli LiNGAM yönleri (eğitim):")
            for a, b in dl:
                print(f"    {a} → {b}")
    t = pd.DataFrame(rows)
    old = OUT / "asama2_yon.csv"
    if old.exists() and len(panels) == 1:
        t = pd.concat([pd.read_csv(old).query("panel not in @panels"), t])
    t.to_csv(old, index=False, float_format="%.4f")
    pd.set_option("display.width", 250)
    print("\n" + t.round(3).to_string(index=False))
