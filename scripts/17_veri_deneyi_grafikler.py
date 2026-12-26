"""Adım 17: veri deneyi raporlarının grafikleri ve özet sayıları (log RV), veri sürümü başına.

Eğitim yapmaz; 16_veri_deneyi.py'nin kaydettiği modelleri, epoch kayıtlarını ve tahminleri okur. Test dönemi tahminleri
ve kriz ağları yalnızca BETİMLEME içindir (seçim doğrulamaya göre yapıldı).

Ağ modeli: her frekansta M1 cLSTM; cLSTM'in kararlı kenarı yoksa (grup-lasso bütün bağlantıları kapattıysa) kararlı kenarı
olan modeller arasında doğrulamada HAR'a göre en iyi olan (seçim kuralı sabit, raporda belirtilir).

Çıktılar (ham için ek yok, diğerleri için _<veri> eki):
  results/veri_deneyi/figures/rapor[_<veri>]/*.png|pdf     rapor grafikleri
  results/veri_deneyi/rapor_sayilar[_<veri>].json          raporda kullanılan sayılar
  results/veri_deneyi/<veri>_logrv_<frekans>/final/<model>/etki_val/kararli_kenar.csv   kararlı kenar maskesi
Çalıştırma: python scripts/17_veri_deneyi_grafikler.py --veri ham|capm|ff3
Raporlar: docs/raporlar/veri_deneyi_rapor.tex (ham), docs/raporlar/capm_deneyi_rapor.tex (capm)
"""

import argparse
import importlib.util
import os
import sys
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "results" / "veri_deneyi"
os.environ["SEKTORGRAF_RESULTS"] = str(BASE)
sys.path.insert(0, str(ROOT / "src"))

_spec = importlib.util.spec_from_file_location("vd", ROOT / "scripts" / "16_veri_deneyi.py")
vd = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(vd)

import matplotlib.pyplot as plt  # noqa: E402
import networkx as nx  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402

from sektorgraf.dl import experiment, interpret, plots  # noqa: E402
from sektorgraf.dl.tracking import read_json, write_json  # noqa: E402

VERI, HEDEF = "ham", "logrv"
SUB = "rapor"
FREQS = ["haftalik", "2haftalik", "aylik"]
FREQ_AD = {"haftalik": "Haftalık", "2haftalik": "2 haftalık", "aylik": "Aylık"}
VERI_AD = {"ham": "ham", "capm": "CAPM", "ff3": "FF3"}
MODELS = ["clstm", "gvar", "plain", "imv", "shared", "own"]
NET_MODELS = ["clstm", "gvar", "plain", "imv"]
SHORT = {"clstm": "M1 cLSTM", "imv": "M2 IMV-LSTM", "gvar": "M3 LSTM-GVAR", "plain": "M4 Düz LSTM",
         "shared": "M5 Paylaşımlı", "own": "LSTM-own", "har": "HAR", "har_piyasa": "HAR + piyasa"}
COLORS = {"clstm": "#257de0", "gvar": "#f47230", "plain": "#00b894", "imv": "#9b59b6", "shared": "#7f8c8d",
          "own": "#c0392b", "har": "#191919", "har_piyasa": "#b8860b"}
TOP = 40

