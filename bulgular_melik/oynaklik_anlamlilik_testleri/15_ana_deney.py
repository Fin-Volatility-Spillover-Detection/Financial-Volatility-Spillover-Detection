"""Ana deney (FF3'süz): tek script, tek tablo. Adım 4.

Hedef: sektörün haftalık / 2 haftalık log RV'si, bir dönem ileri. Girdi HAM veridir (ham getiri → günlük kare → dönem ortalaması).
Modeller: HAR · HAR+ortak · HAR+Lasso · HAR+ortak+Lasso · HAR+DY · HAR+ortak+DY · iTransformer · PatchTST.
Her model iki biçimde: ağırlıksız (W=1) ve kriz ağırlıklı (W ∈ {2,3,5}, doğrulamada dengeli hataya göre seçilir).
HAR gecikmesi iki kez, ayrı ayrı: haftalıkta 1/4/13 ve 1/4/52 hafta; 2 haftalıkta aynı süreler (1/2/6 ve 1/2/26 dönem).
Ayrım config'ten: ana (eğitim 2012'ye kadar) ve varyant 2015. Başlangıç config'teki `baslangic`.

Kurallar (CLAUDE.md):
- Kriz etiketi YALNIZ kayıp ağırlığı ve kırılım içindir (hedef haftanın etiketi); model girdisi değildir.
- Ayarlar (alfa, komşu sayısı, W, erken durdurma) sadece doğrulamada seçilir. Sonra model eğitim + doğrulamada yeniden fit
  edilir. Test, her model için bir kez açılır: yalnız W=1 ve seçilen W* ile. Test sonuçlarına bakılarak ayar değişmez.
- Ölçekleme istatistikleri, DY grafı yalnız eğitim satırlarından.
- FF3 / CAPM yalnız karşılaştırma satırıdır (ayrı `girdi` etiketi).

Kullanım:
  python 15_ana_deney.py --is ham haftalik A 2012          # tek iş: girdi sıklık gecikme(A=1/4/13, B=1/4/52) ayrım
  python 15_ana_deney.py --hepsi [--paralel 4]             # bütün işler (alt süreçlerle)
  python 15_ana_deney.py --tablo                           # işlerin çıktısından tablolar (out/15_*.csv)
  ek bayrak: --hizli  (1 tohum, kısa eğitim: yalnız deneme; çıktı out/15_hizli/ altına yazılır)

Çıktı: out/15_kos/<girdi>_<sıklık>_<A|B>_<ayrım>.npz (test kayıpları) ve .json (seçilen ayarlar).
"""

import argparse
import json
import re
import pickle
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
from sklearn.linear_model import Lasso

from yardimci import CFG, GIRDILER, OUT, REPO, bh, kriz_etiketi, kriz_kimligi, panel, qlike, test_parcalari

HERE = Path(__file__).resolve().parent
TR = HERE.parent / "oynaklik_transformer_itransformer_patchtst"
KOS = OUT / "15_kos"
AGIRLIKLAR = tuple(CFG["deney"]["agirliklar"])  # (1, 2, 3, 5)
ALFALAR = (0.003, 0.01, 0.03, 0.1, 0.3)
KOMSU = (3, 5, 10, 48)
LAGLAR = {"haftalik": {"A": (1, 4, 13), "B": (1, 4, 52)}, "2haftalik": {"A": (1, 2, 6), "B": (1, 2, 26)}}
PENCERE = {"haftalik": 52, "2haftalik": 26}   # sinir ağı pencere uzunluğu = 1 yıl; ayrıca ilk satır payı
MODELLER_LIN = ("HAR", "HAR+ortak", "HAR+Lasso", "HAR+ortak+Lasso", "HAR+DY", "HAR+ortak+DY")
MODELLER_NN = ("iTransformer", "PatchTST")
TUR = {"iTransformer": "iT", "PatchTST": "PatchTST"}


# ----------------------------------------------------------------------------------------------- veri
def ayrim_tarihleri(varyant):
    s = CFG["split"] if varyant == "2012" else CFG["split_2015"]
    return s["train"][1], tuple(s["val"]), tuple(s["test"])


