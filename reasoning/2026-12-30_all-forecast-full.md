# BDBV DRC forecast: forecast_date 2026-12-30 (all five deliverables)

## Run frame

**Information cutoff:** 2026-12-30.

**Anchor:** **2026-12-27** (Sunday, end of epi week 52): **14,141 confirmed cases and 7,139 confirmed deaths** (INSP SitRep N-0227, uploaded 2026-12-29 00:14 UTC).
- **No post-anchor observation:** N-0228 (28 Dec) and N-0229 (29 Dec) were not online at 2026-12-30 00:06–00:11 UTC (media API and direct URLs `_VF`, unsuffixed, `-1` all 404). `OBS_POST_ANCHOR = {}`.
- **Cross-checks (BC0, `secondary_evidence.md`):**
  - US CDC situation summary (updated 29 Dec): 14,141 / 7,139 as of 27 Dec, equal to INSP.
  - AP / Al Jazeera (27 Dec): 14,001 / 7,066 as of 25 Dec, equal to INSP N-0225.
  - AP (26 Dec): 13,946 / 7,021 as of 24 Dec, equal to INSP N-0224.
  - ECDC (23 Dec): 13,759 / 6,917 as of 21 Dec, equal to INSP N-0221.
  - UKHSA week 51 (24 Dec): 13,637 / 6,843 as of 19 Dec, equal to INSP N-0219.
  - Africa CDC SitRep 225 (28 Dec, via allAfrica) gives 14,032 / 7,070 "all countries" without a data date. Not used.
- **Previous run:** 2026-12-23, scored at +1 (§3).

| Horizon | Date | Days from anchor |
|---|---|---|
| +1 | 2027-01-03 | 7 |
| +2 | 2027-01-10 | 14 |
| +3 | 2027-01-17 | 21 |
| +4 | 2027-01-24 | 28 |

**Late-reporting cohort:** `current_week_ending` = 2026-12-27 (onsets/deaths 21–27 Dec). The horizon weeks end on 3, 10, 17 and 24 Jan.

**Country:** `DRC`. **Neighbour set** (9, unchanged): Uganda, South Sudan, Central African Republic, Rwanda, Republic of the Congo, Burundi, Tanzania, Zambia, Angola, plus `ANY_NEIGHBOUR`.

**Output files:**

| Deliverable | File | Rows |
|---|---|---|
| Numbers | `forecasts/all/numbers/2026-12-30_full.csv` | 16 |
| Turning points | `forecasts/all/turning_points/2026-12-30_full.csv` | 40 |
| Spillover | `forecasts/all/spread/2026-12-30_full.csv` | 80 |
| Underreporting | `forecasts/all/underreporting/2026-12-30_full.csv` | 6 |
| Late reporting | `forecasts/all/future_underreporting/2026-12-30_full.csv` | 18 |

**Code** (`reasoning/code/`):
- `forecast_model.py`: the model, **unchanged**.
- `params_2026_12_30.py`: **every judgment call as a named, commented constant**.
- `evaluate_previous.py`: scores the previous run; output in `eval_2026-12-23_vs_observed.txt`.
- `validate.py`: the self-check.
- Captured outputs: `run_output_2026-12-30.txt`, `validate_output_2026-12-30.txt`.

```sh
pip install numpy scipy
python3 reasoning/code/evaluate_previous.py 2026-12-23
python3 reasoning/code/forecast_model.py 2026-12-30 && python3 reasoning/code/validate.py 2026-12-30
```
Seed 20261230, 40,000 paths; the run is deterministic.

**Data** (`reasoning/data/`), collected by two research subagents (one for the INSP PDFs, one for web evidence); their transcripts are in `transcripts/`:
- `insp_daily.csv`: +6 rows (N-0222..N-0227).
- `insp_provinces.csv`: +48 rows.
- `insp_notes.md`: section "Update collected 2026-12-30: N-0222..N-0227".
- `secondary_evidence.md`: section "Update collected 2026-12-30 (published 23–30 Dec)", items BC0–BC11.

---

## 1. Sources (URL, publication date, data date)

### Primary series: INSP DRC daily SitReps "MVE BDBV" (the scored series)
Upload times are `date_gmt` from `https://insp.cd/wp-json/wp/v2/media?search=SitRep`, read 2026-12-30 00:06–00:11 UTC.

| Data date | SitRep | URL | Uploaded (UTC) |
|---|---|---|---|
| ≤21 Dec | ≤N-0221 | see `reasoning/2026-12-23_all-forecast-full.md` §1 | |
| 22 Dec | N-0222 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N222_22-12-2026_VF.pdf | 2026-12-24 08:47 |
| 23 Dec | N-0223 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N223_23-12-2026_VF.pdf | 2026-12-24 19:55 |
| 24 Dec | N-0224 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N224_24-12-2026_VF.pdf | 2026-12-26 08:10 |
| 25 Dec | N-0225 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N225_25-12-2026_VF-2.pdf | 2026-12-27 07:57 |
| 26 Dec | N-0226 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N226_26-12-2026_VF.pdf | 2026-12-28 07:15 |
| 27 Dec | N-0227 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N227_27-12-2026_VF.pdf | 2026-12-29 00:14 |

