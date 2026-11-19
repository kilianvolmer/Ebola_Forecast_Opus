"""Named, documented parameters for the 2026-11-18 BDBV forecast run.

Every judgment call is a named constant here; forecast_model.py turns them into
the five CSVs.  Rationale and sources: reasoning/2026-11-18_all-forecast-full.md.

Data: INSP DRC daily SitReps N-0180..N-0186 (10 - 16 Nov 2026), parsed into
reasoning/data/insp_daily.csv / insp_provinces.csv (notes in insp_notes.md,
section "Update collected 2026-11-18").  All seven reports of epi week 46 were
published (no back-calculation needed).  Epi week 46 (9 - 15 Nov) = 442 cases /
239 deaths (net change of the cumulative, 10,990 -> 11,432 and 5,354 -> 5,593).
No death harmonisation adopted (Ituri 'A ventiler' 493 kept; NK deaths move only
by stated counts).  A Tshopo Lubunga '2**' death entry ("en cours
d'harmonisation") on 15 Nov was reversed on 16 Nov (16 Nov net +37 vs 39 stated).
Cross-checks: ECDC 12/13/16 Nov and US CDC 17 Nov give identical totals.
"""
from datetime import date

SEED = 20261118
N_SIMS = 40000
SUFFIX = ""

FORECAST_DATE = date(2026, 11, 18)
ANCHOR_DATE = date(2026, 11, 15)          # INSP N-0185; Sunday = end of epi wk 46
# Late-reporting cohort = epi week 46 (9 - 15 Nov).  Horizon weeks end 22/29 Nov, 6/13 Dec.
CURRENT_WEEK_ENDING = date(2026, 11, 15)
# Horizon grid = the Sundays closing epi weeks 47-50 (forecast_date + 4 d, then
# weekly, as in all earlier runs).  +1 bridges 7 days (16 - 22 Nov).
HORIZON_DATES = [date(2026, 11, 22), date(2026, 11, 29), date(2026, 12, 6), date(2026, 12, 13)]
COUNTRY = "DRC"
WEEK_ALIGNED_TO_ANCHOR = True

# ------------------------------------------------------------------ anchor
ANCHOR = {"cases": 11432, "deaths": 5593}  # INSP N-0185, 15 Nov 2026 (confirmed only)
# Epi week 46 daily NET increases (all published):
OBS_LAST_DAYS = {"cases": [52, 72, 83, 57, 62, 60, 56],
                 "deaths": [33, 46, 38, 34, 27, 36, 25]}
# Already published after the anchor and before the cutoff: INSP N-0186 (16 Nov,
# uploaded 2026-11-17 19:12 UTC) 72 cases / net +37 deaths (39 stated minus the
# reversed Lubunga '2**').  Fixed on every path: +1 = 72 + simulated 17 - 22 Nov.
OBS_POST_ANCHOR = {"cases": [72], "deaths": [37]}
BASE7 = {"cases": 442, "deaths": 239}
PREV7 = {"cases": 458, "deaths": 228}  # epi week 45
# Epi weeks 39-46 cases 383, 487, 463, 486, 508, 472, 458, 442; deaths 192, 224,
# 233, 221, 285, 239, 228, 239.  Latest log step: cases log(442/458) = -0.036,
# deaths log(239/228) = +0.047.
G_NOW = {"cases": -0.036, "deaths": +0.047}
# Current regime: PLATEAU for both (nine weeks in 383-508 cases, three straight
# small declines -7%, -3%, -3.5% that are each inside +-0.10; deaths 228-239 for
# three weeks).
CURRENT_REGIME = "plateau"

