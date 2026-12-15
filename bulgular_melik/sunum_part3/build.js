// Part 3 (Melik) slides, copying Part 1's frame (stripes, GTU logo, footer, fonts, colors). English only.
// Run: node build.js   (pptxgenjs from ../../.superpowers/sunum/node_modules)   Figures: python grafikler_sunum.py first.
const path = require("path");
const pptxgen = require(path.join(__dirname, "../../.superpowers/sunum/node_modules/pptxgenjs"));

const PNG = (f) => path.join(__dirname, "png", f);
const OUT = path.join(__dirname, "Volatility Spillover – Part 3 (Melik).pptx");
const FIRST_PAGE = 8; // renumber after merging with Part 2
const INK = "111111", RED = "C1203B", GREY = "B9B8B3", MUTED = "444444", LABEL = "333333", NAVY = "1A2A63";
const SANS = "Plus Jakarta Sans", MONO = "JetBrains Mono";

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.33 x 7.5 in, same as Part 1
pres.title = "Volatility Spillover – Part 3";

function frame(slide, page, title, message) {
  slide.background = { color: "FFFFFF" };
  slide.addImage({ path: PNG("gtu_logo.png"), x: 11.64, y: 0.153, w: 1.472, h: 0.917, altText: "Gebze Technical University logo" });
  [["1A2A63", 1.17], ["EE8012", 1.23], ["C1203B", 1.29]].forEach(([c, y]) =>
    slide.addShape(pres.shapes.RECTANGLE, { x: 0, y, w: 13.333, h: 0.02, fill: { color: c }, line: { color: c, width: 0 } }));
  slide.addText(title, { x: 0.31, y: 0.45, w: 11.3, h: 0.51, fontFace: SANS, fontSize: 30, bold: true, color: INK,
    charSpacing: -0.5, margin: 0, isTextBox: true });
  slide.addText(message, { x: 0.5, y: 1.53, w: 12.7, h: 0.4, fontFace: SANS, fontSize: 23, bold: true, color: INK,
    charSpacing: -0.5, margin: 0, isTextBox: true, valign: "top" });
  const foot = { y: 7.12, h: 0.23, fontFace: SANS, fontSize: 12, margin: 0, isTextBox: true };
  slide.addText("www.gtu.edu.tr", { ...foot, x: 0.22, w: 2.15, color: NAVY });
  slide.addText("CSE496 – Mid Presentation", { ...foot, x: 7.27, w: 3.29, color: MUTED });
  slide.addText("02.12.2026", { ...foot, x: 10.75, w: 1.17, color: MUTED });
  slide.addText(String(page), { ...foot, x: 12.17, w: 0.89, color: MUTED, align: "right" });
}

const msg = (...parts) => parts.map(([t, red]) => ({ text: t, options: red ? { color: RED } : {} }));
const label = (slide, text, x, y, w, color = LABEL) =>
  slide.addText(text, { x, y, w, h: 0.24, fontFace: MONO, fontSize: 13, bold: true, color, margin: 0, isTextBox: true });
const rule = (slide, x, y, w, color = INK, width = 1) =>
  slide.addShape(pres.shapes.LINE, { x, y, w, h: 0, line: { color, width } });
const body = (slide, text, x, y, w, h, opts = {}) =>
  slide.addText(text, { x, y, w, h, fontFace: SANS, fontSize: 15, color: INK, margin: 0, isTextBox: true, valign: "top", ...opts });
const fs = require("fs");
function img(slide, f, x, y, w, h, alt) { // fit inside the box, keep the PNG's aspect ratio (no stretching)
  const buf = fs.readFileSync(PNG(f));
  const ar = buf.readUInt32BE(16) / buf.readUInt32BE(20);
  const [iw, ih] = w / h > ar ? [h * ar, h] : [w, w / ar];
  slide.addImage({ path: PNG(f), x, y, w: iw, h: ih, altText: alt });
}
function facts(slide, items, y) { // Part 1 style: rule, mono label, one line
  const w = 3.95, gap = 0.24;
  items.forEach(([lab, text, red], i) => {
    const x = 0.5 + i * (w + gap);
    rule(slide, x, y, w);
    label(slide, lab, x, y + 0.1, w, red ? RED : LABEL);
    body(slide, text, x, y + 0.42, w, 0.62, { fontSize: 14 });
  });
}
function callout(slide, text, y) { // Part 1 style red bar + bold line
  slide.addShape(pres.shapes.RECTANGLE, { x: 0.5, y, w: 0.05, h: 0.36, fill: { color: RED }, line: { color: RED, width: 0 } });
  body(slide, text, 0.68, y + 0.02, 12.1, 0.34, { fontSize: 16, bold: true });
}

