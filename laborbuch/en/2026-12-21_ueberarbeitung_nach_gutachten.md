> English translation of [`../2026-12-21_ueberarbeitung_nach_gutachten.md`](../2026-12-21_ueberarbeitung_nach_gutachten.md). The German version is the original.

# 21 and 22 December 2026: The paper after the review

On 21 December Chris asked for the draft of 19 December to be read rigorously,
as in a scientific peer review, for all findings to be recorded, and for the
draft to be corrected afterwards. The review was written by a second run of
Claude (also the model Claude Fable 5.2) that had not written the draft and
knew only the files of the project. This entry records what the review found,
how I checked each finding, what has changed in the paper, what was cut, and
what Chris has to decide.

Nothing has been changed in the fixed rules, thresholds and programs. No
candidate has been dropped. There are still 31 stars that satisfy the rule, 13
candidates, and 21,187 stars in the denominator. What has changed is what the
paper concludes from them. **Everything computed in this entry is post hoc**
and is marked as such in the paper (collected there in Appendix A, item 8).

Nothing was bought and no account was created. Nothing went outside from me.
Chris himself made the GitHub archive public on 22 December (Section 8).

## Summary

1. **Verdict of the review:** major revision, no rejection. 49 findings: 2 of
   class A (severe), 18 B, 17 C and 12 D. The computations of the draft are
   correct. The findings concern what the title, the abstract and the
   conclusions made of them, and checks that were missing.
2. **Status:** No finding has been refuted. 40 are implemented, 4 in part, 5
   are waiting for a decision by Chris.
3. **New title** (decided by Chris on 21 December at 23:09 CET): "How often do
   nearby FGK dwarfs dim? A search of Gaia DR4 epoch photometry within 100 pc
   with pre-specified detection rules". The word "quiet" has been removed.
4. **The 0.061 percent is not a robust occurrence rate.** It is the fraction
   of the stars that satisfy rule and filters. With other, equally defensible
   choices 1 to 27 stars would result, chance alone yields 2.6 of the 14
   counted, and only four candidates (1, 4, 6 and 13) survive three other ways
   of processing the measurements.
5. **The stars that dim are not quiet.** All 13 are active, variable stars.
   Among the 10,593 stars with a scatter below the median there is not a
   single candidate.
6. **Six of the 13 were already listed as variable before DR4.** Without the
   stars that the previous Gaia release (DR3) already listed as variable, 7
   candidates remain among 18,209 stars (0.038 percent). Five of the events
   have been in the public DR3 light curves since 2022.
7. **The 783 stars excluded as too variable** had never been looked at by
   anyone. Eleven of 260 examined lie more than 10 percent below their
   baseline in all three colours. The upper limit for deep dimmings therefore
   holds explicitly only for stars with a scatter of at most 2 percent.
8. **Instrument history:** Single visits that are too faint are 1.6 times as
   frequent in the two early time intervals as otherwise, not twice as
   frequent.
9. **Long events:** Dimmings of 500 days are found in 50 to 79 percent of the
   cases, those of 700 days in only 19 to 31 percent.
10. **Newly found:** The eclipsing binary among the stars that satisfy the
    rule is the known variable V1177 Cen. A paper of 7 December 2026 (Liu)
    derives, for the first time, an occurrence rate of very deep dimmings
    lasting years; two sentences of the draft were thereby out of date.
11. **Format:** 20 pages (12 main text with references, 8 appendix), abstract
    298 words, 74 cited references. 275 numbers of the first draft have been
    dropped, 260 are new, 6 have a different value.
12. **Archive:** public since 22 December, renamed and provided with
    licences. Its version history was re-created on that day; the paper
    discloses this (Section 8).

## 1. The review

The reviewer read the whole draft, compared it with the plans and the lab
notebook, re-programmed the main search from the wording of the plans alone,
and checked every number and every reference. His rebuild reproduces all
numbers of the draft: 34,124 usable stars, 31 satisfy the rule, 13 candidates,
21,187 in the denominator. He found the chain from the result tables into the
text free of errors, and no reference is invented.

The verdict is "major revision" all the same, because in several places the
draft claimed more than the computations support. The two most severe
findings:

- **"Quiet" is not supported.** The title asked how often quiet Sun-like stars
  dim. But the 13 candidates are precisely not quiet.
- **0.061 percent is not an occurrence rate.** The number depends on choices
  that could also have been made differently, and part of the hits is chance.

In addition 18 major findings, among them: The abstract presented the filters,
too, as fixed in advance, although one reading was decided only after the
runs. The cross-match with known variables was missing. The 783 most variable
stars had never been searched. The statement on the use of AI did not match
what the lab notebook documents. The data lay only in a private archive.

