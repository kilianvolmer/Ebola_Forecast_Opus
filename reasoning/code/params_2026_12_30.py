"""Named, documented parameters for the 2026-12-30 BDBV forecast run.

Every judgment call is a named constant here; forecast_model.py turns them into
the five CSVs.  Rationale and sources: reasoning/2026-12-30_all-forecast-full.md.

Data: INSP DRC daily SitReps N-0222..N-0227 (22 - 27 Dec 2026), parsed into
reasoning/data/insp_daily.csv / insp_provinces.csv (notes in insp_notes.md,
section "Update collected 2026-12-30").  No SitRep missing over Christmas.
N-0228 / N-0229 not online at 2026-12-30 00:11 UTC -> no post-anchor day.
Epi week 52 (21 - 27 Dec) = 432 cases / 260 deaths NET (change in cumulative),
of which +33 cases / +13 deaths net are a one-off back-fill ("harmonisation")
of the Kayna and Alimbongo health zones on 26 Dec (+1 case Bunia, +4 Ituri
deaths unstated 24 Dec, -1 Alimbongo death 27 Dec); stated 24 h sums 398 / 243.
Previous run 2026-12-23 scored at +1 (27 Dec): cases position 0.57, deaths 0.62.
"""
from datetime import date

SEED = 20261230
N_SIMS = 40000
SUFFIX = ""

FORECAST_DATE = date(2026, 12, 30)
ANCHOR_DATE = date(2026, 12, 27)          # INSP N-0227; Sunday = end of epi wk 52
# Late-reporting cohort = epi week 52 (21 - 27 Dec).  Horizon weeks end 3 / 10 /
# 17 / 24 Jan.
CURRENT_WEEK_ENDING = date(2026, 12, 27)
# Horizon grid = the Sundays closing epi weeks 53, 1, 2, 3 (forecast_date + 4 d,
# then weekly, as in all earlier runs).  +1 bridges 7 days (28 Dec - 3 Jan).
HORIZON_DATES = [date(2027, 1, 3), date(2027, 1, 10), date(2027, 1, 17), date(2027, 1, 24)]
COUNTRY = "DRC"
WEEK_ALIGNED_TO_ANCHOR = True

# ------------------------------------------------------------------ anchor
ANCHOR = {"cases": 14141, "deaths": 7139}  # INSP N-0227, 27 Dec 2026 (confirmed only)
# Epi week 52 daily NET increases (Delta-cum; 26 Dec carries the Kayna/
# Alimbongo back-fill +33/+14; 24 Dec deaths +4 unstated Ituri; 27 Dec -1):
OBS_LAST_DAYS = {"cases": [50, 69, 47, 71, 55, 81, 59],
                 "deaths": [38, 38, 19, 47, 45, 48, 25]}
OBS_POST_ANCHOR = {}  # N-0228 not online by the cutoff
# Turning points are defined on the REPORTED series -> base = net weekly count
# (432 / 260), which includes the one-off back-fill.
BASE7 = {"cases": 432, "deaths": 260}
PREV7 = {"cases": 431, "deaths": 244}  # epi week 51
# Epi weeks 45-52 net cases 458, 442, 454, 480, 474, 438, 431, 432; deaths 228,
# 239, 239, 250, 302, 251, 244, 260.  Stated wk 52: 398 / 243.
# Latest log step (reported): cases log(432/431) = +0.002; deaths log(260/244)
# = +0.064.  Underlying (stated) step: cases log(398/431) = -0.080; deaths
# log(243/244) = -0.004.
G_NOW = {"cases": 0.002, "deaths": 0.064}
# Current regime: PLATEAU for both (fifteen weeks in 383-508 cases; deaths
# 221-302).  Each metric is classified against its own week-52 reported base.
CURRENT_REGIME = "plateau"

