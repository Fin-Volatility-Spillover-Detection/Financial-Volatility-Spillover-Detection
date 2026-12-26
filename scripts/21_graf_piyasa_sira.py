"""Piyasa düğümü deneyi sırası: model × frekans ayrı süreçlerde, hızlıdan yavaşa (StemGNN, Temporal GAT, GTS, GAT + GRU)."""
import subprocess, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "results" / "graf_piyasa"
(BASE / "logs").mkdir(parents=True, exist_ok=True)
jobs = [(m, f) for m in ("stemgnn", "tgat", "gts", "gatgru") for f in ("2haftalik", "haftalik")]
t_all = time.time()
for k, (m, f) in enumerate(jobs, 1):
    if (BASE / f"ham_logrv_{f}" / "olcutler.csv").exists() and \
            (BASE / f"ham_logrv_{f}" / "final" / m / "etki_val" / "ozet.json").exists():
        print(f"[{k}/{len(jobs)}] {f} {m}: zaten var", flush=True)
        continue
    log, t0 = BASE / "logs" / f"{f}_{m}.log", time.time()
    with open(log, "w") as fh:
        rc = subprocess.run([sys.executable, str(ROOT / "scripts" / "21_graf_piyasa.py"), "--frekans", f, "--model", m],
                            stdout=fh, stderr=subprocess.STDOUT, cwd=ROOT).returncode
    res = [ln.split("] ", 1)[-1] for ln in log.read_text().splitlines() if "doğrulama R²" in ln or "sentetik:" in ln]
    print(f"[{k}/{len(jobs)}] {f} {m}: {'TAMAM' if rc == 0 else f'HATA {rc}'} {(time.time() - t0) / 60:.0f} dk | " + " | ".join(res), flush=True)
    if rc:
        print("   " + " / ".join(log.read_text().splitlines()[-3:]), flush=True)
subprocess.run([sys.executable, str(ROOT / "scripts" / "21_graf_piyasa.py"), "--rapor"], cwd=ROOT,
               stdout=open(BASE / "logs" / "rapor.log", "w"), stderr=subprocess.STDOUT)
print(f"Bitti: {(time.time() - t_all) / 60:.0f} dk", flush=True)
