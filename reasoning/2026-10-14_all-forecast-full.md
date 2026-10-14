# BDBV DRC forecast — forecast_date 2026-10-14 (all five deliverables)

- **Information cutoff:** 2026-10-14 (run started 00:07 UTC).
- **Anchor:** **2026-10-11** (Sunday, end of epi week 41): **9,066 confirmed cases, 4,381 confirmed deaths**. This is INSP SitRep N-0150. The PDF was not yet on insp.cd, so the headline comes from Reuters, AP and CIDRAP, all published 13 Oct (see §1).
- **Horizon dates:** the same Sunday grid as earlier runs.

  | Horizon | Date | Days from anchor |
  |---|---|---|
  | +1 | 2026-10-18 | 7 |
  | +2 | 2026-10-25 | 14 |
  | +3 | 2026-11-01 | 21 |
  | +4 | 2026-11-08 | 28 |

- **Late-reporting cohort:** `current_week_ending` 2026-10-11. The cohort is onsets and deaths from 5 to 11 Oct. Horizon weeks end 18 Oct, 25 Oct, 1 Nov and 8 Nov.
- **Country:** `DRC`.
- **Neighbour set (9, unchanged):** Uganda, South Sudan, Central African Republic, Rwanda, Republic of the Congo, Burundi, Tanzania, Zambia, Angola, plus `ANY_NEIGHBOUR`.

| Deliverable | File | Rows |
|---|---|---|
| Numbers | `forecasts/all/numbers/2026-10-14_full.csv` | 16 |
| Turning points | `forecasts/all/turning_points/2026-10-14_full.csv` | 40 |
| Spillover | `forecasts/all/spread/2026-10-14_full.csv` | 80 |
| Underreporting | `forecasts/all/underreporting/2026-10-14_full.csv` | 6 |
| Late reporting | `forecasts/all/future_underreporting/2026-10-14_full.csv` | 18 |

**Code** is in `reasoning/code/`:
- `forecast_model.py` is the model and CSV writer. It is unchanged from the 2026-10-07 run.
- `params_2026_10_14.py` holds every judgment call as a named, commented constant.
- `validate.py` is the self-check.
- The captured outputs are `run_output_2026-10-14.txt` and `validate_output_2026-10-14.txt`.

To reproduce:

```sh
python3 reasoning/code/forecast_model.py 2026-10-14 && python3 reasoning/code/validate.py 2026-10-14
```

The run needs numpy and scipy. The seed is fixed (20261014), so it is deterministic.

**Data** is in `reasoning/data/`:
- `insp_daily.csv` now runs to 11 Oct; the 11 Oct row is a headline-only row, derived from the press.
- `insp_provinces.csv` now runs to 10 Oct.
- `insp_notes.md` has a new section for N-0144 to N-0150.
- `secondary_evidence.md` has a new section, "Update collected 2026-10-14", items V0–V12.

---

## 1. Sources (URL, publication date, data date)

### Primary series: INSP DRC daily SitReps "MVE BDB"

These are the series the forecasts are scored against. Upload times come from `https://insp.cd/wp-json/wp/v2/media`, read at 2026-10-14 00:07 UTC.

| Data date | SitRep | URL | Uploaded (UTC) |
|---|---|---|---|
| ≤4 Oct | ≤N-0143 | see `reasoning/2026-10-07_all-forecast-full.md` §1 | — |
| 5 Oct | N-0144 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_144_05_10_2026-2.pdf | 2026-10-07 11:19 |
| 6 Oct | N-0145 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_145_06_10_2026.pdf | 2026-10-08 02:31 |
| 7 Oct | N-0146 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_146_07_10_2026.pdf (byte-identical `-1` re-upload on 11 Oct) | 2026-10-09 16:33 |
| 8 Oct | N-0147 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_147_08_10_2026.pdf | 2026-10-11 14:29 |
| 9 Oct | N-0148 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_148_09_10_2026.pdf | 2026-10-11 14:31 |
| 10 Oct | N-0149 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_149_10_10_2026.pdf | 2026-10-11 22:55 |
| 11 Oct | N-0150 | **Not on insp.cd at the cutoff.** The headline comes from the press (below). | — |

INSP's weekly profile SE39 was uploaded on 12 Oct: https://insp.cd/wp-content/uploads/2026/10/Repartition_hebdomadaire_des_cas_deces_letalite_SE39_2026.pdf. It covers 27 Sep–3 Oct (477 cases, 213 deaths) and says: "les retards liés à la détection de cas ne permet pas une meilleure évaluation de la situation".