# Sektör grupları ("mantıklı ilişki" ölçüsü için; Fama–French 49 sektörün ekonomik yakınlığa göre gruplanması)
GROUPS = {
    "Tüketim": ["Agric", "Food", "Soda", "Beer", "Smoke", "Toys", "Fun", "Books", "Hshld", "Clths", "Meals", "Rtail",
                "Whlsl", "PerSv"],
    "Sağlık": ["Hlth", "MedEq", "Drugs"],
    "Malzeme ve kimya": ["Chems", "Rubbr", "Txtls", "Paper", "Boxes"],
    "İnşaat ve metal": ["BldMt", "Cnstr", "Steel", "FabPr", "Mach", "ElcEq"],
    "Ulaşım ve savunma": ["Autos", "Aero", "Ships", "Guns", "Trans"],
    "Enerji ve madencilik": ["Gold", "Mines", "Coal", "Oil", "Util"],
    "Teknoloji ve iletişim": ["Telcm", "BusSv", "Hardw", "Softw", "Chips", "LabEq"],
    "Finans": ["Banks", "Insur", "RlEst", "Fin"],
    "Diğer": ["Other"],
}
GROUP_OF = {s: g for g, ss in GROUPS.items() for s in ss}
GCOL = dict(zip(GROUPS, ["#f4a261", "#e76f51", "#8ab17d", "#6c757d", "#2a9d8f", "#264653", "#457b9d", "#9b2226",
                         "#cccccc"]))


def combo_root(freq):
    return BASE / f"{VERI}_{HEDEF}_{freq}"


def use(freq):
    """16_veri_deneyi'nin yükleyicisini bu birleşime yönlendirir."""
    vd._install(VERI, HEDEF, freq)
    vd.RESULTS = combo_root(freq)


def save(fig, name):
    return plots.save(fig, name, SUB)


def tag():
    return f"{VERI_AD[VERI]} log RV"


# ---------- 1) eğitim eğrileri ----------
def epochs(freq, model):
    s = read_json(combo_root(freq) / "final" / model / "final_summary.json")
    return plots.load_epochs([ROOT / d for d in s["run_dirs"]]), s


def scaled_har_r2(freq):
    """Epoch kayıtlarındaki R² ölçeklenmiş uzayda; HAR'ın aynı uzaydaki doğrulama R²'si (karşılaştırma çizgisi)."""
    use(freq)
    cfg = vd.load_cfg()
    df = vd.load_centered(cfg, VERI, HEDEF, freq)
    part = vd.assign_parts(df.index, cfg)
    sd = df[part == "train"].std(ddof=0)
    val = df.index[part == "val"]
    out = {}
    for k, mk in (("har", False), ("har_piyasa", True)):
        p = vd.har_predictions(df, val, cfg, freq, mk)
        y, e = df.loc[val] / sd, (df.loc[val] - p) / sd
        out[k] = float(1 - (e ** 2).to_numpy().sum() / (y ** 2).to_numpy().sum())
    return out


