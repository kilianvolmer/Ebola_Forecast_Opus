# BDBV DRC forecast — forecast_date 2026-09-30 (all five deliverables)

Information cutoff: 2026-09-30. Anchor: **2026-09-27** (INSP SitRep N-0136, end of epi week 39).
Horizon dates: +1 2026-10-04 (7 d), +2 2026-10-11 (14 d), +3 2026-10-18 (21 d), +4 2026-10-25 (28 d).
Late-reporting cohort: `current_week_ending` 2026-09-27 (onsets/deaths 21–27 Sep).
Country code `DRC`. Neighbour set (9): Uganda, South Sudan, Central African Republic, Rwanda,
Republic of the Congo, Burundi, Tanzania, Zambia, Angola, plus `ANY_NEIGHBOUR`.

| Deliverable | File |
|---|---|
| Numbers | `forecasts/all/numbers/2026-09-30_full.csv` (16 rows) |
| Turning points | `forecasts/all/turning_points/2026-09-30_full.csv` (40 rows) |
| Spillover | `forecasts/all/spread/2026-09-30_full.csv` (80 rows) |
| Underreporting | `forecasts/all/underreporting/2026-09-30_full.csv` (6 rows) |
| Late reporting | `forecasts/all/future_underreporting/2026-09-30_full.csv` (18 rows) |

**Code**, all under `reasoning/code/`:
- `forecast_model.py` is the model and CSV writer.
- `params_2026_09_30.py` holds every judgement call as a named, commented constant.
- `validate.py` runs the self-check.
- `run_output_2026-09-30.txt` and `validate_output_2026-09-30.txt` are the captured outputs.

Reproduce with `python3 reasoning/code/forecast_model.py 2026-09-30 && python3 reasoning/code/validate.py 2026-09-30`. Needs numpy and scipy; the RNG seed is fixed, so the run is deterministic.

**Collected data**, under `reasoning/data/`:
- `insp_daily.csv`
- `insp_provinces.csv`
- `insp_notes.md`: per-SitRep citations and qualitative details.
- `secondary_evidence.md`: WHO, ECDC, Africa CDC, models, neighbours and press.

This run uses a new output format: 19 quantiles, country `DRC`, and code under `reasoning/`. It replaces the 5-quantile format of the earlier runs in `scripts/` and `forecasts/all/methods/`. The earlier files are left untouched.

---

## 1. Sources (URL, publication date, data date)

**Primary series: INSP DRC daily SitReps "MVE BDB".** They are scored against this series. The PDF's own "Date de rapportage" is the key; upload timestamps come from the WordPress media API, `https://insp.cd/wp-json/wp/v2/media?...`. The site now has a JavaScript bot check, which was solved programmatically.

| Data date | SitRep | URL | Uploaded (UTC) |
|---|---|---|---|
| 13 Sep | N-0122 | https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_122_13_09_2026.pdf | 2026-09-15 07:35 |
| 14 Sep | N-0123 | …/SitRep_MVEBDB_123_14_09_2026.pdf | 2026-09-17 06:18 |
| 15 Sep | N-0124 | …/SitRep_MVEBDB_124_15_09_2026.pdf | 2026-09-17 06:19 |
| 16 Sep | N-0125 | …/SitRep_MVEBDB_125_16_09_2026.pdf | 2026-09-17 21:17 |
| 17 Sep | N-0126 | …/SitRep_MVEBDB_126_17_09_2026.pdf | 2026-09-19 05:08 |
| 18 Sep | N-0127 | …/SitRep_MVEBDB_127_18_09_2026.pdf | 2026-09-19 22:25 |
| 19 Sep | N-0128 | …/SitRep_MVEBDB_128_19_09_2026.pdf | 2026-09-21 05:19 |
| 20 Sep | N-0129 | …/SitRep_MVEBDB_129_20_09_2026.pdf | 2026-09-22 22:18 |
| 21 Sep | N-0130 | …/SitRep_MVEBDB_130_21_09_2026.pdf | 2026-09-22 22:21 |
| 22 Sep | N-0131 | …/SitRep_MVEBDB_131_22_09_2026.pdf (re-uploaded 25 Sep as `-1`, identical md5) | 2026-09-24 11:08 |
| 23 Sep | N-0132 | …/SitRep_MVEBDB_132_23_09_2026.pdf | 2026-09-25 06:34 |
| 24 Sep | N-0133 | …/SitRep_MVEBDB_133_24_09_2026.pdf | 2026-09-26 11:57 |
| 25 Sep | N-0134 | …/SitRep_MVEBDB_134_25_09_2026.pdf | 2026-09-27 21:13 |
| 26 Sep | N-0135 | …/SitRep_MVEBDB_135_26_09_2026.pdf | 2026-09-28 05:08 |
| 27 Sep | N-0136 | …/SitRep_MVEBDB_136_27_09_2026.pdf | 2026-09-29 11:58 |

N-0137 (28 Sep) had not been uploaded at the cutoff. The normal upload lag is 1.5–2.5 days, so the anchor is the last published day, not a gap.

**Secondary sources.** Details and quotes are in `reasoning/data/secondary_evidence.md`.

