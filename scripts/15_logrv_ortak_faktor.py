"""Adım 15 (deneme): ortak piyasa oynaklığından arındırılmış log RV'de sektörler arası ağ var mı?

Mevcut kod DEĞİŞMEZ. Test dönemi KULLANILMAZ (eğitim 1985–2012, doğrulama 2013–2018).

1) Arındırma: her sektör i için, eğitim döneminde
       lrv[i, t] = a_i + b_i · m₋ᵢ[t] + u[i, t]
   m₋ᵢ[t] = diğer 48 sektörün o haftaki ortalama log RV'si (i kendisi dahil değil).
   u[i, t] = sektöre özgü oynaklık (a_i, b_i sadece eğitimden; bütün dönemlere aynı katsayılar uygulanır).
2) Kontrol: sektörler arası korelasyon (önce / sonra) ve kalıcılık (1. gecikme otokorelasyonu).
3) Basit modellerle sınama (hedef u[i, t+1], her sektör ayrı regresyon):
       A  = HAR: u_i'nin 1, 4, 13 haftalık ortalamaları
       A+ = A + geçen haftanın piyasa ortalaması (ham log RV)
       B  = A+ + diğer 48 sektörün geçen haftaki u'su (ridge; ceza sadece bu 48 terimde)
   Ridge λ eğitim İÇİNDE seçilir: 1985–2007'de kestir, 2008–2012'de değerlendir; sonra bütün eğitimle yeniden kestir.

Karar kuralı (sonuçlara bakmadan önce belirlendi):
   OLUMLU  ⇔  doğrulamada B, A+'yı DM testiyle anlamlı geçer (tek yönlü p < 0,05)
              VE B sektörlerin en az yarısında (≥ 25/49) A+'dan daha düşük MSE verir.
   Olumluysa adım 4 (LSTM'ler bu seride) yapılır.

Çıktılar: results/logrv_faktor/
  logrv_faktorsuz_haftalik.csv   u[i, t] (adım 4 için girdi)
  faktor_katsayilari.csv         a_i, b_i, eğitim R²'si
  kontrol.json, sinama.csv, sinama_sektor.csv, ozet.json
  figures/                       korelasyon dağılımı, sektör bazında iyileşme
Çalıştırma: python scripts/15_logrv_ortak_faktor.py
"""

import os
import sys
from pathlib import Path

ROOT_ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_ / "src"))
os.environ.setdefault("SEKTORGRAF_RESULTS", str(ROOT_ / "results" / "logrv_faktor"))

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from sektorgraf.config import load_config  # noqa: E402
from sektorgraf.data.splits import load_processed  # noqa: E402
from sektorgraf.dl import metrics, plots  # noqa: E402
from sektorgraf.dl.tracking import RESULTS, write_json  # noqa: E402
from sektorgraf.dl.windows import assign_parts  # noqa: E402

FREQ = "haftalik"
INNER = ("1985-01-01", "2007-12-31", "2008-01-01", "2012-12-31")   # λ seçimi: eğitim içi bölme
LAMBDAS = [1, 10, 100, 1_000, 10_000, 100_000]
P_MAX, MIN_SECTORS = 0.05, 25


def load_logrv(cfg) -> pd.DataFrame:
    rv = load_processed(cfg, f"oynaklik_rv_ff3_{FREQ}_1985.csv")
    n = rv.pop("n_gun")
    return np.log(rv.mul(5 / n, axis=0).clip(lower=1e-4))


# ---------- 1) arındırma ----------
def remove_common(lrv: pd.DataFrame, train_mask: np.ndarray):
    N = lrv.shape[1]
    total = lrv.sum(axis=1)
    u, rows = {}, {}
    for c in lrv:
        m = (total - lrv[c]) / (N - 1)                       # diğer 48 sektörün ortalaması
        x, y = m[train_mask].to_numpy(), lrv[c][train_mask].to_numpy()
        b, a = np.polyfit(x, y, 1)
        resid_tr = y - (a + b * x)
        rows[c] = {"a": a, "b": b, "egitim_r2": 1 - resid_tr.var() / y.var()}
        u[c] = lrv[c] - (a + b * m)
    return pd.DataFrame(u), pd.DataFrame.from_dict(rows, orient="index")


# ---------- 2) kontrol ----------
def _offdiag_corr(df):
    C = df.corr().to_numpy()
    return C[~np.eye(len(C), dtype=bool)]


