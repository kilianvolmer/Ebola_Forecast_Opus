# BDBV DRC forecast: forecast_date 2026-11-04 (all five deliverables)

## Run frame

**Information cutoff:** 2026-11-04.

**Anchor:** **2026-11-01** (Sunday, end of epi week 44): **10,532 confirmed cases and 5,126 confirmed deaths**.
- Source: INSP SitRep N-0171, read directly from the PDF (uploaded 2026-11-03 09:41 UTC).
- ECDC (3 Nov) and US CDC (3 Nov) give identical figures.
- N-0172 (2 Nov) returned 404 on insp.cd at the cutoff.
- The deaths anchor uses INSP's continuing series. It excludes the +314 Ituri "harmonisation" deaths, which INSP published on 30 Oct and withdrew on 31 Oct (§2).

**Horizon dates** follow the usual Sunday grid.

| Horizon | Date | Days from anchor |
|---|---|---|
| +1 | 2026-11-08 | 7 |
| +2 | 2026-11-15 | 14 |
| +3 | 2026-11-22 | 21 |
| +4 | 2026-11-29 | 28 |

**Late-reporting cohort:** `current_week_ending` is 2026-11-01.
- The cohort is onsets or deaths from 26 Oct to 1 Nov.
- The horizon weeks end on 8, 15, 22 and 29 Nov.

**Country:** `DRC`.

**Neighbour set:** 9 countries, unchanged, plus `ANY_NEIGHBOUR`.
- Uganda, South Sudan, Central African Republic (CAR), Rwanda, Republic of the Congo, Burundi, Tanzania, Zambia and Angola.
- Kenya and Nigeria are not in the set. They are used only as evidence on the export corridor.

**Output files:**

| Deliverable | File | Rows |
|---|---|---|
| Numbers | `forecasts/all/numbers/2026-11-04_full.csv` | 16 |
| Turning points | `forecasts/all/turning_points/2026-11-04_full.csv` | 40 |
| Spillover | `forecasts/all/spread/2026-11-04_full.csv` | 80 |
| Underreporting | `forecasts/all/underreporting/2026-11-04_full.csv` | 6 |
| Late reporting | `forecasts/all/future_underreporting/2026-11-04_full.csv` | 18 |

**Code** is in `reasoning/code/`:
- `forecast_model.py` is the model. One addition this run: an optional `STEP_REVISIONS` term (§4.1). Earlier runs do not define it, so their output is unchanged.
- `params_2026_11_04.py` holds every judgment call as a named, commented constant.
- `validate.py` is the self-check.
- `run_output_2026-11-04.txt` and `validate_output_2026-11-04.txt` are the captured outputs.

Reproduce with:
```sh
python3 reasoning/code/forecast_model.py 2026-11-04 && python3 reasoning/code/validate.py 2026-11-04
```
The run needs numpy and scipy. The seed is fixed at 20261104, so the run is deterministic.

**Data** is in `reasoning/data/`:
- `insp_daily.csv` and `insp_provinces.csv` now run to 1 Nov (N-0165 to N-0171 added).
- `insp_notes.md` has a new section for N-0165 to N-0171.
- `secondary_evidence.md` has a new section, "Update collected 2026-11-04 (published 28 Oct–4 Nov)", with items X0 to X13.

Data collection was done by two research subagents (INSP PDFs, and the web). Their transcripts are in `transcripts/`.

---

## 1. Sources (URL, publication date, data date)

### Primary series: INSP DRC daily SitReps "MVE BDBV"

Upload times come from `https://insp.cd/wp-json/wp/v2/media` (`date_gmt`). Each PDF's own publication date is the report date + 1.

| Data date | SitRep | URL | Uploaded (UTC) |
|---|---|---|---|
| ≤25 Oct | ≤N-0164 | see `reasoning/2026-10-28_all-forecast-full.md` §1 | |
| 26 Oct | N-0165 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_165_26_10_2026.pdf | 2026-10-28 07:09 |
| 27 Oct | N-0166 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_166_27_10_2026_VF.pdf | 2026-10-28 21:06 |
| 28 Oct | N-0167 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_167_28_10_2026_VF.pdf | 2026-10-30 07:01 |
| 29 Oct | N-0168 | https://insp.cd/wp-content/uploads/2026/10/final_draft_SitRep_MVEBDB_168_29_10_2026.pdf | 2026-10-30 19:19 |
| 30 Oct | N-0169 | https://insp.cd/wp-content/uploads/2026/10/final_draft_SitRep_MVE_RDC_N_169_30-10-2026.pdf | 2026-10-31 23:27 |
| 31 Oct | N-0170 | https://insp.cd/wp-content/uploads/2026/11/final_draft_SitRep_MVE_RDC_N_170_31-10-2026.pdf | 2026-11-02 05:19 |
| 1 Nov | N-0171 | https://insp.cd/wp-content/uploads/2026/11/SitRep_MVE_RDC_N_171_01-11-2026_1.pdf | 2026-11-03 09:41 |

**Also used:** the INSP/CNC weekly profile SE42 (`Repartition_hebdomadaire_des_cas_deces_letalite_SE42_2026.pdf`, uploaded 2026-10-30). It gives EpiEstim Rt by health zone (HZ) for the 21 days to 18 Oct.

### Secondary sources (details and quotes in `secondary_evidence.md`, update of 2026-11-04)

