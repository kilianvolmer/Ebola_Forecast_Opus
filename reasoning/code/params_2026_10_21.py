"""Named, documented parameters for the 2026-10-21 BDBV forecast run.

Every judgment call is a named constant here; forecast_model.py turns them into
the five CSVs.  Rationale and sources: reasoning/2026-10-21_all-forecast-full.md.

Data: INSP DRC daily SitReps N-0122..N-0157 (13 Sep - 18 Oct 2026), parsed into
reasoning/data/insp_daily.csv / insp_provinces.csv.  N-0157 (18 Oct, uploaded
2026-10-19 20:11 UTC) is the latest PDF on insp.cd at the cutoff (N-0158 404).
N-0150 (11 Oct) is now on insp.cd and confirms last run's press-derived anchor
(9,066 / 4,381).  Every day 12-18 Oct is internally consistent (cumulative deltas =
24 h counts, provinces sum to totals) except one silent -1 revision on 12 Oct
(Ituri, Adja HZ 12 -> 11), so the week-42 net increase is 486 cases (daily 24 h
counts sum to 487) and 221 deaths.
"""
from datetime import date

SEED = 20261021
N_SIMS = 40000
SUFFIX = ""

FORECAST_DATE = date(2026, 10, 21)
ANCHOR_DATE = date(2026, 10, 18)          # INSP N-0157; Sunday = end of epi wk 42
# Late-reporting cohort = epi week 42 (12-18 Oct).  Horizon weeks end 25 Oct, 1/8/15 Nov.
CURRENT_WEEK_ENDING = date(2026, 10, 18)
# Horizon grid = the Sundays closing epi weeks 43-46 (same grid as earlier runs:
# forecast_date + 4 d, then weekly).  +1 bridges 7 days (19-25 Oct).
HORIZON_DATES = [date(2026, 10, 25), date(2026, 11, 1), date(2026, 11, 8), date(2026, 11, 15)]
COUNTRY = "DRC"
# Anchor is a Sunday, so anchor-aligned weeks = epi weeks.
WEEK_ALIGNED_TO_ANCHOR = True

# ------------------------------------------------------------------ anchor
ANCHOR = {"cases": 9552, "deaths": 4602}  # INSP N-0157, 18 Oct 2026 (confirmed only)
# Epi week 42 (12-18 Oct) daily reported 24 h counts (N-0151..N-0157):
OBS_LAST_DAYS = {"cases": [79, 68, 65, 71, 67, 40, 97],
                 "deaths": [29, 31, 37, 32, 26, 25, 41]}
# Net 7-day increase of the cumulative series (cases: 487 24 h counts - 1 silent
# revision on 12 Oct).  This is the base for the turning-point regimes.
BASE7 = {"cases": 486, "deaths": 221}
PREV7 = {"cases": 463, "deaths": 233}  # epi week 41
# Epi weeks: wk30-37 plateau 567,540,579,640,563,516,586,572; wk38 475, wk39 383,
# wk40 487, wk41 463, wk42 486.  Deaths wk37-42: 284, 222, 192, 224, 233, 221.
# Latest weekly log change: cases log(486/463) = +0.048, deaths log(221/233) = -0.053.
G_NOW = {"cases": 0.048, "deaths": -0.053}
# Current regime: PLATEAU for both metrics.  Five weeks oscillating in 383-487
# cases/wk (475, 383, 487, 463, 486; mean 459) after the wk30-37 band of 516-640;
# the weekly change is inside the +-0.10 plateau band for both cases (+0.05) and
# deaths (-0.05).
CURRENT_REGIME = "plateau"

# ------------------------------------------------------------------ numbers
# LEVEL = expected daily reported cases (weekly mean, before day-of-week factors)
# at the anchor.  Week 42 = 486.  The Sunday 97 (18 Oct) follows the series low of
# 40 on Saturday 17 Oct (Nord-Kivu 9, Vuhovi then +15 on 18 Oct): 17+18 Oct = 137 =
# 2 x 68.5, i.e. a within-week shift, not an extra backlog -> no adjustment of the
# weekly total (last run's 15-case adjustment of the 11 Oct Sunday proved too
# large: week 42 came in at 486 vs a level of 448).
BACKLOG_ADJ_18OCT = 0
R0_MEAN = 0.0
# Level smoothing: the series oscillates week to week (487, 463, 486) around a flat
# mean, so the level is a blend of the last two weeks rather than the last week
# alone (one-week anchoring gave +1 errors of -5% and +8% in the last two runs).
LEVEL_W_LAST = 0.7   # weight on epi week 42; 0.3 on epi week 41
LEVEL_MEDIAN = ((LEVEL_W_LAST * (486 - BACKLOG_ADJ_18OCT) + (1 - LEVEL_W_LAST) * 463) / 7.0
                * 2.718281828 ** (0.5 * R0_MEAN))  # = 479.1 / 7 = 68.4/day
