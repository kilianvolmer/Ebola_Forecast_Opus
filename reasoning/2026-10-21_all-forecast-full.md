# BDBV DRC forecast: forecast_date 2026-10-21 (all five deliverables)

## Run frame

**Information cutoff:** 2026-10-21. The run started at 00:07 UTC.

**Anchor:** **2026-10-18** (Sunday, end of epi week 42): **9,552 confirmed cases and 4,602 confirmed deaths**.
- Source: INSP SitRep N-0157, read directly from the PDF.
- ECDC (20 Oct) and US CDC (20 Oct) give identical figures.
- N-0158 (19 Oct) was not on insp.cd at the cutoff: its URL returned 404.

**Horizon dates** follow the usual Sunday grid.

| Horizon | Date | Days from anchor |
|---|---|---|
| +1 | 2026-10-25 | 7 |
| +2 | 2026-11-01 | 14 |
| +3 | 2026-11-08 | 21 |
| +4 | 2026-11-15 | 28 |

**Late-reporting cohort:** `current_week_ending` is 2026-10-18.
- The cohort is onsets or deaths from 12 to 18 Oct.
- The horizon weeks end on 25 Oct, 1 Nov, 8 Nov and 15 Nov.

**Country:** `DRC`.

**Neighbour set:** 9 countries, unchanged from previous runs, plus `ANY_NEIGHBOUR`.
- Uganda, South Sudan, Central African Republic (CAR), Rwanda, Republic of the Congo, Burundi, Tanzania, Zambia and Angola.
- Kenya and Nigeria now have cases but are not in the set. They enter only as evidence on the export corridor (§4.3).

**Output files:**

| Deliverable | File | Rows |
|---|---|---|
| Numbers | `forecasts/all/numbers/2026-10-21_full.csv` | 16 |
| Turning points | `forecasts/all/turning_points/2026-10-21_full.csv` | 40 |
| Spillover | `forecasts/all/spread/2026-10-21_full.csv` | 80 |
| Underreporting | `forecasts/all/underreporting/2026-10-21_full.csv` | 6 |
| Late reporting | `forecasts/all/future_underreporting/2026-10-21_full.csv` | 18 |

**Code** is in `reasoning/code/`:
- `forecast_model.py` is the model and the CSV writer. It is unchanged since the 2026-10-07 run.
- `params_2026_10_21.py` holds every judgment call as a named, commented constant.
- `validate.py` is the self-check.
- `run_output_2026-10-21.txt` and `validate_output_2026-10-21.txt` are the captured outputs.

Reproduce with:
```sh
python3 reasoning/code/forecast_model.py 2026-10-21 && python3 reasoning/code/validate.py 2026-10-21
```
The run needs numpy and scipy. The seed is fixed at 20261021, so the run is deterministic.

**Data** is in `reasoning/data/`:
- `insp_daily.csv` and `insp_provinces.csv` run to 18 Oct. The 11 Oct row has been replaced by values read from the N-0150 PDF.
- `insp_notes.md` has a new section for N-0150 to N-0157.
- `secondary_evidence.md` has a new section, "Update collected 2026-10-21", with items W0 to W13.

---

## 1. Sources (URL, publication date, data date)

### Primary series: INSP DRC daily SitReps "MVE BDB"

Upload times come from `https://insp.cd/wp-json/wp/v2/media`, read at 2026-10-21 00:11 UTC. Every URL has the form `https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_<NNN>_<DD>_10_2026.pdf`.

| Data date | SitRep | Uploaded (UTC) |
|---|---|---|
| ≤10 Oct | ≤N-0149 | see `reasoning/2026-10-14_all-forecast-full.md` §1 |
| 11 Oct | N-0150 (`..._150_11_10_2026.pdf`) | 2026-10-14 08:13 |
| 12 Oct | N-0151 | 2026-10-14 08:16 |
| 13 Oct | N-0152 | 2026-10-15 16:38 |
| 14 Oct | N-0153 | 2026-10-16 06:50 |
| 15 Oct | N-0154 | 2026-10-17 10:53 |
| 16 Oct | N-0155 | 2026-10-18 08:21 |
| 17 Oct | N-0156 | 2026-10-19 08:58 |
| 18 Oct | N-0157 | 2026-10-19 20:11 |

**N-0150 confirms last run's anchor.** Last run took 9,066 cases and 4,381 deaths for 11 Oct from the press. The PDF gives the same figures: 88 new cases and 45 deaths (37 community, 8 in treatment centres).
- Its Tableau 1 has misprints: 9 065 for the total and 382 for Haut-Uélé.
- Tableau 2 has the correct 9,066 and 383.

INSP's weekly profile SE40 covers 4 to 10 Oct: 434 cases and 222 deaths. It adds nothing new.

### Secondary sources

Details and quotes are in `secondary_evidence.md`, items W0 to W13.

