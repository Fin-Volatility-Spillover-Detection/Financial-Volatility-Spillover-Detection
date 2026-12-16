"""17_yuruyen.py çıktılarından tablolar ve testler (RAPOR bölüm 17–22).

Kullanım:  python 18_analiz.py <bölüm>      bölüm: 17 | 18 | 19 | 20 | 21 | 22
Her bölüm markdown'u out/18_bolum<N>.md'ye, ham sayıları out/18_bolum<N>.csv'ye yazar.

Seriler (her biri sektör × hafta tahmini):
  HAR+ortak, HAR+ortak (ağ.)          ağırlıksız / kriz ağırlıklı (her katta doğrulamada seçilen W)
  … (sektör ağ.) / [QLIKE] / Ortalama … sonraki adımlar
"""

import importlib
import json
import sys

import numpy as np
import pandas as pd

from sektorgraf.evaluation.testler import holm, kume_p, mcs, panel_dm
from sektorgraf.evaluation.yuruyen import lambda_sec
from yardimci import OUT, bh, qlike

Y17 = importlib.import_module("17_yuruyen")
KOS, KONFIG = Y17.KOS, Y17.KONFIG
AD_KONFIG = {("haftalik", "A"): "haftalık 1/4/13", ("haftalik", "B"): "haftalık 1/4/52",
             ("2haftalik", "A"): "2 haftalık 1/2/6", ("2haftalik", "B"): "2 haftalık 1/2/26"}
BLOK = {"haftalik": 10, "2haftalik": 5}
KISA = {"iTransformer": "iT"}


# ------------------------------------------------------------------------------------------ toplama
def katlari_oku(kosu, siklik, lag):
    klasor = KOS / kosu / f"{siklik}_{lag}"
    yillar = sorted(int(p.stem) for p in klasor.glob("*.json"))
    beklenen = list(range(Y17.ILK, 2026))
    if yillar != beklenen:
        raise SystemExit(f"eksik kat: {klasor}: {sorted(set(beklenen) - set(yillar))}")
    # test_hedef metin dizisi object dtype kaydedildi; dosyalar kendi çıktımız
    return [(np.load(klasor / f"{y}.npz", allow_pickle=True), json.loads((klasor / f"{y}.json").read_text())) for y in yillar]


