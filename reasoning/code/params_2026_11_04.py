"""Named, documented parameters for the 2026-11-04 BDBV forecast run.

Every judgment call is a named constant here; forecast_model.py turns them into
the five CSVs.  Rationale and sources: reasoning/2026-11-04_all-forecast-full.md.

Data: INSP DRC daily SitReps N-0165..N-0171 (26 Oct - 1 Nov 2026), parsed into
reasoning/data/insp_daily.csv / insp_provinces.csv (notes in insp_notes.md).
N-0171 (1 Nov, uploaded 2026-11-03 09:41 UTC) is the latest PDF on insp.cd at the
cutoff (N-0172, 2 Nov, 404).  Week 44 (26 Oct - 1 Nov) reconciles exactly except
(a) +3 Nord-Ubangi cases added silently on 28 Oct (new HZ Yakoma), so the net
increase is 472 cases (stated 24 h counts sum to 469); (b) the Ituri death
"harmonisation" published in N-0169 (30 Oct: +314 deaths, total 5,372) and
withdrawn without comment in N-0170 (5,103 = 5,026 + 32 + 45).  The continuing
(un-harmonised) series is used: week 44 = 239 deaths.
"""
from datetime import date

SEED = 20261104
N_SIMS = 40000
SUFFIX = ""

FORECAST_DATE = date(2026, 11, 4)
ANCHOR_DATE = date(2026, 11, 1)           # INSP N-0171; Sunday = end of epi wk 44
# Late-reporting cohort = epi week 44 (26 Oct - 1 Nov).  Horizon weeks end 8/15/22/29 Nov.
CURRENT_WEEK_ENDING = date(2026, 11, 1)
# Horizon grid = the Sundays closing epi weeks 45-48 (forecast_date + 4 d, then
# weekly, as in all earlier runs).  +1 bridges 7 days (2 - 8 Nov).
HORIZON_DATES = [date(2026, 11, 8), date(2026, 11, 15), date(2026, 11, 22), date(2026, 11, 29)]
COUNTRY = "DRC"
WEEK_ALIGNED_TO_ANCHOR = True

# ------------------------------------------------------------------ anchor
ANCHOR = {"cases": 10532, "deaths": 5126}  # INSP N-0171, 1 Nov 2026 (confirmed only)
# Epi week 44 daily NET increases of the cumulative series (28 Oct: 78 stated + 3
# Yakoma; 30/31 Oct deaths on the continuing series 32, 45):
OBS_LAST_DAYS = {"cases": [81, 52, 81, 77, 63, 53, 65],
                 "deaths": [41, 32, 32, 34, 32, 45, 23]}
BASE7 = {"cases": 472, "deaths": 239}
PREV7 = {"cases": 508, "deaths": 285}  # epi week 43
# Epi weeks 38-44 cases 475, 383, 487, 463, 486, 508, 472; deaths 222, 192, 224,
# 233, 221, 285, 239.  Latest log step: cases log(472/508) = -0.074,
# deaths log(239/285) = -0.176.
G_NOW = {"cases": -0.074, "deaths": -0.176}
# Current regime: PLATEAU for both.  Cases: seven weeks in 383-508 (mean 468),
# latest step -0.07 inside the +-0.10 band.  Deaths: week 44 (239) is back inside
# the 192-239 band after the week-43 excursion (285); 7-week mean 231.
CURRENT_REGIME = "plateau"

