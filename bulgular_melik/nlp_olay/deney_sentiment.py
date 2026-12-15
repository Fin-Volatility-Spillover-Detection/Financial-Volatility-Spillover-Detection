"""Deney B1: SF Fed Günlük Haber Sentiment Endeksi, M2 ve iTransformer üstüne.

Veri: ham_veri/sffed/news_sentiment_data.xlsx (frbsf.org, 11.12.2026'da indirildi). Shapiro, Sudhof ve Wilson
(2020): 24 ABD gazetesinin ekonomi haberleri, hazır finans sözlükleri + yazarların haber sözlüğüyle puanlanır;
günlük endeks geometrik ağırlıklı GERİYE DÖNÜK ortalamadır. Bütün ekonomi için tek seri, sektöre ayrılmaz.
Dikkat: sabit etkiler bütün örneklemle bir arada tahmin ediliyor ve 2021'de kaynak Factiva'ya geçince seri geriye
doğru yeniden hesaplandı; bu küçük bir look-ahead kaynağıdır ve sonuçlarda belirtilmelidir.

Haftalık özellik (hafta etiketi = son işlem günü, W-FRI): etiketten BİR GÜN ÖNCEKİ değer (ihtiyatlı; günün
haberlerinin endekse ne zaman girdiği belli değil).
  sent_seviye  : endeksin değeri
  sent_d1      : 1 haftalık değişim
  sent_d4      : 4 haftalık değişim
Modeller:
  M2+sent           : 3 özellik, düğüm başına katsayı (ortak oynaklık özellikleriyle aynı biçim)
  M2+sent_havuz     : 3 özellik, bütün düğümlere ortak katsayı
  M2+sent+emb_havuz : sentiment + ortak metin embedding'i (K = 4, k = 4), ortak katsayı
  iT+sent           : 3 seri ek token olarak
  iT+sent+emb       : 3 seri + ortak metin + sektör metni (deney A3'ün iT+emb_ikisi'ne sentiment eklenmiş)
Plasebo: sentiment serisi 52 hafta kaydırılır.

Çalıştırma (bu klasörden): ../../.venv/bin/python deney_sentiment.py [--m2 | --it <panel> <h> | --birlestir]
"""

import sys
import time

import numpy as np
import pandas as pd

from deney_embedding_it import AYARLAR, TOHUMLAR, egit, egitim, tr_ortak, varyant_verisi
from deney_embedding_m2 import embedding_ozellikleri, tahmin_havuz
from deney_olay_bayrak import KLASOR, OUT, dm_t, go, kriz_haftalari, olay_ozellikleri, tahmin

DOSYA = KLASOR / "ham_veri" / "sffed" / "news_sentiment_data.xlsx"


def sentiment(Y, kaydir=0):
    d = pd.read_excel(DOSYA, "Data").set_index("date")["News Sentiment"].sort_index()
    s = d.reindex(Y.index - pd.Timedelta(days=1), method="ffill").to_numpy()
    S = np.column_stack([s, s - np.roll(s, 1), s - np.roll(s, 4)])
    S[:4, 1:] = 0.0
    if kaydir:
        S = np.roll(S, kaydir, axis=0)
    return S


def alt_kumeler(Y, R, h):
    kriz = kriz_haftalari(Y, h)
    return {"val": R["val"], "tum": R["test"], "kriz": R["test"] & kriz, "normal": R["test"] & ~kriz}


def m2_calistir(panel, h):
    Y = go.PANELS[panel]
    R, tg = go.rows(Y, h)
    y = np.nan_to_num(tg.to_numpy())
    tr = R["train"]
    N = Y.shape[1]
    base = [np.column_stack([o, go.common_feats()]) for o in go.own_feats(Y)]
    m2 = tahmin(base, y, tr)
    F2 = np.log(m2)

    def modeller(S, O):
        Sb = np.repeat(S[:, None, :], N, axis=1)
        Ob = np.repeat(O[:, None, :], N, axis=1)
        return {"M2+sent": tahmin([np.column_stack([b, S]) for b in base], y, tr),
                "M2+sent_havuz": tahmin_havuz(F2, Sb, y, tr),
                "M2+sent+emb_havuz": tahmin_havuz(F2, np.concatenate([Sb, Ob], axis=2), y, tr)}

    O, _ = embedding_ozellikleri(Y, tr, 4, 4)
    gercek, plasebo = modeller(sentiment(Y), O), modeller(sentiment(Y, 52), O)
    lag = 4 if h == 1 else 8
    q2 = go.qlike(np.exp(y), m2)
    satirlar = []
    for ad, lv in gercek.items():
        q, qp = go.qlike(np.exp(y), lv), go.qlike(np.exp(y), plasebo[ad])
        for parca, r in alt_kumeler(Y, R, h).items():
            satirlar.append({"panel": panel, "h": h, "model": ad, "parca": parca, "hafta": int(r.sum()),
                             "oran_M2": q[r].mean() / q2[r].mean(),
                             "p_vs_M2": go.dm(q2[r].mean(1), q[r].mean(1), lag)[1],
                             "oran_plasebo": q[r].mean() / qp[r].mean(),
                             "p_vs_plasebo": go.dm(qp[r].mean(1), q[r].mean(1), lag)[1]})
    return satirlar


