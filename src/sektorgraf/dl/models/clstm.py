"""M1: component-wise LSTM + grup-lasso (Tank vd. 2022, "Neural Granger Causality").

Her hedef sektör i için ayrı bir LSTM (49 LSTM, tek tensörde paralel). Kaynak sektör j'nin i'nin
LSTM'ine giden bütün girdi ağırlıkları W_ih[i, :, j] (4H sayı) bir gruptur. Grup-lasso proksimal adımı
bir grubu tamamen sıfıra çekerse: "j, i'nin Granger nedeni değil".

own_only=True → her LSTM sadece kendi sektörünü görür (LSTM-own = doğrusal olmayan AR).
penalize_self=False → kendi geçmişi cezalanmaz (AR iç içe; seyreklik sadece sektörler ARASI kenarlarda).
"""

import math

import numpy as np
import torch
from torch import nn

from sektorgraf.dl.models.base import SectorModel


class ComponentLSTM(SectorModel):
    native_name = "‖W_ij‖ (grup normu)"

    def __init__(self, n_series: int, hidden: int = 16, lam: float = 0.0, dropout: float = 0.0,
                 own_only: bool = False, penalize_self: bool = False, cross_init: float = 1.0, **_):
        super().__init__()
        N, H = n_series, hidden
        self.N, self.H, self.lam, self.own_only, self.penalize_self = N, H, lam, own_only, penalize_self
        k = 1 / math.sqrt(H)
        # cross_init < 1: sektörler arası girdi ağırlıkları küçük başlar; kenar ancak veri desteklerse büyür
        init_scale = cross_init + (1 - cross_init) * torch.eye(N)
        self.W_ih = nn.Parameter(torch.empty(N, 4 * H, N).uniform_(-k, k) * init_scale[:, None, :])
        self.W_hh = nn.Parameter(torch.empty(N, 4 * H, H).uniform_(-k, k))
        self.b = nn.Parameter(torch.empty(N, 4 * H).uniform_(-k, k))
        self.w_out = nn.Parameter(torch.empty(N, H).uniform_(-k, k))
        self.b_out = nn.Parameter(torch.zeros(N))
        self.drop = nn.Dropout(dropout)
        self.register_buffer("mask", torch.eye(N) if own_only else torch.ones(N, N))
        if own_only:
            with torch.no_grad():
                self.W_ih.mul_(self.mask[:, None, :])

    def forward(self, x):
        B, L, N = x.shape
        W = self.W_ih * self.mask[:, None, :]
        xin = torch.einsum("btj,igj->btig", x, W)            # [B, L, N, 4H]
        h = x.new_zeros(B, N, self.H)
        c = x.new_zeros(B, N, self.H)
        for t in range(L):
            g = xin[:, t] + torch.einsum("bik,igk->big", h, self.W_hh) + self.b
            i, f, gg, o = g.chunk(4, dim=-1)
            c = torch.sigmoid(f) * c + torch.sigmoid(i) * torch.tanh(gg)
            h = torch.sigmoid(o) * torch.tanh(c)
        return (self.drop(h) * self.w_out).sum(-1) + self.b_out

    def group_norms(self) -> torch.Tensor:
        return (self.W_ih * self.mask[:, None, :]).norm(dim=1)   # [N_i, N_j]

    @torch.no_grad()
    def prox(self, lr: float) -> None:
        if self.lam <= 0 or self.own_only:
            return
        norms = self.W_ih.norm(dim=1)
        shrink = torch.clamp(1 - lr * self.lam / norms.clamp_min(1e-12), min=0.0)
        if not self.penalize_self:
            shrink.fill_diagonal_(1.0)
        self.W_ih.mul_(shrink[:, None, :])

    def n_params(self) -> int:
        n = sum(p.numel() for p in self.parameters())
        return n - (self.W_ih.shape[1] * self.N * (self.N - 1) if self.own_only else 0)

    def n_active_edges(self) -> int:
        G = self.group_norms().detach().clone()
        G.fill_diagonal_(0)
        return int((G > 0).sum())

    @torch.no_grad()
    def native_influence(self, X=None) -> np.ndarray:
        return self.group_norms().cpu().numpy()
