# BDBV DRC forecast: forecast_date 2026-12-02 (all five deliverables)

## Run frame

**Information cutoff:** 2026-12-02.

**Anchor:** **2026-11-29** (Sunday, end of epi week 48): **12,366 confirmed cases and 6,082 confirmed deaths**.
- Source: INSP SitRep N-0199, read directly from the PDF (uploaded 2026-11-30 18:53 UTC).
- No death harmonisation has been adopted. Ituri's 'A ventiler' row stays at 493, and the Ituri +314 step has not reappeared.
- **Not available:** N-0200 (30 Nov) and N-0201 (1 Dec) were not online at the cutoff (404 on 2026-12-02 00:11 UTC). There are therefore no post-anchor observations (`OBS_POST_ANCHOR` is empty).
- **Cross-checks:**
  - US CDC situation summary (page dated 1 Dec): 12,366 / 6,082 as of 29 Nov.
  - ECDC (26 Nov): 12,021 / 5,904 as of 24 Nov.
  - Outbreak News Today, ContagionLive and AP/PBS (29–30 Nov): 12,254 / 6,025 as of 27 Nov.
  - UKHSA week 47 (26 Nov): 11,762 / 5,775 as of 20 Nov.
  - All agree with INSP to the digit (AB0).

| Horizon | Date | Days from anchor |
|---|---|---|
| +1 | 2026-12-06 | 7 |
| +2 | 2026-12-13 | 14 |
| +3 | 2026-12-20 | 21 |
| +4 | 2026-12-27 | 28 |

**Late-reporting cohort:** `current_week_ending` = 2026-11-29, i.e. onsets or deaths on 23–29 Nov. The horizon weeks end 6, 13, 20 and 27 Dec.

**Country:** `DRC`. **Neighbour set** (9, unchanged): Uganda, South Sudan, Central African Republic, Rwanda, Republic of the Congo, Burundi, Tanzania, Zambia and Angola, plus `ANY_NEIGHBOUR`.

**Output files:**

| Deliverable | File | Rows |
|---|---|---|
| Numbers | `forecasts/all/numbers/2026-12-02_full.csv` | 16 |
| Turning points | `forecasts/all/turning_points/2026-12-02_full.csv` | 40 |
| Spillover | `forecasts/all/spread/2026-12-02_full.csv` | 80 |
| Underreporting | `forecasts/all/underreporting/2026-12-02_full.csv` | 6 |
| Late reporting | `forecasts/all/future_underreporting/2026-12-02_full.csv` | 18 |

**Code** is in `reasoning/code/`:
- `forecast_model.py` is the model, **unchanged** this run.
- `params_2026_12_02.py` holds every judgment call as a named, commented constant.
- `validate.py` is the self-check.
- `run_output_2026-12-02.txt` and `validate_output_2026-12-02.txt` are the captured outputs.

```sh
python3 reasoning/code/forecast_model.py 2026-12-02 && python3 reasoning/code/validate.py 2026-12-02
```
The run needs numpy and scipy. The seed is 20261202, so it is deterministic.

**Data** is in `reasoning/data/`:
- `insp_daily.csv` and `insp_provinces.csv` now run to 29 Nov (N-0194 to N-0199 added).
- `insp_notes.md` has a new section, "Update collected 2026-12-02: N-0194..N-0199", with consistency checks, the daily, weekly, provincial and health-zone tables, and artefacts.
- `secondary_evidence.md` has a new section, "Update collected 2026-12-02 (published 25 Nov–2 Dec)", items AB0–AB11 (AB0 totals, AB1 epiforecasts, AB2 WHO, AB3 UKHSA, AB4 Nord-Kivu, AB5 Ituri, AB6 HU/Tshopo/NU, AB7 vaccines, AB8 underreporting, AB9 neighbours, AB10 implications, AB11 not found).

Data were collected by two research subagents, one for the INSP PDFs and one for web evidence. Their transcripts are in `transcripts/`.

---

## 1. Sources (URL, publication date, data date)

### Primary series: INSP DRC daily SitReps "MVE BDBV" (scored series)
Upload times are `date_gmt` from `https://insp.cd/wp-json/wp/v2/media?search=SitRep&per_page=50&orderby=date`, read on 2026-12-01/02. All URLs start with `https://insp.cd/wp-content/uploads/2026/11/`.