**The 11 Oct anchor.** Three outlets, all published 13 Oct, quote INSP's "latest situation report":
- Reuters FR (via Boursorama): https://www.boursorama.com/actualite-economique/actualites/le-nombre-de-cas-d-ebola-en-rdc-depasse-les-9-000-donnees-5181cdc5c4415a5a73a6d2be9d947204. It gives 9,066 cases and 4,381 deaths.
- AP (via Al Jazeera): https://aljazeera.com/news/2026/10/13/dr-congo-ebola-cases-pass-9000-as-efforts-to-curb-transmission-falter. The AP French wire (Noovo) gives "88 nouveaux cas".
- CIDRAP: https://www.cidrap.umn.edu/ebola/ebola-cases-top-9000-dr-congo-outbreak. It gives 9,066 / 4,381 and a CFR of 48.2%. I checked this page directly on 14 Oct.

9,066 − 8,978 = 88, which matches AP's daily count, so these are the figures of the report following N-0149, i.e. 11 Oct. That gives 11 Oct = +88 cases and +45 deaths.

These are INSP figures relayed by the press, not read from the PDF. That is the main data risk of this run. Using 10 Oct as the anchor instead would discard a day of known data and break the Sunday week alignment. A first pass anchored on 10 Oct was run and is kept as a sensitivity check (§4.1).

### Secondary sources (details and quotes in `secondary_evidence.md` V0–V12)

**WHO AFRO external SitRep 21**, data to 4 Oct, posted 8 Oct.
- Page: https://www.afro.who.int/countries/democratic-republic-of-congo/publication/ebola-bundibugyo-virus-disease-outbreak-5 · PDF: https://iris.who.int/bitstreams/1f28125a-3712-4b7c-a31d-434adf5a6152/download
- "The outbreak of BVD remains uncontrolled."
- The 7-day average was rising again in early October, and Nord-Kivu "rebounded sharply".
- The community share of deaths went 61% → 64% → 67% over weeks 38–40.
- Only 52.4% of suspects were isolated.
- Mandima's 21-day count rose from 15 to 129.
- The Kenyan case **started in Buta (Bas-Uélé) → Kisangani (onset ~20 Sep) → Beni (1 Oct) → Kampala (2 Oct) → Nairobi (3 Oct)**.
- SitRep 20 was never posted.

**WHO DON619**, 8 Oct, data to 6 Oct: https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON619
- 8,728 / 4,205, matching INSP N-0145.
- "transmission remains intense".
- 71% of deaths since 25 Sep were in the community.

**ECDC live page**, updated 12 Oct: https://www.ecdc.europa.eu/en/ebola-outbreak-democratic-republic-congo-and-uganda
- 8,978 / 4,336 to 10 Oct, identical to INSP N-0149.
- Kenya: 108 of 122 contacts quarantined, none symptomatic.
- ECDC CDTR week 41, about 9 Oct: https://www.ecdc.europa.eu/sites/default/files/documents/communicable-disease-threats-report-week-41-2026.pdf

**US CDC situation summary**, updated 13 Oct: https://www.cdc.gov/ebola/situation-summary/index.html. It gives 8,978 / 4,336, matching INSP.

**Africa CDC (Kaseya)**, 8–9 Oct, via Tribune NG, 9 Oct: https://tribuneonlineng.com/ebola-kenya-case-travelled-through-drc-uganda-before-death-africa-cdc/amp/ and CIDRAP, about 8 Oct: https://www.cidrap.umn.edu/ebola/kenya-10-people-quarantine-officials-try-reach-57-more-contacts-deceased-ebola-patient
- "Effective contact tracing is around 40%".
- About 70% of new cases have no known contact.
- About 70% of deaths in the latest week were in the community.
- 266 health workers infected.
- The Kenyan case crossed at Kasindi on 1 Oct.

**AP**, 13 Oct (see above): officials say confirmed cases are "about a third of all cases". This is AP's paraphrase.

**MSF via Africanews**, 7 Oct: https://www.africanews.com/2026/10/07/msf-warns-ebola-spread-in-dr-congos-north-kivu-province-is-out-of-control/. Nord-Kivu spread is "out of control", and 75% of deaths are in the community.

**Kenya**:
- Kenyans.co.ke, 11 Oct: https://www.kenyans.co.ke/news/127777-ministry-health-confirms-all-122-ebola-contacts-traced
- Reuters/CNBC Africa, 12 Oct: https://www.cnbcafrica.com/2026/kenya-finds-no-new-ebola-cases-after-293-tests
- CIDRAP: https://www.cidrap.umn.edu/ebola/kenyan-officials-no-new-ebola-cases-past-week
- Kenya still has 1 case; 293 samples were tested and all were negative except the index case.
- A Wajir suspect tested negative: Al Jazeera, 8 Oct, https://www.aljazeera.com/news/2026/10/8/kenyan-patient-suspected-of-ebola-infection-tests-negative

**Rwanda**: Goma–Gisenyi restrictions since 10 Oct. Radio Okapi, 11 Oct: https://www.radiookapi.net/2026/10/11/actualite/societe/goma-gisenyi-de-nouvelles-restrictions-aux-frontieres-ravivent-les

