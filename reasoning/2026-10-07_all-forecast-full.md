# BDBV DRC forecast — forecast_date 2026-10-07 (all five deliverables)

- **Information cutoff:** 2026-10-07.
- **Anchor:** **2026-10-04**, from INSP SitRep N-0143, the last day of epi week 40.
- **Horizon dates:**

  | Horizon | Date | Days from anchor |
  |---|---|---|
  | +1 | 2026-10-11 | 7 |
  | +2 | 2026-10-18 | 14 |
  | +3 | 2026-10-25 | 21 |
  | +4 | 2026-11-01 | 28 |

- **Late-reporting cohort:** `current_week_ending` 2026-10-04, covering onsets and deaths from 28 Sep to 4 Oct.
- **Country code:** `DRC`.
- **Neighbour set (9, unchanged):** Uganda, South Sudan, Central African Republic, Rwanda, Republic of the Congo, Burundi, Tanzania, Zambia, Angola, plus `ANY_NEIGHBOUR`.

| Deliverable | File | Rows |
|---|---|---|
| Numbers | `forecasts/all/numbers/2026-10-07_full.csv` | 16 |
| Turning points | `forecasts/all/turning_points/2026-10-07_full.csv` | 40 |
| Spillover | `forecasts/all/spread/2026-10-07_full.csv` | 80 |
| Underreporting | `forecasts/all/underreporting/2026-10-07_full.csv` | 6 |
| Late reporting | `forecasts/all/future_underreporting/2026-10-07_full.csv` | 18 |

**Code** is in `reasoning/code/`:
- `forecast_model.py` is the model and CSV writer. This run adds one feature: `SPILL_EXTRA_EVENTS`, one-off exposure events in the spillover model.
- `params_2026_10_07.py` holds every judgment call as a named, commented constant.
- `validate.py` is the self-check.
- The captured outputs are `run_output_2026-10-07.txt` and `validate_output_2026-10-07.txt`.

To reproduce:

```sh
python3 reasoning/code/forecast_model.py 2026-10-07 && python3 reasoning/code/validate.py 2026-10-07
```

The run needs numpy and scipy. The seed is fixed (20261007), so it is deterministic.

**Data** is in `reasoning/data/`:
- `insp_daily.csv` and `insp_provinces.csv` now run to 4 Oct.
- `insp_notes.md` has a new section for N-0137 to N-0143.
- `secondary_evidence.md` has a new section, "Update collected 2026-10-07".

---

## 1. Sources (URL, publication date, data date)

### Primary series: INSP DRC daily SitReps "MVE BDB"

These are scored against. Upload times come from `https://insp.cd/wp-json/wp/v2/media`. This week the PDFs downloaded directly with curl; there was no bot check.

| Data date | SitRep | URL | Uploaded (UTC) |
|---|---|---|---|
| 21–27 Sep | N-0130–0136 | see `reasoning/2026-09-30_all-forecast-full.md` §1 | 22–29 Sep |
| 28 Sep | N-0137 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_137_28_09_2026.pdf | 2026-10-01 04:42 |
| 29 Sep | N-0138 | …/2026/10/SitRep_MVEBDB_138_29_09_2026.pdf | 2026-10-01 04:43 |
| 30 Sep | N-0139 | …/2026/10/SitRep_MVEBDB_139_30_09_2026.pdf | 2026-10-02 22:30 |
| 1 Oct | N-0140 | …/2026/10/SitRep_MVEBDB_140_01_10_2026.pdf | 2026-10-02 22:32 |
| 2 Oct | N-0141 | …/2026/10/SitRep_MVEBDB_141_02_10_2026.pdf (title wrongly says 01/10) | 2026-10-04 09:20 |
| 3 Oct | N-0142 | **never uploaded**; the URL returns 404 | — |
| 4 Oct | N-0143 | …/2026/10/SitRep_MVEBDB_143_04_10_2026.pdf | 2026-10-06 09:23 |

**How 3 Oct is filled in.** The 3 Oct day is derived from N-0143: 8,603 − 59 new = 8,544 cumulative cases, and 4,148 − 34 = 4,114 cumulative deaths. That means 3 Oct = +102 cases and +34 deaths. The same figures appear in:
- RT en français, 5 Oct: https://rtenfrancais.tv/afrique/138718-ebola-autorites-medicales-congolaises-font-etat-plus-8500-cas-confirmes-et-plus-4100-morts
- UN News FR, 5 Oct: https://news.un.org/fr/story/2026/10/1159613
- CIDRAP, 6 Oct: https://www.cidrap.umn.edu/ebola/dr-congo-ebola-cases-grow-deaths-top-4000-officials-struggle-ascertain-numbers-trends

N-0144 (5 Oct) was not published by the cutoff.

### Secondary sources (details and quotes in `secondary_evidence.md` §U0–U11)

