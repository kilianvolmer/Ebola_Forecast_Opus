"""Named, documented parameters for the 2026-09-30 BDBV forecast run.

Every judgment call is a named constant here; forecast_model.py turns them into
the five CSVs.  Rationale and sources: reasoning/2026-09-30_all-forecast-full.md.

Data: INSP DRC daily SitReps N-0122..N-0136 (13-27 Sep 2026), parsed into
reasoning/data/insp_daily.csv.  N-0137 (28 Sep) not published at the cutoff.
"""
from datetime import date

SEED = 20260930
N_SIMS = 40000
SUFFIX = ""

FORECAST_DATE = date(2026, 9, 30)
ANCHOR_DATE = date(2026, 9, 27)          # last INSP SitRep (N-0136), a Sunday = end of epi wk 39
CURRENT_WEEK_ENDING = date(2026, 9, 27)  # late-reporting cohort = 21-27 Sep
HORIZON_DATES = [date(2026, 10, 4), date(2026, 10, 11), date(2026, 10, 18), date(2026, 10, 25)]
COUNTRY = "DRC"
WEEK_ALIGNED_TO_ANCHOR = True            # anchor is a Sunday, so anchor-weeks = ISO epi weeks

# ------------------------------------------------------------------ anchor
ANCHOR = {"cases": 8116, "deaths": 3924}  # INSP N-0136, 27 Sep 2026 (confirmed; no probables reported)
BASE7 = {"cases": 383, "deaths": 192}      # epi week 39 (21-27 Sep), all 7 days primary-sourced
OBS_LAST_DAYS = {"cases": [40, 47, 70, 56, 43, 78, 49],
                 "deaths": [27, 20, 20, 34, 19, 49, 23]}
# Weekly series (INSP, fully sourced): wk36 586/276, wk37 572/284, wk38 475/222, wk39 383/192.
# Weekly log-steps: cases -0.024, -0.186, -0.215; deaths +0.029, -0.246, -0.145.
G_NOW = {"cases": -0.20, "deaths": -0.19}  # current weekly log growth (mean of last two steps)
CURRENT_REGIME = "decline"                  # two consecutive ~-18% weeks, positivity 18.0% -> 13.8%

# ------------------------------------------------------------------ numbers
# LEVEL = expected daily reported cases on the anchor day.  Week-39 mean is 54.7/day,
# centred 3.5 days before the anchor; at the observed -0.20/wk that would put the
# anchor-day level at ~49.5.  Adopt half of that adjustment (DAMPING JUDGMENT: INSP
# itself writes on 27 Sep "sans preuve suffisante d'un ralentissement", Mandima is a
# new hotspot 12 -> 61 cases/wk, contact follow-up fell ~87% -> ~76%).
LEVEL_MEDIAN = 54.7 * 2.718281828 ** (-0.5 * 0.10)   # = 52.0 / day
LEVEL_SD = 0.07
# Growth: the trend is assumed to persist only PARTIALLY.  Mean starting log-growth
# -0.11/wk (about half the observed -0.20), reverting toward zero at 0.80/wk.
# Reasons for damping: the series has reverted before (wk34-35 dips, wk36 rebound),
# the last three runs' +1 forecasts overshot and undershot in turn, the decline rests
# on Nord-Kivu + Ituri both falling but Mandima rising.  Reasons it is still negative:
# positivity fell 18.0% -> 13.8% on HIGHER sample volume (2,642 -> 2,777), isolation
# census fell ~905 -> ~800, Nord-Kivu bed occupancy 95% -> 63% after new capacity.
R0_MEAN = -0.11
# R0_SD widened from a first-pass 0.12 to 0.16: the empirical +1 realised/forecast
# log-sd over nine resolved runs is ~0.20, and 0.12 gave a +1 90% band of only
# x0.79-1.26 around the median.
R0_SD = 0.16        # sd of the starting weekly log growth across paths
R_REVERSION = 0.80  # AR(1) coefficient on weekly log growth
R_WEEK_SD = 0.10    # weekly innovation sd; empirical log-step sd over 8 wks ~0.12
# Day-of-week (Mon..Sun): Sunday ran ~0.88x the weekly mean over wks 37-39; other
# days are too noisy to profile (Mondays 87 then 40).  Deaths: flat.
DOW_CASES = {0: 1.02, 1: 1.02, 2: 1.02, 3: 1.02, 4: 1.02, 5: 1.02, 6: 0.88}
DOW_DEATHS = {i: 1.0 for i in range(7)}
# Daily over-dispersion (NegBin k): week-39 daily cases mean 54.7, sd 14.0 -> k~21;
# deaths mean 27.4, sd 10.6 -> k~9.
NB_K_CASES = 20
NB_K_DEATHS = 9
# Backlog / reconciliation dumps (cf. 22 Jul WHO reconciliation, DON617 "reconciliation
# of previously unreported data").  None observed since mid-Aug; zero silent revisions
# on 15 straight days.  5% per week, up to 30% of a week's cases.
P_BACKLOG = 0.05
BACKLOG_FRAC = 0.30
BACKLOG_DEATH_SHARE = 0.40
# Deaths: expected daily deaths = RHO x expected cases DEATH_LAG days earlier.
# ~32% of new cases are post-mortem (community) confirmations, counted the same day,
# the rest die ~5-8 days after confirmation -> short effective lag of 3 days.
# Same-week deaths/cases: wk36 0.471, wk37 0.497, wk38 0.467, wk39 0.501; mean 0.484.
DEATH_LAG = 3
RHO_MEDIAN = 0.48
RHO_SD = 0.07
RHO_WEEK_SD = 0.05