def topla(siklik, lag, kosular):
    """Dönüş: (ortak bilgiler, {seri adı: (f, sev)}) — bütün test haftaları art arda."""
    T = katlari_oku("temel", siklik, lag)
    bilgi = {a: np.concatenate([z[f"test_{a}"] for z, _ in T]) for a in ("y", "kriz", "sektor_kriz", "kid", "hedef")}
    bilgi["hedef"] = pd.to_datetime(bilgi["hedef"])
    S = {}

    def ekle(ad, parcalar):
        S[ad] = tuple(np.concatenate([p[i] for p in parcalar]).astype(float) for i in (0, 1))

    al = lambda z, anahtar: (z[f"{anahtar}__test_f"], z[f"{anahtar}__test_sev"])  # noqa: E731
    for model in Y17.MODELLER["temel"]:
        ad = KISA.get(model, model)
        ekle(ad, [al(z, f"{model}|1") for z, _ in T])
        ekle(f"{ad} (ağ.)", [al(z, f"{model}|{m['W'][model]}") for z, m in T])
    if "sektor" in kosular:
        K = katlari_oku("sektor", siklik, lag)
        for model in Y17.MODELLER["sektor"]:
            ad = KISA.get(model, model)
            ekle(f"{ad} (sektör ağ.)", [al(z, f"{model}|{m['W'][model]}") for z, m in K])
            secili = []                                        # W ∈ {1,2,3,5}: doğrulama W=1'i yeğlerse ağırlıksız
            for (z1, _), (z, m) in zip(T, K):
                W, v1 = m["W"][model], dengeli_w1(z1, model)
                secili.append(al(z1, f"{model}|1") if v1 <= m["val_hata"][model][str(W)] else al(z, f"{model}|{W}"))
            ekle(f"{ad} (sektör ağ., W=1 dahil)", secili)
    if "qlike" in kosular:
        K = katlari_oku("qlike", siklik, lag)
        for model in Y17.MODELLER["qlike"]:
            ad = KISA.get(model, model)
            ekle(f"{ad} [QLIKE]", [al(z, f"{model}|1") for z, _ in K])
            ekle(f"{ad} [QLIKE] (ağ.)", [al(z, f"{model}|{m['W'][model]}") for z, m in K])
    if "ortalama" in kosular:
        for ek, kos in (("", T), (" (ağ.)", T)):
            esit, secili_mse, secili_ql, lambdalar = [], [], [], []
            for z, m in kos:
                wa = m["W"]["HAR+ortak"] if ek else 1
                wb = m["W"]["iTransformer"] if ek else 1
                a, b = f"HAR+ortak|{wa}", f"iTransformer|{wb}"
                fa, sa = al(z, a)
                fb, sb = al(z, b)
                esit.append(((fa + fb) / 2, (sa + sb) / 2))
                v_y = z["val_y"].astype(float)
                va, vb = [(z[f"{k}__val_f"].astype(float), z[f"{k}__val_sev"].astype(float)) for k in (a, b)]
                lf = lambda_sec(va[0], vb[0], lambda f: ((v_y - f) ** 2).mean())
                ls = lambda_sec(va[1], vb[1], lambda s: qlike(np.exp(v_y), s).mean())
                lambdalar.append((lf, ls))
                secili_mse.append(((1 - lf) * fa + lf * fb, (1 - ls) * sa + ls * sb))
            ekle(f"Ortalama eşit{ek}", esit)
            ekle(f"Ortalama seçilmiş{ek}", secili_mse)
            bilgi[f"lambda{ek}"] = np.array(lambdalar)
    if "ozellik" in kosular:
        K = katlari_oku("ozellik", siklik, lag)
        for model in Y17.MODELLER["ozellik"]:
            ekle(model, [al(z, f"{model}|1") for z, _ in K])
    return bilgi, S


def dengeli_w1(z, model):
    """Ağırlıksız modelin doğrulamadaki dengeli (kriz + normal)/2 MSE'si (sektör koşusunun W=1 adayı)."""
    e = ((z["val_y"].astype(float) - z[f"{model}|1__val_f"]) ** 2).mean(axis=1)
    k = z["val_kriz"].astype(bool)
    return float((e[k].mean() + e[~k].mean()) / 2) if k.any() and (~k).any() else float(e.mean())


def kayiplar(bilgi, S):
    y = bilgi["y"].astype(float)
    return {"QLIKE": {a: qlike(np.exp(y), s) for a, (_, s) in S.items()},
            "MSE": {a: (y - f) ** 2 for a, (f, _) in S.items()}}


def segmentler(bilgi):
    k = bilgi["kriz"].astype(bool)
    yeni = bilgi["hedef"] >= "2019-01-01"
    hepsi = np.ones(len(k), bool)
    return {(s, d): ms & md for s, ms in (("bütün", hepsi), ("kriz", k), ("normal", ~k))
            for d, md in (("1991–2026", hepsi), ("1991–2018", ~yeni), ("2019–2026", yeni))}


def etkilenen(L, bilgi):
    """Kriz haftalarında yalnız krizin sektör kümesindeki hücrelerin hafta ortalaması: (kriz haftası,) dizisi."""
    k = bilgi["kriz"].astype(bool)
    M = bilgi["sektor_kriz"].astype(bool)[k]
    return (L[k] * M).sum(axis=1) / M.sum(axis=1)


# ------------------------------------------------------------------------------------------ biçim
def yuz(x, isaret=True):
    return "–" if not np.isfinite(x) else (f"{100 * x:+.1f}%" if isaret else f"{100 * x:.1f}%").replace(".", ",")


def say(x, h=4):
    return "–" if not np.isfinite(x) else f"{x:.{h}f}".replace(".", ",")


def pbic(x):
    return "–" if not np.isfinite(x) else ("<0,001" if x < 0.001 else say(x, 3))


def tablo(baslik, satirlar):
    cik = ["| " + " | ".join(baslik) + " |", "|" + "---|" * len(baslik)]
    return "\n".join(cik + ["| " + " | ".join(map(str, r)) + " |" for r in satirlar]) + "\n"


