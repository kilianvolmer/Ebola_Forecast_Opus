# BDBV DRC forecast: forecast_date 2026-10-28 (all five deliverables)

## Run frame

**Information cutoff:** 2026-10-28.

**Anchor:** **2026-10-25** (Sunday, end of epi week 43): **10,060 confirmed cases and 4,887 confirmed deaths**.
- Source: INSP SitRep N-0164, read directly from the PDF (uploaded 2026-10-27 08:09 UTC).
- ECDC (27 Oct 16:30), US CDC (27 Oct) and actualite.cd (27 Oct) give identical figures.
- The 26 and 27 Oct SitReps returned 404 on insp.cd at the cutoff.

**Horizon dates** follow the usual Sunday grid.

| Horizon | Date | Days from anchor |
|---|---|---|
| +1 | 2026-11-01 | 7 |
| +2 | 2026-11-08 | 14 |
| +3 | 2026-11-15 | 21 |
| +4 | 2026-11-22 | 28 |

**Late-reporting cohort:** `current_week_ending` is 2026-10-25.
- The cohort is onsets or deaths from 19 to 25 Oct.
- The horizon weeks end on 1, 8, 15 and 22 Nov.

**Country:** `DRC`.

**Neighbour set:** 9 countries, unchanged from previous runs, plus `ANY_NEIGHBOUR`.
- Uganda, South Sudan, Central African Republic (CAR), Rwanda, Republic of the Congo, Burundi, Tanzania, Zambia and Angola.
- Kenya (9 cases) and Nigeria (1 case) are not in the set. They enter only as evidence on the export corridor through Uganda.

**Output files:**

| Deliverable | File | Rows |
|---|---|---|
| Numbers | `forecasts/all/numbers/2026-10-28_full.csv` | 16 |
| Turning points | `forecasts/all/turning_points/2026-10-28_full.csv` | 40 |
| Spillover | `forecasts/all/spread/2026-10-28_full.csv` | 80 |
| Underreporting | `forecasts/all/underreporting/2026-10-28_full.csv` | 6 |
| Late reporting | `forecasts/all/future_underreporting/2026-10-28_full.csv` | 18 |

**Code** is in `reasoning/code/`:
- `forecast_model.py` is the model and the CSV writer. It is unchanged since the 2026-10-07 run.
- `params_2026_10_28.py` holds every judgment call as a named, commented constant.
- `validate.py` is the self-check.
- `run_output_2026-10-28.txt` and `validate_output_2026-10-28.txt` are the captured outputs.

Reproduce with:
```sh
python3 reasoning/code/forecast_model.py 2026-10-28 && python3 reasoning/code/validate.py 2026-10-28
```
The run needs numpy and scipy. The seed is fixed at 20261028, so the run is deterministic.

**Data** is in `reasoning/data/`:
- `insp_daily.csv` and `insp_provinces.csv` now run to 25 Oct (N-0158 to N-0164 added).
- `insp_notes.md` has a new section for N-0158 to N-0164.
- `secondary_evidence.md` has a new section, "Update collected 2026-10-28 (published 21–28 Oct)", with items W0 to W12.

---

## 1. Sources (URL, publication date, data date)

### Primary series: INSP DRC daily SitReps "MVE BDB"

Upload times come from `https://insp.cd/wp-json/wp/v2/media` (`date_gmt`).

| Data date | SitRep | URL | Uploaded (UTC) |
|---|---|---|---|
| ≤18 Oct | ≤N-0157 | see `reasoning/2026-10-21_all-forecast-full.md` §1 | |
| 19 Oct | N-0158 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_158_19_10_2026.pdf | 2026-10-21 05:05 |
| 20 Oct | N-0159 | https://insp.cd/wp-content/uploads/2026/10/SITREP_MVEBDB_159_20_10_2026.pdf | 2026-10-21 21:06 |
| 21 Oct | N-0160 | https://insp.cd/wp-content/uploads/2026/10/SITREP_MVEBDB_160_21_10_2026.pdf | 2026-10-24 08:30 |
| 22 Oct | N-0161 | https://insp.cd/wp-content/uploads/2026/10/SITREP_MVEBDB_161_22_10_2026.pdf | 2026-10-24 10:55 |
| 23 Oct | N-0162 (file named "163") | https://insp.cd/wp-content/uploads/2026/10/SITREP_MVEBDB_163_23_10_2026.pdf | 2026-10-25 10:11 |
| 24 Oct | N-0163 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_163_24_10_2026.pdf | 2026-10-26 06:34 |
| 25 Oct | N-0164 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_164_25_10_2026.pdf | 2026-10-27 08:09 |

- The 23 Oct file carries the number 163 in its name, but the document inside is N°162.
- N-0160 was also uploaded as a byte-identical `..._160_21_10_2026-1.pdf`.
- An SE41 weekly profile was uploaded on 24 Oct; it only repeats older figures. There is no SE43 profile.

