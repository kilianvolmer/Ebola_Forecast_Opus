# BDBV DRC forecast: forecast_date 2026-12-09 (all five deliverables)

## Run frame

**Information cutoff:** 2026-12-09.

**Anchor:** **2026-12-06** (Sunday, end of epi week 49): **12,840 confirmed cases and 6,384 confirmed deaths**.
- Source: INSP SitRep N-0206, read directly from the PDF (`SitRep_N206_06-12-2026_VF-1.pdf`, uploaded 2026-12-08 15:59 UTC).
- **Not available:** N-0207 (7 Dec) and N-0208 (8 Dec) were not online at the cutoff (404 and absent from the media listing on 2026-12-09 00:10 UTC). There are therefore no post-anchor observations (`OBS_POST_ANCHOR` is empty).
- **Cross-checks** all agree with INSP to the digit on matching dates (AC0):
  - UKHSA week 48 (3 Dec): 12,426 / 6,122 on 30 Nov.
  - ECDC (3 Dec): 12,484 / 6,162 on 1 Dec.
  - WHO DON632 (4 Dec): 12,550 / 6,209 on 2 Dec.
  - The DRC Ministry of Communication via ABC News (7 Dec): 12,617 / 6,258 on 3 Dec.
  - US CDC via ContagionLive (8 Dec): 12,668 / 6,289 on 4 Dec.
  - US CDC situation summary (page dated 8 Dec): 12,840 / 6,384 on 6 Dec.
- **New this week:** N-0206 announces a harmonisation and reconciliation of the Ituri and Tshopo data, pending a validation meeting. It covers the allocation of Ituri deaths not yet assigned to a health zone (the "A ventiler" row of 493). This is modelled as a much more likely one-off step (§4.1).

| Horizon | Date | Days from anchor |
|---|---|---|
| +1 | 2026-12-13 | 7 |
| +2 | 2026-12-20 | 14 |
| +3 | 2026-12-27 | 21 |
| +4 | 2027-01-03 | 28 |

**Late-reporting cohort:** `current_week_ending` = 2026-12-06, i.e. onsets or deaths on 30 Nov–6 Dec. The horizon weeks end 13, 20 and 27 Dec and 3 Jan.

**Country:** `DRC`. **Neighbour set** (9, unchanged): Uganda, South Sudan, Central African Republic, Rwanda, Republic of the Congo, Burundi, Tanzania, Zambia and Angola, plus `ANY_NEIGHBOUR`.

**Output files:**

| Deliverable | File | Rows |
|---|---|---|
| Numbers | `forecasts/all/numbers/2026-12-09_full.csv` | 16 |
| Turning points | `forecasts/all/turning_points/2026-12-09_full.csv` | 40 |
| Spillover | `forecasts/all/spread/2026-12-09_full.csv` | 80 |
| Underreporting | `forecasts/all/underreporting/2026-12-09_full.csv` | 6 |
| Late reporting | `forecasts/all/future_underreporting/2026-12-09_full.csv` | 18 |

**Code** is in `reasoning/code/`:
- `forecast_model.py` is the model, **unchanged** this run.
- `params_2026_12_09.py` holds every judgment call as a named, commented constant.
- `validate.py` is the self-check.
- `run_output_2026-12-09.txt` and `validate_output_2026-12-09.txt` are the captured outputs.

```sh
pip install numpy scipy
python3 reasoning/code/forecast_model.py 2026-12-09 && python3 reasoning/code/validate.py 2026-12-09
```
The seed is 20261209, so the run is deterministic.

**Data** is in `reasoning/data/`:
- `insp_daily.csv` and `insp_provinces.csv` now run to 6 Dec (N-0200 to N-0206 added).
- `insp_notes.md` has a new section, "Update collected 2026-12-09: N-0200..N-0206", with consistency checks, the daily, weekly, provincial and health-zone tables, SE47, and artefacts.
- `secondary_evidence.md` has a new section, "Update collected 2026-12-09 (published 2–9 Dec)", items AC0–AC11.

Data were collected by two research subagents, one for the INSP PDFs and one for web evidence. Their transcripts are in `transcripts/`.

---

## 1. Sources (URL, publication date, data date)

### Primary series: INSP DRC daily SitReps "MVE BDBV" (scored series)
Upload times are `date_gmt` from `https://insp.cd/wp-json/wp/v2/media?search=SitRep`, read on 2026-12-09. All URLs start with `https://insp.cd/wp-content/uploads/2026/12/`.

