"""out/15_tablo.csv (ve out/16_tablo.csv) → okunur Markdown tabloları (out/15_rapor_tablolari.md).

Hücre biçimi:  +x,x% [alt, üst] p=… q=…
  + işareti: model, karşılaştırılan modelden daha az hata veriyor (yüzde iyileşme = 1 − hata oranı).
  [alt, üst]: farkın %95 güven aralığı (HAC, Bartlett). p: tek yönlü Diebold–Mariano (HAC). q: Benjamini–Hochberg
  (aynı girdi, sıklık, gecikme, ayrım, test parçası ve ölçüde bütün modeller bir aile).
Kullanım: python 15b_rapor_tablolari.py [15|16]
"""

import sys

import numpy as np
import pandas as pd

from yardimci import OUT

def md(d, index=False):
    """DataFrame → Markdown (tabulate gerekmez)."""
    if index:
        d = d.reset_index().rename(columns={"index": "Model"})
    satir = ["| " + " | ".join(map(str, d.columns)) + " |", "|" + "---|" * len(d.columns)]
    satir += ["| " + " | ".join("" if (isinstance(v, float) and np.isnan(v)) else str(v) for v in r) + " |" for r in d.itertuples(index=False)]
    return "\n".join(satir)


PARCALAR = ("tum", "kriz", "normal", "normal_esit")
AD = {"tum": "bütün test", "kriz": "kriz haftaları", "normal": "normal haftalar", "normal_esit": "eşit uzunlukta normal"}


def hucre(r, baz):
    iy = r.get(f"iyilesme_{baz}")
    if iy is None or not np.isfinite(iy):
        return "–"
    p, q = r.get(f"p_{baz}"), r.get(f"q_{baz}")
    s = f"{iy * 100:+.1f}% [{r[f'ga_alt_{baz}'] * 100:+.1f}, {r[f'ga_ust_{baz}'] * 100:+.1f}]"
    if np.isfinite(p):
        s += f" p={p:.2f}" + (f" q={q:.2f}" if np.isfinite(q) else "")
    return s.replace(".", ",")


def etiket(m, W, secilen):
    return f"{m} (ağırlıksız)" if W == 1 else f"{m} (kriz ağırlıklı, W={W})"


def tablo_md(t, baz, olcu, parcalar=PARCALAR):
    g = t[(t.olcu == olcu) & t.segment.isin(parcalar)]
    sat = []
    for (m, W), x in g.groupby(["model", "W"], sort=False):
        r = {"Model": etiket(m, W, None)}
        for s in parcalar:
            y = x[x.segment == s]
            r[AD[s]] = hucre(y.iloc[0].to_dict(), baz) if len(y) else "–"
        sat.append(r)
    d = pd.DataFrame(sat)
    return md(d) if len(d) else ""


def ham_kayip_md(t, olcu):
    g = t[(t.olcu == olcu) & t.segment.isin(PARCALAR)]
    d = g.pivot_table(index=["model", "W"], columns="segment", values="kayip", sort=False)[list(PARCALAR)]
    d.columns = [AD[c] for c in d.columns]
    d.index = [etiket(m, W, None) for m, W in d.index]
    return md(d.round(4), index=True).replace(".", ",")


def kriz_md(t, baz, olcu="QLIKE", modeller=None):
    g = t[(t.olcu == olcu) & t.segment.str.startswith("kriz:")]
    if modeller:
        g = g[g.model.isin(modeller)]
    sat = []
    for seg, x in g.groupby("segment", sort=True):
        r = {"Kriz": seg.replace("kriz:", "").replace("|kaynak:", " / kaynak sütunu: "), "hafta": int(x.n.iloc[0])}
        for (m, W), y in x.groupby(["model", "W"], sort=False):
            r[etiket(m, W, None)] = hucre(y.iloc[0].to_dict(), baz)
        sat.append(r)
    return md(pd.DataFrame(sat)) if sat else ""


def burcu_md(t):
    """Burcu Hoca tablosu: tek model (iTransformer), piyasa etkisini ele alma yolları. Hepsi haftalık, HAR 1/4/13, W=1, ayrım 2012."""
    b = t[((t.tablo == "burcu") | ((t.tablo == "ana") & (t.girdi == "ham"))) & (t.siklik == "haftalik") & (t.lag == "A")
          & (t.varyant.astype(str) == "2012") & (t.W == 1) & t.model.isin(["HAR+ortak", "iTransformer"])]
    sat = []
    for girdi in ("ham", "ff3", "capm", "ham+ads"):
        x = b[b.girdi == girdi]
        if x.empty:
            continue
        for olcu in ("QLIKE", "MSE"):
            r = {"Girdi": {"ham": "ham", "ff3": "FF3 artığı", "capm": "CAPM artığı", "ham+ads": "ham + ADS (50. sütun)"}[girdi], "Ölçü": olcu}
            for s_ in ("tum", "kriz", "normal"):
                y = x[(x.olcu == olcu) & (x.segment == s_) & (x.model == "iTransformer")]
                r[f"iT / HAR+ortak, {AD[s_]}"] = hucre(y.iloc[0].to_dict(), "HARortak") if len(y) else "–"
            sat.append(r)
    return md(pd.DataFrame(sat)) if sat else ""


def main(kaynak="15"):
    t = pd.read_csv(OUT / f"{kaynak}_tablo.csv")
    cikti = []
    for (tablo, girdi, siklik, h, lag, varyant), x in t.groupby(["tablo", "girdi", "siklik", "h", "lag", "varyant"], sort=False):
        cikti.append(f"\n### {tablo} · girdi={girdi} · {siklik} (h={h}) · HAR gecikmesi {'1/4/13' if lag == 'A' else '1/4/52'} "
                     f"(2 haftalıkta eşdeğer dönem sayıları) · ayrım {varyant}\n")
        for olcu in ("MSE", "QLIKE"):
            cikti.append(f"\n**{olcu}, ortalama hata (düşük iyi)**\n\n{ham_kayip_md(x, olcu)}\n")
            for baz, ad in (("HAR", "ağırlıksız HAR'a göre"), ("HARortak", "ağırlıksız HAR+ortak'a göre"),
                            ("kendiW1", "kendi ağırlıksız haline göre")):
                md = tablo_md(x, baz, olcu)
                if md:
                    cikti.append(f"\n**{olcu}: iyileşme, {ad}**\n\n{md}\n")
        kr = kriz_md(x, "HARortak", "QLIKE", modeller=["HAR+ortak", "iTransformer", "PatchTST"])
        if kr and girdi == "ham" and varyant == "2012":
            cikti.append(f"\n**QLIKE: kriz kimliği bazında, ağırlıksız HAR+ortak'a göre (n < 8 hafta ise p yok)**\n\n{kr}\n")
    if kaynak == "15":
        cikti.append("\n### Burcu Hoca tablosu: piyasa etkisini ele alma yolları (iTransformer, haftalık, HAR 1/4/13, ayrım 2012)\n\n" + burcu_md(t) + "\n")
    (OUT / f"{kaynak}_rapor_tablolari.md").write_text("\n".join(cikti), encoding="utf-8")
    print(len("".join(cikti)), "karakter")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "15")
