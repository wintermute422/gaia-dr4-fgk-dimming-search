> English translation of [`../2026-12-22_nachpruefung_und_einbau_der_elf.md`](../2026-12-22_nachpruefung_und_einbau_der_elf.md). The German version is the original.

# Re-check worked in, the eleven restless stars added to the paper

22 December 2026. Everything in this entry is post hoc. The frozen plans,
thresholds and programs are unchanged.

## Summary

- The reviewer re-checked my revision finding by finding and named six
  remaining points (R-1 to R-6). I recomputed all six myself. All of them
  hold and have been worked in.
- The most important one: the upper limit for the half of the stars with the
  smaller scatter is 0.13%, not 0.049%. An event itself raises the scatter of
  its star and thereby often lifts it above the median.
- The same calculation shows how little the absence of quiet stars among the
  13 candidates says about long events (Section 2).
- The individual vetting of the eleven "too variable" stars with deep
  dimmings (separate entry of the same day) is now in the paper. I checked
  its numbers before they went in. They are correct.
- While working it in I found what the vetting had missed: three of the
  eleven stars have a wide companion. For two stars this changes what can be
  said about the period and the X-ray source (Section 4).
- The result stands: none of the eleven stars needs an explanation other than
  starspots. This is not a discovery.
- The paper now has 23 pages (13 of main text, 10 of appendices). This is
  above the limit of A&A (12 and 8). I did not shorten it, because the choice
  of journal is open.

## 1. The six remaining points of the re-check

| Point | Content | What I computed | Change in the paper |
|---|---|---|---|
| R-1 | "fewer than 0.049%" for the half with the smaller scatter | Detection efficiency rebuilt star by star (190,521 of 190,521 single results equal to the stored run), scatter after the injection determined | 0.13% in abstract, 4.5 and conclusions; details in Appendix C |
| R-2 | "only four survive" | Line with fixed scatter: 1, 4, 6, 13 remain; robust line: 1 and 6 | "at most four", both cases in 4.4 |
| R-3 | "10 standard errors" | Mean of the eleven without candidate 10: 1.41 ± 0.02, 10.5 standard errors below 1.66; mean of the twelve: 6.6 | 4.2 quotes the mean of the eleven |
| R-4 | "of searched stars" for 0.018% | The reference is the 21,187 stars of the effective sample | Abstract and conclusions corrected |
| R-5 | Table E.3, one star | The sequence over 35 days has no colours; the one confirmed in three bands is that over 17 days | Table and footnote corrected |
| R-6 | Denominator without double detections | I remove the pairs before the cleaning (20,224), the reviewer after it (20,248); the same nine candidates | Footnote in Table 3 |

R-1 in detail (grey events, half below the median, 10,593 stars):

| Depth, duration | found | lifted above the median | found and still below | limit | strict limit |
|---|---|---|---|---|---|
| 3%, 100 days | 58.0% | 18.3% | 47.1% | 0.049% | 0.060% |
| 3%, 300 days | 97.8% | 73.1% | 26.0% | 0.029% | 0.109% |
| 5%, 100 days | 77.7% | 19.8% | 61.9% | 0.036% | 0.046% |
| 5%, 300 days | 99.7% | 78.3% | 21.6% | 0.028% | 0.131% |

The old figure of 0.049% also counted events after which the star no longer
belongs to the quiet half. Strictly, only events count that are found and
leave the star below the median. The least favourable case gives 0.13%.

## 2. What the absence of quiet stars among the candidates says

None of the 13 candidates lies in the half with the smaller scatter. This
looks like a strong finding. The calculation for R-1 shows the limit of that
conclusion. Suppose the 13 were events of 3 to 5%, spread evenly over all
21,169 stars without an event of their own. How often would none of the
detected ones lie below the median by chance?

| Depth, duration | Fraction of the detected ones that stay below the median | Probability that all 13 lie above it |
|---|---|---|
| 3%, 100 days | 51.8% | 0.008% |
| 5%, 100 days | 45.3% | 0.039% |
| 3%, 300 days | 18.0% | 7.6% |
| 5%, 300 days | 12.7% | 17.0% |

For events of 100 days the absence would thus be very unlikely, for those of
300 days it would not. The durations of the candidates are poorly determined.
That the candidates are active stars therefore rests on the chromospheric
index (probability 7 × 10⁻⁴), which does not come from the light curves, and
not on their scatter. This is now stated in Appendix C.

A second calculation fits this: without the visits of their episode the 13
candidates have a scatter of 0.22 to 0.65% (median of the sample 0.14%). In
the half of their visits without the event, however, candidates 2, 4 and 8
come to 0.13 to 0.17%. This is in the paper as well (Section 4.2).

## 3. Check of the building blocks for the eleven stars

The vetting itself is described in the entry
`2026-12-22_unruhige_elf_einzelpruefung.md`. Before its numbers went into the
paper, I checked:

- Colour ratios BP to RP recomputed from the visits: difference at most 0.011
  for all eleven.
