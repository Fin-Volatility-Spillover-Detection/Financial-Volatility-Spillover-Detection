"""Kayan pencere örnekleri ve ortak ayrım.

Örnek k: girdi = r[k−L … k−1] (L dönem, 49 sektör), hedef = r[k].
Örnek, HEDEF tarihine göre eğitim / doğrulama / test bölümüne atanır. Doğrulamanın ilk örneğinin
girdi penceresi eğitim dönemindeki gerçek değerleri içerir; bu serbesttir (o tarihte bilinen değerler).

Ölçekleme: her sektör, eğitim dönemindeki standart sapmasına bölünür. Ortalama ÇIKARILMAZ:
ölçeklenmiş uzayda 0 tahmini, Zero modeliyle aynıdır.
"""

from dataclasses import dataclass

import numpy as np
import pandas as pd

from sektorgraf.data.splits import PARTS, load_processed


@dataclass
class Part:
    X: np.ndarray            # [n, L, N] ölçeklenmiş girdi
    y: np.ndarray            # [n, N] ölçeklenmiş hedef
    dates: pd.DatetimeIndex  # hedef tarihleri (t+1)


@dataclass
class WindowData:
    parts: dict              # {"train": Part, "val": Part, "test": Part}
    scale: np.ndarray        # [N] eğitim standart sapması (% birimi)
    sectors: list
    L: int

    def unscale(self, a: np.ndarray) -> np.ndarray:
        """Ölçeklenmiş değerleri yüzde birimine çevirir (son eksen = sektör)."""
        return a * self.scale


def load_residuals(cfg, freq: str = "haftalik") -> pd.DataFrame:
    """Ana girdi: FF3 artıkları (kısmi son dönem atılmış)."""
    return load_processed(cfg, f"artik_ff3_{freq}_1985.csv")


def assign_parts(dates: pd.DatetimeIndex, cfg) -> np.ndarray:
    """Her tarih için bölüm adı ("train" / "val" / "test"; dışarıda kalırsa "")."""
    out = np.full(len(dates), "", dtype=object)
    for p in PARTS:
        lo, hi = (pd.Timestamp(d) for d in cfg["split"][p])
        out[(dates >= lo) & (dates <= hi)] = p
    return out


def train_scale(df: pd.DataFrame, cfg) -> np.ndarray:
    """Sadece eğitim dönemi satırlarından sektör standart sapması."""
    train = df.loc[assign_parts(df.index, cfg) == "train"]
    return train.std(ddof=0).to_numpy(dtype=np.float64)


def make_windows(df: pd.DataFrame, cfg, L: int, scale: np.ndarray | None = None) -> WindowData:
    if scale is None:
        scale = train_scale(df, cfg)
    vals = (df.to_numpy(dtype=np.float64) / scale).astype(np.float32)
    T, N = vals.shape
    # win[s] = vals[s : s+L]; hedef k için başlangıç s = k − L
    win = np.lib.stride_tricks.sliding_window_view(vals, L, axis=0).transpose(0, 2, 1)
    X_all = np.ascontiguousarray(win[: T - L])
    y_all = vals[L:]
    dates = df.index[L:]
    part_of = assign_parts(dates, cfg)
    parts = {p: Part(X_all[part_of == p], y_all[part_of == p], dates[part_of == p]) for p in PARTS}
    return WindowData(parts=parts, scale=scale, sectors=list(df.columns), L=L)
