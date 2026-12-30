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

---

# INSP daily SitReps "MVE BDBV": N-0137 to N-0143 (28 Sep to 4 Oct 2026)

Collected 2026-10-07, using only information published on or before 2026-10-07. Same source and method as above: the WP media and posts listings, then `pdftotext -layout`. October PDFs are under `/2026/10/`.
This time the WP JSON listing and the PDFs downloaded directly, with no bot-check page.

## Citations

| Report date | N° | URL | Uploaded (date_gmt) |
|---|---|---|---|
| 28 Sep | 137 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_137_28_09_2026.pdf | 2026-10-01 04:42 |
| 29 Sep | 138 | …/2026/10/SitRep_MVEBDB_138_29_09_2026.pdf | 2026-10-01 04:43 |
| 30 Sep | 139 | …/2026/10/SitRep_MVEBDB_139_30_09_2026.pdf | 2026-10-02 22:30 |
| 1 Oct | 140 | …/2026/10/SitRep_MVEBDB_140_01_10_2026.pdf | 2026-10-02 22:32 |
| 2 Oct | 141 | …/2026/10/SitRep_MVEBDB_141_02_10_2026.pdf (the PDF title and post title wrongly say "01/10/2026") | 2026-10-04 09:20 |
| 3 Oct | 142 | **Not published.** It is absent from the media and posts listings, and the guessed URL returns 404 (checked 2026-10-07). | — |
| 4 Oct | 143 | …/2026/10/SitRep_MVEBDB_143_04_10_2026.pdf | 2026-10-06 09:23 |

N-0144 (5 Oct) and later were not yet uploaded on 2026-10-07 (404). **The latest available report date is 4 Oct (N-0143).** Uploads still lag the report date by 1.5–2.5 days.

Other uploads in the period:
- The weekly CNC profiles SE37 (uploaded 2026-10-04 09:12) and SE38 (uploaded 2026-10-05 15:10, three byte-identical copies `-1/-2/-3`; meeting of 30 Sep).
- The SE38 Ebola slides add two points:
  - Testing coverage of suspects stayed **below 75 % over the last 21 days**, and **Nord-Kivu tested less than a quarter of its suspects**.
  - DHIS2-Tracker positivity among suspects is about 30 %, with a falling trend. Two new health-worker (PPL) infections were reported in Ituri (17–23 Sep).
  - National vaccinated count: 6,726 (127 % of a 5,272 pre-registered target).

## Consistency / silent revisions
- **The national and provincial series is internally consistent from 27 Sep to 2 Oct.**
  - Each day, the change in cumulative cases equals the stated new cases, and the change in cumulative deaths equals community plus CTE deaths.
  - Each province's change equals its stated new cases and deaths, and the provinces sum to the national total.
  - The national isolation census equals the sum of the provincial counts given in the text, and the samples total equals the sum of the provincial lab lines.
- **3 Oct (N-0142) is missing.** Values are derived from N-0143's cumulative minus N-0143's 24-hour new counts:
  - **8,544 cases / 4,114 deaths. That implies +102 cases and +34 deaths on 3 Oct**: Ituri +57/+19, NK +39/+13, HU +5/+2, Tshopo +1/0.
  - The implied health-zone changes add up consistently: Mandima +20, Katwa +15, Bunia +10, Beni +9, Rwampara +8, Mambasa +4, Mabalako +4.
  - The community/CTE split, samples and alerts for 3 Oct are unknown. 102 is the highest daily count since mid-Sep.
  - It may partly be catch-up. Nothing in N-0143 says so, and it explicitly reports only 59 new cases for its own day.
- **Silent health-zone re-attribution of Ituri deaths between Bunia and Rwampara. Province totals are unaffected.**
  - 29 Sep: Bunia +4 deaths against 7 stated; Rwampara +4 against 1.
  - 30 Sep: Rwampara's cumulative deaths *fell* from 369 to 366; Bunia +10 against 7 stated.
  - 1 Oct: Bunia +1 against 6; Rwampara +6 against 1.
  - This likely reflects CTE location versus residence. Health-zone death series for Bunia and Rwampara are unreliable day to day.
- "A ventiler" is still frozen at 493.
- Other data-quality flags:
  - N-0138: the Haut-Uélé alert table is all zeros. The key message says contacts were "supérieur" (78.7 vs 73.5) when they actually fell from 82.0.
  - N-0139: only 57.9 % of alerts were verified.
  - N-0140: the alerts table gives 2,441 versus 2,402 in the text.
  - N-0141: the title has the wrong date and the security section is empty.
  - N-0143: the header repeats the stale "nouvelle ZS Alimbongo" text. Bas-Uélé isolation jumps to 52, from 16 on 2 Oct (about 6 admissions), which is implausible and probably a typo.
  - Haut-Uélé census missing on 28 Sep; its psychosocial-support (SMSPS) data from Pawa are not transmitted.

## Daily series (21 Sep–4 Oct)

| Date | Cum cases | Cum deaths | New cases | New deaths (community/CTE) | Samples | Positivity | Contacts % | Isolated |
|---|---|---|---|---|---|---|---|---|
| 21 Sep | 7,773 | 3,759 | 40 | 27 (14/13) | 384 | 10.4 % | 84.5 | 839 |
| 22 Sep | 7,820 | 3,779 | 47 | 20 (13/7) | 328 | 14.3 % | 78.3 | 885 |
| 23 Sep | 7,890 | 3,799 | 70 | 20 (11/9) | 453 | 15.5 % | 83.4 | 893 |
| 24 Sep | 7,946 | 3,833 | 56 | 34 (23/11) | 446 | 12.6 % | 79.2 | 848 |
| 25 Sep | 7,989 | 3,852 | 43 | 19 (10/9) | 474 | 9.1 % | 77.8 | 828 |
| 26 Sep | 8,067 | 3,901 | 78 | 49 (34/15) | 422 | 18.5 % | 74.7 | 773 |
| 27 Sep | 8,116 | 3,924 | 49 | 23 (18/5) | 270 | 18.1 % | 75.9 | 817 |
| 28 Sep | 8,171 | 3,954 | 55 | 30 (17/13) | 380 | 14.5 % | 82.0 | 759 |
| 29 Sep | 8,224 | 3,982 | 53 | 28 (22/6) | 328 | 16.2 % | 78.7 | 851 |
| 30 Sep | 8,300 | 4,018 | 76 | 36 (28/8) | 474 | 16.0 % | 80.6 | 842 |
| 1 Oct | 8,376 | 4,042 | 76 | 24 (19/5) | 452 | 16.8 % | 81.3 | 869 |
| 2 Oct | 8,442 | 4,080 | 66 | 38 (22/16) | 323 | 20.4 % | 73.1 | 846 |
| 3 Oct* | 8,544 | 4,114 | 102 | 34 (?) | ? | ? | 73.8 | ? |
| 4 Oct | 8,603 | 4,148 | 59 | 34 (23/11) | 331 | 17.8 % | 79.7 | 896 |

*Derived; N-0142 not published.

## Weekly aggregates
| | Wk 39 (Mon 21–Sun 27 Sep) | Wk 40 (Mon 28 Sep–Sun 4 Oct) | Change |
|---|---|---|---|
| New confirmed cases | 383 | **487** (incl. 102 derived for 3 Oct) | **+27 %** |
| New confirmed deaths | 192 (community 123, CTE 69) | **224**: 6 known days give community 131, CTE 59; 3 Oct's 34 unsplit | +17 % |
| Community deaths / new cases | 32.1 % | 34.0 % (6 known days) | ↑ |
| Samples / positives | 2,777 / 383 (13.8 %) | 2,288 / 385 over 6 days (16.8 %) | positivity ↑ |
| Alerts | 14,830 | 14,205 (6 days) | ~flat per day |
| Contacts seen (mean daily %) | ~79 % | 78.5 % (range 73.1–82.0) | ~flat |
| Recoveries added | +186 | +147 | |

Week 41 has no data yet. N-0144 (5 Oct) was not published by 7 Oct.

Provincial new confirmed cases (deaths):

| Province | Wk 39 | Wk 40 | Cum 4 Oct (deaths) |
|---|---|---|---|
| Ituri | 235 (126) | 268 (120), +14 % | 6,450 (2,968) |
| Nord-Kivu | 116 (52) | **188 (91), +62 %** | 1,729 (1,005) |
| Haut-Uélé | 24 (12) | 24 (12) | 359 (152) |
| Tshopo | 4 (2) | 7 (1) | 50 (17) |
| Bas-Uélé | 3 (0) | 0 | 10 (4) |
| Sud-Ubangi | 1 (0) | 0 | 2 (1) |
| Sud-Kivu | 0 | 0 | 3 (1) |
| **Total** | **383 (192)** | **487 (224)** | **8,603 (4,148)**; CFR 48.2 % |

Nord-Kivu reported more new cases than Ituri on 2 Oct (33 vs 28) and 4 Oct (33 vs 23). Ituri's share of new cases fell from 65 % (28 Sep) to 39 % (4 Oct).
Over the six known days, positivity was 17.7 % in Ituri (211/1,192) and 16.3 % in NK (149/913).

Health zones affected:
- 64/167 since 2 Oct: **new HZ Alimbongo (Nord-Kivu, southern Lubero territory), 4 cases and 2 deaths at first report.** NK is now at 17/34 HZ.
- Kayna (also southern Lubero) rose from 1 to 3 cases on 2 Oct, with 2 deaths. Seven provinces; 246 health areas, unchanged.
- 39 HZ reported at least one case in wk 40: Ituri 17, NK 15, HU 5, Tshopo 2.

Health-zone new cases, wk 39 → wk 40 (wk 40 = cum 4 Oct − cum 27 Sep):
- Ituri:
  - **Bunia 43 → 74.**
  - Mandima 61 → 56, including +20 on 3 Oct.
  - Rwampara 25 → 35.
  - Mangala 9 → 19.
  - Nia-Nia 24 → 18.
  - Nizi 16 → 14.
  - Lita 11.
  - Mongbwalu 9 → 9.
  - Komanda 20 → 8.
  - Mambasa 8.
  - Bambu 6.
  - Kilo 3.
  - Gethy 2.
  - Nyankunde 2.
  - Fataki, Lolwa and Rimba 1 each.
- Nord-Kivu:
  - Beni 56 → 56.
  - **Katwa 15 → 41.**
  - Butembo 23.
  - Musienene 16, including 10 on 4 Oct.
  - Mabalako 15.
  - Kalunguta 7.
  - Oicha 12 → 5.
  - Vuhovi 5.
  - Masereka, Mutwanga and Alimbongo 4 each.
  - Kyondo 3.
  - Kayna and Biena 2 each.
  - Lubero 1.
- Haut-Uélé:
  - Pawa 12 → 10.
  - Wamba 7.
  - Boma Mangbetu 3 → 4.
  - Rungu 2.
  - Isiro 1.
- Tshopo: Makiso-Kisangani 4, Mangobo 3.

## Qualitative signals
- **Trend.** Week 40 is up 27 % on week 39, driven by Nord-Kivu (Katwa, Butembo, Beni, Musienene, Mabalako) and by Bunia and Mandima in Ituri.
  - INSP's wording every day: "Une transmission communautaire active et soutenue demeure observée" in Ituri, NK and HU. It notes an "accalmie" only in Tshopo (from 30 Sep).
  - Positivity rose from 13.8 % to 16.8 %, while samples per day were roughly stable.
- **Under-ascertainment.**
  - Community (post-mortem swab+) deaths are about 34 % of new cases.
  - Unswabbed bodies in Ituri: 19 (28 Sep), 15 (29 Sep), "others" (30 Sep), 27 (1 Oct), 10 (2 Oct). The reasons given are missing supplies and teams in Mandima and family refusals.
  - Tshopo had 5 unswabbed bodies (4 Oct). There were swab failures in Boma Mangbetu (2, community resistance), and Bas-Uélé reports community death alerts as "faible et tardive".
  - The safe-burial (EDS) completion rate in Ituri is 62–88 %. Ring opening is 42–62 % in Ituri and 48 % in NK on 4 Oct.
  - SE38: suspect testing coverage was below 75 %, and below 25 % in NK.
- **Contact follow-up** stayed at 73–82 % (mean 78.5 %), with about 30–32.7 k contacts under follow-up. NK is worst: 60.2 % on 2 Oct and 76.8 % on 4 Oct.
  - Validated suspects fell to 256 on 4 Oct, the lowest, against 334–514 earlier in the week. Alerts on 4 Oct were the lowest at 1,991. This may be a weekend or reporting effect.
- **Isolation census:** 759 → 896 (4 Oct), including the doubtful Bas-Uélé figure of 52.
  - Ituri: 372–398 patients, 37–39 % bed occupancy, 27–39 critical.
  - NK: 360–383 patients, 223–271 of them in standard (normé) facilities, so about 30 % are still outside CTEs. Occupancy 63–72 %, 15–21 critical at CTE Beni.
  - HU: 69–74 patients, about 50 % occupancy. Tshopo: 4–20 patients, 13–65 %.
  - Ituri lacks capacity at the Mambasa, Kilo, Mangala, Mandima and Lolwa CTEs, and 40 patients there have no food provision (4 Oct).
- **Security.**
  - 4 Oct report: health screening at the Zunguluka PoC (Mambasa, Ituri) has been halted since 3 Oct 15:00 after an attack attributed to ADF/NALU.
  - Unidentified armed men tried to burn the PoC Maboya under construction, on the Butembo axis. The threat against all Butembo-axis PoCs persists.
  - The PoC Butuhe has been non-functional since the 26 Sep attack.
  - 1 Oct: a family tried to forcibly take a confirmed body from the HGR Beni morgue.
  - 28 Sep: PCI activities suspended in Nizi because of insecurity.
  - 2 Oct: ring teams on strike in Bunia. Community hostility persists in Gbonzunzu (Pawa) and resistance in Mangala, Fataki, Bambu and Rwampara.
- **Cross-border and geography.**
  - The standing key message is "Poursuivre la surveillance transfrontalière avec le Soudan du Sud". Dungu (HU, on the South Sudan border) is unchanged at 1 case.
  - The Ituri HZs on the Uganda border (Aru, Ariwara, Mahagi, Tchomia, Kambala) had no new cases in wk 40.
  - Mutwanga (Rwenzori, NK, near the Uganda border) had +4 in wk 40.
  - Southward NK spread: the new HZ Alimbongo plus Kayna (+2) push the front from Butembo/Lubero towards Rutshuru/Goma.
  - Sud-Ubangi (borders CAR and Rep. Congo) has had no new case since 22 Sep. Its contacts under follow-up dropped from 98 to 44, and it keeps the "corridor fluvial" message.
  - Bas-Uélé (borders CAR) had no new cases. It holds 16 suspects in transit centres (CTs) in Poko, Bondo, Limba and Koteli (2 Oct), and 7 alerts at the Sukisa and Koteli PoCs were invalidated.
  - Ituri PoCs intercepted travellers coming from Musienene and Beni (NK) at Mabakese (Mambasa), and a corpse from HGR Mandima.
- **Health workers.** Two confirmed health workers in Tshopo (28 Sep) were neither vaccinated nor on PEP. A health worker was infected in Ganga (Bas-Uélé). Tshopo facilities show low staff vaccination, from 15.8 % to 33 %.
- **Vaccination (ERVEBO).**
  - Ituri: cumulative 602 (28 Sep) → 731 → 817 (30 Sep), then halted by a stock-out. On 4 Oct it was still suspended pending national EPI supply.
  - Tshopo: stock-out, then 600 doses arrived (4 Oct) with 9,400 more announced.
  - Bas-Uélé: 1,019 → 1,280 vaccinated (9.7 % of 13,202). Compassionate vaccination started in Aketi and Viadana.
- **Recoveries:** 2,088 (27 Sep) → 2,235 (4 Oct).

# N-0144 to N-0149 (5–10 Oct 2026), collected 2026-10-14

Listing: `https://insp.cd/wp-json/wp/v2/media?per_page=30&orderby=date&order=desc&media_type=application`, read 2026-10-14 00:07 UTC. PDFs downloaded directly with curl (no bot check). Parsed with `pdftotext -layout`.

| Report date | N° | URL | Uploaded (UTC) |
|---|---|---|---|
| 5 Oct | 144 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_144_05_10_2026-2.pdf (only the `-2` file is listed) | 2026-10-07 11:19 |
| 6 Oct | 145 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_145_06_10_2026.pdf | 2026-10-08 02:31 |
| 7 Oct | 146 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_146_07_10_2026.pdf (re-uploaded as `…-1.pdf` 2026-10-11 14:27, byte-identical md5 fe929f94…) | 2026-10-09 16:33 |
| 8 Oct | 147 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_147_08_10_2026.pdf | 2026-10-11 14:29 |
| 9 Oct | 148 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_148_09_10_2026.pdf | 2026-10-11 14:31 |
| 10 Oct | 149 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_149_10_10_2026.pdf | 2026-10-11 22:55 |

N-0150 (11 Oct) was not uploaded by the cutoff. Also new: the weekly CNC profile SE39 (`Repartition_hebdomadaire_des_cas_deces_letalite_SE39_2026.pdf`, uploaded 2026-10-12 08:14).

## Consistency
- Every day 5–10 Oct: Δcumulative cases = stated 24 h new cases; Δcumulative deaths = community (swab+) + intra-CTE deaths; provinces sum to the national totals and each province's Δcumulative equals its 24 h count (checked by script).
- No silent revisions of the 4 Oct anchor (N-0144 builds on 8,603 / 4,148).
- Health-zone cumulative changes 4→10 Oct sum to +375 (= national).
- Completeness flags: on 8 and 10 Oct alerts came from only four provinces; on 10 Oct contact follow-up covers only the provinces that transmitted (15,672/19,346). Case and death counts are complete on their face (all affected provinces appear in Tableau 1 every day).

## Daily series
| Date | Cum cases | Cum deaths | New cases | New deaths (comm/CTE) | Samples | Positivity | Contacts % |
|---|---|---|---|---|---|---|---|
| 5 Oct | 8,665 | 4,178 | 62 | 30 (20/10) | 311 | 19.9% | 80.4 |
| 6 Oct | 8,728 | 4,205 | 63 | 27 (17/10) | 523 | 12.0% | 82.0 |
| 7 Oct | 8,787 | 4,242 | 59 | 37 (26/11) | 393 | 15.0% | 80.0 |
| 8 Oct | 8,845 | 4,275 | 58 | 33 (14/19) | 390 | 14.9% | 83.5 |
| 9 Oct | 8,914 | 4,315 | 69 | 40 (30/10) | 431 | 16.0% | 83.1 |
| 10 Oct | 8,978 | 4,336 | 64 | 21 (13/8) | 445 | 14.3% | 81.0 (partial) |

5–10 Oct (Mon–Sat): 375 cases (62.5/day), 188 deaths (31.3/day); 2,493 samples, positivity 15.0%; community deaths 120 = 32% of new cases.
7 days 4–10 Oct: 434 cases, 222 deaths. Previous 7 days (27 Sep–3 Oct): 477, 213.

## Provinces, 4→10 Oct (6 days) vs epi week 40 (7 days)
- Ituri +189 (31.5/day; wk40 268 = 38.3/day) — down 18% per day.
- Nord-Kivu +154 (25.7/day; wk40 188 = 26.9/day) — flat.
- Haut-Uélé +20 (3.3/day; wk40 24 = 3.4/day) — flat; Wamba +11.
- Tshopo +9 (wk40 7). Bas-Uélé +3 (wk40 0), incl. new HZ **Dakwa** (8 Oct) → 65/167 HZ, Bas-Uélé 4/11 HZ.
- Sud-Kivu, Sud-Ubangi 0.

## Health zones, 4→10 Oct
Mandima +64 (wk40 56 in 7 days), Beni +49, Bunia +33 (wk40 74), Nizi +23, Katwa +23 (wk40 41), Rwampara +17, Butembo +17, Mabalako +16, Nia-Nia +13, Wamba +11, Kalunguta +8, Oicha +8, Pawa +8, Mutwanga +7, Bambu +6, Lubero +6, … Fataki +1, Alimbongo +1, Dakwa +1 (new).

## Response notes (from the narrative sections)
- Ituri PPL vaccination and the cross-immunity study remain suspended awaiting Ervebo (every report 6–10 Oct). Bas-Uélé provincial Ervebo stock exhausted (0 doses, 8–9 Oct). Haut-Uélé PPL vaccination launched 8 Oct (399 of 500 doses used by 10 Oct). Tshopo received 600 doses.
- Safe and dignified burials (EDS): Ituri 57.6–78% of alerts realised; 32 failures on 8 Oct from refusals at Bambu, Mambasa, Mangala, Fataki, Mandima. Nord-Kivu 9 Oct: of 87 expected deaths 50 EDS, 36 bodies swabbed, 37 carried to next day; 10 Oct: of 101 expected, 53 EDS, 64 swabbed, 48 carried over. Tshopo 7 Oct: 3 of 8 bodies swabbed.
- Mambasa suspect not referred for lack of CTE beds (9 Oct); in Ituri on 10 Oct only 1 of 5 validated PoC alerts was referred (patients refused transfer).
- 5 Oct: a corpse arriving from Uganda intercepted at a Tchomia PoC (Lake Albert), swab result pending (not reported positive in later SitReps through 10 Oct).
- Isolation census 945–950 (8–10 Oct); cumulative recovered 2,320 → 2,356.

## 11 Oct (N-0150) — headline only, via the press
N-0150 is not on insp.cd at the cutoff. Its headline (9,066 cases / 4,381 deaths, "dernier rapport de situation" of INSP) was published on 13 Oct by Reuters FR (Boursorama), AP (Al Jazeera; AP FR via Noovo gives "88 nouveaux cas") and CIDRAP (verified directly 14 Oct). 9,066 − 8,978 = 88 = AP's daily count, so these are the 11 Oct figures. Derived 11 Oct: +88 cases, +45 deaths. Epi week 41 (5–11 Oct): **463 cases, 233 deaths** (wk40: 487, 224).

# N-0150 to N-0157 (11–18 Oct 2026), collected 2026-10-21

Listing: `https://insp.cd/wp-json/wp/v2/media?per_page=40&orderby=date&order=desc&media_type=application`, read 2026-10-21 00:10 UTC (`search=MVEBDB` gives the same files). Newest upload is N-0157 at 2026-10-19 20:11. Direct URLs for N-0158 (19 Oct), N-0159 (20 Oct) and the SE41 profile all return 404. PDFs were downloaded with curl and parsed with `pdftotext -layout`. Press searches found no figures newer than N-0157.

| Report date | N° | URL | Uploaded (UTC) |
|---|---|---|---|
| 11 Oct | 150 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_150_11_10_2026.pdf | 2026-10-14 08:13 |
| 12 Oct | 151 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_151_12_10_2026.pdf | 2026-10-14 08:16 |
| 13 Oct | 152 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_152_13_10_2026.pdf | 2026-10-15 16:38 |
| 14 Oct | 153 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_153_14_10_2026.pdf | 2026-10-16 06:50 |
| 15 Oct | 154 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_154_15_10_2026.pdf | 2026-10-17 10:53 |
| 16 Oct | 155 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_155_16_10_2026.pdf | 2026-10-18 08:21 |
| 17 Oct | 156 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_156_17_10_2026.pdf | 2026-10-19 08:58 |
| 18 Oct | 157 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_157_18_10_2026.pdf | 2026-10-19 20:11 |

Also new: the weekly CNC profile SE40 (`Repartition_hebdomadaire_des_cas_deces_letalite_SE40_2026.pdf`, uploaded 2026-10-19 08:04, meeting of 14 Oct). It covers 4–10 Oct: 434 cases vs 477 the week before, 222 vs 213 deaths, matching our series. No new information.

## Consistency
- **N-0150 confirms the press-derived headline.** It gives 9,066 cases and 4,381 deaths, with +88 cases and 45 deaths (37 community + 8 in CTE). The headline-only row has been replaced. Tableau 1 misprints the total as 9 065 and Haut-Uélé as 382; Tableau 2 and the HZ sum give 383 and 9,066. The header also repeats "Date du rapport : 12 octobre".
- **Silent revision on 12 Oct (−1).** Ituri reads 6,734, but 6,695 + 40 = 6,735. Adja HZ went from 12 to 11. National 9,144 = 9,066 + 79 − 1. No other revisions were found.
- All other days: Δcumulative cases = stated 24 h count, and Δdeaths = community + CTE deaths. Provinces sum to the national totals. Tableau 2 HZ rows sum to the province totals, except that the Wanie-Rukula (Tshopo, 1 case) row is missing on 14 and 18 Oct while the province total still includes it.
- Over 11→18 Oct, HZ changes sum to +486 = 9,552 − 9,066. The stated 24 h counts for 12–18 Oct sum to 487.
- **N-0155 (16 Oct).** The lab section lists 455 samples and 65 positives; the 2 Nord-Ubangi positives are not in it, and no national positivity is stated. The headline mistypes the date as "16 septembre".
- **Completeness.** Sud-Ubangi alerts were ND on 12, 16, 17 and 18 Oct, and Sud-Kivu did not transmit on 13 Oct. Contact follow-up only covers the provinces that transmitted. Rungu HZ did not report contacts on 14 Oct. Tshopo/Bafwasende vaccination data have been missing for four days (16–18 Oct). Ituri vaccination data for the day were not transmitted on 16 and 18 Oct.
- No statement about lab backlogs or delays in any report. Upload lag stays around 1.5–2.5 days after the report date.

