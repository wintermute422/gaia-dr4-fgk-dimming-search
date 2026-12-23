> English translation of [`../2026-12-23_sechste_nachpruefung_blenden_und_bildguete.md`](../2026-12-23_sechste_nachpruefung_blenden_und_bildguete.md). The German version is the original.

# Sixth re-check: image quality, apertures and fit quality for candidate 13

23 December 2026, at night (build of the paper of 03:17 CET).
Everything in this entry is post hoc. The frozen plans, thresholds and
programs are unchanged, and so is the count: 31 stars satisfy the rule, 13
are candidates, the denominator is 21,187.

## Summary

- The internal reviewer read the build of 00:33 and recomputed it. The
  review found no wrong number and four small remaining points (S-1 to
  S-4), all on the infrared measurement of candidate 13 (HD 78964). I
  checked each of them, two with my own fetch and my own program. All four
  are correct.
- Together with a further check of my own they make the support from the
  infrared weaker than I described it in the last entry. That entry said:
  1.72 ± 0.36% fainter, 3.8 to 4.8 standard errors, in the least favourable
  case 1.3 ± 0.6%.
- What holds now: depending on which exposures are used and what they are
  referred to, the star is 1.1 to 1.8% fainter in the three early visits,
  and this lies 1.6 to 4.4 standard errors from zero. No reading gives a
  brightening.
- The most important objection: in the better-fitted half of the exposures,
  the light of both stars together shows no secure deficit (0.18 ± 0.33%).
  A second kind of measurement without profile fitting (apertures) gives 0.7
  to 1.3% with errors of 0.3 to 0.6%, and only 0.1 to 0.6% against a slow
  drift.
- The paper now calls the infrared deficit "likely but not secure". Nothing
  else changes: it remains a null result with upper limits, and an opaque
  occulter remains disfavoured and not excluded.

## 1. Occasion

The report is in `gutachten/2026-12-22_nachpruefung.md`, Section 14
(23 December, 02:26 CET). The reviewer repeated the computation against the
eight comparison stars from the last entry with fetches of their own, to the
last digit (1.72 ± 0.36%), and then asked further: do the early exposures
differ from the later ones in anything? This became S-1 to S-4. I was asked
to recompute S-2 and S-4 before anything goes into the paper.

My program for this is `code/kandidat13_w2_blenden.py`. For the candidate,
the companion and the eight comparison stars it fetches the single exposures
of NEOWISE from IRSA once more, this time with the columns for apertures,
image quality and warning flags, and attaches them to the exposures used so
far (605 of 606 of the candidate found again, 612 of 612 of the companion).
It reproduces the basic computation of the last entry unchanged. What the
columns mean I looked up in the NEOWISE documentation at IRSA and did not
take from memory.

As a reminder of what this is about. NEOWISE visited the sky at 4.6 µm
(band W2) every six months, with about 30 single exposures per visit. The
three "early" visits are January 2014, July 2014 and January 2015, when the
star was fainter in Gaia. The 17 "reference visits" are later. Candidate and
companion are 10.6 arcseconds apart, the image of a star is 6.4 arcseconds
wide in WISE, so the two overlap.

## 2. The four points of the reviewer

### 2.1 S-1: "at least 3.8 standard errors"

If each of the three early visits is left out in turn, the deficit stays at
1.92, 1.63 and 1.61%. The paper said "at least 3.8σ" about this. That holds
only with the robust scatter of the reference visits (4.55, 3.85, 3.82).
With the ordinary standard deviation it is 3.62, 3.06 and 3.03. The paper
now gives both.

### 2.2 S-3: warning flags

The database attaches warning flags to each measurement. I had chosen the
comparison stars so that they carry none. This does not hold for candidate
and companion themselves: at 4.6 µm both carry the flag "h" (possible
contamination by the scattered-light halo of a bright star), the candidate
in 100% of the early and 98% of the reference exposures, the companion in
98% and 98%. Among the comparison stars at most 9% of the exposures carry
any flag.

The flag is as frequent early as later, so it does not produce the deficit.
But it says that the measurements of the pair are under a reservation
throughout. This was not in the paper and is now in Appendix D. The reviewer
gives 99% for the candidate in the reference period, I obtain 98.3%.

### 2.3 S-2: image quality

Each exposure has a score for the image quality (`qi_fact`): 1 means sharp,
0.5 means that the star images are enlarged or elongated. The early visits
consist of sharp exposures to 79% (69, 83 and 84%), the reference visits
only to 44%. Only 3 of the 17 reference visits reach the smallest early
share. Early and later, unequal things are thus being compared.