**Uganda**: no case, and no contact numbers published. US Embassy Kampala alert, 7 Oct (snippet only; the page returned 403): https://ug.usembassy.gov/health-alert-u-s-embassy-kampala-uganda-october-7-2026/

**Tanzania**: the Mwanza claim (tanzaniainsight.com, 6 Oct) is still single-source and uncorroborated by WHO, ECDC or CDC, so it is ignored.

**epiforecasts BVDOutbreakSize v3**: https://epiforecasts.io/BVDOutbreakSize/v3/estimates/summary. It has **not been updated** since 1 Oct (data to 27 Sep). Its estimates are those cited in the 2026-10-07 run: Rt 90% 0.56–1.05 and reporting fraction 60% CrI 0.42–0.65.

**CEPI / TUMAINI trial**: CIDRAP 13 Oct, and https://clinicaltrials.gov/study/NCT07842107. Not yet recruiting, so there is no effect inside the horizon.

**Not accessible:** the N-0150 PDF, Devex (403), CNN Kenya (451), and the US Embassy page (403).

### Where sources disagree
- **Counts:** INSP, ECDC and CDC agree to the digit on 10 Oct. WHO DON619 gives week 39 as 475, where INSP has 383. WHO uses a different week alignment, so INSP is used.
- **The Kenyan case's origin:** WHO SitRep 21 now confirms Buta → Kisangani → Beni. This resolves last week's Beni-versus-Buta conflict in favour of an undetected exposure in Bas-Uélé/Tshopo. It feeds the CAR and Republic of the Congo changes in §4.3.
- **Trend:** the MoH said "peak behind us" (2 Oct). WHO says "uncontrolled" and "intense", and INSP's own SE39 profile says detection delays prevent a better assessment. The counts show a plateau, and the counts are used.

---

## 2. Collected data and anchor

All figures are confirmed only.

| Date | Cum cases | Cum deaths | New cases | New deaths (community/CTE) | Positivity | Contacts % |
|---|---|---|---|---|---|---|
| 4 Oct | 8,603 | 4,148 | 59 | 34 (23/11) | 17.8% | 79.7 |
| 5 Oct | 8,665 | 4,178 | 62 | 30 (20/10) | 19.9% | 80.4 |
| 6 Oct | 8,728 | 4,205 | 63 | 27 (17/10) | 12.0% | 82.0 |
| 7 Oct | 8,787 | 4,242 | 59 | 37 (26/11) | 15.0% | 80.0 |
| 8 Oct | 8,845 | 4,275 | 58 | 33 (14/19) | 14.9% | 83.5 |
| 9 Oct | 8,914 | 4,315 | 69 | 40 (30/10) | 16.0% | 83.1 |
| 10 Oct | 8,978 | 4,336 | 64 | 21 (13/8) | 14.3% | 81.0 (partial) |
| **11 Oct** | **9,066** | **4,381** | 88 | 45 (split not available) | – | – |

**Checks on the daily data:**
- For 5–10 Oct, Δcumulative = the 24 h count each day, deaths = community + CTE, and the provinces sum to the totals. A script checked every province's daily delta.
- Health-zone deltas from 4 to 10 Oct sum to +375.
- There are no silent revisions.
- On 8 and 10 Oct, alert and contact data came from only four provinces.
- The 88 on Sunday 11 Oct is about 1.5 times a usual Sunday (weeks 37–40 Sundays: 58, 61, 49, 59). It follows a partial-data day. `BACKLOG_ADJ_11OCT = 15` treats 15 of those cases as catch-up when setting the level.

**Anchor:** 9,066 / 4,381 on 11 Oct (CFR 48.3%).

**Weekly series (INSP):**

| Epi week | 30–37 | 38 | 39 | 40 | 41 |
|---|---|---|---|---|---|
| Cases | 567–640 band (mean 570) | 475 | 383 | 487 | **463** |
| Deaths | (wk37: 284) | 222 | 192 | 224 | **233** |
| Log step, cases | | −0.19 | −0.22 | +0.24 | **−0.05** |
| Log step, deaths | | −0.25 | −0.15 | +0.15 | **+0.04** |

In week 41, positivity was 15.0% for 5–10 Oct, against 16.8% in week 40. Community deaths were 120 of 375 cases (32%) over 5–10 Oct.

**Provinces, 5–10 Oct (6 days) against week 40 (7 days), per day:**
- Ituri: 31.5 against 38.3 (−18%).
- Nord-Kivu: 25.7 against 26.9 (flat).
- Haut-Uélé: 3.3 against 3.4.
- Tshopo: 9 cases in 6 days.
- Bas-Uélé: 3 cases, including a **new health zone, Dakwa** (8 Oct). That brings the total to 65 of 167 zones.

**Health zones, 4 → 10 Oct:**
- **Mandima +64**, more than all of week 40 (56).
- **Beni +49**.
- Bunia +33, Nizi +23, Katwa +23, Rwampara +17, Butembo +17, Mabalako +16, Nia-Nia +13, Wamba +11.
- Fataki +1, Alimbongo +1.