def ads_haftalik(index):
    a = pd.read_csv(REPO / "data/raw/ads_index_gunluk.csv", parse_dates=[0], index_col=0).iloc[:, 0]
    return a.reindex(index, method="ffill").to_numpy()   # look-ahead var: ADS geriye dönük düzeltiliyor


def hazirla(girdi, siklik, lagset, varyant, h=1):
    """Bir iş için bütün diziler. girdi: ham | ff3 | capm | ham+ads."""
    ek_ads = girdi == "ham+ads"
    Y, MKT, anahtar = panel("ham" if ek_ads else girdi, siklik)
    T, N = Y.shape
    lags = LAGLAR[siklik][lagset]
    tum_pencere = sorted({w for k in LAGLAR[siklik].values() for w in k})
    train_son, val, test = ayrim_tarihleri(varyant)
    lv = np.exp(Y)
    hedef = np.log(sum(lv.shift(-k) for k in range(1, h + 1)) / h)
    dt = Y.index.to_series().shift(-h)
    ok = (np.arange(T) >= max(tum_pencere)) & hedef.notna().all(axis=1).to_numpy() & dt.notna().to_numpy()
    R = {"train": ok & (dt <= train_son).to_numpy(), "val": ok & dt.between(*val).to_numpy(),
         "test": ok & dt.between(*test).to_numpy()}
    y = np.nan_to_num(hedef.to_numpy())
    rm = lambda a, w: (a.rolling(w).mean() if w > 1 else a)  # noqa: E731
    Yh = {w: np.nan_to_num(rm(Y, w).to_numpy()) for w in tum_pencere}
    C = Y.mean(axis=1)
    ortak = np.column_stack([np.nan_to_num(rm(C, w).to_numpy()) for w in lags]
                            + [np.nan_to_num(rm(MKT, w).to_numpy()) for w in lags])
    kendi = [np.column_stack([Yh[w][:, i] for w in lags]) for i in range(N)]
    K = kriz_etiketi(anahtar, h)
    D = dict(girdi=girdi, siklik=siklik, lagset=lagset, varyant=varyant, h=h, lags=lags, Y=Y.to_numpy(), MKT=MKT.to_numpy(),
             idx=Y.index, anahtar=anahtar, T=T, N=N, y=y, R=R, Yh=Yh, ortak=ortak, kendi=kendi, K=K,
             KID=kriz_kimligi(anahtar, h), sektorler=list(Y.columns), train_son=train_son,
             ads=ads_haftalik(Y.index) if ek_ads else None)
    # Lasso: diğer sektörlerin bugünkü ve kısa ortalama log RV'si (eğitimden standartlaştırılmış)
    dg = np.column_stack([Yh[1], Yh[lags[1]]])
    dg = (dg - dg[R["train"]].mean(0)) / dg[R["train"]].std(0)
    D["Xo"] = [dg[:, [j for j in range(2 * N) if j % N != i]] for i in range(N)]
    # DY grafı: VAR(1) genelleştirilmiş varyans ayrıştırması, yalnız eğitim satırları (Y_t tarihi ≤ eğitim sonu)
    X = D["Y"][(D["idx"] <= train_son)]
    Z = np.column_stack([np.ones(len(X) - 1), X[:-1]])
    b = np.linalg.lstsq(Z, X[1:], rcond=None)[0]
    U = X[1:] - Z @ b
    S, A = U.T @ U / len(U), b[1:].T
    pay, payda, F = np.zeros((N, N)), np.zeros(N), np.eye(N)
    for _ in range(10):
        FS = F @ S
        pay += FS**2 / np.diag(S)
        payda += np.einsum("ij,ij->i", FS, F)
        F = A @ F
    th = pay / payda[:, None]
    th /= th.sum(1, keepdims=True)
    np.fill_diagonal(th, 0)
    D["DY"] = th
    return D


# ------------------------------------------------------------------------------------ doğrusal modeller
def agirlik(D, W, fit):
    w = 1.0 + (W - 1.0) * D["K"]
    return w / w[fit].mean()


def wols(Z, yk, fit, w):
    sw = np.sqrt(w[fit])
    return Z @ np.linalg.lstsq(Z[fit] * sw[:, None], yk[fit] * sw, rcond=None)[0]


