# BDBV DRC forecast: forecast_date 2026-12-16 (all five deliverables)

## Run frame

**Information cutoff:** 2026-12-16.

**Anchor:** **2026-12-13** (Sunday, end of epi week 50): **13,278 confirmed cases and 6,635 confirmed deaths**.
- Source: INSP SitRep N-0213, read directly from the PDF (uploaded 2026-12-15 09:52 UTC).
- **Not available:** N-0214 (14 Dec) and N-0215 (15 Dec) were not online at 2026-12-16 00:12 UTC (media search empty, guessed names 404). So there are no post-anchor observations (`OBS_POST_ANCHOR` is empty).
- **Cross-checks (AC0):**
  - US CDC situation summary (page dated 15 Dec): 13,278 / 6,635 as of 13 Dec.
  - ECDC (10 Dec): 12,956 / 6,445 as of 8 Dec.
  - WHO DON632 (4 Dec): 12,550 / 6,209 as of 2 Dec.
  - UKHSA week 49 (10 Dec): 12,888 / 6,416 as of 7 Dec.
  - UN News (11 Dec): 13,037 / 6,495 as of 9 Dec.
  - All agree with INSP to the digit.
- **No run was made on 2026-12-09.** The previous run is 2026-12-02, so this run scores two weeks of its horizons (§3).

| Horizon | Date | Days from anchor |
|---|---|---|
| +1 | 2026-12-20 | 7 |
| +2 | 2026-12-27 | 14 |
| +3 | 2027-01-03 | 21 |
| +4 | 2027-01-10 | 28 |

**Late-reporting cohort:** `current_week_ending` = 2026-12-13, i.e. onsets or deaths on 7–13 Dec. The horizon weeks end 20 Dec, 27 Dec, 3 Jan and 10 Jan.

**Country:** `DRC`. **Neighbour set** (9, unchanged): Uganda, South Sudan, Central African Republic, Rwanda, Republic of the Congo, Burundi, Tanzania, Zambia and Angola, plus `ANY_NEIGHBOUR`.

**Output files:**

| Deliverable | File | Rows |
|---|---|---|
| Numbers | `forecasts/all/numbers/2026-12-16_full.csv` | 16 |
| Turning points | `forecasts/all/turning_points/2026-12-16_full.csv` | 40 |
| Spillover | `forecasts/all/spread/2026-12-16_full.csv` | 80 |
| Underreporting | `forecasts/all/underreporting/2026-12-16_full.csv` | 6 |
| Late reporting | `forecasts/all/future_underreporting/2026-12-16_full.csv` | 18 |

**Code** is in `reasoning/code/`:
- `forecast_model.py` is the model, **unchanged** this run.
- `params_2026_12_16.py` holds every judgment call as a named, commented constant.
- `evaluate_previous.py` is **new**. It scores an earlier run's Numbers CSV against the INSP series; its output is in `eval_2026-12-02_vs_observed.txt`.
- `validate.py` is the self-check.
- `run_output_2026-12-16.txt` and `validate_output_2026-12-16.txt` are the captured outputs.

```sh
pip install numpy scipy
python3 reasoning/code/evaluate_previous.py 2026-12-02
python3 reasoning/code/forecast_model.py 2026-12-16 && python3 reasoning/code/validate.py 2026-12-16
```
The seed is 20261216, so the run is deterministic.

**Data** is in `reasoning/data/`:
- `insp_daily.csv` gains 14 rows and `insp_provinces.csv` gains 112 rows (N-0200 to N-0213).
- `insp_notes.md` has a new section, "Update collected 2026-12-16: N-0200..N-0213".
- `secondary_evidence.md` has a new section, "Update collected 2026-12-16 (published 2–16 Dec)", items AC0–AC11.

Data were collected by two research subagents, one for the INSP PDFs and one for web evidence. Their transcripts are in `transcripts/`.

---

## 1. Sources (URL, publication date, data date)

### Primary series: INSP DRC daily SitReps "MVE BDBV" (the scored series)
Upload times are `date_gmt` from `https://insp.cd/wp-json/wp/v2/media?search=SitRep`, read on 2026-12-16. All files are under `https://insp.cd/wp-content/uploads/2026/12/`.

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
| 7 Dec | N-0207 | SitRep_N207_07-12-2026_VF.pdf | 2026-12-09 08:07 |
| 8 Dec | N-0208 | SitRep_MVEBDB_208_08_12_2026-1-1.pdf | 2026-12-10 07:07 |
| 9 Dec | N-0209 | SitRep_N209_09-12-2026_VF.pdf | 2026-12-10 20:46 |
| 10 Dec | N-0210 | SitRep_N210_10-12-2026_VF.pdf | 2026-12-12 06:13 |
| 11 Dec | N-0211 | SitRep_N211_11-12-2026_corrige_VF.pdf | 2026-12-13 08:59 |
| 12 Dec | N-0212 | SitRep_N212_12-12-2026_VF.pdf | 2026-12-13 21:12 |
| 13 Dec | N-0213 | SitRep_N213_13-12-2026_VF.pdf | 2026-12-15 09:52 |

