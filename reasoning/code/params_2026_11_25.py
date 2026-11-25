"""Named, documented parameters for the 2026-11-25 BDBV forecast run.

Every judgment call is a named constant here; forecast_model.py turns them into
the five CSVs.  Rationale and sources: reasoning/2026-11-25_all-forecast-full.md.

Data: INSP DRC daily SitReps N-0186..N-0193 (16 - 23 Nov 2026), parsed into
reasoning/data/insp_daily.csv / insp_provinces.csv (notes in insp_notes.md,
section "Update collected 2026-11-25").  All seven reports of epi week 47 were
published (no back-calculation).  Epi week 47 (16 - 22 Nov) = 454 cases /
239 deaths (net change of the cumulative, 11,432 -> 11,886 and 5,593 -> 5,832;
241 deaths stated, -2 Lubunga reversal on 16 Nov).  No death harmonisation
adopted (Ituri 'A ventiler' 493 kept to 23 Nov; NK deaths move only by stated
counts).  N-0193 (23 Nov) = 69 cases / 35 deaths is published after the anchor.
"""
from datetime import date

SEED = 20261125
N_SIMS = 40000
SUFFIX = ""

FORECAST_DATE = date(2026, 11, 25)
ANCHOR_DATE = date(2026, 11, 22)          # INSP N-0192; Sunday = end of epi wk 47
# Late-reporting cohort = epi week 47 (16 - 22 Nov).  Horizon weeks end 29 Nov, 6/13/20 Dec.
CURRENT_WEEK_ENDING = date(2026, 11, 22)
# Horizon grid = the Sundays closing epi weeks 48-51 (forecast_date + 4 d, then
# weekly, as in all earlier runs).  +1 bridges 7 days (23 - 29 Nov).
HORIZON_DATES = [date(2026, 11, 29), date(2026, 12, 6), date(2026, 12, 13), date(2026, 12, 20)]
COUNTRY = "DRC"
WEEK_ALIGNED_TO_ANCHOR = True

# ------------------------------------------------------------------ anchor
ANCHOR = {"cases": 11886, "deaths": 5832}  # INSP N-0192, 22 Nov 2026 (confirmed only)
# Epi week 47 daily NET increases (all published; 16 Nov deaths net of the -2
# Lubunga reversal):
OBS_LAST_DAYS = {"cases": [72, 109, 67, 43, 39, 59, 65],
                 "deaths": [37, 48, 37, 37, 23, 35, 22]}
# Already published after the anchor and before the cutoff: INSP N-0193 (23 Nov,
# uploaded 2026-11-24 23:11 UTC) 69 cases / 35 deaths.  Fixed on every path:
# +1 = 69 + simulated 24 - 29 Nov.
OBS_POST_ANCHOR = {"cases": [69], "deaths": [35]}
BASE7 = {"cases": 454, "deaths": 239}
PREV7 = {"cases": 442, "deaths": 239}  # epi week 46
# Epi weeks 39-47 cases 383, 487, 463, 486, 508, 472, 458, 442, 454; deaths 192,
# 224, 233, 221, 285, 239, 228, 239, 239.  Latest log step: cases
# log(454/442) = +0.027, deaths log(239/239) = 0.
G_NOW = {"cases": +0.027, "deaths": 0.0}
# Current regime: PLATEAU for both (ten weeks in 383-508 cases; deaths 228-239
# for four weeks).  Each metric is classified against its own week-47 base.
CURRENT_REGIME = "plateau"