# ------------------------------------------------------------------ numbers
# LEVEL = expected daily reported cases at the anchor, EXCLUDING the one-off
# back-fill (33 cases of old Kayna/Alimbongo cases, no 24 h counts attached,
# no new cases in either HZ on 26-27 Dec).  Wk 52 underlying = 432 - 33 = 399
# (stated 398); wk 51 = 431.  Christmas may have depressed testing slightly
# (lab-line sums 539, 573, 629, 505, 477, 448; NK contacts missing 25 Dec), so
# keep 0.2 weight on wk 51 (the post-holiday catch-up argument).
BACKLOG_ADJ_ANCHOR = 33
LEVEL_W_LAST = 0.80
# Mean weekly log growth.
# Up: Beni rebound 108 -> 128 (26-28/day on 24-25 Dec; 98 suspects carried over
# on 22 Dec); Oicha 32 -> 44; Mutwanga follow-up collapsed (47% -> 30%); NK
# follow-up 65%; NK Ervebo stock 130 of 14,500 doses on 27 Dec, HU vaccination
# stopped (budget) 25 Dec, Ituri frontline vaccination closed 24 Dec; Tshopo
# reactivated (Kabondo 3 community deaths, Kisangani 1); Watsa case imported
# from Beni; New-Year movement; possible post-holiday testing catch-up.
# Down: Ituri 141 -> 107 (-24%, lowest since >= wk 47; Rwampara 20 -> 7,
# Mangala 15 -> 2); Mutwanga 49 -> 33; NK like-for-like flat (284 -> 284);
# stated national 431 -> 398; SE50 lab positivity 14.6% "plateau".
# Secondary (BC3-BC5): Oicha surveillance agents on strike since 25 Dec
# (checkpoints abandoned), Biena workers striking, arson attempt Beni 26 Dec,
# Beni HZ 701 of 1,166 deaths in the community, burials postponed (98 / 77);
# Kisanga island (Kisangani, Tshopo) Ebola confirmed after >30 community deaths
# since late Nov -> an undetected focus now being investigated; Ituri decline
# partly reporting gaps (Bunia/Mandima/Mambasa contacts missing, 102 Bunia
# contacts lost, new attacks on teams).  epiforecasts not updated since 22 Dec
# (its 19-25 Dec forecast 468 vs 435 observed).
# Calibration: 12-23 run positions 0.57 / 0.62 (12-16: 0.40 / 0.41; 12-02:
# 0.44 / 0.34) -> no systematic bias left; the new up-side signals (strikes,
# vaccine stock-out, Kisanga) offset the Ituri fall -> -0.015 -> -0.01.
R0_MEAN = -0.01
LEVEL_MEDIAN = ((LEVEL_W_LAST * (432 - BACKLOG_ADJ_ANCHOR) + (1 - LEVEL_W_LAST) * 431) / 7.0
                * 2.718281828 ** (0.5 * R0_MEAN))  # = 405.4 / 7 * 0.9950 = 57.6/day
LEVEL_SD = 0.07
R0_SD = 0.17
R_REVERSION = 0.80
R_WEEK_SD = 0.12
# Day-of-week: no stable pattern.  New Year (1 Jan) falls in +1: INSP published
# every day through Christmas (N-0224/N-0225 uploaded 1.4-2 days late, but the
# report-date series is complete) -> no holiday factor.
DOW_CASES = {i: 1.0 for i in range(7)}
DOW_DEATHS = {i: 1.0 for i in range(7)}
# Daily dispersion: wk52 stated mean 56.9, sd 9.9 -> keep.
NB_K_CASES = 18
NB_K_DEATHS = 12
# Backlog / harmonisation pulses: a ~33-case HZ harmonisation just occurred
# (Kayna/Alimbongo, 26 Dec) -> harmonisations of other dormant HZ remain
# possible; 98 un-sampled suspects carried over in NK on 22 Dec; post-holiday
# lab catch-up; Kisanga island focus (Tshopo) confirmed but its case count
# not yet in INSP (Tshopo only 121 -> 125) -> 0.13 -> 0.16.
P_BACKLOG = 0.16
BACKLOG_FRAC = 0.30
BACKLOG_DEATH_SHARE = 0.40
# Deaths: same-week ratios wk49-52: 0.637, 0.573, 0.566, 0.602 (net 260/432;
# stated 243/398 = 0.611).  12-23 deaths position 0.62 (12-16: 0.41) -> nudge
# 0.56 -> 0.58.  Mutwanga CTE deaths on 0 cases (12 on 25-26 Dec) and NK deaths
# 164 -> 178 stated while NK cases flat: deaths lag the Beni rebound.
DEATH_LAG = 3
RHO_MEDIAN = 0.58
RHO_SD = 0.08
RHO_WEEK_SD = 0.05
# Step revisions (reporting artefacts of OLD deaths):
# (a) Ituri +314 "A ventiler"/harmonisation: still 0/493 unchanged, bullet not
#     reprinted since N-0217 -> hazard 0.05/0.04/0.04/0.03 -> 0.04/0.03/0.03/0.03
#     (P by +4 = 0.12).
# (b) NK provincial vs INSP deaths gap ~220 (17 Dec).  INSP has now shown it
#     does harmonise NK HZ data (Kayna/Alimbongo +13 deaths on 26 Dec), which
#     closed only a small part of the gap; Beni HZ alone reports 1,166 deaths
#     vs INSP Beni 1,052 (actualite.cd 29 Dec, BC3) -> gap persists: size kept
#     220, hazard 0.02 -> 0.025 per week.
ITURI_HARMONISATION_P_WEEK = [0.04, 0.03, 0.03, 0.03]
ITURI_HARMONISATION_SIZE = 314
NK_DEATH_RECONCILIATION_P_WEEK = [0.025, 0.025, 0.025, 0.025]
NK_DEATH_RECONCILIATION_SIZE = 220
STEP_REVISIONS = [
    dict(metric="deaths", size_median=ITURI_HARMONISATION_SIZE, size_logsd=0.25,
         week_hazard=ITURI_HARMONISATION_P_WEEK),
    dict(metric="deaths", size_median=NK_DEATH_RECONCILIATION_SIZE, size_logsd=0.35,
         week_hazard=NK_DEATH_RECONCILIATION_P_WEEK),
]

