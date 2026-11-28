"""ADS rejimlerine göre oynaklık yayılması: kötü ekonomik dönemlerde yayılma değişiyor mu?

ADS (Aruoba–Diebold–Scotti) modele GİRDİ OLARAK VERİLMEZ (en güncel sürüm geriye dönük düzeltilir → look-ahead).
Sadece haftaları "kötü" / "iyi" diye etiketlemek için kullanılır. Tek istisna (C2): test döneminde rejime göre
çalışan bir tahmin modeli, bu durumda etiket GERÇEK ZAMANLI ADS'den (vintage arşivi, 2008-12+) alınır.

Rejim tanımı (sonuçlara bakmadan sabitlendi):
  ana      : haftalık ortalama ADS <= -1  ("kötü dönem")
  sağlamlık: ADS < 0 ; NBER resesyon haftası (RECBARS)
Haftanın rejimi = yayılmanın BAŞLADIĞI hafta t'nin (VAR'da t → t+1) rejimi.

A. Rejime göre DY toplam yayılma (eğitim 1985–2012; tekrar: 2013–2026), ortak faktör payı; plasebo = rejim
   etiketlerinin zamanda dairesel kaydırılması (aynı sayıda ve aynı kümelenmede sahte "kötü" haftalar).
B. Kötü dönem ikili yayılma tablosunun krizler arası tekrarı (1985–2005 krizleri vs 2006–2026 krizleri).
C. Tahmin: önceki klasördeki modellerin (M2, M4, N2, NG) kötü / iyi haftalardaki başarısı (doğrulama, test);
   C2: yalnızca kötü haftalarda eğitilmiş Lasso-VAR, testte gerçek zamanlı ADS etiketiyle.
D. Kayan pencereli DY (104 hafta): toplam yayılma, ortak faktör payı ve ADS'nin zaman içindeki seyri.
"""

import importlib.util
import json
import time
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
from sklearn.linear_model import Lasso

HERE = Path(__file__).resolve().parent
PREV = HERE.parent / "oynaklik_yayilmasi_neural_granger_var_dy"
ROOT = HERE.parents[1]
OUT = HERE / "out"
OUT.mkdir(exist_ok=True)
_spec = importlib.util.spec_from_file_location("gdy", PREV / "group_dy.py")
gdy = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gdy)
rng = np.random.default_rng(0)
T0 = time.time()
SUMMARY = {}


def log(*a):
    print(*a, flush=True)


S = gdy.S
PANELS = {"12grup": gdy.Y12, "49sektor": gdy.Y49}
Y = gdy.Y12
T = len(Y)

# ------------------------------------------------------------------ ADS → haftalık
ads = pd.read_csv(ROOT / "data/raw/ads_index_gunluk.csv", parse_dates=["Date"], index_col="Date")
wk = ads.index.to_period("W-FRI")
ads_w = ads["ADS_Index"].groupby(wk).mean()
rec_w = ads["RECBARS"].groupby(wk).max()
ads_w.index = ads_w.index.end_time.normalize()
rec_w.index = rec_w.index.end_time.normalize()
fri = Y.index + pd.to_timedelta((4 - Y.index.weekday) % 7, unit="D")  # etiketin haftasının Cuma'sı
A = pd.Series(ads_w.reindex(fri).to_numpy(), index=Y.index, name="ADS")
REC = pd.Series(rec_w.reindex(fri).to_numpy(), index=Y.index)
assert A.notna().all() and REC.notna().all()

rt = pd.read_csv(HERE / "veri" / "ads_gercek_zamanli.csv", parse_dates=["vintage_tarihi", "son_gozlem_tarihi"])
rt = rt.sort_values("vintage_tarihi").set_index("vintage_tarihi")["ADS_son7_ort"]
A_rt = pd.Series(rt.reindex(fri, method="ffill").to_numpy(), index=Y.index)  # o Cuma'ya kadar yayımlanmış son sürüm
A_rt[Y.index < rt.index[0]] = np.nan