def lasso_fit(Z, X, yk, fit, w, alfa):
    sw = np.sqrt(w[fit])
    Zs, Xs, ys = Z[fit] * sw[:, None], X[fit] * sw[:, None], yk[fit] * sw
    Xr = Xs - Zs @ np.linalg.lstsq(Zs, Xs, rcond=None)[0]
    yr = ys - Zs @ np.linalg.lstsq(Zs, ys, rcond=None)[0]
    beta = Lasso(alpha=alfa, fit_intercept=False, max_iter=5000).fit(Xr, yr).coef_
    gama = np.linalg.lstsq(Zs, ys - Xs @ beta, rcond=None)[0]
    return Z @ gama + X @ beta


def en_yakin(W, k):
    M = np.zeros_like(W)
    for i in range(len(W)):
        j = np.argsort(W[i])[::-1][:k]
        M[i, j] = W[i, j]
    return M / M.sum(1, keepdims=True)


def taban_z(D, ortakli):
    one = np.ones(D["T"])
    return [np.column_stack([one, o] + ([D["ortak"]] if ortakli else [])) for o in D["kendi"]]


def lin_tahmin(D, model, W, fit, ayar):
    """Bütün satırlar için log tahmin f (T×N) ve seviye tahmini; fit: eğitimde kullanılan satırlar."""
    ortakli = "ortak" in model
    Zb = taban_z(D, ortakli)
    w = agirlik(D, W, fit)
    if model.endswith("Lasso"):
        f = np.column_stack([lasso_fit(Zb[i], D["Xo"][i], D["y"][:, i], fit, w, ayar) for i in range(D["N"])])
    elif model.endswith("DY"):
        G = en_yakin(D["DY"], ayar)
        nb = [D["Yh"][wd] @ G.T for wd in D["lags"]]
        f = np.column_stack([wols(np.column_stack([Zb[i]] + [a[:, i] for a in nb]), D["y"][:, i], fit, w)
                             for i in range(D["N"])])
    else:
        f = np.column_stack([wols(Zb[i], D["y"][:, i], fit, w) for i in range(D["N"])])
    return f, np.exp(f + (D["y"] - f)[fit].var(axis=0) / 2)


def dogrulama_hatasi(D, f, W):
    """W=1: dogrulama MSE'si; W>1: dengeli hata (kriz MSE'si + normal MSE'si)/2 (README kuralı)."""
    v, K = D["R"]["val"], D["K"]
    e = ((D["y"] - f) ** 2).mean(axis=1)
    if W == 1 or not (v & K).any() or not (v & ~K).any():
        return e[v].mean()
    return (e[v & K].mean() + e[v & ~K].mean()) / 2


def ayar_adaylari(model):
    return ALFALAR if model.endswith("Lasso") else KOMSU if model.endswith("DY") else (None,)


# -------------------------------------------------------------------------------------- sinir ağları
def nn_hazirla(D):
    import torch  # noqa: F401
    Z = np.column_stack([D["Y"], D["MKT"]] + ([D["ads"]] if D["ads"] is not None else []))
    tr = D["R"]["train"]
    Zs = np.nan_to_num((Z - Z[tr].mean(0)) / Z[tr].std(0))
    L = PENCERE[D["siklik"]]
    pad = np.concatenate([np.repeat(Zs[:1], L - 1, axis=0), Zs], axis=0)
    D["X"] = pad[np.arange(len(Zs))[:, None] + np.arange(L)[None, :]].astype(np.float32)
    D["L"] = L


