"""S1 ve S2: kayıtlı tahminlerin hepsi aynı testlerle yeniden sınanır; uzun HAR kontrolü eklenir.

Girdi: önceki çalışmaların .npz tahminleri (FF3 artıkları, 1985–2026 kurulumu). Hiçbir sinir ağı yeniden eğitilmez.
Çıktı:
  out/1_eski_modeller.csv   her model × panel × ufuk × test parçası: oran ve p (HAR'a ve HAR+ortak'a karşı), q
  out/1_uzun_har.csv        S2: uzun HAR ile transformer karşılaştırması
"""

import importlib.util
import sys

import numpy as np
import pandas as pd

from yardimci import HERE, OUT, bh, dm_p, kriz_etiketi, qlike, test_parcalari

BM = HERE.parent
GRAF = BM / "oynaklik_graf_har_ghar_gnnhar_qlike"
_spec = importlib.util.spec_from_file_location("graf_ortak", GRAF / "ortak.py")
go = importlib.util.module_from_spec(_spec)
sys.path.insert(0, str(GRAF))
_spec.loader.exec_module(go)

KAYNAKLAR = [  # (çalışma, klasör, dosya kalıbı, {ek etiket})
    ("GHAR", GRAF / "out", "ghar_tahmin_{p}_h{h}.npz", [""]),
    ("GNNHAR", GRAF / "out", "gnnhar_tahmin_{p}_h{h}_{e}.npz", ["mse", "qlike"]),
    ("Transformer", BM / "oynaklik_transformer_itransformer_patchtst/out", "tahmin_{p}_h{h}.npz", [""]),
    ("NLP_iT", BM / "nlp_olay/out", "it_tahmin_{p}_h{h}.npz", [""]),
]


def panel_bilgisi(p, h):
    Y = go.PANELS[p]
    R, tg = go.rows(Y, h)
    anahtar = Y.index.to_period("W-FRI").end_time.normalize()
    kriz = kriz_etiketi(anahtar, h)
    return Y, R, np.nan_to_num(tg.to_numpy()), test_parcalari(Y.index, R["test"], kriz)


def eski_modeller():
    sat = []
    for p in ("12grup", "49sektor"):
        for h in (1, 4):
            _, R, y_ref, parcalar = panel_bilgisi(p, h)
            lag = 4 if h == 1 else 8
            taban = {}
            for calisma, klasor, kalip, ekler in KAYNAKLAR:
                for e in ekler:
                    f = klasor / kalip.format(p=p, h=h, e=e)
                    if not f.exists():
                        continue
                    z = np.load(f, allow_pickle=True)
                    y = z["y"]
                    assert np.allclose(y[R["test"]], y_ref[R["test"]], atol=1e-4), f
                    adlar = [k for k in z.files if k != "y" and not k.startswith("rows_")]
                    for on in ("M1", "M2", "mse|M1", "mse|M2", "qlike|M1", "qlike|M2"):
                        if on in adlar and on[-2:] not in taban:
                            taban[on[-2:]] = z[on]
                    for ad in adlar:
                        if ad.split("|")[-1] in ("M1", "M2") or ad.endswith("__plasebo"):
                            continue
                        q = qlike(np.exp(y), z[ad])
                        q1 = qlike(np.exp(y), taban["M1"]) if "M1" in taban else None
                        q2 = qlike(np.exp(y), z["M2"] if "M2" in adlar else taban["M2"])
                        for parca, r in parcalar.items():
                            if r.sum() == 0:
                                continue
                            s = {"calisma": calisma + (f"_{e}" if e else ""), "model": ad, "panel": p, "h": h,
                                 "parca": parca, "hafta": int(r.sum()),
                                 "oran_M2": q[r].mean() / q2[r].mean(), "p_M2": dm_p(q2[r], q[r], lag)}
                            if q1 is not None:
                                s["oran_M1"] = q[r].mean() / q1[r].mean()
                                s["p_M1"] = dm_p(q1[r], q[r], lag)
                            pl = ad + "__plasebo"
                            if pl in z.files:
                                qp = qlike(np.exp(y), z[pl])
                                s["oran_plasebo"] = q[r].mean() / qp[r].mean()
                                s["p_plasebo"] = dm_p(qp[r], q[r], lag)
                            sat.append(s)
    t = pd.DataFrame(sat)
    for par, g in t.groupby("parca"):  # düzeltme ailesi: aynı test parçasındaki bütün modeller
        for k in ("p_M1", "p_M2"):
            t.loc[g.index, k.replace("p_", "q_")] = bh(g[k])
    t.to_csv(OUT / "1_eski_modeller.csv", index=False, float_format="%.5f")
    return t


