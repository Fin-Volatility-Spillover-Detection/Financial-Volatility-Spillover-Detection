"""Her grup için LLM istemini (prompt) üretir: istemler/<grup>.md

Çalıştırma: bu klasörden `../../.venv/bin/python istem_uret.py`

İstemler İngilizcedir: LLM'ler tarih ve olay bilgisini İngilizce kaynaklardan öğrendiği için
cevap kalitesi daha yüksek olur. Aynı istem GPT ile de çalıştırılabilir.
"""

import json

from ortak import BASLANGIC_MAX, BASLANGIC_MIN, GRUPLAR, ISTEMLER, SEKTOR_ADI, TURLER

ORNEK = {
    "olay_id": "bse_us_2003",
    "ad": "First US case of mad cow disease (BSE) announced",
    "baslangic": "2003-12-23",
    "bitis": "",
    "tur": "hayvan_gida",
    "kapsam": "birkac_sektor",
    "sektorler": ["Food", "Agric", "Meals"],
    "kaynak_grup": "temel_tuketim",
    "aciklama": "USDA announces a BSE-positive cow in Washington State; major importers ban US beef.",
}

KURALLAR = f"""Rules:
1. Only events between {BASLANGIC_MIN} and {BASLANGIC_MAX}.
2. `baslangic` is the date the event first became public (announcement, first report, first day of the attack/disaster),
   in YYYY-MM-DD. If an event unfolded over time, use the first public date of the decisive news.
3. Describe only the event itself. Do NOT mention, use or rank by the stock market reaction.
   Do not include earnings announcements, analyst rating changes or ordinary price moves.
4. `sektorler` lists only sectors the event affects directly (codes from the list below).
5. `kapsam`: "tek_grup" if the direct impact is inside one group, "birkac_sektor" if it spans several groups,
   "piyasa" if it is a market-wide event.
6. `kaynak_grup`: the group where the shock originates, only when one group is clearly the origin; otherwise "".
7. `tur` must be one of: {", ".join(TURLER)}.
8. Prefer events that are well documented and have a clear date. If you are unsure of the exact day, still give your
   best date; every date is checked against an independent source afterwards.
9. Return a JSON array only, no prose."""


def sektor_tablosu(kodlar):
    return "\n".join(f"- {k}: {SEKTOR_ADI[k]}" for k in kodlar)


def grup_istemi(anahtar, ad, kodlar):
    return f"""# Prompt: {anahtar}

We study weekly volatility of 49 U.S. industry portfolios (Fama–French 49) from 1985 to 2026.
We need a list of real-world events that directly hit the following group of industries.

Group: {ad} (`{anahtar}`)
{sektor_tablosu(kodlar)}

List events that directly affected these industries in the United States: for example animal or food-safety
outbreaks, accidents and disasters, regulation and court rulings, trade measures, supply shocks, major bankruptcies or
scandals that shook the whole industry, technology shocks and strikes. Include sector-specific events that a general
crisis database would miss (example: mad cow disease for food and restaurants). Do not include general market-wide
events (wars, recessions, central bank decisions) unless this group is clearly where the shock starts.

{KURALLAR}

Output format (one object per event):
```json
{json.dumps([ORNEK], ensure_ascii=False, indent=2)}
```
"""


def genel_istemi():
    tum = [k for _, (_, ss) in GRUPLAR.items() for k in ss]
    return f"""# Prompt: genel

We study weekly volatility of 49 U.S. industry portfolios (Fama–French 49) from 1985 to 2026.
We need a list of major market-wide events with no single industry as their origin: wars and geopolitical shocks,
terror attacks, financial crises outside a single industry, central bank turning points, epidemics, large natural
disasters and trade-policy shocks.

All industry codes:
{sektor_tablosu(tum)}

{KURALLAR}

For these events `kaynak_grup` is usually "". Use `sektorler` for the industries hit most directly, or [] if the
whole market is hit evenly.

Output format (one object per event):
```json
{json.dumps([ORNEK], ensure_ascii=False, indent=2)}
```
"""


def main():
    ISTEMLER.mkdir(exist_ok=True)
    for anahtar, (ad, kodlar) in GRUPLAR.items():
        (ISTEMLER / f"{anahtar}.md").write_text(grup_istemi(anahtar, ad, kodlar), encoding="utf-8")
    (ISTEMLER / "genel.md").write_text(genel_istemi(), encoding="utf-8")
    print(f"{len(GRUPLAR) + 1} istem yazıldı: {ISTEMLER}")


if __name__ == "__main__":
    main()