### Secondary sources (details and quotes in `secondary_evidence.md`, update of 2026-10-28)

| Item | Source | URL | Published | Used for |
|---|---|---|---|---|
| W1 | WHO AFRO external SitRep 23 (data to 19 Oct) | https://iris.who.int/bitstreams/b1d5141b-f884-4fef-ac8a-151afe71259d/download | 21 Oct | Trend ("modest upward trend … renewed intensification"); 301 health-worker cases; 48.0% isolated <24 h; community deaths 61.1%; contacts 79.0%; neighbours re-ranked Priority 1B |
| W2 | WHO DON622 | https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON622 | 23 Oct | 9,704 / 4,687 at 20 Oct (matches INSP); "sustained, high-level transmission"; 307 of 482 deaths since 8 Oct in the community |
| W3 | ECDC live page | https://www.ecdc.europa.eu/en/ebola-outbreak-democratic-republic-congo-and-uganda (and https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-10-27) | 27 Oct | 10,060 / 4,887 at 25 Oct; "probably larger than reported" |
| W3 | UKHSA outbreaks under monitoring wk 42 | https://www.gov.uk/government/publications/outbreaks-under-monitoring-in-2026/outbreaks-under-monitoring-week-42-week-ending-16-october-2026 | 22 Oct | Cross-check (9,552 / 4,602) |
| W4 | US CDC situation summary | https://www.cdc.gov/ebola/situation-summary/index.html | 27 Oct | DRC 10,060 / 4,887 as of 25 Oct |
| W5 | Africa CDC ministers' meeting; Kaseya interview | https://africacdc.org/news-item/africa-cdc-convenes-african-ministers-of-health-as-ebola-outbreak-spreads-across-three-regions/ (21 Oct); https://www.myjoyonline.com/ebola-scientists-to-probe-nigeria-case-origin-africa-cdc-says/ (27 Oct) | 21–27 Oct | Nigeria origin unknowns |
| W5 | AP / Al Jazeera | https://www.aljazeera.com/news/2026/10/27/ebola-cases-in-dr-congo-surpass-10000-in-fastest-growing-outbreak | 27 Oct | "About 80% of recorded cases are still coming from outside of monitored contacts"; 10,060 / 4,887 |
| W0 | actualite.cd | https://actualite.cd/2026/10/27/rdc-lepidemie-debola-depasse-les-10-000-cas-confirmes-pres-de-4-900-morts | 27 Oct | Anchor cross-check |
| W6 | MediaCongo (Nord-Kivu provincial figures) | https://www.mediacongo.net/article-actualite-168750_nord_kivu_1_424_deces_lies_a_ebola_le_centre_de_traitement_de_beni_deborde.html | 27 Oct | NK 2,423 cases / 1,424 deaths vs INSP 2,309 / 1,293; Beni CTE (20 beds) holding 40 |
| W6 | Radio Okapi / Radio Moto / actualite.cd (Nia-Nia strike) | https://www.radiookapi.net/2026/10/24/actualite/sante/les-prestataires-de-la-riposte-contre-ebola-en-greve-nia-nia-pour ; https://www.radiomoto.net/2026/10/22/ituri-sans-prime-depuis-aout-les-agents-de-la-riposte-contre-ebola-decretent-une-greve-illimitee-a-nia-nia/ ; https://actualite.cd/2026/10/25/ebola-en-ituri-impayes-depuis-aout-les-agents-de-la-riposte-decretent-une-greve | 22–25 Oct | Response strike, surveillance gap |
| W6 | Nurse killed (AP via Gulf News; Nursing Times) | https://gulfnews.com/world/africa/attackers-kill-nurse-severely-injure-health-worker-responding-to-ebola-case-in-eastern-congo-1.500723456 ; https://nursingtimes.net/global-nursing/tributes-paid-to-nurse-killed-while-treating-ebola-patients-27-10-2026 | 25–27 Oct | Insecurity, Bafwasende silent |
| W6 | Nord-Ubangi escape | https://actualite.cd/2026/10/26/nord-ubangi-un-patient-confirme-debola-sevade-wapinda | 26 Oct | CAR-side risk |
| W6 | CEPI TUMAINI | https://cepi.net/first-participant-vaccinated-pivotal-phase-23-bundibugyo-vaccine-trial-drc | 23 Oct | Ring vaccination started in Bunia (no effect within +1/+2) |
| W7 | Kenya 2nd death (AP via News4Jax) | https://www.news4jax.com/health/2026/10/23/kenya-announces-2nd-ebola-death-a-close-relative-of-the-first-patient/ | 23 Oct | Kenya still 9 cases |
| W8 | Nigeria case evacuated; origin | https://theprint.in/world/swiss-woman-with-ebola-evacuated-from-nigeria-to-geneva/3082352/ (26 Oct); https://www.monitor.co.ug/uganda/news/national/new-details-emerge-on-swiss-diplomat-s-wife-in-nigeria-ebola-case-kampala-trip-5646226 (26 Oct); https://www.thisdaylive.com/2026/10/26/ncdc-two-ebola-suspects-test-negative-53-primary-contacts-identified/ (26 Oct) | 26 Oct | Probable infection in Kampala via relatives from West Nile; virus "closely related" to Kenya's index |
| W9 | Uganda 21-day quarantine / non-essential travel ban | https://www.aljazeera.com/news/2026/10/25/uganda-orders-21-day-ebola-quarantine-for-citizens-returning-from-dr-congo (25 Oct); https://www.dailymaverick.co.za/article/2026-10-26-uganda-imposes-21-day-quarantine-on-citizens-returning-from-congo/ (26 Oct) | 25–26 Oct | Uganda hazard |
| W10 | epiforecasts BVDOutbreakSize | https://epiforecasts.io/BVDOutbreakSize/stable/ | rebuilt 27 Oct, data still to 27 Sep | Model reporting fraction (stale) |

