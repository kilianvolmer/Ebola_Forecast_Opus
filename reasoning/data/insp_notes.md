# INSP daily SitReps "MVE BDBV" — N-0122 to N-0136 (13–27 Sep 2026)

Collected 2026-09-30, using only information published on or before 2026-09-30. Source: INSP DRC, `insp.cd`. Reports were found through `https://insp.cd/wp-json/wp/v2/media?per_page=60&orderby=date&order=desc&media_type=application`.
The site now serves a JS bot-check page ("One moment, please…"). It clears after about 2 s: solve the `wsidchk` form, then keep the `wssplashchk` cookie.
Each PDF was parsed with `pdftotext -layout`. Dates below are the PDF's own "Date de rapportage".

Files: `insp_daily.csv` (one row per report date), `insp_provinces.csv` (Tableau 1 plus the provincial lab lines).

## Citations (report date → PDF, WP upload time UTC; the PDF's own "Date de publication" is report date + 1)

| Report date | N° | URL | Uploaded (date_gmt) |
|---|---|---|---|
| 13 Sep | 122 | https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_122_13_09_2026.pdf | 2026-09-15 07:35 |
| 14 Sep | 123 | …/SitRep_MVEBDB_123_14_09_2026.pdf | 2026-09-17 06:18 |
| 15 Sep | 124 | …/SitRep_MVEBDB_124_15_09_2026.pdf | 2026-09-17 06:19 |
| 16 Sep | 125 | …/SitRep_MVEBDB_125_16_09_2026.pdf | 2026-09-17 21:17 |
| 17 Sep | 126 | …/SitRep_MVEBDB_126_17_09_2026.pdf | 2026-09-19 05:08 |
| 18 Sep | 127 | …/SitRep_MVEBDB_127_18_09_2026.pdf | 2026-09-19 22:25 |
| 19 Sep | 128 | …/SitRep_MVEBDB_128_19_09_2026.pdf | 2026-09-21 05:19 |
| 20 Sep | 129 | …/SitRep_MVEBDB_129_20_09_2026.pdf | 2026-09-22 22:18 |
| 21 Sep | 130 | …/SitRep_MVEBDB_130_21_09_2026.pdf | 2026-09-22 22:21 |
| 22 Sep | 131 | …/SitRep_MVEBDB_131_22_09_2026.pdf (re-uploaded as `…-1.pdf` 2026-09-25 06:32, byte-identical md5) | 2026-09-24 11:08 |
| 23 Sep | 132 | …/SitRep_MVEBDB_132_23_09_2026.pdf | 2026-09-25 06:34 |
| 24 Sep | 133 | …/SitRep_MVEBDB_133_24_09_2026.pdf | 2026-09-26 11:57 |
| 25 Sep | 134 | …/SitRep_MVEBDB_134_25_09_2026.pdf | 2026-09-27 21:13 |
| 26 Sep | 135 | …/SitRep_MVEBDB_135_26_09_2026.pdf | 2026-09-28 05:08 |
| 27 Sep | 136 | …/SitRep_MVEBDB_136_27_09_2026.pdf | 2026-09-29 11:58 |

N-0137 (28 Sep) had not been uploaded as of the 30 Sep listing, so it is the newest missing report. Uploads lag the report date by 1.5–2.5 days.
Other uploads in the same period: the weekly "Répartition hebdomadaire des cas/décès/létalité" profiles (SE28–SE36). These are national multi-disease CNC profiles; SE36 = meeting of 16 Sep.

## Consistency / silent revisions
- **No silent revisions found in 13–27 Sep.** Each day, the change in cumulative confirmed cases equals the stated new confirmed cases in 24h. The change in cumulative deaths equals community deaths plus in-CTE deaths.
- Every day, each province's cumulative change equals its stated new cases, and the province rows sum to the national total.
- The previously held figures still hold exactly: N-0122 = 7,258/3,510 and N-0128 = 7,672/3,699.
- Definitions: "décès communautaires (Swab+)" are corpses sampled after death (post-mortem swabs) that tested positive. They are counted inside the day's new confirmed cases.
  New confirmed deaths = community + intra-CTE.
- No probable cases are reported anywhere. The counts are confirmed-only.
- Ituri carries a row "A ventiler" of 493 CTE deaths not yet assigned to a health zone. It grew from 442 (13 Sep) to 493 (19 Sep) and has stayed frozen at 493 since 20 Sep.
  From 20 Sep onward, Ituri in-CTE deaths are assigned to health zones directly.
- Data-quality flags in N-0136 (27 Sep):
  - The contact-tracing paragraph repeats the 26 Sep provincial figures and contains a literal "[valeur validée]" placeholder.
  - The highlights contain stray editorial text.
  - The key messages give different provincial contact rates (Ituri 71.6 %, NK 74.1 %).
  - The Nord-Kivu lab line reads "18 positifs (18 vivants et 7 décès)".
  - The isolation count is 803 in the text versus 817 in the header.
  - Treat the 27 Sep contact and isolation figures as low quality. The case and death counts are internally consistent.
- N-0126 reports 1,329 validated suspects, likely a typo; the usual daily range is 300–450.

## Weekly aggregates (from cumulative differences)
| | Wk 38 (Mon 14–Sun 20 Sep) | Wk 39 (Mon 21–Sun 27 Sep) | Change |
|---|---|---|---|
| New confirmed cases | 475 | 383 | −19 % |
| New confirmed deaths | 222 (community 136, CTE 86) | 192 (community 123, CTE 69) | −14 % |
| Community (post-mortem) deaths / new cases | 28.6 % | 32.1 % | ↑ |
| Samples tested / positives | 2,642 / 475 (18.0 %) | 2,777 / 383 (13.8 %) | positivity ↓ |
| Alerts | 15,668 | 14,830 | −5 % |
| Contacts followed (mean daily %) | ~85 % | ~79 % | ↓ |
| Recoveries added | +176 | +186 | |

