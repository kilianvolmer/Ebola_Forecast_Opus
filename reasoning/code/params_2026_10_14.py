"""Named, documented parameters for the 2026-10-14 BDBV forecast run.

Every judgment call is a named constant here; forecast_model.py turns them into
the five CSVs.  Rationale and sources: reasoning/2026-10-14_all-forecast-full.md.

Data: INSP DRC daily SitReps N-0122..N-0149 (13 Sep - 10 Oct 2026), parsed into
reasoning/data/insp_daily.csv / insp_provinces.csv.  N-0149 (10 Oct, uploaded
2026-10-11 22:55 UTC) is the latest report on insp.cd at the cutoff (14 Oct
00:07 UTC); N-0150 (11 Oct) was not yet uploaded.  Every day 5-10 Oct is
internally consistent (cumulative deltas = 24 h counts; provinces sum to totals).
"""
from datetime import date

SEED = 20261014
N_SIMS = 40000
SUFFIX = ""

FORECAST_DATE = date(2026, 10, 14)
ANCHOR_DATE = date(2026, 10, 10)          # last INSP SitRep (N-0149), a Saturday
# Late-reporting cohort = the 7 days ending at the anchor (4-10 Oct): the last
# week for which reports are observed.  Horizon weeks end 17/24/31 Oct, 7 Nov.
CURRENT_WEEK_ENDING = date(2026, 10, 10)
# Horizon grid = the Sundays closing epi weeks 42-45 (same grid as earlier runs:
# forecast_date + 4 d, then weekly).  +1 bridges 8 days (11-18 Oct).
HORIZON_DATES = [date(2026, 10, 18), date(2026, 10, 25), date(2026, 11, 1), date(2026, 11, 8)]
COUNTRY = "DRC"
# Growth/ratio random walks update at ISO (epi) week boundaries (Mondays), not
# at anchor+7k, because the anchor is a Saturday this run.
WEEK_ALIGNED_TO_ANCHOR = False

# ------------------------------------------------------------------ anchor
ANCHOR = {"cases": 8978, "deaths": 4336}  # INSP N-0149, 10 Oct 2026 (confirmed only)
# 7-day reported counts ending at the anchor (4-10 Oct):
OBS_LAST_DAYS = {"cases": [59, 62, 63, 59, 58, 69, 64],
                 "deaths": [34, 30, 27, 37, 33, 40, 21]}
BASE7 = {"cases": sum(OBS_LAST_DAYS["cases"]), "deaths": sum(OBS_LAST_DAYS["deaths"])}  # 434 / 222
# Previous 7 days (27 Sep - 3 Oct): cases 477, deaths 213.
PREV7 = {"cases": 477, "deaths": 213}
# Epi weeks: wk30-37 plateau 567,540,579,640,563,516,586,572; wk38 475, wk39 383,
# wk40 487, wk41 Mon-Sat 375 (Sun 11 Oct not yet reported; ~430 if Sunday ~55).
# Deaths wk37-40: 284, 222, 192, 224; wk41 Mon-Sat 188.
# Latest 7-day-over-7-day log change: cases log(434/477) = -0.094, deaths log(222/213) = +0.041.
G_NOW = {"cases": -0.094, "deaths": 0.041}
# Current regime: PLATEAU for both metrics.  Four weeks oscillating around ~445
# cases/wk (475, 383, 487, ~430) after the wk30-37 band of 516-640; the daily
# counts 5-10 Oct were unusually steady (58-69); the 7-day change is inside the
# +-0.10 plateau band for both cases (-0.09) and deaths (+0.04).
CURRENT_REGIME = "plateau"

