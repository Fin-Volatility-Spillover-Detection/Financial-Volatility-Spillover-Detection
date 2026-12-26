"""M5: paylaşımlı LSTM (docs/is_bolumu.md §4, "Kişi C: LSTM" ilk sürümü).

Bütün sektörler için ortak TEK bir LSTM (ağırlıklar paylaşılır). Her sektörün girdisi sadece KENDİ son L
haftalık artığı, çıktısı bir sonraki haftanın artığı. Yani AR'nin doğrusal olmayan, 49 sektörün verisini
havuzlayan karşılığı (eğitim örnekleri ≈ 1461 × 49 (sektör, hafta) çifti).

Sektörler arası etki TANIM GEREĞİ sıfırdır (etki matrisi boş); bu yüzden etki matrisi adayı değil,
tahmin referansıdır. sector_embed > 0 verilirse sektör kimliği gömmesi eklenir (isteğe bağlı varyant).
"""

import torch
from torch import nn

from sektorgraf.dl.models.base import SectorModel


class SharedLSTM(SectorModel):
    def __init__(self, n_series: int, hidden: int = 32, dropout: float = 0.0, sector_embed: int = 0, **_):
        super().__init__()
        self.N, self.E = n_series, sector_embed
        self.emb = nn.Embedding(n_series, sector_embed) if sector_embed > 0 else None
        self.lstm = nn.LSTM(1 + sector_embed, hidden, batch_first=True)
        self.drop = nn.Dropout(dropout)
        self.head = nn.Linear(hidden, 1)

    def forward(self, x):
        B, L, N = x.shape
        seq = x.permute(0, 2, 1).reshape(B * N, L, 1)                  # her (örnek, sektör) ayrı dizi
        if self.emb is not None:
            ids = torch.arange(N, device=x.device).repeat(B)
            seq = torch.cat([seq, self.emb(ids)[:, None, :].expand(-1, L, -1)], dim=-1)
        out, _ = self.lstm(seq)
        return self.head(self.drop(out[:, -1])).view(B, N)

    def n_active_edges(self) -> int:
        return 0