# ------------------------------------------------------------ turning points
# Net log change L of the 7-day reported count ending at horizon k vs the 7 days
# ending at the anchor (epi week 52 reported: 432 / 260).  Plateau regime:
# |L| <= 0.10 continued plateau; L > 0.10 reacceleration; L < -0.10 peak_decline.
TP_PLATEAU_BAND = 0.10
TP_STEEP_EXTRA = 0.25   # only used for growth/decline regimes

# ----------------------------------------------------------------- spillover
# Weekly hazard at the anchor-week DRC incidence (432/wk), scaled on each path by
# (DRC 7-day count / 432)^elasticity.  12-23 hazards (set at 431/wk) x
# (432/431)^e ~ 1.00, then news-adjusted, then CALIBRATION SHRINK x0.95
# (SPILL_CALIBRATION): no confirmed case in any of the 9 neighbours for ~24
# weeks (mid-July to 30 Dec) at 380-640 DRC cases/wk.
SPILL_COMMON_SD = 0.6
SPILL_CALIBRATION = 0.95
SPILL = {
    # Beni rebound 108 -> 128 and Oicha 32 -> 44 (Beni-Oicha-Mutwanga-Kalunguta
    # cluster 229 = 81% of NK); Oicha checkpoints abandoned (strike, BC3); Nebbi
    # Christmas concert >2,000 despite ban (BC7); New-Year cross-border
    # movement; NK vaccine stock out -> +0.002; Mutwanga 49 -> 33 -> -0.001.  (0.039 + 0.001) * 0.95 = 0.038.
    "Uganda":                   dict(weekly_hazard=round((0.039 + 0.001) * SPILL_CALIBRATION, 3), sd=0.7, elasticity=1.0, p_local_given_import=0.45, local_lag_weight=0.7),
    # HU 6 -> 4 but a Watsa case imported from Beni (27 Dec) and HU vaccination
    # stopped; US ambassador calls the risk "grave", 228,833 travellers screened
    # 7-15 Dec (BC7) -> hold 0.008.
    "South Sudan":              dict(weekly_hazard=0.008, sd=0.7, elasticity=0.6, p_local_given_import=0.45, local_lag_weight=0.7),
    # Nord-Ubangi passed 42 days without a case (24 Dec); MSF leaving after 31 Dec
    # -> shrink, but the Kisangani river focus (Tshopo, upstream of the Ubangi
    # junction) -> hold 0.012 * 0.95 + 0.001 = 0.012.
    "Central African Republic": dict(weekly_hazard=round(0.012 * SPILL_CALIBRATION + 0.001, 3), sd=0.7, elasticity=0.6, p_local_given_import=0.45, local_lag_weight=0.7),
    # Kayna/Alimbongo back-fill shows past (undetected) transmission in southern
    # Lubero, closer to Rutshuru/Goma corridors -> hold 0.011 (offsets shrink).
    "Rwanda":                   dict(weekly_hazard=0.011, sd=0.7, elasticity=1.0, p_local_given_import=0.30, local_lag_weight=0.7),
    # Tshopo reactivated (Kabondo 3 community deaths 22 Dec, Makiso-Kisangani 1
    # case 24 Dec) AND Kisanga island focus (>30 community deaths since late
    # Nov, undetected for ~a month; BC5) on the Congo river at Kisangani ->
    # river corridor to Brazzaville -> 0.007 -> 0.009.
    "Republic of the Congo":    dict(weekly_hazard=0.009, sd=0.8, elasticity=0.5, p_local_given_import=0.40, local_lag_weight=0.7),
    # Southern Lubero back-fill; Sud-Kivu fighting pushing people to Burundi
    # (BC7) -> hold 0.007.
    "Burundi":                  dict(weekly_hazard=0.007, sd=0.7, elasticity=0.8, p_local_given_import=0.35, local_lag_weight=0.7),
    "Tanzania":                 dict(weekly_hazard=0.004, sd=0.8, elasticity=0.8, p_local_given_import=0.30, local_lag_weight=0.7),
    "Zambia":                   dict(weekly_hazard=0.002, sd=0.8, elasticity=0.5, p_local_given_import=0.30, local_lag_weight=0.7),
    "Angola":                   dict(weekly_hazard=0.002, sd=0.8, elasticity=0.5, p_local_given_import=0.30, local_lag_weight=0.7),
}
UGANDA_KAMPALA_CHAIN_P = 0.0   # retired 2026-11-25
SPILL_EXTRA_EVENTS = {}

