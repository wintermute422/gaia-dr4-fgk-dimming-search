> English translation of [`../2026-12-23_fuenfte_nachpruefung_vergleichssterne.md`](../2026-12-23_fuenfte_nachpruefung_vergleichssterne.md). The German version is the original.

# Fifth re-check: candidate 13 against comparison stars, six small corrections

23 December 2026, shortly after midnight (build of the paper of 00:33 CET).
Everything in this entry is post hoc. The frozen plans, thresholds and
programs are unchanged, and so is the count: 31 stars satisfy the rule, 13
are candidates, the denominator is 21,187.

## Summary

- The internal reviewer read the build of 23:10 and recomputed it with
  programs of their own. They found no wrong number and six small remaining
  points (V-1 to V-6). I checked each of them; all six are correct.
- Five of them concern wording, rounding and one count. While checking I
  found two more places of the same kind and corrected them as well.
- The sixth is a new measurement: the infrared deficit of candidate 13
  (HD 78964) against eight comparison stars of the field instead of against
  its companion. The reviewer computed it first; I repeated it with a
  program and with retrievals of my own. Result: in the three early visits
  the star is 1.72 ± 0.36% fainter than later (4.8 standard errors; 3.8 with
  the ordinary instead of the robust scatter).
- The least favourable honest reading is now in the paper as well: if the
  star is allowed a slow, steady change over the reference period,
  1.3 ± 0.6% remain (2.2 standard errors).
- What this means: the infrared deficit is now supported by a second
  measurement that does not depend on the companion. It changes nothing in
  the statement about the cause. An opaque body remains unlikely and not
  excluded, and the paper remains a null result with upper limits.
- My classification of the external review was counted too favourably: of
  the 27 points, 10 were implemented and 14 in part, not 12 and 12. With the
  new measurement it is now 11 and 13.

## 1. Occasion

The report is in `gutachten/2026-12-22_nachpruefung.md`, Section 13
(23 December, 00:05 CET). The reviewer read all changed passages of the
build of 23:10 and recomputed the new numbers independently: the limits, the
activity, the eleven excluded stars, the trends, the ensemble test, and
candidate 13 in the infrared from a retrieval of their own. Everything
agrees. The remaining points E-1 to E-5 of the fourth re-check are stated
correctly in the paper.

## 2. Five small corrections and two finds of my own

| Point | Place | What it said | What is right |
|---|---|---|---|
| V-1 | 4.5 | fraction 0.32 if the scatter of each candidate is measured "without its event" | it was computed without the whole episode (all visits around the event that lie more than 1% below the baseline); now "without its episode" |
| V-2 | answer to the external review | 12 implemented, 12 in part | 10 and 14; see Section 5 |
| V-3 | 3.5 and footnote of Table 4 | formula with 3.0 | the computation uses −ln 0.05 = 2.996; the formula now gives this number |
| V-4 | 4.2 | "at least 3.0 standard errors" | the smallest value is 2.97; now "at least 2.9" |
| V-5 | 4.7 | for six stars, colour deficits "less than a fifth" of the deficit in G | holds for RP, but not for BP in two stars (5.8% of 14.6% and 3.3% of 14.4%); now the amounts: at most 6% in BP and 3% in RP against 14 to 23% in G |
| own | 4.7 | zero-point errors of NEOWISE "up to 1.4%" | 15.6 mmag are 1.43%; rounded up, 1.5% |
| own | Appendix D | no group of three "exceeds 0.7%" | the largest lies at 0.704%; now "does not reach the deficit (the largest is 0.7%)" |

On V-5: the conclusion of the paper at this place does not depend on the
fifth. G spans both colour bands. A deficit of 14 to 23% in G with at most
6% in BP and 3% in RP cannot be light of the star; the cause lies in the
measurement of G.

For V-4 I added a function to `paper/zahlen.py` that rounds lower bounds
down, just as upper limits have been rounded up since the external review.

The footnote of Table 4 gained a sentence that the reviewer suggested: each
cell is a separate inversion for one assumed class of events, the limits do
not hold simultaneously, and their coverage has not been tested on simulated
catalogues. Until now this was said only in Section 3.5.

## 3. Candidate 13 against comparison stars (V-6)

### 3.1 Why the companion is not an ideal reference

So far the yardstick for the infrared deficit was the companion HD 78977,
which stands 10.6 arcseconds from the candidate. The telescope of WISE
images a star at 4.6 µm (band W2) as a disc 6.4 arcseconds wide (Wright et
al. 2010, checked at the arXiv entry). The images of the two stars therefore
overlap. In nearly all exposures the NEOWISE reduction fits both stars
together. In such a fit, light can move from one to the other in the
computation without either star having changed. In addition (see 3.3), the
companion itself slowly becomes fainter over the years.