**Not accessible or not published by the cutoff:** INSP 26–27 Oct SitReps; WHO SitRep 24; ECDC weekly threats report week 43; UKHSA week 43; outcome of the 28 Oct ministers' meeting; Reuters/Forbes/CBC/ITV bodies (403/503); the Virological phylodynamic post (404; snippet only: R 0.86 (0.73–0.99) for 15 Jun–27 Sep, not used).

### Where sources disagree
- **National counts:** INSP, WHO DON622 (20 Oct), ECDC, CDC and the press agree to the digit on every matching date. INSP is used.
- **Nord-Kivu provincial vs INSP:** the provincial response gives 2,423 cases / 1,424 deaths at 25 Oct against INSP's 2,309 / 1,293 (+5% / +10%). The provincial figure probably includes probable cases/deaths or not-yet-validated results. INSP is the scored series, so it is used; the gap is read as a possible future catch-up (backlog probability raised, §4.1) and as an underreporting signal for deaths (§4.4).
- **Trend:** WHO now speaks of "a modest upward trend"; the counts (+4.5% cases, +29% deaths) agree in direction.

---

## 2. Collected data and anchor

All figures are confirmed only and come from INSP (daily table in `insp_notes.md`).

| Date | Cum cases | Cum deaths | New cases (net) | New deaths (community/CTE) | Positivity | Contacts % |
|---|---|---|---|---|---|---|
| 19 Oct | 9,637 | 4,646 | 85 | 44 (29/15) | 16.5% | 77.8 |
| 20 Oct | 9,704 | 4,687 | 67 | 41 (23/18) | 14.5% | 79.7 |
| 21 Oct | 9,765 | 4,727 | 61 (71 stated) | 40 net (41 stated, 23/18) | 12.3% | 84.8 |
| 22 Oct | 9,816 | 4,757 | 51 | 30 (12/18) | 9.4% | 89.1 |
| 23 Oct | 9,876 | 4,803 | 60 | 46 (31/15) | 13.3% | 88.4 |
| 24 Oct | 9,964 | 4,841 | 88 | 38 (26/12) | 17.2% | 87.1 |
| **25 Oct** | **10,060** | **4,887** | 96 | 46 (40/6) | 20.1% | 81.6 (Ituri missing) |

**Checks.** Every day except 21 Oct has cumulative change = 24 h count, and provinces sum to totals. On 21 Oct there is a silent revision in Beni (−10 cases, −1 death). Week 43 is therefore **508 net cases** (518 stated) and **285 net deaths** (286 stated; 184 community, 102 CTE).

**Weekly series (INSP):**

| Epi week | 38 | 39 | 40 | 41 | 42 | 43 |
|---|---|---|---|---|---|---|
| Cases | 475 | 383 | 487 | 463 | 486 | **508** |
| Deaths | 222 | 192 | 224 | 233 | 221 | **285** |
| Log step, cases | −0.19 | −0.22 | +0.24 | −0.05 | +0.048 | **+0.044** |
| Log step, deaths | −0.25 | −0.15 | +0.15 | +0.04 | −0.053 | **+0.254** |

- Positivity 14.6% (3,542 samples) vs 15.5%; U-shaped through the week: 16.5% → 9.4% (22 Oct) → 20.1% (25 Oct).
- Community deaths were 35.5% of new cases (28% in week 42).

**Provinces, week 43 vs week 42, cases / deaths:** Ituri 251/153 vs 265/118; **Nord-Kivu 225/117 vs 173/84 (+30%)**; Haut-Uélé 21/13 vs 32/15; Tshopo 10/2 vs 14/3; Nord-Ubangi 1/0 (3 cumulative). No new province or health zone (66/178).