**Also used:** the INSP/CNC weekly epidemiological profile SE47 (uploaded 7 Dec). It covers 22–28 Nov with 497 cases and 246 deaths. Its Rt page (three weeks to 30 Nov) flags only **Mandima** as "en hausse" (Rt 1.05). The other zones: Katwa 1.35 (0.90 last week), Rwampara 1.17, Beni 0.88, Bunia 0.80.
- **Not found:** N-0214 and N-0215; the SE48 and SE49 profiles.

### Secondary sources (details in `secondary_evidence.md`, AC items)

| Item | Source | URL | Published | Used for |
|---|---|---|---|---|
| AC0 | US CDC situation summary | https://www.cdc.gov/ebola/situation-summary/index.html | 15 Dec | Cross-check 13,278 / 6,635 (13 Dec) |
| AC0 | ECDC event updates | https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-12-03 ; https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-12-10 | 3 and 10 Dec | 12,484 / 6,162 (1 Dec) and 12,956 / 6,445 (8 Dec); follow-up 81–82%; 69 HZ; "likely larger than reported" |
| AC0 | WHO DON632 | https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON632 | 4 Dec | 12,550 / 6,209 (2 Dec); follow-up 79–84% vs 95% target; "ongoing undetected transmission" |
| AC0 | UKHSA weeks 48 and 49 | https://www.gov.uk/government/publications/outbreaks-under-monitoring-in-2026/outbreaks-under-monitoring-week-49-week-ending-6-december-2026 | 10 Dec | 12,888 / 6,416 (7 Dec) |
| AC0 | ContagionLive; UN News | https://www.contagionlive.com/view/ebola-outbreak-passes-13000-cases-as-drc-deaths-near-6500 ; https://news.un.org/en/story/2026/12/1168991 | 13 and 11 Dec | 13,037 / 6,495 (9 Dec); 35 of 50 deaths in the community on 9 Dec |
| AC0 | ACP: INSP week-48 communiqué | https://acp.cd/science-sante-environnement/rdc-plus-de-12-000-cas-debola-notifies-a-la-48eme-semaine-epidemiologique/ | 1 Dec | Follow-up 76%, investigation rate 20% |
| AC1 | epiforecasts BVDOutbreakSize (dev, data to 12 Dec) | https://epiforecasts.io/BVDOutbreakSize/dev/forecasts/national ; https://epiforecasts.io/BVDOutbreakSize/dev/estimates/summary ; https://epiforecasts.io/BVDOutbreakSize/dev/evaluation/forecast/national | 15 Dec | Rt 0.70–1.38 (90%). Forecast for 13–19 Dec: **565 (407–771) cases**, 265 (205–332) deaths. Bias: cases +0.43 (over-predicts), deaths recently negative. Infections 19.6k–40.9k (32–68% confirmed). Katwa P(R>1) 0.71. |
| AC2 | WHO DG at the UN Security Council | https://news.un.org/en/story/2026/12/1168970 ; https://www.aljazeera.com/news/2026/12/10/who-calls-for-six-month-truce-to-contain-dr-congo-ebola-outbreak | 9–10 Dec | 119 verified attacks on health care (94 on 27 Nov); insecurity is the main obstacle; PHEIC continues |
| AC2/AC4 | WHO press briefing from Beni | https://news.un.org/en/story/2026/12/1168959 ; https://aljazeera.com/news/2026/12/8/ebola-outbreak-set-to-worsen-in-drc-amid-ongoing-clashes-who-warns | 8 Dec | 7 Ituri HZ cut off for about 2 weeks; >1,000 Nizi contacts lost; labs receiving no samples; burials stopped; "a surge expected" on return; Mabalako 38 cases in 2 weeks |
| AC2 | UN News: drivers killed, staff evacuated | https://news.un.org/en/story/2026/12/1168941 | 6 Dec | 2 WHO drivers killed; 31 staff evacuated from 7 HZ; 74,000 (NK) and 40,000 (Ituri) newly displaced |
| AC3 | Radio Okapi: NK "stabilisation" | https://www.radiookapi.net/2026/12/12/actualite/sante/ebola-beni-la-coordination-de-la-riposte-fait-etat-dune-stabilisation-de | 12 Dec | NK response cites 3,953 cases / 2,390 deaths (above INSP NK deaths by about 160) |
| AC3 | actualite.cd: Beni airport | https://actualite.cd/2026/12/12/ebola-beni-des-contacts-des-cas-positifs-interdits-dembarquer-et-tout-voyageur-soumis-la | 12 Dec | Exit health check before boarding (spillover offset) |
| AC3 | Radio Okapi: Beni responders' protest | https://www.radiookapi.net/2026/12/15/actualite/sante/les-agents-de-la-riposte-contre-ebola-beni-reclament-sept-mois-darrieres | 15 Dec | 14 Dec protest over 7 months of unpaid bonuses; burial teams resumed; unresolved |
| AC4 | ACP: fighting in Ituri | https://acp.cd/province/est-de-la-rdc-les-combats-incessants-compromettent-gravement-la-riposte-contre-ebola-oms/ | about 7–8 Dec | Team trapped and then evacuated; CRP offensive continuing |
| AC5 | ACP; actualite.cd: four provinces quiet | https://acp.cd/science-sante-environnement/ebola-rdc-aucun-nouveau-cas-enregistre-depuis-plus-de-42-jours-dans-quatre-provinces-ministere-de-sante/ ; https://actualite.cd/2026/12/07/rdc-quatre-provinces-sans-nouveaux-cas-debola-depuis-plus-de-42-jours | 7 Dec | SK, SU, BU and NU had no case for >42 days |
| AC6–AC9 | Vaccines (mRNA-1469 joins the Tumaini trial on 7 Dec), neighbours, other | see `secondary_evidence.md` | 2–16 Dec | **No suspected or confirmed case in any neighbour.** Nigeria declared free on 7 Dec; Kenya's end expected 23 Dec. |

