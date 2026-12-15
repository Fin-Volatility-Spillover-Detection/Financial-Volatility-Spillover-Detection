# Train / Validation / Test Split

**Proposal:** keep the existing split and start training in July 1969 (first date with all 49 sectors).

| Split | Period | Weeks | Crisis weeks* | Crises inside |
|---|---|---|---|---|
| **Train** | 1969-07-01 – 2012-12-31 | ~2270 (76%) | 17% | 1973–74, Volcker, 1987, Gulf War, Asia, LTCM, dot-com, 2008, euro crisis |
| **Validation** | 2013-01-01 – 2018-12-31 | ~313 (11%) | 23% | Taper tantrum, 2014–16 oil collapse, China 2015–16 |
| **Test** | 2019-01-01 – 2026-09-30 | ~404 (13%) | 16% | COVID, 2020 oil price war, 2022, 2023 banks, 2025 tariffs, 2026 Iran |

\*v0 crisis labels (`crisis = 1`).

## Why

- **No crisis is cut by a split boundary.** The 2012 and 2018 boundaries do not fall inside any crisis.
- **Train holds the most severe crises**, including 2008 and 1973–74.
- **Test is rich:** seven different crisis types, with a calm year (2019) at the start for comparison.
- **Weak point:** validation crises are moderate, so a crisis weight chosen there may be conservative. State this in the report.

## Rules

1. The DY graph and normalization statistics are computed **from train only**.
2. Hyperparameters are chosen on validation. Then every model (HAR included) is **refit on train + validation (1969–2018)** and evaluated on test.
3. No embargo is needed for one-step-ahead forecasts.
4. The test set is opened **only once, at the end**.
5. The same dates apply to daily and weekly data.
