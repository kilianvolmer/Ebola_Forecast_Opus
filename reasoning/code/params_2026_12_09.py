"""Named, documented parameters for the 2026-12-09 BDBV forecast run.

Every judgment call is a named constant here; forecast_model.py turns them into
the five CSVs.  Rationale and sources: reasoning/2026-12-09_all-forecast-full.md.

Data: INSP DRC daily SitReps N-0200..N-0206 (30 Nov - 6 Dec 2026), parsed into
reasoning/data/insp_daily.csv / insp_provinces.csv (notes in insp_notes.md,
section "Update collected 2026-12-09").  All seven reports of epi week 49 were
published (no back-calculation).  Epi week 49 (30 Nov - 6 Dec) = 474 cases /
302 deaths (12,366 -> 12,840 and 6,082 -> 6,384; stated 24h counts match the
cumulative every day).  Cross-checks: UKHSA (30 Nov), ECDC (1 Dec), WHO DON632
(2 Dec), US CDC (6 Dec, page 8 Dec) all agree to the digit (AC0).  No N-0207 /
N-0208 by the cutoff (404 on 9 Dec 00:10 UTC) -> no post-anchor observations.
N-0206 ANNOUNCES an Ituri/Tshopo data harmonisation pending a validation meeting.
"""
from datetime import date

SEED = 20261209
N_SIMS = 40000
SUFFIX = ""

FORECAST_DATE = date(2026, 12, 9)
ANCHOR_DATE = date(2026, 12, 6)           # INSP N-0206; Sunday = end of epi wk 49
# Late-reporting cohort = epi week 49 (30 Nov - 6 Dec).  Horizon weeks end 13/20/27 Dec, 3 Jan.
CURRENT_WEEK_ENDING = date(2026, 12, 6)
# Horizon grid = Sundays closing epi weeks 50-53 (forecast_date + 4 d, then weekly,
# as in all earlier runs).  +1 bridges 7 days (7 - 13 Dec).
HORIZON_DATES = [date(2026, 12, 13), date(2026, 12, 20), date(2026, 12, 27), date(2027, 1, 3)]
COUNTRY = "DRC"
WEEK_ALIGNED_TO_ANCHOR = True

# ------------------------------------------------------------------ anchor
ANCHOR = {"cases": 12840, "deaths": 6384}  # INSP N-0206, 6 Dec 2026 (confirmed only)
# Epi week 49 daily NET increases (all published, N-0200..N-0206):
OBS_LAST_DAYS = {"cases": [60, 58, 66, 67, 51, 90, 82],
                 "deaths": [40, 40, 47, 49, 31, 43, 52]}
OBS_POST_ANCHOR = {"cases": [], "deaths": []}   # N-0207 404 at the cutoff
BASE7 = {"cases": 474, "deaths": 302}
PREV7 = {"cases": 480, "deaths": 250}  # epi week 48
# Epi weeks 41-49 cases 463, 486, 508, 472, 458, 442, 454, 480, 474; deaths 233,
# 221, 285, 239, 228, 239, 239, 250, 302.  Latest log step: cases
# log(474/480) = -0.013, deaths log(302/250) = +0.189.
G_NOW = {"cases": -0.013, "deaths": +0.189}
# Current regime: PLATEAU for both.  Cases: twelve weeks in 383-508.  Deaths: one
# high week (302) after five weeks at 228-250 is treated as a level within a
# plateau (as the 285 of week 43, which reverted), not yet a growth regime.  Each
# metric is classified against its OWN week-49 base (474 / 302), so a reversion of
# deaths toward ~250-280 counts as peak_decline on the reported series.
CURRENT_REGIME = "plateau"