**Not found by the cutoff:**
- INSP N-0214 and later; SE48 and SE49.
- WHO AFRO SitReps after no. 27; IOM SitReps after no. 28; any DON after DON632.
- The status of the Butembo/Katwa and Isiro strikes; whether Bafwasende has resumed; any December MSF statement; Ervebo stock and the SAGE decision; the outcome of the Yei (South Sudan) alert.

### Where sources disagree
- **National totals:** no disagreement on any matching date (1, 2, 7, 8, 9 and 13 Dec).
- **Nord-Kivu deaths:** the NK response's own death count (2,390 at 11 Dec) exceeds INSP's NK series by about 160. INSP is used, and the gap is treated as a possible future step (§4.1).

---

## 2. Collected data and anchor

All figures are INSP, confirmed only.

| Date | Cum cases | Cum deaths | New cases | New deaths |
|---|---|---|---|---|
| 29 Nov (last anchor) | 12,366 | 6,082 | 48 | 26 |
| 30 Nov | 12,426 | 6,122 | 60 | 40 |
| 1 Dec | 12,484 | 6,162 | 58 | 40 |
| 2 Dec | 12,550 | 6,209 | 66 | 47 |
| 3 Dec | 12,617 | 6,258 | 67 | 49 |
| 4 Dec | 12,668 | 6,289 | 51 | 31 |
| 5 Dec | 12,758 | 6,332 | 90 | 43 |
| 6 Dec | 12,840 | 6,384 | 82 | 52 |
| 7 Dec | 12,888 | 6,416 | 48 | 32 |
| 8 Dec | 12,956 | 6,445 | 68 | 29 |
| 9 Dec | 13,037 | 6,495 | 81 | 50 |
| 10 Dec | 13,105 | 6,545 | 68 | 50 |
| 11 Dec | 13,158 | 6,575 | 53 | 30 |
| 12 Dec | 13,210 | 6,598 | 52 | 23 |
| **13 Dec** | **13,278** | **6,635** | 68 (67 stated + 1 NU back-fill) | 37 (36 + 1) |

**Checks** (`insp_notes.md`):
- Δcumulative equals the stated 24-hour count every day, at national, province and zone level. The exception is 13 Dec, where Nord-Ubangi moved 10/1 → 11/2 with nothing stated as new: a back-fill of 1 case and 1 death.
- Provinces sum to the national totals.
- **No SitRep is missing.**

**Weekly series (INSP, net change in cumulative):**

| Epi week | 43 | 44 | 45 | 46 | 47 | 48 | 49 | 50 |
|---|---|---|---|---|---|---|---|---|
| Cases | 508 | 472 | 458 | 442 | 454 | 480 | 474 | **438** |
| Deaths | 285 | 239 | 228 | 239 | 239 | 250 | **302** | **251** |
| Deaths/cases | 0.561 | 0.506 | 0.498 | 0.541 | 0.526 | 0.521 | 0.637 | 0.573 |
| Community / ETC deaths | | | | | | 157 / 93 | 194 / 108 | 150 / 100 |

**Provinces (cases / deaths):**

| Province | Week 48 | Week 49 | Week 50 |
|---|---|---|---|
| Nord-Kivu | 255 / 151 | 271 / 182 | 272 / 160 |
| Ituri | 185 / 89 | 187 / 110 | 153 / 90 |
| Haut-Uélé | 30 / 10 | 15 / 7 | 11 / 0 |
| Tshopo | 10 / 0 | 1 / 3 | 1 / 0 |
| Nord-Ubangi | | | +1 / +1 (back-fill) |