| Data date | SitRep | File | Uploaded (UTC) |
|---|---|---|---|
| ≤23 Nov | ≤N-0193 | see `reasoning/2026-11-25_all-forecast-full.md` §1 | |
| 24 Nov | N-0194 | SitRep_N194_24-11-2026_corrige_VF.pdf | 2026-11-26 00:25 |
| 25 Nov | N-0195 | SitRep_N195_25-11-2026_corrige_VF.pdf | 2026-11-27 06:04 |
| 26 Nov | N-0196 | SitRep_N196_26-11-2026_corrige_VF.pdf | 2026-11-27 19:25 |
| 27 Nov | N-0197 | SitRep_N197_27-11-2026_corrigee_VF.pdf | 2026-11-29 11:32 |
| 28 Nov | N-0198 | SitRep_N198_28-11-2026_corrige_VF-2.pdf | 2026-11-30 18:45 |
| 29 Nov | N-0199 | SitRep_N199_29-11-2026_corrige_VF.pdf | 2026-11-30 18:53 |

**Also used:** the INSP/CNC weekly profile SE46, which covers 15–21 Nov (445 cases, 244 deaths) and was uploaded on 30 Nov. Its new Rt page gives **Katwa an Rt of 1.32** (doubling in 19 days), the only zone flagged as rising.
- **Not found:** N-0200 and N-0201 (404); the SE47 profile.

### Secondary sources (details in `secondary_evidence.md`, AB-items)

| Item | Source | URL | Published | Used for |
|---|---|---|---|---|
| AB0 | US CDC situation summary | https://www.cdc.gov/ebola/situation-summary/index.html | 1 Dec | Cross-check: 12,366 / 6,082 (29 Nov) |
| AB0 | ECDC event update | https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-11-26 | 26 Nov | Cross-check: 12,021 / 5,904 (24 Nov); 69 HZ; follow-up 85.1% |
| AB3 | UKHSA week 47 | https://www.gov.uk/government/publications/outbreaks-under-monitoring-in-2026/outbreaks-under-monitoring-week-47-week-ending-22-november-2026 | 26 Nov | Cross-check: 11,762 / 5,775 (20 Nov) |
| AB0 | Outbreak News Today; ContagionLive; PBS/AP; AA | https://outbreaknewstoday.substack.com/p/drc-ebola-death-tally-tops-6000 ; https://www.contagionlive.com/view/ebola-outbreak-tops-12-000-cases-as-drc-deaths-pass-6000 ; https://www.pbs.org/newshour/world/ebola-death-toll-in-congo-exceeds-6000-as-attacks-disrupt-health-response ; https://www.aa.com.tr/fr/sante/rdc-l-%C3%A9pid%C3%A9mie-d-ebola-franchit-le-seuil-des-6-000-morts/4142211 | 29–30 Nov | 12,254 / 6,025 (27 Nov); Beni Ngongolio health centre attacked 29 Nov |
| AB0 | UN News FR | https://news.un.org/fr/story/2026/11/1159911 | 26 Nov | +66 / +37 on 24 Nov |
| AB1 | epiforecasts BVDOutbreakSize (dev and stable, data to 24 Nov) | https://epiforecasts.io/BVDOutbreakSize/dev/forecasts/national ; https://epiforecasts.io/BVDOutbreakSize/dev/estimates/summary ; https://epiforecasts.io/BVDOutbreakSize/dev/evaluation/forecast/national | about 1 Dec | Rt about 0.98 (90%: 0.66–1.45). Forecast for 25 Nov–1 Dec: **493 (357–673) cases** and 238 (181–299) deaths. 34–68% of infections confirmed. Its case forecasts are biased +0.43 (over-prediction); Katwa P(R>1) = 0.56. |
| AB2 | WHO: updated temporary recommendations | https://www.who.int/news/item/27-11-2026-who-issues-updated-ebola-response-recommendations--calling-for-improved-security-and-accelerated-research | 27 Nov | PHEIC continues; 94 attacks on health care. Nothing on death harmonisation. |
| AB4 | reporter.cd; actualite.cd; radiomoto.net | https://www.reporter.cd/ebola-au-nord-kivu-le-gouverneur-suspend-les-deuils-et-autorise-seulement-20-personnes-a-participer-aux-enterrements/ ; https://actualite.cd/2026/11/28/ebola-suspension-des-cultes-la-memoire-des-defunts-et-des-veillees-mortuaires-au-nord ; https://www.radiomoto.net/2026/11/26/nord-kivu-face-a-ebola-le-gouvernorat-interdit-les-veillees-mortuaires-et-les-messes-de-requiem-dans-toute-la-province/ | 26–28 Nov | NK ban on wakes; burials limited to 20 people (a downward pressure on transmission) |
| AB5 | actualite.cd; Radio Okapi; Congo Quotidien | https://actualite.cd/2026/11/28/ebola-en-ituri-apres-le-transfert-du-cte-de-mongbwalu-msf-releve-des-insuffisances-dans ; https://www.radiookapi.net/2026/11/26/actualite/sante/ebola-en-ituri-msf-transfere-la-gestion-du-centre-de-traitement-de ; https://www.congoquotidien.com/2026/11/30/ebola-mongbwalu-cte-reste-ouvert/ | 26–30 Nov | MSF hands the Mongbwalu ETC to the MoH and says the outbreak is "probably underestimated" (underreporting signal) |
| AB8 | actualite.cd: MSF staff infections | https://actualite.cd/2026/11/27/ebola-en-rdc-29-membres-des-equipes-de-msf-infectes-trois-deces-depuis-le-debut-de | 27 Nov | Health-worker infections, 29 cumulative |
| AB5 | Nature World News | https://www.natureworldnews.com/articles/74085/20261126/who-pulls-its-ebola-team-out-mongbwalu-fighting-spreads-through-congos-ituri-province.htm | 26 Nov | WHO team withdrawn from Mongbwalu (ascertainment loss) |
| AB6 | Radio Okapi: Bafwasende | https://www.radiookapi.net/2026/11/28/actualite/sante/ebola-bafwasende-les-autorites-preparent-la-reprise-des-activites-de | 28 Nov | Suspended since late October; resumption "being prepared" |
| AB5 | Radio Okapi: free care in 14 Ituri HZ; World Bank USD 50M | https://www.radiookapi.net/2026/11/26/actualite/sante/ebola-gratuite-des-soins-dans-14-zones-de-sante-de-lituri ; https://www.radiookapi.net/2026/11/27/actualite/sante/ebola-en-ituri-50-millions-usd-de-la-banque-mondiale-pour-appuyer-les | 26–27 Nov | Care-seeking support (slow-acting) |
| AB7 | CEPI; Al Jazeera | https://cepi.net/first-vaccine-designed-bundibugyo-ebolavirus-begins-efficacy-testing-drc ; https://www.aljazeera.com/news/2026/11/28/uganda-starts-mrna-ebola-vaccine-trial-in-first-for-africa | 28–30 Nov | ChAdOx1 BDBV ring trial in Bunia from 30 Nov; Uganda mRNA trial. No effect within the horizon. |
| AB0/AB4 | Bénin Web TV; WSWS | https://beninwebtv.com/ebola-rdc-6000-morts-nord-kivu-novembre-2026/ ; https://www.wsws.org/en/articles/2026/12/01/ilcq-d01.html | 29 Nov–1 Dec | Context (NK share, 6,000 deaths) |
| AB9 | Neighbours (searches across all 9) | see `secondary_evidence.md` AB9; IOM SitRep 28: https://reliefweb.int/report/democratic-republic-congo/multi-country-bundibugyo-ebola-virus-disease-outbreak-situation-report-no-28-16-22-november-2026 (403, snippet only) | 25 Nov–2 Dec | **No suspected or confirmed case in any neighbour.** Nigeria's countdown ends about 8 Dec, Kenya's about 23 Dec. |
| AB2 | ReliefWeb: PHEIC temporary recommendations | https://reliefweb.int/report/democratic-republic-congo/public-health-emergency-international-concern-pheic-epidemic-ebola-bundibugyo-virus-disease-democratic-republic-congo-temporary-recommendations-november-2026 | Nov | Exit screening recommended |

