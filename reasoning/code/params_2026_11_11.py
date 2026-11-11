"""Named, documented parameters for the 2026-11-11 BDBV forecast run.

Every judgment call is a named constant here; forecast_model.py turns them into
the five CSVs.  Rationale and sources: reasoning/2026-11-11_all-forecast-full.md.

Data: INSP DRC daily SitReps N-0173..N-0179 (3 - 9 Nov 2026), parsed into
reasoning/data/insp_daily.csv / insp_provinces.csv (notes in insp_notes.md).
N-0172 (2 Nov) was never published; 2 Nov is back-calculated as N-0173 cum minus
N-0173 stated 24 h minus N-0171 cum = 74 cases / 38 deaths (incl. 2 silent
Nord-Ubangi Wapinda cases).  Epi week 45 (2 - 8 Nov) = 458 cases / 228 deaths
(net change of the cumulative, 10,532 -> 10,990 and 5,126 -> 5,354).  The Ituri
+314 death harmonisation (published 30 Oct, withdrawn 31 Oct) has NOT been
re-adopted: Ituri deaths rise smoothly 3,492 -> 3,628 through 9 Nov.
"""
from datetime import date

SEED = 20261111
N_SIMS = 40000
SUFFIX = ""

FORECAST_DATE = date(2026, 11, 11)
ANCHOR_DATE = date(2026, 11, 8)           # INSP N-0178; Sunday = end of epi wk 45
# Late-reporting cohort = epi week 45 (2 - 8 Nov).  Horizon weeks end 15/22/29 Nov, 6 Dec.
CURRENT_WEEK_ENDING = date(2026, 11, 8)
# Horizon grid = the Sundays closing epi weeks 46-49 (forecast_date + 4 d, then
# weekly, as in all earlier runs).  +1 bridges 7 days (9 - 15 Nov).
HORIZON_DATES = [date(2026, 11, 15), date(2026, 11, 22), date(2026, 11, 29), date(2026, 12, 6)]
COUNTRY = "DRC"
WEEK_ALIGNED_TO_ANCHOR = True

# ------------------------------------------------------------------ anchor
ANCHOR = {"cases": 10990, "deaths": 5354}  # INSP N-0178, 8 Nov 2026 (confirmed only)
# Epi week 45 daily NET increases (2 Nov implied, N-0172 missing):
OBS_LAST_DAYS = {"cases": [74, 62, 73, 62, 76, 41, 70],
                 "deaths": [38, 34, 32, 37, 35, 21, 31]}
# Already published after the anchor and before the cutoff: INSP N-0179 (9 Nov,
# uploaded 2026-11-10 21:50 UTC) 52 cases / 33 deaths.  Fixed on every path
# (new model option, 2026-11-11), i.e. +1 = 52 + simulated 10 - 15 Nov.
OBS_POST_ANCHOR = {"cases": [52], "deaths": [33]}
BASE7 = {"cases": 458, "deaths": 228}
PREV7 = {"cases": 472, "deaths": 239}  # epi week 44
# Epi weeks 39-45 cases 383, 487, 463, 486, 508, 472, 458; deaths 192, 224, 233,
# 221, 285, 239, 228.  Latest log step: cases log(458/472) = -0.030,
# deaths log(228/239) = -0.047.
G_NOW = {"cases": -0.030, "deaths": -0.047}
# Current regime: PLATEAU for both (eight weeks in 383-508 cases; deaths back in
# the 192-239 band for two weeks; both latest steps well inside +-0.10).
CURRENT_REGIME = "plateau"