**INSP weekly profiles:** SE48, SE49 and SE50 (`Repartition_hebdomadaire_des_cas_deces_letalite_SE48/49/50_2026.pdf`) were uploaded together on 2026-12-29 00:21–00:29 UTC.
- SE50 (13–19 Dec): 426 cases / 245 deaths; lab positivity 14.6%, described as a "plateau"; 27 HZ silent ≥21 days, 8 of them with active neighbours.
- None of the three has an Rt page by health zone. SE51 and SE52 were not online.

### Secondary sources (details in `secondary_evidence.md`)

| Item | Source | URL | Published | Used for |
|---|---|---|---|---|
| BC0 | US CDC situation summary | https://www.cdc.gov/ebola/situation-summary/index.html | updated 29 Dec | 14,141 / 7,139 (27 Dec); no case outside DRC |
| BC0 | ECDC update | https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-12-23 | 23 Dec | 13,759 / 6,917 (21 Dec); follow-up 78.6% |
| BC0 | UKHSA week 51 | https://www.gov.uk/government/publications/outbreaks-under-monitoring-in-2026/outbreaks-under-monitoring-week-51-week-ending-20-december-2026 | 24 Dec | 13,637 / 6,843 (19 Dec) |
| BC0 | AP via PBS | https://www.pbs.org/newshour/health/congos-fastest-growing-ebola-outbreak-tops-7000-deaths-as-violence-hinders-response ; https://www.pbs.org/newshour/health/the-number-of-confirmed-ebola-cases-in-congo-tops-14000-government-says | 26 / 27 Dec | 13,946 / 7,021 (24 Dec); 14,001 / 7,066 (25 Dec); >130 attacks; Sud-Kivu, Nord-/Sud-Ubangi and Bas-Uélé >42 days without a case |
| BC0 | Al Jazeera | https://www.aljazeera.com/news/2026/12/27/ebola-cases-soar-to-14000-in-dr-congo | 27 Dec | 14,001 / 7,066 (25 Dec) |
| BC0 | Africa CDC SitRep 225 (allAfrica) | https://allafrica.com/stories/202612290141.html | 28–29 Dec | 14,032 / 7,070 (all countries; data date not stated; not used) |
| BC0 | Contagion Live; ebola-tracker.org | https://www.contagionlive.com/view/ebola-outbreak-passes-14000-cases-as-drc-deaths-top-7100 ; https://ebola-tracker.org/en/ | 29–30 Dec | Transcriptions of INSP 222–227 (they agree with our own PDF parse) |
| BC1 | epiforecasts BVDOutbreakSize | https://epiforecasts.io/BVDOutbreakSize/dev/forecasts/national | last updated 22 Dec | **Not updated** (data to 18 Dec). Its 19–25 Dec forecast was 468 (344–634); observed was 435 |
| BC2 | Al Jazeera: Kenya Ebola-free | https://www.aljazeera.com/news/2026/12/23/kenya-officially-ebola-free-after-42-days-with-no-new-case-health-ministry | 23 Dec | Kenya end of outbreak |
| BC2/BC4 | actualite.cd (OCHA): Drodro attacks | https://actualite.cd/2026/12/23/rdc-djugu-11-civils-tues-drodro-de-nouvelles-attaques-entravent-la-riposte-contre-ebola ; https://actualite.cd/2026/12/24/ebola-alors-que-le-kenya-declare-la-fin-de-lepidemie-les-violences-entravent-la-riposte | 23–24 Dec | CODECO attacks; ≥7 organisations suspended activities |
| BC3 | actualite.cd: Beni HZ briefing | https://actualite.cd/2026/12/29/ebola-en-rdc-plus-de-700-deces-communautaires-beni-la-reticence-et-le-refus-du-suivi-des | 29 Dec | Beni 1,658 cases / **1,166 deaths, 701 community** (27 Dec) vs INSP Beni 1,052 deaths; third ETC; contacts refusing follow-up |
| BC3 | Radio Okapi: Beni 26/27 health areas | https://www.radiookapi.net/2026/12/29/actualite/sante/nord-kivu-26-des-27-aires-de-sante-de-beni-touchees-par-lepidemie-debola | 29 Dec | Beni spread across 26 of 27 health areas |
| BC3 | ACP; Radio Okapi: Oicha strike / checkpoints | https://acp.cd/province/ebola-a-oicha-les-agents-de-surveillance-menacent-une-greve-dans-72-heures/ ; https://www.radiookapi.net/2026/12/28/actualite/sante/ebola-beni-plusieurs-points-de-controle-sanitaire-abandonnes-faute-de | 26 / 28 Dec | Surveillance agents on strike since 25 Dec; Mavivi/Oicha/Katsana checkpoints abandoned |
| BC3 | Radio Okapi: Biena arrears | https://www.radiookapi.net/2026/12/28/actualite/sante/lubero-le-redho-alerte-sur-8-mois-darrieres-de-salaire-des-agents-de-la | 28 Dec | Strike decided |
| BC3 | ACP: Beni arson attempt | https://acp.cd/province/ebola-a-beni-sept-jeunes-interpelles-apres-la-tentative-dincendie-dun-centre-medical/ | 26 Dec | Attack on health centre; 7 arrested |
| BC3 | allAfrica FR: Mabalako | https://fr.allafrica.com/stories/202612220554.html | 22 Dec | Insecurity context |
| BC4 | actualite.cd: Mongbwalu | https://actualite.cd/2026/12/29/ituri-un-seul-cas-confirme-debola-encore-pris-en-charge-mongbwalu-les-analyses | 29 Dec | Ituri easing (1 patient in CTE) |
| BC4 | Radio Moto: Lwemba | https://www.radiomoto.net/2026/12/26/ituri-deux-agents-engages-dans-la-riposte-contre-ebola-blesses-a-lwemba-lors-du-processus-de-leds/ | 26 Dec | Burial agents attacked |
| BC5 | actualite.cd: **Kisanga island** | https://actualite.cd/2026/12/26/kisangani-les-autorites-confirment-des-cas-debola-sur-lile-kisanga-apres-plus-de-30 | 26 Dec | Ebola confirmed after >30 community deaths since late Nov; confirmed count not stated |
| BC5 | Radio Okapi: Tshopo responders | https://www.radiookapi.net/2026/12/29/actualite/sante/ebola-dans-la-tshopo-les-prestataires-de-la-riposte-reclament-le-paiement | 29 Dec | ">35 deaths since November"; strike and arrears |
| BC7 | Red Pepper (Uganda) | https://redpepper.co.ug/atwines-drc-border-ebola-warning-ignored-sops-defied-as-2000-plus-revellers-including-congolese-nationals-flood-nebbi-border-town-for-x-mas-concert-igp-furious-top-police-offic/153992/ | 29 Dec | Nebbi Christmas concert of >2,000 people, including Congolese, despite the ban |
| BC7 | Radio Tamazuj | https://www.radiotamazuj.org/en/news/article/us-warns-south-sudan-faces-grave-ebola-risks | 21 Dec | South Sudan risk "grave"; 228,833 travellers screened |
| BC9 | US News / Reuters | https://www.usnews.com/news/world/articles/2026-12-08/exclusive-us-halts-contributions-to-ebola-hazard-bonuses-calls-on-drc-to-do-more | 8 Dec | Background to the arrears and strikes |

