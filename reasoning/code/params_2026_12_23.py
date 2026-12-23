"""Named, documented parameters for the 2026-12-23 BDBV forecast run.

Every judgment call is a named constant here; forecast_model.py turns them into
the five CSVs.  Rationale and sources: reasoning/2026-12-23_all-forecast-full.md.

Data: INSP DRC daily SitReps N-0214..N-0221 (14 - 21 Dec 2026), parsed into
reasoning/data/insp_daily.csv / insp_provinces.csv (notes in insp_notes.md,
section "Update collected 2026-12-23").  No SitRep missing; Delta-cum = stated
24 h counts every day at national, province and HZ level (no back-fill).
Epi week 51 (14 - 20 Dec) = 431 cases / 244 deaths.  N-0221 (21 Dec: 50 / 38)
is the one post-anchor day online; N-0222 not online at 2026-12-23 00:10 UTC.
The Ituri/Tshopo harmonisation bullet was last printed in N-0217 and dropped
from N-0218 with no change in the data.
Previous run 2026-12-16 scored at +1 (20 Dec): cases position 0.40, deaths 0.41.
"""
from datetime import date

SEED = 20261223
N_SIMS = 40000
SUFFIX = ""

FORECAST_DATE = date(2026, 12, 23)
ANCHOR_DATE = date(2026, 12, 20)          # INSP N-0220; Sunday = end of epi wk 51
# Late-reporting cohort = epi week 51 (14 - 20 Dec).  Horizon weeks end 27 Dec,
# 3 / 10 / 17 Jan.
CURRENT_WEEK_ENDING = date(2026, 12, 20)
# Horizon grid = the Sundays closing epi weeks 52, 53, 1, 2 (forecast_date + 4 d,
# then weekly, as in all earlier runs).  +1 bridges 7 days (21 - 27 Dec).
HORIZON_DATES = [date(2026, 12, 27), date(2027, 1, 3), date(2027, 1, 10), date(2027, 1, 17)]
COUNTRY = "DRC"
WEEK_ALIGNED_TO_ANCHOR = True

# ------------------------------------------------------------------ anchor
ANCHOR = {"cases": 13709, "deaths": 6879}  # INSP N-0220, 20 Dec 2026 (confirmed only)
# Epi week 51 daily increases (N-0214..N-0220, Delta-cum = stated every day):
OBS_LAST_DAYS = {"cases": [68, 46, 53, 48, 73, 71, 72],
                 "deaths": [43, 32, 31, 26, 33, 43, 36]}
# N-0221 (21 Dec) already published by the cutoff -> fixed on every path.
OBS_POST_ANCHOR = {"cases": [50], "deaths": [38]}
BASE7 = {"cases": 431, "deaths": 244}
PREV7 = {"cases": 438, "deaths": 251}  # epi week 50
# Epi weeks 44-51 cases 472, 458, 442, 454, 480, 474, 438, 431; deaths 239, 228,
# 239, 239, 250, 302, 251, 244.  Latest log step: cases log(431/438) = -0.016,
# deaths log(244/251) = -0.028.
G_NOW = {"cases": -0.016, "deaths": -0.028}
# Current regime: PLATEAU for both (fourteen weeks in 383-508 cases; deaths
# 221-302).  Each metric is classified against its own week-51 base.
CURRENT_REGIME = "plateau"

