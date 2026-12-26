"""Adım 11: etki matrisleri (GIRF etki, asimetri, ablasyon, modele özgü ölçü, TO/FROM/NET, rejim) + ısı haritaları.

Çalıştırma:
  python scripts/11_lstm_interpret.py --model clstm gvar imv plain own   # gerçek veri, doğrulama dönemi
  python scripts/11_lstm_interpret.py --model clstm --source synthetic   # bilinen ağı geri bulma
Test dönemi etki matrisi, sadece seçilen model için 12_lstm_select.py --run-test ile üretilir.

Çıktılar: results/lstm/final/<model>/etki_<bölüm>/*.csv, results/lstm/figures/<model>/*.png|pdf
"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from sektorgraf.dl.analysis import REFERENCES, compute_influence  # noqa: E402
from sektorgraf.dl.models import REGISTRY  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", nargs="+", required=True, choices=list(REGISTRY))
    ap.add_argument("--source", choices=["real", "synthetic", "both"], default="both")
    ap.add_argument("--ig", action="store_true", help="Integrated Gradients da hesapla (yavaş)")
    args = ap.parse_args()
    sources = ["real", "synthetic"] if args.source == "both" else [args.source]
    for m in args.model:
        if m in REFERENCES:
            print(f"[{m}] atlandı: sadece kendi geçmişini gören referans model, sektörler arası etki tanım gereği yok")
            continue
        for s in sources:
            try:
                summ = compute_influence(m, s, "val", with_ig=args.ig)
            except FileNotFoundError as e:
                print(f"[{m}/{s}] atlandı: {e}")
                continue
            line = f"[{m}/{s}] kararlılık Spearman {summ['kararlilik']['spearman']:.3f}  " \
                   f"Jaccard {summ['kararlilik']['jaccard_top']:.3f}  kararlı kenar {summ['kararli_kenar']}"
            if "sentetik" in summ:
                st = summ["sentetik"]
                line += f"  | sentetik AUROC {st['kenar_auroc']:.3f}  işaret {st['isaret_dogrulugu']:.3f}  " \
                        f"asimetri işareti {st['asimetri_isaret_dogrulugu']:.3f}"
            print(line, flush=True)


if __name__ == "__main__":
    main()