def nn_kos(D, model, W, fit, F, ayar, tohum, epoch=None, max_ep=200, sabir=10, bs=64):
    """Kayıp: ağırlıklı log MSE. epoch verilirse tam o kadar eğitir (yeniden fit); yoksa doğrulamada erken durdurur.
    F: HAR+ortak (aynı W ile fit edilmiş) tabanı; ağ ona düzeltme ekler (başlangıçta sıfır)."""
    import torch
    sys.path.insert(0, str(TR))
    from modeller import ITransformer, PatchTST
    torch.set_num_threads(2)
    torch.manual_seed(tohum)
    rng = np.random.default_rng(tohum)
    L, d, kat = ayar
    N, y = D["N"], D["y"]
    X = torch.tensor(D["X"])
    m = PatchTST(L=L, d=d, katman=kat) if model == "PatchTST" else ITransformer(n_tok=X.shape[2], L=L, d=d, katman=kat)
    torch.nn.init.zeros_(m.cikis.weight)
    torch.nn.init.zeros_(m.cikis.bias)
    Ft, yt = torch.tensor(F, dtype=torch.float32), torch.tensor(y, dtype=torch.float32)
    w = torch.tensor(agirlik(D, W, fit), dtype=torch.float32)
    tr = np.where(fit)[0]

    def tahmin():
        m.eval()
        with torch.no_grad():
            f = torch.cat([Ft[i:i + 512] + m(X[i:i + 512])[:, :N] for i in range(0, len(y), 512)]).numpy()
        m.train()
        return f

    opt = torch.optim.Adam(m.parameters(), lr=1e-3, weight_decay=1e-4)
    en_iyi, kotu, en_ep, durum = np.inf, 0, 0, None
    n_ep = epoch if epoch is not None else max_ep
    for ep in range(n_ep):
        perm = tr[rng.permutation(len(tr))]
        for i in range(0, len(perm), bs):
            idx = torch.tensor(perm[i:i + bs])
            kayip = (((Ft[idx] + m(X[idx])[:, :N] - yt[idx]) ** 2).mean(1) * w[idx]).sum() / w[idx].sum()
            opt.zero_grad()
            kayip.backward()
            opt.step()
        if epoch is None:
            v = dogrulama_hatasi(D, tahmin(), W)
            if v < en_iyi - 1e-7:
                en_iyi, kotu, en_ep = v, 0, ep
                durum = {k: t.clone() for k, t in m.state_dict().items()}
            else:
                kotu += 1
                if kotu >= sabir:
                    break
    if epoch is None:
        m.load_state_dict(durum)
    f = tahmin()
    return f, np.exp(f + (y - f)[fit].var(axis=0) / 2), en_ep + 1, en_iyi


# ------------------------------------------------------------------------------------------- bir iş
def kayip_dizileri(D, f, sev, rows):
    y = D["y"][rows]
    return ((y - f[rows]) ** 2).astype(np.float32), qlike(np.exp(y), sev[rows]).astype(np.float32)