# ------------------------------------------------------------------ numbers
# LEVEL = expected daily reported cases at the anchor.  Week 47 = 454 (64.9/day),
# week 46 = 442.  Within week 47: 17 Nov spike 109 (NK 71), trough 43/39 on
# 19-20 Nov, then 59/65; 23 Nov = 69 (fixed via OBS_POST_ANCHOR).  Weight 0.8 on wk 47.
BACKLOG_ADJ_ANCHOR = 0  # 17 Nov spike is a one-day NK lab peak, not a declared dump
LEVEL_W_LAST = 0.8
# Mean weekly log growth.
# Up: NK cases +34% (169 -> 227; Beni 71 -> 105, Mutwanga 14 -> 28, Oicha 25 -> 29),
# NK deaths +23%; new HZ Kibirizi (NK, south of the Lubero cluster) 22 Nov; NK
# Ervebo for compassionate use at 0 on 21 Nov (2,000 doses arrived 23 Nov);
# Ituri vaccine pre-stock-out alert; contact follow-up down ~83% -> ~81%;
# community deaths / cases 32% -> 35%; Bafwasende response suspended again 21 Nov;
# 23 Nov = 69 (Ituri 34).
# Down: Ituri -12% (Mandima 65 -> 50, Mangala 31 -> 18); HU 35 -> 27; Tshopo 10 -> 1;
# Nord-Ubangi 0; total change only +2.7% (inside the plateau band).
# Calibration: R0_MEAN -0.02 gave +1 median 451 vs observed 454 (0.52 quantile).
# Secondary (AA-items): WHO DON630 (20 Nov) NK 7-day +40%, Ituri 21-day -13%;
# epiforecasts dev (data to 20 Nov, 24 Nov) Rt 0.90-1.03 (30% CrI), forecast
# 21-27 Nov 508 (366-703) cases / 233 deaths, but its own evaluation shows
# over-prediction (bias +0.43; 491 forecast for 15-21 Nov vs ~440 observed) ->
# bias-corrected ~450-470.  Djugu army-CRP fighting from 21 Nov (WHO staff
# evacuated from Akwe 24 Nov, Mongbwalu team withdrawn; displaced into Bunia);
# Isiro ETC full strike from 21 Nov; Mambasa 7/17 health centres closed (ADF);
# FRN took Kanjanja (Lubero) 24 Nov.  These raise true transmission but lower
# ascertainment, so their net effect on REPORTED counts is ambiguous.
# Net: R0_MEAN -0.02 -> 0.00 (NK resurgence offsets Ituri easing).
R0_MEAN = 0.00
LEVEL_MEDIAN = ((LEVEL_W_LAST * (454 - BACKLOG_ADJ_ANCHOR) + (1 - LEVEL_W_LAST) * 442) / 7.0
                * 2.718281828 ** (0.5 * R0_MEAN))  # = 451.6 / 7 = 64.5/day
LEVEL_SD = 0.07
# Calibration: positions of the four horizons ending 22 Nov were 0.52, 0.50,
# 0.48, 0.36 (new cases) and 0.60, 0.56, 0.52, 0.39 (new deaths); third
# consecutive scoring date with all positions in 0.26-0.62 -> sharpen growth
# uncertainty slightly, R0_SD 0.17 -> 0.16 (regime-change risks - NK resurgence,
# vaccine stock-out, new HZ Kibirizi - keep it from going further).
R0_SD = 0.16
R_REVERSION = 0.80
R_WEEK_SD = 0.12
# Day-of-week: Sundays 15 / 22 Nov = 56 / 65 (week means 63 / 65) -> 1.00.
DOW_CASES = {i: 1.0 for i in range(7)}
DOW_DEATHS = {i: 1.0 for i in range(7)}
# Daily over-dispersion: wk47 cases mean 64.9, sd 23.7 (the 109 spike) -> NB k ~ 9;
# wk46 k ~ 60.  Keep 18 (a pooled value).
NB_K_CASES = 18
NB_K_DEATHS = 12
# Backlog: the Butembo/Katwa/Musienene ETC strike is no longer mentioned in the
# SitReps 17 - 23 Nov and no catch-up dump appeared; new Isiro ETC strike (21 Nov)
# and Djugu insecurity could produce a later catch-up; NU lab now running (all
# negative); N-0192 lab totals inconsistent; partial alerts (NK 806 on 21 Nov,
# HU ND 4/7 days); 89 NK samples 'non ventiles' on 23 Nov.  Keep 0.12.
P_BACKLOG = 0.12
BACKLOG_FRAC = 0.30
BACKLOG_DEATH_SHARE = 0.40
# Deaths: same-week ratios wk39-47: 0.501, 0.460, 0.503, 0.455, 0.561, 0.506,
# 0.498, 0.541, 0.526 (9-wk mean 0.506).  RHO 0.50 gave +1 median 229 vs 239
# (0.60 quantile; two runs in a row slightly high).  NK (ratio 0.61) now carries
# more of the weight.  RHO 0.50 -> 0.51.
DEATH_LAG = 3
RHO_MEDIAN = 0.51
RHO_SD = 0.08
RHO_WEEK_SD = 0.05
# Step revisions (reporting artefacts of OLD deaths; enter reported Numbers and
# reported-series regimes, not transmission or spillover):
# (a) Ituri +314 harmonisation: 23 days without re-adoption ('A ventiler' 493 to
#     23 Nov, printed #DIV/0! on 21-22 Nov).  Hazard 0.05/0.04/0.03/0.03 ->
#     0.04/0.03/0.03/0.02 -> P(by +4) = 0.11.
# (b) Nord-Kivu provincial vs INSP deaths gap (~140-230): no reconciliation
#     signal; hazard 0.025 -> 0.02/week (P by +4 = 0.08), size 190.
ITURI_HARMONISATION_P_WEEK = [0.04, 0.03, 0.03, 0.02]
ITURI_HARMONISATION_SIZE = 314
NK_DEATH_RECONCILIATION_P_WEEK = [0.02, 0.02, 0.02, 0.02]
NK_DEATH_RECONCILIATION_SIZE = 190
STEP_REVISIONS = [
    dict(metric="deaths", size_median=ITURI_HARMONISATION_SIZE, size_logsd=0.10,
         week_hazard=ITURI_HARMONISATION_P_WEEK),
    dict(metric="deaths", size_median=NK_DEATH_RECONCILIATION_SIZE, size_logsd=0.35,
         week_hazard=NK_DEATH_RECONCILIATION_P_WEEK),
]