REG = {"ana (ADS ≤ −1)": (A <= -1).to_numpy(), "ADS < 0": (A < 0).to_numpy(), "NBER resesyon": (REC == 1).to_numpy()}
MAIN = "ana (ADS ≤ −1)"
tr_w = ((Y.index >= S["train"][0]) & (Y.index <= S["train"][1]))
post_w = Y.index > S["train"][1]
log("Rejim payları (hafta):")
for k, m in REG.items():
    log(f"  {k:16s} tüm {m.mean():5.1%} ({m.sum()} hf) · eğitim {m[tr_w].mean():5.1%} ({m[tr_w].sum()}) · "
        f"2013–2026 {m[post_w].mean():5.1%} ({m[post_w].sum()})")
ok_rt = A_rt.notna().to_numpy()
agree = ((A_rt <= -1).to_numpy() == REG[MAIN])[ok_rt].mean()
log(f"Gerçek zamanlı ADS ile ana etiket uyumu (2008-12+): {agree:.1%}  · gerçek zamanlı kötü hafta: "
    f"{int((A_rt <= -1).sum())}, sonradan kötü hafta: {int(REG[MAIN][ok_rt].sum())}")
SUMMARY["rejim_paylari"] = {k: {"tum": float(m.mean()), "egitim": int(m[tr_w].sum()), "sonrasi": int(m[post_w].sum())}
                            for k, m in REG.items()}
pd.DataFrame({"ADS_haftalik": A, "ADS_gercek_zamanli": A_rt, "NBER": REC,
              **{f"kotu_{k}": v for k, v in REG.items()}}).to_csv(OUT / "haftalik_ads_rejim.csv", float_format="%.4f")


# ------------------------------------------------------------------ A. rejime göre DY
def var1_pairs(X, mask):
    """t ∈ mask için (y_t → y_{t+1}) çiftleriyle VAR(1). DY için katsayı ve kalıntı kovaryansı."""
    t = np.where(mask)[0]
    t = t[t + 1 < len(X)]
    Z = np.column_stack([np.ones(len(t)), X[t]])
    B = np.linalg.lstsq(Z, X[t + 1], rcond=None)[0]
    U = X[t + 1] - Z @ B
    Sig = U.T @ U / (len(t) - Z.shape[1])
    return [B[1:].T], Sig, len(t)


def dy(X, mask):
    Al, Sig, n = var1_pairs(X, mask)
    th = gdy.gfevd(Al, Sig) * 100
    return th, (th.sum() - np.trace(th)) / len(th), n


def pc1_share(Xs, mask):
    C = np.corrcoef(Xs[mask].T)
    ev = np.linalg.eigvalsh(C)
    return ev[-1] / ev.sum()


def regime_stats(X, Xc, bad, window):
    good = window & ~bad
    badw = window & bad
    _, tb, nb = dy(X, badw)
    _, tg, ng = dy(X, good)
    _, tbc, _ = dy(Xc, badw)
    _, tgc, _ = dy(Xc, good)
    return {"n_kotu": nb, "n_iyi": ng, "TCI_std_kotu": tb, "TCI_std_iyi": tg, "TCI_adj_kotu": tbc,
            "TCI_adj_iyi": tgc, "PC1_kotu": pc1_share(X, badw), "PC1_iyi": pc1_share(X, good)}


def shift_in_window(lbl, window, s):
    out = lbl.copy()
    idx = np.where(window)[0]
    out[idx] = np.roll(lbl[idx], s)
    return out