def hucre(r, q=None):
    if not np.isfinite(r["iyilesme"]):
        return "–"
    s = f"{yuz(r['iyilesme'])} [{yuz(r['ga_alt'])}, {yuz(r['ga_ust'])}] p={pbic(r['p'])}"
    return s if q is None else s + f" q={pbic(q)}"


def karsilastirmalar(kosular, seriler, taban_fn, donem="1991–2026"):
    """Her konfigürasyon × ölçü × segment için seriler ↔ taban; BH q aynı ailede. Dönüş: uzun DataFrame."""
    satir = []
    for siklik, lag in KONFIG:
        bilgi, S = topla(siklik, lag, kosular)
        L = kayiplar(bilgi, S)
        seg = segmentler(bilgi)
        for olcu in ("QLIKE", "MSE"):
            for sad in ("bütün", "kriz", "normal"):
                m = seg[(sad, donem)]
                for a in seriler:
                    b = taban_fn(a)
                    r = panel_dm(L[olcu][b], L[olcu][a], maske=m)
                    r.update(siklik=siklik, lag=lag, olcu=olcu, segment=sad, seri=a, taban=b,
                             kayip=float(L[olcu][a][m].mean()), kume_p=np.nan, kume=0)
                    if sad == "kriz":
                        r["kume_p"], r["kume"] = kume_p(L[olcu][b], L[olcu][a], m)
                    satir.append(r)
    t = pd.DataFrame(satir)
    t["q"] = t.groupby(["siklik", "lag", "olcu", "segment"])["p"].transform(lambda s: bh(s.to_numpy()))
    return t


def fark_tablolari(t, seriler, olcu="QLIKE"):
    cik = []
    for siklik, lag in KONFIG:
        s = t[(t.siklik == siklik) & (t.lag == lag) & (t.olcu == olcu)].set_index(["seri", "segment"])
        satir = [[a, s.loc[(a, "bütün")].taban] + [hucre(s.loc[(a, g)], s.loc[(a, g)].q) for g in ("bütün", "kriz", "normal")]
                 for a in seriler]
        cik.append(f"**{AD_KONFIG[(siklik, lag)]}** ({olcu})\n\n"
                   + tablo(["Seri", "Taban", "bütün test", "kriz haftaları", "normal haftalar"], satir))
    return "\n".join(cik)


def mcs_tablosu(kosular, seriler, donem="1991–2026"):
    satir, ham = [], []
    for siklik, lag in KONFIG:
        bilgi, S = topla(siklik, lag, kosular)
        L = kayiplar(bilgi, S)
        seg = segmentler(bilgi)
        P = {}
        for sad in ("bütün", "kriz", "normal"):
            m = seg[(sad, donem)]
            X = np.column_stack([L["QLIKE"][a].mean(axis=1)[m] for a in seriler])
            P[sad] = mcs(X, blok=BLOK[siklik], B=5000, tohum=0)
            ham += [dict(siklik=siklik, lag=lag, segment=sad, seri=a, mcs_p=p, kayip=X[:, j].mean(), n=int(m.sum()))
                    for j, (a, p) in enumerate(zip(seriler, P[sad]))]
        for j, a in enumerate(seriler):
            hucreler = [f"{'**' if P[g][j] >= 0.10 else ''}{pbic(P[g][j])}{'**' if P[g][j] >= 0.10 else ''}"
                        for g in ("bütün", "kriz", "normal")]
            satir.append([AD_KONFIG[(siklik, lag)], a] + hucreler)
    md = ("MCS p değerleri (QLIKE, panel ortalaması, blok bootstrap). **Kalın** = %90 güven kümesinde (p ≥ 0,10).\n\n"
          + tablo(["Konfigürasyon", "Seri", "bütün", "kriz", "normal"], satir))
    return md, pd.DataFrame(ham)


def agirliksiz_taban(a):
    """Serinin kendi ağırlıksız hali (ağırlıklı seriler için)."""
    for ek in (" (ağ.)", " (sektör ağ.)", " (sektör ağ., W=1 dahil)"):
        if a.endswith(ek):
            return a[: -len(ek)]
    return "HAR+ortak"


