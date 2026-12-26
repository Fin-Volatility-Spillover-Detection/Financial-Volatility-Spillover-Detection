"""Adım 13: kayıtlardan bütün eğitim grafiklerini ve Markdown raporlarını yeniden üretir.

Çalıştırma:  python scripts/13_lstm_report.py
Çıktılar:
  results/lstm/figures/<model>/{kayip,ogrenme,seyreklik,izgara}.png|pdf
  results/lstm/figures/karsilastirma/*.png|pdf
  docs/deneyler/<model>.md, docs/deneyler/ozet.md
Raporlar elle düzenlenmez; kayıtlar değişince bu betik yeniden çalıştırılır.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from sektorgraf.config import ROOT  # noqa: E402
from sektorgraf.dl import plots  # noqa: E402
from sektorgraf.dl.analysis import CANDIDATES, REFERENCES  # noqa: E402
from sektorgraf.dl.experiment import final_dir  # noqa: E402
from sektorgraf.dl.models import TITLES  # noqa: E402
from sektorgraf.dl.tracking import RESULTS, read_json  # noqa: E402

import os  # noqa: E402

DOCS = Path(os.environ.get("SEKTORGRAF_DOCS", ROOT / "docs" / "deneyler"))
FIG_REL = os.path.relpath(RESULTS / "figures", DOCS)
MODELS = list(CANDIDATES) + list(REFERENCES)

DESCRIPTIONS = {
    "clstm": "Her hedef sektör için ayrı LSTM; kaynak sektörlerin girdi ağırlıklarına grup-lasso. "
             "Kaynak: Tank vd. (2022), Neural Granger Causality.",
    "imv": "Her sektörün kendi gizli durumu; hedef bazında değişken dikkati. Kaynak: Guo vd. (2019), IMV-LSTM.",
    "gvar": "LSTM, her hafta için 49×49 işaretli katsayı matrisi üretir (sabit A + duruma bağlı D). "
            "Kaynak: Marcinkevičs & Vogt (2021), GVAR; LSTM uyarlaması.",
    "plain": "Ortak gövdeli çok değişkenli LSTM, 49 çıktı. Yorumlanabilirlik yapısı yok; referans model.",
    "shared": "Ekip planındaki ilk LSTM sürümü (docs/is_bolumu.md §4): bütün sektörler için ağırlıkları paylaşılan "
              "tek LSTM, her sektör sadece kendi geçmişini görür. Sektörler arası etki tanım gereği yok; tahmin referansı.",
    "own": "Ablasyon: her sektör sadece kendi geçmişini görür (doğrusal olmayan AR). LSTM-all ile karşılaştırma "
           "= VAR ile AR karşılaştırmasının doğrusal olmayan hali.",
}


def img(sub, name, alt):
    p = RESULTS / "figures" / sub / f"{name}.png"
    return f"![{alt}]({FIG_REL}/{sub}/{name}.png)\n" if p.exists() else ""


def md_table(df: pd.DataFrame, floatfmt=4) -> str:
    d = df.copy()
    for c in d.columns:
        if pd.api.types.is_float_dtype(d[c]):
            d[c] = d[c].map(lambda v: "" if pd.isna(v) else f"{v:.{floatfmt}f}")
    head = "| " + " | ".join([d.index.name or ""] + list(map(str, d.columns))) + " |"
    sep = "|" + "---|" * (len(d.columns) + 1)
    rows = ["| " + " | ".join([str(i)] + [str(v) for v in r]) + " |" for i, r in zip(d.index, d.values)]
    return "\n".join([head, sep, *rows]) + "\n"


def training_figures(m: str) -> dict:
    fd = final_dir(m)
    info = {}
    fs = fd / "final_summary.json"
    if not fs.exists():
        return info
    summ = read_json(fs)
    run_dirs = [ROOT / r for r in summ["run_dirs"]]
    eps = plots.load_epochs(run_dirs)
    sums = [read_json(r / "summary.json") for r in run_dirs if (r / "summary.json").exists()]
    t = TITLES[m]
    plots.plot_loss_curves(eps, sums, f"{t}: eğitim ve doğrulama kaybı", "kayip", m)
    plots.plot_learning(eps, sums, f"{t}: epoch'a göre öğrenme", "ogrenme", m)
    plots.plot_sparsity(eps, f"{t}: seyrekleşme", "seyreklik", m)
    g = fd / "grid_results.csv"
    if g.exists():
        grid = pd.read_csv(g)
        plots.plot_grid(grid, f"{t}: ayar ızgarası", "izgara", m)
        info["grid"] = grid
    info["summary"] = summ
    info["seeds"] = pd.DataFrame([{"tohum": Path(rd).name.rsplit("_s", 1)[-1], "en_iyi_epoch": s["en_iyi_epoch"],
                                   "son_epoch": s["son_epoch"], "dogrulama_r2_oos": s["dogrulama"]["r2_oos"],
                                   "dogrulama_yon": s["dogrulama"]["yon_isabeti"], "egitim_r2_oos": s["egitim"]["r2_oos"],
                                   "etkin_kenar": s["etkin_kenar"], "sure_sn": s["sure_sn"]}
                                  for rd, s in zip(summ["run_dirs"], sums)]).set_index("tohum")
    return info


def top_edges(m: str, part="val", k=12) -> pd.DataFrame | None:
    d = final_dir(m) / f"etki_{part}"
    if not (d / "etki.csv").exists():
        return None
    eff = pd.read_csv(d / "etki.csv", index_col=0)
    pct = pd.read_csv(d / "etki_yuzde.csv", index_col=0)
    asym = pd.read_csv(d / "asimetri.csv", index_col=0)
    share = pd.read_csv(d / "secilme_orani.csv", index_col=0)
    abl = pd.read_csv(d / "ablasyon.csv", index_col=0)
    rows = []
    for i in eff.index:
        for j in eff.columns:
            if i != j:
                rows.append({"etkileyen → etkilenen": f"{j} → {i}", "etki (σ)": eff.loc[i, j],
                             "etki (% puan, 1σ şok)": pct.loc[i, j], "asimetri E⁺+E⁻": asym.loc[i, j],
                             "tahmine katkı ΔMSE %": abl.loc[i, j] * 100, "tohumlarda seçilme": share.loc[i, j]})
    df = pd.DataFrame(rows)
    df = df.reindex(df["etki (σ)"].abs().sort_values(ascending=False).index).head(k)
    return df.set_index("etkileyen → etkilenen")


def observations(m, info, ev, sy) -> list[str]:
    obs = []
    s = info["summary"]["topluluk_dogrulama"]
    obs.append(f"10 tohum topluluğunun doğrulama R²_oos'u {s['r2_oos'] * 100:+.3f}% "
               f"({'Zero geçildi' if s['r2_oos'] > 0 else 'Zero geçilemedi'}), yön isabeti {s['yon_isabeti'] * 100:.2f}%.")
    seeds = info["seeds"]
    obs.append(f"En iyi epoch medyanı {seeds['en_iyi_epoch'].median():.0f}; tohumlar arası doğrulama R²_oos "
               f"aralığı [{seeds['dogrulama_r2_oos'].min() * 100:+.3f}%, {seeds['dogrulama_r2_oos'].max() * 100:+.3f}%].")
    gap = seeds["egitim_r2_oos"].mean() - seeds["dogrulama_r2_oos"].mean()
    obs.append(f"Eğitim ile doğrulama R²_oos farkı ortalama {gap * 100:.2f} puan "
               f"({'belirgin aşırı öğrenme' if gap > 0.02 else 'sınırlı aşırı öğrenme'}).")
    if m in CANDIDATES and seeds["etkin_kenar"].notna().any():
        obs.append(f"Etkin sektörler arası kenar sayısı (tohum ortalaması): {seeds['etkin_kenar'].mean():.0f} / 2352.")
    if ev:
        obs.append(f"Etki matrisinin tohumlar arası kararlılığı: Spearman {ev['kararlilik']['spearman']:.3f}, "
                   f"en güçlü %5 kenarda Jaccard {ev['kararlilik']['jaccard_top']:.3f}; kararlı kenar {ev['kararli_kenar']}.")
    if sy:
        st = sy["sentetik"]
        obs.append(f"Sentetik veride (98 bilinen kenar) kenar AUROC {st['kenar_auroc']:.3f}, işaret doğruluğu "
                   f"{st['isaret_dogrulugu']:.3f}, asimetri işareti doğruluğu {st['asimetri_isaret_dogrulugu']:.3f}.")
    return obs


def model_report(m: str, info: dict) -> str:
    t = TITLES[m]
    fd = final_dir(m)
    is_cand = m in CANDIDATES          # referans modeller (own, shared) etki matrisi vermez
    ev = read_json(fd / "etki_val" / "ozet.json") if is_cand and (fd / "etki_val" / "ozet.json").exists() else None
    syd = final_dir(m, "synthetic") / "etki_val" / "ozet.json"
    sy = read_json(syd) if is_cand and syd.exists() else None
    best = read_json(fd / "best_hp.json")
    L = [f"# {t}\n", f"> Otomatik üretildi: `python scripts/13_lstm_report.py`. Elle düzenlemeyin.\n",
         f"{DESCRIPTIONS[m]}\n", "## Seçilen ayarlar (doğrulama döneminde)\n",
         "| ayar | değer |\n|---|---|\n" + "".join(f"| {k} | {v} |\n" for k, v in best["ayarlar"].items()),
         f"\nSeçim ölçütü: {best['secim']}.\n"]
    if "grid" in info:
        g = info["grid"]
        cols = [c for c in ["topluluk_r2_oos", "topluluk_yon_isabeti", "ort_r2_oos", "std_r2_oos",
                            "ort_en_iyi_epoch", "ort_etkin_kenar"] if c in g]
        L += [f"\n### Ayar ızgarası ({len(g)} ayar × 3 tohum), ilk 10\n\n",
              md_table(g.set_index("ayar")[cols].head(10), 5), "\n", img(m, "izgara", "ayar ızgarası")]
    L += ["\n## Eğitim süreci (seçilen ayar, 10 tohum)\n\n",
          img(m, "kayip", "kayıp eğrileri"), img(m, "ogrenme", "öğrenme dinamiği"), img(m, "seyreklik", "seyrekleşme"),
          "\n### Tohum bazında\n\n", md_table(info["seeds"], 5)]
    s = info["summary"]["topluluk_dogrulama"]
    L += ["\n## Doğrulama sonuçları (10 tohum topluluğu)\n\n",
          f"| metrik | değer |\n|---|---|\n| R²_oos (Zero'ya göre) | {s['r2_oos'] * 100:+.4f}% |\n"
          f"| yön isabeti | {s['yon_isabeti'] * 100:.2f}% |\n| RMSE | {s['rmse']:.4f} |\n"]
    te = top_edges(m) if is_cand else None
    if not is_cand:
        L += ["\n## Etki matrisi\n\nYok: model her sektör için sadece kendi geçmişini görür (sektörler arası etki "
              "tanım gereği sıfır). Tahmin referansıdır.\n"]
    if te is not None:
        L += ["\n## Etki matrisi (doğrulama dönemi)\n\n",
              "Etki = ±1σ_j şoka i'nin gelecek haftaki ortalama tepkisi. Asimetri = E⁺ + E⁻ (0 = simetrik).\n\n",
              "### En güçlü 12 kenar\n\n", md_table(te, 4), "\n",
              img(m, "etki_val", "etki"), img(m, "asimetri_val", "asimetri"), img(m, "ablasyon_val", "ablasyon"),
              img(m, "native_val", "modele özgü"), img(m, "ag_val", "ağ"), img(m, "to_from_net_val", "TO/FROM/NET"),
              img(m, "rejim_val", "rejim")]
    if sy:
        L += ["\n## Sentetik veride bilinen ağı geri bulma\n\n",
              md_table(pd.DataFrame([sy["sentetik"]]).T.rename(columns={0: "değer"}).rename_axis("ölçüt"), 4), "\n",
              img(f"{m}_synthetic", "sentetik_ag", "sentetik")]
    L += ["\n## Gözlemler (kayıtlardan otomatik)\n\n", "".join(f"- {o}\n" for o in observations(m, info, ev, sy))]
    return "".join(L)


def comparison(infos):
    sel_t = RESULTS / "selection_table.csv"
    if not sel_t.exists():
        return None, None
    table = pd.read_csv(sel_t, index_col=0)
    sel = read_json(RESULTS / "selection.json") if (RESULTS / "selection.json").exists() else None
    t = table.set_index("model")
    t.loc["Zero"] = {"dogrulama_r2_oos": 0.0, "dogrulama_yon_isabeti": 0.5}
    hl = sel["secilen_ad"] if sel else None
    plots.plot_model_bars(t, "dogrulama_r2_oos", "doğrulama R²_oos (%)", "Modeller: doğrulama R²_oos (Zero = 0)",
                          "r2_dogrulama", highlight=hl, ref=0.0, ref_label="Zero", sub="karsilastirma")
    plots.plot_model_bars(t, "dogrulama_yon_isabeti", "doğrulama yön isabeti (%)", "Modeller: yön isabeti",
                          "yon_dogrulama", highlight=hl, ref=0.5, ref_label="yazı-tura", sub="karsilastirma")
    if "guvenilirlik_puani" in t:
        tt = t.dropna(subset=["guvenilirlik_puani"])
        if len(tt):
            plots.plot_model_bars(tt, "guvenilirlik_puani", "puan (0,5·Spearman + 0,5·sentetik AUROC)",
                                  "Etki matrisinin güvenilirliği", "guvenilirlik", highlight=hl, pct=False,
                                  sub="karsilastirma")
    if sel and (final_dir(sel["secilen"]) / "final_val_per_sector.csv").exists() and \
            (final_dir("own") / "final_val_per_sector.csv").exists():
        a = pd.read_csv(final_dir(sel["secilen"]) / "final_val_per_sector.csv", index_col=0)["r2_oos"]
        b = pd.read_csv(final_dir("own") / "final_val_per_sector.csv", index_col=0)["r2_oos"]
        plots.plot_sector_r2(a, b, sel["secilen_ad"], TITLES["own"], "Sektör bazında doğrulama R²_oos",
                             "sektor_r2_dogrulama", sub="karsilastirma")
    return table, sel


def summary_report(table, sel, infos) -> str:
    L = ["# LSTM deneyleri: özet\n\n", "> Otomatik üretildi: `python scripts/13_lstm_report.py`. Elle düzenlemeyin.\n\n",
         "Hedef: r[i, t+1] (haftalık FF3 artığı). Ayrım: eğitim 1985–2012, doğrulama 2013–2018, test 2019–2026. "
         "Metrikler BASLANGIC.md §6.5. Asıl çıktı: 49×49 etki matrisi.\n\n"]
    if table is not None:
        cols = [c for c in ["dogrulama_r2_oos", "dogrulama_yon_isabeti", "dogrulama_rmse", "dogrulama_dm_zero_p",
                            "dogrulama_dm_own_p", "kararlilik_spearman",
                            "kararlilik_jaccard", "kararli_kenar", "sentetik_kenar_auroc", "sentetik_isaret_dogrulugu",
                            "sentetik_asimetri_isaret_dogrulugu", "sentetik_r2_oos", "ag_buluyor", "uygun",
                            "guvenilirlik_puani"]
                if c in table]
        L += ["## Doğrulama döneminde karşılaştırma\n\n", md_table(table.set_index("model")[cols], 4), "\n",
              img("karsilastirma", "r2_dogrulama", "R²"), img("karsilastirma", "yon_dogrulama", "yön"),
              img("karsilastirma", "guvenilirlik", "güvenilirlik"), img("karsilastirma", "sektor_r2_dogrulama", "sektör")]
    if table is not None and {"clstm", "own"} <= set(table.index):
        rows = [m for m in ("clstm", "own", "shared") if m in table.index]
        cols = [c for c in ("dogrulama_r2_oos", "dogrulama_yon_isabeti", "dogrulama_dm_zero_p", "dogrulama_dm_own_p")
                if c in table]
        L += ["\n## Sektörler arası bilgi katkı sağlıyor mu? (M1 – LSTM-own – M5)\n\n",
              "LSTM-own, M1 ile aynı mimari ve **aynı ayarlarla** eğitilir; tek fark sektörler arası ağırlıkların kapalı "
              "olmasıdır. Bu yüzden M1 − LSTM-own farkı doğrudan sektörler arası bilginin katkısıdır. LSTM-own kendi "
              "ayarlarını seçmediği için biraz dezavantajlı olabilir; bunu dengelemek için kendi ızgarasıyla ayarlanan "
              "M5 (paylaşımlı, sadece kendi geçmişi) de karşılaştırmaya girer. M1'in ikisini birden geçmesi beklenir.\n\n",
              md_table(table.loc[rows].set_index("model")[cols], 5)]
    if sel:
        L += ["\n## Model seçimi\n\n", f"**Seçilen: {sel['secilen_ad']}.** {sel['gerekce']}\n\n", f"Kural: {sel['kural']}.\n"]
    tr = RESULTS / "test_results.json"
    if tr.exists():
        t = read_json(tr)
        mt = pd.DataFrame(t["metrikler"]).T
        dm = pd.DataFrame(t["diebold_mariano"]).T
        L += ["\n## Test dönemi (2019–2026, bir kez)\n\n", md_table(mt, 5), "\n### Diebold–Mariano\n\n", md_table(dm, 4),
              f"\n{t['not']}\n\n", img(t["secilen"], "etki_test", "test etki"), img(t["secilen"], "ag_test", "test ağ"),
              img(t["secilen"], "asimetri_test", "test asimetri")]
    else:
        L += ["\n## Test dönemi\n\nHenüz çalıştırılmadı (`python scripts/12_lstm_select.py --run-test`).\n"]
    L += ["\n## Model raporları\n\n"] + [f"- [{TITLES[m]}]({m}.md)\n" for m in infos]
    L += ["\n## Sunum için grafikler\n\n", "Bütün grafikler PNG (300 dpi) ve PDF olarak `results/lstm/figures/` altında:\n\n"]
    for p in sorted((RESULTS / "figures").rglob("*.png")):
        L.append(f"- `{p.relative_to(ROOT) if p.is_relative_to(ROOT) else p}`\n")
    return "".join(L)


def main():
    DOCS.mkdir(parents=True, exist_ok=True)
    infos = {}
    for m in MODELS:
        info = training_figures(m)
        if info:
            infos[m] = info
            (DOCS / f"{m}.md").write_text(model_report(m, info), encoding="utf-8")
            print(f"  docs/deneyler/{m}.md")
    table, sel = comparison(infos)
    (DOCS / "ozet.md").write_text(summary_report(table, sel, infos), encoding="utf-8")
    print("  docs/deneyler/ozet.md")


if __name__ == "__main__":
    main()
