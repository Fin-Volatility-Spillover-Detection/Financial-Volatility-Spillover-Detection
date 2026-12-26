"""M4: düz çok değişkenli LSTM (ortak gövde, 49 çıktı). Yorumlanabilirlik yapısı yok;
etki matrisi sadece modelden bağımsız yöntemlerle (ablasyon, GIRF, IG) çıkarılır. Referans model."""

from torch import nn

from sektorgraf.dl.models.base import SectorModel


class PlainLSTM(SectorModel):
    def __init__(self, n_series: int, hidden: int = 32, layers: int = 1, dropout: float = 0.0, **_):
        super().__init__()
        self.lstm = nn.LSTM(n_series, hidden, num_layers=layers, batch_first=True,
                            dropout=dropout if layers > 1 else 0.0)
        self.drop = nn.Dropout(dropout)
        self.head = nn.Linear(hidden, n_series)

    def forward(self, x):
        out, _ = self.lstm(x)
        return self.head(self.drop(out[:, -1]))
