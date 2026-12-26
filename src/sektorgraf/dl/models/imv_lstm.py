"""M2: IMV-LSTM (Guo, Lin & Antulov-Fantulin 2019), 49 çıktılı uyarlama.

Kodlayıcı (IMV-Tensor): her sektör j'nin kendi gizli durumu h^j ∈ R^d var ve sadece kendi geçmişinden
güncellenir (sektör bazında tensör ağırlıklar).
Zamansal dikkat: g_j = Σ_t α_tj h_t^j.  Özellik: z_j = [g_j ; h_L^j].
Hedef i için değişken dikkati (uyarlama): β_ij = softmax_j(q_i · tanh(K z_j)),
tahmin ŷ_i = Σ_j β_ij · (w_i · z_j + c_ij).

β[i, j] (örnekler üzerinden ortalama) = j'nin i tahminindeki önemi. Negatif değildir; YÖN vermez.
"""

import math

import numpy as np
import torch
from torch import nn

from sektorgraf.dl.models.base import SectorModel


class IMVLSTM(SectorModel):
    native_name = "β_ij (değişken dikkati)"

    def __init__(self, n_series: int, hidden: int = 8, attn: int = 16, dropout: float = 0.0, **_):
        super().__init__()
        N, d = n_series, hidden
        self.N, self.d = N, d
        k = 1 / math.sqrt(d)
        self.W = nn.Parameter(torch.empty(N, 4 * d, d).uniform_(-k, k))
        self.U = nn.Parameter(torch.empty(N, 4 * d).uniform_(-k, k))
        self.b = nn.Parameter(torch.zeros(N, 4 * d))
        self.v_temp = nn.Parameter(torch.empty(N, d).uniform_(-k, k))     # zamansal dikkat
        self.K = nn.Linear(2 * d, attn)
        self.q = nn.Parameter(torch.empty(N, attn).normal_(0, 0.1))        # hedef sorguları
        self.w_mu = nn.Parameter(torch.empty(N, 2 * d).normal_(0, 0.01))   # hedef i'nin okuma vektörü
        self.c_mu = nn.Parameter(torch.zeros(N, N))
        self.drop = nn.Dropout(dropout)
        self._beta = None

    def _encode(self, x):
        B, L, N = x.shape
        h = x.new_zeros(B, N, self.d)
        c = x.new_zeros(B, N, self.d)
        hs = []
        for t in range(L):
            g = torch.einsum("bjk,jgk->bjg", h, self.W) + x[:, t, :, None] * self.U + self.b
            i, f, gg, o = g.chunk(4, dim=-1)
            c = torch.sigmoid(f) * c + torch.sigmoid(i) * torch.tanh(gg)
            h = torch.sigmoid(o) * torch.tanh(c)
            hs.append(h)
        Hs = torch.stack(hs, dim=1)                                        # [B, L, N, d]
        alpha = torch.softmax((Hs * self.v_temp).sum(-1), dim=1)           # [B, L, N]
        g = (alpha[..., None] * Hs).sum(1)                                 # [B, N, d]
        return torch.cat([g, h], dim=-1)                                   # [B, N, 2d]

    def forward(self, x):
        z = self.drop(self._encode(x))
        keys = torch.tanh(self.K(z))                                       # [B, N_j, a]
        beta = torch.softmax(torch.einsum("bja,ia->bij", keys, self.q), dim=-1)   # [B, N_i, N_j]
        mu = torch.einsum("bjk,ik->bij", z, self.w_mu) + self.c_mu         # [B, N_i, N_j]
        self._beta = beta
        return (beta * mu).sum(-1)

    @torch.no_grad()
    def native_influence(self, X=None) -> np.ndarray | None:
        if X is None:
            return None
        betas = []
        for s in range(0, len(X), 512):
            self.forward(X[s:s + 512])
            betas.append(self._beta.mean(0) * len(X[s:s + 512]))
        return (torch.stack(betas).sum(0) / len(X)).cpu().numpy()