**Health zones 18→25 Oct:** Beni +97 (35 on 25 Oct alone), Mandima +96, Bunia +54, Mabalako +25, Oicha +22, Mutwanga +20, Butembo +20, Rwampara +18, Katwa +17, Wamba +14.

**Reporting artefacts:** Ituri did not transmit alerts/contacts on 25 Oct; Tshopo and Bas-Uélé missing on 24 Oct; Bafwasende stopped transmitting after a nurse was killed; NK had 626 unverified alerts on 23 Oct and 100 uninvestigated suspects on 25 Oct; 12 Nord-Ubangi samples in transit. The end-of-week rise (88, 96) coincides with NK positivity climbing to 30.7% and NK clearing its alert backlog, so part of it may be catch-up; there is no sign of a single dump, so **no backlog adjustment** (`BACKLOG_ADJ_25OCT` = 0).

**Anchor:** 10,060 cases and 4,887 deaths on 25 Oct; cumulative CFR 48.6%.

---

## 3. Previous forecasts against observed

| Quantity | Run (horizon) | Median | 50% interval | 90% interval | Observed | Position |
|---|---|---|---|---|---|---|
| New cases, week 43 | 10-21 (+1) | 483 | 432–538 | 370–630 | **508** | between hi20 and hi30: ≈0.62 quantile |
| Cumulative cases, 25 Oct | 10-21 (+1) | 10,035 | 9,984–10,090 | 9,922–10,182 | **10,060** | ≈0.62 quantile |
| New deaths, week 43 | 10-21 (+1) | 225 | 200–252 | 169–295 | **285** | between hi80 and hi90: ≈0.92 quantile |
| Cumulative deaths, 25 Oct | 10-21 (+1) | 4,827 | 4,802–4,854 | 4,771–4,897 | **4,887** | ≈0.92 quantile |
| New cases, week 43 | 10-14 (+2) | 452 | | 285–716 | 508 | ≈0.66 quantile |
| New deaths, week 43 | 10-14 (+2) | 222 | | 146–335 | 285 | ≈0.82 quantile |
| Turning point, cases (+1) | 10-21 | continued 0.47, decline 0.28, reaccel 0.25 | | | L = log(508/486) = +0.044 → **continued plateau** | modal regime |
| Turning point, deaths (+1) | 10-21 | continued 0.45, decline 0.24, reaccel 0.31 | | | L = log(285/221) = +0.254 → **reacceleration** | 0.31 assigned |
| Spillover | 10-21 | ANY imported (+1) 0.094 | | | No neighbour case | consistent |

**Diagnosis.** Cases were well calibrated for the third week running (all inside the 50% interval). Deaths were under-forecast: the death-to-case ratio was 0.56 against the assumed 0.47, driven by community deaths (184 vs 135).

**Changes made in response:**
- `RHO_MEDIAN` 0.470 → **0.510**, `RHO_SD` 0.07 → 0.08 (§4.1).
- `R0_MEAN` 0 → **+0.03** (NK growth, WHO "modest upward trend").
- `R_WEEK_SD` 0.11 → 0.12 and `P_BACKLOG` 0.08 → 0.10 for strike and transmission gaps.
- Sunday factor 0.95 → 1.05 (last three Sundays high).

---

## 4. Methods

The model is `reasoning/code/forecast_model.py` (unchanged); the parameters are in `params_2026_10_28.py`.

### 4.1 Numbers: `simulate_numbers()`

40,000 paths of daily reported confirmed counts, 26 Oct to 22 Nov.

**Level.** `LEVEL_MEDIAN` = (0.7 × 508 + 0.3 × 486) / 7 × e^{0.5×0.03} = **72.7 cases a day** (509/week); lognormal sd 0.07.

**Growth.** r₀ ~ N(+0.03, 0.17); weekly r ← 0.80 r + N(0, 0.12).

Evidence for growth: Nord-Kivu +30% (Beni, Mabalako, Oicha, Mutwanga); positivity 9.4% → 20.1% over 22–25 Oct; last three days 60, 88, 96; NK Ervebo stock for health workers exhausted 20 Oct; NK suspect beds 97.9% full, 107–177 patients outside CTE; 301 health-worker infections (+32 in a week); attacks (Bafwasende nurse killed, Buta road, Musienene); WHO: "modest upward trend".

Evidence for decline: Ituri −5%; Haut-Uélé and Tshopo down; TUMAINI ring trial started in Bunia (23 Oct); contact follow-up 84–89% on 21–24 Oct.

Reporting risks (depress *reported* counts without changing transmission): the Nia-Nia response strike (from 22–23 Oct), a possible Beni–Butembo–Lubero strike from ~29 Oct, Bafwasende and Ituri transmission gaps. These widen the growth innovation and raise backlog risk; they do not shift the mean. Net: **+0.03 a week** (×1.03).

