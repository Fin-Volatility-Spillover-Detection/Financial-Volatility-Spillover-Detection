"""Ön kontrol: haftalık veride "aynı hafta" görünen birlikte hareketin ne kadarı AYNI GÜN, ne kadarı FARKLI GÜNLERDE?

Günlük veriye geçmek yalnızca birlikte hareketin bir kısmı farklı günlerde oluyorsa (dün j, bugün i) yön bilgisi verir.
Oynaklık vekili: |günlük FF3 artığı| (günlük RV yok; gün içi veri yok). Ortak faktör: her gün kesitsel ortalama |artık|
ve |Mkt-RF| üzerine regresyon artığı (katsayılar eğitimden). Yalnızca eğitim dönemi (1985–2012).

Haftalık kovaryansın gecikme ayrışımı (5 günlük hafta): cov(Σx, Σy) ≈ 5·c0 + Σ_{k=1..4} (5−k)(c_k + c_−k),
c_k = cov(x_t, y_{t+k}). Aynı gün payı = 5·c0 / toplam.
"""

from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
r = pd.read_csv(ROOT / "data/processed/artik_ff3_gunluk_1985.csv", parse_dates=["Date"], index_col="Date")
f = pd.read_csv(ROOT / "data/processed/ff3_gunluk_1983.csv", parse_dates=["Date"], index_col="Date")
r = r.loc["1985-01-01":"2012-12-31"].dropna()
a = r.abs()
mk = f["Mkt-RF"].reindex(a.index).abs()
cs = a.mean(axis=1)
X = np.column_stack([np.ones(len(a)), cs, mk])
B = np.linalg.lstsq(X, a.to_numpy(), rcond=None)[0]
U = a.to_numpy() - X @ B
U = (U - U.mean(0)) / U.std(0)
T, N = U.shape
print(f"Eğitim günleri: {T}, sektör: {N}")
res = a.to_numpy() - X @ B
print(f"Ortak faktörün (kesitsel ort. + |piyasa|) |artık| varyansındaki ortalama payı: "
      f"{1 - (res.var(0) / a.to_numpy().var(0)).mean():.2f}")


def cc(k):
    """C_k[i, j] = corr(x_i,t , x_j,t+k)."""
    return U[: T - k].T @ U[k:] / (T - k) if k else U.T @ U / T


C = {k: cc(k) for k in range(5)}
iu = np.triu_indices(N, 1)
c0 = C[0][iu]
lagsum = sum((5 - k) * (C[k][iu] + C[k].T[iu]) for k in range(1, 5))
total = 5 * c0 + lagsum
print("\nBütün çiftler (ortalama):")
print(f"  aynı gün korelasyonu c0: ort. {c0.mean():+.4f}, |c0| ort. {np.abs(c0).mean():.4f}")
for k in range(1, 5):
    ck = np.concatenate([C[k][iu], C[k].T[iu]])
    print(f"  {k} gün gecikmeli c{k}: ort. {ck.mean():+.4f}, |c{k}| ort. {np.abs(ck).mean():.4f}")
print(f"  haftalık kovaryansta aynı gün payı (toplamların oranı): {(5 * c0).sum() / total.sum():.2f}")

pairs = [("Hardw", "Chips"), ("Steel", "Mines"), ("MedEq", "Drugs"), ("Gold", "Mines"), ("Aero", "Guns"),
         ("Banks", "Fin"), ("Food", "Beer"), ("Hardw", "Softw"), ("Chems", "Paper")]
cols = list(r.columns)
print("\nHaftalık analizdeki en güçlü çiftler: c0 ve 1 gün gecikme (iki yön)")
print(f"  {'çift':16s} {'aynı gün':>9s} {'A dün→B bugün':>14s} {'B dün→A bugün':>14s} {'aynı gün payı':>14s}")
rows = []
for x, y in pairs:
    i, j = cols.index(x), cols.index(y)
    s0 = C[0][i, j]
    ab, ba = C[1][i, j], C[1][j, i]
    lag = sum((5 - k) * (C[k][i, j] + C[k][j, i]) for k in range(1, 5))
    share = 5 * s0 / (5 * s0 + lag)
    rows.append((x, y, s0, ab, ba, share))
    print(f"  {x + '–' + y:16s} {s0:+9.3f} {ab:+14.3f} {ba:+14.3f} {share:14.2f}")
se = 1 / np.sqrt(T)
# yön asimetrisi: c1[i,j] − c1[j,i] (i dün → j bugün eksi tersi). Gürültü SH ≈ √2/√T
asym = (C[1] - C[1].T)[iu]
se_a = np.sqrt(2 / T)
print(f"\nYön asimetrisi (1 gün): |c1(i→j) − c1(j→i)| > 2·SH ({2 * se_a:.3f}) olan çift oranı: "
      f"{(np.abs(asym) > 2 * se_a).mean():.3f} (gürültüde beklenen ≈ 0,05; volatilite kümelenmesi yüzünden SH gerçekte daha büyük)")
print("Kalıcılık: güçlü çiftlerde gecikme 1–4 ortalaması (iki yön):")
for x, y in pairs:
    i, j = cols.index(x), cols.index(y)
    print(f"  {x + '–' + y:16s} " + "  ".join(f"c{k} {(C[k][i, j] + C[k][j, i]) / 2:+.3f}" for k in range(1, 5)))
print(f"\nTek bir korelasyonun standart hatası ≈ {se:.3f} (2 SH ≈ {2 * se:.3f})")
pd.DataFrame(rows, columns=["A", "B", "ayni_gun", "A_dun_B_bugun", "B_dun_A_bugun", "ayni_gun_payi"]).to_csv(
    Path(__file__).resolve().parent / "gun_ici_hafta_ici_ciftler.csv", index=False, float_format="%.4f")
