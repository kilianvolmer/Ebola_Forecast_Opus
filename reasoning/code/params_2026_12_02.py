"""Named, documented parameters for the 2026-12-02 BDBV forecast run.

Every judgment call is a named constant here; forecast_model.py turns them into
the five CSVs.  Rationale and sources: reasoning/2026-12-02_all-forecast-full.md.

Data: INSP DRC daily SitReps N-0193..N-0199 (23 - 29 Nov 2026), parsed into
reasoning/data/insp_daily.csv / insp_provinces.csv (notes in insp_notes.md,
section "Update collected 2026-12-02").  All seven reports of epi week 48 were
published (no back-calculation).  Epi week 48 (23 - 29 Nov) = 480 cases /
250 deaths (11,886 -> 12,366 and 5,832 -> 6,082; stated 24h counts match the
cumulative every day).  No death harmonisation adopted (Ituri 'A ventiler' 493
kept to 29 Nov).  N-0200 (30 Nov) / N-0201 (1 Dec) not online by the cutoff
(404 on 2 Dec 00:11 UTC) -> no post-anchor observations.
"""
from datetime import date

SEED = 20261202
N_SIMS = 40000
SUFFIX = ""

FORECAST_DATE = date(2026, 12, 2)
ANCHOR_DATE = date(2026, 11, 29)          # INSP N-0199; Sunday = end of epi wk 48
# Late-reporting cohort = epi week 48 (23 - 29 Nov).  Horizon weeks end 6/13/20/27 Dec.
CURRENT_WEEK_ENDING = date(2026, 11, 29)
# Horizon grid = the Sundays closing epi weeks 49-52 (forecast_date + 4 d, then
# weekly, as in all earlier runs).  +1 bridges 7 days (30 Nov - 6 Dec).
HORIZON_DATES = [date(2026, 12, 6), date(2026, 12, 13), date(2026, 12, 20), date(2026, 12, 27)]
COUNTRY = "DRC"
WEEK_ALIGNED_TO_ANCHOR = True

# ------------------------------------------------------------------ anchor
ANCHOR = {"cases": 12366, "deaths": 6082}  # INSP N-0199, 29 Nov 2026 (confirmed only)
# Epi week 48 daily NET increases (all published, N-0193..N-0199):
OBS_LAST_DAYS = {"cases": [69, 66, 68, 87, 78, 64, 48],
                 "deaths": [35, 37, 39, 35, 47, 31, 26]}
# Nothing published after the anchor before the cutoff (N-0200 404).
OBS_POST_ANCHOR = {"cases": [], "deaths": []}
BASE7 = {"cases": 480, "deaths": 250}
PREV7 = {"cases": 454, "deaths": 239}  # epi week 47
# Epi weeks 40-48 cases 487, 463, 486, 508, 472, 458, 442, 454, 480; deaths 224,
# 233, 221, 285, 239, 228, 239, 239, 250.  Latest log step: cases
# log(480/454) = +0.056, deaths log(250/239) = +0.045.
G_NOW = {"cases": +0.056, "deaths": +0.045}
# Current regime: PLATEAU for both (eleven weeks in 383-508 cases; deaths 221-250
# for five weeks excluding the 285 week).  Each metric is classified against its
# own week-48 base.
CURRENT_REGIME = "plateau"