- **WHO AFRO Ebola BDBV External SitRep 19**, data to 20 Sep, published ~25 Sep.
  - Page: https://www.afro.who.int/countries/democratic-republic-of-congo/publication/ebola-bundibugyo-virus-disease-outbreak-4
  - PDF: https://iris.who.int/bitstreams/795534d8-edf3-4352-a141-2cc87ddfa561/download
  - Figures: 7,733 cases / 3,732 deaths; week 38 = 475 / 222; community deaths 61.3%; 35% of suspects isolated within 24 h; 33,520 contacts, 81.4% seen; 202 health-worker cases with 47 deaths; 176 of 1,359 death alerts without a safe burial; 21-day comparison Ituri −25.8%, Nord-Kivu +72.7%.
  - It matches INSP exactly. SitRep 20 (data to 27 Sep) was not published by the cutoff.
- **WHO AFRO SitRep 18**, data to 13 Sep: https://www.afro.who.int/countries/democratic-republic-of-congo/publication/ebola-bundibugyo-virus-disease-outbreak-3 (7,258 / 3,510; week 37 = 572 / 284).
- **WHO DON618**, published 25 Sep, data to 23 Sep: https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON618 (7,890 / 3,799; 83.4% of contacts followed; risk "high" for neighbours).
- **ECDC live page**, updated 28 Sep, data to 26 Sep: https://www.ecdc.europa.eu/en/ebola-outbreak-democratic-republic-congo-and-uganda (8,067 / 3,901, matching INSP N-0135).
- **ECDC CDTR week 39**, published 25 Sep: https://www.ecdc.europa.eu/en/publications-data/communicable-disease-threats-report-19-25-september-week-39
- **Africa CDC Emergency Consultative Group**, 17 Sep, "community deaths remain around 60%": https://www.globalsecurity.org/security/library/news/2026/09/sec-260917-africacdc01.htm
- **Kaseya (Africa CDC)**, via Al Jazeera 25 Sep: about 30,000 contacts listed against about 420,000 expected. https://www.aljazeera.com/news/2026/9/25/dr-congos-ebola-outbreak-spreads-to-two-new-health-zones-who-says
- **Al Jazeera**, 28 Sep (8,067 / 3,901; US pledge of $267m): https://www.aljazeera.com/news/2026/9/28/ebola-cases-surpass-8000-as-drc-struggles-to-control-outbreak
- **UN News**:
  - 28 Sep: https://news.un.org/en/story/2026/09/1168465
  - 15 Sep (response 49% funded): https://news.un.org/en/story/2026/09/1168338
  - UNOG, 29 Sep: https://www.unognewsroom.org/story/en/3282/drc-ebola-update-who
- **TimesLIVE/AFP**, 24 Sep (health-worker shortage): https://www.timeslive.co.za/news/africa/2026-09-24-drc-running-short-of-health-workers-with-ebola-out-of-control-who/
- **Reuters via Polity**, 25 Sep (Nord-Kivu a "moving target"): https://www.polity.org.za/article/moving-target-congos-north-kivu-province-becomes-new-ebola-hotspot-2026-09-25
- **Radio Okapi**, 27 Sep (MoH says the situation is improving and Rt < 1, no number given): https://www.radiookapi.net/2026/09/27/actualite/sante/la-situation-debola-evolue-favorablement-en-rdc-selon-le-ministere-de-la
- **Africanews / Reuters**, 28–29 Sep: a politician was beaten to death in Butembo after promoting Ebola prevention.
  - https://www.africanews.com/2026/09/29/congolese-politician-beaten-to-death-after-promoting-ebola-awareness/
  - https://www.usnews.com/news/world/articles/2026-09-28/congo-politician-beaten-to-death-after-urging-ebola-prevention-on-radio-party-says
- **MSF**, updated 19 Sep: https://www.doctorswithoutborders.org/latest/ebola-disease-outbreak-2026-how-msf-responding
- **epiforecasts BVDOutbreakSize**, public summary last updated 9 Sep with data to 6 Sep: https://epiforecasts.io/BVDOutbreakSize/v1/summary
  - Rt about 1.0 (90% 0.75–1.38); infections 1.5–2.9 times confirmed; median onset-to-report delay about 6 d; 54–62% of cases reported within 7 d.
  - The previous run also cited build results-2005 (cut 16 Sep): 7-day onset-to-report share about 0.56, onset-to-confirmation about 7.2 d, ascertainment about 0.55, death ascertainment about 0.88. The GitHub releases could not be re-read this run because access was blocked.
- **Verheyden et al.**, medRxiv, posted 11 Sep: national Rt 0.94 (0.88–0.99) at 26 Aug; Nord-Kivu 1.10, Ituri 0.79. https://www.medrxiv.org/content/10.64898/2026.08.19.26360792v2.full
- **MMWR 75(35)**, 10 Sep, as cited in the 2026-09-22 run: 72% of validated alerts tested; 15–20% of cases were known contacts; 10.6 contacts per case.
- **Chamla et al.**, Lancet Infectious Diseases, June 2026: 12-week spillover probabilities (South Sudan 69%, Rwanda 8.6%, Burundi 2%). It predates 11 weeks of no exports and is used only as an outdated upper reference. https://www.thelancet.com/journals/laninf/article/PIIS1473-3099(26)00320-8/fulltext
- **Bloomberg**, 11 Sep: the Sud-Ubangi index case had travelled through Rwanda and Uganda. https://www.bloomberg.com/news/articles/2026-09-11/ebola-reaches-congo-s-sud-ubangi-after-patient-traveled-through-rwanda-uganda

