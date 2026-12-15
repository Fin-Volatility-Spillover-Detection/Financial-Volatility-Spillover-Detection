"""Ek kontrol (SONRADAN eklendi): ham veride 49 sektörde çıkan aynı hafta yapısı SMB/HML ortak faktöründen mi geliyor?

Aynı hafta yapı testi (eski asama3/asama5) ham veriyle çıtayı (MKT + ortalama) geçti; FF3 verisinde geçmiyordu.
Burada ham sektör verisi tutulur, çıtaya SMB ve HML oynaklık şokları eklenir. TAHMİN DEĞİL: aynı haftanın bilgisi kullanılır.
Graflar (LiNGAM ebeveyn, yönsüz komşu) ham koşudan aynen alınır. Önce `6_ham_kosu.py` çalışmış olmalı.
"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
AH = HERE / "ham_kosu" / "oynaklik_ayni_hafta_lingam_rigobon"
sys.path.insert(0, str(AH))
from temel import OUT as AH_OUT, PIYASA, dm, gdy, masks, panel, var_shocks  # noqa: E402
from sektorgraf.data.aggregate import realized_variance  # noqa: E402
from sektorgraf.data.io import load_ff3  # noqa: E402
from yardimci import BASLA  # noqa: E402

PLASEBO = 100


def stil_oynakligi(index: pd.Index) -> pd.DataFrame:
    ff3 = load_ff3(gdy.cfg).loc[BASLA:]
    rv = realized_variance(ff3[["Mkt-RF", "SMB", "HML"]], "haftalik")
    n = rv["n_gun"] if "n_gun" in rv else None
    if n is None:
        n = ff3["Mkt-RF"].groupby(ff3.index.to_period("W-FRI")).size()
        n.index = rv.index[: len(n)]
    out = np.log(rv[["SMB", "HML"]].div(n, axis=0) * 5).reindex(index)
    assert out.notna().all().all(), "SMB/HML hizalanamadı"
    return out


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    Y = panel("49sektor")
    Y = pd.concat([Y, stil_oynakligi(Y.index)], axis=1)
    Ud, p = var_shocks(Y)
    cols = list(Ud.columns)
    U, M = Ud.to_numpy(), masks(Ud.index)
    sec = [k for k, c in enumerate(cols) if c not in (PIYASA, "SMB", "HML")]
    N = len(sec)
    grp = {s: g for g, ss in gdy.GROUPS.items() for s in ss} | {"Other": "Other"}
    us = U[:, sec]

    adlar = [cols[k] for k in sec]
    B = pd.read_csv(AH_OUT / "lingam_B_49sektor.csv", index_col=0)
    A = pd.read_csv(AH_OUT / "komsu_49sektor.csv", index_col=0)
    Bs = B.loc[adlar, adlar].to_numpy() != 0
    As = A.loc[adlar, adlar].to_numpy() != 0

    def tahmin(W, stil, grup):
        out = []
        for i in range(N):
            diger = [sec[j] for j in range(N) if j != i]
            Z = [np.ones(len(U)), U[:, cols.index(PIYASA)], U[:, diger].mean(1)]
            if stil:
                Z += [U[:, cols.index("SMB")], U[:, cols.index("HML")]]
            if grup:
                ayni = [sec[j] for j in range(N) if j != i and grp[adlar[j]] == grp[adlar[i]]]
                if ayni:
                    Z.append(U[:, ayni].mean(1))
            par = [sec[j] for j in range(N) if j != i and W[i, j]]
            X = np.column_stack(Z + ([U[:, par]] if par else []))
            b = np.linalg.lstsq(X[M["train"]], us[M["train"], i], rcond=None)[0]
            out.append(X @ b)
        return np.column_stack(out)

    def kayip(P, part):
        r = M[part]
        return ((us[r] - P[r]) ** 2).mean(1)

    bos = np.zeros((N, N), bool)
    satirlar = []
    for stil in (False, True):
        for grup in (False, True):
            taban = tahmin(bos, stil, grup)
            cita = "MKT + ortalama" + (" + SMB/HML" if stil else "") + (" + grup ort." if grup else "")
            for gad, W in (("LiNGAM ebeveyn", Bs), ("yönsüz komşu", As)):
                gercek = tahmin(W, stil, grup)
                sahte = []
                for _ in range(PLASEBO):
                    perm = rng.permutation(N)
                    sahte.append(tahmin(W[np.ix_(perm, perm)], stil, grup))
                for part in ("val", "test"):
                    l0, l1 = kayip(taban, part), kayip(gercek, part)
                    kazanc = 1 - l1.mean() / l0.mean()
                    pl = np.array([1 - kayip(s, part).mean() / l0.mean() for s in sahte])
                    satirlar.append({"cita": cita, "graf": gad, "bolum": part, "kazanc_%": 100 * kazanc,
                                     "p_DM": dm(l0, l1)[1], "plasebo_ort_%": 100 * pl.mean(),
                                     "plasebo_p": ((pl >= kazanc).sum() + 1) / (PLASEBO + 1)})
            print(cita, "bitti", flush=True)

    t = pd.DataFrame(satirlar)
    (HERE / "out").mkdir(exist_ok=True)
    t.to_csv(HERE / "out" / "9_ham_ayni_hafta.csv", index=False, float_format="%.5f")
    print(f"VAR p={p}")
    print(t.round(4).to_string(index=False))