# ------------------------------------------------------------------ numbers
# LEVEL = expected daily reported cases at the anchor.  Week 48 = 480 (68.6/day),
# week 47 = 454.  Within week 48: peak 87/78 on 26-27 Nov, then 64/48 on 28-29 Nov
# (28 Nov NK sent 0 alerts; 29 Nov HU 0 cases, Ituri death-alert cells blank ->
# the late-week dip is partly reporting).  Weight 0.8 on wk 48.
BACKLOG_ADJ_ANCHOR = 0  # no declared dump in week 48
LEVEL_W_LAST = 0.8
# Mean weekly log growth.
# Up: NK 227 -> 255 (+12%; Beni 113, Mabalako x4 to 27, Katwa deaths 19 > cases
# 16); INSP SE46 Rt page: Katwa Rt 1.32 (doubling 19 d); epiforecasts P(R>1)
# Katwa 0.56; Tshopo resumed (Makiso-Kisangani 8, Kabondo 2) after 6 quiet days;
# Watsa +8; Mongbwalu 9; contact follow-up ~77-78%; Nizi and Lita labs suspended
# (insecurity); Beni Ngongolio health centre attacked 29 Nov.
# Down: Ituri 199 -> 185 (Mangala 18 -> 3); 28-29 Nov 64/48; NK governor ban on
# wakes / burial limit 20 people (26 Nov); NK Ervebo resupplied (7,500 doses);
# epiforecasts (data to 24 Nov) Rt ~0.98 (90% 0.66-1.45), forecast 25 Nov - 1 Dec
# 493 (357-673) cases / 238 deaths but bias +0.43 (over-predicts cases).
# Calibration: R0_MEAN 0.00 gave +1 median 461 vs observed 480 (0.61 quantile);
# +2/+3/+4 positions 0.63/0.56/0.53 -> slight upward tilt.
# Net: R0_MEAN 0.00 -> +0.01 (NK growth, Katwa Rt>1, Tshopo restart vs Ituri
# easing and the late-week dip).
R0_MEAN = 0.01
LEVEL_MEDIAN = ((LEVEL_W_LAST * (480 - BACKLOG_ADJ_ANCHOR) + (1 - LEVEL_W_LAST) * 454) / 7.0
                * 2.718281828 ** (0.5 * R0_MEAN))  # = 474.8 / 7 * 1.005 = 68.2/day
LEVEL_SD = 0.07
# Positions of horizons ending 29 Nov: cases 0.61, 0.63, 0.56, 0.53; deaths 0.64,
# 0.67, 0.58, 0.55 - all inside the 50% interval -> R0_SD 0.16 unchanged.
R0_SD = 0.16
R_REVERSION = 0.80
R_WEEK_SD = 0.12
# Day-of-week: Sundays 22 / 29 Nov = 65 / 48 (week means 65 / 69); no stable
# pattern over 8 weeks -> 1.00.
DOW_CASES = {i: 1.0 for i in range(7)}
DOW_DEATHS = {i: 1.0 for i in range(7)}
# Daily over-dispersion: wk48 cases mean 68.6, sd 12.6 -> k large; wk47 k ~ 9.
# Keep 18 (pooled).
NB_K_CASES = 18
NB_K_DEATHS = 12
# Backlog: Isiro ETC strike and Butembo strike outcomes unknown; Nizi/Lita labs
# suspended; NK 0 alerts on 28 Nov; upload lags up to 2 days.  A catch-up when
# labs reopen is possible -> keep 0.12.
P_BACKLOG = 0.12
BACKLOG_FRAC = 0.30
BACKLOG_DEATH_SHARE = 0.40
# Deaths: same-week ratios wk40-48: 0.460, 0.503, 0.455, 0.561, 0.506, 0.498,
# 0.541, 0.526, 0.521 (9-wk mean 0.508; last 3 wk 0.529).  Deaths positions 0.57,
# 0.60, 0.64 at +1 in three successive runs (under-forecast) -> RHO 0.51 -> 0.52.
DEATH_LAG = 3
RHO_MEDIAN = 0.52
RHO_SD = 0.08
RHO_WEEK_SD = 0.05
# Step revisions (reporting artefacts of OLD deaths; enter reported Numbers and
# reported-series regimes, not transmission or spillover):
# (a) Ituri +314 harmonisation: 30 days without re-adoption ('A ventiler' 493 to
#     29 Nov).  Hazard 0.04/0.03/0.03/0.02 -> 0.03/0.03/0.02/0.02 -> P(by +4) = 0.10.
# (b) Nord-Kivu provincial vs INSP deaths gap: no reconciliation signal;
#     hazard 0.02 -> 0.015/week (P by +4 = 0.06), size 190.
ITURI_HARMONISATION_P_WEEK = [0.03, 0.03, 0.02, 0.02]
ITURI_HARMONISATION_SIZE = 314
NK_DEATH_RECONCILIATION_P_WEEK = [0.015, 0.015, 0.015, 0.015]
NK_DEATH_RECONCILIATION_SIZE = 190
STEP_REVISIONS = [
    dict(metric="deaths", size_median=ITURI_HARMONISATION_SIZE, size_logsd=0.10,
         week_hazard=ITURI_HARMONISATION_P_WEEK),
    dict(metric="deaths", size_median=NK_DEATH_RECONCILIATION_SIZE, size_logsd=0.35,
         week_hazard=NK_DEATH_RECONCILIATION_P_WEEK),
]