Two checks on this:

- Within the reference visits the candidate is equally bright in sharp and
  unsharp exposures (difference 0.11 ± 0.26%). The mixture alone therefore
  does not produce the deficit.
- With sharp exposures only, the deficit is 0.68, 1.93 and 1.37%, on average
  1.32 ± 0.45% with the robust scatter (3.0 standard errors) and ± 0.67%
  with the ordinary one (2.0). Two reference visits are then fainter than
  the weakest early visit. If a line in the reference period is allowed in
  addition, 1.43 ± 0.87% remain (1.6 standard errors). This is the most
  cautious reading. The sum of both stars is 0.86 ± 0.39% fainter with sharp
  exposures.

My numbers agree with those of the reviewer (theirs: 1.3 ± 0.4%, ordinary
± 0.7; with a line 1.4 ± 0.9%).

### 2.4 S-4: apertures instead of profile fitting

So far all brightnesses came from profile fitting: the WISE software lays
the known image of a point onto the star and reads off the brightness. For
two overlapping stars it lays on two such images at once and divides the
light between the two. Exactly this division is the weak spot.

The database also contains aperture measurements: all light in a circle
around the star, without a model image and without division. The three
largest apertures (radius 19 to 25 arcseconds) hold both stars together;
they contain 91 to 95% of their light. I take the zero point of each
exposure from the same aperture around the eight comparison stars.

| Aperture | Radius | around the candidate | around the companion |
|---|---|---|---|
| 6 | 19.25″ | 0.70 ± 0.53% | 0.86 ± 0.60% |
| 7 | 22.0″ | 0.87 ± 0.46% | 1.11 ± 0.50% |
| 8 | 24.75″ | 0.83 ± 0.52% | 1.26 ± 0.51% |

(Errors with the ordinary scatter; with the robust one 0.32 to 0.55%.)

Expected are 0.8% if only the candidate became fainter by 1.7%, and 0 if the
profile fit merely moved light between the two images. The pair is fainter
in all six measurements, 0.7 to 1.3%, at 1.3 to 2.5 standard errors. All six
values agree to two digits with those of the reviewer.

Cross-checks:

- Each comparison star against the other seven, in the same apertures:
  −1.06 to +0.51%. Single quiet stars thus scatter by almost as much as the
  pair deviates.
- Without each comparison star in turn: 0.5 to 1.3%.
- Against reference visits of the same season only: 0.8 to 1.2%.
- Against a free line through the reference visits (added by me): only 0.1
  to 0.6%, with errors of 0.6 to 0.8%. In this reading the apertures support
  nothing.
- Nearly all measurements in the large apertures carry the flags "bad
  pixels" and "another source", for the pair as for the comparison stars. A
  stricter selection is therefore not possible.
- Small apertures, which could separate the two stars, are too noisy: in the
  smallest (5.5″) a single exposure scatters by 4%, and the difference
  between candidate and companion is −0.6 ± 1.8%. Which of the two stars was
  fainter, the apertures do not say.

The apertures are a weak support, no more.

## 3. What I checked beyond that

### 3.1 The quality of the profile fit

In the report the reviewer noted an observation from which they explicitly
derive no demand: the deficit depends on how well the profile fit succeeded
in an exposure. The measure for this is the reduced chi-squared of the fit
(1 means: fits within the noise; typically 2 to 3 here). I recomputed and
confirmed this:

| Division of the exposures | better fitted | more poorly fitted |
|---|---|---|
| at the median of all exposures | 1.31 ± 0.52% | 3.16 ± 0.63% |
| per visit at its median | 1.10 ± 0.39% | 2.14 ± 0.55% |
| without failed fits (see below) | 1.13 ± 0.51% | 2.66 ± 0.58% |

The differences are at 1.5 to 2.7 standard errors. The same holds for the
sum of both stars: 0.18 ± 0.33% in the better-fitted half against
1.28 ± 0.44% in the other (without failed fits 0.33 ± 0.34 against
1.20 ± 0.30%). In the exposures that one would trust most, a deficit of the
pair is thus not detectable.

### 3.2 What the relation rests on

The reviewer gives a correlation of −0.64 between the brightness of the
candidate within a visit and the chi-squared (over 417 reference exposures):
poorer fit, brighter star. I obtain the same number but wanted to know which
exposures carry it. There are eight:

- In 8 of the 417 reference exposures the candidate was fitted without the
  companion. The fit failed there (chi-squared 46 to 2071), and the
  candidate comes out 0.23 to 0.59 magnitudes too bright, because light of
  the companion is attributed to it. This does not occur in the 78 early
  exposures.
