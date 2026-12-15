"""Build crisis label files (v0) from the merged LLM crisis list.

Usage:
    python build_crisis_labels.py --merged crises_merged.csv \
        --daily 49_sektor_gunluk_getiri_temiz.csv --out <out_dir> [--week-end FRI]

Outputs:
    crisis_intervals_v0.csv       one row per crisis: label, start, end, rule
    daily_crisis_labels_v0.csv    one row per trading day (dates from --daily)
    weekly_crisis_labels_v0.csv   one row per week ending on --week-end

Rules (v0, before source verification):
- Only crises found by at least 2 models and falling after 1969-07-01.
- Window = the models' common (narrowest) window = [latest start, earliest end].
- Windows longer than 182 days are cut to their first 182 days; crises whose
  acute phase comes late use a manually chosen window (MANUAL).
- Slow / structural crises are labelled `background_stress` (not used for loss weights).
- Crises with weak US impact are `excluded` for now.

To label a panel with a different calendar, import `label_index`:
    from build_crisis_labels import label_index
    labels = label_index(my_dates, intervals, freq="W-SUN")   # or "D"
"""
import argparse
import os

import pandas as pd

SCOPE = (pd.Timestamp("1969-07-01"), pd.Timestamp("2026-09-30"))
CAP_DAYS = 182

BACKGROUND = {
    "CR05": "Bretton Woods: structural monetary regime change",
    "CR11": "Volcker era: 3-year policy regime (acute parts are CR12/CR13)",
    "CR14": "Latin American debt crisis: slow-moving bank exposure",
    "CR16": "Savings and loan crisis: 5-10 year slow crisis",
    "CR43": "US-China trade war: 2-year process (acute days are in the events table)",
}
EXCLUDED = {
    "CR23": "ERM crisis: European currency crisis, weak US impact",
    "CR51": "UK gilt crisis: UK-specific, weak US impact",
}
MANUAL = {
    "CR06": ("1974-06-07", "1974-12-06", "last 6 months of the bear market to its trough (Herstatt, Franklin)"),
    "CR13": ("1982-02-12", "1982-08-12", "last 6 months of the bear market to its trough"),
    "CR34": ("2008-09-09", "2009-03-09", "acute phase: Lehman to the S&P 500 trough"),
    "CR40": ("2015-08-11", "2016-02-11", "US impact starts with the yuan devaluation"),
}


def build_intervals(merged_csv):
    c = pd.read_csv(merged_csv, dtype=str, keep_default_na=False)
    c = c[(c.scope != "out_of_scope") & (c.n_models.astype(int) >= 2)]
    rows = []
    for _, r in c.iterrows():
        cid = r.crisis_cluster_id
        a, b = pd.Timestamp(r.start_max), pd.Timestamp(r.end_min)
        if cid in BACKGROUND:
            label, rule = "background_stress", BACKGROUND[cid]
            a, b = pd.Timestamp(r.start_min), pd.Timestamp(r.end_max)      # widest window
        elif cid in EXCLUDED:
            label, rule = "excluded", EXCLUDED[cid]
        elif cid in MANUAL:
            a, b = pd.Timestamp(MANUAL[cid][0]), pd.Timestamp(MANUAL[cid][1])
            label, rule = "crisis", "manual: " + MANUAL[cid][2]
        elif (b - a).days > CAP_DAYS:
            b = a + pd.Timedelta(days=CAP_DAYS)
            label, rule = "crisis", "first 182 days of the common window"
        else:
            label, rule = "crisis", "common window of the models"
        a, b = max(a, SCOPE[0]), min(b, SCOPE[1])
        rows.append({
            "crisis_cluster_id": cid, "name": r.cluster_name, "label": label,
            "start": a.date(), "end": b.date(), "days": (b - a).days + 1,
            "type": r.type, "origin_sector": r.origin_sector, "n_models": int(r.n_models),
            "window_rule": rule,
        })
    return pd.DataFrame(rows).sort_values("start").reset_index(drop=True)


def label_index(dates, intervals, freq="D"):
    """Label any date index.

    freq="D": a day is labelled if it lies inside [start, end].
    weekly freq (e.g. "W-FRI", "W-SUN"): each date is a week-end date; the week
    is labelled if it overlaps [start, end] by at least one calendar day.
    """
    dates = pd.DatetimeIndex(pd.to_datetime(dates))
    span = pd.Timedelta(days=0 if freq == "D" else 6)
    out = pd.DataFrame({"date": dates.date, "crisis": 0, "background_stress": 0, "crisis_id": ""})
    for _, r in intervals[intervals.label != "excluded"].iterrows():
        a, b = pd.Timestamp(r.start), pd.Timestamp(r.end)
        hit = (dates >= a) & (dates - span <= b)
        col = "crisis" if r.label == "crisis" else "background_stress"
        out.loc[hit, col] = 1
        if col == "crisis":
            prev = out.loc[hit, "crisis_id"]
            out.loc[hit, "crisis_id"] = prev.where(prev == "", prev + "|") + r.crisis_cluster_id
    return out


def summary(df, date_col, unit):
    d = pd.to_datetime(df[date_col])
    for name, lo, hi in [("train", "1969-07-01", "2012-12-31"), ("val", "2013-01-01", "2018-12-31"),
                         ("test", "2019-01-01", "2026-09-30"), ("all", "1969-07-01", "2026-09-30")]:
        s = df[(d >= lo) & (d <= hi)]
        print(f"  {name:5s}: {len(s):5d} {unit}, crisis {s.crisis.sum():5d} (%{100*s.crisis.mean():.0f}), "
              f"background {s.background_stress.sum():5d} (%{100*s.background_stress.mean():.0f})")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--merged", required=True)
    p.add_argument("--daily", required=True, help="daily returns CSV with a 'Date' column")
    p.add_argument("--out", required=True)
    p.add_argument("--week-end", default="FRI")
    a = p.parse_args()
    os.makedirs(a.out, exist_ok=True)

    iv = build_intervals(a.merged)
    iv.to_csv(f"{a.out}/crisis_intervals_v0.csv", index=False)
    print("intervals:", iv.label.value_counts().to_dict())

    days = pd.to_datetime(pd.read_csv(a.daily, usecols=["Date"]).Date)
    days = days[(days >= SCOPE[0]) & (days <= SCOPE[1])]
    daily = label_index(days, iv, "D")
    daily.to_csv(f"{a.out}/daily_crisis_labels_v0.csv", index=False)
    print("daily (trading days):"); summary(daily, "date", "days")

    freq = f"W-{a.week_end}"
    weeks = pd.date_range(SCOPE[0], SCOPE[1] + pd.Timedelta(days=6), freq=freq)
    weekly = label_index(weeks, iv, freq).rename(columns={"date": "week_end"})
    weekly.to_csv(f"{a.out}/weekly_crisis_labels_v0.csv", index=False)
    print(f"weekly ({freq}):"); summary(weekly, "week_end", "weeks")


if __name__ == "__main__":
    main()