**Not found by the cutoff:**
- INSP N-0200 and later; SE47.
- ECDC after 26 Nov; UKHSA week 48; WHO DON631; WHO AFRO SitRep 28.
- The SAGE outcome on Ervebo; an Africa CDC briefing.
- Outcomes of the Butembo and Isiro strikes; the state of the CRP fighting after 25 Nov; follow-up at Kibirizi.

### Where sources disagree
No disagreement on any matching date: 20, 24, 27 and 29 Nov all agree. INSP is used throughout.

---

## 2. Collected data and anchor

All figures are INSP, confirmed only.

| Date | Cum cases | Cum deaths | New cases | New deaths |
|---|---|---|---|---|
| 22 Nov (last anchor) | 11,886 | 5,832 | 65 | 22 |
| 23 Nov | 11,955 | 5,867 | 69 | 35 |
| 24 Nov | 12,021 | 5,904 | 66 | 37 |
| 25 Nov | 12,089 | 5,943 | 68 | 39 |
| 26 Nov | 12,176 | 5,978 | 87 | 35 |
| 27 Nov | 12,254 | 6,025 | 78 | 47 |
| 28 Nov | 12,318 | 6,056 | 64 | 31 |
| **29 Nov** | **12,366** | **6,082** | 48 | 26 |

**Checks** (`insp_notes.md`):
- Δcumulative equals the stated 24-hour count every day, nationally, by province and by health zone.
- Provinces sum to the national totals.
- **No SitRep is missing.**

