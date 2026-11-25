# BDBV DRC forecast: forecast_date 2026-11-25 (all five deliverables)

## Run frame

**Information cutoff:** 2026-11-25.

**Anchor:** **2026-11-22** (Sunday, end of epi week 47): **11,886 confirmed cases and 5,832 confirmed deaths**.
- Source: INSP SitRep N-0192, read directly from the PDF (uploaded 2026-11-24 23:06 UTC).
- The deaths anchor is INSP's continuing (unharmonised) series. The Ituri +314 harmonisation (published 30 Oct, withdrawn 31 Oct) has not been re-adopted ('A ventiler' stays at 493 through 23 Nov).
- **N-0193 (23 Nov) is also available:** 11,955 cases and 5,867 deaths (+69 / +35). It was uploaded 2026-11-24 23:11 UTC, before the cutoff. The anchor stays on the Sunday grid, and 23 Nov is fixed on every simulated path (`OBS_POST_ANCHOR`).
- **Cross-checks:**
  - ECDC (19 Nov, data to 16 Nov: 11,504 / 5,630).
  - WHO DON630 (20 Nov, data to 17 Nov: 11,613 / 5,678).
  - US CDC (23 Nov, "as of 20 Nov": 11,762 / 5,775).
  - All agree with INSP to the digit (AA0, AA1).

| Horizon | Date | Days from anchor |
|---|---|---|
| +1 | 2026-11-29 | 7 |
| +2 | 2026-12-06 | 14 |
| +3 | 2026-12-13 | 21 |
| +4 | 2026-12-20 | 28 |

**Late-reporting cohort:** `current_week_ending` = 2026-11-22, i.e. onsets or deaths on 16–22 Nov. The horizon weeks end 29 Nov, 6 Dec, 13 Dec and 20 Dec.

**Country:** `DRC`. **Neighbour set** (9, unchanged): Uganda, South Sudan, Central African Republic, Rwanda, Republic of the Congo, Burundi, Tanzania, Zambia and Angola, plus `ANY_NEIGHBOUR`.

**Output files:**

| Deliverable | File | Rows |
|---|---|---|
| Numbers | `forecasts/all/numbers/2026-11-25_full.csv` | 16 |
| Turning points | `forecasts/all/turning_points/2026-11-25_full.csv` | 40 |
| Spillover | `forecasts/all/spread/2026-11-25_full.csv` | 80 |
| Underreporting | `forecasts/all/underreporting/2026-11-25_full.csv` | 6 |
| Late reporting | `forecasts/all/future_underreporting/2026-11-25_full.csv` | 18 |

**Code** is in `reasoning/code/`:
- `forecast_model.py` is the model. It is **unchanged** this run; regenerating runs 2026-11-11 and 2026-11-18 gives byte-identical CSVs.
- `params_2026_11_25.py` holds every judgment call as a named, commented constant.
- `validate.py` is the self-check.
- `run_output_2026-11-25.txt` and `validate_output_2026-11-25.txt` are the captured outputs.

```sh
python3 reasoning/code/forecast_model.py 2026-11-25 && python3 reasoning/code/validate.py 2026-11-25
```
The run needs numpy and scipy. The seed is 20261125, so it is deterministic.

**Data** is in `reasoning/data/`:
- `insp_daily.csv` and `insp_provinces.csv` now run to 23 Nov (N-0187 to N-0193 added).
- `insp_notes.md` has a new section, "Update collected 2026-11-25: N-0187..N-0193", with consistency checks, the daily series, weekly, provincial and health-zone tables, and copy artefacts.
- `secondary_evidence.md` has a new section, "Update collected 2026-11-25 (published 18–25 Nov)", items AA0–AA13.

Data were collected by two research subagents, one for the INSP PDFs and one for web evidence. Their transcripts are in `transcripts/`.

---

## 1. Sources (URL, publication date, data date)

### Primary series: INSP DRC daily SitReps "MVE BDBV" (scored series)
Upload times are `date_gmt` from `https://insp.cd/wp-json/wp/v2/media?search=SitRep&per_page=50&orderby=date`, read on 2026-11-25.

| Data date | SitRep | URL | Uploaded (UTC) |
|---|---|---|---|
| ≤16 Nov | ≤N-0186 | see `reasoning/2026-11-18_all-forecast-full.md` §1 | |
| 17 Nov | N-0187 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N187_17-11-2026_corrige_VF.pdf | 2026-11-19 12:29 |
| 18 Nov | N-0188 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N188_18-11-2026_corrige_VF.pdf (re-uploaded as `…_VF-2.pdf` on 2026-11-20 16:02, identical text) | 2026-11-19 15:18 |
| 19 Nov | N-0189 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N189_19-11-2026_corrige_VF.pdf | 2026-11-21 09:11 |
| 20 Nov | N-0190 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N190_20-11-2026_corrige_VF-1.pdf | 2026-11-22 09:31 |
| 21 Nov | N-0191 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N191_21-11-2026_corrige_VF-1-1.pdf | 2026-11-24 23:01 |
| 22 Nov | N-0192 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N192_22-11-2026_corrige_VF.pdf | 2026-11-24 23:06 |
| 23 Nov | N-0193 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N193_23-11-2026_corrige_VF.pdf | 2026-11-24 23:11 |