**Day of week, noise and backlog.** Sunday factor 1.05 (others 0.992); NB k = 18 (cases), 12 (deaths); backlog pulse probability 0.10 a week (size up to 30% of a week's cases; 40% of a pulse's size added as deaths on half of pulses).

**Deaths.** Expected deaths = ρ × expected cases 3 days earlier.
- Same-week ratio week 43: 285/508 = 0.561; weeks 36–42: 0.471, 0.497, 0.467, 0.501, 0.460, 0.503, 0.455 (8-week mean 0.489). Lagged ratio 285/468 = 0.609.
- The excess is community deaths (burial/swab backlog in Ituri and NK) and may partly revert, but the burial backlogs persist. **ρ median 0.510**, sd 0.08, random walk 0.05 a week.

**Results** (from `run_output_2026-10-28.txt`):

| Horizon | New cases: median [50%; 90%] | Cumulative cases: median [90%] | New deaths: median [50%; 90%] | Cumulative deaths: median [90%] |
|---|---|---|---|---|
| +1 (1 Nov) | 522 [469–582; 401–684] | 10,582 [10,461–10,744] | 261 [232–293; 196–344] | 5,148 [5,083–5,231] |
| +2 (8 Nov) | 536 [442–652; 334–859] | 11,122 [10,826–11,559] | 268 [226–319; 175–408] | 5,419 [5,281–5,607] |
| +3 (15 Nov) | 548 [409–737; 269–1,118] | 11,674 [11,117–12,640] | 275 [211–358; 144–519] | 5,697 [5,445–6,093] |
| +4 (22 Nov) | 555 [377–821; 215–1,451] | 12,236 [11,351–14,044] | 278 [195–401; 116–671] | 5,979 [5,578–6,733] |

**How intervals widen with horizon.** At +1 the 90% interval of new cases is ×0.77–×1.31 of the median (level uncertainty, one week of growth uncertainty, NB noise, backlog). By +4 it is ×0.39–×2.61 because the growth random walk compounds over four weeks and the lognormal makes it right-skewed. Cumulative intervals widen more slowly in relative terms because they sum increments along each path. Deaths are relatively wider (own dispersion plus the ρ random walk). Medians rise slowly (+0.03/week tilt, partly mean-reverting).

**`+1` cumulative = anchor + `+1` new at every quantile** (e.g. median 10,060 + 522 = 10,582; deaths 4,887 + 261 = 5,148). For +2..+4 the cumulative quantiles are computed from the path sums, not by adding quantiles.

**Consistency.** Median new deaths / new cases = 0.50; median cumulative CFR 48.6% at +1 to 48.8% at +4 (observed 48.6%).

### 4.2 Turning points: `classify()` on the same 40,000 paths

**Current dynamics.**

| | Cases | Deaths |
|---|---|---|
| Weeks 38–43 | 475 → 383 → 487 → 463 → 486 → 508 | 222 → 192 → 224 → 233 → 221 → 285 |
| Latest log step (`G_NOW`) | +0.044 (×1.045/week; doubling ~16 weeks if sustained) | +0.254 (×1.29; one-week jump) |
| Six-week mean | 467 | 230 |
| Rt proxy (serial interval ~2 weeks, Rt ≈ e^{2g}) | ≈1.09 | ≈1.66 for the last week alone; ≈1.0 over six weeks |

**Current regime** (`CURRENT_REGIME`): **plateau** for both metrics. Cases: six weeks in 383–508, latest step inside ±0.10. Deaths: the +0.25 jump is a single week after five weeks at 192–233; it is concentrated in community deaths (184 vs 135) while CTE deaths barely moved (102 vs 86), consistent with burial/swab backlog clearance. One week does not establish a growth regime, so deaths are read as a plateau whose latest week is an upper excursion. Each metric's regime is classified against its own week-43 base.

**Classification.** At horizon k, L = log(7-day count ending at horizon k / week-43 count), with bases 508 (cases) and 285 (deaths).
- |L| ≤ 0.10 (`TP_PLATEAU_BAND`): `continued_trend` (plateau persists).
- L > 0.10: `reacceleration`. L < −0.10: `peak_decline`.
- `plateau` = 0 by construction because the current regime is already a plateau.
- Shares of paths; the three change probabilities are rounded, `any_substantial_change` is their sum, `continued_trend` = 1 − any.

| Metric | Horizon | Continued | Plateau | Peak decline | Reacceleration | Any change |
|---|---|---|---|---|---|---|
| Cases | +1 | 0.46 | 0 | 0.21 | 0.33 | 0.54 |
| Cases | +2 | 0.26 | 0 | 0.30 | 0.44 | 0.74 |
| Cases | +3 | 0.18 | 0 | 0.34 | 0.48 | 0.82 |
| Cases | +4 | 0.14 | 0 | 0.37 | 0.49 | 0.86 |
| Deaths | +1 | 0.40 | 0 | 0.47 | 0.13 | 0.60 |
| Deaths | +2 | 0.29 | 0 | 0.44 | 0.27 | 0.71 |
| Deaths | +3 | 0.20 | 0 | 0.44 | 0.36 | 0.80 |
| Deaths | +4 | 0.15 | 0 | 0.44 | 0.41 | 0.85 |

