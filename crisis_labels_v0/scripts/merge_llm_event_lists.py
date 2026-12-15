"""Merge crisis and event lists produced by three LLMs (sources l, m, g).

Usage:
    python merge_llm_event_lists.py <raw_dir> <out_dir>

Input:  <raw_dir>/crises_{l,m,g}.csv, <raw_dir>/events_{l,m,g}.csv
Output: <out_dir>/crises_merged.csv, <out_dir>/events_merged.csv

- Events are matched automatically: date difference <= 10 days plus name
  similarity, at most one row per source in each cluster. EVENT_FORCE_MERGE
  and EVENT_FORCE_SPLIT allow manual corrections.
- Crises are matched manually by concept (CRISIS_CLUSTERS), because the
  models describe the same crisis with very different windows.
- No date is chosen at this stage; candidates and spreads are reported.
  Final dates are set during source verification.
"""
import os
import re
import sys
from collections import Counter

import pandas as pd

SOURCES = ["l", "m", "g"]          # column order
NAME_PREF = ["l", "g", "m"]        # order used to pick representative name / tie-breaks
SCOPE_START = pd.Timestamp("1969-07-01")
EVENT_MAX_DAYS = 10
EVENT_DATE_FLAG = 7                # flag events whose candidate dates differ by more (days)
CRISIS_START_FLAG = 7              # flag crises whose start dates differ by more (days)
CRISIS_END_FLAG = 30               # flag crises whose end dates differ by more (days)

# --------------------------------------------------------------------------
# Crises: conceptual clusters (cluster_name, l, m, g, match_note)
# --------------------------------------------------------------------------
CRISIS_CLUSTERS = [
    ("1966 credit crunch", "C01", "C01", "C001", ""),
    ("London Gold Pool collapse 1968", None, None, "C002", ""),
    ("1968-70 bear market / 1969-70 recession", "C02", "C02", "C003",
     "l and m start at the S&P 500 peak; g uses NBER recession dates"),
    ("Penn Central commercial paper crisis", None, None, "C004", ""),
    ("Bretton Woods collapse", "C03", "C03", None, ""),
    ("1973-74 oil embargo", "C04", "C04", "C005",
     "m merges the embargo and the bear market into one crisis (end 1974-12-06)"),
    ("1973-74 crash / 1973-75 recession", "C05", None, "C006",
     "l uses market peak-to-trough; g uses the NBER recession"),
    ("Herstatt and Franklin National banking stress", None, None, "C007", ""),
    ("New York City fiscal crisis", "C06", None, None, ""),
    ("Iranian Revolution / second oil shock", "C07", "C05", "C008", ""),
    ("1980 credit controls / 1980 recession", "C08", None, "C010",
     "l uses market peak-to-trough; g uses the NBER recession"),
    ("Volcker tightening 1979-82", None, "C06", "C009", ""),
    ("1980-82 bear market / 1981-82 recession", "C09", None, "C011",
     "l: Volcker-driven bear market (monetary_policy); g: NBER recession (financial)"),
    ("Latin American debt crisis", "C10", "C07", "C012",
     "l ends at the Brady Plan (1989); m and g end in late 1983"),
    ("Continental Illinois run", None, None, "C014", ""),
    ("Savings and loan crisis", "C11", "C09", "C013", "long crisis; windows differ widely"),
    ("1986 oil price collapse", "C12", "C08", "C015", ""),
    ("1987 crash", "C13", "C10", "C016", ""),
    ("1989 junk bond stress", None, None, "C017", ""),
    ("Japanese asset bubble collapse", "C14", None, None, ""),
    ("Gulf War oil shock", "C15", "C11", "C018", ""),
    ("1990-91 recession", None, None, "C019", ""),
    ("ERM crisis", "C16", None, "C020", ""),
    ("1994 bond market crisis", "C17", "C12", "C021", ""),
    ("Mexican peso (Tequila) crisis", "C18", "C13", "C022", ""),
    ("Asian financial crisis", "C19", "C14", "C023", ""),
    ("Russian default / LTCM", "C20", "C15", "C024", ""),
    ("Dot-com collapse", "C21", "C16", "C025", ""),
    ("2001 recession", None, None, "C026", ""),
    ("September 11 market disruption", None, "C17", "C027", ""),
    ("Corporate accounting scandals", "C22", None, None, ""),
    ("SARS outbreak", "C23", None, "C028", ""),
    ("Subprime mortgage deterioration 2007", None, None, "C029", ""),
    ("Global financial crisis", "C24", "C18", "C030", ""),
    ("2008 oil spike and collapse", None, "C19", None, ""),
    ("European sovereign debt crisis", "C25", "C20", "C031", ""),
    ("2011 debt ceiling / US downgrade", "C26", "C21", "C032", ""),
    ("Taper tantrum", "C27", None, "C033", ""),
    ("2014-16 oil price collapse", "C28", "C22", "C034", ""),
    ("2015-16 China turbulence", "C29", "C23", "C035", ""),
    ("Brexit referendum shock", None, None, "C036", ""),
    ("Volmageddon", None, None, "C037", ""),
    ("US-China trade war", "C30", "C24", "C038", ""),
    ("Q4 2018 selloff", "C31", None, None, ""),
    ("2019 repo market squeeze", None, None, "C039", ""),
    ("COVID-19 crash", "C32", "C25", "C040", ""),
    ("2020 oil price war / demand collapse", "C33", None, "C041", ""),
    ("Global semiconductor shortage", None, None, "C042", ""),
    ("Russia-Ukraine war energy shock", "C34", "C27", "C043", ""),
    ("2022 inflation bear market / Fed tightening", "C35", "C26", "C044",
     "g uses the Fed hiking cycle (2022-03 to 2023-07)"),
    ("UK gilt crisis", "C36", None, "C045", ""),
    ("2023 US regional banking crisis", "C37", "C28", "C046", ""),
    ("Yen carry trade unwind", None, None, "C047", ""),
    ("2025 tariff shock", "C38", "C29", "C048", ""),
    ("Twelve-Day War (Israel-Iran)", "C39", None, None, ""),
    ("2025 US government shutdown", "C40", None, None, ""),
    ("2026 AI software selloff", "C41", None, "C049", ""),
    ("2026 Iran war / Strait of Hormuz", "C42", "C30", "C050",
     "end dates differ widely: g first ceasefire, l MoU, m dataset cutoff"),
]