# ------------------------------------------------------------ turning points
# Net log change of the 7-day reported count at horizon k vs week 39 (383 / 192).
# |L| <= 0.10 (about +/-10%) = plateau; above = reacceleration; below = continued
# decline; below G_NOW*k - 0.25 = a new, markedly steeper collapse (peak_decline).
TP_PLATEAU_BAND = 0.10
TP_STEEP_EXTRA = 0.25

# ----------------------------------------------------------------- spillover
# Weekly hazard of >=1 confirmed BDBV case reported in the neighbour at the week-39
# DRC incidence (383/wk), scaled on each path by (DRC 7-day count / 383)^elasticity.
# Calibration: in this outbreak Uganda received 15 imported cases in May-Jul, all at
# the start; no confirmed case in any neighbour since mid-July (~11 weeks) while DRC
# ran 400-640 cases/wk.  An 11-week zero across nine countries bounds the pooled
# weekly hazard at roughly <=0.1 (95% upper), point estimate far lower.
# p_local_given_import: Uganda sustained 5 local cases after 15 imports in 2026;
# Kasese 2019 produced none.  local_lag_weight: share of local-transmission hazard
# that must come from imports seeded one week earlier (a generation ~ 1-2 weeks).
SPILL_COMMON_SD = 0.6   # shared frailty (regional surveillance/travel shock) - dependence
SPILL = {
    "Uganda":                   dict(weekly_hazard=0.020, sd=0.7, elasticity=1.0, p_local_given_import=0.45, local_lag_weight=0.7),
    "South Sudan":              dict(weekly_hazard=0.011, sd=0.7, elasticity=0.6, p_local_given_import=0.45, local_lag_weight=0.7),
    "Central African Republic": dict(weekly_hazard=0.008, sd=0.7, elasticity=0.6, p_local_given_import=0.45, local_lag_weight=0.7),
    "Rwanda":                   dict(weekly_hazard=0.009, sd=0.7, elasticity=1.0, p_local_given_import=0.30, local_lag_weight=0.7),
    "Republic of the Congo":    dict(weekly_hazard=0.006, sd=0.8, elasticity=0.5, p_local_given_import=0.40, local_lag_weight=0.7),
    "Burundi":                  dict(weekly_hazard=0.006, sd=0.7, elasticity=0.8, p_local_given_import=0.35, local_lag_weight=0.7),
    "Tanzania":                 dict(weekly_hazard=0.003, sd=0.8, elasticity=0.8, p_local_given_import=0.30, local_lag_weight=0.7),
    "Zambia":                   dict(weekly_hazard=0.002, sd=0.8, elasticity=0.5, p_local_given_import=0.30, local_lag_weight=0.7),
    "Angola":                   dict(weekly_hazard=0.002, sd=0.8, elasticity=0.5, p_local_given_import=0.30, local_lag_weight=0.7),
}

