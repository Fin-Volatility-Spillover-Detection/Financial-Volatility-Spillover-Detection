"""Etki analizi, model seçimi ve tek seferlik test değerlendirmesi (betik 11 ve 12 bunları çağırır)."""

from pathlib import Path

import numpy as np
import pandas as pd

from sektorgraf.config import ROOT, load_config
from sektorgraf.dl import interpret, metrics, plots
from sektorgraf.dl.experiment import final_dir, load_final_models, load_lstm_config
from sektorgraf.dl.models import TITLES
from sektorgraf.dl.tracking import RESULTS, read_json, write_json
from sektorgraf.dl.train import predict

CANDIDATES = ("clstm", "imv", "gvar", "plain")       # etki matrisi adayları
REFERENCES = ("own", "shared")                      # sadece kendi geçmişi: tahmin referansı, etki matrisi yok
# Ekip sözleşmesi (docs/is_bolumu.md §1.3): results/haftalik/predictions/<model>_{val,test}.csv, params/<model>.json
CONTRACT = RESULTS.parent / "haftalik"
PRED_DIR = CONTRACT / "predictions"
PARAMS_DIR = CONTRACT / "params"
TEST_LOCK = RESULTS / "test_lock.json"


def _frame(M, sectors):
    return pd.DataFrame(M, index=pd.Index(sectors, name="etkilenen_i"), columns=pd.Index(sectors, name="etkileyen_j"))


def compute_influence(model: str, source: str = "real", part: str = "val", freq: str = "haftalik",
                      with_ig: bool = False, make_plots: bool = True) -> dict:
    lcfg = load_lstm_config()
    icfg = lcfg["interpret"]
    stage = "final" if source == "real" else "synthetic"
    models, data, hp = load_final_models(model, source, freq, stage)
    P = data.parts[part]
    sectors = data.sectors
    out = final_dir(model, source, freq) / f"etki_{part}"
    out.mkdir(parents=True, exist_ok=True)

    Ep, Em, per = interpret.girf_ensemble(models, P.X, icfg["shock"])
    effect, asym, mag = (Ep - Em) / 2, Ep + Em, (np.abs(Ep) + np.abs(Em)) / 2
    per_mag = [(np.abs(a) + np.abs(b)) / 2 for a, b in per]
    per_eff = [(a - b) / 2 for a, b in per]
    stab = interpret.stability(per_mag, icfg["top_share"])
    nat, nat_per = interpret.native(models, P.X)
    exact = model == "clstm"
    share = interpret.selection_share(nat_per if exact else per_mag, icfg["top_share"], exact_zero=exact)
    stable = share >= icfg["stable_share"]
    abl = interpret.ablation(models, P.X, P.y)
    conn = interpret.connectedness(mag, sectors)
    scale = data.scale

    files = {"girf_arti": Ep, "girf_eksi": Em, "etki": effect, "asimetri": asym, "buyukluk": mag,
             "etki_yuzde": effect * scale[:, None], "ablasyon": abl, "secilme_orani": share}
    if nat is not None:
        files["native"] = nat
    summary = {"model": model, "veri": source, "bolum": part, "ayarlar": hp, "n_tohum": len(models),
               "kararlilik": stab, "kararli_kenar": int(stable.sum()),
               "birimler": "etki/asimetri/buyukluk: σ_i cinsinden, ±1σ_j şok; etki_yuzde: yüzde puan, 1σ_j şok"}
    if exact:
        summary["kararlilik_native"] = interpret.stability(nat_per, icfg["top_share"])

    if source == "real":
        cfg = load_config()
        reg = interpret.regime_masks(cfg, P.dates, data.parts["train"].dates, icfg["regime_quantile"])
        summary["rejim"] = {"esik_log_rv": reg["esik"], "sakin_n": int(reg["sakin"].sum()),
                            "stresli_n": int(reg["stresli"].sum())}
        for r in ("sakin", "stresli"):
            if reg[r].sum() >= 10:
                a, b, _ = interpret.girf_ensemble(models, P.X[reg[r]], icfg["shock"])
                files[f"rejim_{r}_etki"] = (a - b) / 2
    else:
        from sektorgraf.dl.synthetic import load_or_make
        _, truth = load_or_make(load_config(), lcfg["synthetic"])
        summary["sentetik"] = interpret.synthetic_recovery(Ep, Em, truth)
        files["gercek_katsayi"] = truth["coef"]

    if with_ig:
        files["integrated_gradients"] = interpret.integrated_gradients(models, P.X)

    for k, M in files.items():
        _frame(M, sectors).to_csv(out / f"{k}.csv", float_format="%.6g")
    conn.to_csv(out / "connectedness.csv", float_format="%.6g")
    write_json(out / "ozet.json", summary)

    if make_plots:
        _influence_plots(model, source, part, files, conn, stable, summary, sectors)
    return summary


