import runpy, sys, io, contextlib, numpy as np
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    g = runpy.run_path(sys.argv[1])
mask, base_preds, lasso_stage, a4, N = g["mask"], g["base_preds"], g["lasso_stage"], g["a4"], g["N"]
def edges(a, b):
    rows = mask(a, b)
    return lasso_stage(base_preds(rows, True), rows, a4, return_coef=True)[1]
A1, A2 = edges("1985-01-01", "1998-12-31"), edges("1999-01-01", "2012-12-31")
off = ~np.eye(N, dtype=bool)
x, y = A1[off], A2[off]
nz1, nz2 = x != 0, y != 0
print(f"1985–1998 kenar: {nz1.sum()}, 1999–2012 kenar: {nz2.sum()}, ikisinde de: {(nz1 & nz2).sum()}")
print(f"rastgele beklenen ortak: {nz1.sum() * nz2.sum() / off.sum():.0f}")
both = nz1 & nz2
print(f"ortak kenarlarda işaret aynı: {(np.sign(x[both]) == np.sign(y[both])).mean():.2f}")
print(f"katsayı korelasyonu (bütün çiftler): {np.corrcoef(x, y)[0, 1]:.3f}")
k = 50
t1 = set(np.argsort(-np.abs(x))[:k]); t2 = set(np.argsort(-np.abs(y))[:k])
print(f"en güçlü {k} kenarın örtüşmesi: {len(t1 & t2)} (rastgele beklenen ~{k * k / off.sum():.1f})")