**Health zones (cases, week 49 → week 50):**
- Nord-Kivu: Beni 133 → 128 (deaths 105 → 74); **Katwa 15 → 35**; Mutwanga 36 → 20; Oicha 30 → 21; Kyondo 4 → 12.
- Ituri: Bunia 37 → 28; Mandima 37 → 27; Rwampara 34 → 26 (with 23 deaths); Nizi 12 → 20.
- **No new health zone** (69 of 178). Lolwa and Komanda reactivated.

**Artefacts (`insp_notes.md`):**
- **Harmonisation announced:** from N-0206 every SitRep says harmonisation with Ituri and Tshopo is under way, with a validation meeting planned. The Ituri 'A ventiler' row stays at 0/493.
- **Data not yet in the table:** Tshopo's lab text on 12 Dec reports 3 confirmed cases (2 deaths) that the table does not show. Haut-Uélé's table deaths are frozen at 252 from 6 to 13 Dec, although the care section reports treatment-centre deaths.
- **Template change:** from N-0206 the national sample totals and positivity are gone.
- **Ituri contact list purged:** about 15,200 → 6,756.
- **Other:** a provider strike at the Masereka treatment centre from 5 Dec; leftover draft notes in N-0210 and N-0212; upload lags of about 2 days.

**Anchor:** 13,278 cases and 6,635 deaths on 13 Dec; cumulative CFR 50.0%.

---

## 3. Previous forecasts against observed

The position is the observed value's quantile level, interpolated within each run's published quantile grid. It is produced by `reasoning/code/evaluate_previous.py`; output in `eval_2026-12-02_vs_observed.txt`.

| Run (horizon, date) | New cases: obs / median [90%] → position | New deaths: obs / median [90%] → position | Cumulative cases / deaths position |
|---|---|---|---|
| 12-02 (+1, 6 Dec) | 474 / 486 [374–634] → **0.44** | 302 / 252 [188–378] → **0.83** | 0.44 / 0.83 |
| 12-02 (+2, 13 Dec) | 438 / 491 [312–780] → **0.34** | 251 / 255 [167–436] → 0.47 | 0.36 / 0.64 |
| 11-25 (+2, 6 Dec) | 474 / 457 [288–717] → 0.55 | 302 / 234 [152–406] → 0.82 | 0.57 / 0.76 |
| 11-25 (+3, 13 Dec) | 438 / 457 [228–907] → 0.46 | 251 / 236 [123–489] → 0.56 | 0.51 / 0.64 |

**Turning points (12-02 run):**
- **Cases +1:** L = log(474/480) = −0.013, so continued plateau. The forecast gave it 0.47, the modal outcome.
- **Cases +2:** L = log(438/480) = −0.092, so continued plateau, near the decline edge. The forecast gave it 0.28.
- **Deaths +1:** L = log(302/250) = +0.189, so reacceleration. The forecast gave it 0.30.
- **Deaths +2:** L = +0.004, so continued plateau (0.30).

**Spillover (12-02):** ANY_NEIGHBOUR imported was 0.187 by +2. No neighbour case occurred.

**Diagnosis:**
- Every position is inside the 90% interval, and all but one are inside the 70% interval.
- **Cases** are drifting to the low side (0.44, then 0.34), after the earlier high side (0.61).
- **Deaths** are persistently on the high side: 0.83 and 0.82 for week 49, and 0.64 and 0.76 cumulative. The death-to-case ratio has stepped up from about 0.52 to about 0.58–0.64.

**Changes made in response:**
- `R0_MEAN` +0.01 → **−0.01**.
- `LEVEL_W_LAST` 0.8 → 0.75 (partial Ituri detection artefact).
- `RHO_MEDIAN` 0.52 → **0.56**.
- `R0_SD` 0.16 → 0.17.
- `P_BACKLOG` 0.12 → 0.15.
- Ituri harmonisation hazard raised (P by +4 0.10 → **0.24**), because INSP now announces it explicitly.
- Spillover: a calibration shrink of ×0.95 for 22 weeks with no neighbour event.

---

## 4. Methods

The model is `reasoning/code/forecast_model.py`, unchanged; its design is described in its docstring and in earlier reasoning files. The parameters are in `params_2026_12_16.py`.

### 4.1 Numbers: `simulate_numbers()`
40,000 paths of daily reported confirmed counts, 14 Dec to 10 Jan.

**Level.** `LEVEL_MEDIAN` = (0.75 × 438 + 0.25 × 474)/7 × e^{−0.005} = **63.5 cases a day**, lognormal sd 0.07.
- The week-50 drop is entirely in Ituri (187 → 153). It coincides with 7 Ituri zones being cut off, >1,000 contacts lost in Nizi and labs receiving no samples (WHO, 8 Dec). Part of it is therefore detection loss, so week 49 keeps a quarter of the weight.