# ------------------------------------------------------------------ numbers
# LEVEL = expected daily reported cases at the anchor.  Wk 51 = 431 (61.6/day),
# wk 50 = 438.  Within wk 51: 215 cases in 14-17 Dec (NK responder strike,
# Beni "ville morte" 16 Dec, arson attempts on MSF Byautu ETC 16-17 Dec; NK
# contact follow-up 66%) then 216 in 18-20 Dec after the strike was lifted ->
# the week as a whole is not distorted (dip and catch-up inside it).  The Ituri
# detection-loss argument of last week weakens (no new access news; Ituri fell
# again 153 -> 141 with Bunia up) -> weight back to 0.8 on the last week.
BACKLOG_ADJ_ANCHOR = 0  # no back-fill / dump in week 51
LEVEL_W_LAST = 0.80
# Mean weekly log growth.
# Up: Mutwanga 20 -> 49, Oicha 21 -> 32, Kalunguta 9 -> 25 (Beni-Mutwanga-Oicha-
# Kalunguta cluster = 75% of NK cases); ~1,000 high-risk Mabalako contacts fled
# (actualite.cd 21 Dec); NK follow-up 66%; PoC strike Beni/Oicha/Mabalako
# continues; 44.7% of Beni households delayed or avoided care (IRC 16 Dec);
# 125-138 attacks on health care; holiday-season movement.
# Down: Ituri 153 -> 141 (lowest since >= wk 47); Beni 133 -> 128 -> 108;
# Katwa 35 -> 21; HU 11 -> 6; Tshopo 0; epiforecasts (data to 18 Dec) Rt 0.93
# (0.61-1.40), forecast 19-25 Dec 468 (344-634) with persistent case bias +0.44
# -> ~420-440; vaccination continuing + Tumaini trial launched (20 Dec).
# Calibration: 12-16 run positions 0.40 / 0.41; 12-02 run 0.44 / 0.34 / 0.36 ->
# small systematic over-forecast of cases -> R0_MEAN -0.01 -> -0.015.
R0_MEAN = -0.015
LEVEL_MEDIAN = ((LEVEL_W_LAST * (431 - BACKLOG_ADJ_ANCHOR) + (1 - LEVEL_W_LAST) * 438) / 7.0
                * 2.718281828 ** (0.5 * R0_MEAN))  # = 432.4 / 7 * 0.9925 = 61.3/day
LEVEL_SD = 0.07
R0_SD = 0.17
R_REVERSION = 0.80
R_WEEK_SD = 0.12
# Day-of-week: Sundays 6 / 13 / 20 Dec = 82 / 67 / 72 -> no stable pattern.
# Christmas (25 Dec) and New Year (1 Jan) now fall in +1 / +2.  INSP published
# every day through weekends and holidays so far (1 Nov, 8 Dec, 30 Jun); WHO says
# teams stay deployed over Christmas (UN News FR 17 Dec).  No holiday factor; a
# short holiday lag followed by catch-up is absorbed by NB noise and pulses.
DOW_CASES = {i: 1.0 for i in range(7)}
DOW_DEATHS = {i: 1.0 for i in range(7)}
# Daily dispersion: wk51 mean 61.6, sd 11.6 (within-week strike dip) -> keep.
NB_K_CASES = 18
NB_K_DEATHS = 12
# Backlog: the NK strike dip was caught up within week 51; Tshopo lab text 0 new
# every day (the 3 cases flagged on 12 Dec never appeared); Kisangani "11
# suspects not isolated" (single unconfirmed secondary report); 296 NK suspects
# with 168 samples on 17 Dec; Ituri access unknown -> 0.15 -> 0.13.
P_BACKLOG = 0.13
BACKLOG_FRAC = 0.30
BACKLOG_DEATH_SHARE = 0.40
# Deaths: same-week ratios wk46-51: 0.541, 0.526, 0.521, 0.637, 0.573, 0.566
# (last 4 mean 0.574; last 6 mean 0.561).  12-16 deaths position 0.41 (after
# 0.83 / 0.82 earlier) -> the raise to 0.56 was about right; keep.
# epiforecasts deaths bias now ~ +0.08 (unbiased), forecast 241 (190-306).
DEATH_LAG = 3
RHO_MEDIAN = 0.56
RHO_SD = 0.08
RHO_WEEK_SD = 0.05
# Step revisions (reporting artefacts of OLD deaths; enter reported Numbers and
# reported-series regimes, not transmission or spillover):
# (a) Ituri +314 harmonisation: the bullet announcing it was dropped from
#     N-0218 without a data change (either abandoned or done offline without
#     adoption) -> hazard 0.08/0.07/0.06/0.05 -> 0.05/0.04/0.04/0.03
#     (P by +4 = 0.15).
# (b) Nord-Kivu provincial vs INSP deaths gap: NK response daily summary for
#     17 Dec (Kivu Morning Post 18 Dec) = 4,225 cases / 2,539 deaths vs INSP NK
#     ~2,320 -> gap ~220 (was ~160) and widening -> size 160 -> 220, hazard
#     0.015 -> 0.02 per week (still no INSP mention of an NK reconciliation).
ITURI_HARMONISATION_P_WEEK = [0.05, 0.04, 0.04, 0.03]
ITURI_HARMONISATION_SIZE = 314
NK_DEATH_RECONCILIATION_P_WEEK = [0.02, 0.02, 0.02, 0.02]
NK_DEATH_RECONCILIATION_SIZE = 220
STEP_REVISIONS = [
    dict(metric="deaths", size_median=ITURI_HARMONISATION_SIZE, size_logsd=0.25,
         week_hazard=ITURI_HARMONISATION_P_WEEK),
    dict(metric="deaths", size_median=NK_DEATH_RECONCILIATION_SIZE, size_logsd=0.35,
         week_hazard=NK_DEATH_RECONCILIATION_P_WEEK),
]