def regime_block(panel, n_plac):
    Yp = PANELS[panel]
    tr_idx = Yp.loc[S["train"][0]:S["train"][1]].index
    Xc = gdy.remove_pc1(Yp, tr_idx)[0].to_numpy()
    X = Yp.to_numpy()
    rows = []
    for reg_name, lbl in REG.items():
        for per, window in (("eğitim 1985–2012", tr_w), ("2013–2026", post_w)):
            if (lbl & window).sum() < 3 * X.shape[1] // 2 + 10:
                log(f"  [{panel}] {reg_name} / {per}: kötü hafta sayısı ({(lbl & window).sum()}) VAR için az, atlandı")
                continue
            st = regime_stats(X, Xc, lbl, window)
            W = window.sum()
            n_p = n_plac if reg_name == MAIN else n_plac // 3
            pl = [regime_stats(X, Xc, shift_in_window(lbl, window, int(s)), window)
                  for s in rng.integers(26, W - 26, size=n_p)]
            row = {"panel": panel, "rejim": reg_name, "donem": per, **st}
            for key in ("TCI_std", "TCI_adj", "PC1"):
                d = st[f"{key}_kotu"] - st[f"{key}_iyi"]
                dp = np.array([p[f"{key}_kotu"] - p[f"{key}_iyi"] for p in pl])
                row[f"{key}_fark"] = d
                row[f"{key}_p"] = ((dp >= d).sum() + 1) / (len(dp) + 1)
            rows.append(row)
            log(f"  [{panel}] {reg_name:16s} {per:16s} kötü {st['n_kotu']:4d} / iyi {st['n_iyi']:4d} hf | "
                f"DY std kötü {st['TCI_std_kotu']:5.1f}% iyi {st['TCI_std_iyi']:5.1f}% (p={row['TCI_std_p']:.3f}) | "
                f"ortak-ayrılmış kötü {st['TCI_adj_kotu']:5.1f}% iyi {st['TCI_adj_iyi']:5.1f}% (p={row['TCI_adj_p']:.3f}) | "
                f"PC1 payı kötü {st['PC1_kotu']:.2f} iyi {st['PC1_iyi']:.2f} (p={row['PC1_p']:.3f})")
    return rows


log("\n[A] Rejime göre DY toplam yayılma (plasebo: rejim etiketleri dairesel kaydırılır; p = kötü−iyi farkı "
    "sahte etiketlerde en az bu kadar büyük çıkma oranı)")
rowsA = regime_block("12grup", 300) + regime_block("49sektor", 120)
tabA = pd.DataFrame(rowsA)
tabA.to_csv(OUT / "A_rejim_dy.csv", index=False, float_format="%.4f")

# ------------------------------------------------------------------ B. kötü dönem ikili tablosunun tekrarı
log("\n[B] Kötü dönem ikili yayılma (ortak faktör ayrılmış DY) krizler arasında tekrar ediyor mu? "
    "(1985–2005 vs 2006–2026)")
whole = np.ones(T, dtype=bool)
early = (Y.index <= "2005-12-31")


def halves_rho(Xc, lbl):
    a = dy(Xc, lbl & early)[0]
    b = dy(Xc, lbl & ~early)[0]
    off = ~np.eye(len(a), dtype=bool)
    return stats.spearmanr(a[off], b[off])[0], a, b


rowsB = []
for panel in ("12grup",):
    Yp = PANELS[panel]
    Xc = gdy.remove_pc1(Yp, Yp.loc[S["train"][0]:S["train"][1]].index)[0].to_numpy()
    lbl = REG[MAIN]
    rho_bad, a, b = halves_rho(Xc, lbl)
    rho_good = halves_rho(Xc, ~lbl)[0]
    pl = []
    for s in rng.integers(26, T - 26, 300):
        sh = shift_in_window(lbl, whole, int(s))
        if min((sh & early).sum(), (sh & ~early).sum()) < 30:  # yarılardan biri VAR için çok küçük → atla
            continue
        pl.append(halves_rho(Xc, sh)[0])
    pl = np.array(pl)
    pl = pl[np.isfinite(pl)]
    p = ((pl >= rho_bad).sum() + 1) / (len(pl) + 1)
    log(f"  [{panel}] geçerli plasebo sayısı: {len(pl)}")
    log(f"  [{panel}] kötü haftalar: 1985–2005 {int((lbl & early).sum())} hf, 2006–2026 {int((lbl & ~early).sum())} hf")
    log(f"  [{panel}] ikili tablo Spearman: kötü dönem {rho_bad:.3f} (plasebo ort {pl.mean():.3f}, p={p:.3f}) · "
        f"iyi dönem {rho_good:.3f}")
    rowsB.append({"panel": panel, "spearman_kotu": rho_bad, "plasebo_ort": pl.mean(), "p": p, "spearman_iyi": rho_good})
    names = list(Yp.columns)
    pd.DataFrame(a, names, names).to_csv(OUT / f"B_dy_adj_kotu_1985_2005_{panel}.csv", float_format="%.3f")
    pd.DataFrame(b, names, names).to_csv(OUT / f"B_dy_adj_kotu_2006_2026_{panel}.csv", float_format="%.3f")
