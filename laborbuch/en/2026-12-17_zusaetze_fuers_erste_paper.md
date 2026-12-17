> English translation of [`../2026-12-17_zusaetze_fuers_erste_paper.md`](../2026-12-17_zusaetze_fuers_erste_paper.md). The German version is the original.

# Lab notebook, 17 December 2026: what others are doing with DR4, and five additions for the first paper

## Occasion

Chris wanted to know what else could be done with the downloaded light curves
and asked to look at current and new work for this. From the list of ideas he
decided the same day: pursue everything that still fits into the first paper.

## What has appeared since 2 December

Within two weeks at least five AI-assisted individual projects and several
journal papers on dimmings in the DR4 light curves have appeared. I read
abstracts and summaries of the project pages, and three papers in full
(sheets in `literatur/boegen/`).

| Work | What was done |
| --- | --- |
| Wolk & Guillochon (arXiv:2612.21476) | A red dwarf drops to 6 percent for four months in 2019. Four instruments, single spectra, infrared. |
| Elghamry, ELG-64 (alphaXiv, 17 Dec) | Whole sky, long colourless dimmings by more than half. One F star at 2.7 kiloparsecs. |
| Kochenin, gaia-dr4-anomalies (GitHub) | White dwarfs and deep dips, plus brightening in the infrared. Names a possibly disturbed period (day 1953 to 1959). |
| Kühne, gaia-dr4-anomaly-search (GitHub) | 57.9 million stars, microlensing and long dimmings. Found almost only what was already reported. |
| Bell et al. (arXiv:2612.25147) | Comet transits around 2 of 25 stars with an extreme dust belt (TESS). |
| Burdge & Householder (arXiv:2612.20959) | Period search in 1.64 billion light curves. |
| Mahlke et al. (arXiv:2612.11155) | DR4 single spectra only partly calibrated. |

**Finding.** All of them look for deep events over the whole sky. No work
takes a complete nearby sample, none searches below 5 percent in Sun-like
stars, none gives a tested occurrence rate. Our gap therefore still exists.
The page by Frostbyrne (gaia-dr4-boyajian-analogues) could again not be
retrieved.

On the disturbed period: in the 360 test stars, 3 of 118 measurements in the
window lie far too low, where 1 to 2 would be expected. This decides nothing
and will be checked with all stars (addition E).

## The five additions

The rules are in `zusatzplan2.md`. In short:

- **A, neighbour control.** Sample stars closer than 0.7 degrees to each other
  are often measured in the same transit. What both show together comes from
  the instrument. There are 31,734 such pairs.
- **B, ensemble test.** Over all stars together: are there more weak, coherent
  dimmings (from 0.5 percent) than brightenings, and more than with a random
  order of the visits?
- **C, infrared comparison.** The sample is divided in advance by thermal
  emission: 229 stars with excess, 26,109 without, 14,467 not testable. The
  comparison is how often the search fires in both groups.
- **D, check package per candidate.** Surroundings, neighbour control,
  infrared over time (NEOWISE), further DR4 time series.
- **E, measurement precision.** Tables of the scatter of individual
  measurements by brightness, telescope, detector row and half-year.

## What came out (aggregate numbers only, no individual sample star)

- **At first I had thought of the star pairs too narrowly.** The list of
  ideas said "500 to 2,000 pairs that belong together in space". For the
  control, all that counts is that two stars are measured in the same transit.
  This holds for all pairs up to 0.7 degrees apart, and there are 31,734 of
  them. For two test-star pairs about 40 arcminutes apart, 15 and 45 percent
  of the measurements fell into the same transit.
- **The identifier of a transit reveals telescope and detector row.**
  Checked: 106.5 minutes later it is always the other telescope that measures
  (3,222 of 3,222 cases), and rows 1 to 7 occur equally often.
- **Faulty measurements mostly come out too dark.** In 300 usable test stars,
  173 single visits lie too low by more than 0.5 percent and 3 times the
  scatter, but only 67 too high. A simple comparison of dark against bright
  would therefore be biased. The ensemble test compares with shuffled orders
  of the same visits instead.
- **The test run shows a small excess of dark runs:** 13 against 7.2
  expected, and 5 against 2.3 for those confirmed in three colours. That is
  just under 2 uncertainties. With all stars it will show whether this
  persists and whether it survives the neighbour control. I rather expect a
  measurement effect.
- **The ensemble test reaches down to about 1 percent depth.** An event of 1
  percent and 100 days produces on average 0.33 confirmed runs per star.
  Without asymmetry this would give an upper limit of about 0.3 percent of
  stars with 37,000 stars. For 0.5 percent depth the test is almost blind.
- **Infrared:** 40,535 of 40,805 stars have a counterpart in AllWISE. The
  first version of the division was unusable: without quality conditions there
  were 110 stars with apparently too little infrared at 22 micrometres against
  520 with too much, so the false rate was never below 20 percent. With
  conditions on the quality of the brightness fit and without the plane of the
  Milky Way, 227 against 1 remain. The colour using the 2MASS brightness Ks
  could not be rescued and was replaced by W2 − W3.
- **The infrared comparison is weak.** With about 190 usable stars with
  excess, 1 hit is expected by chance. The test only responds if these stars
  dim about five times as often. The draft plan says so.
- **Measurement precision in the test run:** scatter 0.15 to 0.28 percent
  depending on brightness; the mean of all stars per half-year stays within
  ±0.02 percent. For the trend search (threshold 0.2 percent per year) this is
  good news.
- **Check package on Tabby's Star** (not in the sample): a neighbour at 1.9
  arcseconds with 0.5 percent of the light. In NEOWISE 21 visits from 2014 to
  2024, equally bright to about 0.4 percent, no brightening during the dips of
  2017 and 2018.

## Mistakes and dead ends

- In the first test run of the neighbour control it recognised shared
  dimmings in only 5 to 20 percent of cases. The mistake was in the test, not
  in the control: star and artificial neighbour received the event at
  different times. After the correction, 92 to 100 percent.
- In the check package NEOWISE first returned only empty values. A quality
  field arrived as the number 0 instead of the text "00", so all exposures
  were discarded.
- The first query of the proper motions returned only 38,023 of 40,805 stars,
  because the archive silently truncated the answer. With the main-sequence
  condition in the query, all 40,805 arrive.
- The data server of the Gaia archive was down all day (error 500). The
  retrieval of the DR4 single spectra and single positions in the check
  package is therefore programmed but untested.
- The ESA archive aborted the query for all close Gaia neighbours (within 10
  arcseconds) after 65 seconds, even for half a degree of sky. The list now
  comes from the copy of Gaia DR3 at IRSA: 6,297 of the 40,805 stars have a
  neighbour with more than 1 percent of their light.

## Fixed

Christian O. Menz fixed additional plan 2 on the evening of 17 December by
decision card, choosing "label only": events that the neighbouring stars
share stay in the candidate list and are counted separately. The numbers of
the plan will not be changed any more.

## Open

- Test the Gaia part of the check package once the data server is running
  again.
- Run `zusatz2_lauf.py --probe` on the roughly 22,000 stars already loaded on
  Chris's computer. Only there are there enough pairs for A.
- Add sheets for the new works that I know only from abstracts.