Provincial new confirmed cases (deaths):

| Province | Wk 38 | Wk 39 | Cum 27 Sep (deaths) |
|---|---|---|---|
| Ituri | 288 (139) | 235 (126) | 6,182 (2,848) |
| Nord-Kivu | 144 (65) | 116 (52) | 1,541 (914) |
| Haut-Uélé | 30 (13) | 24 (12) | 335 (140) |
| Tshopo | 11 (4) | 4 (2) | 43 (16) |
| Bas-Uélé | 2 (1) | 3 (0) | 10 (4) |
| Sud-Ubangi | 0 | 1 (0) | 2 (1) |
| Sud-Kivu | 0 | 0 | 3 (1) |
| **Total** | **475 (222)** | **383 (192)** | **8,116 (3,924)**; CFR 48.3 % |

Health zones affected: 63/167 (Dungu, Haut-Uélé, was added on 18 Sep). Seven provinces. 246/3,104 health areas (27 Sep).
There were no new health zones or provinces 19–27 Sep; the 22 Sep Sud-Ubangi case was in the already-affected Bulu HZ.

Health zones with the most new cases, wk 38 → wk 39:
- **Mandima (Ituri) 12 → 61.** Its cumulative went from 59 to 120. On 26 Sep it had 25 new cases, 20 of them community deaths.
- Beni 53 → 56.
- Bunia 79 → 43.
- Rwampara 35 → 25.
- Nia-Nia 30 → 24.
- Komanda 12 → 20.
- Nizi 24 → 16.
- Katwa 21 → 15.
- Oicha 3 → 12.
- Pawa 10 → 12.
- Mongbwalu 26 → 9.
- Mangala 24 → 9.
- Boma Mangbetu 36 → 3.

## Qualitative signals
- **Trend.** Week 39 is about 19 % below week 38, but the daily series is noisy: 40–78 cases per day, with a spike of 78 on 26 Sep driven by Mandima.
  INSP's own wording on 27 Sep: "sans preuve suffisante d'un ralentissement de la transmission".
  Daily positivity ranged 9–18.5 %.
- **The share of community deaths is high and rising.** 26 Sep had 34 community deaths out of 78 cases. In Ituri, 74.1 % of that day's community deaths were in Mandima.
  Ituri's EDS (safe burial) teams repeatedly report 9–25 swab failures a day and 19 unswabbed corpses (27 Sep). The causes are missing supplies and teams in Mandima and Fataki, and family refusals.
  This implies under-ascertainment of deaths.
- **Contact follow-up is declining:** 87–89 % (14–18 Sep) → 74.7–75.9 % (26–27 Sep), with about 31,000 contacts under follow-up. Ring-opening coverage in Ituri is only 31–62 %.
- **Beds.** Nord-Kivu was oversaturated (145–153 %, 13–14 Sep) and then near saturation (95–98 % of 228 beds, 15–20 Sep).
  Capacity then expanded: 308 beds on 21 Sep (CTE Matanda in Katwa opened) and 354 on 24 Sep. Occupancy fell to 63 % (26–27 Sep).
  About 30 % of Nord-Kivu patients are still managed in facilities outside the CTEs, and 13–23 patients are critical at CTE Beni.
  Ituri: 1,015 beds, occupancy falling from 43 % to 36 %. Haut-Uélé: 138 beds, 43–50 %. Isolated patients fell from about 905–938 to 773–817.
- **Geography.** In Sud-Ubangi, the 2nd case (Bulu HZ) was confirmed on 22 Sep and a 12-bed CTE opened at Gwaka. This is the "corridor fluvial" concern.
  Bas-Uélé has sporadic cases (Viadana). Tshopo had no new cases 24–27 Sep, though two confirmed cases who escaped the Mangobo CTE remain at home.
  INSP flags cross-border surveillance with South Sudan. On 26 Sep, a corpse arriving from Uganda was intercepted at the Dele PoC (Rwampara) but was not swabbed.
- **Security.** On about 26 Sep, an armed attack at the Vulemba/Butuhe PoC (Kalunguta, Nord-Kivu) killed a health worker. The Avakubi PoC (Ituri) is closed because of insecurity.
  EDS teams in Beni face insecurity. Nord-Kivu community-engagement (CREC) staff have gone unpaid for more than four months.
- **Vaccination (ERVEBO, used off-label against BDBV with an efficacy study).**
  - Ituri: vaccinating PPL/TPL (front-line and traditional health workers) in Bunia with MSF. Cumulative doses: 96 (23 Sep) → 436 (26 Sep) → 536 (27 Sep).
  - Tshopo: 3,774 (21 Sep) → 4,953 (26 Sep) vaccinated, 42.3 % of the 11,703 target. The frozen stock has run out (0 doses) since about 25 Sep.
    Demand surged after a doctor died on 24 Sep. Three HZs have no doses.
  - Bas-Uélé: 874 → 1,000 vaccinated (7.6 % of 13,202). 500 doses arrived on 27 Sep, and an ultra-cold chain is being installed in Buta.
  - Nord-Kivu: PPL vaccination has not started. 36,070 PPL have been identified and freezers are arriving.
  - Sud-Ubangi: PEP and vaccination experts deployed to Bulu.
  - Treatments: Tshopo reports MBP134 and remdesivir.
- **Recoveries:** cumulative 1,726 (13 Sep) → 1,902 (20 Sep) → 2,088 (27 Sep).