# ------------------------------------------------------------ turning points
# Net log change L of the 7-day reported count ending at horizon k vs the 7 days
# ending at the anchor (epi week 48: 480 / 250).  Plateau regime: |L| <= 0.10
# continued plateau; L > 0.10 reacceleration; L < -0.10 peak_decline.
TP_PLATEAU_BAND = 0.10
TP_STEEP_EXTRA = 0.25   # only used for growth/decline regimes

# ----------------------------------------------------------------- spillover
# Weekly hazard at the anchor-week DRC incidence (480/wk), scaled on each path by
# (DRC 7-day count / 480)^elasticity.  2026-11-25 hazards (set at 454/wk) first
# rescaled by (480/454)^elasticity (1.057 at elasticity 1), then news-adjusted.
# Calibration: Uganda 15 imported + 5 local in May-Jul; no confirmed case in any
# of the 9 neighbours since mid-July (~20 weeks) at 380-640 DRC cases/wk; none
# suspected or confirmed 25 Nov - 2 Dec (AB10).
SPILL_COMMON_SD = 0.6
SPILL = {
    # 0.042*1.057 = 0.044: NK +12% (Beni 113, Mabalako x4 to 27 on the Beni-Butembo
    # axis, Katwa Rt 1.32, Mutwanga 22 on the Kasindi-Mpondwe corridor); Bunia 53;
    # NK Ervebo resupplied (offset).  Kept at 0.044 (rescale only).
    "Uganda":                   dict(weekly_hazard=0.044, sd=0.7, elasticity=1.0, p_local_given_import=0.45, local_lag_weight=0.7),
    # 0.010*(480/454)^0.6 = 0.0103 -> 0.010: HU 27 -> 30, Watsa +8 (cum 20; Watsa /
    # Durba toward Aru-South Sudan corridor), but HU 0 on 29 Nov.
    "South Sudan":              dict(weekly_hazard=0.010, sd=0.7, elasticity=0.6, p_local_given_import=0.45, local_lag_weight=0.7),
    # 0.015*1.034 = 0.0155 -> 0.015: Nord-Ubangi 0 cases in table for 15 days; one
    # Radi-One positive on 28 Nov not in the table (unconfirmed) keeps it level.
    "Central African Republic": dict(weekly_hazard=0.015, sd=0.7, elasticity=0.6, p_local_given_import=0.45, local_lag_weight=0.7),
    # 0.015*1.057 = 0.016 -> 0.014: Kibirizi/Kanyabayonga stayed at 1 case for a
    # week (no follow-on cases south of Lubero); no NK case further south.
    "Rwanda":                   dict(weekly_hazard=0.014, sd=0.7, elasticity=1.0, p_local_given_import=0.30, local_lag_weight=0.7),
    # 0.007 -> 0.008: Tshopo resumed (Makiso-Kisangani 8 = Kisangani city, river hub
    # on the Congo River toward Kinshasa/Brazzaville); Bafwasende still suspended.
    "Republic of the Congo":    dict(weekly_hazard=0.008, sd=0.8, elasticity=0.5, p_local_given_import=0.40, local_lag_weight=0.7),
    # 0.009 -> 0.008: no further southward NK step (as Rwanda).
    "Burundi":                  dict(weekly_hazard=0.008, sd=0.7, elasticity=0.8, p_local_given_import=0.35, local_lag_weight=0.7),
    "Tanzania":                 dict(weekly_hazard=0.004, sd=0.8, elasticity=0.8, p_local_given_import=0.30, local_lag_weight=0.7),
    "Zambia":                   dict(weekly_hazard=0.002, sd=0.8, elasticity=0.5, p_local_given_import=0.30, local_lag_weight=0.7),
    "Angola":                   dict(weekly_hazard=0.002, sd=0.8, elasticity=0.5, p_local_given_import=0.30, local_lag_weight=0.7),
}
UGANDA_KAMPALA_CHAIN_P = 0.0   # retired 2026-11-25
SPILL_EXTRA_EVENTS = {}