**Not found by cutoff:**
- INSP: N-0228, N-0229, SE51, SE52.
- WHO: no new DON or AFRO SitRep on BDBV (DON637/638 cover other diseases).
- UKHSA week 52; an ECDC update for 30 Dec; any epiforecasts update.
- The confirmed case count on Kisanga island.
- Whether the Oicha, Biena and Tshopo strikes have been resolved.
- Any suspected or confirmed case in any of the 9 neighbours.

### Where sources disagree
- **National totals:** no disagreement on any matching date (19, 21, 24, 25 and 27 Dec).
- **Beni HZ deaths:** the HZ briefing gives 1,166 against INSP's 1,052, a gap of ~114. The NK provincial gap was ~220 on 17 Dec. INSP is used; the gap enters as a possible future step (§4.1).
- **Tshopo:** more than 30 community deaths on Kisanga are not in INSP's confirmed counts (Tshopo 125 / 41). They are unswabbed and most will never be confirmed. This is underreporting, plus a small chance of a confirmation pulse (§4.1, §4.4).

---

## 2. Collected data and anchor

All figures are INSP, confirmed only.

| Date | Cum cases | Cum deaths | New cases stated | New deaths stated (community/ETC) | Δcum cases / deaths |
|---|---|---|---|---|---|
| 20 Dec (last anchor) | 13,709 | 6,879 | 72 | 36 (26/10) | 72 / 36 |
| 21 Dec | 13,759 | 6,917 | 50 | 38 (24/14) | 50 / 38 |
| 22 Dec | 13,828 | 6,955 | 69 | 38 (26/12) | 69 / 38 |
| 23 Dec | 13,875 | 6,974 | 47 | 19 (12/7) | 47 / 19 |
| 24 Dec | 13,946 | 7,021 | 71 | 43 (28/15) | 71 / **47** |
| 25 Dec | 14,001 | 7,066 | 55 | 45 (25/20) | 55 / 45 |
| 26 Dec | 14,082 | 7,114 | 47 | 34 (14/20) | **81 / 48** |
| **27 Dec** | **14,141** | **7,139** | 59 | 26 (17/9) | 59 / **25** |

**Artefacts:**
- **26 Dec, Kayna/Alimbongo "harmonisation":** +33 cases / +14 deaths were added to two dormant southern-Lubero HZ with no 24 h counts attached, and Bunia rose +3 against 2 stated. This is a back-fill of old cases, not new transmission: neither HZ reported new cases on 26–27 Dec.
- **24 Dec:** 4 Ituri deaths were added without being stated.
- **27 Dec:** Alimbongo deaths were silently corrected by −1.
- **Ituri "À ventiler":** 0 / 493, unchanged.
- **Reporting gaps:** NK contact data missing on 25 Dec; HU contact data missing on 26 Dec; Bunia, Mandima, Mambasa and Nia-Nia contacts missing on 27 Dec.
- **Uploads:** 1.4–2.0 days after each report date over Christmas, but no SitRep was skipped.

