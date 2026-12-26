"""Adım 10: LSTM modellerini eğitir (ayar ızgarası → seçilen ayarla 10 tohum → sentetik veri).

Çalıştırma:
  python scripts/10_lstm_train.py --model clstm                 # grid + final + synthetic
  python scripts/10_lstm_train.py --model own --stage grid
  python scripts/10_lstm_train.py --model clstm gvar imv plain own
  python scripts/10_lstm_train.py --model clstm --quick          # 2 epoch, 1 tohum: uçtan uca deneme
  python scripts/10_lstm_train.py --model own --hp-from clstm    # ızgara yok: M1'in seçilen ayarlarıyla (ablasyon)

Test dönemi BURADA KULLANILMAZ. Test, seçilen model için scripts/12_lstm_select.py ile bir kez çalışır.
Her eğitimin epoch kayıtları: results/lstm/runs/<model>/<aşama>/<run_id>/epochs.csv
"""

import argparse
import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from sektorgraf.dl.experiment import final_stage, grid_stage, load_lstm_config  # noqa: E402
from sektorgraf.dl.models import REGISTRY  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", nargs="+", required=True, choices=list(REGISTRY))
    ap.add_argument("--stage", choices=["grid", "final", "synthetic", "all"], default="all")
    ap.add_argument("--freq", default=None, help="varsayılan: configs/lstm.yaml → freq")
    ap.add_argument("--workers", type=int, default=None)
    ap.add_argument("--threads", type=int, default=None)
    ap.add_argument("--quick", action="store_true", help="2 epoch, 1 tohum, ızgaranın ilk 2 ayarı")
    ap.add_argument("--hp-from", default=None, choices=list(REGISTRY),
                    help="ızgara yerine bu modelin seçilen ayarlarını kullan (LSTM-own için: clstm)")
    args = ap.parse_args()

    lcfg = load_lstm_config()
    freq = args.freq or lcfg["freq"]
    workers = args.workers or lcfg["parallel"]["workers"]
    threads = args.threads or lcfg["parallel"]["threads"]
    if args.quick:
        lcfg = copy.deepcopy(lcfg)
        lcfg["train"].update(max_epochs=2, patience=2)
        lcfg["seeds_grid"], lcfg["seeds_final"], lcfg["synthetic"]["seeds"] = [0], [0, 1], [0]
        for m in lcfg["grid"]:
            lcfg["grid"][m] = {k: v[:1] for k, v in lcfg["grid"][m].items()}

    from sektorgraf.dl.experiment import final_dir
    from sektorgraf.dl.tracking import read_json, write_json

    for model in args.model:
        best = None
        if args.hp_from:
            # Ablasyon: kaynak modelin doğrulamada seçilen ayarları birebir; tek fark modelin kendi yapısı
            src = read_json(final_dir(args.hp_from, "real", freq) / "best_hp.json")
            best = dict(src["ayarlar"])
            write_json(final_dir(model, "real", freq) / "best_hp.json", {
                "ayarlar": best, "secim": f"ızgara yok: {args.hp_from} modelinin seçilen ayarları (ablasyon)",
                "kaynak_model": args.hp_from})
            print(f"[{model}] ayarlar {args.hp_from} modelinden: {best}")
        elif args.stage in ("grid", "all"):
            best = grid_stage(model, lcfg, "real", freq, workers, threads)
        if args.stage in ("final", "all"):
            final_stage(model, lcfg, best, "real", freq, workers, threads)
        if args.stage in ("synthetic", "all"):
            # gerçek veride seçilen ayar, bilinen ağla üretilmiş sentetik veride (seçim ölçütü 2)
            hp = read_json(final_dir(model, "real", freq) / "best_hp.json")["ayarlar"]
            final_stage(model, lcfg, hp, "synthetic", freq, workers, threads,
                        seeds=lcfg["synthetic"]["seeds"], stage="synthetic")


if __name__ == "__main__":
    main()
