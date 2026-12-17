> English translation of [`../zusatzplan2.md`](../zusatzplan2.md). The German version is the original.

# Additional plan 2: neighbour control, ensemble test, infrared comparison, check package, measurement precision

**Status: draft of 17 December 2026. Not yet fixed.** The numbers apply only
once Christian O. Menz has agreed. After that they may no longer be changed.

**Principle.** The analysis plan (26 November), the additional plan
(9 December) and the rule for individual measurements (11 December) stay
unchanged. This plan adds five analyses that use the same light curves. None
of them changes a threshold of the existing searches, and none removes a
candidate from the lists.

**Occasion.** Since the start of DR4 several searches for dimmings have
appeared (overview in the lab notebook of 17 December). All of them look for
deep events over the whole sky, and none gives a tested occurrence rate. The
additions strengthen what sets our work apart: measured sources of error and
limits below the single-star threshold.

**What I saw before the numbers were set.**
- Aggregate numbers of the 360 test stars in the project folder (how many
  weak runs, how wide the scatter). No individual star, no list, no picture.
- The AllWISE infrared catalogue for all 40,805 stars, as a distribution. It
  contains no Gaia light curves.
- Tabby's Star, which is not part of the sample.

Programs: `code/nachbarn.py`, `code/sammeltest.py`, `code/infrarot.py`,
`code/pruefpaket.py`, `code/genauigkeit.py`, run `code/zusatz2_lauf.py`,
test runs `code/test_sammel.py` and `code/test_zusatz2.py`, data
`code/lade_zusatzdaten.py`.

## A: Neighbour control

**Question.** How much of what we measure comes from the instrument and not
from the star?

**Idea.** Gaia has two telescopes with a field of view of 0.7 degrees. Two
sample stars closer than 0.7 degrees often pass through the same telescope in
the same transit, within one minute. What both show together in that transit
cannot come from one of the stars. The sample contains 31,734 such pairs.
Whether the two stars belong together in space does not matter.

**Definitions.**
- Pair: separation between 10 arcseconds and 0.7 degrees (2,520 arcseconds).
  Below 10 arcseconds the images disturb each other.
- Simultaneous: measurement times less than 60 seconds apart.
- The cleaned measurements are used (rule of 11 December).

**Three analyses.**
1. *Co-movement.* Correlation of the simultaneous deviations of both stars,
   each in multiples of its own usual scatter, capped at 5. Reported for all
   pairs, for pairs below 5 arcminutes and for pairs in the same detector row.
   0 means independent.
2. *Shared outliers.* How often the neighbour is an outlier (more than 3 times
   the scatter, dark and bright separately) when the star is one in the same
   transit, compared with the value for independence.
3. *Check of every event.* For every dimming of the main search and every
   brightening (Z1): all measurements of the neighbours in the transits of the
   event. The event is called **shared** if the neighbours deviate on average
   in the same direction, by at least 3 times the error and at least half the
   strength of the event. Otherwise **alone**. Without a simultaneously
   measured neighbour: **not testable**.

**Consequence for candidates.** "Shared" is a label. Such events stay in the
list and are counted separately, like the labels in the additional plan. The
share of "shared" among the testable events is our measured lower limit for
the share of measurement effects.

**Limits.** The control only sees disturbances that affect the whole field of
view. It does not see disturbances of a single detector, a single image or
from a close neighbouring star. In the test run with artificial neighbours it
recognises a shared dimming in 92 to 100 percent of cases and calls not a
single lone dimming "shared".

## B: Ensemble test below the single-star threshold

**Question.** Taken over all quiet stars together, are there more weak,
coherent dimmings than weak, coherent brightenings, and more than chance
would predict?

**Definitions.**
- Usable stars as in the main search (at least 30 visits, at most 2 percent
  permanent scatter), cleaned light curves.
- Visits belonging to an event of the main search or of Z1 do not count. They
  are already counted there.
- **Weak run:** at least 2 visits in a row that all deviate in the same
  direction by more than 0.5 percent and more than 3 times the usual scatter.
- **Confirmed in three colours:** blue and red deviate in the same direction
  during the run, each by at least 3 times the error (definition of Z2).