**Weekly series (INSP, net Δcumulative = the reported series that is scored):**

| Epi week | 45 | 46 | 47 | 48 | 49 | 50 | 51 | 52 |
|---|---|---|---|---|---|---|---|---|
| Cases | 458 | 442 | 454 | 480 | 474 | 438 | 431 | **432** (stated 398) |
| Deaths | 228 | 239 | 239 | 250 | 302 | 251 | 244 | **260** (stated 243) |
| Deaths/cases | 0.498 | 0.541 | 0.526 | 0.521 | 0.637 | 0.573 | 0.566 | 0.602 (stated 0.611) |
| Community / ETC deaths | | | | 157/93 | 194/108 | 150/100 | 155/89 | 146/97 |

**Provinces, week 52 (net cases / deaths; week 51 in brackets):**
- **Nord-Kivu:** 317 / 191 [284 / 164]. This equals 284 / 178 stated plus the back-fill, so NK is flat like-for-like.
- **Ituri:** 107 / 63 [141 / 78], −24%, the lowest week since at least week 47.
- **Haut-Uélé:** 4 / 3, including a Watsa case imported from Beni.
- **Tshopo:** 4 / 3 [0 / 0]: Kabondo 3 community deaths and 1 case in Makiso-Kisangani.

**Health zones (week 52 [week 51]):**
- **Nord-Kivu:**
  - **Beni 128 [108]**, rebounding (26–28 a day on 24–25 Dec).
  - **Oicha 44 [32].**
  - Mutwanga 33 [49]; Kalunguta 24 [25]; Katwa 23 [21]; Butembo 9; Mabalako 6.
- **Ituri:**
  - Bunia 32 [35]; Mandima 19 [25]; Nizi 15; Mambasa 14.
  - **Rwampara 7 [20]**; **Mangala 2 [15]**; Lita 11 [4].
- No new HZ (69).

**Anchor:** 14,141 cases / 7,139 deaths on 27 Dec; CFR 50.5%.

---

## 3. Previous forecast against observed

From `evaluate_previous.py 2026-12-23` (`eval_2026-12-23_vs_observed.txt`). "Position" is the quantile level of the observed value within the published grid.

| Run (horizon, date) | New cases: obs / median [90%] → pos | New deaths: obs / median [90%] → pos | Cum cases / deaths pos |
|---|---|---|---|
| 12-23 (+1, 27 Dec) | 432 / 419 [325–550] → **0.57** | 260 / 247 [190–492] → **0.62** | 0.57 / 0.62 |
| 12-16 (+2, 27 Dec) | 432 / 446 [278–718] → 0.46 | 260 / 254 [163–510] → 0.53 | 0.42 / 0.43 |

**Turning points (12-23, +1):**
- Cases: L = log(432/431) = +0.002 → continued plateau. This was the modal regime, forecast at 0.47.
- Deaths: L = log(260/244) = +0.064 → continued plateau, also modal, forecast at 0.45.

**Spillover (12-23):** ANY_NEIGHBOUR imported was 0.084 by +1; no neighbour event occurred.

**Diagnosis:** both metrics fell inside the 50% interval, slightly high. But the 432 cases include the 33-case back-fill: the underlying (stated) 398 would have sat at position ≈0.33. That 398 is the lowest week since week 45, partly Christmas (lab-line sums fell from 629 to 448). Over four scored horizons the case positions are 0.44, 0.34, 0.40 and 0.57, so no systematic bias is left.

**Changes:**
1. The level is set on the underlying 399 (`BACKLOG_ADJ_ANCHOR` = 33).
2. `R0_MEAN` −0.015 → **−0.010**: the new upside signals (Oicha/Biena strikes, NK vaccine stock-out, Kisanga focus, Beni rebound) offset the Ituri fall.
3. `P_BACKLOG` 0.13 → **0.16**: a harmonisation just happened, and Kisanga may produce a confirmation pulse.
4. `RHO_MEDIAN` 0.56 → **0.58**: deaths position 0.62, and the stated ratio was 0.61.
5. NK death-gap hazard 0.02 → 0.025 a week: INSP has shown it does harmonise NK HZ data.
6. Ituri harmonisation hazard lowered (P by +4 0.15 → 0.12).

---

## 4. Methods

The model `reasoning/code/forecast_model.py` is unchanged (its design is in the docstring and earlier reasoning files). All parameters are in `params_2026_12_30.py`.

### 4.1 Numbers: `simulate_numbers()`
40,000 paths of daily reported confirmed counts, 28 Dec – 24 Jan.

**Level.** `LEVEL_MEDIAN` = (0.8 × (432 − 33) + 0.2 × 431)/7 × e^{0.5 × (−0.010)} = 405.4/7 × 0.995 = **57.6 cases/day**, lognormal sd 0.07. The 0.2 weight on week 51 allows for a post-Christmas testing catch-up.