The external review had therefore asked, under point R08, for comparison
stars other than the companion. On 22 December I had noted this as "not
checked".

### 3.2 Selection

The selection is the reviewer's, and I adopted it: all sources of the
AllWISE catalogue within 0.25 degrees of the candidate with W2 between 7 and
9 (the candidate has 7.8; a smaller number means brighter), without warning
flags for image artefacts, not extended, fitted as a single source. The
catalogue has 22 entries there with W2 from 7 to 9. Three lie at the pair
itself; of the other 19, nine have no warning flag. Selection and thresholds
were chosen when the deficit was known.

For each of them I retrieved the single exposures of NEOWISE from IRSA (615
to 647 per star), with the same quality selection as for the candidate, and
paired them with the exposures of the candidate by scan and frame number.

| Star (AllWISE) | W2 | Distance | Common exposures | Scatter of the reference visits |
|---|---|---|---|---|
| J090826.32-640340.5 | 7.40 | 208″ | 540 | 0.84% |
| J090750.49-635817.7 | 7.81 | 234″ | 546 | 0.78% |
| J090847.22-635740.9 | 8.57 | 418″ | 508 | 0.71% |
| J090906.45-640254.9 | 8.82 | 452″ | 477 | 0.66% |
| J090852.46-640847.2 | 8.84 | 537″ | 467 | 0.72% |
| J090933.06-635551.2 | 8.08 | 728″ | 456 | 3.68%, dropped |
| J091003.21-640519.9 | 8.81 | 845″ | 371 | 0.88% |
| J091008.28-640231.4 | 8.71 | 856″ | 379 | 0.77% |
| J090807.40-641634.7 | 7.24 | 871″ | 374 | 0.86% |

One star is dropped because its visit values scatter by more than 2% in the
reference period. The rule sees only the reference period (day 2100 to 5200,
that is 2016 to early 2024), not the early visits. AllWISE also lists this
star as variable in W2. Eight remain.

### 3.3 Measurement and result

For every exposure of the candidate in which at least three of the eight
stars lie in the same frame (532 of 606), the zero point of the frame is the
mean of their deviations from their own reference value. The candidate is
measured against this zero point, and the median is taken per visit. The
"early" visits are the three of January 2014, July 2014 and January 2015;
the reference is the 17 visits from 2016 to early 2024.

| Visit | Candidate | Companion | Sum of both | Deficit in G (Gaia) |
|---|---|---|---|---|
| January 2014 | +1.32% | −0.06% | +0.59% | no measurement yet |
| July 2014 | +1.90% | +0.21% | +1.14% | no measurement yet |
| January 2015 | +1.94% | +0.45% | +0.97% | 4.8% |
| July 2015 | +0.77% | −0.07% | +0.25% | 2.4% |
| January 2016 | +0.66% | +0.20% | −0.09% | 0.8% |
| 2016 to 2024 (17 visits) | −1.52 to +1.09% | | | |

Positive means fainter. The series shows the same picture as Gaia: fainter
at the beginning, then back to the later level over about a year.

| Quantity | Reviewer | My computation |
|---|---|---|
| mean of the three early visits | 1.72 ± 0.35% (4.9) | 1.72 ± 0.36% (4.8) |
| with the ordinary scatter | ± 0.45 (3.8) | ± 0.45 (3.8) |
| each early visit fainter than each of the 17 | yes | yes (1.32 against 1.09) |
| groups of three reference visits that reach 1.72 | 0 of 680 | 0 of 680 |
| only against reference visits of the same season | 1.71 ± 0.38 | 1.71 ± 0.39 |
| without each comparison star in turn | 1.56 to 1.84 | 1.51 to 1.80 |
| without each early visit in turn | 1.61 to 1.92 | 1.61 to 1.92 (from 3.8) |
| against each comparison star alone | 1.09 to 2.17 | 1.09 to 2.17 |
| sum of candidate and companion | 0.90 ± 0.27 | 0.90 ± 0.27 (3.4) |
| companion | 0.16 ± 0.33 | 0.20 ± 0.38 |

The two error values: the robust scatter (from the median of the deviations)
is what the paper uses everywhere; it is insensitive to single outliers. The
ordinary standard deviation is larger here because two reference visits lie
1.3 and 1.5% too bright. The paper gives both.