def uzun_har():
    sat = []
    for p in ("12grup", "49sektor"):
        for h in (1, 4):
            Y, R, y, parcalar = panel_bilgisi(p, h)
            lag = 4 if h == 1 else 8
            com = go.common_feats()
            Yh = [Y.rolling(w).mean().to_numpy() for w in (26, 52)]
            uzun = [np.nan_to_num(np.column_stack([a[:, i], b[:, i]])) for i, (a, b) in
                    enumerate([(Yh[0], Yh[1])] * Y.shape[1])]
            own = go.own_feats(Y)
            tr = R["train"]
            from asama2_ghar import fit_model

            lv = {
                "M2": fit_model([np.column_stack([o, com]) for o in own], y, tr, "mse")[1],
                "M2_uzun": fit_model([np.column_stack([o, u, com]) for o, u in zip(own, uzun)], y, tr, "mse")[1],
                "M2_q": fit_model([np.column_stack([o, com]) for o in own], y, tr, "qlike")[1],
                "M2_uzun_q": fit_model([np.column_stack([o, u, com]) for o, u in zip(own, uzun)], y, tr, "qlike")[1],
            }
            z = np.load(BM / f"oynaklik_transformer_itransformer_patchtst/out/tahmin_{p}_h{h}.npz")
            assert np.allclose(lv["M2"][R["test"]], z["M2"][R["test"]], rtol=1e-3), "M2 yeniden üretilemedi"
            for ad in ("iT__M2", "iT-oz__M2", "PatchTST__M2", "M2", "M2_uzun", "M2_q", "M2_uzun_q"):
                v = z[ad] if ad in z.files and ad != "M2" else lv[ad]
                q = qlike(np.exp(y), v)
                for parca, r in parcalar.items():
                    if r.sum() == 0:
                        continue
                    s = {"panel": p, "h": h, "model": ad, "parca": parca, "hafta": int(r.sum())}
                    for t_ad in ("M2", "M2_uzun", "M2_uzun_q"):
                        qt = qlike(np.exp(y), lv[t_ad])
                        s[f"oran_{t_ad}"] = q[r].mean() / qt[r].mean()
                        s[f"p_{t_ad}"] = dm_p(qt[r], q[r], lag)
                    sat.append(s)
    t = pd.DataFrame(sat)
    t.to_csv(OUT / "1_uzun_har.csv", index=False, float_format="%.5f")
    return t


if __name__ == "__main__":
    pd.set_option("display.width", 220)
    pd.set_option("display.max_rows", 400)
    t = eski_modeller()
    print("satır:", len(t), " model:", t[["calisma", "model"]].drop_duplicates().shape[0])
    g = t[t.parca == "tum"]
    print("test tümü: karşılaştırma sayısı", len(g), "| M2'den iyi ve p<0.05:", ((g.oran_M2 < 1) & (g.p_M2 < .05)).sum(),
          "| q<0.05:", ((g.oran_M2 < 1) & (g.q_M2 < .05)).sum())
    print(g[(g.q_M2 < .05) & (g.oran_M2 < 1)].groupby(["calisma", "model"]).agg(
        n=("oran_M2", "size"), en_iyi=("oran_M2", "min"), ort=("oran_M2", "mean")).round(4).to_string())
    u = uzun_har()
    print("\nUZUN HAR (test tümü)")
    print(u[u.parca == "tum"][["panel", "h", "model", "oran_M2", "p_M2", "oran_M2_uzun", "p_M2_uzun", "oran_M2_uzun_q",
                               "p_M2_uzun_q"]].round(4).to_string(index=False))
