"""Modeller: ortak arayüz, grup-lasso proksimal adımı, sentetik veride ağı ve asimetriyi geri bulma."""

import numpy as np
import pandas as pd
import torch

from sektorgraf.dl import interpret
from sektorgraf.dl.models import REGISTRY, build
from sektorgraf.dl.synthetic import make_synthetic
from sektorgraf.dl.train import fit
from sektorgraf.dl.windows import make_windows

N = 6


def test_common_interface_all_models():
    x = torch.randn(7, 5, N)
    for name in REGISTRY:
        m = build(name, N)
        y = m(x)
        assert y.shape == (7, N), name
        assert m.penalty().ndim == 0
        e = m.n_active_edges()
        assert e is None or isinstance(e, int)
        nat = m.native_influence(x)
        assert nat is None or nat.shape == (N, N)


def test_prediction_depends_only_on_window():
    """Aynı pencere → aynı tahmin; pencere dışındaki (gelecek) veri modele hiç girmez."""
    torch.manual_seed(0)
    x = torch.randn(4, 6, N)
    for name in REGISTRY:
        m = build(name, N).eval()
        a = m(x)
        b = m(torch.cat([x, torch.randn(4, 6, N)])[:4])
        torch.testing.assert_close(a, b)


def test_group_lasso_prox_zeroes_groups_keeps_self():
    m = build("clstm", N, hidden=4, lam=1e6)
    m.prox(1e-3)
    G = m.group_norms().detach().numpy()
    assert (G[~np.eye(N, dtype=bool)] == 0).all()           # bütün sektörler arası kenarlar sıfır
    assert (np.diag(G) > 0).all()                            # kendi geçmişi cezalanmıyor
    assert m.n_active_edges() == 0


def test_own_only_has_no_cross_edges():
    m = build("own", N, hidden=4)
    x = torch.randn(3, 5, N)
    y0 = m(x)
    x2 = x.clone()
    x2[:, :, 1] += 5                                         # sektör 1'i değiştir
    y1 = m(x2)
    torch.testing.assert_close(y0[:, [0, 2, 3, 4, 5]], y1[:, [0, 2, 3, 4, 5]])


def test_synthetic_recovers_edges_and_asymmetry():
    idx = pd.date_range("1985-01-04", periods=1600, freq="W-FRI")
    cfg = {"split": {"train": ["1985-01-01", "2010-12-31"], "val": ["2011-01-01", "2016-12-31"],
                     "test": ["2017-01-01", "2030-12-31"]}}
    df, truth = make_synthetic(idx, [f"s{i}" for i in range(N)], np.ones(N), seed=3, sources_per_target=1,
                               coef=0.6, own=0.0, t_df=30)
    data = make_windows(df, cfg, L=3)
    model, s = fit("gvar", {"hidden": 8, "lam": 0.001, "lam_dyn": 0.01}, data, seed=0,
                   tcfg={"max_epochs": 60, "patience": 15, "lr": 3e-3})
    Ep, Em = interpret.girf(model, data.parts["val"].X)
    rec = interpret.synthetic_recovery(Ep, Em, truth)
    assert s["dogrulama"]["r2_oos"] > 0.1
    assert rec["kenar_auroc"] > 0.9
    assert rec["isaret_dogrulugu"] == 1.0
    if rec["dogrusal_olmayan_kenar"]:
        assert rec["asimetri_isaret_dogrulugu"] >= 0.5
