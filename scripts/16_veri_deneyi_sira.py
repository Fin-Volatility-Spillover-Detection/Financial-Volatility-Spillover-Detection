"""Veri deneyi sırası: her (veri, hedef, frekans, model) AYRI bir süreçte, SIRAYLA, hızlıdan yavaşa.

Bitmiş birleşimler atlanır (final/<model>/final_summary.json varsa) → kesilirse kaldığı yerden devam eder.
Her sürecin çıktısı: results/veri_deneyi/logs/<veri>_<hedef>_<frekans>_<model>.log
Sonunda genel tablo: results/veri_deneyi/karsilastirma.csv

Çalıştırma:
  python scripts/16_veri_deneyi_sira.py --veri ham --modeller gvar plain imv
  python scripts/16_veri_deneyi_sira.py --veri ham --hedefler logrv --modeller shared clstm own --frekanslar haftalik
"""

import argparse
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "results" / "veri_deneyi"
FREQ_ORDER = ["aylik", "2haftalik", "haftalik", "gunluk"]          # az veriden çok veriye = hızlıdan yavaşa
MODEL_ORDER = ["gvar", "plain", "imv", "shared", "clstm", "own"]   # önceki sürelere göre hızlıdan yavaşa


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--veri", required=True)
    ap.add_argument("--hedefler", nargs="+", default=["logrv", "getiri"])
    ap.add_argument("--frekanslar", nargs="+", default=FREQ_ORDER)
    ap.add_argument("--modeller", nargs="+", default=MODEL_ORDER)
    a = ap.parse_args()
    (BASE / "logs").mkdir(parents=True, exist_ok=True)
    jobs = [(f, m, h) for f in FREQ_ORDER if f in a.frekanslar for m in MODEL_ORDER if m in a.modeller
            for h in a.hedefler if not (h == "logrv" and f == "gunluk")]
    print(f"{len(jobs)} iş sırada", flush=True)
    t_all = time.time()
    for k, (f, m, h) in enumerate(jobs, 1):
        combo = f"{a.veri}_{h}_{f}"
        if (BASE / combo / "final" / m / "final_summary.json").exists():
            print(f"[{k}/{len(jobs)}] {combo} {m}: zaten var, atlandı", flush=True)
            continue
        log = BASE / "logs" / f"{combo}_{m}.log"
        t0 = time.time()
        with open(log, "w") as fh:
            rc = subprocess.run([sys.executable, str(ROOT / "scripts" / "16_veri_deneyi.py"), "--veri", a.veri,
                                 "--hedef", h, "--frekans", f, "--model", m], stdout=fh, stderr=subprocess.STDOUT,
                                cwd=ROOT).returncode
        last = [ln for ln in log.read_text().splitlines() if "doğrulama R²" in ln]
        print(f"[{k}/{len(jobs)}] {combo} {m}: {'TAMAM' if rc == 0 else f'HATA (kod {rc})'} "
              f"{(time.time() - t0) / 60:.1f} dk  {last[-1].split('] ', 1)[-1] if last else ''}", flush=True)
    subprocess.run([sys.executable, str(ROOT / "scripts" / "16_veri_deneyi.py"), "--rapor"], cwd=ROOT,
                   stdout=open(BASE / "logs" / "rapor.log", "w"), stderr=subprocess.STDOUT)
    print(f"Bitti: {(time.time() - t_all) / 60:.0f} dk. Tablo: {BASE / 'karsilastirma.csv'}", flush=True)


if __name__ == "__main__":
    main()
