"""Eski FF3 deneylerini (graf, aynı hafta, ADS rejimi, PatchTST, getiri) HAM getiriyle yeniden koşar.

Eski klasörlerdeki kod ham_kosu/ altına kopyalanır, yalnız veri satırları değiştirilir; eski sonuçlara dokunulmaz.
Değişiklikler: girdi ham getiri · başlangıç config'teki `baslangic` · eğitim içi yarılar başlangıç–1991 / 1992–2012.
Transformer ayarları FF3 doğrulamasında seçilenlerdir (yeni ızgara yok).

Kullanım: python 6_ham_kosu.py            # hazırla ve hepsini sırayla koş
          python 6_ham_kosu.py --hazirla  # yalnız kopyala ve yamala
          python 6_ham_kosu.py --yalniz 4,5,12   # seçili adımlar
"""

import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

from sektorgraf.config import load_config

HERE = Path(__file__).resolve().parent
BM = HERE.parent
REPO = BM.parent
HEDEF = HERE / "ham_kosu"
CFG = load_config()
BASLA = CFG["baslangic"]  # tek kaynak: configs/config.yaml

NG = "oynaklik_yayilmasi_neural_granger_var_dy"
GR = "oynaklik_graf_har_ghar_gnnhar_qlike"
AH = "oynaklik_ayni_hafta_lingam_rigobon"
BL = "oynaklik_blok_graf_ghar_gnnhar"
TR = "oynaklik_transformer_itransformer_patchtst"
AD = "oynaklik_ads_rejim_dy_neural_granger"
GN = "oynaklik_gunluk_on_kontrol"


def yama(dosya: Path, eski: str, yeni: str):
    s = dosya.read_text()
    assert eski in s, (dosya.name, eski)
    dosya.write_text(s.replace(eski, yeni))


def hazirla():
    for d in (NG, GR, AH, BL, TR, AD, GN):
        h = HEDEF / d
        h.mkdir(parents=True, exist_ok=True)
        for f in (BM / d).glob("*.py"):
            if f.name != "grafikler.py" and not f.name.startswith(("test_", "colab")):
                shutil.copy(f, h / f.name)
        if (BM / d / "veri").is_dir():
            shutil.copytree(BM / d / "veri", h / "veri", dirs_exist_ok=True)

    g = HEDEF / NG / "group_dy.py"
    yama(g, 'S = cfg["split"]\n', f'S = dict(cfg["split"])\nS["train"] = ["{BASLA}", S["train"][1]]\n')
    yama(g, 'rv = load_processed(cfg, "oynaklik_rv_ff3_haftalik_1985.csv")\n',
         'from sektorgraf.data.io import load_aligned\n'
         f'rv = realized_variance(load_aligned(cfg)[0].loc["{BASLA}":], "haftalik").loc[:"2026-09-29"]  # HAM\n')
    yama(g, 'ff3 = load_ff3(cfg).loc["1984-12-24":]', f'ff3 = load_ff3(cfg).loc["{BASLA}":]')

    for f in HEDEF.rglob("*.py"):  # eğitim içi yarılar
        s = f.read_text()
        s = s.replace('"1985-01-01"', f'"{BASLA}"').replace('"1998-12-31"', '"1991-12-31"')
        f.write_text(s.replace('"1999-01-01"', '"1992-01-01"'))

    yama(HEDEF / AD / "ads_rejim.py", "ROOT = HERE.parents[1]", "ROOT = HERE.parents[3]")

    v = HEDEF / NG / "vol_check.py"  # stability.py bunu okur
    yama(v, 's = cfg["split"]\n', f's = dict(cfg["split"])\ns["train"] = ["{BASLA}", s["train"][1]]\n')
    yama(v, 'rv = load_processed(cfg, "oynaklik_rv_ff3_haftalik_1985.csv")\n',
         'from sektorgraf.data.io import load_aligned\n'
         f'rv = realized_variance(load_aligned(cfg)[0].loc["{BASLA}":], "haftalik").loc[:"2026-09-29"]  # HAM\n')
    yama(v, 'ff3 = load_ff3(cfg).loc["1984-12-24":]', f'ff3 = load_ff3(cfg).loc["{BASLA}":]')

    b = HEDEF / AD / "b_guc.py"  # PC1 çıkarılınca kovaryans tekil: küçük sırt eklenir; gözlenen değer ham koşudan
    yama(b, "L = np.linalg.cholesky(Sig)", "L = np.linalg.cholesky(Sig + 1e-10 * np.eye(len(Sig)))")
    b.write_text(b.read_text().replace("0.039", "0.060"))

    y = HEDEF / TR / "asama4_getiri.py"
    yama(y, '    r = load_processed(cfg, "artik_ff3_haftalik_1985.csv")\n',
         '    from sektorgraf.data.aggregate import compound\n'
         '    from sektorgraf.data.io import load_aligned\n'
         f'    r = compound(load_aligned(cfg)[0].loc["{BASLA}":], "haftalik").loc[:"2026-09-29"].dropna()  # HAM\n'
         f'    S = dict(S)\n    S["train"] = ["{BASLA}", S["train"][1]]\n')

    ayar = HEDEF / TR / "ff3_ayar"
    ayar.mkdir(exist_ok=True)
    (HEDEF / TR / "out").mkdir(exist_ok=True)
    for f in (BM / TR / "out").glob("secilen_ayarlar_*.json"):
        shutil.copy(f, ayar / f.name)
        shutil.copy(f, HEDEF / TR / "out" / f.name)  # plasebo ve dikkat aşamaları buradan okur
    yama(HEDEF / TR / "asama1_egitim.py", "                for L, d, k in IZGARA:\n",
         '                ayar = json.loads((HERE / "ff3_ayar" / f"secilen_ayarlar_{panel}_h{h}.json").read_text())\n'
         "                for L, d, k in [tuple(ayar[ad])]:\n")

    gi = HEDEF / GN / "gun_ici_hafta_ici.py"
    yama(gi, "ROOT = Path(__file__).resolve().parents[2]", "ROOT = Path(__file__).resolve().parents[4]")
    s = gi.read_text()
    bas, son = s.index("r = pd.read_csv("), s.index('r = r.loc[')
    gi.write_text(s[:bas] + "from sektorgraf.config import load_config\nfrom sektorgraf.data.io import load_aligned\n\n"
                  "r, f = load_aligned(load_config())  # HAM\n" + s[son:])