pd.DataFrame(rowsB).to_csv(OUT / "B_kriz_tekrari.csv", index=False, float_format="%.4f")


# ------------------------------------------------------------------ C. tahmin başarısı rejime göre
def load_pred(panel, model, part):
    return pd.read_csv(PREV / "out" / f"ng_{panel}" / f"tahmin_{model}_{part}.csv", index_col=0, parse_dates=True)


log("\n[C] Önceki modellerin kötü / iyi haftalardaki başarısı (R², \"HAR + ortak\" M2'ye göre; rejim = tahminin "
    "yapıldığı hafta)")
rowsC = []
pos = pd.Series(np.arange(T), index=Y.index)
for panel, Yp in PANELS.items():
    for part in ("val", "test"):
        P = {m: load_pred(panel, m, part) for m in ("M2", "M4", "N2", "NG")}
        idx = P["M2"].index
        act = Yp.loc[idx].to_numpy()
        origin = pos.loc[idx].to_numpy() - 1
        for lab_name, lab in (("sonradan ADS", REG[MAIN]), ("gerçek zamanlı ADS", (A_rt <= -1).to_numpy())):
            if lab_name == "gerçek zamanlı ADS" and np.isnan(A_rt.to_numpy()[origin]).any():
                continue
            for reg_name, m in (("kötü", lab[origin]), ("iyi", ~lab[origin])):
                if m.sum() < 5:
                    continue
                e2 = ((P["M2"].to_numpy()[m] - act[m]) ** 2)
                for mod in ("M4", "N2", "NG"):
                    em = ((P[mod].to_numpy()[m] - act[m]) ** 2)
                    r2 = 1 - em.mean() / e2.mean()
                    st, pv = gdy.dm(e2.mean(1), em.mean(1))
                    rowsC.append({"panel": panel, "bolum": part, "etiket": lab_name, "rejim": reg_name,
                                  "hafta": int(m.sum()), "model": mod, "R2_vs_M2": r2, "DM": st, "p": pv})
tabC = pd.DataFrame(rowsC)
tabC.to_csv(OUT / "C_rejim_tahmin.csv", index=False, float_format="%.5f")
for (panel, part, lab), g in tabC.groupby(["panel", "bolum", "etiket"], sort=False):
    s = "  ".join(f"{r.rejim}({r.hafta}hf) {r.model} {r.R2_vs_M2 * 100:+.2f}% p={r.p:.2f}" for r in g.itertuples())
    log(f"  [{panel}/{part}/{lab}] {s}")

# C2: yalnızca kötü haftalarda eğitilmiş Lasso-VAR (testte gerçek zamanlı etiket)
log("\n[C2] Kötü haftalara özel Lasso-VAR: eğitimdeki kötü haftalarda fit, testte gerçek zamanlı ADS ≤ −1 olan "
    "haftalarda uygulanır (diğer haftalar M2)")
