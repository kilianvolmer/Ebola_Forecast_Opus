# BDBV DRC forecast: forecast_date 2026-12-23 (all five deliverables)

## Run frame

**Information cutoff:** 2026-12-23.

**Anchor:** **2026-12-20** (Sunday, end of epi week 51): **13,709 confirmed cases and 6,879 confirmed deaths** (INSP SitRep N-0220, uploaded 2026-12-22 19:58 UTC).
- **Post-anchor observation used:** N-0221 (21 Dec, uploaded 2026-12-22 20:06 UTC): 13,759 / 6,917, i.e. +50 cases / +38 deaths. This is fixed on every path (`OBS_POST_ANCHOR`). N-0222 (22 Dec) was not online at 2026-12-23 00:10 UTC.
- **Cross-checks (AC0, `secondary_evidence.md`):** WHO DON636 (18 Dec) and ECDC (17 Dec): 13,392 / 6,710 as of 15 Dec. WHO DG release (17 Dec): 13,346 / 6,678 as of 14 Dec. UN News (20 Dec): 13,566 / 6,800 as of 18 Dec. US CDC (page updated 21 Dec): 13,637 / 6,843 as of 19 Dec. All of these equal INSP to the digit on the matching dates.
- **Previous run** 2026-12-16 is scored at +1 (§3).

| Horizon | Date | Days from anchor |
|---|---|---|
| +1 | 2026-12-27 | 7 |
| +2 | 2027-01-03 | 14 |
| +3 | 2027-01-10 | 21 |
| +4 | 2027-01-17 | 28 |

**Late-reporting cohort:** `current_week_ending` = 2026-12-20 (onsets/deaths 14–20 Dec); horizon weeks end 27 Dec, 3 Jan, 10 Jan and 17 Jan.

**Country:** `DRC`. **Neighbour set** (9, unchanged): Uganda, South Sudan, Central African Republic, Rwanda, Republic of the Congo, Burundi, Tanzania, Zambia, Angola, plus `ANY_NEIGHBOUR`.

**Output files:**

| Deliverable | File | Rows |
|---|---|---|
| Numbers | `forecasts/all/numbers/2026-12-23_full.csv` | 16 |
| Turning points | `forecasts/all/turning_points/2026-12-23_full.csv` | 40 |
| Spillover | `forecasts/all/spread/2026-12-23_full.csv` | 80 |
| Underreporting | `forecasts/all/underreporting/2026-12-23_full.csv` | 6 |
| Late reporting | `forecasts/all/future_underreporting/2026-12-23_full.csv` | 18 |

**Code** (`reasoning/code/`): `forecast_model.py` (model, **unchanged**), `params_2026_12_23.py` (**every judgment call as a named, commented constant**), `evaluate_previous.py` (scoring; output `eval_2026-12-16_vs_observed.txt`), `validate.py` (self-check), and captured outputs `run_output_2026-12-23.txt`, `validate_output_2026-12-23.txt`.

```sh
pip install numpy scipy
python3 reasoning/code/evaluate_previous.py 2026-12-16
python3 reasoning/code/forecast_model.py 2026-12-23 && python3 reasoning/code/validate.py 2026-12-23
```
Seed 20261223, 40,000 paths; deterministic.

**Data** (`reasoning/data/`): `insp_daily.csv` +8 rows (N-0214..N-0221), `insp_provinces.csv` +64 rows, `insp_notes.md` section "Update collected 2026-12-23: N-0214..N-0221", `secondary_evidence.md` section "Update collected 2026-12-23 (published 16–23 Dec)", items AC0–AC11. Collected by two research subagents (INSP PDFs; web evidence); transcripts in `transcripts/`.

---

## 1. Sources (URL, publication date, data date)

### Primary series: INSP DRC daily SitReps "MVE BDBV" (the scored series)
Upload times are `date_gmt` from `https://insp.cd/wp-json/wp/v2/media?search=SitRep`, read 2026-12-23 00:05–00:10 UTC.

| Data date | SitRep | URL | Uploaded (UTC) |
|---|---|---|---|
| ≤13 Dec | ≤N-0213 | see `reasoning/2026-12-16_all-forecast-full.md` §1 | |
| 14 Dec | N-0214 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N214_14-12-2026_VF.pdf | 2026-12-16 06:09 |
| 15 Dec | N-0215 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N215_15-12-2026_VF.pdf | 2026-12-17 08:06 |
| 16 Dec | N-0216 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N216_16-12-2026_VF.pdf | 2026-12-18 15:31 |
| 17 Dec | N-0217 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N217_17-12-2026.pdf | 2026-12-18 15:35 |
| 18 Dec | N-0218 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N218_18-12-2026_VF.pdf | 2026-12-20 04:59 |
| 19 Dec | N-0219 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N219_19-12-2026_VF.pdf | 2026-12-21 13:07 |
| 20 Dec | N-0220 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N220_20-12-2026_VF.pdf | 2026-12-22 19:58 |
| 21 Dec | N-0221 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N221_21-12-2026_VF.pdf | 2026-12-22 20:06 |

