"""Bütün modeller için ortak eğitim döngüsü.

- Katsayılar SADECE eğitim döneminde öğrenilir; doğrulama erken durdurma ve ayar seçimi içindir.
- Erken durdurma ölçütü: doğrulama döneminde havuzlanmış R²_oos (yüzde biriminde, Zero'ya göre),
  ayar seçimiyle aynı ölçüt.
- Her epoch Run.log_epoch ile epochs.csv'ye yazılır.
"""

import copy
import time

import numpy as np
import torch
from torch import nn

from sektorgraf.dl import metrics
from sektorgraf.dl.models import build
from sektorgraf.dl.tracking import Run
from sektorgraf.dl.windows import WindowData

DEFAULT_TRAIN = {"batch_size": 128, "max_epochs": 300, "patience": 30, "lr": 1e-3,
                 "weight_decay": 0.0, "grad_clip": 1.0, "loss": "mse", "huber_delta": 1.0}


def set_seed(seed: int) -> None:
    np.random.seed(seed)
    torch.manual_seed(seed)


@torch.no_grad()
def predict(model: nn.Module, X: np.ndarray | torch.Tensor, batch: int = 1024) -> np.ndarray:
    """Ölçeklenmiş uzayda tahmin [n, N]."""
    model.eval()
    X = torch.as_tensor(X)
    return torch.cat([model(X[s:s + batch]) for s in range(0, len(X), batch)]).numpy()


def _loss_fn(tcfg):
    if tcfg["loss"] == "huber":
        return nn.HuberLoss(delta=tcfg["huber_delta"])
    return nn.MSELoss()


def _eval(model, data: WindowData, part: str) -> dict:
    p = data.parts[part]
    yhat = predict(model, p.X)
    y_pct, yhat_pct = data.unscale(p.y), data.unscale(yhat)
    m = metrics.summarize(y_pct, yhat_pct)
    m["loss"] = float(np.mean((p.y - yhat) ** 2))       # ölçeklenmiş MSE
    return m


def fit(model_name: str, hp: dict, data: WindowData, seed: int, tcfg: dict | None = None,
        run: Run | None = None, verbose: bool = False):
    """Bir modeli eğitir; en iyi doğrulama epoch'unun ağırlıklarıyla döner.

    Dönüş: (model, summary dict)
    """
    tcfg = {**DEFAULT_TRAIN, **(tcfg or {})}
    set_seed(seed)
    N = len(data.sectors)
    model = build(model_name, N, **hp)
    opt = torch.optim.Adam(model.parameters(), lr=tcfg["lr"], weight_decay=tcfg["weight_decay"])
    loss_fn = _loss_fn(tcfg)
    tr = data.parts["train"]
    Xtr, ytr = torch.as_tensor(tr.X), torch.as_tensor(tr.y)
    gen = torch.Generator().manual_seed(seed)

    best = {"r2_oos": -np.inf, "epoch": -1}
    best_state, bad = None, 0
    t0 = time.time()
    for epoch in range(1, tcfg["max_epochs"] + 1):
        model.train()
        perm = torch.randperm(len(Xtr), generator=gen)
        tot, totp, gn, nb = 0.0, 0.0, 0.0, 0
        for s in range(0, len(perm), tcfg["batch_size"]):
            idx = perm[s:s + tcfg["batch_size"]]
            opt.zero_grad()
            pred = model(Xtr[idx])
            data_loss = loss_fn(pred, ytr[idx])
            pen = model.penalty()
            (data_loss + pen).backward()
            gn += float(nn.utils.clip_grad_norm_(model.parameters(), tcfg["grad_clip"]))
            opt.step()
            model.prox(tcfg["lr"])
            tot += data_loss.item() * len(idx)
            totp += pen.item() * len(idx)
            nb += 1
        ev_tr, ev_va = _eval(model, data, "train"), _eval(model, data, "val")
        row = {
            "epoch": epoch,
            "egitim_kaybi": tot / len(perm),                 # mini-batch ortalaması (dropout açık)
            "ceza": totp / len(perm),
            "egitim_mse": ev_tr["loss"],                     # tam eğitim seti (dropout kapalı)
            "dogrulama_mse": ev_va["loss"],
            "egitim_r2_oos": ev_tr["r2_oos"],
            "dogrulama_r2_oos": ev_va["r2_oos"],
            "dogrulama_yon_isabeti": ev_va["yon_isabeti"],
            "dogrulama_rmse": ev_va["rmse"],
            "lr": tcfg["lr"],
            "gradyan_normu": gn / nb,
            "etkin_kenar": model.n_active_edges(),
            "sure_sn": round(time.time() - t0, 2),
        }
        if run is not None:
            run.log_epoch(row)
        if verbose and (epoch % 10 == 0 or epoch == 1):
            print(f"  ep {epoch:3d}  eğitim {row['egitim_mse']:.4f}  doğr. {row['dogrulama_mse']:.4f}  "
                  f"R²oos {row['dogrulama_r2_oos']:+.4f}  yön {row['dogrulama_yon_isabeti']:.3f}  "
                  f"kenar {row['etkin_kenar']}")
        if ev_va["r2_oos"] > best["r2_oos"]:
            best = {"r2_oos": ev_va["r2_oos"], "epoch": epoch}
            best_state, bad = copy.deepcopy(model.state_dict()), 0
        else:
            bad += 1
            if bad >= tcfg["patience"]:
                break
    model.load_state_dict(best_state)
    summary = {
        "en_iyi_epoch": best["epoch"],
        "son_epoch": epoch,
        "erken_durdu": epoch < tcfg["max_epochs"],
        "egitim": _eval(model, data, "train"),
        "dogrulama": _eval(model, data, "val"),
        "etkin_kenar": model.n_active_edges(),
        "parametre_sayisi": model.n_params(),
        "sure_sn": round(time.time() - t0, 1),
    }
    if run is not None:
        torch.save(model.state_dict(), run.dir / "model.pt")
        run.finish(summary)
    return model, summary
