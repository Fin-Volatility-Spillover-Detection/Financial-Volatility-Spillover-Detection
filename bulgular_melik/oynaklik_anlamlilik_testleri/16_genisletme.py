"""Adım 5 (genişletme): kriz türü bayrakları, sözlük özellikleri, embedding; hepsi aynı tabloda, aynı testle.

Kurulum 15_ana_deney.py ile aynı (ham veri, başlangıç config'ten, aynı satırlar, aynı ayrım, aynı DM-HAC + BH).
Taban: HAR+ortak. Ek özellikler HAR+ortak'ın üstüne HAVUZLU katsayıyla eklenir (bütün sektörlerde ortak katsayı;
sektöre özgü katsayı seyrek özelliklerde aşırı uyum veriyordu, bkz. nlp_olay/README.md). Tam çözüm: sektör başına taban
regresyonu, ek özellikler tabandan arındırılıp (Frisch–Waugh) havuzlu katsayı.

Özellik aileleri (hepsi t dönem sonunda bilinen bilgiyle; bitiş tarihi ve etiket sonucu girdi değildir):
  bayrak  : crisis_labels_v0 kriz türleri (financial, energy_oil, ...). Bayrak, kriz BAŞLANGIÇ döneminden K dönem boyunca 1.
            Bitiş tarihi kullanılmaz. Uyarı: başlangıç tarihleri sonradan LLM konsensüsüyle belirlendi (bkz. RAPOR).
  sozluk  : Loughran–McDonald (LM) sözlüğünün 5 kelime grubu (negatif, pozitif, belirsizlik, davacı/litigious,
            kısıtlayıcı) sayısı; metin = aktif olayların adı (Alperen events_merged.csv, kapsam içi).
  emb     : aktif olay metinlerinin MiniLM embedding'i, PCA (yalnız eğitimden) k bileşen. Olay yoksa
            "No major event this week." metni.
  Her ailenin plasebosu: özellikler 52 hafta geriye kaydırılır (aynı model, aynı seçim).
K (aktif pencere) ve k (PCA bileşeni) ve W yalnız doğrulamada seçilir; test yalnız W=1 ve W* için bir kez açılır.

Kullanım: python 16_genisletme.py haftalik A     # sıklık, gecikme (ayrım 2012)
          python 16_genisletme.py --tablo
Çıktı: out/16_kos/*.npz (+json), out/16_tablo.csv
"""

import importlib
import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.decomposition import PCA

A = importlib.import_module("15_ana_deney")
from yardimci import CFG, OUT, REPO  # noqa: E402

KOS16 = OUT / "16_kos"
LM_CSV = REPO / "bulgular_melik/nlp_olay/ham_veri/lm/LM.csv"       # bkz. lm_indir() aşağıda
LM_GRUPLAR = {"negatif": "Negative", "pozitif": "Positive", "belirsizlik": "Uncertainty",
              "davaci": "Litigious", "kisitlayici": "Constraining"}
KS = {"bayrak": (4, 13, 26), "sozluk": (1, 4, 13), "emb": (1, 4, 13)}   # hafta cinsinden aktif pencere
PCA_K = (4, 8)
BOS = "No major event this week."