**Weekly series (INSP):**

| Epi week | 40 | 41 | 42 | 43 | 44 | 45 | 46 | 47 | 48 |
|---|---|---|---|---|---|---|---|---|---|
| Cases | 487 | 463 | 486 | 508 | 472 | 458 | 442 | 454 | **480** |
| Deaths | 224 | 233 | 221 | 285 | 239 | 228 | 239 | 239 | **250** |
| Deaths/cases | 0.460 | 0.503 | 0.455 | 0.561 | 0.506 | 0.498 | 0.541 | 0.526 | 0.521 |

Week 48 deaths: 157 in the community and 93 in treatment centres.

**Provinces, week 48 vs week 47 (cases / deaths):**
- **Nord-Kivu:** 255 / 151 vs 227 / 139.
- **Ituri:** 185 / 89 vs 199 / 90.
- **Haut-Uélé:** 30 / 10 vs 27 / 10.
- **Tshopo:** 10 / 0 vs 1 / 0, restarting at Makiso-Kisangani (8) and Kabondo (2).
- **Others:** Nord-Ubangi, Bas-Uélé, Sud-Kivu and Sud-Ubangi had 0.

**Top health zones:** Beni 113, Bunia 53, Mandima 43, **Mabalako 27 (×4)**, Oicha 26, Rwampara 24, Mutwanga 22, Lita 17, Katwa 16 (19 deaths), Musienene 14.
- Watsa 8 and Mongbwalu 9 rose; Mangala fell from 18 to 3.
- **No new health zone** (69 of 178). Kibirizi stays at 1 case.

**Reporting artefacts:**
- **Partial alerts:** on 28 Nov Nord-Kivu sent 0 alerts. On 29 Nov the Ituri death-alert cells are blank.
- **Ituri contact list:** it swings between about 16,500 and 28,000.
- **Lab suspensions:** labs at Nizi and Lita were suspended for insecurity.
- **Copied paragraphs:** several are carried over from earlier reports, e.g. Haut-Uélé vaccination and Nord-Kivu lab counts (details in `insp_notes.md`).
- **Upload lags:** 1–2 days.

**Anchor:** 12,366 cases and 6,082 deaths on 29 Nov; cumulative CFR 49.2%.

---

## 3. Previous forecasts against observed

All horizons ending 29 Nov. Observed: 480 new / 12,366 cumulative cases and 250 new / 6,082 cumulative deaths. The position is the observed value's quantile level, linearly interpolated within each run's published quantile grid (inline script in the session transcript).

| Run (horizon) | New cases: median [90%] → position | New deaths: median [90%] → position | Cumulative cases / deaths position |
|---|---|---|---|
| 11-25 (+1) | 461 [365–591] → **0.61** | 235 [182–421] → **0.64** | 0.61 / 0.64 |
| 11-18 (+2) | 433 [270–697] → 0.63 | 221 [142–433] → 0.67 | 0.60 / 0.62 |
| 11-11 (+3) | 449 [221–916] → 0.56 | 229 [116–516] → 0.58 | 0.52 / 0.48 |
| 10-28 / 11-04 (+4) | 457 [174–1,210] → 0.53 | 231 [93–595] → 0.55 | 0.47 / 0.39 |

**Turning points (11-25, +1):**
- **Cases:** L = log(480/454) = +0.056, so "continued plateau". The forecast gave it 0.51, the modal outcome.
- **Deaths:** L = +0.045, so "continued plateau". The forecast gave it 0.45, also modal.

**Spillover (11-25, +1):** ANY_NEIGHBOUR imported was 0.101 and local 0.012. No neighbour case was reported.

**Diagnosis:**
- Every position sits inside the 50% interval, so the calibration is good.
- The observations sit slightly above the median: deaths have been under-forecast at +1 in three consecutive runs (0.57, 0.60, 0.64), and cases came in at 0.61.

**Changes made in response:**
- `R0_MEAN` 0.00 → **+0.01**.
- `RHO_MEDIAN` 0.51 → **0.52**.
- Ituri step hazard → 0.03/0.03/0.02/0.02 (P by +4 = **0.10**).
- NK step hazard → 0.015 a week (P by +4 = **0.06**).
- Late-reporting body mean for cases 8.6 → **8.8 days**.
- `R0_SD` stays at 0.16, because all positions are inside 0.39–0.67.

---

## 4. Methods

The model is `reasoning/code/forecast_model.py` (unchanged; design described in its docstring and in earlier reasoning files). The parameters are in `params_2026_12_02.py`.

### 4.1 Numbers: `simulate_numbers()`
40,000 paths of daily reported confirmed counts, 30 Nov to 27 Dec.