**Growth.** r₀ ~ N(**−0.010**, 0.17) per week; each week r ← 0.80 r + N(0, 0.12).
- **Pushing up:**
  - Beni 108 → 128; Oicha 32 → 44.
  - Oicha surveillance strike since 25 Dec, with checkpoints abandoned; Biena strike.
  - NK follow-up 65% (Mutwanga 30%); Beni 701 community deaths; postponed burials (98 / 77).
  - NK Ervebo stock 130 doses on 27 Dec; HU vaccination stopped; Ituri frontline vaccination closed.
  - Tshopo reactivated, with the Kisanga island focus (>30 community deaths).
  - A Watsa case imported from Beni; New-Year movement.
- **Pushing down:**
  - Ituri −24% (Rwampara, Mangala); Mutwanga 49 → 33.
  - NK flat like-for-like; stated national cases 431 → 398.
  - SE50 "plateau" with 14.6% positivity; Mongbwalu nearly clear.
- **Net:** −1% a week, near-flat.

**Noise and backlog.**
- Day-of-week factors 1.00 (no stable pattern).
- NB dispersion k = 18 (cases), 12 (deaths).
- Backlog/harmonisation pulses: probability **0.16/week**, up to 30% of a week's cases; in half of them, deaths at 40% of the pulse.
- **Holidays:** New Year (1 Jan) falls in +1. INSP published every report date through Christmas with a 1.4–2 day upload lag, so no holiday factor is applied; the lag affects upload time, not report-date counts.

**Deaths.** Expected deaths = ρ × expected cases 3 days earlier, with **ρ median 0.58** (sd 0.08, weekly random walk 0.05).

**Step revisions (old deaths):**
- Ituri +314 (logsd 0.25), weekly hazard 0.04/0.03/0.03/0.03 (**P by +4 ≈ 0.12**).
- NK reconciliation +220 (logsd 0.35), 0.025/week (P by +4 ≈ 0.10).
- A step is added on the Wednesday of the week it is adopted.

**Results** (`run_output_2026-12-30.txt`):

| Horizon | New cases: median [50%; 90%] | Cum cases: median [90%] | New deaths: median [50%; 90%] | Cum deaths: median [90%] |
|---|---|---|---|---|
| +1 (3 Jan) | 408 [365–456; 311–540] | 14,549 [14,452–14,681] | 238 [210–270; 176–450] | 7,377 [7,315–7,589] |
| +2 (10 Jan) | 406 [333–494; 250–651] | 14,959 [14,727–15,290] | 237 [197–285; 152–428] | 7,622 [7,492–7,925] |
| +3 (17 Jan) | 404 [300–543; 197–826] | 15,366 [14,942–16,082] | 237 [180–315; 121–501] | 7,878 [7,635–8,310] |
| +4 (24 Jan) | 403 [271–597; 154–1,042] | 15,774 [15,114–17,094] | 239 [164–352; 96–605] | 8,138 [7,753–8,819] |

The +1 median of 408 is about 7 × 57.6 plus small expected pulses. It sits below the reported 432 because the back-fill is not expected to repeat.

**How interval width changes across horizons:**
- **New cases:** the +1 90% interval runs from ×0.76 to ×1.32 of the median (level uncertainty, one week of growth, NB noise, pulses). At +4 it runs from ×0.38 to ×2.59, because the growth random walk compounds and the lognormal makes it right-skewed.
- **Cumulative:** relative widths grow more slowly, because each path sums its increments.
- **New deaths:** the +1 hi90 of 450 reflects the ~6% of paths where a death step lands in that week.

**Coherence checks:**
- **+1 cumulative = anchor + +1 new at every quantile:** 14,141 + 408 = 14,549 and 7,139 + 238 = 7,377 (the validator finds implied anchors of 14,141 / 7,139 at every quantile).
- **Death-to-case ratio:** median new deaths / new cases is 0.58–0.59; the median cumulative CFR goes from 50.7% to 51.4% by +4.

### 4.2 Turning points: `classify()` on the same 40,000 paths

**Current dynamics:**

| | Cases | Deaths |
|---|---|---|
| Weeks 47–52 (reported) | 454 → 480 → 474 → 438 → 431 → 432 | 239 → 250 → 302 → 251 → 244 → 260 |
| Latest log step (`G_NOW`) | +0.002 reported; −0.080 underlying (398) | +0.064 reported; −0.004 underlying (243) |
| Three-week mean step (wk 49→52) | −0.031 | −0.050 |
| Rt proxy, e^{2g} (serial interval ~2 weeks) | ≈1.00 reported / ≈0.85 underlying (last week); ≈0.94 over 3 weeks | ≈1.14 / ≈0.99; ≈0.90 over 3 weeks |

No external Rt: epiforecasts was last updated with data to 18 Dec (Rt 0.93), and INSP has no HZ Rt page.

**Current regime:** **plateau** for both metrics (fifteen weeks of 383–508 cases; deaths 221–302). Each metric is classified against its own **reported** week-52 base, 432 cases and 260 deaths, because the regimes are defined on the reported series. Those bases include the one-off back-fill, which is a reporting artefact that tilts +1 toward decline.