# ------------------------------------------------------------------------------------------ bölümler
def bolum17():
    """Genişleyen pencere: ortalama hatalar ve HAR+ortak'a göre farklar."""
    seriler = ["HAR", "HAR (ağ.)", "HAR+ortak", "HAR+ortak (ağ.)", "iT", "iT (ağ.)"]
    satir, wsec, say_ = [], [], []
    for siklik, lag in KONFIG:
        bilgi, S = topla(siklik, lag, ["temel"])
        L, seg = kayiplar(bilgi, S), segmentler(bilgi)
        for d in ("1991–2026", "1991–2018", "2019–2026"):
            say_.append([AD_KONFIG[(siklik, lag)], d] + [int(seg[(g, d)].sum()) for g in ("bütün", "kriz", "normal")])
        for a in seriler:
            satir.append([AD_KONFIG[(siklik, lag)], a] + [say(L[o][a][seg[(g, "1991–2026")]].mean())
                         for o in ("QLIKE", "MSE") for g in ("bütün", "kriz", "normal")])
        K = katlari_oku("temel", siklik, lag)
        for model in Y17.MODELLER["temel"]:
            sayim = pd.Series([m["W"][model] for _, m in K]).value_counts().sort_index()
            ep = [e for _, m in K for W in m["epoch"][model].values() for e in W]
            wsec.append([AD_KONFIG[(siklik, lag)], KISA.get(model, model),
                         ", ".join(f"W={w}: {n}" for w, n in sayim.items()), "–" if not ep else int(np.median(ep))])
    t = karsilastirmalar(["temel"], [s for s in seriler if s != "HAR+ortak"], lambda a: "HAR+ortak")
    md = ("**Test haftası sayıları**\n\n" + tablo(["Konfigürasyon", "Dönem", "bütün", "kriz", "normal"], say_)
          + "\n**Ortalama hata (düşük iyi), 1991–2026**\n\n"
          + tablo(["Konfigürasyon", "Seri", "QLIKE bütün", "QLIKE kriz", "QLIKE normal", "MSE bütün", "MSE kriz",
                   "MSE normal"], satir)
          + "\n**HAR + ortak'a göre iyileşme** (+ = daha az hata; %95 GA; tek yönlü panel DM p; BH q)\n\n"
          + fark_tablolari(t, [s for s in seriler if s != "HAR+ortak"]) + "\n"
          + fark_tablolari(t, [s for s in seriler if s != "HAR+ortak"], "MSE")
          + "\n**Doğrulamada seçilen W (36 kat) ve medyan erken durdurma epoch'u**\n\n"
          + tablo(["Konfigürasyon", "Model", "Seçilen W", "epoch"], wsec))
    return md, t


ANA = [("K1", "iT", "HAR+ortak", "bütün"), ("K2", "HAR+ortak (ağ.)", "HAR+ortak", "kriz"),
       ("K3", "iT (ağ.)", "iT", "kriz"), ("K4", "Ortalama eşit", "HAR+ortak", "bütün")]


