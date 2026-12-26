"""Adım 12: model seçimi (sadece doğrulama dönemi) ve TEK SEFERLİK test değerlendirmesi.

Çalıştırma:
  python scripts/12_lstm_select.py               # seçim tablosu + gerekçe (test çalışmaz)
  python scripts/12_lstm_select.py --run-test    # seçilen model + referanslar (LSTM-own, M5) için test (bir kez; kilit)

Ekip sözleşmesi (docs/is_bolumu.md §1.3): results/haftalik/predictions/lstm_val.csv, lstm_test.csv (seçilen model),
lstm_<varyant>_{val,test}.csv (bütün varyantlar), results/haftalik/params/lstm.json.

Seçim kuralı:
  1. Ön koşul: doğrulama R²_oos > 0 (Zero'yu geçmek), > LSTM-own ve sentetik veride kenar AUROC ≥ 0,7.
  2. Güvenilirlik puanı = 0,5 · tohumlar arası kararlılık (Spearman) + 0,5 · sentetik veride kenar AUROC.
  3. Puanlar 0,01 içindeyse doğrulama R²_oos yüksek olan.
"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import pandas as pd  # noqa: E402

from sektorgraf.dl.analysis import (CANDIDATES, REFERENCES, choose, compute_influence, run_test,  # noqa: E402
                                    save_val_predictions, selection_table, write_params)
from sektorgraf.dl.experiment import final_dir  # noqa: E402
from sektorgraf.dl.models import TITLES  # noqa: E402
from sektorgraf.dl.tracking import RESULTS, write_json  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-test", action="store_true")
    ap.add_argument("--force", action="store_true", help="kilidi yok say (gerekçesini kararlar.md'ye yaz)")
    ap.add_argument("--primary", default=None, help="kural yerine test öncesi ilan edilen ana model (gerekçe kararlar.md'de)")
    ap.add_argument("--reason", default="", help="--primary gerekçesi")
    ap.add_argument("--also-test", nargs="*", default=[], help="ikincil olarak test edilecek modeller")
    args = ap.parse_args()

    table = selection_table()
    table.to_csv(RESULTS / "selection_table.csv", float_format="%.6g")
    pd.set_option("display.width", 200)
    print(table.round(4).to_string())
    sel = choose(table)
    if args.primary:
        sel = {**sel, "kural_secimi": sel["secilen"], "secilen": args.primary,
               "secilen_ad": TITLES[args.primary], "gerekce": args.reason or "test öncesi kullanıcı kararı"}
    write_json(RESULTS / "selection.json", sel)
    print(f"\nSeçilen: {sel['secilen_ad']}\n  {sel['gerekce']}")
    for m in list(CANDIDATES) + list(REFERENCES):
        if (final_dir(m) / "final_val_predictions.csv").exists():
            save_val_predictions(m, sel["secilen"])
    print(f"Ekip sözleşmesi: {write_params(sel['secilen'], sel)} ve results/haftalik/predictions/lstm_*.csv")

    if args.run_test:
        out = run_test(sel["secilen"], force=args.force, others=args.also_test)
        print("\nTEST (2019–2026):")
        print(pd.DataFrame(out["metrikler"]).T.round(5).to_string())
        print(pd.DataFrame(out["diebold_mariano"]).T.round(4).to_string())
        for m in out["test_edilen"]:
            if m in CANDIDATES:
                compute_influence(m, "real", "test")
        print("Test dönemi etki matrisleri üretildi.")


if __name__ == "__main__":
    main()