- Slopes in the infrared (4.6 µm against G) recomputed: equal to two decimal
  places, significant in eight stars.
- Space velocities recomputed with astropy: equal; the same four assignments
  (three Columba, one AB Doradus).
- Entries in the ROSAT catalogue 2RXS and in VSX queried again at the VizieR
  mirror of the CfA: names, count rates, types and periods agree.
- Not recomputed: the TESS periods. Compared instead: where VSX gives a
  period (six stars with an entry within 18 arcseconds), it is the TESS period
  in four, twice it for the eclipsing system, and the daily alias in one.

I weakened two statements of the building blocks:

- "Four of six with the motion of young groups" is conspicuous against the
  effective sample (0.67%), but not significant against the excluded stars
  themselves (59 of 212, 28%): probability 0.05. The paper gives both
  comparisons.
- The sentence that such brightness changes are known from the literature
  rests on two papers of which I read only the abstracts. They support
  activity cycles over years, not the depth of 10%. The sentence in the
  paper now says only that.

## 4. Newly found: three wide companions

The vetting looked for neighbours only out to 15 arcseconds. What caught my
attention was the VSX entry for 3224016964521247616, which lies 34 arcseconds
away. At its position there is a second star with the same parallax and proper
motion. I therefore queried all eleven stars out to 60 arcseconds in Gaia DR3
(`code/unruhige_weite_begleiter.py`; limits: parallax within 1 mas, proper
motion within 5 mas/year).

| Star | Companion | Separation | G star, companion | Companion in the sample |
|---|---|---|---|---|
| 1972437209282328448 | 1972437204974745472 | 8.6″ (815 au) | 11.56, 12.59 | no |
| 1246567017319487104 | 1246567223477917568 | 20.8″ (1,336 au) | 9.55, 9.31 | yes, usable, scatter 0.38% |
| 3224016964521247616 | 3224017823514705920 | 33.8″ (2,288 au) | 10.78, 10.69 | yes, itself "too variable" (2.3%) |

Two companions thus have light curves of their own. They cross the focal
plane in the same telescope and the same detector row as their neighbour
(97 and 99% of the common transits). The comparison in the same visits, as
for candidate 13:

| Star | Day | Star in G | Companion in G |
|---|---|---|---|
| 1246567017319487104 | 2601.1 | −10.2% | +0.06% |
| | 2613.8 | −10.4% | −0.51% |
| 3224016964521247616 | 1876.8 | −10.0% | +1.45% |
| | 1905.6 | −11.5% | +5.45% |
| | 1928.5 | −10.6% | −1.17% |

No companion dims along. The dimmings belong to one star of each pair. They
do not come from the instrument, nor from something that covers both stars at
once.

To be honest about it: over all common visits the deviations of star and
companion are weakly opposed in both pairs (correlation −0.33 and −0.39, each
about two standard deviations from zero). I have no explanation for this and
take it to be chance, but cannot exclude a small instrument problem with
pairs. It is not in the paper.

What the finding changes in the earlier statements:

- 3224016964521247616: the VSX entry (ASASSN-V J053746.52+023125.9, 3.15
  days) is the companion, not the star. TESS does not separate the two; the
  sectors give 0.6 to 12 days. Gaia itself gives 2.88 days for the star. The
  ROSAT source lies 22 arcseconds from the star and 14 from the companion.
- 1972437209282328448: the period of 0.63 days (TESS and ASAS-SN) belongs to
  the unresolved pair; Gaia gives none for the star. The ROSAT source lies
  10 arcseconds from the star and 3 from the companion.
- 1246567017319487104 (HIP 68549, the eclipsing system): unchanged. The TESS
  period is that of Gaia, the ROSAT source lies 5 arcseconds from the star.

The paper therefore no longer says "all eleven rotate rapidly", but: ten have
a period of their own (0.42 to 6.6 days), for the eleventh it belongs to the
pair. For two stars the X-ray source may be the companion. Table E.3 marks
this. For the eight stars without a companion, light from other stars within
60 arcseconds amounts to at most 5%; their TESS periods are their own.

## 5. Infrared colours of the eleven stars

Because one star is listed in VSX as a T Tauri star, I looked for warm dust.
Step 4 of the frozen chain finds no excess in the seven stars that it can
test; four cannot be tested. The colour K − W3 (2MASS and AllWISE) of the ten
stars that WISE resolves is 0.08 to 0.14 mag. Compared with stars of the
effective sample of the same colour BP − RP, all ten lie in the upper half
(74th to 97th percentile), 0.02 to 0.09 mag above the median. At 22 µm (four
stars with a signal above 5) it is similar (68th to 95th percentile).

This is far from a dust disc, but it is one-sided. Spots and unresolved cool
companions make these colours redder, and so does a little warm dust. I
cannot decide this with these data. This is how it is stated in the appendix.
The dimmings themselves speak against dust: their depth at 4.6 µm fits spots
in eight stars (0.16 to 0.39 of the depth in G; dust would give 0.03).