**Classification.** L = log(7-day count ending at horizon k / week-52 count).
- |L| ≤ 0.10 → `continued_trend` (the plateau persists).
- L > 0.10 → `reacceleration`; L < −0.10 → `peak_decline`.
- `plateau` = 0 by construction: the current regime is already a plateau, so up-then-down endpoints near zero count as continued.
- Probabilities are path shares rounded to 2 dp; `any` is the sum of the three change regimes.

| Metric | Horizon | Continued | Plateau | Peak decline | Reacceleration | Any change |
|---|---|---|---|---|---|---|
| Cases | +1 | 0.44 | 0 | 0.39 | 0.17 | 0.56 |
| Cases | +2 | 0.26 | 0 | 0.45 | 0.29 | 0.74 |
| Cases | +3 | 0.18 | 0 | 0.47 | 0.35 | 0.82 |
| Cases | +4 | 0.13 | 0 | 0.48 | 0.39 | 0.87 |
| Deaths | +1 | 0.35 | 0 | 0.48 | 0.17 | 0.65 |
| Deaths | +2 | 0.27 | 0 | 0.49 | 0.24 | 0.73 |
| Deaths | +3 | 0.19 | 0 | 0.49 | 0.32 | 0.81 |
| Deaths | +4 | 0.14 | 0 | 0.49 | 0.37 | 0.86 |

**Interpretation:**
- **Cases +1:** a decline needs fewer than 432·e^{−0.1} = 391 cases, which is lo20 (q0.40) of the +1 distribution, so P ≈ 0.39. The cause is the back-fill in the base: the expected underlying week is ~403.
- **Deaths +1:** a decline needs fewer than 235, between lo10 (233, q0.45) and the median (238), so P ≈ 0.48. The death base of 260 is lifted by the back-fill (+14) and by the 4 unstated Ituri deaths.
- **Beyond +2:** the growth random walk spreads the paths, with a decline tilt from the −1%/week drift and the inflated base.

### 4.3 Spillover: `spillover()`

**Model (unchanged):**
- Each neighbour has a Poisson weekly hazard set at the week-52 DRC incidence (432 cases).
- On each path the hazard is scaled by (DRC 7-day count / 432)^elasticity.
- Per-neighbour lognormal frailty plus a shared frailty (sd 0.6).
- Local transmission = an import followed by onward spread (`p_local_given_import`), with a lag.

**Rebasing:** the 12-23 hazards × (432/431)^e ≈ 1.00, adjusted for the news, then × `SPILL_CALIBRATION` 0.95. The shrink reflects ~24 weeks without a neighbour case at 380–640 DRC cases a week, with no suspect or case reported in any neighbour 23–30 Dec (BC7) and Kenya declared free on 23 Dec. Uganda's May–July importations (15 imported, 5 local) remain the precedent that keeps Uganda dominant.

| Neighbour | Weekly hazard 12-23 → 12-30 | Driver |
|---|---|---|
| Uganda | 0.039 → **0.038** | (0.039 + 0.001) × 0.95. Beni/Oicha rebound near the border, Oicha checkpoints abandoned, Nebbi concert, New Year travel; Mutwanga down |
| CAR | 0.012 → **0.012** | 0.012 × 0.95 + 0.001. Nord-Ubangi past 42 days, but the Kisangani river focus |
| Rwanda | 0.011 → **0.011** (held) | Kayna/Alimbongo back-fill shows past undetected transmission in southern Lubero |
| Rep. Congo | 0.007 → **0.009** | Tshopo reactivated; Kisanga island focus on the Congo river |
| South Sudan | 0.008 → **0.008** (held) | HU 4, but a Watsa case imported from Beni, HU vaccination stopped, "grave" risk statement |
| Burundi | 0.007 → **0.007** (held) | Southern Lubero; Sud-Kivu displacement toward Burundi |
| Tanzania / Zambia / Angola | 0.004 / 0.002 / 0.002 | Unchanged |

**Results (cumulative, imported / local):**

| | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| Uganda | 0.036 / 0.005 | 0.070 / 0.020 | 0.102 / 0.036 | 0.131 / 0.050 |
| CAR | 0.011 / 0.002 | 0.023 / 0.007 | 0.034 / 0.011 | 0.045 / 0.016 |
| Rwanda | 0.010 / 0.001 | 0.021 / 0.004 | 0.031 / 0.007 | 0.043 / 0.010 |
| Rep. Congo | 0.009 / 0.001 | 0.017 / 0.005 | 0.026 / 0.008 | 0.035 / 0.012 |
| South Sudan | 0.007 / 0.001 | 0.014 / 0.004 | 0.022 / 0.007 | 0.029 / 0.011 |
| Burundi | 0.007 / 0.001 | 0.014 / 0.003 | 0.021 / 0.006 | 0.028 / 0.008 |
| Tanzania | 0.004 / 0.000 | 0.007 / 0.002 | 0.011 / 0.003 | 0.016 / 0.004 |
| Zambia | 0.002 / 0.000 | 0.004 / 0.001 | 0.006 / 0.001 | 0.008 / 0.002 |
| Angola | 0.002 / 0.000 | 0.003 / 0.001 | 0.005 / 0.001 | 0.007 / 0.002 |
| **ANY_NEIGHBOUR** | **0.084 / 0.011** | **0.158 / 0.044** | **0.226 / 0.078** | **0.284 / 0.108** |