LEVEL_SD = 0.07
# Growth: zero mean, mean-reverting.  For decline: Ervebo supply restored (5,900
# doses Ituri 12 Oct, HCW vaccination resumed, 1,260 vaccinated by 17 Oct; Beni HCW
# vaccination from 16 Oct; 500 doses Bas-Uele 18 Oct); positivity 15.5% (wk42) vs
# 15.9% (wk41); NK daily cases fell 27 -> 9 over 12-17 Oct; five-week mean (459) is
# below the anchor week.  Against: Bunia contact follow-up collapsed to 25-28% of
# ~3,600 contacts (16-18 Oct), ~1,750 NK contacts never seen (1,450 in Beni);
# Mandima +79, Beni +66, Bunia +63 cases in the week; Vuhovi +15 on 18 Oct; NEW
# province Nord-Ubangi (Wapinda, 16 Oct); attacks on response teams (Beni, Bafwasende);
# NK suspect beds 95-99% full with 120-140 patients outside CTE; Bunia health-worker
# strike.  Net: 0/wk (secondary evidence in the reasoning file, Section 1).
# R0_SD 0.17 (unchanged): the 2026-10-14 +1 forecast (median 451) landed at 486 =
# 1.08x the median (~0.66 quantile), deaths 221 = 1.00x (~0.49 quantile).
R0_SD = 0.17
R_REVERSION = 0.80
R_WEEK_SD = 0.11
# Day-of-week: Sunday ~0.88 of the weekly mean (wk37-40 Sundays 58, 61, 49, 59;
# wk41 88, wk42 97 -> Sunday no longer reliably low, but 2 of 6 is weak evidence
# -> Sunday factor 0.88 -> 0.95).
DOW_CASES = {0: 1.0083, 1: 1.0083, 2: 1.0083, 3: 1.0083, 4: 1.0083, 5: 1.0083, 6: 0.95}
DOW_DEATHS = {i: 1.0 for i in range(7)}
# Daily over-dispersion: wk42 cases mean 69.6 sd 17.3 (40 and 97) -> NB k 22 -> 18.
# Deaths wk42 mean 31.6 sd 5.6 -> k 12 (unchanged).
NB_K_CASES = 18
NB_K_DEATHS = 12
# Backlog dumps: one Saturday-dip/Sunday-catch-up pair in wk42 (40 -> 97); NK
# carried 40-50 unburied bodies over each day; Sud-Ubangi alerts missing 4 days ->
# P_BACKLOG 0.08 (unchanged).
P_BACKLOG = 0.08
BACKLOG_FRAC = 0.30
BACKLOG_DEATH_SHARE = 0.40
# Deaths: deaths(t) / cases(t-3): wk42 221 / 504 (9-15 Oct) = 0.438; wk41 0.497;
# same-week ratios wk36-42: 0.471, 0.497, 0.467, 0.501, 0.460, 0.503, 0.455 (mean
# 0.479); CTE deaths rose (86 of 221) while community deaths fell (135 vs 157+).
# -> RHO_MEDIAN 0.495 -> 0.470 (between the latest lagged ratio and the 7-week mean).
DEATH_LAG = 3
RHO_MEDIAN = 0.470
RHO_SD = 0.07
RHO_WEEK_SD = 0.05

# ------------------------------------------------------------ turning points
# Net log change L of the 7-day reported count ending at horizon k vs the 7 days
# ending at the anchor (epi week 42: 486 / 221).  Regime "plateau": |L| <= 0.10 continued
# plateau; L > 0.10 reacceleration; L < -0.10 peak_decline (net decline).
TP_PLATEAU_BAND = 0.10
TP_STEEP_EXTRA = 0.25   # only used for growth/decline regimes; kept for reference

# ----------------------------------------------------------------- spillover
# Weekly hazard at the anchor-week DRC incidence (486/wk), scaled on each path by
# (DRC 7-day count / 463)^elasticity.  Calibration: Uganda 15 imported + 5 local
# in May-Jul; no confirmed case in any neighbour since mid-July (~13 weeks) while
# DRC ran 380-640 cases/wk -> pooled weekly hazard well below 0.1.
# (Per-country values and changes vs 2026-10-07 are justified in the reasoning
# file, Section 4.3.)
SPILL_COMMON_SD = 0.6
SPILL = {
    "Uganda":                   dict(weekly_hazard=0.028, sd=0.7, elasticity=1.0, p_local_given_import=0.45, local_lag_weight=0.7),
    "South Sudan":              dict(weekly_hazard=0.010, sd=0.7, elasticity=0.6, p_local_given_import=0.45, local_lag_weight=0.7),
    "Central African Republic": dict(weekly_hazard=0.009, sd=0.7, elasticity=0.6, p_local_given_import=0.45, local_lag_weight=0.7),
    "Rwanda":                   dict(weekly_hazard=0.011, sd=0.7, elasticity=1.0, p_local_given_import=0.30, local_lag_weight=0.7),
    "Republic of the Congo":    dict(weekly_hazard=0.006, sd=0.8, elasticity=0.5, p_local_given_import=0.40, local_lag_weight=0.7),
    "Burundi":                  dict(weekly_hazard=0.007, sd=0.7, elasticity=0.8, p_local_given_import=0.35, local_lag_weight=0.7),
    "Tanzania":                 dict(weekly_hazard=0.004, sd=0.8, elasticity=0.8, p_local_given_import=0.30, local_lag_weight=0.7),
    "Zambia":                   dict(weekly_hazard=0.002, sd=0.8, elasticity=0.5, p_local_given_import=0.30, local_lag_weight=0.7),
    "Angola":                   dict(weekly_hazard=0.002, sd=0.8, elasticity=0.5, p_local_given_import=0.30, local_lag_weight=0.7),
}