# ------------------------------------------------------------------ numbers
# LEVEL = expected daily reported cases at the anchor.  Week 49 = 474 (67.7/day),
# week 48 = 480.  Within week 49: trough 51 on 4 Dec, then 90/82 on 5-6 Dec, but
# part of that is the NK lab backlog (86 / 102 pending on 2 / 3 Dec, cleared into
# 4-6 Dec) -> no extra weight on the last two days.  Weight 0.8 on wk 49.
BACKLOG_ADJ_ANCHOR = 0
LEVEL_W_LAST = 0.8
# Mean weekly log growth.
# Up: NK 255 -> 271 (+6%, third week up; Beni +133, Mutwanga +36, Oicha +30);
# epiforecasts (data to 4 Dec) Rt ~1.04 (0.73-1.57), Beni P(R>1) 0.66, Katwa 0.63,
# Musienene 0.65; NK Ervebo out of stock (4 doses left 3 Dec); NK contact follow-up
# 66.4% on 6 Dec (series low); WHO staff pulled from 7 Ituri HZ, 2 WHO-supported
# drivers killed 5 Dec; 74k newly displaced in NK, 40k in Ituri (Cantine: 5
# confirmed + >1,000 contacts displaced); Mahagi and Lolwa reactivated; strike
# at Masereka CTE; SE47 shows strong right truncation by onset.
# Down: HU 30 -> 15; Tshopo 10 -> 1; Ituri flat (187) with Bunia P(R>1) 0.19;
# epiforecasts forecast 5-11 Dec ~556 (410-750) but case bias +0.44 (its 25 Nov -
# 1 Dec forecast 493 vs 463 observed) -> bias-corrected ~480-500.
# Calibration: R0_MEAN +0.01 gave +1 median 486 vs observed 474 (0.44 quantile);
# +2/+3/+4 positions 0.55/0.59/0.55 -> centred.
# Net: R0_MEAN +0.01 -> +0.02 (insecurity/vaccine stock-out/NK growth vs HU and
# Tshopo decline and the bias-corrected external forecast).
R0_MEAN = 0.02
LEVEL_MEDIAN = ((LEVEL_W_LAST * (474 - BACKLOG_ADJ_ANCHOR) + (1 - LEVEL_W_LAST) * 480) / 7.0
                * 2.718281828 ** (0.5 * R0_MEAN))  # = 475.2 / 7 * 1.010 = 68.6/day
LEVEL_SD = 0.07
# Case positions of horizons ending 6 Dec 0.44-0.59 (all inside 50%).  Insecurity
# raises the risk of a step change -> R0_SD 0.16 -> 0.17.
R0_SD = 0.17
R_REVERSION = 0.80
R_WEEK_SD = 0.12
# Day-of-week: Sundays 29 Nov / 6 Dec = 48 / 82; no stable pattern -> 1.00.
DOW_CASES = {i: 1.0 for i in range(7)}
DOW_DEATHS = {i: 1.0 for i in range(7)}
# Daily over-dispersion: wk49 cases mean 67.7, sd 13.7 -> k ~ 30; wk48 k large;
# keep 18 (pooled, allows for backlog days).  Deaths wk49 sd 7.3 -> keep 12.
NB_K_CASES = 18
NB_K_DEATHS = 12
# Backlog: NK lab backlog cleared by 4 Dec; Ituri "retard dans l'analyse" flagged
# 6 Dec; BU 22 samples pending; NK EDS carry-over 90 bodies (6 Dec); Masereka strike.
# Keep P 0.12.
P_BACKLOG = 0.12
BACKLOG_FRAC = 0.30
BACKLOG_DEATH_SHARE = 0.40
# Deaths: same-week ratios wk41-49: 0.503, 0.455, 0.561, 0.506, 0.498, 0.541,
# 0.526, 0.521, 0.637 (9-wk mean 0.528; last 3 wk 0.561).  Deaths were under-
# forecast at +1 four runs in a row (positions 0.57, 0.60, 0.64, 0.83) and at
# +2/+3/+4 this week (0.82/0.77/0.68).  Week-49 rise is spread over the week (no
# dump), NK-driven (NK ratio 0.67; Beni +105 deaths), and NK EDS carry-over of 90
# bodies on 6 Dec means further post-mortem confirmations are queued.  But the
# 285 week (wk 43, ratio 0.561) reverted.  RHO 0.52 -> 0.58 (between the 9-week
# mean and wk 49), sd 0.08 -> 0.10.
DEATH_LAG = 3
RHO_MEDIAN = 0.58
RHO_SD = 0.10
RHO_WEEK_SD = 0.05
# Step revisions (reporting artefacts of OLD cases/deaths; enter reported Numbers
# and reported-series regimes, not transmission or spillover):
# (a) Ituri +314 death harmonisation ('A ventiler' 493): N-0206 announces the
#     Ituri/Tshopo harmonisation "sera tenue pour validation" and lists
#     "ventilation des décès non attribués ... en Ituri" -> hazard raised from
#     0.03/0.03/0.02/0.02 to 0.15/0.12/0.08/0.06 (P by +4 = 0.36); size 314, logsd
#     0.30 (the validated number may differ from the withdrawn 30 Oct figure).
# (b) Same harmonisation may add Ituri/Tshopo CASES (provincial vs national base
#     discordances): median 40, logsd 0.8, hazard 0.08/0.06/0.05/0.04 (P by +4 =
#     0.21).  A downward case revision is possible but would be published as a
#     reclassification; not modelled (cumulative must be non-decreasing).
# (c) Nord-Kivu provincial vs INSP deaths gap: no signal; 0.015/week, size 190.
ITURI_HARMONISATION_P_WEEK = [0.15, 0.12, 0.08, 0.06]
ITURI_HARMONISATION_SIZE = 314
HARMONISATION_CASES_P_WEEK = [0.08, 0.06, 0.05, 0.04]
HARMONISATION_CASES_SIZE = 40
NK_DEATH_RECONCILIATION_P_WEEK = [0.015, 0.015, 0.015, 0.015]
NK_DEATH_RECONCILIATION_SIZE = 190
STEP_REVISIONS = [
    dict(metric="deaths", size_median=ITURI_HARMONISATION_SIZE, size_logsd=0.30,
         week_hazard=ITURI_HARMONISATION_P_WEEK),
    dict(metric="cases", size_median=HARMONISATION_CASES_SIZE, size_logsd=0.80,
         week_hazard=HARMONISATION_CASES_P_WEEK),
    dict(metric="deaths", size_median=NK_DEATH_RECONCILIATION_SIZE, size_logsd=0.35,
         week_hazard=NK_DEATH_RECONCILIATION_P_WEEK),
]