**W1. WHO AFRO external SitRep 22** (data to 11 Oct, posted 14 Oct): https://iris.who.int/bitstreams/0d84cbfc-f4f5-4ed9-915d-fa09d4c6dc70/download (landing page https://www.afro.who.int/countries/kenya/publication/ebola-bundibugyo-virus-disease-outbreak-democratic-republic-congo-weekly-external-situation-report)
- Trend: "no sustained downward trajectory evident … shifting and geographically fragmented epidemic".
- Deaths were 67.4% in the community.
- Only 48.9% of suspects were isolated within 24 hours.
- Mandima rose from 23 to 199 cases in 21 days.
- There have been 269 health-worker cases.
- SitRep 23 was not posted by the cutoff.

**W2. WHO.**
- No outbreak news item has appeared since DON619 (8 Oct).
- WHO's Africa Regional Director, quoted by AP on 18–19 Oct: "pockets … generally going down, but … geographically it's spreading out" (UN News: https://news.un.org/en/story/2026/10/1168595).

**W3. ECDC live page**, updated 20 Oct: https://www.ecdc.europa.eu/en/ebola-outbreak-democratic-republic-congo-and-uganda
- 9,552 / 4,602, identical to INSP N-0157.

**UKHSA, outbreaks under monitoring, week 41** (15 Oct): https://www.gov.uk/government/publications/outbreaks-under-monitoring-in-2026/outbreaks-under-monitoring-week-41-week-ending-11-october-2026
- Describes the outbreak as "high and fluctuating".

**W4. US CDC situation summary**, updated 20 Oct: https://www.cdc.gov/ebola/situation-summary/index.html
- DRC 9,552 / 4,602; Kenya 9 cases and 1 death.