- **Chance expectation:** the same visits of the star in 200 random orders.
  This keeps the distribution of deviations including its skew from faulty
  measurements and destroys only the coherence in time.
- **Excess** per direction: counted runs minus chance expectation.
  **Asymmetry:** dark excess minus bright excess. Uncertainty from resampling
  the stars with replacement (2,000 times).

**Main number.** The asymmetry of the runs confirmed in three colours. All
other numbers (all runs, both directions separately) are reported as well.

**When we speak of a finding.** Only if all three conditions hold:
1. The main number lies at least 3 uncertainties above zero.
2. It stays above 3 uncertainties when all runs are dropped that the
   neighbour control (A, analysis 3) labels "shared". The chance expectation
   stays unchanged in this step.
3. It stays above 3 uncertainties without stars that have a Gaia neighbour
   within 10 arcseconds contributing more than 1 percent of the light. This
   applies to 6,297 of the 40,805 stars (list from Gaia DR3 at IRSA,
   `daten/nachbarn_gaia.csv`).

Otherwise we report an upper limit. A finding would mean: there are more weak
dimmings than brightenings. The test says nothing about the cause (dust,
starspots, an unrecognised measurement effect).

**Upper limit.** The injection test gives how many confirmed dark runs an
event of given depth and duration produces on average (yield). The upper
limit for the share of stars with such an event is (asymmetry, at least zero,
plus 1.645 uncertainties) divided by (number of stars times yield). Reported
for depths of 0.5, 1, 1.5 and 2 percent and durations of 30, 100 and 300 days.

**Test run (300 usable test stars, aggregate numbers only).**

| | dark | chance | bright | chance | asymmetry |
| --- | --- | --- | --- | --- | --- |
| all weak runs | 13 | 7.2 | 1 | 1.2 | 6.0 ± 3.1 |
| confirmed in three colours | 5 | 2.3 | 0 | 0.1 | 2.7 ± 2.0 |

Single visits beyond the limit are asymmetric even before any runs are
formed: 173 dark against 67 bright. Faulty measurements therefore mostly come
out too dark. This is exactly why the test compares with shuffled orders and
not simply dark with bright.

Yield of confirmed dark runs per star (grey dimming injected):

| Depth | 30 days | 100 days | 300 days |
| --- | --- | --- | --- |
| 0.5 % | 0.003 | 0.017 | 0.043 |
| 1.0 % | 0.047 | 0.327 | 0.472 |
| 1.5 % | 0.103 | 0.490 | 0.613 |
| 2.0 % | 0.147 | 0.583 | 0.710 |

From this the expected sharpness with about 37,000 usable stars, if no
asymmetry appears: an upper limit of about 0.3 percent of stars for 1 percent
depth and 100 days, 0.2 percent for 1 percent and 300 days, 0.14 percent for
2 percent and 300 days. For 0.5 percent depth the test is almost blind.

**Limits.** The test run already shows a small excess of dark runs with 300
stars (just under 2 uncertainties). With all stars an asymmetry of this size
will be clearly measurable. Whether it comes from the stars is decided only by
conditions 2 and 3. I rather expect a measurement effect.

## C: Comparison by infrared excess

**Question.** Do stars with a warm dust belt dim more often than stars
without one?

**Reasoning.** Bell et al. 2026 find transiting comets around 2 of 25 stars
with an extreme dust belt. In the analysis plan the infrared excess is only a
filter (step 4). Here the sample is divided **in advance**, without looking at
the light curves.

**Division** (method after Patel et al. 2014, simplified).
- Data: AllWISE catalogue, matched at the position calculated back to 2010.5,
  radius 4 arcseconds. Found: 40,535 of 40,805 stars.
- Colours: W3 − W4 (excess at 22 micrometres) and W2 − W3 (at 12 micrometres).
- A colour is usable if: both measurements have an error estimate, exactly one
  source was fitted (nb = 1, na = 0), no extended source, no sign of image
  artefacts, fit quality below 2, not saturated (W3 fainter than 3.8, W2
  fainter than 6.7), galactic latitude at least 10 degrees.
- Normal colour: median in steps of 0.1 in BP − RP. Excess = colour minus
  normal colour, divided by the measurement error.