| Item | Source | URL | Published | Used for |
|---|---|---|---|---|
| X2 | US CDC situation summary | https://www.cdc.gov/ebola/situation-summary/index.html | 3 Nov | Anchor cross-check: 10,532 / 5,126 as of 1 Nov |
| X2 | US CDC CFA scenario assessment | https://www.cdc.gov/cfa-qualitative-assessments/php/data-research/eboladrc2026-scenarioassessment.html | 2 Nov | Scenario C most likely ("rate of new cases continuing to increase"); notes growth "may have stabilized based on reported cases"; Africa CDC "30–40% of cases detected" |
| X2 | US CDC attestation order | https://www.cdc.gov/port-health/legal-authorities/attestation-order.html | ~3 Nov | Travel measure (corridor context) |
| X3 | ECDC event update | https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-11-03 | 3 Nov | 10,532 / 5,126; "314 deaths … not reflected in the 1 and 2 November reports"; "likely larger than is currently being reported" |
| X3 | ECDC event update / live page | https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-10-28 ; https://www.ecdc.europa.eu/en/ebola-outbreak-democratic-republic-congo-and-uganda | 28 Oct; 30 Oct | Cross-checks 10,141 / 4,928 (26 Oct) and 10,274 / 4,992 (28 Oct) |
| X3 | UKHSA outbreaks under monitoring, week 43 | https://www.gov.uk/government/publications/outbreaks-under-monitoring-in-2026/outbreaks-under-monitoring-week-43-week-ending-25-october-2026 | 29 Oct | Cross-check 10,060 / 4,887 (25 Oct) |
| X4 | AP (via ABC / NBC) | https://abcnews.com/Health/wireStory/congos-ebola-deaths-top-5000-fear-continent-wide-137730518 | 31 Oct | ~80% of cases from outside monitored contacts; WHO: ~1/3 of deaths outside CTE before testing |
| X5 | Africa CDC (Premium Times; Daily Sabah / AFP; Al Jazeera) | https://www.premiumtimesng.com/health/health-news/921422-ebola-africa-cdc-warns-continent-not-winning-as-cases-surpass-10000.html (29 Oct); https://www.dailysabah.com/world/africa/africa-battles-ebola-surge-as-ministers-reject-border-closures (30 Oct); https://www.dailysabah.com/world/africa/africa-cdc-revises-latest-ebola-outbreak-toll-to-over-5300 (3 Nov); https://www.aljazeera.com/news/2026/11/3/ebola-outbreak-kills-more-than-5300-people-in-dr-con… (3 Nov) | 29 Oct–3 Nov | "We are not winning"; no border closures; **Africa CDC already reports 5,372 deaths** (harmonised series); fewer than a quarter of new cases are known contacts |
| X6 | Radio Okapi: Beni treatment centres (CTE) saturated | https://www.radiookapi.net/2026/11/03/actualite/sante/les-centres-de-traitement-debola-satures-des-eleves-parmi-les-malades | 3 Nov | Capacity (~80 patients in ~60 beds) |
| X6 | Radio Moto: Oicha flare | https://www.radiomoto.net/2026/11/03/nord-kivu-flambee-des-cas-debola-a-oicha/ | 3 Nov | Oicha local count 107 vs INSP 93; response team attacked |
| X6 | Radio Okapi: Bunia community deaths | https://www.radiookapi.net/2026/10/29/actualite/sante/crainte-dune-resurgence-debola-apres-26-deces-signales-en-trois-semaines | 29 Oct | 26 untested deaths reported (underreporting) |
| X6 | Radio Okapi: Presidential Task Force | https://www.radiookapi.net/2026/10/30/actualite/sante/ebola-en-rdc-plus-de-2-300-nouveaux-cas-confirmes-en-trois-semaines-dans | 30 Oct | >2,300 confirmed in three weeks (consistent with INSP) |
| X6 | actualite.cd: Bafwasende CTE burned; intra-action review; funding | https://actualite.cd/2026/10/31/tshopo-le-cte-de-bafwasende-incendie-avant-son-inauguration (31 Oct); https://actualite.cd/2026/11/02/ebola-en-rdc-la-riposte-evaluee-de-nouvelles-decisions-prises-revue-intra-action (2 Nov); https://actualite.cd/2026/10/31/rdc-ebola-impayes-personnel-fictif-et-fonds-peu-tracables-les-donnees-dune-riposte (31 Oct) | 31 Oct–2 Nov | Insecurity, pay arrears behind the strikes |
| X7 | Kenya (Xinhua; Eastleigh Voice) | https://english.news.cn/africa/20261104/5a29b63d60394aa7a8b4695693a1eb83/c.html (4 Nov); https://eastleighvoice.co.ke/news/419275/52-ebola-contacts-remain-under-observation-as-46-complete-monitoring-period-duale-says | ~3–4 Nov | Still 9 cases / 2 deaths; last case 19–20 Oct |
| X8 | Nigeria (Al Jazeera; allAfrica/RFI; Channels TV) | https://aljazeera.com/news/2026/10/31/health-authorities-probe-two-suspected-ebola-cases-in-northeast-nigeria (31 Oct); https://allafrica.com/stories/202611030061.html (2 Nov); https://www.channelstv.com/2026/11/02/… (2 Nov) | 31 Oct–2 Nov | No secondary case; 62 contacts monitored to 13 Nov |
| X9 | Uganda (The Independent UG) | https://www.independent.co.ug/ugandas-ebola-puzzle-crosses-borders/ | 27 Oct | Kampala exposure unresolved; no Ugandan case reported through 4 Nov |
| X10 | CAR border screening (AFP via Boursorama) | https://www.boursorama.com/actualite-economique/actualites/ebola-la-centrafrique-renforce-les-controles-a-sa-frontiere-avec-la-rdc-36a9723ed8a38f234d1346af236585ed | 29 Oct | CAR preparedness |
| X11 | epiforecasts BVDOutbreakSize | https://epiforecasts.io/BVDOutbreakSize/stable/ | page says last updated 1 Oct (data to 27 Sep) | Model reporting fraction (stale) |

