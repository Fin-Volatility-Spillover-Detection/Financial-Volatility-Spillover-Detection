"""Task 1 testleri: iTransformer, iT-öz, PatchTST ve plasebo akışı."""

import torch

from modeller import ITransformer, PatchTST

B, L, N = 3, 13, 5


def _x(seed=0):
    g = torch.Generator().manual_seed(seed)
    return torch.randn(B, L, N, generator=g)


def _it(**kw):
    torch.manual_seed(0)
    m = ITransformer(n_tok=N, L=L, d=16, katman=2, **kw)
    m.eval()
    return m


def test_sekiller():
    torch.manual_seed(0)
    x = _x()
    it = _it()
    out, att = it(x, dikkat_don=True)
    assert out.shape == (B, N)
    assert att.shape == (B, N, N)
    assert torch.allclose(att.sum(-1), torch.ones(B, N), atol=1e-5)
    pt = PatchTST(L=L, d=16, katman=1)
    pt.eval()
    assert pt(x).shape == (B, N)


def test_oz_mask_diger_tokenlardan_bagimsiz():
    x = _x()
    x2 = x.clone()
    x2[..., 2] += 3.0
    oz = _it(oz=True)
    with torch.no_grad():
        assert torch.allclose(oz(x)[:, 0], oz(x2)[:, 0], atol=1e-6)
    tam = _it(oz=False)
    with torch.no_grad():
        assert (tam(x)[:, 0] - tam(x2)[:, 0]).abs().max() > 1e-6


def test_itransformer_permutasyon_esdegisken():
    x = _x()
    P = [4, 0, 3, 1, 2]
    m = _it()
    with torch.no_grad():
        assert torch.allclose(m(x[..., P]), m(x)[..., P], atol=1e-5)


def test_plasebo_gercek_digerlerinden_bagimsiz():
    x, xk = _x(0), _x(1)
    m = _it()
    x2 = x.clone()
    x2[..., 2] += 3.0
    xk2 = xk.clone()
    xk2[..., 2] += 3.0
    with torch.no_grad():
        base = m(x, x_kayik=xk)[:, 0]
        assert torch.allclose(base, m(x2, x_kayik=xk)[:, 0], atol=1e-6)
        assert (base - m(x, x_kayik=xk2)[:, 0]).abs().max() > 1e-6


def test_patchtst_kanal_bagimsiz():
    x = _x()
    x2 = x.clone()
    x2[..., 2] += 3.0
    torch.manual_seed(0)
    m = PatchTST(L=L, d=16, katman=2)
    m.eval()
    with torch.no_grad():
        assert torch.allclose(m(x)[:, 0], m(x2)[:, 0], atol=1e-6)