# Manual event corrections
EVENT_FORCE_SPLIT = set()          # {(source, id), ...} never merged
EVENT_FORCE_MERGE = [
    (("l", "E054"), ("g", "E022")),   # 27 Oct 1997 mini-crash (names differ)
    (("l", "E081"), ("g", "E039")),   # 2 May 2010 first Greek bailout
]

STOP = set("""the a an of and in on to for by at as from with after amid us u s
announces announced announce begins begin start starts launch launches
federal reserve fed president""".split())


def tokens(name):
    t = re.sub(r"[^a-z0-9 ]", " ", name.lower().replace("&", " "))
    return {w for w in t.split() if w not in STOP and len(w) > 1}


def jaccard(a, b):
    return len(a & b) / len(a | b) if a and b else 0.0


def majority(values_by_src, order=NAME_PREF):
    vals = [values_by_src[s] for s in order if s in values_by_src]
    cnt = Counter(vals)
    top = max(cnt.values())
    for v in vals:
        if cnt[v] == top:
            return v


def joined(d):
    return " | ".join(f"{s}:{d[s]}" for s in SOURCES if s in d)


def load(raw):
    cr, ev = {}, {}
    for s in SOURCES:
        cr[s] = pd.read_csv(f"{raw}/crises_{s}.csv", dtype=str, keep_default_na=False).set_index("crisis_id")
        ev[s] = pd.read_csv(f"{raw}/events_{s}.csv", dtype=str, keep_default_na=False).set_index("event_id")
    return cr, ev


def priority(n, date_flag, reasons, scope):
    if scope == "out_of_scope":
        return "out_of_scope"
    if n == 1 or date_flag:
        return "high"
    return "medium" if reasons else "low"


