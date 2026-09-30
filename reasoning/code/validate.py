"""Self-check of the five deliverables for one forecast date (spec of the 2026-09-30 run).

    python3 reasoning/code/validate.py 2026-09-30
Exits non-zero on any violation.
"""
import csv
import os
import sys

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
Q = ["lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10", "median",
     "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90"]
HDR = {
    "numbers": ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type",
                "horizon", "horizon_date"] + Q,
    "turning_points": ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
                       "event", "horizon", "horizon_date", "probability"],
    "spread": ["forecast_date", "anchor_date", "days_from_anchor", "source_countries",
               "neighbour_country", "event", "horizon", "horizon_date", "probability"],
    "underreporting": ["forecast_date", "anchor_date", "country", "metric", "quantity"] + Q,
    "future_underreporting": ["forecast_date", "anchor_date", "current_week_ending", "country",
                              "metric", "quantity", "horizon", "horizon_week_ending"] + Q,
}
NROWS = {"numbers": 16, "turning_points": 40, "spread": 80, "underreporting": 6,
         "future_underreporting": 18}
errors = []


def err(msg):
    errors.append(msg)


def load(cat, f):
    path = os.path.join(REPO, "forecasts/all", cat, f"{f}_full.csv")
    with open(path) as fh:
        r = csv.reader(fh)
        hdr = next(r)
        rows = [dict(zip(hdr, x)) for x in r]
    if hdr != HDR[cat]:
        err(f"{cat}: header mismatch {hdr}")
    if len(rows) != NROWS[cat]:
        err(f"{cat}: {len(rows)} rows, expected {NROWS[cat]}")
    return rows


def qv(row):
    return [float(row[q]) for q in Q]


def main(f):
    num = load("numbers", f)
    tp = load("turning_points", f)
    sp = load("spread", f)
    ur = load("underreporting", f)
    lr = load("future_underreporting", f)

    # shared frame
    frames = {(r["anchor_date"], r["horizon"], r["horizon_date"], r["days_from_anchor"])
              for r in num}
    for name, rows in (("turning_points", tp), ("spread", sp)):
        fr = {(r["anchor_date"], r["horizon"], r["horizon_date"], r["days_from_anchor"]) for r in rows}
        if fr != frames:
            err(f"{name}: shared frame differs from numbers")
    anchors = {r["anchor_date"] for rows in (num, tp, sp, ur, lr) for r in rows}
    fds = {r["forecast_date"] for rows in (num, tp, sp, ur, lr) for r in rows}
    if len(anchors) != 1 or len(fds) != 1:
        err(f"anchor/forecast_date not unique: {anchors} {fds}")

    # numbers
    for r in num:
        v = qv(r)
        if v != sorted(v):
            err(f"numbers order {r['metric']} {r['type']} {r['horizon']}")
        if any(x < 0 or x != int(x) for x in v):
            err(f"numbers non-integer/negative {r}")
    for m in ("cases", "deaths"):
        cum = [r for r in num if r["metric"] == m and r["type"] == "cumulative"]
        new = [r for r in num if r["metric"] == m and r["type"] == "new"]
        cum.sort(key=lambda r: r["horizon"]); new.sort(key=lambda r: r["horizon"])
        anchor = qv(cum[0])[0] - qv(new[0])[0]
        for a, b in zip(qv(cum[0]), qv(new[0])):
            if a - b != anchor:
                err(f"numbers {m}: +1 cumulative != anchor + new")
        for i in range(1, 4):
            if any(x < y for x, y in zip(qv(cum[i]), qv(cum[i - 1]))):
                err(f"numbers {m}: cumulative decreasing at +{i + 1}")
        if min(qv(cum[0])) < anchor:
            err(f"numbers {m}: cumulative below anchor")
        print(f"numbers {m}: implied anchor {anchor:.0f}")

    # turning points
    for m in ("cases", "deaths"):
        for k in range(1, 5):
            d = {r["event"]: float(r["probability"]) for r in tp
                 if r["metric"] == m and r["horizon"] == f"+{k}"}
            if abs(d["continued_trend"] + d["any_substantial_change"] - 1) > 1e-9:
                err(f"tp {m} +{k}: ct + any != 1")
            if abs(d["plateau"] + d["peak_decline"] + d["reacceleration"] - d["any_substantial_change"]) > 1e-9:
                err(f"tp {m} +{k}: components != any")
            if any(not 0 <= x <= 1 for x in d.values()):
                err(f"tp {m} +{k}: out of range")

    # spread
    countries = sorted({r["neighbour_country"] for r in sp})
    if len(countries) != 10 or "ANY_NEIGHBOUR" not in countries:
        err(f"spread countries {countries}")
    get = lambda c, e, k: float(next(r["probability"] for r in sp if r["neighbour_country"] == c
                                     and r["event"] == e and r["horizon"] == f"+{k}"))
    for c in countries:
        for e in ("imported_case", "local_transmission"):
            s = [get(c, e, k) for k in range(1, 5)]
            if s != sorted(s):
                err(f"spread {c} {e} not non-decreasing")
        for k in range(1, 5):
            if get(c, "local_transmission", k) > get(c, "imported_case", k):
                err(f"spread {c} +{k}: local > imported")
    for e in ("imported_case", "local_transmission"):
        for k in range(1, 5):
            ps = [get(c, e, k) for c in countries if c != "ANY_NEIGHBOUR"]
            a = get("ANY_NEIGHBOUR", e, k)
            if not (max(ps) <= a <= min(1, sum(ps)) + 1e-9):
                err(f"spread ANY bounds {e} +{k}: {a} vs {max(ps)}..{sum(ps)}")

    # underreporting
    for m in ("cases", "deaths"):
        d = {r["quantity"]: qv(r) for r in ur if r["metric"] == m}
        for qn, v in d.items():
            if v != sorted(v):
                err(f"underreporting {m} {qn} order")
        rr, u, fa = d["reporting_rate"], d["underreporting_rate"], d["underreporting_factor"]
        if not all(0 < x <= 1 for x in rr):
            err(f"reporting_rate out of (0,1] {m}")
        for i in range(19):
            if abs(u[i] - (1 - rr[18 - i])) > 0.0015:
                err(f"underreporting_rate transform {m} {Q[i]}")
            if abs(fa[i] - 1 / rr[18 - i]) > 0.01 + 1e-9:
                err(f"underreporting_factor transform {m} {Q[i]}")

    # late reporting
    for m in ("cases", "deaths"):
        rows = [r for r in lr if r["metric"] == m]
        if len(rows) != 9:
            err(f"late {m}: {len(rows)} rows")
        u0 = qv(next(r for r in rows if r["quantity"] == "unreported_this_week"))
        still = [qv(next(r for r in rows if r["quantity"] == "still_unreported_fraction"
                         and r["horizon"] == f"+{k}")) for k in range(1, 5)]
        late = [qv(next(r for r in rows if r["quantity"] == "late_report_fraction"
                        and r["horizon"] == f"+{k}")) for k in range(1, 5)]
        for v in [u0] + still + late:
            if v != sorted(v) or any(not 0 <= x <= 1 for x in v):
                err(f"late {m}: order/range")
        for i in range(19):
            prev = u0[i]
            for k in range(4):
                if still[k][i] > prev + 1e-9:
                    err(f"late {m}: still not non-increasing at {Q[i]} +{k + 1}")
                prev = still[k][i]
        med = u0[9] - sum(l[9] for l in late) - still[3][9]
        print(f"late {m}: median identity residual {med:+.3f}")

    if errors:
        print("FAIL")
        for e in errors:
            print(" -", e)
        sys.exit(1)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "2026-09-30")