**Growth.** r₀ ~ N(**−0.01**, 0.17); weekly r ← 0.80 r + N(0, 0.12).
- **Up:**
  - Katwa 15 → 35 (P(R>1) 0.71); Kyondo 4 → 12; Nizi 12 → 20 despite the access loss.
  - WHO expects an Ituri surge when displaced people return.
  - The Masereka strike; the Beni responders' protest on 14 Dec; 119 attacks on health care.
- **Down:**
  - Ituri −18%; Beni, Mutwanga and Oicha lower; Haut-Uélé 15 → 11.
  - Ervebo restocked in NK (10,500 doses) and HU (+4,000).
  - SE47 Rt: only Mandima above 1 among the large zones.
  - epiforecasts Rt 0.97. Its forecast of 565 is biased high by 0.43, which corrects to about 450–480.
- **Net:** a slight downward drift (−1% a week), with wider growth uncertainty.

**Noise and backlog.**
- Day-of-week factors are all 1.00.
- NB k = 18 (cases), 12 (deaths).
- Backlog pulses: **probability 0.15 a week**, up to 30% of a week's cases, with deaths at 40% of the pulse. Drivers: catch-up from the cut-off Ituri zones and the Tshopo cases already in the lab text.
- **Christmas and New Year** fall in +2 and +3. They are not modelled separately: INSP has published daily through weekends and holidays, and a short lag followed by catch-up is absorbed by the NB noise and the pulses.

**Deaths.** Expected deaths = ρ × expected cases 3 days earlier, with **ρ median 0.56** (sd 0.08, random walk 0.05 a week).
- Basis: the last three weeks averaged 0.577, the last five 0.560, and death positions were persistently high.

**Step revisions** (reports of old deaths, added on the Wednesday of the adoption week):
- **Ituri +314** (logsd 0.25): weekly hazard 0.08/0.07/0.06/0.05, so P by +4 = **0.24**. INSP has announced the harmonisation and the validation meeting since N-0206.
- **NK reconciliation:** 160 deaths, 0.015 a week (P by +4 = 0.06).

**Results** (`run_output_2026-12-16.txt`):

| Horizon | New cases: median [50%; 90%] | Cumulative cases: median [90%] | New deaths: median [50%; 90%] | Cumulative deaths: median [90%] |
|---|---|---|---|---|
| +1 (20 Dec) | 449 [403–502; 343–591] | 13,727 [13,621–13,869] | 255 [225–293; 188–549] | 6,890 [6,823–7,184] |
| +2 (27 Dec) | 446 [368–542; 278–718] | 14,177 [13,926–14,543] | 254 [211–310; 163–510] | 7,158 [7,012–7,516] |
| +3 (3 Jan) | 442 [332–594; 216–908] | 14,623 [14,162–15,421] | 253 [192–341; 129–544] | 7,441 [7,168–7,906] |
| +4 (10 Jan) | 438 [299–652; 170–1,153] | 15,066 [14,352–16,538] | 252 [174–372; 102–636] | 7,718 [7,294–8,436] |

**How interval width changes with horizon:**
- **New cases.** At +1 the 90% interval is ×0.76–×1.32 of the median: level uncertainty, one week of growth, NB noise and backlog pulses. By +4 it is ×0.39–×2.63: the growth random walk compounds, and the lognormal makes the interval right-skewed.
- **Cumulative cases.** Relative widths grow more slowly, because each path sums its increments.
- **New deaths at +1.** The hi90 (549) and hi80 (371) are lifted by the roughly 8% of paths where the Ituri +314 step lands that week. That is why the +1 deaths upper tail is wider than at +2.
- **Cumulative deaths.** Steps are permanent, so they lift the upper quantiles at every later horizon.

**+1 cumulative = anchor + +1 new at every quantile:** e.g. 13,278 + 449 = 13,727 and 6,635 + 255 = 6,890. The validator confirms the implied anchors are 13,278 and 6,635 at every quantile.

**Consistency.** The median ratio of new deaths to new cases is 0.568–0.575. The median cumulative CFR goes from 50.2% to 51.0% at +4.

### 4.2 Turning points: `classify()` on the same 40,000 paths

**Current dynamics:**

| | Cases | Deaths |
|---|---|---|
| Weeks 45–50 | 458 → 442 → 454 → 480 → 474 → 438 | 228 → 239 → 239 → 250 → 302 → 251 |
| Latest log step (`G_NOW`) | −0.079 (×0.92 a week; halving in about 9 weeks if sustained) | −0.185, which reverses the week-49 spike |
| Three-week mean step | −0.012 | +0.014 |
| Rt proxy, Rt ≈ e^{2g} (serial interval about 2 weeks) | ≈0.85 (last week), ≈0.98 (3 weeks) | ≈0.69 / ≈1.03 |

External Rt estimates: epiforecasts 0.97 (90%: 0.67–1.47); INSP SE47 Mandima 1.05, Katwa 1.35 over three weeks but 0.90 in the last week.