# ------------------------------------------------------------------ numbers
# LEVEL = expected daily reported cases at the anchor.  Week 45 = 458 (65.4/day),
# week 44 = 472.  Within week 45 no clear trend except NK (36/day on 2-5 Nov,
# 19/day on 6-9 Nov) while Ituri rose (Mandima 20 on 8 Nov).  9 Nov = 52 (enters
# directly via OBS_POST_ANCHOR, not via the level).  Weight 0.8 on week 45.
BACKLOG_ADJ_ANCHOR = 0  # no dump in week 45 (2 silent NU cases too small to matter)
LEVEL_W_LAST = 0.8
# Mean weekly log growth.  Down: national -3% after -7%; NK second-half drop;
# Katwa, Butembo, Bunia (+63 -> +35), Rwampara falling; positivity <10% on 7 and
# 9 Nov; epiforecasts Rt 0.97-1.09 (30% CrI).  Up: WHO SitRep 25 "no sign of
# decline", 21-day +5.5% (NK +31%); SE43 EpiEstim Rt > 1 in Beni (1.16, 99%),
# Mandima, Bunia, Mambasa, Mutwanga, Aru; Mandima +79, Mambasa rising 3rd week,
# Mutwanga +35; ADF attack at Cantine scattered ~180 patients incl. suspects, a
# confirmed case and contacts (seeding risk for weeks 46-47); NK Ervebo stock-out
# (8 Nov); contact follow-up 85% -> 79% (NK 62% on 7 Nov); arson attempts on the
# Beni CTE.  Part of the NK drop is likely ascertainment (follow-up gaps, flight).
# Calibration: R0_MEAN -0.02 gave +1 median 475 vs observed 458 (0.41 quantile).
# Net: R0_MEAN -0.02 -> -0.015 (insecurity raises later transmission risk while
# depressing near-term ascertainment; the two roughly cancel, small tilt kept).
R0_MEAN = -0.015
LEVEL_MEDIAN = ((LEVEL_W_LAST * (458 - BACKLOG_ADJ_ANCHOR) + (1 - LEVEL_W_LAST) * 472) / 7.0
                * 2.718281828 ** (0.5 * R0_MEAN))  # = 460.8 / 7 * e^-0.0075 = 65.3/day
LEVEL_SD = 0.07
# Calibration: PIT of the last four horizons ending 8 Nov were 0.41, 0.29, 0.45,
# 0.51 (cases) and 0.37, 0.26, 0.52, 0.52 (deaths) - centred, inside the 50%
# bands -> spreads unchanged.
R0_SD = 0.17
R_REVERSION = 0.80
R_WEEK_SD = 0.12
# Day-of-week: Sunday 8 Nov 70 (week mean 65) -> keep 1.02.
DOW_CASES = {0: 0.9967, 1: 0.9967, 2: 0.9967, 3: 0.9967, 4: 0.9967, 5: 0.9967, 6: 1.02}
DOW_DEATHS = {i: 1.0 for i in range(7)}
# Daily over-dispersion: wk45 cases mean 65.4 sd 11.9 -> NB k ~ 50; keep 18
# (conservative, 7 Nov = 41 shows single-day dips); deaths keep 12.
NB_K_CASES = 18
NB_K_DEATHS = 12
# Backlog: strikes over unpaid salaries in four provinces (N-0178), Bas-Uele
# nurses, CTE Kasenyi; Bafwasende dark since 24 Oct; N-0172 never published;
# lab lines copied 7 -> 8 Nov -> catch-up dumps plausible.  Keep 0.12.
P_BACKLOG = 0.12
BACKLOG_FRAC = 0.30
BACKLOG_DEATH_SHARE = 0.40
# Deaths: same-week ratios wk38-45: 0.467, 0.501, 0.460, 0.503, 0.455, 0.561,
# 0.506, 0.498 (8-wk mean 0.494).  RHO 0.495 gave 244 vs 228 (0.37 quantile),
# mostly via the harmonisation-step tail; keep 0.495.
DEATH_LAG = 3
RHO_MEDIAN = 0.495
RHO_SD = 0.08
RHO_WEEK_SD = 0.05
# Step revisions (reporting artefacts of OLD deaths; enter reported Numbers and
# reported-series regimes, not transmission or spillover):
# (a) Ituri +314 harmonisation: not re-adopted in 9 days; ECDC dropped its +314
#     note on 9 Nov; Africa CDC still uses the harmonised figure.  Hazard lowered
#     0.15/0.10/0.08/0.06 -> 0.08/0.06/0.05/0.04 -> P(by +4) = 0.21.
# (b) Nord-Kivu: provincial division reports 1,738 deaths vs INSP 1,505 for NK
#     (Radio Moto / actualite.cd, 10 Nov; ~230 gap).  A reconciliation is
#     possible but nothing signals one -> hazard 0.03/week (P by +4 = 0.11),
#     size 230 with wide uncertainty (logsd 0.30).
ITURI_HARMONISATION_P_WEEK = [0.08, 0.06, 0.05, 0.04]
ITURI_HARMONISATION_SIZE = 314
NK_DEATH_RECONCILIATION_P_WEEK = [0.03, 0.03, 0.03, 0.03]
NK_DEATH_RECONCILIATION_SIZE = 230
STEP_REVISIONS = [
    dict(metric="deaths", size_median=ITURI_HARMONISATION_SIZE, size_logsd=0.10,
         week_hazard=ITURI_HARMONISATION_P_WEEK),
    dict(metric="deaths", size_median=NK_DEATH_RECONCILIATION_SIZE, size_logsd=0.30,
         week_hazard=NK_DEATH_RECONCILIATION_P_WEEK),
]