# ------------------------------------------------------------ turning points
# Net log change L of the 7-day reported count ending at horizon k vs the 7 days
# ending at the anchor (epi week 51: 431 / 244).  Plateau regime: |L| <= 0.10
# continued plateau; L > 0.10 reacceleration; L < -0.10 peak_decline.
TP_PLATEAU_BAND = 0.10
TP_STEEP_EXTRA = 0.25   # only used for growth/decline regimes

# ----------------------------------------------------------------- spillover
# Weekly hazard at the anchor-week DRC incidence (431/wk), scaled on each path by
# (DRC 7-day count / 431)^elasticity.  12-16 hazards (set at 438/wk) first
# rescaled by (431/438)^elasticity (0.984 at elasticity 1), then news-adjusted,
# then CALIBRATION SHRINK x0.95 (SPILL_CALIBRATION): no confirmed case in any of
# the 9 neighbours for ~23 weeks (mid-July to 23 Dec) at 380-640 DRC cases/wk;
# none suspected or confirmed 16 - 23 Dec (AC7-AC8); Uganda "no active cases"
# (CDC 21 Dec).
SPILL_COMMON_SD = 0.6
SPILL_CALIBRATION = 0.95
_RS = 431 / 438
SPILL = {
    # 0.040*0.984 = 0.0394; NK cases shifting to Mutwanga (Rwenzori, ~15 km from
    # the Uganda border) and Kalunguta, ~1,000 Mabalako contacts fled, holiday
    # travel -> +0.003; Katwa/Butembo down (35 -> 21) -> -0.001.
    # (0.0394 + 0.002) * 0.95 = 0.039.
    "Uganda":                   dict(weekly_hazard=round((0.040 * _RS + 0.002) * SPILL_CALIBRATION, 3), sd=0.7, elasticity=1.0, p_local_given_import=0.45, local_lag_weight=0.7),
    # 0.009*0.984^0.6 = 0.0089; HU 11 -> 6; ~30,000 South Sudanese refugees in
    # Ituri (UN News FR 17 Dec; movement mostly DRC-ward) -> 0.0089*0.95 = 0.008.
    "South Sudan":              dict(weekly_hazard=round(0.009 * _RS ** 0.6 * SPILL_CALIBRATION, 3), sd=0.7, elasticity=0.6, p_local_given_import=0.45, local_lag_weight=0.7),
    # 0.013*0.984^0.6 = 0.0129; Nord-Ubangi still quiet (11 / 2); MSF leaving
    # Yakoma/Wapinda after 31 Dec -> 0.0129*0.95 = 0.012.
    "Central African Republic": dict(weekly_hazard=round(0.013 * _RS ** 0.6 * SPILL_CALIBRATION, 3), sd=0.7, elasticity=0.6, p_local_given_import=0.45, local_lag_weight=0.7),
    # 0.012*0.984 = 0.0118; no NK case south of Lubero -> 0.0118*0.95 = 0.011.
    "Rwanda":                   dict(weekly_hazard=round(0.012 * _RS * SPILL_CALIBRATION, 3), sd=0.7, elasticity=1.0, p_local_given_import=0.30, local_lag_weight=0.7),
    # Tshopo 0 confirmed in wk 51 (frozen since 9 Dec), but an unconfirmed report
    # of 11 un-isolated suspects in Kisangani (Northeastern 22 Dec, citing ACP)
    # -> hold 0.007 (offsets the calibration shrink).
    "Republic of the Congo":    dict(weekly_hazard=0.007, sd=0.8, elasticity=0.5, p_local_given_import=0.40, local_lag_weight=0.7),
    # 0.007*0.984^0.8*0.95 = 0.0066 -> 0.007 (rounded); no southward NK step.
    "Burundi":                  dict(weekly_hazard=round(0.007 * _RS ** 0.8 * SPILL_CALIBRATION, 3), sd=0.7, elasticity=0.8, p_local_given_import=0.35, local_lag_weight=0.7),
    "Tanzania":                 dict(weekly_hazard=0.004, sd=0.8, elasticity=0.8, p_local_given_import=0.30, local_lag_weight=0.7),
    "Zambia":                   dict(weekly_hazard=0.002, sd=0.8, elasticity=0.5, p_local_given_import=0.30, local_lag_weight=0.7),
    "Angola":                   dict(weekly_hazard=0.002, sd=0.8, elasticity=0.5, p_local_given_import=0.30, local_lag_weight=0.7),
}
UGANDA_KAMPALA_CHAIN_P = 0.0   # retired 2026-11-25
SPILL_EXTRA_EVENTS = {}

