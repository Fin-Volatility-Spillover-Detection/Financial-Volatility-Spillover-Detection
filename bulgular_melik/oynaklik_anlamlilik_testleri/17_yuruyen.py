"""Genişleyen pencere ile geriye dönük test (RAPOR bölüm 16–22). Yalnız ham veri.

Her Y yılı (1990 … 2025) için: ayarlar (W, erken durdurma) ≤ Y−5 ile kurulup Y−4…Y'de seçilir, model ≤ Y ile yeniden
fit edilir, Y+1 tahmin edilir. Model kodu 15_ana_deney.py'deki veri hazırlığını kullanır.

Koşular:
  temel    HAR, HAR+ortak, iTransformer; log MSE kaybı; kriz ağırlığı bütün sektörlere (W ∈ {1,2,3,5})
  sektor   aynı modeller; kriz ağırlığı yalnız krizin sektör kümesine (W ∈ {2,3,5})
  qlike    HAR+ortak ve iTransformer QLIKE kaybıyla (W ∈ {1,2,3,5})
  ozellik  HAR+ortak + t anında bilinen kriz özellikleri (ortak katsayılı) ve 52 dönem kaydırılmış plasebosu

Kullanım:  python 17_yuruyen.py temel [--isci 7] [--konfig haftalik:A ...]
Çıktı:     out/17_yuruyen/<koşu>/<sıklık>_<A|B>/<Y>.npz + .json   (npz repoya eklenmez)
"""

import argparse
import importlib
import json
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from functools import lru_cache

import numpy as np
import pandas as pd

from sektorgraf.config import load_config
from sektorgraf.data.kriz import kriz_araliklari
from sektorgraf.data.kriz_sektor import kriz_ozellikleri, kriz_sektorleri, sektor_maskesi
from sektorgraf.evaluation.yuruyen import katlar, qlike_fit
from yardimci import OUT, qlike

A = importlib.import_module("15_ana_deney")
KOS = OUT / "17_yuruyen"
ILK, VAL_YIL = 1990, 5
KONFIG = [("haftalik", "A"), ("haftalik", "B"), ("2haftalik", "A"), ("2haftalik", "B")]
AGIRLIKLAR = {"temel": (1, 2, 3, 5), "sektor": (2, 3, 5), "qlike": (1, 2, 3, 5), "ozellik": (1,)}
MODELLER = {"temel": ("HAR", "HAR+ortak", "iTransformer"), "sektor": ("HAR", "HAR+ortak", "iTransformer"),
            "qlike": ("HAR+ortak", "iTransformer"), "ozellik": ("HAR+ortak+kriz", "HAR+ortak+kriz(plasebo)")}
N_TOHUM = 3


@lru_cache(maxsize=None)
def veri(siklik, lagset):
    """Bütün katların paylaştığı diziler: 15_ana_deney.hazirla + sektör kriz maskesi + kriz özellikleri."""
    D = A.hazirla("ham", siklik, lagset, "2012")
    iv = kriz_araliklari()
    olaylar = pd.read_csv(load_config()["paths"]["olay_listesi"])
    D["KS"] = sektor_maskesi(D["KID"], D["K"], kriz_sektorleri(iv, olaylar, D["sektorler"]), D["sektorler"])
    D["hedef_tarih"] = D["idx"].to_series().shift(-1)
    D["ok"] = D["R"]["train"] | D["R"]["val"] | D["R"]["test"]
    D["ozellik"] = kriz_ozellikleri(D["anahtar"], iv, pencere=26 if siklik == "haftalik" else 13)[0]
    return D


def agirlik(D, W, sektorel, fit):
    """(T × N) kayıp ağırlığı: w = 1 + (W − 1)·kriz(hedef hafta[, sektör]), fit satırlarında ortalaması 1."""
    K = D["KS"] if sektorel else np.repeat(D["K"][:, None], D["N"], axis=1)
    w = 1.0 + (W - 1.0) * K
    return w / w[fit].mean()


def secim_hatasi(D, kayip, W):
    """Doğrulama ölçütü (T × N kayıptan): W=1 ortalama; W>1 (kriz haftaları + normal haftalar)/2."""
    v, K = D["R"]["val"], D["K"]
    e = kayip.mean(axis=1)
    if W == 1 or not (v & K).any() or not (v & ~K).any():
        return float(e[v].mean())
    return float((e[v & K].mean() + e[v & ~K].mean()) / 2)


# ------------------------------------------------------------------------------------------ doğrusal
def lin(D, model, w, fit, kayip="mse"):
    """Sektör sektör fit. Dönüş: log tahmin f (T × N) ve seviye tahmini sev."""
    Z = A.taban_z(D, "ortak" in model)
    y = D["y"]
    if kayip == "mse":
        f = np.column_stack([A.wols(Z[i], y[:, i], fit, w[:, i]) for i in range(D["N"])])
        return f, np.exp(f + (y - f)[fit].var(axis=0) / 2)
    g = np.column_stack([Z[i] @ qlike_fit(Z[i][fit], y[fit, i], w[fit, i]) for i in range(D["N"])])
    return g - (y - g)[fit].var(axis=0) / 2, np.exp(g)


