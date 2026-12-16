"""Named, documented parameters for the 2026-12-16 BDBV forecast run.

Every judgment call is a named constant here; forecast_model.py turns them into
the five CSVs.  Rationale and sources: reasoning/2026-12-16_all-forecast-full.md.

Data: INSP DRC daily SitReps N-0200..N-0213 (30 Nov - 13 Dec 2026), parsed into
reasoning/data/insp_daily.csv / insp_provinces.csv (notes in insp_notes.md,
section "Update collected 2026-12-16").  No SitRep missing.  Epi week 49
(30 Nov - 6 Dec) = 474 cases / 302 deaths; epi week 50 (7 - 13 Dec) = 438 /
251 net (437 / 250 stated + a Nord-Ubangi back-fill of 1 / 1 on 13 Dec).
No Ituri harmonisation adopted yet ('A ventiler' 493 kept), but from N-0206
every SitRep announces Ituri/Tshopo data harmonisation with a planned
validation meeting.  N-0214 (14 Dec) / N-0215 (15 Dec) not online at
2026-12-16 00:12 UTC -> no post-anchor observations.
No run was made for 2026-12-09; the previous run is 2026-12-02.
"""
from datetime import date

SEED = 20261216
N_SIMS = 40000
SUFFIX = ""

FORECAST_DATE = date(2026, 12, 16)
ANCHOR_DATE = date(2026, 12, 13)          # INSP N-0213; Sunday = end of epi wk 50
# Late-reporting cohort = epi week 50 (7 - 13 Dec).  Horizon weeks end 20/27 Dec, 3/10 Jan.
CURRENT_WEEK_ENDING = date(2026, 12, 13)
# Horizon grid = the Sundays closing epi weeks 51-53/1 (forecast_date + 4 d, then
# weekly, as in all earlier runs).  +1 bridges 7 days (14 - 20 Dec).
HORIZON_DATES = [date(2026, 12, 20), date(2026, 12, 27), date(2027, 1, 3), date(2027, 1, 10)]
COUNTRY = "DRC"
WEEK_ALIGNED_TO_ANCHOR = True

# ------------------------------------------------------------------ anchor
ANCHOR = {"cases": 13278, "deaths": 6635}  # INSP N-0213, 13 Dec 2026 (confirmed only)
# Epi week 50 daily NET increases (N-0207..N-0213; 13 Dec includes the NU back-fill):
OBS_LAST_DAYS = {"cases": [48, 68, 81, 68, 53, 52, 68],
                 "deaths": [32, 29, 50, 50, 30, 23, 37]}
OBS_POST_ANCHOR = {"cases": [], "deaths": []}   # N-0214 not online by the cutoff
BASE7 = {"cases": 438, "deaths": 251}
PREV7 = {"cases": 474, "deaths": 302}  # epi week 49
# Epi weeks 43-50 cases 508, 472, 458, 442, 454, 480, 474, 438; deaths 285, 239,
# 228, 239, 239, 250, 302, 251.  Latest log step: cases log(438/474) = -0.079,
# deaths log(251/302) = -0.185 (wk-49 death spike, 52 deaths on 6 Dec).
G_NOW = {"cases": -0.079, "deaths": -0.185}
# Current regime: PLATEAU for both (thirteen weeks in 383-508 cases; deaths
# 221-302).  Each metric is classified against its own week-50 base.
CURRENT_REGIME = "plateau"

