"""Named, documented parameters for the 2026-10-28 BDBV forecast run.

Every judgment call is a named constant here; forecast_model.py turns them into
the five CSVs.  Rationale and sources: reasoning/2026-10-28_all-forecast-full.md.

Data: INSP DRC daily SitReps N-0122..N-0164 (13 Sep - 25 Oct 2026), parsed into
reasoning/data/insp_daily.csv / insp_provinces.csv.  N-0164 (25 Oct, uploaded
2026-10-27 08:09 UTC) is the latest PDF on insp.cd at the cutoff (26/27 Oct 404).
Week 43 (19-25 Oct) is internally consistent (cumulative deltas = 24 h counts,
provinces sum to totals) except one silent revision on 21 Oct (Nord-Kivu, Beni
HZ -10 cases / -1 death), so the week-43 net increase is 508 cases (24 h counts
sum to 518) and 285 deaths (286 stated).
"""
from datetime import date

SEED = 20261028
N_SIMS = 40000
SUFFIX = ""

FORECAST_DATE = date(2026, 10, 28)
ANCHOR_DATE = date(2026, 10, 25)          # INSP N-0164; Sunday = end of epi wk 43
# Late-reporting cohort = epi week 43 (19-25 Oct).  Horizon weeks end 1/8/15/22 Nov.
CURRENT_WEEK_ENDING = date(2026, 10, 25)
# Horizon grid = the Sundays closing epi weeks 44-47 (same grid as earlier runs:
# forecast_date + 4 d, then weekly).  +1 bridges 7 days (26 Oct - 1 Nov).
HORIZON_DATES = [date(2026, 11, 1), date(2026, 11, 8), date(2026, 11, 15), date(2026, 11, 22)]
COUNTRY = "DRC"
# Anchor is a Sunday, so anchor-aligned weeks = epi weeks.
WEEK_ALIGNED_TO_ANCHOR = True

# ------------------------------------------------------------------ anchor
ANCHOR = {"cases": 10060, "deaths": 4887}  # INSP N-0164, 25 Oct 2026 (confirmed only)
# Epi week 43 (19-25 Oct) daily NET increases of the cumulative series
# (N-0158..N-0164; 21 Oct stated 71 cases / 41 deaths, net 61 / 40 after the
# silent Beni revision):
OBS_LAST_DAYS = {"cases": [85, 67, 61, 51, 60, 88, 96],
                 "deaths": [44, 41, 40, 30, 46, 38, 46]}
# Net 7-day increase of the cumulative series = base for the turning-point regimes.
BASE7 = {"cases": 508, "deaths": 285}
PREV7 = {"cases": 486, "deaths": 221}  # epi week 42
# Epi weeks: wk30-37 plateau 567,540,579,640,563,516,586,572; wk38 475, wk39 383,
# wk40 487, wk41 463, wk42 486, wk43 508.  Deaths wk37-43: 284, 222, 192, 224, 233,
# 221, 285.  Latest weekly log change: cases log(508/486) = +0.044, deaths
# log(285/221) = +0.254.
G_NOW = {"cases": 0.044, "deaths": 0.254}
# Current regime: PLATEAU for both metrics.  Cases: six weeks in 383-508 (mean 467),
# latest step +0.04, inside the +-0.10 band.  Deaths: the +0.25 jump in wk43 is one
# week after five weeks in 192-233; it is driven by community deaths (184 of 286,
# vs 135 of 221) while CTE deaths were ~flat (102 vs 86), and by the Ituri/NK burial
# backlog (44-57 NK burials carried over each day), i.e. partly a swab/burial
# catch-up rather than a change in transmission.  One week does not establish a
# growth regime, so deaths are also read as a plateau whose latest week is an upper
# excursion; the jump itself is classified as reacceleration in the scoring of
# last week's forecast.
CURRENT_REGIME = "plateau"

# ------------------------------------------------------------------ numbers
# LEVEL = expected daily reported cases (weekly mean, before day-of-week factors)
# at the anchor: blend of wk43 (508) and wk42 (486), as last run.
BACKLOG_ADJ_25OCT = 0   # 24+25 Oct (88, 96) follow 51, 60: not a dump (NK positivity
                        # rose 7% -> 31% with it; Tshopo's 6 on 25 Oct after a no-data
                        # day is a ~5-case catch-up, within noise)
