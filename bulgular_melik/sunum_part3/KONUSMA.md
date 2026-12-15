# Part 3 (Melik): talk script

> Mid presentation, 02.12.2026. About 290 words: 2 minutes at a normal pace. Bold = stress. Slides: `Volatility Spillover – Part 3 (Melik).pptx`.

## Slide 8 · Graph models (~15 s)

Thank you. The linear models found no link between sectors, so I moved to **graph models**. I tried every kind of sector network: learned from data, taken from the papers, same-week links, sector clusters, and transformer attention. Each had to pass **one fair test**: beat HAR plus common volatility on unseen data.

## Slide 9 · Graph models from the literature (~30 s)

The papers' graph models beat HAR by **five to eight percent**, just as reported. But look at the red bar: common volatility alone, **with no network**, gives the same gain. On the right, the real graphs do no better than graphs with **shuffled sector names**. Only a full graph, a **nonlinear average**, beats our baseline: three and a half percent in 49 sectors. So the gain comes from **common volatility, not from specific links**.

## Slide 10 · Same-week links (~20 s)

Inside the same week, **35 of 66** group pairs are clearly linked, strongest within sub-industries like banks and finance, and the sub-industry average explains shocks **1.3 percent better**. But we **cannot tell which one moves first**: **77 percent** of this co-movement happens on the same day.

## Slide 11 · Transformers (~30 s)

Transformers also **beat HAR plus common**: about **three to four percent** one week ahead, and **six to seven percent** four weeks ahead. **All three versions** do it, using up to a **full year** of history, where HAR uses thirteen weeks. Next, we will give the attention a **sector identity**, so it can learn **specific sector pairs**.

## Slide 12 · Conclusion (~20 s)

To conclude: our forecasts are good. HAR explains **35 to 44 percent** of test variance, and transformers cut the error by **about ten percent**. Sectors **share volatility**, more in weak economies, but almost all of it is the common factor. Next: **sector-specific event studies**, a long-HAR baseline, and news features. Thank you.

## Delivery tips

- **Point at the charts.** On slides 9 and 11, point to the chart as you say "look at the red bar" and "on the right". These two slides carry the main message.
- **Round the numbers.** Say "about four percent", not "3.6 percent".
- **Manage the time.** Keep slide 10 short and give the time to slides 9 and 11. If time runs out, say only the first two sentences of slide 12.

## Likely questions

**"Why didn't graph models work if the papers say they do?"**
They do beat HAR, as in the papers. We added a stronger baseline with common volatility and a shuffled-graph test. Neither paper does that.

**"So is the transformer result a success?"**
As a forecast, yes: it beats our baseline on unseen data.

**"Do the transformers use information from other sectors?"**
We cannot say yet. In the current setup the attention does not know which sector is which, so it is not a reliable test of sector links. That is our next step.

**"Why not daily data?"**
Most co-movement happens within the same day, so daily data would not reveal the direction either. That would need intraday data.
