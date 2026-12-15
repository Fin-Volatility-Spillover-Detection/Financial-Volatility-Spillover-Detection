"""Bütün karşılaştırmalar tek dosyada + özet tablo. Ölçüt (toplantı): p < 0,05; ek olarak çoklu test düzeltmeli q.

Çıktı: out/5_hepsi.csv (her satır bir karşılaştırma), out/5_ozet.csv (özet tablo).
q: aynı kaynak dosya, aynı test parçası ve aynı taban içindeki bütün karşılaştırmalar arasında Benjamini–Hochberg.
"""

import numpy as np
import pandas as pd

from yardimci import HERE, OUT, bh

BM = HERE.parent
NLP = BM / "nlp_olay" / "out"
ALAN = ["kaynak", "girdi", "model", "taban", "panel", "h", "siklik", "parca", "oran", "p"]


def satir(t, kaynak, taban, oran, p, **sabit):
    t = t.dropna(subset=[p]).copy()
    t["kaynak"], t["taban"], t["oran"], t["p"] = kaynak, taban, t[oran], t[p]
    for k, v in sabit.items():
        t[k] = v
    return t.reindex(columns=ALAN)


def topla():
    l = []
    e = pd.read_csv(OUT / "1_eski_modeller.csv")
    e["model"] = e.calisma + " | " + e.model
    e["p_M1x"] = e.p_M1
    l.append(satir(e, "eski", "HAR", "oran_M1", "p_M1x", girdi="ff3", siklik="haftalik"))
    l.append(satir(e, "eski", "HAR+ortak", "oran_M2", "p_M2", girdi="ff3", siklik="haftalik"))
    l.append(satir(e, "eski", "plasebo", "oran_plasebo", "p_plasebo", girdi="ff3", siklik="haftalik"))
    g = pd.read_csv(OUT / "2_girdi_turu.csv")
    for k, ad in (("M1", "HAR"), ("M2", "HAR+ortak"), ("M2U", "uzun HAR+ortak")):
        l.append(satir(g, "girdi_turu", ad, f"oran_{k}", f"p_{k}", panel="49sektor"))
    tr = pd.read_csv(OUT / "4_transformer.csv")
    for k, ad in (("M2", "HAR+ortak"), ("M2U", "uzun HAR+ortak"), ("oz", "dikkat kapali iT")):
        l.append(satir(tr, "transformer_1970", ad, f"oran_{k}", f"p_{k}", panel="49sektor", siklik="haftalik"))
    pl = pd.read_csv(OUT / "4b_plasebo.csv").assign(model="iT")
    l.append(satir(pl, "transformer_1970", "plasebo", "iT_bolu_plasebo", "p_vs_plasebo", girdi="ff3",
                   panel="49sektor", siklik="haftalik"))
    for dosya, taban, oran, p in (
        ("deney_olay_bayrak", "HAR+ortak", "oran_M2", "p_vs_M2"),
        ("deney_embedding_m2", "HAR+ortak", "oran_M2", "p_vs_M2"),
        ("deney_embedding_m2", "plasebo", "oran_plasebo", "p_vs_plasebo"),
        ("deney_embedding_it", "iT", "oran_iT", "p_vs_iT"),
        ("deney_embedding_it", "plasebo", "oran_plasebo", "p_vs_plasebo"),
        ("deney_sentiment_m2", "HAR+ortak", "oran_M2", "p_vs_M2"),
        ("deney_sentiment_it", "onceki model", "oran_karsi", "p_vs_karsi"),
        ("deney_sentiment_it", "plasebo", "oran_plasebo", "p_vs_plasebo"),
    ):
        t = pd.read_csv(NLP / f"{dosya}.csv")
        l.append(satir(t, dosya, taban, oran, p, girdi="ff3", siklik="haftalik"))
    for panel in ("12grup", "49sektor"):
        t = pd.read_csv(BM / f"oynaklik_yayilmasi_neural_granger_var_dy/out/ng_{panel}/diebold_mariano.csv")
        t = t.assign(model=t.B, taban=t.A, p=t.p_test, oran=np.nan, kaynak="neural_granger", girdi="ff3",
                     panel=panel, h=1, siklik="haftalik", parca="tum")
        l.append(t.reindex(columns=ALAN))
    h = pd.concat(l, ignore_index=True)
    h["q"] = h.groupby(["kaynak", "parca", "taban"]).p.transform(lambda s: bh(s.to_numpy()))
    h["p_005"] = np.where((h.p < 0.05) & ~(h.oran > 1), "evet", "hayir")
    h["q_005"] = np.where((h.q < 0.05) & ~(h.oran > 1), "evet", "hayir")
    h.to_csv(OUT / "5_hepsi.csv", index=False, float_format="%.5f")
    return h