# ------------------------------------------------------------ underreporting
REPORTING_SIGNALS = {
    "cases": [
        # CFR consistency: observed CFR 50.2% (6,879/13,709) vs true ~32%; deaths
        # ascertained ~0.65 -> 0.65*0.32/0.502 = 0.414 -> 0.41
        dict(name="cfr_consistency", rate=0.41, logit_sd=0.45),
        # Surveillance process: follow-up 74% (was ~81%), NK 66%, Beni 32% on
        # 17 Dec; ~1,000 Mabalako high-risk contacts fled; 296 NK suspects vs 168
        # samples (17 Dec); 44.7% of Beni households delayed/avoided care (IRC);
        # Ituri contact lists partial -> 0.28 -> 0.27
        dict(name="surveillance_process", rate=0.27, logit_sd=0.55),
        # Officials: "about a third"; Africa CDC "30-40% detected" -> 0.32
        dict(name="official_statement", rate=0.32, logit_sd=0.65),
        # epiforecasts (data to 18 Dec): 20.0k-39.9k infections vs 13,566
        # confirmed -> 34-68% confirmed, centre ~0.48
        dict(name="model_posterior", rate=0.48, logit_sd=0.65),
        # post-mortem share: community deaths / new cases 36.0% wk51 (155/431;
        # 34.3% wk50) -> 0.37 -> 0.36
        dict(name="post_mortem_share", rate=0.36, logit_sd=0.60),
    ],
    "deaths": [
        # Swab coverage: 64% of deaths in the community wk51 (155/244); WHO "6 in
        # 10 deaths outside ETCs"; 83 suspected deaths among 296 untested NK
        # suspects (17 Dec); burial teams disrupted by the Beni strike -> 0.54
        dict(name="swab_coverage", rate=0.54, logit_sd=0.45),
        dict(name="model_posterior", rate=0.85, logit_sd=0.70),
        dict(name="cfr_consistency", rate=0.64, logit_sd=0.50),
    ],
}
REPORTING_STRUCT_SD = {"cases": 0.30, "deaths": 0.35}
# NB the Ituri +314 and NK ~220 death gaps are historical deaths that may still
# be reported -> late reporting of old cohorts (Numbers steps), not never-reported.

# ------------------------------------------------------------ late reporting
# Cohort: onsets / deaths 14 - 20 Dec (epi week 51) that will EVENTUALLY be
# reported.  Within-week weighting log(431/438) = -0.016/wk.
# Cases: body mean 9.2 d kept (strike lifted 17 Dec but PoC strike continues;
# NK follow-up 66%; upload lag 1-2 d; Christmas in the +1 week); tail
# Beta(2,18) kept (Ituri access, Mabalako contacts fled).
# Deaths: body mean 3.7 d kept; HU death table moving again (252 -> 255) but
# the ~4-5 HU CTE deaths of wk 50 not visibly back-filled.
COHORT_WEEKLY_GROWTH = -0.016
LATE = {
    "cases":  dict(mean_days=9.2, mean_logsd=0.20, cv=0.65, tail_beta=(2, 18), tail_mean_days=24.0),
    "deaths": dict(mean_days=3.7, mean_logsd=0.25, cv=0.90, tail_beta=(2, 22), tail_mean_days=18.0),
}

TRANSFORM_FROM_ROUNDED = True