# ------------------------------------------------------------ underreporting
REPORTING_SIGNALS = {
    "cases": [
        # CFR consistency: observed CFR 50.5% (7,139/14,141) vs true ~32%; deaths
        # ascertained ~0.65 -> 0.65*0.32/0.505 = 0.412 -> 0.41
        dict(name="cfr_consistency", rate=0.41, logit_sd=0.45),
        # Surveillance process: follow-up 71-81% (NK 65%, Mutwanga 30% on 27 Dec);
        # NK contacts not reported 25 Dec; 98 NK suspects carried over unsampled
        # (22 Dec); Kayna/Alimbongo back-fill of 33 cases shows dormant-HZ
        # under-detection; SE50: 27 HZ silent >= 21 days, 8 with active
        # neighbours; Kisanga focus undetected ~1 month; Oicha surveillance
        # strike (BC3, BC5) -> 0.27 -> 0.26
        dict(name="surveillance_process", rate=0.26, logit_sd=0.55),
        # Officials: "about a third"; Africa CDC "30-40% detected" -> 0.32
        dict(name="official_statement", rate=0.32, logit_sd=0.65),
        # epiforecasts infections posterior (data to 18 Dec, not updated; AC1/BC1)
        # 34-68% confirmed -> centre 0.48 (kept)
        dict(name="model_posterior", rate=0.48, logit_sd=0.65),
        # post-mortem share: community deaths / new cases 36.7% wk52 (146/398;
        # 36.0% wk51) -> 0.36
        dict(name="post_mortem_share", rate=0.36, logit_sd=0.60),
    ],
    "deaths": [
        # Swab coverage: 60% of stated deaths in the community wk52 (146/243;
        # 64% wk51); Beni HZ 701/1,166 deaths in the community; safe burials 41%
        # of reported deaths 26 Dec; Kisanga >30 community deaths never swabbed
        # (BC5, BC8) -> keep 0.54
        dict(name="swab_coverage", rate=0.54, logit_sd=0.45),
        dict(name="model_posterior", rate=0.85, logit_sd=0.70),
        dict(name="cfr_consistency", rate=0.64, logit_sd=0.50),
    ],
}
REPORTING_STRUCT_SD = {"cases": 0.30, "deaths": 0.35}

# ------------------------------------------------------------ late reporting
# Cohort: onsets / deaths 21 - 27 Dec (epi week 52) that will EVENTUALLY be
# reported.  Within-week weighting -0.015/wk (drift).
# Cases: body mean 9.2 -> 9.5 d (Christmas: lab-line sums fell 629 -> 448,
# NK contacts missing 25 Dec, 98 suspects carried over, upload lag 1.4-2 d;
# New Year in +1); tail Beta(2,18) kept (HZ harmonisations like Kayna/
# Alimbongo show a real long tail of months).
# Deaths: body mean 3.7 d kept; tail Beta(2,22) kept.
COHORT_WEEKLY_GROWTH = -0.015
LATE = {
    "cases":  dict(mean_days=9.5, mean_logsd=0.20, cv=0.65, tail_beta=(2, 18), tail_mean_days=24.0),
    "deaths": dict(mean_days=3.7, mean_logsd=0.25, cv=0.90, tail_beta=(2, 22), tail_mean_days=18.0),
}

TRANSFORM_FROM_ROUNDED = True