OZET = [  # (etiket, kaynak, girdi, model, taban, panel, h, parca)
    ("HAR+ortak", "girdi_turu", "ham", "M2 HAR+ortak", "HAR", "49sektor", 1, "tum"),
    ("HAR+ortak", "girdi_turu", "ff3", "M2 HAR+ortak", "HAR", "49sektor", 1, "tum"),
    ("HAR+ortak, COVID", "girdi_turu", "ham", "M2 HAR+ortak", "HAR", "49sektor", 1, "covid_2020"),
    ("HAR+ortak, COVID", "girdi_turu", "ff3", "M2 HAR+ortak", "HAR", "49sektor", 1, "covid_2020"),
    ("iTransformer", "eski", "ff3", "Transformer | iT__M2", "HAR", "49sektor", 1, "tum"),
    ("iTransformer, COVID", "eski", "ff3", "Transformer | iT__M2", "HAR", "49sektor", 1, "covid_2020"),
    ("uzun HAR+ortak", "girdi_turu", "ham", "M2U uzun HAR+ortak", "HAR+ortak", "49sektor", 1, "tum"),
    ("uzun HAR+ortak", "girdi_turu", "ff3", "M2U uzun HAR+ortak", "HAR+ortak", "49sektor", 1, "tum"),
    ("iTransformer h=1", "transformer_1970", "ham", "iT", "HAR+ortak", "49sektor", 1, "tum"),
    ("iTransformer h=1", "transformer_1970", "capm", "iT", "HAR+ortak", "49sektor", 1, "tum"),
    ("iTransformer h=1", "transformer_1970", "ff3", "iT", "HAR+ortak", "49sektor", 1, "tum"),
    ("iTransformer h=4", "transformer_1970", "ham", "iT", "HAR+ortak", "49sektor", 4, "tum"),
    ("iTransformer h=4", "transformer_1970", "ff3", "iT", "HAR+ortak", "49sektor", 4, "tum"),
    ("iTransformer", "transformer_1970", "ff3", "iT", "uzun HAR+ortak", "49sektor", 1, "tum"),
    ("Lasso diger sektorler", "girdi_turu", "ham", "M2+Lasso(diger sektorler)", "HAR+ortak", "49sektor", 1, "tum"),
    ("Lasso diger sektorler", "girdi_turu", "ff3", "M2+Lasso(diger sektorler)", "HAR+ortak", "49sektor", 1, "tum"),
    ("DY grafi", "girdi_turu", "ham", "M2+graf_dy", "HAR+ortak", "49sektor", 1, "tum"),
    ("DY grafi", "girdi_turu", "ff3", "M2+graf_dy", "HAR+ortak", "49sektor", 1, "tum"),
    ("Neural Granger", "neural_granger", "ff3", "NG Neural Granger", "M2 HAR+ortak", "49sektor", 1, "tum"),
    ("Lasso-VAR", "neural_granger", "ff3", "M4 Lasso-VAR", "M2 HAR+ortak", "49sektor", 1, "tum"),
    ("olay 0/1 bayrak", "deney_olay_bayrak", "ff3", "M2+tur", "HAR+ortak", "49sektor", 1, "tum"),
    ("embedding", "deney_embedding_m2", "ff3", "M2+emb_ortak_havuz", "HAR+ortak", "49sektor", 1, "tum"),
    ("embedding, kriz", "deney_embedding_m2", "ff3", "M2+emb_ortak_havuz", "HAR+ortak", "49sektor", 1, "kriz"),
    ("iT+embedding (12 grup h=4)", "deney_embedding_it", "ff3", "iT+emb_ikisi", "iT", "12grup", 4, "tum"),
    ("sentiment h=4", "deney_sentiment_m2", "ff3", "M2+sent_havuz", "HAR+ortak", "49sektor", 4, "tum"),
    ("dikkat acik vs kapali h=1", "transformer_1970", "ham", "iT", "dikkat kapali iT", "49sektor", 1, "tum"),
    ("dikkat acik vs kapali h=1", "transformer_1970", "ff3", "iT", "dikkat kapali iT", "49sektor", 1, "tum"),
    ("dikkat acik vs plasebo h=1", "transformer_1970", "ff3", "iT", "plasebo", "49sektor", 1, "tum"),
    ("dikkat acik vs plasebo h=4", "transformer_1970", "ff3", "iT", "plasebo", "49sektor", 4, "tum"),
]


if __name__ == "__main__":
    pd.set_option("display.width", 220)
    h = topla()
    sec = []
    for etiket, kaynak, girdi, model, taban, panel, ufuk, parca in OZET:
        m = h[(h.kaynak == kaynak) & (h.girdi == girdi) & (h.model == model) & (h.taban == taban) &
              (h.panel == panel) & (h.h == ufuk) & (h.parca == parca) & (h.siklik == "haftalik")]
        assert len(m) == 1, (etiket, girdi, len(m))
        sec.append({"satir": etiket, **m.iloc[0].to_dict()})
    o = pd.DataFrame(sec)
    o.to_csv(OUT / "5_ozet.csv", index=False, float_format="%.5f")
    print(o[["satir", "girdi", "taban", "h", "oran", "p", "q", "p_005", "q_005"]].round(4).to_string(index=False))
    tum = h[h.parca == "tum"]
    print("\nbütün karşılaştırma:", len(h), "| bütün test:", len(tum))
    print(tum.groupby("taban")[["p_005", "q_005"]].agg(lambda s: f"{(s == 'evet').sum()}/{len(s)}").to_string())
