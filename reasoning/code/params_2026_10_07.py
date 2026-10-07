"""Named, documented parameters for the 2026-10-07 BDBV forecast run.

Every judgment call is a named constant here; forecast_model.py turns them into
the five CSVs.  Rationale and sources: reasoning/2026-10-07_all-forecast-full.md.

Data: INSP DRC daily SitReps N-0122..N-0143 (13 Sep - 4 Oct 2026), parsed into
reasoning/data/insp_daily.csv.  N-0142 (3 Oct) was never uploaded; its day is
derived from N-0143 (cumulative 8,603 - 59 new = 8,544 on 3 Oct, i.e. +102).
N-0144 (5 Oct) not published at the cutoff (7 Oct).
"""
from datetime import date

SEED = 20261007
N_SIMS = 40000
SUFFIX = ""

FORECAST_DATE = date(2026, 10, 7)
ANCHOR_DATE = date(2026, 10, 4)          # last INSP SitRep (N-0143), a Sunday = end of epi wk 40
CURRENT_WEEK_ENDING = date(2026, 10, 4)  # late-reporting cohort = 28 Sep - 4 Oct
HORIZON_DATES = [date(2026, 10, 11), date(2026, 10, 18), date(2026, 10, 25), date(2026, 11, 1)]
COUNTRY = "DRC"
WEEK_ALIGNED_TO_ANCHOR = True

# ------------------------------------------------------------------ anchor
ANCHOR = {"cases": 8603, "deaths": 4148}  # INSP N-0143, 4 Oct 2026 (confirmed only)
BASE7 = {"cases": 487, "deaths": 224}      # epi week 40 (28 Sep - 4 Oct)
OBS_LAST_DAYS = {"cases": [55, 53, 76, 76, 66, 102, 59],
                 "deaths": [30, 28, 36, 24, 38, 34, 34]}
# Weekly series (INSP): wk30-37 plateau 567,540,579,640,563,516,586,572; wk38 475,
# wk39 383, wk40 487.  Deaths wk37-40: 284, 222, 192, 224.
# Last log-steps: cases -0.186, -0.215, +0.241; deaths -0.246, -0.145, +0.154.
G_NOW = {"cases": 0.24, "deaths": 0.15}   # latest weekly log growth (week 39 -> 40)
# Current regime: REBOUND / growth.  Week 40 rose 27% (deaths +17%), driven by
# Nord-Kivu (+62%: Katwa, Butembo, Beni, Musienene; new HZ Alimbongo 2 Oct) and
# Bunia; positivity rose 13.8% -> 16.8%; INSP: "transmission active et soutenue".
CURRENT_REGIME = "growth"