def checks(lrv, u, tr):
    before, after = _offdiag_corr(lrv[tr]), _offdiag_corr(u[tr])
    ac = lambda df: float(np.mean([df[c].autocorr(1) for c in df]))
    return {"korelasyon_once_ort": float(before.mean()), "korelasyon_sonra_ort": float(after.mean()),
            "korelasyon_sonra_mutlak_ort": float(np.abs(after).mean()),
            "otokorelasyon_once": ac(lrv[tr]), "otokorelasyon_sonra": ac(u[tr])}, before, after


# ---------- 3) sınama ----------
def design(u: pd.DataFrame, mkt_lag: pd.Series, c: str, kind: str) -> pd.DataFrame:
    own = [u[c].shift(1), u[c].shift(1).rolling(4).mean(), u[c].shift(1).rolling(13).mean()]
    if kind == "A":
        cols = own
    elif kind == "A+":
        cols = own + [mkt_lag]
    else:  # B
        cols = own + [mkt_lag, u.drop(columns=c).shift(1)]
    X = pd.concat(cols, axis=1)
    X.columns = [f"x{k}" for k in range(X.shape[1])]
    return X


def ridge_fit_predict(Xa, ya, Xb, n_free, lam):
    mu, sd = Xa.mean(0), Xa.std(0)
    sd[sd == 0] = 1
    Za, Zb = np.c_[np.ones(len(Xa)), (Xa - mu) / sd], np.c_[np.ones(len(Xb)), (Xb - mu) / sd]
    pen = np.zeros(Za.shape[1])
    pen[1 + n_free:] = lam                                    # sadece diğer sektör terimleri cezalı
    w = np.linalg.solve(Za.T @ Za + np.diag(pen), Za.T @ ya)
    return Zb @ w


def forecast(u, mkt_lag, kind, fit_rng, eval_rng, lam=0.0) -> pd.DataFrame:
    out = {}
    for c in u:
        X = design(u, mkt_lag, c, kind)
        d = pd.concat([u[c].rename("y"), X], axis=1).dropna()
        a, b = d.loc[fit_rng[0]:fit_rng[1]], d.loc[eval_rng[0]:eval_rng[1]]
        n_free = 3 + (kind != "A")
        out[c] = ridge_fit_predict(a.iloc[:, 1:].to_numpy(), a["y"].to_numpy(), b.iloc[:, 1:].to_numpy(),
                                   n_free, lam)
        idx = b.index
    return pd.DataFrame(out, index=idx)


def choose_lambda(u, mkt_lag):
    fit, ev = INNER[:2], INNER[2:]
    y = u.loc[ev[0]:ev[1]]
    scores = {}
    for lam in LAMBDAS:
        p = forecast(u, mkt_lag, "B", fit, ev, lam)
        scores[lam] = float(((y.loc[p.index] - p) ** 2).to_numpy().mean())
    return min(scores, key=scores.get), scores