# ------------------------------------------------------------------ numbers
# LEVEL = expected daily reported cases at the anchor.  Week 46 = 442 (63.1/day),
# week 45 = 458.  Within week 46 flat after the 11 Nov peak (83): 57, 62, 60, 56.
# 16 Nov = 72 enters directly via OBS_POST_ANCHOR.  Weight 0.8 on week 46.
BACKLOG_ADJ_ANCHOR = 0  # no dump in week 46
LEVEL_W_LAST = 0.8
# Mean weekly log growth.  Down: third consecutive weekly fall (-3.5%); WHO DG
# 17 Nov "rapid transmission halted in most early epicentres"; UN News 13 Nov
# sharp falls in Bunia/Mongbwalu/Rwampara/Nizi; Ituri provincial authorities
# "en diminution"; epiforecasts (dev, data to 14 Nov) Rt 0.90-1.02 (30% CrI),
# P(R>1) Beni 67% -> 21%; INSP SE44 profile "baisse de transmission a confirmer";
# NK cases -16% (Beni 103 -> 71).  Ascertainment-down (reported counts lower,
# not transmission): ETC/CT strike Butembo/Katwa/Musienene, full stoppage from
# 16 Nov; NK lab only 150 samples on 13 Nov.
# Up: Haut-Uele +46% with new HZ Watsa (gold-mine zone, 10 cases); Bunia 35 -> 51,
# Mangala 21 -> 31, Oicha 13 -> 25; Bafwasende first case since suspension;
# ADF massacres in Mambasa 9-12 Nov (44 killed) and >1,000 contacts lost after
# Cantine-Aloya; NK Ervebo 247 doses left; >80% of new cases not on contact
# lists (Africa CDC); 16 Nov = 72; MSF/Africa CDC "not under control".
# Calibration: R0_MEAN -0.015 gave +1 median 445 vs observed 442 (0.47 quantile).
# Net: R0_MEAN -0.015 -> -0.02 (third small decline in a row and the NK strike
# depressing reported counts; HU expansion keeps the tilt small).
R0_MEAN = -0.02
LEVEL_MEDIAN = ((LEVEL_W_LAST * (442 - BACKLOG_ADJ_ANCHOR) + (1 - LEVEL_W_LAST) * 458) / 7.0
                * 2.718281828 ** (0.5 * R0_MEAN))  # = 445.2 / 7 * e^-0.01 = 63.0/day
LEVEL_SD = 0.07
# Calibration: positions of the four horizons ending 15 Nov were 0.47, 0.42,
# 0.31, 0.44 (cases) and 0.57, 0.51, 0.36, 0.55 (deaths); with the 8 Nov set
# (0.41, 0.29, 0.45, 0.51 / 0.37, 0.26, 0.52, 0.52) all 16 inside the 50%
# bands -> intervals slightly too wide if anything; keep spreads (regime-change
# risk from the strike and HU expansion is not in the backtest).
R0_SD = 0.17
R_REVERSION = 0.80
R_WEEK_SD = 0.12
# Day-of-week: Sunday 15 Nov 56 (week mean 63) -> Sunday factor 1.02 -> 1.00.
DOW_CASES = {i: 1.0 for i in range(7)}
DOW_DEATHS = {i: 1.0 for i in range(7)}
# Daily over-dispersion: wk46 cases mean 63.1 sd 10.6 -> NB k ~ 60; keep 18.
NB_K_CASES = 18
NB_K_DEATHS = 12
# Backlog: Butembo/Katwa/Musienene ETC strike (from 12 Nov, full 16 Nov) ->
# catch-up dump when it ends; NU Radi One lab started 15 Nov with 51-sample
# backlog and unentered Wapinda positives; HU alerts ND 4 of 7 days.  Keep 0.12.
P_BACKLOG = 0.12
BACKLOG_FRAC = 0.30
BACKLOG_DEATH_SHARE = 0.40
# Deaths: same-week ratios wk38-46: 0.467, 0.501, 0.460, 0.503, 0.455, 0.561,
# 0.506, 0.498, 0.541 (9-wk mean 0.499).  RHO 0.495 gave +1 median 232 vs 239
# (0.57 quantile).  NK deaths rose (93 -> 113) while NK cases fell: late
# community deaths of earlier cases.  RHO 0.495 -> 0.50.
DEATH_LAG = 3
RHO_MEDIAN = 0.50
RHO_SD = 0.08
RHO_WEEK_SD = 0.05
# Step revisions (reporting artefacts of OLD deaths; enter reported Numbers and
# reported-series regimes, not transmission or spillover):
# (a) Ituri +314 harmonisation: 16 days without re-adoption; Africa CDC's 14 Nov
#     totals now match the INSP (unharmonised) series (inference, secondary
#     evidence Z-items).  Hazard 0.08/0.06/0.05/0.04 -> 0.05/0.04/0.03/0.03
#     -> P(by +4) = 0.14.
# (b) Nord-Kivu provincial vs INSP deaths gap (Congo Quotidien 10 Nov: 1,649 vs
#     1,505, i.e. ~140; Radio Moto/actualite.cd ~230); nothing signals a
#     reconciliation -> hazard 0.03 -> 0.025/week (P by +4 = 0.10), size 230 ->
#     190 (logsd 0.30 -> 0.35).
ITURI_HARMONISATION_P_WEEK = [0.05, 0.04, 0.03, 0.03]
ITURI_HARMONISATION_SIZE = 314
NK_DEATH_RECONCILIATION_P_WEEK = [0.025, 0.025, 0.025, 0.025]
NK_DEATH_RECONCILIATION_SIZE = 190
STEP_REVISIONS = [
    dict(metric="deaths", size_median=ITURI_HARMONISATION_SIZE, size_logsd=0.10,
         week_hazard=ITURI_HARMONISATION_P_WEEK),
    dict(metric="deaths", size_median=NK_DEATH_RECONCILIATION_SIZE, size_logsd=0.35,
         week_hazard=NK_DEATH_RECONCILIATION_P_WEEK),
]