- **ECDC live page**, updated 6 Oct: https://www.ecdc.europa.eu/en/ebola-outbreak-democratic-republic-congo-and-uganda. It gives data to 4 Oct, **8,603 / 4,148**, which matches INSP exactly. It notes "data under continuous review and harmonisation".
- **ECDC CDTR week 40**, published 2 Oct, data to 29 Sep: https://www.ecdc.europa.eu/en/publications-data/communicable-disease-threats-report-26-september-2-october-week-40. It says it is "likely that the outbreak is larger than is currently being reported."
- **WHO AFRO**: no SitRep 20 or 21 and no new DON by the cutoff. The latest is still SitRep 19 (data to 20 Sep), cited in the 2026-09-30 run.
- **WHO AFRO Kenya**, 6 Oct: https://afro.who.int/countries/kenya/news/kenya-confirms-first-imported-bundibugyo-virus-disease-case-who-supports-control-efforts. Kenya confirmed its first imported case. The patient crossed from DRC into Uganda by road "through Beni" on 2 Oct, flew Entebbe→Nairobi on 3 Oct and died on 5 Oct.
  - Further reporting:
    - Al Jazeera, 6 Oct: https://www.aljazeera.com/news/2026/10/6/kenya-confirms-first-ebola-case-after-patient-from-dr-congo-dies-in-nairobi
    - CIDRAP, 6 Oct: https://www.cidrap.umn.edu/ebola/kenya-reports-its-first-ebola-case-man-who-died-after-arriving-dr-congo
    - ABC News, 6 Oct: https://abcnews.com/amp/International/kenya-records-1st-ebola-death-after-man-travels/story?id=137032067. It gives the origin as Buta, which conflicts with Beni.
  - Uganda's response: Daily Monitor, 6 Oct, https://www.monitor.co.ug/uganda/news/national/uganda-calls-for-calm-as-kenyan-ebola-patient-passes-through-kampala-5622274
- **Africa CDC briefing**, 1 Oct (Mankoula), as reported by Xinhua on 1 Oct: https://english.news.cn/africa/20261001/f3653305da3047b786469b0fd93127ed/c.html.
  - "Falling in this curve doesn't mean that the outbreak is totally under control."
  - The curve has plateaued for 4–5 weeks.
  - About 23% of expected contacts are listed.
  - About 80% of new cases arise outside contact lists.
- **DRC Minister of Health Kamba**, 2–3 Oct, said "the peak is behind us": Radio Okapi, 3 Oct, https://www.radiookapi.net/2026/10/03/actualite/sante/ebola-baisse-du-nombre-de-nouveaux-cas-assure-le-ministre-de-la-sante
- **Radio Okapi**, 5 Oct: 18 deaths in two days at Biakato (Mandima), with no lab nearby. https://www.radiookapi.net/2026/10/05/actualite/sante/ebola-en-ituri-18-nouveaux-deces-enregistres-en-deux-jours-biakato
- **MSF**, 5 Oct, "megafire in North Kivu": Nord-Kivu has about 40% of new cases, and 34% of confirmed patients are in non-specialised facilities. https://www.msf.org/ebola-disease-outbreak-spreads-megafire-north-kivu
- **UN News FR**, 1 Oct: the Kigonze camp Ebola transit centre was burned on 30 Sep. https://news.un.org/fr/story/2026/10/1159585
- **actualite.cd**:
  - 29 Sep: a Kisangani hospital closed after staff infections. https://actualite.cd/2026/09/29/kisangani-une-ecole-maternelle-et-un-hopital-fermes-momentanement-apres-des-cas
  - 1 Oct: a governance and funding watchdog. https://actualite.cd/2026/10/01/ebola-en-ituri-le-cdcrn-alerte-sur-la-gouvernance-de-la-riposte-et-evoque-des
- **epiforecasts BVDOutbreakSize v3**, updated 1 Oct, data to 27 Sep: https://epiforecasts.io/BVDOutbreakSize/v3/estimates/summary
  - National Rt 60% CrI 0.67–0.93 (90% 0.56–1.05).
  - Reporting fraction 60% CrI 0.42–0.65 (90% 0.35–0.80).
  - Infections 1.5–3.1 times confirmed cases.
  - Death ascertainment 0.78–0.95.
  - About 50% of eventual reports arrive within 7 days of onset.
  - Mandima Rt 1.06–2.16, with P(Rt > 1) = 97%.
  - Its week-40 forecast was 446 cases (90% 312–615) and 238 deaths (177–309); both observed values fall inside.
- **Tanzania**: tanzaniainsight.com claimed a Mwanza case on 6 Oct. WHO, ECDC and the wire services do not corroborate it, so it is treated as unverified and not used. https://tanzaniainsight.com/tanzania-on-high-alert-after-first-ebola-case-confirmed/

### Where sources disagree