| Data date | SitRep | File | Uploaded (UTC) |
|---|---|---|---|
| ≤29 Nov | ≤N-0199 | see `reasoning/2026-12-02_all-forecast-full.md` §1 | |
| 30 Nov | N-0200 | SitRep_N200_30-11-2026_corrige_VF.pdf | 2026-12-02 08:12 |
| 1 Dec | N-0201 | SitRep_N201_01-12-2026_PEC_corrigee_VF.pdf | 2026-12-03 06:47 |
| 2 Dec | N-0202 | SitRep_N202_02-12-2026_corrige_sources-1.pdf | 2026-12-04 10:51 |
| 3 Dec | N-0203 | SitRep_N203_03-12-2026_corrige.pdf | 2026-12-05 10:32 |
| 4 Dec | N-0204 | SitRep_N204_04-12-2026_corrige_VF.pdf | 2026-12-05 19:34 |
| 5 Dec | N-0205 | SitRep_N205_05-12-2026_corrige_VF.pdf | 2026-12-07 08:56 |
| 6 Dec | N-0206 | SitRep_N206_06-12-2026_VF-1.pdf | 2026-12-08 15:59 |

**Also used:**
- **The INSP/CNC weekly profile SE47** (`Repartition_hebdomadaire_des_cas_deces_letalite_SE47_2026.pdf`, uploaded 2026-12-07 08:51). It covers 22–28 Nov: 497 cases and 246 deaths.
  - Its Rt page rates only Mandima as rising (Rt 1.05).
  - Its observed vs delay-corrected 7-day counts by onset show strong right-truncation, e.g. Beni 4 vs 56 and Mandima 13 vs 58.
