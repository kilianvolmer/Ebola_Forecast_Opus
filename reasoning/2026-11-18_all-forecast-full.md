# BDBV DRC forecast: forecast_date 2026-11-18 (all five deliverables)

## Run frame

**Information cutoff:** 2026-11-18.

**Anchor:** **2026-11-15** (Sunday, end of epi week 46): **11,432 confirmed cases and 5,593 confirmed deaths**.
- Source: INSP SitRep N-0185, read directly from the PDF (uploaded 2026-11-17 12:02 UTC).
- US CDC (17 Nov, "as of 15 Nov") gives the identical figure. ECDC (12, 13, 16 Nov) matches INSP on 10, 11 and 14 Nov.
- The deaths anchor is INSP's continuing (unharmonised) series. The +314 Ituri harmonisation (published 30 Oct, withdrawn 31 Oct) has still not been re-adopted.
- **N-0186 (16 Nov) is also available:** 11,504 cases / 5,630 deaths, i.e. +72 cases and **+37 net deaths**. The SitRep states 39 deaths, but it reverses 2 Tshopo (Lubunga) deaths that N-0185 had entered as "en cours d'harmonisation". It was uploaded 2026-11-17 19:12 UTC, before the cutoff. The anchor stays on the Sunday grid, and 16 Nov is fixed on every simulated path (`OBS_POST_ANCHOR`).

| Horizon | Date | Days from anchor |
|---|---|---|
| +1 | 2026-11-22 | 7 |
| +2 | 2026-11-29 | 14 |
| +3 | 2026-12-06 | 21 |
| +4 | 2026-12-13 | 28 |

**Late-reporting cohort:** `current_week_ending` = 2026-11-15, i.e. onsets or deaths 9–15 Nov. The horizon weeks end 22 Nov, 29 Nov, 6 Dec and 13 Dec.

**Country:** `DRC`. **Neighbour set** (9, unchanged): Uganda, South Sudan, Central African Republic, Rwanda, Republic of the Congo, Burundi, Tanzania, Zambia, Angola, plus `ANY_NEIGHBOUR`. Kenya, Nigeria and the UK are not neighbours. They are used only as evidence on the export corridor.

**Output files:**

| Deliverable | File | Rows |
|---|---|---|
| Numbers | `forecasts/all/numbers/2026-11-18_full.csv` | 16 |
| Turning points | `forecasts/all/turning_points/2026-11-18_full.csv` | 40 |
| Spillover | `forecasts/all/spread/2026-11-18_full.csv` | 80 |
| Underreporting | `forecasts/all/underreporting/2026-11-18_full.csv` | 6 |
| Late reporting | `forecasts/all/future_underreporting/2026-11-18_full.csv` | 18 |

**Code** is in `reasoning/code/`:
- `forecast_model.py` is the model. One small addition this run: the optional `TRANSFORM_FROM_ROUNDED` flag, which derives `underreporting_rate` and `underreporting_factor` from the 3-decimal rounded reporting-rate quantiles. Without it, the cases hi90 factor was 3.98 against 1/0.252 = 3.968, which failed the self-check. Runs 2026-10-28, 2026-11-04 and 2026-11-11 do not set the flag and regenerate byte-identical (checked with `git status`).
- `params_2026_11_18.py` holds every judgment call as a named, commented constant.
- `validate.py` is the self-check.
- `run_output_2026-11-18.txt` and `validate_output_2026-11-18.txt` are the captured outputs.

```sh
python3 reasoning/code/forecast_model.py 2026-11-18 && python3 reasoning/code/validate.py 2026-11-18
```
The run needs numpy and scipy. The seed is 20261118, so it is deterministic.

**Data** is in `reasoning/data/`:
- `insp_daily.csv` and `insp_provinces.csv` now run to 16 Nov (N-0180 to N-0186 added).
- `insp_notes.md` has a new section, "Update collected 2026-11-18: N-0180..N-0186".
- `secondary_evidence.md` has a new section, "Update collected 2026-11-18 (published 11–18 Nov)", items Z0–Z11.

Data were collected by two research subagents (INSP PDFs, and the web). Their transcripts are in `transcripts/`.

---

## 1. Sources (URL, publication date, data date)

### Primary series: INSP DRC daily SitReps "MVE BDBV" (scored series)
Upload times are `date_gmt` from `https://insp.cd/wp-json/wp/v2/media?search=SitRep`.

| Data date | SitRep | URL | Uploaded (UTC) |
|---|---|---|---|
| ≤9 Nov | ≤N-0179 | see `reasoning/2026-11-11_all-forecast-full.md` §1 | |
| 10 Nov | N-0180 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N180_10-11-2026_corrige-1.pdf | 2026-11-12 05:33 |
| 11 Nov | N-0181 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N181_11-11-2026_corrige_2.pdf | 2026-11-12 22:56 |
| 12 Nov | N-0182 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N182_12-11-2026_corrige.pdf | 2026-11-14 14:16 |
| 13 Nov | N-0183 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N183_13-11-2026_corrige-VF.pdf | 2026-11-15 22:04 |
| 14 Nov | N-0184 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N184_14-11-2026_VF.pdf | 2026-11-15 22:11 |
| 15 Nov | N-0185 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N185_15-11-2026_VF-2.pdf | 2026-11-17 12:02 |
| 16 Nov | N-0186 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N186_16-11-2026_VF-1.pdf | 2026-11-17 19:12 |

