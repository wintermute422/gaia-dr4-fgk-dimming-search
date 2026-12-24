> English translation of [`../2026-12-24_nachbarn_ausserhalb_der_stichprobe.md`](../2026-12-24_nachbarn_ausserhalb_der_stichprobe.md). The German version is the original.

# Neighbour control with stars outside the sample

*Note of 24 December 2026, 10:53 CET: this entry describes the state of the
morning. The build that holds is the one of 10:39 CET (36 pages in both
layouts); it has been in `paper/` since 10:53; see the addendum and the
supplement at the end.*

24 December 2026, 09:10 CET. New build of the paper from 08:59 CET (35 pages in
the A&A layout, 36 pages as the version for arXiv). For now it lies in
`paper/bau_2026-12-24/`, because the reviewer has not read it yet.
`paper/main.pdf` and `paper/main_arxiv.pdf` are still the reviewed build of 23
December, 18:36 CET; that is the one Chris was given to read. No count and no
limit of the paper has changed. Rules, thresholds and programs of the frozen
analysis are unchanged. Every computation this entry mentions is post hoc and
labelled as such in the paper (Section 4, paragraph "Controls"; Appendix E;
Appendix A, item 13).

## Summary

- The data server of the Gaia archive has been answering again since the
  morning. I have caught up on what had been open since yesterday.
- For five of the 13 candidates (2, 3, 4, 6, 7) the frozen neighbour control
  was "untestable". With six comparison stars each from outside the sample, the
  verdict is now "alone" in all five cases: in the transits of the events the
  comparison stars deviate towards fainter by -1.4 to +1.6 errors. A common
  dimming of half the strength of the event would have given 34 to 59 errors.
- The plan for this was fixed before I had retrieved a light curve of any
  comparison star, and had been in the public archive since 23 December.
- For these five events this excludes a disturbance that affects all stars of a
  transit alike. Nothing more: this control does not see errors that depend on
  the brightness or on the individual star. No dimming is thereby confirmed as
  real.
- The small common part (about a twentieth of the depth) that the comparison
  stars of the eight testable candidates hint at is not reproduced by the new
  stars (P = 0.44). The hint remains weak and unconfirmed.
- I retrieved all files of the spectrograph myself (28 for the candidates, 50
  for the neighbour stars) and queried SIMBAD myself. Everything agrees with
  what the reviewer had retrieved.
- An error of my own: at first my program rejected every answer of the archive.
  Found and fixed before any light curve had been stored (Section 3).

## 1. What this is about

Gaia scans the sky in strips. Two stars less than 0.7 degrees apart on the sky
often cross the same detectors within a minute. If a star is measured too faint
in such a transit because something was wrong on the satellite (attitude,
transmission, background), its neighbours in the same transit should be too
faint as well. This is what the neighbour control of supplement 2 tests: an
event is called "shared" if the neighbours deviate on average in the same
direction by at least three times their error and by at least half the strength
of the event, otherwise "alone".

The frozen control takes only sample stars as neighbours. For eight candidates
the verdict is "alone". For five (2, 3, 4, 6, 7) no sample star was measured in
the transits of the event, and the verdict was "untestable". Gaia DR4, however,
contains the epoch photometry of all sources. Other stars can therefore take
that role.

## 2. What was fixed before the retrieval

The plan is in `ergebnisse/nachbarn_nicht_pruefbare_plan.md`. I wrote it on 23
December at 14:05 CET and added to it at 15:35 and 15:37, each time before a
light curve of any comparison star had been retrieved (the data server did not
deliver yesterday). Since 23 December, 18:44 CET it has been in the public
archive together with the program (commit caf66d6). I retrieved the 41 light
curves on 24 December between 08:12 and 08:38 CET, without a login.

- Comparison stars: for each candidate the eight nearest DR4 sources with G <
  13, separation 10 arcseconds to 0.7 degrees, not in the sample. The six
  nearest with at least ten valid measurements are used. G < 13 because Gaia
  records stars this bright with the same window as the candidates; the
  cleaning rule therefore applies unchanged.
- Test: the frozen function `nachbarn.pruefe_ereignis`, unchanged.
- New: "alone" counts as informative only if a common dimming of half the
  strength would have reached three times the error.
- Counter-check (a): the same computation must reproduce the verdicts and
  numbers of the frozen run for all 13 candidates.