**Response:**
- **Vaccine stocks:** Ituri vaccination is still suspended for lack of Ervebo, and Bas-Uélé's stock is at 0. Haut-Uélé vaccination of front-line workers began on 8 Oct.
- **Burials and body swabbing:**
  - Ituri carried out 57.6–78% of safe burials. There were refusals at Bambu, Mambasa, Mangala, Fataki and Mandima.
  - Nord-Kivu carried 37–48 expected bodies a day into the next day (9–10 Oct).
- **Isolation:** one Mambasa suspect was not admitted because there were no beds.

---

## 3. Previous forecasts vs observed

| Quantity | Run (horizon) | Median | 50% interval | 90% interval | Observed | Position |
|---|---|---|---|---|---|---|
| New cases, week 41 | 10-07 (+1) | 487 | 435–545 | 371–643 | **463** | Between lo30 (456) and lo20 (467), about the 0.37 quantile |
| New deaths, week 41 | 10-07 (+1) | 226 | 200–256 | 166–304 | **233** | About the 0.56 quantile |
| Cumulative cases, 11 Oct | 10-07 (+1) | 9,090 | 9,038–9,148 | 8,974–9,246 | **9,066** | About the 0.37 quantile |
| Cumulative deaths, 11 Oct | 10-07 (+1) | 4,374 | 4,348–4,404 | 4,314–4,452 | **4,381** | About the 0.56 quantile |
| New cases, week 41 | 09-30 (+2) | 313 | 261–376 | 201–486 | 463 | Between hi80 and hi90 |
| New deaths, week 41 | 09-30 (+2) | 154 | 130–184 | 100–234 | 233 | Just below hi90 |
| Turning point, cases +1 | 10-07 | plateau 0.45, decline 0.27, continued rise 0.28 | | | L = log(463/487) = −0.05, i.e. **plateau** | The modal regime was assigned |
| Turning point, deaths +1 | 10-07 | plateau 0.42 | | | L = +0.04, i.e. **plateau** | The modal regime was assigned |
| Spillover | 10-07 | ANY imported +1: 0.092; Uganda 0.048 | | | No neighbour case | Consistent |

**Diagnosis.** The 2026-10-07 recalibration worked: it read the series as an oscillating plateau with a mean-reverting growth term, and every week-41 outcome fell in its central band. The 2026-09-30 run, which extrapolated the decline, is now confirmed as biased low at +2 as well.

**Changes made in response:**
- The structure is kept.
- `R0_MEAN` goes from +0.04 to 0.0, because week 41 did not continue the rebound.
- `R0_SD` goes from 0.18 to 0.17, a slight tightening after a good calibration week.
- The plateau is now the current regime. Last week it was the rebound.

---

## 4. Methods

The model is `reasoning/code/forecast_model.py`, unchanged. Parameters are in `params_2026_10_14.py`.

### 4.1 Numbers — `simulate_numbers()`

The model simulates 40,000 paths of daily reported confirmed counts from 12 Oct to 8 Nov.

**Level.** `LEVEL_MEDIAN` = (463 − 15) / 7 = 64.0 cases a day.
- 15 is `BACKLOG_ADJ_11OCT`.
- There is no drift adjustment, because `R0_MEAN` = 0.
- Level uncertainty is lognormal with `LEVEL_SD` 0.07.

**Growth.** The starting weekly log growth is r₀ ~ N(0, 0.17). Each week it updates as r ← 0.80 r + N(0, 0.11).

**Arguments for a decline:**
- Ituri fell 18% per day.
- Positivity fell to 15%.
- Contact follow-up rose to 80–83%.
- epiforecasts gave Rt below 1, though that estimate is stale.
- Week-to-week drift since week 37 has been −0.07.

**Arguments for growth:**
- Mandima (+64) and Beni (+49) are accelerating.
- Nord-Kivu is flat at a high level.
- Ervebo has run out in Ituri and Bas-Uélé.
- The community share of deaths is 64–71%.
- Effective contact tracing is about 40%.
- There is an undetected Buta/Kisangani chain, shown by the Kenya case.
- There is a new health zone.
- WHO calls the outbreak "uncontrolled".

These cancel, so the mean is 0.

**Day-of-week, noise and backlog.**
- Sunday factor 0.88.
- Negative binomial dispersion: cases k = 22, deaths k = 12.
- Backlog pulse: probability **0.08** a week (up from 0.07), because two catch-up-like days occurred in two weeks.

**Deaths.** Expected daily deaths are ρ times expected cases three days earlier.
- ρ has median 0.495, lognormal sd 0.07, and a random walk of 0.05 a week.
- Week 41's same-week ratio was 0.503; the lagged ratio was 0.497.