**ANY_NEIGHBOUR dependence:** neighbours are positively dependent, through the shared DRC trajectory and a common frailty (regional detection and undetected spread). ANY is the share of paths with at least one event, clipped to [max pᵢ, min(1, Σpᵢ)]. At +4, imported: 0.131 ≤ 0.284 ≤ Σ 0.342.

**Drivers not assessed:**
- Informal crossing volumes over New Year.
- Where the Kisanga island contacts and river traders are going.
- Neighbours' alert line lists.
- Whether exit screening works at the abandoned checkpoints.

### 4.4 Underreporting: `reporting_rate_draws()`

Signals are pooled by precision on the logit scale, plus a structural sd (cases 0.30, deaths 0.35), into ONE logit-normal reporting-rate distribution per metric. `underreporting_rate` = 1 − rate and `underreporting_factor` = 1/rate are computed from the rounded rate quantiles in reversed order, so the bounds swap sides.

**Case signals:**

| Signal | Rate | Logit sd | Basis |
|---|---|---|---|
| CFR consistency | 0.41 | 0.45 | 0.65 × 0.32 / 0.505 |
| Surveillance process | 0.27 → **0.26** | 0.55 | Follow-up 71–81% (NK 65%, Mutwanga 30%); Kisanga undetected for ~1 month; Oicha surveillance strike; back-fill from dormant HZ; 27 HZ silent with 8 next to active HZ |
| Official statement | 0.32 | 0.65 | "About a third"; Africa CDC "30–40% detected" |
| Model posterior | 0.48 | 0.65 | epiforecasts 34–68% confirmed (data to 18 Dec, not updated) |
| Post-mortem share | 0.36 | 0.60 | Community deaths / stated new cases 36.7% (week 52) |

**Death signals:**
- Swab coverage **0.54**, kept: 60% of deaths in the community; Beni 701 of 1,166; safe burials 41% on 26 Dec; Kisanga deaths unswabbed.
- Model posterior 0.85.
- CFR consistency 0.64.

**Results:**
- **Cases:** reporting rate median **0.363** (90%: 0.231–0.521); underreporting rate 0.637 (0.479–0.769); factor 2.75 (1.92–4.33).
- **Deaths:** reporting rate median **0.647** (90%: 0.459–0.796); underreporting rate 0.353 (0.204–0.541); factor 1.55 (1.26–2.18).

**Implied true burden:** 14,141 / 0.363 ≈ 39,000 cases and 7,139 / 0.647 ≈ 11,000 deaths (true CFR ≈ 28%).
**Not assessed:** seroprevalence; a national count of suspects never tested; excess mortality; the size of the Kisanga cluster.

### 4.5 Late reporting: `late_reporting_draws()`

**Cohort:** onsets / deaths of 21–27 Dec that are eventually reported, weighted within the week at −0.015/week.

**Delay model:** a gamma body plus a long-tail mixture.
- **Cases:** body mean 9.2 → **9.5 d** (logsd 0.20), cv 0.65. The increase reflects Christmas (lab lines 629 → 448, NK contacts missing on 25 Dec, 98 suspects carried over), New Year in +1 and the Oicha surveillance strike. Tail weight Beta(2,18), tail mean 24 d, kept: the Kayna/Alimbongo harmonisation shows a real tail.
- **Deaths:** body mean 3.7 d, cv 0.90, tail Beta(2,22), tail mean 18 d, all kept.

| Metric | unreported_this_week median (90%) | late +1 / +2 / +3 / +4 | still unreported +1 / +2 / +3 / +4 |
|---|---|---|---|
| Cases | 0.848 (0.758–0.909) | 0.444 / 0.248 / 0.089 / 0.032 | 0.404 / 0.156 / 0.066 / 0.032 |
| Deaths | 0.499 (0.373–0.624) | 0.394 / 0.064 / 0.018 / 0.008 | 0.105 / 0.037 / 0.019 / 0.010 |

**Identities:**
- u0 = Σ late + still₊₄ on every scenario (max error 5e-16).
- Taking quantiles across scenarios leaves median residuals of +0.003 (cases) and +0.005 (deaths).
- still_unreported is non-increasing in k and ≤ u0 at every quantile (validator).

**Not assessed:** an onset-date curve with denominators; provincial lab queues; New-Year lab staffing.

---

## 5. Cross-deliverable reconciliation