**Where sources disagree:**
- The case and death counts agree to the digit across INSP, WHO AFRO SitRep 19, DON618 and ECDC on every matching date: 20, 23 and 26 Sep.
- Uganda's end-of-outbreak date is given as 25 Aug by ECDC, 27 Aug by WHO (the earlier run's reading) and 2 Sep by some press reports. It does not affect any value here, since what matters is that no case has occurred since July.
- WHO's 21-day comparison says Nord-Kivu is up 72.7%. The INSP weekly counts show Nord-Kivu falling: 242 → 144 → 116 over weeks 37–39. The 21-day window compares weeks 36–38 with weeks 33–35, so it still contains Nord-Kivu's early-September surge. INSP's weekly series is used for the current trend.

---

## 2. Collected data and anchor

### Daily series

All figures are confirmed only; DRC reports no probable cases or deaths.

| Date | Cumulative cases | Cumulative deaths | New cases | New deaths (community + CTE) |
|---|---|---|---|---|
| 13 Sep | 7,258 | 3,510 | 58 | 35 (23+12) |
| 14 Sep | 7,345 | 3,545 | 87 | 35 |
| 15 Sep | 7,404 | 3,577 | 59 | 32 |
| 16 Sep | 7,475 | 3,605 | 71 | 28 |
| 17 Sep | 7,541 | 3,639 | 66 | 34 |
| 18 Sep | 7,614 | 3,676 | 73 | 37 |
| 19 Sep | 7,672 | 3,699 | 58 | 23 |
| 20 Sep | 7,733 | 3,732 | 61 | 33 (22+11) |
| 21 Sep | 7,773 | 3,759 | 40 | 27 (14+13) |
| 22 Sep | 7,820 | 3,779 | 47 | 20 (13+7) |
| 23 Sep | 7,890 | 3,799 | 70 | 20 (11+9) |
| 24 Sep | 7,946 | 3,833 | 56 | 34 (23+11) |
| 25 Sep | 7,989 | 3,852 | 43 | 19 (10+9) |
| 26 Sep | 8,067 | 3,901 | 78 | 49 (34+15) |
| **27 Sep** | **8,116** | **3,924** | 49 | 23 (18+5) |

- **Zero silent revisions.** On all 15 days, the change in the cumulative count equals the stated 24-hour count for both metrics, and the provincial rows add up to the national total.
- **Anchor:** 8,116 confirmed cases and 3,924 confirmed deaths on 27 Sep (CFR 48.3%). No day is imputed.

### Weekly series

| Epi week | Week ending | Cases | Deaths | Log step, cases | Log step, deaths |
|---|---|---|---|---|---|
| wk36 | 6 Sep | 586 | 276 | | |
| wk37 | 13 Sep | 572 | 284 | −0.024 | +0.029 |
| wk38 | 20 Sep | 475 | 222 | −0.186 | −0.246 |
| wk39 | 27 Sep | 383 | 192 | −0.215 | −0.145 |

### Provinces, week 38 → week 39 (new cases)

| Province | Week 38 | Week 39 | Cumulative at 27 Sep (cases / deaths) |
|---|---|---|---|
| Ituri | 288 | 235 | 6,182 / 2,848 |
| Nord-Kivu | 144 | 116 | 1,541 / 914 |
| Haut-Uélé | 30 | 24 | 335 / 140 |
| Tshopo | 11 | 4 | 43 / 16 |
| Bas-Uélé | 2 | 3 | 10 / 4 |
| Sud-Ubangi | 0 | 1 | 2 / 1 |
| Sud-Kivu | 0 | 0 | 3 / 1 |

63 of 167 health zones are affected. The most recent new zone is Dungu (Haut-Uélé, on the South Sudan border), added 18 Sep.

### Signals beyond the counts

**Pointing to a genuine decline:**
- Positivity fell from 18.0% on 2,642 samples (week 38) to 13.8% on 2,777 samples (week 39). Sample volume rose while positivity fell, which a reporting artefact would not produce.
- Patients in isolation fell from about 905–938 to about 800.
- Nord-Kivu bed occupancy fell from 95% to 63% after new capacity opened (CTE Matanda, 21 Sep; 354 beds).
- The MoH states Rt < 1 (27 Sep), and medRxiv gives Rt 0.94 at 26 Aug.

**Pointing against a decline:**
- INSP's own assessment on 27 Sep: "sans preuve suffisante d'un ralentissement de la transmission".
- Mandima (Ituri) went from 12 to 61 cases a week; on 26 Sep, 20 of its 25 cases were community deaths.
- Contact follow-up fell from about 87–89% to 74.7–75.9%.
- Ituri has 9–25 failed swabs a day and about 19 unswabbed bodies.
- Security incidents: an armed attack at the Vulemba checkpoint killed a health worker; a politician was killed in Butembo; there is violence at Kigonze camp; the Avakubi checkpoint is closed; six Nia-Nia checkpoints stopped because staff were unpaid.
- The community death share rose from 28.6% to 32.1% of new cases.

**Pharmaceutical measures:** Ervebo (a vaccine against a different Ebola species, Zaire) is being given only in research studies to about 5,000 front-line workers. BDBV-specific vaccines are not before October–November, and there are no proven therapeutics. **No pharmaceutical effect on incidence is assumed within the window.**

---

## 3. Previous forecast vs observed (2026-09-22 run, +1 = week ending 27 Sep)