# ------------------------------------------------------------------ numbers
# LEVEL = expected daily reported cases on the anchor day.  Week-40 mean is
# 69.6/day; 3 Oct (102, the day whose SitRep N-0142 was never published) may hold
# some catch-up: BACKLOG_ADJ_3OCT cases of it are treated as non-recurring.
# (487 - 25)/7 = 66.0/day.  No forward growth adjustment to the anchor day
# (centre of week is 3.5 d earlier; at a damped +0.05/wk it would add ~2.5%):
BACKLOG_ADJ_3OCT = 25
LEVEL_MEDIAN = (487 - BACKLOG_ADJ_3OCT) / 7.0 * 2.718281828 ** (0.5 * 0.05)  # = 67.7/day
LEVEL_SD = 0.08
# Growth: the +0.24 rebound is assumed to persist only weakly (start +0.04/wk,
# reverting toward zero).  Reasons for damping: weeks 30-37 held a 516-640 plateau
# band and the series has oscillated (dip wk34-35, rebound wk36; dip wk38-39,
# rebound wk40), so a one-week jump is weak evidence of sustained growth; Ituri is
# only +14%; part of the jump may be 3 Oct catch-up.  Reasons it is positive:
# Nord-Kivu +62% with spread south (Alimbongo, Kayna), positivity up, ring
# vaccination halted in Ituri (ERVEBO stock-out 30 Sep), checkpoint attacks,
# contact follow-up 73-82%, NK suspect testing coverage < 25% (SE38 profile).
R0_MEAN = 0.04
# R0_SD widened 0.16 -> 0.18 (first pass 0.20 gave a +4 90% band of x0.36-2.8,
# judged too wide given ten weeks inside 383-640): the 2026-09-30 +1 forecast (median 344, 90% 267-444)
# missed the observed 487 above its 90% band; the realised/forecast log ratio was
# +0.35.  Ten resolved runs now give an empirical +1 log-error sd of ~0.22.
R0_SD = 0.18
R_REVERSION = 0.80
R_WEEK_SD = 0.11
# Day-of-week: Sunday ~0.88 of weekly mean (wk37-40: 58, 61, 49, 59 vs means).
DOW_CASES = {0: 1.02, 1: 1.02, 2: 1.02, 3: 1.02, 4: 1.02, 5: 1.02, 6: 0.88}
DOW_DEATHS = {i: 1.0 for i in range(7)}
# Daily over-dispersion: week-40 cases mean 69.6 sd 17.0 (k~25 after removing
# the trend); deaths mean 32.0 sd 4.9 - very regular this week, keep k=9 from the
# longer record (wk39 sd 10.6).
NB_K_CASES = 18
NB_K_DEATHS = 9
# Backlog dumps: the 3 Oct 102 (missing SitRep day) is the first suspicious
# single-day spike in ~7 weeks -> raise P_BACKLOG 0.05 -> 0.07.
P_BACKLOG = 0.07
BACKLOG_FRAC = 0.30
BACKLOG_DEATH_SHARE = 0.40
# Deaths: same-week deaths/cases wk36 0.471, wk37 0.497, wk38 0.467, wk39 0.501,
# wk40 0.460; mean 0.479.  Deaths lag cases by ~3 days.
DEATH_LAG = 3
RHO_MEDIAN = 0.475
RHO_SD = 0.07
RHO_WEEK_SD = 0.05

# ------------------------------------------------------------ turning points
# Net log change L of the 7-day reported count at horizon k vs week 40 (487/224).
# Regime "growth": |L| <= 0.10 plateau; L < -0.10 peak_decline (net turn down);
# L > G_NOW*k + 0.25 reacceleration (a markedly steeper surge than the current
# +0.24/wk rebound); other net rises = continued_trend.
TP_PLATEAU_BAND = 0.10
TP_STEEP_EXTRA = 0.25

# ----------------------------------------------------------------- spillover
# Weekly hazard at the week-40 DRC incidence (487/wk), scaled on each path by
# (DRC 7-day count / 487)^elasticity.  Calibration: Uganda 15 imported + 5 local
# in May-Jul; no confirmed case in any neighbour since mid-July (~12 weeks) while
# DRC ran 380-640 cases/wk -> pooled weekly hazard well below 0.1.
# Changes vs 2026-09-30: Nord-Kivu (+62%) now fronts Uganda (Beni/Butembo/Mutwanga
# near Kasindi-Mpondwe) and is moving south (Alimbongo, Kayna) toward
# Rutshuru/Goma -> Uganda 0.020 -> 0.024, Rwanda 0.009 -> 0.011, Burundi +0.001.
# Haut-Uele flat (24/wk), Dungu unchanged, Sud-Ubangi silent since 22 Sep ->
# South Sudan, CAR, RoC slightly down.
# Kenya's first imported case (confirmed 6 Oct; WHO AFRO / CIDRAP / Al Jazeera,
# 6 Oct) crossed from DRC into Uganda by road "through Beni" on 2 Oct and flew
# Entebbe-Nairobi on 3 Oct while ill, evading Uganda's border controls.  This
# shows the Beni-Uganda corridor is live -> Uganda base hazard 0.024 -> 0.028,
# and Tanzania (East-African onward corridor via Kenya) 0.003 -> 0.004.  Kenya
# itself is not in the neighbour set.  An unverified tanzaniainsight.com claim
# of a Mwanza case (6 Oct) is not corroborated by WHO/ECDC/wires and is ignored.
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