# ------------------------------------------------------------------ numbers
# LEVEL = expected daily reported cases at the anchor.  Wk 50 = 438 (62.6/day),
# wk 49 = 474.  The wk-50 drop is entirely Ituri (187 -> 153) where WHO reports
# 7 health zones cut off by CRP fighting, >1,000 contacts lost in Nizi, labs
# receiving no samples (AC4) -> part of the drop is detection loss, not
# transmission.  Weight 0.75 on wk 50 (was 0.8; the extra weight on wk 49 reflects
# the suspected Ituri detection artefact).
BACKLOG_ADJ_ANCHOR = 0  # no declared dump in week 50 (the NU +1 back-fill is negligible)
LEVEL_W_LAST = 0.75
# Mean weekly log growth.
# Up: Katwa 15 -> 35 (Katwa+Butembo 20 -> 43; epiforecasts P(R>1) Katwa 0.71);
# Kyondo 4 -> 12; Nizi 12 -> 20 despite access loss; WHO expects an Ituri surge
# when displaced people return; Masereka ETC strike from 5 Dec; Beni response
# workers' protest 14 Dec over unpaid bonuses (burials resumed; unresolved);
# 119 verified attacks on health care (up from 94).
# Down: Ituri 187 -> 153 (Bunia, Mandima, Rwampara all lower); Beni 133 -> 128,
# Mutwanga 36 -> 20, Oicha 30 -> 21; HU 15 -> 11; NK Ervebo restocked (10,500
# doses, 8 Dec), HU +4,000 doses; INSP SE47 Rt: only Mandima "en hausse" (1.05),
# Beni 0.88, Bunia 0.80; epiforecasts (data to 12 Dec) Rt 0.97 (90% 0.67-1.47),
# forecast 13-19 Dec 565 (407-771) but case bias +0.43 -> ~450-480.
# Calibration: 12-02 run cases positions 0.44 (+1), 0.34 (+2) -> slight
# over-forecast; 11-25 run 0.61/0.55/0.46.
# Net: R0_MEAN +0.01 -> -0.01 (two falling weeks, partly artefactual).
R0_MEAN = -0.01
LEVEL_MEDIAN = ((LEVEL_W_LAST * (438 - BACKLOG_ADJ_ANCHOR) + (1 - LEVEL_W_LAST) * 474) / 7.0
                * 2.718281828 ** (0.5 * R0_MEAN))  # = 447.0 / 7 * 0.995 = 63.5/day
LEVEL_SD = 0.07
# Positions inside 0.34-0.83 for all horizons ending 6/13 Dec; Ituri access loss
# and a possible re-surge add two-sided uncertainty -> R0_SD 0.16 -> 0.17.
R0_SD = 0.17
R_REVERSION = 0.80
R_WEEK_SD = 0.12
# Day-of-week: Sundays 29 Nov / 6 / 13 Dec = 48 / 82 / 67 -> no stable pattern.
# Christmas / New Year fall in +2 / +3; INSP published every day through earlier
# weekends and holidays (1 Nov, 30 Jun), so no holiday factor; a short holiday
# lag followed by catch-up is covered by NB noise and the backlog pulses.
DOW_CASES = {i: 1.0 for i in range(7)}
DOW_DEATHS = {i: 1.0 for i in range(7)}
# Daily dispersion: wk49 cases mean 67.7 sd 13.8; wk50 mean 62.6 sd 11.4 -> keep.
NB_K_CASES = 18
NB_K_DEATHS = 12
# Backlog: Ituri zones cut off for ~2 weeks (samples not reaching labs); Tshopo
# lab text reports 3 confirmed cases not yet in the table (12 Dec); Masereka
# strike; Beni protest.  A catch-up when access returns is more likely than last
# week -> 0.12 -> 0.15.
P_BACKLOG = 0.15
BACKLOG_FRAC = 0.30
BACKLOG_DEATH_SHARE = 0.40
# Deaths: same-week ratios wk44-50: 0.506, 0.498, 0.541, 0.526, 0.521, 0.637,
# 0.573 (last 3 mean 0.577; last 5 mean 0.560).  12-02 deaths positions 0.83
# (+1) / 0.47 (+2), 11-25 0.64/0.82/0.56 -> persistent under-forecast of deaths.
# Community deaths share 60% (150/251) wk 50, 70% on 9 Dec.  RHO 0.52 -> 0.56.
DEATH_LAG = 3
RHO_MEDIAN = 0.56
RHO_SD = 0.08
RHO_WEEK_SD = 0.05
# Step revisions (reporting artefacts of OLD deaths; enter reported Numbers and
# reported-series regimes, not transmission or spillover):
# (a) Ituri +314 harmonisation: from N-0206 every SitRep says harmonisation with
#     Ituri and Tshopo is under way and a validation meeting is planned -> hazard
#     raised 0.03/0.03/0.02/0.02 -> 0.08/0.07/0.06/0.05 (P by +4 = 0.24); size
#     less certain (validation may change it) -> logsd 0.10 -> 0.25.
# (b) Nord-Kivu provincial vs INSP deaths gap: NK response cites 2,390 deaths at
#     11 Dec vs INSP NK ~2,220 -> gap ~160 (was 190); hazard 0.015/week unchanged
#     (no INSP mention of NK harmonisation).
ITURI_HARMONISATION_P_WEEK = [0.08, 0.07, 0.06, 0.05]
ITURI_HARMONISATION_SIZE = 314
NK_DEATH_RECONCILIATION_P_WEEK = [0.015, 0.015, 0.015, 0.015]
NK_DEATH_RECONCILIATION_SIZE = 160
STEP_REVISIONS = [
    dict(metric="deaths", size_median=ITURI_HARMONISATION_SIZE, size_logsd=0.25,
         week_hazard=ITURI_HARMONISATION_P_WEEK),
    dict(metric="deaths", size_median=NK_DEATH_RECONCILIATION_SIZE, size_logsd=0.35,
         week_hazard=NK_DEATH_RECONCILIATION_P_WEEK),
]