| Quantity | Median | 50% interval | 90% interval | Observed | Verdict |
|---|---|---|---|---|---|
| New cases, week 39 | 455 | 396–523 | 309–682 | **383** | Below the 50% interval, inside 90%; ratio 0.84 |
| New deaths, week 39 | 218 | 190–251 | 148–327 | **192** | Inside 50%; ratio 0.88 |
| Cumulative cases, 27 Sep | 8,182 | 8,123–8,250 | 8,036–8,409 | **8,116** | Just below the 50% interval |
| Cumulative deaths, 27 Sep | 3,948 | 3,920–3,981 | 3,878–4,057 | **3,924** | Inside 50% |

- **Imputed Sunday:** the previous run imputed 20 Sep as 55 cases / 31 deaths. N-0129 gives 61 / 33, so the imputation undershot by 6 / 2, after two earlier overshoots. The corrected week 38 is 475 / 222, not 469 / 220.
- **Turning points:** the previous run gave `continued_trend` (gentle decline) 0.60 for cases at +1. The observed net change from week 38 to week 39 was −19%, a continued decline, so the most likely category occurred.
- **Track record:** the median over-predicted weekly cases again. Across nine runs the realised/forecast ratio at +1 now has a geometric mean of about 0.91.

**What changed as a result:**
1. The previous run's damping judgement (holding the decline at ×0.97 a week) is replaced by a growth process that starts at −0.11 a week on the log scale (×0.90), about half the observed rate.
2. The model is now a simulation of daily reported counts in which the growth rate evolves week by week. Numbers and turning points both come from its paths, instead of multiplicative quantile factors typed by hand.
3. The +1 interval is widened relative to the model's first pass (`R0_SD` from 0.12 to 0.16), matching the empirical +1 log-sd of about 0.20.

---

## 4. Methods

Each subsection names the code function and the parameters (from `params_2026_09_30.py`) that produce the CSV values.

### 4.1 Numbers — `simulate_numbers()`

The model simulates 40,000 paths of daily reported confirmed counts from 28 Sep to 25 Oct.

**Level.** The expected number of daily cases on the anchor day is `LEVEL_MEDIAN` = 54.7 × e^(−0.05) = 52.0.
- 54.7 is the week-39 daily mean, which is centred 3.5 days before the anchor.
- At the observed decline of −0.20 a week the anchor-day level would be 49.5. Only half of that adjustment is applied, a damping judgement.
- Level uncertainty is lognormal with `LEVEL_SD` = 0.07.

**Growth.** The weekly log growth rate is r₀ ~ N(`R0_MEAN` = −0.11, `R0_SD` = 0.16). Each week it updates as r ← `R_REVERSION` (0.80) × r + N(0, `R_WEEK_SD` = 0.10).
- r₀ is about half the observed −0.20 a week because:
  - The series has reverted before: dips in weeks 34–35 were followed by a rebound in week 36.
  - Every run in this series has over-predicted the median.
  - There are specific upside risks: Mandima, falling contact follow-up and insecurity.
- r₀ stays negative because of the positivity, isolation-census and bed-occupancy evidence in section 2.
- The reversion toward zero lets the decline fade over the horizon (effective Rt drifting toward 1). The random walk produces the widening, right-skewed intervals.

**Daily noise.**
- Day-of-week effect `DOW_CASES`: Sunday 0.88; the other days 1.02 each.
- Negative binomial noise with `NB_K_CASES` = 20. Week-39 daily cases have mean 54.7 and sd 14.0, which implies k ≈ 21.
- **Backlog dumps:** each week there is a 5% chance (`P_BACKLOG`) of a one-day catch-up of up to 30% of a week's cases (`BACKLOG_FRAC`). Half of these also add post-mortem deaths at 0.4 of the case dump. This covers reconciliation pulses like the one on 22 Jul, even though none has occurred for about six weeks.

**Deaths.** Expected daily deaths = ρ × expected cases 3 days earlier (`DEATH_LAG`).
- About 32% of new cases are post-mortem confirmations that count as a case and a death on the same day, which keeps the effective lag short.
- ρ has median 0.48 (`RHO_MEDIAN`) with lognormal sd 0.07, and follows a random walk of 0.05 a week. The observed same-week death/case ratios were 0.471, 0.497, 0.467 and 0.501 (mean 0.484).
- Negative binomial noise with `NB_K_DEATHS` = 9 (week-39 deaths: mean 27.4, sd 10.6).

**Outputs.**
- `new` at +1 is the simulated 7-day sum from 28 Sep to 4 Oct (`days_from_anchor` = 7); `new` at +2 to +4 is each 7-day sum ending on the horizon date.
- `cumulative` = anchor + running sum on the same path, so cumulative and new come from one joint distribution.
- Quantiles are taken per horizon. At +1, cumulative quantiles equal anchor + new quantiles exactly.
- The writer enforces cumulative ≥ anchor and non-decreasing across horizons; this was never binding in practice.

**Result** (medians with 50% and 90% intervals):

| Horizon | New cases | Cumulative cases | New deaths | Cumulative deaths |
|---|---|---|---|---|
| +1 (4 Oct) | 344 [310–382; 267–444] | 8,460 [8,426–8,498; 8,383–8,560] | 170 [150–192; 125–228] | 4,094 |
| +2 (11 Oct) | 313 [261–376; 201–486] | 8,776 | 154 [130–184; 100–234] | 4,251 |
| +3 (18 Oct) | 290 [222–380; 150–560] | 9,068 | 142 [111–183; 76–262] | 4,396 |
| +4 (25 Oct) | 273 [192–391; 113–652] | 9,344 [9,126–9,629; 8,892–10,188] | 133 [95–187; 58–302] | 4,530 |