**Not found:** N-0222 (22 Dec); INSP weekly profiles SE48–SE51 (latest still SE47, uploaded 7 Dec) — so no INSP Rt by health zone this week.

### Secondary sources (details in `secondary_evidence.md`)

| Item | Source | URL | Published | Used for |
|---|---|---|---|---|
| AC0 | WHO DON636 | https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON636 | 18 Dec | 13,392 / 6,710 (15 Dec); province totals; follow-up 74.4% (NK 66%) tied to responder strike; 125 verified attacks |
| AC0 | ECDC update | https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-12-17 | 17 Dec | 13,392 / 6,710 (15 Dec) |
| AC0 | WHO DG release | https://www.who.int/news/item/17-12-2026-who-director-general-returns-to-the-democratic-republic-of-the-congo-to-stress-need-for-peace-to-support-the-fight-against-ebola | 17 Dec | 13,346 / 6,678 (14 Dec); 138 attacks |
| AC0 | UN News | https://news.un.org/en/story/2026/12/1169037 | 20 Dec | 13,566 / 6,800 (18 Dec) |
| AC0 | US CDC situation summary | https://www.cdc.gov/ebola/situation-summary/index.html | updated 21 Dec | 13,637 / 6,843 (19 Dec); Uganda no active cases |
| AC0 | UKHSA week 50 | https://www.gov.uk/government/publications/outbreaks-under-monitoring-in-2026/outbreaks-under-monitoring-week-50-week-ending-13-december-2026 | 17 Dec | 13,210 / 6,598 (12 Dec) |
| AC1 | epiforecasts BVDOutbreakSize (dev, data to 18 Dec) | https://epiforecasts.io/BVDOutbreakSize/dev/forecasts/national ; https://epiforecasts.io/BVDOutbreakSize/dev/estimates/summary ; https://epiforecasts.io/BVDOutbreakSize/dev/evaluation/forecast/national | 22 Dec | Forecast 19–25 Dec **468 (344–634) cases**, 241 (190–306) deaths; Rt 0.93 (0.61–1.40); infections 20.0k–39.9k (34–68% confirmed); case bias +0.44 (over-predicts), deaths +0.08 |
| AC2 | Kivu Morning Post: NK response daily summary | https://kivumorningpost.com/2026/12/18/nord-kivu-33-nouveaux-cas-debola-confirmes-en-24-heures-au-grand-nord/ | 18 Dec | NK 4,225 cases / **2,539 deaths** (17 Dec), ~220 deaths above INSP NK; 296 suspects incl. 83 deaths vs 168 samples |
| AC2 | Kivu Morning Post; mediacongo: Beni "ville morte" | https://kivumorningpost.com/2026/12/16/beni-les-activites-paralysees-pour-denoncer-la-gestion-de-la-riposte-contre-ebola/ ; https://www.mediacongo.net/article-actualite-170588_ebola_des_organisations_de_jeunes_decretent_une_journee_ville_morte_a_beni_pour_denoncer_la_gestion_de_la_riposte.html | 16 Dec | City shutdown against response management |
| AC2 | actualite.cd; ACP: attacks on MSF Byautu ETC | https://actualite.cd/2026/12/17/ebola-msf-condamne-de-nouvelles-attaques-contre-ses-structures-sanitaires-beni ; https://acp.cd/science-sante-environnement/ebola-au-nord-kivu-deux-tentatives-dincendie-dinfrastructures-sanitaires-dejouees-a-beni/ | 17 Dec | Arson attempts on ETC and transit centre |
| AC2 | Radio Okapi: responders' arrears | https://www.radiookapi.net/2026/12/15/actualite/sante/les-agents-de-la-riposte-contre-ebola-beni-reclament-sept-mois-darrieres | 15 Dec | Strike context |
| AC3 | actualite.cd: Mabalako contacts fled | https://actualite.cd/2026/12/21/ebola-au-nord-kivu-pres-de-1-000-contacts-haut-risque-ont-fui-apres-les-attaques-de | 21 Dec | ~1,000 high-risk contacts fled; Tedros: cases doubled, deaths tripled since Nov attacks |
| AC3 | IRC press release | https://www.rescue.org/press-release/drc-fastest-growing-ebola-outbreak-record-spreads-nearly-45-irc-surveyed-households | 16 Dec | 44.7% of Beni households delayed/avoided care |
| AC4 | Radio Okapi: WHO on insecurity | https://www.radiookapi.net/2026/12/18/actualite/sante/ebola-en-rdc-loms-pointe-limpact-de-linsecurite-sur-la-riposte-dans | 18 Dec | 6 in 10 deaths outside ETCs |
| AC4 | UN News FR | https://news.un.org/fr/story/2026/12/1160034 ; https://news.un.org/fr/story/2026/12/1160046 | 17 Dec | Teams stay deployed over Christmas; ~30,000 South Sudanese refugees in Ituri |
| AC5 | ACP: Bafwasende | https://acp.cd/science-sante-environnement/bafwasende-reprise-des-activites-sanitaires-et-de-la-riposte-contre-ebola-2/ | ~8 Dec | Response resumed 7 Dec |
| AC6 | Al Jazeera; ITV; Xinhua: DG visit / vaccine trial | https://www.aljazeera.com/news/2026/12/18/who-chief-urges-end-to-conflict-complicating-congos-bid-to-beat-ebola ; https://www.itv.com/news/2026-12-19/who-chief-arrives-in-ebola-stricken-eastern-congo-to-push-for-truce ; https://english.news.cn/africa/20261219/78e50d3df44540888be0b68ccf35038b/c.html | 18–19 Dec | Tumaini trial 5th site (Rwampara), launch in Beni 20 Dec |
| AC7–8 | Standard (Kenya); CDC | https://www.standardmedia.co.ke/health-and-environment/article/2001564716/kenya-to-announce-ebola-free-status-tomorrow | 22 Dec | **No suspected/confirmed case in any neighbour 16–23 Dec**; Kenya end declaration expected 23 Dec |
| AC9 | Northeastern Global News | https://news.northeastern.edu/2026/12/22/ebola-outbreak-2026-kinshasa/ | 22 Dec | Unconfirmed: 11 un-isolated suspects in Kisangani (18 Dec), citing ACP (not found) |

