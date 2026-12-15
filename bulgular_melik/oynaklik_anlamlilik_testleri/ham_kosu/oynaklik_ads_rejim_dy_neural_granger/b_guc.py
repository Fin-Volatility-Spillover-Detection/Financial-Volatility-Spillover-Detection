"""B testinin gücü: kriz ağı İKİ YARIDA BİREBİR AYNI olsaydı, 45 ve 77 haftayla Spearman kaç çıkardı?"""
import sys, numpy as np
from pathlib import Path
from scipy import stats
H = Path(__file__).resolve().parent
src = (H / "ads_rejim.py").read_text().split("# ------------------------------------------------------------------ C.")[0]
src = src.replace('log("\\n[A]', 'log = lambda *a, **k: None\nif False: log("\\n[A]').replace("rowsA = regime_block", "rowsA = [] or None  # atla\n#")
g = {"__file__": str((H / "ads_rejim.py").resolve()), "__name__": "x"}
exec(compile(src, "ads_rejim", "exec"), g)
np_, gdy, Y, S, REG, MAIN, early, dy = np, g["gdy"], g["Y"], g["S"], g["REG"], g["MAIN"], g["early"], g["dy"]
Xc = gdy.remove_pc1(Y, Y.loc[S["train"][0]:S["train"][1]].index)[0].to_numpy()
lbl = REG[MAIN]
t = np.where(lbl)[0]; t = t[t + 1 < len(Xc)]
Z = np.column_stack([np.ones(len(t)), Xc[t]])
B = np.linalg.lstsq(Z, Xc[t + 1], rcond=None)[0]
U = Xc[t + 1] - Z @ B
Sig = U.T @ U / (len(t) - Z.shape[1])
L = np.linalg.cholesky(Sig + 1e-10 * np.eye(len(Sig)))
rng = np.random.default_rng(1)
off = ~np.eye(Xc.shape[1], dtype=bool)
rhos = []
for _ in range(500):
    Xs = Xc.copy()
    Xs[t + 1] = Z @ B + rng.standard_normal((len(t), Xc.shape[1])) @ L.T  # aynı ağdan üretilmiş kriz haftası geçişleri
    a = dy(Xs, lbl & early)[0]; b = dy(Xs, lbl & ~early)[0]
    rhos.append(stats.spearmanr(a[off], b[off])[0])
rhos = np.array(rhos)
print(f"Ağ iki yarıda AYNI olsaydı beklenen Spearman: ort {rhos.mean():.3f}, %5–%95 aralığı [{np.quantile(rhos, .05):.3f}, {np.quantile(rhos, .95):.3f}]")
print(f"Gözlenen 0.060'un bu dağılımda altında kalma oranı: {(rhos <= 0.060).mean():.3f}")
