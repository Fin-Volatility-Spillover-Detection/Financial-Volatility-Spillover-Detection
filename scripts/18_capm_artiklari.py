"""Adım 18: CAPM artıklarını ve betalarını üretir (veri deneyi, 2. adım için).

`00_build_processed_data.py --capm` ile AYNI hesap (aynı ham veri, pencereler ve kayan regresyon), ama yalnızca YENİ
CAPM dosyalarını yazar; git'te takip edilen mevcut işlenmiş dosyalara dokunmaz. Var olan dosyanın üstüne yazmaz.

Üretilenler (data/processed/):
  artik_capm_<frekans>_1985.csv   CAPM artıkları: (sektör − RF) − (α + β·(Mkt−RF)), kayan pencere, sadece geçmişten
  beta_capm_<frekans>_1985.csv    <sektör>_mkt betaları
Çalıştırma: python scripts/18_capm_artiklari.py
"""

import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from sektorgraf.config import load_config  # noqa: E402
from sektorgraf.data.aggregate import FREQS, compound, ff3_aggregate  # noqa: E402
from sektorgraf.data.io import load_aligned  # noqa: E402
from sektorgraf.data.residuals import rolling_factor_model  # noqa: E402

FMT = "%.4f"


def save(df: pd.DataFrame, path: Path) -> None:
    if path.exists():
        print(f"  {path.name}: zaten var, dokunulmadı")
        return
    df.index.name = "Date"
    df.to_csv(path, float_format=FMT, date_format="%Y-%m-%d")
    print(f"  {path.name:34s} {df.index[0].date()} – {df.index[-1].date()}  {df.shape}", flush=True)


def main():
    cfg = load_config()
    dp = cfg["data_prep"]
    out = cfg["paths"]["processed"]
    sectors_d, ff3_d = load_aligned(cfg)
    sectors_d, ff3_d = sectors_d.loc[dp["warmup_from"]:], ff3_d.loc[dp["warmup_from"]:]
    for freq in FREQS:
        window, min_obs = dp["windows"][freq]
        sec = compound(sectors_d, freq)
        ff = ff3_aggregate(ff3_d, freq)
        resid, coefs = rolling_factor_model(sec, ff, "capm", window, min_obs)
        resid = resid.loc[dp["analysis_start"]:]
        if resid.isna().any().any():
            raise RuntimeError(f"capm/{freq}: 1985 sonrası artıklarda NaN var")
        save(resid, out / f"artik_capm_{freq}_1985.csv")
        beta = coefs["Mkt-RF"].loc[dp["analysis_start"]:].add_suffix("_mkt")
        save(beta, out / f"beta_capm_{freq}_1985.csv")
        c = resid.corr().to_numpy()
        n = len(c)
        print(f"  [{freq}] sektörler arası ortalama korelasyon: {(c.sum() - n) / (n * n - n):.3f}", flush=True)


if __name__ == "__main__":
    main()