def lin_ozellik(D, fit, F):
    """HAR+ortak + bütün sektörlerde ortak katsayılı ek sütunlar (Frisch–Waugh)."""
    Z = A.taban_z(D, True)
    y = D["y"]
    XtX, Xty = 0, 0
    for i in range(D["N"]):
        Zf = Z[i][fit]
        Xr = F[fit] - Zf @ np.linalg.lstsq(Zf, F[fit], rcond=None)[0]
        yr = y[fit, i] - Zf @ np.linalg.lstsq(Zf, y[fit, i], rcond=None)[0]
        XtX, Xty = XtX + Xr.T @ Xr, Xty + Xr.T @ yr
    beta = np.linalg.lstsq(XtX, Xty, rcond=1e-10)[0]
    ek = F @ beta
    f = np.column_stack([Z[i] @ np.linalg.lstsq(Z[i][fit], y[fit, i] - ek[fit], rcond=None)[0] + ek for i in range(D["N"])])
    return f, np.exp(f + (y - f)[fit].var(axis=0) / 2)


# ------------------------------------------------------------------------------------------ iTransformer
def nn_kos(D, W, w, fit, taban, ayar, tohum, kayip="mse", epoch=None, max_ep=200, sabir=10, bs=64):
    """15_ana_deney.nn_kos'un (T × N) ağırlıklı ve QLIKE kayıplı hali. taban: (f, sev) HAR+ortak; ağ ona düzeltme ekler."""
    import torch

    sys.path.insert(0, str(A.TR))
    from modeller import ITransformer

    torch.set_num_threads(1)
    torch.manual_seed(tohum)
    rng = np.random.default_rng(tohum)
    L, d, kat = ayar
    N, y = D["N"], D["y"]
    X = torch.tensor(D["X"])
    m = ITransformer(n_tok=X.shape[2], L=L, d=d, katman=kat)
    torch.nn.init.zeros_(m.cikis.weight)
    torch.nn.init.zeros_(m.cikis.bias)
    B = torch.tensor(taban[0] if kayip == "mse" else np.log(taban[1]), dtype=torch.float32)
    yt, wt = torch.tensor(y, dtype=torch.float32), torch.tensor(w, dtype=torch.float32)
    tr = np.where(fit)[0]

    def tahmin():
        m.eval()
        with torch.no_grad():
            g = torch.cat([B[i:i + 512] + m(X[i:i + 512])[:, :N] for i in range(0, len(y), 512)]).numpy()
        m.train()
        g = g.astype(float)
        if kayip == "mse":
            return g, np.exp(g + (y - g)[fit].var(axis=0) / 2)
        return g - (y - g)[fit].var(axis=0) / 2, np.exp(g)

    opt = torch.optim.Adam(m.parameters(), lr=1e-3, weight_decay=1e-4)
    en_iyi, kotu, en_ep, durum = np.inf, 0, 0, None
    for ep in range(epoch if epoch is not None else max_ep):
        perm = tr[rng.permutation(len(tr))]
        for i in range(0, len(perm), bs):
            idx = torch.tensor(perm[i:i + bs])
            e = yt[idx] - (B[idx] + m(X[idx])[:, :N])
            k = e**2 if kayip == "mse" else torch.exp(torch.clamp(e, max=12.0)) - e - 1
            L_ = (k * wt[idx]).sum() / wt[idx].sum()
            opt.zero_grad()
            L_.backward()
            opt.step()
        if epoch is None:
            f, sev = tahmin()
            v = secim_hatasi(D, (y - f) ** 2 if kayip == "mse" else qlike(np.exp(y), sev), W)
            if v < en_iyi - 1e-7:
                en_iyi, kotu, en_ep = v, 0, ep
                durum = {k_: t.clone() for k_, t in m.state_dict().items()}
            else:
                kotu += 1
                if kotu >= sabir:
                    break
    if epoch is None:
        m.load_state_dict(durum)
    f, sev = tahmin()
    return f, sev, en_ep + 1