- Without these eight the correlation is +0.03. The rank correlation of all
  exposures, which does not overrate single outliers, is −0.12. The robust
  slope (Theil-Sen) is −12 thousandths of a magnitude per factor of ten in
  chi-squared (95%: −21 to −3).
- The deficit itself does not notice the eight, because I take the median
  per visit: without exposures with chi-squared above 5, 10 and 20 it is
  1.69, 1.80 and 1.73% (sum 1.00, 0.99 and 0.89%).

The number −0.64 thus describes eight failed fits and no general relation.
The difference between the halves, however, remains without them as well
(third row of the table above). I have not found a cause for it. The
typical chi-squared is the same early and later (medians 2.3 and 2.5). The
weak slope has the opposite sign in the early visits (+18, −2 to +40) and
is not secure there. If all exposures are converted to the same chi-squared
with the robust slope, 1.47 ± 0.42% remain (sum 0.59 ± 0.38%).

Two reservations belong to this. Whoever selects by chi-squared possibly
also selects by brightness, so neither of the halves is unbiased. And many
subsets were looked at here; among many there is always one that deviates.
I conclude from it only that the size of the deficit depends on the
selection of the exposures.

At first I had made the conversion to the same chi-squared with the ordinary
regression line (−97 thousandths per factor of ten) and obtained
1.13 ± 0.56%. This line is determined by the eight exposures. The number is
therefore not in the paper.

### 3.3 Aperture against profile fit for single stars

The comparison stars stand alone; for them both kinds of measurement should
give the same. In the early visits, however, they are 0.7 to 0.9% brighter
in the large apertures than in the profile fit, relative to the reference
visits (1.7 to 2.5 standard errors). The two kinds of measurement thus
diverge by about as much as the effect sought is large. This, too, the
reviewer saw first.

## 4. What this means for the statement

All readings of the deficit of the candidate against the eight comparison
stars, each with the larger of the two error estimates:

| Reading | Deficit | Standard errors from zero |
|---|---|---|
| all exposures | 1.72 ± 0.45% | 3.8 |
| reference visits of the same season only | 1.71 ± 0.39% | 4.3 |
| free line in the reference period | 1.26 ± 0.56% | 2.2 |
| sharp exposures only | 1.32 ± 0.67% | 2.0 |
| sharp exposures only, with a line | 1.43 ± 0.87% | 1.6 |
| better-fitted half (median of all) | 1.31 ± 0.52% | 2.5 |
| better-fitted half (per visit) | 1.10 ± 0.39% | 2.8 |
| better-fitted half without failed fits | 1.13 ± 0.51% | 2.2 |
| converted to the same chi-squared | 1.47 ± 0.42% | 3.5 |
| without chi-squared above 5 | 1.69 ± 0.40% | 4.2 |
| without chi-squared above 10 | 1.80 ± 0.41% | 4.4 |
| without chi-squared above 20 | 1.73 ± 0.45% | 3.8 |

Together: 1.1 to 1.8%, 1.6 to 4.4 standard errors. The more poorly fitted
halves alone give 2.1 to 3.2%. The sum of both stars is 0.2 to 1.1% fainter
in the corresponding readings (0.5 to 4.1 standard errors), in the apertures
0.7 to 1.3%, against a line 0.1 to 0.6%.

What speaks for the deficit being real: not a single reading gives a
brightening, the computation with all exposures is at just under four
standard errors, and Gaia itself shows the star fainter in the same years.
What speaks against it: the readings are not independent, they use the same
exposures. The more cautious ones are at two standard errors. The pair as a
whole shows nothing in the better-fitted exposures. Both stars carry a
warning flag. And the two kinds of measurement differ by almost one per cent
for quiet stars.

My judgement: the infrared deficit is likely but not secure. An error of
the joint profile fit of two overlapping stars of the size of one per cent
cannot be excluded with these data. The reviewer places the deficit at 1.3
to 1.7% and two to just under five standard errors. My lower edge is lower
because I count the better-fitted halves and the reading "sharp exposures
with a line".

For the interpretation this means: candidate 13 remains the only one of the
five early candidates with support from another instrument, but this
support is weaker than described so far. The statement about spots now
stands under the condition that the deficit is real. The ratio of the
deficits in W2 and G is 0.26 ± 0.26 with sharp exposures without the visit
of January 2015 (1.8 to 2.8 standard errors from 1). An opaque occulter
thus remains disfavoured and not excluded.