# ------------------------------------------------------------ turning points
# Net log change L of the 7-day reported count ending at horizon k vs the 7 days
# ending at the anchor (epi week 46: 442 / 239).  Plateau regime: |L| <= 0.10
# continued plateau; L > 0.10 reacceleration; L < -0.10 peak_decline.
TP_PLATEAU_BAND = 0.10
TP_STEEP_EXTRA = 0.25   # only used for growth/decline regimes

# ----------------------------------------------------------------- spillover
# Weekly hazard at the anchor-week DRC incidence (442/wk), scaled on each path by
# (DRC 7-day count / 442)^elasticity.  2026-11-11 hazards (set at 458/wk) first
# rescaled by (442/458)^elasticity (0.965 at elasticity 1), then news-adjusted.
# Calibration: Uganda 15 imported + 5 local in May-Jul; no confirmed case in any
# of the 9 neighbours since mid-July (~18 weeks) at 380-640 DRC cases/wk; no
# suspected case reported in any neighbour 11-18 Nov.
SPILL_COMMON_SD = 0.6
SPILL = {
    # 0.037*0.965 = 0.0357 -> 0.035: Beni fell 103 -> 71 and P(R>1) Beni 21%;
    # Oicha +25 and Mutwanga still active (Kasindi axis); Bunia up 35 -> 51 (Mahagi/
    # Aru routes); >1,000 contacts lost after Cantine-Aloya; no Ugandan alert.
    "Uganda":                   dict(weekly_hazard=0.035, sd=0.7, elasticity=1.0, p_local_given_import=0.45, local_lag_weight=0.7),
    # 0.0095*0.979 = 0.0093 -> 0.011: Haut-Uele +46%, new HZ Watsa (Kibali/Durba
    # mining, mobile workforce, ~150-200 km from the South Sudan border); South
    # Sudan 76 alerts all negative, government rejected embassy warnings (13 Nov).
    "South Sudan":              dict(weekly_hazard=0.011, sd=0.7, elasticity=0.6, p_local_given_import=0.45, local_lag_weight=0.7),
    # 0.017*0.979 = 0.0166 -> 0.017: CAR MoH warning (11 Nov) re Yakoma; Wapinda
    # infant positive and CTE death not yet in tables; NU lab just opened.
    "Central African Republic": dict(weekly_hazard=0.017, sd=0.7, elasticity=0.6, p_local_given_import=0.45, local_lag_weight=0.7),
    # 0.0105*0.965 = 0.0101 -> 0.010: NK cases -16%; Butembo/Katwa strike (less
    # detection near the southern corridor cuts both ways).
    "Rwanda":                   dict(weekly_hazard=0.010, sd=0.7, elasticity=1.0, p_local_given_import=0.30, local_lag_weight=0.7),
    # Tshopo +10 (Bafwasende, Kisangani river port) - small, unchanged.
    "Republic of the Congo":    dict(weekly_hazard=0.007, sd=0.8, elasticity=0.5, p_local_given_import=0.40, local_lag_weight=0.7),
    # 0.0083*0.972 = 0.0081 -> 0.008: rescale only.
    "Burundi":                  dict(weekly_hazard=0.008, sd=0.7, elasticity=0.8, p_local_given_import=0.35, local_lag_weight=0.7),
    "Tanzania":                 dict(weekly_hazard=0.004, sd=0.8, elasticity=0.8, p_local_given_import=0.30, local_lag_weight=0.7),
    "Zambia":                   dict(weekly_hazard=0.002, sd=0.8, elasticity=0.5, p_local_given_import=0.30, local_lag_weight=0.7),
    "Angola":                   dict(weekly_hazard=0.002, sd=0.8, elasticity=0.5, p_local_given_import=0.30, local_lag_weight=0.7),
}
# One-off Uganda exposure (Nigerian case probably infected in Kampala, onset 7 Oct):
# last run p = 0.020 with cdf 0.50 by +1; another week with no Ugandan case ->
# posterior 0.020*(1-0.50)/(1-0.020*0.50) = 0.0101 -> 0.010; 42 days after onset
# reached 18 Nov -> any remaining chain would surface within ~2 weeks:
# cdf 0.70/1.00/1.00/1.00.
UGANDA_KAMPALA_CHAIN_P = 0.010
SPILL_EXTRA_EVENTS = {
    "Uganda": dict(p=UGANDA_KAMPALA_CHAIN_P, cdf=[0.70, 1.00, 1.00, 1.00]),
}