**Also used:** the INSP/CNC weekly profile labelled "SE44" (`Repartition_hebdomadaire_des_cas_deces_letalite_SE44_2026.pdf`, uploaded 2026-11-17 12:18, data 1–7 Nov). It caveats its figures with "Baisse de transmission à confirmer", reports contact follow-up of 69.8%, and lists 15 health zones (HZ) silent for at least 21 days. It has no EpiEstim Rt values this time. The SE45 and SE46 profiles return 404.

### Secondary sources (details in `secondary_evidence.md`, Z-items)

| Item | Source | URL | Published | Used for |
|---|---|---|---|---|
| Z0 | ECDC event updates | https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-11-12 ; …/2026-11-13 ; …/2026-11-16 | 12, 13, 16 Nov | Cross-checks: 11,114 / 5,433 (10 Nov), 11,197 / 5,471 (11 Nov), 11,376 / 5,568 (14 Nov); new HZ Watsa; "under continuous review and harmonisation" |
| Z0 | US CDC situation summary | https://www.cdc.gov/ebola/situation-summary/index.html | 17 Nov | 11,432 / 5,593 as of 15 Nov |
| Z0 | MedicalDialogues (Africa CDC six-month totals) | https://health.medicaldialogues.in/latest-news/ebola-cases-top-11000-at-six-month-mark-challenges-remain-africa-cdc-183247 | 14 Nov | 11,145 / 5,437 regional = INSP 10 Nov + exported cases, so Africa CDC now appears to be on the unharmonised series (inference) |
| Z1 | WHO DG, third IHR Emergency Committee opening remarks | https://www.who.int/news-room/speeches/item/who-director-general-s-opening-remarks-at-the-third-ihr-emergency-committee-meeting-on-bundibugyo-virus-disease-epidemic-in-the-democratic-republic-of-the-congo---17-november-2026 | 17 Nov | "400–500 new cases are still reported every week"; "rapid transmission has been halted in most of the early epicentres"; "still expanding in some areas" |
| Z1 | WHO DG, media briefing | https://www.who.int/news-room/speeches/item/who-director-general-s-opening-remarks-at-the-media-briefing---17-november-2026 | 17 Nov | Same messages |
| Z1 | WHO DG, Member State briefing | https://www.who.int/news-room/speeches/item/who-director-general-s-opening-remarks-at-the-member-state-briefing-on-ebola-outbreak-in-the-democratic-republic-of-the-congo---11-november-2026 | 11 Nov | More than 1,000 contacts and 3 confirmed cases lost after the Cantine-Aloya attack |
| Z1 | UN News | https://news.un.org/en/story/2026/11/1168797 ; https://news.un.org/en/story/2026/11/1168827 | 13, 17 Nov | Sharp falls in Bunia, Mongbwalu, Rwampara and Nizi; new cases in rural and hard-to-reach areas |
| Z2 | UKHSA outbreaks under monitoring, week 45 | https://www.gov.uk/government/publications/outbreaks-under-monitoring-in-2026/outbreaks-under-monitoring-week-45-week-ending-8-november-2026 | 12 Nov | Cross-check |
| Z2 | US CDC CFA scenario assessment | https://www.cdc.gov/cfa-qualitative-assessments/php/data-research/eboladrc2026-scenarioassessment.html | 2 Nov (not updated) | Scenario C still listed |
| Z3 | epiforecasts BVDOutbreakSize (dev channel, data to 14 Nov) | https://epiforecasts.io/BVDOutbreakSize/dev/estimates/summary ; https://epiforecasts.io/BVDOutbreakSize/dev/forecasts/national | 17 Nov | Rt 0.90–1.02 (30% CrI), 0.69–1.28 (90%); P(R>1) in Beni 21% (was 67%); forecast for 15–21 Nov 491 (347–686) cases and 232 (179–294) deaths; infections 1.4–3.0× confirmed; joint fit fails its convergence checks |
| Z4 | Al Jazeera: Africa CDC "still not under control" | https://www.aljazeera.com/amp/news/2026/11/15/africa-cdc-says-ebola-outbreak-in-dr-congo-still-not-under-control | 15 Nov | More than 80% of new cases were not on contact lists |
| Z4 | RFI via AllAfrica | https://allafrica.com/stories/202611170097.html | 16 Nov | CAR and South Sudan are top concerns; Rwanda and Burundi if Goma or Bukavu are reached |
| Z5 | actualite.cd: ETC strike in Butembo, Katwa and Musienene | https://actualite.cd/2026/11/13/ebola-au-nord-kivu-les-prestataires-des-zones-de-sante-de-butembo-katwa-et-musienene | 13 Nov | Strike started 12 Nov |
| Z5 | MediaCongo: strike resumed as a full stoppage | https://www.mediacongo.net/article-actualite-169549_lutte_contre_ebola_reprise_de_la_greve_seche_des_prestataires_des_cte_et_services_pci_a_butembo_katwa_et_musienene.html | 17 Nov | Full stoppage from 16 Nov |
| Z5 | Radio Okapi (Butembo civil society) | https://www.radiookapi.net/2026/11/15/actualite/sante/la-societe-civile-de-butembo-alerte-sur-les-risques-lies-la-greve-des | 15 Nov | Risk alert on the strike |
| Z5 | MSF | https://www.msf.org/ebola-drc-persistent-gaps-between-resources-and-action-remain-six-months | 12 Nov | "Out of control"; only 9% of patients were known contacts; Beni nosocomial transmission |
| Z5 | Congo Quotidien: NK provincial bulletin | https://www.congoquotidien.com/2026/11/10/ebola-nord-kivu-beni-22-cas/ | 10 Nov | NK 2,754 / 1,649 against INSP 2,737 / 1,505 (death gap of about 140) |
| Z6 | Radio Okapi: Ituri DPS | http://www.radiookapi.net/2026/11/16/actualite/sante/ebola-en-ituri-baisse-des-cas-positifs-mais-les-risques-de-propagation | 16 Nov | "Baisse des cas positifs" |
| Z6 | Radio Okapi: Mambasa resurgence | https://www.radiookapi.net/2026/11/12/actualite/sante/recrudescence-des-cas-debola-mambasa-les-capacites-de-prise-en-charge | 12 Nov | Mambasa surge |
| Z6 | MediaCongo: Mandima civil society | https://www.mediacongo.net/article-actualite-169529_ebola_a_mandima_445_deces_la_societe_civile_alerte_sur_les_failles_de_la_riposte.html | 17 Nov | 627 cases and 445 deaths [UNVERIFIED]; only 8 of 34 suspects transferred |
| Z6 | RFI via Quartz FR: ADF in Mambasa | https://fr.qz.com/adf-tuent-44-civils-ituri-mambasa-rdc-111326 | 13 Nov | At least 44 civilians killed, 9–12 Nov |
| Z7 | Congo Quotidien: Bafwasende | https://www.congoquotidien.com/2026/11/14/ebola-bafwasende-soins-interrompus/ | 14 Nov | Care interrupted for about 2 weeks |
| Z7 | Oubangui Médias: CAR MoH warning | https://oubanguimedias.com/2026/11/11/ebola-rca-la-menace-se-fait-de-plus-en-plus-croissante-selon-le-ministere-d | 11 Nov | Yakoma threat opposite Ouango-Gambo and Béma |
| Z8 | Al Jazeera: Kenya discharges last patient | https://aljazeera.com/news/2026/11/11/kenya-discharges-last-ebola-patient | 11 Nov | Export corridor (non-neighbour) closing |
| Z8 | TimesLive/Reuters: Nigeria ends monitoring | https://www.timeslive.co.za/news/africa/2026-11-13-nigeria-ends-21-day-ebola-monitoring-with-no-new-cases/ | 13 Nov | All 62 contacts cleared |
| Z9 | Radio Tamazuj (South Sudan) | https://www.radiotamazuj.org/en/news/article/south-sudan-rejects-ebola-concerns-raised-by-diplomatic-missions | 13 Nov | No case; 76 alerts negative; preparedness 72.5% |