def ek_pencere(K, siklik):
    return K if siklik == "haftalik" else max(1, K // 2)


def periyot(anahtar, tarih):
    return int(np.searchsorted(anahtar.values, np.datetime64(pd.Timestamp(tarih)), side="left"))


def aktif(T, p0, K):
    """Her olay için (başlangıç dönemi p0) K dönem aktif: T × olay matrisi."""
    M = np.zeros((T, len(p0)), bool)
    for j, p in enumerate(p0):
        if p < T:
            M[p:min(T, p + K), j] = True
    return M


# ------------------------------------------------------------------------------------------ veri
def olaylar():
    e = pd.read_csv(CFG["paths"]["olay_listesi"], parse_dates=["date_consensus"])
    return e[e.scope == "in_scope"].dropna(subset=["date_consensus"]).reset_index(drop=True)


def lm_indir():
    """LM ana sözlüğünü (Loughran & McDonald 2011; Notre Dame SRAF) PyPI'deki pysentiment2 tekerinden alır (yalnız veri
    dosyası okunur, paketin kodu çalıştırılmaz). Dosya repoya EKLENMEZ (.gitignore): yeniden dağıtım koşulları için kaynağa bakın."""
    import io
    import urllib.request
    import zipfile
    if LM_CSV.exists():
        return
    meta = json.loads(urllib.request.urlopen("https://pypi.org/pypi/pysentiment2/0.1.1/json", timeout=60).read())
    url = next(u["url"] for u in meta["urls"] if u["filename"].endswith(".whl"))
    z = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(url, timeout=120).read()))
    LM_CSV.parent.mkdir(parents=True, exist_ok=True)
    LM_CSV.write_bytes(z.read("pysentiment2/static/LM.csv"))


def lm_sozluk():
    lm_indir()
    d = pd.read_csv(LM_CSV, usecols=["Word", *LM_GRUPLAR.values()])
    return {g: set(d.loc[d[c] > 0, "Word"].str.upper()) for g, c in LM_GRUPLAR.items()}


def kelime_sayilari(metin, sozluk):
    w = re.findall(r"[A-Za-z]+", metin.upper())
    return [sum(x in sozluk[g] for x in w) for g in LM_GRUPLAR]


def olay_metni(r):
    return f"{r['name']} ({str(r['type']).replace('_', ' ')}; origin: {r['origin_sector']})"


def kaydir(Z, n):
    """Plasebo: özellikler n dönem geriye (t satırı t−n bilgisini taşır)."""
    return np.vstack([np.zeros((n, Z.shape[1])), Z[:-n]]) if n else Z


class Ozellik:
    def __init__(self, D):
        self.D, self.T, self.siklik = D, D["T"], D["siklik"]
        self.ev = olaylar()
        self.p0 = np.array([periyot(D["anahtar"], t) for t in self.ev.date_consensus])
        from sektorgraf.data.kriz import kriz_araliklari
        iv = kriz_araliklari()
        self.iv = iv[iv.label == "crisis"].reset_index(drop=True)
        self.iv_p0 = np.array([periyot(D["anahtar"], t) for t in self.iv.start])
        self.turler = sorted(self.iv.type.unique())
        sz = lm_sozluk()
        self.sayim = np.array([kelime_sayilari(m, sz) for m in self.ev["name"]])
        self.metin = [olay_metni(r) for _, r in self.ev.iterrows()]
        self._emb = None
        self._X = {}

    def bayrak(self, K):
        K = ek_pencere(K, self.siklik)
        M = aktif(self.T, self.iv_p0, K)
        return np.column_stack([M[:, (self.iv.type == t).to_numpy()].any(axis=1) for t in self.turler]).astype(float)

    def sozluk(self, K):
        M = aktif(self.T, self.p0, ek_pencere(K, self.siklik)).astype(float)
        return np.log1p(M @ self.sayim)

    def embedding(self, K, k):
        if K not in self._X:
            self._X[K] = self._embed(K)
        X, bos = self._X[K]
        tr = self.D["R"]["train"]
        pca = PCA(k, random_state=0).fit(X[tr])           # yalnız eğitim satırlarından
        Z = pca.transform(X)
        return Z / Z[tr].std(0), bos

    def _embed(self, K):
        from sentence_transformers import SentenceTransformer
        M = aktif(self.T, self.p0, ek_pencere(K, self.siklik))
        metin = [BOS if not M[t].any() else "Events: " + "; ".join(np.array(self.metin)[M[t]]) + "." for t in range(self.T)]
        tekil = sorted(set(metin))
        if self._emb is None:
            self._emb = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
        E = dict(zip(tekil, self._emb.encode(tekil, batch_size=64, normalize_embeddings=True, show_progress_bar=False)))
        return np.array([E[m] for m in metin]), np.array([m == BOS for m in metin])

    def ozellik(self, aile, K, k=None):
        if aile == "bayrak":
            return self.bayrak(K)
        if aile == "sozluk":
            return self.sozluk(K)
        return self.embedding(K, k)[0]

    def adaylar(self, aile):
        return [(K, None) for K in KS[aile]] if aile != "emb" else [(K, k) for K in KS[aile] for k in PCA_K]