# ------------------------------------------------------------ turning points
# Net log change L of the 7-day reported count ending at horizon k vs the 7 days
# ending at the anchor (epi week 47: 454 / 239).  Plateau regime: |L| <= 0.10
# continued plateau; L > 0.10 reacceleration; L < -0.10 peak_decline.
TP_PLATEAU_BAND = 0.10
TP_STEEP_EXTRA = 0.25   # only used for growth/decline regimes

# ----------------------------------------------------------------- spillover
# Weekly hazard at the anchor-week DRC incidence (454/wk), scaled on each path by
# (DRC 7-day count / 454)^elasticity.  2026-11-18 hazards (set at 442/wk) first
# rescaled by (454/442)^elasticity (1.027 at elasticity 1), then news-adjusted.
# Calibration: Uganda 15 imported + 5 local in May-Jul; no confirmed case in any
# of the 9 neighbours since mid-July (~19 weeks) at 380-640 DRC cases/wk.
SPILL_COMMON_SD = 0.6
SPILL = {
    # 0.035*1.027 = 0.036 -> 0.040: NK Beni +48%, Mutwanga doubled (Rwenzori,
    # Kasindi-Mpondwe corridor), Oicha +29 (Kamango/Nobili route); Bunia still
    # rising (Mahagi/Aru); Ariwara case 23 Nov (border market town, West Nile);
    # NK vaccine for compassionate use exhausted 21 Nov; Kanyabayonga (Rutshuru)
    # case adds the Ishasha/Bunagana corridor; Djugu displacement into Bunia.
    "Uganda":                   dict(weekly_hazard=0.042, sd=0.7, elasticity=1.0, p_local_given_import=0.45, local_lag_weight=0.7),
    # 0.011*(454/442)^0.6 = 0.0112 -> 0.010: HU 35 -> 27, Watsa only +3;
    # Ariwara (Aru, near the Ugandan/South Sudanese tri-point) +1 on 23 Nov.
    "South Sudan":              dict(weekly_hazard=0.010, sd=0.7, elasticity=0.6, p_local_given_import=0.45, local_lag_weight=0.7),
    # 0.017 -> 0.015: Nord-Ubangi 0 new cases for 8 days (NU lab running, all
    # negative); Wapinda CTE overcrowded but no new positives.
    "Central African Republic": dict(weekly_hazard=0.015, sd=0.7, elasticity=0.6, p_local_given_import=0.45, local_lag_weight=0.7),
    # 0.010*1.027 -> 0.015: NK +34% and new HZ Kibirizi = first confirmed case at
    # Kanyabayonga (Rutshuru territory, 22 Nov, actualite.cd 23 Nov) - the first
    # southward step of the NK focus, on the N2 road to Goma (~150 km).
    "Rwanda":                   dict(weekly_hazard=0.015, sd=0.7, elasticity=1.0, p_local_given_import=0.30, local_lag_weight=0.7),
    # Tshopo 1 case this week; Bafwasende response suspended again - unchanged.
    "Republic of the Congo":    dict(weekly_hazard=0.007, sd=0.8, elasticity=0.5, p_local_given_import=0.40, local_lag_weight=0.7),
    # 0.008 -> 0.009: southward NK step (Kanyabayonga) toward the Goma/Bukavu axis.
    "Burundi":                  dict(weekly_hazard=0.009, sd=0.7, elasticity=0.8, p_local_given_import=0.35, local_lag_weight=0.7),
    "Tanzania":                 dict(weekly_hazard=0.004, sd=0.8, elasticity=0.8, p_local_given_import=0.30, local_lag_weight=0.7),
    "Zambia":                   dict(weekly_hazard=0.002, sd=0.8, elasticity=0.5, p_local_given_import=0.30, local_lag_weight=0.7),
    "Angola":                   dict(weekly_hazard=0.002, sd=0.8, elasticity=0.5, p_local_given_import=0.30, local_lag_weight=0.7),
}
# One-off Uganda exposure (Nigerian case probably infected in Kampala, onset 7 Oct):
# last run p = 0.010 with cdf 0.70 by +1; no Ugandan case by 25 Nov (49 days after
# onset, > two incubation periods past the 42-day window) -> posterior
# 0.010*(1-0.70)/(1-0.007) = 0.003, and any chain would already have surfaced.
# Retired: p = 0.
UGANDA_KAMPALA_CHAIN_P = 0.0
SPILL_EXTRA_EVENTS = {}