- Threshold: the smallest value from 3 upwards at which the mirrored negative
  side makes up at most 2 percent of the positive side. Result: **3.0** at 22
  micrometres (227 stars above, 1 mirrored below) and **5.0** at 12
  micrometres (5 above, 0 below).

| Group | Stars |
| --- | --- |
| with excess | 229 |
| no excess | 26,109 |
| not testable | 14,467 |

This division is frozen once the plan is fixed.

**Comparison.**
- *Main comparison:* share of usable stars with at least one dimming of the
  main search (visible in three colours or not testable), with excess against
  without. One-sided Fisher exact test. We speak of a difference at a chance
  probability below 1 percent.
- *Cross-check:* the same comparison for brightenings. There we expect no
  difference.
- *Second comparison:* the ensemble test (B) separately for both groups.

**What the comparison can deliver.** Little, and that belongs in the report.
Of 229 stars about 190 will be usable. At the rate seen so far (0.4 percent),
1 star would be expected by chance. The test only responds at 4 or more, that
is if stars with excess dim at least about five times as often. Every single
hit in this group is, however, a first-rank candidate in its own right.

**Limits.** WISE only finds warm dust, and only if it contributes at least
about 30 percent to the brightness at 22 micrometres (injection test: 30
percent is found 30 percent of the time, 100 percent 72 percent of the time).
Cold dust belts like the Kuiper belt stay invisible. A third of the sample is
not testable, mainly because of the plane of the Milky Way and stars that are
too faint.

## D: Check package per candidate

For every star that survives filters 1 to 4 of the analysis plan. It
supplements step 5 (cross-check and individual inspection) and decides nothing
by itself.

1. **Surroundings.** Gaia neighbours within 10 arcseconds with their share of
   the light. Entries of the star in the DR4 tables on binaries, variables and
   spurious signals.
2. **Neighbour control** (A, analysis 3).
3. **Infrared over time.** NEOWISE single exposures 2014 to 2024, averaged per
   visit. Comparison of the visits during the event (200 days margin) with all
   others. Brightening from 3 times the error is noted.
4. **Further DR4 time series**, where available for the star: single spectra
   in blue and red (does the colour change as with dust?), single positions
   (does the centre of light move during the event? then it was a neighbouring
   star), single velocities.
5. **Labels of the Gaia team** on the measurements of the event
   (`vari_epoch_flags`, bits 6 and 7), as announced in the rule sheet.

The result of every item is listed with every candidate.

**Status.** Items 1 and 3 were tried on Tabby's Star: a neighbour at 1.9
arcseconds with 0.5 percent of the light; in the infrared equally bright to
about 0.4 percent over ten years, no brightening during the dips of 2017 and
2018. Item 4 is programmed but untested, because the data server of the Gaia
archive was down on 17 December.

**Limits.** More than half of our stars are too bright for NEOWISE (W1
brighter than 8). The values are then biased, but changes are still roughly
visible. According to Mahlke et al. 2026 the DR4 single spectra are only
partly calibrated.

## E: Measurement precision of bright stars

Descriptive, without a rule. From the cleaned individual measurements of all
usable stars: usual deviation of an individual measurement from the star's
normal value, by brightness step, telescope, detector row and half-year. In
addition the mean deviation of all stars per half-year and telescope as a
measure of a drifting calibration. Cells with fewer than 200 measurements are
not shown.

Test run (300 stars): scatter 0.15 to 0.28 percent depending on brightness,
mean per half-year within ±0.02 percent. The tables go into the paper as an
appendix and serve as evidence for the injection test and the trend search (Z3).

## For all five

**Report, whatever the outcome.** All numbers named above, even if they show
nothing.

**Not allowed.** Changing numbers after we have seen candidates. Leaving out
candidates because of a label. Interpretation as technology or aliens.

**Order.** `zusatz2_lauf.py --probe` (aggregate numbers only) is allowed at
any time. The actual run starts only when all 40,805 light curves are loaded.

## Open decision

Should "shared" (A) only label, as proposed here, or should it remove an
event from the candidate list as a measurement error? My proposal is the
label, because the analysis plan does not provide for new grounds of exclusion.