**Not found by the cutoff:** WHO AFRO SitReps 26 and 27; any Ebola DON after DON625; UKHSA week 46; ECDC updates for 17 or 18 Nov; the IHR Emergency Committee statement; an updated CDC CFA assessment; Imperial or LSHTM projections; INSP N-0187; SE45 and SE46 profiles; any news from Rwanda, Burundi, Tanzania, the Republic of the Congo, Zambia or Angola beyond general preparedness.

### Where sources disagree
- **National counts:** INSP, ECDC and US CDC agree to the digit on every matching date (10, 11, 14 and 15 Nov). INSP is used.
- **16 Nov deaths:** stated 39, net 37 because of the Lubunga reversal. The **net** value is used, since the scored series is the published cumulative.
- **Nord-Kivu deaths:** provincial bulletins run about 140 (Congo Quotidien) to 230 (actualite.cd, 10 Nov) above INSP. This is modelled as a possible step revision; it does not enter the anchor.
- **Mandima civil-society tally:** 445 deaths is unverified and probably counts suspects. It is used only as a soft underreporting signal.

---

## 2. Collected data and anchor

All figures are INSP, confirmed only.

| Date | Cum cases | Cum deaths | New cases | New deaths (community/CTE) | Contacts % |
|---|---|---|---|---|---|
| 9 Nov | 11,042 | 5,387 | 52 | 33 (19/14) | 79.7 |
| 10 Nov | 11,114 | 5,433 | 72 | 46 (30/16) | 85.5 |
| 11 Nov | 11,197 | 5,471 | 83 | 38 (28/10) | 80.9 |
| 12 Nov | 11,254 | 5,505 | 57 | 34 (19/15) | 82.6 |
| 13 Nov | 11,316 | 5,532 | 62 | 27 (14/13) | 83.8 |
| 14 Nov | 11,376 | 5,568 | 60 | 36 (14/22) | 83.1 |
| **15 Nov** | **11,432** | **5,593** | 56 | 25 (18/7) | 85.1 |
| 16 Nov (post-anchor) | 11,504 | 5,630 | 72 | 39 stated, **+37 net** | 81.6 |

**Checks:**
- Δcumulative equals the stated 24 h count every day. The only exception is the −2 Lubunga death reversal on 16 Nov.
- Provinces sum to the national total, and HZ changes equal the stated HZ counts.
- **No SitRep is missing this week.**
- The isolation headline, the lab sums and some copied paragraphs are unreliable (`insp_notes.md`), so positivity is not used as a signal.