def fig_training(nums):
    for freq in FREQS:
        fig, axes = plt.subplots(2, 3, figsize=(13, 6.8), sharex=False)
        for ax, m in zip(axes.flat, MODELS):
            eps, s = epochs(freq, m)
            for e in eps:
                ax.plot(e["epoch"], e["egitim_mse"], color="#999999", lw=0.8, alpha=0.7)
                ax.plot(e["epoch"], e["dogrulama_mse"], color=COLORS[m], lw=1.0, alpha=0.8)
                b = e.loc[e["dogrulama_r2_oos"].idxmax()]
                ax.plot(b["epoch"], b["dogrulama_mse"], "o", color=COLORS[m], ms=3)
            ax.set_title(f"{SHORT[m]}  (L={s['ayarlar']['L']})", loc="left", fontsize=10)
            ax.set_xlabel("epoch", fontsize=8)
            ax.set_ylabel("MSE (ölçeklenmiş)", fontsize=8)
            ax.tick_params(labelsize=7)
        fig.suptitle(f"{FREQ_AD[freq]} {tag()}: eğitim (gri) ve doğrulama (renkli) hatası, her çizgi bir tohum",
                     x=0.01, ha="left", fontsize=12, fontweight="bold")
        fig.text(0.01, 0.925, "Nokta: o tohumun en iyi doğrulama epoch'u (ağırlıklar buradan alındı). "
                              "Eğitim 1985–2015, doğrulama 2016–2019.", fontsize=9, color=plots.INK2)
        fig.tight_layout(rect=(0, 0, 1, 0.91))
        save(fig, f"kayip_{freq}")

        har = scaled_har_r2(freq)
        fig, ax = plt.subplots(figsize=(9, 4.4))
        for m in MODELS:
            eps, _ = epochs(freq, m)
            M = pd.concat([e.set_index("epoch")["dogrulama_r2_oos"] for e in eps], axis=1)
            ax.plot(M.index, M.mean(axis=1) * 100, color=COLORS[m], lw=1.6, label=SHORT[m])
        for k, ls in (("har", "--"), ("har_piyasa", ":")):
            ax.axhline(har[k] * 100, color=COLORS[k], ls=ls, lw=1.2, label=f"{SHORT[k]} ({har[k] * 100:.1f})")
        ax.set_xlabel("epoch")
        ax.set_ylabel("doğrulama R² (%)")
        ax.set_ylim(min(har.values()) * 100 - 12, max(har.values()) * 100 + 4)
        ax.legend(frameon=False, fontsize=8, ncol=2, loc="lower right")
        ax.set_title(f"{FREQ_AD[freq]} {tag()}: epoch başına doğrulama R² (tohum ortalaması)", loc="left")
        fig.tight_layout()
        save(fig, f"ogrenme_r2_{freq}")
        nums.setdefault("har_r2_olcekli", {})[freq] = har

    fig, ax = plt.subplots(figsize=(9, 3.8))
    for freq, ls in zip(FREQS, ["-", "--", ":"]):
        eps, _ = epochs(freq, "clstm")
        M = pd.concat([e.set_index("epoch")["etkin_kenar"] for e in eps], axis=1)
        ax.plot(M.index, M.mean(axis=1), ls=ls, color=COLORS["clstm"], lw=1.6, label=FREQ_AD[freq])
        nums.setdefault("clstm_son_kenar", {})[freq] = float(np.mean([e["etkin_kenar"].iloc[-1] for e in eps]))
    ax.set_xlabel("epoch")
    ax.set_ylabel("açık kenar sayısı (2352 olası)")
    ax.legend(frameon=False)
    ax.set_title(f"M1 cLSTM ({tag()}): grup-lasso eğitim boyunca sektörler arası kenarları kapatıyor (tohum ortalaması)",
                 loc="left", fontsize=10)
    fig.tight_layout()
    save(fig, "clstm_seyreklesme")


# ---------- 2) doğrulama karşılaştırması ----------
def fig_compare(t, nums):
    v = t[(t.veri == VERI) & (t.hedef == HEDEF) & (t.bolum == "dogrulama")]
    order = ["har_piyasa"] + MODELS
    fig, axes = plt.subplots(1, 3, figsize=(13, 3.9), sharey=True)
    for ax, freq in zip(axes, FREQS):
        d = v[v.frekans == freq].set_index("model").reindex(order)
        vals = d["har_mse_degisim"] * 100
        ax.barh(range(len(order)), vals, color=[COLORS[m] for m in order])
        for k, (val, p) in enumerate(zip(vals, d["har_dm_p_iyi"])):
            star = "*" if p < 0.05 else ""
            ax.text(val + (0.2 if val >= 0 else -0.2), k, f"{val:+.1f}{star}", va="center",
                    ha="left" if val >= 0 else "right", fontsize=8)
        ax.axvline(0, color=plots.INK, lw=1)
        ax.set_yticks(range(len(order)))
        ax.set_yticklabels([SHORT[m] for m in order])
        ax.set_title(FREQ_AD[freq], loc="left")
        ax.set_xlabel("MSE değişimi (%), HAR'a göre")
        lim = max(abs(vals).max(), 1) * 1.45
        ax.set_xlim(-lim, lim)
        ax.grid(axis="y", visible=False)
    fig.suptitle(f"{VERI_AD[VERI]}, doğrulama 2016–2019: HAR'a göre hata (negatif = HAR'dan iyi, * = DM p < 0,05)",
                 x=0.01, ha="left", fontsize=12, fontweight="bold")
    fig.tight_layout(rect=(0, 0, 1, 0.92))
    save(fig, "karsilastirma_dogrulama")
    nums["dogrulama"] = v[["frekans", "model", "r2", "har_mse_degisim", "har_dm_p_iyi", "har_iyi_sektor",
                           "harp_mse_degisim", "harp_dm_p_iyi", "kararlilik", "kararli_kenar",
                           "katki_orani"]].to_dict(orient="records")


