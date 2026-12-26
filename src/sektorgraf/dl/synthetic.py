"""Bilinen, doğrusal olmayan ve asimetrik etki ağıyla sentetik veri (model seçim ölçütü 2).

Ölçeklenmiş uzayda:  z[t+1, i] = own · z[t, i] + Σ_{j ∈ kaynak(i)} c_ij · f_ij(z[t, j]) + ε[t+1, i]
  f türleri: "dogrusal" f(x) = x;  "sadece_dusus" f(x) = 2·min(x, 0);  "sadece_artis" f(x) = 2·max(x, 0)
  ε: t dağılımı (kalın kuyruk), birim varyans.
Gerçek veriyle aynı tarihler, sektör adları ve eğitim std'leri kullanılır → aynı ayrım, aynı ölçek.

Gerçek GIRF (±1 şok) beklenen işaretleri:
  dogrusal:      E⁺ = c, E⁻ = −c, asimetri 0
  sadece_dusus:  |E⁻| > |E⁺|, asimetri (E⁺ + E⁻) işareti = −sign(c)
  sadece_artis:  |E⁺| > |E⁻|, asimetri işareti = +sign(c)
"""

import numpy as np
import pandas as pd

from sektorgraf.dl.tracking import RESULTS
from sektorgraf.dl.windows import load_residuals, train_scale

KINDS = ("dogrusal", "sadece_dusus", "sadece_artis")


def make_synthetic(dates, sectors, scale, seed=123, sources_per_target=2, coef=0.2, own=0.05, t_df=5):
    rng = np.random.default_rng(seed)
    N, T = len(sectors), len(dates)
    adj = np.zeros((N, N), dtype=bool)
    C = np.zeros((N, N))
    kind = np.full((N, N), "", dtype=object)
    for i in range(N):
        src = rng.choice([j for j in range(N) if j != i], size=sources_per_target, replace=False)
        for j in src:
            adj[i, j] = True
            C[i, j] = coef * rng.choice([-1, 1])
            kind[i, j] = rng.choice(KINDS, p=[0.5, 0.25, 0.25])
    lin, neg, pos = (kind == "dogrusal"), (kind == "sadece_dusus"), (kind == "sadece_artis")
    eps = rng.standard_t(t_df, size=(T, N)) / np.sqrt(t_df / (t_df - 2))
    z = np.zeros((T, N))
    z[0] = eps[0]
    for t in range(T - 1):
        x = z[t]
        drive = (C * lin) @ x + (C * neg) @ (2 * np.minimum(x, 0)) + (C * pos) @ (2 * np.maximum(x, 0))
        z[t + 1] = own * x + drive + eps[t + 1]
    z -= z.mean(axis=0)
    df = pd.DataFrame(z * scale, index=dates, columns=sectors)
    truth = {"adj": adj, "coef": C, "kind": kind}
    return df, truth


def load_or_make(cfg, scfg: dict):
    """Sentetik veriyi results/lstm/synthetic/ altından okur; yoksa üretip kaydeder."""
    d = RESULTS / "synthetic"
    d.mkdir(parents=True, exist_ok=True)
    f_data, f_truth = d / "data.csv", d / "truth.npz"
    if f_data.exists() and f_truth.exists():
        df = pd.read_csv(f_data, index_col="Date", parse_dates=True)
        t = np.load(f_truth, allow_pickle=True)
        return df, {k: t[k] for k in t.files}
    real = load_residuals(cfg)
    df, truth = make_synthetic(real.index, list(real.columns), train_scale(real, cfg),
                               seed=scfg["seed"], sources_per_target=scfg["sources_per_target"],
                               coef=scfg["coef"], own=scfg["own"], t_df=scfg["t_df"])
    df.rename_axis("Date").to_csv(f_data, float_format="%.6f")
    np.savez(f_truth, **truth)
    return df, truth