**Weekly series (INSP):**

| Epi week | 39 | 40 | 41 | 42 | 43 | 44 | 45 | 46 |
|---|---|---|---|---|---|---|---|---|
| Cases | 383 | 487 | 463 | 486 | 508 | 472 | 458 | **442** |
| Deaths | 192 | 224 | 233 | 221 | 285 | 239 | 228 | **239** |
| Deaths/cases | 0.501 | 0.460 | 0.503 | 0.455 | 0.561 | 0.506 | 0.498 | 0.541 |

**Provinces, week 46 vs week 45 (cases / deaths):**
- **Ituri:** 227 / 112 vs 223 / 121, flat. Bunia rose 35 → 51 and Mangala 21 → 31; Mandima fell 79 → 65. ADF massacres in Mambasa, 9–12 Nov.
- **Nord-Kivu:** 169 / 113 vs 202 / 93. Cases fell 16% while deaths rose.
  - Beni fell 103 → 71 and Oicha rose 13 → 25.
  - 13 Nov had only 7 NK cases on a half-size lab run (150 samples).
  - The Butembo/Katwa/Musienene ETC strike began 12 Nov and became a full stoppage on 16 Nov.
  - Only 247 Ervebo doses were left on 14 Nov.
- **Haut-Uélé:** 35 / 11 vs 24 / 9 (+46%). Watsa became a new HZ on 11 Nov (Kibali/Durba gold-mine zone, 10 cases by 16 Nov), bringing the total to 68 of 178 HZ.
- **Tshopo:** 10 / 3. Bafwasende had its first case since the response there was suspended.
- **Nord-Ubangi:** +1. Its tables omit a positive infant and a CTE death mentioned in the text at Wapinda.
- **Others:** 0.

**Reporting artefacts in week 46:**
- The Butembo/Katwa/Musienene strike.
- Partial alert days (12 and 15 Nov); Haut-Uélé alerts ND on 4 of 7 days.
- The Ituri contact list collapsed to 5,298 on 14 Nov.
- The Lubunga harmonisation flip.
- The Nord-Ubangi lab (Radi One) opened on 15 Nov with a 51-sample backlog.
- No death harmonisation was adopted (Ituri "A ventiler" stays at 493).

**Anchor:** 11,432 cases and 5,593 deaths on 15 Nov; cumulative CFR 48.9%.

---

## 3. Previous forecasts against observed

All horizons ending 15 Nov: observed 442 new / 11,432 cumulative cases and 239 new / 5,593 cumulative deaths. Positions are interpolated within the quantile grid (script in the session; method as in earlier runs).

| Run (horizon) | New cases: median [90%] → position | New deaths: median [90%] → position | Cumulative cases / deaths position |
|---|---|---|---|
| 11-11 (+1) | 445 [347–582] → **0.48** | 232 [176–538] → **0.57** | 0.48 / 0.57 |
| 11-04 (+2) | 468 [289–756] → 0.42 | 238 [152–532] → 0.51 | 0.40 / 0.38 |
| 10-28 (+3) | 548 [269–1,118] → 0.31 | 275 [144–519] → 0.36 | 0.27 / 0.28 |
| 10-21 (+4) | 480 [189–1,221] → 0.44 | 224 [94–529] → 0.55 | 0.46 / 0.62 |

**Turning points (11-11, +1):**
- **Cases:** L = log(442/458) = −0.036, so "continued plateau". The forecast gave it 0.47, the modal outcome.
- **Deaths:** L = log(239/228) = +0.047, so "continued plateau". The forecast gave it 0.43, also modal.
- The +314 Ituri step (P = 0.08 that week) and the NK step (0.03) did not occur.

**Spillover (11-11, +1):** ANY_NEIGHBOUR imported was 0.099 and local 0.021. No neighbour reported a case, consistent with the forecast.

**Diagnosis:** two straight weeks of nearly centred 1-week forecasts (0.41/0.37, then 0.48/0.57). Over the last two scoring dates, all 16 horizon positions fell between 0.26 and 0.62, inside the 50% bands. The intervals may be slightly too wide. They are kept, because the backtest does not include the regime-change risks now visible: the NK strike, HU expansion and Mambasa insecurity.

**Changes made in response:**
- `R0_MEAN` −0.015 → **−0.02**: a third consecutive small decline, the WHO/Ituri decline statements, and the strike depressing NK reported counts.
- `RHO_MEDIAN` 0.495 → **0.50**: week-46 ratio 0.541; 9-week mean 0.499.
- Sunday day-of-week factor 1.02 → **1.00**: 15 Nov had 56 against a week mean of 63.
- Ituri step hazard → 0.05/0.04/0.03/0.03 (**P by +4 = 0.14**, was 0.21).
- NK step hazard → 0.025/week (**P by +4 = 0.10**), size 230 → 190.

---

## 4. Methods

Model `reasoning/code/forecast_model.py` (unchanged apart from the rounding flag), parameters `params_2026_11_18.py`.

### 4.1 Numbers: `simulate_numbers()`
40,000 paths of daily reported confirmed counts, 16 Nov to 13 Dec.