**Interpretation.**
- **Cases:** the level (509/week) sits on the base (508) and the mean growth is slightly positive, so reacceleration outweighs decline at every horizon.
- **Deaths:** expected deaths ≈ 0.51 × ~515 ≈ 262, below the high base of 285 (L ≈ −0.08), so a net decline from the week-43 spike is the most likely single regime at +1 (0.47). As the case paths fan out and the ρ random walk widens, reacceleration rises to 0.41 by +4.

### 4.3 Spillover: `spillover()`

Model unchanged: per-neighbour Poisson weekly hazard at the week-43 DRC incidence (508/week), scaled on each path by (DRC 7-day count / 508)^elasticity, a country frailty and a shared frailty (sd 0.6); local transmission requires an import plus onward spread (`p_local_given_import`, lagged); one-off exposure events are added as named events.

**Calibration.** ~15 weeks with no confirmed case in any of the 9 neighbours; Uganda May–July had 15 imported and 5 local cases.

**Changes from 2026-10-21:**

| Neighbour | Weekly hazard | Driver |
|---|---|---|
| Uganda | 0.034 → **0.037** | Up: NK (the Uganda-facing province) +30%, Beni +97, Mutwanga +20, a positive child's body found on a bus at the Kasindi checkpoint (22 Oct). Partly offset: Uganda's 21-day quarantine of DRC returnees and non-essential travel ban (25 Oct). |
| Burundi | 0.007 → **0.009** | Unswabbed bodies repatriated from Burundi reached Kavimvira (Uvira) on 20–21 Oct, so deaths of travellers in Burundi went untested. |
| Rwanda | 0.011 → **0.012** | NK growth (mostly the Beni–Butembo axis, far from Goma). |
| CAR | 0.013 → **0.014** | Third Nord-Ubangi case; confirmed patients escaped from Wapinda (26 Oct); no CTE in the province. |
| South Sudan | 0.011 → **0.010** | Haut-Uélé down (21 vs 32). |
| Rep. Congo, Tanzania, Zambia, Angola | unchanged | |

**One-off Uganda events (`SPILL_EXTRA_EVENTS`).**
- *Kenyan transit (1–3 Oct):* prior p = 0.020 with cdf 0.61 by 25 Oct; no case and Uganda's 60 contacts finished follow-up on 25 Oct → posterior 0.020 × 0.39 / (1 − 0.020 × 0.61) = 0.008; completed follow-up removes most of it → `KENYA_TRANSIT_RESIDUAL` = **0.003**.
- *Nigerian case's probable infection in Kampala (new):* Swiss authorities say she was infected in Uganda; Uganda's minister says relatives from West Nile who had been in DRC visited her; her virus is "closely related" to Kenya's index; no Ugandan contacts are reported tested. `UGANDA_KAMPALA_CHAIN_P` = **0.05** for ≥1 confirmed in-country case from this exposure, confirmed by +1..+4 with cdf 0.35/0.65/0.85/1.00. Such a case counts as both imported_case (any origin) and local_transmission.

**Results (cumulative):**

| | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| Uganda, imported | 0.055 | 0.105 | 0.150 | 0.190 |
| Uganda, local | 0.024 | 0.056 | 0.083 | 0.106 |
| CAR, imported | 0.015 | 0.030 | 0.043 | 0.057 |
| Rwanda, imported | 0.012 | 0.024 | 0.038 | 0.052 |
| South Sudan, imported | 0.010 | 0.020 | 0.030 | 0.040 |
| Burundi, imported | 0.010 | 0.019 | 0.028 | 0.038 |
| ANY_NEIGHBOUR, imported | 0.111 | 0.205 | 0.285 | 0.354 |
| ANY_NEIGHBOUR, local | 0.032 | 0.085 | 0.130 | 0.172 |

**`ANY_NEIGHBOUR`** = share of paths with ≥1 event in any neighbour. Dependence is positive: all neighbours share the simulated DRC trajectory and a common lognormal frailty (sd 0.6) for undetected regional spread and detection effort, so ANY is below the independence value but above the max. It is clipped to [max pᵢ, min(1, Σ pᵢ)] of the rounded values (at +4: max 0.190 ≤ 0.354 ≤ Σ 0.437).

**Drivers not assessed:** informal crossing volumes; Uganda's testing of the Nigerian patient's Kampala contacts; CAR and South Sudan alert data; Burundi's testing of the repatriated bodies.