- Counter-check (b): the same test on every visit outside the event, as if it
  were an event of the same strength.
- Item 6: the common part counts as reproduced if the sum of the deviations of
  the new comparison stars, in units of their scatter, has a chance probability
  below 0.05 (whole visits drawn, 100,000 draws).
- Separately: the companion of candidate 6, with its own most frequent value of
  two flags of the cleaning rule.

All results of the paper were known at that time, including those for the
comparison stars of the eight testable candidates. This control is therefore
pre-specified only with respect to its own data.

## 3. An error of my own, found and fixed

My program checks every answer of the archive before storing it. The check
required the answer to begin with "source_id". The table of the archive,
however, begins with the column "solution_id". The program therefore rejected
every answer; this showed at 08:10 CET in two rejected attempts for the
companion of candidate 6. I looked at the answer by hand (a valid table with 96
transits) and corrected the check: a table with the columns source_id and
g_obs_time and at least one row is accepted.

Until the correction no light curve of any comparison star had been stored or
looked at. Nothing changed in the plan, the selection or the test. This can be
verified: the version of the program in the archive of 23 December is
byte-identical with my backup from before the correction, and the comparison
with the version that computed the result shows exactly this one change.

## 4. Result

Counter-check (a): 13 of 13 verdicts of the frozen run reproduced, with number,
mean and sigma. The 30 comparison stars used lie 15 to 633 arcseconds from
their candidate and have G = 9.35 to 12.93 (the five candidates: 8.6 to 11.2).
In the 14 transits of the five events they provide 72 measurements, 42 of them
in the same CCD row and the same telescope as the candidate.

| Candidate | Strength | Transits | Measurements (same row) | Mean fainter | without variables | Sigma | expected | False alarm |
|---|---|---|---|---|---|---|---|---|
| 2 | 2.5 % | 3 | 18 (5) | +0.03 % | +0.03 % | +0.9 | 59 | 0 of 51 |
| 3 | 2.6 % | 3 | 16 (8) | +0.02 % | +0.02 % | +1.6 | 52 | 0 of 38 |
| 4 | 2.6 % | 2 | 11 (9) | -0.72 % | 0.00 % | -1.4 | 44 | 0 of 33 |
| 6 | 3.1 % | 2 | 11 (7) | -0.30 % | +0.02 % | +0.4 | 34 | 1 of 52 |
| 7 | 3.1 % | 4 | 16 (13) | +0.67 % | -0.06 % | -0.8 | 51 | 0 of 30 |

How to read it: "Mean fainter" is the mean deviation of the comparison stars in
the transits of the event, positive meaning fainter than usual. "Sigma" is the
same deviation in units of its error; at least 3 would be needed for "shared".
"Expected" is the sigma that a common dimming of half the strength of the event
would have given. "False alarm" is counter-check (b).

All five events are thus "alone", and the verdict is informative in each case.
Counter-check (b) gives "shared" for 1 of 204 visits.

## 5. Three variable comparison stars (added after the result)

Three of the 30 comparison stars are themselves variable, with a usual scatter
of 5.0, 6.5 and 9.0 %. One each belongs to candidates 4, 6 and 7. The test
weights every measurement with the scatter of its star and hardly depends on
them. The plain mean in per cent, however, is determined for these three
candidates by the one variable star (column "Mean fainter").

The program therefore now also outputs the same quantities without comparison
stars whose scatter exceeds 2 %. That is the limit the search sets for its own
stars. Without them the comparison stars of each candidate deviate on average
by at most 0.06 % from their normal value (column "without variables"), while
the candidates are 2.5 to 3.1 % fainter. I wrote this addition after the
result. It is not part of the plan and changes no verdict; the tables per
candidate and per star are byte-identical with those before the addition.

## 6. The companion of candidate 6

Candidate 6 has a wide companion (G = 15.1, separation 21 arcseconds). It was
measured in only one of the two transits of the event and was then 1.5 %
brighter than usual (2.5 times its scatter). A common dimming of half the
strength would have given only 2.6 times the error, less than the 3 required.
The verdict is therefore "alone, not informative": nothing is learned, as the
plan provides for this case.

## 7. The common part: not reproduced

Appendix E of the paper reports a weak hint for the eight testable candidates:
their comparison stars are on average 0.18 % too faint in the transits of the
events (chance probability 0.04 if whole visits are drawn). If that were a
disturbance of the whole transit, the new comparison stars would have to be too
faint as well.

