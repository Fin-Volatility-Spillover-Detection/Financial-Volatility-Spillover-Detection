"""M3: LSTM-GVAR. GVAR'ın (Marcinkevičs & Vogt 2021) uyarlaması; katsayı üreten ağ LSTM.

ŷ_{t+1} = c + Σ_{k=1..K} Ψ_{k,t} · r_{t−k+1},   Ψ_{k,t} = A_k + D_k(h_t)
  A_k: sabit 49×49 matris (doğrusal VAR kısmı)
  D_k(h_t): LSTM'in son gizli durumundan üretilen, duruma bağlı düzeltme
D ≡ 0 ise model doğrusal VAR(K)'ya indirgenir; L1 cezasıyla VAR-Lasso'nun karşılığı.

Ψ_{1,t}[i, j]: j'nin bu dönemki değerinin i'nin gelecek dönemine İŞARETLİ etkisi (ölçeklenmiş uzayda,
yani 1σ_j şokun σ_i cinsinden etkisi). Zamanla değişir.

Ceza: lam · ortalama |Ψ| (köşegen dışı) · N  +  lam_dyn · ortalama |D|² (duruma bağlılığı küçük tutar).
"""

import numpy as np
import torch
from torch import nn

from sektorgraf.dl.models.base import SectorModel


class LSTMGVAR(SectorModel):
    native_name = "ortalama Ψ_ij (işaretli katsayı)"

    def __init__(self, n_series: int, hidden: int = 16, lags: int = 1, lam: float = 0.0,
                 lam_dyn: float = 0.0, dropout: float = 0.0, edge_tol: float = 0.01, **_):
        super().__init__()
        N = n_series
        self.N, self.K, self.lam, self.lam_dyn, self.edge_tol = N, lags, lam, lam_dyn, edge_tol
        self.lstm = nn.LSTM(N, hidden, batch_first=True)
        self.drop = nn.Dropout(dropout)
        self.A = nn.Parameter(torch.zeros(lags, N, N))
        self.D = nn.Linear(hidden, lags * N * N)
        nn.init.normal_(self.D.weight, 0, 1e-3)
        nn.init.zeros_(self.D.bias)
        self.c = nn.Parameter(torch.zeros(N))
        self.register_buffer("offdiag", 1 - torch.eye(N))
        self._psi = self._dyn = None

    def coefficients(self, x):
        """Ψ [B, K, N, N] ve duruma bağlı kısım D [B, K, N, N]."""
        B = x.shape[0]
        out, _ = self.lstm(x)
        dyn = self.D(self.drop(out[:, -1])).view(B, self.K, self.N, self.N)
        return self.A[None] + dyn, dyn

    def forward(self, x):
        psi, dyn = self.coefficients(x)
        lagged = x.flip(1)[:, : self.K]                                    # [B, K, N]: r_t, r_{t−1}, …
        self._psi, self._dyn = psi, dyn
        return torch.einsum("bkij,bkj->bi", psi, lagged) + self.c

    def penalty(self):
        if self._psi is None:
            return torch.zeros(())
        p = self.lam * (self._psi.abs() * self.offdiag).mean() * self.N
        return p + self.lam_dyn * (self._dyn ** 2).mean() * self.N

    @torch.no_grad()
    def _mean_psi(self, X, absolute=False):
        acc, n = 0.0, 0
        for s in range(0, len(X), 512):
            psi, _ = self.coefficients(X[s:s + 512])
            p = psi[:, 0].abs() if absolute else psi[:, 0]
            acc = acc + p.sum(0)
            n += len(psi)
        return (acc / n).cpu().numpy()

    def n_active_edges(self) -> int:
        A = self.A[0].detach().abs() * self.offdiag
        return int((A > self.edge_tol).sum())

    @torch.no_grad()
    def native_influence(self, X=None) -> np.ndarray:
        if X is None:
            return self.A[0].detach().cpu().numpy()
        return self._mean_psi(X)