# ---------- 3) ağlar ----------
def stable_edges(freq, model="clstm", X=None):
    """GIRF (tohum başına) → topluluk etkisi, kararlı kenar maskesi."""
    use(freq)
    icfg = experiment.load_lstm_config()["interpret"]
    models, data, _ = experiment.load_final_models(model, "deney", freq, stage="final")
    X = data.parts["val"].X if X is None else X
    Ep, Em, per = interpret.girf_ensemble(models, X, icfg["shock"])
    per_mag = [(np.abs(a) + np.abs(b)) / 2 for a, b in per]
    share = interpret.selection_share(per_mag, icfg["top_share"])
    return (Ep - Em) / 2, share >= icfg["stable_share"], data


def top_edges(effect, keep, sectors, top=TOP):
    N = len(sectors)
    cand = keep & ~np.eye(N, dtype=bool)
    idx = np.argwhere(cand)
    mags = np.abs(effect[cand])
    order = [k for k in np.argsort(-mags)[:top] if mags[k] > 0]
    return [(sectors[idx[k][1]], sectors[idx[k][0]], float(effect[tuple(idx[k])])) for k in order]   # (j → i, etki)


def within_group_stats(edges, sectors):
    pairs = [(a, b) for a in sectors for b in sectors if a != b]
    p0 = np.mean([GROUP_OF[a] == GROUP_OF[b] for a, b in pairs])
    k = sum(GROUP_OF[j] == GROUP_OF[i] for j, i, _ in edges)
    n = len(edges)
    p_binom = sum(comb(n, x) * p0 ** x * (1 - p0) ** (n - x) for x in range(k, n + 1)) if n else np.nan
    return {"kenar": n, "grup_ici": k, "oran": k / n if n else np.nan, "rastgele_beklenen": float(p0),
            "binom_p": float(p_binom)}


def draw_group_network(edges, title, name, subtitle=""):
    nodes = [s for g in GROUPS for s in GROUPS[g]]
    used = {u for u, v, _ in edges} | {v for u, v, _ in edges}
    G = nx.DiGraph()
    G.add_nodes_from([s for s in nodes if s in used])
    for u, v, w in edges:
        G.add_edge(u, v, w=w)
    pos = nx.circular_layout(list(G.nodes()))
    fig, ax = plt.subplots(figsize=(10, 10.4))
    wmax = max(abs(w) for *_, w in edges)
    for u, v, w in edges:
        same = GROUP_OF[u] == GROUP_OF[v]
        nx.draw_networkx_edges(G, pos, edgelist=[(u, v)], ax=ax, width=0.8 + 3.2 * abs(w) / wmax,
                               edge_color=(GCOL[GROUP_OF[u]] if same else ("#9fb7d9" if w > 0 else "#e8a3a3")),
                               alpha=0.95 if same else 0.6, arrows=True, arrowsize=12,
                               connectionstyle="arc3,rad=0.12", node_size=900)
    outdeg = dict(G.out_degree())
    nx.draw_networkx_nodes(G, pos, ax=ax, node_size=[500 + 120 * outdeg.get(n, 0) for n in G.nodes()],
                           node_color=[GCOL[GROUP_OF[n]] for n in G.nodes()], edgecolors=plots.INK2, linewidths=1)
    nx.draw_networkx_labels(G, pos, ax=ax, font_size=8, font_color="white", font_weight="bold")
    ax.legend(handles=[Patch(color=GCOL[g], label=g) for g in GROUPS if any(GROUP_OF[n] == g for n in G.nodes())],
              frameon=False, fontsize=8, loc="lower center", ncol=4, bbox_to_anchor=(0.5, -0.06))
    ax.set_title(title, loc="left", pad=30, fontsize=12, fontweight="bold")
    ax.text(0, 1.015, subtitle or "Ok: etkileyen → etkilenen. Koyu renkli ok = aynı grup içi ilişki, açık mavi = gruplar "
            "arası (açık kırmızı: negatif). Kalınlık = büyüklük, düğüm boyu = verdiği kenar sayısı.",
            transform=ax.transAxes, fontsize=8.5, color=plots.INK2)
    ax.axis("off")
    fig.tight_layout()
    save(fig, name)


