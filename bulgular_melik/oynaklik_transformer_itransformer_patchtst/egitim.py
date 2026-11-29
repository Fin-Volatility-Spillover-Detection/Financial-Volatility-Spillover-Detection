"""Veri hazırlığı, pencereler ve eğitim (iT, iT-öz, PatchTST; "tek" ve "M2" kurulumları).

Plan: bulgular_melik/14_plan_transformer.md
Kurallar: ölçekleme yalnızca eğitim satırlarından; pencere t'de biter; erken durdurma doğrulama QLIKE'ı (seviye);
seviye = exp(f + s²/2), s² eğitim artık varyansı. Kayıp: log hedefte MSE.
"""

import sys
from pathlib import Path

import numpy as np
import torch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "oynaklik_graf_har_ghar_gnnhar_qlike"))
from asama2_ghar import fit_model  # noqa: E402
from ortak import MKT, PANELS, common_feats, own_feats, qlike, rows  # noqa: E402

from modeller import ITransformer, PatchTST  # noqa: E402

torch.set_num_threads(8)
CIHAZ = torch.device("cuda" if torch.cuda.is_available() else "cpu")


def pencereler(Z: np.ndarray, L: int) -> np.ndarray:
    """T × n → T × L × n; satır t = Z[t−L+1 .. t], baştaki eksik kısım Z[0] ile doldurulur."""
    pad = np.concatenate([np.repeat(Z[:1], L - 1, axis=0), Z], axis=0)
    idx = np.arange(Z.shape[0])[:, None] + np.arange(L)[None, :]
    return pad[idx]


def hazirla(panel: str, h: int) -> dict:
    Y = PANELS[panel]
    R, tg = rows(Y, h)
    y = np.nan_to_num(tg.to_numpy())
    Z = np.column_stack([Y.to_numpy(), MKT.reindex(Y.index).to_numpy()])
    tr = R["train"]
    Zs = np.nan_to_num((Z - Z[tr].mean(0)) / Z[tr].std(0))
    own, com = own_feats(Y), common_feats()
    out = {"Zs": Zs, "y": y, "R": R, "mu_y": y[tr].mean(0), "sd_y": y[tr].std(0), "isimler": list(Y.columns)}
    for ad, feats in (("M1", own), ("M2", [np.column_stack([o, com]) for o in own])):
        F, _ = fit_model(feats, y, tr, "mse")
        s2 = np.var((y - F)[tr], axis=0)
        out[ad] = {"F": F, "s2": s2, "seviye": np.exp(F + s2 / 2)}
    return out


def _model(tur, n_tok, L, d, katman):
    if tur == "PatchTST":
        return PatchTST(L=L, d=d, katman=katman)
    return ITransformer(n_tok=n_tok, L=L, d=d, katman=katman, oz=(tur == "iT-oz"))


def egit(veri: dict, tur: str, kurulum: str, L: int, d: int, katman: int, tohum: int,
         kaydirma: np.ndarray | None = None, max_ep: int = 200, sabir: int = 10, bs: int = 64, olcut: str = "qlike") -> dict:
    """olcut: 'qlike' (oynaklık, seviye QLIKE) ya da 'mse' (getiri; erken durdurma doğrulama MSE'si)."""
    torch.manual_seed(tohum)
    rng = np.random.default_rng(tohum)
    y, R = veri["y"], veri["R"]
    N = y.shape[1]
    X = torch.tensor(pencereler(veri["Zs"], L), dtype=torch.float32, device=CIHAZ)
    Xk = None
    if kaydirma is not None:
        assert tur == "iT", "plasebo akışı yalnızca iT için"
        Zk = np.column_stack([np.roll(veri["Zs"][:, j], int(k)) for j, k in enumerate(kaydirma)])
        Xk = torch.tensor(pencereler(Zk, L), dtype=torch.float32, device=CIHAZ)
    m = _model(tur, veri["Zs"].shape[1], L, d, katman).to(CIHAZ)
    if kurulum == "M2":
        nn_init = torch.nn.init
        nn_init.zeros_(m.cikis.weight)
        nn_init.zeros_(m.cikis.bias)
        taban, olcek = torch.tensor(veri["M2"]["F"], dtype=torch.float32), torch.ones(N)
    else:
        taban = torch.tensor(np.broadcast_to(veri["mu_y"], y.shape).copy(), dtype=torch.float32)
        olcek = torch.tensor(veri["sd_y"], dtype=torch.float32)
    taban, olcek = taban.to(CIHAZ), olcek.to(CIHAZ)
    yt = torch.tensor(y, dtype=torch.float32, device=CIHAZ)
    tr = np.where(R["train"])[0]

    def ileri(idx):
        o = (m(X[idx]) if Xk is None else m(X[idx], Xk[idx]))[:, :N]
        return taban[idx] + olcek * o

    def hepsi():
        m.eval()
        with torch.no_grad():
            f = torch.cat([ileri(torch.arange(i, min(i + 512, len(y)), device=CIHAZ))
                           for i in range(0, len(y), 512)]).cpu().numpy()
        m.train()
        s2 = np.var((y - f)[R["train"]], axis=0)
        return f, s2

    def val_q():
        f, s2 = hepsi()
        v = R["val"]
        if olcut == "mse":
            return float(((y[v] - f[v]) ** 2).mean())
        return float(qlike(np.exp(y[v]), np.exp(f[v] + s2 / 2)).mean())

    opt = torch.optim.Adam(m.parameters(), lr=1e-3, weight_decay=1e-4)
    en_iyi, durum, kotu, en_iyi_ep = val_q(), {k: v.clone() for k, v in m.state_dict().items()}, 0, -1
    for ep in range(max_ep):
        perm = tr[rng.permutation(len(tr))]
        for i in range(0, len(perm), bs):
            idx = torch.tensor(perm[i:i + bs], device=CIHAZ)
            kayip = ((ileri(idx) - yt[idx]) ** 2).mean()
            opt.zero_grad()
            kayip.backward()
            opt.step()
        v = val_q()
        if v < en_iyi - 1e-7:
            en_iyi, kotu, en_iyi_ep = v, 0, ep
            durum = {k: t.clone() for k, t in m.state_dict().items()}
        else:
            kotu += 1
            if kotu >= sabir:
                break
    m.load_state_dict(durum)
    f, s2 = hepsi()
    m.eval()
    return {"seviye": np.exp(f + s2 / 2), "f": f, "val_qlike": en_iyi, "en_iyi_epoch": en_iyi_ep, "model": m,
            "X": X, "Xk": Xk}