def _influence_plots(model, source, part, F, conn, stable, summary, sectors):
    t = TITLES[model]
    sub = f"{model}" + ("" if source == "real" else f"_{source}")
    per = {"val": "doğrulama 2013–2018", "test": "test 2019–2026"}[part]
    plots.plot_heatmap(F["etki"], sectors, f"{t}: sektörler arası etki ({per})", f"etki_{part}",
                       "Satır: etkilenen i (t+1), sütun: etkileyen j (t). ±1σ_j şoka i'nin ortalama tepkisi (σ_i). "
                       "Mavi = pozitif, kırmızı = negatif", cbar_label="etki (σ_i / σ_j)", sub=sub)
    plots.plot_heatmap(F["asimetri"], sectors, f"{t}: artış/düşüş asimetrisi ({per})", f"asimetri_{part}",
                       "E⁺ + E⁻: 0 = simetrik. Doğrusal bir modelde (VAR) her hücre 0 olur",
                       cbar_label="E⁺ + E⁻ (σ_i)", sub=sub)
    plots.plot_heatmap(F["ablasyon"] * 100, sectors, f"{t}: tahmine katkı ({per})", f"ablasyon_{part}",
                       "j'nin girdisi silinince i'nin MSE'sindeki göreli artış (%). Pozitif = j, i'yi tahmine yardım ediyor",
                       cbar_label="ΔMSE / MSE (%)", sub=sub)
    if "native" in F:
        plots.plot_heatmap(F["native"], sectors, f"{t}: modele özgü ölçü ({per})", f"native_{part}",
                           diverging=(model == "gvar"), cbar_label="", sub=sub)
    if source == "real":
        plots.plot_network(F["etki"], sectors, f"{t}: en güçlü kararlı etkiler ({per})", f"ag_{part}",
                           keep=stable if stable.any() else None, sub=sub)
        plots.plot_connectedness(conn, f"{t}: verilen / alınan etki ({per})", f"to_from_net_{part}", sub=sub)
        for r in ("sakin", "stresli"):
            if f"rejim_{r}_etki" in F and "rejim_sakin_etki" in F and "rejim_stresli_etki" in F:
                plots.plot_side_by_side(F["rejim_sakin_etki"], F["rejim_stresli_etki"], sectors,
                                        "sakin haftalar", "stresli haftalar (yüksek oynaklık)",
                                        f"{t}: rejime göre etki ({per})", f"rejim_{part}", sub=sub,
                                        cbar_label="etki (σ_i / σ_j)")
                break
    else:
        plots.plot_side_by_side(F["gercek_katsayi"], F["etki"], sectors, "gerçek ağ (bilinen katsayılar)",
                                f"modelin bulduğu etki (AUROC {summary['sentetik']['kenar_auroc']:.2f})",
                                f"{t}: sentetik veride ağı geri bulma (her panel kendi ölçeğinde)", "sentetik_ag",
                                sub=sub, cbar_label="katsayı / etki", shared=False)


# ---------- seçim ----------
MIN_SYNTHETIC_AUROC = 0.7
# Ön koşuldaki "sadece kendi geçmişi" referansı: M5 (paylaşımlı LSTM). Önceden LSTM-own'du; LSTM-own eğitilmediği
# için kullanıcı kararıyla M5'e çevrildi (29 Kasım 2026, test görülmeden).
SELECTION_REFERENCE = "shared"   # ağ bulamayan (ör. hep ~0 tahmin eden) bir modelin etki matrisine güvenilmez


def _val_truth():
    cfg = load_config()
    from sektorgraf.dl.windows import load_residuals
    df = load_residuals(cfg)
    lo, hi = cfg["split"]["val"]
    return df.loc[lo:hi]


def _val_dm(model: str, y: pd.DataFrame, own_pred: pd.DataFrame | None) -> dict:
    f = final_dir(model) / "final_val_predictions.csv"
    p = pd.read_csv(f, index_col="Date", parse_dates=True).reindex(y.index)[y.columns]
    out = {"dogrulama_dm_zero_p": metrics.diebold_mariano(y.to_numpy(), (y - p).to_numpy())["p_b_better"]}
    if own_pred is not None and model != "own":
        out["dogrulama_dm_own_p"] = metrics.diebold_mariano((y - own_pred).to_numpy(), (y - p).to_numpy())["p_b_better"]
    return out


