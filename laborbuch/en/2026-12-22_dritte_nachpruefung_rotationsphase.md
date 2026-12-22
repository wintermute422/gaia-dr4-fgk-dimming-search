> English translation of [`../2026-12-22_dritte_nachpruefung_rotationsphase.md`](../2026-12-22_dritte_nachpruefung_rotationsphase.md). The German version is the original.

# Third re-check: the "unconfirmed" star is not a measurement error

22 December 2026, late evening (build of the paper of 21:51 CET). Everything
in this entry is post hoc. The frozen plans, thresholds and programs are
unchanged.

## Summary

- The entry on the second re-check of the same evening called one of the
  eleven stars excluded as "too variable", Gaia DR4 3224016964521247616, "not
  confirmed by ASAS-SN and NEOWISE, probably a measurement error of the early
  Gaia photometry". I withdraw this. The conclusion rested on a faulty
  comparison.
- The error: I had compared single Gaia transits with the median of the
  ASAS-SN nights within 20 days, without allowing for the rotation of the
  star. The star rotates in 3.18 days and varies by 9 to 13% as it does. The
  two deep transits that ASAS-SN covers fall exactly at the minimum of this
  wave. The ASAS-SN nights near them fall at other phases, mostly in the
  bright half.
- The reviewer found this in his third re-check (point D-1). He had raised
  point N-2 himself and withdraws it. I had recomputed N-2, confirmed it and
  sharpened it with a cross-check of my own. Neither of us noticed the error.
- Computed with the phase, a difference remains: Gaia has the star 6.2 and
  4.9% fainter than ASAS-SN at the two deep transits (3.7 to 10.2% depending
  on the selection of nights); without the phase it was 10 and 16%. A
  difference of 3 to 6% is present at all four visits of the first ASAS-SN
  season. The data do not say which of the two surveys is right. NEOWISE does
  not decide it either.
- New classification: the star is open (class O). The eleven cases are now
  four months-long dimmings, five rotational minima and two open ones. No
  discovery, and no demonstrated measurement error.