**Not found by cutoff:** N-0222; SE48–SE51; WHO AFRO SitReps after no. 27; UKHSA week 51; INSP statement on holiday publication; Ituri access status in the 7 cut-off zones; the ACP Kisangani article; Kenya's actual declaration.

### Where sources disagree
- National totals: no disagreement on any matching date (14, 15, 18, 19 Dec).
- **NK deaths:** NK provincial response 2,539 (17 Dec) vs INSP NK ~2,320 → gap ~220 (was ~160 on 11 Dec). INSP is used; the gap enters as a possible future step (§4.1).

---

## 2. Collected data and anchor

All INSP, confirmed only. Δcumulative = stated 24 h counts on every day at national, province and HZ level; no back-fill or reclassification.

| Date | Cum cases | Cum deaths | New cases | New deaths (community/ETC) |
|---|---|---|---|---|
| 13 Dec (last anchor) | 13,278 | 6,635 | 68 | 37 |
| 14 Dec | 13,346 | 6,678 | 68 | 43 (26/17) |
| 15 Dec | 13,392 | 6,710 | 46 | 32 (19/13) |
| 16 Dec | 13,445 | 6,741 | 53 | 31 (20/11) |
| 17 Dec | 13,493 | 6,767 | 48 | 26 (14/12) |
| 18 Dec | 13,566 | 6,800 | 73 | 33 (22/11) |
| 19 Dec | 13,637 | 6,843 | 71 | 43 (28/15) |
| **20 Dec** | **13,709** | **6,879** | 72 | 36 (26/10) |
| 21 Dec (post-anchor) | 13,759 | 6,917 | 50 | 38 (24/14) |

**Weekly series (INSP):**

| Epi week | 44 | 45 | 46 | 47 | 48 | 49 | 50 | 51 |
|---|---|---|---|---|---|---|---|---|
| Cases | 472 | 458 | 442 | 454 | 480 | 474 | 438 | **431** |
| Deaths | 239 | 228 | 239 | 239 | 250 | 302 | 251 | **244** |
| Deaths/cases | 0.506 | 0.498 | 0.541 | 0.526 | 0.521 | 0.637 | 0.573 | 0.566 |
| Community / ETC deaths | | | | | 157/93 | 194/108 | 150/100 | 155/89 |