def selection_table() -> pd.DataFrame:
    rows = {}
    ref = final_dir(SELECTION_REFERENCE) / "final_summary.json"
    ref_r2 = read_json(ref)["topluluk_dogrulama"]["r2_oos"] if ref.exists() else np.nan
    y = _val_truth()
    own_f = final_dir("own") / "final_val_predictions.csv"
    own_pred = (pd.read_csv(own_f, index_col="Date", parse_dates=True).reindex(y.index)[y.columns]
                if own_f.exists() else None)
    for m in CANDIDATES + REFERENCES:
        f = final_dir(m) / "final_summary.json"
        if not f.exists():
            continue
        s = read_json(f)
        row = {"model": TITLES[m], "dogrulama_r2_oos": s["topluluk_dogrulama"]["r2_oos"],
               "dogrulama_yon_isabeti": s["topluluk_dogrulama"]["yon_isabeti"],
               "dogrulama_rmse": s["topluluk_dogrulama"]["rmse"], **_val_dm(m, y, own_pred)}
        e = final_dir(m) / "etki_val" / "ozet.json"
        if e.exists() and m in CANDIDATES:
            ev = read_json(e)
            row["kararlilik_spearman"] = ev["kararlilik"]["spearman"]
            row["kararlilik_jaccard"] = ev["kararlilik"]["jaccard_top"]
            row["kararli_kenar"] = ev["kararli_kenar"]
            abl = pd.read_csv(final_dir(m) / "etki_val" / "ablasyon.csv", index_col=0).to_numpy()
            row["katki_saglayan_kenar"] = float((abl[~np.eye(len(abl), dtype=bool)] > 0).mean())
        sy = final_dir(m, "synthetic") / "etki_val" / "ozet.json"
        if sy.exists() and m in CANDIDATES:
            sv = read_json(sy)["sentetik"]
            row.update({f"sentetik_{k}": v for k, v in sv.items() if not k.endswith("kenar")})
        sys_ = final_dir(m, "synthetic") / "synthetic_summary.json"
        if sys_.exists():
            row["sentetik_r2_oos"] = read_json(sys_)["topluluk_dogrulama"]["r2_oos"]
        if m in CANDIDATES:
            row["zero_gecti"] = bool(row["dogrulama_r2_oos"] > 0)
            row["referans_gecti"] = bool(row["dogrulama_r2_oos"] > ref_r2)
            row["ag_buluyor"] = bool(row.get("sentetik_kenar_auroc", 0) >= MIN_SYNTHETIC_AUROC)
            row["uygun"] = bool(row["zero_gecti"] and row["referans_gecti"] and row["ag_buluyor"])
            row["guvenilirlik_puani"] = 0.5 * row.get("kararlilik_spearman", np.nan) + \
                0.5 * row.get("sentetik_kenar_auroc", np.nan)
        rows[m] = row
    return pd.DataFrame.from_dict(rows, orient="index")


RULE = ("uygun = doğrulama R²_oos > 0 (Zero'yu geçer) VE > M5 paylaşımlı LSTM VE sentetik veride kenar AUROC ≥ 0,7 "
        "(bilinen ağı bulabiliyor); uygunlar arasında puan = 0,5·kararlılık (tohumlar arası Spearman) + "
        "0,5·sentetik kenar AUROC; puanlar 0,01 içindeyse doğrulama R²_oos yüksek olan")


def choose(table: pd.DataFrame) -> dict:
    """Ön koşul → güvenilirlik puanı → eşitlikte R²_oos. Sadece doğrulama dönemi ve sentetik veri."""
    cand = table.loc[[m for m in CANDIDATES if m in table.index]]
    ok = cand[cand["uygun"] == True]  # noqa: E712
    note = "Ön koşulu sağlayanlar arasında güvenilirlik puanı en yüksek olan."
    if ok.empty:
        ok = cand[cand["ag_buluyor"] == True]  # noqa: E712
        ok = ok if not ok.empty else cand
        note = ("HİÇBİR model ön koşulun tamamını sağlamadı. Bilinen ağı bulabilen modeller arasında güvenilirlik "
                "puanı en yüksek olan raporlanıyor; Zero/M5'e karşı tahmin üstünlüğü İDDİA EDİLMEZ.")
    best = ok["guvenilirlik_puani"].max()
    tied = ok[ok["guvenilirlik_puani"] >= best - 0.01]
    sel = tied["dogrulama_r2_oos"].idxmax()
    return {"secilen": sel, "secilen_ad": TITLES[sel], "gerekce": note, "kural": RULE}


# ---------- test (bir kez) ----------
def _ensemble_pred(models, X):
    return np.mean([predict(m, X) for m in models], axis=0)


