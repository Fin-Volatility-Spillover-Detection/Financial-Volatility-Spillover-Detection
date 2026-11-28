"""Neural Granger ek kontroller: (1) sabit epoch ile iki yarı kararlılığı, (2) 49 sektörde uzun eğitim duyarlılığı."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
panel, K, H, lam, epochs = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
sys.argv_orig = list(sys.argv)  # --uzun: 49 sektörde 20000 epoch duyarlılık kontrolü
sys.argv = ["ng", "--panel", panel]
src = (HERE / "neural_granger.py").read_text().split("if args.bench:")[0]
g = {"__file__": str(HERE / "neural_granger.py"), "__name__": "ngstab"}
exec(compile(src, "neural_granger.py", "exec"), g)
np, stats, train, tr, va, te, dt, N, mse, P2, args = (g[k] for k in
    ("np", "stats", "train", "tr", "va", "te", "dt", "N", "mse", "P2", "args"))
off = ~np.eye(N, dtype=bool)
k_top = max(10, off.sum() // 10)
args.max_epochs = epochs
print(f"\n[{panel}] sabit {epochs} epoch, K={K} H={H} λ={lam}, erken durdurma yok", flush=True)

def half(a, b, seeds=3):
    fit = tr & (dt >= a).to_numpy() & (dt <= b).to_numpy()
    return np.mean([train(K, H, lam, s, fit=fit, stop=fit, patience=10**9)[1] for s in range(seeds)], axis=0)

H1, H2 = half("1985-01-01", "1998-12-31"), half("1999-01-01", "2012-12-31")
import pandas as pd
od = HERE / "out" / f"ng_{panel}"
pd.DataFrame(H1, index=g["names"], columns=g["names"]).to_csv(od / "kenarlar_NG_1985_1998.csv", float_format="%.5f")
pd.DataFrame(H2, index=g["names"], columns=g["names"]).to_csv(od / "kenarlar_NG_1999_2012.csv", float_format="%.5f")
top = lambda M: set(np.argsort(-M[off])[:k_top])
print(f"  kenar sayısı {(H1[off] > 0).sum()} / {(H2[off] > 0).sum()} (olası {off.sum()})")
print(f"  kenar gücü Spearman (1985–98 vs 1999–2012): {stats.spearmanr(H1[off], H2[off])[0]:.3f}")
print(f"  en güçlü {k_top} kenar örtüşmesi: {len(top(H1) & top(H2))} (rastgele beklenen {k_top**2 / off.sum():.1f})")
net = lambda M: M.sum(0) - M.sum(1)
print(f"  net yayıcı sıralaması Spearman: {stats.spearmanr(net(H1), net(H2))[0]:.3f}")

if panel == "49sektor" and "--uzun" in sys.argv_orig:
    args.max_epochs = 20000
    P, _, ep = train(K, H, lam, 0)
    print(f"  uzun eğitim (en çok 20000 epoch, doğrulamada erken durdurma): en iyi epoch {ep}, "
          f"doğrulama MSE {mse(P, va):.4f} (5000 sınırıyla tohum 0 ≈ 0.8698–0.8709), "
          f"M2'ye göre R² doğrulama {1 - mse(P, va) / mse(P2, va):.4f}, test {1 - mse(P, te) / mse(P2, te):.4f}")