ADIMLAR = [
    (NG, "group_dy.py"), (NG, "neural_granger.py --panel 12grup"), (NG, "neural_granger.py --panel 49sektor"),
    (NG, "ng_stability.py 12grup 4 32 0.0006 630"), (NG, "stability.py vol_check.py"),
    (GR, "asama1_graflar.py"), (GR, "asama0_qlike.py"), (GR, "asama2_ghar.py"), (GR, "asama3_gnnhar.py"),
    (GR, "asama4_ek_kontroller.py"),
    (AD, "ads_rejim.py"), (AD, "b_guc.py"), (GR, "asama4_rejim.py"),
    (BL, "asama1_ghar_blok.py"), (BL, "asama2_gnnhar_blok.py"),
    (AH, "asama0_on_kosullar.py"), (AH, "asama1_yonsuz_ag.py"), (AH, "asama2_yon.py"), (AH, "asama3_yapi_testi.py"),
    (AH, "asama4_gnn.py"), (AH, "asama5_ek_grup_faktoru.py"),
    (TR, "asama1_egitim.py 12grup 1"), (TR, "asama1_egitim.py 12grup 4"),
    (TR, "asama1_egitim.py 49sektor 1"), (TR, "asama1_egitim.py 49sektor 4"), (TR, "asama1_egitim.py --birlestir"),
    (TR, "asama2_plasebo.py"), (TR, "asama3_dikkat_grafi.py"), (TR, "asama4_getiri.py"),
    (GN, "gun_ici_hafta_ici.py"),
    (GR, "asama5_stg.py"),
    (NG, "ng_stability.py 49sektor 4 32 0.0 3710"),
]


def kos(yalniz=None):
    log = HEDEF / "loglar"
    log.mkdir(exist_ok=True)
    env = dict(os.environ, PYTHONPATH=str(REPO / "src"))
    adimlar = list(enumerate(ADIMLAR, 1))
    if yalniz:
        adimlar = [(i, a) for i, a in adimlar if i in yalniz]
    for i, (d, komut) in adimlar:
        ad = komut.replace(".py", "").replace(" --panel", "").replace(" ", "_")
        t0 = time.time()
        with open(log / f"{i:02d}_{d.split('_')[1]}_{ad}.log", "w") as f:
            r = subprocess.run([sys.executable, *komut.split()], cwd=HEDEF / d, env=env, stdout=f, stderr=f)
        print(f"{i:2d}/{len(ADIMLAR)} {d} {komut}: {'tamam' if r.returncode == 0 else 'HATA'} "
              f"({(time.time() - t0) / 60:.1f} dk)", flush=True)


if __name__ == "__main__":
    hazirla()
    if "--hazirla" not in sys.argv:
        kos({int(x) for x in sys.argv[sys.argv.index("--yalniz") + 1].split(",")} if "--yalniz" in sys.argv else None)
