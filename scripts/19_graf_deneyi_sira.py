"""Graf deneyi sırası: her (model, frekans) AYRI bir süreçte, SIRAYLA, hızlıdan yavaşa; önce 2 haftalık, sonra haftalık
(+ sentetik test). Bitmiş işler atlanır (final/<model>/etki_val/ozet.json varsa). Sonunda genel tablo.

Çalıştırma:  python scripts/19_graf_deneyi_sira.py [--modeller gnnhar tgat ...]
Kayıtlar:    results/graf_deneyi/logs/<frekans>_<model>.log
"""

import argparse
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "results" / "graf_deneyi"
ORDER = ["gnnhar", "tgat", "stemgnn", "gts", "gatgru", "agcrn", "mtgnn", "gwnet", "cuts", "nri", "dnri"]
WORKERS = {"nri": 3, "dnri": 3}                    # bellek: kenar başına hesap (49 × 48 kenar)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--modeller", nargs="+", default=ORDER)
    a = ap.parse_args()
    (BASE / "logs").mkdir(parents=True, exist_ok=True)
    jobs = [(m, f) for m in ORDER if m in a.modeller for f in ("2haftalik", "haftalik")]
    print(f"{len(jobs)} iş sırada", flush=True)
    t_all = time.time()
    for k, (m, f) in enumerate(jobs, 1):
        done = BASE / f"ham_logrv_{f}" / "final" / m / "etki_val" / "ozet.json"
        if done.exists() and (f != "haftalik" or (done.parent.parent / "sentetik_ozet.json").exists()):
            print(f"[{k}/{len(jobs)}] {f} {m}: zaten var, atlandı", flush=True)
            continue
        log = BASE / "logs" / f"{f}_{m}.log"
        cmd = [sys.executable, str(ROOT / "scripts" / "19_graf_deneyi.py"), "--frekans", f, "--model", m,
               "--workers", str(WORKERS.get(m, 5))] + (["--sentetik"] if f == "haftalik" else [])
        t0 = time.time()
        with open(log, "w") as fh:
            rc = subprocess.run(cmd, stdout=fh, stderr=subprocess.STDOUT, cwd=ROOT).returncode
        lines = log.read_text().splitlines()
        res = [ln.split("] ", 1)[-1] for ln in lines if "doğrulama R²" in ln or "sentetik:" in ln]
        print(f"[{k}/{len(jobs)}] {f} {m}: {'TAMAM' if rc == 0 else f'HATA (kod {rc})'} "
              f"{(time.time() - t0) / 60:.1f} dk  {' | '.join(res)}", flush=True)
        if rc != 0:
            print("    son satırlar: " + " / ".join(lines[-3:]), flush=True)
    subprocess.run([sys.executable, str(ROOT / "scripts" / "19_graf_deneyi.py"), "--rapor"], cwd=ROOT,
                   stdout=open(BASE / "logs" / "rapor.log", "w"), stderr=subprocess.STDOUT)
    print(f"Bitti: {(time.time() - t_all) / 60:.0f} dk. Tablo: {BASE / 'karsilastirma.csv'}", flush=True)


if __name__ == "__main__":
    main()