**How interval width changes with horizon.**
- For new cases, the 90% interval widens from ×0.78–1.29 of the median at +1 to ×0.41–2.39 at +4. The growth random walk compounds, and the log scale makes the interval right-skewed: a return above 500 a week stays within the 90% band, while an epidemic collapse below about 120 a week sits in the lower tail.
- For cumulative counts, relative width grows more slowly because each path sums its correlated weekly increments.
- Deaths have wider relative intervals than cases because their daily counts are more over-dispersed and the ratio ρ carries its own uncertainty.

**Consistency checks.**
- The implied cumulative CFR stays at 48.4–48.5% across horizons (`run_output`), coherent with the observed 48.3%.
- The median ratio of new deaths to new cases is 0.49 at every horizon.

### 4.2 Turning points — `classify()` on the same paths

**Current dynamics (week 39).**

| | Cases | Deaths |
|---|---|---|
| Weekly counts | 572 → 475 → 383 | 284 → 222 → 192 |
| Weekly log growth (`G_NOW`) | −0.20 (×0.82 a week) | −0.19 (−0.246 then −0.145) |
| Halving time | about 3.5 weeks | slightly slower |
| Crude Rt proxy (serial interval ≈ 2 weeks) | ≈ 0.82² ≈ 0.67–0.85 | — |

Crude Rt proxy: with a serial interval of about 2 weeks, Rt ≈ exp(2 × (−0.20)) ≈ 0.67. With the positivity-corrected, damped r₀ of −0.11 it is ≈ 0.80. Published estimates are the MoH's "< 1" and medRxiv's 0.94 (at 26 Aug).

The current regime (`CURRENT_REGIME`) is **decline** for both metrics.

**Classification.** Each simulated path is classified from the net log change L = log(7-day count at horizon k / week-39 count), where week 39 = 383 cases or 192 deaths:

| Regime | Condition |
|---|---|
| `plateau` | \|L\| ≤ 0.10 (`TP_PLATEAU_BAND`, about ±10%). This also covers down-then-up paths that end near zero net change. |
| `reacceleration` | L > +0.10: a net rise, i.e. a rebound. |
| `peak_decline` | L < k × G_NOW − 0.25 (`TP_STEEP_EXTRA`): a new, markedly steeper collapse. In a decline regime, an ordinary sustained decline is the continued trend, so only a break to a steeper decline counts as a change. |
| `continued_trend` | Any other net decline. |

- The regime is decided by the endpoint only. Each metric is classified on its own series.
- Probabilities are the share of the 40,000 paths in each regime. `plateau`, `peak_decline` and `reacceleration` are rounded to 2 decimals; `any_substantial_change` is their sum and `continued_trend` = 1 − `any_substantial_change`, so both identities hold exactly.

**Result:**

| Metric | Horizon | continued_trend | plateau | peak_decline | reacceleration | any_substantial_change |
|---|---|---|---|---|---|---|
| Cases | +1 | 0.51 | 0.39 | 0.01 | 0.09 | 0.49 |
| Cases | +2 | 0.60 | 0.22 | 0.05 | 0.13 | 0.40 |
| Cases | +3 | 0.59 | 0.16 | 0.08 | 0.17 | 0.41 |
| Cases | +4 | 0.59 | 0.12 | 0.09 | 0.20 | 0.41 |
| Deaths | +1 | 0.49 | 0.36 | 0.04 | 0.11 | 0.51 |
| Deaths | +2 | 0.61 | 0.22 | 0.06 | 0.11 | 0.39 |
| Deaths | +3 | 0.62 | 0.16 | 0.08 | 0.14 | 0.38 |
| Deaths | +4 | 0.61 | 0.12 | 0.10 | 0.17 | 0.39 |

**Reading the probabilities.**
- At +1 the median path (344 cases, L = −0.11) sits right at the plateau boundary, so plateau is large: one week of a damped decline is hard to tell apart from flat.
- At longer horizons the decline accumulates, so plateau shrinks, while the growth random walk makes both tails heavier: `reacceleration` rises to 0.20 and `peak_decline` to 0.09.
- The probabilities are not monotone across horizons, which is expected for point-in-time regimes.
- Deaths have a higher plateau share at +1 than cases. Death counts are noisier, and deaths lag cases by 3 days, so part of the case decline has not yet reached the death series.

### 4.3 Spillover — `spillover()`

**Hazard.** Each neighbour i has a weekly hazard of at least one officially confirmed BDBV case, `weekly_hazard`_i, set at the week-39 DRC incidence.
- On each simulated path the hazard is multiplied by (DRC 7-day count / 383)^`elasticity`_i. This is how the Numbers and turning-point trajectory enters the spillover probabilities.
- It is also multiplied by an own lognormal frailty (sd 0.7–0.8) and a **shared** lognormal frailty (`SPILL_COMMON_SD` = 0.6), which represents a region-wide travel or surveillance shock.
- P(imported by k) = 1 − exp(−cumulative hazard), evaluated path by path.