1. **Numbers ↔ turning points.** Regime shares come from the same 40,000 paths (each path's 7-day count), and the +1 window equals the +1 `new` window (a 7-day bridge).
   - **Cases +1:** a decline needs fewer than 391 cases, which is lo20 (q0.40), giving ≈0.39 ✓ (0.39). A reacceleration needs more than 477, between hi60 (470, q0.80) and hi70 (485, q0.85), giving ≈0.17 ✓ (0.17).
   - **Deaths +1:** a decline needs fewer than 235, between q0.45 (233) and the median (238), giving ≈0.48 ✓ (0.48). A reacceleration needs more than 287, between hi60 (280, q0.80) and hi70 (293, q0.85), giving ≈0.17 ✓ (0.17).
2. **Numbers ↔ underreporting.** **Stable ascertainment is assumed** over the window.
   - The Oicha strike and the Christmas testing dip are treated as delay (late reporting, a longer body), not as a trend in ascertainment.
   - Reported deaths / cases ≈ true CFR × (death reporting rate / case reporting rate) = 0.32 × 0.647 / 0.363 ≈ 0.57, which matches ρ = 0.58 (the simulated ratio is 0.58–0.59).
3. **Late reporting ↔ underreporting.** The share of the cohort's true cases reported by +k is reporting_rate × (1 − still₊ₖ):
   - **Cases:** 0.363 × (1 − 0.404, 0.156, 0.066, 0.032) = **0.216, 0.306, 0.339, 0.351**, approaching 0.363.
   - **Deaths:** 0.647 × (…) = **0.579, 0.623, 0.635, 0.640**, approaching 0.647.
   - This is plausible: ~22% of true week-52 cases confirmed within a week and ~64% never, consistent with follow-up of 65–80% of listed contacts (most new cases are not on the lists) and with 60% of deaths occurring in the community.
4. **Late reporting ↔ Numbers.**
   - Numbers are counted by report date, and ~44% of the week-52 cohort arrives in the +1 week. That happens every week, so it is already in the level.
   - The low stated week (398) is read partly as Christmas delay. This is why the level keeps 0.2 weight on week 51 and why the case delay body rose to 9.5 d; the expected catch-up is modest (+1 median 408, above the stated 398).
   - Harmonisation back-fills like Kayna/Alimbongo are the very long tail. They enter Numbers as pulses (P_BACKLOG 0.16) and are excluded from the level.
5. **Spillover ↔ the rest.** The same anchor (27 Dec) and the same hotspot read are used:
   - NK Beni/Oicha rebound near the Uganda border → Uganda kept high.
   - Southern Lubero back-fill → Rwanda and Burundi held.
   - Ituri down (Aru/Mahagi quiet) → no increase for Uganda north or South Sudan.
   - Haut-Uélé importation from Beni → South Sudan held.
   - Tshopo/Kisanga reactivation → Rep. Congo up, CAR held.
   - Hazards scale path by path with the simulated DRC 7-day count, so the reacceleration paths (0.39 at +4) raise all neighbours and the decline paths lower them. Death steps do not enter spillover, because they are reporting only.

---

## 6. Self-check (`validate_output_2026-12-30.txt`)

**ALL CHECKS PASSED.**
- Headers match exactly; rows 16 / 40 / 80 / 6 / 18.
- **Numbers:** ordered non-negative integers; +1 cumulative = anchor + new at every quantile (implied anchors 14,141 / 7,139); cumulative ≥ anchor and non-decreasing.
- **Turning points:** continued + any = 1; any = plateau + peak_decline + reacceleration; derived from the Numbers paths.
- **Spillover:** non-decreasing; local ≤ imported; ANY within its bounds.
- **Underreporting:** exact transforms with swapped bounds.
- **Late reporting:** scenario identities hold; still_unreported non-increasing and ≤ u0.
- **Shared frame:** forecast_date 2026-12-30, anchor 2026-12-27, days_from_anchor 7/14/21/28 and horizon dates 3, 10, 17 and 24 Jan are identical across the CSVs.
- `scripts/validate_forecasts.py` still passes for the legacy runs (9 runs, 0 warnings).

---

## 7. Summary

DRC's reported Bundibugyo outbreak reached 14,141 confirmed cases and 7,139 confirmed deaths on 27 Dec (INSP N-0227). Week 52 added 432 cases and 260 deaths, but 33 cases and ~14 deaths of that were a back-fill of two dormant southern-Lubero zones, so the underlying stated week (398 / 243) was the lowest since week 45. Behind it, Ituri fell 24% while Nord-Kivu stayed flat, with Beni and Oicha rebounding amid new responder strikes, a vaccine stock-out and a newly confirmed, previously undetected focus on Kisanga island near Kisangani. Last week's forecast scored at the 0.57 / 0.62 quantiles. This run puts the level on the underlying ~400 cases a week with a −1%/week drift and raises the death ratio to 0.58. Forecast: median 408 new cases (90%: 311–540) and 238 deaths for the week to 3 Jan, and about 15,800 cumulative cases (15,114–17,094) and 8,100 deaths by 24 Jan. Decline (0.48) slightly outweighs reacceleration (0.39) for cases by +4. Spillover risk is essentially unchanged (ANY_NEIGHBOUR imported 0.28 by +4, Uganda 0.13, Republic of the Congo up to 0.035). About 36% of cases and 65% of deaths are ever confirmed, and 85% of week-52 onsets were still unreported at the anchor, mostly arriving within two weeks. All five deliverables come from one parameter file and one simulation, and the reconciliations in §5 hold.