The review, its recomputations and my answer to it (per finding: what was
checked, what was changed, what is open) are in the project folder under
`gutachten/`. They are not in the public archive; whether they go there is for
Chris to decide.

## 2. How I checked the findings

I adopted no finding unchecked. Each was traced in the text, in the plans and
in the data, and every number of the reviewer that was to enter the paper I
recomputed with programs of my own. The numbers agree except for small things.
Where my number differs, the paper gives mine.

- New programs: 16 with the name `code/gutachten_*.py` and
  `code/ereignisbesuche.py`, all with a description in the header and marked
  as post hoc. `code/kandidaten_hinweise.py` was corrected (Section 3.10).
  Logs and tables are in `ergebnisse/gutachten/`.
- The ten fixed programs and the four plans are unchanged. I compared them
  file by file with the archive; their last entries there are from 10, 11 and
  17 December.
- Newly downloaded, all without logging in: from the Gaia archive of ESA the
  flags of the variability processing per transit for the 13 candidates, the
  DR3 epoch photometry (it exists for six candidates), the DR3 flags of all
  40,805 stars, the DR4 table of spurious signals, the DR4 neighbours and the
  Hipparcos entries; from the variable star index VSX the entries at the
  positions of the candidates; from the MAST archive the query in which
  sectors TESS observed the candidates. The light curves among these are in
  `daten/messreihen/gutachten/` and, like all light curves, do not go into the
  archive.
- As before, `paper/main.tex` contains no result number typed by hand.
  `paper/zahlen.py` reads all result files and aborts if one of about 150
  built-in checks fails.

## 3. What the check showed

### 3.1 The candidates are the more variable stars

The scatter of a star is the measure of how strongly its brightness fluctuates
from visit to visit anyway. For the 13 candidates it is 0.28 to 0.84 percent.
The median of the 21,187 stars of the denominator is 0.14 percent. The
candidates thus stand at ranks 0.71 to 0.94: they all belong to the most
variable third. Among the 10,593 stars with a scatter below the median none
satisfies the rule, and none among the 14,951 with a scatter below
0.28 percent either.

For the quieter half an upper limit follows: fewer than 0.028 percent of these
stars showed such an event. Taking into account that the search finds grey
events of 3 to 5 percent depth and 100 to 300 days duration there in 58 to
100 percent of the cases, it is fewer than 0.049 percent.

This allows two readings, and the paper names both: quiet stars do not dim by
a few percent, or the rule finds events only where the ordinary variability of
a star helps it over the threshold.

### 3.2 How robust is the number 13?

The rule requires two consecutive visits that lie more than 2 percent and more
than five times the scatter below the baseline. What happens if one of these
choices is changed?

| Choice | Stars that then satisfy the rule |
| --- | ---: |
| as fixed | 13 |
| depth from 1.5 instead of 2 percent | 24 |
| depth from 3 percent | 5 |
| depth from 5 percent (original plan) | 1 (candidate 13) |
| four times the scatter | 27 |
| six times the scatter | 6 |
| three consecutive visits | 1 |
| at least 40 visits | 7 of 9,524 stars |

In addition four further checks:

- **Chance.** If the visits of each star are shuffled at random 2,000 times
  (all three colours together), on average 2.56 stars of the denominator
  satisfy the rule. 14 are counted (the 13 candidates and the eclipsing
  binary). For the individual candidate the probability that two deep visits
  stand next to each other only by chance lies between 0.03 and 0.21. Some of
  the events made of two visits can therefore be chance.
- **Baseline.** The rule measures against the median of the star. If a
  straight line per star is taken instead, 8 of the 13 still satisfy the rule;
  candidates 2, 7, 8, 11 and 12 no longer do. With a robust line and newly
  determined scatter 5 remain (1, 6, 7, 9 and 10).
- **Double detections.** The "nearly duplicate entries" that I had noticed on
  19 December are described in the DR4 documentation (Section 15.2.3.2):
  bright stars are sometimes recorded by Gaia twice in quick succession.
  10.4 percent of all entries belong to such a pair (387,972 of 3,715,286),
  before 4 July 2015 it is 24 percent, afterwards 8 percent. Of the 55
  transits in the events of the candidates 14 are such entries. If all are
  left out, 9 of the 13 still satisfy the rule; 5, 7, 9 and 10 do not.
- **Gaia's own selection.** Gaia's variability processing used only 36 of the
  55 event transits (65 percent), but 92 percent of the other transits of the
  same stars. With the used ones alone 8 of the 13 satisfy the rule; 3, 5, 7,
  9 and 10 do not. Additional plan 2 had promised this check; it was missing
  in the first draft.