Without an assumption about the distribution: if the 20 visits were
exchangeable, the three early ones of all would lie above all 17 others with
a probability of 1 in 1,140.

The sum of candidate and companion does not depend on how the reduction
divides the light between the two star images. The candidate contributes 46%
of it. If it alone was 1.72% fainter, the sum falls by 0.79%; 0.90 ± 0.27%
are measured. If light had merely moved from the candidate to the companion,
the companion would have become 1.5% brighter; it is measured unchanged
(0.2 ± 0.4%).

### 3.4 What speaks against it

1. A slow change. If I fit a straight line to the 17 reference visits and
   extend it forward, 1.26 ± 0.56% remain for the candidate (2.2 standard
   errors; reviewer 1.27 ± 0.56). The line itself is not established
   (−0.08 ± 0.07% per year). For the sum of both stars, which shows no line
   (+0.04 ± 0.04% per year), 1.05 ± 0.33% remain (3.2). The reviewer had
   this in the log, but not among the things meant for the paper. I included
   it because it is the weakest number that can honestly be defended.
2. The comparison stars themselves. If I measure each of the eight in the
   same way against the other seven, their "deficits" lie between −0.88 and
   +0.50%, with a mean of 0.0. The candidate, at 1.72%, lies outside, but
   only by a factor of two above the largest amount. The outlier is the
   brightest star (W2 7.24) at a single visit. It lies near the limit beyond
   which the exposures saturate, and its profile fit is poor.
3. The companion drifts. Against the comparison stars it becomes fainter by
   0.14 ± 0.06% per year in the reference period (2.5 standard errors). The
   previous numbers "against the companion" (1.9 ± 0.4%) stay in the paper,
   but the comparison stars are the better yardstick.
4. The selection of the stars, the limit of 2% and the reference period were
   chosen after the fact. It is the same instrument and the same reduction
   as before, not a third independent source.

### 3.5 The correction by Table 2 is too large for bright stars

The documentation of NEOWISE gives, for every scan, by how much the zero
point in W2 was wrong. Since 22 December the paper said: if one corrects
with it, the deficit of the candidate becomes larger (2.3 ± 0.3% from the two
early visits that the table covers). The comparison stars allow a test:
without the correction they are on average 0.18% brighter at these two
visits than in the reference period, with the correction 0.32% fainter. Zero
would be right. The correction therefore overshoots by about 0.3, and the
2.3% are too high by this amount. Against the uncorrected comparison stars
the candidate is 2.0% fainter at these two visits. The paper now says so in
4.2 and in Appendix D. According to the documentation the table applies to
stars with W2 from 8 to 10; candidate and companion are brighter.

Over all 21 visits the zero point, as the comparison stars see it, follows
the table well (slope 1.06, correlation 0.97). The deviation concerns the
early visits.

### 3.6 Quality of the fit and saturation

The external review had asked for this as well. For every exposure NEOWISE
states how well the fitted star image matches the pixels (reduced
chi-square, close to 1 is good), which fraction of the pixels was saturated,
and whether one or two stars were fitted together.

| | Early visits | Reference visits |
|---|---|---|
| candidate, chi-square (median per visit) | 2.5, 2.3, 2.0 | 1.8 to 4.1 (median 2.6) |
| companion, chi-square | 3.1, 1.9, 1.4 | 1.8 to 3.4 (median 2.6) |
| exposures with saturated pixels | none | none |
| candidate fitted together with the companion | 100% | 98% |

In this respect the early visits do not differ from the later ones. With
only the exposures in which both stars were fitted together, the deficit is
1.68% instead of 1.72%.

### 3.7 Ratio to the deficit in the visible

The ratio of the deficits W2/G decides whether spots (expected about 0.3 to
0.4) or an opaque body (expected 1) fit better. With the new series:
0.40 ± 0.10 with all three visits, 0.37 ± 0.21 without the visit of January
2015 (3.0 standard errors from 1; 2.4 with the ordinary scatter). This lies
within the range that the paper already gives (2.1 to 3.3). With this series
too, the one visit carries 78% of the weight. It remains "disfavoured, not
excluded".

## 4. What changes in the paper

- 4.2: the four checks of the infrared deficit become five. The fifth gives
  1.7 ± 0.4% against eight field stars (4.8 and 3.8 standard errors), the
  rank statement, the sum (0.9 ± 0.3%, expected 0.8%) and the reading with a
  line (1.3 ± 0.6%). The first check now says that the correction by Table 2
  is too large by about 0.3% for these stars. "At least 3.0" becomes "at
  least 2.9".
