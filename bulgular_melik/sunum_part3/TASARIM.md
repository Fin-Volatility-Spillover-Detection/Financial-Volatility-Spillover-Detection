# Part 3 (Melik) — slide design

> 30 Nov 2026. Mid presentation, 02.12.2026. Talk time ≤ 2 minutes, 5 slides.
> Content source: `bulgular_melik/GRAF_CALISMALARI_RAPORU.md` (all numbers from the test period 2019–2026 unless noted).

## Intent

- **Part 1 (Alperen)** ends with: "Linear models found no consistent link between sectors. Next: can deep learning capture what they miss?"
- **Part 3** shows the graph and transformer work and its results in depth, then closes the talk with what we learned and what comes next. Professor's requests from the meeting:
  - a table of models and results,
  - no "failed" wording,
  - literature context,
  - challenges and plans.

## Approach (chosen: A)

| | Approach | Trade-off |
|---|---|---|
| **A (chosen)** | Story arc: what we tried → paper models vs our baseline → same-week links → transformer → conclusion | Alternates fast and detailed slides; one message per slide |
| B | One big results table + 2 detail slides + closing | Fewer slides, weaker visuals, main message diluted |
| C | One slide per model | No story, does not fit 2 minutes |

## Decisions

- **Language:** English only. No Turkish text in slides or notes.
- **Base:** a new deck that copies Part 1's look exactly, built as a separate file so we can merge later.
  - Same frame: three thin stripes (navy, orange, red), GTU logo top right, footer `www.gtu.edu.tr · CSE496 – Mid Presentation · 02.12.2026 · page`.
  - Fonts: Plus Jakarta Sans (text) and JetBrains Mono (labels, numbers).
  - Colors: text 111111, accent red C1203B, grey B9B8B3.
  - Title 30 pt, message line 23 pt with the key phrase in red, labels 13 pt mono caps, body 14–16 pt.
- **Charts:** redrawn in Part 1's style (black bars, grey for non-significant results, red highlight), not our matplotlib images.
- **Page numbers:** 8–12, continuing Part 1. To be renumbered when Part 2's slide count is known.
- **Speaker notes:** English, timed to 2:00 in total.

## Slides

### 1. What we tried *(fast, ~15 s)*

- **Title:** Graph models.
- **Message:** We tested every kind of sector network against **one fair baseline**.
- **Table** (columns: NETWORK · MODEL · RESULT):

| Network | Model | Result vs HAR + common |
|---|---|---|
| Learned from past weeks | Neural Granger, Lasso-VAR | up to 0.2% less error (p > 0.1) |
| From the papers: spillover (DY), correlation, graphical lasso | GHAR, GNNHAR, DCRNN | up to 1.0% less error (p > 0.05) |
| Same-week links | partial correlation, LiNGAM, Rigobon | 35 of 66 links significant |
| Sector clusters | block graph GHAR / GNNHAR | up to 0.4% less error (p > 0.1) |
| Learned by attention | iTransformer | 3.6–4.1% less error (whole model) |

- Results are numeric and in neutral ink (no red, no "no gain" wording). Test 2019–26, 1 week ahead. "Up to" is the best of the listed models; error is MSE for the first row and QLIKE for the forecasting rows below it.
- **Footer line:** Fair test means three things:
  - beat **HAR + common** on unseen 2019–26 data,
  - Diebold–Mariano p < 0.05,
  - the real graph beats the same graph with shuffled sector names.

### 2. Paper models vs. our baseline *(detailed, ~35 s)*

- **Title:** Graph models.
- **Message:** Graph models beat HAR as the papers report, **but common volatility alone does the same**.
- **Left, bar chart.** Error reduction vs HAR (QLIKE, 12 groups, 1 week ahead):

| Model | Reduction | Bar colour |
|---|---|---|
| HAR + common (no network) | 6.6% | red highlight |
| GHAR, graphical lasso (paper setup) | 7.2% | black |
| GNNHAR (paper setup) | 5.2% | black |
| GNNHAR + common | 7.6% | black |
| GNNHAR, full graph (everyone linked equally) | 7.1% | black |