**Also used:** the INSP/CNC weekly profile "SE45" (https://insp.cd/wp-content/uploads/2026/11/Repartition_hebdomadaire_des_cas_deces_letalite_SE45_2026.pdf, uploaded 2026-11-21 10:37). It covers 8–14 Nov: 456 cases and 245 deaths. Its 21-day top-five table lists Beni 309 (+75%) and Mutwanga 71 (+492%). Several of its pages are copied from SE44.
- **Not found:** N-0194 (24 Nov), which returns 404; the SE46 and SE47 profiles.

### Secondary sources (details in `secondary_evidence.md`, AA-items)

| Item | Source | URL | Published | Used for |
|---|---|---|---|---|
| AA0 | ECDC event update | https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-11-19 | 19 Nov | Cross-check: 11,504 / 5,630 (16 Nov) |
| AA0 | US CDC situation summary | https://www.cdc.gov/ebola/situation-summary/index.html | 23 Nov | Cross-check: 11,762 / 5,775 as of 20 Nov |
| AA0 | Outbreak News Today | https://outbreaknewstoday.substack.com/p/ebola-outbreak-update-as-of-november-a41 | 24 Nov | Cross-check for 19–20 Nov |
| AA0 | reporter.cd (Conseil des ministres) | https://www.reporter.cd/ebola-beni-enregistre-30-nouveaux-cas-et-14-deces-le-nord-kivu-concentre-651-des-nouvelles-infections/ | 23 Nov | 17 Nov: NK 71 of 109, Beni 30 |
| AA1 | WHO DON630 | https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON630 | 20 Nov | 21-day trend to 17 Nov: Ituri −13%, NK +8% (7-day +40%), HU +13%, Tshopo −47%. 452 of 720 deaths since 28 Oct were in the community. 20 of 68 health zones (HZ) are silent. PHEIC maintained (18 Nov). |
| AA2 | WHO AFRO external SitRep 27 | https://www.afro.who.int/countries/kenya/publication/ebola-bundibugyo-virus-disease-outbreak-democratic-republic-congo-uganda-weekly-external-situation | posted 18–25 Nov (data to 15 Nov) | Week 46 = 442 / 239 confirmed; 7-day average 62–65 a day |
| AA3 | UKHSA week 46 | https://www.gov.uk/government/publications/outbreaks-under-monitoring-in-2026/outbreaks-under-monitoring-week-46-week-ending-15-november-2026 | 19 Nov | Cross-check |
| AA4 | epiforecasts BVDOutbreakSize, dev release (data to 20 Nov) | https://epiforecasts.io/BVDOutbreakSize/dev/forecasts/national ; https://epiforecasts.io/BVDOutbreakSize/dev/estimates/summary | 24 Nov | Rt 0.90–1.03 (30% CrI), 0.70–1.30 (90%). Forecast for 21–27 Nov: **508 (366–703)** cases and 233 (182–294) deaths. Infections 1.4–3.0× confirmed. Its own evaluation page shows over-prediction (bias +0.43). |
| AA4 | epiforecasts, stable release (data to 18 Nov) | https://epiforecasts.io/BVDOutbreakSize/stable/forecasts/national | about 21 Nov | 536 (385–740) cases for 19–25 Nov; fails its convergence checks |
| AA5 | actualite.cd; UN News; Al Jazeera | https://actualite.cd/2026/11/24/ituri-ebola-le-personnel-de-loms-et-du-ministere-de-la-sante-evacue-sain-et-sauf-dakwe ; https://news.un.org/en/story/2026/11/1168858 ; https://www.aljazeera.com/news/2026/11/23/who-chief-calls-for-peace-amid-heavy-fighting-in-ebola-hit-dr-congo-region | 22–24 Nov | Army–CRP fighting in Djugu from 21 Nov. WHO and MoH staff were trapped at Akwe and evacuated on 24 Nov; the Mongbwalu team was relocated; displaced people are arriving in Bunia. |
| AA6 | Radio Okapi; MediaCongo | https://www.radiookapi.net/2026/11/20/actualite/sante/insecurite-et-ebola-entrainent-la-fermeture-de-plusieurs-structures ; https://www.mediacongo.net/article-actualite-169683_ebola_en_ituri_suspension_des_activites_sanitaires_dans_l_aire_de_sante_de_lwemba.html | 20 Nov | 7 of 17 Mambasa-Centre health centres closed (ADF). Lwemba (Mandima) suspended since 16 Nov. |
| AA7 | actualite.cd: first case at Kanyabayonga (Kibirizi HZ, Rutshuru) | https://actualite.cd/2026/11/23/ebolarutshuru-un-premier-cas-confirme-kanyabayonga-dans-la-zone-de-sante-de-kibirizi | 23 Nov | New HZ on the southward road to Goma |
| AA7 | Congo Quotidien: Nord-Kivu strike and minimum service | https://www.congoquotidien.com/2026/11/22/ebola-nord-kivu-arret-service-minimum/ | 22 Nov | Strike unresolved; no end found |
| AA7 | actualite.cd: FRN takes Kanjanja (Lubero) | https://actualite.cd/2026/11/24/lubero-les-rebelles-du-frn-semparent-de-lagglomeration-de-kanjanja-et-se-rapprochent-de | 24 Nov | Insecurity on the Lubero–Beni axis |
| AA8 | Radio Okapi: Isiro ETC strike | https://www.radiookapi.net/2026/11/20/actualite/sante/riposte-contre-ebola-les-agents-disiro-annoncent-une-greve-pour-reclamer | 20 Nov | Full strike from 21 Nov |
| AA8 | Congo Quotidien: Isiro "deuxième vague" | https://www.congoquotidien.com/2026/11/22/ebola-isiro-sept-cas-confirmes/ | 22 Nov | Haut-Uélé |
| AA8 | Radio Okapi: Wapinda youth parliament | https://www.radiookapi.net/2026/11/23/actualite/sante/ebola-le-parlement-des-jeunes-de-wapinda-denonce-les-insuffisances-dans | 23 Nov | Claims more than 400 suspects [UNVERIFIED]; official NU count stays 10 / 1 |
| AA9 | Reuters via TimesLIVE: satellite cemetery analysis | https://www.timeslive.co.za/news/africa/2026-11-23-fields-of-graves-hidden-deaths-reveal-scale-of-drcs-ebola-disaster/ | 23 Nov | Bunia excess deaths above 1,000 vs 707 official; the gap was 7× in June and has narrowed since |
| AA10 | Neighbours (searches across all 9) | see `secondary_evidence.md` AA10 | 18–25 Nov | No suspected or confirmed case in any neighbour. Kenya's 42-day countdown ends 23 Dec; Nigeria's monitoring is complete. |

**Not found by the cutoff:** INSP N-0194; SE46 and SE47; ECDC updates after 19 Nov; UKHSA week 47; WHO DONs after DON630; the IHR Emergency Committee statement text; the outcome of SAGE on Ervebo; an updated CDC CFA assessment; Imperial or LSHTM projections; an Africa CDC briefing after 15 Nov.

### Where sources disagree
- **National counts:** every matching date agrees (16, 17, 19 and 20 Nov). INSP is used.
- **Wapinda:** more than 400 suspects (youth parliament, unverified) against 10 confirmed (INSP). The claim is used only as a soft underreporting and spillover (CAR) signal.
- **Bunia deaths:** the Reuters excess-death estimate is above the official count. It supports underreporting of deaths and does not enter the anchor.

---

## 2. Collected data and anchor

All figures are INSP, confirmed only.

| Date | Cum cases | Cum deaths | New cases | New deaths (community/CTE) | Contacts % |
|---|---|---|---|---|---|
| 15 Nov | 11,432 | 5,593 | 56 | 25 (18/7) | 85.1 |
| 16 Nov | 11,504 | 5,630 | 72 | 39 stated, **+37 net** (Lubunga −2 reversal) | 81.6 |
| 17 Nov | 11,613 | 5,678 | **109** (NK 71) | 48 (34/14) | 82.6 |
| 18 Nov | 11,680 | 5,715 | 67 | 37 (24/13) | 79.2 |
| 19 Nov | 11,723 | 5,752 | 43 | 37 (22/15) | 85.3 |
| 20 Nov | 11,762 | 5,775 | 39 | 23 (17/6) | 81.2 |
| 21 Nov | 11,821 | 5,810 | 59 | 35 (23/12) | 80.4 |
| **22 Nov** | **11,886** | **5,832** | 65 | 22 (18/4) | 75.7 |
| 23 Nov (post-anchor) | 11,955 | 5,867 | 69 | 35 (22/13) | 77.6 |

**Checks** (`insp_notes.md`):
- Δcumulative equals the stated 24 h count every day. The only exception is the Lubunga −2 on 16 Nov.
- Provinces sum to the national totals, and HZ changes equal the stated counts.
- **No SitRep is missing.**
- Lab totals, the isolation census and several paragraphs are unreliable (copied or implausible), so they are not used as signals.

**Weekly series (INSP):**

| Epi week | 39 | 40 | 41 | 42 | 43 | 44 | 45 | 46 | 47 |
|---|---|---|---|---|---|---|---|---|---|
| Cases | 383 | 487 | 463 | 486 | 508 | 472 | 458 | 442 | **454** |
| Deaths | 192 | 224 | 233 | 221 | 285 | 239 | 228 | 239 | **239** |
| Deaths/cases | 0.501 | 0.460 | 0.503 | 0.455 | 0.561 | 0.506 | 0.498 | 0.541 | 0.526 |

**Provinces, week 47 vs week 46 (cases / deaths):**
- **Nord-Kivu:** 227 / 139 vs 169 / 113 (**+34%**).
  - Beni 105 (was 71), Mutwanga 28 (14), Oicha 29 (25), Katwa 16.
  - **New HZ Kibirizi:** first case at Kanyabayonga, Rutshuru, on 22 Nov. That makes 69 of 178 HZ.
- **Ituri:** 199 / 90 vs 227 / 112 (**−12%**).
  - Bunia 59 (was 51), Mandima 50 (65), Mangala 18 (31).
  - Djugu fighting from 21 Nov; Mongbwalu +4 on 23 Nov; Ariwara +1 on 23 Nov.
- **Haut-Uélé:** 27 / 10 vs 35 / 11. Pawa 12, Wamba 10, Watsa 3.
- **Tshopo:** 1 / 0 net vs 10 / 3. The Bafwasende response was suspended again on 21 Nov.
- **Others:** Nord-Ubangi, Bas-Uélé, Sud-Kivu and Sud-Ubangi had 0.

**Reporting artefacts in week 47:**
- A one-day NK spike on 17 Nov (71).
- Partial alerts: NK 806 on 21 Nov; HU alerts ND on 4 of 7 days.
- Ituri left about 40 suspects a day uninvestigated on 20–22 Nov.
- Contact follow-up fell from about 83% to about 81%.
- No death harmonisation was adopted.
- The 21–23 Nov reports were uploaded together on 24 Nov (upload lag up to 3.1 days).

**Anchor:** 11,886 cases and 5,832 deaths on 22 Nov; cumulative CFR 49.1%.

---

## 3. Previous forecasts against observed

All horizons ending 22 Nov. Observed: 454 new / 11,886 cumulative cases and 239 new / 5,832 cumulative deaths. The position is the observed value's quantile level, linearly interpolated within each run's published quantile grid (script in the session transcript).

| Run (horizon) | New cases: median [90%] → position | New deaths: median [90%] → position | Cumulative cases / deaths position |
|---|---|---|---|
| 11-18 (+1) | 451 [355–582] → **0.52** | 229 [177–490] → **0.60** | 0.52 / 0.60 |
| 11-11 (+2) | 453 [283–728] → 0.50 | 229 [147–504] → 0.56 | 0.49 / 0.51 |
| 11-04 (+3) | 462 [224–947] → 0.48 | 234 [120–531] → 0.52 | 0.44 / 0.37 |
| 10-28 (+4) | 555 [215–1,451] → 0.36 | 278 [116–671] → 0.39 | 0.30 / 0.31 |

**Turning points (11-18, +1):**
- **Cases:** L = log(454/442) = +0.027, so "continued plateau". The forecast gave it 0.51, the modal outcome.
- **Deaths:** L = 0, so "continued plateau". The forecast gave it 0.42, also modal.
- The Ituri +314 step (P = 0.05 that week) and the NK step did not occur.

**Spillover (11-18, +1):** ANY_NEIGHBOUR imported was 0.097 and local 0.019. No neighbour case was reported, consistent with the forecast.

**Diagnosis:** this is the third straight scoring date with every 1–3-week position between 0.37 and 0.60. Deaths have been slightly under-forecast twice in a row (0.57, then 0.60), and the 4-week forecasts were biased high (0.30–0.39) because of the decline assumed in late October.

**Changes made in response:**
- `R0_MEAN` −0.02 → **0.00**. Observed growth was +2.7% against an assumed −2%, and Nord-Kivu is resurging (see §4.1).
- `R0_SD` 0.17 → **0.16**. Intervals have been slightly too wide.
- `RHO_MEDIAN` 0.50 → **0.51**. The week-47 ratio was 0.526, the 9-week mean 0.506, and NK (ratio 0.61) now carries more weight.
- Ituri step hazard → 0.04/0.03/0.03/0.02 (**P by +4 = 0.11**, was 0.14).
- NK step hazard → 0.02 a week (**P by +4 = 0.08**, was 0.10).
- Uganda's Kampala one-off event is retired (49 days since onset with no case).

---

## 4. Methods

The model is `reasoning/code/forecast_model.py` (unchanged); the parameters are in `params_2026_11_25.py`. The model's design is documented in its module docstring and in earlier reasoning files.

### 4.1 Numbers: `simulate_numbers()`
40,000 paths of daily reported confirmed counts, 23 Nov to 20 Dec.

**Level.** `LEVEL_MEDIAN` = (0.8 × 454 + 0.2 × 442) / 7 × e^{0} = **64.5 cases a day**, lognormal sd 0.07.

**Growth.** r₀ ~ N(**0.00**, **0.16**); weekly r ← 0.80 r + N(0, 0.12).
- **Up:**
  - NK +34% (Beni +48%, Mutwanga doubled). WHO DON630: NK 7-day count +40%.
  - New HZ Kibirizi/Kanyabayonga, the first southward step.
  - NK vaccine for compassionate use exhausted on 21 Nov, with 2,000 doses arriving 23 Nov; Ituri pre-stock-out alert.
  - Contact follow-up down to about 81%; community deaths/cases up from 32% to 35%.
  - Djugu fighting has displaced people into Bunia; Bafwasende is suspended again.
  - Isiro ETC manager reports a "second wave".
  - 23 Nov = 69.
- **Down:**
  - Ituri −12% (Mandima, Mangala down); DON630 Ituri 21-day −13%.
  - HU 35 → 27; Tshopo and Nord-Ubangi near zero.
  - epiforecasts Rt 0.90–1.03 (30% CrI, centre about 0.96).
  - WHO: "most early epicentres under control".
- **Ascertainment-down (lowers reported counts, not transmission):** WHO withdrawal from Mongbwalu/Akwe, the Isiro strike, Mambasa health-centre closures, and 40 uninvestigated Ituri suspects a day.
- **Net:** flat (×1.00 a week). The NK resurgence balances the Ituri easing, and the insecurity effects push reported counts both ways.

**epiforecasts check.**
- Its dev forecast for 21–27 Nov is 508 cases (366–703).
- Its last forecasts ran 10–15% high (491 for 15–21 Nov against about 450 observed; it reports its own bias as +0.43).
- Corrected, that gives about 445–460, against this model's 461 for 23–29 Nov.
- Its death forecast (233) matches this model's 235.

**Observed post-anchor day.** On every path, 23 Nov = 69 cases and 35 deaths.

**Noise and backlog:**
- Day-of-week factors are all 1.00.
- NB k = 18 (cases), 12 (deaths).
- Backlog pulses: probability **0.12** a week, up to 30% of a week's cases, with deaths at 40% of the pulse. Drivers: the Isiro strike and Djugu withdrawals could end in a catch-up, and the Butembo strike is still unresolved in the press.

**Deaths.** Expected deaths = ρ × expected cases 3 days earlier, with **ρ median 0.51** (sd 0.08, random walk 0.05 a week).

**Step revisions** (reports of old deaths). At most one adoption per step per path, added on the Wednesday of the adoption week.
- **Ituri +314:** 314 × lognormal(0.10), with hazard 0.04/0.03/0.03/0.02, so P(by +1) 0.04, (+2) 0.07, (+3) 0.10, (+4) **0.11**.
  - Judgment: 23 days without re-adoption, and the 'A ventiler' row prints "#DIV/0!".
- **NK reconciliation:** 190 × lognormal(0.35), with hazard 0.02 a week, so P(by +4) **0.08**.

**Results** (`run_output_2026-11-25.txt`):

| Horizon | New cases: median [50%; 90%] | Cumulative cases: median [90%] | New deaths: median [50%; 90%] | Cumulative deaths: median [90%] |
|---|---|---|---|---|
| +1 (29 Nov) | 461 [418–509; 365–591] | 12,347 [12,251–12,477] | 235 [211–264; 182–421] | 6,067 [6,014–6,253] |
| +2 (6 Dec) | 457 [378–549; 288–717] | 12,807 [12,565–13,157] | 234 [196–280; 152–406] | 6,309 [6,187–6,595] |
| +3 (13 Dec) | 457 [344–604; 228–907] | 13,268 [12,813–14,031] | 236 [181–310; 123–489] | 6,561 [6,332–6,961] |
| +4 (20 Dec) | 454 [311–666; 179–1,151] | 13,726 [13,011–15,142] | 236 [164–339; 97–570] | 6,814 [6,450–7,458] |

**How interval width changes with horizon:**
- **New cases.** At +1 the 90% interval is ×0.79–×1.28 of the median. It reflects level uncertainty, one week of growth, NB noise and backlog pulses; one of the seven days (69) is already known. By +4 it is ×0.39–×2.54: the growth random walk compounds, and the lognormal makes it right-skewed.
- **Cumulative.** Relative widths grow more slowly, because each path sums its increments.
- **New deaths.** At +1 the hi90 (421) is lifted by the roughly 4% of paths where the Ituri step lands that week; below the 0.90 quantile, deaths are ρ × cases.
- **Cumulative deaths.** Steps are permanent, so they lift the upper cumulative quantiles at every later horizon.

**+1 cumulative = anchor + +1 new at every quantile:**
- Medians: 11,886 + 461 = 12,347 and 5,832 + 235 = 6,067.
- Deaths hi90: 5,832 + 421 = 6,253.

**Consistency.** The median ratio of new deaths to new cases is 0.51–0.52. The median cumulative CFR goes from 49.1% to 49.5% at +4.

### 4.2 Turning points: `classify()` on the same 40,000 paths

**Current dynamics:**

| | Cases | Deaths |
|---|---|---|
| Weeks 42–47 | 486 → 508 → 472 → 458 → 442 → 454 | 221 → 285 → 239 → 228 → 239 → 239 |
| Latest log step (`G_NOW`) | +0.027 (×1.03 a week; doubling in about 26 weeks if sustained) | 0.000 |
| Three-week mean step | −0.01 | 0.00 |
| Rt proxy, Rt ≈ e^{2g} (serial interval about 2 weeks) | ≈1.06 (last week), ≈0.98 (3 weeks) | ≈1.00 |

The epiforecasts Rt is 0.90–1.03.

**Current regime:** **plateau** for both metrics. Cases have spent ten weeks at 383–508, and deaths four weeks at 228–239. Underneath, NK is rising and Ituri falling, which offset each other. Each metric is classified against its own week-47 base: 454 cases, 239 deaths.

**Classification.** L = log(7-day count ending at horizon k / week-47 count).
- |L| ≤ 0.10 → `continued_trend` (the plateau persists).
- L > 0.10 → `reacceleration`.
- L < −0.10 → `peak_decline`.
- `plateau` = 0 by construction, because the current regime is already a plateau. A move into a plateau is the continued trend.
- Probabilities are path shares, rounded to 2 dp; `any_substantial_change` is the sum of the three change components, and `continued_trend` = 1 − any.

| Metric | Horizon | Continued | Plateau | Peak decline | Reacceleration | Any change |
|---|---|---|---|---|---|---|
| Cases | +1 | 0.51 | 0 | 0.21 | 0.28 | 0.49 |
| Cases | +2 | 0.28 | 0 | 0.35 | 0.37 | 0.72 |
| Cases | +3 | 0.19 | 0 | 0.40 | 0.41 | 0.81 |
| Cases | +4 | 0.14 | 0 | 0.43 | 0.43 | 0.86 |
| Deaths | +1 | 0.45 | 0 | 0.30 | 0.25 | 0.55 |
| Deaths | +2 | 0.30 | 0 | 0.38 | 0.32 | 0.70 |
| Deaths | +3 | 0.20 | 0 | 0.41 | 0.39 | 0.80 |
| Deaths | +4 | 0.15 | 0 | 0.44 | 0.41 | 0.85 |

**Interpretation:**
- **Cases:** with zero mean drift, decline and reacceleration are nearly symmetric. Reacceleration is slightly ahead at +1, because 23 Nov (69) is above the daily level. Continued plateau stays modal at +1 only. By +4 the growth random walk spreads paths beyond ±10%.
- **Deaths +1:** decline (0.30) is ahead of reacceleration (0.25). The week-47 base of 239 is high relative to ρ × cases (0.51 × about 455 ≈ 232). Reacceleration includes the roughly 4% of Ituri-step paths.

### 4.3 Spillover: `spillover()`

**Model (unchanged).** A Poisson weekly hazard per neighbour at the week-47 DRC incidence (454), scaled on each path by (DRC 7-day count / 454)^elasticity.
- Each neighbour has its own lognormal frailty, and all share a common frailty (sd 0.6).
- Local transmission requires an import plus onward spread (`p_local_given_import`), with a lag.

**Calibration.** About 19 weeks with no confirmed case in any neighbour, at 380–640 DRC cases a week. Uganda had 15 imported and 5 local cases in May–July. No neighbour reported a suspected or confirmed case on 18–25 Nov (AA10).

**Rebasing.** Last run's hazards rescaled by (454/442)^elasticity, then adjusted:

| Neighbour | Weekly hazard | Driver |
|---|---|---|
| Uganda | 0.035 → 0.036 → **0.042** | NK resurgence on the Uganda side (Beni +48%, Mutwanga ×2 on the Kasindi–Mpondwe corridor, Oicha); Kanyabayonga adds the Ishasha/Bunagana axis; Bunia still rising, with Djugu displacement and an Ariwara case (West Nile border town, 23 Nov); NK vaccine stock-out. The Kampala one-off event is retired (0.010 → 0). |
| Rwanda | 0.010 → 0.0103 → **0.015** | The first southward step of the NK focus, Kanyabayonga (Rutshuru), about 150 km from Goma/Gisenyi on the N2 |
| Burundi | 0.008 → **0.009** | Same southward step, further away |
| South Sudan | 0.011 → **0.010** | HU −23% and Watsa only +3. The Ariwara case is a small offset. |
| CAR | 0.017 → **0.015** | Nord-Ubangi had 0 new confirmed cases for 9 days, with the NU lab running and all results negative. The Wapinda suspect claim (unverified) keeps it from falling further. |
| Rep. Congo, Tanzania, Zambia, Angola | unchanged | No news |

**Results (cumulative):**

| | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| Uganda, imported / local | 0.042 / 0.006 | 0.081 / 0.024 | 0.117 / 0.040 | 0.151 / 0.055 |
| Rwanda, imported | 0.016 | 0.030 | 0.046 | 0.061 |
| CAR, imported | 0.014 | 0.029 | 0.044 | 0.057 |
| South Sudan, imported | 0.010 | 0.019 | 0.029 | 0.040 |
| Burundi, imported | 0.010 | 0.019 | 0.028 | 0.037 |
| Rep. Congo, imported | 0.007 | 0.013 | 0.020 | 0.027 |
| Tanzania / Zambia / Angola, imported (+4) | | | | 0.016 / 0.008 / 0.008 |
| **ANY_NEIGHBOUR, imported / local** | 0.101 / 0.012 | 0.186 / 0.053 | 0.262 / 0.088 | **0.327 / 0.124** |

**Uganda local at +1** is lower than last run (0.012 → 0.006) because the Kampala one-off event, which counted as both imported and local, is retired. Local transmission now needs an import followed by onward spread.

**ANY_NEIGHBOUR dependence assumption.** Dependence is positive: all neighbours share the DRC trajectory and a common frailty that stands for undetected regional spread and regional detection effort. ANY is therefore the share of paths with an event in at least one neighbour; it lies between the largest single value and the independence value, and is clipped to [max pᵢ, min(1, Σ pᵢ)]. At +4: 0.151 ≤ 0.327 ≤ Σ 0.405.

**Drivers not assessed:** informal crossing volumes; where displaced people from Djugu go (Bunia, or onward to Mahagi/Uganda); traffic on the Kanyabayonga–Goma road; CAR and South Sudan alert line lists; Lake Albert boat traffic.

### 4.4 Underreporting: `reporting_rate_draws()`

Signals are pooled by precision on the logit scale, plus a structural sd (cases 0.30, deaths 0.35), into ONE logit-normal reporting-rate distribution per metric. `underreporting_rate` = 1 − rate and `underreporting_factor` = 1/rate are computed from the rounded rate quantiles in reversed order, so lo and hi swap.

**Case signals:**

| Signal | Rate | Logit sd | Basis |
|---|---|---|---|
| CFR consistency | 0.43 | 0.45 | 0.66 × 0.32 / 0.491 |
| Surveillance process | 0.32 → **0.31** | 0.55 | Follow-up down to about 81%; more than 80% of cases not on contact lists; about 40 uninvestigated Ituri suspects a day; Bafwasende suspended; HU alerts ND; Mambasa health centres closed; WHO withdrawn from Mongbwalu |
| Official statement | 0.32 | 0.65 | "About a third"; Africa CDC "30–40% detected" |
| Model posterior | 0.48 | 0.65 | epiforecasts (data to 20 Nov): infections 1.4–3.0× confirmed |
| Post-mortem share | 0.40 → **0.38** | 0.60 | Community deaths / new cases 34.8% in week 47 |

**Death signals (unchanged):**
- Swab coverage 0.57: two-thirds of deaths are in the community (158 of 241); Ituri swab failures 12–25%. The Reuters cemetery analysis (AA9) confirms hidden deaths in Bunia but says the gap has narrowed since June, so the value is unchanged.
- Model posterior 0.85.
- CFR consistency 0.64.

**Results:**
- **Cases:** logit mean −0.468, sd 0.392. Reporting rate median **0.386** (90%: 0.248–0.544); underreporting rate 0.614 (0.456–0.752); factor 2.59 (1.84–4.03).
- **Deaths:** logit mean 0.659, sd 0.462. Reporting rate median **0.658** (90%: 0.475–0.806); underreporting rate 0.342 (0.194–0.525); factor 1.52 (1.24–2.11).

**Implied true burden:** about 11,886 / 0.386 ≈ 30,800 cases and 5,832 / 0.658 ≈ 8,900 deaths (true CFR ≈ 29%).

**Not assessed:** seroprevalence; a national count of suspects never tested; the Wapinda line list; Djugu displacement camps.

### 4.5 Late reporting: `late_reporting_draws()`

**Cohort:** onsets (cases) and deaths (deaths) on 16–22 Nov that will eventually be reported, weighted within the week by `COHORT_WEEKLY_GROWTH` = +0.027.

**Delay model:** a gamma body plus a long-tail mixture.
- **Cases:** body mean **8.6 days** (unchanged), cv 0.65; tail weight Beta(2,20), tail mean 24 days.
  - The Butembo strike is no longer reported by INSP but has not been settled in the press.
  - New delays: the Isiro ETC strike (21 Nov) and the Djugu withdrawal (21–24 Nov), arriving exactly when this cohort's specimens are due.
  - SitRep uploads were up to 3.1 days late.
- **Deaths:** body mean 3.5 days (unchanged); EDS swab failures persist.

**Results** (medians; 90% interval for u0):

| Metric | unreported_this_week | late +1 / +2 / +3 / +4 | still unreported +1 / +2 / +3 / +4 |
|---|---|---|---|
| Cases | 0.825 (0.728–0.894) | 0.472 / 0.228 / 0.071 / 0.023 | 0.352 / 0.124 / 0.051 / 0.026 |
| Deaths | 0.486 (0.361–0.612) | 0.389 / 0.059 / 0.016 / 0.008 | 0.097 / 0.036 / 0.018 / 0.010 |

**Identities:**
- On every scenario u0 = Σ late + still₊₄; the maximum error is 4e-16.
- Taking quantiles across scenarios leaves median residuals of +0.005 (cases) and +0.004 (deaths).
- still_unreported is non-increasing in k and ≤ u0 at every quantile (validator).

**Not assessed:** an onset-date curve with denominators; provincial lab queues; how long the strikes and the Djugu disruption will last.

---

## 5. Cross-deliverable reconciliation

1. **Numbers ↔ turning points.** The regime shares come from the same 40,000 paths, using each path's 7-day count.
   - **Cases +1:**
     - Decline needs < 454 × e^{−0.1} = 411. That is between lo60 (408, the 0.20 quantile) and lo50 (418, 0.25), so ≈0.21, matching 0.21.
     - Reacceleration needs > 502. That is between hi40 (498, 0.70) and hi50 (509, 0.75), so ≈0.28 lies above, matching 0.28.
   - **Deaths +1:**
     - Decline needs < 216. That is between lo50 (211, 0.25) and lo40 (217, 0.30), so ≈0.30, matching 0.30.
     - Reacceleration needs > 264, which is hi50 (264, 0.75), so ≈0.25, matching 0.25.
   - The 7-day window at +1 is the +1 `new` window, because the bridge is exactly 7 days.

2. **Numbers ↔ underreporting.**
   - **Stable ascertainment is assumed** over the window, so Numbers are reported counts directly.
   - The Djugu withdrawal, the Isiro strike and the Mambasa closures are short-lived ascertainment dips. They are represented as a flat (rather than positive) drift despite the NK resurgence, plus backlog pulses (0.12 a week), not as a change in the reporting rate.
   - Reported deaths/cases ≈ true CFR × (death rate / case rate) = 0.29 × 0.658 / 0.386 ≈ 0.49. This is consistent with ρ = 0.51 and the simulated new-death/new-case ratio of 0.51–0.52 (which includes steps).
   - The death steps are reports of old deaths, not a change in ascertainment of new ones.

3. **Late reporting ↔ underreporting.** The share of the cohort's true cases reported by +k = reporting_rate × (1 − still₊ₖ):
   - **Cases:** 0.386 × (1 − 0.352, 0.124, 0.051, 0.026) = 0.250, 0.338, 0.366, 0.376, converging to 0.386.
   - **Deaths:** 0.594, 0.635, 0.647, 0.652, converging to 0.658.
   - **Plausible:** a quarter of true week-47 infections are confirmed within a week of the week's end, and about 61% are never confirmed. That is consistent with more than 80% of new cases being off contact lists and about two-thirds of deaths happening in the community.

4. **Late reporting ↔ Numbers.**
   - Numbers are by report date. About 47% of the week-47 cohort arrives in the +1 week (23–29 Nov) and is part of its count. With a flat drift, that gives the near-flat median of 461.
   - The 19–20 Nov trough (43, 39) was followed by a recovery (59, 65, 69). It is read as reporting noise within the cohort's unreported share (u0 = 0.825), not as a decline, so the level was not cut.
   - The backlog-pulse probability (0.12) covers a catch-up when the Isiro strike or the Djugu disruption ends.

5. **Spillover ↔ the rest.** Same anchor (22 Nov) and hotspot reading.
   - **NK:** rising, at Beni, Mutwanga and Oicha (Uganda side), plus Kanyabayonga (the Rwanda/Uganda south side).
   - **Ituri:** easing overall, but Bunia is rising and Djugu displacement and the Ariwara case point toward Uganda and West Nile.
   - **HU:** falling (South Sudan side).
   - **Nord-Ubangi:** quiet (CAR side).
   - Hazards scale path by path with the simulated DRC 7-day count. The case reacceleration paths (0.43 at +4) raise Uganda and Rwanda one-for-one (elasticity 1) and the more distant borders less (0.5–0.8); the decline paths (0.43) lower them.
   - Death steps do not enter spillover, because they are reporting only.

---

## 6. Self-check (`validate_output_2026-11-25.txt`)

**ALL CHECKS PASSED.**
- Headers match exactly; rows are 16 / 40 / 80 / 6 / 18.
- **Numbers:** quantiles are ordered non-negative integers. +1 cumulative = anchor + new at every quantile (implied anchors 11,886 and 5,832). Cumulative ≥ anchor and non-decreasing across horizons.
- **Turning points:** continued + any = 1, and any = plateau + peak_decline + reacceleration. Probabilities come from the Numbers paths.
- **Spillover:** non-decreasing; local ≤ imported; ANY within its bounds.
- **Underreporting:** exact transforms with swapped bounds.
- **Late reporting:** fractions in [0,1]; the scenario identities hold; still_unreported ≤ u0 and non-increasing in k at every quantile.
- **Shared frame:** forecast_date 2026-11-25, anchor 2026-11-22, days_from_anchor 7/14/21/28 and horizon dates 29 Nov, 6/13/20 Dec are identical across the CSVs.
- `scripts/validate_forecasts.py` still passes for the legacy runs (9 runs, 0 warnings).

---

## 7. Summary

DRC's reported Bundibugyo outbreak reached 11,886 confirmed cases and 5,832 deaths on 22 Nov (INSP N-0192), with 69 more cases on 23 Nov. Week 47 had 454 cases (+2.7%) and 239 deaths (flat), so the ten-week plateau continues. Underneath it, Nord-Kivu rose 34% (Beni, Mutwanga, and a first case at Kanyabayonga in Rutshuru) while Ituri fell 12%. Djugu fighting, the Isiro ETC strike and vaccine stock-outs add both transmission risk and ascertainment loss.

The forecasts from 11 Nov and 18 Nov were well centred (cases at the 0.50–0.52 quantile, deaths 0.56–0.60), so the method is kept. The changes are: the downward tilt removed (drift 0), ρ = 0.51, slightly narrower growth uncertainty, and lower odds of the Ituri +314 death harmonisation (0.11 by 20 Dec).

The forecast is a flat plateau: median 461 new cases (90%: 365–591) and 235 deaths in the week to 29 Nov, and about 13,730 cumulative cases (13,011–15,142) and 6,810 deaths by 20 Dec. Spillover risk is slightly up, driven by the southward NK step (ANY_NEIGHBOUR imported 0.33 by +4; Uganda 0.15, Rwanda 0.06, CAR 0.06). About 39% of cases and 66% of deaths are ever confirmed, and about 82% of week-47 onsets were unreported at the anchor, nearly all arriving within two weeks. All five deliverables come from one parameter file and one simulation, and the reconciliations in §5 hold.
