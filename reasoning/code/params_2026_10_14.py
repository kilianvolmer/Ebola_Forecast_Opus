"""Named, documented parameters for the 2026-10-14 BDBV forecast run.

Every judgment call is a named constant here; forecast_model.py turns them into
the five CSVs.  Rationale and sources: reasoning/2026-10-14_all-forecast-full.md.

Data: INSP DRC daily SitReps N-0122..N-0149 (13 Sep - 10 Oct 2026), parsed into
reasoning/data/insp_daily.csv / insp_provinces.csv.  N-0149 (10 Oct, uploaded
2026-10-11 22:55 UTC) is the latest PDF on insp.cd at the cutoff.  The next
INSP report (N-0150, data 11 Oct) is not on insp.cd, but its headline,
9,066 cases / 4,381 deaths, was published by Reuters (13 Oct), AP (13 Oct) and
CIDRAP (13 Oct) quoting "the institute's latest situation report"; 9,066 - 8,978
= 88 matches AP's "88 new cases", so it is the 11 Oct report.  It is used as the
anchor (INSP figure, relayed by the press).  Every day 5-10 Oct is internally
consistent (cumulative deltas = 24 h counts; provinces sum to totals).
"""
from datetime import date

SEED = 20261014
N_SIMS = 40000
SUFFIX = ""

FORECAST_DATE = date(2026, 10, 14)
ANCHOR_DATE = date(2026, 10, 11)          # INSP N-0150 via Reuters/AP/CIDRAP; Sunday = end of epi wk 41
# Late-reporting cohort = epi week 41 (5-11 Oct).  Horizon weeks end 18/25 Oct, 1/8 Nov.
CURRENT_WEEK_ENDING = date(2026, 10, 11)
# Horizon grid = the Sundays closing epi weeks 42-45 (same grid as earlier runs:
# forecast_date + 4 d, then weekly).  +1 bridges 7 days (12-18 Oct).
HORIZON_DATES = [date(2026, 10, 18), date(2026, 10, 25), date(2026, 11, 1), date(2026, 11, 8)]
COUNTRY = "DRC"
# Anchor is a Sunday, so anchor-aligned weeks = epi weeks.
WEEK_ALIGNED_TO_ANCHOR = True

# ------------------------------------------------------------------ anchor
ANCHOR = {"cases": 9066, "deaths": 4381}  # INSP N-0150, 11 Oct 2026 (confirmed only), via Reuters/AP/CIDRAP 13 Oct
# Epi week 41 (5-11 Oct) daily reported counts (11 Oct = 9,066-8,978 and 4,381-4,336):
OBS_LAST_DAYS = {"cases": [62, 63, 59, 58, 69, 64, 88],
                 "deaths": [30, 27, 37, 33, 40, 21, 45]}
BASE7 = {"cases": sum(OBS_LAST_DAYS["cases"]), "deaths": sum(OBS_LAST_DAYS["deaths"])}  # 463 / 233
PREV7 = {"cases": 487, "deaths": 224}  # epi week 40
# Epi weeks: wk30-37 plateau 567,540,579,640,563,516,586,572; wk38 475, wk39 383,
# wk40 487, wk41 463.  Deaths wk37-41: 284, 222, 192, 224, 233.
# Latest weekly log change: cases log(463/487) = -0.051, deaths log(233/224) = +0.039.
G_NOW = {"cases": -0.051, "deaths": 0.039}
# Current regime: PLATEAU for both metrics.  Four weeks oscillating around ~450
# cases/wk (475, 383, 487, 463) after the wk30-37 band of 516-640; the weekly
# change is inside the +-0.10 plateau band for both cases (-0.05) and deaths (+0.04).
CURRENT_REGIME = "plateau"

