"""Olay çalışması (Alperen'in v0 olay listesi): bir sektör kaynaklı olaydan sonra hangi sektörler beklenenden fazla oynuyor?

Sürpriz = gerçekleşen log oynaklık − HAR + ortak tahmini (yalnız eğitimde fit, tahmin bir önceki haftaya kadarki
bilgiyle). Aynı haftanın genel hareketi ayrıca çıkarılır: sürpriz, diğer sektörlerin ortalama sürprizine göre
regresyon artığı (katsayılar eğitimden). h=0 olay haftası, h=1 sonraki hafta.

Plasebo: her olay haftası yerine ±2 yıl içinden rastgele bir hafta (20 000 çekiliş); p tek yönlü (daha oynak mı).
q: aynı dönemde 3 kaynak × 2 ufuk × 48 sektör üzerinde Benjamini–Hochberg.
p_genel: "p < 0,05 olan sektör sayısı" plasebo olay kümelerinde ne sıklıkla bu kadar çıkıyor (sektörler bağımlı).

Çıktı: out/7_olay.csv (her çift), out/7_olay_ozet.csv.
"""

import numpy as np
import pandas as pd

from yardimci import BASLA, EGITIM_SON, OUT, REPO, TEST, VAL, bh, kendi, ols, ortak_ozellik, panel, satirlar

KAYNAKLAR = ("Oil", "Banks", "Fin")  # yeterli olayı olan sektörler
# Keşif = eğitim dönemi, tekrar = doğrulama + test (tarihler config'ten; olay haftası ilk yıl dışarıda kalır)
DONEMLER = {"tum": (BASLA, TEST[1]), f"kesif {BASLA[:4]}-{EGITIM_SON[:4]}": (BASLA, EGITIM_SON),
            f"tekrar {VAL[0][:4]}-{TEST[1][:4]}": (VAL[0], TEST[1])}
B = 20000


def surpriz(girdi):
    """T × 49 göreli sürpriz (satır = hafta) ve haftaların Cuma anahtarı."""
    Y, MKT, anahtar = panel(girdi)
    R, y = satirlar(Y, 1, "haftalik")
    own, com = kendi(Y, "haftalik"), ortak_ozellik(Y, MKT, "haftalik")
    F = np.column_stack([ols(np.column_stack([own[i], com]), y[:, i], R["train"])[0] for i in range(Y.shape[1])])
    u = np.full(Y.shape, np.nan)
    u[1:] = Y.to_numpy()[1:] - F[:-1]
    u[:52] = np.nan
    egitim = np.isfinite(u[:, 0]) & (anahtar <= pd.Timestamp(EGITIM_SON))
    r = np.empty_like(u)
    for j in range(u.shape[1]):
        diger = np.delete(u, j, axis=1).mean(axis=1)
        X = np.column_stack([np.ones(len(u)), diger])
        b = np.linalg.lstsq(X[egitim], u[egitim, j], rcond=None)[0]
        r[:, j] = u[:, j] - X @ b
    return pd.DataFrame(r, anahtar, Y.columns)


def olay_haftalari(olaylar, anahtar, bas, son):
    d = olaylar.date_consensus[olaylar.date_consensus.between(bas, son)]
    w = anahtar.searchsorted(d)  # olayın içinde olduğu hafta (ilk Cuma >= tarih)
    return np.unique(w[(w >= 52) & (w < len(anahtar) - 1)])


def test(r, haftalar, h, yasak, rng):
    """Dönüş: gözlenen ortalama (N), tek yönlü p (N), genel p."""
    X = r.to_numpy()
    gozlenen = X[haftalar + h].mean(axis=0)
    cekilis = np.empty((B, len(haftalar)), dtype=int)
    for k, w in enumerate(haftalar):
        aday = np.arange(max(52, w - 104), min(len(r) - 1, w + 105))
        aday = aday[~np.isin(aday, yasak)]
        cekilis[:, k] = rng.choice(aday, B)
    sahte = np.stack([X[cekilis[i] + h].mean(axis=0) for i in range(B)])
    p = (1 + (sahte >= gozlenen).sum(axis=0)) / (B + 1)
    esik = np.quantile(sahte, 0.95, axis=0)
    return gozlenen, p, esik, sahte


if __name__ == "__main__":
    e = pd.read_csv(REPO / "crisis_labels_v0/data/merged/events_merged.csv", parse_dates=["date_consensus"])
    satir, ozet = [], []
    for girdi in ("ham", "ff3"):
        r = surpriz(girdi)
        assert np.isfinite(r.iloc[53:].to_numpy()).all()
        for liste, ev in (("hepsi", e), ("en az 2 model", e[e.n_models >= 2])):
            if liste != "hepsi" and girdi != "ham":
                continue
            rng = np.random.default_rng(0)
            for donem, (bas, son) in DONEMLER.items():
                for kaynak in KAYNAKLAR:
                    olaylar = ev[ev.origin_sector == kaynak]
                    w = olay_haftalari(olaylar, r.index, bas, son)
                    yasak = olay_haftalari(olaylar, r.index, "1971-07-01", "2026-09-30")
                    if len(w) < 4:
                        continue
                    for h in (0, 1):
                        gozlenen, p, esik, sahte = test(r, w, h, yasak, rng)
                        s = r.columns.get_loc(kaynak)
                        diger = np.arange(len(p)) != s
                        sayi = int((p[diger] < 0.05).sum())
                        sahte_sayi = (sahte[:, diger] > esik[diger]).sum(axis=1)
                        ozet.append({"girdi": girdi, "liste": liste, "donem": donem, "kaynak": kaynak, "h": h,
                                     "olay_haftasi": len(w), "kaynak_tepki": gozlenen[s], "kaynak_p": p[s],
                                     "p005_sektor": sayi, "sansla_beklenen": sahte_sayi.mean(),
                                     "p_genel": (1 + (sahte_sayi >= sayi).sum()) / (B + 1)})
                        for j in np.where(diger)[0]:
                            satir.append({"girdi": girdi, "liste": liste, "donem": donem, "kaynak": kaynak, "h": h,
                                          "sektor": r.columns[j], "olay_haftasi": len(w), "tepki": gozlenen[j],
                                          "p": p[j]})
    t = pd.DataFrame(satir)
    t["q"] = t.groupby(["girdi", "liste", "donem"]).p.transform(lambda s: bh(s.to_numpy()))
    o = pd.DataFrame(ozet)
    t.to_csv(OUT / "7_olay.csv", index=False, float_format="%.5f")
    o.to_csv(OUT / "7_olay_ozet.csv", index=False, float_format="%.5f")

    pd.set_option("display.width", 200)
    print(o.round(4).to_string(index=False))
    print("\nq < 0,05:")
    print(t[t.q < 0.05].round(4).to_string(index=False) if (t.q < 0.05).any() else "yok")
    a = t[(t.liste == "hepsi") & (t.p < 0.05)]
    iki = a[a.donem == "kesif 1971-2012"].merge(a[a.donem == "tekrar 2013-2026"], on=["girdi", "kaynak", "h", "sektor"],
                                                suffixes=("_kesif", "_tekrar"))
    print("\nHem keşifte hem tekrarda p < 0,05:")
    print(iki[["girdi", "kaynak", "h", "sektor", "tepki_kesif", "p_kesif", "tepki_tekrar", "p_tekrar"]]
          .round(4).to_string(index=False) if len(iki) else "yok")
