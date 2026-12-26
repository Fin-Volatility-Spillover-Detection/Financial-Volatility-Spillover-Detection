"""Adım 21: başarılı graf modelleri + PİYASA DÜĞÜMÜ (50. düğüm = 49 sektörün log RV ortalaması, aynı ham veri).

Modeller: StemGNN, Temporal GAT, GTS, GAT + GRU; haftalık ve 2 haftalık; ham log RV; ayrım ve ölçütler 19 ile aynı.
Protokol: ızgara (piyasa düğümlü sürümde) 8 ayar × 3 tohum; seçilen ayarla İKİ sürüm 10'ar tohum: piyasa düğümlü
(<model>_p) ve düğümsüz (<model>) → fark yalnızca piyasa düğümünden; en fazla 200 epoch, sabır 30; pencere haftalık
13/26, 2 haftalık 6/13 (52 hafta yok); sentetik test piyasa düğümlü sürümde, haftalıkta 3 tohum.
Çıktılar: results/graf_piyasa/ham_logrv_<frekans>/ (19 ile aynı düzen).
Çalıştırma: python scripts/21_graf_piyasa.py --frekans 2haftalik --model gts   |   --rapor
"""
import argparse, importlib.util, os, sys
from pathlib import Path

ROOT_ = Path(__file__).resolve().parents[1]
PBASE = ROOT_ / "results" / "graf_piyasa"
if "SEKTORGRAF_RESULTS" not in os.environ:
    _a = argparse.ArgumentParser(add_help=False)
    _a.add_argument("--frekans")
    _ns, _ = _a.parse_known_args()
    os.environ["SEKTORGRAF_RESULTS"] = str(PBASE / f"ham_logrv_{_ns.frekans}") if _ns.frekans else str(PBASE)
_spec = importlib.util.spec_from_file_location("g19", ROOT_ / "scripts" / "19_graf_deneyi.py")
m19 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m19)
vd = m19.vd

import numpy as np  # noqa: E402
from sektorgraf.dl import experiment  # noqa: E402
from sektorgraf.dl.tracking import RESULTS, write_json  # noqa: E402
from sektorgraf.dl.models import TITLES  # noqa: E402
from sektorgraf.graf import models as G  # noqa: E402

G.register_market()
BASES = ("stemgnn", "tgat", "gts", "gatgru")
MODELS = tuple(x for b in BASES for x in (f"{b}_p", b))
vd.BASE, vd.MODELS = PBASE, MODELS
m19.SEEDS_GRID, m19.SEEDS_FINAL, m19.SEEDS_SYN = [0, 1, 2], list(range(10)), [0, 1, 2]
m19.MAX_EPOCHS, m19.PATIENCE = 200, 30
L_GRID = {"haftalik": [13, 26], "2haftalik": [6, 13]}


def grid_for(model, freq):
    b, L = model.replace("_p", ""), L_GRID[freq]
    return {"gts": {"L": L, "rnn_units": [16, 32], "temperature": [0.3, 0.5], "feats": ["real"], "loss": ["mse"]},
            "gatgru": {"L": L, "hidden": [16, 32], "heads": [2, 4], "loss": ["mse"]},
            "tgat": {"L": L, "hidden": [16, 32], "heads": [2, 4], "loss": ["mse"]},
            "stemgnn": {"L": L, "units": [16, 32], "multi": [3, 5], "loss": ["mse"]}}[b]


m19.grid_for = grid_for
_base_feats = m19._node_feats


def _feats(src):
    arr = _base_feats(src.replace("+piyasa", ""))
    if src.endswith("+piyasa"):
        arr = np.concatenate([arr, arr.mean(1, keepdims=True)], axis=1)
    return arr


G.NODE_FEATS_PROVIDER = _feats


def run(base, freq, workers, threads):
    mp, title = f"{base}_p", f"{TITLES[base]} · {freq}"
    best = m19.train(mp, freq, workers, threads)                            # ızgara + 10 tohum (piyasa düğümlü)
    lcfg = m19._lcfg()
    write_json(vd._final_dir(base) / "best_hp.json", {"ayarlar": best, "secim": f"{mp} ızgarasından (aynı ayar)"})
    experiment.final_stage(base, lcfg, best, source="deney", freq=freq, workers=workers, threads=threads,
                           seeds=m19.SEEDS_FINAL, stage="final")
    vd._label_runs("ham", "logrv", freq)
    for m in (mp, base):
        vd.test_predictions(m)
        vd.loss_plot(m, f"{TITLES[m]} · {freq}")
        vd.influence(m, f"{TITLES[m]} · {freq}")
        st = m19.native_and_stability(m)
        print(f"[{m}] öğrenilen ağ kararlılığı {st['spearman'] if st else float('nan'):.3f}", flush=True)
    models, data, _ = experiment.load_final_models(mp, "deney", freq, stage="final")       # piyasa düğümünün ağırlıkları
    full = np.mean([mm.native_full(data.parts["val"].X) for mm in models], axis=0)
    if full is not None and np.ndim(full) == 2:
        np.save(vd._final_dir(mp) / "etki_val" / "native_50x50.npy", full)
    if freq == "haftalik":
        rec = m19.synthetic(mp, best, workers, threads)
        print(f"[{mp}] sentetik: GIRF AUROC {rec['kenar_auroc']:.3f}  öğrenilen ağ {rec.get('native_kenar_auroc', float('nan')):.3f}", flush=True)
    rows = vd.evaluate_combo("ham", "logrv", freq)
    for m in (mp, base):
        r = next(x for x in rows if x["model"] == m and x["bolum"] == "dogrulama")
        print(f"[{m}] doğrulama R² {r['r2']:+.4f}  HAR'a göre {r['har_mse_degisim']:+.2%} (p {r['har_dm_p_iyi']:.3f})  "
              f"HAR+piyasa'ya göre {r['harp_mse_degisim']:+.2%} (p {r['harp_dm_p_iyi']:.3f})", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frekans", choices=list(L_GRID))
    ap.add_argument("--model", choices=list(BASES))
    ap.add_argument("--workers", type=int, default=5)
    ap.add_argument("--threads", type=int, default=2)
    ap.add_argument("--rapor", action="store_true")
    a = ap.parse_args()
    if a.rapor:
        vd.report()
        return
    m19.install(a.frekans)
    print(f"=== {a.model} + piyasa düğümü · {a.frekans} → {RESULTS}", flush=True)
    run(a.model, a.frekans, a.workers, a.threads)


if __name__ == "__main__":
    main()