- **Right, three facts** (mono label + one line each):
  - **MAIN TEST:** GNNHAR vs HAR + common: 1.0% less error, p = 0.24.
  - **SHUFFLED GRAPH:** same gain with sector names shuffled (p = 0.62).
  - **PAPER 1'S GRAPH:** the spillover (DY) graph makes forecasts 1.5–3.3% worse.
- **Footnote:** Papers report ~3.6% (Son et al., 2023) and ~4% (Zhang et al., 2025) over HAR. Neither tests a common-volatility baseline.

### 3. Same-week links *(fast, ~20 s)*

- **Title:** Same-week links.
- **Message:** Sectors in the same sub-industry move together, **but the direction cannot be identified** from weekly data.
- **Left, WHO MOVES WITH WHOM.** Partial correlation of shocks after removing the market, 1985–2012 → 2013–26:

| Pair | 1985–2012 | 2013–26 |
|---|---|---|
| Hardware – Chips | 0.19 | 0.12 |
| Steel – Mining | 0.18 | 0.19 |
| Banks – Finance | 0.12 | 0.25 |
| Aerospace – Defense | 0.12 | 0.22 |

- **Right, WHICH DIRECTION.** Two stat callouts:
  - **0 / 35:** links with a reliable direction (Rigobon).
  - **1 of 2:** LiNGAM directions that repeat across the two halves.
- **Bottom line:** 77% of weekly co-movement happens on the same day. Direction needs intraday data.

### 4. Transformers *(~30 s)*

- **Title:** Transformers.
- **Message:** Transformers **beat HAR + common**: 3–4% less error, 6–7% four weeks ahead.
- **Charts:** error reduction vs HAR + common (QLIKE, test), 12 groups / 49 sectors, one week ahead (left) and four weeks ahead (right). Source: `asama1_sonuc.csv`.
- **Footnote:** best single model: iTransformer without the HAR base, 49 sectors, 5.1% (8.3% at four weeks).
- **Three facts:**
  - **THREE VARIANTS:** all beat HAR + common (p < 0.01 one week ahead, p < 0.05 four weeks ahead).
  - **52 WEEKS:** chosen look-back in every model; HAR + common uses 13.
  - **NEXT: SECTOR-AWARE ATTENTION:** give each sector an identity so attention can learn specific sector pairs.
- **Do not claim** that the gain does or does not come from other sectors, or show the attention map. A planted-effect check (1 Dec 2026) showed that the current setup (no sector identity, zero-initialised output on top of HAR + common) cannot detect a known sector-to-sector effect.

### 5. Conclusion and next steps *(fast, ~15 s)*

- **Title:** Conclusion.
- **Message:** Sectors **share** volatility; we found **no stable sector-to-sector channel**.
- **Three columns:**

| WHAT WORKS | WHAT WE DID NOT FIND | NEXT |
|---|---|---|
| Own past, up to a year | Stable pairwise links | Event study: sector-specific shocks with a known source |
| Common market volatility | Direction of same-week effects | Long-HAR baseline (26 / 52 weeks) |
| Nonlinear models (transformer, full-graph GNN) | A crisis-specific network | News / text features for external events |

- **Bottom line (challenges):** low signal-to-noise, a dominant common factor, few crises, weekly resolution.

## Speaker notes (target 2:00)

| Slide | Time |
|---|---|
| 1 | 0:15 |
| 2 | 0:35 |
| 3 | 0:20 |
| 4 | 0:35 |
| 5 | 0:15 |

Each note is written to be read at a normal pace.

## Changes after approval

- **Figures** (user request: use our own charts). Redrawn from the analysis outputs in English and in Part 1's palette by `grafikler_sunum.py` → `png/`:
  - slide 2: bars vs HAR + real-vs-shuffled graphs,
  - slide 3: same-week links in two periods,
  - slide 4: transformer bars, one and four weeks ahead (attention map removed on 1 Dec 2026),
  - slide 5: total spillover over time with weak-economy periods.
- **Speaker notes** shortened to about 240 words in total (≈ 2 minutes at a normal pace).
- **Build:** `node build.js` produces `Volatility Spillover – Part 3 (Melik).pptx`. The `.pdf` is a preview exported from PowerPoint.
