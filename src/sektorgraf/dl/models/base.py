"""Ortak model arayüzü."""

import numpy as np
import torch
from torch import nn


class SectorModel(nn.Module):
    """forward(x [B, L, N]) → ŷ [B, N]. Etki matrisi kuralı: satır i = etkilenen, sütun j = etkileyen."""

    #: Modelin kendi ürettiği etki ölçüsünün adı (grafik ve raporlarda)
    native_name: str | None = None

    def penalty(self) -> torch.Tensor:
        """Kayba eklenen türevlenebilir ceza (son forward'a göre). Varsayılan: yok."""
        return torch.zeros(())

    def prox(self, lr: float) -> None:
        """Optimizasyon adımından sonra uygulanan proksimal adım (grup-lasso). Varsayılan: yok."""

    def n_params(self) -> int:
        """Etkin parametre sayısı (maskelenmiş ağırlıklar hariç)."""
        return sum(p.numel() for p in self.parameters())

    def n_active_edges(self) -> int | None:
        """Etkin (sıfır olmayan) sektörler arası kenar sayısı; tanımsızsa None."""
        return None

    @torch.no_grad()
    def native_influence(self, X: torch.Tensor | None = None) -> np.ndarray | None:
        """Modele özgü 49×49 etki ölçüsü; yoksa None."""
        return None
