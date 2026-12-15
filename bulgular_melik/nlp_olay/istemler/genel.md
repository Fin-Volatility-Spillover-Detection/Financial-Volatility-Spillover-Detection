# Prompt: genel

We study weekly volatility of 49 U.S. industry portfolios (Fama–French 49) from 1985 to 2026.
We need a list of major market-wide events with no single industry as their origin: wars and geopolitical shocks,
terror attacks, financial crises outside a single industry, central bank turning points, epidemics, large natural
disasters and trade-policy shocks.

All industry codes:
- Agric: Agriculture
- Food: Food Products
- Soda: Candy & Soda
- Beer: Beer & Liquor
- Smoke: Tobacco Products
- Hshld: Consumer Goods
- Toys: Recreation
- Fun: Entertainment
- Books: Printing and Publishing
- Clths: Apparel
- Txtls: Textiles
- PerSv: Personal Services
- Rtail: Retail
- Meals: Restaurants, Hotels, Motels
- Autos: Automobiles and Trucks
- Hlth: Healthcare (services)
- MedEq: Medical Equipment
- Drugs: Pharmaceutical Products
- Chems: Chemicals
- Rubbr: Rubber and Plastic Products
- Paper: Business Supplies
- Boxes: Shipping Containers
- Steel: Steel Works
- Gold: Precious Metals
- Mines: Non-Metallic and Industrial Metal Mining
- Coal: Coal
- Oil: Petroleum and Natural Gas
- Util: Utilities
- Telcm: Communication
- FabPr: Fabricated Products
- Mach: Machinery
- ElcEq: Electrical Equipment
- Aero: Aircraft
- Ships: Shipbuilding, Railroad Equipment
- Guns: Defense
- BldMt: Construction Materials
- Cnstr: Construction
- Hardw: Computers
- Softw: Computer Software
- Chips: Electronic Equipment
- LabEq: Measuring and Control Equipment
- BusSv: Business Services
- Trans: Transportation
- Whlsl: Wholesale
- Banks: Banking
- Insur: Insurance
- RlEst: Real Estate
- Fin: Trading

Rules:
1. Only events between 1985-01-01 and 2026-12-31.
2. `baslangic` is the date the event first became public (announcement, first report, first day of the attack/disaster),
   in YYYY-MM-DD. If an event unfolded over time, use the first public date of the decisive news.
3. Describe only the event itself. Do NOT mention, use or rank by the stock market reaction.
   Do not include earnings announcements, analyst rating changes or ordinary price moves.
4. `sektorler` lists only sectors the event affects directly (codes from the list below).
5. `kapsam`: "tek_grup" if the direct impact is inside one group, "birkac_sektor" if it spans several groups,
   "piyasa" if it is a market-wide event.
6. `kaynak_grup`: the group where the shock originates, only when one group is clearly the origin; otherwise "".
7. `tur` must be one of: savas_jeopolitik, finansal_kriz, para_politikasi, ticaret_politikasi, duzenleme_hukuk, salgin, hayvan_gida, enerji_arzi, dogal_afet, kaza_felaket, teknoloji, sirket_skandal_iflas, emek_grev, rekabet_birlesme.
8. Prefer events that are well documented and have a clear date. If you are unsure of the exact day, still give your
   best date; every date is checked against an independent source afterwards.
9. Return a JSON array only, no prose.

For these events `kaynak_grup` is usually "". Use `sektorler` for the industries hit most directly, or [] if the
whole market is hit evenly.

Output format (one object per event):
```json
[
  {
    "olay_id": "bse_us_2003",
    "ad": "First US case of mad cow disease (BSE) announced",
    "baslangic": "2003-12-23",
    "bitis": "",
    "tur": "hayvan_gida",
    "kapsam": "birkac_sektor",
    "sektorler": [
      "Food",
      "Agric",
      "Meals"
    ],
    "kaynak_grup": "temel_tuketim",
    "aciklama": "USDA announces a BSE-positive cow in Washington State; major importers ban US beef."
  }
]
```