**Outputs.**
- `new` at +1 is the 7-day sum from 12 to 18 Oct.
- `new` at +2 to +4 is the 7-day sum ending on the horizon date.
- `cumulative` is the anchor plus the path running sum, with quantiles taken per horizon.
- At +1, cumulative = 9,066 + new holds exactly at every quantile.

**Results** (from `run_output_2026-10-14.txt`):

| Horizon | New cases: median [50%; 90%] | Cumulative cases: median [90%] | New deaths: median [50%; 90%] | Cumulative deaths: median [90%] |
|---|---|---|---|---|
| +1 (18 Oct) | 451 [406–501; 349–584] | 9,517 [9,415–9,650] | 222 [198–248; 167–291] | 4,603 [4,548–4,672] |
| +2 (25 Oct) | 452 [373–547; 285–716] | 9,973 [9,723–10,331] | 222 [187–262; 146–335] | 4,826 [4,715–4,978] |
| +3 (1 Nov) | 454 [340–600; 226–905] | 10,429 [9,970–11,208] | 222 [171–287; 118–417] | 5,050 [4,849–5,370] |
| +4 (8 Nov) | 452 [309–662; 179–1,132] | 10,886 [10,166–12,309] | 222 [156–316; 94–521] | 5,276 [4,958–5,864] |

**How interval width changes with horizon.**
- New cases: the 90% interval runs from ×0.77–1.29 of the median at +1 to ×0.40–2.50 at +4.
- At +1, the width is set by the level uncertainty, one week of growth uncertainty and count noise. It reproduces the empirical +1 log-error sd of about 0.2 from the resolved runs.
- Later, the growth random walk compounds. The lognormal shape gives a right skew: a sustained Mandima/Nord-Kivu surge to more than 900 a week by +3 is in the upper tail.
- Cumulative counts widen more slowly in relative terms, because increments sum along paths.
- Deaths are relatively wider than cases, because of their own dispersion and the random walk in ρ.
- The medians are flat, because the growth mean is 0.

**Sensitivity check.** The first pass, anchored on 10 Oct with data only to 10 Oct and `R0_MEAN` −0.03, gave a +1 median of 476 cases for the **8-day** window 11–18 Oct. That is about 416 a week, about 8% below this run. The 11 Oct count of 88 and the WHO and Africa CDC evidence moved the mean growth to 0.

**Consistency.** The median ratio of new deaths to new cases is 0.49 at every horizon. The median cumulative CFR is 48.4%, against an observed 48.3%.

### 4.2 Turning points — `classify()` on the same 40,000 paths

**Current dynamics.**

| | Cases | Deaths |
|---|---|---|
| Weekly counts, weeks 38–41 | 475 → 383 → 487 → 463 | 222 → 192 → 224 → 233 |
| Latest weekly log growth (`G_NOW`) | −0.05 (×0.95 a week; halving time about 14 weeks if sustained) | +0.04 (×1.04; doubling time about 18 weeks) |
| Four-week mean | 452 | 218 |

- **Rt proxy:** with a serial interval of about 2 weeks, Rt ≈ e^{2×(−0.05)} ≈ 0.90 for cases and ≈ 1.08 for deaths. Both are near 1. epiforecasts gave a national Rt of 0.56–1.05 at 27 Sep.
- **Current regime** (`CURRENT_REGIME`): **plateau** for both metrics. There have been four weeks within 383–487, and the latest step is within ±0.10.

**Classification.** Each path is classified by L = log(7-day count at horizon k / week-41 count of 463 or 233), using the endpoint only:

| Regime | Condition |
|---|---|
| `continued_trend` | \|L\| ≤ 0.10 (`TP_PLATEAU_BAND`): the plateau persists |
| `reacceleration` | L > 0.10: net rise |
| `peak_decline` | L < −0.10: net decline |
| `plateau` | **0 by construction.** The current regime already is a plateau, so staying flat is `continued_trend` and entering a plateau is impossible. |

Probabilities are the share of path weights in each regime. The three change probabilities are rounded to 2 decimals; `any_substantial_change` is their sum and `continued_trend` = 1 − `any_substantial_change`.

**Results:**

| Metric | Horizon | continued | plateau | peak_decline | reacceleration | any_change |
|---|---|---|---|---|---|---|
| Cases | +1 | 0.48 | 0 | 0.31 | 0.21 | 0.52 |
| Cases | +2 | 0.28 | 0 | 0.39 | 0.33 | 0.72 |
| Cases | +3 | 0.18 | 0 | 0.43 | 0.39 | 0.82 |
| Cases | +4 | 0.13 | 0 | 0.45 | 0.42 | 0.87 |
| Deaths | +1 | 0.44 | 0 | 0.38 | 0.18 | 0.56 |
| Deaths | +2 | 0.30 | 0 | 0.42 | 0.28 | 0.70 |
| Deaths | +3 | 0.20 | 0 | 0.45 | 0.35 | 0.80 |
| Deaths | +4 | 0.15 | 0 | 0.46 | 0.39 | 0.85 |