def bolum18():
    """Ön kayıtlı dört karşılaştırma, MCS ve bütün karşılaştırmalar üzerinde BH özeti."""
    satir = []
    for siklik, lag in KONFIG:
        bilgi, S = topla(siklik, lag, ["temel", "ortalama"])
        L, seg = kayiplar(bilgi, S), segmentler(bilgi)
        for no, a, b, g in ANA:
            for olcu in ("QLIKE", "MSE"):
                for d in ("1991–2026", "1991–2018", "2019–2026"):
                    m = seg[(g, d)]
                    r = panel_dm(L[olcu][b], L[olcu][a], maske=m)
                    r.update(no=no, siklik=siklik, lag=lag, olcu=olcu, donem=d, segment=g, model=a, taban=b,
                             p_lag8=panel_dm(L[olcu][b], L[olcu][a], maske=m, lag=8)["p"], kume_p=np.nan, kume=0)
                    if g == "kriz":
                        r["kume_p"], r["kume"] = kume_p(L[olcu][b], L[olcu][a], m)
                    satir.append(r)
    t = pd.DataFrame(satir)
    ana = (t.siklik == "haftalik") & (t.olcu == "QLIKE") & (t.donem == "1991–2026")
    t.loc[ana, "holm"] = holm(t.loc[ana, "p"].to_numpy())

    def satirlar(secim, holm_var):
        out = []
        for _, r in t[secim].sort_values(["no", "lag"]).iterrows():
            out.append([r.no, f"{r.model} − {r.taban}", r.segment, AD_KONFIG[(r.siklik, r.lag)], r.n,
                        f"{yuz(r.iyilesme)} [{yuz(r.ga_alt)}, {yuz(r.ga_ust)}]", pbic(r.p)]
                       + ([f"**{pbic(r.holm)}**" if r.holm < 0.05 else pbic(r.holm)] if holm_var else [])
                       + [pbic(r.p_iki), pbic(r.p_lag8), pbic(r.kume_p) + (f" (G={r.kume})" if r.kume else "")])
        return out

    bas = ["No", "Karşılaştırma", "Hafta", "Konfigürasyon", "n", "İyileşme [%95 GA]", "DM p (tek yönlü)"]
    son = ["p çift yönlü", "p (HAC 8)", "p (kriz bloğu kümeli)"]
    md = ("**Ana test: haftalık, QLIKE, 1991–2026, Holm (8 test)**\n\n"
          + tablo(bas + ["Holm p"] + son, satirlar(ana, True))
          + "\n**Aynı dört karşılaştırma, dönemlere ayrılmış (haftalık, QLIKE; Holm yok, keşif)**\n\n"
          + tablo(["No", "Konfigürasyon", "1991–2018", "2019–2026"],
                  [[no, AD_KONFIG[("haftalik", lag)]]
                   + [hucre(t[(t.no == no) & (t.lag == lag) & (t.siklik == "haftalik") & (t.olcu == "QLIKE")
                              & (t.donem == d)].iloc[0]) for d in ("1991–2018", "2019–2026")]
                   for no, *_ in ANA for lag in ("A", "B")])
          + "\n**İkincil: haftalık MSE ve 2 haftalık QLIKE / MSE, 1991–2026 (keşif, düzeltmesiz)**\n\n"
          + tablo(["No", "Konfigürasyon", "Ölçü", "İyileşme [%95 GA], p"],
                  [[r.no, AD_KONFIG[(r.siklik, r.lag)], r.olcu, hucre(r)]
                   for _, r in t[(t.donem == "1991–2026") & ~ana].sort_values(["no", "siklik", "lag", "olcu"],
                                                                             ascending=[True, False, True, False]).iterrows()]))
    mcs_md, mcs_t = mcs_tablosu(["temel", "ortalama"],
                                ["HAR", "HAR+ortak", "HAR+ortak (ağ.)", "iT", "iT (ağ.)", "Ortalama eşit"])
    md += "\n**Model Confidence Set, 1991–2026**\n\n" + mcs_md
    mcs_t.to_csv(OUT / "18_bolum18_mcs.csv", index=False, float_format="%.5f")
    return md, t


def bh_ozeti(t):
    """Ailede en küçük q ve q < 0,05 sayısı, segment bazında."""
    return tablo(["Hafta", "karşılaştırma", "q < 0,05", "en küçük q"],
                 [[g, int(s.p.notna().sum()), int((s.q < 0.05).sum()), pbic(s.q.min())] for g, s in t.groupby("segment")])