- **Counts:** INSP and ECDC agree to the digit on 4 Oct. WHO has not published since 20 Sep.
- **The Kenyan patient's origin:** WHO and CIDRAP say Beni; ABC says Buta (Bas-Uélé). WHO is the more authoritative source, so the Beni corridor is used. If Buta is right, there is an undetected chain in Bas-Uélé. That would raise the CAR risk; it is not modelled, and is noted as a driver that was not assessed.
- **The trend:** the MoH says "peak behind us". INSP's own daily text says "transmission communautaire active et soutenue". The INSP counts show week 40 up 27%. The counts are used.

---

## 2. Collected data and anchor

All figures are confirmed only. "Community" deaths are confirmed by post-mortem swab; "CTE" deaths occur in treatment centres.

| Date | Cum cases | Cum deaths | New cases | New deaths (community/CTE) | Positivity | Contacts % |
|---|---|---|---|---|---|---|
| 27 Sep | 8,116 | 3,924 | 49 | 23 (18/5) | 18.1% | 75.9 |
| 28 Sep | 8,171 | 3,954 | 55 | 30 (17/13) | 14.5% | 82.0 |
| 29 Sep | 8,224 | 3,982 | 53 | 28 (22/6) | 16.2% | 78.7 |
| 30 Sep | 8,300 | 4,018 | 76 | 36 (28/8) | 16.0% | 80.6 |
| 1 Oct | 8,376 | 4,042 | 76 | 24 (19/5) | 16.8% | 81.3 |
| 2 Oct | 8,442 | 4,080 | 66 | 38 (22/16) | 20.4% | 73.1 |
| 3 Oct* | 8,544 | 4,114 | 102 | 34 (split not available) | – | 73.8 |
| **4 Oct** | **8,603** | **4,148** | 59 | 34 (23/11) | 17.8% | 79.7 |

\*3 Oct is derived from N-0143; see §1.

**Checks on the daily data:**
- On every published day the change in the cumulative count equals the stated 24-hour count, and the provinces add up to the national total.
- The only inconsistency is a re-attribution of Ituri deaths between the Bunia and Rwampara health zones (29 Sep–1 Oct). Provincial totals are unaffected.
- The 102 cases on 3 Oct are the highest single day since mid-September and fall on the one day whose SitRep was never published. Part of it may be catch-up, but nothing in N-0143 says so. The judgment `BACKLOG_ADJ_3OCT = 25` treats 25 of those cases as non-recurring when setting the level.

**Anchor:** 8,603 confirmed cases and 4,148 confirmed deaths on 4 Oct 2026 (CFR 48.2%).

**Weekly series (INSP):**

| Epi week | 30–37 | 38 | 39 | 40 |
|---|---|---|---|---|
| Cases | 567, 540, 579, 640, 563, 516, 586, 572 | 475 | 383 | **487** |
| Deaths | (wk37: 284) | 222 | 192 | **224** |
| Weekly log step, cases | | −0.186 | −0.215 | **+0.241** |
| Weekly log step, deaths | | −0.246 | −0.145 | **+0.154** |

**Provinces, week 39 → week 40 (new cases):**
- Ituri: 235 → 268 (+14%).
- Nord-Kivu: **116 → 188 (+62%)**.
- Haut-Uélé: 24 → 24.
- Tshopo: 4 → 7.
- Bas-Uélé: 3 → 0.
- Sud-Ubangi: 1 → 0.
- Sud-Kivu: 0 → 0.

**Health zones, week 39 → week 40:**
- Bunia 43 → 74.
- Katwa 15 → 41.
- Mandima 61 → 56.
- Beni 56 → 56.
- Rwampara 25 → 35.
- Butembo 23.
- Musienene 16.
- Mabalako 15.

**Geography:**
- New health zone **Alimbongo** (Nord-Kivu, southern Lubero), with 4 cases on 2 Oct, brings the total to 64 of 167. Kayna went from 1 to 3 cases. Both point to spread south toward Rutshuru and Goma.
- Positivity rose from 13.8% to 16.8%.
- Contact follow-up held at 73–82%.
- The isolation census was 759–896.
- Community-death share of new cases rose from 32% to 34%.

**Response deteriorations:**
- Ervebo stock-out in Ituri from 30 Sep, with ring vaccination halted.
- Checkpoint attacks at Zunguluka (3 Oct) and Maboya.
- Ring teams on strike in Bunia.
- Fataki/Djugu samples blocked from Bunia since 27 Sep.
- Kigonze transit centre burned (30 Sep).
- SE38 profile: suspect testing coverage below 75%, and below 25% in Nord-Kivu.
- Unswabbed bodies in Ituri: 10–27 a day.

---

## 3. Previous forecast vs observed (2026-09-30 run, +1 = week ending 4 Oct)