// ------------------------------------------------------------------ 1. What we tried
{
  const s = pres.addSlide();
  frame(s, FIRST_PAGE, "Graph models", msg(["We tested every kind of sector network against "], ["one fair baseline", 1], ["."]));
  const cols = [[0.5, 4.9, "NETWORK"], [5.55, 3.3, "MODEL"], [9.0, 3.83, "RESULT VS HAR + COMMON"]];
  cols.forEach(([x, w, t]) => label(s, t, x, 2.15, w));
  rule(s, 0.5, 2.44, 12.33);
  const rows = [ // test 2019–26, 1 week ahead; "up to" = best of the listed models
    ["Learned from past weeks", "Neural Granger, Lasso-VAR", "up to 0.2% less error", "p > 0.1"],
    ["From the papers: spillover (DY), correlation, graphical lasso", "GHAR, GNNHAR, DCRNN", "up to 1.0% less error", "p > 0.05"],
    ["Same-week links", "Partial correlation, LiNGAM, Rigobon", "35 of 66 links", "significant"],
    ["Sector clusters", "Block-graph GHAR / GNNHAR", "up to 0.4% less error", "p > 0.1"],
    ["Learned by attention", "iTransformer", "3.6–4.1% less error", "whole model"],
  ];
  rows.forEach(([n, m, r, note], i) => {
    const y = 2.52 + i * 0.6;
    body(s, n, 0.5, y, 4.9, 0.5);
    body(s, m, 5.55, y, 3.3, 0.5, { color: LABEL });
    body(s, [{ text: r, options: { bold: true, fontSize: 16 } }, { text: `  ${note}`, options: { fontSize: 12, color: MUTED } }],
      9.0, y, 3.83, 0.5);
    rule(s, 0.5, y + 0.53, 12.33, "DDDDDA");
  });
  label(s, "FAIR TEST", 0.5, 5.72, 3);
  [["1", "Beat HAR + common on unseen 2019–26 data"], ["2", "Diebold–Mariano test, p < 0.05"],
    ["3", "Real graph beats the same graph with shuffled sectors"]].forEach(([n, t], i) => {
    const x = 0.5 + i * 4.19;
    s.addText(n, { x, y: 6.06, w: 0.42, h: 0.42, shape: pres.shapes.OVAL, fill: { color: INK }, color: "FFFFFF",
      fontFace: MONO, fontSize: 14, bold: true, align: "center", valign: "middle", margin: 0 });
    body(s, t, x + 0.55, 6.04, 3.5, 0.5, { fontSize: 14 });
  });
  s.addNotes("[~15 s] Linear models found no link, so I turned to graph models. I tried every kind of sector network: learned, from the papers, same-week, clusters, and transformer attention. Each had to pass one fair test: beat HAR plus common volatility on unseen data.");
}