# ------------------------------------------------------------ turning points
# Net log change L of the 7-day reported count ending at horizon k vs the 7 days
# ending at the anchor (epi week 50: 438 / 251).  Plateau regime: |L| <= 0.10
# continued plateau; L > 0.10 reacceleration; L < -0.10 peak_decline.
TP_PLATEAU_BAND = 0.10
TP_STEEP_EXTRA = 0.25   # only used for growth/decline regimes

# ----------------------------------------------------------------- spillover
# Weekly hazard at the anchor-week DRC incidence (438/wk), scaled on each path by
# (DRC 7-day count / 438)^elasticity.  12-02 hazards (set at 480/wk) first
# rescaled by (438/480)^elasticity (0.9125 at elasticity 1), then news-adjusted,
# then a CALIBRATION SHRINK x0.95 (SPILL_CALIBRATION): no confirmed case in any of
# the 9 neighbours for ~22 weeks (mid-July to 16 Dec) at 380-640 DRC cases/wk,
# none suspected or confirmed 2 - 16 Dec (AC8).
SPILL_COMMON_SD = 0.6
SPILL_CALIBRATION = 0.95
_RS = 438 / 480
SPILL = {
    # 0.044*0.9125 = 0.040; Katwa/Butembo rising (Butembo-Kasindi-Mpondwe
    # corridor), Beni protest -> +0.002; Beni airport health checks -> offset.
    # 0.042 * 0.95 = 0.040.
    "Uganda":                   dict(weekly_hazard=round((0.044 * _RS + 0.002) * SPILL_CALIBRATION, 3), sd=0.7, elasticity=1.0, p_local_given_import=0.45, local_lag_weight=0.7),
    # 0.010*(0.9125)^0.6 = 0.0095; HU 15 -> 11, HU deaths table frozen; Yei alert
    # outcome unknown -> 0.0095*0.95 = 0.009.
    "South Sudan":              dict(weekly_hazard=round(0.010 * _RS ** 0.6 * SPILL_CALIBRATION, 3), sd=0.7, elasticity=0.6, p_local_given_import=0.45, local_lag_weight=0.7),
    # 0.015*(0.9125)^0.6 = 0.0142; Nord-Ubangi +1 back-fill only, MoH: NU >42 days
    # without new case; MSF leaving Yakoma/Wapinda after 31 Dec (weaker detection
    # on both sides) -> 0.0142*0.95 = 0.013.
    "Central African Republic": dict(weekly_hazard=round(0.015 * _RS ** 0.6 * SPILL_CALIBRATION, 3), sd=0.7, elasticity=0.6, p_local_given_import=0.45, local_lag_weight=0.7),
    # 0.014*0.9125 = 0.0128; no NK case south of Lubero; Katwa/Butembo rising is
    # ~150 km north of the Rwanda border -> 0.013*0.95 = 0.012.
    "Rwanda":                   dict(weekly_hazard=round(0.014 * _RS * SPILL_CALIBRATION, 3), sd=0.7, elasticity=1.0, p_local_given_import=0.30, local_lag_weight=0.7),
    # 0.008*(0.9125)^0.5 = 0.0076; Tshopo 1 case/wk (Kisangani quiet) -> 0.007.
    "Republic of the Congo":    dict(weekly_hazard=round(0.008 * _RS ** 0.5 * SPILL_CALIBRATION, 3), sd=0.8, elasticity=0.5, p_local_given_import=0.40, local_lag_weight=0.7),
    "Burundi":                  dict(weekly_hazard=round(0.008 * _RS ** 0.8 * SPILL_CALIBRATION, 3), sd=0.7, elasticity=0.8, p_local_given_import=0.35, local_lag_weight=0.7),
    "Tanzania":                 dict(weekly_hazard=0.004, sd=0.8, elasticity=0.8, p_local_given_import=0.30, local_lag_weight=0.7),
    "Zambia":                   dict(weekly_hazard=0.002, sd=0.8, elasticity=0.5, p_local_given_import=0.30, local_lag_weight=0.7),
    "Angola":                   dict(weekly_hazard=0.002, sd=0.8, elasticity=0.5, p_local_given_import=0.30, local_lag_weight=0.7),
}
UGANDA_KAMPALA_CHAIN_P = 0.0   # retired 2026-11-25
SPILL_EXTRA_EVENTS = {}