# ------------------------------------------------------------------ numbers
# LEVEL = expected daily reported cases at the anchor.  Week 44 = 472; it fell
# within the week (288 in 26-29 Oct = 72/day; 181 in 30 Oct-1 Nov = 60/day).
# Part of the late-week drop is reporting (Tshopo 0,0,0 on 6-9 samples/day with
# Bafwasende suspended; Bas-Uele province-wide nurses' strike; CTE Kasenyi and
# Tchomia not reporting; NK care-data completeness 71-79%, Beni/Butembo/Musienene
# missing 1 Nov; NK alerts down to ~1,100-1,200/day).  So weight 0.8 on week 44,
# 0.2 on week 43, rather than the 3-day mean.
BACKLOG_ADJ_ANCHOR = 0  # no dump in week 44 (the +3 Yakoma is too small to matter)
LEVEL_W_LAST = 0.8
# Mean weekly log growth.  Down: national -7%, Ituri -12% (Mandima +96 -> +58,
# 1 Nov = 19, lowest Ituri day), NK -7% (Mabalako, Butembo down), Elikya CTE in
# Bunia closed for lack of patients, SE42 EpiEstim Rt ~0.93-1.02 in the big zones
# (Beni, Bunia, Mandima, Katwa).  Up: Mutwanga (+21 in 6 days, 11 on 1 Nov),
# Mambasa (+9 -> +22), Oicha flare (provincial 107 vs INSP 93), Haut-Uele +48%,
# Rt > 1 in Bafwasende, Aru, Mutwanga, Mambasa, Oicha, Vuhovi; 1 new HZ (Yakoma);
# Beni CTEs over capacity (~80 patients / ~60 beds); CDC (2 Nov) scenario C
# "rate of new cases continuing to increase" most likely; Africa CDC "not
# winning".  Net: a small downward tilt R0_MEAN -0.02 (from +0.03).
R0_MEAN = -0.02
LEVEL_MEDIAN = ((LEVEL_W_LAST * (472 - BACKLOG_ADJ_ANCHOR) + (1 - LEVEL_W_LAST) * 508) / 7.0
                * 2.718281828 ** (0.5 * R0_MEAN))  # = 479.2 / 7 * e^-0.01 = 67.8/day
LEVEL_SD = 0.07
# Calibration: 2026-10-28 +1 case forecast median 522 -> observed 472 at ~0.26
# quantile; earlier three weeks at 0.62-0.66.  PIT spread is fine -> R0_SD 0.17
# and R_WEEK_SD 0.12 unchanged.
R0_SD = 0.17
R_REVERSION = 0.80
R_WEEK_SD = 0.12
# Day-of-week: Sunday 1 Nov 65 (week mean 67) -> the Sunday excess has gone;
# factor 1.05 -> 1.02 (only affects intra-week shape).
DOW_CASES = {0: 0.9967, 1: 0.9967, 2: 0.9967, 3: 0.9967, 4: 0.9967, 5: 0.9967, 6: 1.02}
DOW_DEATHS = {i: 1.0 for i in range(7)}
# Daily over-dispersion: wk44 cases mean 67.4 sd 12.0 -> NB k ~ 60, wk43 ~26 ->
# keep 18 (conservative); deaths wk44 mean 34.1 sd 7.0 -> k ~ 31, keep 12.
NB_K_CASES = 18
NB_K_DEATHS = 12
# Backlog: multiple strikes (Tshopo, Bas-Uele, Kasenyi/Tchomia CTE), Bafwasende
# suspended, NK care data incomplete -> catch-up dumps when they end.
# P_BACKLOG 0.10 -> 0.12.
P_BACKLOG = 0.12
BACKLOG_FRAC = 0.30
BACKLOG_DEATH_SHARE = 0.40
# Deaths: same-week ratios wk37-44: 0.497, 0.467, 0.501, 0.460, 0.503, 0.455,
# 0.561, 0.506 (8-wk mean 0.494).  Lagged (3 d) ratio wk44 = 239/535 = 0.447,
# wk43 0.609.  The 2026-10-28 RHO 0.510 gave 261 vs observed 239 (~0.30 quantile).
# 1 Nov had only 3 CTE deaths with CTE Kasenyi not reporting (strike) -> small
# catch-up risk.  RHO_MEDIAN 0.510 -> 0.495, RHO_SD 0.08 unchanged.
DEATH_LAG = 3
RHO_MEDIAN = 0.495
RHO_SD = 0.08
RHO_WEEK_SD = 0.05
# Ituri death harmonisation (N-0169, 30 Oct): +314 deaths published then withdrawn
# by INSP; ECDC (3 Nov) notes the 314 "were not reflected" in later reports;
# Africa CDC (AFP, 3 Nov) already reports 5,372.  If INSP re-adopts it, the
# reported cumulative jumps ~+314 (size uncertain: the reconciliation covered 97%
# of HZ and may be updated).  Hazard of (re)adoption per horizon week
# 0.15, 0.10, 0.08, 0.06 -> P(adopted by +4) = 1 - .85*.90*.92*.94 = 0.34.
# It is a reporting artefact; it enters reported counts (Numbers) and therefore
# the reported-series regimes (Turning points), not transmission or spillover.
ITURI_HARMONISATION_P_WEEK = [0.15, 0.10, 0.08, 0.06]
ITURI_HARMONISATION_SIZE = 314
STEP_REVISIONS = [
    dict(metric="deaths", size_median=ITURI_HARMONISATION_SIZE, size_logsd=0.10,
         week_hazard=ITURI_HARMONISATION_P_WEEK),
]