**Local transmission** requires an import together with onward transmission, which happens with probability `p_local_given_import`. 70% of the local hazard must come from imports seeded one week earlier (`local_lag_weight`), which reflects the generation time. This keeps local ≤ imported on every path.

**`ANY_NEIGHBOUR` and dependence.** `ANY_NEIGHBOUR` is the share of paths on which at least one neighbour has the event.
- The dependence comes only from the shared DRC trajectory and the common frailty; conditional on those, countries are independent. That puts `ANY_NEIGHBOUR` slightly below the independence value.
- The result is clipped to the bounds [max pᵢ, Σ pᵢ] of the rounded per-country values; the clip is needed only for tiny local-transmission values at +1.
- Justification for positive dependence: every neighbour's risk rises and falls with the same DRC epidemic, and with shared regional factors such as the WHO risk tier and screening.

**Calibration of the base rate.**
- In this outbreak Uganda received 15 imported cases (plus 5 local) from May to July, all at the start.
- Since mid-July, about 11 weeks, no confirmed case has occurred in any neighbour while DRC reported 400–640 cases a week.
- Across past eastern-DRC Ebola outbreaks (2018–20 Kivu), only Uganda ever received exports: 4 cases.
- Active surveillance is finding nothing: South Sudan had 41 alerts, all negative; Burundi tested 7 samples in the week of 7–13 Sep, all negative; Uganda has had no alerts. There were no suspected or confirmed cases in any neighbour from 15 to 30 Sep.
- Zero events in about 11 weeks bounds the pooled weekly hazard to well under 0.1. The pooled weekly hazard used here is about 0.07 across all nine.

**Per-country drivers.**

| Neighbour | Weekly hazard | Elasticity | p(local \| import) | Drivers |
|---|---|---|---|---|
| Uganda | 0.020 | 1.0 | 0.45 | Nord-Kivu (116 cases/wk, Beni/Butembo) fronts the Kasindi–Mpondwe corridor, the busiest crossing. It is the only realised precedent, and it had local spread in 2026. A body arriving from Uganda was intercepted and not swabbed on 26 Sep (INSP N-0135). Its own dashboard has been silent since 28 Jul. Held down because Nord-Kivu is falling. |
| South Sudan | 0.011 | 0.6 | 0.45 | Dungu, a new zone since 18 Sep, and Pawa/Isiro in Haut-Uélé (24 cases/wk). The WHO invasion-risk list includes zones toward South Sudan. Weak health system; active screening (1.1 million travellers screened). |
| CAR | 0.008 | 0.6 | 0.45 | Bas-Uélé (3/wk) and Haut-Uélé salient; Sud-Ubangi (Bulu, 2 cases) river corridor. Weak surveillance. |
| Rwanda | 0.009 | 1.0 | 0.30 | Goma–Gisenyi volume. Nord-Kivu's active zones are mostly in the north (Beni/Butembo), far from Goma. High preparedness (readiness score about 94%) and entry restrictions. The Sud-Ubangi index case's transit was about 2 months before death, so it is not a live exposure. |
| Republic of the Congo | 0.006 | 0.5 | 0.40 | Sud-Ubangi's second case (22 Sep, Bulu) on the Ubangi river border; INSP flags the river corridor. |
| Burundi | 0.006 | 0.8 | 0.35 | Sud-Kivu quiet (3 cases total, none recently). Uvira–Bujumbura corridor. 7 alerts, all negative. |
| Tanzania | 0.003 | 0.8 | 0.30 | Lake Tanganyika only. |
| Zambia | 0.002 | 0.5 | 0.30 | Border 1,500+ km from active zones. |
| Angola | 0.002 | 0.5 | 0.30 | Border 1,500+ km from active zones. |

Elasticity is lower for countries whose border provinces (Haut-Uélé, Bas-Uélé, Sud-Ubangi) are not driving the national trend.

**Drivers not assessed:**
- Informal crossing volumes.
- Uganda's current surveillance output (nothing published since 28 Jul).
- CAR and Republic of the Congo alert data.
- Displacement flows from the Kigonze camp.
- Undetected chains in Mandima (Ituri), which is about 80 km from Uganda.

**Result** (cumulative probability at +4): Uganda 0.062 imported / 0.024 local; South Sudan 0.037 / 0.014; `ANY_NEIGHBOUR` 0.195 / 0.071. The +1 to +4 values are in the CSV and `run_output`.

These are below the 2026-09-22 run (Uganda 0.09 at +4), because DRC incidence fell a further 19% and the model now ties hazard to the simulated trajectory.

### 4.4 Underreporting — `reporting_rate_draws()`

The reporting rate is the share of true cases (by onset) or deaths (by date of death) up to the anchor that will ever be reported as confirmed.

**Pooling.** Each signal is expressed as a rate on the logit scale with a reliability sd. The signals are pooled by precision, and the pooled sd is inflated by a structural sd for shared bias (`REPORTING_STRUCT_SD`: 0.30 for cases, 0.35 for deaths). The result is one logit-normal distribution per metric. `underreporting_rate` = 1 − rate and `underreporting_factor` = 1 / rate are taken on the same quantiles in reverse order, so medians map to medians and bounds swap sides.

**Case signals:**