**Provinces, week 50 → 51 (cases / deaths):** Nord-Kivu 272/160 → **284/164**; Ituri 153/90 → **141/78** (lowest since ≥ wk 47); Haut-Uélé 11/0 → 6/2; Tshopo 1/0 → 0/0 (frozen at 121/38 since 9 Dec); others 0.

**Health zones (week 51 cases/deaths [week 50]):** Beni 108/71 [128/74] (third weekly fall: 133 → 128 → 108); **Mutwanga 49/29 [20/17]**; Oicha 32/20 [21/11]; **Kalunguta 25/3 [9/6]**; Katwa 21/18 [35/26]; Butembo 12/7; Mabalako 12/5; Musienene 12/8. Ituri: Bunia 35/14 [28/15]; Mandima 25/10 [27/17]; Rwampara 20/12 [26/23]; Mambasa 16/12; Mangala 15/12 [7/6]; Nizi 13/10. No new health zone (69/178).

**Within-week pattern:** 215 cases on 14–17 Dec during the NK responder strike (NK follow-up 66%, Beni 32% on 17 Dec; Beni shutdown 16 Dec; ETC arson attempts) and 216 on 18–20 Dec after it was lifted — a dip and catch-up *within* week 51, so the weekly total is not distorted.

**Artefacts:** Ituri harmonisation bullet dropped from N-0218 (A ventiler 0/493 unchanged); HU death table moving again (252 → 255); Ituri contact lists partial (Bunia/Rwampara missing 18, 19, 21 Dec); N-0221 flags double counting of Mandima contacts; contact table format changed in N-0214.

**Anchor:** 13,709 cases / 6,879 deaths on 20 Dec; CFR 50.2%.

---

## 3. Previous forecast against observed

From `evaluate_previous.py 2026-12-16` (`eval_2026-12-16_vs_observed.txt`). Position = observed value's quantile level within the published grid.

| Run (horizon, date) | New cases: obs / median [90%] → pos | New deaths: obs / median [90%] → pos | Cum cases / deaths pos |
|---|---|---|---|
| 12-16 (+1, 20 Dec) | 431 / 449 [343–591] → **0.40** | 244 / 255 [188–549] → **0.41** | 0.40 / 0.41 |

Earlier runs on overlapping dates (from `reasoning/2026-12-16_all-forecast-full.md` §3): 12-02 run cases 0.44 / 0.34, deaths 0.83 / 0.47.

**Turning points (12-16, +1):** cases L = log(431/438) = −0.016 → continued plateau (forecast 0.46, modal). Deaths L = log(244/251) = −0.028 → continued plateau (0.39, modal).
**Spillover (12-16):** ANY_NEIGHBOUR imported 0.091 by +1; no neighbour event occurred.

**Diagnosis and changes:** both metrics inside the 50% interval, slightly low for cases for the third consecutive scored horizon (0.44, 0.34, 0.40). Deaths now well calibrated after last week's ρ raise.
- `R0_MEAN` −0.01 → **−0.015**; `LEVEL_W_LAST` 0.75 → **0.80** (the Ituri detection-loss argument weakened); `P_BACKLOG` 0.15 → **0.13**.
- `RHO_MEDIAN` kept at 0.56 (deaths position 0.41).
- Ituri harmonisation hazard lowered (P by +4 0.24 → **0.15**) because INSP dropped its announcement; NK reconciliation step resized 160 → **220** with hazard 0.015 → 0.02 a week.
- Spillover calibration shrink ×0.95 again (23 weeks without a neighbour event).

---

## 4. Methods

Model `reasoning/code/forecast_model.py`, unchanged (design in its docstring and earlier reasoning files). All parameters in `params_2026_12_23.py`.

### 4.1 Numbers: `simulate_numbers()`
40,000 paths of daily reported confirmed counts, 21 Dec – 17 Jan; 21 Dec fixed at 50 / 38.

**Level.** `LEVEL_MEDIAN` = (0.8 × 431 + 0.2 × 438)/7 × e^{0.5 × (−0.015)} = **61.3 cases/day**, lognormal sd 0.07.

**Growth.** r₀ ~ N(**−0.015**, 0.17) per week; weekly r ← 0.80 r + N(0, 0.12).
- **Up:** Mutwanga 20 → 49, Oicha 21 → 32, Kalunguta 9 → 25; ~1,000 Mabalako high-risk contacts fled; NK follow-up 66%; PoC strike continuing; 44.7% of Beni households delaying care; attacks on health care (125–138).
- **Down:** Ituri 153 → 141; Beni 133 → 128 → 108; Katwa 35 → 21; HU 11 → 6; Tshopo 0; epiforecasts Rt 0.93 and a case forecast of 468 that has been biased +0.44, i.e. ~420–440; vaccination and the Tumaini trial.
- **Net:** −1.5% a week, near-flat.