- Five candidates, new comparison stars (72 measurements in 10 visits):
  statistic +0.47, P = 0.44 (single measurements drawn: 0.39); mean +0.01 ±
  0.27 %.
- Without the three variable stars (65 measurements): statistic +0.52, P =
  0.45; mean +0.005 ± 0.036 %. A part of 0.18 % would have stood out here at
  about five errors.
- Comparison stars brighter than G = 12: statistic -0.72 (P = 0.66); fainter:
  +1.54 (P = 0.13).
- All 13 candidates together (99 measurements): statistic +2.43, P = 0.12; mean
  +0.05 ± 0.21 %; too faint for 10 of 13.

By the criterion fixed in advance the common part is therefore not reproduced.
The limitation was also in the plan beforehand: the new comparison stars are
mostly fainter than the candidates. If the reproduction fails, that does not
exclude a common part among stars of equal brightness. The paper therefore
says: the hint from the eight candidates remains weak and is not confirmed.

## 8. What the control does not show

- It sees only disturbances that affect several stars of a transit together. It
  does not see errors that depend on the brightness or on the individual star.
- The comparison stars are fainter than their candidate in 23 of 30 cases, by
  1.4 mag in the median. 14 of them are fainter than G = 12. For stars brighter
  than about G = 12 Gaia shortens the exposure (so-called gates), and each
  exposure setting is calibrated like an instrument of its own; all candidates
  are that bright. I read the source for this (Gaia Collaboration 2016, the
  paper on the mission) at the relevant passage today.
- The count of the 13 candidates does not change, and no dimming is thereby
  confirmed as a process on the star. Only one of several instrumental
  explanations is excluded, and only for a disturbance of at least half the
  strength.

## 9. Retrievals repeated by myself

- Spectrograph, candidates: all 28 files (spectra and per-transit values for
  the 13 candidates and the companion of candidate 13), 442 spectra. Every
  table has the same content as the copy of the reviewer (comparison of the
  checksums per table). Yesterday the server had answered only 17 of the 28
  requests.
- Spectrograph, neighbour stars from yesterday's counter-check: all 50 files of
  the 25 stars, 851 spectra, retrieved between 08:14 and 08:51 CET. Every table
  is identical in content with the copy of the reviewer. The list of the 25
  stars is still that of the reviewer.
- SIMBAD: a mirror answers again (South Africa; latest change of the database
  there: 22 April 2026). My program `katalogabgleich.py` made its queries
  itself. The tables of the candidates, of the companions and of the other
  evaluations are byte-identical with those from the saved answers of the
  reviewer. In the table of numbers only the statement of provenance changes,
  and two cone searches that were missing in the saved answers and do not occur
  in the paper.

The programs for the spectra still read the copies of the reviewer; my
retrieval serves the comparison. The paper says so (Appendix D).

## 10. What changed in the paper

- Section 4, paragraph "Controls": one sentence on the new control; both
  controls are blind to errors of the individual star.
- Table of the candidates: the column of the neighbour control stays as frozen;
  the footnote gives the result of the new control.
- Appendix E: new paragraph "Comparison stars outside the sample" with Table
  E.1; the sentence on the common part now says that it is not reproduced.
- Appendix A: new item 13 (plan, time, the corrected error, the addition after
  the result); items 11 and 12 mention the repeated retrievals.
- Appendix D: all files of the spectrograph have been retrieved by this project
  and are identical in content.
- Appendix F: the control and the retrievals of 24 December were added after
  the fourteen rounds of the reviewer and have not yet been re-checked. The
  appendix says so.

Check of the numbers: 2,533 macros, all assertions satisfied, among them the
new ones for this section. The abstract is unchanged (298 words). Both versions
contain the same 2,306 decimal numbers, 18 tables and 8 figures.

## 11. Files

- `code/nachbarn_nicht_pruefbare.py` (corrected and extended),
  `ergebnisse/nachbarn_nicht_pruefbare_plan.md` (addendum of 24 December),
  `ergebnisse/nachbarn_nicht_pruefbare.csv`, `_sterne.csv`, `_zahlen.csv`,
  `.log`.
- `code/rvs_abruf_nachbarn_holen.sh`, `code/rvs_abruf_nachbarn_vergleich.py`,
  `ergebnisse/rvs_abruf_vergleich_nachbarn.csv` and `.log`;
  `ergebnisse/rvs_abruf_vergleich.csv` and `.log` (now 28 of 28).