- Appendix D: a new paragraph with selection, measurement, all numbers from
  3.3 to 3.6 and the ratio W2/G.
- Appendix A, item 10: the comparison stars were first computed in the
  internal re-check; selection and limit come from there and were chosen
  with the deficit known.
- 3.5 and footnote of Table 4: 2.996 instead of 3.0; footnote with the
  sentence on the separate inversions.
- 4.5: "episode" instead of "event". 4.7: amounts instead of "a fifth"; "up
  to 1.5%".
- The paper now has 27 pages (14 main text with references, 13 appendices);
  the abstract is unchanged at 297 words. Abstract and conclusions are
  unchanged.

## 5. What I correct

- The entry of 22 December (Section 1, item 3) and my answer to the external
  review said: 12 points implemented, 12 in part. That was too favourable.
  R02 (limit for the quiet stars: the requested transition table is missing
  from the paper) and R08 (candidate 13: comparison stars and fit quality
  were missing) themselves named what was missing, and by my own definition
  they were "in part". Correct for the build of 23:10: 10 and 14. Now, with
  R08 completed: 11 and 13, plus 2 open and one with Chris. Chris had read
  the wrong count in my message of 23:20; I corrected it there.
- In the same entry, table in 3.1: "at least 3.0 standard errors" is 2.97.
  Section 6: "up to 1.4%" is 1.43%, rounded up 1.5%.
- Both places have an addendum in the entry of 22 December.

## 6. Not done

- Photometry of my own on the NEOWISE images. I use the magnitudes from the
  database of single exposures.
- The reviewer's number for V-1 "without the event" (0.55 to 0.59) I did not
  recompute. It is not in the paper.
- The same test with comparison stars for the eleven excluded stars and for
  the other twelve candidates.
- The open points of the external review (joint re-run, injections with
  other profiles, coverage test, external catalogues) remain open.

## 7. Lessons

- A classification "implemented" does not tolerate an added "not checked".
  Where I myself name what is missing, the point is "in part".
- Round "at least" and "at most" outward, also for values in standard
  errors.
- A companion at 10 arcseconds is not an independent comparison star for
  WISE. Stars of the same frame a few arcminutes away are more nearly so,
  and their sum with the target tests whether light was merely shifted.
- Test a correction table on stars that do nothing before using it to make a
  number larger.
- For every deficit, also compute and state the reading with a slow drift.

## 8. Files

- `code/kandidat13_w2_vergleichssterne.py` (new), outputs
  `ergebnisse/kandidat13_w2_vergleichssterne.log`, `..._zahlen.csv`,
  `..._besuche.csv` and `..._sterne.csv`. The extract from AllWISE and the
  single exposures of the comparison stars are in `daten/neowise13/`
  (third-party light curves, not in the archive; the option `--abruf`
  retrieves them again, which takes about ten minutes).
- `paper/zahlen.py` (74 new numbers with checks, prefix `xv`; new function
  for rounding lower bounds down), `paper/numbers.tex`, `paper/main.tex`,
  `paper/main.pdf`, `paper/README.md`.
- The reviewer's report and my answer are in the folder `gutachten/`, which
  is not in the archive.

## Addendum of 23 December 2026, 03:25 CET

The sixth re-check of the reviewer and a further check of my own weaken what
this entry says about the infrared deficit of candidate 13. Details are in
the entry `2026-12-23_sechste_nachpruefung_blenden_und_bildguete.md`.

- Summary: "supported by a second measurement". The measurement against the
  eight comparison stars stands (1.72 ± 0.36%). But its size and security
  depend on the selection of the exposures: over twelve readings 1.1 to
  1.8% and 1.6 to 4.4 standard errors. The paper now says "likely but not
  secure".
- Summary: the "least favourable honest reading" (1.3 ± 0.6%) is not the
  least favourable. Less favourable are 1.10 ± 0.39% (better-fitted half of
  the exposures) and 1.43 ± 0.87% (sharp exposures only, with a line).
- Section 3.3, table, row "without each early visit in turn": "from 3.8"
  standard errors holds with the robust scatter of the reference visits.
  With the ordinary one it is 3.0.
- Section 3.6: the typical chi-squared is the same early and later. But the
  deficit is smaller in the better-fitted half of the exposures than in the
  other (1.1 to 1.3 against 2.1 to 3.2%), and the sum of both stars shows
  no secure deficit in the better-fitted half (0.18 ± 0.33%).
- New in addition: at 4.6 µm candidate and companion carry a warning flag
  for scattered light in 98 to 100% of the single exposures.