# ------------------------------------------------------------ underreporting
REPORTING_SIGNALS = {
    "cases": [
        # CFR consistency: observed CFR 49.1% (5,832/11,886) vs true ~32%; deaths
        # ascertained ~0.66 -> 0.66*0.32/0.491 = 0.43 (unchanged)
        dict(name="cfr_consistency", rate=0.43, logit_sd=0.45),
        # Surveillance process: contact follow-up down to ~81% (from ~83%);
        # >80% of new cases not on contact lists (Africa CDC, 15 Nov); Ituri 39-40
        # suspects/day not investigated 20-22 Nov; Bafwasende suspended again;
        # HU alerts ND 4/7 days; NK partial alerts 21 Nov -> 0.32 -> 0.31
        dict(name="surveillance_process", rate=0.31, logit_sd=0.55),
        # Officials: "about a third" (AP); Africa CDC "30-40% detected" -> 0.32
        dict(name="official_statement", rate=0.32, logit_sd=0.65),
        # epiforecasts (dev): infections ~1.4-3.0x confirmed -> centre ~0.48;
        # joint fit convergence problems -> logit sd 0.65
        dict(name="model_posterior", rate=0.48, logit_sd=0.65),
        # post-mortem share: community deaths / new cases 34.8% wk47 (32.1% wk46)
        dict(name="post_mortem_share", rate=0.38, logit_sd=0.60),
    ],
    "deaths": [
        # Swab coverage: ~2/3 of deaths in the community (158/241 wk47); Ituri EDS
        # swab failures 12-25%; Tshopo bodies largely unswabbed; Bafwasende
        # suspended -> 0.57 unchanged
        dict(name="swab_coverage", rate=0.57, logit_sd=0.45),
        dict(name="model_posterior", rate=0.85, logit_sd=0.70),
        dict(name="cfr_consistency", rate=0.64, logit_sd=0.50),
    ],
}
REPORTING_STRUCT_SD = {"cases": 0.30, "deaths": 0.35}
# NB the Ituri +314 and NK ~140-230 death gaps are historical deaths that may still
# be reported -> late reporting of old cohorts (Numbers steps), not never-reported.

# ------------------------------------------------------------ late reporting
# Cohort: onsets / deaths 16 - 22 Nov (epi week 47) that will EVENTUALLY be
# reported.  Within-week weighting +0.027/wk.
# Cases: body mean 8.6 d unchanged: the Butembo/Katwa/Musienene strike is no
# longer reported by INSP (no end found in the press) and NU lab is running, but
# the Isiro ETC went on full strike 21 Nov, Djugu fighting withdrew WHO teams
# (24 Nov), Ituri suspects not investigated (~40/day 20-22 Nov), NK partial alerts.
# Deaths: body mean 3.5 -> 3.5 d unchanged (EDS swab failures persist).
COHORT_WEEKLY_GROWTH = 0.027
LATE = {
    "cases":  dict(mean_days=8.6, mean_logsd=0.20, cv=0.65, tail_beta=(2, 20), tail_mean_days=24.0),
    "deaths": dict(mean_days=3.5, mean_logsd=0.25, cv=0.90, tail_beta=(2, 22), tail_mean_days=18.0),
}

# Underreporting: derive underreporting_rate and _factor from the ROUNDED (3 dp)
# reporting-rate quantiles.
TRANSFORM_FROM_ROUNDED = True