def bolum19():
    """Sektöre özel kriz ağırlığı."""
    seriler = [f"{m}{ek}" for m in ("HAR", "HAR+ortak", "iT") for ek in (" (ağ.)", " (sektör ağ.)", " (sektör ağ., W=1 dahil)")]
    t = karsilastirmalar(["temel", "sektor"], seriler, agirliksiz_taban)
    etki, dogrudan, pay = [], [], []
    for siklik, lag in KONFIG:
        bilgi, S = topla(siklik, lag, ["temel", "sektor"])
        L, seg = kayiplar(bilgi, S), segmentler(bilgi)
        k = bilgi["kriz"].astype(bool)
        pay.append([AD_KONFIG[(siklik, lag)], int(k.sum()), yuz(bilgi["sektor_kriz"][k].mean(), False),
                    int((bilgi["sektor_kriz"][k].mean(axis=1) == 1).sum())])
        for m in ("HAR", "HAR+ortak", "iT"):
            for ek in (" (ağ.)", " (sektör ağ.)"):
                r = panel_dm(etkilenen(L["QLIKE"][m], bilgi), etkilenen(L["QLIKE"][m + ek], bilgi))
                etki.append([AD_KONFIG[(siklik, lag)], m + ek, hucre(r)])
            r = panel_dm(L["QLIKE"][f"{m} (ağ.)"], L["QLIKE"][f"{m} (sektör ağ.)"], maske=k)
            r2 = panel_dm(etkilenen(L["QLIKE"][f"{m} (ağ.)"], bilgi), etkilenen(L["QLIKE"][f"{m} (sektör ağ.)"], bilgi))
            r3 = panel_dm(L["QLIKE"][f"{m} (ağ.)"], L["QLIKE"][f"{m} (sektör ağ.)"], maske=~k)
            dogrudan.append([AD_KONFIG[(siklik, lag)], m, hucre(r), hucre(r2), hucre(r3)])
    md = ("**Ağırlık alan hücrelerin payı (test kriz haftaları)**\n\n"
          + tablo(["Konfigürasyon", "kriz haftası", "ağırlık alan sektör payı", "bütün sektörlerin ağırlık aldığı hafta"], pay)
          + "\n**Kendi ağırlıksız haline göre iyileşme (QLIKE)**\n\n" + fark_tablolari(t, seriler)
          + "\n**Yalnız etkilenen sektör × kriz haftası hücreleri (QLIKE, kendi ağırlıksız haline göre)**\n\n"
          + tablo(["Konfigürasyon", "Seri", "İyileşme [%95 GA], p"], etki)
          + "\n**Doğrudan: sektör ağırlığı − piyasa geneli ağırlık (+ = sektör ağırlığı daha iyi; QLIKE; p tek yönlü)**\n\n"
          + tablo(["Konfigürasyon", "Model", "kriz haftaları, bütün sektörler", "kriz haftaları, etkilenen sektörler",
                   "normal haftalar"], dogrudan)
          + "\n**BH özeti (QLIKE + MSE, bütün konfigürasyonlar)**\n\n" + bh_ozeti(t))
    return md, t


def bolum20():
    """QLIKE kaybıyla eğitim."""
    seriler = ["HAR+ortak [QLIKE]", "HAR+ortak [QLIKE] (ağ.)", "iT [QLIKE]", "iT [QLIKE] (ağ.)", "iT", "iT (ağ.)"]
    t = karsilastirmalar(["temel", "qlike"], seriler, lambda a: "HAR+ortak")
    dogrudan = []
    for siklik, lag in KONFIG:
        bilgi, S = topla(siklik, lag, ["temel", "qlike"])
        L, seg = kayiplar(bilgi, S), segmentler(bilgi)
        for a, b in (("HAR+ortak [QLIKE]", "HAR+ortak"), ("iT [QLIKE]", "iT"), ("iT [QLIKE]", "HAR+ortak [QLIKE]"),
                     ("HAR+ortak [QLIKE] (ağ.)", "HAR+ortak [QLIKE]"), ("iT [QLIKE] (ağ.)", "iT [QLIKE]")):
            for olcu in ("QLIKE", "MSE"):
                dogrudan.append([AD_KONFIG[(siklik, lag)], f"{a} − {b}", olcu]
                                + [hucre(panel_dm(L[olcu][b], L[olcu][a], maske=seg[(g, "1991–2026")]))
                                   for g in ("bütün", "kriz", "normal")])
    mcs_md, mcs_t = mcs_tablosu(["temel", "qlike"], ["HAR+ortak", "HAR+ortak (ağ.)", "iT", "iT (ağ.)",
                                                     "HAR+ortak [QLIKE]", "HAR+ortak [QLIKE] (ağ.)", "iT [QLIKE]",
                                                     "iT [QLIKE] (ağ.)"])
    md = ("**Log MSE ile eğitilmiş HAR + ortak'a göre**\n\n" + fark_tablolari(t, seriler)
          + "\n**Doğrudan karşılaştırmalar**\n\n"
          + tablo(["Konfigürasyon", "Karşılaştırma", "Ölçü", "bütün", "kriz", "normal"], dogrudan)
          + "\n**BH özeti**\n\n" + bh_ozeti(t) + "\n**Model Confidence Set**\n\n" + mcs_md)
    mcs_t.to_csv(OUT / "18_bolum20_mcs.csv", index=False, float_format="%.5f")
    return md, t