# ------------------------------------------------------------------ numbers
# LEVEL = expected daily reported cases (weekly mean, before day-of-week factors)
# at the anchor.  7-day mean 434/7 = 62.0; the window is centred 3.5 d before
# the anchor, so move it forward at half a week of the mean drift R0_MEAN.
R0_MEAN = -0.03
LEVEL_MEDIAN = 434 / 7.0 * 2.718281828 ** (0.5 * R0_MEAN)  # = 61.1/day
LEVEL_SD = 0.07
# Growth: slightly negative mean.  For decline: Ituri new cases fell from 38/day
# (wk40) to 31.5/day (5-10 Oct); positivity 15.1% (wk41 so far) vs 16.8% (wk40);
# contact follow-up up to 80-83.5% (73-82% wk40); epiforecasts Rt < 1 nationally;
# 5-week drift from wk37 (572) to wk41 (~430) = -0.07/wk.  Against: Mandima +64
# cases in 6 days (56 in all of wk40), Beni +49; NK flat at ~26/day; Ervebo stock
# exhausted in Ituri and Bas-Uele; NK bodies carried over (37-48/day unswabbed);
# new HZ Dakwa (Bas-Uele).  Net: -0.03/wk, mean-reverting toward 0.
# R0_SD 0.17 (0.18 last run): the 2026-10-07 +1 forecast (median 487) is on
# course to land ~0.88x the median, inside its 50-90% bands; the empirical +1
# log-error sd over eleven resolved runs is ~0.22, which the level, growth and
# count noise reproduce at +1 (see reasoning file Section 3).
R0_SD = 0.17
R_REVERSION = 0.80
R_WEEK_SD = 0.11
# Day-of-week: Sunday ~0.88 of the weekly mean (wk37-40 Sundays 58, 61, 49, 59).
DOW_CASES = {0: 1.02, 1: 1.02, 2: 1.02, 3: 1.02, 4: 1.02, 5: 1.02, 6: 0.88}
DOW_DEATHS = {i: 1.0 for i in range(7)}
# Daily over-dispersion: 5-10 Oct cases mean 62.5 sd 4.0 (very regular), wk40 sd
# 17 incl. the 3 Oct spike -> k 18 -> 25.  Deaths 5-10 Oct mean 31.3 sd 6.4 -> k 9 -> 12.
NB_K_CASES = 25
NB_K_DEATHS = 12
# Backlog dumps: two of six days (8 and 10 Oct) had alerts/contacts from only 4
# provinces, and NK carried 37-48 unswabbed bodies a day into the next day ->
# keep P_BACKLOG at 0.07 per week.
P_BACKLOG = 0.07
BACKLOG_FRAC = 0.30
BACKLOG_DEATH_SHARE = 0.40
# Deaths: deaths(t) / cases(t-3): week to 10 Oct 222/487 = 0.456 (0.48 without the
# 25-case 3 Oct catch-up), week to 4 Oct 224/430 = 0.52; same-week ratios wk36-41
# 0.471, 0.497, 0.467, 0.501, 0.460, 0.501 -> 0.485.
DEATH_LAG = 3
RHO_MEDIAN = 0.485
RHO_SD = 0.07
RHO_WEEK_SD = 0.05

# ------------------------------------------------------------ turning points
# Net log change L of the 7-day reported count ending at horizon k vs the 7 days
# ending at the anchor (434 / 222).  Regime "plateau": |L| <= 0.10 continued
# plateau; L > 0.10 reacceleration; L < -0.10 peak_decline (net decline).
TP_PLATEAU_BAND = 0.10
TP_STEEP_EXTRA = 0.25   # only used for growth/decline regimes; kept for reference

# ----------------------------------------------------------------- spillover
# Weekly hazard at the anchor-week DRC incidence (434/wk), scaled on each path by
# (DRC 7-day count / 434)^elasticity.  Calibration: Uganda 15 imported + 5 local
# in May-Jul; no confirmed case in any neighbour since mid-July (~13 weeks) while
# DRC ran 380-640 cases/wk -> pooled weekly hazard well below 0.1.
# (Per-country values and changes vs 2026-10-07 are justified in the reasoning
# file, Section 4.3.)
SPILL_COMMON_SD = 0.6
SPILL = {
    "Uganda":                   dict(weekly_hazard=0.028, sd=0.7, elasticity=1.0, p_local_given_import=0.45, local_lag_weight=0.7),
    "South Sudan":              dict(weekly_hazard=0.010, sd=0.7, elasticity=0.6, p_local_given_import=0.45, local_lag_weight=0.7),
    "Central African Republic": dict(weekly_hazard=0.007, sd=0.7, elasticity=0.6, p_local_given_import=0.45, local_lag_weight=0.7),
    "Rwanda":                   dict(weekly_hazard=0.011, sd=0.7, elasticity=1.0, p_local_given_import=0.30, local_lag_weight=0.7),
    "Republic of the Congo":    dict(weekly_hazard=0.005, sd=0.8, elasticity=0.5, p_local_given_import=0.40, local_lag_weight=0.7),
    "Burundi":                  dict(weekly_hazard=0.007, sd=0.7, elasticity=0.8, p_local_given_import=0.35, local_lag_weight=0.7),
    "Tanzania":                 dict(weekly_hazard=0.004, sd=0.8, elasticity=0.8, p_local_given_import=0.30, local_lag_weight=0.7),
    "Zambia":                   dict(weekly_hazard=0.002, sd=0.8, elasticity=0.5, p_local_given_import=0.30, local_lag_weight=0.7),
    "Angola":                   dict(weekly_hazard=0.002, sd=0.8, elasticity=0.5, p_local_given_import=0.30, local_lag_weight=0.7),
}

