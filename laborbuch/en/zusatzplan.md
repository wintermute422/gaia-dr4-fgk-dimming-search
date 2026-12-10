> English translation of [`../zusatzplan.md`](../zusatzplan.md). The German version is the original and the binding one.

# Supplementary plan: brightenings, colour, fading

Fixed on 9 December 2026 with Chris's agreement, before any candidate was
looked at. The numbers here may no longer be changed.

**Principle.** The analysis plan of 26 November (`analyseplan.md`) remains
unchanged. This supplementary plan adds three questions that are answered
with the same light curves. Programs: `code/zusatzsuche.py`,
`code/zusatz_lauf.py`, test run `code/test_zusatz.py`.

**What I had seen before the numbers were fixed.** Only aggregate numbers from
5,960 stars already downloaded (how many stars satisfy a rule, how widely the
trends scatter). No individual star of the sample, no list, no picture. I did
look at Tabby's Star, which is not part of the sample.

## Z1: Stars that get brighter

**Question.** How many quiet Sun-like stars get clearly brighter over weeks to
months?

**Rule.** The rule of the main search, mirrored: at least two visits in a row
that lie more than 2 percent above the normal brightness and more than five
times the usual scatter. Stars with more than 2 percent of permanent scatter
or fewer than 30 visits drop out. Visible in all three colour bands (see Z2).

**Filtering.** As in the main search, and in addition: stars from the DR4
tables of flare stars, microlensing events and Gaia alerts are marked and
counted separately.

**What is not searched for.** Short outbursts of minutes to hours (flares).
Gaia sees those in a single visit only, and the Gaia team has published a
catalogue of its own for them.

## Z2: Colour of an event

**Question.** Is a dimming or brightening stronger in the blue band (BP) than
in the red band (RP)?

**Measurement.** Strength per band, averaged over the visits of the event in
which blue and red were both measured. Error from the usual scatter of the
star in the respective band.

**Visible in three colours** means: blue and red both deviate in the same
direction as G, each by at least 3 times the error. If blue or red are
missing in the event, the star remains a candidate and is marked as "not
testable".

**Classification** (each from 3 times the error):
- *blue stronger*: blue clearly stronger than red. Fits fine dust, but also
  star spots or a cooler companion.
- *grey*: blue and red equally strong and clearly weaker than fine dust
  requires (ratio of blue to red 1.66). Fits a solid body or coarse dust.
- *red stronger*: red clearly stronger than blue. Unusual, points rather to a
  measurement error or a foreign object in the image.
- *undecided*: the measurement is not good enough for a statement.

**Clarification for the main search.** The analysis plan demands "visible in
all three colour bands" but gives no number. The definition above applies
there as well. This is not a change of threshold but the missing number for a
rule already decided, fixed before any candidate was looked at.

## Z3: Slow fading

**Question.** How many quiet Sun-like stars get steadily fainter (or brighter)
over the 5.5 years?

**Measurement.** Straight line through the visits of a star, result in percent
per year. Visits belonging to detected events are not included. Individual
outliers are removed. From each trend the typical trend of stars of the same
brightness is subtracted, so that a drifting calibration of Gaia does not
appear as a trend.

**Rule.** All conditions at once:
1. At least 30 visits over at least 4 years.
2. Trend at least 0.2 percent per year (about 1 percent over the measuring period).
3. Trend at least five times its own error.
4. Trend at least five times the scatter of all stars of the same brightness.
5. Steady: first and second half of the measuring period show the same direction.
6. Blue and red show the same trend, each by at least 2 times the error
   (at least 20 visits per colour; otherwise "not testable").
7. Quiet: scatter around the trend line at most 0.5 percent.

Both directions are counted. If faders and brighteners are about equally
common, that points to stellar activity or measurement effects, not to dust.

**Filtering.** As in the main search. Stars with known spot rotation (DR4
table) are marked and counted separately, because activity cycles are the
obvious explanation.

## For all three

**Report, whatever the outcome.** Number of stars, number of candidates after
each step, complete lists, recovery rates from the test run and an upper
limit on the occurrence rate.

**Not allowed.** Changing numbers after we have seen candidates. Leaving
candidates out. Interpretation as technology or aliens.

**Order.** The actual run (`zusatz_lauf.py` without `--probe`) starts only
when all 40,805 light curves have been downloaded.

## Recovery rates from the test run (319 quiet test stars)

Brightenings, share recovered:

| Height | 3 days | 10 days | 30 days | 100 days | 300 days |
| --- | --- | --- | --- | --- | --- |
| 3 % | 0 % | 0 % | 5 % | 45 % | 68 % |
| 7 % | 0 % | 0 % | 17 % | 77 % | 89 % |
| 10 % | 0 % | 1 % | 23 % | 87 % | 96 % |
| 20 % | 0 % | 2 % | 39 % | 96 % | 96 % |

Colour of detected dimmings (100 and 300 days):

| inserted | depth | correctly recognised | wrongly recognised | undecided |
| --- | --- | --- | --- | --- |
| grey | 3 % | 67 % | 7 % | 26 % |
| grey | 10 % | 86 % | 7 % | 7 % |
| dust-like | 3 % | 74 % | 2 % | 23 % |
| dust-like | 10 % | 94 % | 1 % | 5 % |

Fading, share found as a candidate:

| Trend per year | 0.1 % | 0.2 % | 0.3 % | 0.5 % | 1.0 % |
| --- | --- | --- | --- | --- | --- |
| found | 1 % | 35 % | 71 % | 77 % | 80 % |

Without an inserted trend, the trend rule fires on 1 of 323 test stars.