**Level.** `LEVEL_MEDIAN` = (0.8 × 480 + 0.2 × 454)/7 × e^{0.005} = **68.2 cases a day**, lognormal sd 0.07.
- The late-week dip (64 and 48 cases) coincides with Nord-Kivu sending 0 alerts and with blank Ituri cells, so it is not treated as a level change.

**Growth.** r₀ ~ N(**+0.01**, 0.16); weekly r ← 0.80 r + N(0, 0.12).
- **Up:**
  - NK +12%: Mabalako ×4, Beni 113.
  - Katwa Rt 1.32 (INSP SE46) and P(R>1) = 0.56 (epiforecasts).
  - Tshopo restarted in Kisangani; Watsa and Mongbwalu rose.
  - Contact follow-up fell to about 77–78%.
  - The Nizi and Lita labs were suspended, and a health centre was attacked in Beni.
- **Down:**
  - Ituri −7% (Mangala 18 → 3).
  - Nord-Kivu banned wakes and limited burials (26 Nov).
  - Nord-Kivu was resupplied with vaccine (7,500 doses).
  - The epiforecasts Rt is about 0.98, and its 493 forecast is biased high by about 10–15%, which corrects to about 430–450.
- **Net:** a slight upward tilt.

**Noise and backlog.**
- Day-of-week factors are all 1.00.
- NB k = 18 (cases), 12 (deaths).
- Backlog pulses: probability 0.12 a week, up to 30% of a week's cases, with deaths at 40% of the pulse. Drivers: the lab suspensions, the strikes, and Bafwasende's planned resumption.

**Deaths.** Expected deaths = ρ × expected cases 3 days earlier, with **ρ median 0.52** (sd 0.08, random walk 0.05 a week).
- Week 48's ratio was 0.521, and the last three weeks averaged 0.529.

**Step revisions** (reports of old deaths, added on the Wednesday of the adoption week):
- **Ituri +314:** P by +4 = 0.10. It has gone 30 days without re-adoption.
- **NK reconciliation:** 190 deaths, P by +4 = 0.06.

**Results** (`run_output_2026-12-02.txt`):

| Horizon | New cases: median [50%; 90%] | Cumulative cases: median [90%] | New deaths: median [50%; 90%] | Cumulative deaths: median [90%] |
|---|---|---|---|---|
| +1 (6 Dec) | 486 [436–541; 374–634] | 12,852 [12,740–13,000] | 252 [223–285; 188–378] | 6,334 [6,270–6,460] |
| +2 (13 Dec) | 491 [408–592; 312–780] | 13,347 [13,080–13,734] | 255 [215–306; 167–436] | 6,596 [6,461–6,878] |
| +3 (20 Dec) | 495 [374–657; 251–988] | 13,846 [13,355–14,683] | 259 [199–338; 138–509] | 6,869 [6,621–7,285] |
| +4 (27 Dec) | 496 [341–727; 199–1,245] | 14,349 [13,573–15,884] | 260 [182–375; 110–623] | 7,144 [6,753–7,837] |

**How interval width changes with horizon:**
- **New cases.** At +1 the 90% interval is ×0.77–×1.30 of the median: level uncertainty, one week of growth, NB noise and backlog pulses. No post-anchor day is known this run, so +1 is slightly wider than last week's (×0.79–×1.28). By +4 it is ×0.40–×2.51: the growth random walk compounds, and the lognormal makes it right-skewed.
- **Cumulative.** Relative widths grow more slowly, because each path sums its increments.
- **New deaths at +1.** The hi90 (378) is lifted by the roughly 3% of paths where the Ituri step lands that week.
- **Cumulative deaths.** Steps are permanent, so they lift the upper quantiles at every later horizon.

**+1 cumulative = anchor + +1 new at every quantile:** 12,366 + 486 = 12,852 and 6,082 + 252 = 6,334. The validator confirms the implied anchors are 12,366 and 6,082 at every quantile.

**Consistency.** The median ratio of new deaths to new cases is 0.519–0.524. The median cumulative CFR goes from 49.3% to 49.6% at +4.

### 4.2 Turning points: `classify()` on the same 40,000 paths

**Current dynamics:**

| | Cases | Deaths |
|---|---|---|
| Weeks 43–48 | 508 → 472 → 458 → 442 → 454 → 480 | 285 → 239 → 228 → 239 → 239 → 250 |
| Latest log step (`G_NOW`) | +0.056 (×1.06 a week; doubling in about 12 weeks if sustained) | +0.045 |
| Three-week mean step | +0.027 | +0.015 |
| Rt proxy, Rt ≈ e^{2g} (serial interval about 2 weeks) | ≈1.12 (last week), ≈1.06 (3 weeks) | ≈1.09 / ≈1.03 |