// ------------------------------------------------------------------ 2. Paper models vs baseline
{
  const s = pres.addSlide();
  frame(s, FIRST_PAGE + 1, "Graph models from the literature",
    msg(["Graph models beat HAR as the papers report, "], ["but common volatility alone does the same", 1], ["."]));
  label(s, "ERROR REDUCTION VS HAR · TEST 2019–26 · 12 GROUPS", 0.5, 2.15, 6.6);
  img(s, "s2_vs_har.png", 0.5, 2.5, 6.4, 2.45, "Bar chart: HAR plus common volatility reduces error by 6.6%, graph models by 5.2 to 7.6%, a full graph by 7.1%.");
  label(s, "REAL GRAPH VS SHUFFLED SECTORS", 7.25, 2.15, 5.5);
  img(s, "s2_placebo.png", 7.25, 2.45, 5.55, 3.15, "Dot chart: real graphs gain no more than graphs with shuffled sectors; DY graphs make forecasts worse.");
  body(s, [{ text: "Only the full graph beats HAR + common: ", options: { bold: true } },
    { text: "3.4% less error in 49 sectors (p < 0.001), a nonlinear common factor" }], 0.5, 5.05, 6.6, 0.45, { fontSize: 13 });
  facts(s, [
    ["MAIN TEST", "GNNHAR vs HAR + common: 1.0% less error, p\u00a0=\u00a00.24"],
    ["SHUFFLED GRAPH", "Same gain with sector names shuffled (p = 0.62)"],
    ["PAPER 1'S GRAPH", "Its DY spillover graph: forecasts 1.5–3.3% worse"],
  ], 5.68);
  body(s, "Papers report ~3.6% (Son et al., 2023) and ~4% (Zhang et al., 2025) over HAR. Neither tests a common-volatility baseline.",
    0.5, 6.78, 12.33, 0.28, { fontSize: 12, color: MUTED });
  s.addNotes("[~35 s] The two papers' graph models beat HAR by five to eight percent, just as reported. But adding only common volatility, with no network, gives the same gain, and a graph linking everyone equally does as well. Graphs with shuffled sector names do as well as the real ones, and paper one's spillover graph even hurts. Only a full graph, a nonlinear average, beats our baseline. So the gain comes from common volatility, not from specific links.");
}

// ------------------------------------------------------------------ 3. Same-week links
{
  const s = pres.addSlide();
  frame(s, FIRST_PAGE + 2, "Same-week links",
    msg(["Sectors in the same sub-industry move together, "], ["but the direction cannot be identified", 1], ["."]));
  label(s, "WHO MOVES WITH WHOM · 49 SECTORS", 0.5, 2.15, 6.3);
  img(s, "s3_pairs.png", 0.5, 2.45, 5.9, 3.95, "Scatter of same-week links in 1985–2012 versus 2013–2026; the strongest pairs are inside sub-industries and persist.");
  label(s, "STRONGEST LINKS PERSIST", 7.1, 2.15, 5.7);
  rule(s, 7.1, 2.44, 5.73);
  body(s, "Banks–Finance, Steel–Mining, Hardware–Chips, Aerospace–Defense: same sub-industry, linked in both periods. Weaker links change from period to period.",
    7.1, 2.55, 5.73, 0.95, { fontSize: 14 });
  label(s, "WHICH DIRECTION?", 7.1, 3.62, 5.7);
  rule(s, 7.1, 3.91, 5.73);
  [["35 of 66", "significant same-week links (12 groups)"], ["77%", "of co-movement happens on the same day"]].forEach(([n, t], i) => {
    const x = 7.1 + i * 2.95;
    s.addText(n, { x, y: 4.02, w: 2.75, h: 0.75, fontFace: MONO, fontSize: 38, bold: true, color: INK, margin: 0, isTextBox: true });
    body(s, t, x, 4.8, 2.7, 0.6, { fontSize: 13, color: LABEL });
  });
  body(s, "So weekly data cannot show which sector moves first: two methods (LiNGAM, Rigobon) give no stable direction.",
    7.1, 5.5, 5.73, 0.6, { fontSize: 14 });
  callout(s, "Adding the sub-industry average explains same-week shocks 1.3% better (p < 0.001).", 6.55);
  s.addNotes("[~20 s] Inside the same week, 35 of 66 group pairs are clearly linked, strongest within sub-industries like banks and finance, and the sub-industry average explains shocks 1.3 percent better. But which one moves first cannot be seen: 77 percent of co-movement happens on the same day.");
}