# --------------------------------------------------------------------------
def build_crises(cr):
    used = {s: [] for s in SOURCES}
    rows, src_to_cluster = [], {}
    for cname, *ids, note in CRISIS_CLUSTERS:
        recs = {}
        for s, cid in zip(SOURCES, ids):
            if cid:
                recs[s] = cr[s].loc[cid]
                used[s].append(cid)
        rows.append((cname, ids, note, recs))
    for s in SOURCES:                                   # every raw row used exactly once
        missing = set(cr[s].index) - set(used[s])
        dup = [c for c, n in Counter(used[s]).items() if n > 1]
        assert not missing and not dup, (s, missing, dup)

    out = []
    rows.sort(key=lambda r: min(pd.Timestamp(v.start_date) for v in r[3].values()))
    for i, (cname, ids, note, recs) in enumerate(rows, 1):
        kid = f"CR{i:02d}"
        for s, cid in zip(SOURCES, ids):
            if cid:
                src_to_cluster[(s, cid)] = kid
        st = {s: pd.Timestamp(r.start_date) for s, r in recs.items()}
        en = {s: pd.Timestamp(r.end_date) for s, r in recs.items()}
        st_spread = (max(st.values()) - min(st.values())).days
        en_spread = (max(en.values()) - min(en.values())).days
        types = {s: r.type for s, r in recs.items()}
        sectors = {s: r.origin_sector for s, r in recs.items()}
        conf = {s: r.date_confidence for s, r in recs.items()}
        srcs = {s: r.source_url for s, r in recs.items()}
        n = len(recs)

        if max(en.values()) < SCOPE_START:
            scope = "out_of_scope"
        elif min(st.values()) < SCOPE_START:
            scope = "partial"
        else:
            scope = "in_scope"

        reasons = []
        if n == 1: reasons.append("single_model")
        if st_spread > CRISIS_START_FLAG: reasons.append(f"start_diff_{st_spread}d")
        if en_spread > CRISIS_END_FLAG: reasons.append(f"end_diff_{en_spread}d")
        if "low" in conf.values(): reasons.append("low_confidence")
        if "none" in srcs.values(): reasons.append("no_source")
        if len(set(types.values())) > 1: reasons.append("type_conflict")
        date_flag = st_spread > CRISIS_START_FLAG or en_spread > CRISIS_END_FLAG

        out.append({
            "crisis_cluster_id": kid,
            "cluster_name": cname,
            "scope": scope,
            "n_models": n,
            "found_by": "|".join(s for s in SOURCES if s in recs),
            "id_l": ids[0] or "", "id_m": ids[1] or "", "id_g": ids[2] or "",
            "start_consensus": min(st.values()).date() if st_spread == 0 else "",
            "end_consensus": min(en.values()).date() if en_spread == 0 else "",
            "start_min": min(st.values()).date(), "start_max": max(st.values()).date(),
            "end_min": min(en.values()).date(), "end_max": max(en.values()).date(),
            "start_spread_days": st_spread, "end_spread_days": en_spread,
            "candidate_start_dates": joined({s: r.start_date for s, r in recs.items()}),
            "candidate_end_dates": joined({s: r.end_date for s, r in recs.items()}),
            "type": majority(types), "type_conflict": int(len(set(types.values())) > 1),
            "candidate_types": joined(types),
            "origin_sector": majority(sectors), "sector_conflict": int(len(set(sectors.values())) > 1),
            "candidate_sectors": joined(sectors),
            "region": majority({s: r.region for s, r in recs.items()}),
            "severity_max": max(int(r.severity) for r in recs.values()),
            "candidate_severity": joined({s: r.severity for s, r in recs.items()}),
            "date_confidence": "low" if "low" in conf.values() else "high",
            "candidate_names": joined({s: r["name"] for s, r in recs.items()}),
            "candidate_sources": joined(srcs),
            "priority": priority(n, date_flag, reasons, scope),
            "priority_reasons": ";".join(reasons),
            "match_note": note,
            "candidate_notes": joined({s: r.notes for s, r in recs.items()}),
        })
    return pd.DataFrame(out), src_to_cluster