- `ergebnisse/katalogabgleich_zahlen.csv` and `katalogabgleich.log` (provenance
  of the SIMBAD answers: own query).
- Until the re-check the new and changed result files lie with the build in
  `paper/bau_2026-12-24/`.
- Not in the archive: the light curves of the comparison stars
  (`daten/messreihen/nachbarn_nicht_pruefbare/`), the files of the spectrograph
  (`daten/messreihen/rvs_epochen/`) and the answers of the catalogues
  (`daten/katalogabgleich/`).

## 12. Open

- The reviewer has not read this build yet. Only after that does it replace the
  build of 23 December in `paper/` and go into the archive.
- Chris is reading the build of 23 December. The new build has one page more;
  what is added in content is what this entry describes.
- Unchanged and open: the items from the entry of 23 December (among them the
  decisions of Chris on the AI statement, the journal and the quotation, their
  own sentence in Appendix F, the endorsement for arXiv).

## Addendum of 24 December 2026, 10:29 CET: fifteenth round of the reviewer

The reviewer read the build of 08:59 CET in the morning and repeated the
control from the selection of the stars onwards: a query of the surroundings of
its own, all 41 light curves retrieved by itself (byte-identical with mine), a
program of its own with its own cleaning. It obtains every number of the table
and of the paragraph; no number is wrong. Its report is in
`gutachten/2026-12-22_nachpruefung.md`, Section 24. It names thirteen remaining
points (AD-1 to AD-13), three of them necessary. All of them are correct. I
checked each one, recomputed with my program wherever numbers are concerned,
and worked them in (build of 10:25 CET, again in `paper/bau_2026-12-24/`; in
the A&A format now 36 pages, the version for arXiv still 36 pages). My answer
is in `gutachten/antwort_auf_gutachten.md`, Section 25.

### Correction to Section 3 of this entry

It says there: "Until the correction, no light curve of a comparison star had
been stored or looked at." The words "looked at" contradict the sentence
before. Correct is: no light curve had been stored in the data folder, and none
had been evaluated. To find the error, I retrieved the answer of the archive
for the companion of candidate 6 by hand at 08:10 CET, into a test folder of
its own, and looked at it. What was certainly displayed are the header line
with the column names and the number of rows (96 transits). Whether first rows
with times and fluxes were also in the excerpt, I can no longer establish. The
first rows of the file are from day 1702 onwards; the event of candidate 6 is
at days 2533 and 2546. I computed, averaged or plotted nothing from this
answer.

While the retrieval ran (around 08:30 CET), I also checked on the first stored
files that reading and cleaning work, and looked only at counts (transits,
valid measurements). After that I changed nothing in the program until the
result. This is how it now stands in the paper (Appendix A, item 13) and in the
addendum of the plan of 10:26 CET.

### What else has changed

- "Strength" and "depth". The test requires of the comparison stars at least
  half the "strength" of the event. The pre-specified program takes the deepest
  visit for this (in the paper the depth, delta_max), not the mean over the
  visits (in the paper the strength). The paper spoke of half the strength by
  mistake; now it says half the depth everywhere. Computed after the fact (post
  hoc): with the mean strength instead of the deepest visit no label changes,
  neither for the eight testable candidates nor for the five new ones (expected
  sigma 34 to 55).
- The "error" of the test is nominal. In the 204 visits outside the events the
  statistic of the test has a robust spread of 1.5 instead of 1 and exceeds 3
  in absolute value in 18 visits (eleven above, seven below; largest values
  +9.9 and -11.1). The deviations of the stars of one transit are therefore not
  independent or not normally distributed. "Shared" nevertheless comes out only
  once there, because otherwise the second condition is missing: a mean of at
  least half the depth. For the labels this has no consequence. The values of
  the events (-1.4 to +1.6) lie in the middle of this distribution, and those
  expected for a common dimming (34 to 59) are at least three times as large as
  the largest observed absolute value.
- In percent, without the three variable comparison stars: the mean of the
  quiet comparison stars lies between 0.12 % brighter and 0.10 % fainter than
  usual in the ten visits of the five events. In the 204 other visits it has a
  robust spread of 0.07 %; 19 visits exceed 0.2 % in absolute value, four
  exceed 0.5 %, the largest is at 0.67 %. At the comparison stars the events
  are therefore ordinary visits.