# ------------------------------------------------------------ turning points
# Net log change L of the 7-day reported count ending at horizon k vs the 7 days
# ending at the anchor (epi week 45: 458 / 228).  Plateau regime: |L| <= 0.10
# continued plateau; L > 0.10 reacceleration; L < -0.10 peak_decline.
TP_PLATEAU_BAND = 0.10
TP_STEEP_EXTRA = 0.25   # only used for growth/decline regimes

# ----------------------------------------------------------------- spillover
# Weekly hazard at the anchor-week DRC incidence (458/wk), scaled on each path by
# (DRC 7-day count / 458)^elasticity.  2026-11-04 hazards (set at 472/wk) first
# rescaled by (458/472)^elasticity (0.970 at elasticity 1), then news-adjusted.
# Calibration: Uganda 15 imported + 5 local in May-Jul; no confirmed case in any
# of the 9 neighbours since mid-July (~17 weeks) at 380-640 DRC cases/wk.
# Kenya (9 cases, none since 19-20 Oct, final 52 contacts due out 11 Nov),
# Nigeria (1, 62 contacts to 13 Nov, none ill) and the UK medevac (5 Nov) are NOT
# neighbours; they enter only as export-corridor evidence.
SPILL_COMMON_SD = 0.6
SPILL = {
    # 0.036*0.970 = 0.035 -> 0.037: Mutwanga +35 (Kasindi-Mpondwe axis), ADF attack
    # at Cantine (Beni territory) scattered patients/suspects/contacts, Beni CTE
    # arson attempt; offset: Uganda 21-day quarantine of returnees, no Ugandan alert.
    "Uganda":                   dict(weekly_hazard=0.037, sd=0.7, elasticity=1.0, p_local_given_import=0.45, local_lag_weight=0.7),
    # 0.010*0.982 -> 0.0095: Aweil suspect negative (5 Nov); HU 31 -> 24 cases, Pawa/Isiro inland.
    "South Sudan":              dict(weekly_hazard=0.0095, sd=0.7, elasticity=0.6, p_local_given_import=0.45, local_lag_weight=0.7),
    # 0.017*0.982 = 0.0167 -> 0.017: Yakoma (Ubangi river, CAR border) +1 to 4 cases;
    # NU alerts still ND most days, no CTE; CAR (Bema) preparedness (UNICEF).
    "Central African Republic": dict(weekly_hazard=0.017, sd=0.7, elasticity=0.6, p_local_given_import=0.45, local_lag_weight=0.7),
    # 0.011*0.970 = 0.0107 -> 0.0105: no news; NK -3%, Katwa/Butembo falling.
    "Rwanda":                   dict(weekly_hazard=0.0105, sd=0.7, elasticity=1.0, p_local_given_import=0.30, local_lag_weight=0.7),
    "Republic of the Congo":    dict(weekly_hazard=0.007, sd=0.8, elasticity=0.5, p_local_given_import=0.40, local_lag_weight=0.7),
    # 0.0085*0.976 = 0.0083: rescale only (bodies repatriated via Kavimvira, none swabbed positive).
    "Burundi":                  dict(weekly_hazard=0.0083, sd=0.7, elasticity=0.8, p_local_given_import=0.35, local_lag_weight=0.7),
    "Tanzania":                 dict(weekly_hazard=0.004, sd=0.8, elasticity=0.8, p_local_given_import=0.30, local_lag_weight=0.7),
    "Zambia":                   dict(weekly_hazard=0.002, sd=0.8, elasticity=0.5, p_local_given_import=0.30, local_lag_weight=0.7),
    "Angola":                   dict(weekly_hazard=0.002, sd=0.8, elasticity=0.5, p_local_given_import=0.30, local_lag_weight=0.7),
}
# One-off Uganda exposure (Nigerian case probably infected in Kampala, onset 7 Oct):
# last run p = 0.033 with cdf 0.40 by +1; another week with no Ugandan case ->
# posterior 0.033*(1-0.40)/(1-0.033*0.40) = 0.020; exposure now ~5 weeks old ->
# remaining detection cdf 0.50/0.80/1.00/1.00.
UGANDA_KAMPALA_CHAIN_P = 0.020
SPILL_EXTRA_EVENTS = {
    "Uganda": dict(p=UGANDA_KAMPALA_CHAIN_P, cdf=[0.50, 0.80, 1.00, 1.00]),
}