**Noise and backlog.** Day-of-week factors 1.00; NB k = 18 (cases), 12 (deaths). Backlog pulses probability **0.13/week**, up to 30% of a week's cases, deaths at 40% of the pulse in half of them.
**Holidays:** Christmas (+1) and New Year (+2) are not given separate factors: INSP has published every day through earlier holidays, and WHO says teams stay deployed. A short lag with catch-up is absorbed by NB noise and pulses.

**Deaths.** Expected deaths = ρ × expected cases 3 days earlier; **ρ median 0.56** (sd 0.08, weekly random walk 0.05). Recent same-week ratios: 0.637, 0.573, 0.566.

**Step revisions (old deaths):** Ituri +314 (logsd 0.25), hazard 0.05/0.04/0.04/0.03 (**P by +4 ≈ 0.15**); NK reconciliation +220 (logsd 0.35), 0.02/week (P by +4 ≈ 0.08). Added on the Wednesday of the adoption week.

**Results** (`run_output_2026-12-23.txt`):

| Horizon | New cases: median [50%; 90%] | Cum cases: median [90%] | New deaths: median [50%; 90%] | Cum deaths: median [90%] |
|---|---|---|---|---|
| +1 (27 Dec) | 419 [378–467; 325–550] | 14,128 [14,034–14,259] | 247 [221–278; 190–492] | 7,126 [7,069–7,371] |
| +2 (3 Jan) | 424 [349–516; 264–686] | 14,557 [14,321–14,906] | 241 [201–292; 156–446] | 7,376 [7,246–7,696] |
| +3 (10 Jan) | 420 [312–562; 205–857] | 14,981 [14,547–15,735] | 241 [183–320; 123–513] | 7,638 [7,393–8,082] |
| +4 (17 Jan) | 418 [281–616; 160–1,074] | 15,407 [14,723–16,779] | 239 [164–351; 97–600] | 7,899 [7,512–8,586] |

The +1 median (419) = 50 observed on 21 Dec + ~6 × 61 expected.

**Interval width across horizons:**
- **New cases:** +1 90% is ×0.78–×1.31 of the median (level uncertainty, one week of growth, NB noise, pulses; one day already observed). +4 is ×0.38–×2.57: the growth random walk compounds; lognormal → right-skewed.
- **Cumulative:** relative widths grow more slowly because each path sums its increments.
- **New deaths +1:** hi90 492 and hi80 322 are lifted by the ~5–7% of paths where a death step lands in that week; hence the +1 upper tail is wider than at +2. Cumulative deaths keep the step in all later upper quantiles.

**+1 cumulative = anchor + +1 new at every quantile:** 13,709 + 419 = 14,128; 6,879 + 247 = 7,126 (validator: implied anchors 13,709 / 6,879 at every quantile).
**Consistency:** median new deaths / new cases 0.57–0.59; median cumulative CFR 50.4% → 51.1% at +4.

### 4.2 Turning points: `classify()` on the same 40,000 paths

**Current dynamics:**

| | Cases | Deaths |
|---|---|---|
| Weeks 46–51 | 442 → 454 → 480 → 474 → 438 → 431 | 239 → 239 → 250 → 302 → 251 → 244 |
| Latest log step (`G_NOW`) | −0.016 (×0.98/week; halving time ~43 weeks if sustained) | −0.028 |
| Three-week mean step (wk 48→51) | −0.036 | −0.008 |
| Rt proxy, e^{2g} (serial interval ~2 weeks) | ≈0.97 (last week), ≈0.93 (3 weeks) | ≈0.95 / ≈0.98 |

External: epiforecasts Rt 0.93 (0.61–1.40). No INSP HZ Rt this week (no profile since SE47).

**Current regime:** **plateau** for both metrics (fourteen weeks of 383–508 cases; deaths 221–302). Each metric is classified against its own week-51 base: 431 cases, 244 deaths.

**Classification.** L = log(7-day count ending at horizon k / week-51 count). |L| ≤ 0.10 → `continued_trend` (plateau persists); L > 0.10 → `reacceleration`; L < −0.10 → `peak_decline`; `plateau` = 0 by construction (the current regime is already a plateau; up-then-down endpoints near zero fall into continued). Probabilities are path shares, rounded to 2 dp; `any` = sum of the three.