# ------------------------------------------------------------ underreporting
REPORTING_SIGNALS = {
    "cases": [
        # CFR consistency: observed CFR 50.0% (6,635/13,278) vs true ~32%; deaths
        # ascertained ~0.65 -> 0.65*0.32/0.500 = 0.42
        dict(name="cfr_consistency", rate=0.42, logit_sd=0.45),
        # Surveillance process: follow-up ~80-82% overall but NK 66-72%; Ituri 7 HZ
        # cut off ~2 weeks, >1,000 Nizi contacts lost, labs receiving no samples,
        # Bafwasende infections "going undetected" (WHO 8 Dec); Ituri contact list
        # purged 15.2k -> 6.8k; ECDC "likely larger than reported" -> 0.30 -> 0.28
        dict(name="surveillance_process", rate=0.28, logit_sd=0.55),
        # Officials: "about a third"; Africa CDC "30-40% detected" -> 0.32
        dict(name="official_statement", rate=0.32, logit_sd=0.65),
        # epiforecasts (data to 12 Dec): 19.6k-40.9k infections vs 13,210 confirmed
        # -> 32-68% confirmed, centre ~0.47
        dict(name="model_posterior", rate=0.47, logit_sd=0.65),
        # post-mortem share: community deaths / new cases 34.2% wk50 (150/438;
        # 40.9% wk49) -> 0.38 -> 0.37
        dict(name="post_mortem_share", rate=0.37, logit_sd=0.60),
    ],
    "deaths": [
        # Swab coverage: 60% of deaths in the community wk50 (64% wk49), 70% on
        # 9 Dec; Nizi safe burials stopped; HU death table frozen at 252 for a week
        # -> 0.57 -> 0.55
        dict(name="swab_coverage", rate=0.55, logit_sd=0.45),
        dict(name="model_posterior", rate=0.85, logit_sd=0.70),
        dict(name="cfr_consistency", rate=0.64, logit_sd=0.50),
    ],
}
REPORTING_STRUCT_SD = {"cases": 0.30, "deaths": 0.35}
# NB the Ituri +314 and NK death gaps are historical deaths that may still be
# reported -> late reporting of old cohorts (Numbers steps), not never-reported.

# ------------------------------------------------------------ late reporting
# Cohort: onsets / deaths 7 - 13 Dec (epi week 50) that will EVENTUALLY be
# reported.  Within-week weighting log(438/474) = -0.079/wk.
# Cases: body mean 8.8 -> 9.2 d (Ituri samples not reaching labs in cut-off
# zones, Masereka strike, upload lags ~2 d); tail weight Beta(2,20) -> Beta(2,18)
# (a backlog from the cut-off Ituri zones would arrive late).
# Deaths: body mean 3.5 -> 3.7 d (HU death table frozen while CTE deaths are
# reported in text; Tshopo deaths in lab text not in table); tail unchanged.
COHORT_WEEKLY_GROWTH = -0.079
LATE = {
    "cases":  dict(mean_days=9.2, mean_logsd=0.20, cv=0.65, tail_beta=(2, 18), tail_mean_days=24.0),
    "deaths": dict(mean_days=3.7, mean_logsd=0.25, cv=0.90, tail_beta=(2, 22), tail_mean_days=18.0),
}

TRANSFORM_FROM_ROUNDED = True