| Quantity | Forecast median | 50% interval | 90% interval | Observed | Verdict |
|---|---|---|---|---|---|
| New cases, week 40 | 344 | 310–382 | 267–444 | **487** | **Above the 90% interval**; ratio 1.42 |
| New deaths, week 40 | 170 | 150–192 | 125–228 | **224** | Between hi80 (214) and hi90 (228) |
| Cumulative cases, 4 Oct | 8,460 | 8,426–8,498 | 8,383–8,560 | **8,603** | Above the 90% interval |
| Cumulative deaths, 4 Oct | 4,094 | 4,074–4,116 | 4,049–4,152 | **4,148** | Inside the 90% interval |
| Turning point, cases +1 | continued 0.51, plateau 0.39, reacceleration 0.09 | | | L = log(487/383) = +0.24, i.e. **reacceleration** | Probability assigned 0.09 |
| Turning point, deaths +1 | reacceleration 0.11 | | | L = +0.15, i.e. **reacceleration** | Probability assigned 0.11 |
| Spillover | ANY imported +1: 0.073 | | | No neighbour case. Kenya is not in the neighbour set. | Consistent |

**Diagnosis.** The 2026-09-30 run extrapolated a two-week decline at half its pace. It treated the 383 in week 39 as a new lower level, when the longer record showed an eight-week plateau of 516–640 with repeated dip-and-rebound cycles. epiforecasts v3, which pooled a longer history, predicted 446 (312–615) and contained the outcome. Over ten resolved runs the +1 realised/forecast log errors now have sd ≈ 0.22, and the median errors alternate in sign.

**Changes made in response:**
1. The trend is no longer extrapolated from the last steps. The starting growth `R0_MEAN = +0.04` is only weakly positive. The anchor level is the week-40 mean less the possible 3 Oct catch-up. The model mean-reverts toward zero growth, which reproduces the long plateau.
2. `R0_SD` rises from 0.16 to 0.18. A first pass at 0.20 produced a +4 90% band of ×0.36–2.8, which was judged too wide against ten weeks inside 383–640.
3. `P_BACKLOG` rises from 0.05 to 0.07, because of the unpublished-SitRep spike.
4. The turning-point regime is re-read as **growth (rebound)**; see §4.2.

---

## 4. Methods

The model is `reasoning/code/forecast_model.py`, unchanged from the 2026-09-30 run except for `SPILL_EXTRA_EVENTS`. Parameters are in `params_2026_10_07.py`.

### 4.1 Numbers — `simulate_numbers()`

The model simulates 40,000 paths of daily reported confirmed counts from 5 Oct to 1 Nov.

**Level.** `LEVEL_MEDIAN` = (487 − 25) / 7 × e^{0.025} = 67.7 cases a day.
- 25 is `BACKLOG_ADJ_3OCT`.
- e^{0.025} moves the week's centre (3.5 days before the anchor) forward at a damped +0.05 a week.
- Level uncertainty is lognormal with `LEVEL_SD` 0.08.

**Growth.** The starting weekly log growth is r₀ ~ N(`R0_MEAN` +0.04, `R0_SD` 0.18). Each week it updates as r ← 0.80 r + N(0, 0.11).

**Why r₀ is +0.04 rather than the observed +0.24.**

Against stronger growth:
- Weeks 30–37 held a 516–640 plateau, and the series has already shown two dip-and-rebound cycles.
- Ituri rose only 14%.
- Part of the jump may be 3 Oct catch-up.
- epiforecasts Rt was below 1 on 27 Sep.
- The MoH claims the peak has passed.

For positive growth:
- Nord-Kivu rose 62%, the outbreak is spreading south, and there is a new health zone.
- Positivity is rising.
- Mandima's Rt is above 1 with probability 0.97.
- Ervebo has run out in Ituri.
- Checkpoints have been attacked, ring teams are on strike, and only about 23% of expected contacts are listed.

**Day-of-week, noise and backlog.**
- Sunday factor 0.88. Week 40's Sunday was 59 against a mean of 69.6.
- Negative binomial dispersion: `NB_K_CASES` 18, `NB_K_DEATHS` 9.
- Backlog pulse: probability 0.07 a week, of up to 30% of a week's cases; half of these also carry deaths at 0.4 of the case pulse.

**Deaths.** Expected daily deaths are ρ times expected cases three days earlier.
- ρ has median 0.475 (`RHO_MEDIAN`), lognormal sd 0.07, and a random walk of 0.05 a week.
- Observed same-week death/case ratios for weeks 36–40 were 0.471, 0.497, 0.467, 0.501 and 0.460 (mean 0.479).

**Outputs.**
- `new` at +1 is the 7-day sum from 5 to 11 Oct (`days_from_anchor` 7).
- `new` at +2 to +4 is the 7-day sum ending on the horizon date.
- `cumulative` is the anchor plus the path running sum, and its quantiles are taken per horizon. At +1, cumulative = anchor + new holds exactly at every quantile.

**Results** (from `run_output_2026-10-07.txt`):