**Reading the probabilities.**
- The plateau band of ±10% is roughly one week of count noise plus level uncertainty. At +1 it is the modal outcome.
- As the growth random walk spreads, mass moves symmetrically into net decline and net rise.
- `peak_decline` exceeds `reacceleration` for two reasons:
  - **Cases:** the expected level of 64.0 a day (448 a week) is below the week-41 base of 463, because of the backlog adjustment.
  - **Deaths:** the level is 222 against a base of 233. The week-41 deaths include the 45 on 11 Oct.
- The probabilities are not monotone in any required sense. They are point-in-time.

### 4.3 Spillover — `spillover()`

**Hazard model.** This is unchanged from the 2026-10-07 run.
- Each neighbour has a Poisson weekly hazard at week-41 DRC incidence (463 a week).
- On each path it is scaled by (DRC 7-day count / 463)^elasticity, by a country frailty and by a shared frailty (`SPILL_COMMON_SD` 0.6).
- Local transmission requires an import plus onward spread (`p_local_given_import`), with 70% of the local hazard lagged one week.

**Calibration.** No neighbour has had a confirmed case since mid-July, about 13 weeks, while DRC ran at 380–640 cases a week. The only importation precedent in this outbreak is Uganda: 15 imported and 5 local cases in May–July.

**Kenya transit event (`SPILL_EXTRA_EVENTS["Uganda"]`), updated by Bayes.** Exposure in Uganda was on 1–3 Oct. By the cutoff no Ugandan case had been reported, and Kenya's 122 contacts are all asymptomatic.
- The prior from last run was p = 0.07, with a confirmation cdf of 0.45 by 14 Oct.
- Posterior: p = 0.07 × 0.55 / (1 − 0.07 × 0.45) = **0.040**.
- Remaining cdf by 18 Oct, 25 Oct, 1 Nov and 8 Nov: 0.45, 0.85, 1, 1.
- A case from this event counts as both imported and local.

**Per-country changes from the 2026-10-07 run, all tied to the hotspot reading in §2:**

| Neighbour | Weekly hazard | Driver |
|---|---|---|
| CAR | 0.007 → **0.009** | WHO confirms the Kenyan case originated in Buta (Bas-Uélé), implying undetected transmission. Bas-Uélé has new cases again: Dakwa is new, Ganga had 2 not yet isolated. Its Ervebo stock is 0. Bas-Uélé borders CAR. |
| Republic of the Congo | 0.005 → **0.006** | The Kisangani (Tshopo) leg of the same chain, on the Congo River corridor. Tshopo had 9 cases. |
| Uganda | 0.028 (unchanged), plus the transit event, now down-weighted | Nord-Kivu is flat at about 26 a day. Beni +49 lies on the Kasindi corridor. |
| Rwanda | 0.011 (unchanged) | Goma still has 1 cumulative case. New Goma–Gisenyi restrictions run from 10 Oct. Lubero spread continues: Alimbongo +1. |
| South Sudan | 0.010 (unchanged) | Haut-Uélé is flat. Dungu has 1 case. |
| Burundi | 0.007 (unchanged) | |
| Tanzania | 0.004 (unchanged) | The Mwanza claim is still unverified and ignored. |
| Zambia, Angola | 0.002 (unchanged) | |

**`ANY_NEIGHBOUR`** is the share of paths with at least one neighbour event.
- The dependence comes from the shared DRC trajectory and the shared frailty: every neighbour's risk moves with the same epidemic and regional screening regime. The union is therefore below the independence value.
- The result is clipped to [max pᵢ, Σ pᵢ].

**Results** (cumulative):

| | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| Uganda, imported | 0.045 | 0.085 | 0.115 | 0.139 |
| Uganda, local | 0.022 | 0.049 | 0.066 | 0.077 |
| Rwanda, imported | 0.010 | 0.021 | 0.032 | 0.044 |
| South Sudan, imported | 0.010 | 0.021 | 0.031 | 0.041 |
| CAR, imported | 0.009 | 0.017 | 0.026 | 0.033 |
| ANY_NEIGHBOUR, imported | 0.091 | 0.171 | 0.234 | 0.287 |
| ANY_NEIGHBOUR, local | 0.026 | 0.070 | 0.104 | 0.131 |

Uganda at +4 drops from 0.169 last run to 0.139, because the transit event has been down-weighted.

**Drivers not assessed:**
- Informal crossing volumes.
- Uganda's contact-tracing outcome, which is unpublished.
- The suspected Ugandan driver who travelled from Beni to Uganda on 5 Oct (N-0144), whose outcome is unknown.
- The Uganda-origin corpse swabbed at Tchomia on 5 Oct, which has not been reported positive.
- CAR and South Sudan alert data.
- The extent of the Buta chain.

### 4.4 Underreporting — `reporting_rate_draws()`