def is_kos(girdi, siklik, lagset, varyant, hizli=False, derin=None, h=1, sadece_w1=False):
    t0 = time.time()
    D = hazirla(girdi, siklik, lagset, varyant, h)
    R = D["R"]
    egitim, tum_fit = R["train"], R["train"] | R["val"]
    log = lambda s: print(f"[{girdi} {siklik} {lagset} {varyant}] {s} ({(time.time() - t0) / 60:.1f} dk)", flush=True)  # noqa: E731
    secim, test_kayip = {"val": {}}, {}
    modeller = list(MODELLER_LIN)
    if girdi in ("ff3", "capm"):
        modeller = ["HAR", "HAR+ortak"]
    agir = (1,) if sadece_w1 else (AGIRLIKLAR if not hizli else (1, 3))

    def kaydet(model, W, f, sev):
        mse, ql = kayip_dizileri(D, f, sev, R["test"])
        test_kayip[f"{model}|{W}"] = (mse, ql)

    # --- doğrusal modeller: ayar doğrulamada; W* doğrulamada; test yalnız W=1 ve W*
    for model in modeller:
        for W in agir:
            en = min(ayar_adaylari(model), key=lambda a: dogrulama_hatasi(D, lin_tahmin(D, model, W, egitim, a)[0], W))
            f_val, _ = lin_tahmin(D, model, W, egitim, en)
            secim["val"][f"{model}|{W}"] = {"ayar": en, "val_hata": float(dogrulama_hatasi(D, f_val, W)),
                                            "val_mse": float(dogrulama_hatasi(D, f_val, 1))}
        aday = [W for W in agir if W > 1]
        ws = min(aday, key=lambda W: secim["val"][f"{model}|{W}"]["val_hata"]) if aday else 1
        secim.setdefault("W_secilen", {})[model] = ws
        for W in sorted({1, ws}):
            f, sev = lin_tahmin(D, model, W, tum_fit, secim["val"][f"{model}|{W}"]["ayar"])
            kaydet(model, W, f, sev)
        log(f"{model} W*={ws}")

    # --- sinir ağları (yalnız ham ve ham+ads ya da verilen derin model)
    derinler = [] if (girdi in ("ff3", "capm") and derin is None) or derin == "yok" else (
        MODELLER_NN if derin is None else (derin,))
    if derinler:
        nn_hazirla(D)
        ayarlar = json.loads((TR / "out" / "secilen_ayarlar.json").read_text())["49sektor_h1"]
        for model in derinler:
            n_tohum = 1 if hizli else (3 if model == "iTransformer" else 2)   # PatchTST epoch başına ~7 sn: 2 tohum
            L0, d, kat = ayarlar[f"{TUR[model]}|M2"]
            ayar = (D["L"], d, kat)
            Fval, Ftum, ep_secim = {}, {}, {}
            for W in agir:
                Fb, _ = lin_tahmin(D, "HAR+ortak", W, egitim, None)
                kosu = [nn_kos(D, model, W, egitim, Fb, ayar, s, max_ep=5 if hizli else 200) for s in range(n_tohum)]
                f_val = np.mean([k[0] for k in kosu], axis=0)
                ep_secim[W] = [k[2] for k in kosu]
                secim["val"][f"{model}|{W}"] = {"ayar": list(ayar), "val_hata": float(dogrulama_hatasi(D, f_val, W)),
                                                "val_mse": float(dogrulama_hatasi(D, f_val, 1)), "epoch": ep_secim[W]}
                log(f"{model} W={W} doğrulama {secim['val'][f'{model}|{W}']['val_hata']:.4f} epoch {ep_secim[W]}")
            aday = [W for W in agir if W > 1]
            ws = min(aday, key=lambda W: secim["val"][f"{model}|{W}"]["val_hata"]) if aday else 1
            secim["W_secilen"][model] = ws
            for W in sorted({1, ws}):
                Fb, _ = lin_tahmin(D, "HAR+ortak", W, tum_fit, None)
                kosu = [nn_kos(D, model, W, tum_fit, Fb, ayar, s, epoch=ep_secim[W][s]) for s in range(n_tohum)]
                f = np.mean([k[0] for k in kosu], axis=0)
                sev = np.mean([k[1] for k in kosu], axis=0)
                kaydet(model, W, f, sev)
            log(f"{model} bitti W*={ws}")

    ad = f"{girdi}_{siklik}_{lagset}_{varyant}" + (f"_h{h}" if h != 1 else "") + ("_burcu" if sadece_w1 else "")
    hedef = KOS if not hizli else OUT / "15_hizli"
    hedef.mkdir(exist_ok=True, parents=True)
    tm = R["test"]
    np.savez_compressed(hedef / f"{ad}.npz", **{k.replace("|", "__") + "__mse": v[0] for k, v in test_kayip.items()},
                        **{k.replace("|", "__") + "__ql": v[1] for k, v in test_kayip.items()},
                        tarih=D["idx"][tm].astype(str).to_numpy(), kriz=D["K"][tm], kid=D["KID"][tm].astype(str),
                        esit=test_parcalari(D["idx"], tm, D["K"])["normal_esit"][tm])
    secim["sektorler"] = D["sektorler"]
    secim["n_test"] = int(tm.sum())
    secim["n_val"] = int(R["val"].sum())
    secim["n_egitim"] = int(R["train"].sum())
    secim["sure_dk"] = (time.time() - t0) / 60
    (hedef / f"{ad}.json").write_text(json.dumps(secim, indent=1, default=float))
    log("yazıldı")


def isler():
    """Bütün işler: (girdi, sıklık, gecikme, ayrım). Ham: bütün modeller; FF3: HAR + en iyi derin model (ham doğrulamaya göre)."""
    j = []
    for varyant in ("2012", "2015"):
        for siklik in ("haftalik", "2haftalik"):
            for lag in ("A", "B"):
                j.append(("ham", siklik, lag, varyant))
    return j


def en_iyi_derin(siklik, lag, varyant):
    """Hamda doğrulama MSE'si (W=1) düşük olan derin model; FF3 karşılaştırmasında bu model koşulur (test'e bakılmaz)."""
    m = json.loads((KOS / f"ham_{siklik}_{lag}_{varyant}.json").read_text())["val"]
    return min(MODELLER_NN, key=lambda k: m[f"{k}|1"]["val_mse"])