## Daily series
| Date | N° | Cum cases | Cum deaths | New cases | New deaths (comm/CTE) | Samples | Positivity | Contacts seen/listed (%) | Isolated | Cum recovered |
|---|---|---|---|---|---|---|---|---|---|---|
| 11 Oct | 150 | 9,066 | 4,381 | 88 | 45 (37/8) | 423 | 20.8% | 21,512/27,043 (79.5) | 895 | 2,389 |
| 12 Oct | 151 | 9,144 | 4,410 | 79 | 29 (18/11) | 419 | 18.9% | 25,469/32,811 (77.6) | 899 | 2,418 |
| 13 Oct | 152 | 9,212 | 4,441 | 68 | 31 (20/11) | 394 | 17.3% | 26,870/32,864 (81.8) | 903 | 2,448 |
| 14 Oct | 153 | 9,277 | 4,478 | 65 | 37 (22/15) | 506 | 12.8% | 25,956/33,264 (78.0) | 924 | 2,486 |
| 15 Oct | 154 | 9,348 | 4,510 | 71 | 32 (18/14) | 462 | 15.4% | 27,976/35,306 (79.2) | 916 | 2,507 |
| 16 Oct | 155 | 9,415 | 4,536 | 67 | 26 (18/8) | 455 | (14.7%*) | 26,216/33,125 (79.1) | 916 | 2,522 |
| 17 Oct | 156 | 9,455 | 4,561 | 40 | 25 (9/16) | 411 | 9.7% | 28,144/35,162 (80.0) | 925 | 2,530 |
| 18 Oct | 157 | 9,552 | 4,602 | 97 | 41 (30/11) | 500 | 19.4% | 25,164/32,744 (76.9) | 937 | 2,550 |

\*Positivity for 16 Oct is computed as 67/455; it is not stated in the report.

The 24 h new-case counts above come from the reports. Alerts received were 2,503 / 3,100 / 3,140 / 4,048 / 3,779 / 3,320 / 2,659 / 3,244. Validated suspects were 334 / 522 / 513 / 612 / 545 / 530 / 458 / 474.

**Epi week 42 (12–18 Oct):** 486 net new cases (487 stated), 221 deaths (135 community / 86 CTE). That is 3,147 samples at 15.5% positivity. Community deaths were 28% of new cases.
**Epi week 41 (5–11 Oct):** 463 cases, 233 deaths, 2,916 samples at 15.9% positivity.
**Change:** cases +5%, deaths −5%. The week ends on a high point: 17 Oct was 40 (the lowest) and 18 Oct was 97 (the highest since the 102 derived for 3 Oct).

## Provinces: week 42 (12–18 Oct) vs week 41 (5–11 Oct), cases / deaths
- **Ituri:** 265 / 118 vs 245 / 131. The 266 stated counts include the −1 Adja revision.
- **Nord-Kivu:** 173 / 84 vs 182 / 87. Daily counts were 27, 25, 28, 22, 14, 9, then 48 on 18 Oct.
- **Haut-Uélé:** 32 / 15 vs 24 / 10. Wamba +21.
- **Tshopo:** 14 / 3 vs 9 / 5. Bafwasende +10, including 7 on 15 Oct at 43.8% positivity.
- **Nord-Ubangi (new, 8th province):** 2 / 1, both on 16 Oct in HZ Wapinda (66/178 HZ).
- Bas-Uélé, Sud-Kivu and Sud-Ubangi: 0. Bas-Uélé is still at 13 with 0 positives from about 15–27 samples a day.

## Health zones, 11→18 Oct (cum differences)
Mandima +79, Beni +66, Bunia +63, Rwampara +35, Mambasa +31, Wamba +21, Katwa +16, Vuhovi +16 (15 on 18 Oct alone), Butembo +15, Nizi +14, Mangala +12, Mabalako +12, Oicha +10, Bafwasende +10, Komanda +9, Kalunguta +9, Musienene +9, Lita +7, Kyondo +7, Lubero +7, Isiro +6, Nia-Nia +4, Pawa +4, Aru +3, Mongbwalu +3, Masereka +3, Kabondo +3, Bambu +2, Wapinda +2 (new), then single cases. Adja −1 (revision).
- 11 Oct: Bunia 20, Mandima 18, Beni 16.
- 18 Oct: Beni 18, Vuhovi 15, Bunia 14.
- Mandima led on 14–17 Oct (+21, +18, +14). Mambasa had +15 on 13 Oct.

## Response notes
- **Ervebo vaccination.**
  - Ituri received 5,900 doses from the national EPI on 12 Oct, ending the suspension of health-worker (PPL) vaccination. Cumulative PPL vaccinated: 938 → 1,007 → 1,033 → 1,120 → 1,260 (17 Oct), with 2 serious AEFIs.
  - Nord-Kivu PPL vaccination was launched at HGR Beni on 16 Oct with 600 doses. Cumulative: 62 → 192 → 322, against a Beni target of 7,105 and a provincial target of 36,070.
  - Haut-Uélé: cumulative 589, with 1,000 more doses ordered.
  - Bas-Uélé: stock was at 0 until 500 doses arrived on 18 Oct; coverage is 11.4%.
  - Ituri is preparing the TUMAINI trial of a BDBV-specific candidate vaccine for new contacts (briefing in Rwampara on 18 Oct).
- **Safe burials and swabbing.**
  - Ituri EDS completion was 80.9%, 70.8%, 69.9%, 62.7%, 59.6%, 83.1% and 57.9%. Unswabbed bodies: 21/90 (15 Oct), 17/92, 14/79, 16/67 (18 Oct). There were 32 failures on 13 Oct from resistance at Bambu, Nia-Nia, Tchomia, Mangala and Mandima.
  - Nord-Kivu carried 40–50 EDS over to the next day every day: 45, 41, 50 pending for lack of family consent, 45, 44, 47, 40. On 14–15 Oct, 55–63% of alerted deaths occurred in non-dedicated health facilities.
- **Contact tracing.** Overall follow-up stayed at 77–82%. Bunia is very low (24.9–27.7% on 16–18 Oct, about 3,600 contacts). Manguredjipa was 0/215 on 17 Oct. Nord-Kivu has about 1,750 contacts never seen (Beni about 1,450).
- **Insecurity and refusals.**
  - Bafwasende (Tshopo): a patient's body was seized from a Red Cross EDS team on 14 Oct, and threats against teams block investigation of cases 65–70.
  - Beni: decontamination teams were attacked in Butsili and Butanuka on 18 Oct. Community resistance is reported in Katwa, Beni, Butembo and Kalunguta.
  - Haut-Uélé: the Wamba sub-coordination moved to the Bolebole-Mambati "resistance zone", and teams were refused access to a church in Isiro.
  - PoC Butuhe has been closed since 26 Sep and PoC Avakubi is down because of insecurity.
  - Validated PoC suspects in Ituri keep refusing transfer.
  - A health-worker strike over unpaid wages hit Bunia HZ (14 Oct), and PoC PK12 Isiro staff are on strike.
- **Cross-border.** On 13 Oct a body from Arua (Uganda) was intercepted at PoC Sans Plainte (Ariwara) and swabbed; no positive result was reported later. Bodies were also intercepted at Kavimvira (Sud-Kivu) PoE on 16–17 Oct.
- **Capacity.** Nord-Kivu suspect beds were 95–99% full (164/165 on 13–14 Oct). CTE beds rose from 374 to 392 with the Musienene CTE, planned for 15 Oct. Over 120–140 patients were managed outside CTE/CT. Ituri occupancy was 33–41%, with critical patients rising from 41 to 59 by 18 Oct.
- **Health workers.** 20 of Tshopo's 63 cases are health workers (12 Oct). Two PPL were infected among Nord-Kivu's 27 cases of 12 Oct, and one in Buta.
- **Recoveries:** 2,389 → 2,550. Isolation census: 895 → 937.

# N-0158 to N-0164 (19–25 Oct 2026), collected 2026-10-28

Listing: `https://insp.cd/wp-json/wp/v2/media?per_page=50&search=SitRep_MVEBDB&orderby=date` (also `search=MVEBDB`, and the unfiltered media listing after 2026-10-19), read 2026-10-28 00:10 UTC. All seven daily reports for epi week 43 are on insp.cd. Newest upload is N-0164 (25 Oct) at 2026-10-27 08:09. Direct URLs for 26 Oct (N-0165) and 27 Oct return 404. PDFs were downloaded with curl and parsed with `pdftotext -layout`; Tableau 2 HZ rows were parsed by script and compared day to day.

| Report date | N° | URL | Uploaded (UTC) |
|---|---|---|---|
| 19 Oct | 158 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_158_19_10_2026.pdf | 2026-10-21 05:05 |
| 20 Oct | 159 | https://insp.cd/wp-content/uploads/2026/10/SITREP_MVEBDB_159_20_10_2026.pdf | 2026-10-21 21:06 |
| 21 Oct | 160 | https://insp.cd/wp-content/uploads/2026/10/SITREP_MVEBDB_160_21_10_2026.pdf | 2026-10-24 08:30 |
| 22 Oct | 161 | https://insp.cd/wp-content/uploads/2026/10/SITREP_MVEBDB_161_22_10_2026.pdf | 2026-10-24 10:55 |
| 23 Oct | 162 | https://insp.cd/wp-content/uploads/2026/10/SITREP_MVEBDB_163_23_10_2026.pdf | 2026-10-25 10:11 |
| 24 Oct | 163 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_163_24_10_2026.pdf | 2026-10-26 06:34 |
| 25 Oct | 164 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_164_25_10_2026.pdf | 2026-10-27 08:09 |