# ------------------------------------------------------------------------------------------ bir kat
def kat_kos(kosu, siklik, lagset, Y, hizli=False):
    t0 = time.time()
    D = dict(veri(siklik, lagset))
    m = dict(katlar(D["hedef_tarih"], D["ok"], ILK, VAL_YIL))[Y]
    D["R"] = {"train": m["sec"], "val": m["val"], "test": m["test"]}
    sec, tam, val, test = m["sec"], m["tam"], m["val"], m["test"]
    y = D["y"]
    kayip = "qlike" if kosu == "qlike" else "mse"
    sektorel = kosu == "sektor"
    olcu = lambda f, sev: (y - f) ** 2 if kayip == "mse" else qlike(np.exp(y), sev)  # noqa: E731
    dizi, meta = {}, {"W": {}, "val_hata": {}, "epoch": {}}

    def sakla(ad, bolum, f, sev):
        rows = val if bolum == "val" else test
        dizi[f"{ad}__{bolum}_f"] = f[rows].astype(np.float32)
        dizi[f"{ad}__{bolum}_sev"] = sev[rows].astype(np.float32)

    nn_hazir = False
    for model in MODELLER[kosu]:
        if model.startswith("HAR+ortak+kriz"):
            F = D["ozellik"]
            if "plasebo" in model:
                F = np.roll(F, 52 if siklik == "haftalik" else 26, axis=0)
                F[: 52 if siklik == "haftalik" else 26] = 0
            sakla(f"{model}|1", "val", *lin_ozellik(D, sec, F))
            sakla(f"{model}|1", "test", *lin_ozellik(D, tam, F))
            continue
        agir = AGIRLIKLAR[kosu]
        hata, epochs, ayar = {}, {}, None
        if model == "iTransformer":
            if not nn_hazir:
                A.nn_hazirla(D)          # standartlaştırma yalnız ≤ Y−5
                nn_hazir = True
            _, d, kat = json.loads((A.TR / "out" / "secilen_ayarlar.json").read_text())["49sektor_h1"]["iT|M2"]
            ayar = (D["L"], d, kat)
        n_tohum = 1 if hizli else N_TOHUM
        for W in agir:
            w = agirlik(D, W, sektorel, sec)
            if model == "iTransformer":
                taban = lin(D, "HAR+ortak", w, sec, kayip)
                ks = [nn_kos(D, W, w, sec, taban, ayar, s, kayip, max_ep=3 if hizli else 200) for s in range(n_tohum)]
                f, sev = np.mean([k[0] for k in ks], axis=0), np.mean([k[1] for k in ks], axis=0)
                epochs[W] = [k[2] for k in ks]
            else:
                f, sev = lin(D, model, w, sec, kayip)
            hata[W] = secim_hatasi(D, olcu(f, sev), W)
            sakla(f"{model}|{W}", "val", f, sev)
        aday = [W for W in agir if W > 1]
        ws = min(aday, key=hata.get) if aday else 1
        meta["W"][model], meta["val_hata"][model], meta["epoch"][model] = ws, hata, epochs
        for W in sorted({ws} | ({1} if 1 in agir else set())):
            w = agirlik(D, W, sektorel, tam)
            if model == "iTransformer":
                taban = lin(D, "HAR+ortak", w, tam, kayip)
                ks = [nn_kos(D, W, w, tam, taban, ayar, s, kayip, epoch=epochs[W][s]) for s in range(n_tohum)]
                f, sev = np.mean([k[0] for k in ks], axis=0), np.mean([k[1] for k in ks], axis=0)
            else:
                f, sev = lin(D, model, w, tam, kayip)
            sakla(f"{model}|{W}", "test", f, sev)

    hedef = KOS / (kosu + ("_hizli" if hizli else "")) / f"{siklik}_{lagset}"
    hedef.mkdir(parents=True, exist_ok=True)
    ht = D["hedef_tarih"]
    np.savez_compressed(hedef / f"{Y}.npz", **dizi, val_y=y[val].astype(np.float32), test_y=y[test].astype(np.float32),
                        val_kriz=D["K"][val], test_kriz=D["K"][test], test_sektor_kriz=D["KS"][test],
                        test_kid=D["KID"][test].astype(str), test_hedef=ht[test].astype(str).to_numpy())
    meta.update(Y=Y, sure_sn=time.time() - t0, n_sec=int(sec.sum()), n_val=int(val.sum()), n_test=int(test.sum()))
    (hedef / f"{Y}.json").write_text(json.dumps(meta, indent=1, default=float))
    return f"{kosu} {siklik} {lagset} {Y}: {meta['sure_sn']:.0f} sn, W*={meta['W']}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("kosu", choices=list(MODELLER))
    ap.add_argument("--isci", type=int, default=7)
    ap.add_argument("--konfig", nargs="*", help="ör. haftalik:A (varsayılan: dördü)")
    ap.add_argument("--yil", type=int, nargs="*", help="yalnız bu katlar")
    ap.add_argument("--hizli", action="store_true", help="duman testi: 1 tohum, 3 epoch")
    a = ap.parse_args()
    konfig = [tuple(k.split(":")) for k in a.konfig] if a.konfig else KONFIG
    isler = []
    for siklik, lagset in konfig:
        D = veri(siklik, lagset)
        for Y, _ in katlar(D["hedef_tarih"], D["ok"], ILK, VAL_YIL):
            cikti = KOS / (a.kosu + ("_hizli" if a.hizli else "")) / f"{siklik}_{lagset}" / f"{Y}.json"
            if (not a.yil or Y in a.yil) and not cikti.exists():
                isler.append((a.kosu, siklik, lagset, Y, a.hizli))
    print(len(isler), "kat", flush=True)
    t0 = time.time()
    with ProcessPoolExecutor(a.isci) as ex:
        for i, f in enumerate(as_completed([ex.submit(kat_kos, *j) for j in isler]), 1):
            print(f"[{i}/{len(isler)}, {(time.time() - t0) / 60:.1f} dk] {f.result()}", flush=True)


if __name__ == "__main__":
    main()