**Level.** `LEVEL_MEDIAN` = (0.8 × 442 + 0.2 × 458) / 7 × e^{0.5×(−0.02)} = **63.0 cases a day**, lognormal sd 0.07.

**Growth.** r₀ ~ N(**−0.02**, 0.17); weekly r ← 0.80 r + N(0, 0.12).
- **Down:**
  - Three successive declines (−7%, −3%, −3.5%).
  - WHO DG: "rapid transmission halted in most early epicentres".
  - UN News and the Ituri DPS report declines.
  - epiforecasts Rt 0.90–1.02 (30% CrI); P(R>1) in Beni 21%.
  - SE44: "baisse à confirmer".
  - NK −16%, partly from the strike (ascertainment, not transmission).
- **Up:**
  - Haut-Uélé +46%, with new HZ Watsa (a mining zone).
  - Bunia, Mangala and Oicha rising.
  - Bafwasende's first case under a suspended response.
  - ADF massacres in Mambasa; more than 1,000 contacts lost after Cantine-Aloya.
  - More than 80% of new cases not on contact lists.
  - NK vaccine nearly exhausted.
  - 16 Nov = 72.
- **Net:** a small downward tilt (×0.98 a week).

**epiforecasts check:** its median for 15–21 Nov is 491. Its last two forecasts ran about 10% high (511 vs 458; 252 vs 228); corrected, that gives about 445, against this model's 451 for 16–22 Nov.

**Observed post-anchor day.** On every path, 16 Nov = 72 cases and 37 deaths. The +1 window (16–22 Nov) is therefore 72 + six simulated days of about 63, ≈ 450.

**Noise and backlog:**
- Day-of-week factors are all 1.00.
- NB k = 18 (cases), 12 (deaths).
- Backlog pulses: probability **0.12** a week, up to 30% of a week's cases, half with deaths at 40% of the pulse. Drivers: a catch-up when the NK strike ends, the Nord-Ubangi lab backlog, and Haut-Uélé alerts ND.

**Deaths.** Expected deaths = ρ × expected cases 3 days earlier, with **ρ median 0.50** (sd 0.08, random walk 0.05 a week).

**Step revisions.** At most one adoption per step per path; added on the Wednesday of the adoption week.
- **Ituri +314:** 314 × lognormal(0.10). Hazard 0.05, 0.04, 0.03, 0.03, so P(by +1) 0.05, (+2) 0.09, (+3) 0.12, (+4) **0.14**.
  - Judgment: 16 days without re-adoption; ECDC no longer flags it; Africa CDC's totals now match the unharmonised series.
- **NK reconciliation:** 190 × lognormal(0.35). Hazard 0.025 a week, so P(by +4) **0.10**.
  - Judgment: the gap is real (about 140–230) but nothing signals a reconciliation.

**Results** (`run_output_2026-11-18.txt`):

| Horizon | New cases: median [50%; 90%] | Cumulative cases: median [90%] | New deaths: median [50%; 90%] | Cumulative deaths: median [90%] |
|---|---|---|---|---|
| +1 (22 Nov) | 451 [409–498; 355–582] | 11,883 [11,787–12,014] | 229 [205–258; 177–490] | 5,822 [5,770–6,083] |
| +2 (29 Nov) | 433 [357–527; 270–697] | 12,320 [12,081–12,675] | 221 [184–267; 142–433] | 6,051 [5,932–6,361] |
| +3 (6 Dec) | 428 [319–573; 210–873] | 12,753 [12,309–13,514] | 218 [166–291; 112–471] | 6,289 [6,064–6,692] |
| +4 (13 Dec) | 423 [287–626; 163–1,093] | 13,179 [12,489–14,581] | 218 [149–319; 88–549] | 6,532 [6,171–7,159] |

**How interval width changes with horizon:**
- **New cases.** At +1 the 90% interval is ×0.79–×1.29 of the median. It reflects level uncertainty, one week of growth, NB noise and backlog, and it is narrow because one of the seven days is known. By +4 it is ×0.39–×2.58: the growth random walk compounds, and the lognormal makes it right-skewed.
- **Cumulative.** Relative widths grow more slowly, because they sum increments along each path.
- **New deaths.** At +1 the hi90 (490) reflects the ~7% of paths where a step lands that week; below the 0.90 quantile, deaths are ρ × cases.
- **Cumulative deaths.** Steps are permanent, so they lift the upper cumulative quantiles at every later horizon.

**+1 cumulative = anchor + +1 new at every quantile:**
- Medians: 11,432 + 451 = 11,883 and 5,593 + 229 = 5,822.
- Deaths hi90: 5,593 + 490 = 6,083.

**Consistency.** The median ratio of new deaths to new cases is 0.51. The median cumulative CFR goes from 49.0% at +1 to 49.3% at +4, against 48.9% now.

### 4.2 Turning points: `classify()` on the same 40,000 paths

**Current dynamics:**

| | Cases | Deaths |
|---|---|---|
| Weeks 41–46 | 463 → 486 → 508 → 472 → 458 → 442 | 233 → 221 → 285 → 239 → 228 → 239 |
| Latest log step (`G_NOW`) | −0.036 (×0.965 a week; halving in ~19 weeks if sustained) | +0.047 (×1.05) |
| Three-week mean step | −0.047 | −0.058 (driven by the week-43 spike) |
| Rt proxy, Rt ≈ e^{2g} (serial interval ≈ 2 weeks) | ≈0.93 (last week), ≈0.91 (3 weeks) | ≈1.10 (last week), ≈0.89 (3 weeks) |

