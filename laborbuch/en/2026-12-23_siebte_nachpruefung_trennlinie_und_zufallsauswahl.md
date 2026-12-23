> English translation of [`../2026-12-23_siebte_nachpruefung_trennlinie_und_zufallsauswahl.md`](../2026-12-23_siebte_nachpruefung_trennlinie_und_zufallsauswahl.md). The German version is the original.

# Seventh re-check: dividing line, random selections and the summed light of the pair

23 December 2026, early in the morning (build of the paper of 04:35 CET).
Everything in this entry is post hoc. The frozen plans, thresholds and
programs are unchanged, and so is the count: 31 stars satisfy the rule, 13 are
candidates, the denominator is 21,187.

## Summary

- The internal reviewer read the build of 03:17 against its sources and
  recomputed it with a fetch and a program of their own. They found no wrong
  number, obtained the twelve readings of the last entry as well, and consider
  the verdict "likely but not secure" to be supported. Five small points
  remained (T-1 to T-5), all on the infrared measurement of candidate 13
  (HD 78964).
- I checked each of them and recomputed two with my program. All five are
  correct. The statement of the paper stands; it becomes more precise in three
  places:
  - In the better-fitted half of the exposures the pair of stars together
    shows no secure deficit. For this the main text of the paper gave only the
    smallest of three numbers (0.18 ± 0.33%). It now gives all three: 0.2 to
    0.7%, errors 0.3 to 0.4%. The values are compatible with zero, but equally
    with the 0.5 to 0.6% that are expected if the candidate alone was fainter.
  - The lower end of the range of the twelve readings (1.1%) is not a bound.
    If the dividing line between better and more poorly fitted exposures is
    moved by a few percentiles, the better part gives 0.8 to 1.4%.
  - That the deficit depends on the quality of the fit is unlikely to be
    chance in two of three divisions (0.5% and 2% against randomly chosen
    exposures), and unremarkable in the third (9%).
- For the random selections one of my numbers differs from that of the
  reviewer (9% against 13%). I have not found the cause and have reported it
  to them (Section 5).
- The paper now has 28 pages (27 before), the abstract 298 words.

## 1. Occasion and terms

Report of the reviewer: `gutachten/2026-12-22_nachpruefung.md`, Section 15
(23 December 2026, 04:00 CET).

As a reminder of what is measured. The infrared telescope NEOWISE returns to a
star every six months for about a day and takes two to three dozen single
exposures; I call this a visit. The three early visits (January 2014, July
2014, January 2015) fall into the time in which Gaia saw the star dimmed. They
are compared with 17 later visits, the reference visits. At a distance of 10.6
arcseconds the candidate has a companion of almost the same brightness; the
images of the two overlap, and their brightnesses are fitted jointly. The
reduced chi-squared says how well this fit matched the image. "Sum" means the
light of both stars together, which does not depend on how it is divided
between them; the candidate contributes 46% of it.

In the last entry I had divided the exposures in three ways into a better and
a more poorly fitted half: at the median chi-squared of all exposures, at the
median of each visit, and at the median of the exposures that remain once the
failed fits (chi-squared above 10) are left out.

## 2. The five points of the reviewer

### 2.1 T-1: the summed light of the pair in all three divisions

The paper gave two of the three divisions for the sum, the main text only the
smallest number. All three, computed with my program (errors: the larger of
the robust and the ordinary estimate):

| Division | better fitted | more poorly fitted | expected (better) | companion (better) |
|---|---|---|---|---|
| median of all exposures | 0.18 ± 0.33% | 1.28 ± 0.44% | 0.60% | −0.14 ± 0.42% |
| median of each visit | 0.66 ± 0.41% | 1.19 ± 0.45% | 0.51% | −0.14 ± 0.43% |
| without chi-squared above 10 | 0.33 ± 0.34% | 1.20 ± 0.30% | 0.52% | +0.12 ± 0.45% |

"Expected" is the share of the candidate in the light (46%) times its deficit
in the same exposures (1.31, 1.10 and 1.13%). The middle row agrees digit for
digit with the report (0.66 ± 0.41 against 1.19 ± 0.45%).

What this means: the better-fitted part alone decides nothing. There the sum
lies 0.6 to 1.6 standard errors from zero and at most 1.3 from the expected
value. The companion is unchanged in these exposures, so an exchange of light
between the two stars is not seen there.

### 2.2 T-2: "Over all these readings"

The main text said that the deficit is 1.1 to 1.8% "over all these readings".
But the same paragraph also contains 1.9, 2.2 and 2.3% (against the companion
and with the correction of the zero point). What was meant are the twelve
readings against the comparison stars. This is what it says now.

### 2.3 T-3: How firm is the dividing line?

The reviewer moved the dividing line and measured the halves against randomly
chosen exposures. I recomputed both with my program (new Part 7).

**(a) Moved dividing line.** One line for all exposures, placed at the 45th to
55th percentile of chi-squared (the 50th is the median), in each case the
better-fitted part:

| Percentile | 45 | 46 | 47 | 48 | 49 | 50 | 51 | 52 | 53 | 54 | 55 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Candidate (%) | 1.11 | 1.16 | 1.13 | 1.42 | 1.36 | 1.31 | 1.32 | 0.84 | 0.84 | 0.79 | 1.06 |
| Sum (%) | 0.22 | 0.23 | 0.36 | 0.27 | 0.28 | 0.18 | 0.23 | 0.20 | 0.21 | 0.18 | 0.23 |

Errors: candidate 0.39 to 0.56, sum 0.31 to 0.39. All 22 values agree digit
for digit with the report. The smallest value of the candidate is 0.79 ±
0.45% (1.8 standard errors). Between the 35th and the 65th percentile it does
not get smaller (candidate 0.79 to 1.42%, sum 0.18 to 0.52%). If the line is
placed in each visit at the same percentile of its own exposures, the result
is steadier: between the 45th and 55th percentile candidate 1.03 to 1.28%, sum
0.46 to 0.66% (between the 35th and 65th percentile 0.93 to 1.33 and 0.42 to
0.68%).

**(b) A single exposure.** In the third division (without chi-squared above
10) the next exposure above the dividing line has a chi-squared of 2.366. If
it is admitted to the better part, that part gives 1.46 ± 0.54% instead of
1.13 ± 0.51% (sum 0.30 instead of 0.33%). I looked up why: the exposure
belongs to a reference visit that then has 16 instead of 15 exposures and
whose median jumps by 6 mmag as a result (thousandths of a magnitude; 10 mmag
are about 0.9%). This visit lies in the middle of the 17 reference visits,
whose median falls by 3.9 mmag. The three early values change by at most 0.25
mmag. The deficit is a difference of medians over a few visits with a few
exposures each; jumps of this size are part of it and lie within the errors
given.

**(c) Randomly chosen exposures.** The question: is the difference between
the more poorly and the better-fitted half larger than if the exposures are
divided without regard to chi-squared? For this I choose in each visit as many
exposures at random as the better-fitted part has there, pass both parts
through the same chain, and repeat this 20,000 times per division (fixed seed
of the random number generator). I count how often the difference is as large
as measured.

| Division | Quantity | measured | random | one-sided | two-sided |
|---|---|---|---|---|---|
| median of all exposures | candidate | +1.85 | +0.03 ± 0.64 | 0.4% | 0.5% |
| | sum | +1.09 | +0.01 ± 0.38 | 0.2% | 0.3% |
| median of each visit | candidate | +1.04 | +0.01 ± 0.62 | 4.7% | 9.3% |
| | sum | +0.53 | 0.00 ± 0.37 | 7.8% | 15.8% |
| without chi-squared above 10 | candidate | +1.54 | +0.02 ± 0.66 | 1.3% | 2.0% |
| | sum | +0.87 | −0.01 ± 0.38 | 1.1% | 2.3% |

"Measured" and "random" are differences in percentage points (more poorly
minus better fitted). "One-sided" counts draws with a difference at least as
large in the same direction, "two-sided" in absolute value.

What this means: in two of the three divisions the difference is unlikely to
be chance, in the division per visit it is unremarkable. I chose the
divisions, however, when I already knew the data. Taken together: the deficit
probably does depend on how well the joint fit of the two stars succeeded.
This supports the reservation of the paper that an error of this fit of the
size of one per cent cannot be excluded.

For the halves the paper also still says "differences of 1.5–2.7σ", computed
from the errors of the two parts. The random selections are the better
yardstick, because they do not need these errors; the two statements fit
together (0.5%, 9% and 2% correspond to 2.8, 1.7 and 2.3 standard errors).

### 2.4 T-4: bookkeeping of the twelve readings

The text of the paper says that each reading is computed "with the larger of
the two error estimates". For the reading "reference visits of the same season
only" this was not true in my numbers program: it held only the robust error.
I have now computed four estimates:

| Scatter of the reference visits | robust | ordinary |
|---|---|---|
| separately per season | 0.39 | 0.41 |
| from all 17 visits together | 0.39 | 0.45 |

I take the largest: 1.71 ± 0.45%, which is 3.8 instead of 4.3 standard errors.
The reviewer had the same number. For the sum of the pair two of the twelve
readings were missing: same season 0.91 ± 0.26% (3.4) and the division per
visit 0.66 ± 0.41% (1.6). The numbers program now checks that both lists
contain the same twelve readings.

No printed number changes: the ranges remain 1.1 to 1.8% and 1.6 to 4.4
standard errors for the candidate, 0.2 to 1.1% and 0.5 to 4.1 for the sum.

### 2.5 T-5: wording