## 5. What changes in the paper

- Abstract: "coincides with a likely 4.6 µm deficit" (298 words).
- Section 4.2: the first sentence now says "appears to have been fainter in
  the infrared as well". After the fifth check there are three more (image
  quality, fit quality, apertures), the range 1.1 to 1.8% and 1.6 to 4.4
  standard errors, and the judgement "likely but not secure".
- Table of the candidates (footnote), Section 4.4, discussion, limitation (v)
  and conclusions: everywhere "likely" or "probably" instead of a firm
  statement. Limitation (v) gives 1.6 to 4.4 standard errors instead of
  "about four".
- Appendix D: both error estimates for S-1, the warning flags, three new
  paragraphs (image quality, fit quality, apertures) and a summary.
- Appendix A, item 10: origin of the new checks.

Build: 27 pages (14 of main text with references, 13 of appendices), no
warnings. The numbers come from `paper/zahlen.py` (130 new values, with
assertions that abort the build when a statement of the text no longer fits
the numbers).

## 6. What I correct

- Entry on the fifth re-check, summary: "The infrared deficit is now
  supported by a second measurement that does not depend on the companion."
  The measurement stands, but its size and security depend on the selection
  of the exposures. Addendum there.
- The same entry gives 1.3 ± 0.6% as the least favourable reading. Less
  favourable are 1.10 ± 0.39% (better-fitted half) and 1.43 ± 0.87% (sharp
  exposures with a line, 1.6 standard errors).
- Entry of 22 December, summary: "What holds: the infrared deficit of
  candidate 13 itself." It is likely, not secure. Addendum there.
- The sentence of the paper "The profile fits do not distinguish the early
  visits" held only for the typical chi-squared. It now says so.

## 7. Not done

- Photometry of my own on the WISE images, for example fitting both stars
  with a fixed separation. That would be the direct way to decide the
  question, and it is a piece of work of its own.
- A control on other overlapping pairs of stars without a known event: how
  often does such a pair show an apparent deficit of this size in three
  consecutive visits?
- I did not repeat these checks for the measurements at 3.4 µm (W1).

## 8. Lessons

- State a correlation coefficient only when it is clear which points carry
  it. Here it was 8 of 417.
- A conversion with an ordinary regression line inherits its outliers.
- When two groups are compared, first check whether they are composed alike
  (here: image quality 79 against 44%).
- For overlapping stars, check the sum with a second kind of measurement and
  determine the zero point in the same kind of measurement.
- I had written "supported" after a single computation. Only the
  cross-checks show how much a support carries.

## 9. Files

- `code/kandidat13_w2_blenden.py`: the program (Parts 0 to 6).
- `ergebnisse/kandidat13_w2_blenden.log`, `..._zahlen.csv`,
  `..._besuche.csv`, `..._tabelle.csv`: outputs.
- `daten/neowise13/blenden_*.csv`: the fetches (not in the archive; the
  program fetches them again with `--abruf`, about eight minutes).
- `paper/main.pdf`, `paper/zahlen.py`, `paper/README.md`.
- `gutachten/antwort_auf_gutachten.md`, Section 15 (not in the archive).


## Addendum of 23 December 2026, 04:45 CET

The seventh re-check of the reviewer corrects and supplements this entry
(details in the entry
`2026-12-23_siebte_nachpruefung_trennlinie_und_zufallsauswahl.md`):

- Section 4, table, row "reference visits of the same season only": correct is
  1.71 ± 0.45% and 3.8 standard errors instead of 1.71 ± 0.39% and 4.3. The
  row held the smaller error, although the table announces the larger one. The
  range "1.6 to 4.4 standard errors" does not change as a result.
- Section 5: the sentence "a likely but not secure deficit" is in Section 4.3
  of the paper, not in 4.4.
- Section 3.1: for the sum of both stars the division per visit was missing,
  0.66 ± 0.41% in the better and 1.19 ± 0.45% in the more poorly fitted half.
  Over all three divisions the sum shows 0.2 to 0.7% in the better half
  (errors 0.3 to 0.4%). This is compatible with zero, but also with the 0.5 to
  0.6% that are expected if the candidate alone was fainter. The sentence
  that a deficit of the pair cannot be demonstrated there remains correct, but
  says only half of it.
- Summary and Section 4: the lower end of the range (1.1%) is not a bound.
  With a slightly moved dividing line between better and more poorly fitted
  exposures the better part gives 0.8 to 1.4%.
- Section 5: since the build of 04:35 CET the paper has 28 pages.