**Pooling.** Signals are pooled by precision on the logit scale. The pooled sd is then inflated by a structural sd (cases 0.30, deaths 0.35). The result is one logit-normal distribution per metric. `underreporting_rate` = 1 − rate and `underreporting_factor` = 1/rate, with the quantile order reversed.

**Case signals:**

| Signal | Rate | Logit sd | Basis |
|---|---|---|---|
| CFR consistency | 0.44 | 0.45 | Observed CFR 48.3% against a true CFR of about 32%, with deaths ascertained at about 0.66. |
| Surveillance process | 0.38 | 0.55 | Contact follow-up 80–83%; Africa CDC: effective contact tracing about 40%, about 70% of new cases with no known contact; WHO: 52% of suspects isolated. |
| **Official statement (new)** | 0.33 | 0.65 | AP, 13 Oct: confirmed cases are "about a third" of all cases. It is a paraphrase with no stated basis, hence the wide sd. |
| Model posterior | 0.53 | 0.55 | epiforecasts, stale (27 Sep). |
| Post-mortem share | 0.40 | 0.60 | 32% of new cases found only as corpses. |

**Death signals:**

| Signal | Rate | Logit sd | Basis |
|---|---|---|---|
| Swab coverage | 0.60 (from 0.62) | 0.45 | Ituri safe burials 57.6–78% done; Nord-Kivu carry-overs of 37–48 a day; DON619: 71% community deaths. |
| Model posterior | 0.85 | 0.70 | |
| CFR consistency | 0.64 | 0.50 | |

**Results:**
- Cases: logit mean −0.312, sd 0.387. **Median reporting rate 0.422** (90% 0.279–0.579); factor 2.37 (1.73–3.59).
- Deaths: logit mean 0.714, sd 0.462. **Median 0.671** (90% 0.490–0.814); factor 1.49 (1.23–2.04).

**Implied true burden and the CFR check.**
- True cases ≈ 9,066 / 0.422 ≈ 21,500.
- True deaths ≈ 4,381 / 0.671 ≈ 6,530.
- Implied true CFR ≈ 30%, consistent with health-worker and in-facility CFRs.

**Signals not assessed:**
- Seroprevalence.
- The count of suspects never tested.
- Care-seeking in Fataki and Djugu.
- The basis of the AP "one third" statement.

### 4.5 Late reporting — `late_reporting_draws()`

**Cohort:** onsets (cases) and deaths (deaths) from 5 to 11 Oct that will eventually be reported.
- Each scenario draws a gamma delay body with an uncertain mean and a long-tail backlog mixture.
- Onsets within the week are weighted flat (`COHORT_WEEKLY_GROWTH` = 0).

**Parameters:**
- **Cases:** unchanged. Body mean 7.2 days, cv 0.65; tail Beta(2,22) with tail mean 24 days.
  - This is consistent with epiforecasts' finding that about 50% of reports arrive within 7 days.
  - INSP SE39 itself flags detection delays.
- **Deaths:** body mean 2.6 → **2.9 days**, because of Nord-Kivu body-swab carry-overs and Ituri refusals. The tail is unchanged.

**Identities.** On each scenario, `u0` = Σ late + still₊₄ and still₊ₖ = u0 − Σ_{j≤k} late. The maximum error is 5e-16. Quantiles are taken across scenarios, so the median residual is +0.008 for cases and +0.005 for deaths.

**Results** (medians, 90% interval for `u0`):

| Metric | unreported_this_week | late +1 / +2 / +3 / +4 | still unreported +1 / +2 / +3 / +4 |
|---|---|---|---|
| Cases | 0.773 (0.660–0.860) | 0.505 / 0.181 / 0.044 / 0.015 | 0.264 / 0.083 / 0.036 / 0.020 |
| Deaths | 0.429 (0.309–0.557) | 0.353 / 0.041 / 0.013 / 0.007 | 0.075 / 0.031 / 0.017 / 0.010 |

**Signals not assessed:**
- An onset-date curve with denominators.
- The size of the sample queue from Fataki and Mandima.

---

## 5. Cross-deliverable reconciliation

1. **Numbers and turning points.**
   - The regime shares come from the same 40,000 paths, using the 7-day count at each horizon.
   - Check, cases at +4: `peak_decline` means L < −0.10, i.e. fewer than 419 cases. 419 lies between the Numbers lo20 (392, the 0.40 quantile) and lo10 (421, the 0.45 quantile), so P is about 0.45. This matches `peak_decline` = 0.45.
   - `reacceleration` means more than 512 cases. That lies between hi10 (487, the 0.55 quantile) and hi20 (523, the 0.60 quantile), so P is about 0.42. This matches.
   - At +1, the median of 451 gives L = −0.03, inside the plateau, which is the modal regime.

