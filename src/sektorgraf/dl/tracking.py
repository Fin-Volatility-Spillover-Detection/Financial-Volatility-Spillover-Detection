"""Deney kaydı: her eğitim çalışması (model × ayar × tohum) bir klasör.

results/lstm/runs/<model>/<asama>/<run_id>/
  config.json   bütün ayarlar, tohum, git commit, veri dosyası, tarih
  epochs.csv    her epoch bir satır (kayıp, doğrulama metrikleri, lr, gradyan normu, etkin kenar, süre)
  summary.json  en iyi epoch, son metrikler
  model.pt      ağırlıklar (git'e eklenmez)
"""

import json
import os
import subprocess
from datetime import datetime
from pathlib import Path

import pandas as pd

from sektorgraf.config import ROOT

# SEKTORGRAF_RESULTS: denemeler için başka bir klasör (varsayılan results/lstm)
RESULTS = Path(os.environ.get("SEKTORGRAF_RESULTS", ROOT / "results" / "lstm"))


def git_commit() -> str:
    try:
        out = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True)
        dirty = subprocess.run(["git", "status", "--porcelain"], cwd=ROOT, capture_output=True, text=True).stdout
        return out.stdout.strip() + ("-dirty" if dirty.strip() else "")
    except OSError:
        return "bilinmiyor"


def _jsonable(o):
    if isinstance(o, dict):
        return {str(k): _jsonable(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [_jsonable(v) for v in o]
    if hasattr(o, "item"):
        return o.item()
    if isinstance(o, Path):
        return str(o)
    return o


def write_json(path: Path, obj) -> None:
    path.write_text(json.dumps(_jsonable(obj), indent=2, ensure_ascii=False), encoding="utf-8")


def read_json(path: Path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


class Run:
    def __init__(self, model: str, stage: str, run_id: str, config: dict, root: Path = RESULTS):
        self.dir = root / "runs" / model / stage / run_id
        self.dir.mkdir(parents=True, exist_ok=True)
        self.config = {**config, "model": model, "asama": stage, "run_id": run_id,
                       "git_commit": git_commit(), "baslangic": datetime.now().isoformat(timespec="seconds")}
        write_json(self.dir / "config.json", self.config)
        self._rows = []

    def log_epoch(self, row: dict) -> None:
        self._rows.append(row)
        pd.DataFrame(self._rows).to_csv(self.dir / "epochs.csv", index=False, float_format="%.6g")

    def finish(self, summary: dict) -> None:
        write_json(self.dir / "summary.json", {**summary, "bitis": datetime.now().isoformat(timespec="seconds")})
