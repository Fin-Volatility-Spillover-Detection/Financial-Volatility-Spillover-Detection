"""Aday modeller. Hepsi aynı arayüz: forward(x [B, L, N]) → ŷ [B, N] (ölçeklenmiş uzayda)."""

from sektorgraf.dl.models.base import SectorModel
from sektorgraf.dl.models.clstm import ComponentLSTM
from sektorgraf.dl.models.imv_lstm import IMVLSTM
from sektorgraf.dl.models.lstm_gvar import LSTMGVAR
from sektorgraf.dl.models.lstm_plain import PlainLSTM
from sektorgraf.dl.models.lstm_shared import SharedLSTM

# Komut satırındaki adlar → (sınıf, sabit ayarlar)
REGISTRY = {
    "clstm": (ComponentLSTM, {}),                    # M1
    "imv": (IMVLSTM, {}),                            # M2
    "gvar": (LSTMGVAR, {}),                          # M3
    "plain": (PlainLSTM, {}),                        # M4
    "own": (ComponentLSTM, {"own_only": True}),      # ablasyon: sadece kendi geçmişi
    "shared": (SharedLSTM, {}),                      # M5: ekip planındaki paylaşımlı LSTM (is_bolumu.md §4)
}

TITLES = {
    "clstm": "M1 cLSTM + grup-lasso",
    "imv": "M2 IMV-LSTM",
    "gvar": "M3 LSTM-GVAR",
    "plain": "M4 Düz LSTM",
    "own": "LSTM-own (kendi geçmişi)",
    "shared": "M5 Paylaşımlı LSTM (kendi geçmişi)",
}


def build(name: str, n_series: int, **hp) -> SectorModel:
    cls, fixed = REGISTRY[name]
    return cls(n_series=n_series, **{**hp, **fixed})


__all__ = ["SectorModel", "ComponentLSTM", "IMVLSTM", "LSTMGVAR", "PlainLSTM", "SharedLSTM", "REGISTRY", "TITLES", "build"]