# ------------------------------------------------------------ underreporting
REPORTING_SIGNALS = {
    "cases": [
        # CFR consistency: observed CFR 48.7% (5,354/10,990) vs true ~32%; deaths
        # ascertained ~0.66 -> 0.66*0.32/0.487 = 0.43 (unchanged)
        dict(name="cfr_consistency", rate=0.43, logit_sd=0.45),
        # Surveillance process: contact follow-up 85% -> 79% (NK 62% on 7 Nov);
        # only 51% of suspects isolated within 24 h (WHO SitRep 25); ~180 patients
        # incl. suspects fled after the Cantine attack; Bafwasende dark since 24 Oct
        # (23/24 bodies unswabbed 8-9 Nov); NU alerts ND most days -> 0.33 -> 0.32
        dict(name="surveillance_process", rate=0.32, logit_sd=0.55),
        # Officials: "about a third" (AP); Africa CDC "30-40% detected"; ECDC
        # (5-10 Nov) "larger than currently reported" -> 0.32 unchanged
        dict(name="official_statement", rate=0.32, logit_sd=0.65),
        # epiforecasts BVDOutbreakSize refreshed 5-6 Nov: infections 1.5-3.1x
        # confirmed -> reporting 0.33-0.67, centre ~0.47; fresher -> logit sd 0.70 -> 0.60
        dict(name="model_posterior", rate=0.47, logit_sd=0.60),
        # post-mortem share: community deaths / stated new cases 31.0% wk45 (33.0% wk44)
        dict(name="post_mortem_share", rate=0.40, logit_sd=0.60),
    ],
    "deaths": [
        # Swab coverage: Ituri swab failures continue; Bafwasende 13/14 and 10/10
        # bodies unswabbed (8-9 Nov); WHO SitRep 25: 66.8% of deaths in community;
        # NK provincial deaths 230 above INSP (part late, part never) -> 0.58 -> 0.57
        dict(name="swab_coverage", rate=0.57, logit_sd=0.45),
        dict(name="model_posterior", rate=0.85, logit_sd=0.70),
        dict(name="cfr_consistency", rate=0.64, logit_sd=0.50),
    ],
}
REPORTING_STRUCT_SD = {"cases": 0.30, "deaths": 0.35}
# NB the Ituri +314 and NK ~230 death gaps are historical deaths that may still be
# reported -> late reporting of old cohorts (Numbers steps), not never-reported.

# ------------------------------------------------------------ late reporting
# Cohort: onsets / deaths 2 - 8 Nov (epi week 45) that will EVENTUALLY be
# reported.  Within-week weighting -0.030/wk.
# Cases: body mean 8.1 -> 8.4 d: contact follow-up down 6.5 pts (fewer cases
# detected early through contacts), patients/suspects fled after Cantine attack,
# strikes in four provinces, Bafwasende dark, N-0172 missing.  Tail unchanged.
# Deaths: body mean 3.3 -> 3.4 d: NK provincial death count runs ahead of INSP
# (lag in transmission to national level); NK EDS carry-overs continue.
COHORT_WEEKLY_GROWTH = -0.030
LATE = {
    "cases":  dict(mean_days=8.4, mean_logsd=0.20, cv=0.65, tail_beta=(2, 20), tail_mean_days=24.0),
    "deaths": dict(mean_days=3.4, mean_logsd=0.25, cv=0.90, tail_beta=(2, 22), tail_mean_days=18.0),
}