# One-off exposure: the Kenyan traveller's symptomatic transit through Uganda
# (2-3 Oct).  Prior (2026-10-07 run): p = 0.07 with confirmation cdf 0.30/0.70/
# 0.92/1.00 by 11/18/25 Oct/1 Nov.  Updated on no Ugandan case by the cutoff
# (14 Oct, prior cdf there ~0.45):
#   p_post = 0.07*(1-0.45) / (1 - 0.07*0.45) = 0.040
#   remaining cdf by 18 Oct (0.70-0.45)/0.55 = 0.45, 25 Oct 0.85, 1 Nov 1.00.
SPILL_EXTRA_EVENTS = {
    "Uganda": dict(p=0.040, cdf=[0.45, 0.85, 1.00, 1.00]),
}

# ------------------------------------------------------------ underreporting
REPORTING_SIGNALS = {
    "cases": [
        # CFR consistency: observed cumulative CFR 48.3% (4,336/8,978) vs true BDBV CFR
        # ~30-35%; with deaths ascertained ~0.66 -> ~0.66*0.32/0.483
        dict(name="cfr_consistency", rate=0.44, logit_sd=0.45),
        # Surveillance process: contact follow-up 80-83.5% (target 95%); Africa CDC
        # (1 Oct) ~23% of expected contacts listed, ~80% of new cases outside contact
        # lists; Ituri EDS 57-78% realised with refusals; community alerts 27% of expected (Bas-Uele)
        dict(name="surveillance_process", rate=0.38, logit_sd=0.55),
        # epiforecasts BVDOutbreakSize v3 reporting fraction (see reasoning file)
        dict(name="model_posterior", rate=0.53, logit_sd=0.55),
        # post-mortem share of new cases: 32% 5-10 Oct (34% wk40)
        dict(name="post_mortem_share", rate=0.40, logit_sd=0.60),
    ],
    "deaths": [
        # Ituri EDS realised 57.6-78% of alerts (32 refusals on 8 Oct); NK: of 87-101
        # expected deaths/day only 36-64 bodies swabbed, 37-48 carried over; Tshopo
        # 3/8 bodies swabbed 7 Oct; Bas-Uele community-death alerts "faible et tardive"
        dict(name="swab_coverage", rate=0.62, logit_sd=0.45),
        dict(name="model_posterior", rate=0.85, logit_sd=0.70),
        dict(name="cfr_consistency", rate=0.64, logit_sd=0.50),
    ],
}
REPORTING_STRUCT_SD = {"cases": 0.30, "deaths": 0.35}

# ------------------------------------------------------------ late reporting
# Cohort: onsets / deaths 4-10 Oct that will EVENTUALLY be reported.
# Within-week incidence weighting: near-flat (-0.05/wk).
# Cases: body mean 7.2 d (unchanged): Fataki added 1 case in 6 days (samples
# still routed with difficulty), NK suspect testing coverage low, Ituri patients
# refusing transfer; lab turnaround still same-day.  Tail Beta(2,22) unchanged.
# Deaths: body mean 2.6 -> 2.9 d: NK carried 37-48 expected bodies a day over to
# the next day (9-10 Oct); Ituri EDS refusals.  Tail unchanged.
COHORT_WEEKLY_GROWTH = -0.05
LATE = {
    "cases":  dict(mean_days=7.2, mean_logsd=0.20, cv=0.65, tail_beta=(2, 22), tail_mean_days=24.0),
    "deaths": dict(mean_days=2.9, mean_logsd=0.25, cv=0.90, tail_beta=(2, 22), tail_mean_days=18.0),
}