| Horizon | New cases: median [50%; 90%] | Cumulative cases: median [90%] | New deaths: median [50%; 90%] | Cumulative deaths: median [90%] |
|---|---|---|---|---|
| +1 (11 Oct) | 487 [435–545; 371–643] | 9,090 [8,974–9,246] | 226 [200–256; 166–304] | 4,374 [4,314–4,452] |
| +2 (18 Oct) | 504 [412–615; 310–824] | 9,597 [9,310–10,029] | 234 [195–281; 149–365] | 4,611 [4,487–4,784] |
| +3 (25 Oct) | 517 [384–698; 252–1,078] | 10,117 [9,581–11,078] | 241 [183–317; 123–475] | 4,855 [4,629–5,228] |
| +4 (1 Nov) | 527 [357–784; 203–1,397] | 10,652 [9,803–12,435] | 247 [171–355; 100–610] | 5,106 [4,746–5,813] |

**How interval width changes with horizon.**
- New cases: the 90% interval goes from ×0.76–1.32 of the median at +1 to ×0.39–2.65 at +4. The growth random walk compounds, and the log-normal shape gives a right skew: a sustained Nord-Kivu surge to more than 1,000 a week by +3 lies in the upper tail.
- Cumulative counts widen more slowly in relative terms, because each path sums its correlated increments.
- Deaths are relatively wider than cases, because of their overdispersion and the uncertainty in ρ.
- The medians drift up gently, by about 2% a week, because of the slightly positive mean growth.

**Consistency.** The median ratio of new deaths to new cases is 0.464–0.469, and the median cumulative CFR is 48.1% → 47.9%. This is coherent with the observed 48.2%.

### 4.2 Turning points — `classify()` on the same 40,000 paths

**Current dynamics.**

| | Cases | Deaths |
|---|---|---|
| Weekly counts, weeks 38–40 | 475 → 383 → 487 | 222 → 192 → 224 |
| Latest weekly log growth (`G_NOW`) | +0.24 (×1.27 a week, doubling time about 2.9 weeks if sustained) | +0.15 (×1.17) |
| Two-week net | +0.03 | +0.01 |

- **Rt proxy:** with a serial interval of about 2 weeks, the last week implies Rt ≈ e^{2×0.24} ≈ 1.6. That figure is inflated by the rebound from a dip. The two-week net is about 1.0. epiforecasts gives Rt 0.67–0.93 at 27 Sep, before the rebound, and Mandima above 1.
- **Current regime** (`CURRENT_REGIME`): **growth (rebound)** for both metrics. The last week rose, INSP describes active sustained transmission, and Nord-Kivu is accelerating.
- **Alternative reading:** an 11-week plateau with oscillation. That reading is captured through the model's mean-reverting growth, which puts most paths near zero net change, rather than by relabelling the regime.

**Classification.** Each path is classified by L = log(7-day count at horizon k / week-40 count of 487 or 224), using the endpoint only:

| Regime | Condition |
|---|---|
| `plateau` | \|L\| ≤ 0.10 (`TP_PLATEAU_BAND`) |
| `peak_decline` | L < −0.10: a net turn down from the rebound |
| `reacceleration` | L > G_NOW·k + 0.25 (`TP_STEEP_EXTRA`): markedly steeper growth than the current rebound pace |
| `continued_trend` | Any other net rise: the rebound persists |

Probabilities are the share of path weights in each regime. `plateau`, `peak_decline` and `reacceleration` are rounded; `any_substantial_change` is their sum and `continued_trend` = 1 − `any_substantial_change`.

**Results:**

| Metric | Horizon | continued | plateau | peak_decline | reacceleration | any_change |
|---|---|---|---|---|---|---|
| Cases | +1 | 0.28 | 0.45 | 0.27 | 0.00 | 0.72 |
| Cases | +2 | 0.40 | 0.26 | 0.33 | 0.01 | 0.60 |
| Cases | +3 | 0.44 | 0.18 | 0.36 | 0.02 | 0.56 |
| Cases | +4 | 0.45 | 0.14 | 0.38 | 0.03 | 0.55 |
| Deaths | +1 | 0.30 | 0.42 | 0.27 | 0.01 | 0.70 |
| Deaths | +2 | 0.39 | 0.28 | 0.30 | 0.03 | 0.61 |
| Deaths | +3 | 0.42 | 0.19 | 0.33 | 0.06 | 0.58 |
| Deaths | +4 | 0.41 | 0.14 | 0.36 | 0.09 | 0.59 |

**Reading the probabilities.**
- The median path at +1 (487, so L = 0) is flat. That is why plateau dominates at +1: the model expects the +0.24 jump not to repeat at full strength.
- As the random walk spreads, mass leaves plateau for both a continued rise and a net decline. Their shares at +4 (0.45 and 0.38) mirror the slightly positive drift.
- Reacceleration is small because it needs growth steeper than +0.24 a week compounded, for example L > 1.21 at +4, which means more than 1,630 cases a week.
- Deaths carry more reacceleration at +3 and +4 than cases, because ρ has its own random walk and death counts are more dispersed.

### 4.3 Spillover — `spillover()`

