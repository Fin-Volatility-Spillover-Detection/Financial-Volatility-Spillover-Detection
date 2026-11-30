# Part 3 (Melik): talk script

> Mid presentation, 02.12.2026. Total ≈ 2 minutes at a normal pace. Bold = stress. Slides: `Volatility Spillover – Part 3 (Melik).pptx`.

## Slide 8 · Graph models (~15 s)

Thank you, [previous speaker]. The linear models found no link between sectors, so I moved to **graph models**: models that are given, or learn, a map of which sector affects which.

I tried every kind of network: learned from data, taken from the papers, same-week links, sector clusters, and transformer attention. Every one had to pass **one fair test**: beat HAR plus common volatility on unseen data.

## Slide 9 · Graph models from the literature (~35 s)

First, the graph models from two recent papers. Like the papers, they beat HAR by **five to eight percent**.

But look at the red bar: adding only the common volatility, **with no network at all**, gives the same gain. A graph that links every sector equally does just as well.

On the right, the black diamonds are the real graphs, and the grey bars are the same graphs with **shuffled sector names**. The real graphs are no better, and the spillover graph from the first paper even makes forecasts worse.

Only one graph beats our baseline: the full graph, where every sector is linked equally. That is a **nonlinear average**, about three and a half percent better in 49 sectors. So the gain in these papers comes from **common volatility, not from specific links**.

## Slide 10 · Same-week links (~20 s)

These models only look at past weeks, so I also looked **inside the same week**.

**35 of 66** group pairs are clearly linked in the same week. The strongest are inside sub-industries, like banks and finance or steel and mining, and they hold in both periods. Adding the sub-industry average explains these shocks **1.3 percent better**.

But we **cannot tell which one moves first**: **77 percent** of this co-movement happens on the same day.

## Slide 11 · Transformers (~35 s)

Finally, transformers. They are the **first models to beat HAR plus common**: about four percent one week ahead, and six to eight percent four weeks ahead. The best single model, iTransformer on its own in 49 sectors, reaches five percent, partly by learning the common factor through attention.

But a version that can only look at itself, and PatchTST, which sees each sector alone, **gain just as much**.

The gain comes from each sector's **own past year**; HAR uses only thirteen weeks.

And the attention map on the right is almost flat: every sector pays about the same attention to every other. The cross-sector part is, again, **just an average**.

## Slide 12 · Conclusion (~20 s)

To conclude: our forecasts are good. HAR alone explains **35 to 44 percent** of test variance, and transformers cut the error by **about ten percent** against HAR. Sectors **share volatility**: spillover rises from 65 to 76 percent in weak economies, but almost all of it is the common factor. We found **no stable sector-to-sector channel**.

Next, we will study **sector-specific events with a known source**, a long-HAR baseline, and news features.

Thank you. We are happy to take your questions.

## Delivery tips

- **Point at the charts.** On slides 9 and 11, point to the chart as you say "look at the red bar" and "on the right". These two slides carry the main message.
- **Round the numbers.** Say "about four percent", not "3.6 percent".
- **Manage the time.** Keep slide 10 short and give the time to slides 9 and 11. If time runs out, say only the first two sentences of slide 12.

## Likely questions

**"Why didn't graph models work if the papers say they do?"**
They do beat HAR, as in the papers. We added a stronger baseline with common volatility and a shuffled-graph test. Neither paper does that.

**"So is the transformer result a success?"**
Yes. It is the first model to beat our baseline. But the gain comes from a longer own history, not from other sectors.

**"Why not daily data?"**
Most co-movement happens within the same day, so daily data would not reveal the direction either. That would need intraday data.