def save_val_predictions(model: str, selected: str | None = None) -> Path:
    """lstm_<model>_val.csv; seçilen model ayrıca sözleşmedeki lstm_val.csv olarak."""
    PRED_DIR.mkdir(parents=True, exist_ok=True)
    src = final_dir(model) / "final_val_predictions.csv"
    dst = PRED_DIR / f"lstm_{model}_val.csv"
    dst.write_text(src.read_text())
    if model == selected:
        (PRED_DIR / "lstm_val.csv").write_text(src.read_text())
    return dst


def write_params(selected: str, sel: dict) -> Path:
    """Sözleşmedeki params/lstm.json: seçilen ayarlar, ızgara doğrulama RMSE'leri, tohum sonuçları, süre."""
    PARAMS_DIR.mkdir(parents=True, exist_ok=True)
    fd = final_dir(selected)
    fs = read_json(fd / "final_summary.json")
    grid = pd.read_csv(fd / "grid_results.csv")
    seeds = [read_json(ROOT / rd / "summary.json") for rd in fs["run_dirs"]]
    out = {
        "model": f"lstm ({TITLES[selected]})", "secim": sel,
        "ayarlar": fs["ayarlar"], "dogrulama": fs["topluluk_dogrulama"],
        "izgara_dogrulama_rmse": dict(zip(grid["ayar"], grid["topluluk_rmse"])),
        "tohum_dogrulama_rmse": [s["dogrulama"]["rmse"] for s in seeds],
        "tohum_rmse_yayilimi": float(np.std([s["dogrulama"]["rmse"] for s in seeds])),
        "egitim_suresi_sn": float(sum(s["sure_sn"] for s in seeds)), "tohum_sayisi": len(seeds),
        "not": "Bütün LSTM varyantlarının tahminleri lstm_<varyant>_{val,test}.csv; ayrıntı docs/deneyler/ozet.md",
    }
    write_json(PARAMS_DIR / "lstm.json", out)
    return PARAMS_DIR / "lstm.json"


def run_test(selected: str, force: bool = False, others: list[str] | None = None) -> dict:
    """Test dönemi (bir kez). selected = test öncesi ilan edilen ana model; others = ikincil olarak raporlanan modeller."""
    if TEST_LOCK.exists() and not force:
        raise RuntimeError(f"Test zaten çalıştırıldı ({TEST_LOCK}). Test dönemi bir kez değerlendirilir. "
                           "Yeniden çalıştırmak gerekiyorsa --force ile ve gerekçesini docs/kararlar.md'ye yazarak.")
    PRED_DIR.mkdir(parents=True, exist_ok=True)
    res, preds = {}, {}
    y = None
    todo = [m for m in dict.fromkeys([selected, *(others or []), *REFERENCES])
            if (final_dir(m) / "final_summary.json").exists()]
    for m in todo:
        models, data, _ = load_final_models(m)
        T = data.parts["test"]
        yhat = data.unscale(_ensemble_pred(models, T.X))
        y = data.unscale(T.y)
        df = pd.DataFrame(yhat, index=T.dates, columns=data.sectors).rename_axis("Date")
        df.to_csv(PRED_DIR / f"lstm_{m}_test.csv", float_format="%.6f")
        if m == selected:
            df.to_csv(PRED_DIR / "lstm_test.csv", float_format="%.6f")
        preds[m] = yhat
        res[m] = metrics.summarize(y, yhat)
        metrics.per_sector(y, yhat, data.sectors).to_csv(final_dir(m) / "test_per_sector.csv", float_format="%.6g")
    res["zero"] = metrics.summarize(y, np.zeros_like(y))
    dm = {f"{m}_vs_zero": metrics.diebold_mariano(y, y - preds[m]) for m in todo}
    for m in todo:
        if m != selected:
            dm[f"{selected}_vs_{m}"] = metrics.diebold_mariano(y - preds[m], y - preds[selected])
    # ekibin tahminleri (varsa): results/haftalik/predictions/<model>_test.csv
    for other in ("ar", "var"):
        f = PRED_DIR / f"{other}_test.csv"
        if f.exists():
            o = pd.read_csv(f, index_col="Date", parse_dates=True).reindex(T.dates)[data.sectors].to_numpy()
            res[other] = metrics.summarize(y, o)
            dm[f"{selected}_vs_{other}"] = metrics.diebold_mariano(y - o, y - preds[selected])
    out = {"secilen": selected, "test_edilen": todo, "metrikler": res, "diebold_mariano": dm,
           "not": "dm > 0 ve p_b_better < 0,05 → ilk model ikinciden anlamlı derecede iyi (kare hata). "
                  "Ana model test öncesi ilan edildi; diğerleri ikincil."}
    write_json(RESULTS / "test_results.json", out)
    write_json(TEST_LOCK, {"secilen": selected, "test_edilen": todo,
                           "tarih": pd.Timestamp.now().isoformat(timespec="seconds"), "zorla": force})
    return out
