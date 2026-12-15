You are helping build a research dataset for a university project on volatility spillovers across 49 U.S. industry sectors (Kenneth French 49-industry classification), weekly data, 1963–2026.

## TASK
List major events and crisis periods between 1963-01-01 and 2026-09-30 that plausibly caused significant shocks to U.S. equity markets or specific U.S. industries. Include U.S. and global events (wars, oil shocks, financial crises, pandemics, monetary policy shocks, trade wars, political shocks, natural disasters, tech bubbles, etc.).

## IMPORTANT RULES
1. Accuracy over quantity. Do not invent events, dates or sources. If you are unsure about an exact date, give your best estimate and set date_confidence to "low".
2. Cover the whole period evenly. Do not focus only on recent decades. Aim for at least 5 entries per decade.
3. Do not only include events because the stock market crashed; include major geopolitical, energy, health, policy and trade shocks as well.
4. Dates must be in YYYY-MM-DD format.
5. If you have web access, give a real, working source URL for each row (prefer NBER, Federal Reserve, government sites, major news archives, Wikipedia). If you cannot verify a source, write "none" instead of guessing a URL.
6. If the output is too long, stop at a complete row and write "CONTINUE?" — I will ask you to continue.

## OUTPUT
Two CSV tables, in code blocks, nothing else.

### TABLE 1: crises.csv (multi-week/multi-month crisis periods)
Columns:
```
crisis_id,name,start_date,end_date,type,origin_sector,region,severity,date_confidence,source_url,notes
```

### TABLE 2: events.csv (single-date shocks; an event may fall inside a crisis)
Columns:
```
event_id,name,date,type,origin_sector,region,severity,date_confidence,related_crisis_id,source_url,notes
```

## COLUMN DEFINITIONS
- **type**: exactly one of: financial, monetary_policy, energy_oil, geopolitical_war, pandemic_health, trade_tariff, tech_bubble, political, natural_disaster, other
- **origin_sector**: the sector where the shock most directly originated, using ONLY these codes (or "Market" if economy-wide):
  Agric, Food, Soda, Beer, Smoke, Toys, Fun, Books, Hshld, Clths, Hlth, MedEq, Drugs, Chems, Rubbr, Txtls, BldMt, Cnstr, Steel, FabPr, Mach, ElcEq, Autos, Aero, Ships, Guns, Gold, Mines, Coal, Oil, Util, Telcm, PerSv, BusSv, Hardw, Softw, Chips, LabEq, Paper, Boxes, Trans, Whlsl, Rtail, Meals, Banks, Insur, RlEst, Fin, Other
- **region**: US, Europe, Asia, MiddleEast, LatAm, Global
- **severity**: 1 = notable, 2 = major, 3 = historic
- **date_confidence**: high or low
- **end_date** (crises only): when the acute phase ended (e.g., NBER trough or a widely cited end date); explain in notes how you chose it
- **related_crisis_id** (events only): crisis_id of the crisis this event belongs to, or empty
- **notes**: one short sentence; wrap the field in double quotes