# ------------------------------------------------------------------ numbers
# LEVEL = expected daily reported cases (weekly mean, before day-of-week factors)
# at the anchor.  Week 41 = 463; the Sunday 88 is ~1.6x the usual Sunday (0.88 x
# weekly mean = ~58) and follows a day (10 Oct) on which only 4 provinces sent
# alert/contact data, so BACKLOG_ADJ_11OCT of it is treated as catch-up.
BACKLOG_ADJ_11OCT = 15
R0_MEAN = 0.0
LEVEL_MEDIAN = (463 - BACKLOG_ADJ_11OCT) / 7.0 * 2.718281828 ** (0.5 * R0_MEAN)  # = 64.0/day
LEVEL_SD = 0.07
# Growth: zero mean (was -0.03 in the first pass on data to 10 Oct; the 88 on
# 11 Oct and WHO SitRep 21 / DON619 "uncontrolled"/"intense" moved it to 0).  For decline: Ituri new cases fell from 38/day
# (wk40) to 31.5/day (5-10 Oct); positivity 15.1% (wk41 so far) vs 16.8% (wk40);
# contact follow-up up to 80-83.5% (73-82% wk40); epiforecasts Rt < 1 nationally;
# 5-week drift from wk37 (572) to wk41 (~430) = -0.07/wk.  Against: Mandima +64
# cases in 6 days (56 in all of wk40), Beni +49; NK flat at ~26/day; Ervebo stock
# exhausted in Ituri and Bas-Uele; NK bodies carried over (37-48/day unswabbed);
# new HZ Dakwa (Bas-Uele); WHO SitRep 21 (8 Oct): community share of deaths
# 61 -> 64 -> 67%, only 52% of suspects isolated; Africa CDC (9 Oct) effective
# contact tracing ~40%, ~70% of new cases with no known contact; the Kenyan case
# began in Buta/Kisangani (undetected chain).  Net: 0/wk, mean-reverting.
# R0_SD 0.17 (0.18 last run): the 2026-10-07 +1 forecast (median 487) is on
# landed at 463 = 0.95x the median (lo20-lo10 band), deaths 233 = 1.03x; the empirical +1
# log-error sd over eleven resolved runs is ~0.22, which the level, growth and
# count noise reproduce at +1 (see reasoning file Section 3).
R0_SD = 0.17
R_REVERSION = 0.80
R_WEEK_SD = 0.11
# Day-of-week: Sunday ~0.88 of the weekly mean (wk37-40 Sundays 58, 61, 49, 59).
DOW_CASES = {0: 1.02, 1: 1.02, 2: 1.02, 3: 1.02, 4: 1.02, 5: 1.02, 6: 0.88}
DOW_DEATHS = {i: 1.0 for i in range(7)}
# Daily over-dispersion: wk41 cases mean 66.1 sd 10.3 (incl. Sunday 88), wk40 sd
# 17 incl. the 3 Oct spike -> k 18 -> 22.  Deaths wk41 mean 33.3 sd 7.8 -> k 9 -> 12.
NB_K_CASES = 22
NB_K_DEATHS = 12
# Backlog dumps: two catch-up-like days in two weeks (3 Oct 102, 11 Oct 88); on 8
# and 10 Oct alerts/contacts came from only 4 provinces, and NK carried 37-48
# unswabbed bodies a day into the next day -> P_BACKLOG 0.07 -> 0.08 per week.
P_BACKLOG = 0.08
BACKLOG_FRAC = 0.30
BACKLOG_DEATH_SHARE = 0.40
# Deaths: deaths(t) / cases(t-3): wk41 233/469 (2-8 Oct) = 0.497 (0.52 without the
# 25-case 3 Oct catch-up), wk40 224/430 = 0.52; same-week ratios wk36-41
# 0.471, 0.497, 0.467, 0.501, 0.460, 0.503 -> 0.495.
DEATH_LAG = 3
RHO_MEDIAN = 0.495
RHO_SD = 0.07
RHO_WEEK_SD = 0.05

# ------------------------------------------------------------ turning points
# Net log change L of the 7-day reported count ending at horizon k vs the 7 days
# ending at the anchor (epi week 41: 463 / 233).  Regime "plateau": |L| <= 0.10 continued
# plateau; L > 0.10 reacceleration; L < -0.10 peak_decline (net decline).
TP_PLATEAU_BAND = 0.10
TP_STEEP_EXTRA = 0.25   # only used for growth/decline regimes; kept for reference

# ----------------------------------------------------------------- spillover
# Weekly hazard at the anchor-week DRC incidence (463/wk), scaled on each path by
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