def choose_net_model(t, freq):
    """cLSTM'in kararlı kenarı varsa cLSTM; yoksa kararlı kenarı olanlar arasında doğrulamada HAR'a göre en iyisi."""
    eff, keep, data = stable_edges(freq, "clstm")
    if keep.sum() > 0:
        return "clstm", eff, keep, data
    v = t[(t.veri == VERI) & (t.hedef == HEDEF) & (t.frekans == freq) & (t.bolum == "dogrulama")]
    v = v[v.model.isin(NET_MODELS[1:]) & (v.kararli_kenar > 0)].sort_values("har_mse_degisim")
    m = v["model"].iloc[0]
    eff, keep, data = stable_edges(freq, m)
    return m, eff, keep, data


def fig_networks(t, nums):
    res = {}
    for freq in FREQS:
        m, eff, keep, data = choose_net_model(t, freq)
        sec = data.sectors
        pd.DataFrame(keep.astype(int), index=sec, columns=sec).rename_axis("etkilenen_i").to_csv(
            combo_root(freq) / "final" / m / "etki_val" / "kararli_kenar.csv")
        edges = top_edges(eff, keep, sec)
        res[freq] = {"model": m, "edges": edges, "stats": within_group_stats(edges, sec), "n_kararli": int(keep.sum())}
        note = "" if m == "clstm" else " (cLSTM'in kararlı kenarı yok)"
        draw_group_network(edges, f"{SHORT[m]} · {FREQ_AD[freq]} {tag()}: en güçlü {len(edges)} kararlı ilişki "
                                  f"(doğrulama){note}", f"ag_grup_{freq}")
    sets = {f: {(j, i) for j, i, _ in res[f]["edges"]} for f in FREQS}
    count = pd.Series([e for s in sets.values() for e in s]).value_counts()
    robust = [(j, i, int(c)) for (j, i), c in count.items() if c >= 2]
    nums["aglar"] = {f: {"model": res[f]["model"], "istatistik": res[f]["stats"], "kararli_kenar": res[f]["n_kararli"],
                         "en_guclu": [{"etkileyen": j, "etkilenen": i, "etki": w, "grup_ici": GROUP_OF[j] == GROUP_OF[i]}
                                      for j, i, w in res[f]["edges"]]} for f in FREQS}
    nums["frekanslar_arasi_ortak"] = [{"etkileyen": j, "etkilenen": i, "frekans_sayisi": c,
                                      "grup_ici": GROUP_OF[j] == GROUP_OF[i]} for j, i, c in robust]
    fig, ax = plt.subplots(figsize=(7.5, 3.2))
    xs = np.arange(len(FREQS))
    ax.bar(xs, [res[f]["stats"]["oran"] * 100 for f in FREQS], color=[COLORS[res[f]["model"]] for f in FREQS], width=0.5)
    ax.axhline(res[FREQS[0]]["stats"]["rastgele_beklenen"] * 100, color=plots.INK, ls="--", lw=1)
    ax.text(len(FREQS) - 0.6, res[FREQS[0]]["stats"]["rastgele_beklenen"] * 100 + 1, "rastgele beklenen", fontsize=8)
    for x, f in zip(xs, FREQS):
        s = res[f]["stats"]
        ax.text(x, s["oran"] * 100 + 1, f"{s['grup_ici']}/{s['kenar']}  (p={s['binom_p']:.3f})", ha="center", fontsize=8)
    ax.set_xticks(xs)
    ax.set_xticklabels([f"{FREQ_AD[f]}\n{SHORT[res[f]['model']]}" for f in FREQS])
    ax.set_ylabel("aynı grup içi kenar (%)")
    ax.set_title(f"{tag()}: en güçlü 40 ilişkinin aynı sektör grubu içinde olma oranı", loc="left", fontsize=10)
    fig.tight_layout()
    save(fig, "grup_ici_oran")
    return res