# ------------------------------------------------------------ turning points
# Net log change L of the 7-day reported count ending at horizon k vs the 7 days
# ending at the anchor (epi week 44: 472 / 239).  Plateau regime: |L| <= 0.10
# continued plateau; L > 0.10 reacceleration; L < -0.10 peak_decline.
TP_PLATEAU_BAND = 0.10
TP_STEEP_EXTRA = 0.25   # only used for growth/decline regimes

# ----------------------------------------------------------------- spillover
# Weekly hazard at the anchor-week DRC incidence (472/wk), scaled on each path by
# (DRC 7-day count / 472)^elasticity.  The 2026-10-28 hazards were set at 508/wk;
# they are first rescaled by (472/508)^elasticity (= 0.929 at elasticity 1) and
# then adjusted for news (reasoning file 4.3).  Calibration: Uganda 15 imported +
# 5 local in May-Jul; no confirmed case in any of the 9 neighbours since mid-July
# (~16 weeks) while DRC ran 380-640 cases/wk.  Kenya (9/2, last case 19-20 Oct,
# contacts released) and Nigeria (1 imported; 62 contacts to 13 Nov, NE suspects
# negative) are NOT neighbours; they enter only as export-corridor evidence.
SPILL_COMMON_SD = 0.6
SPILL = {
    # 0.037*0.929 = 0.0344 -> 0.036: Mutwanga/Oicha (Kasindi-Mpondwe axis) rising,
    # Beni CTEs saturated; offset by Uganda's 21-day quarantine of returnees.
    "Uganda":                   dict(weekly_hazard=0.036, sd=0.7, elasticity=1.0, p_local_given_import=0.45, local_lag_weight=0.7),
    # 0.010*0.956 -> 0.010: Haut-Uele +48% (Wamba, Pawa, Isiro - away from the
    # Aba/Faradje border) roughly offsets the rescale.
    "South Sudan":              dict(weekly_hazard=0.010, sd=0.7, elasticity=0.6, p_local_given_import=0.45, local_lag_weight=0.7),
    # 0.014*0.956 = 0.0134 -> 0.017: new HZ Yakoma (3 cases) on the Ubangi river
    # at the CAR border, Nord-Ubangi 6 cases in 2 HZ, alerts never reported, no
    # CTE; CAR stepped up river screening (29 Oct).
    "Central African Republic": dict(weekly_hazard=0.017, sd=0.7, elasticity=0.6, p_local_given_import=0.45, local_lag_weight=0.7),
    # 0.012*0.929 = 0.011: no news; NK -7%.
    "Rwanda":                   dict(weekly_hazard=0.011, sd=0.7, elasticity=1.0, p_local_given_import=0.30, local_lag_weight=0.7),
    "Republic of the Congo":    dict(weekly_hazard=0.007, sd=0.8, elasticity=0.5, p_local_given_import=0.40, local_lag_weight=0.7),
    # 0.009*0.943 = 0.0085: no news on the repatriated bodies.
    "Burundi":                  dict(weekly_hazard=0.0085, sd=0.7, elasticity=0.8, p_local_given_import=0.35, local_lag_weight=0.7),
    "Tanzania":                 dict(weekly_hazard=0.004, sd=0.8, elasticity=0.8, p_local_given_import=0.30, local_lag_weight=0.7),
    "Zambia":                   dict(weekly_hazard=0.002, sd=0.8, elasticity=0.5, p_local_given_import=0.30, local_lag_weight=0.7),
    "Angola":                   dict(weekly_hazard=0.002, sd=0.8, elasticity=0.5, p_local_given_import=0.30, local_lag_weight=0.7),
}
# One-off Uganda exposure: the Nigerian case (onset 7 Oct) probably infected in
# Kampala via relatives from West Nile who had been in DRC.  Last run p = 0.05
# with cdf 0.35 by +1.  A week passed with no Ugandan case (X9) ->
# posterior 0.05*(1-0.35)/(1-0.05*0.35) = 0.033; with the exposure now ~4 weeks
# old, the remaining detection is spread as cdf 0.40/0.70/0.90/1.00.
# Kenyan transit residual (0.003 last run) -> 0: contacts' follow-up completed
# 25 Oct and no case since (cdf was 1.0 by the last run's +1).
UGANDA_KAMPALA_CHAIN_P = 0.033
SPILL_EXTRA_EVENTS = {
    "Uganda": dict(p=UGANDA_KAMPALA_CHAIN_P, cdf=[0.40, 0.70, 0.90, 1.00]),
}