# ------------------------------------------------------------ underreporting
REPORTING_SIGNALS = {
    "cases": [
        # CFR consistency: observed CFR 49.2% (6,082/12,366) vs true ~32%; deaths
        # ascertained ~0.66 -> 0.66*0.32/0.492 = 0.43 (unchanged)
        dict(name="cfr_consistency", rate=0.43, logit_sd=0.45),
        # Surveillance process: contact follow-up ~77-78% (down from ~81%); Ituri
        # contact list unstable (16.5k vs 25-28k); NK 0 alerts 28 Nov; Nizi/Lita labs
        # suspended; Bafwasende still suspended; MSF "probably underestimated"
        # (28-30 Nov) -> 0.31 -> 0.30
        dict(name="surveillance_process", rate=0.30, logit_sd=0.55),
        # Officials: "about a third" (AP); Africa CDC "30-40% detected" -> 0.32
        dict(name="official_statement", rate=0.32, logit_sd=0.65),
        # epiforecasts (data to 24 Nov): 34-68% of infections confirmed (17.6k-35.4k
        # infections) -> centre ~0.48 (unchanged)
        dict(name="model_posterior", rate=0.48, logit_sd=0.65),
        # post-mortem share: community deaths / new cases 32.7% wk48 (157/480;
        # 34.8% wk47) -> 0.38 unchanged
        dict(name="post_mortem_share", rate=0.38, logit_sd=0.60),
    ],
    "deaths": [
        # Swab coverage: ~63% of deaths in the community (157/250 wk48); Ituri
        # death-alert cells blank 29 Nov; swab failures persist; 0.57 unchanged
        dict(name="swab_coverage", rate=0.57, logit_sd=0.45),
        dict(name="model_posterior", rate=0.85, logit_sd=0.70),
        dict(name="cfr_consistency", rate=0.64, logit_sd=0.50),
    ],
}
REPORTING_STRUCT_SD = {"cases": 0.30, "deaths": 0.35}
# NB the Ituri +314 and NK death gaps are historical deaths that may still be
# reported -> late reporting of old cohorts (Numbers steps), not never-reported.

# ------------------------------------------------------------ late reporting
# Cohort: onsets / deaths 23 - 29 Nov (epi week 48) that will EVENTUALLY be
# reported.  Within-week weighting log(480/454) = +0.056/wk.
# Cases: body mean 8.6 -> 8.8 d: Nizi and Lita labs suspended (insecurity; Ituri
# samples rerouted to Bunia), NK 0 alerts 28 Nov, strike outcomes unknown, SitRep
# upload lags 1-2 days.  Deaths: 3.5 d unchanged.
COHORT_WEEKLY_GROWTH = 0.056
LATE = {
    "cases":  dict(mean_days=8.8, mean_logsd=0.20, cv=0.65, tail_beta=(2, 20), tail_mean_days=24.0),
    "deaths": dict(mean_days=3.5, mean_logsd=0.25, cv=0.90, tail_beta=(2, 22), tail_mean_days=18.0),
}

# Underreporting: derive underreporting_rate and _factor from the ROUNDED (3 dp)
# reporting-rate quantiles.
TRANSFORM_FROM_ROUNDED = True