def ff3_isleri():
    j = []
    for siklik in ("haftalik", "2haftalik"):
        for lag in ("A", "B"):
            if (KOS / f"ham_{siklik}_{lag}_2012.json").exists():      # ham iş bitmişse (doğrulama sonucu hazır)
                j.append(("ff3", siklik, lag, "2012", ["--derin", en_iyi_derin(siklik, lag, "2012")]))
    for siklik in ("haftalik", "2haftalik"):   # 2015 varyantında yalnız doğrusal FF3 satırları (HAR, HAR+ortak)
        for lag in ("A", "B"):
            j.append(("ff3", siklik, lag, "2015", ["--derin", "yok"]))
    return j


def burcu_isleri():
    return [("ff3", "haftalik", "A", "2012", ["--derin", "iTransformer", "--w1"]),
            ("capm", "haftalik", "A", "2012", ["--derin", "iTransformer", "--w1"]),
            ("ham+ads", "haftalik", "A", "2012", ["--derin", "iTransformer", "--w1"])]


# --------------------------------------------------------------------------------------------- tablo
def hac_se(d, lag):
    T = len(d)
    dc = d - d.mean()
    v = dc @ dc / T
    for L in range(1, min(lag, T - 1) + 1):
        v += 2 * (1 - L / (lag + 1)) * (dc[L:] @ dc[:-L]) / T
    return np.sqrt(v / T) if v > 0 else np.nan


def karsilastir(taban, model, lag):
    """taban, model: dönem kayıp dizileri (aynı uzunluk). Dönüş: iyileşme (oran), %95 GA, tek yönlü DM(HAC) p."""
    d = taban - model
    n = len(d)
    if n < 8:
        return np.nan, np.nan, np.nan, np.nan
    se = hac_se(d, lag)
    m = taban.mean()
    t = d.mean() / se if se and np.isfinite(se) else np.nan
    p = float(1 - stats.t.cdf(t, n - 1)) if np.isfinite(t) else np.nan
    return float(d.mean() / m), float((d.mean() - 1.96 * se) / m), float((d.mean() + 1.96 * se) / m), p


def segmentler(z, intervals, sektorler):
    """Test satırlarının alt kümeleri. z: npz. Dönüş: {ad: (maske, sütun ya da None)}."""
    k, kid, esit = z["kriz"], z["kid"], z["esit"]
    seg = {"tum": (np.ones(len(k), bool), None), "kriz": (k, None), "normal": (~k, None), "normal_esit": (esit, None)}
    atom = sorted({c for v in kid for c in str(v).split("|") if c and c != "nan"})   # örtüşen krizler "CR46|CR47"
    for cid in atom:
        m = np.array([cid in str(v).split("|") for v in kid])
        seg[f"kriz:{cid}"] = (m, None)
        o = intervals.set_index("crisis_cluster_id").origin_sector.get(cid)
        if o in sektorler:
            seg[f"kriz:{cid}|kaynak:{o}"] = (m, sektorler.index(o))
    return seg