# ------------------------------------------------------------ underreporting
REPORTING_SIGNALS = {
    "cases": [
        # CFR consistency: observed CFR 48.9% (5,593/11,432) vs true ~32%; deaths
        # ascertained ~0.66 -> 0.66*0.32/0.489 = 0.43 (unchanged)
        dict(name="cfr_consistency", rate=0.43, logit_sd=0.45),
        # Surveillance process: contact follow-up up to ~83% (from ~79%), BUT >80%
        # of new cases not on contact lists (Africa CDC), MSF 9% known contacts in
        # Ituri; >1,000 contacts lost after Cantine-Aloya, 3 confirmed cases
        # unaccounted (WHO 11 Nov); Bafwasende facilities closed ~2 weeks; HU
        # alerts ND 4/7 days; NK ETC strike from 16 Nov -> 0.32 unchanged
        dict(name="surveillance_process", rate=0.32, logit_sd=0.55),
        # Officials: "about a third" (AP); Africa CDC "30-40% detected" -> 0.32
        dict(name="official_statement", rate=0.32, logit_sd=0.65),
        # epiforecasts (dev, data to 14 Nov): infections 1.4-3.0x confirmed ->
        # 0.33-0.71, centre ~0.48; joint fit fails convergence -> logit sd 0.65
        dict(name="model_posterior", rate=0.48, logit_sd=0.65),
        # post-mortem share: community deaths / new cases 32.1% wk46 (31.0% wk45)
        dict(name="post_mortem_share", rate=0.40, logit_sd=0.60),
    ],
    "deaths": [
        # Swab coverage: ~2/3 of deaths in the community; Tshopo bodies largely
        # unswabbed, Bafwasende closed; Mandima civil-society tally (unverified)
        # 445 deaths vs INSP; under-5 deaths 95.5% in community (SE44) -> 0.57
        dict(name="swab_coverage", rate=0.57, logit_sd=0.45),
        dict(name="model_posterior", rate=0.85, logit_sd=0.70),
        dict(name="cfr_consistency", rate=0.64, logit_sd=0.50),
    ],
}
REPORTING_STRUCT_SD = {"cases": 0.30, "deaths": 0.35}
# NB the Ituri +314 and NK ~140-230 death gaps are historical deaths that may still
# be reported -> late reporting of old cohorts (Numbers steps), not never-reported.

# ------------------------------------------------------------ late reporting
# Cohort: onsets / deaths 9 - 15 Nov (epi week 46) that will EVENTUALLY be
# reported.  Within-week weighting -0.036/wk.
# Cases: body mean 8.4 -> 8.6 d: Butembo/Katwa/Musienene ETC strike (full from
# 16 Nov, i.e. exactly when the cohort's specimens are due), NU lab backlog (51
# samples), HU alerts ND; offset: contact follow-up back to ~83%.  Tail unchanged.
# Deaths: body mean 3.4 -> 3.5 d: strike affects NK burial/swab teams; Wapinda
# CTE death not yet tabulated.
COHORT_WEEKLY_GROWTH = -0.036
LATE = {
    "cases":  dict(mean_days=8.6, mean_logsd=0.20, cv=0.65, tail_beta=(2, 20), tail_mean_days=24.0),
    "deaths": dict(mean_days=3.5, mean_logsd=0.25, cv=0.90, tail_beta=(2, 22), tail_mean_days=18.0),
}

# Underreporting: derive underreporting_rate and _factor from the ROUNDED (3 dp)
# reporting-rate quantiles (new option 2026-11-18; the cases hi90 factor otherwise
# differed from 1/0.252 by 0.012 through rounding).
TRANSFORM_FROM_ROUNDED = True