### 4.4 Underreporting: `reporting_rate_draws()`

Signals pooled by precision on the logit scale; the pooled sd is inflated by a structural sd (cases 0.30, deaths 0.35), giving one logit-normal reporting-rate distribution per metric. `underreporting_rate` = 1 − rate and `underreporting_factor` = 1/rate, quantile order reversed.

**Case signals:**

| Signal | Rate | Logit sd | Basis |
|---|---|---|---|
| CFR consistency | 0.44 → **0.43** | 0.45 | Observed CFR 48.6% against a true CFR of ~32%, with deaths ascertained at ~0.66: 0.66 × 0.32 / 0.486 |
| Surveillance process | 0.36 → **0.34** | 0.55 | AP: ~80% of recorded cases from outside monitored contacts; 48.0% isolated <24 h (WHO SitRep 23); NK 626 unverified alerts, 100 suspects not investigated; Kayna 0/330 contacts seen; Nia-Nia strike; confirmed cases at large in Tshopo, HU, Nord-Ubangi |
| Official statement | 0.32 | 0.65 | "about a third" (AP, 13 Oct); IHR committee "3–4×"; ECDC 27 Oct "probably larger than reported" |
| Model posterior | 0.53 | 0.60 → **0.65** | epiforecasts, still data to 27 Sep (staler) |
| Post-mortem share | 0.41 → **0.39** | 0.60 | Community deaths = 35.5% of new cases in week 43 (28% wk 42) |

**Death signals:** swab coverage 0.60 → **0.58** (Ituri 18–20 bodies unswabbed daily, up to 28.6%; NK 44–57 burials carried over daily; Bas-Uélé no safe burials all week; families took bodies in Tshopo/HU; NK provincial death count 10% above INSP); model posterior 0.85; CFR consistency 0.64 (unchanged).

**Results:**
- **Cases:** logit mean −0.402, sd 0.392. Reporting rate median **0.401** (90% 0.258–0.560); underreporting rate 0.599 (0.440–0.742); factor 2.50 (1.79–3.88).
- **Deaths:** logit mean 0.677, sd 0.462. Reporting rate median **0.663** (90% 0.479–0.809); underreporting rate 0.337; factor 1.51 (1.24–2.09).

**Implied true burden:** ~25,100 cases (10,060 / 0.401), ~7,370 deaths (4,887 / 0.663), true CFR ≈ 29%.

**Not assessed:** seroprevalence; suspected cases never tested (no national figure); the basis of the official ratios.

### 4.5 Late reporting: `late_reporting_draws()`

**Cohort:** onsets (cases) / deaths (deaths) 19–25 Oct that will eventually be reported, weighted by within-week growth `COHORT_WEEKLY_GROWTH` = +0.044.

**Delay model:** per scenario a gamma body with an uncertain mean (lognormal sd 0.20 cases / 0.25 deaths) plus a long-tail mixture (gamma shape 1.5).
- **Cases:** body mean 7.5 → **7.8 days**, tail weight Beta(2,22) → **Beta(2,20)** (mean ~9%), tail mean 24 days. Reasons: Ituri did not transmit on 25 Oct; Bafwasende silent; NK alert backlog; NK beds 97.9% full; upload lag 1.5–3 days; Nia-Nia strike and possible Beni–Butembo–Lubero strike delaying sampling.
- **Deaths:** body mean 2.9 → **3.1 days** (NK 44–57 burials carried over daily; burial sections missing on 25 Oct). Tail unchanged.

**Results** (medians; 90% interval for `u0`):

| Metric | unreported_this_week | late +1 / +2 / +3 / +4 | still unreported +1 / +2 / +3 / +4 |
|---|---|---|---|
| Cases | 0.800 (0.695–0.878) | 0.492 / 0.204 / 0.056 / 0.018 | 0.306 / 0.102 / 0.043 / 0.023 |
| Deaths | 0.451 (0.329–0.578) | 0.368 / 0.047 / 0.014 / 0.007 | 0.082 / 0.032 / 0.017 / 0.010 |

**Identities.** On every scenario u0 = Σ late + still₊₄ exactly (max error 4e-16). Quantiles across scenarios give median residuals of +0.007 (cases) and +0.005 (deaths). still_unreported is non-increasing in k and ≤ u0 at every quantile.

**Not assessed:** an onset-date curve with denominators; provincial lab queues.

---

## 5. Cross-deliverable reconciliation

1. **Numbers ↔ turning points.** Regime shares come from the same 40,000 paths, using each path's 7-day count at each horizon. Check, cases at +4: peak_decline needs < 508 e^{−0.1} = 460 and reacceleration > 561; the +4 new-case median is 555 (just below 561), so P(reacceleration) slightly under 0.5 (0.49) matches; 460 lies between lo30 (445, the 0.35 quantile) and lo20 (480, the 0.40 quantile), matching 0.37. Deaths at +1: peak_decline needs < 285 e^{−0.1} = 258, which lies between lo10 (256, the 0.45 quantile) and the median (261), matching 0.47; the median path itself is "continued".