LEVEL_W_LAST = 0.7      # weight on epi week 43; 0.3 on epi week 42
# Mean weekly log growth.  Up: NK +30% (225 vs 173 cases; Beni +97, Mabalako +25,
# Oicha +22, Mutwanga +20), positivity 9.4% -> 20.1% over 22-25 Oct, last three
# days 60, 88, 96 (mean 81 vs weekly 72.6), NK Ervebo stock for HCWs exhausted
# 20 Oct, NK suspect beds 97.9% full with 107-177 patients outside CTE, attacks
# (Bafwasende nurse killed, Buta road, Musienene).  Down: Ituri -5% (251 vs 265),
# HU 21 vs 32, Tshopo 10 vs 14, TUMAINI ring trial launched in Bunia 23 Oct,
# national contact follow-up 84-89% on 21-24 Oct (vs 77-80%).  Reporting risk:
# Beni-Butembo-Lubero health-worker strike announced from ~29 Oct, Bafwasende
# stopped transmitting, Ituri did not transmit alerts/contacts on 25 Oct -> these
# depress REPORTED counts in the +1/+2 weeks and are carried by wider growth and
# backlog terms, not the mean.  Net: R0_MEAN +0.03 (small upward tilt from NK).
R0_MEAN = 0.03
LEVEL_MEDIAN = ((LEVEL_W_LAST * (508 - BACKLOG_ADJ_25OCT) + (1 - LEVEL_W_LAST) * 486) / 7.0
                * 2.718281828 ** (0.5 * R0_MEAN))  # = 501.4 / 7 * e^0.015 = 72.7/day
LEVEL_SD = 0.07
# R0_SD 0.17 (unchanged): the 2026-10-21 +1 case forecast (median 483) landed at
# 508 (~0.62 quantile); the 2026-10-14 +2 at ~0.66.  Week-to-week innovation
# 0.11 -> 0.12 for the strike / transmission-gap reporting risk.
R0_SD = 0.17
R_REVERSION = 0.80
R_WEEK_SD = 0.12
# Day-of-week: the last three Sundays were HIGH (88, 97, 96 vs weekly means 66,
# 69, 73), the four before low -> Sunday factor 0.95 -> 1.05 (weak evidence; only
# affects intra-week shape, all horizon windows are whole epi weeks).
DOW_CASES = {0: 0.9917, 1: 0.9917, 2: 0.9917, 3: 0.9917, 4: 0.9917, 5: 0.9917, 6: 1.05}
DOW_DEATHS = {i: 1.0 for i in range(7)}
# Daily over-dispersion: wk43 cases mean 72.6 sd 16.6 -> NB k ~26; wk42 k ~16 -> 18
# (unchanged).  Deaths wk43 mean 40.7 sd 5.8 -> k 12 (unchanged).
NB_K_CASES = 18
NB_K_DEATHS = 12
# Backlog dumps: Ituri non-transmission 25 Oct, Bafwasende silent, NK alert backlog
# (626 unverified 23 Oct) and the strike -> catch-up risk P_BACKLOG 0.08 -> 0.10.
P_BACKLOG = 0.10
BACKLOG_FRAC = 0.30
BACKLOG_DEATH_SHARE = 0.40
# Deaths: wk43 same-week ratio 285/508 = 0.561 (wk36-42: 0.471, 0.497, 0.467,
# 0.501, 0.460, 0.503, 0.455); lagged deaths(19-25) / cases(16-22) = 285/468 =
# 0.609.  The 2026-10-21 run's RHO 0.470 put wk43 deaths (285) at the ~0.92
# quantile.  The excess is community deaths (burial/swab catch-up) and may partly
# revert, but NK burial backlogs persist -> RHO_MEDIAN 0.470 -> 0.510 (between the
# 8-week mean 0.489 and the latest 0.56), RHO_SD 0.07 -> 0.08.
DEATH_LAG = 3
RHO_MEDIAN = 0.510
RHO_SD = 0.08
RHO_WEEK_SD = 0.05

# ------------------------------------------------------------ turning points
# Net log change L of the 7-day reported count ending at horizon k vs the 7 days
# ending at the anchor (epi week 43: 508 / 285).  Regime "plateau": |L| <= 0.10
# continued plateau; L > 0.10 reacceleration; L < -0.10 peak_decline (net decline).
TP_PLATEAU_BAND = 0.10
TP_STEEP_EXTRA = 0.25   # only used for growth/decline regimes; kept for reference