# ------------------------------------------------------------ turning points
# Net log change L of the 7-day reported count ending at horizon k vs the 7 days
# ending at the anchor (epi week 49: 474 / 302).  Plateau regime: |L| <= 0.10
# continued plateau; L > 0.10 reacceleration; L < -0.10 peak_decline.
TP_PLATEAU_BAND = 0.10
TP_STEEP_EXTRA = 0.25   # only used for growth/decline regimes

# ----------------------------------------------------------------- spillover
# Weekly hazard at the anchor-week DRC incidence (474/wk), scaled on each path by
# (DRC 7-day count / 474)^elasticity.  2026-12-02 hazards (set at 480/wk) first
# rescaled by (474/480)^elasticity (0.988 at elasticity 1), then news-adjusted.
# Calibration: Uganda 15 imported + 5 local in May-Jul; no confirmed case in any
# of the 9 neighbours since mid-July (~21 weeks) at 380-640 DRC cases/wk; none
# suspected or confirmed 2 - 9 Dec (AC9).
SPILL_COMMON_SD = 0.6
SPILL = {
    # 0.044*0.988 = 0.0435 -> 0.047: NK +6% for a third week (Beni, Mutwanga +36
    # on the Kasindi-Mpondwe corridor, Oicha +30), NK Ervebo stock-out, 74k newly
    # displaced in NK, NK follow-up 66%; Mahagi (Ituri, Lake Albert border with
    # Uganda) reactivated.  Uganda border measures in place since 19-20 Nov.
    "Uganda":                   dict(weekly_hazard=0.047, sd=0.7, elasticity=1.0, p_local_given_import=0.45, local_lag_weight=0.7),
    # 0.010 -> 0.009: HU halved (30 -> 15) incl. Watsa 8 steady; Mahagi/Aru side of
    # Ituri reactivated (Mahagi borders Uganda and is ~60 km from South Sudan).
    "South Sudan":              dict(weekly_hazard=0.009, sd=0.7, elasticity=0.6, p_local_given_import=0.45, local_lag_weight=0.7),
    # 0.015 -> 0.013: Nord-Ubangi 0 for 3 weeks; Radi-One positive never entered the
    # table; GeneXpert installed at Yakoma (detection ability up on the DRC side).
    "Central African Republic": dict(weekly_hazard=0.013, sd=0.7, elasticity=0.6, p_local_given_import=0.45, local_lag_weight=0.7),
    # 0.014: no further southward NK step; NK displacement (74k) mostly within
    # Beni/Lubero territories.  Unchanged.
    "Rwanda":                   dict(weekly_hazard=0.014, sd=0.7, elasticity=1.0, p_local_given_import=0.30, local_lag_weight=0.7),
    # 0.008 -> 0.007: Tshopo 10 -> 1 case (Kabondo); Kisangani quiet but 3 CTE deaths
    # and 2 of 19 suspects sampled on 4 Dec (blind spot) -> only a small cut.
    "Republic of the Congo":    dict(weekly_hazard=0.007, sd=0.8, elasticity=0.5, p_local_given_import=0.40, local_lag_weight=0.7),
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
        # CFR consistency: observed CFR 49.7% (6,384/12,840) vs true ~32%; deaths
        # ascertained ~0.66 -> 0.66*0.32/0.497 = 0.425 -> 0.42
        dict(name="cfr_consistency", rate=0.42, logit_sd=0.45),
        # Surveillance process: follow-up 79% mean but NK 66.4% on 6 Dec; WHO out of
        # 7 Ituri HZ; Tshopo sampled 2/19 suspects 4 Dec; HU 3/13 labs functional;
        # Ituri contact list shrank to 6.8-9.5k -> 0.30 -> 0.28
        dict(name="surveillance_process", rate=0.28, logit_sd=0.55),
        # Officials: "about a third"; Africa CDC "30-40% detected" -> 0.32
        dict(name="official_statement", rate=0.32, logit_sd=0.65),
        # epiforecasts (data to 4 Dec): ~33-68% of infections confirmed -> 0.47
        dict(name="model_posterior", rate=0.47, logit_sd=0.65),
        # post-mortem share: community deaths / new cases 40.9% wk49 (32.7% wk48) ->
        # more cases found only at death -> 0.38 -> 0.35
        dict(name="post_mortem_share", rate=0.35, logit_sd=0.60),
    ],
    "deaths": [
        # Swab coverage: 64.2% of deaths in the community (194/302); NK EDS carry-
        # over 65-90 bodies/day; Tshopo 0 death swabs 4 Dec -> 0.57 -> 0.56
        dict(name="swab_coverage", rate=0.56, logit_sd=0.45),
        dict(name="model_posterior", rate=0.85, logit_sd=0.70),
        dict(name="cfr_consistency", rate=0.64, logit_sd=0.50),
    ],
}
REPORTING_STRUCT_SD = {"cases": 0.30, "deaths": 0.35}
# NB the Ituri +314 and NK death gaps are historical deaths that may still be
# reported -> late reporting of old cohorts (Numbers steps), not never-reported.

# ------------------------------------------------------------ late reporting
# Cohort: onsets / deaths 30 Nov - 6 Dec (epi week 49) that will EVENTUALLY be
# reported.  Within-week weighting: cases log(474/480) = -0.013/wk.
# Cases: body mean 8.8 -> 9.0 d: SE47 shows strong right truncation by onset
# (observed vs delay-corrected 7-day: Beni 4 vs 56, Mandima 13 vs 58); Ituri
# analysis backlog flagged 6 Dec; WHO out of 7 Ituri HZ; NK follow-up 66%.
# Deaths: 3.5 -> 4.0 d: NK EDS carry-over 65/87/90 bodies; upload lags 1.4-2.4 d.
COHORT_WEEKLY_GROWTH = -0.013
LATE = {
    "cases":  dict(mean_days=9.0, mean_logsd=0.20, cv=0.65, tail_beta=(2, 20), tail_mean_days=24.0),
    "deaths": dict(mean_days=4.0, mean_logsd=0.25, cv=0.90, tail_beta=(2, 22), tail_mean_days=18.0),
}

# Underreporting: derive underreporting_rate and _factor from the ROUNDED (3 dp)
# reporting-rate quantiles.
TRANSFORM_FROM_ROUNDED = True