# ---------- 4) kriz dönemleri (haftalık) ----------
CRISIS_SHOW = ["covid_2020", "faiz_2022", "svb_2023"]
CRISIS_AD = {"covid_2020": "Covid 2020", "faiz_2022": "Faiz şoku 2022", "svb_2023": "SVB / banka krizi 2023",
             "tarife_2025": "Tarife şoku 2025", "kriz_donemleri": "Kural tabanlı kriz haftaları", "test": "Bütün test"}


def fig_crisis(t, nums, net_model):
    freq = "haftalik"
    use(freq)
    cfg = vd.load_cfg()
    df = vd.load_centered(cfg, VERI, HEDEF, freq)
    mu = vd.load_series(cfg, VERI, HEDEF, freq)[vd.assign_parts(df.index, cfg) == "train"].mean()
    test = df.index[vd.assign_parts(df.index, cfg) == "test"]
    preds = {"har": vd.har_predictions(df, test, cfg, freq, False), "har_piyasa": vd.har_predictions(df, test, cfg, freq, True)}
    show = "clstm"
    for m in ["clstm", "shared"]:
        preds[m] = pd.read_csv(combo_root(freq) / "final" / m / "final_test_predictions.csv", index_col="Date",
                               parse_dates=True).reindex(test)[df.columns]
    lvl = lambda x: (x + mu).mean(axis=1)                                     # 49 sektör ortalaması log RV
    y = df.loc[test]
    sty = {"har": dict(color="#8a8a8a", ls="--"), "har_piyasa": dict(color=COLORS["har_piyasa"], ls="-"),
           show: dict(color=COLORS[show], ls="-")}

    fig, ax = plt.subplots(figsize=(12, 4.2))
    ax.plot(test, lvl(y), color=plots.INK, lw=1.3, label="gerçekleşen")
    for m in ["har", "har_piyasa", show]:
        ax.plot(test, lvl(preds[m]), lw=1.1, alpha=0.95, label=f"{SHORT[m]} tahmini", **sty[m])
    top = float(lvl(y).max()) * 1.12
    for k, (a, b, _) in vd.CRISES.items():
        ax.axvspan(pd.Timestamp(a), pd.Timestamp(b), color="#f4a261", alpha=0.18)
        ax.text(pd.Timestamp(a), top, CRISIS_AD[k], fontsize=7.5, va="top", ha="left", color=plots.INK2)
    ax.set_ylim(top=top * 1.02)
    ax.set_ylabel("ortalama log RV (49 sektör)")
    ax.legend(frameon=False, fontsize=8, ncol=4, loc="upper center", bbox_to_anchor=(0.5, -0.1))
    ax.set_title(f"Test 2020–2026, haftalık {tag()}: piyasa geneli oynaklık ve tahminler (turuncu = kriz dönemleri)",
                 loc="left")
    fig.tight_layout()
    save(fig, "kriz_zaman_serisi")

    fig, axes = plt.subplots(1, 3, figsize=(13, 3.6))
    for ax, k in zip(axes, CRISIS_SHOW):
        a, b, _ = vd.CRISES[k]
        lo, hi = pd.Timestamp(a) - pd.Timedelta(weeks=8), pd.Timestamp(b) + pd.Timedelta(weeks=8)
        w = test[(test >= lo) & (test <= hi)]
        ax.axvspan(pd.Timestamp(a), pd.Timestamp(b), color="#f4a261", alpha=0.18)
        ax.plot(w, lvl(y.loc[w]), color=plots.INK, lw=1.5, marker="o", ms=2.5, label="gerçekleşen")
        for m in ["har", "har_piyasa", show]:
            ax.plot(w, lvl(preds[m].loc[w]), lw=1.2, label=SHORT[m], **sty[m])
        ax.set_title(CRISIS_AD[k], loc="left", fontsize=10)
        ax.tick_params(axis="x", labelsize=7, rotation=30)
    axes[0].set_ylabel("ortalama log RV")
    axes[0].legend(frameon=False, fontsize=7)
    fig.suptitle(f"Kriz dönemlerine yakından bakış ({tag()}, haftalık, önce/sonra 8 hafta)", x=0.01, ha="left",
                 fontsize=12, fontweight="bold")
    fig.tight_layout(rect=(0, 0, 1, 0.92))
    save(fig, "kriz_yakin")

    v = t[(t.veri == VERI) & (t.hedef == HEDEF) & (t.frekans == freq)]
    bols = ["test", "kriz_donemleri"] + CRISIS_SHOW
    ms = ["har_piyasa", "clstm", "gvar", "plain", "imv", "shared", "own"]
    fig, ax = plt.subplots(figsize=(12, 4.2))
    wbar = 0.8 / len(ms)
    for k, m in enumerate(ms):
        vals = [float(v[(v.bolum == b) & (v.model == m)]["har_mse_degisim"].iloc[0]) * 100 for b in bols]
        ax.bar(np.arange(len(bols)) + (k - len(ms) / 2 + 0.5) * wbar, vals, width=wbar, color=COLORS[m], label=SHORT[m])
    ax.axhline(0, color=plots.INK, lw=1)
    ns = [int(v[(v.bolum == b) & (v.model == "clstm")]["n"].iloc[0]) for b in bols]
    ax.set_xticks(range(len(bols)))
    ax.set_xticklabels([f"{CRISIS_AD[b]}\n(n={n} hafta)" for b, n in zip(bols, ns)], fontsize=8)
    ax.set_ylabel("MSE değişimi (%), HAR'a göre")
    ax.legend(frameon=False, fontsize=8, ncol=4)
    ax.set_title(f"Haftalık modeller kriz dönemlerinde ({tag()}): HAR'a göre hata (negatif = HAR'dan iyi)", loc="left")
    fig.tight_layout()
    save(fig, "kriz_performans")
    nums["kriz"] = v[v.bolum.isin(bols + ["tarife_2025"])][["bolum", "model", "n", "r2", "har_mse_degisim",
                                                           "har_dm_p_iyi", "har_iyi_sektor", "harp_mse_degisim",
                                                           "harp_dm_p_iyi"]].to_dict(orient="records")

    a, b, _ = vd.CRISES["svb_2023"]
    w = test[(test >= pd.Timestamp(a)) & (test <= pd.Timestamp(b))]
    fin = ["Banks", "Insur", "RlEst", "Fin"]
    rows = {}
    for m in ["har_piyasa", "clstm", "shared"]:
        e_m = ((y.loc[w] - preds[m].loc[w]) ** 2).mean()
        e_h = ((y.loc[w] - preds["har"].loc[w]) ** 2).mean()
        rows[SHORT[m]] = (e_m / e_h - 1)
    svb = pd.DataFrame(rows)
    nums["svb_finans"] = svb.loc[fin].round(4).to_dict()
    nums["svb_butun_sektor_ort"] = svb.mean().round(4).to_dict()

    # kriz ağları: ağ modeli (haftalık), kriz haftalarının girdileriyle GIRF
    eff_v, keep_v, data = stable_edges(freq, net_model)
    sec = data.sectors
    T = data.parts["test"]
    off = ~np.eye(len(sec), dtype=bool)
    intensity = {"Doğrulama 2016–19": float(np.abs(eff_v[off]).sum() / len(sec))}
    crisis_edges = {}
    for k in CRISIS_SHOW:
        a, b, _ = vd.CRISES[k]
        mask = (T.dates >= pd.Timestamp(a)) & (T.dates <= pd.Timestamp(b))
        eff, keep, _ = stable_edges(freq, net_model, X=T.X[mask])
        intensity[CRISIS_AD[k]] = float(np.abs(eff[off]).sum() / len(sec))
        edges = top_edges(eff, keep, sec, top=25)
        crisis_edges[k] = edges
        if edges:
            draw_group_network(edges, f"{SHORT[net_model]} · haftalık {tag()}: {CRISIS_AD[k]} haftalarında en güçlü "
                                      f"{len(edges)} kararlı ilişki", f"ag_kriz_{k}",
                               subtitle=f"Aynı model (doğrulamada eğitildi), kriz haftalarının girdileriyle GIRF "
                                        f"({int(mask.sum())} hafta). Betimleyici: kriz sırasında hangi sektörden hangisine "
                                        "yayılımın güçlendiğini gösterir.")
    nums["kriz_ag_modeli"] = net_model
    nums["kriz_aglari"] = {k: [{"etkileyen": j, "etkilenen": i, "etki": wv} for j, i, wv in e] for k, e in
                           crisis_edges.items()}
    nums["yayilim_gucu"] = intensity
    fig, ax = plt.subplots(figsize=(7.5, 3.2))
    ks = list(intensity)
    ax.bar(range(len(ks)), list(intensity.values()), color=["#9aa5b1"] + ["#f4a261"] * (len(ks) - 1), width=0.55)
    for x, val in enumerate(intensity.values()):
        ax.text(x, val, f"{val:.3f}", ha="center", va="bottom", fontsize=8)
    ax.set_xticks(range(len(ks)))
    ax.set_xticklabels(ks, fontsize=8)
    ax.set_ylabel("ort. toplam etki (σ)")
    ax.set_title(f"{SHORT[net_model]} (haftalık {tag()}): sektör başına toplam yayılım gücü", loc="left", fontsize=10)
    fig.tight_layout()
    save(fig, "kriz_yayilim_gucu")