**Hazard model.**
- Each neighbour has a Poisson weekly hazard, set at week-40 DRC incidence (487 a week). On each path it is scaled by (DRC 7-day count / 487)^elasticity, by a country frailty (lognormal sd 0.7–0.8) and by a shared frailty (`SPILL_COMMON_SD` 0.6).
- Local transmission requires an import plus onward spread (`p_local_given_import`), with 70% of the local hazard lagged one week.

**New this run: `SPILL_EXTRA_EVENTS["Uganda"]`.** This models a one-off exposure from the Kenyan traveller's symptomatic road and air transit through Uganda on 2–3 Oct.
- P(≥1 confirmed infection acquired in Uganda) = 0.07. The precedents for symptomatic travellers seeding confirmed secondary cases vary:
  - Mali 2014 index child: none.
  - Dallas 2014: 2.
  - Lagos 2014: 19.
- Factors in this exposure:
  - The exposure was short and mostly at road and airport contacts.
  - The patient was late in illness and died on 5 Oct.
  - Ugandan contacts had not been published as traced (Daily Monitor, 6 Oct).
- Timing: exposure on 2–3 Oct, incubation of 2–21 days, and about 3 days to confirmation. The probability of confirmation by +1 to +4 is `cdf` = 0.30, 0.70, 0.92 and 1.00.
- A case from this event counts as both `imported_case` (any origin) and `local_transmission` (acquired in Uganda), so local ≤ imported still holds on every path.

**Calibration.**
- No neighbour has had a confirmed case since mid-July, about 12 weeks, while DRC ran at 380–640 cases a week. That bounds the pooled hazard well below 0.1 a week.
- Uganda is the only realised precedent in this outbreak: 15 imported and 5 local cases from May to July.
- The Kenya case shows that the Beni → Uganda corridor carries symptomatic travellers who evade screening.

**Per-country changes from the 2026-09-30 run, all tied to the hotspot reading in §2:**

| Neighbour | Weekly hazard | Driver |
|---|---|---|
| Uganda | 0.020 → **0.028**, plus the transit event | Nord-Kivu up 62%: Beni/Butembo/Mutwanga near Kasindi–Mpondwe. Kenya case transit. |
| Rwanda | 0.009 → 0.011 | Spread south (Alimbongo, Kayna) toward Rutshuru and Goma–Gisenyi. |
| Burundi | 0.006 → 0.007 | Same southward drift. Sud-Kivu still quiet. |
| Tanzania | 0.003 → 0.004 | East African onward corridor shown by the Kenya case. The unverified Mwanza claim is ignored. |
| South Sudan | 0.011 → 0.010 | Haut-Uélé flat at 24 a week. Dungu has had no new case. |
| CAR | 0.008 → 0.007 | Bas-Uélé and Sud-Ubangi silent in week 40. |
| Republic of the Congo | 0.006 → 0.005 | Same. |
| Zambia, Angola | 0.002 | Far from the active zones. |

Elasticities are unchanged: 1.0 for Uganda and Rwanda, which face Nord-Kivu; 0.5–0.8 for the others.

**`ANY_NEIGHBOUR`** is the share of paths on which at least one neighbour has an event.
- The dependence comes from the shared DRC trajectory and the shared frailty. Every neighbour's risk moves with the same epidemic and the same regional screening regime, so the union is somewhat below the independence value.
- The result is clipped to [max pᵢ, Σ pᵢ].

**Results** (cumulative):

| | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| Uganda, imported | 0.048 | 0.099 | 0.139 | 0.169 |
| Uganda, local | 0.024 | 0.062 | 0.088 | 0.104 |
| Rwanda, imported | 0.011 | 0.023 | 0.036 | 0.049 |
| South Sudan, imported | 0.010 | 0.021 | 0.031 | 0.041 |
| ANY_NEIGHBOUR, imported | 0.092 | 0.181 | 0.252 | 0.311 |
| ANY_NEIGHBOUR, local | 0.030 | 0.084 | 0.127 | 0.158 |

All other values are in the CSV and `run_output`.

**Drivers not assessed:**
- Informal crossing volumes.
- Uganda's own surveillance output (its dashboard has not been updated since 28 Jul).
- Ugandan transit contacts of the Kenya case.
- CAR and Republic of the Congo alert data.
- The Buta-vs-Beni origin question.
- Whether Kenyan contacts could seed Tanzania or Uganda.

### 4.4 Underreporting — `reporting_rate_draws()`

**Pooling.** Signals are pooled by precision on the logit scale. The pooled sd is then inflated by a structural sd (cases 0.30, deaths 0.35) for shared biases. The result is one logit-normal distribution per metric. `underreporting_rate` = 1 − rate and `underreporting_factor` = 1/rate, with the quantile order reversed.

**Case signals:**