- The paper said that early and reference visits have "the same typical χ²"
  (medians 2.3 and 2.5). The small difference has a consequence: 46 of 78
  early exposures (59%) lie below the common median, but only 205 of 417
  reference exposures (49%). The division "at the median of all exposures"
  therefore does not divide the early visits into halves. It now says "a
  similar typical χ²" with these two shares.
- The main text had two values with two decimals among values with one. Now:
  1.3 ± 0.7%.
- The last entry and my answer to the review gave Section 4.4 for the sentence
  "a likely but not secure deficit". It is in Section 4.3. Corrected, in the
  last entry as an addendum.

## 3. What changes in the paper

- Section 4.2: the sum in the better-fitted part as a range over the three
  divisions; "Over the twelve readings against the field stars (Appendix D)";
  new, the addition that a slightly different division by fit quality gives
  0.8%.
- Appendix D, paragraph (ii): the sum in all three divisions with the expected
  value and the companion; the dependence on the dividing line; the single
  exposure; the random selections; "similar typical χ²".
- Appendix D, summary: the ends of the range are not bounds.
- Appendix A, item 10: where the new checks come from.
- So that the main text stays at 14 pages, I made three sentences in Section
  4.2 more concise without changing a number or a statement (for example
  "3.8–4.8σ, depending on the measure of scatter").
- Abstract, discussion and conclusions are unchanged. The verdict stands: the
  infrared deficit is likely but not secure; the paper remains a null result
  with upper limits.
- Length: 28 pages (14 of main text with references, 14 of appendices). The
  additions in Appendix D push 19 lines onto a new last page.

## 4. What I correct

- Last entry, Section 4, row "reference visits of the same season only":
  1.71 ± 0.45% and 3.8 instead of 1.71 ± 0.39% and 4.3.
- Last entry, Section 5: Section 4.3 instead of 4.4.
- Last entry, Section 3.1: for the sum the division per visit was missing
  (0.66 ± 0.41 against 1.19 ± 0.45%).
- The same places in `gutachten/antwort_auf_gutachten.md` (Section 15) and in
  the answer to the external review (Section 10).

The addenda are in the last entry, in German and in English.

## 5. Where I differ from the reviewer

For the random selections the reviewer drew 1000 times, I drew 20,000 times.
Ten of the twelve fractions agree within the random error. The two of the
candidate in the division per visit do not: the reviewer obtains 13.2%
two-sided (6.8% one-sided), I obtain 9.3% (4.7%). The random error of 1000
draws is about ± 1.1 percentage points there, that of 20,000 about ± 0.2; the
distance is a good three standard errors and thus larger than chance leads one
to expect. Five further series of 3000 draws each with other seeds gave 9.4 to
10.3% for me (one-sided 4.9 to 5.5%).

What I checked: my fast computation for the draws gives the same values as the
detailed one for all six measured parts (the program stops otherwise). The
reviewer measures the absolute value about the mean of the draws, I about
zero; by my estimate this explains at most 0.7 percentage points. I cannot
explain the rest. The paper has my numbers (0.5%, 9% and 2%). The statement
does not depend on it: in the division per visit the difference is
unremarkable in both computations, in the two others it is remarkable in both.
I have asked the reviewer to recompute with more draws.

## 6. Not done

- The same measurement on other overlapping pairs of stars without a known
  event. It would show how often the joint fit of NEOWISE produces a deficit
  of this size by itself in 2014 and 2015.
- Photometry of my own on the images of NEOWISE.

Both would be a different kind of work. In my impression and in that of the
reviewer, nothing more can be had from the database of single exposures for
this one star. The paper does not need either for its statement, because it
names the uncertainty.

## 7. Lessons

- If several divisions are available for a quantity, the main text should give
  the range and not a single number, even if that number is the most cautious
  one.
- A range over a list of readings is not a bound. Before writing it down,
  check what comes out just beside it (here: move the dividing line), and say
  so.
- Measure the difference of two subsets not only by the errors of the parts,
  but against random subsets of the same size.
- For a number from random draws, draw often enough that the printed digit is
  fixed. 1000 draws do not safely tell 9% from 13%.
- If the text says "with the larger of the two error estimates", the program
  must compute it that way for every reading. A check in the numbers program
  now holds this.
- Look up section numbers in the built paper instead of giving them from
  memory.

## 8. Files

- `code/kandidat13_w2_blenden.py`: new Part 7 (sum and companion in all
  divisions, moved dividing line, random selections, same season with four
  error estimates). A run without `--abruf` now takes about four minutes.
- `ergebnisse/kandidat13_w2_blenden.log`, `..._zahlen.csv`, `..._besuche.csv`,
  `..._tabelle.csv`: outputs as before; new `..._trennlinie.csv` (the
  better-fitted part for dividing lines from the 35th to the 65th percentile).
- `daten/neowise13/blenden_*.csv`: the fetches (not in the archive).
- `paper/main.pdf`, `paper/zahlen.py`, `paper/README.md`.
- `gutachten/antwort_auf_gutachten.md`, Section 16 (not in the archive).