# ----------------------------------------------------------------------- havuzlu model (Frisch–Waugh)
def havuzlu_tahmin(D, W, fit, Z):
    """HAR+ortak (sektör başına) + havuzlu ek özellik Z (T×p). Dönüş: f (T×N), seviye."""
    N, y = D["N"], D["y"]
    Zb = A.taban_z(D, True)
    w = A.agirlik(D, W, fit)
    sw = np.sqrt(w[fit])
    if Z.ndim == 1:
        Z = Z[:, None]
    XtX, Xty = np.zeros((Z.shape[1],) * 2), np.zeros(Z.shape[1])
    for i in range(N):
        Zi = Zb[i][fit] * sw[:, None]
        proj = lambda v: v - Zi @ np.linalg.lstsq(Zi, v, rcond=None)[0]  # noqa: E731
        rz = np.column_stack([proj(Z[fit][:, j] * sw) for j in range(Z.shape[1])])
        ry = proj(y[fit, i] * sw)
        XtX += rz.T @ rz
        Xty += rz.T @ ry
    gama = np.linalg.solve(XtX + 1e-8 * np.eye(len(XtX)), Xty)
    f = np.column_stack([A.wols(Zb[i], y[:, i] - Z @ gama, fit, w) + Z @ gama for i in range(N)])
    return f, np.exp(f + (y - f)[fit].var(axis=0) / 2), gama