**Current regime:** **plateau** for both metrics. Cases have spent thirteen weeks at 383–508, and deaths have been at 221–302. Each metric is classified against its own week-50 base: 438 cases, 251 deaths.

**Classification.** L = log(7-day count ending at horizon k / week-50 count).
- |L| ≤ 0.10 → `continued_trend` (the plateau persists).
- L > 0.10 → `reacceleration`.
- L < −0.10 → `peak_decline`.
- `plateau` = 0 by construction, because the current regime is already a plateau.
- Probabilities are path shares, rounded to 2 dp, with `any` = the sum of the three.

| Metric | Horizon | Continued | Plateau | Peak decline | Reacceleration | Any change |
|---|---|---|---|---|---|---|
| Cases | +1 | 0.46 | 0 | 0.22 | 0.32 | 0.54 |
| Cases | +2 | 0.27 | 0 | 0.34 | 0.39 | 0.73 |
| Cases | +3 | 0.18 | 0 | 0.40 | 0.42 | 0.82 |
| Cases | +4 | 0.14 | 0 | 0.43 | 0.43 | 0.86 |
| Deaths | +1 | 0.39 | 0 | 0.27 | 0.34 | 0.61 |
| Deaths | +2 | 0.28 | 0 | 0.34 | 0.38 | 0.72 |
| Deaths | +3 | 0.19 | 0 | 0.40 | 0.41 | 0.81 |
| Deaths | +4 | 0.14 | 0 | 0.43 | 0.43 | 0.86 |

**Interpretation:**
- **Cases:** the base (438) is low relative to the level (447 a week), so reacceleration (L > +0.1 needs > 484) is reached a little more easily than decline (< 396) at +1. By +4 the slight negative drift balances the two.
- **Deaths:** reacceleration at +1 includes the Ituri step paths (about 8%), and ρ = 0.56 applied to about 447 cases gives a median of about 255 against a base of 251.

### 4.3 Spillover: `spillover()`

**Model (unchanged).** A Poisson weekly hazard per neighbour at the week-50 DRC incidence (438), scaled on each path by (DRC 7-day count / 438)^elasticity.
- Each neighbour has its own lognormal frailty, and all share a common frailty (sd 0.6).
- Local transmission requires an import plus onward spread (`p_local_given_import`), with a lag.

**Rebasing.** Hazards from 12-02 are rescaled by (438/480)^elasticity, then news-adjusted, then multiplied by `SPILL_CALIBRATION` = 0.95.
- The calibration rests on about 22 weeks with no confirmed case in any neighbour (mid-July to 16 Dec) at 380–640 DRC cases a week, and none suspected or confirmed on 2–16 Dec (AC8).
- The precedent remains Uganda's 15 imported and 5 local cases in May–July.

| Neighbour | Weekly hazard 12-02 → 12-16 | Driver |
|---|---|---|
| Uganda | 0.044 → **0.040** | (0.044 × 0.9125 + 0.002) × 0.95. Katwa/Butembo rising (Kasindi–Mpondwe corridor) and the Beni protest; Beni airport exit checks offset. |
| CAR | 0.015 → **0.013** | Nord-Ubangi: only the +1 back-fill, >42 days without a new case; MSF leaving Yakoma and Wapinda after 31 Dec |
| Rwanda | 0.014 → **0.012** | No NK case south of Lubero |
| South Sudan | 0.010 → **0.009** | HU 15 → 11; Yei alert outcome unknown |
| Rep. Congo / Burundi | 0.008 → **0.007** | Tshopo 1 a week; no southward step |
| Tanzania / Zambia / Angola | 0.004 / 0.002 / 0.002 | Unchanged |

**Results (cumulative):**

| | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| Uganda, imported / local | 0.040 / 0.005 | 0.076 / 0.023 | 0.111 / 0.039 | 0.145 / 0.054 |
| CAR, imported | 0.012 | 0.025 | 0.038 | 0.051 |
| Rwanda, imported | 0.012 | 0.025 | 0.036 | 0.050 |
| South Sudan, imported | 0.009 | 0.019 | 0.029 | 0.037 |
| Rep. Congo / Burundi, imported | 0.007 | 0.015 / 0.014 | 0.022 / 0.023 | 0.029 / 0.030 |
| Tanzania / Zambia / Angola (+4) | | | | 0.017 / 0.008 / 0.008 |
| **ANY_NEIGHBOUR, imported / local** | 0.091 / 0.011 | 0.173 / 0.051 | 0.242 / 0.085 | **0.306 / 0.117** |

**ANY_NEIGHBOUR dependence assumption.** Dependence is positive: all neighbours share the DRC trajectory and a common frailty that stands for undetected regional spread and regional detection effort. ANY is the share of paths with an event in at least one neighbour, clipped to [max pᵢ, min(1, Σ pᵢ)]. At +4: 0.145 ≤ 0.306 ≤ Σ 0.375.