- An identical copy of N-0160 was also uploaded as `SITREP_MVEBDB_160_21_10_2026-1.pdf` (08:30:56, same MD5).
- The 23 Oct file is named "163", but the document itself is SitRep N°162.
- Also new: the weekly CNC profile SE41 (`Repartition_hebdomadaire_des_cas_deces_letalite_SE41_2026.pdf`, uploaded 2026-10-24 18:13, meeting of 21 Oct). Its Ebola block repeats the 17 Oct SitRep figures (9,455 / 4,561), so it adds nothing.
- Upload lag was about 1.5 days for 19 Oct and 2.5–3 days for 21–22 Oct (uploaded together on 24 Oct), then back to about 1.5 days for 23–25 Oct.
- Press: actualite.cd (27 Oct, https://actualite.cd/2026/10/27/rdc-lepidemie-debola-depasse-les-10-000-cas-confirmes-pres-de-4-900-morts) and the ECDC update of 27 Oct (https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-10-27) both report 10,060 / 4,887 for 25 Oct. No figures for 26 or 27 Oct were found by the cutoff.

## Consistency
- **Silent revision on 21 Oct: −10 cases, −1 death, all in Nord-Kivu/Beni.**
  - The stated count for the day was +71, but the cumulative rose only 9,704 → 9,765 (+61).
  - Nord-Kivu shows 2,163, but 2,146 + 27 = 2,173. Beni went 553 → 552 although 9 new Beni cases were stated, so 10 cases were removed.
  - Deaths: 4,687 + 41 = 4,728 against 4,727 shown. Nord-Kivu deaths went 1,199 → 1,210 (+11) although 12 were stated.
  - The same report misprints the Nord-Kivu HZ count as 16/34 and the national total as 63/167; the HZ rows did not change. The 23 Oct report misprints Bas-Uélé as 3/11.
- **All other days:**
  - Δcumulative cases = stated 24 h count, and Δdeaths = community + CTE deaths.
  - Provinces sum to the national totals, and Tableau 2 HZ rows sum to the province totals, including Wanie-Rukula, which is present every day this week.
- Over 18→25 Oct, HZ changes sum to +508 = 10,060 − 9,552. The stated 24 h counts sum to 518; the 10-case difference is the 21 Oct Beni revision.
- **Lab totals.** The lab lines sum to the stated sample totals every day except 23 Oct (435 listed against 450 stated; positivity 60/450 = 13.3%). On 24 Oct Tshopo is missing from the lab section.
- **Completeness: provinces not transmitting.**
  - Alerts:
    - Sud-Ubangi: ND on 19, 21, 22, 23 and 24 Oct.
    - Nord-Ubangi: ND on 21, 22, 23 and 25 Oct.
    - Tshopo and Bas-Uélé: ND on 24 Oct.
    - **Ituri: ND on 25 Oct**, so 25 Oct alerts (1,839) and contacts (16,205/19,853) exclude Ituri and are not comparable with earlier days.
  - Care data:
    - Haut-Uélé: not received on 20 Oct, and the 24 Oct paragraph is copied from 23 Oct.
    - Nord-Kivu: completeness was 86% on 19 Oct, 93% on 20 Oct and 79% on 21 Oct.
  - The Ituri and Nord-Kivu PCI/EDS sections are missing on 25 Oct.
  - Bafwasende HZ could not transmit data on 25 Oct after attacks.
  - The 24 Oct vaccination paragraph is a verbatim copy of 23 Oct.
- **Contact denominators jump around.** The Nord-Kivu list shrank from 19,410 (21 Oct) to 11,203 (22 Oct), then rose to 17,828 (23 Oct). The Ituri list was 6,879 on 20 Oct and about 10,000–14,000 on other days. The national follow-up % is driven by these list changes.
- **Possible backlog.** On 23 Oct, Nord-Kivu had 626 of 2,074 alerts unverified (972 carried over from the previous day) and 85 suspects not investigated. On 25 Oct, 107 suspects were not investigated (100 of them in Nord-Kivu). This came just before Nord-Kivu's 39 (24 Oct) and 58 (25 Oct) cases.

## Daily series
| Date | N° | Cum cases | Cum deaths | New cases | New deaths (comm/CTE) | Samples | Positivity | Contacts seen/listed (%) | Isolated | Cum recovered |
|---|---|---|---|---|---|---|---|---|---|---|
| 19 Oct | 158 | 9,637 | 4,646 | 85 | 44 (29/15) | 514 | 16.5% | 24,679/31,725 (77.8) | 1,029 | 2,574 |
| 20 Oct | 159 | 9,704 | 4,687 | 67 | 41 (23/18) | 462 | 14.5% | 24,017/30,130 (79.7) | 1,041 | 2,595 |
| 21 Oct | 160 | 9,765 | 4,727 | 71 (net 61) | 41 (23/18) (net 40) | 580 | 12.3% | 28,615/33,736 (84.8) | 1,091 | 2,618 |
| 22 Oct | 161 | 9,816 | 4,757 | 51 | 30 (12/18) | 545 | 9.4% | 25,005/28,067 (89.1) | 1,130 | 2,635 |
| 23 Oct | 162 | 9,876 | 4,803 | 60 | 46 (31/15) | 450* | 13.3% | 32,023/36,218 (88.4) | 1,018 | 2,646 |
| 24 Oct | 163 | 9,964 | 4,841 | 88 | 38 (26/12) | 512 | 17.2% | 32,697/37,552 (87.1) | 1,008 | 2,670 |
| 25 Oct | 164 | 10,060 | 4,887 | 96 | 46 (40/6) | 479 | 20.1% | 16,205/19,853 (81.6)** | n/s | 2,684 |

\*Lab lines for 23 Oct sum to 435. \*\*Ituri is not included on 25 Oct.

The 24 h new-case counts above come from the reports. Alerts received were 3,184 / 3,856 / 3,210 / 3,104 / 4,068 / 3,023 / 1,839 (the last without Ituri). Validated suspects were 556 / 663 / 481 / 451 / 549 / 424 / 249.

**Epi week 43 (19–25 Oct):** 508 net new cases (518 stated), 285 net deaths (286 stated: 184 community / 102 CTE). That is 3,542 samples at 14.6% positivity (518/3,542). Community deaths were 35.5% of stated new cases.
**Epi week 42 (12–18 Oct):** 486 cases, 221 deaths, 3,147 samples at 15.5% positivity. Community deaths were 28% of new cases.
**Change:** cases +4.5% net (+6.6% stated), deaths +29%.
- The week was U-shaped: 85, 67, 71, 51, 60, then 88 and 96.
- Positivity fell from 16.5% to 9.4% (22 Oct), then climbed to 20.1% (25 Oct).
- 25 Oct pushed the cumulative past 10,000.
- On 25 Oct, 40 of 46 deaths were community deaths, and in Nord-Kivu 27 of 58 positives were post-mortem.

## Provinces: week 43 (19–25 Oct) vs week 42 (12–18 Oct), cases / deaths (net cumulative change)
- **Ituri:** 251 / 153 vs 265 / 118. Cases −5%, deaths +30%. Daily counts were 43, 37, 40, 27, 28, 44, 32.
- **Nord-Kivu:** 225 / 117 vs 173 / 84. Stated cases were 235, the difference being the −10 Beni revision. Cases +30%, deaths +39%. Daily counts were 33, 29, 27, 20, 29, 39, 58. Nord-Kivu exceeded Ituri on 23 Oct (29 vs 28) and 25 Oct (58 vs 32).
- **Haut-Uélé:** 21 / 13 vs 32 / 15. Daily counts were 6, 0, 4, 4, 2, 5, 0; Wamba +14 and Pawa +5.
- **Tshopo:** 10 / 2 vs 14 / 3. There were 6 cases on 25 Oct (Kabondo 5, Tshopo HZ 1) at 31.6% positivity, after Tshopo did not report on 24 Oct. Bafwasende did not report on 25 Oct.
- **Nord-Ubangi:** 1 / 0 vs 2 / 1. One more Wapinda case on 19 Oct brings it to 3. Twelve samples (10 from Wapinda) were en route to Gbadolite on 24 Oct, and both confirmed cases escaped isolation.
- Bas-Uélé (13), Sud-Kivu (3) and Sud-Ubangi (2): 0. No new province and no new HZ this week (66/178).

## Health zones, 18→25 Oct (cum differences)
Beni +97 (net of −10 revision; deaths +63), Mandima +96 (deaths +65), Bunia +54, Mabalako +25, Oicha +22, Mutwanga +20, Butembo +20, Rwampara +18, Katwa +17, Wamba +14, Lita +13, Aru +13, Nizi +12, Kalunguta +11, Mambasa +9, Tchomia +9, Nia-Nia +7, Kabondo +7, Lubero +6, Pawa +5, Komanda +5, Musienene +5, Mangala +5, Rimba +3, then 1–2 each in Mongbwalu, Nyankunde, Tshopo, Bambu, Isiro, Vuhovi, Bafwasende, Kyondo, Wapinda, Mahagi and Rungu.
- Vuhovi had 15 cases on 18 Oct but only +1 since.
- Beni was 35 on 25 Oct alone. Mandima was 10, 15, 18, 7, 15, 20, 11.
- The Nord-Kivu outer zones are rising: Mabalako 75 → 100, Oicha 52 → 74, Mutwanga 24 → 44.

## Response notes
- **Safe burials and swabbing.**
  - Ituri EDS completion was 73.9%, 62.8%, 58.6%, 61.8%, 66.2% and 71.8% (19–24 Oct). Unswabbed bodies: 18/104, 18/71 and 20/70 (19–21 Oct). There were 21–23 EDS failures a day, with resistance in Bambu, Mangala, Fataki and Mandima.
  - Nord-Kivu carried 44, 57, 45 and 50 EDS over to the next day, mostly for lack of family consent.
  - Tshopo: 9 bodies were unswabbed on 20 Oct, and families took bodies (case no.71).
  - Haut-Uélé: a body was removed by the family at CH Libiki, and EDS was refused at Boma Mangbetu and Legu.
  - Bas-Uélé did no EDS all week.
  - Post-mortem share of positives was high in Nord-Kivu: 17/29 (23 Oct), 14/39 and 27/58 (25 Oct).
- **Contact tracing.**
  - Bunia was at 38.8% (19 Oct). Nia-Nia was 54–70%, Lita 32.5–70.7% and Bambu 28% (22 Oct).
  - Kayna 0/330 and Manguredjipa 0/71 were not seen on 24 Oct; Beni was about 71%.
  - Suspects not investigated: 23, 7, 12, 41, 100, 49 and 107.
  - Bas-Uélé did not transfer any validated suspects (18–26 a day).
- **Insecurity and attacks.**
  - Bafwasende (Tshopo): repeated assaults and threats, and **a nurse was killed by the population (reported 25 Oct)**, which stopped the HZ's data transmission. Confirmed cases are at large: case no.53, 4 escaped from CT Bafwasende, and 4 refusing hospitalisation.
  - Buta road (Tshopo): a RECO's house was burned at PK15 and response teams were attacked.
  - Musienene: a decontamination team narrowly escaped an attack at PS Kitaviro.
  - Ituri: insecurity in 17 AS of Mambasa and Mandima, PoC Avakubi down, and screening refusals at PoC Pluto (30%) and Nzebi (39%).
  - Nord-Kivu: PoC Butuhe has been closed since 26 Sep.
- **Capacity.**
  - Nord-Kivu suspect beds were 86.5% → 90.6% → 90.1% → 84.9% → 91.7% → 97.9% (188/192, 24 Oct). Between 107 and 177 patients were managed outside CTE/CT. Overall occupancy reached 87.8% on 25 Oct, with 495 admissions.
  - Ituri occupancy was 38–49%, with 57–64 critical patients.
  - Bas-Uélé: 3/3 confirmed beds full and 86–118 suspects isolated in health facilities with no food.
  - Nord-Ubangi has no CTE or isolation site.
- **Health workers.** Two PPL were infected at Mabalako (20 Oct), a CTE Météo nurse (Tshopo) was confirmed on 23 Oct, and one PPL was confirmed in Wamba.
- **Vaccination and trials.**
  - Ituri: Ervebo PPL vaccination paused on 19 Oct pending research-committee validation, then resumed. Cumulative: 1,311 → 1,502 → 1,613, with 5 serious AEFIs.
  - **TUMAINI trial (Ervebo, Phase 2/3, contacts) launched in Bunia on 23 Oct.**
  - Nord-Kivu: PPL cumulative reached 600/7,105, and the stock was exhausted on 20 Oct.
  - Haut-Uélé: PPL vaccination halted because the generator for the UCC freezers broke down.
  - Bas-Uélé: 1,500 → 1,735 of 13,202.
- **Cross-border.**
  - Sud-Kivu: 3 bodies repatriated from Burundi and Kinshasa arrived at Kavimvira PoE on 20 Oct without a swab, and another from Burundi on 21 Oct.
  - A positive child's body from Mutwanga was found in a bus at PoC Foner Kasindi (Uganda border axis) on 22 Oct.
  - External (ECDC 21 and 27 Oct):
    - **Nigeria:** one case reported 20 Oct, a traveller from Uganda (Uganda's health minister says she had been in DRC). Onset 7 Oct, she sought care in Abuja on 11 Oct, 53 contacts, evacuated to Geneva on 26 Oct.
    - **Kenya:** 9 confirmed / 2 deaths as of 26 Oct. The index case was a Kenyan resident of DRC who travelled via Uganda on 3 Oct; the secondary cases are family members and 4 HCWs, and the last case was reported 20 Oct.
    - **Uganda:** no new cases; 60 contacts of the Kenya index case completed follow-up on 25 Oct, and new border restrictions are in place.
  - ECDC says the outbreak is "probably larger than reported".
- **Recoveries:** 2,550 → 2,684. Isolation census: 937 → 1,130 (22 Oct) → 1,008 (24 Oct).

# N-0165 to N-0171 (26 Oct–1 Nov 2026), collected 2026-11-04

Listing: `https://insp.cd/wp-json/wp/v2/media?per_page=60&orderby=date&order=desc&media_type=application`, read 2026-11-04 through Playwright (the bot check cleared on its own), then PDFs fetched with curl and the session cookies, parsed with `pdftotext -layout`. Tableau 2 HZ rows parsed by script and compared day to day (25 Oct N-0164 re-downloaded as the baseline). All seven daily reports for epi week 44 are on insp.cd. **The newest upload is N-0171 (1 Nov) at 2026-11-03 09:41 UTC. N-0172 (2 Nov) is not in the listing, and guessed URLs return 404** (`2026/11/SitRep_MVE_RDC_N_172_02-11-2026.pdf`, `…/final_draft_SitRep_MVE_RDC_N_172_02-11-2026.pdf`). So there is no partial week 45 from INSP. A press search (actualite.cd, Radio Okapi) found no 2 Nov figures either.

| Report date | N° | URL | Uploaded (UTC) |
|---|---|---|---|
| 26 Oct | 165 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_165_26_10_2026.pdf | 2026-10-28 07:09 |
| 27 Oct | 166 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_166_27_10_2026_VF.pdf | 2026-10-28 21:06 |
| 28 Oct | 167 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_167_28_10_2026_VF.pdf | 2026-10-30 07:01 |
| 29 Oct | 168 | https://insp.cd/wp-content/uploads/2026/10/final_draft_SitRep_MVEBDB_168_29_10_2026.pdf | 2026-10-30 19:19 |
| 30 Oct | 169 | https://insp.cd/wp-content/uploads/2026/10/final_draft_SitRep_MVE_RDC_N_169_30-10-2026.pdf | 2026-10-31 23:27 |
| 31 Oct | 170 | https://insp.cd/wp-content/uploads/2026/11/final_draft_SitRep_MVE_RDC_N_170_31-10-2026.pdf | 2026-11-02 05:19 |
| 1 Nov | 171 | https://insp.cd/wp-content/uploads/2026/11/SitRep_MVE_RDC_N_171_01-11-2026_1.pdf | 2026-11-03 09:41 |

- The file naming changed from 29 Oct ("final_draft_…", then "SitRep_MVE_RDC_N_…"). The 1 Nov file carries a `_1` suffix, and the un-suffixed URL returns 404.
- Upload lag was about 1.3–2 days, the same as before.
- Also new: the weekly CNC profile SE42 (`Repartition_hebdomadaire_des_cas_deces_letalite_SE42_2026.pdf`, uploaded 2026-10-30 07:23, meeting of 28 Oct).
  - Its Ebola block repeats N-0163 (24 Oct: 9,964 / 4,841) and gives 18–24 Oct = 509 cases / 280 deaths.
  - It adds an **EpiEstim HZ table** (21-day window to 18 Oct): Beni Rt 1.02, Bunia 0.94, Mandima 0.95, Rwampara 0.82, Katwa 0.93. Rt > 1 with P > 90%: Bafwasende 1.96, Aru 2.16, Mutwanga 1.49, Mambasa 1.37, Oicha 1.34, Vuhovi 1.42, Kabondo 1.67.
  - On children: under-5s were 27% of confirmed deaths, and 93.5% of under-5 deaths were community deaths.
  - Line-list deaths were −32% versus the SitRep, which shows recent line-list entry is incomplete.
- The INSP reports do **not** mention a Nord-Kivu (Beni-Butembo-Lubero) health-worker strike. The strikes they do name are Tshopo (from 27 Oct), Bas-Uélé (from 29 Oct, a province-wide "grève sèche" of nurses by 1 Nov), Ituri CTE Kasenyi (30 Oct–1 Nov) and Haut-Uélé PoC Magambe (1 Nov). Indirect NK signals in the same window:
  - NK alerts fell to 1,216 (29 Oct) and 1,111 (1 Nov), from about 1,900–2,100.
  - NK care-data completeness was 71% (31 Oct) and 79% on 1 Nov, when Butembo, Beni and Musienene were missing.
  - NK contact follow-up was 79% (Beni 64.7%).
  - A web search found no press confirmation of the NK strike by the cutoff.

## Consistency
- **Silent case addition on 28 Oct: +3 cases in Nord-Ubangi (new HZ Yakoma).**
  - Stated new cases were 78, but the cumulative went 10,193 → 10,274 (+81).
  - Nord-Ubangi went 3 → 6 with 0 stated new cases, because a new HZ row "Yakoma 3 / 0 deaths" appeared.
  - The HZ count rose 66 → 67/178 (Nord-Ubangi 2/11) while the text says "aucune nouvelle zone de santé". The other provinces reconcile exactly. The Yakoma cases have no lab line and no narrative mention, and NU alerts were "ND" all week.
- **Ituri death harmonisation on 30 Oct (N-0169), silently reversed on 31 Oct (N-0170).**
  - N-0169 says a 29 Oct reconciliation between the data-management pillar and SGI Ituri moved Ituri deaths "de 3436 à 3750". Ituri is then 3,769 after the day's 19, and the national total is **5,372** (CFR 51.6%).
  - On the continuing series it would be 5,026 + 32 = 5,058, so the jump is +314.
  - In N-0169 the "A ventiler" row (493 CTE deaths) disappears. Ituri HZ cases are reshuffled within an unchanged provincial total of 7,380: Bunia 1,990 → 1,873, Rwampara 1,197 → 1,267, Mangala 396 → 443, Lita 326 → 292, Nia-Nia 340 → 368, Bambu 220 → 243, Mongbwalu 717 → 695, Fataki 84 → 94, Nyankunde 139 → 154.
  - HZ deaths rise sharply: Nizi 308 → 494, Bunia 686 → 938, Bambu 49 → 121, Nia-Nia 197 → 259.
  - **N-0170 goes back to the pre-harmonisation series without comment.** Deaths are 5,103 = 5,026 + 32 + 45, Ituri is 3,483 = 3,436 + 19 + 28, the "A ventiler" 493 row is back, and the HZ rows continue the 29 Oct values (for example Bunia 1,990 + 9 + 8 = 2,007), yet the harmonisation footnote is kept.
  - Against the published N-0169, the 31 Oct change is −269 deaths (45 − 314). N-0171 continues the old series (5,126).
  - **Treat 5,372 as an outlier, not a level shift. Expect a possible future upward step of about 300 Ituri deaths** if the harmonised series is adopted. The harmonised Ituri CFR would be about 51% instead of 47%.
- **All other days:**
  - Δcumulative cases = stated 24 h count, and Δdeaths = community + CTE deaths.
  - Province rows sum to the national totals.
  - Tableau 2 HZ rows sum to the province totals every day, including the harmonised N-0169.
  - HZ day-to-day changes equal the stated HZ new counts. On the pre-harmonisation series, 29 Oct → 31 Oct HZ changes equal the 30 + 31 Oct stated counts.
- **Week:** 26 Oct → 1 Nov HZ changes sum to +472 cases and +239 deaths (= 10,532 − 10,060 and 5,126 − 4,887). Stated 24 h counts sum to 469 / 239. The 3-case difference is Yakoma.
- **Lab.** Lab lines sum to the stated sample totals every day (383, 474, 488, 430, 439, 421, 464). The 26 Oct positivity is stated as 21.4%, but 81/383 = 21.1%. From 30 Oct, NK positives are phrased "retenus par la surveillance", with 38 follow-up re-samples reported separately.
- **Data gaps and quality issues:**
  - Nord-Ubangi alerts are ND every day. Sud-Ubangi alerts are ND on 27, 29 and 31 Oct.
  - Wamba contacts were not transmitted on 28 Oct and 1 Nov.
  - The 1 Nov Ituri contact figures (13,768/15,155) are a verbatim copy of 30 Oct. The Bas-Uélé contact list fell from 695 to 4.
  - Haut-Uélé care data are missing on 29 Oct and 1 Nov. Haut-Uélé PCI came from only 4/7, 5/7 and 3/7 HZ.
  - Tshopo: Bafwasende response is suspended since 24 Oct, the province had 0 cases on 30 Oct, 31 Oct and 1 Nov on 6–9 samples a day, and there is a strike, so these zeros are likely under-ascertainment.
  - The 31 Oct Figure 1 caption still reads "19 octobre".

## Daily series
| Date | N° | Cum cases | Cum deaths | New cases | New deaths (comm/CTE) | Samples | Positivity | Contacts seen/listed (%) | Isolated | Cum recovered |
|---|---|---|---|---|---|---|---|---|---|---|
| 26 Oct | 165 | 10,141 | 4,928 | 81 | 41 (28/13) | 383 | 21.1% | 29,528/34,935 (84.5) | 999 | 2,708 |
| 27 Oct | 166 | 10,193 | 4,960 | 52 | 32 (20/12) | 474 | 11.0% | 32,930/38,538 (85.4) | 936 | 2,749 |
| 28 Oct | 167 | 10,274 | 4,992 | 78 (net 81, +3 Yakoma) | 32 (18/14) | 488 | 16.0% | 31,489/36,095 (87.2) | 1,052 | 2,766 |
| 29 Oct | 168 | 10,351 | 5,026 | 77 | 34 (20/14) | 430 | 17.9% | 31,573/37,367 (84.5) | 1,101 | 2,788 |
| 30 Oct | 169 | 10,414 | 5,372* | 63 | 32 (23/9) | 439 | 14.4% | 32,306/37,674 (85.8) | 1,002 | 2,803 |
| 31 Oct | 170 | 10,467 | 5,103 | 53 | 45 (26/19) | 421 | 12.6% | 31,621/36,517 (86.6) | 980 | 2,824 |
| 1 Nov | 171 | 10,532 | 5,126 | 65 | 23 (20/3) | 464 | 14.0% | 30,362/36,126 (84.0)** | 961 | 2,834 |

\*Harmonised Ituri deaths. On the continuing series the 30 Oct total is 5,058, and N-0170 reverted to it. \*\*The Ituri component is copied from 30 Oct.

- Alerts received were 4,203 / 3,990 / 3,743 / 2,790 / 3,802 / 3,246 / 2,758.
- Validated suspects were 581 / 632 / 611 / 413 / 465 / 506 / 342.
- Suspects not investigated were 24 / 18 / 10 / 4 / 99 (86 NK) / 12 / 5.

## Weekly aggregates: epi week 44 (Mon 26 Oct–Sun 1 Nov) vs week 43 (19–25 Oct)
| | Wk 43 | Wk 44 | Change |
|---|---|---|---|
| New confirmed cases (net Δcum) | 508 | 472 | −7.1% |
| New confirmed cases (stated 24 h) | 518 | 469 (+3 Yakoma unstated) | −9.5% |
| New confirmed deaths | 285 net (286 stated: 184 community / 102 CTE) | 239 (155 community / 84 CTE) | −16% |
| Community deaths / stated new cases | 35.5% | 33.0% | ↓ |
| Samples / positivity | 3,542 / 14.6% | 3,099 / 15.1% (469/3,099) | samples −12.5% |
| Alerts received | 22,284 (25 Oct excludes Ituri) | 24,532 | +10% |
| Validated suspects / not investigated | 3,373 / 339 | 3,550 / 172 | |
| Contacts followed (mean daily %) | ~84.1% | ~85.4% (84.0–87.2%), lists 34.9–38.5k | flat |
| Recoveries added | +134 | +150 | |
| Isolation census, end of week | 1,008 (24 Oct) | 961 | |

- **Trend within the week:** 81, 52, 78, 77 in the first four days (288), then 63, 53, 65 (181 in three days, mean 60/day against 72/day before).
- Deaths fell to 23 on 1 Nov, with only 3 CTE deaths.
- The headline 1 Nov anchor is **10,532 cases / 5,126 deaths** (CFR 48.7%), with the harmonisation caveat above.

## Provinces: week 44 vs week 43, cases / deaths (net cumulative change)
- **Ituri:** 220 / 122 vs 251 / 153. Cases −12%, deaths −20%. Daily counts were 36, 31, 40, 28, 34, 32, 19 (1 Nov is the lowest Ituri day in the recent series). Ituri's share of new cases was 46.6%.
- **Nord-Kivu:** 209 / 102 vs 225 / 117 (235 stated). Cases −7%, deaths −13%. Daily counts were 36, 16, 30, 45, 25, 18, 39. NK exceeded Ituri on 29 Oct (45 vs 28) and 1 Nov (39 vs 19), and was 44.3% of the week.
- **Haut-Uélé:** 31 / 15 vs 21 / 13, cases +48%. Daily counts were 6, 2, 6, 3, 4, 3, 7. The increase was in Wamba +14, Pawa +7, Isiro +6 and Rungu +3, and positivity was 15–46%.
- **Tshopo:** 9 / 0 vs 10 / 2. Daily counts were 3, 3, 2, 1, 0, 0, 0 (Kabondo +4, Makiso-Kisangani +4, Tshopo HZ +1). Bafwasende was +0 while its response was suspended.
- **Nord-Ubangi:** +3 (Yakoma, a new HZ, silent). **Bas-Uélé (13), Sud-Kivu (3), Sud-Ubangi (2):** 0.
- One new HZ this week (Yakoma), bringing the total to 67/178. No new province.

## Health zones, 25 Oct → 1 Nov (cum differences, continuing series; cases / deaths)
- **Nord-Kivu:**
  - Beni +99 / +59 (daily 22, 2, 16, 16, 13, 13, 17)
  - Mutwanga +22 / +2 (11 on 1 Nov alone)
  - Oicha +19 / +6
  - Katwa +17 / +11
  - Mabalako +16 / +3 (6 on 27 Oct, 9 on 29 Oct)
  - Butembo +12 / +7
  - Kalunguta +9 / +7
  - Musienene +5, Masereka +4, Lubero +2, Biena +2, Kyondo +1, Alimbongo +1
  - Vuhovi 0 (+1 death)
- **Ituri:**
  - Bunia +63 / +37
  - Mandima +58 / +29 (13, 10, 16, 3, 4, 9, 3; week 43 was +96)
  - Mambasa +22 / +20 (week 43 +9)
  - Rwampara +19 / +14
  - Nizi +16 / +6
  - Mangala +11 / +4
  - Lita +9 / +3
  - Mongbwalu +5, Nia-Nia +5, Nyankunde +3, Rimba +3, Bambu +2, Kilo +2, Lolwa +1, Tchomia +1
- **Haut-Uélé:** Wamba +14 / +8, Pawa +7, Isiro +6, Rungu +3, Boma Mangbetu +1.
- **Compared with week 43:** Beni is flat (+97 → +99) and Bunia is up (+54 → +63). Mandima is down sharply (+96 → +58). Mambasa (+9 → +22) and Mutwanga (+20 → +22, with a late spike) are rising. Mabalako (+25 → +16) and Butembo (+20 → +12) are down.

## Response notes
- **Strikes and pay:**
  - **Tshopo:** health-worker strike plus attacks on teams from 27 Oct. Contact follow-up was 44.5–73%. The strike is cited daily.
  - **Bas-Uélé:** provider strike from 29 Oct, which paralysed Buta, Ganga and Viadana (no EDS, no rings). By 1 Nov it was a province-wide "grève sèche" of nurses, and PoC completeness fell to 45%.
  - **Ituri:** CTE Kasenyi not reporting because of a strike (30 Oct–1 Nov). PoC September salaries are unpaid.
  - **Haut-Uélé:** Pawa PCI supervisors refuse to work (unpaid), and PoC Magambe is stopped by the strike.
  - Bas-Uélé PoC staff threaten to strike.
- **Insecurity:**
  - **Tshopo/Bafwasende:**
    - Response suspended since 24 Oct.
    - CTE Bafwasende building burned (30 Oct; "by youth pressure groups", 31 Oct).
    - 2 escaped confirmed cases are still at large.
    - 22 PPL interrupted prophylaxis.
    - A confirmed case at Rekapi refuses transfer, and his identity has been passed to security services.
  - **Nord-Kivu:** PoC Maboya (Kalunguta) hut burned on the night of 29–30 Oct, PoC Butuhe has been closed since 26 Sep, threats on the Butembo axis continue, and EDS/PCI teams need escorts in Beni (Bundji, Masiani, Benengule).
  - **Ituri:** gunfire stopped screening at PoC Iga Barrière (Nizi) on 1 Nov, and PoC Avakubi is still down.
  - **Haut-Uélé:** the Bolebole community (Pawa/Wamba) refuses PoCs and threatens staff.
- **EDS and swabbing:**
  - **Ituri:**
    - EDS completion was 54.8%, 61.1%, 71.0%, 69.1%, 72.3%, 72.5% and 67.1% of alerts.
    - There were 11–16 swab failures a day (17–22%).
    - Resistance in Bambu, Mangala and Mandima.
  - **Nord-Kivu:** carried 37–48 EDS over to the next day (38 of 48 in Beni on 31 Oct).
  - **Tshopo:** 7/10, 9/10 and 6/6 bodies unswabbed (26–28 Oct), then no EDS done on 29 Oct.
  - **Bas-Uélé:** no EDS all week.
  - **Post-mortem share of positives:** NK Beni had 11 of 13 positives dead on 31 Oct. Haut-Uélé had 4/6 (28 Oct) and 3/4 (30 Oct).
- **Capacity:**
  - **Nord-Kivu:** CTE/CT occupancy was 90.2%, 88.5%, 86.3%, 87.3%, 88.0% and 87.3%, then 85.4% after beds rose from 410 to 424. Between 143 and 188 patients were managed outside CTE/CT.
  - **Ituri:** occupancy 34–41%, with 32–40 critical patients, a persistent blood stock-out (need estimated at 4,900 units/month), and up to 14 patients unfed at Mandima.
  - **Bas-Uélé:** 38–124 suspects isolated in ESS with no CTE and no food. Buta CTE is 50% built.
  - Tshopo CTE Météo was at 39–61%.
- **Vaccination:**
  - **Ituri:** PPL cumulative 1,748 → 2,448 (+96, +112, +134, +233 a day), with none on 1 Nov. There are 5 serious AEFIs, and the TUMAINI, Partners, EBO-PEP and Oracle trials are ongoing.
  - **Nord-Kivu:** received 2,000 Ervebo doses (2,600 cumulative). Beni PPL vaccinated: 800 → 1,000 → 1,191 of 7,105, and an ultra-cold chain was activated (MSF France).
  - **Bas-Uélé:** 1,735 → 1,972 of 13,202, and 500 doses arrived on 31 Oct for Bili.
  - **Haut-Uélé:** PPL vaccination stopped (generator failure).
- **Other:**
  - Intra-Action Review held in Kisangani, 29–31 Oct.
  - The Tshopo lab is close to running out of the EVD buffer, and 2 Radione modules are down. One of 5 Radi-One machines at Isiro is down.
  - Sud-Kivu Kavimvira PoE received repatriated bodies from Burundi: 2 secured on 27 Oct, 1 unswabbed on 28 Oct and 3 unswabbed on 31 Oct.
  - Zongo (Sud-Ubangi) had 3 alerts transferred to HGR on 29 Oct.

## Update collected 2026-11-11: N-0172..N-0179

Listing: `https://insp.cd/wp-json/wp/v2/media?search=SitRep&per_page=30&orderby=date` (plus `search=MVE`, `search=hebdomadaire`, and an unfiltered `per_page=100&after=2026-11-01` listing), read 2026-11-11 with plain curl. PDFs parsed with `pdftotext -layout`. Tableau 2 HZ rows parsed by script and compared day to day, with N-0171 (1 Nov) re-downloaded as the baseline. **N-0172 (2 Nov) was never published.** It is not in any listing, and guessed URLs return 404 (`2026/11/final_draft_SitRep_MVE_RDC_N_172_02-11-2026.pdf`, `…/SitRep_MVE_RDC_N_172_02-11-2026.pdf`, `…/SitRep_MVE_RDC_N172_02-11-2026.pdf`, `…_1.pdf`, `…_vf.pdf`, `…_corrige.pdf`, `SitRep_MVEBDB_172_02_11_2026.pdf`). **The newest upload is N-0179 (9 Nov) at 2026-11-10 21:50 UTC.** N-0180 (10 Nov) returns 404 under both guessed name patterns.

| Report date | N° | URL | Uploaded (UTC) |
|---|---|---|---|
| 2 Nov | 172 | not published (404) | — |
| 3 Nov | 173 | https://insp.cd/wp-content/uploads/2026/11/final_draft_SitRep_MVE_RDC_N_173_03-11-2026.pdf | 2026-11-05 07:16 |
| 4 Nov | 174 | https://insp.cd/wp-content/uploads/2026/11/final_draft_SitRep_MVE_RDC_N_174_04-11-2026.pdf | 2026-11-06 10:27 |
| 5 Nov | 175 | https://insp.cd/wp-content/uploads/2026/11/final_draft_SitRep_MVE_RDC_N_175_05-11-2026.pdf | 2026-11-07 07:24 |
| 6 Nov | 176 | https://insp.cd/wp-content/uploads/2026/11/SitRep_MVE_RDC_N176_06-11-2026_vf.pdf | 2026-11-08 15:49 |
| 7 Nov | 177 | https://insp.cd/wp-content/uploads/2026/11/SitRep_MVE_RDC_N177_07-11-2026_final_corrige.pdf | 2026-11-09 05:17 |
| 8 Nov | 178 | https://insp.cd/wp-content/uploads/2026/11/SitRep_MVE_RDC_N178_08-11-2026_corrige.pdf | 2026-11-10 07:53 |
| 9 Nov | 179 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N179_09-11-2026_corrige.pdf | 2026-11-10 21:50 |

- **Naming:** the `final_draft_…_N_17x` pattern runs to N-0175. After that the names are `SitRep_MVE_RDC_N17x_…_vf / _final_corrige / _corrige`, and N-0179 is just `SitRep_N179_…`.
- **Upload lag:** 1.5–2.5 days for most reports. N-0179 went up after about 1.9 days.
- **Weekly CNC profile SE43** (`Repartition_hebdomadaire_des_cas_deces_letalite_SE43_2026.pdf`, uploaded 2026-11-10 08:48). Despite the "SE43" label, its Ebola block uses N-0170 (31 Oct: 10,467 / 5,103), with the line list dated 1 Nov. Contents:
  - **Top 5 HZ over the 21 days 11–31 Oct**, with the change against the previous 21 days:
    - Beni 261 (+56%)
    - Mandima 248 (+37%)
    - Bunia 195 (+23%)
    - Rwampara 72 (−15%)
    - Mambasa 60 (+200%)
    - National total: 1,489, +14%.
  - **EpiEstim Rt, 21-day window 5–25 Oct:**
    - Beni 1.16 [1.02–1.31], P(Rt>1) 99%
    - Mandima 1.08 [0.93–1.25], 84%
    - Bunia 1.06 [0.89–1.26], 75%, with a growth rate r = 0.081/day (doubling in about 9 days)
    - Rwampara 1.10 [0.89–1.33], 82%, doubling in about 10 days
    - Mambasa 1.27 [0.88–1.72], 91%
  - **Other HZ with Rt > 1:**
    - Aru 2.98 [1.86–4.40], doubling in 5 days, 17 cases
    - Kabondo 2.38, 12 cases
    - Mutwanga 1.76 [1.27–2.34]
    - Oicha 1.39
    - Vuhovi 1.37
    - Bafwasende 1.27
    - Isiro 1.27
    - Mabalako 1.25
    - Nyankunde 1.20
    - Wamba 1.07
  - **7-day projections** ("cas att. 7 j"): Beni 118, Bunia 109, Mandima 95, Rwampara 77. Realised over 2–8 Nov: Beni +103, Bunia +35, Mandima +79, Rwampara +16, so Bunia and Rwampara came in far below projection.
  - **Deaths:** under-5s were 25.8% of confirmed deaths in the 21 days to 1 Nov (28.4% in the previous 21 days), and 94.8% of under-5 deaths were community deaths. Community deaths by HZ: Beni 114 (27%), Bunia 63, Mandima 46.
  - **Line list vs SitRep:** line-list deaths were −21% against the SitRep, so line-list entry is lagging. On the SitRep, deaths for 11–31 Oct vs 20 Sep–10 Oct were 767 vs 637 (+20%).
  - **Lab:** 3,114 tests in 7 days, 16.1% positive. 21-day positivity: Ituri 16.3%, NK 14.6%, HU 18.2%, Tshopo 17.9%.
  - **Contacts SE44:** 129,514 seen of 155,684 listed (83.2%), with 7,139 released and 36,660 still under follow-up.
  - No SE44 or SE45 profile on site (both return 404).

## Consistency
- **No re-adoption of the Ituri harmonisation.** Ituri deaths go 3,492 (1 Nov) → 3,532 → 3,541 → 3,565 → 3,584 → 3,594 → 3,613 → 3,628 (9 Nov), with no ~314 jump. The "A ventiler" row (493) is kept every day, and the national total continues the old series (5,387 on 9 Nov). The harmonised level would be about 5,700.
- **The missing N-0172 (2 Nov) can be inferred only by difference.** N-0173 vs N-0171 is +136 cases / +72 deaths, and N-0173 states 62 / 34, so 2 Nov ≈ **74 cases / 38 deaths**:
  - By province: Ituri 31 / 24, NK 39 / 13, Tshopo 2 / 1 (Kabondo), Nord-Ubangi 2 / 0 (Wapinda 3 → 5), HU 0 / 0.
  - Recoveries for 2 Nov: +25.
  - The 2 NU cases have no lab line and NU alerts were ND, so they may be a silent addition rather than 2 Nov cases (same pattern as Yakoma on 28 Oct).
- **Biena row error on 3 Nov, corrected on 4 Nov.**
  - On 3 Nov, NK's 22 Beni cases and 10 deaths were entered on the Biena row: Biena 26 → 48 with 22 stated, while Beni rose +17 with 0 stated, which is 2 Nov.
  - On 4 Nov, Biena went back to 26 / 9, and Beni rose +38 / +17 against 16 / 7 stated.
  - The province total was unaffected.
- **3–9 Nov otherwise reconciles exactly:**
  - Δcumulative = the stated 24 h count every day, and Δdeaths = community + CTE deaths.
  - Province rows sum to the national totals, and HZ changes equal the stated HZ counts.
  - The only stated new HZ-level case outside the main provinces was Yakoma +1 on 6 Nov.
  - Tshopo deaths with no case: 1 CTE death on 3 Nov (Kabondo, an old case) and 1 on 6 Nov (Makiso, an old case).
- **Recoveries reconcile:** 2,834 → 2,881 (+47 over 2 days) → 2,888 → 2,912 → 2,935 → 2,940 → 2,951 → 2,990.
- **The lab sums break down from 6 Nov:**
  - 3 Nov: 441 = 202 + 202 + 8 + 17 + 12 ✓
  - 4 Nov: 526 ✓
  - 5 Nov: 454 ✓ (NK 232 analysed of 279 received)
  - 6 Nov: stated 456, but the lab lines are Ituri 327 + NK 298 + HU 29 + Tshopo 6 + BU 28 = 688. The NK lab line says "14 confirmed" while the table says 24.
  - 7 Nov: the draft literally reads "423 (À l'équipe : Q2)", while the lines sum to 584.
  - 8 Nov: stated 614. The Ituri and NK lab lines are copied from 7 Nov (279 samples, "14 alive / 10 dead", NK 279/276 at 4.3%).
  - 9 Nov: 557 stated vs 556 summed.
  - **Treat positivity from 6 Nov on as unreliable.**
- **Draft and copy artefacts:**
  - N-0176 repeats N-0175's care paragraph ("341 / 595 la veille", 184 outside CTE) and its vaccination cumulatives (Ituri 3,023, NK 2,266).
  - N-0177 was published with editorial comments ("À l'équipe : …") on samples, Ituri isolation arithmetic, NK admissions (81 ≠ 6 + 73) and missing vaccination figures. Its PoE section copies 6 Nov.
  - The N-0179 isolation headline of 651 (966 the day before) is inconsistent with 364 Ituri and 535 NK patients in beds.
  - N-0179 Tableau 4 rows are mislabelled ("Nord Ubangi 267/263" = the previous Bas-Uélé values).
- **Week:** 1 Nov → 8 Nov HZ changes sum to +458 cases and +228 deaths (= 10,990 − 10,532 and 5,354 − 5,126). Stated counts for 3–8 Nov sum to 384 / 190, which leaves 74 / 38 for the unpublished 2 Nov.

## Daily series
| Date | N° | Cum cases | Cum deaths | New cases | New deaths (comm/CTE) | Samples | Positivity | Contacts seen/listed (%) | Isolated | Cum recovered |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 Nov | 172 | (10,606)* | (5,164)* | (74, implied) | (38, implied) | ND | ND | ND | ND | (2,859) |
| 3 Nov | 173 | 10,668 | 5,198 | 62 | 34 (18/16) | 441 | 14.1% | 33,281/39,667 (83.9) | 1,056 | 2,881 |
| 4 Nov | 174 | 10,741 | 5,230 | 73 | 32 (23/9) | 526 | 13.8% | 30,882/37,364 (82.7) | 1,026 | 2,888 |
| 5 Nov | 175 | 10,803 | 5,267 | 62 | 37 (22/15) | 454 | 13.7% | 31,419/38,054 (82.6) | 1,020 | 2,912 |
| 6 Nov | 176 | 10,879 | 5,302 | 76 | 35 (22/13) | 456** | 16.7% | 24,930/33,053 (75.4) | 1,016 | 2,935 |
| 7 Nov | 177 | 10,920 | 5,323 | 41 | 21 (12/9) | 423** | 9.7% | 23,276/33,346 (69.8) | 1,010 | 2,940 |
| 8 Nov | 178 | 10,990 | 5,354 | 70 | 31 (22/9) | 614** | 11.4% | 30,444/38,453 (79.2) | 966 | 2,951 |
| 9 Nov | 179 | 11,042 | 5,387 | 52 | 33 (19/14) | 557 | 9.3% | 27,012/33,900 (79.7) | 651*** | 2,990 |

\*Not published. Values are back-calculated from N-0173 minus its stated 24 h counts, and the split of the 2 NU cases between 2 and 3 Nov is unknown. \*\*The stated sample total does not match the lab lines (688 / 584 / ~596). \*\*\*Probably an error.

- Alerts received were 3,898 / 3,972 / 3,885 / 4,176 / 3,686 / 3,242 / 4,726.
- Validated suspects were 502 / 539 / 559 / 506 / 457 / 441 / 573.
- Suspects not investigated were 0 / 0 / 13 / 0 / ~0 / 2 / 70.
- Nord-Ubangi alerts were ND on 3, 4, 6 and 7 Nov. Sud-Ubangi alerts were ND on 3–5 Nov.

## Weekly aggregates: epi week 45 (Mon 2 Nov–Sun 8 Nov) vs week 44 (26 Oct–1 Nov)
| | Wk 44 | Wk 45 | Change |
|---|---|---|---|
| New confirmed cases (net Δcum) | 472 | 458 | −3.0% |
| New confirmed cases (stated 24 h) | 469 (+3 Yakoma unstated) | 384 for 3–8 Nov + 74 implied for 2 Nov (N-0172 missing) | |
| New confirmed deaths (net) | 239 (155 community / 84 CTE) | 228 (3–8 Nov: 190 = 119 community / 71 CTE; 2 Nov implied 38) | −4.6% |
| Community deaths / stated new cases (3–8 Nov) | 33.0% | 31.0% (119/384) | ↓ |
| Samples / positivity | 3,099 / 15.1% | 2,914 stated for 6 days / 13.2% (384/2,914) | sample totals unreliable from 6 Nov |
| Alerts received | 24,532 | 22,859 (6 days) | |
| Validated suspects / not investigated | 3,550 / 172 | 3,004 / ~15 (6 days) | |
| Contacts followed (mean daily %) | ~85.4% | ~78.9% (69.8–83.9%), lists 33.1–39.7k | ↓ 6.5 pts |
| Recoveries added | +150 | +117 | |
| Isolation census, end of week | 961 | 966 | |

- **Within the week:** 74 (implied), 62, 73, 62, 76, 41, 70, a mean of 65/day (week 44 was 67/day). Excluding the implied 2 Nov, 3–8 Nov was 64/day.
- **9 Nov (week 46, day 1):** 52 cases / 33 deaths.
- **Deaths** were 21–38 a day, and CTE deaths fell (71 in 6 days against 84 in 7).
- The headline 8 Nov anchor is **10,990 cases / 5,354 deaths** (CFR 48.7%). On 9 Nov it is 11,042 / 5,387 (48.8%). Both are on the old series without the Ituri harmonisation, so the +314 caveat still applies.

## Provinces: week 45 vs week 44, cases / deaths (net cumulative change)
- **Ituri:** 223 / 121 vs 220 / 122, flat.
  - Daily counts were 31*, 23, 30, 28, 47, 24, 40, then 30 on 9 Nov.
  - Ituri's share of new cases rose to 48.7% (46.6% in week 44).
  - Ituri led NK on 6–9 Nov after NK led on 2–5 Nov.
- **Nord-Kivu:** 202 / 93 vs 209 / 102, cases −3%.
  - Daily counts were 39*, 36, 36, 32, 24, 12, 23, then 17 on 9 Nov. **NK fell clearly in the second half of the week** (2–5 Nov averaged 36/day, 6–9 Nov 19/day).
  - NK lab positivity fell to about 4–5% on 6–8 Nov, though those lab lines are partly copied.
  - Over the same days NK contact follow-up fell to 62–77%, the ADF attacks happened, and the Ervebo stock ran out. Treat the decline with caution.
- **Haut-Uélé:** 24 / 9 vs 31 / 15. Daily counts were 0*, 3, 6, 1, 4, 5, 5 (5 again on 9 Nov). The cases came from Pawa +10, Isiro +8, Wamba +4 and Boma Mangbetu +2.
- **Tshopo:** 6 / 5 vs 9 / 0. The cases were Kabondo +4, Makiso-Kisangani +1 and Mangobo +1, while Bafwasende stayed at +0 with its response still suspended. 13/14 and then 10/10 bodies went unswabbed on 8–9 Nov, so this is under-ascertained.
- **Nord-Ubangi:** +3 (Wapinda +2, silent, on 2 or 3 Nov, and Yakoma +1 stated on 6 Nov). **Bas-Uélé (13), Sud-Kivu (3), Sud-Ubangi (2):** 0.
- No new HZ (67/178) and no new province. Mahagi (Ituri) re-activated on 4 Nov after 91 days without a case.

## Health zones, 1 Nov → 8 Nov (cum differences; cases / deaths; week 44 cases in brackets)
- **Nord-Kivu:**
  - Beni +103 / +52 [+99] (2 Nov 17 implied, then 16+22 on 3–4 Nov, 22, 12, 6, 8; +8 on 9 Nov)
  - **Mutwanga +35 / +9** [+22] (11 implied on 2 Nov, 10 on 4 Nov, 7 on 6 Nov, 6 on 8 Nov)
  - Oicha +13 / +4 [+19]
  - Kalunguta +12 / +5 [+9]
  - Mabalako +11 / +2 [+16]
  - Butembo +7 [+12], Katwa +7 / +7 [+17], Masereka +5, Vuhovi +3 (+3 more on 9 Nov), Lubero +2, Musienene +2, Kyondo +1, Biena +1
- **Ituri:**
  - **Mandima +79 / +35** [+58] (20 on 8 Nov, 16 on 6 Nov, 12 on 9 Nov)
  - Bunia +35 / +20 [+63], **down sharply**
  - **Mambasa +30 / +15** [+22], rising for a third week (+8 on 9 Nov, 46% positivity)
  - Mangala +21 / +5 [+11]
  - Rwampara +16 / +12 [+19]
  - Nizi +12 / +7 [+16]
  - Mongbwalu +10 / +12 [+5]
  - Lita +8 / +4 [+9] (+4 on 9 Nov)
  - Rimba +4, Nia-Nia +2, Nyankunde +2, Mahagi +1 (re-activated), Drodro +1, Kilo +1, Fataki +1
- **Haut-Uélé:** Pawa +10 / +3 [+7], Isiro +8 / +5 [+6], Wamba +4 [+14], Boma Mangbetu +2.
- **Tshopo:** Kabondo +4 / +3, Makiso-Kisangani +1 / +1, Mangobo +1 / +1, Bafwasende +0 (suspended).
- **Compared with week 44:**
  - Beni is flat at about 100 a week.
  - The Ituri centre of gravity has moved from Bunia (+63 → +35) to the Mandima–Mambasa axis (+80 → +109 combined).
  - Mutwanga is rising (+22 → +35). Katwa (+17 → +7), Butembo and Mabalako are falling.

## Response notes
- **Insecurity:**
  - **NK:**
    - ADF attack on the night of 5–6 Nov in groupement Baswagha-Madiwe (Beni territory). Patients, including high-risk contacts, fled an observation centre.
    - A grenade was found at the Beni HZ office (7 Nov).
    - ADF massacres at Aloya (Mabalako): 44 bodies counted, suspects and contacts lost to follow-up, and an attempt to burn the Beni CTE (N-0178).
    - PoC Butuhe is still closed (since 26 Sep), and threats continue on the Butembo axis.
  - **Tshopo/Bafwasende:**
    - Response still suspended.
    - A RECO's house was burned.
    - 2 escaped confirmed cases are still at large.
    - Youths tried to seize a body.
    - Confirmed case no. 84 has refused hospitalisation for 12+ days.
    - Threats against teams in Bafwasende, Kabondo and Mangobo.
  - **Ituri:** PoC Avakubi is closed, and the Mabitane health centre (Lolwa) was burned (9 Nov).
  - **HU:** threats on the Bolebole axis (Pawa/Wamba).
- **Strikes and pay:**
  - **Bas-Uélé:** the "grève sèche" continues, with 5 Viadana PoCs closed and PoC completeness at 59%.
  - **Ituri:** Kasenyi CTE strike all week, and 4 PoCs idle with 2 months unpaid.
  - **HU:** providers threaten to strike, and PoC Magambe is stopped.
  - **N-0178:** "grèves dans les quatre provinces en raison des salaires impayés".
  - **N-0179:** September salaries unpaid in Ituri and HU, and NK 3 months in arrears.
  - The INSP reports mention rumours of a health-worker strike in NK but confirm none.
- **EDS and swabbing:**
  - **Ituri:** EDS completion was 72.2%, 58.9%, 67.6%, then 83% (8 Nov) and 66% (9 Nov). Swab failures were 16 on 5 Nov, 4 on 8 Nov and 23 (18%) on 9 Nov.
  - **NK:** 25–28 EDS carried over each day.
  - **Tshopo:** 7 bodies unswabbed (3 Nov), then 13/14 (8 Nov) and 10/10 (9 Nov) because the arrêté was not enforced.
  - **Bas-Uélé:** no complete EDS.
- **Capacity:**
  - **NK:** CTE/CT occupancy was 94.6% on 3 Nov (233 outside CTE), then 108.8% global / 90.8% CTE on 4 Nov (210 outside), 184 outside on 5 Nov, 554 in isolation on 7 Nov, and 535 in beds with 155 outside on 8 Nov. Critical patients fell from 28 to 11–22.
  - **Ituri:** occupancy 34–36%, 32–37 critical, a persistent blood rupture, and up to 15 patients unfed at Mandima.
  - **Labs:** the Buta lab generator was down on 3–4 Nov, and Tshopo ran out of buffer reagent and had invalid swabs (8 Nov).
- **Vaccination:**
  - **Ituri:** PPL cumulative 2,448 → 2,699 → 2,829 → 3,023 → … → 3,368 (9 Nov).
  - **NK:** 1,191 → 1,617 → 1,967 → 2,266 → 2,599, after which the **stock was exhausted** on 8 Nov (2,600 doses received) and resupply was requested.
  - **BU:** 2,000 of 13,202.
  - **NU:** 500 doses announced.
  - **Tshopo:** 13,310 vaccinated (89% of target).
- **Contact tracing:**
  - The national rate fell to 75.4% (6 Nov) and 69.8% (7 Nov), with NK at 62.3%.
  - The Ituri list swung between 10.4k and 17.7k from day to day.
  - Zero seen: Kayna 0/141, Lubero 0/301, Vuhovi 0/587 and Mangala 0/659 on 3–4 Nov.
  - Tshopo was at 46–56%.

## Update collected 2026-11-18: N-0180..N-0186

Listing: `https://insp.cd/wp-json/wp/v2/media?search=SitRep&per_page=50&orderby=date` (plus `search=MVE`, `search=N18`, `search=hebdomadaire`, and an unfiltered `per_page=100&after=2026-11-09T00:00:00` listing), read 2026-11-18 with plain curl. PDFs parsed with `pdftotext -layout`. Tableau 2 HZ rows parsed by script and compared day to day, with N-0179 (9 Nov) and N-0178 (8 Nov) re-downloaded as baselines. **All seven reports for 10–16 Nov are published, so no day is missing this week.** The newest upload is N-0186 (16 Nov) at 2026-11-17 19:12 UTC. N-0187 (17 Nov) returns 404 under the guessed `SitRep_N187_17-11-2026_VF.pdf` name and is in no listing. `search=MVE` no longer finds the new files, because the names dropped "MVE".

| Report date | N° | URL | Uploaded (UTC) |
|---|---|---|---|
| 10 Nov | 180 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N180_10-11-2026_corrige-1.pdf | 2026-11-12 05:33 |
| 11 Nov | 181 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N181_11-11-2026_corrige_2.pdf | 2026-11-12 22:56 |
| 12 Nov | 182 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N182_12-11-2026_corrige.pdf | 2026-11-14 14:16 |
| 13 Nov | 183 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N183_13-11-2026_corrige-VF.pdf | 2026-11-15 22:04 |
| 14 Nov | 184 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N184_14-11-2026_VF.pdf | 2026-11-15 22:11 |
| 15 Nov | 185 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N185_15-11-2026_VF-2.pdf | 2026-11-17 12:02 |
| 16 Nov | 186 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N186_16-11-2026_VF-1.pdf | 2026-11-17 19:12 |

- **Naming:** `SitRep_N18x_DD-11-2026_` followed by `corrige` / `corrige_2` / `corrige-VF` / `VF` / `VF-2` / `VF-1`.
- **Upload lag:** 1.0–2.4 days. N-0183 and N-0184 went up 7 minutes apart on 15 Nov, and N-0185 and N-0186 on the same day, 17 Nov.
- **Weekly CNC profile labelled "SE44"** (`Repartition_hebdomadaire_des_cas_deces_letalite_SE44_2026.pdf`, uploaded 2026-11-17 12:18) is from the CNC meeting of 11 Nov.
  - **Ebola block for 1–7 Nov vs 25–31 Oct:**
    - 453 vs 503 confirmed cases (−9.9%).
    - 220 vs 262 deaths, a death/case ratio of 48.6% vs 52.1%.
    - Contacts followed at week end: 69.8% vs 86.6%.
    - By province: Ituri 202 / 111, NK 218 / 96, HU 26 / 9, Tshopo 4 / 4, Nord-Ubangi 3 / 0.
    - The profile's own caveat reads "Baisse de transmission à confirmer".
  - **Cumulative page:** labelled "au 08/11" but actually uses N-0170 (31 Oct: 10,467 / 5,103), so it is stale again.
  - **Zone status:**
    - New aire de santé: Somea (Biena), 4 Nov.
    - No new HZ in 7 days.
    - 15 HZ silent for ≥21 days, 4 of them bordering active HZ: Gombari (77 d), Boga (75 d), Viadana (42 d), Gety (27 d).
  - **Under-5 deaths, 21 days to 8 Nov:**
    - Under-5s were 25.5% of confirmed deaths, and 95.5% of under-5 deaths happened in the community.
    - Community deaths by HZ: Beni 127 (32%), Bunia 55, Mandima 35 (82 in the previous 21 days).
  - **Line list vs SitRep:** the line list lags the SitRep by −23% on deaths. On the SitRep, deaths for 18 Oct–7 Nov vs 27 Sep–17 Oct were 762 vs 660.
  - **No EpiEstim Rt, top-5 HZ table or 7-day projections in this edition.**
  - The SE45 and SE46 profiles return 404.

## Consistency
- **No death harmonisation adopted:**
  - **Ituri:** the "A ventiler" row stays at 493 every day. Ituri deaths rise one stated day at a time, 3,628 (9 Nov) → 3,655 → 3,667 → 3,684 → 3,697 → 3,715 → 3,725 → 3,738 (16 Nov), with no ~314 jump. The national total stays on the old series (5,593 on 15 Nov, 5,630 on 16 Nov), so the harmonised level would be about 5,900–5,950.
  - **Nord-Kivu:** deaths also move only by stated counts, 1,505 → 1,523 → 1,547 → 1,563 → 1,574 → 1,590 → 1,601 → 1,623. No reconciliation of the ~230 gap against the provincial division appears, and nothing in the text mentions one.
  - **The only harmonisation flag of the week is in Tshopo:**
    - N-0185 (15 Nov) shows Lubunga at 1 case / "2\*\*" deaths (lethality 200%), with the footnote "\*\*En cours d'harmonisation". Tshopo deaths go 33 → 35 through 2 stated CTE deaths. The Tshopo PEC text says one of them was a confirmed case transferred from Lubunga who died 5 minutes after arrival, and the other a suspect.
    - N-0186 (16 Nov) silently reverses this: Lubunga goes back to 0 deaths and Tshopo to 33. National deaths 5,593 + 39 stated = 5,632, but 5,630 is published, so **16 Nov's net death change is +37 against 39 stated.**
- **Reconciliation, 10–16 Nov:**
  - Δcumulative equals the stated 24 h count every day, for cases and deaths. The only exception is the −2 Tshopo death reversal on 16 Nov.
  - Province rows sum to the national totals. HZ changes equal the stated HZ counts every day, apart from the Lubunga artefact above.
  - Deaths always equal community + CTE.
  - Recoveries reconcile: 2,990 → 3,031 (+41) → 3,045 → 3,054 → 3,069 → 3,083 → 3,109 → 3,142.
  - **No missing SitRep, so nothing is back-calculated this week.** N-0172 (2 Nov) is still unpublished.
- **New HZ: WATSA (Haut-Uélé) on 11 Nov**, with 2 cases, both community deaths. That makes 68/178 HZ and HU 8/13. Watsa then had +7 on 13 Nov and +1 on 16 Nov, so it stands at 10 cases / 2 deaths. Watsa is the Kibali/Durba gold-mine zone, and the response is preparing PoCs at Pont Kibali and Aungba and isolation tents at the Durba CTE.
- **Kambala (Ituri)** had +1 on 12 Nov, its first case beyond its original 2. **Bafwasende (Tshopo)** had +1 on 12 Nov, its first case since the response there was suspended on 24 Oct.
- **Tshopo HZ allocation does not match the text:**
  - The table puts the 13 Nov cases in Makiso-Kisangani (+2), but the text names case 99 at Lubunga and case 100 (a 9-day-old baby) at Kabondo.
  - On 16 Nov the text refers to the "106e cas (Kabondo)" and the "108e cas (Lubunga)", yet the Lubunga row has stayed at 1 case all along.
  - The provincial total is unaffected.
- **Possible silent Nord-Ubangi additions to come:**
  - 15 Nov PEC text: "1 nourrisson devenu positif" at Wapinda.
  - 16 Nov PEC text: "1 décès confirmé à Wapinda" (in-CTE CFR 1/8).
  - Neither is in the tables, which stay at NU 10 / 1.
  - The NU lab (Radi One, Yakoma) only started on 15 Nov, with a backlog of 51 samples.
- **Lab sums:**
  - 10 Nov: 603 ✓ (276 + 254 + 11 + 54 + 8).
  - 11 Nov: 647 stated vs 664 summed.
  - 12 Nov: 602 ✓.
  - 13 Nov: 485, but the NK lab ran only 150 samples, half the usual.
  - 14 Nov: 634 stated vs 582. The Ituri "275" and Tshopo "22" repeat 13 Nov.
  - 15 Nov: 435 stated vs 513.
  - 16 Nov: 488 stated vs 478.
  - Positivity is 9.5–14.8%.
- **Copy and draft artefacts:**
  - **N-0181 (11 Nov):**
    - The Ituri contact line 13,738 / 16,447 (83.5%) is copied verbatim from N-0178 (8 Nov).
    - The NK PEC "604 nouvelles admissions (132 confirmés/472 suspects)" is the previous day's bed census, mislabelled.
    - The Ituri vaccination cumulative of 3,346 ("du 19/09 au 09/11") is copied from 10 Nov.
    - The isolation headline jumps 981 → 1,676.
  - **N-0183 (13 Nov):** the HU lab, PEC and EDS paragraphs are verbatim copies of N-0182 ("20 échantillons… 4 positifs") on the day HU reported a record 13 cases.
  - **N-0185 (15 Nov):** the isolation headline of 1,681 is copied from 14 Nov, and the NK vaccination paragraph (3,352 vaccinated, 247 doses) is copied from 14 Nov.
  - **N-0186 (16 Nov):** Figure 1's caption is stale ("15/5–15/11").
  - **N-0180 (10 Nov):** Ituri occupancy printed as "7 %", probably 37%.
- **Partial alert days:**
  - 12 Nov: 2,390 total, with NK only 655 and HU 0.
  - 15 Nov: 2,755 total, with NK 1,255 and HU ND.
  - HU alerts were ND on 11, 12, 15 and 16 Nov. NU alerts were ND on 14 Nov, and SU contacts ND on most days.
- **Contact list collapse on 14 Nov:** Ituri listed 5,298 (11,510 the day before, 16,222 the day after), which put the national list at 25,864.
- **Week check:** 8 Nov → 15 Nov HZ changes sum to +442 cases / +239 deaths, which equals 11,432 − 10,990 and 5,593 − 5,354. That matches the sum of the stated counts for 9–15 Nov (442 / 239). The 239 includes the 2 Lubunga deaths that were reversed on 16 Nov, so the net is 237.

## Daily series
| Date | N° | Cum cases | Cum deaths | New cases | New deaths (comm/CTE) | Samples | Positivity | Contacts seen/listed (%) | Isolated | Cum recovered |
|---|---|---|---|---|---|---|---|---|---|---|
| 9 Nov | 179 | 11,042 | 5,387 | 52 | 33 (19/14) | 557 | 9.3% | 27,012/33,900 (79.7) | 651* | 2,990 |
| 10 Nov | 180 | 11,114 | 5,433 | 72 | 46 (30/16) | 603 | 11.9% | 31,528/36,863 (85.5) | 981 | 3,031 |
| 11 Nov | 181 | 11,197 | 5,471 | 83 | 38 (28/10) | 647 | 12.8% | 31,255/38,645 (80.9)** | 1,676* | 3,045 |
| 12 Nov | 182 | 11,254 | 5,505 | 57 | 34 (19/15) | 602 | 9.5% | 30,557/36,990 (82.6) | 1,538 | 3,054 |
| 13 Nov | 183 | 11,316 | 5,532 | 62 | 27 (14/13) | 485 | 12.8% | 28,356/33,828 (83.8) | 1,055 | 3,069 |
| 14 Nov | 184 | 11,376 | 5,568 | 60 | 36 (14/22) | 634 | 9.5% | 21,492/25,864 (83.1)*** | 1,681 | 3,083 |
| 15 Nov | 185 | 11,432 | 5,593 | 56 | 25 (18/7) | 435 | 12.9% | 30,243/35,559 (85.1) | 1,681 (copied) | 3,109 |
| 16 Nov | 186 | 11,504 | 5,630 | 72 | 39 (20/19); net +37 | 488 | 14.8% | 29,015/35,570 (81.6) | 1,743 | 3,142 |

\*The isolation headline swings 651 → 981 → 1,676 → 1,538 → 1,055 → 1,681 and does not track the provincial bed counts (Ituri about 380–420 and NK about 480–554 in beds), so it is unreliable. \*\*The Ituri line is copied from 8 Nov. \*\*\*The Ituri list collapsed to 5,298.

- Alerts received were 4,157 / 4,429 / 2,390 (partial) / 4,384 / 4,108 / 2,755 (partial) / 4,232.
- Validated suspects were 563 / 525 / 349 / 612 / 394 / 368 / 529.
- Suspects not investigated were 1 / 3 / 0 / 0 / 0 / 0 / 0 (70 on 9 Nov).

## Weekly aggregates: epi week 46 (Mon 9 Nov–Sun 15 Nov) vs week 45 (2–8 Nov)
| | Wk 45 | Wk 46 | Change |
|---|---|---|---|
| New confirmed cases (net Δcum) | 458 | **442** (10,990 → 11,432) | −3.5% |
| New confirmed cases (stated 24 h) | 384 for 3–8 Nov + 74 implied for 2 Nov | 442 (all 7 days published) | |
| New confirmed deaths (net) | 228 | **239** (5,354 → 5,593), 237 after the Lubunga reversal | +4.8% |
| Community / CTE deaths | 3–8 Nov: 119 / 71 | 142 / 97 | |
| Community deaths / new cases | 31.0% | 32.1% | ≈ |
| Samples / positivity (stated) | 2,914 (6 days) / 13.2% | 3,963 / 11.2% | lab sums unreliable |
| Alerts received | 22,859 (6 days) | 26,949 (12 and 15 Nov partial) | |
| Validated suspects / not investigated | 3,004 / ~15 (6 days) | 3,384 / 74 (70 on 9 Nov) | |
| Contacts followed (mean daily %) | ~78.9% | ~83.0% (79.7–85.5%), lists 25.9–38.6k | ↑ 4 pts |
| Recoveries added | +117 | +158 | |
| Isolation census, end of week | 966 | 1,681 (copied, unreliable) | |

- **Within the week:** 52, 72, 83, 57, 62, 60, 56, a mean of 63.1/day (week 45 was 65.4/day). Deaths were 33, 46, 38, 34, 27, 36, 25.
- **16 Nov (week 47, day 1):** 72 cases / 39 stated deaths (net +37), the joint second-highest day of the past fortnight.
- **The Sunday 15 Nov anchor is 11,432 cases / 5,593 deaths** (CFR 48.9%). On 16 Nov it is 11,504 / 5,630. Both are on the old series, with no Ituri harmonisation (+314) and no NK reconciliation.
- **Fourth broadly flat week:** 472 → 458 → 442 cases (−3 to −4% a week), while deaths rose slightly.

## Provinces: week 46 vs week 45, cases / deaths (net cumulative change)
- **Ituri:** 227 / 112 vs 223 / 121, flat.
  - Daily counts were 30, 44, 37, 25, 40, 28, 23, then 30 on 16 Nov.
  - Ituri's share of new cases rose to 51.4% (48.7%).
- **Nord-Kivu:** 169 / 113 vs 202 / 93, **cases −16% but deaths +22%**.
  - Daily counts were 17, 24, 41, 26, **7**, 25, 29, then **36 on 16 Nov**.
  - The 7 on 13 Nov came on a day with only 150 NK samples, so it is a lab-throughput artefact rather than a real drop. The next days rebounded to 25–36.
  - The NK death/case ratio for the week is 67%.
- **Haut-Uélé:** 35 / 11 vs 24 / 9, **+46%**.
  - Daily counts were 5, 3, 5, 4, **13**, 2, 3, then 6 on 16 Nov.
  - The rise comes from the new HZ Watsa (+9) and Pawa (+12).
- **Tshopo:** 10 / 3 (1 net after the reversal) vs 6 / 5, the highest weekly count since early October. The cases were Kabondo +5, Makiso-Kisangani +3, Bafwasende +1 and Tshopo +1, with 0 on 16 Nov.
- **Nord-Ubangi:** +1 (Wapinda, stated on 10 Nov), with possible unrecorded extra cases and deaths in the text (see Consistency). **Bas-Uélé (13), Sud-Kivu (3), Sud-Ubangi (2):** 0.

## Health zones, 8 Nov → 15 Nov (cum differences; cases / deaths; week 45 cases in brackets)
- **Nord-Kivu:**
  - **Beni +71 / +52** [+103], down (daily 8, 8, 14, 9, 4, 14, 14; +11 on 16 Nov)
  - **Oicha +25 / +15** [+13], up (+10 more on 16 Nov)
  - Mutwanga +14 / +4 [+35], down, but **+10 / 7 deaths on 16 Nov**
  - Katwa +12 / +9 [+7]
  - Kalunguta +11 / +8 [+12]
  - Mabalako +7 [+11], Masereka +7 [+5], Vuhovi +7 [+3], Musienene +5 [+2], Butembo +4 / +8 [+7], Kyondo +3, Biena +2, Lubero +1
- **Ituri:**
  - **Mandima +65 / +18** [+79] (daily 12, 10, 11, 6, 11, 5, 10; +4 on 16 Nov)
  - **Bunia +51 / +34** [+35], up again (19 on 10 Nov)
  - **Mangala +31 / +3** [+21], rising (15 on 11 Nov, then 10 cases plus 10 positive re-samples on 16 Nov)
  - Mambasa +24 / +12 [+30]
  - Nizi +14 / +8 [+12]
  - Rwampara +13 / +16 [+16]
  - Lita +12 / +4 [+8]
  - Mongbwalu +7 [+10]
  - Fataki +2, Kilo +2, Komanda +2 / +2 (none in wk 44–45), Aru +1, Kambala +1, Nia-Nia +1 / +6, Nyankunde +1, Logo +0 / +1
  - Rimba, Mahagi and Drodro had 0
- **Haut-Uélé:** Pawa +12 / +2 [+10], **Watsa +9 / +2 (new)**, Wamba +5 / +3 [+4] (+4 on 16 Nov), Isiro +4 / +2 [+8], Boma Mangbetu +3 / +2 [+2], Rungu +2 [0].
- **Tshopo:** Kabondo +5 [+4], Makiso-Kisangani +3 / +1 [+1], Bafwasende +1, Tshopo +1, Lubunga +0 / +2\*\* (reversed).
- **Compared with week 45:**
  - Beni is falling (103 → 71), but the rest of the Beni–Oicha–Mutwanga cluster is still active (Oicha 13 → 25).
  - In Ituri, the Mandima–Mambasa axis eased (109 → 89), while Bunia (35 → 51) and Mangala (21 → 31) rose.
  - HU is spreading to the north-east mining zone (Watsa).

## Response notes
- **Insecurity:**
  - **NK:** no new ADF incident was reported this week. PoC Butuhe is still closed (a provider was killed on 26 Sep). Threats against CTE construction at Mangote (Beni) ended in a compromise with pressure groups (12 Nov). The CREC section cites insecurity in Kalunguta (15 Nov).
  - **Tshopo:** "Insécurité et menaces persistantes" in Bafwasende, Kabondo and Mangobo every day. On 13 Nov the Governor met the Bafwasende notables and partners to find a way out of the crisis. Bafwasende recorded its first case since the suspension (12 Nov).
  - **Ituri:**
    - A body from Mongbwalu was forced through PoC Mudzi Bala under crowd threats (12 Nov).
    - PoC Avakubi is closed (insecurity).
    - A body was held at Mudzi Bala all day after the family refused the morgue (16 Nov).
- **Strikes and pay:**
  - **Ituri:** Kasenyi CTE strike (10–13 Nov). Tchomia providers' strike (10, 11 and 15 Nov). 3 PoCs on strike over unpaid September–October bonuses (Base Yedi, Pont Shari and Bavamazuwa 2; the last still on strike on 16 Nov).
  - **Bas-Uélé:** the 4 Viadana PoCs that were on strike officially resumed on 13 Nov.
  - **Tshopo:** a public-sector health-worker strike halted routine EPI, CPS and CPN (16 Nov).
  - **N-0186:** provider payment delays are "généralisés" in Ituri, NK, HU and BU.
- **EDS and swabbing:**
  - **Ituri:** EDS completion was 74%, 77%, 63%, 59%, 59%, 81% and 75%. Swab failures were 9, 8, 23 (20%), 21 (25%) and 15.
  - **NK:** 53–77 EDS a day, with 15–29 carried over. Families buried 2 bodies unsecured at Musienene (15 Nov).
  - **Tshopo:** 0/7 EDS (11 Nov), 9 failures (12 Nov), 0 EDS (13 Nov) and 5 bodies unswabbed (14 Nov), then 2 EDS on 15 Nov and 5 swabs on 16 Nov.
  - **Bas-Uélé:** 0 EDS teams, with 4 community deaths unmanaged on 14 Nov.
- **Capacity:**
  - **NK:** 482–604 in beds and 153–252 patients outside a CTE. CTE/CT occupancy was 41% (13 Nov), 35% (14 Nov), 79% (15 Nov, suspects 97%) and 72% (16 Nov). Critical patients numbered 15–24.
  - **Ituri:** 376–419 in beds, occupancy 36–40%, and 33–44 critical (44 on 16 Nov). 13–20 patients went unfed at Mandima every day.
  - **Nord-Ubangi:** overcrowded at 160% (40 patients for 25 beds) on 15 Nov and 119% on 16 Nov.
  - **HU:** 5 escapes from the Pawa CTE (15 Nov), and the Rungu escapee was re-isolated (14 Nov).
  - **Labs:** Tshopo ran out of MVE buffer reagent (11 Nov). The NU lab stayed down until 15 Nov with 51 samples blocked. Only 3/13 HU labs reported (15–16 Nov).
- **Vaccination:**
  - **NK:** after the 8 Nov stock-out, 900 BRAVO-study doses arrived at Butembo (11 Nov). The totals then went 3,600 received / 2,795 used (12 Nov) → 3,061 (13 Nov) → 3,352 with **only 247 doses left and 10,000 requested** (14 Nov) → cumulative 3,637 on 16 Nov (Beni 2,685, Oicha 351, Mabalako 276, Kalunguta 150, Mutwanga 115, Butembo 60). In Katwa the vaccine is reported as unavailable.
  - **Ituri:** 3,346 (to 9 Nov) → 3,930 (12–13 Nov) → 4,326 (16 Nov, Bunia 3,876 and Mongbwalu 450). The 15 Nov report gave 426 on a different basis. The TUMAINI trial is under way.
  - **HU:** 1,809 (12 Nov) → 2,485 of 3,300 pre-registered frontline workers (16 Nov), with 1,615 doses left.
  - **Tshopo:** 13,655 (91.3%) on 11 Nov, then 14,228 (95.1%) on 16 Nov with 272 doses left. Kabondo is at 48.2%.
  - **Bas-Uélé:** 2,379 of 13,202, with 121 doses expired.
  - **Sud-Ubangi:** 971 frontline workers mapped for vaccination.
- **Contact tracing:**
  - Daily follow-up was 80.9–85.5%. NK stayed at 76.7–82.8% on a list of about 16–19.4k.
  - Ituri's list swung between 5.3k and 16.4k, and its 11 Nov line was copied.
  - On 16 Nov only 10/30 new Ituri cases were known contacts.
- **Health-worker infections:** NK had 2 among the Butembo cases (16 Nov). HU's cumulative is 59 and Tshopo's 25.
- **Peripheral provinces:**
  - **Nord-Ubangi:** at 10 / 1 in the tables. Wapinda +1 on 10 Nov. An infant became positive and a confirmed patient died in the CTE (15–16 Nov) without either appearing in the tables.
  - **Bas-Uélé:** silent at 13 (last case 26 Sep, Viadana).
  - **Sud-Ubangi:** at 2, with the Gemena CTE (60 beds) nearly empty.
  - **Sud-Kivu:** at 3. Repatriated bodies from Burundi keep arriving through Kavimvira, and 1,003 refugees returned from Burundi (12 Nov).

## Update collected 2026-11-25: N-0187..N-0193

Listing: `https://insp.cd/wp-json/wp/v2/media?search=SitRep&per_page=50&orderby=date`, plus `search=N194`, `search=N193`, `search=hebdomadaire` and an unfiltered `per_page=100&after=2026-11-17T00:00:00` listing, read 2026-11-25 with plain curl. PDFs parsed with `pdftotext -layout`. Tableau 2 HZ rows were parsed by script and compared day to day, with N-0185 and N-0186 as baselines. **All seven reports for 16–22 Nov (epi week 47) are published, plus N-0193 (23 Nov).** N-0194 (24 Nov) is not in any listing and returns 404 under the guessed `_corrige_VF` / `_VF` names. N-0191, N-0192 and N-0193 all went up late on 24 Nov (UTC), within 10 minutes of each other.

| Report date | N° | URL | Uploaded (UTC) |
|---|---|---|---|
| 17 Nov | 187 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N187_17-11-2026_corrige_VF.pdf | 2026-11-19 12:29 |
| 18 Nov | 188 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N188_18-11-2026_corrige_VF.pdf | 2026-11-19 15:18 |
| 18 Nov (re-upload) | 188 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N188_18-11-2026_corrige_VF-2.pdf | 2026-11-20 16:02 (text identical) |
| 19 Nov | 189 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N189_19-11-2026_corrige_VF.pdf | 2026-11-21 09:11 |
| 20 Nov | 190 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N190_20-11-2026_corrige_VF-1.pdf | 2026-11-22 09:31 |
| 21 Nov | 191 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N191_21-11-2026_corrige_VF-1-1.pdf | 2026-11-24 23:01 |
| 22 Nov | 192 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N192_22-11-2026_corrige_VF.pdf | 2026-11-24 23:06 |
| 23 Nov | 193 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N193_23-11-2026_corrige_VF.pdf | 2026-11-24 23:11 |

- **Naming:** all files are now `SitRep_N19x_DD-11-2026_corrige_VF` with suffixes `-1`, `-1-1` or `-2`.
- **Upload lag:** 1.1–2.9 days. The 21 Nov report took 3.1 days. Nothing was uploaded between 22 Nov 09:31 and 24 Nov 23:01.
- **Weekly CNC profile "SE45"** (`https://insp.cd/wp-content/uploads/2026/11/Repartition_hebdomadaire_des_cas_deces_letalite_SE45_2026.pdf`, uploaded 2026-11-21 10:37):
  - **Ebola block for 8–14 Nov vs 1–7 Nov:** 456 vs 453 cases (+0.7%) and 245 vs 220 deaths (+11.4%), a death/case ratio of 53.7%. Contacts followed at week end: 83.1% vs 69.8%.
  - **By province:** Ituri 244/121, NK 163/112, HU 37/10, Tshopo 11/2, Nord-Ubangi 1/0.
  - **Cumulative page:** uses N-0184 (14 Nov: 11,376 / 5,568), labelled "au 15/11".
  - **Copied from SE44:** the top-5 HZ, silent-zone and under-5 death pages are reused (they cite sitrep n°177 of 7 Nov and data to 8 Nov). Only the 21-day top-5 table is new: Beni 309 (+75%), Mandima 220, Bunia 160, Mutwanga 71 (+492%), Mambasa 64.
  - **SE46 and SE47 profiles:** not posted.

## Consistency (16–23 Nov)
- **Reconciliation:**
  - Δcumulative equals the stated 24 h count every day, for cases and deaths. The only exception is 16 Nov (−2 Lubunga reversal, see the previous section).
  - Province rows sum to the national totals on every day.
  - HZ changes equal the stated HZ counts every day. The exceptions are parse artefacts only: 'A ventiler' printed with "#DIV/0!" on 21–22 Nov, and the 22 Nov "Makiso-Kisangani" row label prefixed with a stray "3". The values themselves are unchanged.
  - Deaths always equal community + CTE.
  - Recoveries reconcile: 3,142 → 3,148 → 3,190 → 3,215 → 3,240 → 3,265 → 3,282 → 3,307.
  - **No missing SitRep and no back-calculation.**
- **No harmonisation:**
  - **Ituri:** "A ventiler" stays at 493 every day to 23 Nov. Ituri deaths rise only by stated counts, 3,725 (15 Nov) → 3,815 (22 Nov) → 3,832. There is no +314 step.
  - **Nord-Kivu:** deaths also move by stated counts only, 1,601 → 1,740 → 1,758. There is no reconciliation of the ~230 gap.
  - **Tshopo:** no further "\*\*" flag. Tshopo deaths went 33 → 35 on 17 Nov through 2 stated deaths, and stay 109 / 35.
- **New HZ: KIBIRIZI (Nord-Kivu) on 22 Nov**, with 1 case and 1 community death. That makes 69/178 HZ, NK 18/34 and 249 aires. It still stands at 1 / 1 on 23 Nov.
  - Kibirizi is outside the Beni–Butembo–Lubero cluster, further south. The location is still to be confirmed.
  - It is the first new HZ since Watsa on 11 Nov.
- **Nord-Ubangi:** stays at 10 / 1 in the tables.
  - The PEC text gives a CTE cumulative of 8 confirmed with 1 confirmed death (in-CTE CFR 12.5%), consistent with the table's single death.
  - No new NU positives (NU lab 11–20 samples a day, all negative). One NU recovery on 19 Nov.
  - Wapinda is overcrowded at 110–160%, and an isolation tent is going up at Ngama.
- **Copy and draft artefacts:**
  - **Isolation headline:** 1,743 on 17 Nov is copied from 16 Nov. The series runs 1,722 → 2,079 → 2,036 → 2,208 → 2,124 → **1,161 (23 Nov)**, so it is unreliable.
  - **N-0188 (18 Nov):**
    - The Tshopo lab paragraph ("cas n° 109") is copied from 17 Nov, and so is the logistics paragraph.
    - The Ituri PEC gives 607 in beds with 369 confirmed, against 397 / 151 on 17 Nov.
  - **N-0189 (19 Nov):** the NK lab reports only 4 positives (3/113 new, 0/130 controls, 1/15 deaths) on a day the NK table has 16 cases.
  - **N-0190 (20 Nov):** the HU PEC paragraph ("17 admissions, 2 deaths, 231 recovered") is copied from 19 Nov, while the HU table has 0 deaths. There is no NK vaccination paragraph and no HU lab paragraph.
  - **N-0192 (22 Nov):**
    - The stated sample total of 310 is inconsistent: the lab lines sum to 452, and the stated 17.1% positivity implies about 380.
    - The Ituri PEC reads "68 patients (34 confirmed / 34 suspects)", which is implausible.
    - The NK vaccination cumulative of 5,233 is copied from 21 Nov.
  - **N-0193 (23 Nov):**
    - The NK EDS incident sentence (Kalunguta / Musienene / Mutwanga / Vuhovi) repeats 20 Nov.
    - HU occupancy is printed as "4 %".
    - NK shows 89 new-sample results as "non ventilés".
- **Partial alert days:**
  - HU is ND or 0 on 16, 17, 19 and 20 Nov.
  - **21 Nov is partial at 2,931 in total, with NK only 806** (its usual is about 1,700–2,800).
  - Ituri had 40 / 40 / 39 suspects not investigated on 20–22 Nov.
- **Lab sums vs stated:**
  - 17 Nov: 662 vs 668.
  - 18 Nov: 616 vs 643.
  - 19 Nov: 614 vs 753.
  - 20 Nov: 562 vs 625.
  - 21 Nov: 739 vs 752.
  - 22 Nov: 452 vs 310.
  - 23 Nov: 507 vs 505.
  - Stated positivity is 5.7–17.1%.

## Daily series
| Date | N° | Cum cases | Cum deaths | New cases | New deaths (comm/CTE) | Samples | Positivity | Contacts seen/listed (%) | Isolated | Cum recovered |
|---|---|---|---|---|---|---|---|---|---|---|
| 15 Nov | 185 | 11,432 | 5,593 | 56 | 25 (18/7) | 435 | 12.9% | 30,243/35,559 (85.1) | 1,681* | 3,109 |
| 16 Nov | 186 | 11,504 | 5,630 | 72 | 39 (20/19); net +37 | 488 | 14.8% | 29,015/35,570 (81.6) | 1,743 | 3,142 |
| 17 Nov | 187 | 11,613 | 5,678 | **109** | 48 (34/14) | 668 | 16.3% | 27,278/33,019 (82.6) | 1,743* | 3,148 |
| 18 Nov | 188 | 11,680 | 5,715 | 67 | 37 (24/13) | 643 | 10.4% | 25,756/32,524 (79.2) | 1,722 | 3,190 |
| 19 Nov | 189 | 11,723 | 5,752 | 43 | 37 (22/15) | 753 | 5.7% | 25,501/29,891 (85.3) | 2,079 | 3,215 |
| 20 Nov | 190 | 11,762 | 5,775 | 39 | 23 (17/6) | 625 | 6.2% | 28,945/35,643 (81.2) | 2,036 | 3,240 |
| 21 Nov | 191 | 11,821 | 5,810 | 59 | 35 (23/12) | 752 | 7.8% | 29,200/36,324 (80.4) | 2,208 | 3,265 |
| **22 Nov** | 192 | **11,886** | **5,832** | 65 | 22 (18/4) | 310** | 17.1% | 24,696/32,645 (75.7) | 2,124 | 3,282 |
| 23 Nov | 193 | 11,955 | 5,867 | 69 | 35 (22/13) | 505 | 13.6% | 24,760/31,924 (77.6) | 1,161 | 3,307 |

\*Copied from the previous day. \*\*Inconsistent (see Consistency).

- Alerts received were 4,232 / 4,258 / 4,495 / 4,565 / 4,604 / 2,931 (partial) / 3,580 / 4,739.
- Validated suspects were 529 / 444 / 527 / 518 / 573 / 360 / 433 / 562 (16–23 Nov).

## Weekly aggregates: epi week 47 (Mon 16 Nov–Sun 22 Nov) vs week 46 (9–15 Nov)
| | Wk 46 | Wk 47 | Change |
|---|---|---|---|
| New confirmed cases (net Δcum) | 442 | **454** (11,432 → 11,886) | +2.7% |
| New confirmed deaths (net) | 239 (237 after the Lubunga reversal) | **239** (5,593 → 5,832); 241 stated (the −2 Lubunga reversal falls in wk 47) | 0% |
| Community / CTE deaths (stated) | 142 / 97 | 158 / 83 | |
| Community deaths / new cases | 32.1% | 34.8% | ↑ |
| Samples / positivity (stated) | 3,963 / 11.2% | 4,239 / 10.7% | lab sums unreliable |
| Alerts received | 26,949 | 28,665 (HU ND on 4 days, NK partial on 21 Nov) | |
| Validated suspects | 3,384 | 3,384 | |
| Contacts followed (mean daily %) | ~83.0% | ~80.9% (75.7–85.3%), lists 29.9–36.3k | ↓ 2 pts |
| Recoveries added | +158 | +173 | |
| Isolation census, end of week | 1,681 (copied) | 2,124 (1,161 on 23 Nov) | unreliable |

- **Within the week:** 72, **109**, 67, 43, 39, 59, 65, a mean of 64.9/day (week 46 was 63.1/day). Deaths were 39, 48, 37, 37, 23, 35, 22.
- **The week was shaped by a 17 Nov spike** (NK 71, Beni 30), a trough on 19–20 Nov (43, 39) and a recovery to 59–65.
- **The Sunday 22 Nov anchor is 11,886 cases / 5,832 deaths** (CFR 49.1%), still on the old series (no Ituri +314 and no NK reconciliation).
- **Fifth broadly flat week:** 472 → 458 → 442 → 454.
- **Post-anchor:** 23 Nov had 69 cases / 35 deaths, for a cumulative of 11,955 / 5,867. N-0194 (24 Nov) was not yet published at 2026-11-25.

## Provinces: week 47 vs week 46, cases / deaths (net cumulative change)
- **Nord-Kivu:** **227 / 139** vs 169 / 113, **cases +34% and deaths +23%**. NK overtook Ituri for the week (as it did on 1–7 Nov).
  - Daily counts were 36, **71**, 28, 16, 15, 32, 29, then 34 on 23 Nov.
  - The NK death/case ratio is 61%, and NK lethality is 55.8%.
- **Ituri:** **199 / 90** vs 227 / 112, −12%. Daily counts were 30, 35, 33, 26, 23, 24, 28, then 34 on 23 Nov.
- **Haut-Uélé:** 27 / 10 vs 35 / 11. Daily counts were 6, 2, 6, 1, 1, 3, **8** (all Pawa), then 1 on 23 Nov.
- **Tshopo:** 1 / 0 net (2 stated deaths on 17 Nov, offset by the −2 Lubunga reversal) vs 10 / 3. It has had 0 cases since 17 Nov (case 109, Kabondo).
- **Nord-Ubangi:** 0 (1 in wk 46). **Bas-Uélé (13), Sud-Kivu (3) and Sud-Ubangi (2):** 0. SU is at 48+ days without a case.
- **Check:** 227 + 199 + 27 + 1 = 454 cases, and 139 + 90 + 10 + 0 = 239 deaths.

## Health zones, 15 Nov → 22 Nov (cum differences; cases / deaths; week 46 cases in brackets)
- **Nord-Kivu:**
  - **Beni +105 / +61** [+71], up sharply (daily 11, 30, 13, 11, 7, 21, 12; +10 on 23 Nov)
  - **Oicha +29 / +16** [+25]
  - **Mutwanga +28 / +16** [+14], doubled
  - Katwa +16 / +12 [+12]
  - Masereka +9 / +5 [+7]
  - Butembo +7 / +7 [+4], Kalunguta +7 / +8 [+11], Mabalako +7 / +5 [+7], Musienene +7 / +4 [+5]
  - Kyondo +5 / +2 [+3], Biena +2, Vuhovi +2 [+7], Lubero +2 / +2 [+1]
  - **Kibirizi +1 / +1 (new)**
- **Ituri:**
  - **Bunia +59 / +27** [+51]
  - **Mandima +50 / +18** [+65], down but still 13 on 18 and 22 Nov, and 11 on 23 Nov
  - Mangala +18 / 0 [+31], down
  - Nizi +18 / +8 [+14]
  - Mambasa +17 / +14 [+24]
  - Rwampara +17 / +11 [+13]
  - Lita +8 / +4 [+12]
  - Nyankunde +3, Fataki +2, Nia-Nia +2 / +2, Aru, Drodro, Kilo, Komanda (+3 deaths) and Mongbwalu +1 each
  - Mongbwalu then had **+4 / +3 on 23 Nov**, and Ariwara +1 on 23 Nov
- **Haut-Uélé:** Pawa +12 / +2 [+12], Wamba +10 / +3 [+5], Watsa +3 [+9] (now 12 / 2), Isiro +2 / +2 [+4], Boma Mangbetu 0 / +2, Rungu 0 / +1.
- **Tshopo:** Kabondo +1 / +1, Makiso-Kisangani 0 / +1, Lubunga 0 / −2 (reversal).
- **Compared with week 46:**
  - Transmission shifted back toward the Beni–Mutwanga–Oicha cluster: 162 vs 110.
  - The Mandima–Mangala–Mambasa axis eased: 85 vs 120.
  - Bunia is still rising (59).
  - The NK south is spreading (Kibirizi).

## Response notes
- **Strikes:**
  - **No strike at the Butembo, Katwa or Musienene ETCs is mentioned in any INSP SitRep from 17 to 23 Nov.** Butembo and Katwa CTEs report normally, with critical patients at Butembo, Oicha and Katwa.
  - **Strikes that are reported:**
    - Tchomia (Ituri), continuing on 17, 18 and 20 Nov.
    - Bas-Uélé providers' strike (17 and 21 Nov), including a "grève sèche" at the PK25 Koteli health centre that left a body unswabbed (20–21 Nov).
    - Tshopo public-sector health workers (16, 21 and 22 Nov; the 22 Nov paragraph is copied).
- **Insecurity:**
  - **Tshopo:** **response activities in Bafwasende were "temporarily suspended" again on 21 Nov** (persistent insecurity and threats against agents), repeated on 22 Nov. There was also a security alert at the Tshopo CTE after a death (19 Nov).
  - **NK:** the Mabalako–Aloya axis and west Kalunguta block decontamination (17–18 Nov). A positive body was seized from an EDS team at Musienene (18 Nov). Body-bag refusals and unsecured bodies at Kalunguta and Musienene came up repeatedly. PoC Butuhe is still closed, and threats persist on the Butembo axis (23 Nov).
  - **Ituri:** PoCs Avakubi and Nia-Nia are non-functional (insecurity).
- **Harmonisation:** Ituri "A ventiler" stays at 493 and the +314 Ituri harmonisation has still not been adopted to 23 Nov. The NK death gap is still unaddressed.
- **Capacity:**
  - **NK:** 519–638 in beds. Occupancy was 82.7–83.2% on 434 beds (18–20 Nov), then 73% on a new 519-bed denominator (21 Nov). 145–279 patients were outside a CTE, and critical patients numbered 11–39.
  - **Ituri:** the PEC census swings (397 / 607 / 415 / 611 / 68 / 347), so it is unreliable. Critical patients numbered 25–43, and 12–17 patients went unfed at Mandima.
  - **HU:** 54–83 in beds. 4 escapes on 22 Nov, and a confirmed patient gave birth at the Durba CTE.
  - **Tshopo:** 0 confirmed in beds by 23 Nov.
  - **Bas-Uélé:** 42–53 suspects isolated in ESS with no nutrition support.
- **Vaccination:**
  - **NK:**
    - Resupplied to 5,500 doses received: 3,901 used and 1,598 left (17 Nov).
    - Then 4,370 used / 1,129 left (18 Nov), 4,828 / 671 (19 Nov), and **5,233 with 266 left, reserved for the BRAVO study, so 0 doses for compassionate use (21 Nov)**.
    - On 23 Nov, 2,000 thawed Ervebo doses ("RZevov") arrived from Bunia for Beni and Butembo, with the cumulative at 5,342.
  - **Ituri:** a vaccine pre-stock-out alert (17–18 Nov). Cumulative Bunia 4,169 + Mongbwalu 549 (20 Nov), then 4,819 (22 Nov). Mobile vaccination units (UIV) started on 23 Nov in Mandima, Rwampara, Komanda and Tchomia.
  - **HU:** 6,100 doses received, 3,839 used and 2,261 left (21–22 Nov). The cumulative reached 4,345 out of 5,299 pre-registered (23 Nov).
  - **Tshopo:** 14,968 vaccinated (100.1%) with 332 doses left. Kabondo is at 59.6% and Mangobo at 76.5%.
- **Haut-Uélé / Watsa:**
  - Watsa had +1 on 16, 17 and 20 Nov and stands at 12 / 2.
  - There was an EDS failure at AS Béthanie (Watsa) on 22 Nov.
  - New PoCs at Pont Kibali and Pont Nzoro opened on 23 Nov, with Kibali Gold Mine support at Aungba.
  - HU cases are now concentrated in Pawa (+8 on 22 Nov) and Wamba.
- **Other:**
  - A positive body was intercepted at PoC Mudzi Bala (Bunia) on 18 Nov, the 73rd PoC positive in Ituri.
  - Over 35 bats died in Aru (18 Nov) and were not sampled.
  - Tshopo's sample transport was disrupted when its vehicle was withdrawn (22–23 Nov).

## Update collected 2026-12-02: N-0194..N-0199

Listing: `https://insp.cd/wp-json/wp/v2/media?search=SitRep&per_page=50&orderby=date`, plus `search=N198/N199/N200/N201/N202`, `search=Repartition_hebdo`, an unfiltered `per_page=30&orderby=date` listing, `after=2026-11-30T19:00:00` (empty) and `wp/v2/posts`, read 2026-12-02 00:11 UTC with plain curl. PDFs parsed with `pdftotext -layout`. Tableau 2 HZ rows were parsed by script and compared day to day, with N-0192 (22 Nov) and N-0193 (23 Nov) as baselines. **All seven reports for 23–29 Nov (epi week 48) are published.** N-0200 (30 Nov) and N-0201 (1 Dec) are not in any listing; guessed `_corrige_VF` names under /2026/11/ and /2026/12/ return 404. Nothing was uploaded after 2026-11-30 18:56 UTC.

| Report date | N° | URL | Uploaded (UTC) |
|---|---|---|---|
| 24 Nov | 194 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N194_24-11-2026_corrige_VF.pdf | 2026-11-26 00:25 |
| 25 Nov | 195 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N195_25-11-2026_corrige_VF.pdf | 2026-11-27 06:04 |
| 26 Nov | 196 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N196_26-11-2026_corrige_VF.pdf | 2026-11-27 19:25 |
| 27 Nov | 197 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N197_27-11-2026_corrigee_VF.pdf | 2026-11-29 11:32 |
| 28 Nov | 198 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N198_28-11-2026_corrige_VF-2.pdf | 2026-11-30 18:45 |
| 29 Nov | 199 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N199_29-11-2026_corrige_VF.pdf | 2026-11-30 18:53 |

- **Naming:** `SitRep_N19x_DD-11-2026_corrige_VF`. N-0197 is spelled `corrigee`. N-0198 exists only as `-2`; the unsuffixed and `-1` names return 404.
- **Upload lag:** 0.8–1.8 days after the end of the report day, shorter than in week 47. The cover "date de publication" is always report date + 1. N-0198 and N-0199 went up 8 minutes apart on 30 Nov. WordPress posts exist for each (e.g. `https://insp.cd/sitrep-n199-mve-bdbv-29-11-2026/`).
- **Weekly CNC profile "SE46"** (`https://insp.cd/wp-content/uploads/2026/11/Repartition_hebdomadaire_des_cas_deces_letalite_SE46_2026.pdf`, uploaded 2026-11-30 09:12; post "Semaine Épidémiologique 46. Réunion du 25 Novembre 2026"):
  - **Ebola block for 15–21 Nov (Sun–Sat, SitReps 185–191):** 445 cases / 244 deaths (ratio 54.8%). NK 227/139, Ituri 194/89, HU 22/12, Tshopo 2/4. Contacts at 21 Nov: 80.4% (29,200/36,324).
  - **Cumulative page is internally inconsistent:** the header shows 11,955 / 5,867 (the 23 Nov values) with 2,208 isolated and 3,265 recovered (21 Nov), while Table 1 "au 22/11" holds N-0191 (21 Nov: 11,821 / 5,810, 68 HZ). It notes that the 493 non-allocated deaths are excluded from the province table.
  - **New "Rt" page (EpiDynamics, to 21 Nov):** Katwa is the only "En hausse" HZ (Rt 1.06 median / 1.32 last week, 3/3 weeks >1, doubling ×2 in 19 days). Beni 0.92/0.79, Mandima 0.92/0.62, Nizi 1.24/0.98, Rwampara 0.74, Mangala 1.84/1.18 (r = 0), Bunia 1.07/0.71, Mambasa 1.02/0.82, all "stable / baisse".
  - **New HZ status page:** new AS Doko (Watsa, 16 Nov), 0 new HZ. 22 HZ silent ≥21 days, 10 of them with active neighbours (Aungba, Gombari, Boga, Viadana, Gety, Damas, Manguredjipa, Logo, Tchomia, Lolwa). It lists Ariwara as silent (97 d) as of 21 Nov, but Ariwara then had cases on 23–24 Nov.
  - **SE47 profile:** not posted.

## Consistency (23–29 Nov)
- **Reconciliation:**
  - Δcumulative equals the stated 24 h count every day, for cases and deaths, nationally, by province and by HZ (script check, no exceptions).
  - Province rows sum to the national totals on every day.
  - Deaths always equal community + CTE.
  - Recoveries reconcile: 3,307 → 3,332 → 3,349 → 3,363 → 3,387 → 3,406 → 3,421.
  - **No missing SitRep and no back-calculation.**
- **No harmonisation or reclassification:**
  - **Ituri:** "A ventiler" stays at 0 / 493 every day to 29 Nov, now with "NA" lethality (the "#DIV/0!" of 21–22 Nov is gone). Ituri deaths move only by stated counts, 3,815 (22 Nov) → 3,904 (29 Nov). There is no +314 step.
  - **Nord-Kivu:** deaths move only by stated counts, 1,740 → 1,891. No reconciliation of the gap.
  - **Tshopo:** deaths stay at 35, with no new "\*\*" flag.
- **No new HZ:** 69/178 HZ and 249 aires are unchanged all week. Kibirizi stays at 1 / 1.
- **Nord-Ubangi:** the table stays at 10 / 1.
  - On 28 Nov the NU lab reports **1 sample positive on the Radi-one tester**, but it is not in the table and is not mentioned again on 29 Nov (4 samples, all negative).
  - The 27 Nov PEC text gives "cumul 11 confirmés", against 8 in earlier texts and 10 in the table.
- **Bas-Uélé:** the 29 Nov PoE paragraph lists "1 cas confirmé" in the period, but the BU table stays at 13 / 4.
- **Copy and draft artefacts:**
  - **N-0194 (24 Nov):**
    - The NK vaccination cumulative of 5,342 is copied from 23 Nov.
    - The security paragraph lists Sud-Kivu and HU PoC gaps under "Nord-Kivu". It is repeated on 25 Nov.
  - **N-0195 (25 Nov):**
    - **The Ituri contact list jumps to 27,955** (16,529 on 24 Nov and 16,746 on 26 Nov).
    - The NK PEC exits line is garbled ("839 sorties … 830 guéris cumulés").
  - **N-0196 (26 Nov):**
    - The NK lab counts (336 received / 333 analysed / 217 new) are identical to 27 Nov.
    - The HU lab line reads "2 échantillons (24 sangs + 2 swabs)".
    - **The HU PEC reports 3 CTE deaths (Isiro, Bole Bole, Watsa), while the HU table has 1 community death and 0 CTE deaths.**
    - The Figure 1 caption is stale ("25/11"), and the Ituri continuity paragraph is copied from 25 Nov.
  - **N-0197 (27 Nov):**
    - The Tableau 3 caption is dated 26 Nov.
    - The HU PEC gives "132 patients (129 suspects, 3 confirmed)", against 75 / 33 the day before, which is implausible. HU EDS "58/71" is also implausible.
    - **The Sud-Ubangi PEC and PCI paragraphs contain HU text** (Watsa, Pawa, Boma Mangbetu).
    - The HU PCI paragraph and the HU vaccination figure (5,474) are copied from 26 Nov.
    - The Ituri free-care launch is described as "ce samedi 28/11", inside a 27 Nov report.
  - **N-0198 (28 Nov):**
    - **NK alerts are 0 (not transmitted), so the total is partial at 2,380.**
    - **The Ituri contact list jumps again to 25,268** (17,027 the day before, 16,447 the day after).
    - The Ituri PEC paragraph is truncated (it starts mid-sentence).
    - The HU vaccination figure of 5,474 is copied (third day), with garbled pre-registration figures.
    - The Ituri and Tshopo continuity paragraphs are copied from 27 Nov.
  - **N-0199 (29 Nov):**
    - **The Ituri death-alert cells are blank**, so death alerts total 56 nationally, against 108–207 on other days.
    - The HU EDS and PCI lines are copied from 28 Nov.
    - The HU PEC says 53 in beds but "74 patients" fed.
    - The HU vaccination figure of 5,474 is copied (fourth day).
    - **The Tshopo vaccination figure (15,617 / 280 left) reverts to the 25 Nov value.**
    - Tshopo PEC shows 0 confirmed in beds on a day with 1 new Tshopo case (9 confirmed on 28 Nov).
- **Lab sums vs stated:**
  - 23 Nov: 507 vs 505.
  - 24 Nov: 514 = 514.
  - 25 Nov: 369 = 369.
  - 26 Nov: 708 vs 750.
  - 27 Nov: 566 = 566.
  - 28 Nov: 546 = 546.
  - 29 Nov: 419 = 419.
  - From 24 Nov the stated sample total appears to be built from the lab lines.
  - Stated positivity is 10.9–13.5%.
  - **Lab capacity:** Ituri labs at Nizi (24 Nov), and at Nizi and Lita (25 Nov), were suspended for insecurity. Ituri tested only 107/232 on 25 Nov, 166/231 on 27 Nov and 149/193 on 29 Nov. HU has 3 of 13 labs working (23%).

## Daily series
| Date | N° | Cum cases | Cum deaths | New cases | New deaths (comm/CTE) | Samples | Positivity | Contacts seen/listed (%) | Isolated | Cum recovered |
|---|---|---|---|---|---|---|---|---|---|---|
| **22 Nov** | 192 | **11,886** | **5,832** | 65 | 22 (18/4) | 310 | 17.1% | 24,696/32,645 (75.7) | 2,124 | 3,282 |
| 23 Nov | 193 | 11,955 | 5,867 | 69 | 35 (22/13) | 505 | 13.6% | 24,760/31,924 (77.6) | 1,161 | 3,307 |
| 24 Nov | 194 | 12,021 | 5,904 | 66 | 37 (18/19) | 514 | 12.4% | 29,867/35,105 (85.1) | 1,092 | 3,332 |
| 25 Nov | 195 | 12,089 | 5,943 | 68 | 39 (25/14) | 369 | 13.5% | 38,131/46,424 (82.1)* | 1,248 | 3,349 |
| 26 Nov | 196 | 12,176 | 5,978 | **87** | 35 (25/10) | 750 | 10.9% | 28,109/35,472 (79.2) | 1,183 | 3,363 |
| 27 Nov | 197 | 12,254 | 6,025 | 78 | **47** (32/15) | 566 | 12.1% | 29,250/37,674 (77.6) | 1,160 | 3,387 |
| 28 Nov | 198 | 12,318 | 6,056 | 64 | 31 (21/10) | 546 | 11.7% | 34,199/45,944 (74.4)* | 1,222 | 3,406 |
| **29 Nov** | 199 | **12,366** | **6,082** | 48 | 26 (14/12) | 419 | 11.4% | 30,216/38,832 (77.8) | 1,194 | 3,421 |

\*The Ituri contact list is inflated (27,955 and 25,268, against about 16,500–17,000 on other days).

- Alerts received were 4,739 / 3,629 / 4,844 / 5,004 / 4,879 / 2,380 (partial, NK 0) / 3,492 (Ituri death alerts blank).
- Validated suspects were 562 / 446 / 489 / 518 / 529 / 263 / 342 (23–29 Nov).
- The cumulative case count crossed 12,000 on 24 Nov, and cumulative deaths crossed 6,000 on 27 Nov.

## Weekly aggregates: epi week 48 (Mon 23 Nov–Sun 29 Nov) vs week 47 (16–22 Nov)
| | Wk 47 | Wk 48 | Change |
|---|---|---|---|
| New confirmed cases (net Δcum) | 454 | **480** (11,886 → 12,366) | +5.7% |
| New confirmed deaths (net) | 239 | **250** (5,832 → 6,082) = stated | +4.6% |
| Community / CTE deaths (stated) | 158 / 83 | 157 / 93 | |
| Community deaths / new cases | 34.8% | 32.7% | ↓ |
| Samples / positivity (stated) | 4,239 / 10.7% | 3,669 / 13.1% | samples ↓13% |
| Alerts received | 28,665 | 28,967 (NK missing on 28 Nov, Ituri death alerts blank on 29 Nov) | |
| Validated suspects | 3,384 | 3,149 | ↓ |
| Contacts followed (mean daily %) | ~80.9% | ~79.1% (74.4–85.1%); NK 67.8–77.0% every day | ↓ 2 pts |
| Recoveries added | +173 | +139 | |
| Isolation census, end of week | 2,124 | 1,194 | series halved from 23 Nov |

- **Within the week:** 69, 66, 68, **87**, 78, 64, 48, a mean of 68.6/day (week 47 was 64.9/day). Deaths were 35, 37, 39, 35, **47**, 31, 26.
- **The week was shaped by** a mid-week NK surge (26–27 Nov: Beni 28 + 21, Mutwanga 13) and a drop on Sunday (48, the lowest since 20 Nov).
- **The Sunday 29 Nov anchor is 12,366 cases / 6,082 deaths** (CFR 49.2%), still on the old series (no Ituri +314 and no NK reconciliation).
- **Sixth broadly flat week, with a slight rise:** 472 → 458 → 442 → 454 → 480.
- **Post-anchor:** no SitRep for 30 Nov or 1 Dec was online at 2026-12-02 00:11 UTC.

## Provinces: week 48 vs week 47, cases / deaths (net cumulative change)
- **Nord-Kivu:** **255 / 151** vs 227 / 139, **cases +12% and deaths +9%**. NK led for the second week, with 53% of cases.
  - Daily counts were 34, 31, 36, **54**, 43, 26, 31.
  - The NK death/case ratio is 59%, and NK lethality is 56.1%.
- **Ituri:** **185 / 89** vs 199 / 90, −7%. Daily counts were 34, 26, 20, 27, 32, 30, 16.
- **Haut-Uélé:** 30 / 10 vs 27 / 10. Daily counts were 1, 7, 9, 3, 3, 7, **0**.
- **Tshopo:** **10 / 0** vs 1 / 0, with transmission resuming after a 6-day gap. Makiso-Kisangani had 2, 3, 3 on 24–26 Nov, and Kabondo 1 each on 28–29 Nov.
- **Nord-Ubangi, Bas-Uélé (13), Sud-Kivu (3) and Sud-Ubangi (2):** 0. SU is at 55+ days without a case. Note the NU Radi-one positive on 28 Nov, which did not enter the table.
- **Check:** 255 + 185 + 30 + 10 = 480 cases, and 151 + 89 + 10 + 0 = 250 deaths.

## Health zones, 22 Nov → 29 Nov (cum differences; cases / deaths; week 47 cases in brackets)
- **Nord-Kivu:**
  - **Beni +113 / +73** [+105] (daily 10, 10, 17, 28, 21, 12, 15). Now 1,112 / 714.
  - **Mabalako +27 / +9** [+7], ×4
  - **Oicha +26 / +5** [+29]
  - **Mutwanga +22 / +16** [+28], including 13 on 26 Nov and 5 CTE deaths on 28 Nov
  - **Katwa +16 / +19** [+16]. The SE46 profile flags Katwa as the only HZ with Rt "en hausse".
  - Musienene +14 / +10 [+7], Kalunguta +10 / +7 [+7], Kyondo +8 / +2 [+5], Butembo +7 / +8 [+7]
  - Lubero +4 / +1 [+2], Masereka +4 / 0 [+9], Vuhovi +3 / +1 [+2], Biena +1 [+2]
  - Kibirizi 0 [+1]
- **Ituri:**
  - **Bunia +53 / +28** [+59]
  - **Mandima +43 / +15** [+50]
  - **Rwampara +24 / +14** [+17]
  - **Lita +17 / +4** [+8], doubled (6 on both 26 and 27 Nov)
  - Nizi +11 / +11 [+18]
  - Mambasa +10 / +6 [+17]
  - **Mongbwalu +9 / +8** [+1], up (4 on 23 Nov and 4 on 28 Nov)
  - Fataki +7 / 0 [+2]
  - Ariwara +3 [0]
  - Mangala +3 / +2 [+18], down sharply
  - Aru +1 / +1, Bambu +1, Kambala +1, Nyankunde +1, Rimba +1
- **Haut-Uélé:** Pawa +10 / +3 [+12], **Watsa +8 / +1** [+3] (now 20 / 3), Wamba +7 / +5 [+10], Boma Mangbetu +4 / +1 [0], Rungu +1 [0], Isiro 0 [+2].
- **Tshopo:** **Makiso-Kisangani +8** [0] (now 49 / 17), Kabondo +2 [+1].
- **Compared with week 47:**
  - The Beni–Mutwanga–Oicha cluster is flat at 161 vs 162.
  - **NK spread to Mabalako, Musienene and Kalunguta: 51 vs 21.**
  - The Mandima–Mangala–Mambasa axis keeps easing: 56 vs 85.
  - Bunia is still around 53/week.
  - Lita and Mongbwalu are rising.
  - Watsa and Kisangani have re-activated.

## Response notes
- **Strikes:**
  - **No strike at the Butembo, Katwa or Musienene ETCs is mentioned in any INSP SitRep from 24 to 29 Nov.**
  - **Strikes that are reported:**
    - Tchomia (Ituri PCI, 24 Nov).
    - **A motorcyclists' strike in Bas-Uélé destroyed the PoC PK12 Isiro (ZS Viadana) handwashing devices on 25 Nov, and the PoC itself on 26 Nov.**
    - Sud-Ubangi providers' strike (24 Nov CREC).
    - 29 Nov: delayed payment of field-worker bonuses in several provinces.
- **Insecurity:**
  - **Ituri:** labs at Nizi and Lita were suspended (24–25 Nov), and PoCs Avakubi (Nia-Nia) and Iga Barrière (Nizi) are non-functional all week. Nizi and Mangala appear among the insecurity contexts.
  - **NK:** PoC Butuhe is still closed since a 26 Sep incident that killed a provider. EDS faced constraints at Oicha and Vuhovi (26 Nov), and body-bag refusals and failures at Musienene, Mutwanga and Kalunguta (27 Nov).
  - **HU:** community resistance at Watsa (25 Nov) and Isiro EDS failures. On 29 Nov there were swab refusals and a response vehicle was stoned.
  - **Tshopo:** the Bafwasende suspension is not mentioned this week.
- **Harmonisation:** Ituri "A ventiler" stays at 493 and the +314 Ituri harmonisation has still not been adopted to 29 Nov. The NK death gap is still unaddressed.
- **Capacity:**
  - **NK:** 601–699 in beds, with confirmed patients rising from 148 to 185. Occupancy was 72.4% on 519 beds (24 Nov), then 67.6% on **a new 562-bed denominator** (27 Nov). Critical patients numbered 10–30, and 225–261 patients were outside a CTE.
  - **Ituri:** 335–395 in beds (129–138 confirmed), 31–36% occupancy, 22–30 critical. The Ituri cumulative of recovered patients is 2,381 → 2,421.
  - **HU:** 53–77 in beds (the 27 Nov figure of 132 is implausible), with 53 PPL infected cumulatively.
  - **Tshopo:** 6 → 15 in beds (5–9 confirmed). There were 22 admissions on 28 Nov, but 0 confirmed in beds on 29 Nov.
  - **NU:** Wapinda is at 107.7%. **BU:** 44–51 suspects isolated without nutrition support.
- **Vaccination:**
  - **NK:**
    - Resupplied to 7,500 doses received (25 Nov). The cumulative went 6,019 → 6,459 → 6,653 → 6,794 → **6,800 on 29 Nov (only 6 that day), with 699 doses left**.
    - 819 contacts vaccinated, about 98% of them in Beni.
    - 1 serious AEFI in a BRAVO participant, who recovered.
  - **Ituri:** Ervebo for PPL in Bunia and Mongbwalu, plus the trials Tumaini, Partners, EBO-PEP, Oracle and EBOPALU. No numbers are given.
  - **HU:** 4,740 → 5,097 → 5,474 out of 6,100 doses (the 5,474 is frozen from 26 to 29 Nov).
  - **Tshopo:** 15,228 → 15,617 → 15,751 → 15,964 (106.7%), then 15,617 on 29 Nov (a reverted figure). There was 1 serious AEFI at Makiso.
- **Other:**
  - **PoC positives in Ituri:** the 74th (Irumu Centre, Nyankunde) and the 75th (Mudzi Bala, Bunia), both intercepted on 24 Nov.
  - **PoC alerts elsewhere:** a symptomatic Tanzanian traveller from Durba was intercepted at the HU PoC Makoro (24 Nov). The body of a 4-year-old from Ariwara was swabbed at an HU PoC (28 Nov).
  - On 28 Nov Ituri launched free care in 14 HZ (UG PDSS).
  - From 29 Nov the PoE section switches to period and cumulative indicators per province.

## Update collected 2026-12-16: N-0200..N-0213
Listing: `https://insp.cd/wp-json/wp/v2/media?search=SitRep&per_page=50&orderby=date`, plus `search=N214`, `search=Repartition`, an unfiltered `per_page=100&after=2026-11-20` listing and `wp/v2/posts`, read 2026-12-16 00:07–00:12 UTC with plain curl. PDFs parsed with `pdftotext -layout`; Tableau 1 and Tableau 2 (HZ rows) parsed by script and differenced day to day.

| Report date | N° | URL | Uploaded (UTC) |
|---|---|---|---|
| 30 Nov | 200 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N200_30-11-2026_corrige_VF.pdf | 2026-12-02 08:12 |
| 1 Dec | 201 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N201_01-12-2026_PEC_corrigee_VF.pdf | 2026-12-03 06:47 |
| 2 Dec | 202 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N202_02-12-2026_corrige_sources-1.pdf | 2026-12-04 10:51 |
| 3 Dec | 203 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N203_03-12-2026_corrige.pdf | 2026-12-05 10:32 |
| 4 Dec | 204 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N204_04-12-2026_corrige_VF.pdf | 2026-12-05 19:34 |
| 5 Dec | 205 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N205_05-12-2026_corrige_VF.pdf | 2026-12-07 08:56 |
| 6 Dec | 206 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N206_06-12-2026_VF-1.pdf | 2026-12-08 15:59 |
| 7 Dec | 207 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N207_07-12-2026_VF.pdf | 2026-12-09 08:07 |
| 8 Dec | 208 | https://insp.cd/wp-content/uploads/2026/12/SitRep_MVEBDB_208_08_12_2026-1-1.pdf | 2026-12-10 07:07 |
| 9 Dec | 209 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N209_09-12-2026_VF.pdf (also `_VF-1`, byte-identical) | 2026-12-10 20:46 |
| 10 Dec | 210 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N210_10-12-2026_VF.pdf | 2026-12-12 06:13 |
| 11 Dec | 211 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N211_11-12-2026_corrige_VF.pdf | 2026-12-13 08:59 |
| 12 Dec | 212 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N212_12-12-2026_VF.pdf | 2026-12-13 21:12 |
| 13 Dec | 213 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N213_13-12-2026_VF.pdf | 2026-12-15 09:52 |

- **Complete run, no missing SitRep** from N-0200 to N-0213 (30 Nov–13 Dec). **N-0214 (14 Dec) and N-0215 (15 Dec) were not online** at 2026-12-16 00:12 UTC (`search=N214` empty; guessed `SitRep_N214_14-12-2026_VF.pdf` / `_corrige_VF.pdf` return 404). No partial week 51.
- **Naming drifts:** `PEC_corrigee` (201), `corrige_sources-1` (202), `corrige` without VF (203), `VF-1` only (206; unsuffixed 404), `SitRep_MVEBDB_208_08_12_2026-1-1` (208), two identical N-0209 files 16 s apart. WordPress posts exist for each (e.g. `https://insp.cd/sitrep-n213-mve-bdbv-13-12-2026/`).
- **Upload lag:** 0.8–1.6 days after the end of the report day (N-0204 went up the same day as N-0203; N-0211 and N-0212 both on 13 Dec).
- **Weekly CNC profile "SE47"** (`https://insp.cd/wp-content/uploads/2026/12/Repartition_hebdomadaire_des_cas_deces_letalite_SE47_2026.pdf`, uploaded 2026-12-07 08:51) — see below. SE48 and SE49 profiles are not posted (404).

## Consistency (30 Nov–13 Dec)
- **Reconciliation:**
  - Δcumulative equals the stated 24 h count for cases and deaths, nationally, by province and by HZ, on every day from 30 Nov to 12 Dec (script check). The 29 Nov → 30 Nov step also reconciles (12,366 + 60 = 12,426; 6,082 + 40 = 6,122; Ituri 8,265 + 28, NK 3,371 + 30, HU 583 + 2, Tshopo deaths 35 + 2).
  - **Single exception, 13 Dec: Nord-Ubangi silent revision.** NU goes 10 / 1 → **11 / 2** (Wapinda 6 / 1 → 7 / 2) with 0 stated new cases and deaths. National Δ is therefore **+68 cases / +37 deaths vs stated 67 / 36**. This aligns the table with the NU PEC text, which has said "cumul 11 confirmés" since 27 Nov (lethality "28,5 %… 1 décès communautaire" on 1 Dec), probably the 28 Nov Radi-one positive. It is a back-fill, not 13 Dec incidence.
  - Province rows sum to the national totals on every day; deaths always equal community + CTE.
  - Recoveries: 3,421 → 3,451 → 3,474 → 3,512 → 3,543 → 3,565 → 3,596 → 3,612 → 3,637 → 3,658 → 3,671 → 3,683 → 3,715 → 3,721 → 3,729 (always rising; +191 in week 49, +117 in week 50).
  - **No back-calculation needed.**
- **No harmonisation step yet:**
  - **Ituri "A ventiler" stays at 0 / 493** every day (lethality "NA", except "#DIV/0!" again on 8 Dec). Ituri deaths move only by stated counts, 3,904 → 4,104. **No +314 Ituri step.**
  - **From N-0206 (6 Dec) every SitRep carries a new bullet:** "Un travail sur l'harmonisation et la conciliation des données est en cours … entre l'équipe du pilier Gestion des Données et les provinces de l'Ituri et de Tshopo. Une réunion d'harmonisation avec les parties prenantes sera tenue pour validation." The data-management pillar lists "ventilation des décès non attribués aux zones de santé, particulièrement en Ituri". **A harmonisation step (Ituri deaths and/or Tshopo cases) looks imminent but had not landed by 13 Dec.**
  - **Nord-Kivu:** deaths move only by stated counts, 1,891 → 2,233. No reconciliation.
  - **Tshopo:** table stuck at 121 / 38 from 9 Dec, but the 12 Dec lab text reports "3 nouveaux cas confirmés et validés (1 vivant, 2 décès)" not in the table, and the 8 Dec lab text reports 1 new confirmed case on a day with Tshopo 0 (Tshopo +1 came on 9 Dec). The Tshopo treatment register counts 27 deaths among 85–86 treated confirmed.
  - **Haut-Uélé deaths:** HU table deaths are frozen at 252 from 6 to 13 Dec (week 50: 0 deaths on 11 cases), while the HU PEC text reports confirmed CTE deaths on 7 Dec (Isiro), 9 Dec (Durba), 11 Dec (1) and 12 Dec (2). Likely ~4–5 HU deaths not yet in the table.
- **No new HZ:** 69/178 HZ and 249 aires unchanged all period (N-0208 Tableau 1 misprints "69/167 (41,3 %)"). Re-activated HZ: Mahagi and Drodro (1 Dec), Nia-Nia and Rimba (2 Dec), **Lolwa (6 Dec; silent since 30 Oct per SE47; 12 cases to 13 Dec)**, **Komanda (8 Dec)**, Bambu (12 Dec).
- **Template change from N-0206 (6 Dec):** faits saillants reduced to three bullets; **no national sample total or positivity is stated any more** (CSV `samples`/`positives` blank from 6 Dec). Lab lines are still given by province; their sums are computed below. The Tableau 3 alert table gains columns; totals are taken from the text.
- **Stated vs lab-line samples (30 Nov–5 Dec):** 514 = 514; 543 = 543; 567 = 567; 491 vs 488; **631 vs 541**; **443 vs 582** (the 5 Dec 20.3% positivity is built on 443, not reproducible). Computed lab sums 6–13 Dec: 527, 421, ~610, 578, 461, 531, 575, ~509 (HU missing on 13 Dec).
- **Copy, draft and editorial artefacts:**
  - **N-0200:** HU PEC "18 patients hospitalisés" (53–77 on other days). Recovered +30 vs text "25 guéris".
  - **N-0203:** HU PEC "73 patients… dont 29 confirmés et 86 suspects" (inconsistent).
  - **N-0204:** **Ituri contact list drops from 15,231 to 9,252** (then 6,756 on 5 Dec, 7,800–9,500 after) — a list purge/release, not a performance change; Ituri % stays 90–93%. NK vaccination paragraph absent (also 5 Dec). **Tshopo vaccination reverts to 15,617 / 280 left** (the 25 Nov figure, 16,361 on 1 Dec).
  - **N-0206:** NK vaccination cumulative 7,499 (≈ 3 Dec 7,495).
  - **N-0208:** Tableau 4 captioned "7 décembre"; **its Ituri contact row (7,831 / 7,243, 92.5%) is identical to 9 Dec**; NK EDS "2 corps swabés (8 échecs)" for 69 EDS; HZ denominator "167".
  - **N-0210 and N-0212:** drafting notes left in the text: "(passage supprimé : « 14 positifs … »; source : 2026_12_10_SITREP_BAS_UELE.pptx, diapo 13)", "source : 12_12_2026_PRESENTATION_SGI_TSHOPO.pptx, diapo 18", "PRESENTATION_ITURI_MVE_12_Décembre_2026.pptx, diapo 21", "chiffres accolés".
  - **N-0213:** HU vaccination copied from 12 Dec (8,162).
- **Big daily values:** 90 cases on 5 Dec (highest since 17 Nov (109); Mangala 14 after 0–3/day; Mutwanga 10), 52 deaths on 6 Dec (36 community; highest daily death count since at least 10 Oct; 50 on 9 and 10 Dec), 23 CTE deaths on 10 Dec. No negative revisions.

## Daily series
| Date | N° | Cum cases | Cum deaths | New cases | New deaths (comm/CTE) | Samples | Positivity | Contacts seen/listed (%) | Isolated | Cum recovered |
|---|---|---|---|---|---|---|---|---|---|---|
| 30 Nov | 200 | 12,426 | 6,122 | 60 | 40 (26/14) | 514 | 12.4% | 31,204/38,367 (81.3) | 1,197 | 3,451 |
| 1 Dec | 201 | 12,484 | 6,162 | 58 | 40 (25/15) | 543 | 10.7% | 32,065/39,496 (81.2) | 1,244 | 3,474 |
| 2 Dec | 202 | 12,550 | 6,209 | 66 | 47 (27/20) | 567 | 11.6% | 31,048/38,677 (80.3) | 1,194 | 3,512 |
| 3 Dec | 203 | 12,617 | 6,258 | 67 | 49 (30/19) | 491 | 13.6% | 30,741/37,217 (82.6) | 1,117 | 3,543 |
| 4 Dec | 204 | 12,668 | 6,289 | 51 | 31 (20/11) | 631* | 8.1% | 26,141/31,721 (82.4)† | 1,074 | 3,565 |
| 5 Dec | 205 | 12,758 | 6,332 | **90** | 43 (30/13) | 443* | 20.3% | 22,933/28,319 (81.0)† | 1,019 | 3,596 |
| **6 Dec** | 206 | **12,840** | **6,384** | 82 | **52** (36/16) | (527) | – | 23,316/31,078 (75.0) | 970 | 3,612 |
| 7 Dec | 207 | 12,888 | 6,416 | 48 | 32 (15/17) | (421) | – | 25,659/31,581 (81.2) | 1,013 | 3,637 |
| 8 Dec | 208 | 12,956 | 6,445 | 68 | 29 (15/14) | (~610) | – | 24,647/30,215 (81.6) | 1,073 | 3,658 |
| 9 Dec | 209 | 13,037 | 6,495 | 81 | 50 (35/15) | (578) | – | 25,394/30,309 (83.8) | 1,082 | 3,671 |
| 10 Dec | 210 | 13,105 | 6,545 | 68 | 50 (27/23) | (461) | – | 24,700/30,877 (80.0) | 1,053 | 3,683 |
| 11 Dec | 211 | 13,158 | 6,575 | 53 | 30 (15/15) | (531) | – | 26,019/31,420 (82.8) | 1,083 | 3,715 |
| 12 Dec | 212 | 13,210 | 6,598 | 52 | 23 (14/9) | (575) | – | 25,712/31,353 (82.0) | 1,082 | 3,721 |
| **13 Dec** | 213 | **13,278** | **6,635** | 67 (+1 NU back-fill) | 36 (29/7) (+1 NU) | (~509) | – | 25,399/32,169 (79.0) | 1,102 | 3,729 |

\*Stated totals not reproducible from lab lines (541 and 582). Brackets: computed lab-line sums, not stated. †Ituri contact list shrinks from ~16,000 to 6,700–9,500 from 4 Dec.

- Alerts received: 5,323 / 5,347 / 5,728 / 4,487 / 5,651 / 4,625 / 4,249 (wk 49); 4,400 / 5,944 / 4,955 / 4,593 / 4,849 / 4,787 / 4,298 (wk 50). All 6–7 provinces transmitted every day (no partial-alert day).
- Validated suspects: 557 / 531 / 540 / 449 / 567 / 433 / 361; 499 / 566 / 566 / 439 / 510 / 447 / 435. From 9 Dec the text adds "only X investigated": 444 (78.4%), 370, 439, 374, 369 (≈84–86%).
- Cumulative cases crossed 13,000 on 9 Dec; national CFR reached 50.0% on 11 Dec.

## Weekly aggregates: epi weeks 49 (Mon 30 Nov–Sun 6 Dec) and 50 (7–13 Dec) vs week 48
| | Wk 48 | Wk 49 | Wk 50 |
|---|---|---|---|
| New confirmed cases (net Δcum) | 480 | **474** (12,366 → 12,840) | **438** (12,840 → 13,278) = 437 stated + 1 NU back-fill |
| New confirmed deaths (net) | 250 | **302** (6,082 → 6,384) = stated | **251** (6,384 → 6,635) = 250 stated + 1 NU |
| Community / CTE deaths (stated) | 157 / 93 | **194 / 108** | **150 / 100** |
| Community deaths / new cases | 32.7% | 40.9% | 34.3% |
| Samples / positivity (stated) | 3,669 / 13.1% | 3,189 over 6 days (no 6 Dec total) | not stated (lab-line sums ~3,690) |
| Alerts received | 28,967 (partial) | 35,410 | 33,826 |
| Validated suspects | 3,149 | 3,438 | 3,462 |
| Contacts followed (mean daily %) | ~79.1% | ~80.5% (75.0–82.6) | ~81.5% (79.0–83.8) |
| Recoveries added | +139 | +191 | +117 |
| Isolation census, end of week | 1,194 | 970 | 1,102 |

- **Within week 49:** 60, 58, 66, 67, 51, **90**, 82 (mean 67.7/day); deaths 40, 40, 47, 49, 31, 43, **52**. Deaths +21% on a flat case count, driven by community deaths (Beni 105 deaths on 133 cases).
- **Within week 50:** 48, 68, 81, 68, 53, 52, 67 (mean 62.4/day); deaths 32, 29, 50, 50, 30, 23, 36.
- **Sunday anchors:** **6 Dec = 12,840 / 6,384** (CFR 49.7%); **13 Dec = 13,278 / 6,635** (CFR 50.0%; includes the +1/+1 NU back-fill). Both on the old series (no Ituri +314, no NK reconciliation).
- **Trajectory (weekly cases):** 472 → 458 → 442 → 454 → 480 → 474 → **438**. Week 50 is the lowest since week 46, entirely from Ituri (−18%); NK is flat at ~272.
- **Partial week 51:** no data (N-0214 not online).

## Provinces: weeks 49 and 50, cases / deaths (net cumulative change)
- **Nord-Kivu:** wk 49 **271 / 182** (vs 255 / 151); wk 50 **272 / 160**. Daily wk 49: 30, 30, 42, 45, 33, 42, 49; wk 50: 36, 38, 41, 42, 29, 35, 51. NK = 57% then 62% of national cases; NK lethality 57.1% (13 Dec).
- **Ituri:** wk 49 **187 / 110** (vs 185 / 89); wk 50 **153 / 90**. Daily wk 49: 28, 27, 21, 21, 15, 43, 32; wk 50: 11, 28, 39, 24, 22, 14, 15.
- **Haut-Uélé:** wk 49 15 / 7; wk 50 11 / 0 (table deaths frozen; PEC text reports ~4–5 CTE deaths).
- **Tshopo:** wk 49 1 / 3 (Kabondo 1 on 5 Dec; 3 CTE deaths at Makiso-Kisangani); wk 50 1 / 0 (Makiso-Kisangani 9 Dec). Lab text on 12 Dec claims 3 more confirmed (not in table).
- **Nord-Ubangi:** wk 50 +1 / +1 (back-fill on 13 Dec, Wapinda). **Bas-Uélé (13 / 4), Sud-Kivu (3 / 1), Sud-Ubangi (2 / 1):** 0.
- **Check:** wk 49 271 + 187 + 15 + 1 = 474 and 182 + 110 + 7 + 3 = 302; wk 50 272 + 153 + 11 + 1 + 1 = 438 and 160 + 90 + 0 + 0 + 1 = 251.

## Health zones (cum differences; cases / deaths; wk 48 cases in brackets)
| HZ | Wk 49 | Wk 50 | Cum 13 Dec |
|---|---|---|---|
| **Beni** (NK) | **133 / 105** [113] | **128 / 74** | 1,373 / 893 |
| **Katwa** (NK) | 15 / 20 [16] | **35 / 26** | 779 / 509 |
| Mutwanga (NK) | **36 / 17** [22] | 20 / 17 | 221 / 94 |
| Oicha (NK) | 30 / 14 [26] | 21 / 11 | 237 / 103 |
| Musienene (NK) | 17 / 6 [14] | 14 / 4 | 221 / 110 |
| Mabalako (NK) | 11 / 7 [27] | 12 / 6 | 191 / 71 |
| Kyondo (NK) | 4 / 2 [8] | **12 / 1** | 79 / 31 |
| Kalunguta (NK) | 6 / 2 [10] | 9 / 6 | 154 / 80 |
| Butembo (NK) | 5 / 4 [7] | 8 / 7 | 382 / 238 |
| Masereka / Vuhovi / Lubero / Biena (NK) | 8 / 3, 1 / 0, 3 / 0, 2 / 2 | 3 / 0, 7 / 3, 3 / 5, 0 / 0 | |
| **Bunia** (Ituri) | 37 / 20 [53] | **28 / 15** | 2,275 / 845 |
| **Mandima** (Ituri) | 37 / 27 [43] | 27 / 17 | 792 / 394 |
| **Rwampara** (Ituri) | 34 / 14 [24] | 26 / **23** | 1,334 / 523 |
| Mangala (Ituri) | **20 / 7** [3] (14 on 5 Dec) | 7 / 6 | 498 / 195 |
| Nizi (Ituri) | 12 / 8 [11] | **20 / 3** (8 on 8 Dec) | 942 / 357 |
| Mambasa (Ituri) | 18 / 14 [10] | 13 / 10 | 217 / 128 |
| Mongbwalu (Ituri) | 12 / 9 [9] | 8 / 5 | 769 / 387 |
| Lita (Ituri) | 7 / 6 [17] | 7 / 6 | 390 / 193 |
| **Lolwa** (Ituri) | 2 / 0 [0] | **10 / 1** | 49 / 12 |
| Others (Ituri) | Nia-Nia 3, Drodro 2, Fataki 1, Mahagi 1, Rimba 1 | Komanda 3, Bambu 2, Fataki 2 | |
| Watsa (HU) | 8 / 4 [8] | 4 / 0 | 32 / 7 |
| Other HU | Boma Mangbetu 2, Pawa 2 (2 d), Wamba 2 (1 d), Isiro 1 | Wamba 5, Isiro 1, Pawa 1 | |
| Tshopo | Kabondo 1 (Makiso-Kisangani 0 / 3) | Makiso-Kisangani 1 | Makiso 50 / 20 |

- **Beni–Mutwanga–Oicha cluster:** 161 → 199 → 169. Beni dipped on 11 Dec (9) then 26 on 13 Dec.
- **Katwa–Butembo axis rising:** 23 → 20 → **43** (Katwa 0, 4, 3, 7, 6, 8, 7 in wk 50). Katwa was flagged "en hausse" in SE46; SE47 Rt 1.35 median (last week 0.90).
- **Ituri easing:** Bunia 53 → 37 → 28; Mandima 43 → 37 → 27; Lita 17 → 7 → 7. Pockets: Mangala spike on 5 Dec, Nizi 20, Lolwa and Komanda re-activated.
- Deaths on 0 cases (CTE deaths in HZ without a case that day) are frequent: Biena, Butembo, Katwa, Lubero, Mabalako (NK); Aru, Bambu, Fataki, Lita, Mangala, Nia-Nia, Nizi, Nyankunde (Ituri).

## SE47 profile (uploaded 2026-12-07)
- **Ebola block 22–28 Nov (Sun–Sat, SitReps 192–198):** 497 cases / 246 deaths; Ituri 197 / 91, NK 253 / 145, HU 38 / 10, Tshopo 9 / 0. Matches our series. Cumulative page = N-0198 (12,318 / 6,056); 493 non-ventilated deaths excluded from the province table. Source line: "extraction BVD-sitrep-pipeline".
- **Rt page (EpiDynamics, EpiEstim, 3 weeks to 30 Nov; "Rt_status.zs.table.Weekly_30Nov.csv"):**
  - **Mandima: 13 cases in 7 d [58 corrected], Rt median 1.05, last week 0.83, 2/3 weeks >1, r = 0.002, "En hausse" (doubling ×2 in 334 d)** — the only HZ "en hausse".
  - Katwa 7 [25], Rt 1.35 / 0.90, 2/3 weeks >1, r = −0.074, stable/baisse.
  - Rwampara 5 [24], 1.17 / 0.71, 2/3, stable/baisse.
  - Bunia 5 [21], 0.80 / 0.56, 1/3, stable/baisse.
  - Beni 4 [56], 0.88 / 0.65, 1/3, stable/baisse.
  - 0 other HZ with Rt > 1 and ≥5 cases; 9 HZ without estimable Rt.
- **HZ status:** new AS Kambala (Kambala, 25 Nov) and Mbau (Nizi, 23 Nov); 0 new HZ. 24 HZ silent ≥21 d, 12 with active neighbours (Lubunga, Aungba, Gombari, Boga, Adja, Gety, Damas, Manguredjipa, Logo, Tchomia, **Lolwa (30 d; re-activated 6 Dec)**, Mahagi (25 d; re-activated 1 Dec)).
- **Deaths, 21 d (9–29 Nov) vs previous 21 d:** under-5 share of confirmed deaths 22.7% vs 34.1%; community share of under-5 deaths 87.8% vs 94.8%. Beni 68 community deaths (50% of community deaths), Oicha 15, Mabalako 11. The line list is flagged as incomplete for recent entries (deaths 183 vs 226).

## Response notes
- **Strikes / pay:** **strike of providers at CT Masereka** reported from 5 Dec and still on 13 Dec (NK completeness 63–79%, missing HZ Oicha, Katwa, Kalunguta, Musienene, Masereka, Kyondo). Payment arrears 3 months (NK PoC) and >4 months (some CREC actors) on 13 Dec. BU: pay commission sequestered at BC Ganga by would-be providers (12 Dec); pay missions escorted.
- **Insecurity:** armed sabotage attempt at CS Ngongolio (NK, 1 Dec); population flight from AS Mambunga and Vube (Rungu, HU) after an armed incursion (1 Dec); armed incursion in Sasa chiefdom (Ango, BU, 1–2 Dec); Tshopo: threats/assaults on responders and arbitrary arrest of two treating doctors in ZS Lubunga (3–5 Dec). PoCs Avakubi, Iga-Barrière, Butuhe still closed (30 Nov).
- **Contacts:** NK 66.4–80.5% every day (list 17,955 → 21,415, growing); HU 63.9–82.5%; Ituri 84–93% on a list cut from ~16,000 to ~8,000 (4–5 Dec); Tshopo 82–96%.
- **EDS / PCI:** NK carry-over of 65–99 EDS to the next day; NK deaths split (5 Dec) 35 community / 41 health facility / 11 CTE, (7 Dec) 18 / 56 / 10. Ituri EDS completion 57–86%, swab failures 11–23%. Tshopo EDS 0/12 on 4 Dec (no trained morgue agents). PPL infections: NK 1 (4 Dec), 1 Beni (8 Dec), 1 Musienene (7 Dec), 2 (10 Dec, Beni and Butembo), 1 Katwa (12 Dec); HU cumulative 57 PPL infected.
- **Capacity:** NK 587–718 in beds (115–194 confirmed), occupancy 58–80% of 562 beds, suspect beds 90–97% full from 8 Dec, 15–27 critical. Ituri 292–370 in beds (109–141 confirmed), 28–34%, 15–35 critical; Ituri cumulative recovered 2,446 → 2,499 (4 Dec). HU 20–77 in beds (cum recovered 264 → 290). Tshopo 4–21 in beds; 85–86 confirmed treated (Remdesivir 82–83, MBP134 3): 57 recovered, 27 died, 1 escaped; PEP 814 → 935.
- **Vaccination:**
  - **NK:** 6,901 (30 Nov) → 6,976 → 7,286 → **7,495 on 3 Dec with only 4 doses left** → no figure 4–7 Dec → **resupplied to 10,500 doses received (8 Dec)** → 7,731 → 8,019 → 8,365 → 8,878 → 9,336 → **9,796 on 13 Dec** (8,028 PPL, 1,768 contacts incl. 977 high-risk; 703 doses left). Daily 232–513 from 8 Dec, mostly Beni (≈65%).
  - **HU:** 5,946 → 5,996 → 6,099 / 6,100 (stock exhausted 3–5 Dec) → **new 4,000 Ervebo doses at Durba (5 Dec)** → 6,559 (9 Dec) → 7,263 (11 Dec) → 8,162 (12–13 Dec, 94% of 8,687 pre-registered), Watsa only.
  - **Ituri:** Ervebo with MSF (Bunia 4,892, Mongbwalu 683 on 3 Dec); new series cum 6,017 (10 Dec) → 6,118 → 6,174 (Bunia 3,151, Rwampara 2,072, Mongbwalu 949).
  - **Tshopo:** 16,361 (1 Dec) → 15,617 (4 Dec, reverted) → 16,663 (9 Dec) → 16,809 (13 Dec, 112.4% of target).
- **Other:** Ituri free care launched (30 Nov) and lab extension planned to Fataki, Bambu-mine, Mangala (1 Dec). BU: a positive patient escaped from Viadana (8 Dec), status unclear. **MSF announced the end of its activities in Yakoma and Wapinda (NU), with support until 31 Dec 2026** (13 Dec).

## Update collected 2026-12-23: N-0214..N-0221
Listing: `https://insp.cd/wp-json/wp/v2/media?search=SitRep&per_page=50&orderby=date` (also `search=MVE`, `Profil`, `SE4`, `SE5`, `profil`, `epidemiologique`, `SE49`, `SE50`, `semaine`, `hebdo`, `Repartition`, `letalite`, `Rt`, and an unfiltered `after=2026-12-14` listing), read 2026-12-23 00:05–00:10 UTC. PDFs parsed with `pdftotext -layout`; Tableau 1/2 parsed by script and differenced HZ by HZ from N-0213.

| Report date | N° | URL | Uploaded (UTC) |
|---|---|---|---|
| 14 Dec | 214 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N214_14-12-2026_VF.pdf | 2026-12-16 06:09 |
| 15 Dec | 215 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N215_15-12-2026_VF.pdf | 2026-12-17 08:06 |
| 16 Dec | 216 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N216_16-12-2026_VF.pdf | 2026-12-18 15:31 |
| 17 Dec | 217 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N217_17-12-2026.pdf (also `-1`, byte-identical, 30 s later) | 2026-12-18 15:35 |
| 18 Dec | 218 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N218_18-12-2026_VF.pdf | 2026-12-20 04:59 |
| 19 Dec | 219 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N219_19-12-2026_VF.pdf | 2026-12-21 13:07 |
| 20 Dec | 220 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N220_20-12-2026_VF.pdf | 2026-12-22 19:58 |
| 21 Dec | 221 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N221_21-12-2026_VF.pdf | 2026-12-22 20:06 |

- **Complete run, no missing SitRep** 14–21 Dec. **N-0222 (22 Dec) not online** at 2026-12-23 00:10 UTC (`SitRep_N222_22-12-2026_VF.pdf`, `_corrige_VF.pdf`, unsuffixed: all 404). Upload lag 1.0–1.9 days after the end of the report day; N-0216+N-0217 and N-0220+N-0221 were uploaded in pairs.
- **Weekly profiles:** none since SE47 (uploaded 7 Dec). `Repartition_hebdomadaire_des_cas_deces_letalite_SE48/49/50/51_2026.pdf` all 404; no other profile or Rt document in the media library. **No Rt by HZ available.**

## Consistency (14–21 Dec)
- **Full reconciliation:** Δcumulative = stated 24 h counts for cases and deaths on every day, nationally, by province and by HZ (script check from N-0213). Province rows sum to national; deaths = community + CTE every day; Tableau 1 = Tableau 2 = header. Recoveries 3,729 → 3,760 → 3,782 → 3,790 → 3,805 → 3,815 → 3,849 → 3,858 → 3,885 (always rising; +129 in week 51). **No back-fill, reclassification or negative revision.**
- **No harmonisation step:** Ituri "A ventiler" stays 0 / 493 (respelled "À ventiler" from N-0217); no Ituri death step; NK deaths move only by stated counts (2,233 → 2,423). **The harmonisation bullet ("travail sur l'harmonisation et la conciliation… Ituri et Tshopo… réunion d'harmonisation") was last printed in N-0217 and is dropped from N-0218** without any visible data change — the step may still come, or may have been abandoned/deferred.
- **Tshopo** table frozen at 121 / 38 since 9 Dec (lab text every day: 0 new confirmed). **Nord-Ubangi** 11 / 2, Bas-Uélé 13 / 4, Sud-Kivu 3 / 1, Sud-Ubangi 2 / 1 unchanged.
- **Haut-Uélé deaths** move again: 252 → 253 (14 Dec, Wamba), 254 (15 Dec, Watsa), 255 (21 Dec, Watsa CTE on 0 cases). N-0217 PEC text still says "1 décès du jour" for HU with table 0. The ~4–5 HU CTE deaths flagged in week 50 are not visibly back-filled.
- **No new HZ** (69/178, 249 AS). Sporadic re-appearances: Ariwara (19 Dec, 1 / 1; cum 12), Fataki (18 Dec), Nia-Nia (20 Dec), Komanda (17, 21 Dec), Kilo 3 on 14 Dec.
- **Template/editorial:** N-0214 contact table switches to "contacts sous suivi / vus" by province (Ituri list 4,658 on 14 Dec, 4,027 on 17 Dec vs 8,500–11,500 other days — partial reporting, Bunia/Rwampara missing 18–19 and 21 Dec). N-0217 caption typo "RépaTableau 2.". N-0219 HU lab text garbled ("62 échantillons… 55 positifs, dont 50 initiaux") vs HU 0 new — ignore. N-0221 flags Mandima contact double counting. Isolation census identical 15 and 16 Dec (1,135). No national sample total (computed lab-line sums: 529, 499, 641, 606, 776, ~617, 517, 541).
- **Context:** response-worker strike in NK (contacts NK 65.6–67.6% 15–17 Dec; Beni 32% on 17 Dec) **lifted evening 17 Dec**; PoC strike at Beni/Oicha/Mabalako (since 14 Dec, primes unpaid >3 months) continues to 21 Dec. 18–20 Dec MoH/WHO DG/Africa CDC delegation in Beni; **20 Dec official launch of the BDBV vaccine clinical trial (Tumaini) in Beni**; 5th Tumaini site at Rwampara (Ituri). 21 Dec anthrax response in Mutwanga (dead hippos/buffalo, Virunga). Armed attacks displacing contacts in Rungu/Boma Mangbetu (HU).

## Daily series
| Date | N° | Cum cases | Cum deaths | New cases | New deaths (comm/CTE) | Lab lines (computed) | Contacts seen/listed (%) | Alerts / validated | Isolated | Cum recovered |
|---|---|---|---|---|---|---|---|---|---|---|
| 14 Dec | 214 | 13,346 | 6,678 | 68 | 43 (26/17) | 529 | 21,460/28,842 (74.4) | 4,724 / 473 | 1,104 | 3,760 |
| 15 Dec | 215 | 13,392 | 6,710 | 46 | 32 (19/13) | 499 | 23,713/31,873 (74.4) | 5,793 / 556 | 1,135 | 3,782 |
| 16 Dec | 216 | 13,445 | 6,741 | 53 | 31 (20/11) | 641 | 23,009/30,910 (74.4) | 4,531 / 492 | 1,135 | 3,790 |
| 17 Dec | 217 | 13,493 | 6,767 | 48 | 26 (14/12) | 606 | 18,410/25,055 (73.5) | 5,533 / 459 | 1,143 | 3,805 |
| 18 Dec | 218 | 13,566 | 6,800 | **73** | 33 (22/11) | 776 | 20,669/26,575 (77.8) | 5,361 / 542 | 1,036 | 3,815 |
| 19 Dec | 219 | 13,637 | 6,843 | 71 | **43** (28/15) | ~617 | 20,494/25,986 (78.9) | 5,172 / 447 | 909 | 3,849 |
| **20 Dec** | 220 | **13,709** | **6,879** | 72 | 36 (26/10) | 517 | 21,343/27,561 (77.4) | 4,553 / 291 | 946 | 3,858 |
| 21 Dec | 221 | 13,759 | 6,917 | 50 | 38 (24/14) | 541 | 24,137/30,712 (78.6) | 5,649 / 493 | 890 | 3,885 |

## Weekly aggregate: epi week 51 (Mon 14–Sun 20 Dec) vs week 50
| | Wk 50 | Wk 51 |
|---|---|---|
| New confirmed cases (net Δcum) | 438 (incl. +1 NU back-fill) | **431** (13,278 → 13,709) = stated |
| New confirmed deaths (net) | 251 | **244** (6,635 → 6,879) = stated |
| Community / CTE deaths | 150 / 100 | **155 / 89** |
| Community deaths / new cases | 34.3% | 36.0% |
| Alerts / validated suspects | 33,826 / 3,462 | 35,667 / 3,260 |
| Contacts followed (daily %) | ~81.5% | 73.5–78.9% (mean ~76%; list definition changed 14 Dec) |
| Recoveries added | +117 | +129 |
| Isolation census, end of week | 1,102 | 946 |

- **Daily cases:** 68, 46, 53, 48, 73, 71, 72 (mean 61.6/day); first half 215 (14–17 Dec, strike period), second half 216 in 3 days (18–20 Dec, after strike lifted — likely partly catch-up of detection). Deaths: 43, 32, 31, 26, 33, 43, 36.
- **Sunday anchor 20 Dec = 13,709 / 6,879** (CFR 50.2%), old series (no Ituri +314, no NK reconciliation).
- **Trajectory (weekly cases):** 458 → 442 → 454 → 480 → 474 → 438 → **431**; deaths 250 → 302 → 251 → **244**.
- **Partial week 52:** 21 Dec 50 cases / 38 deaths (NK 35 / 26, Ituri 15 / 11, HU 0 / 1).

## Provinces: week 51 cases / deaths (net cumulative change)
- **Nord-Kivu: 284 / 164** (wk 50 272 / 160). Daily 38, 30, 36, 33, **53**, 46, 48 (53 = highest NK day since 26 Nov). NK = 66% of national cases; NK lethality 57.1%.
- **Ituri: 141 / 78** (wk 50 153 / 90). Daily 27, 15, 17, 15, 19, 25, 23. Lowest Ituri week since at least week 47 (wk 48 185, wk 49 187, wk 50 153).
- **Haut-Uélé: 6 / 2** (wk 50 11 / 0): Watsa 4 (1), Pawa 1, Wamba 1 (1).
- **Tshopo 0 / 0** (wk 50 1 / 0). Nord-Ubangi, Bas-Uélé, Sud-Kivu, Sud-Ubangi 0.
- **Check:** 284 + 141 + 6 = 431; 164 + 78 + 2 = 244.

## Health zones, week 51 (cases / deaths; wk 50 in brackets; cum 20 Dec)
| HZ | Wk 51 | Cum 20 Dec |
|---|---|---|
| **Beni** (NK) | **108 / 71** [128 / 74] | 1,481 / 964 |
| **Mutwanga** (NK) | **49 / 29** [20 / 17] | 270 / 123 |
| **Oicha** (NK) | 32 / 20 [21 / 11] | 269 / 123 |
| **Kalunguta** (NK) | **25 / 3** [9 / 6] | 179 / 83 |
| Katwa (NK) | 21 / 18 [35 / 26] | 800 / 527 |
| Musienene (NK) | 12 / 8 [14 / 4] | 233 / 118 |
| Butembo (NK) | 12 / 7 [8 / 7] | 394 / 245 |
| Mabalako (NK) | 12 / 5 [12 / 6] | 203 / 76 |
| Vuhovi / Kyondo / Masereka / Lubero (NK) | 5 / 1, 4 / 1, 4 / 0, 0 / 1 | |
| **Bunia** (Ituri) | **35 / 14** [28 / 15] | 2,310 / 859 |
| Mandima (Ituri) | 25 / 10 [27 / 17] | 817 / 404 |
| Rwampara (Ituri) | 20 / 12 [26 / 23] | 1,354 / 535 |
| Mambasa (Ituri) | **16 / 12** | 233 / 140 |
| Mangala (Ituri) | 15 / 12 [7 / 6] | 513 / 207 |
| Nizi (Ituri) | 13 / 10 | 955 / 367 |
| Mongbwalu / Lita / Kilo / Lolwa (Ituri) | 4 / 3, 4 / 2, 3 / 2, 2 / 0 | |
| Ariwara / Nia-Nia / Komanda / Fataki (Ituri) | 1 / 1, 1 / 0, 1 / 0, 1 / 0 | |
| Watsa / Pawa / Wamba (HU) | 4 / 1, 1 / 0, 1 / 1 | |

- Beni down for a second week (133 → 128 → 108) but Mutwanga (+145%), Oicha and Kalunguta rose: the Beni–Mutwanga–Oicha–Kalunguta cluster = 214 cases (75% of NK). Katwa fell back (35 → 21).
- Ituri: Bunia up slightly, Rwampara/Mandima down; Mambasa and Mangala active.
- 21 Dec (week 52 day 1): Beni 17, Oicha 9, Bunia 5, Kalunguta 3; Butembo +3 CTE deaths on 0 cases.

## Update collected 2026-12-30: N-0222..N-0227
Listing: `https://insp.cd/wp-json/wp/v2/media?search=SitRep&per_page=20&orderby=date` (also `search=N225`, `N228`, `profil`, `SE50/51/52`, `Repartition`, `hebdo`, `letalite`, `semaine`, `MVE`, `Rt`, `epidemiologique`, and an unfiltered `after=2026-12-22` listing), read 2026-12-30 00:06–00:11 UTC. PDFs parsed with `pdftotext -layout`; Tableau 2 parsed by script and differenced HZ by HZ from N-0221 (and N-0220 for the week).

| Report date | N° | URL | Uploaded (UTC) |
|---|---|---|---|
| 22 Dec | 222 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N222_22-12-2026_VF.pdf | 2026-12-24 08:47 |
| 23 Dec | 223 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N223_23-12-2026_VF.pdf | 2026-12-24 19:55 |
| 24 Dec | 224 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N224_24-12-2026_VF.pdf | 2026-12-26 08:10 |
| 25 Dec | 225 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N225_25-12-2026_VF-2.pdf (`_VF` and `_VF-1` return 404) | 2026-12-27 07:57 |
| 26 Dec | 226 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N226_26-12-2026_VF.pdf (also `-1`, byte-identical, 2026-12-29 00:10) | 2026-12-28 07:15 |
| 27 Dec | 227 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N227_27-12-2026_VF.pdf | 2026-12-29 00:14 |

- **Complete run 22–27 Dec, no missing SitRep despite Christmas.** Upload lag 1.4–2.0 days after the end of the report day (N-0224 posted 26 Dec, N-0225 27 Dec). **N-0228 (28 Dec) and N-0229 (29 Dec) not online** at 2026-12-30 00:11 UTC (`SitRep_N228_28-12-2026_VF.pdf`, unsuffixed, `_VF-1`; `SitRep_N229_29-12-2026_VF.pdf`: all 404; newest media item is the SE50 profile at 2026-12-29 00:29).
- **Weekly profiles:** **SE48, SE49 and SE50 were uploaded together on 2026-12-29 00:21–00:29** (`Repartition_hebdomadaire_des_cas_deces_letalite_SE48/49/50_2026.pdf`; CNC meetings of 9, 16 and 23 Dec). SE51 and SE52 return 404. The SE50 Ebola block uses N-0219 (13,637 / 6,843). Its 7-day block (13–19 Dec): 426 cases (−5.8%), 245 deaths, Ituri 133, NK 287, HU 6. It shows 0 new HZ and 27 HZ silent for ≥21 days, 8 of them with active neighbours (Gombari, Adja, Gety, Boga, Tchomia, Nyankunde, Damas, Aru). Community deaths over 21 days (30 Nov–20 Dec): Oicha 26, Katwa 24, Beni 16 (line list incomplete). Lab: 3,957 samples in 7 days, positivity 14.6%, "plateau". **No Rt page by HZ in SE48–SE50.**

## Consistency (22–27 Dec)
- **Mostly reconciled:** province rows sum to the national figure, HZ rows sum to the province, and deaths = community + CTE every day. Δcumulative = stated 24 h counts on 22, 23 and 25 Dec.
- **24 Dec: deaths Δ +47 vs stated 43.** Ituri Δ 18 vs stated 14 (Nizi +3 vs 2, Bunia +2 vs 1, Rwampara +2 vs 1, Komanda +1 vs 0). These are 4 unstated Ituri deaths; cases reconcile.
- **26 Dec: Kayna/Alimbongo back-fill.** Faits saillants: "Les données des zones de santé de Kayna et d'Alimbongo ont été harmonisées". Kayna 3 / 2 → **20 / 7**, Alimbongo 6 / 4 → **22 / 13** (+33 cases, +14 deaths with no 24 h counts). Bunia also rose +3 vs stated 2. National Δ **+81 / +48 vs stated 47 / 34**; NK Δ 70 / 43 vs 37 / 29.
  - Both are southern Lubero-territory HZ that had been dormant at 3 and 6 cases. This is a historic reconciliation, not new transmission: Kayna and Alimbongo show no 24 h cases on 26 or 27 Dec.
- **27 Dec: deaths Δ +25 vs stated 26.** Alimbongo deaths fell 13 → 12 (silent correction); the "harmonisées" line is repeated.
- **Week 52 net vs stated:** cases 432 net vs 398 stated (+33 back-fill, +1 Bunia); deaths 260 net vs 243 stated (+14 back-fill, +4 Ituri, −1 Alimbongo).
- **Ituri "À ventiler" 0 / 493 unchanged; no Ituri harmonisation.** Recoveries 3,885 → 3,908 → 3,921 → 3,937 → 3,945 → 3,955 → 3,963 (+105 in week 52, vs +129 in week 51).
- **Gaps (Christmas and reporting):**
  - 25 Dec: no NK contact data (national 84.5% excludes NK), no NK vaccination activity, alerts only 4,150.
  - 26 Dec: no HU contact data, alerts from 6 provinces (Bas-Uélé missing), isolation census "hors Nord-Kivu" = 229.
  - 27 Dec: Ituri contacts lack Bunia, Mandima, Mambasa and Nia-Nia (list 4,251).
- **Tshopo reactivated:** 3 community deaths confirmed at Kabondo (AS Gloria) on 22 Dec, the first Tshopo cases since 9 Dec, with no contacts listed at first. Makiso-Kisangani had 1 case (AS Saint Pierre, a known contact, case no. 128) on 24 Dec. Tshopo stands at 125 / 41.
- **Haut-Uélé:** Isiro 2 (1 death) and Watsa 1 on 23 Dec. On 27 Dec a Watsa case (AS Moku, community death) was **imported from Beni**. HU stands at 619 / 257.
- **No new HZ** (69/178, 249 AS). Nord-Ubangi passed 42 days since its last case turned negative (day 43 on 24 Dec). Sud-Ubangi is at 96 days and Bas-Uélé at 79 days without a case (27 Dec).
- **Vaccination stocks:**
  - **NK:** 11,990 (22 Dec) → 12,694 → 12,937 → (no activity 25 Dec) → 13,771 → **14,369 on 27 Dec with only 130 of 14,500 doses left**.
  - **HU:** vaccination **stopped for budget overrun** from 25 Dec (10,077 vaccinated, 0 doses).
  - **Ituri:** PPL Ervebo vaccination (MSF) closed on 24 Dec at 6,360.
  - **Tshopo:** 17,505.
- **Lab, computed sums of the provincial lab lines** (no national total printed): 539, 573, 629, 505 (Tshopo n/a), 477, 448. NK positivity on new samples was 16%, 13%, 19%, 13%, 17% and 21%; on death samples 28–36%.

## Daily series
| Date | N° | Cum cases | Cum deaths | New cases | New deaths (comm/CTE) | Δcum (cases/deaths) | Lab lines (computed) | Contacts seen/listed (%) | Alerts / validated | Isolated | Cum recovered |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 20 Dec | 220 | 13,709 | 6,879 | 72 | 36 (26/10) | 72/36 | 517 | 21,343/27,561 (77.4) | 4,553 / 291 | 946 | 3,858 |
| 21 Dec | 221 | 13,759 | 6,917 | 50 | 38 (24/14) | 50/38 | 541 | 24,137/30,712 (78.6) | 5,649 / 493 | 890 | 3,885 |
| 22 Dec | 222 | 13,828 | 6,955 | 69 | 38 (26/12) | 69/38 | 539 | 21,385/26,443 (80.9) | 5,665 / 462 | 929 | 3,908 |
| 23 Dec | 223 | 13,875 | 6,974 | 47 | 19 (12/7) | 47/19 | 573 | 24,486/31,038 (78.9) | 5,949 / 517 | 909 | 3,921 |
| 24 Dec | 224 | 13,946 | 7,021 | **71** | 43 (28/15) | 71/**47** | 629 | 20,980/26,150 (80.2) | 5,362 / 585 | 874 | 3,937 |
| 25 Dec | 225 | 14,001 | 7,066 | 55 | **45** (25/20) | 55/45 | 505 | 6,502/7,698 (84.5, excl. NK) | 4,150 / 291 | 846 | 3,945 |
| 26 Dec | 226 | 14,082 | 7,114 | 47 | 34 (14/20) | **81/48** | 477 | 19,280/24,106 (80.0, excl. HU) | 5,006 / 466 | 229 (excl. NK) | 3,955 |
| **27 Dec** | 227 | **14,141** | **7,139** | 59 | 26 (17/9) | 59/**25** | 448 | 16,400/23,018 (71.2) | 3,953 / 361 | 900 | 3,963 |

## Weekly aggregate: epi week 52 (Mon 21–Sun 27 Dec) vs week 51
| | Wk 51 | Wk 52 |
|---|---|---|
| New confirmed cases (net Δcum) | 431 | **432** (13,709 → 14,141), incl. +33 Kayna/Alimbongo back-fill and +1 Bunia |
| New confirmed cases (sum of stated 24 h) | 431 | **398** |
| New confirmed deaths (net) | 244 | **260** (6,879 → 7,139), incl. +14 back-fill, +4 Ituri unstated, −1 Alimbongo |
| New confirmed deaths (stated) | 244 | **243** |
| Community / CTE deaths (stated) | 155 / 89 | **146 / 97** |
| Community deaths / new cases (stated) | 36.0% | 36.7% |
| Alerts / validated suspects | 35,667 / 3,260 | 35,734 / 3,175 |
| Contacts followed (daily %) | 73.5–78.9% | 71.2–84.5% (25 Dec excludes NK, 26 Dec excludes HU) |
| Recoveries added | +129 | +105 |
| Isolation census, end of week | 946 | 900 |

- **Daily stated cases:** 50, 69, 47, 71, 55, 47, 59 (mean 56.9/day). Deaths: 38, 38, 19, 43, 45, 34, 26. CTE deaths were high 25–26 Dec (20 each), driven by Mutwanga (+6 CTE deaths on 0 cases on both days).
- **Sunday anchor 27 Dec = 14,141 / 7,139** (CFR 50.5%). It includes the Kayna/Alimbongo back-fill (+33 / +13 net) but no Ituri +314 and no "À ventiler" redistribution. **The 14,000-case mark was crossed on 25 Dec (14,001).**
- **Trajectory (weekly stated cases):** 442 → 454 → 480 → 474 → 438 → 431 → **398**, the lowest stated week in the series recorded here (since week 45). On the net-cumulative basis, week 52 is flat (432). Deaths 251 → 244 → **243** stated (260 net).

## Provinces: week 52 cases / deaths (net cumulative change)
- **Nord-Kivu: 317 / 191 net = 284 / 178 stated + 33 / 13 Kayna–Alimbongo** (wk 51 284 / 164).
  - Daily stated: 35, 47, 28, 50, 41, 37, 46.
  - On a like-for-like basis NK is flat (284 vs 284); deaths are up (178 vs 164).
  - NK lethality 57.3%.
- **Ituri: 107 / 63 net (106 / 59 stated)** (wk 51 141 / 78). Daily 15, 19, 16, 20, 14, 10, 12. **Lowest Ituri week since at least week 47** (wk 49 187 → 153 → 141 → 107, −24%).
- **Haut-Uélé: 4 / 3** (wk 51 6 / 2): Isiro 2 (1), Watsa 2 (2, incl. the case imported from Beni), plus 1 Watsa CTE death on 21 Dec.
- **Tshopo: 4 / 3** (wk 51 0 / 0): Kabondo 3 (3 community), Makiso-Kisangani 1.
- **Nord-Ubangi, Bas-Uélé, Sud-Kivu, Sud-Ubangi:** 0.
- **Check:** 317 + 107 + 4 + 4 = 432; 191 + 63 + 3 + 3 = 260.

## Health zones, week 52 (net cases / deaths; wk 51 in brackets; cum 27 Dec)
| HZ | Wk 52 | Cum 27 Dec |
|---|---|---|
| **Beni** (NK) | **128 / 88** [108 / 71] | 1,609 / 1,052 |
| **Oicha** (NK) | **44 / 10** [32 / 20] | 313 / 133 |
| **Mutwanga** (NK) | 33 / 22 [49 / 29] (incl. 12 CTE deaths on 0 cases 25–26 Dec) | 303 / 145 |
| Kalunguta (NK) | 24 / 12 [25 / 3] | 203 / 95 |
| Katwa (NK) | 23 / 12 [21 / 18] | 823 / 539 |
| **Kayna** (NK) | **17 / 5 back-fill** [0] | 20 / 7 |
| **Alimbongo** (NK) | **16 / 8 back-fill** (+9, then −1) [0] | 22 / 12 |
| Butembo (NK) | 9 / 10 [12 / 7] | 403 / 255 |
| Mabalako (NK) | 6 / 3 [12 / 5] | 209 / 79 |
| Musienene (NK) | 5 / 7 [12 / 8] | 238 / 125 |
| Vuhovi / Kyondo / Masereka / Lubero (NK) | 5 / 6, 4 / 7, 2 / 1, 1 / 0 [5 / 1, 4 / 1, 4 / 0, 0 / 1] | 89 / 35, 87 / 39, 85 / 26, 59 / 26 |
| **Bunia** (Ituri) | 32 / 13 [35 / 14] | 2,342 / 872 |
| Mandima (Ituri) | 19 / 9 [25 / 10] (7 on 27 Dec) | 836 / 413 |
| Nizi (Ituri) | 15 / 11 [13 / 10] | 970 / 378 |
| Mambasa (Ituri) | 14 / 11 [16 / 12] | 247 / 151 |
| Lita (Ituri) | 11 / 5 [4 / 2] | 405 / 200 |
| Rwampara (Ituri) | 7 / 7 [20 / 12] | 1,361 / 542 |
| Lolwa (Ituri) | 5 / 1 [2 / 0] | 56 / 13 |
| Mangala / Mongbwalu / Komanda / Nia-Nia (Ituri) | 2 / 1, 1 / 2, 1 / 2, 0 / 1 [15 / 12, 4 / 3, 1 / 0, 1 / 0] | |
| Isiro / Watsa (HU) | 2 / 1, 2 / 2 [0, 4 / 1] | 133 / 63, 38 / 10 |
| Kabondo / Makiso-Kisangani (Tshopo) | 3 / 3, 1 / 0 | 36 / 9, 51 / 20 |

- **Beni rebounded** (133 → 128 → 108 → **128**). It was 26–28 cases/day on 24–25 Dec, with 98 EDS carried over to the next day (80 at Beni) on 22 Dec.
- **Beni–Mutwanga–Oicha–Kalunguta cluster:** 229 cases (wk 51 214), 81% of NK's stated cases. Mutwanga contact follow-up collapsed (47% → 30% on 27 Dec).
- **Ituri easing everywhere except Lita/Lolwa/Nizi.** Rwampara and Mangala fell sharply; Bunia was flat.
- **Spread signals:**
  - Tshopo reactivation (Kabondo community deaths).
  - A Watsa case imported from Beni.
  - Kayna/Alimbongo back-fill: 33 previously unreported historic cases in southern Lubero.
- **Deaths on 0 cases:** Mutwanga 6 + 6 CTE (25–26 Dec), Kyondo, Musienene, Mabalako, Nia-Nia, Nizi, Rwampara.

## Days after 27 Dec
- None online. N-0228 (28 Dec) and N-0229 (29 Dec) returned 404 and were absent from the media library at 2026-12-30 00:11 UTC.
