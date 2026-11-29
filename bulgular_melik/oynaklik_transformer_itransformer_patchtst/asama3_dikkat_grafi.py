"""Aşama 3: iTransformer'ın dikkat tablosu bir graf olarak (betimsel, nedensellik değil).

iT, M2 üstüne, h = 1, seçilen ayar, 5 tohum. Son katman dikkati (başlık ortalaması), MKT hariç.
(a) tohumlar arası Spearman (çiftlerin ortalaması), (b) doğrulama ve test ortalamaları arası Spearman,
(c) aynı hafta kısmi korelasyonuyla Spearman ((A + Aᵀ)/2 ile), (d) 49 sektörde grup içi ve gruplar arası ortalama
dikkat, 1000 etiket permütasyonuyla p. Köşegen (kendine dikkat) çıkarılır.
Kullanım: python asama3_dikkat_grafi.py [--threads 4]
"""

import itertools
import json
import sys

import numpy as np
import pandas as pd
import torch
from scipy import stats

from egitim import HERE, egit, hazirla
from ortak import gdy

OUT = HERE / "out"
AYNI_HAFTA = HERE.parent / "oynaklik_ayni_hafta_lingam_rigobon" / "out"


def ort_dikkat(model, X, idx, N):
    with torch.no_grad():
        ix = torch.tensor(idx, device=X.device)
        A = torch.cat([model(X[ix[i:i + 256]], dikkat_don=True)[1] for i in range(0, len(ix), 256)])
    return A.mean(0).cpu().numpy()[:N, :N]


def ust(A):
    return A[np.triu_indices(len(A), 1)]


def disi(A):
    return A[~np.eye(len(A), dtype=bool)]


if __name__ == "__main__":
    th = int(sys.argv[sys.argv.index("--threads") + 1]) if "--threads" in sys.argv else 8
    torch.set_num_threads(th)
    rng = np.random.default_rng(0)
    ozet = []
    for panel in ("12grup", "49sektor"):
        L, d, k = json.loads((OUT / f"secilen_ayarlar_{panel}_h1.json").read_text())["iT|M2"]
        v = hazirla(panel, 1)
        N, R = v["y"].shape[1], v["R"]
        Av, At, epoklar = [], [], []
        for s in range(5):
            r = egit(v, "iT", "M2", L, d, k, s)
            epoklar.append(r["en_iyi_epoch"])
            Av.append(ort_dikkat(r["model"], r["X"], np.where(R["val"])[0], N))
            At.append(ort_dikkat(r["model"], r["X"], np.where(R["test"])[0], N))
        Am = np.mean(At, 0)
        pd.DataFrame(Am, v["isimler"], v["isimler"]).to_csv(OUT / f"asama3_dikkat_{panel}.csv", float_format="%.5f")
        s_tohum = np.mean([stats.spearmanr(disi(a), disi(b))[0] for a, b in itertools.combinations(At, 2)])
        s_vt = stats.spearmanr(disi(np.mean(Av, 0)), disi(Am))[0]
        K = pd.read_csv(AYNI_HAFTA / f"kismi_kor_egitim_{panel}.csv", index_col=0).loc[v["isimler"], v["isimler"]]
        s_kk = stats.spearmanr(ust((Am + Am.T) / 2), ust(K.to_numpy()))[0]
        row = {"panel": panel, "L": L, "d": d, "katman": k, "en_iyi_epochlar": str(epoklar),
               "spearman_tohumlar": s_tohum, "spearman_val_test": s_vt, "spearman_kismi_kor": s_kk}
        if panel == "49sektor":
            grp = {s: g for g, ss in gdy.GROUPS.items() for s in ss} | {"Other": "Other"}
            g = np.array([grp[c] for c in v["isimler"]])
            S = (Am + Am.T) / 2
            off = ~np.eye(N, dtype=bool)

            def ici(gg):
                same = (gg[:, None] == gg[None, :]) & off
                return S[same].mean(), S[~(gg[:, None] == gg[None, :])].mean()

            gi, ga = ici(g)
            perm = np.array([ici(rng.permutation(g))[0] for _ in range(1000)])
            row |= {"grup_ici_ort": gi, "gruplar_arasi_ort": ga, "grup_ici_p": ((perm >= gi).sum() + 1) / 1001}
        ozet.append(row)
        print(row, flush=True)
    pd.DataFrame(ozet).to_csv(OUT / "asama3_ozet.csv", index=False, float_format="%.4f")