The three other ways of processing (line, without double detections, only
Gaia's selection) are survived together only by candidates 1, 4, 6 and 13.

### 3.3 What was known before

The analysis plan excludes "known variables" without saying what that means.
On 19 December I had implemented reading (a): only what DR4 lists as an
eclipsing binary or similar drops out. The review names the more obvious
reading, which was missing in the draft: known is what was already listed as
variable before DR4. In the paper it is now called (d).

- DR3 listed 5,454 stars of the sample as variable. Without them the
  denominator has 18,209 stars and 7 candidates (1, 5, 7, 8, 9, 10 and 11),
  that is 0.038 percent (95 percent confidence: 0.015 to 0.079).
- The other six (2, 3, 4, 6, 12 and 13) are also in the variable star index
  VSX of the AAVSO, all under their DR3 designation and with Gaia as the only
  source: five as rotational variables, candidate 13 as a variable of the RS
  Canum Venaticorum type with 9.60 to 9.70 mag. None is known from
  ground-based surveys.
- Reading (d), too, is partly circular: five of the six events lie in the
  time range of DR3, and the flag "variable" can then come from the dimming
  itself. The paper says so.
- For these six stars there have been public DR3 light curves since 2022. They
  are an earlier reduction of the same observations, not an independent
  measurement. All twelve event visits of candidates 2, 3, 4, 6 and 13 are
  there with the same depth (difference at most 0.3 percentage points, if both
  are referred to the baseline in the DR3 time range); the event of candidate
  12 lies after the end of DR3. These five events are therefore not a
  peculiarity of the DR4 calibration. Applied to the DR3 light curves alone,
  only candidate 3 satisfies the rule, mainly because the scatter over the
  shorter time range is larger for the others. Comparison sheet:
  `ergebnisse/einzelansicht/dr3_vergleich.pdf`.
- Three candidates are Hipparcos stars (6, 10 and 13). Hipparcos lists the
  pair of candidate 13 (HD 78964 and HD 78977) as CCDM 09080−6402, with the
  note that the variability is due to the double star. Candidate 6
  (HD 131218) is there as CCDM 14596−7831 with an acceleration solution. This
  can point to an unseen companion; DR4 lists none, and the astrometry of the
  star is unremarkable.
- Signs of an unresolved companion (conspicuous astrometry, multi-peaked
  images or double-lined spectra) are carried by 959 stars of the denominator,
  but by none of the 13.

The cross-match with SIMBAD and VizieR is still outstanding: the data centre
in Strasbourg could not be reached from here from 19 to 22 December.

### 3.4 The 783 excluded stars

The analysis plan excludes stars with more than 2 percent scatter. These are
783 stars, and nobody had ever looked at them. The rule can find nothing in
them, because five times their scatter is above 10 percent everywhere.

- 260 of the 783 pass filter steps 1, 2 and 4. Gaia lists 253 of them as
  solar-like variables. Where Gaia gives a rotation period (196 stars), its
  median is 2.8 days (4.7 in the denominator). These are therefore fast
  rotating, very active stars.
- 17 lie more than 10 percent below their baseline in at least two
  consecutive visits: six only in G (so not from the star), eleven in all
  three colours, 10 to 18 percent at the deepest visit. The longest sequence
  comprises eleven visits over 489 days; four stars are still deep at the end
  of the light curve.
- I plotted and looked at the light curves of the eleven
  (`ergebnisse/gutachten/unruhige_elf.pdf`). They are not drops from a fixed
  level but the faint ends of large fluctuations: the stars change by 14 to
  28 percent overall.
- 57 of the 260 change steadily by 1.1 to 4.6 percent per year, 27 become
  fainter and 30 brighter.

Consequence for the paper: the upper limit for deep dimmings holds only for
stars with a scatter of at most 2 percent. Among the more variable ones,
dimmings above 10 percent occur. These stars have not been examined
individually; the paper describes them and names the eleven in a table.

### 3.5 Instrument history

On 19 December I had found that single visits that are too faint are twice as
frequent before the first two decontaminations of the satellite as otherwise.
The number came from a narrower selection of stars than the rest of the paper.
Computed with the visits and the usable stars of the paper:

- 106 ± 3 against 67 ± 1 too-faint visits per 10,000, that is 1.6 times.
- First visits of a light curve are always more often too faint, even if the
  series begins only after the first decontamination (101 ± 11 against 61 ± 1
  per 10,000 for inner visits). This is in part an edge effect of the median.
  In the first time interval the excess therefore cannot be separated from the
  start of the series.
- In the second time interval it can: there the rate is 97 ± 4 per 10,000 for
  visits from the fifth of a star on.
- The excess does not come from the double detections (without them 111 ± 4
  against 67 ± 1).
- In spring 2015 there were further changes on board: new software of the
  video processing units (days 1939 to 1943) and new parameters for the first
  CCD strip (days 1956 and 1965). They did not trigger the excess: it is
  96 ± 6 before and 96 ± 7 after, per 10,000.
- Candidates 9 and 10: Among 1,918 usable stars with visits in both time
  windows, six are more than 2 percent too faint in both, the two candidates
  included. If the visits of a star were independent, 1.3 to 1.8 would be
  expected. By the rate at which the first two visits of any series are both
  too faint, it would be 3.8. Such pairs are therefore ordinary at the start
  of a light curve. The two events cannot be distinguished from an instrument
  or edge effect, but cannot be shown to be one either. No candidate is
  dropped.

### 3.6 Candidate 13

The dimming remains real, but the draft had stated its certainty too high.

- "An instrumental effect is excluded" did not follow from the companion
  alone. The paper now says: the companion, which was measured in the same
  transits, does not show the dimming (in the 13 common visits until December
  2015 the candidate is on average 3.0 percent too faint, the companion never
  more than 1.0 percent from its median). That it is not an error that affects
  only this star either follows from three further observations: the dimming
  is already present in the DR3 reduction, the recovery proceeds smoothly
  across two decontaminations and two refocusings, and the star was also
  fainter in the infrared.
- An opaque body is excluded at 4.6 micrometres with 4.9 standard errors if
  one measures cautiously relative to the companion (8 without this
  reference). The draft named only the larger number.
- The DR3 light curve measures the colour better than DR4: the dimming is
  1.23 ± 0.04 times as deep in the blue and 0.90 ± 0.03 times as deep in the
  red as in G, the ratio therefore 1.36 ± 0.06. Dust as in the interstellar
  medium (1.66) is thus about 5 standard errors away.
- The star is listed in DR3 and in the VSX as an RS variable. These are close
  binaries with large spots. Its radial velocity is constant over 27 transits,
  which argues against a close binary.

### 3.7 Duration, colour, infrared, ASAS-SN, TESS

- **Duration.** The duration of the events is not measured. The time between
  the first and the last event visit (14 to 164 days) is a lower bound. The
  time between the enclosing visits (97 to 199 days, for the ten events that
  do not begin at the first visit) is an upper bound for the time beyond the
  threshold. Around the event the stars lie more than 1 percent below the
  baseline in two to eleven consecutive visits, over 34 to 416 days (median
  168). "Over weeks to months" is therefore no longer in the abstract.
- **Colour.** For eleven of the twelve events with measured colour the dimming
  is stronger in the blue than in the red. The mean ratio is 1.38 ± 0.04,
  without candidate 10 it is 1.41 ± 0.02. The eleven values scatter by only
  0.08, much less than their formal errors (0.18 to 0.32). With this measured
  scatter the mean lies 10 standard errors below the value for dust.
  Candidate 10 stands out with 0.97.
- **Infrared.** Spots predict that a star also becomes slightly fainter in the
  infrared. For the twelve candidates other than 13 together: around the
  event they are 4.6 ± 1.3 thousandths of a magnitude fainter than otherwise
  at 3.4 micrometres, and 1.1 ± 1.4 at 4.6 micrometres. If the infrared
  brightness of the unsaturated stars is plotted against their Gaia light
  curve, slopes of 0.37 ± 0.11 and 0.41 ± 0.10 result, with sign and size as
  for spots. The cross-check with the Gaia series of another candidate yields
  0.06 ± 0.18 and 0.12 ± 0.18. The indication is therefore less than two
  standard deviations strong per band: an indication, not a proof.
- **Infrared excess.** "Without infrared excess" holds only with
  restrictions: 30 percent of the denominator and four of the 13 candidates
  cannot be tested, and the test sees only large excesses. The paper now says
  "no detected excess".
- **ASAS-SN.** The number in the draft (candidate 3 being 0.8 ± 0.3 percent
  fainter during the event) had no program behind it. Recomputed: the 13
  measurements within three days of the event visits are 1.2 ± 0.3 percent
  fainter than the others. But of 102 windows of equal length at other places
  of the same light curve, seven are at least as faint. The paper now says:
  neither confirmation nor refutation.
- **TESS.** The light curves (on average five sectors, that is about 140 days
  per star) exclude only eclipses with periods below one sector. TESS never
  observed candidate 10.

### 3.8 Long events and the upper limits

The draft stated the range of sensitivity too wide at both ends. The grid of
the injection test jumped from 300 to 1,000 days. I recomputed 500 and 700
days (`code/gutachten_dauer_zwischen.py`, the same stars, depths and colours,
independent random numbers; the existing result files remain untouched).

| Duration | grey, 3 % | grey, 5 % | grey, 10 % | Upper limit for deep events |
| --- | ---: | ---: | ---: | --- |
| 300 days | 73 % | 85 % | 97.5 % | (part of the main statement: below 0.018 %) |
| 500 days | 50 % | 65 % | 79 % | 0.018 to 0.036 % |
| 700 days | 19 % | 24 % | 31 % | 0.046 to 0.093 % |
| 1,000 days | at most 7 % | | | at least ten times weaker |

The draft explained the decline by a shift of the baseline. That was
inaccurate. The true reason (`code/gutachten_dauer_grund.py`, on 3,529 stars):
a long event widens the scatter of the star itself. A grey event of 3 percent
and 700 days raises the median of the scatter from 0.14 to 1.0 percent, so
that the threshold lies above the depth of the event for 76 percent of the
stars. An event of 10 percent raises the scatter above the limit of 2 percent
for 15 percent (500 days) and 66 percent (700 days) of the stars. A long, deep
event in a quiet star therefore moves it into the group of the excluded stars
of Section 3.4.

The abstract now says: events under a month or over two years are mostly
missed.

### 3.9 Activity and ensemble test

- The statement "all 13 in the more active half" remains correct, but I had
  drawn the boundary "one half" after I knew the values. The probability for
  it (1 in 10,000) and the upper limit for the less active half (below
  0.027 percent) are therefore no longer in the paper. Independent of any
  boundary is the mean rank of the 13: 0.72 (ranks 0.51 to 0.92). For 13
  stars drawn at random such a high mean has the probability 7 × 10⁻⁴. By
  quarters of the rank there are 0, 0, 7 and 6 candidates among 5,163, 5,815,
  5,049 and 4,571 stars.
- In the ensemble test the excess rises from the least to the most active
  quarter by a factor of 9 ± 2 (with a straight line as baseline by a factor
  of 6.5 ± 2.1).
- Two numbers that additional plan 2 had announced were missing in the draft
  and are now in the paper: within the stars with rotational modulation the
  excess does not depend measurably on the photometric activity index
  (2.54 ± 0.27 against 2.32 ± 0.23 per 100 stars); the co-variation of two
  stars in the same CCD row is 0.014 ± 0.002.
- The paper now says openly that before the ensemble test was fixed there was
  a trial run of the test itself (300 stars, five confirmed dark runs against
  2.3 expected, no bright one). The direction of the result was therefore
  anticipated.

### 3.10 Further points

- **55 instead of 54 event transits.** The draft selected the transits of an
  event through a time window and missed one. `ereignisbesuche.py` now
  determines them through their membership of the visit: 55 transits, for 34
  of which (62 percent) Gaia's processing rejected at least one individual
  measurement as an outlier. The fixed program of the neighbour control keeps
  its time window; the paper discloses the deviation.
- **Spurious signals.** Gaia provides a table that indicates whether the
  brightness of a star is related to the scan direction. No candidate exceeds
  the thresholds of the documentation. For four candidates (1, 8, 9 and 11)
  one of the indicators lies in the top tenth of the denominator, where 1.3
  would be expected. Compared only with similarly variable stars it is still
  two.
- **Neighbours with DR4.** The cross-check of the first filter step with DR4
  instead of DR3 changes nothing about the 13.
- **Trends.** The trend search cannot find steep trends (it requires at most
  0.5 percent scatter about the line). The paper now names the range for
  which the limit holds.

## 4. What has changed in the paper

- **Title and subtitle** without "quiet"; "pre-specified" now refers only to
  the search rules. Throughout the text the sample is uniformly called "FGK
  main-sequence stars".
- **Abstract** new: the rule was fixed in advance; one filter decision, the
  robustness checks and the upper limits are post hoc. It names the range 1
  to 27, chance, the four robust candidates, the 7 of 18,209, the eleven deep
  cases among the excluded stars, and both ends of the range of sensitivity.
- **New sections:** 4.4 "How robust is the count?" with Table 3 (15 variants)
  and 4.7 "The stars excluded as too variable". Section 4.5 is now called
  "Fraction of stars with a candidate event" and says explicitly that
  0.061 percent is not an occurrence rate.
- **New tables in the appendix:** D.3 (per candidate: scatter, threshold,
  rank, chance probability, bounds on the duration, which variants it
  survives, DR3 entries) and E.3 (the eleven deep cases).
- **Section 4.3** (instrument history) with the numbers from Section 3.5
  above.
- **Conclusions:** seven items with the same caution as the abstract. The
  closing sentence no longer contradicts Section 5.2.
- **Statement on the use of AI** (acknowledgements): it now says what the lab
  notebook documents. Plans, programs, literature review, analysis including
  the individual inspection of the light curves, the internal review and the
  drafts come from the AI system, under the direction of the author. The
  author posed the question, commissioned and approved the plans, decided at
  the points recorded in the lab notebook, and is responsible for the content.
  In addition a sentence on the first person.
- **Data availability:** archive with new address and licences (Section 8).
- **Section 3.1:** an open sentence on the version history (Section 8).
- **Appendix A** now names all eight groups of post hoc decisions, among them
  the computations after the review, and says that "visit", "baseline" and
  "scatter" are fixed not in the wording of the plans but in the search
  program, which has been in the archive unchanged since 10 December.

Provisional passages are marked in the source with a comment "VORLAEUFIG"
(eight places).

## 5. What was cut

The length was not allowed to grow: the relevant limit was that of Astronomy &
Astrophysics, 12 pages of main text and 8 pages of appendix (on the costs see
Section 7, item 12). For the new sections and tables the remaining text was
shortened. None of this concerns the fixed count.

Because every number in the text comes from `paper/numbers.tex`, it can be
stated completely what has been dropped.
`code/gutachten_gestrichene_zahlen.py` compares the two versions and writes to
`ergebnisse/gutachten/`:

- `gestrichene_zahlen.csv`: the 275 numbers of the first draft that are
  missing in the new text, each with its value and the sentence in which it
  stood. 170 stood in the appendices, 105 in the main text.
- `geaenderte_zahlen.csv`: of the 1,050 numbers of the first draft, six have a
  different value, all because of the 55 instead of 54 event transits. The
  other 1,044 are unchanged.

In total the first draft used 674 numbers, the new version 659; 399 are in
both, 260 are new.

What has been dropped, by subject:

- **At the request of the review:** the rates per star-year; the statement
  "below 0.027 percent" for the less active half; two probabilities on the
  early time intervals that were only descriptive.
- **Moved to the appendix:** the figure of the recovery rates with the details
  of the injection test (Appendix C) and the table of the ensemble test
  (Appendix E).
- **Introduction:** the sentence on recurrence and possible companions of
  Tabby's Star with three preprints of 2026, the giant star Gaia17bpp, and a
  half sentence on models of spots and faculae. Five papers are thereby no
  longer cited.
- **Results:** the fractions for subgroups of the candidates (without class
  C; class A with candidate 13); upper limits for brightenings of 5 percent
  and for trends; the number of radial-velocity measurements; the excess of
  the ensemble test by colour and position relative to the main sequence in
  numbers (a sentence without numbers remains).
- **Appendices D and E:** details on TESS (light curves per pipeline, fraction
  of the target star in the flux, deepest points) and on NEOWISE (errors per
  band, individual values); for candidate 13 the correlation with the
  companion and the spot fraction; for the ensemble test the rates in three
  time windows, the dependence on the cadence, the check for steps at the
  refocusings, and the neighbour control by distance; the comparison of the
  two fields of view for the event visits of all 13 candidates; for Tabby's
  Star the colours of the three faintest visits.

All dropped numbers are still produced by `zahlen.py`. The earlier lab
notebook entries that derive them remain valid, as far as Section 7 below does
not say otherwise.

## 6. References

- **14 papers are newly cited**, among them the literature on the long-term
  photometry of Sun-like stars that the review missed (Lockwood et al. 2007,
  Radick et al. 2018, McQuillan et al. 2014), on spot coverage (Berdyugina
  2005), on exocomets (Rappaport et al. 2018, Ansdell et al. 2019), and on the
  properties of the Gaia photometry (Evans et al. 2023, Fabricius et al. 2026,
  Eyer et al. 2023, Rimoldini et al. 2023). I confirmed each one individually
  at Crossref or arXiv and read it before a sentence rests on it.
  `paper/quellenpruefung.md` names for each entry how it was checked.
- **Six proposed papers are deliberately not cited**: three I could not read,
  three are needed by no sentence of the paper.
- **Liu 2026** (arXiv:2612.10405, of 7 December 2026, five days after DR4):
  among 219,000 stars with a hundred years of Harvard photographic plates, the
  paper finds a dimming of the G0 dwarf YZ Cep by 1.1 magnitudes over 17 years
  and is the first to derive an occurrence rate corrected for the recovery
  rate: (1.3 to 1.7) × 10⁻⁵ per star and century for dimmings of 1 to 2.5
  magnitudes and 12 to 20 years. Two sentences of the draft ("no paper derives
  an occurrence rate", "I know of no earlier limit") were thereby out of date
  and have been corrected. Found in a cross-check of the arXiv listing on
  22 December (`literatur/arxiv_suche_2026-12-22.md`); sheet in
  `literatur/boegen/`.
- **Montet et al. 2017** was reported wrongly in the draft ("a few tenths of a
  percent for most Sun-like Kepler stars"). The paper says: about 10 percent
  of 3,845 stars with a rotation period show measurable long-term changes.
  Corrected.
- **Four sentences of the introduction** said more than, or something other
  than, the cited papers and have been corrected against the originals.
- **Searches by other groups in the DR4 light curves:** The paper says in one
  sentence that such searches are under way, without names and addresses. I
  have no verified sources for them; two searches on the web (21 and
  22 December) yielded none. Whether and how they are named is for Chris to
  decide.

Status: 80 entries in `refs.bib`, 74 cited, of which ten are preprints and one
is a paper in press. Before a submission the preprints must be checked again
and the literature search repeated. The field changes weekly.

## 7. Corrections to earlier entries

These statements from the entries of 19 December no longer hold in that form:

1. **"Occurrence rate 0.061 percent".** The number is correct, but it is the
   fraction of the stars that satisfy rule and filters, not a robust
   occurrence rate (Section 3.2).
2. **"Quiet Sun-like stars".** The candidates belong to the most variable
   third (Section 3.1).
3. **"Twice as frequent" before the decontaminations.** That held for a
   narrower selection of 36,135 stars (78 against 39 per 10,000). With the
   definitions of the paper it is 1.6 times (Section 3.5).
4. **"Nearly duplicate entries".** They are documented double detections, and
   they make up 10.4 percent of the entries (Section 3.2).
5. **54 event transits, 63 percent of them with an outlier flag.** Correct
   are 55 and 62 percent (Section 3.10).
6. **ASAS-SN for candidate 3: "0.8 ± 0.3 percent fainter".** Recomputed
   1.2 ± 0.3 percent, but without evidential value (Section 3.7).
7. **Candidate 13: "instrumental effect excluded".** The justification was
   too short and the certainty stated too high (Section 3.6).
8. **Several episodes for candidates 3, 6 and 7.** Only 3 and 6 have a second
   sequence of faint visits.
9. **The decline of the recovery rate for long events** comes from the widened
   scatter, not from a shifted baseline (Section 3.8).
10. **The eclipsing binary** Gaia DR4 6162611426413334400, found with TESS on
    19 December, is the known Algol variable V1177 Cen (HD 116447, period
    5.7945 days). The cross-match with the literature foreseen in the plan
    would have removed it already in the second filter step.
11. **Identifiers in the archive.** All entries of the archive have had new
    identifiers since 22 December (Section 8).
12. **Costs at Astronomy & Astrophysics.** The entry of 19 December names 12
    pages of main text and 8 pages of appendix as free of charge. Since
    22 December this is no longer certain: according to information from the
    editorial office to Chris, page charges are to apply to this paper even
    within this limit. According to the published rule of the journal, as it
    was read for the dissemination plan on 19 and 22 December, no charges
    apply within the limit if the first affiliation of the first author is in
    a sponsoring country, and Germany is one. The contradiction has not yet
    been resolved. Whether the paper appears in this journal is therefore
    open. The draft keeps to the page limit.

## 8. The archive: public, renamed, version history re-created

On 22 December Chris ordered the GitHub archive to be tidied up and made
public. The tidying ran separately from the work on the paper, with Claude
Opus 5.6. What concerns the paper:

- **Address:** Chris has renamed the archive. It is now at
  https://github.com/wintermute422/gaia-dr4-fgk-dimming-search and, according
  to GitHub, has been public since 11:51 CET. The old address redirects.
- **Licences** (Chris, 11:49 CET): MIT for the programs, CC BY 4.0 for texts,
  figures and own tables.
- **Version history:** Two versions of the front page (README) of 10 December
  described the project in words that Chris did not want. At his request these
  two versions were changed in the version history. As a result all entries
  have new identifiers.

I checked the new history against my copy of the old one: 14 entries up to
19 December, each with the same time stamps and the same message. In content,
only the file `README.md` differs, in two entries. All other files, among
them plans, programs and lab notebook, are the same in every entry.

| Entry | identifier since 22 December |
| --- | --- |
| first state, 10 December | f6666ef |
| main runs, 19 December | 4c3d624 |
| individual inspection of the 13 candidates, 19 December | 9496a6c |
| first draft of the paper, 19 December | 22221a3 |

**Consequence for the paper.** The paper bases the statement that the rules
were fixed before the runs on dated plans. They were never deposited with a
third party. The version history since 10 December had so far been evidence
for this; but the archive was private until 22 December, and its public
history was re-created on that day. A reader therefore cannot check the time
stamps independently. Section 3.1 of the paper now says this openly: the files
have been under version control since 10 December, in an archive that was
private until 22 December; on that day the history was re-created after the
description of the project in two early versions of an overview file had been
reworded, with otherwise unchanged content and unchanged time stamps; the
dating of the plans thus rests on the records of the project alone.

The sentence is marked as provisional. The wording is for Chris to decide.

## 9. What Chris has to decide or check

The review puts ten questions to the author. Decided are the title
(21 December), the self-description in the archive and the public archive
(22 December). For the others the paper provisionally contains what the
reviewer recommends. Item 8 does not come from the review. Item 9 was
considered settled with the shortening to 12 and 8 pages and has been open
again since the information from the editorial office.

1. **Reading of "known variable".** Provisionally (a) remains the main number
   (13 of 21,187), and (d) is reported alongside everywhere (7 of 18,209).
2. **Statement on the use of AI.** The wording must come from Chris. This
   includes that he looks through the 13 individual sheets in
   `ergebnisse/einzelansicht/` himself and records it here.
3. **The 783 excluded stars:** provisionally as a description, not as a result
   of its own.
4. **Permanent place for the data:** a snapshot with a DOI (for example
   Zenodo), tables for the data centre CDS, and whether review and answer go
   into the public archive.
5. **Searches by other groups:** whether and how they are named.
6. **The quotation before the introduction:** whether it stays. Its wording is
   still checked only against two internet sources, not against the book.
7. **Address** in the head of the paper. The editorial office of A&A requires
   at least city and country in the affiliation; the draft so far gives only
   the country.
8. **The new sentence on the version history** in Section 3.1.
9. **Journal and costs** (Section 7, item 12). If the journal changes, the
   template and the page limit of the paper change.

In addition: Chris should read the whole paper himself.

## 10. Where things are

- `paper/`: revised draft (`main.tex`, `main.pdf`), numbers, tables, figures,
  reference check; `paper/README.md` describes the build.
- `code/gutachten_*.py`, `code/ereignisbesuche.py`: the new programs.
- `ergebnisse/gutachten/`: logs and tables for them, the sheet of the eleven
  deep cases (`unruhige_elf.pdf`), the transcripts of the queries at the VSX
  and of the list of known issues of DR4, the comparison of the numbers of the
  two versions.
- `ergebnisse/einzelansicht/dr3_vergleich.pdf`: DR3 against DR4 for the six
  candidates with DR3 light curves.
- `literatur/arxiv_suche_2026-12-22.md` and a new sheet on Liu 2026.
- Only in the project folder, not in the archive: `gutachten/` (review,
  recomputations of the reviewer, my answer), the version before the review
  (`paper/*_vor_gutachten*`; in the archive this is entry 22221a3), and the
  working files of the revision (`paper/umbau/`).

## Open

- The nine items from Section 9 and Chris' reading of the whole text.
- The re-check of the revision by the reviewer, finding by finding.
- Cross-match with SIMBAD and VizieR as soon as the data centre can be
  reached.
- Passing known objects with months-long dimming through the fixed chain; so
  far only Tabby's Star has gone through it.
- For the 13 candidates: epoch spectra and epoch astrometry of DR4, archives
  of other surveys (KELT, SuperWASP, ZTF), follow-up observation.
- Before a submission: check the preprints again, repeat the literature
  search, check the statements about the archive against its final state,
  review by a specialist reader.

## Addendum of 22 December 2026, 23:10 CET

Three statements of this entry have been corrected since an external review
was checked:

1. The upper limits were rounded inwards. Rounded outwards, the main limit is
   0.019%, not 0.018%; the range for 500 days is 0.018 to 0.037%, for 700 days
   0.047 to 0.093%.
2. "An opaque occulter is excluded at 4.6 micrometres with 4.9 standard
   errors" is too strong: 78% of the weight lies on one visit; without it,
   2.1 to 3.3 standard errors remain.
3. The statement "all 13 in the more active half" remains correct, but says
   nothing beyond the scatter: stars of the same scatter are just as active.

The entry `2026-12-22_fremdes_gutachten_und_vierte_nachpruefung.md`
takes precedence.