| Metric | Horizon | Continued | Plateau | Peak decline | Reacceleration | Any change |
|---|---|---|---|---|---|---|
| Cases | +1 | 0.47 | 0 | 0.32 | 0.21 | 0.53 |
| Cases | +2 | 0.27 | 0 | 0.38 | 0.35 | 0.73 |
| Cases | +3 | 0.18 | 0 | 0.43 | 0.39 | 0.82 |
| Cases | +4 | 0.14 | 0 | 0.45 | 0.41 | 0.86 |
| Deaths | +1 | 0.45 | 0 | 0.24 | 0.31 | 0.55 |
| Deaths | +2 | 0.29 | 0 | 0.37 | 0.34 | 0.71 |
| Deaths | +3 | 0.19 | 0 | 0.42 | 0.39 | 0.81 |
| Deaths | +4 | 0.15 | 0 | 0.44 | 0.41 | 0.85 |

**Interpretation:** cases +1 lean to decline because 21 Dec (50) is already below the 61/day level and the drift is negative. Deaths +1 lean to reacceleration because 21 Dec deaths (38) are above the week-51 mean (35) and the step-revision paths sit there. Beyond +2 the growth random walk spreads paths almost symmetrically, with a slight decline tilt from the −1.5%/week drift.

### 4.3 Spillover: `spillover()`

**Model (unchanged):** per-neighbour Poisson weekly hazard at the week-51 DRC incidence (431), scaled on each path by (DRC 7-day count / 431)^elasticity; per-neighbour lognormal frailty plus a shared frailty (sd 0.6); local transmission = an import followed by onward spread (`p_local_given_import`) with a lag.

**Rebasing:** 12-16 hazards × (431/438)^elasticity, news-adjusted, × `SPILL_CALIBRATION` 0.95 (≈23 weeks without a neighbour case at 380–640 DRC cases/week; none suspected or confirmed 16–23 Dec). Uganda's May–July importations (15 imported, 5 local) remain the precedent that keeps Uganda dominant.

| Neighbour | Weekly hazard 12-16 → 12-23 | Driver |
|---|---|---|
| Uganda | 0.040 → **0.039** | (0.040 × 0.984 + 0.002) × 0.95; NK cases shifting to Mutwanga (Rwenzori, near the border) and Kalunguta, Mabalako contacts fled, holiday travel; Katwa/Butembo down |
| CAR | 0.013 → **0.012** | Nord-Ubangi quiet; MSF leaving after 31 Dec |
| Rwanda | 0.012 → **0.011** | No NK case south of Lubero |
| South Sudan | 0.009 → **0.008** | HU 11 → 6; refugee flow is DRC-ward |
| Rep. Congo | 0.007 → **0.007** (held) | Tshopo 0, but unconfirmed Kisangani suspects report offsets the shrink |
| Burundi | 0.007 → **0.007** | No southward NK step |
| Tanzania / Zambia / Angola | 0.004 / 0.002 / 0.002 | Unchanged |

**Results (cumulative, imported / local):**

| | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| Uganda | 0.037 / 0.006 | 0.072 / 0.023 | 0.104 / 0.038 | 0.138 / 0.053 |
| CAR | 0.012 / 0.002 | 0.024 / 0.007 | 0.033 / 0.012 | 0.045 / 0.016 |
| Rwanda | 0.011 / 0.001 | 0.022 / 0.004 | 0.033 / 0.008 | 0.045 / 0.011 |
| South Sudan | 0.007 / 0.001 | 0.015 / 0.004 | 0.023 / 0.008 | 0.031 / 0.012 |
| Rep. Congo | 0.007 / 0.001 | 0.014 / 0.004 | 0.020 / 0.006 | 0.028 / 0.009 |
| Burundi | 0.006 / 0.001 | 0.013 / 0.003 | 0.020 / 0.006 | 0.028 / 0.008 |
| Tanzania | 0.004 / 0.000 | 0.008 / 0.002 | 0.012 / 0.003 | 0.016 / 0.004 |
| Zambia | 0.002 / 0.000 | 0.004 / 0.001 | 0.006 / 0.001 | 0.007 / 0.002 |
| Angola | 0.002 / 0.000 | 0.004 / 0.001 | 0.006 / 0.001 | 0.008 / 0.002 |
| **ANY_NEIGHBOUR** | **0.084 / 0.012** | **0.161 / 0.046** | **0.225 / 0.079** | **0.286 / 0.111** |

**ANY_NEIGHBOUR dependence:** positive dependence via the shared DRC trajectory and a common frailty (regional detection and undetected spread). ANY = share of paths with ≥1 event, clipped to [max pᵢ, min(1, Σpᵢ)]. At +4 imported: 0.138 ≤ 0.286 ≤ Σ 0.336.