def main():
    global VERI, SUB
    ap = argparse.ArgumentParser()
    ap.add_argument("--veri", default="ham", choices=list(VERI_AD))
    VERI = ap.parse_args().veri
    SUB = "rapor" if VERI == "ham" else f"rapor_{VERI}"
    plots.FIG_DIR = BASE / "figures"
    t = pd.read_csv(BASE / "karsilastirma.csv")
    nums = {"veri": VERI, "ayrim": vd.SPLIT, "krizler": vd.CRISES, "gruplar": GROUPS}
    fig_training(nums)
    print("eğitim eğrileri tamam", flush=True)
    fig_compare(t, nums)
    res = fig_networks(t, nums)
    print("ağlar tamam:", {f: r["model"] for f, r in res.items()}, flush=True)
    fig_crisis(t, nums, res["haftalik"]["model"])
    g = t[(t.veri == VERI) & (t.hedef == "getiri")]
    if len(g):
        nums["getiri"] = g[g.bolum.isin(["dogrulama", "test"]) & ~g.model.isin(["egitim_ort"])][
            ["frekans", "bolum", "model", "r2", "ort_mse_degisim", "ort_dm_p_iyi", "har_mse_degisim"]].to_dict(
            orient="records")
    out = BASE / ("rapor_sayilar.json" if VERI == "ham" else f"rapor_sayilar_{VERI}.json")
    write_json(out, nums)
    print(f"Bitti: {BASE / 'figures' / SUB}  ·  {out.name}", flush=True)


if __name__ == "__main__":
    main()