**Current regime:** **plateau** for both metrics. Cases have spent nine weeks at 383–508, and each of the three declines lies inside ±0.10. Deaths have been 228–239 for three weeks. Each metric is classified against its own week-46 base: 442 cases, 239 deaths.

**Classification.** L = log(7-day count ending at horizon k / week-46 count).
- |L| ≤ 0.10 → `continued_trend` (the plateau persists).
- L > 0.10 → `reacceleration`.
- L < −0.10 → `peak_decline`.
- `plateau` = 0 by construction, because the current regime is already a plateau.
- Probabilities are path shares. The three change components are rounded, `any_substantial_change` is their sum, and `continued_trend` = 1 − any.

| Metric | Horizon | Continued | Plateau | Peak decline | Reacceleration | Any change |
|---|---|---|---|---|---|---|
| Cases | +1 | 0.51 | 0 | 0.20 | 0.29 | 0.49 |
| Cases | +2 | 0.27 | 0 | 0.39 | 0.34 | 0.73 |
| Cases | +3 | 0.18 | 0 | 0.44 | 0.38 | 0.82 |
| Cases | +4 | 0.14 | 0 | 0.46 | 0.40 | 0.86 |
| Deaths | +1 | 0.42 | 0 | 0.37 | 0.21 | 0.58 |
| Deaths | +2 | 0.27 | 0 | 0.47 | 0.26 | 0.73 |
| Deaths | +3 | 0.19 | 0 | 0.49 | 0.32 | 0.81 |
| Deaths | +4 | 0.14 | 0 | 0.49 | 0.37 | 0.86 |

**Interpretation:**
- **Cases +1:** reacceleration (0.29) is ahead of decline (0.20). The known 16 Nov value (72) is above the daily level, and the base week (442) is the lowest in seven weeks. From +2 on, the downward tilt makes decline slightly favoured.
- **Deaths +1:** decline (0.37) is favoured. Week 46 deaths (239) were high relative to cases (ratio 0.54), while the model's ρ is 0.50, so a typical next week of about 225 is already near the −0.10 threshold (216). Reacceleration includes the ~5–7% of step paths.

### 4.3 Spillover: `spillover()`

**Model (unchanged).** A Poisson weekly hazard per neighbour at the week-46 DRC incidence (442), scaled on each path by (DRC 7-day count / 442)^elasticity. Each neighbour has its own frailty, and all share a common frailty (sd 0.6). Local transmission requires an import plus onward spread (`p_local_given_import`), with a lag. One-off exposures enter as named events.

**Calibration.** About 18 weeks with no confirmed case in any neighbour, at 380–640 DRC cases a week. Uganda had 15 imported and 5 local cases in May–July. No neighbour reported even a suspected case on 11–18 Nov.

**Rebasing.** Last run's hazards rescaled by (442/458)^elasticity, then adjusted:

| Neighbour | Weekly hazard | Driver |
|---|---|---|
| Uganda | 0.037 → 0.0357 → **0.035** | Down: Beni down (103 → 71; P(R>1) 21%). Up: Oicha up, Mutwanga active, Bunia up (Mahagi/Aru routes), lost contacts after Cantine. |
| South Sudan | 0.0095 → 0.0093 → **0.011** | Haut-Uélé +46%; new HZ Watsa (mining, mobile workforce, towards the Aru/West Nile/South Sudan triangle). Offset: 76 South Sudanese alerts all negative. |
| CAR | 0.017 → 0.0166 → **0.017** | CAR MoH warning (11 Nov); Wapinda positive infant and CTE death not yet tabulated; new Nord-Ubangi lab. |
| Rwanda | 0.0105 → **0.010** | NK −16%. The Butembo strike lowers detection on the southern axis. |
| Burundi | 0.0083 → **0.008** | Rescale only. |
| Rep. Congo, Tanzania, Zambia, Angola | unchanged | No news. Tshopo +10, river port at Kisangani, too small to change. |

**One-off Uganda event (Kampala exposure linked to the Nigerian case).** The prior p = 0.020 had cdf 0.50 by +1. With no Ugandan case, the posterior is 0.020 × 0.50 / (1 − 0.010) = **0.010**. The 42 days since the 7 Oct onset have now passed, so the remaining cdf is 0.70 / 1.00 / 1.00 / 1.00.

**Results (cumulative):**

| | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| Uganda, imported / local | 0.042 / 0.012 | 0.077 / 0.031 | 0.107 / 0.045 | 0.136 / 0.058 |
| CAR, imported | 0.017 | 0.034 | 0.050 | 0.064 |
| South Sudan, imported | 0.011 | 0.021 | 0.031 | 0.041 |
| Rwanda, imported | 0.010 | 0.020 | 0.030 | 0.040 |
| Burundi, imported | 0.008 | 0.016 | 0.024 | 0.031 |
| Rep. Congo, imported | 0.007 | 0.013 | 0.020 | 0.027 |
| Tanzania / Zambia / Angola, imported (+4) | | | | 0.017 / 0.007 / 0.009 |
| **ANY_NEIGHBOUR, imported / local** | 0.097 / 0.019 | 0.179 / 0.060 | 0.247 / 0.095 | **0.307 / 0.126** |