External Rt estimates: epiforecasts about 0.98 (90%: 0.66–1.45); INSP Katwa 1.32.

**Current regime:** **plateau** for both metrics. Cases have spent eleven weeks at 383–508. Underneath, NK is rising and Ituri falling. Each metric is classified against its own week-48 base: 480 cases, 250 deaths.

**Classification.** L = log(7-day count ending at horizon k / week-48 count).
- |L| ≤ 0.10 → `continued_trend` (the plateau persists).
- L > 0.10 → `reacceleration`.
- L < −0.10 → `peak_decline`.
- `plateau` = 0 by construction, because the current regime is already a plateau.
- Each regime's probability is the share of paths in it, rounded to 2 dp.

| Metric | Horizon | Continued | Plateau | Peak decline | Reacceleration | Any change |
|---|---|---|---|---|---|---|
| Cases | +1 | 0.47 | 0 | 0.24 | 0.29 | 0.53 |
| Cases | +2 | 0.28 | 0 | 0.33 | 0.39 | 0.72 |
| Cases | +3 | 0.19 | 0 | 0.38 | 0.43 | 0.81 |
| Cases | +4 | 0.14 | 0 | 0.40 | 0.46 | 0.86 |
| Deaths | +1 | 0.42 | 0 | 0.28 | 0.30 | 0.58 |
| Deaths | +2 | 0.30 | 0 | 0.32 | 0.38 | 0.70 |
| Deaths | +3 | 0.20 | 0 | 0.37 | 0.43 | 0.80 |
| Deaths | +4 | 0.14 | 0 | 0.40 | 0.46 | 0.86 |

**Interpretation:**
- Reacceleration now leads decline at every horizon, reflecting the small positive drift and the right-skewed lognormal growth.
- **Cases +1:** decline (0.24) is slightly larger than last week's (0.21), because the median of 486 sits only just above the base of 480 and no post-anchor day is fixed.
- **Deaths:** reacceleration includes the Ituri and NK step paths.

### 4.3 Spillover: `spillover()`

**Model (unchanged).** A Poisson weekly hazard per neighbour at the week-48 DRC incidence (480), scaled on each path by (DRC 7-day count / 480)^elasticity.
- Each neighbour has its own lognormal frailty, and all share a common frailty (sd 0.6).
- Local transmission requires an import plus onward spread (`p_local_given_import`), with a lag.

**Calibration.** About 20 weeks with no confirmed case in any neighbour, at 380–640 DRC cases a week. Uganda had 15 imported and 5 local cases in May–July. No neighbour reported a suspected or confirmed case on 25 Nov–2 Dec (AB9).

**Rebasing.** Last run's hazards rescaled by (480/454)^elasticity, then adjusted:

| Neighbour | Weekly hazard | Driver |
|---|---|---|
| Uganda | 0.042 → **0.044** | Rescale only. NK +12%: Beni, Mabalako, Katwa Rt>1, Mutwanga on the Kasindi corridor. Vaccine resupply offsets. |
| Rwanda | 0.015 → 0.016 → **0.014** | Kibirizi/Kanyabayonga stayed at 1 case; no further southward step |
| Burundi | 0.009 → **0.008** | Same reasoning as Rwanda |
| Republic of the Congo | 0.007 → **0.008** | Tshopo restarted in Kisangani, the Congo River hub |
| South Sudan | 0.010 (unchanged) | HU 27 → 30 and Watsa +8, but HU had 0 on 29 Nov |
| CAR | 0.015 (unchanged) | NU 0 in the table for 15 days; one unconfirmed Radi-One positive on 28 Nov |
| Tanzania, Zambia, Angola | unchanged | No news |

**Results (cumulative):**

| | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| Uganda, imported / local | 0.044 / 0.006 | 0.084 / 0.026 | 0.124 / 0.043 | 0.161 / 0.061 |
| CAR, imported | 0.015 | 0.030 | 0.044 | 0.059 |
| Rwanda, imported | 0.014 | 0.028 | 0.043 | 0.056 |
| South Sudan, imported | 0.010 | 0.019 | 0.029 | 0.038 |
| Rep. Congo, imported | 0.009 | 0.016 | 0.024 | 0.032 |
| Burundi, imported | 0.008 | 0.016 | 0.024 | 0.032 |
| Tanzania / Zambia / Angola, imported (+4) | | | | 0.017 / 0.008 / 0.008 |
| **ANY_NEIGHBOUR, imported / local** | 0.101 / 0.012 | 0.187 / 0.056 | 0.265 / 0.094 | **0.331 / 0.129** |