**Drivers not assessed:** informal crossing volumes; where the displaced people of Djugu and Nizi go; Kisangani river traffic; the CAR and South Sudan alert line lists; the effect of exit screening.

### 4.4 Underreporting: `reporting_rate_draws()`

Signals are pooled by precision on the logit scale, plus a structural sd (cases 0.30, deaths 0.35), into ONE logit-normal reporting-rate distribution per metric. `underreporting_rate` = 1 − rate and `underreporting_factor` = 1/rate are computed from the rounded rate quantiles in reversed order, so lo and hi swap.

**Case signals:**

| Signal | Rate | Logit sd | Basis |
|---|---|---|---|
| CFR consistency | 0.43 → **0.42** | 0.45 | 0.65 × 0.32 / 0.500 |
| Surveillance process | 0.30 → **0.28** | 0.55 | 7 Ituri HZ cut off; >1,000 Nizi contacts lost; no samples reaching labs; Bafwasende "undetected"; NK follow-up 66–72%; ECDC "likely larger" |
| Official statement | 0.32 | 0.65 | "About a third"; Africa CDC "30–40% detected" |
| Model posterior | 0.48 → **0.47** | 0.65 | epiforecasts 32–68% confirmed (AC1) |
| Post-mortem share | 0.38 → **0.37** | 0.60 | Community deaths / new cases 34.2% (week 50) and 40.9% (week 49) |

**Death signals:** swab coverage 0.57 → **0.55** (60–70% of deaths in the community, Nizi burials stopped, HU death table frozen); model posterior 0.85; CFR consistency 0.64.

**Results:**
- **Cases:** reporting rate median **0.372** (90%: 0.238–0.531); underreporting rate 0.628 (0.469–0.762); factor 2.69 (1.88–4.20).
- **Deaths:** reporting rate median **0.651** (90%: 0.465–0.799); underreporting rate 0.349 (0.201–0.535); factor 1.54 (1.25–2.15).

**Implied true burden:** about 13,278 / 0.372 ≈ 35,700 cases and 6,635 / 0.651 ≈ 10,200 deaths (true CFR ≈ 29%).

**Not assessed:** seroprevalence; a national count of suspects never tested (370 suspected cases are excluded from the counts); excess mortality.

### 4.5 Late reporting: `late_reporting_draws()`

**Cohort:** onsets (cases) and deaths (deaths) on 7–13 Dec that will eventually be reported, weighted within the week at −0.079 a week.

**Delay model:** a gamma body plus a long-tail mixture.
- **Cases:** body mean 8.8 → **9.2 days** (no samples from the cut-off Ituri zones, the Masereka strike, about 2-day upload lags), cv 0.65. Tail weight Beta(2,20) → **Beta(2,18)**, tail mean 24 days.
- **Deaths:** body mean 3.5 → **3.7 days** (HU death table frozen; Tshopo deaths in the lab text but not the table).

**Results** (medians; 90% interval for u0):

| Metric | unreported_this_week | late +1 / +2 / +3 / +4 | still unreported +1 / +2 / +3 / +4 |
|---|---|---|---|
| Cases | 0.838 (0.744–0.903) | 0.452 / 0.240 / 0.083 / 0.029 | 0.385 / 0.145 / 0.061 / 0.031 |
| Deaths | 0.495 (0.369–0.621) | 0.391 / 0.064 / 0.018 / 0.008 | 0.104 / 0.037 / 0.019 / 0.011 |

**Identities:**
- On every scenario u0 = Σ late + still₊₄; the maximum error is 4e-16.
- Taking quantiles across scenarios leaves median residuals of +0.003.
- still_unreported is non-increasing in k and ≤ u0 at every quantile (validator).

**Not assessed:** an onset-date curve with denominators; provincial lab queues; when the cut-off Ituri zones regain access.

---

## 5. Cross-deliverable reconciliation

1. **Numbers ↔ turning points.** The regime shares come from the same 40,000 paths, using each path's 7-day count. The +1 window equals the +1 `new` window, because the bridge is exactly 7 days.
   - **Cases +1:**
     - Decline needs < 438 × e^{−0.1} = 396. That is between lo60 (392, the 0.20 quantile) and lo50 (403, 0.25), so ≈0.22, matching 0.22.
     - Reacceleration needs > 484. That is between hi30 (478, 0.65) and hi40 (490, 0.70), so ≈0.32 lies above, matching 0.32.
   - **Deaths +1:**
     - Decline needs < 227. That is between lo50 (225) and lo40 (232), so ≈0.27, matching 0.27.
     - Reacceleration needs > 277. That is between hi30 (275) and hi40 (284), so ≈0.34, matching 0.34.