**ANY_NEIGHBOUR dependence assumption.** Dependence is positive: all neighbours share the DRC trajectory and a common frailty that stands for undetected regional spread and regional detection effort. ANY is therefore the share of paths with an event in at least one neighbour; it lies between the largest single value and the independence value, and is clipped to [max pᵢ, min(1, Σ pᵢ)] of the rounded values. At +4: 0.136 ≤ 0.307 ≤ Σ 0.372.

**Drivers not assessed:** informal crossing volumes; where the dispersed Cantine patients and lost contacts went; Watsa–Aru–Arua mining traffic; CAR and South Sudan alert line lists; river traffic at Yakoma.

### 4.4 Underreporting: `reporting_rate_draws()`

Signals are pooled by precision on the logit scale, plus a structural sd (cases 0.30, deaths 0.35), into ONE logit-normal reporting-rate distribution per metric. `underreporting_rate` = 1 − rate and `underreporting_factor` = 1/rate are computed from the rounded rate quantiles in reversed order.

**Case signals:**

| Signal | Rate | Logit sd | Basis |
|---|---|---|---|
| CFR consistency | 0.43 | 0.45 | Observed CFR 48.9% vs true ~32%, deaths ascertained ~0.66: 0.66 × 0.32 / 0.489 = 0.43 |
| Surveillance process | 0.32 | 0.55 | Follow-up ↑ to ~83%, but >80% of new cases not on contact lists (Africa CDC), MSF 9% known contacts; >1,000 contacts lost; Bafwasende closed; HU alerts ND; NK ETC strike |
| Official statement | 0.32 | 0.65 | "About a third"; Africa CDC "30–40% detected" |
| Model posterior | 0.47 → **0.48** | 0.60 → **0.65** | epiforecasts (data to 14 Nov): infections 1.4–3.0× confirmed; the fit does not converge |
| Post-mortem share | 0.40 | 0.60 | Community deaths / new cases 32.1% |

**Death signals:**
- Swab coverage 0.57: about two-thirds of deaths are in the community; Tshopo bodies unswabbed; 95.5% of under-5 deaths in the community (SE44); the unverified Mandima tally.
- Model posterior 0.85.
- CFR consistency 0.64.

**Results:**
- **Cases:** logit mean −0.443, sd 0.392. Reporting rate median **0.390** (90%: 0.252–0.550); underreporting rate 0.610 (0.450–0.748); factor 2.56 (1.82–3.97).
- **Deaths:** logit mean 0.659, sd 0.462. Reporting rate median **0.658** (90%: 0.475–0.804); underreporting rate 0.342 (0.196–0.525); factor 1.52 (1.24–2.11).

**Implied true burden:** about 29,300 cases and 8,500 deaths (true CFR ≈ 29%).

**Not assessed:** seroprevalence; a national count of suspects never tested; the basis of the official ratios; Mandima's line list.

### 4.5 Late reporting: `late_reporting_draws()`

**Cohort:** onsets (cases) and deaths (deaths) on 9–15 Nov that will eventually be reported, weighted within the week by `COHORT_WEEKLY_GROWTH` = −0.036.

**Delay model:** a gamma body plus a long-tail mixture.
- **Cases:** body mean 8.4 → **8.6 days**. The strike became a full stoppage on 16 Nov, exactly when this cohort's specimens are due; the Nord-Ubangi lab has a backlog; Haut-Uélé alerts are ND. Offset: contact follow-up is back to ~83%. Tail Beta(2,20), mean 24 days.
- **Deaths:** body mean 3.4 → **3.5 days**. The strike affects NK swab and burial teams, and the Wapinda death is not yet tabulated.

**Results** (medians; 90% interval for u0):

| Metric | unreported_this_week | late +1 / +2 / +3 / +4 | still unreported +1 / +2 / +3 / +4 |
|---|---|---|---|
| Cases | 0.822 (0.723–0.893) | 0.473 / 0.226 / 0.070 / 0.023 | 0.348 / 0.122 / 0.051 / 0.026 |
| Deaths | 0.482 (0.356–0.609) | 0.385 / 0.058 / 0.016 / 0.008 | 0.097 / 0.036 / 0.018 / 0.010 |

**Identities:**
- On every scenario u0 = Σ late + still₊₄; the maximum error is 4e-16.
- Taking quantiles across scenarios leaves median residuals of +0.004 (cases) and +0.005 (deaths).
- still_unreported is non-increasing in k and ≤ u0 at every quantile (validator).

**Not assessed:** an onset-date curve with denominators; provincial lab queues; the duration of the strike.

---

## 5. Cross-deliverable reconciliation

1. **Numbers ↔ turning points.** The regime shares come from the same 40,000 paths, using each path's 7-day count.
   - **Cases +1:**
     - Decline needs < 442 × e^{−0.1} = 400. That is between lo60 (399, the 0.20 quantile) and lo50 (409, 0.25), so ≈0.20, matching 0.20.
     - Reacceleration needs > 488. That is between hi40 (487, 0.70) and hi50 (498, 0.75), so ≈0.29 lies above, matching 0.29.
   - **Deaths +1:**
     - Decline needs < 216. That is between lo30 (215, 0.35) and lo20 (220, 0.40), so ≈0.37, matching 0.37.
     - Reacceleration needs > 264. That is between hi50 (258, 0.75) and hi60 (267, 0.80), so ≈0.21, matching 0.21.