**W5. Africa CDC.**
- Funding statement: https://africacdc.org/news-item/communique-dafrica-cdc-sur-le-financement-de-la-riposte-a-lepidemie-debola-en-rdc/
- Africanews, 15 Oct (https://www.africanews.com/2026/10/15/africa-cdc-probes-missing-millions-meant-for-ebola-response/): US$700m cannot be traced.
- There were no new epidemiological figures. The Star's figure of 7,820 cases (15 Oct) is recycled from an older briefing and is ignored.

**W6. Nord-Kivu measures** from 19 Oct:
- 13 restrictions, including a 7-day entry ban on travellers from Ituri and suspended gatherings. Sources: Reporter.cd, 18 Oct (https://www.reporter.cd/nord-kivu-lentree-des-voyageurs-en-provenance-de-lituri-interdite-pendant-7-jours-pour-freiner-ebola/); actualite.cd, 19 Oct (https://actualite.cd/2026/10/19/ebola-au-nord-kivu-les-autorites-renforcent-les-restrictions-et-suspendent-plusieurs).
- A "Journée Stop Ebola" lockdown on 19 Oct in Beni, Butembo, Oicha, Lubero and Kasindi. Source: Radio Okapi, 19 Oct (https://www.radiookapi.net/2026/10/19/actualite/sante/une-journee-stop-ebola-paralyse-plusieurs-agglomerations-du-nord-kivu).
- A health-worker strike notice for Beni–Butembo–Lubero, with a strike possible from about 29 Oct.

**W7. Kenya: 9 cases**, all in one nosocomial or household cluster around the index case and all detected in quarantine.
- Cases 2 to 9 were reported between 14 and 20 Oct.
- Sources: The Star, 20 Oct (https://www.the-star.co.ke/news/2026-10-20-kenya-confirms-ninth-ebola-case); Al Jazeera, 20 Oct (https://www.aljazeera.com/news/2026/10/20/kenya-confirms-ninth-ebola-case); Euronews, 19 Oct (https://www.euronews.com/2026/10/19/ebola-kenya-confirms-eighth-case-as-drc-outbreak-reaches-new-province); Bloomberg, 18 Oct (headline only).

**W8. Nigeria: first imported case** in Abuja, confirmed 20 Oct.
- The patient arrived from Uganda about 3 Oct after business in eastern DRC, transiting Uganda without symptoms. Onset was 7 Oct and confirmation came about 9 days after admission.
- Sources: NPR/AP, 20 Oct (https://www.npr.org/2026/10/20/g-s1-148975/nigeria-confirms-ebola-case); Newsweek, 20 Oct (https://newsweek.com/nigeria-confirms-first-ebola-case-as-african-outbreak-spreads-12595717); Arise TV, 20 Oct (https://www.arise.tv/nigeria-confirms-imported-ebola-case-in-abuja-identifies-44-contacts/); Vanguard, 21 Oct (https://www.vanguardngr.com/2026/10/uganda-seeks-details-of-nigerias-confirmed-ebola-case/).

**W9. Neighbours: no confirmed case in any of the 9.**
- CAR has a checkpoint at Béma, opposite Yakoma. Source: UNICEF CAR (https://www.unicef.org/car/recits/b%C3%A9ma-ville-sentinelle-de-la-riposte-transfrontali%C3%A8re-unicef-dans-la-mobilisation-contre).
- South Sudan says 7 suspected cases tested negative. Source: Radio Tamazuj, undated, so unverified (https://www.radiotamazuj.org/en/news/article/south-sudan-says-suspected-ebola-cases-test-negative).
- Uganda reports no active case and has published no figures on contacts of the Kenyan case.

**W10. Models.** epiforecasts BVDOutbreakSize (https://epiforecasts.io/BVDOutbreakSize/stable/) still shows data to 27 Sep. No newer model estimate was found.

**W11. Vaccine trial.** CEPI's TUMAINI trial is in "final preparations" (https://cepi.net/final-preparations-underway-pivotal-phase-23-bundibugyo-vaccine-trial). It has no effect inside the forecast horizon.

**Not accessible:**
- N-0158 (19 Oct) and later SitReps.
- WHO SitRep 23.
- ECDC's weekly threats report for week 42.
- Nation.africa, Science and Bloomberg article bodies (403 errors; snippets only).
- Uganda's contact-tracing data.

### Where sources disagree

**Counts.** INSP, ECDC and CDC agree to the digit for 18 Oct. Nord-Kivu's governor gave 1,252 Nord-Kivu deaths to 17 Oct, against 1,156 confirmed in INSP. The governor's figure probably includes probable deaths, so INSP is used.

**Trend.**
- WHO says the outbreak is "not declining" and "spreading out".
- The counts show a plateau that is slightly up (week 42 is +5% on cases).
- The counts are used.

---

## 2. Collected data and anchor

All figures are confirmed only and come from INSP.

| Date | Cum cases | Cum deaths | New cases | New deaths (community/CTE) | Positivity | Contacts % |
|---|---|---|---|---|---|---|
| 11 Oct | 9,066 | 4,381 | 88 | 45 (37/8) | 20.8% | 79.5 |
| 12 Oct | 9,144 | 4,410 | 79 | 29 (18/11) | 18.9% | 77.6 |
| 13 Oct | 9,212 | 4,441 | 68 | 31 (20/11) | 17.3% | 81.8 |
| 14 Oct | 9,277 | 4,478 | 65 | 37 (22/15) | 12.8% | 78.0 |
| 15 Oct | 9,348 | 4,510 | 71 | 32 (18/14) | 15.4% | 79.2 |
| 16 Oct | 9,415 | 4,536 | 67 | 26 (18/8) | ~14.7% (67/455) | 79.1 |
| 17 Oct | 9,455 | 4,561 | 40 | 25 (9/16) | 9.7% | 80.0 |
| **18 Oct** | **9,552** | **4,602** | 97 | 41 (30/11) | 19.4% | 76.9 |

The 16 Oct report gives no national positivity, so ~14.7% is computed from 67 positives over 455 samples.

**Checks.**
- For 13 to 18 Oct, the change in the cumulative count equals the 24-hour count, and provinces sum to the national totals.
- There is one silent revision on 12 Oct: Adja zone (Ituri) went from 12 cases to 11. The cumulative count therefore rose by 78 against a 24-hour count of 79.
- Week 42 is therefore **486 net cases**, while the 24-hour counts sum to 487. Deaths were 221.

**Saturday dip and Sunday catch-up.**
- 17 Oct had 40 cases, the lowest day in the window. Nord-Kivu reported 9 that day, and positivity was 9.7%.
- 18 Oct had 97, with Nord-Kivu at 48, Vuhovi +15, and Nord-Kivu data completeness of only 71%.
- 17 + 18 Oct = 137, or 2 × 68.5, which is the weekly mean. This is a shift within the week, not a backlog dump, so the weekly total is used unadjusted (`BACKLOG_ADJ_18OCT` = 0).

**Weekly series (INSP):**

| Epi week | 30–37 | 38 | 39 | 40 | 41 | 42 |
|---|---|---|---|---|---|---|
| Cases | 516–640 | 475 | 383 | 487 | 463 | **486** |
| Deaths | (wk37: 284) | 222 | 192 | 224 | 233 | **221** |
| Log step, cases | | −0.19 | −0.22 | +0.24 | −0.05 | **+0.048** |
| Log step, deaths | | −0.25 | −0.15 | +0.15 | +0.04 | **−0.053** |

- Positivity was 15.5% in week 42 against 15.9% in week 41.
- Community deaths were 135 of 221 (61%).

**Provinces, week 42 against week 41, cases (deaths):**

| Province | Week 42 | Week 41 | Note |
|---|---|---|---|
| Ituri | 265 (118) | 245 (131) | |
| Nord-Kivu | 173 (84) | 182 (87) | Daily counts 27, 25, 28, 22, 14, 9, then 48 |
| Haut-Uélé | 32 | 24 | |
| Tshopo | 14 | 9 | |
| Bas-Uélé | 0 | 3 | |
| **Nord-Ubangi** | **2 (1)** | – | New province (Wapinda zone, 16 Oct). 66 of 178 zones now affected. |

**Health zones, 11 to 18 Oct:**
- Mandima +79, Beni +66, Bunia +63, Rwampara +35, Mambasa +31, Wamba +21, Katwa +16.
- Vuhovi +16, of which 15 came on 18 Oct.
- Butembo +15, Nizi +14, Mangala +12, Mabalako +12, Oicha +10, Bafwasende +10.

**Response:**
- **Vaccine supply restored:**
  - Ituri received 5,900 Ervebo doses on 12 Oct and health-worker vaccination resumed; 1,260 had been vaccinated by 17 Oct.
  - Beni began health-worker vaccination on 16 Oct.
  - Bas-Uélé received 500 doses on 18 Oct.
- **Contact tracing has collapsed in Bunia:** only 25–28% of about 3,600 contacts were seen on 16–18 Oct. About 1,750 Nord-Kivu contacts have never been seen.
- **Transfers and beds:** only 49.6% of suspects were transferred. Nord-Kivu suspect beds are 94–99% full, and 120–140 patients are being managed outside treatment centres.
- **Burials:** Nord-Kivu carries over 40–50 burials a day. In Ituri, 17–24% of bodies go unswabbed.
- **Insecurity:** response teams were attacked in Beni and Bafwasende.
- **Cross-border:** a body from Arua (Uganda) was intercepted at Ariwara on 13 Oct.

**Anchor:** 9,552 cases and 4,602 deaths on 18 Oct, a cumulative CFR of 48.2%.

---

## 3. Previous forecasts against observed

| Quantity | Run (horizon) | Median | 50% interval | 90% interval | Observed | Position |
|---|---|---|---|---|---|---|
| New cases, week 42 | 10-14 (+1) | 451 | 406–501 | 349–584 | **486** | Between hi30 (479) and hi40 (489): ≈0.68 quantile |
| New deaths, week 42 | 10-14 (+1) | 222 | 198–248 | 167–291 | **221** | Between lo10 (217) and the median: ≈0.48 quantile |
| Cumulative cases, 18 Oct | 10-14 (+1) | 9,517 | 9,472–9,567 | 9,415–9,650 | **9,552** | ≈0.68 quantile |
| Cumulative deaths, 18 Oct | 10-14 (+1) | 4,603 | 4,579–4,629 | 4,548–4,672 | **4,602** | ≈0.49 quantile |
| New cases, week 42 | 10-07 (+2) | 504 | 412–615 | 310–824 | 486 | ≈0.45 quantile |
| New deaths, week 42 | 10-07 (+2) | 234 | 195–281 | 149–365 | 221 | ≈0.41 quantile |
| Turning point, cases (+1) | 10-14 | continued 0.48, decline 0.31, rise 0.21 | | | L = log(486/463) = +0.048, i.e. **continued plateau** | The modal regime was assigned |
| Turning point, deaths (+1) | 10-14 | continued 0.44 | | | L = log(221/233) = −0.053, i.e. **continued plateau** | The modal regime was assigned |
| Spillover | 10-14 | ANY imported (+1) 0.091 | | | No neighbour case | Consistent |

Kenya and Nigeria cases are outside the neighbour set.

**Diagnosis.** Both resolved runs were well calibrated: every outcome fell inside the 50% intervals. Cases ran slightly above the median, because last run's 15-case backlog adjustment of the 11 Oct Sunday was too large.

**Changes made in response:**
- **Backlog adjustment set to 0.** The Sunday catch-up of 18 Oct is fully offset by the Saturday dip.
- **Level smoothing.** `LEVEL_W_LAST` = 0.7 blends the last two weeks, because the series oscillates week to week.
- **Death ratio.** `RHO_MEDIAN` falls from 0.495 to 0.470, because week 42's ratio was low (§4.1).
- **Unchanged:** the growth structure (`R0_MEAN` 0, `R0_SD` 0.17).

---

## 4. Methods

The model is `reasoning/code/forecast_model.py` (unchanged); the parameters are in `params_2026_10_21.py`.

### 4.1 Numbers: `simulate_numbers()`

The model simulates 40,000 paths of daily reported confirmed counts from 19 Oct to 15 Nov.

**Level.**
- `LEVEL_MEDIAN` = (0.7 × 486 + 0.3 × 463) / 7 = 68.4 cases a day.
- Level uncertainty is lognormal with sd 0.07.

**Growth.**
- r₀ ~ N(0, 0.17). Each week, r ← 0.80 r + N(0, 0.11).

Evidence for a decline:
- The Ervebo supply has been restored (Ituri, Beni, Bas-Uélé).
- Positivity eased from 15.9% to 15.5%.
- Nord-Kivu's daily counts fell from 27 to 9 over 12–17 Oct.
- The five-week mean (459) is below the anchor week.

Evidence for growth:
- Contact tracing has collapsed in Bunia.
- Mandima, Beni and Bunia are surging, and Vuhovi flared up.
- A new province, Nord-Ubangi, was reached.
- Response teams were attacked.
- Beds are saturated and health workers have struck.
- WHO says the outbreak is "spreading out".

These cancel, so the mean growth is 0.

**Possible disruption in the week to 25 Oct.**
- The 19 Oct lockdown and the Ituri→Nord-Kivu travel ban (19–25 Oct) may depress or delay reports in that week.
- Delayed reports land inside the same 7-day window or the next one.
- This is carried by the day-to-day dispersion and the backlog term, not by a shift in the mean.

**Day of week, noise and backlog.**
- **Day-of-week factor:** the Sunday factor rises from 0.88 to 0.95. The last two Sundays were 88 and 97, after four low Sundays, so a low Sunday is no longer reliable.
- **Dispersion (negative binomial k):**
  - Cases: k falls from 22 to 18. Week 42 had a daily sd of 17.3 (from the 40 and 97 pair).
  - Deaths: k stays at 12.
- **Backlog pulses:** probability 0.08 a week.

**Deaths.**
- Expected deaths are ρ × expected cases three days earlier.
- The lagged ratio was 221/504 = 0.438 in week 42 and 0.497 in week 41.
- Same-week ratios for weeks 36–42 average 0.479.
- **ρ median = 0.470**, with sd 0.07 and a random walk of 0.05 a week.

**Results** (from `run_output_2026-10-21.txt`):

| Horizon | New cases: median [50%; 90%] | Cumulative cases: median [90%] | New deaths: median [50%; 90%] | Cumulative deaths: median [90%] |
|---|---|---|---|---|
| +1 (25 Oct) | 483 [432–538; 370–630] | 10,035 [9,922–10,182] | 225 [200–252; 169–295] | 4,827 [4,771–4,897] |
| +2 (1 Nov) | 481 [397–583; 301–771] | 10,519 [10,248–10,912] | 225 [189–266; 147–341] | 5,054 [4,940–5,209] |
| +3 (8 Nov) | 481 [361–639; 238–970] | 11,004 [10,507–11,850] | 224 [172–291; 118–423] | 5,280 [5,075–5,606] |
| +4 (15 Nov) | 480 [328–703; 189–1,221] | 11,489 [10,715–13,041] | 224 [157–318; 94–529] | 5,508 [5,183–6,113] |

**How the intervals widen with horizon.**
- **New cases, 90% interval relative to the median:**
  - +1: ×0.77 to ×1.30, driven by level uncertainty, one week of growth uncertainty and count noise.
  - +4: ×0.39 to ×2.54, because the growth random walk compounds; the lognormal makes this right-skewed.
- **Cumulative counts** widen more slowly in relative terms, because increments sum along each path.
- **Deaths** are relatively wider, because of their own dispersion and the random walk in ρ.
- **Medians are flat**, because the mean growth is 0.

**Consistency.**
- The median ratio of new deaths to new cases is 0.47.
- The median cumulative CFR is 48.1% at +1 and 47.9% at +4, against 48.2% observed. It drifts down slowly because ρ < CFR.

### 4.2 Turning points: `classify()` on the same 40,000 paths

**Current dynamics.**

| | Cases | Deaths |
|---|---|---|
| Weeks 38–42 | 475 → 383 → 487 → 463 → 486 | 222 → 192 → 224 → 233 → 221 |
| Latest log step (`G_NOW`) | +0.048 (×1.05 a week; doubling ~14 weeks if sustained) | −0.053 (×0.95; halving ~13 weeks) |
| Five-week mean | 459 | 218 |

- **Rt proxy:** with a serial interval of about 2 weeks, Rt ≈ e^{2×0.048} ≈ 1.10 for cases and ≈ 0.90 for deaths. Both are near 1.
- **Current regime** (`CURRENT_REGIME`) is **plateau** for both metrics. There have been five weeks in the 383–487 band, and the latest steps are inside ±0.10.

**Classification.** Each path is classified at horizon k by L = log(7-day count ending at horizon k / week-42 count), where the week-42 count is 486 for cases and 221 for deaths.
- |L| ≤ 0.10 (`TP_PLATEAU_BAND`): `continued_trend`, meaning the plateau persists.
- L > 0.10: `reacceleration`.
- L < −0.10: `peak_decline`.
- `plateau` = 0 by construction, because the current regime is already a plateau. Remaining flat counts as `continued_trend`.

Probabilities are the shares of paths in each regime, rounded to 2 decimals:
- The three change probabilities are rounded directly.
- `any_substantial_change` is their sum.
- `continued_trend` = 1 − `any_substantial_change`.

| Metric | Horizon | Continued | Plateau | Peak decline | Reacceleration | Any change |
|---|---|---|---|---|---|---|
| Cases | +1 | 0.47 | 0 | 0.28 | 0.25 | 0.53 |
| Cases | +2 | 0.27 | 0 | 0.38 | 0.35 | 0.73 |
| Cases | +3 | 0.18 | 0 | 0.42 | 0.40 | 0.82 |
| Cases | +4 | 0.14 | 0 | 0.44 | 0.42 | 0.86 |
| Deaths | +1 | 0.45 | 0 | 0.24 | 0.31 | 0.55 |
| Deaths | +2 | 0.31 | 0 | 0.32 | 0.37 | 0.69 |
| Deaths | +3 | 0.21 | 0 | 0.38 | 0.41 | 0.79 |
| Deaths | +4 | 0.16 | 0 | 0.41 | 0.43 | 0.84 |

**Interpretation.**
- **Cases:** decline slightly outweighs reacceleration. The level (68.4 a day, or 479 a week) sits just below the base of 486.
- **Deaths:** reacceleration outweighs decline. The expected 225 a week, from ρ × level = 0.47 × 479, sits just above the low week-42 base of 221.
- The probabilities are point-in-time, not cumulative.

### 4.3 Spillover: `spillover()`

The model is unchanged.
- Each neighbour has a Poisson weekly hazard at the week-42 DRC incidence (486 a week).
- On each path the hazard is scaled by:
  - (DRC 7-day count / 486)^elasticity;
  - a country frailty;
  - a shared frailty (sd 0.6).
- Local transmission requires an import followed by onward spread.

**Calibration.**
- There have been 14 weeks with no case in any of the 9 neighbours.
- The only precedent is Uganda in May–July, with 15 imported and 5 local cases.

**Changes from 2026-10-14** (named in the params file):

| Neighbour | Weekly hazard | Driver |
|---|---|---|
| Uganda | 0.028 → **0.034** | A second long-distance export (Nigeria) transited Uganda within about 3 weeks, so the Kasindi corridor carries undetected infected travellers. Ituri is rising (Bunia, Mambasa, Mandima). The Arua body was intercepted at Ariwara. Beni and Vuhovi are surging near Kasindi. |
| CAR | 0.009 → **0.013** | New province Nord-Ubangi (Wapinda zone); CAR has a checkpoint at Béma opposite Yakoma. |
| Republic of the Congo | 0.006 → **0.007** | Tshopo had 14 cases, 7 confirmed cases are lost to follow-up, and a body was seized at Bafwasende. The Ubangi corridor. |
| South Sudan | 0.010 → **0.011** | Haut-Uélé had 32 cases, against 24. |
| Rwanda, Burundi, Tanzania, Zambia, Angola | unchanged | |

**Kenyan transit event (Uganda).** This is the possibility that the Kenyan index case infected someone in Uganda while passing through on 1–3 Oct.
- Last run's posterior was p = 0.040. The confirmation cdf reaches about 0.62 by 21 Oct, and Uganda has reported no case.
- Updating: p = 0.040 × 0.38 / (1 − 0.040 × 0.62) = **0.016**.
- `KENYA_TRANSIT_INFECTIVITY_BUMP` = +0.004 is added because the Kenyan cluster (3 health workers and several relatives) shows the index case was highly infectious. The result is **p = 0.020**.
- Remaining cdf: 0.61 by 25 Oct, then 1.
- Kenya and Nigeria themselves are outside the neighbour set.

**`ANY_NEIGHBOUR`** is the share of paths with at least one event, clipped to [max pᵢ, Σ pᵢ]. Positive dependence comes from the shared DRC trajectory and the shared frailty.

**Results (cumulative):**

| | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| Uganda, imported | 0.045 | 0.084 | 0.114 | 0.143 |
| Uganda, local | 0.016 | 0.039 | 0.053 | 0.066 |
| CAR, imported | 0.013 | 0.026 | 0.038 | 0.050 |
| South Sudan, imported | 0.010 | 0.022 | 0.033 | 0.043 |
| Rwanda, imported | 0.011 | 0.021 | 0.032 | 0.044 |
| ANY_NEIGHBOUR, imported | 0.094 | 0.178 | 0.243 | 0.302 |
| ANY_NEIGHBOUR, local | 0.022 | 0.064 | 0.096 | 0.127 |

Uganda's local-transmission risk falls from last run, because the Kenyan transit event decays. Its import risk rises slightly, because of the higher base hazard.

**Drivers not assessed:**
- Informal crossing volumes.
- Uganda's contact data.
- The Arua body's swab result.
- CAR and South Sudan alert data.
- The Nigerian case's exact route.

### 4.4 Underreporting: `reporting_rate_draws()`

**Method.**
- Signals are pooled by precision on the logit scale.
- The pooled sd is then inflated by a structural sd (cases 0.30, deaths 0.35).
- This gives one logit-normal distribution per metric.
- The other two quantities are transforms with the quantile order reversed: `underreporting_rate` = 1 − rate and `underreporting_factor` = 1/rate.

**Case signals:**

| Signal | Rate | Logit sd | Basis |
|---|---|---|---|
| CFR consistency | 0.44 | 0.45 | Observed CFR 48.2% against a true CFR of about 32%, with deaths ascertained at about 0.66 |
| Surveillance process | 0.38 → **0.36** | 0.55 | Bunia contacts 26% seen; 48.9% of suspects isolated within 24 h (WHO SitRep 22); 49.6% of suspects transferred; both exported cases were on no contact list |
| Official statement | 0.33 → **0.32** | 0.65 | AP: confirmed cases are "about a third"; IHR committee: "3–4× higher" |
| Model posterior | 0.53 | 0.55 → **0.60** | epiforecasts, stale (data to 27 Sep), hence the wider sd |
| Post-mortem share | 0.40 → **0.41** | 0.60 | 28% of new cases in week 42 were confirmed post mortem, against 32% in week 41 |

**Death signals:** swab coverage 0.60, model posterior 0.85, CFR consistency 0.64, all unchanged.
- The case for swab coverage: Nord-Kivu carries over 40–50 burials a day, 17–24% of Ituri bodies go unswabbed, and 67.4% of deaths occur in the community.

**Results:**
- **Cases:** logit mean −0.344, sd 0.390.
  - Reporting rate median **0.415** (90% interval 0.272–0.574).
  - Underreporting rate 0.585 (0.426–0.728).
  - Underreporting factor 2.41 (1.74–3.68).
- **Deaths:** reporting rate median **0.671** (0.489–0.814).
  - Underreporting rate 0.329.
  - Underreporting factor 1.49.

**Implied true burden.**
- About 23,000 true cases (9,552 / 0.415).
- About 6,860 true deaths (4,602 / 0.671).
- An implied true CFR of about 30%.

**Not assessed:**
- Seroprevalence.
- Suspected cases never tested.
- The basis of the official ratios.

### 4.5 Late reporting: `late_reporting_draws()`

**Cohort:** onsets (cases) and deaths (deaths) from 12 to 18 Oct that will eventually be reported. Onsets are weighted flat across the week (`COHORT_WEEKLY_GROWTH` = 0).

**Delay model:** each scenario draws a gamma delay body with an uncertain mean, plus a long-tail mixture.

**Cases:** the body mean rises from 7.2 to **7.5 days**. Tail Beta(2,22), with a tail mean of 24 days. The reasons:
- Nord-Kivu data completeness was 71% on 18 Oct, with the 40/97 dip and catch-up.
- Suspect beds are saturated.
- Only 49.6% of suspects were transferred.
- Bunia contact tracing has collapsed.
- The 19 Oct lockdown and the travel ban may slow sample transport.

**Deaths:** the body mean stays at 2.9 days, because Nord-Kivu still carries over 40–50 burials a day.

**Results** (medians; 90% interval for `u0`):

| Metric | unreported_this_week | late +1 / +2 / +3 / +4 | still unreported +1 / +2 / +3 / +4 |
|---|---|---|---|
| Cases | 0.785 (0.674–0.868) | 0.501 / 0.192 / 0.049 / 0.016 | 0.282 / 0.089 / 0.038 / 0.020 |
| Deaths | 0.430 (0.308–0.558) | 0.353 / 0.041 / 0.013 / 0.007 | 0.075 / 0.031 / 0.017 / 0.010 |

**Identities.** The scenario identities hold exactly, with a maximum error of 4e-16. Because quantiles are taken across scenarios, the median residual is +0.007 for cases and +0.006 for deaths.

**Not assessed:**
- An onset-date curve with denominators.
- The sample queue at provincial laboratories.

---

## 5. Cross-deliverable reconciliation

1. **Numbers and turning points.**
   - Regime shares come from the same paths, using the 7-day count at each horizon.
   - Check, cases at +4:
     - `peak_decline` requires fewer than 486 e^{−0.1} = 440 cases. 440 lies between lo20 (416, the 0.40 quantile) and lo10 (447, the 0.45 quantile), so P ≈ 0.44, which matches.
     - `reacceleration` requires more than 537 cases. 537 lies between hi10 (514, the 0.55 quantile) and hi20 (552, the 0.60 quantile), so P ≈ 0.42, which matches.
   - At +1, the median of 483 gives L = −0.006, inside the plateau band, which is the modal regime.

2. **Numbers and underreporting.**
   - **Ascertainment is assumed stable over the window**, so the Numbers are reported counts directly.
   - The reported deaths-to-cases ratio should equal the true CFR × (death reporting rate / case reporting rate).
     - 0.30 × (0.671 / 0.415) = 0.30 × 1.62 ≈ 0.49.
     - The model's ρ is 0.47 (sd 0.07), so this is consistent within the uncertainty.
     - The lower ρ reflects week 42's higher share of deaths in treatment centres: 86 of 221.
   - A loss of ascertainment, for example from the Bunia tracing collapse, lockdown or strikes, is carried by the lower tail of growth.

3. **Late reporting and underreporting.**
   - The share of the cohort's true cases reported by +k is reporting_rate × (1 − still₊ₖ).
     - Cases: 0.298, 0.378, 0.399, 0.406, converging to 0.415.
     - Deaths: 0.621, 0.650, 0.660, 0.664, converging to 0.671.
   - This is plausible: about 30% of week-42 true cases are confirmed within a week.

4. **Late reporting and Numbers.**
   - The Numbers forecast is on report date.
   - About half of the week-42 cohort is reported in the week to 25 Oct and is part of the +1 count.
   - With flat incidence, the reports arriving each week add up to a stable weekly count, which is what the flat medians show.
   - The 17 Oct dip followed by the 18 Oct jump is the kind of within-week delay that the late-reporting body describes. Week 42 is complete on report date.

5. **Spillover and the rest.**
   - All deliverables use the same anchor (18 Oct) and the same hotspot reading:
     - Ituri is rising: Mandima, Bunia and Mambasa.
     - Nord-Kivu is flat-high: Beni, plus the Vuhovi flare.
     - Haut-Uélé is up.
     - Tshopo is low but has a chain with lost follow-up.
     - Nord-Ubangi is new.
   - Each neighbour's hazard scales path by path with the simulated DRC 7-day count:
     - On reacceleration paths (0.42 at +4), Uganda and Rwanda rise one-for-one, since their elasticity is 1.
     - On decline paths (0.44), they fall.
   - CAR, South Sudan and the Republic of the Congo use elasticities of 0.5–0.6, because their exposure is driven by peripheral foci rather than the national total.

---

## 6. Self-check (`validate_output_2026-10-21.txt`)

**ALL CHECKS PASSED.**

**Headers and row counts.** Headers match exactly. Row counts are 16, 40, 80, 6 and 18.

**Numbers.**
- Quantiles are ordered and are integers.
- At +1, cumulative = anchor + new at every quantile; the implied anchors are 9,552 and 4,602.
- Cumulative counts are ≥ the anchor and non-decreasing across horizons.

**Turning points.** continued + any = 1, and any = plateau + peak_decline + reacceleration.

**Spillover.**
- Probabilities are non-decreasing across horizons.
- local ≤ imported.
- ANY lies within its bounds.

**Underreporting.** The transforms are exact, with the bounds swapped.

**Late reporting.** Fractions lie in [0, 1]. still_unreported ≤ u0 and is non-increasing in k at every quantile.

**Shared frame.** The shared-frame columns are identical across the Numbers, Turning points and Spillover CSVs, and the anchor is 2026-10-18 everywhere.

**Repo-wide validator.** `scripts/validate_forecasts.py` also passes for the legacy runs.

---

## 7. Summary

**Data.** DRC's reported Bundibugyo outbreak reached 9,552 confirmed cases and 4,602 deaths on 18 Oct (INSP N-0157). Week 42 had 486 cases and 221 deaths, the fifth week in a 383–487 band. That makes it a high, oscillating plateau:
- Ituri is rising again (Mandima, Bunia, Mambasa).
- Nord-Kivu is flat with a Vuhovi flare.
- An eighth province, Nord-Ubangi on the CAR side, was reached.
- Contact tracing has collapsed in Bunia, while the restored Ervebo supply is a downward force.

**Last run's performance.** Last week's +1 forecast placed the outcomes at the 0.68 quantile (cases) and 0.48 quantile (deaths), so the plateau model is kept with zero mean growth. Two changes:
- The 11 Oct backlog adjustment proved too large and was removed.
- The deaths-to-cases ratio was lowered to 0.47.

**Numbers.**
- New cases: median 483 for 19–25 Oct (90% interval 370–630), widening to 189–1,221 by 15 Nov.
- Cumulative cases: about 11,500 by 15 Nov.
- New deaths: about 225 a week.

**Turning points.**
- The plateau persisting is the modal outcome at +1 (0.47 for cases).
- By +4 the paths split between net decline (0.44) and net rise (0.42).

**Spillover.**
- ANY_NEIGHBOUR imported: 0.30 by +4.
- Uganda: 0.14 imported.
- CAR is raised because of Nord-Ubangi.
- The Kenyan cluster and the Nigerian case show that long-distance exports via Uganda are active.

**Underreporting and late reporting.**
- Reporting rates are about 0.42 for cases and 0.67 for deaths.
- About 79% of week-42 onsets were unreported at the anchor, and nearly all of them arrive within two weeks.

**Coherence.** All five deliverables come from one parameter file and one simulation, and the reconciliations in §5 hold.