**Not found or not accessible by the cutoff** (X1, X13):
- INSP N-0172 (2 Nov).
- WHO AFRO SitRep 24 (the latest is SitRep 23, with data to 19 Oct). There is no new WHO outbreak notice (DON) on this outbreak. DON623 is about a different virus.
- ECDC weekly threats reports (CDTR) for weeks 43 and 44 (404 / 429).
- UKHSA week 44.
- Any confirmation that the announced Beni–Butembo–Lubero health-worker strike started.
- Any news from Rwanda, Burundi, Tanzania, the Republic of the Congo, Zambia, Angola or South Sudan beyond general preparedness.

### Where sources disagree

**National case counts.** INSP, ECDC, US CDC, UKHSA and AP agree to the digit on every matching date. INSP is used.

**Deaths: the Ituri harmonisation.**
- INSP N-0169 (30 Oct) reported 5,372 deaths, including a +314 Ituri reconciliation. N-0170 and N-0171 reverted to the continuing series (5,103, then 5,126).
- ECDC follows INSP (5,126). Africa CDC (AFP, 3 Nov) uses 5,372.
- Because INSP is the scored series, the anchor is **5,126**. The chance that INSP re-adopts the harmonised series is modelled explicitly (§4.1).

**Africa CDC's 10,444 cases** matches no INSP date (INSP had 10,414 on 30 Oct and 10,467 on 31 Oct). It is not used.

**Local versus INSP counts.** Oicha's local count is 107 against INSP's 93. A Reporter.cd snippet (unverified) gives Bafwasende 19 cases / 9 deaths against INSP's 18 / 3. These are read as evidence of delay and backlog risk, not as replacements for INSP.

---

## 2. Collected data and anchor

All figures are confirmed only and come from INSP (daily table in `insp_notes.md`).

| Date | Cum cases | Cum deaths | New cases (net) | New deaths (community/CTE) | Positivity | Contacts % |
|---|---|---|---|---|---|---|
| 26 Oct | 10,141 | 4,928 | 81 | 41 (28/13) | 21.1% | 84.5 |
| 27 Oct | 10,193 | 4,960 | 52 | 32 (20/12) | 11.0% | 85.4 |
| 28 Oct | 10,274 | 4,992 | 81 (78 stated + 3 Yakoma) | 32 (18/14) | 16.0% | 87.2 |
| 29 Oct | 10,351 | 5,026 | 77 | 34 (20/14) | 17.9% | 84.5 |
| 30 Oct | 10,414 | 5,372* (5,058 continuing) | 63 | 32 (23/9) | 14.4% | 85.8 |
| 31 Oct | 10,467 | 5,103 | 53 | 45 (26/19) | 12.6% | 86.6 |
| **1 Nov** | **10,532** | **5,126** | 65 | 23 (20/3) | 14.0% | 84.0 (Ituri copied) |

\* Harmonised: +314 Ituri deaths. N-0170 reverted to the continuing series without explanation.

**Checks.**
- On every day, the change in the cumulative equals the stated 24 h count, and provinces sum to the totals, with two exceptions:
  - **28 Oct:** +3 Nord-Ubangi cases were added silently through a new health zone, Yakoma (now 67 of 178 zones).
  - **30 Oct:** the harmonised death series, withdrawn the next day.
- Week 44 is therefore **472 net cases** (469 stated) and **239 deaths** (155 community, 84 CTE).

**Weekly series (INSP):**

| Epi week | 39 | 40 | 41 | 42 | 43 | 44 |
|---|---|---|---|---|---|---|
| Cases | 383 | 487 | 463 | 486 | 508 | **472** |
| Deaths | 192 | 224 | 233 | 221 | 285 | **239** |
| Log step, cases | −0.22 | +0.24 | −0.05 | +0.048 | +0.044 | **−0.074** |
| Log step, deaths | −0.15 | +0.15 | +0.04 | −0.053 | +0.254 | **−0.176** |

**Within week 44:**
- Cases ran 81, 52, 81, 77 (72 a day), then 63, 53, 65 (60 a day).
- Samples fell 12.5% (3,099 against 3,542). Positivity was 15.1% against 14.6%.
- Community deaths were 33.0% of new cases (35.5% in week 43).

**Provinces, week 44 against week 43 (cases / deaths):**
- Ituri 220/122 against 251/153 (−12%).
- Nord-Kivu (NK) 209/102 against 225/117 (−7%).
- Haut-Uélé 31/15 against 21/13 (+48%).
- Tshopo 9/0 against 10/2. Its three zero days came on 6–9 samples a day while the Bafwasende response was suspended.
- Nord-Ubangi +3 (Yakoma).