2. **Numbers and underreporting.**
   - **Stable ascertainment is assumed over the window**, so the Numbers forecast reported counts directly.
   - The reported death/case ratio of about 0.49 should equal true CFR × (death reporting rate ÷ case reporting rate) = 0.30 × (0.671 / 0.422 = 1.59) ≈ 0.48. That is consistent with ρ = 0.495 (sd 0.07).
   - A loss of ascertainment, from vaccine stock-outs, refusals or insecurity, would lower reported counts. It is carried only by the lower tail of the growth distribution.

3. **Late reporting and underreporting.**
   - The implied share of the cohort's true cases reported by +k is reporting_rate × (1 − still₊ₖ).
   - Cases: 0.311, 0.387, 0.407, 0.414, converging to 0.422.
   - Deaths: 0.621, 0.651, 0.660, 0.665, converging to 0.671.
   - This is plausible: about 30% of week-41 true cases are confirmed within the following week, and almost all eventual reports arrive by +2.

4. **Late reporting and numbers.**
   - Numbers are on report date. The roughly 50% of the week-41 cohort that is reported in the week to 18 Oct is part of the +1 count.
   - With a flat incidence, the reports arriving each week, late reports from earlier onsets plus prompt ones, sum to a stable weekly count. That is what the flat median shows.
   - The 88 on 11 Oct is read as a partial catch-up (`BACKLOG_ADJ_11OCT`). It is the kind of pulse that `P_BACKLOG` = 0.08 allows for in the future.
   - Week 41 is complete on report date, so there is no dip to explain.

5. **Spillover and the rest.**
   - The anchor (11 Oct) and the hotspot reading are the same throughout: Ituri falling but with a Mandima surge; Nord-Kivu flat-high (Beni rising); Haut-Uélé flat; Bas-Uélé reactivated; Tshopo low.
   - Each neighbour's hazard scales path by path with the simulated DRC 7-day count. On the `reacceleration` paths (0.42 at +4), Uganda's and Rwanda's hazards scale one-for-one; on the `peak_decline` paths (0.45) they fall.
   - CAR and Republic of the Congo rise only through their base hazards (Bas-Uélé and Tshopo evidence). The national trajectory enters them with an elasticity of 0.5–0.6.

---

## 6. Self-check (`validate_output_2026-10-14.txt`)

**Result: ALL CHECKS PASSED.**

**Headers and row counts.** Headers match exactly. Row counts are 16 / 40 / 80 / 6 / 18.

**Numbers:**
- All quantiles are ordered, non-negative integers.
- At +1, cumulative = anchor + new at every quantile (implied anchors 9,066 / 4,381).
- Cumulative counts are ≥ anchor and non-decreasing across horizons.

**Turning points:** continued + any = 1, and any = plateau + peak_decline + reacceleration, exactly.

**Spillover:**
- Values are non-decreasing across horizons, and local ≤ imported.
- ANY lies within the bounds [max pᵢ, Σ pᵢ].
- Probabilities are given to 3 decimals.

**Underreporting:** the transforms are exact to rounding, with bounds swapped.

**Late reporting:**
- Quantiles are ordered and lie in [0, 1].
- still_unreported ≤ u0, and is non-increasing in k at every quantile level.
- The scenario identities hold.

**Shared frame:** forecast_date, anchor_date, horizon, horizon_date and days_from_anchor are identical across Numbers, Turning points and Spillover. The anchor 2026-10-11 is used everywhere, and current_week_ending = 2026-10-11.

---

## 7. Summary

DRC's reported Bundibugyo outbreak reached 9,066 confirmed cases and 4,381 deaths on 11 Oct. These are INSP figures, relayed by Reuters, AP and CIDRAP; INSP N-0149 gives 8,978 / 4,336 on 10 Oct.

Week 41 had 463 cases and 233 deaths (week 40: 487 and 224). That is the fourth week in a 383–487 band, so the curve is a high plateau and not a decline. Ituri is easing, but Mandima and Beni are surging, Nord-Kivu is flat-high, and WHO calls the outbreak uncontrolled.

The previous forecast's week-41 outcomes fell inside its central bands. This run keeps the oscillating-plateau model with zero mean growth:
- New cases: median 451 in the week to 18 Oct (90% 349–584), staying near 450 but widening to 179–1,132 by 8 Nov.
- Cumulative cases on 8 Nov: about 10,900 (90% 10,200–12,300).
- Deaths track cases at a ratio of about 0.49.

Turning points:
- At +1 the plateau is most likely to persist: 0.48 for cases.
- By +4 the outcomes split between a net decline (0.45) and a net rise (0.42).

Spillover:
- `ANY_NEIGHBOUR` imported is 0.29 by +4. Uganda is highest at 0.14 imported and 0.08 local.
- CAR is raised, because the Kenya case traces back to Buta.

Reporting rates are about 0.42 for cases and 0.67 for deaths. About 77% of week-41 onsets were not yet reported by 11 Oct, and almost all eventual reports arrive within two weeks.

All five deliverables come from one parameter file and one simulation, and the reconciliations above hold.