# ----------------------------------------------------------------- spillover
# Weekly hazard at the anchor-week DRC incidence (508/wk), scaled on each path by
# (DRC 7-day count / 508)^elasticity.  Calibration: Uganda 15 imported + 5 local
# in May-Jul; no confirmed case in any of the 9 neighbours since mid-July (~15
# weeks) while DRC ran 380-640 cases/wk.  Kenya (9 cases / 2 deaths, last case
# 20 Oct) and Nigeria (1 imported, evacuated to Geneva 26 Oct) are NOT in the
# neighbour set; they enter only as evidence on the export corridor.
SPILL_COMMON_SD = 0.6
SPILL = {
    "Uganda":                   dict(weekly_hazard=0.037, sd=0.7, elasticity=1.0, p_local_given_import=0.45, local_lag_weight=0.7),
    "South Sudan":              dict(weekly_hazard=0.010, sd=0.7, elasticity=0.6, p_local_given_import=0.45, local_lag_weight=0.7),
    "Central African Republic": dict(weekly_hazard=0.014, sd=0.7, elasticity=0.6, p_local_given_import=0.45, local_lag_weight=0.7),
    "Rwanda":                   dict(weekly_hazard=0.012, sd=0.7, elasticity=1.0, p_local_given_import=0.30, local_lag_weight=0.7),
    "Republic of the Congo":    dict(weekly_hazard=0.007, sd=0.8, elasticity=0.5, p_local_given_import=0.40, local_lag_weight=0.7),
    "Burundi":                  dict(weekly_hazard=0.009, sd=0.7, elasticity=0.8, p_local_given_import=0.35, local_lag_weight=0.7),
    "Tanzania":                 dict(weekly_hazard=0.004, sd=0.8, elasticity=0.8, p_local_given_import=0.30, local_lag_weight=0.7),
    "Zambia":                   dict(weekly_hazard=0.002, sd=0.8, elasticity=0.5, p_local_given_import=0.30, local_lag_weight=0.7),
    "Angola":                   dict(weekly_hazard=0.002, sd=0.8, elasticity=0.5, p_local_given_import=0.30, local_lag_weight=0.7),
}
# Changes vs 2026-10-21 (justified in the reasoning file, Section 4.3):
# * Uganda 0.034 -> 0.037: up for NK (the Uganda-facing province) +30%, Beni +97,
#   Mutwanga +20 and a positive child's body (from Mutwanga) found on a bus at the
#   Kasindi checkpoint on the Uganda axis (22 Oct, N-0161) (-> ~0.040); partly
#   offset by Uganda's 21-day quarantine of DRC returnees and ban on non-essential
#   travel from DRC (25 Oct, secondary W8), which cuts flow but raises detection.
# * Burundi 0.007 -> 0.009: unswabbed bodies repatriated from Burundi arrived at
#   Kavimvira PoE (Uvira) 20-21 Oct -> deaths of DRC travellers in Burundi untested.
# * Rwanda 0.011 -> 0.012: NK growth (mostly Beni/Butembo axis, far from Goma).
# * CAR 0.013 -> 0.014: Nord-Ubangi 3rd case; both earlier cases escaped isolation.
# * South Sudan 0.011 -> 0.010: Haut-Uele 21 cases vs 32.
# * Others unchanged.
# One-off exposure: the Kenyan index case's symptomatic transit through Uganda
# (1-3 Oct).  Prior p = 0.020 with remaining cdf 0.61 by 25 Oct.  Uganda reported no
# case and its 60 contacts of the Kenyan case completed 21-day follow-up on 25 Oct
# -> p_post = 0.020*(1-0.61)/(1-0.020*0.61) = 0.008, and with follow-up complete
# most of the residual is removed: KENYA_TRANSIT_RESIDUAL = 0.003 (an infection
# outside the listed contacts), confirmed by +1 (cdf 1.0).
KENYA_TRANSIT_RESIDUAL = 0.003
# New one-off exposure: the Nigerian case (onset 7 Oct) was, per Swiss authorities,
# infected in Uganda; Uganda's minister says relatives from West Nile who had been
# in DRC visited her in Kampala; her virus is "closely related" to the Kenyan index
# case and both passed Entebbe on 3 Oct (secondary W5, W8).  No Ugandan contact is
# reported tested.  An undetected Ugandan source (relatives) or onward chain could
# still be confirmed.  It is ~3 weeks since her infection, so an onward chain would
# be in its 2nd generation now; detection is likely to be retrospective (a
# relative tested, or a sequel case).  P(>=1 confirmed in-country case from this
# exposure) = 0.05, confirmed by +1..+4 with cdf 0.35/0.65/0.85/1.00.
UGANDA_KAMPALA_CHAIN_P = 0.05
SPILL_EXTRA_EVENTS = {
    "Uganda": dict(p=KENYA_TRANSIT_RESIDUAL + UGANDA_KAMPALA_CHAIN_P,
                   cdf=[0.35, 0.65, 0.85, 1.00]),
}