# Changes vs 2026-10-07: WHO SitRep 21 (8 Oct) places the Kenyan case's origin in
# Buta (Bas-Uele) -> Kisangani (onset ~20 Sep) -> Beni, i.e. an undetected chain in
# Bas-Uele/Tshopo; Bas-Uele has new cases again (new HZ Dakwa 8 Oct, Ganga +2 not
# isolated) and its Ervebo stock is exhausted -> CAR 0.007 -> 0.009 (Bas-Uele
# borders CAR), Republic of the Congo 0.005 -> 0.006 (Kisangani river corridor).
# Others unchanged: NK flat (~26/day; Beni +49 near Kasindi) for Uganda; Goma still 1
# case and Rwanda restricted Goma-Gisenyi crossings from 10 Oct; Haut-Uele flat
# for South Sudan; Tanzania Mwanza claim still unverified, ignored.
# One-off exposure: the Kenyan traveller's symptomatic transit through Uganda
# (1-3 Oct, entering at Kasindi per Africa CDC).  Kenyan contacts: 122 listed, none
# symptomatic (11 Oct); Uganda has reported no case.  Prior (2026-10-07 run): p = 0.07 with confirmation cdf 0.30/0.70/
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
        # + Africa CDC (9 Oct): effective contact tracing ~40%, ~70% of new cases with
        # no known contact; WHO SitRep 21: only 52% of suspects isolated
        dict(name="surveillance_process", rate=0.38, logit_sd=0.55),
        # Officials quoted by AP (13 Oct): confirmed cases are "about a third of all
        # cases" (AP paraphrase; basis not stated -> wide)
        dict(name="official_statement", rate=0.33, logit_sd=0.65),
        # epiforecasts BVDOutbreakSize v3 reporting fraction (see reasoning file)
        dict(name="model_posterior", rate=0.53, logit_sd=0.55),
        # post-mortem share of new cases: 32% 5-10 Oct (34% wk40)
        dict(name="post_mortem_share", rate=0.40, logit_sd=0.60),
    ],
    "deaths": [
        # Ituri EDS realised 57.6-78% of alerts (32 refusals on 8 Oct); NK: of 87-101
        # expected deaths/day only 36-64 bodies swabbed, 37-48 carried over; Tshopo
        # 3/8 bodies swabbed 7 Oct; Bas-Uele community-death alerts "faible et tardive";
        # WHO DON619 (8 Oct): 71% of deaths since 25 Sep occurred in the community
        dict(name="swab_coverage", rate=0.60, logit_sd=0.45),
        dict(name="model_posterior", rate=0.85, logit_sd=0.70),
        dict(name="cfr_consistency", rate=0.64, logit_sd=0.50),
    ],
}
REPORTING_STRUCT_SD = {"cases": 0.30, "deaths": 0.35}

# ------------------------------------------------------------ late reporting
# Cohort: onsets / deaths 5-11 Oct (epi week 41) that will EVENTUALLY be reported.
# Within-week incidence weighting: flat (week 41 vs 40: -0.05 cases, +0.04 deaths).
# INSP weekly profile SE39 (uploaded 12 Oct): "les retards liés à la détection de
# cas ne permet[tent] pas une meilleure évaluation de la situation".
# Cases: body mean 7.2 d (unchanged): Fataki added 1 case in 6 days (samples
# still routed with difficulty), NK suspect testing coverage low, Ituri patients
# refusing transfer; lab turnaround still same-day.  Tail Beta(2,22) unchanged.
# Deaths: body mean 2.6 -> 2.9 d: NK carried 37-48 expected bodies a day over to
# the next day (9-10 Oct); Ituri EDS refusals.  Tail unchanged.
COHORT_WEEKLY_GROWTH = 0.0
LATE = {
    "cases":  dict(mean_days=7.2, mean_logsd=0.20, cv=0.65, tail_beta=(2, 22), tail_mean_days=24.0),
    "deaths": dict(mean_days=2.9, mean_logsd=0.25, cv=0.90, tail_beta=(2, 22), tail_mean_days=18.0),
}
