"""LSTM pencereleri: look-ahead yok, hedef tarihine göre ayrım, ölçek sadece eğitimden."""

import numpy as np
import pandas as pd

from sektorgraf.dl import metrics
from sektorgraf.dl.windows import assign_parts, make_windows

CFG = {"split": {"train": ["1985-01-01", "1999-12-31"], "val": ["2000-01-01", "2004-12-31"],
                 "test": ["2005-01-01", "2010-12-31"]}}


def _df(seed=0):
    idx = pd.date_range("1985-01-04", "2010-12-31", freq="W-FRI")
    rng = np.random.default_rng(seed)
    return pd.DataFrame(rng.normal(size=(len(idx), 3)) * [1, 2, 3], index=idx, columns=list("abc"))


def test_window_contents_and_target_alignment():
    df = _df()
    d = make_windows(df, CFG, L=4)
    v = d.parts["val"]
    k = df.index.get_loc(v.dates[0])
    np.testing.assert_allclose(v.X[0], df.iloc[k - 4:k].to_numpy() / d.scale, rtol=1e-6)
    np.testing.assert_allclose(v.y[0], df.iloc[k].to_numpy() / d.scale, rtol=1e-6)
    assert v.dates[0] == pd.Timestamp("2000-01-07")          # hedef tarihi doğrulamanın ilk haftası


def test_no_lookahead_inputs_unchanged_by_future():
    df = _df()
    d1 = make_windows(df, CFG, L=8)
    df2 = df.copy()
    cut = df.index.get_loc(pd.Timestamp("2003-06-06"))
    df2.iloc[cut:] *= 100                                    # t ≥ cut değerleri değişti
    d2 = make_windows(df2, CFG, L=8)
    np.testing.assert_allclose(d1.scale, d2.scale)          # ölçek sadece eğitimden
    v1, v2 = d1.parts["val"], d2.parts["val"]
    m = v1.dates <= df.index[cut]                           # hedefi ≤ cut olan örneklerin girdisi < cut
    np.testing.assert_array_equal(v1.X[m], v2.X[m])


def test_split_by_target_date_disjoint_complete():
    df = _df()
    d = make_windows(df, CFG, L=13)
    tr, va, te = d.parts["train"], d.parts["val"], d.parts["test"]
    assert tr.dates.max() < va.dates.min() and va.dates.max() < te.dates.min()
    assert len(tr.X) + len(va.X) + len(te.X) == len(df) - 13
    assert (assign_parts(va.dates, CFG) == "val").all()


def test_metrics_zero_reference():
    rng = np.random.default_rng(1)
    y = rng.normal(size=(200, 5))
    z = np.zeros_like(y)
    assert metrics.r2_oos(y, z) == 0.0
    assert metrics.direction_accuracy(y, z) == 0.5
    assert np.isclose(metrics.r2_oos(y, y), 1.0)
    dm = metrics.diebold_mariano(y, y * 0.5)                 # B (yarı hata) daha iyi
    assert dm["dm"] > 0 and dm["p_b_better"] < 0.01
    assert metrics.diebold_mariano(y, y)["p_two"] == 1.0