# ------------------------------------------------------------ underreporting
REPORTING_SIGNALS = {
    "cases": [
        # CFR consistency: observed cumulative CFR 48.6% (4,887/10,060) vs true BDBV CFR
        # ~30-35%; with deaths ascertained ~0.66 -> ~0.66*0.32/0.486 = 0.43
        dict(name="cfr_consistency", rate=0.43, logit_sd=0.45),
        # Surveillance process: national follow-up 78-89% but list sizes erratic (NK
        # 19,410 -> 11,203 -> 17,828), Kayna 0/330, Manguredjipa 0/71, Bunia 38.8%;
        # NK 626 alerts unverified (23 Oct), 100 suspects not investigated (25 Oct);
        # ~9 confirmed cases at large in Tshopo, 5 on the HU Bolebole axis; AP (27 Oct):
        # ~80% of recorded cases come from outside monitored contacts; WHO SitRep 23:
        # 48.0% of suspects isolated within 24 h; Nia-Nia response strike from
        # 22-23 Oct -> 0.36 -> 0.34
        dict(name="surveillance_process", rate=0.34, logit_sd=0.55),
        # Officials: confirmed cases "about a third" (AP, 13 Oct); IHR EC "3-4x";
        # ECDC 27 Oct: outbreak "probably larger than reported" -> 0.32
        dict(name="official_statement", rate=0.32, logit_sd=0.65),
        # epiforecasts BVDOutbreakSize reporting fraction (stale; data to 27 Sep)
        dict(name="model_posterior", rate=0.53, logit_sd=0.65),
        # post-mortem share of new cases: community deaths / new cases 35.5% wk43
        # (184/518), 28% wk42, 32% wk41 -> 0.41 -> 0.39
        dict(name="post_mortem_share", rate=0.39, logit_sd=0.60),
    ],
    "deaths": [
        # Ituri EDS 59-74% realised, 18-20 bodies unswabbed daily (up to 28.6%); NK
        # 44-57 burials carried over each day; Bas-Uele no safe burials all week;
        # families took bodies in Tshopo/HU; bodies repatriated from Burundi and
        # Kinshasa unswabbed at Kavimvira -> 0.60 -> 0.58
        dict(name="swab_coverage", rate=0.58, logit_sd=0.45),
        dict(name="model_posterior", rate=0.85, logit_sd=0.70),
        dict(name="cfr_consistency", rate=0.64, logit_sd=0.50),
    ],
}
REPORTING_STRUCT_SD = {"cases": 0.30, "deaths": 0.35}

# ------------------------------------------------------------ late reporting
# Cohort: onsets / deaths 19-25 Oct (epi week 43) that will EVENTUALLY be reported.
# Within-week incidence weighting: +0.044/wk (cases rose into the week end).
# Cases: body mean 7.5 -> 7.8 d: Ituri did not transmit alerts/contacts on 25 Oct,
# Bafwasende stopped transmitting after a nurse was killed, NK 626 alerts
# unverified (23 Oct) and 100 suspects not investigated (25 Oct), NK suspect beds
# 97.9% full, upload lag 1.5-3 d, Beni-Butembo-Lubero strike from ~29 Oct (would
# slow sampling of the cohort's late reports).  Tail Beta(2,22) -> Beta(2,20).
# Deaths: body mean 2.9 -> 3.1 d: NK 44-57 burials carried over daily, Ituri/NK
# burial sections missing on 25 Oct.  Tail unchanged.
COHORT_WEEKLY_GROWTH = 0.044
LATE = {
    "cases":  dict(mean_days=7.8, mean_logsd=0.20, cv=0.65, tail_beta=(2, 20), tail_mean_days=24.0),
    "deaths": dict(mean_days=3.1, mean_logsd=0.25, cv=0.90, tail_beta=(2, 22), tail_mean_days=18.0),
}
