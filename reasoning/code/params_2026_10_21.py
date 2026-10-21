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
# (DRC 7-day count / 486)^elasticity.  Calibration: Uganda 15 imported + 5 local
# in May-Jul; no confirmed case in any of the 9 neighbours since mid-July (~14
# weeks) while DRC ran 380-640 cases/wk -> pooled weekly hazard well below 0.1.
# Kenya (9 cases, one nosocomial cluster, 14-20 Oct) and Nigeria (1 imported,
# confirmed 20 Oct) are NOT in the neighbour set; they enter only as evidence on
# the export corridor (both travellers came from eastern DRC via Uganda).
# (Per-country values and changes vs 2026-10-14 are justified in the reasoning
# file, Section 4.3.)
SPILL_COMMON_SD = 0.6
SPILL = {
    "Uganda":                   dict(weekly_hazard=0.034, sd=0.7, elasticity=1.0, p_local_given_import=0.45, local_lag_weight=0.7),
    "South Sudan":              dict(weekly_hazard=0.011, sd=0.7, elasticity=0.6, p_local_given_import=0.45, local_lag_weight=0.7),
    "Central African Republic": dict(weekly_hazard=0.013, sd=0.7, elasticity=0.6, p_local_given_import=0.45, local_lag_weight=0.7),
    "Rwanda":                   dict(weekly_hazard=0.011, sd=0.7, elasticity=1.0, p_local_given_import=0.30, local_lag_weight=0.7),
    "Republic of the Congo":    dict(weekly_hazard=0.007, sd=0.8, elasticity=0.5, p_local_given_import=0.40, local_lag_weight=0.7),
    "Burundi":                  dict(weekly_hazard=0.007, sd=0.7, elasticity=0.8, p_local_given_import=0.35, local_lag_weight=0.7),
    "Tanzania":                 dict(weekly_hazard=0.004, sd=0.8, elasticity=0.8, p_local_given_import=0.30, local_lag_weight=0.7),
    "Zambia":                   dict(weekly_hazard=0.002, sd=0.8, elasticity=0.5, p_local_given_import=0.30, local_lag_weight=0.7),
    "Angola":                   dict(weekly_hazard=0.002, sd=0.8, elasticity=0.5, p_local_given_import=0.30, local_lag_weight=0.7),
}

# Changes vs 2026-10-14:
# * Uganda 0.028 -> 0.034: a second long-distance export transited Uganda within
#   ~3 weeks (Nigeria case: eastern DRC -> Uganda ~3 Oct -> Abuja, confirmed 20 Oct),
#   showing the Kasindi/Mpondwe corridor carries undetected infected travellers;
#   Ituri rising (Bunia +63, Mambasa +31, Mandima +79), a body from Arua (Uganda)
#   intercepted at Ariwara 13 Oct (N-0152), NK Vuhovi/Beni surge near Kasindi; the
#   NK ban on travellers from Ituri (19-25 Oct) may divert movement but not stop it.
# * CAR 0.009 -> 0.013: NEW province Nord-Ubangi (Wapinda HZ, 2 cases/1 death 16 Oct),
#   on the Ubangi side; CAR set up a checkpoint at Bema opposite Yakoma.
# * Republic of the Congo 0.006 -> 0.007: Tshopo 14 cases (9), 7 confirmed cases
#   lost to follow-up, body seized at Bafwasende; Nord-Ubangi/Ubangi river corridor.
# * South Sudan 0.010 -> 0.011: Haut-Uele 32 cases (24), Wamba; Dungu quiet.
# * Others unchanged (Goma still 1 cumulative case; Rwanda restrictions continue;
#   Tanzania 21-day monitoring; no change in Burundi/Zambia/Angola exposure).
# One-off exposure: the Kenyan index case's symptomatic transit through Uganda
# (1-3 Oct).  Prior (2026-10-14 run): p = 0.040 with remaining confirmation cdf
# 0.45 / 0.85 / 1.00 by 18 Oct / 25 Oct / 1 Nov.  By the cutoff (21 Oct; cdf
# ~0.45 + 0.40*3/7 = 0.62) Uganda has reported no case:
#   p_post = 0.040*(1-0.62) / (1 - 0.040*0.62) = 0.016
# The Kenyan nosocomial cluster (3 HCWs + relatives infected 3-4 Oct) shows the
# index was highly infectious during transit -> KENYA_TRANSIT_INFECTIVITY_BUMP
# raises this to 0.020.  Remaining cdf by 25 Oct (0.85-0.62)/0.38 = 0.61, then 1.
KENYA_TRANSIT_INFECTIVITY_BUMP = 0.004
SPILL_EXTRA_EVENTS = {
    "Uganda": dict(p=0.016 + KENYA_TRANSIT_INFECTIVITY_BUMP, cdf=[0.61, 1.00, 1.00, 1.00]),
}