- **An INSP statement** (https://insp.cd/la-protection-des-acteurs-de-la-riposte-est-un-imperatif-absolu/, 7 Dec): two WHO-supported logistics agents were killed in eastern DRC.
- **Not found:** N-0207, N-0208 and the SE48 profile (404).

### Secondary sources (details in `secondary_evidence.md`, AC-items)

| Item | Source | URL | Published | Used for |
|---|---|---|---|---|
| AC0 | US CDC situation summary | https://www.cdc.gov/ebola/situation-summary/index.html | 8 Dec | Cross-check: 12,840 / 6,384 (6 Dec) |
| AC0 | WHO DON632 | https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON632 | 4 Dec | Cross-check: 12,550 / 6,209 (2 Dec). Provinces; contact follow-up 81% (21-day mean, target 95%). 74,000 displaced in NK and 40,000 in Ituri. |
| AC0/AC3 | ECDC | https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-12-03 | 3 Dec | Cross-check: 12,484 / 6,162 (1 Dec) |
| AC0/AC3 | UKHSA week 48 | https://www.gov.uk/government/publications/outbreaks-under-monitoring-in-2026/outbreaks-under-monitoring-week-48-week-ending-29-november-2026 | 3 Dec | Cross-check: 12,426 / 6,122 (30 Nov) |
| AC0 | ContagionLive (CDC figures) | https://www.contagionlive.com/view/ebola-outbreak-nears-12-700-cases-as-drc-confirmed-deaths-reach-6289 | 8 Dec | 12,668 / 6,289 (4 Dec) |
| AC0 | ABC News | https://abcnews.com/Health/drc-ebola-outbreak-risk-becoming-impossible-chief-warns/story?id=138719658 | 7 Dec | 12,617 / 6,258 (3 Dec) |
| AC0 | Anadolu Agency (2 items) | https://www.aa.com.tr/fr/sante/ebola-en-rdc-le-bilan-atteint-6-162-morts-pour-12-484-cas-confirm%C3%A9s/4147049 ; https://www.aa.com.tr/fr/sante/ebola-en-rdc-le-bilan-atteint-6-209-morts-pour-12-550-cas-confirm%C3%A9s/4147542 | 3–4 Dec | 1 and 2 Dec figures |
| AC1 | epiforecasts BVDOutbreakSize, dev (data to 4 Dec) | https://epiforecasts.io/BVDOutbreakSize/dev/forecasts/national ; https://epiforecasts.io/BVDOutbreakSize/dev/estimates/summary ; https://epiforecasts.io/BVDOutbreakSize/dev/evaluation/forecast/national | 8 Dec | Rt about 1.04 (90%: 0.73–1.57). Forecast for 5–11 Dec: about 556 (410–750) cases and 272 (214–342) deaths. Case bias +0.44. About 33–68% of infections confirmed. P(R>1): Beni 0.66, Katwa 0.63, Musienene 0.65, Bunia 0.19. |
| AC2 | Al Jazeera (WHO DG); TimesLive; Radio Okapi | https://www.aljazeera.com/news/2026/12/6/who-warns-violence-in-drc-making-it-nearly-impossible-to-contain-ebola ; https://www.timeslive.co.za/news/africa/2026-12-06-two-who-workers-killed-carrying-drc-relief-supplies/ ; https://www.radiookapi.net/2026/12/07/actualite/securite/est-de-la-rdc-la-poursuite-des-combats-entrave-la-lutte-contre-ebola | 6–7 Dec | Containment "nearly impossible" without security. Drivers killed 5 Dec. WHO moved 31 staff cut off from 7 Ituri HZ. |
| AC2 | persecution.org (single source) | https://persecution.org/2026/12/08/at-least-17-killed-in-adf-attack-in-drcs-mambasa-territory | 8 Dec | ADF attack in Mambasa territory |
| AC4 | ACP | https://acp.cd/province/nord-kivu-le-respect-des-mesures-barrieres-doit-commencer-par-les-autorites/ | 6 Dec | Doctors died at the Beni ETC and in Butembo |
| AC4 | Radio Okapi | https://www.radiookapi.net/2026/12/05/actualite/sante/beni-huit-nouveaux-patients-gueris-debola-oicha-le-bilan-passe-58 | 5 Dec | Oicha 200 confirmed, 86 deaths |
| AC4 | Afreeque (aggregator) | https://afreeque.com/en/outbreaks/ebola/dr-congo/beni | about 2 Dec | Beni context only |
| AC5 | Radio Okapi | https://www.radiookapi.net/2026/12/02/actualite/sante/lucop-plus-alerte-sur-une-hausse-des-deces-chez-les-personnes-vivant-avec | 2 Dec | Disruption of health services in Ituri (context) |
| AC7 | CEPI; Bénin Web TV | https://cepi.net/bundibugyo-ebolavirus-vaccine-trial-drc-expands-include-modernas-investigational-candidate ; https://beninwebtv.com/ebola-rdc-tumaini-350-volontaires-vaccins-decembre-2026/ | 8 Dec | mRNA-1469 first doses on 7 Dec in Bunia. No effect within the horizon. |
| AC9 | The Star (Kenya) | https://www.the-star.co.ke/news/2026-11-20-uganda-tightens-ebola-measures-along-drc-border | 20 Nov | Uganda's border measures (the latest found) |
| AC9 | Premium Times; allAfrica | https://www.premiumtimesng.com/health/health-news/930674-nigeria-declares-end-of-ebola-outbreak.html ; https://allafrica.com/stories/202612070242.html | 7–8 Dec | Nigeria (outside the set) declared its outbreak over |
| AC0 | riposterdc.org (aggregator, not official) | https://riposterdc.org/ | accessed 9 Dec | Bulletins 205/206 match INSP |

**Not found by the cutoff (AC11):**
- INSP N-0207 and later; SE48.
- UKHSA week 49; ECDC after 3 Dec; WHO AFRO SitRep; DON633; IOM SitRep 29; an Africa CDC briefing.
- Whether the Butembo/Katwa, Isiro and Masereka strikes or the Bafwasende suspension have ended.

### Where sources disagree
No disagreement on any matching date (30 Nov–6 Dec). CEPI's "over 12,700 / 6,330 as of 7 Dec" is the 5 Dec figure rounded, and is not used. INSP is used throughout.

---

## 2. Collected data and anchor

All figures are INSP, confirmed only.

| Date | Cum cases | Cum deaths | New cases | New deaths (community/CTE) |
|---|---|---|---|---|
| 29 Nov (last anchor) | 12,366 | 6,082 | 48 | 26 (14/12) |
| 30 Nov | 12,426 | 6,122 | 60 | 40 (26/14) |
| 1 Dec | 12,484 | 6,162 | 58 | 40 (25/15) |
| 2 Dec | 12,550 | 6,209 | 66 | 47 (27/20) |
| 3 Dec | 12,617 | 6,258 | 67 | 49 (30/19) |
| 4 Dec | 12,668 | 6,289 | 51 | 31 (20/11) |
| 5 Dec | 12,758 | 6,332 | 90 | 43 (30/13) |
| **6 Dec** | **12,840** | **6,384** | 82 | 52 (36/16) |

**Checks** (`insp_notes.md`):
- Δcumulative equals the stated 24-hour count every day, nationally, by province and by health zone.
- **No missing SitRep and no revision.**
- The Ituri "A ventiler" row stays at 493.

**Weekly series (INSP):**

| Epi week | 41 | 42 | 43 | 44 | 45 | 46 | 47 | 48 | 49 |
|---|---|---|---|---|---|---|---|---|---|
| Cases | 463 | 486 | 508 | 472 | 458 | 442 | 454 | 480 | **474** |
| Deaths | 233 | 221 | 285 | 239 | 228 | 239 | 239 | 250 | **302** |
| Deaths/cases | 0.503 | 0.455 | 0.561 | 0.506 | 0.498 | 0.541 | 0.526 | 0.521 | **0.637** |

**Provinces, week 49 vs week 48 (cases / deaths):**
- **Nord-Kivu:** 271 / 182 vs 255 / 151.
- **Ituri:** 187 / 110 vs 185 / 89.
- **Haut-Uélé:** 15 / 7 vs 30 / 10.
- **Tshopo:** 1 / 3 vs 10 / 0.
- **Others:** 0.

**Health zones, 29 Nov → 6 Dec:**
- **Rising:** Beni +133 cases / +105 deaths; Bunia +37; Mandima +37; Mutwanga +36; Rwampara +34; Oicha +30; Mangala +20 (14 on 5 Dec); Mambasa +18.
- **Falling:** Bunia (53 → 37), Lita (17 → 7), Mabalako (27 → 11).
- **Reactivated:** Mahagi (1 case, 1 death; silent about 4 weeks) and Lolwa (2 cases; silent since 30 Oct).
- **No new health zone** (69 of 178).

**Other signals:**
- **Community deaths:** 194 of 302 (64.2%). Community deaths per new case: 40.9% (32.7% in week 48).
- **Contact follow-up:** mean about 79.1% (75.0–82.6%). Nord-Kivu fell to **66.4% on 6 Dec**, its lowest so far.
- **Backlogs:**
  - Nord-Kivu lab: 86 samples pending on 2 Dec and 102 on 3 Dec, cleared into 4–6 Dec.
  - Nord-Kivu safe burials: 65, 87 and 90 bodies carried over to the next day.
  - Ituri: the 6 Dec report flags an analysis backlog.
- **Nord-Kivu vaccine:** effectively out of stock (4 doses left on 3 Dec).

**Anchor:** 12,840 cases and 6,384 deaths on 6 Dec; cumulative CFR 49.7%.

---

## 3. Previous forecasts against observed

All horizons ending 6 Dec. Observed: 474 new / 12,840 cumulative cases and 302 new / 6,384 cumulative deaths. The position is the observed value's quantile level, interpolated within each run's published grid (`reasoning/code/eval_previous.py 2026-12-06 474 12840 302 6384`).

| Run (horizon) | New cases: median [90%] → position | New deaths: median [90%] → position | Cumulative cases / deaths position |
|---|---|---|---|
| 12-02 (+1) | 486 [374–634] → **0.44** | 252 [188–378] → **0.83** | 0.44 / 0.83 |
| 11-25 (+2) | 457 [288–717] → 0.55 | 234 [152–406] → 0.82 | 0.57 / 0.76 |
| 11-18 (+3) | 428 [210–873] → 0.59 | 218 [112–471] → 0.77 | 0.59 / 0.67 |
| 11-11 (+4) | 444 [173–1,157] → 0.55 | 228 [92–583] → 0.68 | 0.53 / 0.54 |

**Turning points (12-02, +1):**
- **Cases:** L = log(474/480) = −0.013, so "continued plateau". The forecast gave it 0.47, the modal outcome.
- **Deaths:** L = log(302/250) = +0.189, so **reacceleration**. The forecast gave it 0.30, against 0.42 for continued plateau.

**Spillover (12-02, +1):** ANY_NEIGHBOUR imported was 0.101. No neighbour case was reported (AC9).

**Diagnosis:**
- **Cases** are well calibrated (0.44–0.59).
- **Deaths** have been under-forecast for five consecutive +1 forecasts (0.57, 0.60, 0.64, 0.83 and earlier). This week's death count sits outside the 50% interval at every horizon of 1–3 weeks. The deaths-to-cases ratio ρ has drifted up, and its central value was too low.

**Changes made in response:**
- **`RHO_MEDIAN` 0.52 → 0.58 and `RHO_SD` 0.08 → 0.10.** 0.58 lies between the 9-week mean (0.528) and week 49 (0.637). Not all the way to 0.637, because the week-43 high (0.561) reverted.
- **`R0_MEAN` +0.01 → +0.02.** The insecurity and the vaccine stock-out raise transmission pressure.
- **`R0_SD` 0.16 → 0.17.**
- **Harmonisation step hazards raised** (announced in N-0206; see §4.1).
- **Late-reporting delays:** cases 8.8 → 9.0 days, deaths 3.5 → 4.0 days.

---

## 4. Methods

The model is `reasoning/code/forecast_model.py`, unchanged. Its design is in the docstring:
- a daily negative-binomial simulation of reported counts, with a mean-reverting random walk on weekly log growth;
- deaths = ρ × cases lagged 3 days;
- backlog pulses and one-off step revisions;
- the regimes classify the same paths;
- spillover hazards scale per path with the DRC 7-day count;
- logit pooling for underreporting;
- a gamma plus long-tail delay model for late reporting.

All values below come from `params_2026_12_09.py`.

### 4.1 Numbers: `simulate_numbers()`
40,000 paths of daily reported confirmed counts, 7 Dec to 3 Jan.

**Level.** `LEVEL_MEDIAN` = (0.8 × 474 + 0.2 × 480)/7 × e^{0.01} = **68.6 cases a day**, lognormal sd 0.07.
- The high close to the week (90 and 82 on 5–6 Dec) is not up-weighted. It follows a 4 Dec trough of 51 and the clearing of the Nord-Kivu lab backlog (102 pending on 3 Dec), so it is partly catch-up.

**Growth.** r₀ ~ N(**+0.02**, 0.17); weekly r ← 0.80 r + N(0, 0.12).
- **Up:**
  - NK up for a third week (+6%): Beni, Mutwanga, Oicha.
  - epiforecasts Rt rose to about 1.04, and three NK zones have P(R>1) of 0.63–0.66.
  - NK vaccine is out of stock, and NK follow-up is at 66%.
  - WHO withdrew from 7 Ituri health zones, and drivers were killed on 5 Dec.
  - 114,000 people were newly displaced, including contacts.
  - Mahagi and Lolwa reactivated.
- **Down:**
  - Haut-Uélé halved; Tshopo is nearly silent.
  - Ituri is flat, and Bunia's P(R>1) is 0.19.
  - The epiforecasts 556 forecast is biased by +0.44; corrected, it is about 480–500.
- **Net:** a slight upward tilt (+2% a week in the mean).

**Noise and backlog.**
- Day-of-week factors are all 1.00.
- NB k = 18 (cases), 12 (deaths).
- Backlog pulses: probability 0.12 a week, up to 30% of a week's cases, with deaths at 40% of the pulse.

**Deaths.** Expected deaths = ρ × expected cases 3 days earlier, with **ρ median 0.58** (sd 0.10, weekly random walk 0.05). See §3.

**Step revisions** (reports of old cases and deaths, added on the Wednesday of the adoption week):
- **(a) Ituri +314 deaths.** The weekly hazard rises from 0.03/0.03/0.02/0.02 to **0.15/0.12/0.08/0.06**, so P(adopted by +4) = 1 − 0.85·0.88·0.92·0.94 = **0.35**.
  - **Why:** N-0206 explicitly announces the Ituri/Tshopo harmonisation meeting "pour validation". Before this the step had gone 37 days without adoption, so the meeting may slip or the numbers may change.
  - **Size:** median 314, logsd 0.30.
- **(b) Ituri/Tshopo harmonisation cases.** Median 40, logsd 0.8, hazard 0.08/0.06/0.05/0.04, so P by +4 = **0.21**.
  - A downward revision is possible but is not modelled. The cumulative series has never been revised down.
- **(c) NK death reconciliation.** 190 deaths at 0.015 a week, so P by +4 = 0.06 (unchanged).

**Results** (`run_output_2026-12-09.txt`):

| Horizon | New cases: median [50%; 90%] | Cumulative cases: median [90%] | New deaths: median [50%; 90%] | Cumulative deaths: median [90%] |
|---|---|---|---|---|
| +1 (13 Dec) | 495 [443–553; 378–653] | 13,335 [13,218–13,493] | 293 [255–350; 210–657] | 6,677 [6,594–7,041] |
| +2 (20 Dec) | 503 [414–609; 312–811] | 13,843 [13,559–14,258] | 297 [245–370; 187–623] | 7,005 [6,812–7,426] |
| +3 (27 Dec) | 510 [380–680; 248–1,043] | 14,359 [13,829–15,257] | 301 [227–404; 152–637] | 7,350 [6,999–7,891] |
| +4 (3 Jan) | 515 [348–756; 197–1,344] | 14,880 [14,049–16,561] | 303 [209–445; 122–754] | 7,677 [7,156–8,546] |

**How interval width changes with horizon:**
- **New cases.**
  - At +1 the 90% interval is ×0.76–×1.32 of the median. It comes from level uncertainty, one week of growth, NB noise, backlog pulses and the 8% chance of a harmonisation case step.
  - By +4 it is ×0.38–×2.61. The growth random walk compounds, and the lognormal makes it right-skewed.
- **New deaths.**
  - The upper tail at +1 is very long (hi60 377, hi70 466, hi80 564, hi90 657), because about 15% of paths take the Ituri +314 step in the first week.
  - At later horizons the step is spread across weeks, so the new-deaths hi90 is about 620–750.
- **Cumulative.** Relative widths grow more slowly, because each path sums its increments. For deaths, the step is permanent and lifts the upper cumulative quantiles at every later horizon (+4 hi90 8,546).

**+1 cumulative = anchor + +1 new at every quantile:** 12,840 + 495 = 13,335 and 6,384 + 293 = 6,677. The validator confirms the implied anchors are 12,840 and 6,384 at every quantile.

**Consistency.** The median ratio of new deaths to new cases is 0.59 (it includes step paths). The median cumulative CFR goes from 50.1% to 51.3% at +4.

### 4.2 Turning points: `classify()` on the same 40,000 paths

**Current dynamics:**

| | Cases | Deaths |
|---|---|---|
| Weeks 44–49 | 472 → 458 → 442 → 454 → 480 → 474 | 239 → 228 → 239 → 239 → 250 → 302 |
| Latest log step (`G_NOW`) | −0.013 (flat) | +0.189 (×1.21) |
| Three-week mean step | +0.014 | +0.077 |
| Rt proxy, Rt ≈ e^{2g} (serial interval about 2 weeks) | ≈0.97 (last week), ≈1.03 (3 weeks) | ≈1.46 / ≈1.17 |

The death Rt proxy is inflated by the rising death-to-case ratio, which reflects more deaths found only post-mortem, not transmission. External Rt estimates: epiforecasts about 1.04 (0.73–1.57); INSP SE47 rates only Mandima as rising.

**Current regime:** **plateau** for both metrics.
- **Cases:** twelve weeks at 383–508.
- **Deaths:** a single high week after five weeks at 228–250. This is treated as a level shift inside the plateau, not yet a growth regime; the 285 of week 43 reverted.
- Each metric is classified against its **own** week-49 base: 474 cases, 302 deaths.

**Classification.** L = log(7-day count ending at horizon k / week-49 count).
- |L| ≤ 0.10 → `continued_trend` (the plateau persists).
- L > 0.10 → `reacceleration`.
- L < −0.10 → `peak_decline`.
- `plateau` = 0 by construction, because the current regime is already a plateau.
- Each regime's probability is the share of paths in it, rounded to 2 dp.

| Metric | Horizon | Continued | Plateau | Peak decline | Reacceleration | Any change |
|---|---|---|---|---|---|---|
| Cases | +1 | 0.45 | 0 | 0.19 | 0.36 | 0.55 |
| Cases | +2 | 0.27 | 0 | 0.29 | 0.44 | 0.73 |
| Cases | +3 | 0.18 | 0 | 0.35 | 0.47 | 0.82 |
| Cases | +4 | 0.13 | 0 | 0.38 | 0.49 | 0.87 |
| Deaths | +1 | 0.33 | 0 | 0.37 | 0.30 | 0.67 |
| Deaths | +2 | 0.25 | 0 | 0.39 | 0.36 | 0.75 |
| Deaths | +3 | 0.19 | 0 | 0.41 | 0.40 | 0.81 |
| Deaths | +4 | 0.14 | 0 | 0.43 | 0.43 | 0.86 |

**Interpretation:**
- **Cases:** reacceleration leads, because the positive drift plus the right skew puts the median (495) above the base (474).
- **Deaths:** decline leads at +1 to +3. With ρ = 0.58 the median death count (about 293) sits just under 302, so partial reversion of the week-49 jump puts many paths below 302 × e^{−0.1} = 273. That counts as a net decline on the reported series. Reacceleration (0.30–0.43) is carried by continued high ρ, case growth and the harmonisation step.

### 4.3 Spillover: `spillover()`

**Model (unchanged).** A Poisson weekly hazard per neighbour at the week-49 DRC incidence (474), scaled on each path by (DRC 7-day count / 474)^elasticity.
- Each neighbour has its own lognormal frailty, and all share a common frailty (sd 0.6).
- Local transmission requires an import plus onward spread (`p_local_given_import`), lagged.

**Calibration.**
- About 21 weeks with no confirmed case in any neighbour, at 380–640 DRC cases a week.
- Uganda had 15 imported and 5 local cases in May–July.
- No suspected or confirmed case in any neighbour on 2–9 Dec (AC9).

**Rebasing.** Last run's hazards rescaled by (474/480)^elasticity (about 0.99), then adjusted:

| Neighbour | Weekly hazard | Driver |
|---|---|---|
| Uganda | 0.044 → **0.047** | NK up for a third week (Beni, Mutwanga +36 on the Kasindi–Mpondwe corridor); NK vaccine stock-out; 74,000 newly displaced in NK; Mahagi reactivated on the Lake Albert border. Offset by Uganda's border measures. |
| South Sudan | 0.010 → **0.009** | Haut-Uélé halved; Mahagi/Aru side reactivated |
| CAR | 0.015 → **0.013** | Nord-Ubangi at 0 for 3 weeks; GeneXpert installed at Yakoma; the Radi-One positive never confirmed in the table |
| Republic of the Congo | 0.008 → **0.007** | Tshopo 10 → 1, but Tshopo detection is weak (2 of 19 suspects sampled) |
| Rwanda, Burundi, Tanzania, Zambia, Angola | unchanged (0.014, 0.008, 0.004, 0.002, 0.002) | No southward NK step; no news |

**Results (cumulative):**

| | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| Uganda, imported / local | 0.045 / 0.006 | 0.087 / 0.025 | 0.131 / 0.043 | 0.170 / 0.062 |
| Rwanda, imported | 0.014 | 0.029 | 0.043 | 0.060 |
| CAR, imported | 0.013 | 0.027 | 0.040 | 0.053 |
| South Sudan, imported | 0.009 | 0.018 | 0.027 | 0.037 |
| Burundi, imported | 0.008 | 0.016 | 0.025 | 0.034 |
| Rep. Congo, imported | 0.007 | 0.014 | 0.021 | 0.028 |
| Tanzania / Zambia / Angola, imported (+4) | | | | 0.017 / 0.008 / 0.009 |
| **ANY_NEIGHBOUR, imported / local** | 0.099 / 0.013 | 0.187 / 0.052 | 0.266 / 0.090 | **0.334 / 0.127** |

**ANY_NEIGHBOUR dependence assumption.** Dependence is positive: all neighbours share the DRC trajectory on each path and a common frailty that stands for undetected regional spread and regional detection effort. ANY is the share of paths with an event in at least one neighbour, clipped to [max pᵢ, min(1, Σ pᵢ)]. At +4: 0.170 ≤ 0.334 ≤ Σ 0.416.

**Drivers not assessed:**
- Where the 114,000 newly displaced people go across borders.
- Informal crossing volumes.
- Kisangani river traffic.
- The CAR and South Sudan alert line lists.
- Uganda's December alert data.

### 4.4 Underreporting: `reporting_rate_draws()`

Signals are pooled by precision on the logit scale, plus a structural sd (cases 0.30, deaths 0.35), into ONE reporting-rate distribution per metric. `underreporting_rate` = 1 − rate and `underreporting_factor` = 1/rate are computed from the rounded rate quantiles in reversed order, so lo and hi swap.

**Case signals:**

| Signal | Rate (last run → now) | Logit sd | Basis |
|---|---|---|---|
| CFR consistency | 0.43 → **0.42** | 0.45 | 0.66 × 0.32 / 0.497 |
| Surveillance process | 0.30 → **0.28** | 0.55 | NK follow-up 66.4%; WHO out of 7 Ituri HZ; Tshopo sampled 2 of 19 suspects; Haut-Uélé has 3 of 13 labs working; Ituri contact list shrank |
| Official statement | 0.32 | 0.65 | "About a third"; Africa CDC "30–40% detected" |
| Model posterior | 0.48 → **0.47** | 0.65 | epiforecasts: 33–68% of infections confirmed (AC1) |
| Post-mortem share | 0.38 → **0.35** | 0.60 | Community deaths per new case rose to 40.9%: more cases are found only at death |

**Death signals:**

| Signal | Rate | Logit sd | Basis |
|---|---|---|---|
| Swab coverage | 0.57 → **0.56** | 0.45 | 64.2% of deaths in the community; NK carry-over of 90 bodies; Tshopo 0 swabs on 4 Dec |
| Model posterior | 0.85 | 0.70 | |
| CFR consistency | 0.64 | 0.50 | |

**Results:**
- **Cases** (logit μ −0.540, sd 0.392): reporting rate median **0.368** (90%: 0.234–0.526); underreporting rate 0.632 (0.474–0.766); factor 2.72 (1.90–4.27).
- **Deaths** (μ 0.641, sd 0.462): reporting rate median **0.656** (90%: 0.472–0.803); underreporting rate 0.344 (0.197–0.528); factor 1.52 (1.25–2.12).

**Implied true burden:** about 12,840 / 0.368 ≈ 34,900 cases and 6,384 / 0.656 ≈ 9,700 deaths (true CFR about 28%).

**Not assessed:** seroprevalence; a national count of suspects never tested; excess mortality.

### 4.5 Late reporting: `late_reporting_draws()`

**Cohort:** onsets (cases) and deaths (deaths) on 30 Nov–6 Dec that will eventually be reported, weighted within the week at −0.013 a week.

**Delay model:** a gamma body plus a long-tail mixture.
- **Cases:** body mean 8.8 → **9.0 days**, cv 0.65; tail weight Beta(2,20), tail mean 24 days.
  - **Why:** SE47 shows strong truncation by onset (e.g. Beni 4 vs 56); the 6 Dec report flags an Ituri analysis backlog; WHO withdrew from 7 Ituri zones.
- **Deaths:** body mean 3.5 → **4.0 days**, cv 0.90; tail Beta(2,22), tail mean 18 days.
  - **Why:** NK safe-burial carry-over of 65–90 bodies a day; upload lags of 1.4–2.4 days.

**Results** (medians):

| Metric | unreported_this_week | late +1 / +2 / +3 / +4 | still unreported +1 / +2 / +3 / +4 |
|---|---|---|---|
| Cases | 0.835 | 0.461 / 0.238 / 0.079 / 0.026 | 0.373 / 0.136 / 0.056 / 0.028 |
| Deaths | 0.522 | 0.404 / 0.074 / 0.020 / 0.008 | 0.118 / 0.041 / 0.020 / 0.011 |

**Identities:**
- On every scenario u0 = Σ late + still₊₄; the maximum error is 4e-16.
- Taking quantiles across scenarios leaves median residuals of +0.003 (cases) and +0.005 (deaths).
- still_unreported is non-increasing in k and ≤ u0 at every quantile (validator).

**Not assessed:** an onset-date curve with denominators; provincial lab queues; when the Nizi and Lita labs reopen.

---

## 5. Cross-deliverable reconciliation

1. **Numbers ↔ turning points.** The regime shares come from the same 40,000 paths, using each path's 7-day count. The +1 window is exactly the +1 `new` window.
   - **Cases +1:**
     - Decline needs < 474 × e^{−0.1} = 429. That is between lo70 (418, 0.15) and lo60 (431, 0.20), so ≈0.19, matching 0.19.
     - Reacceleration needs > 524. That is between hi20 (516, 0.60) and hi30 (527, 0.65), so ≈0.36 lies above, matching 0.36.
   - **Deaths +1:**
     - Decline needs < 273. That is between lo30 (0.35) and lo20 (278, 0.40), so ≈0.37, matching 0.37.
     - Reacceleration needs > 334. That is hi40 (334, 0.70), so ≈0.30, matching 0.30.

2. **Numbers ↔ underreporting.**
   - **Stable ascertainment is assumed** over the window, so Numbers are reported counts directly.
   - The temporary dips are treated as backlog pulses and are not built into the level: NK follow-up, WHO's Ituri withdrawal and the Tshopo sampling gap.
   - The slight drop in the case reporting rate (0.383 → 0.368) describes the stock to date. It enters Numbers only through the higher ρ: more deaths confirmed relative to cases.
   - Reported deaths/cases ≈ true CFR × (death rate / case rate) = 0.28–0.32 × 0.656 / 0.368 = **0.50–0.57**. This is consistent with ρ = 0.58 (90% about 0.48–0.70) and a week-49 ratio of 0.64.

3. **Late reporting ↔ underreporting.** The share of the cohort's true cases reported by +k = reporting_rate × (1 − still₊ₖ):
   - **Cases:** 0.368 × (1 − 0.373, 0.136, 0.056, 0.028) = 0.231, 0.318, 0.348, 0.358, converging to 0.368.
   - **Deaths:** 0.579, 0.629, 0.643, 0.649, converging to 0.656.
   - **Plausible:** under a quarter of true week-49 infections are confirmed within a week, and about 63% are never confirmed. That fits follow-up of about 79% (66% in NK), 41% of new cases being matched by a community death, and SE47's truncation factors of about 4–14 in the last onset week.

4. **Late reporting ↔ Numbers.**
   - Numbers are by report date. About 46% of the week-49 cohort arrives in the +1 week and is part of its count. The +1 level (68.6 a day) already assumes this steady inflow from earlier cohorts, consistent with a flat cohort weighting (−0.013).
   - The 4 Dec dip (51) followed by 90 and 82 is read as the NK lab backlog clearing (102 pending on 3 Dec), which is within the delay distribution. So the level was neither cut for the dip nor raised for the spike.
   - The higher death delay (4.0 days) and the NK body carry-over support deaths staying elevated in the +1 week (median 293).
   - The harmonisation steps are late reports of **old** cohorts. They are not part of the week-49 cohort fractions.

5. **Spillover ↔ the rest.** Same anchor (6 Dec) and hotspot reading.
   - **Nord-Kivu:** rising, toward Uganda (Beni, Mutwanga, Oicha).
   - **Ituri:** flat, with Mahagi reactivated (Uganda and South Sudan side).
   - **Haut-Uélé:** halved (South Sudan side).
   - **Tshopo:** quiet (Rep. Congo).
   - **Nord-Ubangi:** quiet (CAR side).
   - **South of Nord-Kivu:** no step (Rwanda and Burundi).
   - Hazards scale path by path with the simulated DRC 7-day count, so the reacceleration paths (0.49 at +4) raise every neighbour's probability.
   - Death steps and ρ do not enter spillover, because they are reporting only.

---

## 6. Self-check (`validate_output_2026-12-09.txt`)

**ALL CHECKS PASSED.**
- Headers match exactly; rows are 16 / 40 / 80 / 6 / 18.
- **Numbers:** quantiles are ordered non-negative integers. +1 cumulative = anchor + new at every quantile (implied anchors 12,840 and 6,384). Cumulative ≥ anchor and non-decreasing across horizons.
- **Turning points:** continued + any = 1, and any = plateau + peak_decline + reacceleration.
- **Spillover:** non-decreasing; local ≤ imported; ANY within its bounds.
- **Underreporting:** exact transforms with swapped bounds.
- **Late reporting:** the scenario identities hold; still_unreported is non-increasing and ≤ u0.
- **Shared frame:** forecast_date 2026-12-09, anchor 2026-12-06, days_from_anchor 7/14/21/28 and horizon dates 13, 20 and 27 Dec and 3 Jan are identical across the CSVs.
- `scripts/validate_forecasts.py` still passes for the legacy runs (9 runs, 0 warnings).

---

## 7. Summary

DRC's reported Bundibugyo outbreak reached 12,840 confirmed cases and 6,384 confirmed deaths on 6 Dec (INSP N-0206). Week 49 had a flat 474 cases (−1%) but 302 deaths (+21%). The deaths are driven by Nord-Kivu community deaths, as Nord-Kivu rises for a third week while Haut-Uélé and Tshopo fade and insecurity, a Nord-Kivu vaccine stock-out and lower contact follow-up weaken the response.

After five weeks of under-forecasting deaths, the death-to-case ratio was raised to 0.58 and the growth drift to +2% a week. INSP's announced Ituri/Tshopo data harmonisation now gives a 35% chance of a +314-death step by 3 Jan. The forecast is a flat-to-slightly-rising case plateau (median 495 new cases, 90%: 378–653, for the week to 13 Dec; about 14,880 cumulative cases by 3 Jan) and deaths near 290–300 a week (cumulative about 7,680 by 3 Jan, with a long upper tail from the step). For cases, reacceleration (0.36–0.49) outweighs decline; for deaths, partial reversion of the week-49 jump makes decline slightly more likely.

Spillover is essentially unchanged: ANY_NEIGHBOUR imported 0.33 by +4, Uganda 0.17. About 37% of cases and 66% of deaths are ever confirmed. All five deliverables come from one parameter file and one simulation, and the reconciliations in §5 hold.
