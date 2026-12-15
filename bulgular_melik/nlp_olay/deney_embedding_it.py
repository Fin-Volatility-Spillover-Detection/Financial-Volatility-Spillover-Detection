"""Deney A3: haftalık metin embedding'i iTransformer'a (M2 kurulumu) eklenir (plan 17, aşama 4c–4e).

Temel model: oynaklik_transformer_itransformer_patchtst'teki iT|M2 (M2 tahmininin üstüne düzeltme öğrenir), panel/h
başına o çalışmada doğrulamada seçilen (L, d, katman). Eğitim kuralları egitim.py ile aynı (MSE, erken durdurma
doğrulama QLIKE'ı, 5 tohum ortalaması).
Varyantlar:
  iT            : temel model (karşılaştırma için aynı makinede yeniden eğitilir)
  iT+emb_ortak  : ortak metnin ilk k PCA bileşeni k ek token olarak (iTransformer'ın dış değişken kullanma biçimi;
                  token'lar L haftalık bileşen serisini taşır). Çıkış yalnız sektör token'larından alınır.
  iT+emb_sektor : her sektör token'ına kendi sektör metninin t haftasındaki k bileşeninin doğrusal izdüşümü eklenir
                  (Linear(k → d), sıfırla başlatılır: başlangıçta model temel modelle aynıdır)
  iT+emb_ikisi  : ikisi birlikte
Embedding ayarı K = 4 hafta, k = 4 bileşen sabit (M2 deneyinde doğrulamada en sık seçilen ayar; testten seçilmedi).
PCA yalnız eğitim satırlarından. Plasebo: embedding 52 hafta kaydırılır (5 tohum).

Kullanım (bu klasörden): ../../.venv/bin/python deney_embedding_it.py <panel> <h>   ya da   --birlestir
"""

import importlib
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from torch import nn

from deney_embedding_m2 import embedding_ozellikleri
from deney_olay_bayrak import OUT, dm_t, kriz_haftalari, olay_ozellikleri

KLASOR = Path(__file__).resolve().parent
TR_KLASOR = KLASOR.parent / "oynaklik_transformer_itransformer_patchtst"
GRAF_KLASOR = KLASOR.parent / "oynaklik_graf_har_ghar_gnnhar_qlike"

# İki klasörde de ortak.py var: transformer kodunu kendi ortak.py'siyle yükle, sonra bu klasörünkünü geri koy.
_bizim = sys.modules.pop("ortak")
sys.path[:0] = [str(TR_KLASOR), str(GRAF_KLASOR)]
egitim = importlib.import_module("egitim")
from modeller import ITransformer  # noqa: E402

tr_ortak = sys.modules["ortak"]
sys.modules["ortak"] = _bizim
sys.path[:] = [p for p in sys.path if p not in (str(TR_KLASOR), str(GRAF_KLASOR))]

K_PENCERE, K_BILESEN = 4, 4
TOHUMLAR = range(5)
AYARLAR = json.loads((TR_KLASOR / "out" / "secilen_ayarlar.json").read_text())


class ITMetin(ITransformer):
    """iTransformer + sektör token'larına eklenen metin izdüşümü."""

    def __init__(self, n_tok, L, d, katman, n_sektor, k_metin):
        super().__init__(n_tok=n_tok, L=L, d=d, katman=katman)
        self.n_sektor = n_sektor
        self.metin = nn.Linear(k_metin, d) if k_metin else None
        if self.metin is not None:
            nn.init.zeros_(self.metin.weight)
            nn.init.zeros_(self.metin.bias)

    def forward(self, x, s=None):
        h = self.gom(x.transpose(1, 2))
        if self.metin is not None:
            ek = torch.zeros_like(h)
            ek[:, :self.n_sektor] = self.metin(s)
            h = h + ek
        for b in self.bloklar:
            h, _ = b(h)
        return self.cikis(self.ln(h)).squeeze(-1)


def egit(veri, L, d, katman, tohum, S=None, max_ep=200, sabir=10, bs=64):
    """egitim.egit'in iT|M2 yolu; S: T × N × k sektör metni (yoksa None)."""
    torch.manual_seed(tohum)
    rng = np.random.default_rng(tohum)
    y, R = veri["y"], veri["R"]
    N = y.shape[1]
    cihaz = egitim.CIHAZ
    X = torch.tensor(egitim.pencereler(veri["Zs"], L), dtype=torch.float32, device=cihaz)
    St = None if S is None else torch.tensor(S, dtype=torch.float32, device=cihaz)
    m = ITMetin(veri["Zs"].shape[1], L, d, katman, N, 0 if S is None else S.shape[2]).to(cihaz)
    nn.init.zeros_(m.cikis.weight)
    nn.init.zeros_(m.cikis.bias)
    taban = torch.tensor(veri["M2"]["F"], dtype=torch.float32, device=cihaz)
    yt = torch.tensor(y, dtype=torch.float32, device=cihaz)
    tr = np.where(R["train"])[0]

    def ileri(idx):
        return taban[idx] + m(X[idx], None if St is None else St[idx])[:, :N]

    def hepsi():
        m.eval()
        with torch.no_grad():
            f = torch.cat([ileri(torch.arange(i, min(i + 512, len(y)), device=cihaz))
                           for i in range(0, len(y), 512)]).cpu().numpy()
        m.train()
        return f, np.var((y - f)[R["train"]], axis=0)

    def val_q():
        f, s2 = hepsi()
        v = R["val"]
        return float(tr_ortak.qlike(np.exp(y[v]), np.exp(f[v] + s2 / 2)).mean())

    opt = torch.optim.Adam(m.parameters(), lr=1e-3, weight_decay=1e-4)
    en_iyi, durum, kotu = val_q(), {k: v.clone() for k, v in m.state_dict().items()}, 0
    for _ in range(max_ep):
        perm = tr[rng.permutation(len(tr))]
        for i in range(0, len(perm), bs):
            idx = torch.tensor(perm[i:i + bs], device=cihaz)
            kayip = ((ileri(idx) - yt[idx]) ** 2).mean()
            opt.zero_grad()
            kayip.backward()
            opt.step()
        v = val_q()
        if v < en_iyi - 1e-7:
            en_iyi, kotu = v, 0
            durum = {k: t.clone() for k, t in m.state_dict().items()}
        else:
            kotu += 1
            if kotu >= sabir:
                break
    m.load_state_dict(durum)
    f, s2 = hepsi()
    return np.exp(f + s2 / 2)