**Drivers not assessed:** informal crossing volumes over the holidays; destination of displaced people from Djugu/Nizi and of fled Mabalako contacts; Kisangani river traffic; neighbour alert line lists; effect of exit screening.

### 4.4 Underreporting: `reporting_rate_draws()`

Signals pooled by precision on the logit scale plus a structural sd (cases 0.30, deaths 0.35) into ONE logit-normal reporting-rate distribution per metric. `underreporting_rate` = 1 − rate and `underreporting_factor` = 1/rate are computed from the rounded rate quantiles in reversed order (bounds swap).

**Case signals:**

| Signal | Rate | Logit sd | Basis |
|---|---|---|---|
| CFR consistency | 0.42 → **0.41** | 0.45 | 0.65 × 0.32 / 0.502 |
| Surveillance process | 0.28 → **0.27** | 0.55 | Follow-up 74% (NK 66%, Beni 32% on 17 Dec); ~1,000 Mabalako contacts fled; 296 NK suspects vs 168 samples; IRC 44.7% delaying care; partial Ituri lists |
| Official statement | 0.32 | 0.65 | "About a third"; Africa CDC "30–40% detected" |
| Model posterior | 0.47 → **0.48** | 0.65 | epiforecasts 34–68% confirmed (data to 18 Dec) |
| Post-mortem share | 0.37 → **0.36** | 0.60 | Community deaths / new cases 36.0% (wk 51) |

**Death signals:** swab coverage 0.55 → **0.54** (64% of deaths in the community; "6 in 10 outside ETCs"; 83 untested suspect deaths in NK on 17 Dec); model posterior 0.85; CFR consistency 0.64.

**Results:**
- **Cases:** reporting rate median **0.366** (90%: 0.233–0.525); underreporting rate 0.634 (0.475–0.767); factor 2.73 (1.90–4.29).
- **Deaths:** reporting rate median **0.645** (90%: 0.460–0.796); underreporting rate 0.355 (0.204–0.540); factor 1.55 (1.26–2.17).

**Implied true burden:** 13,709 / 0.366 ≈ 37,500 cases; 6,879 / 0.645 ≈ 10,700 deaths (true CFR ≈ 28.5%).
**Not assessed:** seroprevalence; national count of suspects never tested; excess mortality.

### 4.5 Late reporting: `late_reporting_draws()`

**Cohort:** onsets / deaths 14–20 Dec eventually reported, weighted within the week at −0.016/week.
**Delay model:** gamma body + long-tail mixture. Cases: body mean 9.2 d (logsd 0.20), cv 0.65, tail weight Beta(2,18), tail mean 24 d — kept (PoC strike continues, NK follow-up 66%, Christmas in the +1 week, upload lag 1–2 d). Deaths: body mean 3.7 d, cv 0.90, tail Beta(2,22), tail mean 18 d — kept.

| Metric | unreported_this_week median (90%) | late +1 / +2 / +3 / +4 | still unreported +1 / +2 / +3 / +4 |
|---|---|---|---|
| Cases | 0.840 (0.748–0.904) | 0.453 / 0.241 / 0.083 / 0.029 | 0.387 / 0.145 / 0.061 / 0.031 |
| Deaths | 0.499 (0.372–0.624) | 0.394 / 0.064 / 0.018 / 0.008 | 0.104 / 0.037 / 0.019 / 0.010 |

**Identities:** u0 = Σ late + still₊₄ on every scenario (max error 4e-16); quantiles across scenarios leave median residuals of +0.003 (cases) / +0.005 (deaths); still_unreported non-increasing in k and ≤ u0 at every quantile (validator).
**Not assessed:** onset-date curve with denominators; provincial lab queues; holiday staffing of labs.

---

## 5. Cross-deliverable reconciliation