**ANY_NEIGHBOUR dependence assumption.** Dependence is positive: all neighbours share the DRC trajectory and a common frailty that stands for undetected regional spread and regional detection effort. ANY is the share of paths with an event in at least one neighbour, clipped to [max pᵢ, min(1, Σ pᵢ)]. At +4: 0.161 ≤ 0.331 ≤ Σ 0.411.

**Drivers not assessed:** informal crossing volumes; where Djugu's displaced people go; Kisangani river traffic; the CAR and South Sudan alert line lists; the effect of the exit screening in WHO's temporary recommendations.

### 4.4 Underreporting: `reporting_rate_draws()`

Signals are pooled by precision on the logit scale, plus a structural sd (cases 0.30, deaths 0.35), into ONE logit-normal reporting-rate distribution per metric. `underreporting_rate` = 1 − rate and `underreporting_factor` = 1/rate are computed from the rounded rate quantiles in reversed order, so lo and hi swap.

**Case signals:**

| Signal | Rate | Logit sd | Basis |
|---|---|---|---|
| CFR consistency | 0.43 | 0.45 | 0.66 × 0.32 / 0.492 |
| Surveillance process | 0.31 → **0.30** | 0.55 | Follow-up about 77–78%; NK 0 alerts on 28 Nov; Nizi and Lita labs suspended; Bafwasende suspended; MSF says the outbreak is "probably underestimated" (AB5, AB8) |
| Official statement | 0.32 | 0.65 | "About a third"; Africa CDC "30–40% detected" |
| Model posterior | 0.48 | 0.65 | epiforecasts: 34–68% of infections confirmed (AB1) |
| Post-mortem share | 0.38 | 0.60 | Community deaths / new cases 32.7% in week 48 |

**Death signals (unchanged):** swab coverage 0.57 (157 of 250 deaths in the community); model posterior 0.85; CFR consistency 0.64.

**Results:**
- **Cases:** reporting rate median **0.383** (90%: 0.245–0.539); underreporting rate 0.617 (0.461–0.755); factor 2.61 (1.86–4.08).
- **Deaths:** reporting rate median **0.660** (90%: 0.475–0.805); underreporting rate 0.340 (0.195–0.525); factor 1.52 (1.24–2.11).

**Implied true burden:** about 12,366 / 0.383 ≈ 32,300 cases and 6,082 / 0.660 ≈ 9,200 deaths (true CFR ≈ 29%).

**Not assessed:** seroprevalence; a national count of suspects never tested; the excess mortality since the Reuters analysis.

### 4.5 Late reporting: `late_reporting_draws()`

**Cohort:** onsets (cases) and deaths (deaths) on 23–29 Nov that will eventually be reported, weighted within the week at +0.056 a week.

**Delay model:** a gamma body plus a long-tail mixture.
- **Cases:** body mean 8.6 → **8.8 days** (the Nizi and Lita lab suspensions, NK alert gaps and 1–2-day upload lags), cv 0.65; tail weight Beta(2,20), tail mean 24 days.
- **Deaths:** body mean 3.5 days (unchanged).

**Results** (medians; 90% interval for u0):

| Metric | unreported_this_week | late +1 / +2 / +3 / +4 | still unreported +1 / +2 / +3 / +4 |
|---|---|---|---|
| Cases | 0.832 (0.737–0.899) | 0.467 / 0.234 / 0.075 / 0.025 | 0.363 / 0.130 / 0.054 / 0.027 |
| Deaths | 0.488 (0.361–0.614) | 0.390 / 0.059 / 0.016 / 0.007 | 0.097 / 0.035 / 0.018 / 0.010 |

**Identities:**
- On every scenario u0 = Σ late + still₊₄; the maximum error is 4e-16.
- Taking quantiles across scenarios leaves median residuals of +0.004 (cases) and +0.006 (deaths).
- still_unreported is non-increasing in k and ≤ u0 at every quantile (validator).

**Not assessed:** an onset-date curve with denominators; provincial lab queues; when the Nizi and Lita labs reopen.

---

## 5. Cross-deliverable reconciliation

1. **Numbers ↔ turning points.** The regime shares come from the same 40,000 paths, using each path's 7-day count. The +1 window is the +1 `new` window, because the bridge is exactly 7 days.
   - **Cases +1:**
     - Decline needs < 480 × e^{−0.1} = 434. That is just below lo50 (436, the 0.25 quantile), so ≈0.24, matching 0.24.
     - Reacceleration needs > 530. That is between hi40 (528, 0.70) and hi50 (541, 0.75), so ≈0.29 lies above, matching 0.29.
   - **Deaths +1:**
     - Decline needs < 226. That is between lo50 (223, 0.25) and lo40 (229, 0.30), so ≈0.28, matching 0.28.
     - Reacceleration needs > 276. That is between hi40 (277, 0.70) and hi30 (270, 0.65), so ≈0.30, matching 0.30.