| Signal | Rate | Logit sd | Basis |
|---|---|---|---|
| CFR consistency | 0.44 | 0.45 | Observed CFR 48.2% against a true CFR of about 32%, with deaths ascertained at about 0.66. |
| Surveillance process | 0.37 | 0.55 | About 23% of expected contacts listed; about 80% of cases arise outside contact lists (Africa CDC, 1 Oct); suspect testing coverage below 75%, and below 25% in Nord-Kivu; about 50% of validated suspects transferred. |
| Model posterior | 0.53 | 0.55 | epiforecasts v3 reporting fraction, 60% CrI 0.42–0.65. |
| Post-mortem share | 0.39 | 0.60 | 34% of week-40 cases were found only as corpses. |

**Death signals:**

| Signal | Rate | Logit sd | Basis |
|---|---|---|---|
| Swab coverage | 0.62 | 0.45 | Ituri unswabbed bodies 10–27 a day against about 19–23 positive community deaths a day; safe-burial completion 62–88%; Bas-Uélé alerts "faible et tardive". |
| Model posterior | 0.85 | 0.70 | epiforecasts 0.78–0.95; likely optimistic. |
| CFR consistency | 0.64 | 0.50 | |

**Results:**
- Cases: logit mean −0.265, sd 0.400. **Median reporting rate 0.434** (90% 0.285–0.597); factor 2.30 (1.68–3.50).
- Deaths: logit mean 0.752, sd 0.462. **Median 0.681** (90% 0.499–0.819); factor 1.47 (1.22–2.00).

**Implied true burden and the CFR check.**
- True cases ≈ 8,603 / 0.434 ≈ 19,800. This sits inside epiforecasts' cumulative-infections band of 12.2k–25.5k (90%), which runs to 27 Sep.
- True deaths ≈ 4,148 / 0.681 ≈ 6,090.
- Implied true CFR ≈ 31%, consistent with health-worker and in-facility CFRs.

**Signals not assessed:**
- Seroprevalence.
- The count of suspects never tested; INSP has not published it since 6 Aug.
- Care-seeking in Fataki and Djugu, which are cut off.

### 4.5 Late reporting — `late_reporting_draws()`

**Cohort:** onsets (cases) and deaths (deaths) from 28 Sep to 4 Oct that will eventually be reported.
- The delay runs from onset or death to the INSP report date, which is the day of confirmation.
- Each scenario draws a gamma body with an uncertain mean and a long-tail mixture representing dragged backlog.
- Onsets within the week are weighted by the **rising** trend, `COHORT_WEEKLY_GROWTH` = +0.24. This shifts mass toward late days and raises `unreported_this_week` compared with last run (0.742 → 0.785 for cases).

**Parameters:**
- **Cases:** body mean 7.2 days (from 6.8), cv 0.65; tail weight Beta(2,22) (from Beta(2,28)); tail mean 24 days.
  - Reasons: Fataki and Djugu samples have been blocked since 27 Sep; there is no lab near Biakato; ring teams are on strike; checkpoint attacks.
  - This is consistent with epiforecasts' finding that about 50% of reports arrive within 7 days of onset.
- **Deaths:** unchanged. Body mean 2.6 days, cv 0.9, tail Beta(2,22), tail mean 18 days. Treatment-centre deaths are reported the same day; community swabs take 1–2 days plus lab time.

**Identities.** On each scenario, `u0` = Σ late + still₊₄ and still₊ₖ = u0 − Σ_{j≤k} late. These hold to about 4e-16. Quantiles are taken across scenarios, so the median residual is +0.007 for cases and +0.006 for deaths.

**Results** (medians):

| Metric | unreported_this_week | late +1 / +2 / +3 / +4 | still unreported +1 / +2 / +3 / +4 |
|---|---|---|---|
| Cases | 0.785 | 0.512 / 0.186 / 0.045 / 0.015 | 0.271 / 0.084 / 0.036 / 0.020 |
| Deaths | 0.416 | 0.346 / 0.035 / 0.012 / 0.007 | 0.067 / 0.030 / 0.017 / 0.010 |

**Signals not assessed:**
- An onset-date curve with denominators; INSP's figure is a 21-day chart without n.
- The size of the Fataki sample queue.

---

## 5. Cross-deliverable reconciliation

1. **Numbers and turning points.**
   - The regime shares are computed on the same 40,000 paths as the Numbers quantiles, using the 7-day count at each horizon.
   - Check, cases at +4: P(L < −0.10), i.e. a 7-day count below 441, is 0.38 (`peak_decline`). 441 lies between the Numbers lo30 (424, the 0.35 quantile) and lo20 (456, the 0.40 quantile) at +4, which is consistent.
   - The median +1 count (487) gives L = 0, inside `plateau`, which is the modal regime at +1.

2. **Numbers and underreporting.**
   - **Stable ascertainment is assumed over the window.** The Numbers forecast reported counts directly.
   - The reported death/case ratio of about 0.47 equals true CFR (about 0.31) × (0.681 / 0.434 = 1.57) ≈ 0.49. That is within the ρ uncertainty (0.475, lognormal sd 0.07).
   - Deteriorating surveillance (Fataki blocked, stock-outs, strikes) would lower ascertainment. It enters only through the lower tail of Numbers, not the median.