All nine stars with a chromospheric index belong to the most active 1% of
their colour class.

## 6. What is in the paper

- Abstract: "eleven of 260 excluded, more variable stars dimmed by over
  10%, all very active, with spot-like colours". 298 words.
- Section 4.5: short sentence on the limit of 0.13%, details and the
  calculation of Section 2 in Appendix C.
- Section 4.7: new paragraph on the vetting. Key sentence: "None requires an
  explanation other than starspots."
- Discussion 5.2 and conclusions, item 4: one sentence each.
- Appendix A: new item 9 (what was computed after the re-check, with the
  thresholds that were chosen with the light curves in view).
- Appendix E: four paragraphs on the vetting, Figure E.2 (four of the eleven
  stars, Gaia and NEOWISE), Table E.3 with five new columns (period, colour
  ratio, slope at 4.6 µm, X-ray luminosity, note).
- Seven new references (87 entries, 81 cited). Crossref was not reachable
  today. Volume and page are confirmed for four papers from the reference
  lists of other papers, for three from the catalogue entry at VizieR; the
  DOI comes from the arXiv record.
- Chain of numbers: 1,670 numbers, about 210 consistency checks, runs without
  error. The comparison with the first draft now gives 750 numbers in use,
  351 of them new; the entry of 21 December still has 659 and 260 (state
  before the re-check). Dropped are still 275 statements, changed six.
- Length: 23 pages, 13 of main text with references and 10 of appendices.
  A&A allows 12 and 8. To get there, about 60 lines would have to leave the
  main text and two pages the appendices, for example Figure E.2 and the
  details on the eleven stars to the archive. This is due once the journal
  is chosen.

## 7. Not checked

- Literature on the individual stars: SIMBAD was not reachable all day (the
  VizieR mirror at the CfA was).
- Spectra and lithium of the eleven stars.
- I did not recompute the TESS periods myself.
- Whether the moving groups really apply: the comparison is a kinematic
  indication, not a membership analysis.
- The re-check of today's changes by the reviewer is still to come.

## 8. Files

- `paper/`: `main.tex`, `main.pdf`, `numbers.tex`, `refs.bib`, `zahlen.py`,
  `abbildungen.py`, `tab/toovariable.tex`, `abb/fig_restless.pdf` and `.png`,
  `quellen/baue_bib.py`, `quellen/ids_unruhige.txt`, `quellenpruefung.md`,
  `README.md`.
- `code/gutachten_streuung_nach_einsetzen.py` (R-1 and Section 2),
  `code/gutachten_streuung_ohne_episode.py`,
  `code/unruhige_weite_begleiter.py` (Section 4).
- `ergebnisse/gutachten/streuung_nach_einsetzen.csv`, `.log`,
  `streuung_ohne_episode.csv`, `.log`, `gestrichene_zahlen.log`.
- `ergebnisse/unruhige/weite_begleiter.csv`, `weite_begleiter_besuche.csv`,
  `weite_begleiter.log`; `daten/unruhige/weite_begleiter_dr3.csv`.
- Reply to the review: `gutachten/antwort_auf_gutachten.md`, Section 10 (not
  in the archive).

## Addendum of 22 December 2026, 19:14 CET

The second re-check by the reviewer has superseded four statements of this
entry. The entry `2026-12-22_zweite_nachpruefung_einordnung_der_elf.md` takes
precedence over this one:

1. "None of the eleven stars requires an explanation other than starspots"
   holds for ten. The deep visits of 3224016964521247616 are not confirmed by
   ASAS-SN and NEOWISE and are probably a measurement error of the early Gaia
   photometry.
2. Only four of the eleven stars were fainter for months. Five reach 10% only
   at the minima of their rotation, and one is open.
3. According to ASAS-SN the period of this star is 3.2 days, not 2.88 days.
4. That the companions do not dim with their neighbours excludes only an
   error shared by all stars of a transit.

The paper has had 24 pages since.

## Addendum of 22 December 2026, 21:51 CET

The addendum of 19:14 calls one of the eleven stars (3224016964521247616)
"not confirmed" and its deep visits probably a measurement error of the early
Gaia photometry. This is withdrawn: the comparison with ASAS-SN and NEOWISE
had not allowed for the rotational phase of the star. The star now counts as
open; the count is four stars fainter for months, five rotational minima and
two open cases. Very active by chromospheric index or X-ray source are ten of
the eleven. The entry `2026-12-22_dritte_nachpruefung_rotationsphase.md`
takes precedence.

## Addendum of 22 December 2026, 23:10 CET

The limit for the half of the stars with the smaller scatter was rounded
inwards. Rounded outwards it is 0.14%, not 0.13%, and the main limit is 0.019%,
not 0.018%. The eleven excluded stars are more than 10% deep in G, not in all
three bands.

The entry `2026-12-22_fremdes_gutachten_und_vierte_nachpruefung.md`
takes precedence.