- With this, the example on which the warning about the early candidates
  rested is gone ("an early event passes every internal test and is still
  absent from independent data"). What remains true: four of the five early
  candidates (2, 9, 10, 11) have no independent confirmation.
- In passing (D-2): with the usual test statistic, the rotational wave of the
  fourth rotation star is significant in the season of its deep visits. Now
  four of the five have a significant wave of 9 to 22%.

## 1. Occasion

The reviewer thread cross-read the build of 19:25. Its report is in
`gutachten/2026-12-22_nachpruefung.md`, Section 11. N-1, N-3 to N-5 and my
additions (b) to (d) are confirmed. Four new points:

- D-1 (substantive): the "unconfirmed" star is very probably not a
  measurement error. The comparison does not allow for the rotational phase.
- D-2: with the explained variance as the test statistic, the wave of
  3402663135604113920 is significant in the season of the deep visits.
- D-3: "4.2 standard deviations" from seven epochs is, by Student's
  distribution, a probability of 0.8%, not of 0.003%.
- D-4: seven small things.

I took nothing over from the report but recomputed D-1 with a new program of
the project (`code/unruhige_rotationsphase.py`) and changed the statistic for
D-2 in the classification program (`code/unruhige_einordnung.py`).

## 2. D-1: the deep transits with rotational phase

### 2.1 The transits

The star has three deep visits of one transit each:

| Day | Date (UT) | G |
|---|---|---|
| 1876.826 | 20 February 2015, about 19:50 | −10.0% |
| 1905.561 | 21 March 2015, about 13:30 | −11.5% |
| 1928.482 | 13 April 2015, about 11:35 | −10.6% |

The spacings, 28.735 and 22.921 days, are 9.03 and 7.20 rotations of
3.182 days (9.12 and 7.27 at 3.152 days; 8.95 and 7.14 at 3.212 days). The
first and the second transit thus fall at the same rotational phase, the
third does not. There are no other visits within 90 days.

### 2.2 The wave in ASAS-SN

ASAS-SN measured the star with camera ba on 162 nights, once per night, with
an error of about 1.8%. The first season runs from day 1679 to day 1904 and
thus ends 1.3 days before the second transit. I fitted a sinusoid with a
fixed period of 3.182 days (the period from the seasons, see the entry on the
second re-check). I count the phase in rotations from the minimum of the
wave, from −0.5 to +0.5.

| Selection of nights | Nights | Amplitude | explained | Minimum | Phase of transits 1, 2, 3 |
|---|---|---|---|---|---|
| whole season (day 1679 to 1904) | 55 | 5.6% | 39% | −1.0 ± 0.6% | +0.00, +0.03, +0.23 |
| ±45 days around transit 1 (day 1833 to 1904) | 16 | 9.1% | 86% | −3.6 ± 0.8% | −0.03, +0.00, +0.21 |
| ±45 days around transit 2 (day 1872 to 1904) | 6 | 12.8% | 97% | −6.3 ± 3.9% | −0.04, −0.01, +0.19 |
| ±20 days around both (day 1857 to 1904) | 7 | 11.3% | 96% | −5.3 ± 2.8% | −0.06, −0.03, +0.18 |

"Amplitude" is the distance between maximum and minimum of the wave,
"minimum" its lowest point relative to the median of the camera. For the 16
nights, none of 2,000 permutations of the measurements reaches the explained
fraction. With a free period the result is 3.195 days, 89% and phases of
−0.05 and −0.06. In bootstrap samples of the nights the first two transits
lie within 0.1 rotations of the minimum in 100% (16 nights) and in 89 to 93%
(6 nights) of the cases, the third in none.

The wave changes in the course of the season: over all 55 nights a sinusoid
explains only 39%, in the weeks of the transits 86 to 97%. This is to be
expected of spots that form and decay.

### 2.3 Where ASAS-SN measured

The seven ASAS-SN nights within 20 days of the two transits:

| Transit | Offset of the night | Phase | ASAS-SN |
|---|---|---|---|
| Day 1876.826 (Gaia −10.0%, phase −0.03) | −19.5 days | −0.15 | −1.1% |
| | −4.5 days | −0.45 | +6.7% |
| | −2.5 days | +0.18 | −3.2% |
| | +2.5 days | −0.25 | +1.3% |
| Day 1905.561 (Gaia −11.5%, phase +0.00) | −7.3 days | −0.29 | +1.2% |
| | −4.3 days | −0.35 | +4.5% |
| | −1.3 days | −0.41 | +5.5% |

None of these nights lies closer than 0.15 rotations to the minimum, four
lie in the bright half of the rotation (more than 0.25 from the minimum).
Their median is +0.1% and +4.5%. This median is what I had compared with
Gaia. Two consecutive nights differ by up to 9.9% (day 1872.3 to 1874.3).

For the companion (Gaia DR4 3224017823514705920, 34 arcseconds away, period
3.153 days) it is the reverse. Gaia caught it at +0.24 and +0.45 rotations
from its minimum, that is, near the maximum, and ASAS-SN mostly measured it
near the minimum (phases +0.07, −0.18, +0.46, +0.04 and +0.14, +0.09, +0.03).
This is why my cross-check with the ratio of star to companion enlarged the
apparent contradiction instead of testing it.

### 2.4 Gaia minus ASAS-SN, without and with phase

"With phase" means: a sinusoid fitted to the ASAS-SN nights within 45 days of
the visit (at least six nights), evaluated at the time of the Gaia transit.
The zero point comes from the visits after day 1979. Values in per cent;
negative means Gaia fainter than ASAS-SN.

| Visit | Gaia | Star without | Star with | Companion without | Companion with | Ratio without | Ratio with |
|---|---|---|---|---|---|---|---|
| Day 1717.606 | −5.0 | −6.4 | −2.8 | −6.8 | −0.6 | +1.2 | −3.2 |
| Day 1752.186 | −3.2 | −10.2 | −5.2 | −4.8 | −1.7 | −4.6 | −4.5 |
| Day 1876.826 | −10.0 | −10.4 | −6.2 | +1.4 | −1.1 | −10.9 | −6.0 |
| Day 1905.561 | −11.5 | −16.2 | −4.9 | +5.7 | −1.5 | −21.0 | −4.4 |

For comparison, the visits after day 1979: for the star (10 visits) the
difference with phase scatters by 1.5% (largest absolute value 3.1%), without
phase by 2.1% (3.7%). For the companion (11 visits) it is 0.9% (1.9%) with
and 3.7% (6.9%) without phase. For the ratio (10 visits) 1.5% (3.6%) with and
3.4% (5.5%) without. The calculation with phase is thus the more precise one
also where nothing is in dispute.

How firm are the 6.2 and 4.9%? With other waves the two deep visits give:

| Wave | Visit 1 | Visit 2 |
|---|---|---|
| whole season (amplitude 5.6%) | −8.7 | −10.2 |
| 16 nights (amplitude 9.1%) | −6.2 | −7.5 |
| 16 nights, free period 3.195 days | −6.3 | −7.8 |
| 6 nights (amplitude 12.8%) | −3.7 | −4.9 |
| 7 nights (amplitude 11.3%) | −4.8 | −5.9 |
| local wave, period 3.152 days | −7.6 | −6.0 |
| local wave, period 3.212 days | −6.4 | −5.5 |

With phase, 3.7 to 8.7% and 4.9 to 10.2% thus remain, depending on the wave.
Even the smallest value lies above the largest difference of the later visits
(3.1%).

What this means: the larger part of the apparent contradiction was phase. A
difference of 3 to 6% between Gaia and ASAS-SN remains, and it is present at
all four visits of the first ASAS-SN season, also at the two of autumn 2014,
which are not deep. With phase, the companion agrees within 1.7% at all four
visits. The difference thus belongs to the star, not to the transit. Whether
Gaia has the star too faint in this season or ASAS-SN has it too bright
cannot be decided: in the last four months of 2014 ASAS-SN deviates by 5 to
8% from its median for three candidates of similar brightness, while Gaia has
them within 1.6% of their baseline (entry on the second re-check, Section 3).

### 2.5 NEOWISE with phase

For NEOWISE I fetched the single exposures anew from IRSA (272 exposures in
21 visits, anonymously, coordinates only). They give the same visits as the
stored table. The line of W2 against G from the seven epochs after day 1979
has the slope 0.37 ± 0.04 (residual scatter 0.42%, five degrees of freedom).
Without the epoch with the lowest G (day 2086) it is 0.35 ± 0.08: the slope
depends on this one epoch, the value holds.

So far I had interpolated G between the Gaia visits. In March 2015 this
means: between two rotational minima. Now three assumptions for G at the
times of the exposures: (1) interpolated as before, (2) "Gaia with phase":
the shape of the ASAS-SN wave, anchored at the nearest Gaia transits,
(3) "ASAS-SN with phase": the wave at the level of ASAS-SN. The
probabilities are computed by Student's distribution with five degrees of
freedom and include the uncertainty of the line (D-3).

| Epoch | W2 measured | Assumption | G | W2 expected | P |
|---|---|---|---|---|---|
| 20 Sep 2014 (day 1723.91; 11 exposures, 0.02 to 0.29 rotations from the minimum) | +0.0 ± 0.2% | interpolated | −4.7% | −1.8 ± 0.5% | 0.019 |
| | | Gaia with phase | −4.7 ± 0.1% | −1.9 ± 0.5% | 0.019 |
| | | ASAS-SN with phase | −1.1 ± 0.4% | −0.5 ± 0.5% | 0.35 |
| 7 Mar 2015 (day 1891.65; 13 exposures, 0.24 to 0.49 rotations from the minimum) | −0.6 ± 0.5% | interpolated | −10.8% | −4.1 ± 0.6% | 0.009 |
| | | Gaia with phase | −2.6 ± 1.5% | −1.1 ± 0.7% | 0.63 |
| | | ASAS-SN with phase | +3.6 ± 0.5% | +1.2 ± 0.5% | 0.051 |

In March 2015 NEOWISE measured the star near the maximum of its rotation.
With phase, the measurement fits Gaia (P = 0.63) and fits ASAS-SN less well
(P = 0.05). In September 2014 it is the reverse: it fits ASAS-SN (P = 0.35)
and not Gaia (P = 0.02). NEOWISE thus does not decide. The "4.2 standard
deviations" of the earlier entry correspond to P = 0.009, and they applied to
an expectation that did not know the phase.

### 2.6 Cross-check: autumn 2015

After the second decontamination all three agree. Gaia has the star 6 to 10%
below the baseline at three visits (day 2075, 2107, 2127; −7.5, −6.3, −9.8%),
ASAS-SN within 20 days 7.4 to 7.7% below its median (8 to 13 nights), NEOWISE
at day 2086 by 2.8 ± 0.9% at 4.6 µm. The mean brightness of the star thus
really changes by such amounts. A season in which it was a few per cent
fainter would be nothing special.

### 2.7 What follows

- The two deep transits that can be tested are, at least in large part,
  rotational minima of a star with a wave of 9 to 13%.
- It is open whether the star was in addition a few per cent fainter in early
  2015 than ASAS-SN has it. This is the remaining difference of 3 to 6%.
- The third transit (13 April 2015) is open: it lies 7.2 rotations after the
  second, that is, about 0.2 rotations past the extrapolated minimum, and
  neither ASAS-SN (season over) nor NEOWISE covers it.
- A measurement error is thereby neither demonstrated nor excluded. By the
  rule of the second re-check (no other visits within 90 days) the star is
  "open", class O.

The reviewer himself writes on D-1: "D-1 ist eine Deutung, kein Beweis." (D-1
is an interpretation, not a proof.) I agree. His numbers and mine agree in
everything essential (wave 9.1% from 16 nights, 13% from six; phases −0.03
and 0.00; with phase 3 to 8% for him, 3.7 to 10.2% for me, because I include
the wave of the whole season). For NEOWISE in March 2015 he has P = 0.53 for
Gaia and 0.02 for ASAS-SN, I have 0.63 and 0.05: I take the error of the
epoch from the stored table (0.5%), he uses a smaller one (0.3%). Beyond his
report I computed the epoch of September 2014, the two autumn visits with
phase, the companion with phase and the autumn of 2015. The first two speak
against a simple reading "Gaia is right": they show the difference of levels
throughout the first season.

## 3. D-2: test statistic of the permutation test

The test for a rotational wave so far used the largest amplitude in the
search range of the period as its statistic. With few nights a sinusoid of
large amplitude can arise where the nights cover the phases unevenly. Now the
statistic is the fraction of the variance that the best wave explains, and
the best period is the one with the largest fraction. The program still
computes the old statistic from the same permutations; it is in
`einordnung_saisons.csv` and agrees with the earlier run for all 42 seasons.

The verdict (at most 3 of 300 permutations) changes in two of the 42 seasons:

| Star | Season | Nights | old | new |
|---|---|---|---|---|
| 3402663135604113920 | day 1811 to 1913 (with the deep visits) | 20 | 70 of 300 | 0 of 300 |
| 3224016964521247616 | day 2407 to 2656 | 48 | 2 of 300 | 5 of 300 |

The first change enters the paper: the wave of 21.9% at 0.418 days (71%
explained) is significant. Four of the five rotation stars thus have a
significant wave in the season of their deep visits, of 9 to 22%. The second
season is not used in the paper. Small changes in amplitude and period of
individual seasons (the best period can be a different one) are in the result
files; no statement of the paper depends on them. The choice of the statistic
is post hoc and is listed in Appendix A, item 9.

## 4. D-3 and D-4

- D-3: I give distances from a line through seven epochs as a probability by
  Student's distribution with five degrees of freedom, with the number of
  epochs. The paper no longer contains a "4.2σ".
- D-4 a: column A of Table E.3 is now filled for every star whose ASAS-SN
  season contains the deep visits. New are "(5)" for 3183414542727824896 (not
  significant) and "9-13" for the second open star (footnote: 6% over the
  whole season).
- D-4 b: the two measures for TESS are now named: amplitude within single
  rotations (HIP 68549: 8 to 13%) and range between the 5th and the 95th
  percentile per sector (the other four: 2 to 9%).
- D-4 c: at 2.9 days ASAS-SN shows a wave of at most 2.1%, not "none above
  2%".
- D-4 d: "in two of the four seasons with at least 20 nights", with the note
  that a third is marginal (5 of 300).
- D-4 e: the dates in Section 3.1 of the entry on the second re-check were
  wrong (21 February and 22 March instead of 20 February and 21 March 2015).
  Cause: I had computed the calendar days from day numbers rounded to whole
  days. Corrected there.
- D-4 f: in the log of the classification, the single measurements of a visit
  were given relative to the median of all transits, the visits relative to
  the median of the visits. Now both are given relative to the baseline of
  the visits. This changes the range within a visit for three stars by 0.1 to
  0.3 percentage points (0.1 to 0.2; 6.0 to 5.7; 7.5 to 7.4); the numbers of
  the paper (three stars above 3%, at most 11%) remain.
- D-4 g (the rotational wave of 3402663135604113920 at 4.6 µm) I did not
  compute. The sentence in the paper remains: the slope of 0.16 ± 0.02 is not
  explained and can be biased low by the rapid rotation.

## 5. What changes in the paper

- Abstract: "four for months, five at rotational minima, two undecided". The
  clause about the measurement error is deleted (286 words).
- 4.2 (candidate 13): the reference to the early event that ASAS-SN and
  NEOWISE were said to contradict is deleted. That DR3 and the smooth
  evolution do not strictly exclude an error specific to the star is still
  stated, now with the reason that all these tests rest on the same transits.
- 4.3: four of the five early candidates have no independent confirmation,
  because three bands, DR3 and the neighbouring star are all tests within
  Gaia and ASAS-SN is not precise enough for stars this bright. The example
  of a demonstrably false early event no longer exists.
- 4.7, 5.2, conclusions: two open cases instead of one open and one
  unconfirmed. The statements on colour, infrared, activity and youth now
  apply to all eleven (ten of eleven very active, seven with an indication of
  youth or a close companion, seven with W2/G of 0.25 to 0.39).
- Conclusions, last item: instead of the example, the lesson that single Gaia
  transits of a rotating star can be compared with sparse ground-based
  measurements only with the rotational phase (without phase 10 to 16%, with
  phase 5 to 6%).
- Appendix A, item 9: the third re-check, the rotation model and the changed
  statistic as post hoc choices, with the note that an earlier version of the
  paper called the star "probably instrumental".
- Appendix E: new paragraph on the star (replaces "The case that is not
  confirmed"), Table E.3 with class O, column A and two footnotes.

Build of 21:51 CET: 24 pages, no warnings, abstract 286 words.

## 6. What I withdraw

- Entry on the second re-check, summary and Section 3: the verdict "not
  confirmed, probably a measurement error" and my addition (a), that the
  ratio of star to companion deviates by 12 and 21% and does not depend on
  zero points. The ratio does not depend on zero points, but on the phases of
  both stars, and these were opposite.
- The addenda of 19:14 in the entries
  `2026-12-22_nachpruefung_und_einbau_der_elf.md` and
  `2026-12-22_unruhige_elf_einzelpruefung.md`, as far as they say the same.
- My message to Chris of 19:30 ("probably an early measurement error of Gaia
  that passes all internal tests"). Corrected on the same evening.
- The build of 19:25, which has been in the public archive since the evening,
  contains the withdrawn statement in several places (abstract, 4.2, 4.3,
  4.7, 5.2, conclusions, Appendix E). The archive thread has been informed.

## 7. Lessons

- Never compare single Gaia transits of a rotating star with means or medians
  of other measurements without allowing for the rotational phase. This also
  holds for expectations interpolated between Gaia visits.
- A cross-check with a comparison star only helps if the comparison star is
  itself quiet. This companion varies by 7%.
- Compute calendar days from the exact day number, not from the rounded one.
- Writer and reviewer are the same model. We both overlooked the error until
  the reviewer held every number of his report against the logs once more. An
  expert reader remains necessary.

## 8. Not examined

- Whether the third transit fits a wave: there are no measurements for it.
- Where the difference of levels in the first ASAS-SN season comes from.
- Whether there are early events among the candidates or the other excluded
  stars that are demonstrably false. I know of none.
- D-4 g (see above).

## 9. Files

- `code/unruhige_rotationsphase.py` (new): call from `code/` with
  `python3 unruhige_rotationsphase.py [--abruf]`. Outputs:
  `ergebnisse/unruhige/rotationsphase.log` and `rotationsphase_zahlen.csv`.
  The single exposures of NEOWISE are in
  `daten/unruhige/neowise/aufnahmen_3224016964521247616.csv` (third-party
  light curve, not in the archive; `--abruf` fetches it again).
- `code/unruhige_einordnung.py` (changed: test statistic, zero point of the
  single measurements in the log, note on Part 2), with it rewritten
  `ergebnisse/unruhige/einordnung.csv`, `einordnung_saisons.csv` (four new
  columns), `einordnung_zahlen.csv`, `einordnung.log`.
- `paper/zahlen.py`, `paper/numbers.tex`, `paper/tab/toovariable.tex`,
  `paper/main.tex`, `paper/main.pdf`.
- Report of the reviewer: `gutachten/2026-12-22_nachpruefung.md`, Section 11.
  My answer: `gutachten/antwort_auf_gutachten.md`, Section 12.

## Addendum of 22 December 2026, 23:10 CET

Four additions from the fourth re-check by the reviewer:

1. Section 2.1, "three deep visits of one transit each": the first visit
   consists of two transits. Day 1876.7516 (field of view 1): G −9.70%, BP
   −11.80%, RP −4.31%, rejected by the cleaning. Day 1876.8256 (field of view
   2): −10.04%, −11.96%, −8.49%, valid. Together −9.87%. Two fields of view
   with the same depth speak against an outlier of a single transit.
2. Section 2.4: the four differences "with phase" have uncertainties of 2.0,
   1.9, 1.7 and 4.2%. The weighted mean is −4.9 ± 1.2% for the star and
   −1.2 ± 0.7% for the companion.
3. The comparison equates G with V. For this star V varies 1.18 times as
   much. With the conversion the difference becomes larger: −5.6 ± 1.2%.
4. "In at least 88% of the samples" holds for the fixed period. With a free
   period both transits lie within 0.1 rotations of the minimum in 80% of the
   samples, and within 0.2 in 97%. In autumn 2014 the modulation explains
   only 37 and 29% of the scatter of the nights.

The star remains open.

The entry `2026-12-22_fremdes_gutachten_und_vierte_nachpruefung.md`
takes precedence.