def varyant_verisi(veri, O, S, ad):
    """Ortak bileşenler Zs'ye ek sütun (token) olarak; eğitim satırlarıyla ölçeklenir."""
    v = dict(veri)
    tr = veri["R"]["train"]
    if "ortak" in ad or "ikisi" in ad:
        Os = (O - O[tr].mean(0)) / O[tr].std(0)
        v["Zs"] = np.column_stack([veri["Zs"], Os])
    Ss = None
    if "sektor" in ad or "ikisi" in ad:
        St = S[tr].reshape(-1, S.shape[2])
        Ss = (S - St.mean(0)) / St.std(0)
    return v, Ss


def calistir(panel, h):
    t0 = time.time()
    veri = egitim.hazirla(panel, h)
    y, R = veri["y"], veri["R"]
    Y = tr_ortak.PANELS[panel]
    L, d, katman = AYARLAR[f"{panel}_h{h}"]["iT|M2"]
    lag = 4 if h == 1 else 8
    emb = {}
    for kay in (0, 52):
        O, S = embedding_ozellikleri(Y, R["train"], K_PENCERE, K_BILESEN, kaydir=kay)
        emb[kay] = (O, np.stack(S, axis=1))
    sev = {"M2": veri["M2"]["seviye"]}
    for ad in ("iT", "iT+emb_ortak", "iT+emb_sektor", "iT+emb_ikisi"):
        for kay in ((0,) if ad == "iT" else (0, 52)):
            v, Ss = varyant_verisi(veri, *emb[kay], ad)
            isim = ad if kay == 0 else ad + "|plasebo"
            sev[isim] = np.mean([egit(v, L, d, katman, t, S=Ss) for t in TOHUMLAR], axis=0)
            print(f"  [{panel} h={h}] {isim} ({(time.time() - t0) / 60:.1f} dk)", flush=True)
    np.savez_compressed(OUT / f"it_tahmin_{panel}_h{h}.npz", y=y, **{k.replace("|", "__"): s for k, s in sev.items()})

    kriz = kriz_haftalari(Y, h)
    _, S4 = olay_ozellikleri(Y, 4)
    alt = {"val": R["val"], "tum": R["test"], "kriz": R["test"] & kriz, "normal": R["test"] & ~kriz}
    q = {n: tr_ortak.qlike(np.exp(y), s) for n, s in sev.items()}
    res = []
    for n in sev:
        if n.endswith("|plasebo"):
            continue
        for parca, r in alt.items():
            satir = {"panel": panel, "h": h, "model": n, "parca": parca, "hafta": int(r.sum()),
                     "QLIKE": q[n][r].mean(), "oran_M2": q[n][r].mean() / q["M2"][r].mean(),
                     "oran_iT": q[n][r].mean() / q["iT"][r].mean()}
            if n != "M2":
                satir["p_vs_M2"] = tr_ortak.dm(q["M2"][r].mean(1), q[n][r].mean(1), lag)[1]
            if n.startswith("iT+"):
                satir["p_vs_iT"] = tr_ortak.dm(q["iT"][r].mean(1), q[n][r].mean(1), lag)[1]
                pl = q[n + "|plasebo"][r]
                satir["oran_plasebo"] = q[n][r].mean() / pl.mean()
                satir["p_vs_plasebo"] = tr_ortak.dm(pl.mean(1), q[n][r].mean(1), lag)[1]
            res.append(satir)
        hucre = R["test"][:, None] & (S4 > 0)
        if n.startswith("iT+"):
            res.append({"panel": panel, "h": h, "model": n, "parca": "sektor_olay", "hafta": int(hucre.sum()),
                        "QLIKE": q[n][hucre].mean(), "oran_M2": q[n][hucre].mean() / q["M2"][hucre].mean(),
                        "oran_iT": q[n][hucre].mean() / q["iT"][hucre].mean(),
                        "p_vs_iT": dm_t(q["iT"][hucre] - q[n][hucre])[1]})
    t = pd.DataFrame(res)
    t.to_csv(OUT / f"deney_embedding_it_{panel}_h{h}.csv", index=False, float_format="%.5f")
    pd.set_option("display.width", 220)
    print(t.round(4).to_string(index=False))
    print(f"Bitti: {(time.time() - t0) / 60:.1f} dk")


if __name__ == "__main__":
    if "--birlestir" in sys.argv:
        fs = sorted(OUT.glob("deney_embedding_it_*_h*.csv"))
        pd.concat([pd.read_csv(f) for f in fs]).to_csv(OUT / "deney_embedding_it.csv", index=False, float_format="%.5f")
        raise SystemExit
    if "--sure" in sys.argv:  # tek eğitimin süresi
        v = egitim.hazirla("49sektor", 1)
        t0 = time.time()
        egit(v, *AYARLAR["49sektor_h1"]["iT|M2"], 0)
        print(f"tek eğitim: {time.time() - t0:.1f} sn")
        raise SystemExit
    calistir(sys.argv[1], int(sys.argv[2]))