1. **Numbers ↔ turning points.** Regime shares come from the same 40,000 paths (each path's 7-day count). The +1 window equals the +1 `new` window (7-day bridge).
   - Cases +1: decline needs < 431 e^{−0.1} = 390, between lo40 (387, q0.30) and lo30 (395, q0.35) → ≈0.32 ✓ (0.32). Reacceleration needs > 476, between hi50 (467, q0.75) and hi60 (479, q0.80) → ≈0.21 above ✓ (0.21).
   - Deaths +1: decline needs < 221, ≈ lo50 (221, q0.25) → ≈0.24 ✓ (0.24). Reacceleration needs > 270, = hi40 (270, q0.70) → ≈0.30 ✓ (0.31).
2. **Numbers ↔ underreporting.** **Stable ascertainment assumed** over the window; the strike-related follow-up drop is treated as delay (caught up inside week 51) and as a small downward nudge to the level of the case reporting rate, not as a trend. Reported deaths/cases ≈ true CFR × (death rate / case rate) = 0.285 × 0.645 / 0.366 ≈ 0.50 (using the implied cumulative CFR) or 0.32 × 0.645/0.366 ≈ 0.56 (CFR prior). The simulated ratio 0.57 sits at the upper end; as last week, the marginal case ascertainment is likely below the cumulative average (follow-up 74%, NK 66%) while deaths are still captured post mortem, so ρ follows the observed recent ratio (0.566–0.573).
3. **Late reporting ↔ underreporting.** Share of the cohort's true cases reported by +k = reporting_rate × (1 − still₊ₖ):
   - Cases: 0.366 × (1 − 0.387, 0.145, 0.061, 0.031) = **0.224, 0.313, 0.344, 0.355** → 0.366.
   - Deaths: 0.645 × (…) = **0.578, 0.621, 0.633, 0.639** → 0.645.
   - Plausible: ~22% of true week-51 cases confirmed within a week and ~63% never, consistent with follow-up of ~74% of listed contacts (most new cases not on lists) and ~64% of deaths in the community.
4. **Late reporting ↔ Numbers.** Numbers are by report date; ~45% of the week-51 cohort arrives in the +1 week and is part of its count, as in every previous week, so it is already in the level (no correction). The 15–17 Dec dip is read as strike-related delay, caught up on 18–20 Dec, consistent with the 9.2-day body and with not adding an extra backlog pulse (P_BACKLOG lowered).
5. **Spillover ↔ the rest.** Same anchor (20 Dec) and hotspot read: NK flat-to-up (Beni–Mutwanga–Oicha–Kalunguta cluster nearer the Uganda border; Katwa/Butembo down; nothing south of Lubero → Rwanda/Burundi lower); Ituri down (Aru/Mahagi side quiet → South Sudan/Uganda north lower); HU low (South Sudan); Tshopo 0 (Rep. Congo held on the unconfirmed Kisangani report); Nord-Ubangi quiet (CAR). Hazards scale path by path with the simulated DRC 7-day count, so the reacceleration paths (0.41 at +4) raise all neighbours and decline paths lower them. Death steps do not enter spillover (reporting only).

---

## 6. Self-check (`validate_output_2026-12-23.txt`)

**ALL CHECKS PASSED.**
- Headers match exactly; rows 16 / 40 / 80 / 6 / 18.
- **Numbers:** ordered non-negative integers; +1 cumulative = anchor + new at every quantile (implied anchors 13,709 / 6,879); cumulative ≥ anchor and non-decreasing.
- **Turning points:** continued + any = 1; any = plateau + peak_decline + reacceleration; from the Numbers paths.
- **Spillover:** non-decreasing; local ≤ imported; ANY within bounds.
- **Underreporting:** exact transforms with swapped bounds.
- **Late reporting:** scenario identities hold; still_unreported non-increasing and ≤ u0.
- **Shared frame:** forecast_date 2026-12-23, anchor 2026-12-20, days_from_anchor 7/14/21/28, horizon dates 27 Dec, 3 Jan, 10 Jan, 17 Jan identical across CSVs.
- `scripts/validate_forecasts.py` still passes for the legacy runs (9 runs, 0 warnings).

---

## 7. Summary

DRC's reported Bundibugyo outbreak reached 13,709 confirmed cases and 6,879 confirmed deaths on 20 Dec (INSP N-0220), with 50 cases and 38 deaths more on 21 Dec. Week 51 had 431 cases and 244 deaths, essentially flat (−1.6% / −2.8%), the fourteenth week of a 380–510 plateau: Nord-Kivu edged up (284, driven by Mutwanga, Oicha and Kalunguta as Beni fell) while Ituri fell to 141. A responder strike depressed reporting on 15–17 Dec, but it was caught up within the week. Last week's forecast scored at the 0.40/0.41 quantiles, so the drift was nudged to −1.5% a week and the death ratio kept at 0.56. The forecast is a continued plateau: median 419 new cases (90%: 325–550) and 247 deaths for the week to 27 Dec, and about 15,400 cumulative cases (14,723–16,779) and 7,900 deaths by 17 Jan, with decline and reacceleration nearly balanced by +4 (0.45 vs 0.41 for cases). Spillover risk eased slightly (ANY_NEIGHBOUR imported 0.29 by +4, Uganda 0.14); about 37% of cases and 65% of deaths are ever confirmed, and 84% of week-51 onsets were still unreported at the anchor, mostly arriving within two weeks. All five deliverables come from one parameter file and one simulation, and the reconciliations in §5 hold.