def main():
    cfg = load_config()
    lrv = load_logrv(cfg)
    part = assign_parts(lrv.index, cfg)
    tr = part == "train"
    train_rng, val_rng = cfg["split"]["train"], cfg["split"]["val"]
    RESULTS.mkdir(parents=True, exist_ok=True)

    # 1) arındırma
    u, coef = remove_common(lrv, tr)
    u.rename_axis("Date").to_csv(RESULTS / "logrv_faktorsuz_haftalik.csv", float_format="%.6f")
    coef.rename_axis("sektor").to_csv(RESULTS / "faktor_katsayilari.csv", float_format="%.6g")

    # 2) kontrol
    chk, before, after = checks(lrv, u, tr)
    chk["piyasa_aciklama_r2_ort"] = float(coef["egitim_r2"].mean())
    write_json(RESULTS / "kontrol.json", chk)

    # 3) sınama
    mkt_lag = (lrv - lrv[tr].mean()).mean(axis=1).shift(1)
    lam, lam_scores = choose_lambda(u, mkt_lag)
    preds = {"A": forecast(u, mkt_lag, "A", train_rng, val_rng),
             "A+": forecast(u, mkt_lag, "A+", train_rng, val_rng),
             "B": forecast(u, mkt_lag, "B", train_rng, val_rng, lam)}
    idx = preds["A"].index.intersection(preds["A+"].index).intersection(preds["B"].index)
    y = u.loc[idx]
    yc = y - u[tr].mean()                                      # R²: eğitim ortalamasına göre
    err = {k: (y - p.loc[idx]).to_numpy() for k, p in preds.items()}
    ref = err["A+"]
    rows = {}
    for k, e in err.items():
        row = {"r2_egitim_ort": float(1 - (e ** 2).sum() / (yc.to_numpy() ** 2).sum()),
               "rmse": float(np.sqrt((e ** 2).mean()))}
        if k != "A+":
            row["mse_degisim_A+_gore"] = float((e ** 2).sum() / (ref ** 2).sum() - 1)
            row["dm_p_A+_dan_iyi"] = metrics.diebold_mariano(ref, e)["p_b_better"]
            row["A+_dan_iyi_sektor"] = int(((e ** 2).mean(0) < (ref ** 2).mean(0)).sum())
        rows[k] = row
    table = pd.DataFrame.from_dict(rows, orient="index")
    table.index = ["A: HAR (kendi geçmişi)", "A+: HAR + piyasa (geçen hafta)", "B: A+ + diğer 48 sektör"]
    table.to_csv(RESULTS / "sinama.csv", float_format="%.6g")
    per_sector = pd.DataFrame({"mse_A+": (ref ** 2).mean(0), "mse_B": (err["B"] ** 2).mean(0)}, index=u.columns)
    per_sector["degisim"] = per_sector["mse_B"] / per_sector["mse_A+"] - 1
    per_sector.rename_axis("sektor").to_csv(RESULTS / "sinama_sektor.csv", float_format="%.6g")

    b = rows["B"]
    positive = bool(b["dm_p_A+_dan_iyi"] < P_MAX and b["A+_dan_iyi_sektor"] >= MIN_SECTORS)
    write_json(RESULTS / "ozet.json", {
        "kontrol": chk, "ridge_lambda": lam, "ridge_lambda_ic_dogrulama_mse": lam_scores,
        "sinama": table.reset_index(names="model").to_dict(orient="records"),
        "karar_kurali": f"B, A+'yı DM p < {P_MAX} ile geçer VE ≥ {MIN_SECTORS}/49 sektörde daha iyi",
        "sonuc_olumlu": positive, "donem": "doğrulama 2013–2018 (test kullanılmadı)"})

    # grafikler
    fig, ax = plt.subplots(figsize=(8, 3.8))
    bins = np.linspace(-0.4, 1, 57)
    ax.hist(before, bins=bins, alpha=0.6, label=f"ham log RV (ort. {before.mean():.2f})")
    ax.hist(after, bins=bins, alpha=0.6, label=f"piyasadan arındırılmış (ort. {after.mean():.2f})")
    ax.set_xlabel("sektör çifti korelasyonu (eğitim 1985–2012)")
    ax.set_ylabel("çift sayısı")
    ax.legend(frameon=False)
    ax.set_title("Ortak piyasa oynaklığı çıkarılınca sektörler arası korelasyon", loc="left")
    fig.tight_layout()
    plots.save(fig, "korelasyon_once_sonra")
    d = per_sector["degisim"].sort_values()
    fig, ax = plt.subplots(figsize=(8, 9))
    ax.barh(range(len(d)), d * 100, color=[plots.SERIES[0] if v < 0 else plots.NEUTRAL for v in d])
    ax.set_yticks(range(len(d)))
    ax.set_yticklabels(d.index, fontsize=7)
    ax.axvline(0, color=plots.INK, linewidth=1)
    ax.set_xlabel("MSE değişimi (%), B'ye karşı A+  (negatif = diğer sektörler tahmini iyileştiriyor)")
    ax.set_title(f"Diğer 48 sektörün katkısı, doğrulama 2013–2018 ({(d < 0).sum()}/49 sektör iyileşti)", loc="left")
    fig.tight_layout()
    plots.save(fig, "sektor_katkisi")

    print(f"Çıktı: {RESULTS}")
    print("Kontrol:", {k: round(v, 3) for k, v in chk.items()})
    print(f"Ridge λ (eğitim içi seçim): {lam}   iç doğrulama MSE: { {k: round(v, 4) for k, v in lam_scores.items()} }")
    with pd.option_context("display.width", 200, "display.float_format", "{:.4f}".format):
        print(table)
    print("SONUÇ:", "OLUMLU → adım 4" if positive else "OLUMSUZ → ortak faktörün ötesinde ağ yok")


if __name__ == "__main__":
    main()