# One-off exposure: the Kenyan traveller's transit through Uganda (2-3 Oct, road
# Beni -> Kampala -> Entebbe, symptomatic).  P(>=1 confirmed secondary infection
# acquired in Uganda) = 0.07: most travelling Ebola cases seed no confirmed
# secondary case (Mali 2014 index child 0, Dallas 2014 2 HCWs, Lagos 2014 19);
# exposure here was short and mostly road/airport contacts, but the patient was
# late in illness (ill ~1 month, died 5 Oct) and Ugandan contacts are not yet
# traced (Daily Monitor 6 Oct).  Timing: exposure 2-3 Oct, incubation 2-21 d,
# + ~3 d to confirmation -> confirmed by 11/18/25 Oct/1 Nov with cdf below.
SPILL_EXTRA_EVENTS = {
    "Uganda": dict(p=0.07, cdf=[0.30, 0.70, 0.92, 1.00]),
}

# ------------------------------------------------------------ underreporting
REPORTING_SIGNALS = {
    "cases": [
        # CFR consistency: observed cumulative CFR 48.2% (4,148/8,603) vs true BDBV CFR
        # ~30-35% (HCW ~23-28%, in-facility 28-35%); with deaths at ~0.66 -> ~0.66*0.32/0.482
        dict(name="cfr_consistency", rate=0.44, logit_sd=0.45),
        # Surveillance process: contact follow-up 73-82% (target 95%), ring opening 42-62%,
        # suspect testing coverage < 75% over 21 d and < 25% in Nord-Kivu (SE38 profile),
        # 15-20% of cases from known contacts (MMWR) -> slightly lower than last run (0.40)
        # Africa CDC (1 Oct): only ~23% of expected contacts listed, ~80% of new cases
        # arise outside contact lists; ~50% of validated suspects transferred to a CTE
        dict(name="surveillance_process", rate=0.37, logit_sd=0.55),
        # epiforecasts BVDOutbreakSize v3 (1 Oct, data to 27 Sep): reporting fraction
        # 60% CI 0.42-0.65 (90% 0.35-0.80); infections 1.5-3.1x confirmed
        dict(name="model_posterior", rate=0.53, logit_sd=0.55),
        # post-mortem share of new cases: 34% in wk40 (32% wk39)
        dict(name="post_mortem_share", rate=0.39, logit_sd=0.60),
    ],
    "deaths": [
        # Ituri unswabbed bodies 10-27/day (28 Sep-2 Oct), Tshopo 5 on 4 Oct, vs ~19-23
        # positive community deaths/day; safe-burial completion 62-88% in Ituri; Bas-Uele
        # community-death alerts "faible et tardive"
        dict(name="swab_coverage", rate=0.62, logit_sd=0.45),
        dict(name="model_posterior", rate=0.85, logit_sd=0.70),
        dict(name="cfr_consistency", rate=0.64, logit_sd=0.50),
    ],
}
REPORTING_STRUCT_SD = {"cases": 0.30, "deaths": 0.35}

# ------------------------------------------------------------ late reporting
# Cohort: onsets / deaths 28 Sep - 4 Oct that will EVENTUALLY be reported.
# Within-week incidence weighting now uses the rising trend (+0.24/wk), which puts
# more of the cohort in the last days -> larger unreported_this_week.
# Cases: body mean 6.8 -> 7.2 d: NK suspect testing coverage < 25%, ring teams on
# strike in Bunia, checkpoint attacks slow sample transport; lab turnaround still
# same-day.  Fataki/Djugu samples blocked from Bunia since 27 Sep and no lab near
# Biakato (>100 km transport) -> heavier dragged-backlog tail, Beta(2,26)->(2,22).
# Deaths unchanged (ETU deaths same day; community swabs 1-2 d + lab).
COHORT_WEEKLY_GROWTH = 0.24
LATE = {
    "cases":  dict(mean_days=7.2, mean_logsd=0.20, cv=0.65, tail_beta=(2, 22), tail_mean_days=24.0),
    "deaths": dict(mean_days=2.6, mean_logsd=0.25, cv=0.90, tail_beta=(2, 22), tail_mean_days=18.0),
}