# --------------------------------------------------------------------------
def build_events(ev, crisis_map):
    items = []
    for s in SOURCES:
        for eid, r in ev[s].iterrows():
            items.append({"src": s, "id": eid, "date": pd.Timestamp(r.date),
                          "tok": tokens(r["name"]), "type": r.type, "row": r})
    pairs = []
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            a, b = items[i], items[j]
            if a["src"] == b["src"]:
                continue
            d = abs((a["date"] - b["date"]).days)
            if d > EVENT_MAX_DAYS:
                continue
            if {(a["src"], a["id"]), (b["src"], b["id"])} & EVENT_FORCE_SPLIT:
                continue
            sim = jaccard(a["tok"], b["tok"])
            if sim >= 0.15 or (d == 0 and a["type"] == b["type"] and sim > 0):
                pairs.append((sim + (0.2 if a["type"] == b["type"] else 0) - d * 0.02, i, j))
    for (sa, ia), (sb, ib) in EVENT_FORCE_MERGE:
        i = next(k for k, it in enumerate(items) if it["src"] == sa and it["id"] == ia)
        j = next(k for k, it in enumerate(items) if it["src"] == sb and it["id"] == ib)
        pairs.append((99, i, j))
    pairs.sort(reverse=True)

    parent = {i: i for i in range(len(items))}
    members = {i: {i} for i in range(len(items))}

    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x

    for _, i, j in pairs:                    # greedy merge, no two rows from the same source
        ri, rj = find(i), find(j)
        if ri == rj:
            continue
        if {items[k]["src"] for k in members[ri]} & {items[k]["src"] for k in members[rj]}:
            continue
        parent[rj] = ri
        members[ri] |= members.pop(rj)

    out = []
    groups = sorted(members.values(), key=lambda g: min(items[k]["date"] for k in g))
    for n_, g in enumerate(groups, 1):
        recs = {items[k]["src"]: items[k]["row"] for k in g}
        ids = {items[k]["src"]: items[k]["id"] for k in g}
        dates = {s: pd.Timestamp(r.date) for s, r in recs.items()}
        spread = (max(dates.values()) - min(dates.values())).days
        types = {s: r.type for s, r in recs.items()}
        sectors = {s: r.origin_sector for s, r in recs.items()}
        conf = {s: r.date_confidence for s, r in recs.items()}
        srcs = {s: r.source_url for s, r in recs.items()}
        rel = {s: crisis_map.get((s, r.related_crisis_id), "") for s, r in recs.items() if r.related_crisis_id}
        n = len(recs)
        scope = "out_of_scope" if max(dates.values()) < SCOPE_START else "in_scope"

        reasons = []
        if n == 1: reasons.append("single_model")
        if spread > EVENT_DATE_FLAG: reasons.append(f"date_diff_{spread}d")
        elif spread > 0: reasons.append(f"small_date_diff_{spread}d")
        if "low" in conf.values(): reasons.append("low_confidence")
        if "none" in srcs.values(): reasons.append("no_source")
        if len(set(types.values())) > 1: reasons.append("type_conflict")

        out.append({
            "event_cluster_id": f"EV{n_:03d}",
            "name": next(recs[s]["name"] for s in NAME_PREF if s in recs),
            "scope": scope,
            "n_models": n,
            "found_by": "|".join(s for s in SOURCES if s in recs),
            "id_l": ids.get("l", ""), "id_m": ids.get("m", ""), "id_g": ids.get("g", ""),
            "date_consensus": min(dates.values()).date() if spread == 0 else "",
            "date_min": min(dates.values()).date(), "date_max": max(dates.values()).date(),
            "date_spread_days": spread,
            "candidate_dates": joined({s: r.date for s, r in recs.items()}),
            "type": majority(types), "type_conflict": int(len(set(types.values())) > 1),
            "candidate_types": joined(types),
            "origin_sector": majority(sectors), "sector_conflict": int(len(set(sectors.values())) > 1),
            "candidate_sectors": joined(sectors),
            "region": majority({s: r.region for s, r in recs.items()}),
            "severity_max": max(int(r.severity) for r in recs.values()),
            "candidate_severity": joined({s: r.severity for s, r in recs.items()}),
            "date_confidence": "low" if "low" in conf.values() else "high",
            "related_crisis_cluster": "|".join(sorted(set(v for v in rel.values() if v))),
            "candidate_names": joined({s: r["name"] for s, r in recs.items()}),
            "candidate_sources": joined(srcs),
            "priority": priority(n, spread > EVENT_DATE_FLAG, reasons, scope),
            "priority_reasons": ";".join(reasons),
            "candidate_notes": joined({s: r.notes for s, r in recs.items()}),
        })
    df = pd.DataFrame(out)
    assert df.n_models.sum() == sum(len(ev[s]) for s in SOURCES)
    return df


def main(raw, outdir):
    os.makedirs(outdir, exist_ok=True)
    cr, ev = load(raw)
    crises, cmap = build_crises(cr)
    events = build_events(ev, cmap)
    crises.to_csv(f"{outdir}/crises_merged.csv", index=False)
    events.to_csv(f"{outdir}/events_merged.csv", index=False)
    for name, df in [("CRISES", crises), ("EVENTS", events)]:
        print(f"== {name}: {len(df)} clusters")
        print("   by number of models:", df.n_models.value_counts().sort_index(ascending=False).to_dict())
        print("   scope:", df.scope.value_counts().to_dict())
        print("   priority:", df.priority.value_counts().to_dict())


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