- Two variants of the test, after the fact (post hoc) and after the result.
  Only measurements from the same CCD row and the same telescope as the
  candidate (42 measurements): all five "alone" and informative (sigma -1.1 to
  +2.2, expected 20 to 51). Only comparison stars brighter than G = 12, which
  like the candidates are observed with shortened exposure (16 stars, 41
  measurements): all five "alone" and informative (sigma -3.7 to +1.0, expected
  9 to 57). The value -3.7 belongs to candidate 7 and points in the opposite
  direction (brighter). The thinnest case is candidate 6: three measurements,
  expected 8.9, and all its comparison stars are at least 2.8 mag fainter than
  it.
- Random error. Each of the drawn probabilities rests on 100,000 draws and has
  a random error of up to 0.002. The last digit given can therefore differ by
  one in another run (the reviewer obtains 0.40, 0.46, 0.67 and 0.13 from 20
  runs instead of 0.39, 0.45, 0.66 and 0.12). This is now in the paper.
- Said more exactly. The companion of candidate 6 was recorded in both transits
  of the event; in the first the measurement has only seven detectors and fails
  the cleaning rule, it lies 0.35 % below its median. The 1.4 mag are the
  median of the difference of all 30 comparison stars (among the 23 fainter
  ones 1.7 mag). Of the four transits of the event of candidate 7, two are the
  two entries of the same transit (day 3062.30). Three comparison stars near G
  = 13 have the window of bright stars in only 63 to 92 % of their transits;
  the cleaning rule rejects the other transits.
- Source. That each exposure step (gate) is a configuration of its own in the
  photometric calibration as well is stated in Riello et al. 2021
  (arXiv:2012.01916, Section 4). I read it there and cited the paper at this
  place.
- Appendix F now names fifteen rounds from 22 to 24 December and says what the
  fifteenth did.

None of this changes the result: the five labels are "alone", no dimming is
confirmed as real by this, and the count of 13 candidates stays. The second to
fourth points were suggested by the reviewer; I computed them with my program
(`code/nachbarn_nicht_pruefbare.py`, supplement 2, marked in the header and in
every output as made after the result). The planned tables of the program are
byte-identical with those of the build of 08:59 CET.

## Supplement of 24 December 2026, 10:53 CET: confirmation and three corrections of my own

The reviewer confirmed the build of 10:25 at 10:37 CET. They compared the
sources with their backup of the build of 08:59 (14 changed blocks, all of them
belonging to the 13 points) and recomputed the 21 new numbers. No point was
left.

After that I read the changed sentences once more as they stand in the PDF,
that is, with the numbers filled in. I found three inexact wordings in
Appendix E. All three are mine. The reviewer had not noticed them when
confirming the build; their report says so as well (Section 24.15).

1. I had written that in the 18 visits in which the statistic exceeds 3 in
   absolute value, the second condition prevents the label "shared". That holds
   for ten of them only. 11 of the 18 lie towards fainter, 7 towards brighter.
   In the 7 the first condition already fails, and one of the 11 is the one
   case "shared" of counter-check (b). The sentence now names 11 and ten.
2. About the expected values the text said "at least three times larger than
   the largest value". What is meant is three times the largest absolute value:
   33.9 against 11.13, which is a factor of 3.05. The sentence now says so.
3. The sentence on the random error of the probabilities (100,000 draws, error
   up to 0.002) referred to "the following paragraphs". Further down in the
   appendix, however, there are probabilities from other random procedures. It
   now refers to the paragraph itself and to the new control only.

This changes nothing in the result, and no earlier number is different. Rebuilt
at 10:39 CET: both versions still have 36 pages, two new entries in
`numbers.tex` (now 2,556), 609 assert statements in `zahlen.py`.

The reviewer compared these three places at 10:51 CET and recomputed them with
their own program: 11 above +3, 7 below -3, and exactly one of the 11 satisfies
the second condition. They confirmed the build, again with no point left. At
10:53 CET I moved the build to `paper/` and the result files to `ergebnisse/`.
The staging folder `paper/bau_2026-12-24/` no longer exists. The plan of the
control has an addendum of 10:52 on point 1.

What I take from this: I read changed sentences with the numbers filled in
before I hand a build over for checking, not afterwards. The small program for
this is now in `paper/umbau/satzdiff.py`.