2. **Numbers ↔ underreporting.**
   - **Stable ascertainment is assumed** over the window, so Numbers are reported counts directly.
   - The NK strike and insecurity are modelled as a slightly negative growth tilt (−0.02) plus a backlog pulse (0.12/week), not as a change in the reporting rate.
   - Reported deaths/cases ≈ true CFR × (death rate / case rate) = 0.29 × 0.658 / 0.390 ≈ 0.49. This is consistent with ρ = 0.50 and the simulated ratio of 0.51 (which includes steps).
   - The death steps are reports of old deaths, not a change in ascertainment of new ones.

3. **Late reporting ↔ underreporting.** The share of the cohort's true cases reported by +k = reporting_rate × (1 − still₊ₖ):
   - **Cases:** 0.254, 0.342, 0.370, 0.380, converging to 0.390.
   - **Deaths:** 0.594, 0.635, 0.646, 0.651, converging to 0.658.
   - **Plausible:** about a quarter of true week-46 infections are confirmed within a week of the week's end, and about 61% are never confirmed. That is consistent with more than 80% of cases not being on contact lists, so most are found late (after care-seeking or post mortem) or not at all.

4. **Late reporting ↔ Numbers.**
   - Numbers are by report date. About 47% of the week-46 cohort arrives in the +1 week (16–22 Nov) and is part of its count; with near-flat incidence this yields the near-flat median of 451.
   - The NK dip (13 Nov: 7 cases on a half-size lab run) and the strike sit within the cohort's still-unreported share (u0 = 0.822, slightly up), so the level was not cut to the late-week NK rate.
   - The backlog pulse (0.12/week) represents a catch-up when the strike ends.
   - The Ituri and NK death gaps are old-cohort backlogs, so they appear in Numbers (as steps), not in the week-46 cohort fractions.

5. **Spillover ↔ the rest.** Same anchor (15 Nov) and hotspot reading.
   - NK activity is concentrated at Beni (falling), Oicha and Mutwanga (Uganda side). Butembo/Katwa (Rwanda/Uganda south) has a strike, so detection is lower.
   - Ituri: Bunia and Mangala rising (Mahagi/Aru → Uganda/West Nile), Mambasa insecurity (inland).
   - Haut-Uélé rising, with Watsa new (South Sudan/Uganda side).
   - Nord-Ubangi: Yakoma/Wapinda (CAR side).
   - Hazards scale path by path with the simulated DRC 7-day count. The case reacceleration paths (0.40 at +4) raise Uganda and Rwanda one-for-one (elasticity 1) and the more distant borders less (0.5–0.8); the decline paths (0.46) lower them.
   - Death steps do not enter spillover, because they are reporting only.

---

## 6. Self-check (`validate_output_2026-11-18.txt`)

**ALL CHECKS PASSED.**
- Headers match exactly; rows are 16 / 40 / 80 / 6 / 18.
- **Numbers:** quantiles are ordered non-negative integers. +1 cumulative = anchor + new at every quantile (implied anchors 11,432 and 5,593). Cumulative ≥ anchor and non-decreasing across horizons.
- **Turning points:** continued + any = 1, and any = plateau + peak_decline + reacceleration.
- **Spillover:** non-decreasing; local ≤ imported; ANY within its bounds.
- **Underreporting:** exact transforms with swapped bounds.
- **Late reporting:** fractions in [0,1]; still_unreported ≤ u0 and non-increasing in k at every quantile.
- **Shared frame:** forecast_date 2026-11-18, anchor 2026-11-15, days_from_anchor 7/14/21/28 and the horizon dates are identical across the CSVs.
- `scripts/validate_forecasts.py` still passes for the legacy runs (9 runs, 0 warnings).

---

## 7. Summary

DRC's reported Bundibugyo outbreak reached 11,432 confirmed cases and 5,593 deaths on 15 Nov (INSP N-0185), with 72 more cases on 16 Nov. Week 46 had 442 cases (−3.5%, the third small decline in a row) and 239 deaths (+5%), so the nine-week plateau continues. Ituri was flat, Nord-Kivu fell 16% amid an ETC strike in Butembo/Katwa, and Haut-Uélé rose 46% with a new health zone (Watsa).

The 1-week forecast from 11 Nov was well centred (cases at the 0.48 quantile, deaths 0.57), so the method is kept. The changes are a slightly stronger downward tilt (−2%/week), ρ = 0.50, and lower odds of the Ituri +314 death harmonisation (0.14 by 13 Dec).

The forecast is a flat-to-gently-easing plateau: median 451 new cases (90%: 355–582) and 229 deaths in the week to 22 Nov, and about 13,180 cumulative cases and 6,530 deaths by 13 Dec. Spillover risk is essentially unchanged (ANY_NEIGHBOUR imported 0.31 by +4; Uganda 0.14, CAR 0.06, South Sudan 0.04). About 39% of cases and 66% of deaths are ever confirmed, and ~82% of week-46 onsets were unreported at the anchor, nearly all arriving within two weeks. All five deliverables come from one parameter file and one simulation, and the reconciliations in §5 hold.