def kos(siklik, lag, varyant="2012", hizli=False):
    D = A.hazirla("ham", siklik, lag, varyant)
    R = D["R"]
    egitim, tum_fit = R["train"], R["train"] | R["val"]
    O = Ozellik(D)
    ana = np.load(A.KOS / f"ham_{siklik}_{lag}_{varyant}.npz", allow_pickle=True)
    ana_meta = json.loads((A.KOS / f"ham_{siklik}_{lag}_{varyant}.json").read_text())
    sonuc, secim = {}, {"val": {}, "ozellik": {}}
    for ad in ("HAR__1", "HAR+ortak__1", "iTransformer__1"):                       # tabanlar ana tablodan
        for s in ("mse", "ql"):
            sonuc[f"{ad}__{s}"] = ana[f"{ad}__{s}"]
    for model in ("HAR+ortak", "iTransformer"):
        w = ana_meta["W_secilen"][model]
        for s in ("mse", "ql"):
            sonuc[f"{model}__{w}__{s}"] = ana[f"{model}__{w}__{s}"]
    ws_taban = ana_meta["W_secilen"]["HAR+ortak"]
    agir = AGIRL = (1,) if hizli else A.AGIRLIKLAR

    for aile in ("bayrak", "sozluk", "emb"):
        # ayar (K, k) doğrulamada; plasebo aynı ayarla
        for W in agir:
            en, hata = None, np.inf
            for (K, kk) in O.adaylar(aile):
                Z = O.ozellik(aile, K, kk)
                f, _, _ = havuzlu_tahmin(D, W, egitim, Z)
                h = A.dogrulama_hatasi(D, f, W)
                if h < hata:
                    en, hata = (K, kk), h
            secim["val"][f"{aile}|{W}"] = {"K": en[0], "k": en[1], "val_hata": float(hata)}
        aday = [W for W in agir if W > 1]
        ws = min(aday, key=lambda W: secim["val"][f"{aile}|{W}"]["val_hata"]) if aday else 1
        secim["W_secilen"] = {**secim.get("W_secilen", {}), aile: ws}
        for W in sorted({1, ws}):
            K, kk = secim["val"][f"{aile}|{W}"]["K"], secim["val"][f"{aile}|{W}"]["k"]
            Z = O.ozellik(aile, K, kk)
            for ad, Zk in ((f"HAR+ortak+{aile}", Z), (f"HAR+ortak+{aile}(plasebo)", kaydir(Z, 52 if siklik == "haftalik" else 26))):
                f, sev, gama = havuzlu_tahmin(D, W, tum_fit, Zk)
                mse, ql = A.kayip_dizileri(D, f, sev, R["test"])
                sonuc[f"{ad}__{W}__mse"], sonuc[f"{ad}__{W}__ql"] = mse, ql
                secim["ozellik"][f"{ad}|{W}"] = {"gama": gama.tolist()}
            # iTransformer + aynı özellik (ek token), yalnız W=1
            if W == 1:
                D["ek_tok"] = Z if Z.ndim == 2 else Z[:, None]
                nn_ek(D)
                ayarlar = json.loads((A.TR / "out" / "secilen_ayarlar.json").read_text())["49sektor_h1"]["iT|M2"]
                ayar = (D["L"], ayarlar[1], ayarlar[2])
                kosu_val = [A.nn_kos(D, "iTransformer", 1, egitim, A.lin_tahmin(D, "HAR+ortak", 1, egitim, None)[0], ayar, s,
                                     max_ep=5 if hizli else 200) for s in range(3)]
                eps = [k[2] for k in kosu_val]
                Ft = A.lin_tahmin(D, "HAR+ortak", 1, tum_fit, None)[0]
                kosu = [A.nn_kos(D, "iTransformer", 1, tum_fit, Ft, ayar, s, epoch=eps[s]) for s in range(3)]
                f, sev = np.mean([k[0] for k in kosu], axis=0), np.mean([k[1] for k in kosu], axis=0)
                mse, ql = A.kayip_dizileri(D, f, sev, R["test"])
                sonuc[f"iTransformer+{aile}__1__mse"], sonuc[f"iTransformer+{aile}__1__ql"] = mse, ql
                secim["val"][f"iTransformer+{aile}|1"] = {"epoch": eps}
        print(f"[{siklik} {lag}] {aile} tamam W*={ws} ayar={secim['val'][f'{aile}|1']}", flush=True)
        D.pop("ek_tok", None)
    # olay yok oranı ("No major event this week.")
    oran = {}
    for K in KS["emb"]:
        _, bos = O.embedding(K, 4)
        oran[f"K{K}"] = {p: float(bos[R[p] | False].mean()) for p in ("train", "val", "test")}
        oran[f"K{K}"]["tum"] = float(bos.mean())
    secim["olay_yok_orani"] = oran
    KOS16.mkdir(exist_ok=True)
    ad = f"ham_{siklik}_{lag}_{varyant}"
    np.savez_compressed(KOS16 / f"{ad}.npz", **sonuc, **{k: ana[k] for k in ("tarih", "kriz", "kid", "esit")})
    secim["sektorler"] = D["sektorler"]
    secim["n_test"] = int(R["test"].sum())
    secim["olay_sayisi"] = int(len(O.ev))
    (KOS16 / f"{ad}.json").write_text(json.dumps(secim, indent=1, default=float))


def nn_ek(D):
    """15_ana_deney.nn_hazirla gibi, ek token sütunları (D['ek_tok']) eklenir; standartlaştırma yalnız eğitimden."""
    Z = np.column_stack([D["Y"], D["MKT"], D["ek_tok"]])
    tr = D["R"]["train"]
    sd = Z[tr].std(0)
    sd[sd == 0] = 1.0
    Zs = np.nan_to_num((Z - Z[tr].mean(0)) / sd)
    L = A.PENCERE[D["siklik"]]
    pad = np.concatenate([np.repeat(Zs[:1], L - 1, axis=0), Zs], axis=0)
    D["X"] = pad[np.arange(len(Zs))[:, None] + np.arange(L)[None, :]].astype(np.float32)
    D["L"] = L


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "--tablo":
        t = A.tablo_yaz(KOS16, OUT / "16_tablo.csv")
        print(len(t), "satır")
    else:
        kos(a[0], a[1], hizli="--hizli" in a)