// ------------------------------------------------------------------ 4. Transformers
{
  const s = pres.addSlide();
  frame(s, FIRST_PAGE + 3, "Transformers",
    msg(["Transformers "], ["beat HAR + common", 1], [": 3–4% less error, 6–7% four weeks ahead."]));
  label(s, "ERROR REDUCTION VS HAR + COMMON · TEST · 1 WEEK AHEAD", 0.5, 2.15, 7.0);
  img(s, "s4_transformer.png", 0.5, 2.5, 6.6, 2.75, "Bar chart, one week ahead: iTransformer reduces error by 3.6 and 4.1%, self-only iTransformer by 3.7 and 2.9%, PatchTST by 4.2 and 3.3%.");
  label(s, "SAME · 4 WEEKS AHEAD", 7.75, 2.15, 5.1);
  img(s, "s4_transformer_h4.png", 7.75, 2.5, 5.08, 2.75, "Bar chart, four weeks ahead: iTransformer reduces error by 6.7 and 7.3%, self-only iTransformer by 6.5 and 5.7%, PatchTST by 7.3 and 6.3%.");
  body(s, "Best single model: iTransformer without the HAR base, 49 sectors, 5.1% (8.3% at four weeks)",
    0.5, 5.4, 12.33, 0.3, { fontSize: 12, color: MUTED });
  facts(s, [
    ["THREE VARIANTS", "All beat HAR + common (p < 0.01 one week ahead, p < 0.05 four weeks ahead)"],
    ["52 WEEKS", "Chosen look-back in every model; HAR + common uses 13"],
    ["NEXT: SECTOR-AWARE ATTENTION", "Give each sector an identity so attention can learn specific sector pairs", true],
  ], 5.85);
  s.addNotes("[~30 s] Transformers also beat HAR plus common: about three to four percent one week ahead, and six to seven percent four weeks ahead. All three versions do it, using up to a full year of history, where HAR uses thirteen weeks. Next, we will give the attention a sector identity, so it can learn specific sector pairs.");
}

// ------------------------------------------------------------------ 5. Conclusion
{
  const s = pres.addSlide();
  frame(s, FIRST_PAGE + 4, "Conclusion",
    msg(["Sectors share volatility; we found "], ["no stable sector-to-sector channel", 1], ["."]));
  label(s, "TOTAL SPILLOVER OVER TIME · DY · 12 GROUPS", 0.5, 2.15, 7);
  img(s, "s5_dy_ads.png", 0.5, 2.45, 7.0, 2.35, "Line chart: total spillover rises in weak-economy periods such as 2008 and 2020; after removing the common factor it stays flat near 25%.");
  body(s, [{ text: "Spillover rises in weak economies: ", options: { bold: true } },
    { text: "65% → 76% (p ≈ 0.02), correlation with ADS −0.63. Without the common factor it stays flat." }],
    0.5, 4.88, 7.0, 0.45, { fontSize: 12 });
  const lists = [["WHAT WORKS", [["Own past: ", "HAR explains 35–44% of test variance"], ["Common volatility: ", "4–8% less error than HAR"], ["Transformers: ", "9–11% less error than HAR"]], INK],
    ["WHAT WE DID NOT FIND", ["Stable pairwise links", "Direction of same-week effects", "A crisis-specific network"], RED]];
  lists.forEach(([lab, items, c], i) => {
    const y = 2.15 + i * 1.6;
    label(s, lab, 7.95, y, 4.9, c === RED ? RED : LABEL);
    rule(s, 7.95, y + 0.29, 4.88);
    s.addText(items.flatMap((t, k) => Array.isArray(t)
      ? [{ text: t[0], options: { bullet: true, bold: true } }, { text: t[1], options: { breakLine: k < items.length - 1 } }]
      : [{ text: t, options: { bullet: true, breakLine: k < items.length - 1 } }]),
      { x: 7.95, y: y + 0.37, w: 4.88, h: 1.05, fontFace: SANS, fontSize: 14, color: INK, margin: 0, isTextBox: true,
        valign: "top", paraSpaceAfter: 3 });
  });
  label(s, "NEXT", 0.5, 5.52, 3);
  rule(s, 0.5, 5.81, 12.33);
  [["Event study", "Sector-specific shocks with a known source"], ["Long-HAR baseline", "Add 26- and 52-week averages to HAR"],
    ["News and text features", "External events the prices alone miss"]].forEach(([h, t], i) => {
    const x = 0.5 + i * 4.19;
    body(s, [{ text: h, options: { bold: true, breakLine: true } }, { text: t, options: { color: LABEL } }], x, 5.92, 3.95, 0.7, { fontSize: 14 });
  });
  body(s, "Challenges: low signal-to-noise · a dominant common factor · few crises · weekly resolution",
    0.5, 6.75, 12.33, 0.28, { fontSize: 12, color: MUTED });
  s.addNotes("[~15 s] To conclude: our forecasts are good, transformers cut the error by about ten percent against HAR, and sectors share volatility, more in bad times, but almost all of it is the common factor. Next: event studies, a long-HAR baseline and news features. Thank you.");
}

pres.writeFile({ fileName: OUT }).then((f) => console.log("written:", f));
