"""Olay bayrağı, metin embedding ve SF Fed sentiment deneylerini (nlp_olay/) HAM getiriyle yeniden koşar.

Kod ham_nlp/ altına, klasör düzeni korunarak kopyalanır; yalnız group_dy.py'deki girdi satırı değişir.
Haftalar, ayrım ve ayarlar FF3 koşusuyla AYNIDIR (1985 başlangıcı; olay verisi 1985'ten başlıyor), böylece
değişen tek şey girdidir: FF3 artığı yerine ham getiri. Eski sonuçlara dokunulmaz.

Kullanım: python 10_ham_nlp.py
"""

import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
BM = HERE.parent
REPO = BM.parent
HEDEF = HERE / "ham_nlp"

NG = "oynaklik_yayilmasi_neural_granger_var_dy"
GR = "oynaklik_graf_har_ghar_gnnhar_qlike"
TR = "oynaklik_transformer_itransformer_patchtst"
NLP = "nlp_olay"


def hazirla():
    for d in (NG, GR, TR, NLP):
        (HEDEF / d).mkdir(parents=True, exist_ok=True)
        for f in (BM / d).glob("*.py"):
            if not f.name.startswith(("test_", "colab", "grafikler")):
                shutil.copy(f, HEDEF / d / f.name)
    shutil.copytree(BM / NLP / "veri", HEDEF / NLP / "veri", dirs_exist_ok=True)
    shutil.copytree(BM / NLP / "ham_veri" / "sffed", HEDEF / NLP / "ham_veri" / "sffed", dirs_exist_ok=True)
    (HEDEF / TR / "out").mkdir(exist_ok=True)
    for f in (BM / TR / "out").glob("secilen_ayarlar*.json"):
        shutil.copy(f, HEDEF / TR / "out" / f.name)

    g = HEDEF / NG / "group_dy.py"
    s = g.read_text()
    eski = 'rv = load_processed(cfg, "oynaklik_rv_ff3_haftalik_1985.csv")\n'
    assert eski in s
    yeni = ('from sektorgraf.data.io import load_aligned\n'
            '_ref = load_processed(cfg, "oynaklik_rv_ff3_haftalik_1985.csv")\n'
            'rv = realized_variance(load_aligned(cfg)[0].loc["1984-12-24":], "haftalik").loc[_ref.index]  # HAM\n'
            'assert list(rv.columns) == list(_ref.columns) and (rv["n_gun"] == _ref["n_gun"]).all()\n')
    g.write_text(s.replace(eski, yeni))


ADIMLAR = ["deney_olay_bayrak.py", "deney_embedding_m2.py", "deney_sentiment.py --m2"]
ADIMLAR += [f"deney_embedding_it.py {p} {h}" for p in ("12grup", "49sektor") for h in (1, 4)]
ADIMLAR += ["deney_embedding_it.py --birlestir"]
ADIMLAR += [f"deney_sentiment.py --it {p} {h}" for p in ("12grup", "49sektor") for h in (1, 4)]
ADIMLAR += ["deney_sentiment.py --birlestir"]


def kos():
    log = HEDEF / "loglar"
    log.mkdir(exist_ok=True)
    env = dict(os.environ, PYTHONPATH=str(REPO / "src"))
    for i, komut in enumerate(ADIMLAR, 1):
        ad = komut.replace(".py", "").replace(" --", "_").replace(" ", "_")
        t0 = time.time()
        with open(log / f"{i:02d}_{ad}.log", "w") as f:
            r = subprocess.run([sys.executable, *komut.split()], cwd=HEDEF / NLP, env=env, stdout=f, stderr=f)
        print(f"{i:2d}/{len(ADIMLAR)} {komut}: {'tamam' if r.returncode == 0 else 'HATA'} "
              f"({(time.time() - t0) / 60:.1f} dk)", flush=True)


if __name__ == "__main__":
    hazirla()
    kos()