# ------------------------------------------------------------ underreporting
# Each signal is an independent-ish estimate of the reporting rate (ever reported
# as confirmed / true) with a logit-scale sd expressing its reliability.  Pooled by
# precision in logit space, then widened by a structural sd for shared biases.
REPORTING_SIGNALS = {
    "cases": [
        # CFR consistency: observed 48.3% vs true BDBV CFR ~30-35% (HCW 28.1%, in-facility
        # 28-35%, historical 30-50%); with deaths at ~0.65 this implies cases ~0.65*0.32/0.483
        dict(name="cfr_consistency", rate=0.43, logit_sd=0.45),
        # MMWR 75(35): 72% of validated alerts tested; 15-20% of cases from known contacts;
        # 10.6 contacts/case vs >=20 target -> most chains unobserved
        dict(name="surveillance_process", rate=0.40, logit_sd=0.55),
        # epiforecasts joint-model ascertainment (build results-2005, cut 16 Sep): ~0.55
        # (90% 0.37-0.74) - known to over-predict cases; down-weighted
        dict(name="model_posterior", rate=0.55, logit_sd=0.60),
        # community-death share: 32% of week-39 new cases are corpse swabs, i.e. found only
        # after death; mild/survived cases in the same chains are largely missed
        dict(name="post_mortem_share", rate=0.40, logit_sd=0.60),
    ],
    "deaths": [
        # Ituri: 9-25 failed swabs/day and ~19 unswabbed bodies/day reported (N-0133..N-0136)
        # vs ~18 community positive deaths/day nationally; swab coverage ~80-90% of alerts;
        # plus deaths never alerted at all (insecure zones, family refusals)
        dict(name="swab_coverage", rate=0.63, logit_sd=0.45),
        # epiforecasts death_ascertainment ~0.88 (0.78-0.95); likely optimistic
        dict(name="model_posterior", rate=0.85, logit_sd=0.70),
        # CFR consistency (true CFR ~31% at case rate ~0.43 needs deaths ~0.64)
        dict(name="cfr_consistency", rate=0.64, logit_sd=0.50),
    ],
}
REPORTING_STRUCT_SD = {"cases": 0.30, "deaths": 0.35}

# ------------------------------------------------------------ late reporting
# Cohort: onsets (cases) / deaths (deaths) in 21-27 Sep that will EVENTUALLY be
# reported as confirmed.  Delay = onset -> INSP report date (report date = date of
# confirmation; publication lag of ~2 days is NOT delay, the SitRep is dated to the
# confirmation day).  Mixture: gamma body + long tail (dragged backlog).
# Cases: onset -> confirmation mean ~7.2 d (epiforecasts results-2005: onset->report
# ~2.3 d + report->lab ~4.85 d); 7-day share ~0.56.  Body mean 6.8 d, cv 0.65.
# Deaths: date of death -> confirmed-death report.  ETU deaths of confirmed cases
# are reported the same day; community deaths are swabbed within ~1-2 days and
# resulted in 1-2 days; failed swabs / "reports de la veille" add a tail.
COHORT_WEEKLY_GROWTH = -0.20
LATE = {
    "cases":  dict(mean_days=6.8, mean_logsd=0.20, cv=0.65, tail_beta=(2, 28), tail_mean_days=24.0),
    "deaths": dict(mean_days=2.6, mean_logsd=0.25, cv=0.90, tail_beta=(2, 22), tail_mean_days=18.0),
}