# ------------------------------------------------------------ underreporting
REPORTING_SIGNALS = {
    "cases": [
        # CFR consistency: observed cumulative CFR 48.2% (4,602/9,552) vs true BDBV CFR
        # ~30-35%; with deaths ascertained ~0.66 -> ~0.66*0.32/0.482 = 0.44
        dict(name="cfr_consistency", rate=0.44, logit_sd=0.45),
        # Surveillance process: national contact follow-up 76.9-81.8% (target 95%) but
        # Bunia only 25-28% of ~3,600 contacts (16-18 Oct), ~1,750 NK contacts never
        # seen; WHO SitRep 22: only 48.9% of suspects isolated within 24 h, 49.6% of
        # suspects transferred (N-0157); Africa CDC (9 Oct) effective tracing ~40%,
        # ~70% of new cases with no known contact; both exported cases (Kenya,
        # Nigeria) were on no contact list -> 0.38 -> 0.36
        dict(name="surveillance_process", rate=0.36, logit_sd=0.55),
        # Officials quoted by AP (13 Oct): confirmed cases are "about a third of all
        # cases"; IHR EC "3-4x higher" (1/3.5 = 0.29) -> 0.32 (basis not stated -> wide)
        dict(name="official_statement", rate=0.32, logit_sd=0.65),
        # epiforecasts BVDOutbreakSize v3 reporting fraction (still not updated since 1 Oct)
        dict(name="model_posterior", rate=0.53, logit_sd=0.60),
        # post-mortem share of new cases: 28% wk42 (135 community deaths / 486),
        # 32% wk41, 34% wk40 -> 0.40 -> 0.41
        dict(name="post_mortem_share", rate=0.41, logit_sd=0.60),
    ],
    "deaths": [
        # Ituri EDS 58-83% realised, 17-24% of bodies unswabbed daily; NK 40-50
        # burials carried over each day (family refusals), 55-63% of NK deaths in
        # non-Ebola facilities; WHO SitRep 22: 67.4% community deaths; NK governor
        # gives 1,252 NK deaths to 17 Oct vs INSP 1,156 confirmed (0.92, but likely
        # incl. probable) -> 0.60 (unchanged)
        dict(name="swab_coverage", rate=0.60, logit_sd=0.45),
        dict(name="model_posterior", rate=0.85, logit_sd=0.70),
        dict(name="cfr_consistency", rate=0.64, logit_sd=0.50),
    ],
}
REPORTING_STRUCT_SD = {"cases": 0.30, "deaths": 0.35}

# ------------------------------------------------------------ late reporting
# Cohort: onsets / deaths 12-18 Oct (epi week 42) that will EVENTUALLY be reported.
# Within-week incidence weighting: flat (week 42 vs 41: +0.05 cases, -0.05 deaths).
# Cases: body mean 7.2 -> 7.5 d: NK data completeness 71% on 18 Oct and the 17 Oct
# dip (40) / 18 Oct catch-up (97); NK suspect beds 94-99% full with 120-140
# patients managed outside CTE; only 49.6% of suspects transferred; Bunia contact
# follow-up 26%; 19 Oct "Journee Stop Ebola" lockdown in NK towns and Ituri->NK
# travel ban 19-25 Oct may slow sample transport.  Lab turnaround still same-day.
# Tail Beta(2,22) unchanged.
# Deaths: body mean 2.9 d (unchanged): NK still carries 40-50 burials/day over to
# the next day; Ituri 17-24% of bodies unswabbed.  Tail unchanged.
COHORT_WEEKLY_GROWTH = 0.0
LATE = {
    "cases":  dict(mean_days=7.5, mean_logsd=0.20, cv=0.65, tail_beta=(2, 22), tail_mean_days=24.0),
    "deaths": dict(mean_days=2.9, mean_logsd=0.25, cv=0.90, tail_beta=(2, 22), tail_mean_days=18.0),
}