**Health zones:**
- Beni +99 (flat), Bunia +63 (up from 54).
- Mandima +58 (down from 96), Mambasa +22 (up from 9).
- Mutwanga +22 (11 on 1 Nov alone), Oicha +19, Rwampara +19, Katwa +17, Mabalako +16 (down from 25), Butembo +12 (down from 20).
- SE42 EpiEstim Rt: about 0.93–1.02 in Beni, Bunia, Mandima and Katwa. Above 1 in Bafwasende, Aru, Mutwanga, Mambasa, Oicha and Vuhovi.

**Reporting artefacts in week 44.** These depress reported counts without signalling lower transmission:
- **Strikes:** Tshopo (from 27 Oct); Bas-Uélé (province-wide nurses' strike from 29 Oct, no safe burials); the Kasenyi and Tchomia CTEs in Ituri; the Magambe point of control in Haut-Uélé.
- **Insecurity:** the Bafwasende response has been suspended since 24 Oct, and its CTE was burned on 30–31 Oct.
- **Nord-Kivu data gaps:** NK care-data completeness was 71–79%, with Beni, Butembo and Musienene missing on 1 Nov. NK alerts fell to about 1,100–1,200 a day (from about 1,900–2,100).
- **Copied data:** the Ituri contact figures for 1 Nov are copied from 30 Oct.

The Beni–Butembo–Lubero strike announced for about 29 Oct is **not** mentioned in the SitReps, and no press report confirms it.

**Anchor:** 10,532 cases and 5,126 deaths on 1 Nov; cumulative case fatality ratio (CFR) 48.7%.

---

## 3. Previous forecasts against observed

All horizons that ended on 1 Nov, with observed values of 472 / 10,532 cases and 239 / 5,126 deaths. Positions are interpolated within the quantile grid.

| Run (horizon) | New cases: median [90%] → position | New deaths: median [90%] → position | Cumulative cases / deaths position |
|---|---|---|---|
| 10-28 (+1) | 522 [401–684] → **0.26** | 261 [196–344] → **0.30** | 0.26 / 0.30 |
| 10-21 (+2) | 481 [301–771] → 0.47 | 225 [147–341] → 0.59 | 0.53 / 0.80 |
| 10-14 (+3) | 454 [226–905] → 0.54 | 222 [118–417] → 0.58 | 0.61 / 0.68 |
| 10-07 (+4) | 527 [203–1,397] → 0.42 | 247 [100–610] → 0.47 | 0.43 / 0.53 |

**Turning points (10-28, +1).**
- Cases: L = log(472/508) = −0.074, inside ±0.10, so **continued plateau**. That regime was given 0.46, the modal one.
- Deaths: L = log(239/285) = −0.176, so **peak_decline**. That regime was given 0.47, the modal one.

**Spillover (10-28, +1):** ANY_NEIGHBOUR imported was 0.111. No neighbour had a case, consistent with the forecast.

**Diagnosis.**
- Everything landed inside the 50% intervals, so the interval widths look right.
- The 1-week case forecast was too high. The +0.03 growth tilt and the 0.7 weight on a strong week 43 lifted the median to 522. Longer horizons, which carried no tilt, did better (0.42–0.54).
- Deaths were also on the high side at +1 (ρ = 0.51 against an observed same-week ratio of 0.506; the level was too high).

**Changes made in response:**
- `R0_MEAN` +0.03 → **−0.02**.
- `LEVEL_W_LAST` 0.7 → 0.8 (on a week lower than the previous one).
- `RHO_MEDIAN` 0.510 → **0.495**.
- The Sunday factor 1.05 → 1.02 (1 Nov was not high).
- `P_BACKLOG` 0.10 → 0.12 (more strikes).
- **New:** the step-revision term for the withdrawn Ituri death harmonisation.

---

## 4. Methods

The model is `reasoning/code/forecast_model.py`; the parameters are in `params_2026_11_04.py`.

### 4.1 Numbers: `simulate_numbers()`

The model draws 40,000 paths of daily reported confirmed counts, 2 Nov to 29 Nov.

**Level.**
- `LEVEL_MEDIAN` = (0.8 × 472 + 0.2 × 508) / 7 × e^{0.5×(−0.02)} = **67.8 cases a day** (about 475 a week), with a lognormal sd of 0.07.
- The weight on week 44 is high, but it does not use the 60-a-day of the last three days. Part of that dip reflects the reporting gaps listed in §2 (strikes, Bafwasende, NK data completeness).

**Growth.** r₀ ~ N(**−0.02**, 0.17); weekly r ← 0.80 r + N(0, 0.12).
- **Down:**
  - Nationally −7%, Ituri −12%; Mandima fell sharply, and Ituri's 19 cases on 1 Nov were its lowest day.
  - NK −7% (Mabalako and Butembo down).
  - The Elikya CTE in Bunia closed for lack of patients.
  - EpiEstim Rt is about 1 in the big zones.
- **Up:**
  - Mutwanga, Mambasa, Oicha and Haut-Uélé are rising, and Yakoma is a new zone.
  - Beni's CTEs are over capacity.
  - CDC rates scenario C most likely, and Africa CDC says "we are not winning".
- **Net:** a small downward tilt, a factor of 0.98 a week.

**Day of week, noise and backlog.**
- Sunday factor 1.02.
- Negative-binomial dispersion k = 18 for cases and 12 for deaths, kept conservative: week 44's daily sd would support less dispersion.
- Backlog pulses occur with probability **0.12** a week. A pulse adds up to 30% of a week's cases; on half of the pulses, deaths are added at 40% of the pulse size.

**Deaths.** Expected deaths = ρ × expected cases 3 days earlier, with **ρ median 0.495**, sd 0.08, and a random walk of 0.05 a week.
- Same-week ratios for weeks 37–44: 0.497, 0.467, 0.501, 0.460, 0.503, 0.455, 0.561, 0.506 (mean 0.494).

**New: a step revision for the Ituri death harmonisation (`STEP_REVISIONS`).**
- INSP published +314 Ituri deaths on 30 Oct and withdrew them without comment. ECDC flags the 314 as outstanding, and Africa CDC already reports 5,372.
- On each path, INSP may re-adopt the series in horizon week w with hazard `ITURI_HARMONISATION_P_WEEK` = 0.15, 0.10, 0.08, 0.06. That gives P(adopted by +1) = 0.15, by +2 = 0.24, by +3 = 0.30, and by +4 = **0.34**.
- When adopted, the step is 314 × lognormal(sd 0.10) deaths, added on the Wednesday of that week, and it enters both new and cumulative deaths.
- **Judgment:**
  - The reconciliation was real work: 97% of zones were reconciled, and 5,372 was published.
  - Its withdrawal suggests validation is still pending. Africa CDC's adoption shows it is in circulation.
  - So re-adoption within a month is plausible but less likely than not. The higher hazard in the first week reflects that an unresolved fix is most likely to be pushed soon.

**Results** (from `run_output_2026-11-04.txt`):

| Horizon | New cases: median [50%; 90%] | Cumulative cases: median [90%] | New deaths: median [50%; 90%] | Cumulative deaths: median [90%] |
|---|---|---|---|---|
| +1 (8 Nov) | 475 [426–530; 363–625] | 11,007 [10,895–11,157] | 244 [214–287; 178–573] | 5,370 [5,304–5,699] |
| +2 (15 Nov) | 468 [384–570; 289–756] | 11,479 [11,212–11,870] | 238 [198–291; 152–532] | 5,628 [5,483–5,986] |
| +3 (22 Nov) | 462 [344–622; 224–947] | 11,946 [11,457–12,783] | 234 [178–317; 120–531] | 5,911 [5,629–6,346] |
| +4 (29 Nov) | 457 [310–680; 174–1,210] | 12,406 [11,651–13,954] | 231 [159–343; 93–595] | 6,168 [5,749–6,838] |

**How the intervals widen with horizon.**
- **New cases:** the 90% interval is ×0.76–×1.32 of the median at +1, driven by level uncertainty, one week of growth uncertainty, NB noise and backlog. It widens to ×0.38–×2.65 at +4, because the growth random walk compounds and the lognormal skews it right.
- **Cumulative:** intervals widen more slowly in relative terms, because they sum the increments along each path.
- **New deaths:** the +1 upper tail is heavy, with hi70 = 428, hi80 = 528 and hi90 = 573. This is the 15% of paths on which the harmonisation step lands that week; below the 0.80 quantile the death forecast is the ordinary ρ × cases one. At +2 to +4 the step is spread over the weeks (hazards 0.10, 0.08, 0.06), so it thickens the upper tail of each week less.
- **Cumulative deaths:** the step is permanent, so it lifts the upper quantiles of cumulative deaths at every later horizon (+4: hi90 6,838 against a no-step value of about 6,500).

**`+1` cumulative = anchor + `+1` new at every quantile.** For example, the medians are 10,532 + 475 = 11,007 and 5,126 + 244 = 5,370, and the deaths hi90 is 5,126 + 573 = 5,699. For +2 to +4 the cumulative quantiles come from the path sums, not from adding quantiles.

**Consistency.** The median ratio of new deaths to new cases is 0.51 (the step lifts it slightly). The median cumulative CFR goes from 48.8% at +1 to 49.3% at +4, against 48.7% observed.

### 4.2 Turning points: `classify()` on the same 40,000 paths

**Current dynamics.**

| | Cases | Deaths |
|---|---|---|
| Weeks 39–44 | 383 → 487 → 463 → 486 → 508 → 472 | 192 → 224 → 233 → 221 → 285 → 239 |
| Latest log step (`G_NOW`) | −0.074 (×0.93/week; halving ~9 weeks if sustained) | −0.176 (×0.84; reversal of the week-43 spike) |
| Six-week mean | 467 | 232 |
| Rt proxy (serial interval ~2 weeks, Rt ≈ e^{2g}) | ≈0.86 for the last week alone; ≈1.0 over six weeks | ≈0.70 for the last week; ≈1.05 over six weeks |

**Current regime** (`CURRENT_REGIME`): **plateau** for both metrics.
- Cases have stayed at 383–508 for seven weeks; the latest step (−0.07) is inside ±0.10.
- Deaths returned to the 192–239 band after the week-43 excursion.
- The regime is set from each metric's own series, against its own week-44 base: **472 cases and 239 deaths**.

**Classification.** At horizon k, L = log(7-day count ending at horizon k / week-44 count).
- |L| ≤ 0.10 → `continued_trend`, meaning the plateau persists.
- L > 0.10 → `reacceleration`; L < −0.10 → `peak_decline`.
- `plateau` = 0 by construction, because the current regime is already a plateau.
- Each probability is the share of paths in that regime. The three change components are rounded, `any_substantial_change` is their sum, and `continued_trend` = 1 − any.

| Metric | Horizon | Continued | Plateau | Peak decline | Reacceleration | Any change |
|---|---|---|---|---|---|---|
| Cases | +1 | 0.46 | 0 | 0.26 | 0.28 | 0.54 |
| Cases | +2 | 0.26 | 0 | 0.38 | 0.36 | 0.74 |
| Cases | +3 | 0.18 | 0 | 0.43 | 0.39 | 0.82 |
| Cases | +4 | 0.14 | 0 | 0.45 | 0.41 | 0.86 |
| Deaths | +1 | 0.38 | 0 | 0.27 | 0.35 | 0.62 |
| Deaths | +2 | 0.27 | 0 | 0.37 | 0.36 | 0.73 |
| Deaths | +3 | 0.19 | 0 | 0.42 | 0.39 | 0.81 |
| Deaths | +4 | 0.14 | 0 | 0.45 | 0.41 | 0.86 |

**Interpretation.**
- **Cases:** the level (about 475 a week) sits on the base (472). The tilt is slightly negative, so decline and reacceleration are almost balanced. Decline gains slowly with horizon.
- **Deaths at +1:** reacceleration (0.35) includes the ~0.15 of paths where the +314 harmonisation lands in the week to 8 Nov. On the reported series that week then exceeds 264 (= 239·e^{0.1}), which is correctly a reporting-driven "reacceleration".
  - Without the step, reacceleration would be about 0.23 and continued about 0.45.
  - The regimes are defined on the reported series, so the artefact is kept.

### 4.3 Spillover: `spillover()`

**Model (unchanged).**
- Each neighbour has a Poisson weekly hazard set at the week-44 DRC incidence (472 a week). On each path it is scaled by (DRC 7-day count / 472)^elasticity.
- A country frailty and a shared frailty (sd 0.6) are applied on top.
- Local transmission needs an import plus onward spread (`p_local_given_import`), with a lag.
- One-off exposures enter as named events.

**Calibration.** About 16 weeks with no confirmed case in any of the 9 neighbours, while DRC ran 380–640 cases a week. Uganda had 15 imported and 5 local cases in May–July.

**Rebasing.** Last run's hazards were set at 508 a week. They were first rescaled by (472/508)^elasticity, then adjusted for the news below.

| Neighbour | Weekly hazard | Driver |
|---|---|---|
| Uganda | 0.037 → rescaled 0.034 → **0.036** | Up: Mutwanga (+21 in 6 days) and Oicha flare on the Kasindi–Mpondwe axis; Beni CTEs saturated. Offset: Uganda's 21-day quarantine for returnees. |
| CAR | 0.014 → rescaled 0.013 → **0.017** | New health zone **Yakoma** (3 cases) on the Ubangi river at the CAR border; Nord-Ubangi 6 cases in 2 zones, alerts never reported, no CTE. CAR stepped up river screening (29 Oct). |
| South Sudan | 0.010 → **0.010** | Haut-Uélé +48%, but in Wamba, Pawa and Isiro rather than on the Aba/Faradje border. This roughly offsets the rescaling. |
| Rwanda | 0.012 → **0.011** | Rescaling only; NK −7%. |
| Burundi | 0.009 → **0.0085** | Rescaling only. |
| Rep. Congo, Tanzania, Zambia, Angola | unchanged | No news. |

**One-off Uganda event (`SPILL_EXTRA_EVENTS`).**
- *Nigerian case's probable infection in Kampala.* Last run p = 0.05, with 0.35 of detections expected by +1. A week passed with no Ugandan case.
  - Posterior: 0.05 × 0.65 / (1 − 0.05 × 0.35) = **0.033**.
  - Remaining detection, spread as a cdf of 0.40 / 0.70 / 0.90 / 1.00 over +1 to +4.
- *Kenyan transit:* the residual was 0.003 last run and is now **0**. Follow-up was completed and no case appeared.

**Results (cumulative):**

| | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| Uganda, imported | 0.047 | 0.090 | 0.127 | 0.159 |
| Uganda, local | 0.018 | 0.043 | 0.065 | 0.082 |
| CAR, imported | 0.018 | 0.035 | 0.050 | 0.065 |
| Rwanda, imported | 0.012 | 0.023 | 0.034 | 0.046 |
| South Sudan, imported | 0.010 | 0.020 | 0.030 | 0.039 |
| Burundi, imported | 0.009 | 0.018 | 0.026 | 0.034 |
| Rep. Congo, imported | 0.007 | 0.015 | 0.022 | 0.029 |
| Tanzania / Zambia / Angola, imported (+4) | | | | 0.016 / 0.009 / 0.008 |
| ANY_NEIGHBOUR, imported | 0.105 | 0.194 | 0.267 | 0.329 |
| ANY_NEIGHBOUR, local | 0.025 | 0.073 | 0.113 | 0.147 |

**`ANY_NEIGHBOUR`** is the share of paths with at least one event in any neighbour.
- Dependence is positive: all neighbours share the simulated DRC trajectory and a common lognormal frailty, standing for undetected regional spread and detection effort.
- So ANY lies above the largest single-country value but below the independence value. It is clipped to [max pᵢ, min(1, Σ pᵢ)] of the rounded values; at +4, 0.159 ≤ 0.329 ≤ Σ 0.405.

**Drivers not assessed:** informal crossing volumes; Uganda's testing of the Nigerian patient's Kampala contacts; CAR and South Sudan alert data; Burundi's testing of the bodies repatriated in October; river traffic at Yakoma.

### 4.4 Underreporting: `reporting_rate_draws()`

The signals are pooled by precision on the logit scale. The pooled sd is inflated by a structural sd (cases 0.30, deaths 0.35), giving one logit-normal reporting-rate distribution per metric. Then `underreporting_rate` = 1 − rate and `underreporting_factor` = 1/rate, with the quantile order reversed.

**Case signals:**

| Signal | Rate | Logit sd | Basis |
|---|---|---|---|
| CFR consistency | 0.43 | 0.45 | Observed CFR 48.7% against a true CFR of ~32%, with deaths ascertained at ~0.66: 0.66 × 0.32 / 0.487 |
| Surveillance process | 0.34 → **0.33** | 0.55 | Fewer than a quarter of new cases are known contacts (AFP, 3 Nov); NK follow-up 79%, Beni 64.7%, Kayna 0/141; Tshopo 44–69%; Bafwasende response suspended; NK alerts down ~45%; Oicha local count 107 against INSP's 93 |
| Official statement | 0.32 | 0.65 | "about a third" (AP); Africa CDC "30–40% detected"; ECDC "likely larger" |
| Model posterior | 0.53 | 0.65 → **0.70** | epiforecasts, data still to 27 Sep (staler) |
| Post-mortem share | 0.39 → **0.40** | 0.60 | Community deaths = 33.0% of new cases in week 44 (35.5% in week 43) |

**Death signals (all unchanged):**
- Swab coverage 0.58. Ituri fails to swab 17–22% of bodies; NK carries 37–48 burials a day over to the next day; Bas-Uélé performed no safe burials; 26 untested deaths were reported in Bunia.
- Model posterior 0.85.
- CFR consistency 0.64.

The +314 harmonisation deaths are historical deaths that may yet be reported. They are treated as late reporting of old cohorts (the Numbers step), not as never-reported deaths.

**Results:**
- **Cases:** logit mean −0.415, sd 0.393. Reporting rate median **0.398** (90%: 0.257–0.559); underreporting rate 0.602; factor 2.51 (1.79–3.89).
- **Deaths:** logit mean 0.677, sd 0.462. Reporting rate median **0.663** (90%: 0.479–0.807); underreporting rate 0.337; factor 1.51 (1.24–2.09).

**Implied true burden:** about 26,500 cases (10,532 / 0.398) and about 7,730 deaths (5,126 / 0.663), a true CFR of about 29%.

**Not assessed:** seroprevalence; a national count of suspected cases never tested; the basis of the official ratios.

### 4.5 Late reporting: `late_reporting_draws()`

**Cohort:** onsets (cases) and deaths (deaths) from 26 Oct to 1 Nov that will eventually be reported. Days within the week are weighted by within-week growth `COHORT_WEEKLY_GROWTH` = −0.074.

**Delay model:** each scenario combines a gamma body with an uncertain mean (lognormal sd 0.20 for cases, 0.25 for deaths) and a long-tail mixture (gamma shape 1.5).
- **Cases:** the body mean goes from 7.8 to **8.1 days**. Tail weight stays at Beta(2,20), and the tail mean at 24 days.
  - Reasons: the strikes in Tshopo, Bas-Uélé and the Kasenyi/Tchomia CTEs; Bafwasende suspended; NK care data 71–79% complete; NK alerts down about 45%. Alerts that are not raised now get sampled later.
- **Deaths:** the body mean goes from 3.1 to **3.3 days**, because NK carries 37–48 burials over each day, Bas-Uélé performed no safe burials, and there were only 3 CTE deaths on 1 Nov with Kasenyi not reporting. The tail is unchanged.

**Results** (medians; the 90% interval is for `u0`, the share still unreported at the end of the cohort week):

| Metric | unreported_this_week | late +1 / +2 / +3 / +4 | still unreported +1 / +2 / +3 / +4 |
|---|---|---|---|
| Cases | 0.805 (0.700–0.881) | 0.484 / 0.211 / 0.061 / 0.020 | 0.319 / 0.108 / 0.045 / 0.024 |
| Deaths | 0.461 (0.338–0.589) | 0.372 / 0.051 / 0.015 / 0.007 | 0.088 / 0.033 / 0.018 / 0.010 |

**Identities.**
- On every scenario, u0 = Σ late + still₊₄ exactly (maximum error 4e-16).
- Taking quantiles across scenarios leaves median residuals of +0.005 (cases) and +0.006 (deaths).
- still_unreported is non-increasing in k and ≤ u0 at every quantile.

**Not assessed:** an onset-date epidemic curve with denominators; provincial lab queues; the backlog behind the NK care-data gaps.

---

## 5. Cross-deliverable reconciliation

1. **Numbers ↔ turning points.** The regime shares come from the same 40,000 paths, using each path's 7-day count at each horizon.
   - **Cases at +1:** decline needs fewer than 472·e^{−0.1} = 427 cases, which is the new-case lo50 (426, the 0.25 quantile). That matches P = 0.26. Reacceleration needs more than 522, which lies between hi40 (517, the 0.70 quantile) and hi50 (530, the 0.75 quantile), at about the 0.72 quantile. That matches P = 0.28.
   - **Deaths at +1:** reacceleration needs more than 264. That threshold lies between hi20 (257, the 0.60 quantile) and hi30 (265, the 0.65 quantile), at about the 0.645 quantile, so about 0.35 of the paths are above it, including the step paths. That matches P = 0.35.

2. **Numbers ↔ underreporting.**
   - **Stable ascertainment is assumed** over the window, so Numbers are reported counts directly. The strikes and transmission gaps are carried by the backlog term (0.12) and the growth innovation.
   - The harmonisation step is a one-off reporting change for old deaths, not a change in ascertainment of new ones.
   - Reported deaths/cases should equal the true CFR × (death reporting rate / case reporting rate) = 0.29 × (0.663 / 0.398) ≈ 0.48–0.50. That is consistent with ρ = 0.495 and a simulated median ratio of 0.51 (including the step).

3. **Late reporting ↔ underreporting.** The share of the cohort's true cases reported by +k is reporting_rate × (1 − still₊ₖ):
   - Cases: 0.271, 0.355, 0.380, 0.388, converging to 0.398.
   - Deaths: 0.605, 0.641, 0.651, 0.656, converging to 0.663.
   - This is plausible. About 27% of week-44 true cases are confirmed within a week, which fits same-day lab turnaround combined with about a week from onset to sampling, and about 60% of cases are never confirmed.

4. **Late reporting ↔ Numbers.**
   - Numbers are counted by report date. About 48% of the week-44 cohort is reported in the week to 8 Nov and is part of the +1 count. With a near-flat (slightly declining) incidence, these arrivals give the near-flat median of 475.
   - The late-week dip (60 a day on 30 Oct–1 Nov) is read in this light. It sits in the cohort's still-unreported share (u0 = 0.805, slightly longer delays than last week), so the level was not lowered to 60 a day. The 0.12 backlog probability covers the strike catch-up.
   - The Ituri +314 is a backlog of old deaths, not part of the week-44 cohort, so it is in Numbers but not in the late-reporting fractions.

5. **Spillover ↔ the rest.**
   - Same anchor (1 Nov) and the same hotspot reading:
     - NK's growth front has moved to Mutwanga and Oicha, on the Kasindi/Uganda side.
     - Ituri is easing (Aru/Mahagi side, though Aru Rt > 1).
     - Haut-Uélé is up, but inland (South Sudan side).
     - Nord-Ubangi has a new zone, Yakoma (CAR side).
   - Hazards scale path by path with the simulated DRC 7-day count. So the case reacceleration paths (0.41 at +4) raise Uganda's and Rwanda's one-for-one (elasticity 1), and the decline paths (0.45) lower them.
   - The death-harmonisation step does not enter spillover, because it is reporting only.

---

## 6. Self-check (`validate_output_2026-11-04.txt`)

**ALL CHECKS PASSED.**
- Headers match exactly; the row counts are 16, 40, 80, 6 and 18.
- **Numbers:** quantiles are ordered and are non-negative integers. +1 cumulative = anchor + new at every quantile (implied anchors 10,532 and 5,126). Cumulative ≥ anchor and non-decreasing across horizons.
- **Turning points:** continued + any = 1, and any = plateau + peak_decline + reacceleration. All are derived from the Numbers paths.
- **Spillover:** non-decreasing; local ≤ imported; ANY within [max, min(1, Σ)].
- **Underreporting:** exact transforms with swapped bounds.
- **Late reporting:** fractions in [0,1]; still_unreported ≤ u0 and non-increasing in k at every quantile.
- **Shared frame:** forecast_date, anchor_date, days_from_anchor and the horizon dates are identical across the CSVs; the anchor is 2026-11-01 everywhere.
- `scripts/validate_forecasts.py` also passes for the legacy runs (9 runs, 0 warnings).

---

## 7. Summary

DRC's reported Bundibugyo outbreak reached 10,532 confirmed cases and 5,126 deaths on 1 Nov (INSP N-0171). Week 44 had 472 cases (−7%) and 239 deaths (−16%), so the seven-week plateau of about 380–510 cases a week continues.
- Ituri is easing, while Nord-Kivu's growth has shifted to Mutwanga and Oicha.
- Strikes, insecurity in Bafwasende and Nord-Kivu data gaps depressed late-week reporting.
- INSP published, then withdrew, a +314 Ituri death reconciliation that Africa CDC already uses.

Last week's 1-week forecast was too high (cases at the ≈0.26 quantile, deaths at ≈0.30), so the growth tilt was turned slightly negative (−2% a week) and the death ratio lowered to 0.495. A 34% chance that INSP re-adopts the +314 deaths by 29 Nov was added.

**The forecast is a flat-to-slowly-easing plateau:**
- Median 475 new cases (90%: 363–625) and 244 deaths for the week to 8 Nov.
- About 12,400 cumulative cases and 6,170 deaths by 29 Nov.
- For cases, decline and reacceleration are almost balanced (0.26 / 0.28 at +1).
- Spillover risk is slightly lower overall (ANY_NEIGHBOUR imported 0.33 by +4; Uganda 0.16). CAR's risk is higher because of the new Yakoma border zone.

About 40% of cases and 66% of deaths are ever confirmed, and about 80% of week-44 onsets were still unreported at the anchor, nearly all of which should arrive within two weeks. All five deliverables come from one parameter file and one simulation, and the reconciliations in §5 hold.