def tablo_yaz(klasor=KOS, cikti=None):
    from sektorgraf.data.kriz import kriz_araliklari
    iv = kriz_araliklari()
    satir = []
    for f in sorted(Path(klasor).glob("*.npz")):
        z = np.load(f, allow_pickle=True)
        girdi, siklik, lagset, varyant, *ek = f.stem.split("_")
        h = next((int(e[1:]) for e in ek if e.startswith("h")), 1)
        burcu = "burcu" in ek
        meta = json.loads(f.with_suffix(".json").read_text())
        seg = segmentler(z, iv, meta["sektorler"])
        anahtarlar = sorted({k.rsplit("__", 1)[0] for k in z.files if k.endswith("__mse")})
        lag = 4
        for sad, (m, kol) in seg.items():
            for olcu in ("mse", "ql"):
                kay = {a: (z[f"{a}__{olcu}"][m] if kol is None else z[f"{a}__{olcu}"][m][:, [kol]]).mean(axis=1)
                       for a in anahtarlar}
                for a in anahtarlar:
                    model, W = a.rsplit("__", 1)
                    W = int(W)
                    tip = "agirliksiz" if W == 1 else "kriz_agirlikli"
                    r = {"girdi": girdi, "siklik": siklik, "h": h, "tablo": "burcu" if burcu else "ana", "lag": lagset,
                         "varyant": varyant, "model": model, "W": W, "tip": tip,
                         "segment": sad, "n": int(m.sum()), "olcu": olcu.upper().replace("QL", "QLIKE"), "kayip": kay[a].mean()}
                    saf = re.sub(r"\(plasebo\)$", "", model)
                    taban = saf.split("+")[0] if saf.startswith(("iTransformer+", "PatchTST+")) else (
                        "HAR+ortak" if saf.startswith("HAR+ortak+") and saf.split("+")[-1] in ("bayrak", "sozluk", "emb") else None)
                    bazlar = [("HAR", "HAR__1"), ("HARortak", "HAR+ortak__1"), ("kendiW1", f"{model}__1")]
                    if taban:                                  # Adım 5: özellik, özelliksiz aynı modelin aynı W halinden iyi mi
                        bazlar.append(("tabanW", f"{taban}__{W}"))
                        if "(plasebo)" not in model:           # ve kaydırılmış (anlamsız) özellikten iyi mi
                            bazlar.append(("plasebo", f"{model}(plasebo)__{W}"))
                    for baz_ad, baz in bazlar:
                        if baz in kay and baz != a:
                            iy, lo, hi, p = karsilastir(kay[baz], kay[a], lag)
                            r.update({f"iyilesme_{baz_ad}": iy, f"ga_alt_{baz_ad}": lo, f"ga_ust_{baz_ad}": hi, f"p_{baz_ad}": p})
                    satir.append(r)
    t = pd.DataFrame(satir)
    aile = ["tablo", "girdi", "siklik", "h", "lag", "varyant", "segment", "olcu"]
    for baz in ("HAR", "HARortak", "kendiW1", "tabanW", "plasebo"):
        if f"p_{baz}" not in t:
            t[f"p_{baz}"] = np.nan
        t[f"q_{baz}"] = t.groupby(aile)[f"p_{baz}"].transform(lambda s: bh(s.to_numpy()))
    cikti = cikti or OUT / "15_tablo.csv"
    t.to_csv(cikti, index=False, float_format="%.5f")
    return t


# --------------------------------------------------------------------------------------------- ana
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--is", dest="is_", nargs=4, metavar=("GIRDI", "SIKLIK", "LAG", "AYRIM"))
    ap.add_argument("--hepsi", action="store_true")
    ap.add_argument("--tablo", action="store_true")
    ap.add_argument("--hizli", action="store_true")
    ap.add_argument("--derin", default=None)
    ap.add_argument("--h", type=int, default=1)
    ap.add_argument("--w1", action="store_true", help="yalnız ağırlıksız (Burcu Hoca tablosu)")
    ap.add_argument("--ff3", action="store_true", help="FF3 karşılaştırma işleri (en iyi derin model hamdaki doğrulamadan)")
    ap.add_argument("--burcu", action="store_true", help="piyasa etkisi tablosu: iTransformer, ham/ff3/capm/ham+ads")
    ap.add_argument("--paralel", type=int, default=4)
    a = ap.parse_args()
    if a.is_:
        is_kos(*a.is_, hizli=a.hizli, derin=a.derin, h=a.h, sadece_w1=a.w1)
    elif a.hepsi or a.ff3 or a.burcu:
        KOS.mkdir(exist_ok=True)
        if a.hepsi:
            tum = [(*j, []) for j in isler()]
        else:
            tum = ff3_isleri() if a.ff3 else burcu_isleri()
        liste = [j for j in tum if not (KOS / f"{'_'.join(j[:4])}{'_burcu' if a.burcu else ''}.json").exists()]
        print(len(liste), "iş", flush=True)

        def calistir(j):
            subprocess.run([sys.executable, __file__, "--is", *j[:4], *j[4]], check=True)

        with ThreadPoolExecutor(a.paralel) as ex:
            list(ex.map(calistir, liste))
    if a.tablo:
        tablo_yaz(OUT / "15_hizli" if a.hizli else KOS)


if __name__ == "__main__":
    main()