rowsC2 = []
for panel, Yp in PANELS.items():
    N = Yp.shape[1]
    Yh, Ch, Mh = gdy.har(Yp), gdy.har(gdy.COMMON), gdy.har(gdy.MKT)
    tgt = Yp.shift(-1).to_numpy()
    dt = Yp.index.to_series().shift(-1)
    okr = Yh[2].notna().all(axis=1) & Yp.shift(-1).notna().all(axis=1)
    rows_ = lambda a, b: (okr & (dt >= a) & (dt <= b)).to_numpy()
    trr, ter = rows_(*S["train"]), rows_(*S["test"])
    y0 = np.nan_to_num(tgt)
    common = np.nan_to_num(np.column_stack([h.to_numpy() for h in Ch + Mh]))
    P2 = np.zeros((T, N))
    for k in range(N):
        X1 = np.column_stack([np.ones(T), np.nan_to_num(np.column_stack([h.iloc[:, k] for h in Yh])), common])
        P2[:, k] = X1 @ np.linalg.lstsq(X1[trr], y0[trr, k], rcond=None)[0]
    lag1, lag4 = np.nan_to_num(Yh[0].to_numpy()), np.nan_to_num(Yh[1].to_numpy())
    alpha = json.load(open(PREV / "out" / f"ng_{panel}" / "ozet.json"))["secilen"]["M4_alpha"]
    bad_tr = trr & REG[MAIN]
    bad_rt = (A_rt <= -1).to_numpy()
    preds = {}
    for name, fit in (("M4 (bütün haftalar)", trr), ("M4-kötü (kötü haftalar)", bad_tr)):
        P = P2.copy()
        r = y0 - P2
        for k in range(N):
            o = [j for j in range(N) if j != k]
            X = np.column_stack([lag1[:, o], lag4[:, o]])
            mu, sd = X[fit].mean(0), X[fit].std(0) + 1e-12
            mdl = Lasso(alpha=alpha, max_iter=20000).fit((X[fit] - mu) / sd, r[fit, k])
            P[:, k] += mdl.predict((X - mu) / sd)
        preds[name] = P
    Pcond = np.where(bad_rt[:, None], preds["M4-kötü (kötü haftalar)"], P2)
    for reg_name, m in (("kötü (gerçek zamanlı)", ter & bad_rt), ("bütün test", ter)):
        e2 = (P2[m] - tgt[m]) ** 2
        for name, P in (("M4 (bütün haftalar)", preds["M4 (bütün haftalar)"]), ("M4-kötü, rejime göre", Pcond)):
            em = (P[m] - tgt[m]) ** 2
            st, pv = gdy.dm(e2.mean(1), em.mean(1))
            rowsC2.append({"panel": panel, "test_haftalari": reg_name, "hafta": int(m.sum()), "model": name,
                           "egitim_kotu_hafta": int(bad_tr.sum()), "R2_vs_M2": 1 - em.mean() / e2.mean(), "DM": st,
                           "p": pv})
            log(f"  [{panel}] {reg_name:22s} ({int(m.sum()):3d} hf) {name:22s} R² vs M2 "
                f"{(1 - em.mean() / e2.mean()) * 100:+.2f}%  DM={st:5.2f} p={pv:.3f}  "
                f"(eğitimde {int(bad_tr.sum())} kötü hafta)")
pd.DataFrame(rowsC2).to_csv(OUT / "C2_kotu_donem_lasso_var.csv", index=False, float_format="%.5f")

# ------------------------------------------------------------------ D. kayan pencereli DY
log("\n[D] Kayan pencereli DY (12 grup, 104 hafta, 4 haftada bir)")
X = Y.to_numpy()
recs = []
for e in range(104, T + 1, 4):
    Xw = X[e - 104:e]
    Al, Sig = gdy.var_ols(Xw, 1)
    th = gdy.gfevd(Al, Sig)
    Z = (Xw - Xw.mean(0)) / Xw.std(0)
    _, sv, Vt = np.linalg.svd(Z, full_matrices=False)
    f = Z @ Vt[0]
    R = Z - np.outer(f, Vt[0])
    Alc, Sigc = gdy.var_ols(R, 1)
    thc = gdy.gfevd(Alc, Sigc)
    recs.append({"Date": Y.index[e - 1], "TCI_std": (th.sum() - np.trace(th)) / len(th) * 100,
                 "TCI_adj": (thc.sum() - np.trace(thc)) / len(thc) * 100,
                 "PC1_payi": sv[0] ** 2 / (sv ** 2).sum(), "ADS_ort": A.iloc[e - 104:e].mean(),
                 "kotu_hafta_payi": REG[MAIN][e - 104:e].mean()})
D = pd.DataFrame(recs).set_index("Date")
D.to_csv(OUT / "D_kayan_dy.csv", float_format="%.4f")
for c in ("TCI_std", "TCI_adj", "PC1_payi"):
    log(f"  korelasyon({c}, pencerenin ortalama ADS'si) = {D[c].corr(D['ADS_ort']):+.3f}   "
        f"(pencereler örtüştüğü için anlamlılık testi yapılmadı)")
top = D["TCI_std"].nlargest(5)
log("  standart DY'nin en yüksek olduğu pencere sonları: " + ", ".join(f"{d.date()} ({v:.0f}%)" for d, v in top.items()))
SUMMARY["sure_dk"] = (time.time() - T0) / 60
json.dump(SUMMARY, open(OUT / "ozet.json", "w"), indent=2, ensure_ascii=False)
log(f"\nBitti: {(time.time() - T0) / 60:.1f} dk · çıktılar {OUT}")