3. **Late reporting and underreporting.**
   - The implied share of the cohort's true cases reported by +k is reporting_rate × (1 − still₊ₖ). For cases this is 0.317, 0.397, 0.418 and 0.425, converging to 0.434. For deaths it is 0.635, 0.660, 0.669 and 0.674, converging to 0.681.
   - This is plausible: about a third of true week-40 cases are confirmed within a week after the week ends, and nearly all eventual reports arrive by +2.

4. **Late reporting and numbers.**
   - Numbers are counted on report date. The 51% of the week-40 cohort that arrives in the week to 11 Oct is part of the +1 count.
   - Week 40 is not a truncation artefact. Its count is complete on report date: there were no revisions, and N-0142's day is recovered from the cumulative count.
   - The 3 Oct spike is read as a possible partial catch-up (`BACKLOG_ADJ_3OCT`). It is the same kind of pulse the 7% weekly backlog scenario allows for.
   - The heavier case-delay tail (Fataki) implies some reports from late-September onsets will arrive in weeks +1 and +2. This supports a level that does not fall at +1.

5. **Spillover and the rest.**
   - The anchor (4 Oct) and the hotspot reading are the same: Nord-Kivu accelerating (Beni, Butembo, Katwa, Alimbongo), Ituri steady to rising (Bunia, Mandima), Haut-Uélé flat, Bas-Uélé and Sud-Ubangi silent.
   - Each neighbour's hazard is scaled path by path by the simulated DRC 7-day count. On `continued_trend` and `reacceleration` paths (about 0.45–0.48 at +4), Uganda's and Rwanda's hazards rise one-for-one, because they face Nord-Kivu.
   - South Sudan, CAR and Republic of the Congo get lower elasticities and lower base hazards, because their border provinces are flat or silent.
   - The Kenya transit adds a Uganda-specific event that is independent of the DRC trajectory.

---

## 6. Self-check (`validate_output_2026-10-07.txt`)

**Result: ALL CHECKS PASSED.**

**Headers and row counts.** Headers match exactly. Row counts are 16 / 40 / 80 / 6 / 18.

**Numbers:**
- All quantiles are ordered, non-negative integers.
- At +1, cumulative = anchor + new at every quantile (implied anchors 8,603 / 4,148).
- Cumulative counts are ≥ anchor and non-decreasing across horizons.

**Turning points:** continued + any = 1, and any = plateau + peak_decline + reacceleration, exactly.

**Spillover:**
- Values are non-decreasing across horizons, and local ≤ imported.
- ANY lies within the bounds [max pᵢ, Σ pᵢ].
- Probabilities are given to 3 decimals.

**Underreporting:** the transforms are exact to rounding, with bounds swapped. Rates are given to 3 decimals and factors to 2.

**Late reporting:**
- Quantiles are ordered and lie in [0, 1].
- still_unreported ≤ unreported_this_week, and is non-increasing in k at every quantile level.
- The scenario identities hold exactly.

**Shared frame:** forecast_date, anchor_date, horizon, horizon_date and days_from_anchor are identical across Numbers, Turning points and Spillover. The anchor 2026-10-04 is used everywhere, and current_week_ending = 2026-10-04.

---

## 7. Summary

DRC's reported Bundibugyo outbreak reached 8,603 confirmed cases and 4,148 deaths on 4 Oct (INSP N-0143, matched by ECDC). After two weeks of decline, week 40 rebounded 27% to 487 cases and 224 deaths. Nord-Kivu drove the rise at +62%, with a new health zone (Alimbongo) further south. The previous forecast's +1 cases fell above its 90% interval.

This run treats the series as an oscillating plateau with a slight upward drift:
- New cases: median 487 in the week to 11 Oct (90% 371–643), rising slowly to 527 (203–1,397) by 1 Nov.
- Cumulative cases on 1 Nov: about 10,650 (90% 9,800–12,400).
- Deaths track cases at a ratio of about 0.47.

Turning points:
- At +1 a plateau is most likely: 0.45 for cases.
- By +4 the outcomes split between a continued rise (0.45) and a net decline (0.38).
- Reacceleration beyond the current pace is rare.

Spillover:
- Kenya's first imported case transited Uganda while symptomatic. Together with the Nord-Kivu surge, this raises Uganda to 0.17 imported and 0.10 local by +4.
- `ANY_NEIGHBOUR` is 0.31 imported and 0.16 local.

Reporting rate: about 0.43 for cases and 0.68 for deaths (implied true CFR about 31%).

Late reporting: about 79% of week-40 onsets were not yet reported by 4 Oct, and nearly all eventual reports arrive within two weeks.

All five deliverables come from one parameter file and one simulation, and the reconciliations above hold.
