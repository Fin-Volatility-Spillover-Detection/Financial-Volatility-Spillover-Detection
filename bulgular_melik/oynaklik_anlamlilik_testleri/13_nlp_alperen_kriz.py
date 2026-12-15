"""Metin / olay deneylerinin KRİZ sütununu Alperen'in v0 etiketiyle yeniden hesaplar (modeller aynı).

Eski deneyler krizi kendi LLM olay listemizden tanımlıyordu. Burada yalnız test alt kümesinin tanımı değişir;
kriz etiketi model girdisi DEĞİLDİR. Eski çıktılar değişmez. SF Fed'in iTransformer sürümü tahmin kaydetmediği
için kapsam dışı.

Kullanım: python 13_nlp_alperen_kriz.py
"""

import os
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
BM = HERE.parent
AGACLAR = {"ff3": BM / "nlp_olay", "ham": HERE / "ham_nlp" / "nlp_olay"}
OUT = HERE / "out" / "13_alperen_kriz"


def agac(ad):
    """Tek ağaç (ayrı süreçte): deneyleri Alperen kriz etiketiyle koşar."""
    sys.path[:0] = [str(AGACLAR[ad]), str(HERE)]
    import deney_embedding_it as it
    import deney_embedding_m2 as m2
    import deney_olay_bayrak as bayrak
    import deney_sentiment as sent
    from yardimci import kriz_etiketi

    def kriz(Y, h):
        return kriz_etiketi(Y.index + pd.to_timedelta((4 - Y.index.dayofweek) % 7, unit="D"), h)

    hedef = OUT / ad
    hedef.mkdir(parents=True, exist_ok=True)
    for mod in (bayrak, m2, sent):
        mod.kriz_haftalari = kriz
    bayrak.OUT = m2.OUT = hedef
    bayrak.main()
    m2.main()
    pd.DataFrame(sum((sent.m2_calistir(p, h) for p in ("12grup", "49sektor") for h in (1, 4)), [])).to_csv(
        hedef / "deney_sentiment_m2.csv", index=False)

    satir = []  # iTransformer + metin: kayıtlı tahminlerden
    for panel in ("12grup", "49sektor"):
        for h in (1, 4):
            veri = it.egitim.hazirla(panel, h)
            y, R = veri["y"], veri["R"]
            z = np.load(AGACLAR[ad] / "out" / f"it_tahmin_{panel}_h{h}.npz")
            assert np.allclose(z["y"], y)
            k = R["test"] & kriz(it.tr_ortak.PANELS[panel], h)
            q = lambda n: it.tr_ortak.qlike(np.exp(y[k]), z[n][k]).mean(1)  # noqa: E731
            lag = 4 if h == 1 else 8
            for m in ("iT+emb_ortak", "iT+emb_sektor", "iT+emb_ikisi"):
                satir.append({"panel": panel, "h": h, "model": m, "parca": "kriz", "hafta": int(k.sum()),
                              "oran_iT": q(m).mean() / q("iT").mean(), "p_vs_iT": it.tr_ortak.dm(q("iT"), q(m), lag)[1],
                              "p_vs_plasebo": it.tr_ortak.dm(q(m + "__plasebo"), q(m), lag)[1]})
    pd.DataFrame(satir).to_csv(hedef / "deney_embedding_it.csv", index=False)


def main():
    env = dict(os.environ, PYTHONPATH=str(BM.parent / "src"), PYTHONDONTWRITEBYTECODE="1")
    for ad in AGACLAR:
        subprocess.run([sys.executable, __file__, ad], env=env, check=True, stdout=subprocess.DEVNULL,
                       stderr=subprocess.DEVNULL)
    dosyalar = [("deney_olay_bayrak", "oran_M2", "p_vs_M2"), ("deney_embedding_m2", "oran_M2", "p_vs_M2"),
                ("deney_sentiment_m2", "oran_M2", "p_vs_M2"), ("deney_embedding_it", "oran_iT", "p_vs_iT")]
    for ad in AGACLAR:
        for f, oran, p in dosyalar:
            t = pd.read_csv(OUT / ad / f"{f}.csv")
            t = t[(t.parca == "kriz") & (t.model != "M2") & (t.model != "iT")]
            iyi = t[(t[oran] < 1) & (t[p] < 0.05)]
            print(f"{ad} {f}: {len(t)} kriz karşılaştırması, hafta {sorted(t.hafta.unique())}, "
                  f"p<0,05 kazanç {len(iyi)}, oran {t[oran].min():.3f}–{t[oran].max():.3f}")
            if len(iyi):
                kol = [c for c in ["panel", "h", "model", oran, p, "p_vs_plasebo"] if c in iyi]
                print(iyi[kol].round(3).to_string(index=False))


if __name__ == "__main__":
    agac(sys.argv[1]) if len(sys.argv) > 1 else main()