| Signal | Rate | Logit sd | Basis |
|---|---|---|---|
| CFR consistency | 0.43 | 0.45 | Observed CFR 48.3% against a true CFR of about 30–35% (health workers 47/202 = 23%, in-facility 28–35%, historical BDBV 30–50%). With deaths ascertained at about 0.65, cases are at about 0.65 × 0.32 / 0.483 ≈ 0.43. |
| Surveillance process | 0.40 | 0.55 | 72% of validated alerts tested; 15–20% of cases were known contacts; about 30,000 contacts listed against about 420,000 expected (Kaseya); only 35% of suspects isolated within 24 h. |
| Model posterior | 0.55 | 0.60 | epiforecasts: infections 1.5–2.9 times confirmed. Down-weighted because that model's case stream has over-predicted. |
| Post-mortem share | 0.40 | 0.60 | 32% of week-39 new cases were found only as corpses, which implies many surviving cases are missed. |

Result for cases: logit mean −0.239, sd 0.403 → **median 0.440** (90% 0.288–0.605), factor 2.28 (1.65–3.48).

**Death signals:**

| Signal | Rate | Logit sd | Basis |
|---|---|---|---|
| Swab coverage | 0.63 | 0.45 | Ituri has 9–25 failed swabs a day and about 19 unswabbed bodies, against about 18 positive community deaths a day nationally. 13% of death alerts had no safe burial. Deaths never alerted at all, in insecure zones or through family refusals, are also missing. |
| Model death ascertainment | 0.85 | 0.70 | Likely optimistic. |
| CFR consistency | 0.64 | 0.50 | |

Result for deaths: **median 0.683** (90% 0.503–0.822), factor 1.46 (1.22–1.99).

**Implied true burden and the CFR check:**
- True cases ≈ 8,116 / 0.44 ≈ 18,400; true deaths ≈ 3,924 / 0.683 ≈ 5,750.
- Implied true CFR ≈ 31%, consistent with the health-worker and in-facility CFRs and with historical BDBV. This coherence check is why the two rates are paired as they are.
- The deaths/cases reporting-rate ratio is 1.55, against 1.57 in the previous run.
- Compared with the previous run (0.415 / 0.650), both rates are slightly higher because of the pooling and the added health-worker CFR evidence. Rising unswabbed bodies and falling contact follow-up hold them back.

**Signals not assessed:**
- Seroprevalence (no survey exists).
- Suspected cases never tested: INSP stopped publishing suspects on 6 Aug.
- Care-seeking in insecure areas, which cannot be quantified.

### 4.5 Late reporting — `late_reporting_draws()`

**Cohort:** cases with onset (or deaths occurring) from 21 to 27 Sep that will **eventually** be reported. Never-reported cases belong to underreporting.

**Delay and scenarios.** The delay runs from onset (or death) to the INSP report date; a SitRep is dated to the day of confirmation, so the roughly 2-day publication lag is not part of this delay.
- Each scenario draws a gamma body with uncertain mean (lognormal sd `mean_logsd`), a mixture weight for a long tail representing dragged backlog (`tail_beta`), and a tail mean.
- The cohort's onsets are weighted within the week by the declining incidence (`COHORT_WEEKLY_GROWTH` = −0.20).
- On each scenario: `unreported_this_week` = 1 − F(time to 27 Sep); `late_+k` = F(+7k) − F(+7(k−1)); `still_+k` = 1 − F(+7k). The identities hold to about 4e-16 on every scenario (`run_output`). Quantiles are taken across scenarios, so the median identity holds only approximately: residual +0.009 for cases and +0.005 for deaths.

**Parameters:**
- **Cases:** body mean 6.8 d, cv 0.65, tail weight Beta(2,28) (about 7%), tail mean 24 d. This is based on epiforecasts' onset-to-confirmation of about 7.2 d and 7-day share of about 0.56, and on same-day lab turnaround in every province.
- **Deaths:** body mean 2.6 d, cv 0.9, tail Beta(2,22), tail mean 18 d. Deaths of confirmed patients in treatment centres are reported the same day. Community deaths are swabbed within 1–2 days and resulted within 1–2 days. The EDS "reports de la veille" and re-attempted failed swabs form the tail.

**Change from the previous run:** the 2026-09-22 run treated deaths as slower than cases and folded the reporting rate into these fractions. This run follows the spec: fractions are of the eventually-reported cohort, and death-date-to-report is modelled as the shorter delay.

**Result** (medians):

| Metric | unreported_this_week | late +1 / +2 / +3 / +4 | still unreported +1 / +2 / +3 / +4 |
|---|---|---|---|
| Cases | 0.742 | 0.510 / 0.161 / 0.035 / 0.011 | 0.226 / 0.065 / 0.028 / 0.016 |
| Deaths | 0.385 | 0.318 / 0.033 / 0.012 / 0.007 | 0.064 / 0.029 / 0.017 / 0.010 |

**Signals not assessed:** the onset-date epidemic curve (INSP shows only a rolling 21-day chart with no n), current model delay posteriors (GitHub blocked), and the size of the EDS queue on 27 Sep.

---

## 5. Cross-deliverable reconciliation

1. **Numbers and turning points.**
   - The regime probabilities are shares of the same 40,000 paths that produce the Numbers quantiles; only the median is not classified separately.
   - Consistency: P(7-day count at +4 below 383 × e^−0.1 = 347) = continued_trend + peak_decline = 0.68 for cases, and the median new count at +4 (273) sits inside continued_trend.
   - Reacceleration at +4 (0.20) matches the upper tail of new cases: hi60 at +4 ≈ 425 > 423 = 383 × e^0.1.

