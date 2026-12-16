"""Score a previous run's Numbers/turning-point CSVs against observed INSP values.
Usage: python3 reasoning/code/evaluate_previous.py <prev_forecast_date>
Observed values are read from reasoning/data/insp_daily.csv (cum at horizon dates)."""
import csv, sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
P = [0.05,0.10,0.15,0.20,0.25,0.30,0.35,0.40,0.45,0.50,0.55,0.60,0.65,0.70,0.75,0.80,0.85,0.90,0.95]
fd = sys.argv[1]
cum = {}
for r in csv.DictReader(open(f"{REPO}/reasoning/data/insp_daily.csv")):
    cum[r["report_date"]] = {"cases": int(r["cum_cases"]), "deaths": int(r["cum_deaths"])}
def pos(q, x):
    q = np.array(q, float)
    if x <= q[0]: return "<0.05"
    if x >= q[-1]: return ">0.95"
    return f"{np.interp(x, q, P):.2f}"
from datetime import date, timedelta
for r in csv.DictReader(open(f"{REPO}/forecasts/all/numbers/{fd}_full.csv")):
    hd = r["horizon_date"]
    if hd not in cum: continue
    m = r["metric"]
    q = [float(r[k]) for k in list(r)[8:]]
    if r["type"] == "cumulative":
        obs = cum[hd][m]
    else:
        d0 = (date.fromisoformat(hd) - timedelta(days=int(r["days_from_anchor"]) if r["horizon"] == "+1" else 7)).isoformat()
        obs = cum[hd][m] - cum[d0][m]
    print(f"{m:6s} {r['type']:10s} {r['horizon']} {hd}: obs {obs} median {q[9]:.0f} [90% {q[0]:.0f}-{q[18]:.0f}] position {pos(q, obs)}")