# ------------------------------------------------------------ underreporting
REPORTING_SIGNALS = {
    "cases": [
        # CFR consistency: observed CFR 48.7% (5,126/10,532) vs true ~32%; deaths
        # ascertained ~0.66 -> 0.66*0.32/0.487 = 0.43 (unchanged)
        dict(name="cfr_consistency", rate=0.43, logit_sd=0.45),
        # Surveillance process: <25% of new cases known contacts (AFP 3 Nov), ~80%
        # outside monitored contacts (Africa CDC via AP 31 Oct); NK follow-up 79%,
        # Beni 64.7%, Kayna 0/141; Tshopo 44-69%; Bafwasende response suspended,
        # 2 escaped confirmed at large; Bas-Uele strike (no rings); NK alerts down
        # ~45%; Oicha provincial 107 vs INSP 93 -> 0.34 -> 0.33
        dict(name="surveillance_process", rate=0.33, logit_sd=0.55),
        # Officials: "about a third" (AP 13 Oct); Africa CDC "30-40% of cases
        # detected" (cited by CDC 2 Nov); ECDC 3 Nov "likely larger" -> 0.32
        dict(name="official_statement", rate=0.32, logit_sd=0.65),
        # epiforecasts BVDOutbreakSize reporting fraction (still data to 27 Sep)
        dict(name="model_posterior", rate=0.53, logit_sd=0.70),
        # post-mortem share: community deaths / new cases 33.0% wk44 (35.5% wk43)
        dict(name="post_mortem_share", rate=0.40, logit_sd=0.60),
    ],
    "deaths": [
        # Ituri burial teams fail to swab 17-22% of bodies; NK 37-48 burials
        # carried over daily; Bas-Uele no safe burials (strike); Bunia 26
        # untested community deaths reported (Radio Okapi 29 Oct); WHO (AP 31
        # Oct): ~1/3 of recorded deaths outside CTE before testing -> 0.58
        dict(name="swab_coverage", rate=0.58, logit_sd=0.45),
        dict(name="model_posterior", rate=0.85, logit_sd=0.70),
        dict(name="cfr_consistency", rate=0.64, logit_sd=0.50),
    ],
}
REPORTING_STRUCT_SD = {"cases": 0.30, "deaths": 0.35}
# NB the +314 Ituri harmonisation deaths are historical deaths that may still be
# reported -> they are late reporting of old cohorts (Numbers step), not part of
# the never-reported share and not part of the week-44 cohort.

# ------------------------------------------------------------ late reporting
# Cohort: onsets / deaths 26 Oct - 1 Nov (epi week 44) that will EVENTUALLY be
# reported.  Within-week weighting -0.074/wk.
# Cases: body mean 7.8 -> 8.1 d: strikes in Tshopo, Bas-Uele (no sampling of
# bodies, no rings), CTE Kasenyi/Tchomia; Bafwasende suspended; NK care data
# 71-79% complete with Beni/Butembo missing 1 Nov; NK alerts down ~45% (alerts
# not raised now are sampled later or never).  Tail Beta(2,20) unchanged.
# Deaths: body mean 3.1 -> 3.3 d: NK 37-48 burials carried over daily, Bas-Uele
# no SDB, 1 Nov only 3 CTE deaths (Kasenyi not reporting).  Tail unchanged.
COHORT_WEEKLY_GROWTH = -0.074
LATE = {
    "cases":  dict(mean_days=8.1, mean_logsd=0.20, cv=0.65, tail_beta=(2, 20), tail_mean_days=24.0),
    "deaths": dict(mean_days=3.3, mean_logsd=0.25, cv=0.90, tail_beta=(2, 22), tail_mean_days=18.0),
}