def it_calistir(panel, h):
    t0 = time.time()
    veri = egitim.hazirla(panel, h)
    y, R = veri["y"], veri["R"]
    Y = tr_ortak.PANELS[panel]
    tr = R["train"]
    L, d, katman = AYARLAR[f"{panel}_h{h}"]["iT|M2"]
    O, S = embedding_ozellikleri(Y, tr, 4, 4)
    S = np.stack(S, axis=1)
    sev = {"M2": veri["M2"]["seviye"]}

    def sent_ekle(v, kay):
        Se = sentiment(Y, kay)
        v = dict(v)
        v["Zs"] = np.column_stack([v["Zs"], (Se - Se[tr].mean(0)) / Se[tr].std(0)])
        return v

    sev["iT"] = np.mean([egit(veri, L, d, katman, t) for t in TOHUMLAR], axis=0)
    v_emb, Ss = varyant_verisi(veri, O, S, "iT+emb_ikisi")
    sev["iT+emb_ikisi"] = np.mean([egit(v_emb, L, d, katman, t, S=Ss) for t in TOHUMLAR], axis=0)
    for kay in (0, 52):
        ek = "" if kay == 0 else "|plasebo"
        sev["iT+sent" + ek] = np.mean([egit(sent_ekle(veri, kay), L, d, katman, t) for t in TOHUMLAR], axis=0)
        sev["iT+sent+emb" + ek] = np.mean([egit(sent_ekle(v_emb, kay), L, d, katman, t, S=Ss) for t in TOHUMLAR],
                                          axis=0)
        print(f"  [{panel} h={h}] kaydirma={kay} ({(time.time() - t0) / 60:.1f} dk)", flush=True)
    lag = 4 if h == 1 else 8
    q = {n: tr_ortak.qlike(np.exp(y), s) for n, s in sev.items()}
    res = []
    for n in ("iT+sent", "iT+sent+emb"):
        karsi = "iT" if n == "iT+sent" else "iT+emb_ikisi"
        for parca, r in alt_kumeler(Y, R, h).items():
            res.append({"panel": panel, "h": h, "model": n, "parca": parca, "hafta": int(r.sum()),
                        "oran_M2": q[n][r].mean() / q["M2"][r].mean(),
                        "oran_iT": q[n][r].mean() / q["iT"][r].mean(),
                        "karsilastirma": karsi, "oran_karsi": q[n][r].mean() / q[karsi][r].mean(),
                        "p_vs_karsi": tr_ortak.dm(q[karsi][r].mean(1), q[n][r].mean(1), lag)[1],
                        "oran_plasebo": q[n][r].mean() / q[n + "|plasebo"][r].mean(),
                        "p_vs_plasebo": tr_ortak.dm(q[n + "|plasebo"][r].mean(1), q[n][r].mean(1), lag)[1]})
    t = pd.DataFrame(res)
    t.to_csv(OUT / f"deney_sentiment_it_{panel}_h{h}.csv", index=False, float_format="%.5f")
    print(t.round(4).to_string(index=False))
    print(f"Bitti: {(time.time() - t0) / 60:.1f} dk")


if __name__ == "__main__":
    pd.set_option("display.width", 220)
    if "--m2" in sys.argv:
        t = pd.DataFrame(sum((m2_calistir(p, h) for p in ("12grup", "49sektor") for h in (1, 4)), []))
        t.to_csv(OUT / "deney_sentiment_m2.csv", index=False, float_format="%.5f")
        for v in ("oran_M2", "p_vs_M2", "oran_plasebo", "p_vs_plasebo"):
            print(f"\n== {v}")
            print(t.pivot_table(index="model", columns=["panel", "h", "parca"], values=v, sort=False)
                  .round(4).T.to_string())
    elif "--it" in sys.argv:
        i = sys.argv.index("--it")
        it_calistir(sys.argv[i + 1], int(sys.argv[i + 2]))
    elif "--birlestir" in sys.argv:
        fs = sorted(OUT.glob("deney_sentiment_it_*_h*.csv"))
        pd.concat([pd.read_csv(f) for f in fs]).to_csv(OUT / "deney_sentiment_it.csv", index=False,
                                                       float_format="%.5f")
