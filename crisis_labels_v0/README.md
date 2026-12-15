# Crisis Labels v0: Financial Volatility Spillover Detection

Crisis labels for the 49 U.S. industry sectors project, built from three LLM-generated lists (sources `l`, `m`, `g`). **v0 is a provisional release** so model training can start now. After source verification, v1 will replace the CSV files; code and file formats stay the same.

> **For AI assistants:** read the Task brief and the Open decisions section first. The open decisions belong to the team. **Do not pick them yourself, and do not assume a default.** If a task depends on one, stop and ask.

## Task brief

**Project question:** Does modelling cross-sector volatility spillovers as a graph improve volatility forecasts for the 49 U.S. industry sectors (Kenneth French, value-weighted), especially during crises?

**Data:** 49 sectors, daily returns, **1969-07-01 – 2026-09-30** (first date on which all 49 sectors have data). Weekly is the main frequency; daily is also run.

**Target:** sector volatility (log realized variance). The exact daily target and HAR lags are **open decisions** (see below).

**Model ladder** (all forecast one step ahead, all use the same splits and the same loss weights):
1. HAR (each sector on its own past): baseline
2. Lasso-HAR (adds other sectors' volatility): do other sectors help?
3. Graph WaveNet without a graph: does deep learning alone help?
4. Graph WaveNet with the Diebold–Yılmaz (DY) graph: **main test**
5. Graph WaveNet with a random graph of the same density: is it our graph or any graph?

**Evaluation:**
- Loss metrics: MSE and QLIKE.
- Significance: Diebold–Mariano test of each model against HAR.
- Report every result in three columns: **all test / calm (`crisis = 0`) / crisis (`crisis = 1`)**. Per-crisis results use `crisis_id`.
- Success: the DY-graph model beats HAR, the no-graph model and the random-graph model in the crisis column, with significant DM tests.

**Splits** (details in `docs/split.md`):
- Train 1969-07-01 – 2012-12-31, validation 2013 – 2018, test 2019 – 2026-09-30.
- DY graph and normalization statistics come from **train only**.
- Hyperparameters are chosen on validation; then every model is **refit on train + validation** and evaluated on test, once.

**Steps:**
1. Settle the open decisions with the team.
2. Align the label files with our daily and weekly panels (see "Daily and weekly use").
3. Run Experiment 1 (no crisis weights) for all models, weekly and daily.
4. Run Experiment 2 (crisis weights) for all models.
5. Produce the three-column results tables and DM tests.

## Open decisions (for the team)

These are intentionally left open. Each needs a team decision before the related step runs.

| # | Decision | Options | Affects |
|---|---|---|---|
| 1 | **Daily target** | squared daily return; absolute daily return; rolling 5-day realized variance; other | all daily experiments |
| 2 | **Weekly HAR lags** | e.g. 1/4/13 weeks; 1/4/52 weeks; other | HAR, Lasso-HAR (weekly) |
| 3 | **Daily HAR lags** | standard is 1/5/22 days; other | HAR, Lasso-HAR (daily) |
| 4 | **Week-end day of our weekly panel** | Friday (labels shipped as-is); other day (regenerate with `label_index`) | weekly label alignment |
| 5 | **Crisis window length** | v0 uses at most 6 months; 3 months gives ~12% crisis weeks instead of ~17% | crisis labels |
| 6 | **Single-model crises** | leave out (v0); add after source verification | crisis labels |
| 7 | **U.S.-impact filter** | keep only crises with documented direct U.S. impact; or keep all | crisis labels (v1) |
| 8 | **Events in the label files** | not included in v0; event columns could be added for analysis | event analysis |
| 9 | **Model names for `l`, `m`, `g`** | to be filled in | report, `found_by` column |

## Contents

```
README.md
docs/
  llm_prompt.md                    prompt given to all three LLMs (verbatim)
  split.md                         train / validation / test split
data/
  raw_llm/                         LLM outputs, unchanged (never edit these)
    crises_{l,m,g}.csv, events_{l,m,g}.csv
  merged/
    crises_merged.csv              58 crisis clusters with candidates from each model
    events_merged.csv              166 event clusters with candidates from each model
  labels/
    crisis_intervals_v0.csv        one row per crisis: label, start, end, rule
    daily_crisis_labels_v0.csv     one row per trading day, 1969-07-01 to 2026-09-30
    weekly_crisis_labels_v0.csv    one row per week ending Friday
scripts/
  merge_llm_event_lists.py         raw_llm/ -> merged/
  build_crisis_labels.py           merged/ -> labels/ (also usable as a module)
```

Rebuild everything:
```bash
python scripts/merge_llm_event_lists.py data/raw_llm data/merged
python scripts/build_crisis_labels.py --merged data/merged/crises_merged.csv \
    --daily <daily_sector_returns.csv> --out data/labels
```

## How the v0 labels were chosen

- Only crises found by **at least 2 of the 3 models** (single-model crises may be added after verification).
- Window = the models' **common window** (latest start, earliest end), **at most 6 months**.
- For 4 crises the acute phase comes late, so the window was set manually: 1974 bear market, 1982 bear market, 2008 (Lehman to the S&P 500 trough) and 2015–16 (from the yuan devaluation).
- 5 slow/structural crises are `background_stress`: savings and loan, Latin American debt, Volcker era, Bretton Woods, US-China trade war. **They are not used for loss weights.**
- 2 crises with weak U.S. impact are `excluded` for now: ERM 1992 and UK gilt 2022.

Every row's reason is in the `window_rule` column of `crisis_intervals_v0.csv`.

| Split | Weeks | `crisis = 1` | Trading days | `crisis = 1` |
|---|---|---|---|---|
| Train (1969-07 – 2012) | 2270 | 17% | 10978 | 16% |
| Validation (2013 – 2018) | 313 | 23% | 1510 | 22% |
| Test (2019 – 2026-09) | 404 | 16% | 1947 | 14% |

## Daily and weekly use

**Daily:** `daily_crisis_labels_v0.csv` uses the trading days of our daily return file, so it can be joined on the date column directly. A day is labelled if it lies inside a crisis window.

**Weekly:** `weekly_crisis_labels_v0.csv` uses weeks ending on **Friday**. A week is labelled if it overlaps a crisis window by at least one day. **Check that our weekly panel also ends on Friday** (open decision 4). If it does not, generate labels for the panel's own dates:

```python
from build_crisis_labels import label_index
import pandas as pd

intervals = pd.read_csv("data/labels/crisis_intervals_v0.csv")
labels = label_index(panel.index, intervals, freq="W-SUN")   # use the panel's week end; "D" for daily
```

## Weighted loss

**Rule 1:** Labels are **never model inputs**. They are used only for loss weights and evaluation; using them as input is look-ahead.

**Rule 2:** The weight comes from the label of the **target** (the day or week being predicted), not from the input window.

PyTorch (Graph WaveNet, LSTM):
```python
# y_pred, y_true: (batch, 49)    crisis: (batch,) label of the target date
w = 1.0 + (W_CRISIS - 1.0) * crisis
loss = (((y_pred - y_true) ** 2).mean(dim=1) * w).sum() / w.sum()
```

HAR / Lasso-HAR (the same weight is required for a fair comparison):
```python
model.fit(X_train, y_train, sample_weight=1 + (W_CRISIS - 1) * crisis_train)
```

## Experiments

1. **Experiment 1: `W_CRISIS = 1`** (plain training). This is the main result; finish it first, at both frequencies.
2. **Experiment 2: `W_CRISIS` in {2, 3, 5}.** Choose on validation by `(error on crisis periods + error on calm periods) / 2`. Using crisis error alone always picks the largest weight.
3. **Same weight for every model**, HAR included. Otherwise the crisis improvement cannot be attributed to the graph.
4. Always report three columns: **all test / calm / crisis**.

## Do not

- Add `crisis` to the model inputs.
- Change `W_CRISIS` (or anything else) after looking at test results.
- Use `background_stress` for loss weights.

## Next steps (v1)

- Verify every row in `data/merged/` against a source, starting with `priority = high` (mostly single-model items and crisis end dates).
- Apply the team's choices for open decisions 5–7. If a U.S.-impact filter is used, decide it from external sources, never from our own volatility data.
- Re-run both scripts; the label files are regenerated with the same format.

The label files contain **crises only**. All 166 events are in `data/merged/events_merged.csv` (open decision 8).