def bolum21():
    """Tahmin birleştirme."""
    seriler = ["iT", "Ortalama eşit", "Ortalama seçilmiş", "iT (ağ.)", "Ortalama eşit (ağ.)", "Ortalama seçilmiş (ağ.)"]
    t = karsilastirmalar(["temel", "ortalama"], seriler, lambda a: "HAR+ortak")
    lam = []
    for siklik, lag in KONFIG:
        bilgi, _ = topla(siklik, lag, ["temel", "ortalama"])
        for ek in ("", " (ağ.)"):
            x = bilgi[f"lambda{ek}"]
            lam.append([AD_KONFIG[(siklik, lag)], "ağırlıklı üyeler" if ek else "ağırlıksız üyeler",
                        say(x[:, 1].mean(), 2), say(x[:, 0].mean(), 2),
                        f"{int((x[:, 1] == 0).sum())} / {int((x[:, 1] == 1).sum())}"])
    mcs_md, mcs_t = mcs_tablosu(["temel", "ortalama"], ["HAR+ortak", "HAR+ortak (ağ.)"] + seriler)
    md = ("**HAR + ortak'a (ağırlıksız) göre**\n\n" + fark_tablolari(t, seriler) + "\n" + fark_tablolari(t, seriler, "MSE")
          + "\n**Doğrulamada seçilen iTransformer ağırlığı λ (36 kat)**\n\n"
          + tablo(["Konfigürasyon", "Üyeler", "ortalama λ (QLIKE)", "ortalama λ (MSE)", "λ=0 / λ=1 seçilen kat (QLIKE)"], lam)
          + "\n**BH özeti**\n\n" + bh_ozeti(t) + "\n**Model Confidence Set**\n\n" + mcs_md)
    mcs_t.to_csv(OUT / "18_bolum21_mcs.csv", index=False, float_format="%.5f")
    return md, t


def bolum22():
    """t anında bilinen kriz özellikleri."""
    seriler = ["HAR+ortak+kriz", "HAR+ortak+kriz(plasebo)"]
    t = karsilastirmalar(["temel", "ozellik"], seriler, lambda a: "HAR+ortak")
    dogrudan = []
    for siklik, lag in KONFIG:
        bilgi, S = topla(siklik, lag, ["temel", "ozellik"])
        L, seg = kayiplar(bilgi, S), segmentler(bilgi)
        for olcu in ("QLIKE", "MSE"):
            dogrudan.append([AD_KONFIG[(siklik, lag)], olcu]
                            + [hucre(panel_dm(L[olcu][seriler[1]], L[olcu][seriler[0]], maske=seg[(g, "1991–2026")]))
                               for g in ("bütün", "kriz", "normal")])
    md = ("**HAR + ortak'a göre**\n\n" + fark_tablolari(t, seriler) + "\n" + fark_tablolari(t, seriler, "MSE")
          + "\n**Gerçek özellik − kaydırılmış plasebo (+ = gerçek daha iyi)**\n\n"
          + tablo(["Konfigürasyon", "Ölçü", "bütün", "kriz", "normal"], dogrudan) + "\n**BH özeti**\n\n" + bh_ozeti(t))
    return md, t


if __name__ == "__main__":
    n = sys.argv[1]
    md, t = globals()[f"bolum{n}"]()
    (OUT / f"18_bolum{n}.md").write_text(md)
    t.to_csv(OUT / f"18_bolum{n}.csv", index=False, float_format="%.6f")
    print(md)