2. **Numbers ↔ underreporting.**
   - **Stable ascertainment is assumed** over the window. The Ituri access loss is treated as a temporary dip: it appears in the level weighting and the backlog pulses (catch-up), not as a change in the reporting rate.
   - Reported deaths/cases ≈ true CFR × (death rate / case rate). With the implied cumulative true CFR of 0.29, that is 0.29 × 0.651 / 0.372 ≈ 0.50. With the CFR-consistency prior of 0.32, it is 0.56.
   - The simulated ratio is 0.57 (ρ = 0.56), at the upper end of that range. The current *marginal* case ascertainment is likely below the cumulative average, because of the Ituri access loss and NK follow-up of 66–72%, while deaths are still captured post mortem.
   - So the recent ratio of 0.57–0.64 sits above what the cumulative rates imply. ρ follows the observed recent ratio rather than the cumulative rates, and this tension is acknowledged. Reported deaths are the better-ascertained series, so the Numbers keep the observed ratio.

3. **Late reporting ↔ underreporting.** The share of the cohort's true cases reported by +k = reporting_rate × (1 − still₊ₖ):
   - **Cases:** 0.372 × (1 − 0.385, 0.145, 0.061, 0.031) = 0.228, 0.318, 0.349, 0.360, converging to 0.372.
   - **Deaths:** 0.583, 0.626, 0.639, 0.644, converging to 0.651.
   - **Plausible:** about 23% of true week-50 infections are confirmed within a week and about 63% never. That is consistent with follow-up of about 80% of listed contacts (most new cases not on lists) and about 60% of deaths happening in the community.

4. **Late reporting ↔ Numbers.**
   - Numbers are by report date. About 45% of the week-50 cohort arrives in the +1 week and is part of its count.
   - The week-50 dip (438) is read partly as delayed or missed Ituri detection. The level keeps 25% weight on week 49, and backlog pulses (0.15 a week) represent a catch-up when access resumes. Both are consistent with the heavier case tail (Beta(2,18)).

5. **Spillover ↔ the rest.** Same anchor (13 Dec) and hotspot reading.
   - **NK:** flat overall, but Katwa/Butembo rising toward the Uganda corridor; no southward step toward Rwanda and Burundi.
   - **Ituri:** reported decline, but detection loss (the Aru/Mahagi side toward Uganda and South Sudan is quiet).
   - **Haut-Uélé:** low (South Sudan side). **Tshopo:** 1 a week (Rep. Congo). **Nord-Ubangi:** quiet (CAR side).
   - Hazards scale path by path with the simulated DRC 7-day count, so the reacceleration paths (0.43 at +4) raise all neighbours and the decline paths lower them.
   - Death steps do not enter spillover, because they are reporting only.

---

## 6. Self-check (`validate_output_2026-12-16.txt`)

**ALL CHECKS PASSED.**
- Headers match exactly; rows are 16 / 40 / 80 / 6 / 18.
- **Numbers:** quantiles are ordered non-negative integers. +1 cumulative = anchor + new at every quantile (implied anchors 13,278 and 6,635). Cumulative ≥ anchor and non-decreasing across horizons.
- **Turning points:** continued + any = 1, and any = plateau + peak_decline + reacceleration. The probabilities come from the Numbers paths.
- **Spillover:** non-decreasing; local ≤ imported; ANY within its bounds.
- **Underreporting:** exact transforms with swapped bounds.
- **Late reporting:** the scenario identities hold; still_unreported is non-increasing and ≤ u0.
- **Shared frame:** forecast_date 2026-12-16, anchor 2026-12-13, days_from_anchor 7/14/21/28 and horizon dates 20 Dec, 27 Dec, 3 Jan and 10 Jan are identical across the CSVs.
- `scripts/validate_forecasts.py` still passes for the legacy runs (9 runs, 0 warnings).

---

## 7. Summary

DRC's reported Bundibugyo outbreak reached 13,278 confirmed cases and 6,635 confirmed deaths on 13 Dec (INSP N-0213). Week 50 had 438 cases (−7.6%), the lowest since week 46, and 251 deaths, after a week-49 spike to 302. The case drop is entirely in Ituri, where fighting cut off seven health zones and stopped sample flow, so it is partly a detection artefact. Nord-Kivu is flat at about 272 a week, with Katwa rising.

Last run's cases came in slightly low (positions 0.44 and 0.34) and deaths high (0.83). The drift was therefore lowered to −1% a week and the death ratio raised to 0.56. INSP's announced Ituri death harmonisation now has a 24% chance of landing by 10 Jan.

The forecast stays a plateau: median 449 new cases (90%: 343–591) and 255 deaths for the week to 20 Dec, and about 15,070 cumulative cases (14,352–16,538) and 7,720 deaths by 10 Jan. Decline and reacceleration are balanced by +4 (0.43 each). Spillover risk eased slightly (ANY_NEIGHBOUR imported 0.31 by +4, Uganda 0.15). About 37% of cases and 65% of deaths are ever confirmed, and 84% of week-50 onsets were still unreported at the anchor, mostly arriving within two weeks. All five deliverables come from one parameter file and one simulation, and the reconciliations in §5 hold.