2. **Numbers and underreporting.**
   - **Stable ascertainment is assumed over the window**, so the Numbers forecast reported counts directly and the reporting rate does not rescale them.
   - The reported death/case ratio is held at about 0.49, which equals the true CFR (about 0.31) × (death rate 0.683 / case rate 0.44 = 1.55) ≈ 0.48. The two deliverables therefore agree on the reported CFR.
   - Upside risk to ascertainment (rising unswabbed bodies, falling contact follow-up) is not in the median; it enters only through the Numbers uncertainty.

3. **Late reporting and underreporting.** The two partition the missing reports. The implied share of the cohort's true cases reported by +k is `reporting_rate × (1 − still_+k)`:
   - Cases: 0.44 × (1 − still) = 0.340 / 0.411 / 0.427 / 0.433 at +1 to +4, converging to the 0.44 reporting rate.
   - Deaths: 0.639 / 0.663 / 0.672 / 0.676, converging to 0.683.
   - This is plausible: about a third of true week-39 cases are confirmed within a week of the week's end, and nearly all eventual reports arrive by +2. It is consistent with same-day lab turnaround and a roughly 7-day onset-to-confirmation delay.

4. **Late reporting and numbers.**
   - The Numbers series is on report date. Late reports of week-39 onsets (51% of the cohort's eventual reports arrive in the week to 4 Oct) are already part of the +1 count.
   - Because incidence is falling, the backlog from a larger earlier cohort flows into the next week's reports. That is why the +1 median (344) declines by less than the incidence trend alone would suggest.
   - The week-39 fall is **not** read as a truncation artefact. There were zero retrospective revisions on 15 days, and cases are counted on confirmation date, so a completed report week does not fill in later.
   - The 5% weekly backlog-dump scenario in Numbers is the only allowance for a reconciliation pulse. Its probability is kept small because no dump has happened since mid-August.

5. **Spillover and the rest.**
   - Same anchor (27 Sep) and the same hotspot reading: Ituri (Mandima rising) and Nord-Kivu (falling), with small Haut-Uélé, Bas-Uélé and Sud-Ubangi foci.
   - The spillover hazard is scaled path by path by the simulated DRC 7-day count, with elasticity 1.0 for the Nord-Kivu-facing neighbours (Uganda, Rwanda) and 0.5–0.8 for the rest.
   - On reacceleration paths (20% at +4), the hazard rises with the DRC 7-day count, so Uganda's and Rwanda's import probabilities rise one-for-one with DRC incidence (elasticity 1.0); the other neighbours respond less than proportionally.

---

## 6. Self-check (from `validate_output_2026-09-30.txt`)

**ALL CHECKS PASSED.**

- **Headers:** match the spec exactly.
- **Row counts:** 16 / 40 / 80 / 6 / 18.
- **Numbers:**
  - All quantiles are ordered, non-negative integers.
  - +1 cumulative equals anchor + new at every quantile (implied anchors 8,116 / 3,924).
  - Cumulative counts are ≥ anchor and non-decreasing across horizons.
- **Turning points:** continued + any = 1 and any = plateau + peak_decline + reacceleration exactly.
- **Spillover:**
  - Non-decreasing across horizons; local ≤ imported everywhere.
  - max pᵢ ≤ ANY ≤ min(1, Σ pᵢ) for both events at all horizons; probabilities to 3 decimals.
- **Underreporting:**
  - Transforms are exact to rounding, with bounds swapped.
  - Rates are in (0, 1]; rates to 3 decimals, factors to 2.
- **Late reporting:**
  - All quantiles are ordered and in [0, 1].
  - still_unreported ≤ unreported_this_week and non-increasing in k at every quantile level.
  - The scenario identities are exact.
- **Shared frame:** `forecast_date`, `anchor_date`, `horizon`, `horizon_date` and `days_from_anchor` are identical across Numbers, Turning points and Spillover. `anchor_date` 2026-09-27 is used in all five files, and `current_week_ending` is 2026-09-27.

---

## 7. Summary

DRC's reported Bundibugyo outbreak reached 8,116 confirmed cases and 3,924 confirmed deaths on 27 Sep (INSP N-0136, matching WHO AFRO and ECDC). Weekly cases fell for a second week (572 → 475 → 383) while test positivity dropped and sample volume rose, which indicates a genuine but fragile decline.

The model continues the decline at about half its observed pace, with growth-rate uncertainty compounding over time:
- New cases: a median of 344 in the week to 4 Oct (90% 267–444), falling to 273 by the week to 25 Oct (90% 113–652).
- Cumulative cases on 25 Oct: 9,344 (90% 8,892–10,188).
- Deaths track cases at a ratio of about 0.49.

On the turning points, a continued decline is the most likely regime (about 0.6 at +2 to +4). Plateau is about 0.4 at +1, and reacceleration rises to 0.20 by +4, reflecting Mandima, falling contact follow-up and insecurity in Nord-Kivu.

Spillover to any neighbour within four weeks is about 0.20 for an imported case and 0.07 for local transmission, led by Uganda and South Sudan. The reporting rate is estimated at about 0.44 for cases and 0.68 for deaths, which implies a true CFR of about 31%. About 74% of week-39 onsets were not yet reported by 27 Sep, and nearly all eventual reports arrive within two weeks.

All five deliverables come from one set of documented parameters and code, and the reconciliations above hold.