2. **Numbers ↔ underreporting.**
   - **Stable ascertainment is assumed** over the window, so Numbers are reported counts directly.
   - The lab suspensions and alert gaps are treated as temporary ascertainment dips. They appear as backlog pulses and the level weighting, not as a change in the reporting rate.
   - Reported deaths/cases ≈ true CFR × (death rate / case rate) = 0.29 × 0.660 / 0.383 ≈ 0.50. This is consistent with ρ = 0.52 and the simulated ratio of 0.52.

3. **Late reporting ↔ underreporting.** The share of the cohort's true cases reported by +k = reporting_rate × (1 − still₊ₖ):
   - **Cases:** 0.383 × (1 − 0.363, 0.130, 0.054, 0.027) = 0.244, 0.333, 0.362, 0.372, converging to 0.383.
   - **Deaths:** 0.596, 0.636, 0.648, 0.653, converging to 0.660.
   - **Plausible:** about a quarter of true week-48 infections are confirmed within a week, and about 62% are never confirmed. That is consistent with follow-up of about 77% (with most new cases not on contact lists) and about 63% of deaths happening in the community.

4. **Late reporting ↔ Numbers.**
   - Numbers are by report date. About 47% of the week-48 cohort arrives in the +1 week and is part of its count.
   - The 28–29 Nov dip (64, 48) falls inside the cohort's unreported share (u0 = 0.832) and coincides with alert gaps. It is read as reporting noise, so the level was not cut.
   - The backlog-pulse probability (0.12) covers a catch-up when the labs reopen.

5. **Spillover ↔ the rest.** Same anchor (29 Nov) and hotspot reading.
   - **NK:** rising, toward Uganda (Beni, Mabalako, Mutwanga, Katwa). The southward step toward Rwanda and Burundi is not continuing.
   - **Ituri:** easing.
   - **Haut-Uélé:** flat (South Sudan side).
   - **Kisangani:** restart (Rep. Congo).
   - **Nord-Ubangi:** quiet (CAR side).
   - Hazards scale path by path with the simulated DRC 7-day count. The reacceleration paths (0.46 at +4) raise Uganda and Rwanda one-for-one, and the decline paths lower them.
   - Death steps do not enter spillover, because they are reporting only.

---

## 6. Self-check (`validate_output_2026-12-02.txt`)

**ALL CHECKS PASSED.**
- Headers match exactly; rows are 16 / 40 / 80 / 6 / 18.
- **Numbers:** quantiles are ordered non-negative integers. +1 cumulative = anchor + new at every quantile (implied anchors 12,366 and 6,082). Cumulative ≥ anchor and non-decreasing across horizons.
- **Turning points:** continued + any = 1, and any = plateau + peak_decline + reacceleration.
- **Spillover:** non-decreasing; local ≤ imported; ANY within its bounds.
- **Underreporting:** exact transforms with swapped bounds.
- **Late reporting:** the scenario identities hold; still_unreported is non-increasing and ≤ u0.
- **Shared frame:** forecast_date 2026-12-02, anchor 2026-11-29, days_from_anchor 7/14/21/28 and horizon dates 6, 13, 20 and 27 Dec are identical across the CSVs.
- `scripts/validate_forecasts.py` still passes for the legacy runs (9 runs, 0 warnings).

---

## 7. Summary

DRC's reported Bundibugyo outbreak reached 12,366 confirmed cases and 6,082 confirmed deaths on 29 Nov (INSP N-0199). Week 48 had 480 cases (+5.7%) and 250 deaths (+4.6%), which keeps the eleven-week plateau but at its upper half. Nord-Kivu is rising (+12%; Mabalako ×4, Katwa Rt 1.32) while Ituri eases (−7%), and Tshopo restarted in Kisangani.

Last week's forecasts were well calibrated but slightly low (positions 0.53–0.67), so the drift was tilted to +1% a week and ρ raised to 0.52. The forecast is a flat-to-slightly-rising plateau: median 486 new cases (90%: 374–634) and 252 deaths for the week to 6 Dec, and about 14,350 cumulative cases (13,573–15,884) and 7,140 deaths by 27 Dec. Reacceleration (0.29 at +1, 0.46 at +4) slightly outweighs decline (0.24, 0.40).

Spillover risk is essentially unchanged: ANY_NEIGHBOUR imported 0.33 by +4, Uganda 0.16. About 38% of cases and 66% of deaths are ever confirmed, and 83% of week-48 onsets were still unreported at the anchor, mostly arriving within two weeks. All five deliverables come from one parameter file and one simulation, and the reconciliations in §5 hold.