2. **Numbers ↔ underreporting.** **Stable ascertainment is assumed** over the window, so Numbers are reported counts directly; strikes and transmission gaps are carried by the wider growth innovation and backlog term. Reported deaths/cases should equal true CFR × (death rate / case rate) = 0.29–0.30 × (0.663 / 0.401) ≈ 0.48–0.50, consistent with ρ = 0.51 and the median simulated ratio of 0.50.

3. **Late reporting ↔ underreporting.** Share of the cohort's true cases reported by +k = reporting_rate × (1 − still₊ₖ):
   - Cases: 0.278, 0.360, 0.383, 0.391, converging to 0.401.
   - Deaths: 0.609, 0.642, 0.651, 0.656, converging to 0.663.
   Plausible: ~28% of week-43 true cases are confirmed within a week, consistent with lab same-day turnaround but onset-to-sampling delays of about a week and ~60% never confirmed.

4. **Late reporting ↔ Numbers.** Numbers are on report date. About half of the week-43 cohort (0.49) is reported in the week to 1 Nov and is part of the +1 count; with near-flat incidence these arrivals give a stable weekly count, which is what the near-flat medians show. The 22 Oct dip (51) followed by 88 and 96 is the kind of within-week delay the late-reporting body describes; the week is used unadjusted. The raised backlog probability (0.10) in Numbers corresponds to the Ituri/Bafwasende gaps and NK provincial-vs-INSP gap, which also drive the longer delay body and heavier tail here.

5. **Spillover ↔ the rest.** Same anchor (25 Oct) and the same hotspot reading: Nord-Kivu rising (Beni, Mabalako, Oicha, Mutwanga — the Kasindi/Uganda side), Ituri flat-high (Mandima, Bunia — the Aru/Mahagi side), Haut-Uélé down (South Sudan side), Nord-Ubangi active (CAR side). Each hazard scales path by path with the simulated DRC 7-day count, so the case reacceleration paths (0.49 at +4) raise Uganda and Rwanda one-for-one (elasticity 1), and the decline paths (0.37) lower them; CAR, South Sudan and Rep. Congo use elasticities 0.5–0.6 because peripheral foci drive their exposure.

---

## 6. Self-check (`validate_output_2026-10-28.txt`)

**ALL CHECKS PASSED.**
- Headers match exactly; row counts 16, 40, 80, 6, 18.
- **Numbers:** quantiles ordered, non-negative integers; +1 cumulative = anchor + new at every quantile (implied anchors 10,060 and 4,887); cumulative ≥ anchor and non-decreasing across horizons.
- **Turning points:** continued + any = 1; any = plateau + peak_decline + reacceleration; derived from the Numbers paths.
- **Spillover:** non-decreasing; local ≤ imported; ANY within [max, min(1, Σ)].
- **Underreporting:** exact transforms with swapped bounds.
- **Late reporting:** fractions in [0,1]; still_unreported ≤ u0 and non-increasing in k at every quantile.
- **Shared frame:** forecast_date, anchor_date, days_from_anchor and horizon dates identical across CSVs; anchor 2026-10-25 everywhere.
- `scripts/validate_forecasts.py` also passes for the legacy runs.

---

## 7. Summary

DRC's reported Bundibugyo outbreak passed 10,000 confirmed cases on 25 Oct (10,060 cases, 4,887 deaths; INSP N-0164), with week 43 at 508 cases (+4.5%) and 285 deaths (+29%), the latter driven by community deaths. Nord-Kivu (+30%, Beni and its outer zones) is now the growth front while Ituri is flat, and WHO has moved to "modest upward trend". Last week's case forecast was well calibrated (≈0.62 quantile) but deaths came in at ≈0.92, so the death-to-case ratio was raised to 0.51 and a small upward growth tilt (+3%/week) was added. The forecast is a high plateau tilting up: median 522 new cases (90% 401–684) and 261 deaths for the week to 1 Nov, reaching ~12,200 cumulative cases and ~6,000 deaths by 22 Nov; for deaths a partial reversion of the week-43 spike is the most likely regime at +1 (0.47), for cases reacceleration (0.33) slightly outweighs decline (0.21). Spillover risk is up (ANY_NEIGHBOUR imported 0.35 by +4; Uganda 0.19) because Nord-Kivu is rising on the Uganda side and the Nigerian case was probably infected in Kampala; about 40% of cases and 66% of deaths are ever confirmed, and ~80% of week-43 onsets were unreported at the anchor, nearly all arriving within two weeks. All five come from one parameter file and one simulation, and the reconciliations in §5 hold.
