> English translation of [`../2026-12-23_spektren_aus_den_ereignissen.md`](../2026-12-23_spektren_aus_den_ereignissen.md). The German version is the original.

# Twelfth round: Gaia's spectra from the events

23 December 2026, 17:30 CET. New build of the paper from 17:12 CET
(`paper/main.pdf` in the A&A layout and `paper/main_arxiv.pdf` as the version
for arXiv, 34 pages each). No count and no limit of the paper has changed. The
rules, thresholds and programs of the frozen analysis are unchanged. Every
calculation named in this entry was made after the fact (post hoc) and is
labelled as such in the paper (Sect. 4.3 and Appendix A, last item).

## Summary

- The data server of the Gaia archive answered again. The reviewer retrieved
  the spectra that Gaia's own spectrograph took during the dimming events and
  analysed them according to a plan filed beforehand. I recomputed everything
  with programs of my own and confirmed it.
- Finding: in the 11 usable spectra from the events of eight candidates, the
  cores of three calcium lines are filled in, on average by 6.8 ± 0.5% of the
  flux in the line core. None of 200,000 random selections of other spectra of
  the same stars reaches this.
- Filled-in calcium cores mean enhanced emission of the chromosphere, that is,
  enhanced magnetic activity. This supports the reading that these stars
  dimmed because of spots. A body or a dust cloud in front of the star would
  not change the spectrum in this way.
- Four controls speak against an effect produced by the instrument.
- The limits are clear. The finding holds for the group. Taken singly it is
  robust for two candidates only (8 and 13), for candidate 3 it may come from
  the instrument, and five candidates have no usable spectrum. What is covered
  is "supported", not "explained" or "proven".
- I found and removed a bias in my own control (Section 5). It changes nothing
  for the group, but it does change the statement for single candidates.
- Nothing has been uploaded or submitted.

## 1. What this is about

Gaia does not only measure brightness. The Radial Velocity Spectrometer (RVS)
records, for bright stars, a spectrum between 846 and 870 nm at every transit.
This range contains three strong absorption lines of singly ionised calcium
(the Ca II triplet at 850.0, 854.4 and 866.5 nm). DR4 publishes these spectra
per transit for the first time.

The lines are a well-known measure of magnetic activity. Above the visible
surface of a star lies the chromosphere. If the star is magnetically active,
the chromosphere emits in the centres of these lines, and the line cores
become less deep ("filled in"). The same activity produces dark spots. For
young, active stars the two go together: more spots make the star fainter,
and at the same time the emission of the chromosphere rises.

This gives a test. If a star dims because spots cover it, its calcium cores
should be filled in during the dimming. If a body or a dust cloud moves in
front of it, less light arrives, but the spectrum normalised to the continuum
stays the same. The eleventh round had made clear that such spectra from the
events exist. Nobody had looked at them.

## 2. What the reviewer found

Report: `gutachten/2026-12-22_nachpruefung.md`, Section 21 (as of 23 December,
16:47 CET). The reviewer knew the events, their depths and the number of RVS
exposures in them. The reviewer filed the plan in steps
(`gutachten/nachpruefung/z4_plan_grvs.md`), each step before the values
concerned had been compared between the events and the other transits: first
the test with the flux G_RVS, then, knowing its outcome, the template, the
measure K, the error estimate, the random selections and the decision rule.

The measure: K is the ratio of spectrum to template in the line cores (within
0.05 nm of the three line centres), minus the same ratio at a distance of 0.25
to 1.0 nm. K is thus a fraction of the flux of the template in the core. The
template is the median of the spectra of the same star outside the event.
Only spectra with a valid G_RVS are counted. The others all carry the note
"deblended or reblended transit", which means that the light of a second star
had to be removed.

The controls (other lines, shape, neighbouring stars) and the check for a
trend with time were laid down by the reviewer after the result for K was
known. The selection of the neighbouring stars was fixed before their spectra
had been retrieved.

## 3. My own recomputation

Three programs, written without the code of the reviewer:
`code/rvs_spektren_ereignisse.py` (candidates), `code/rvs_spektren_nachbarn.py`
(neighbouring stars) and `code/rvs_spektren_zeitgang.py` (course with time).
The events come from `ergebnisse/kandidaten_verdunkelungen.csv`, not from the
reviewer's reconstruction.

During the events the RVS recorded 19 spectra of ten candidates. 11 of them
have a valid G_RVS; they belong to eight candidates (1, 2, 3, 5, 7, 8, 12,
13). The other eight are flagged as blended.

| Quantity | Value |
|---|---|
| Filling K, weighted mean of the eight candidates | 6.8 ± 0.5% of the core flux |
| the same in units of the continuum | 3.6 ± 0.3% |
| excess equivalent width | 12.2 ± 1.5 pm |
| random selections that reach the mean | 0 of 200,000 (largest 3.9%) |
| without candidate 13 | 5.7 ± 0.6% |
| with ordinary instead of robust scatter | 6.3 ± 0.7% |
| per line (850.0, 854.4, 866.5 nm) | 5.4 ± 0.8%, 8.6 ± 1.0%, 7.2 ± 0.8% |

Per candidate (excess with robust error, in brackets the distance from zero
in ordinary standard errors):

| Candidate | Excess K | Distance |
|---|---|---|
| 1 | 2.9 ± 1.3% | 2.0 |
| 2 | 8.1 ± 3.0% | 2.6 |
| 3 | 6.4 ± 4.0% | 1.8 |
| 5 | 8.3 ± 2.8% | 2.9 |
| 7 | 5.3 ± 2.7% | 2.0 |
| 8 | 7.8 ± 2.0% | 3.8 |
| 12 | 6.3 ± 0.9% | 3.6 |
| 13 | 8.3 ± 0.7% | 5.6 |

All eight are positive. The values of K agree with those of the reviewer to
four digits for every candidate; `paper/zahlen.py` checks this at every build.

The same stars show the same behaviour outside the events. Over their 286
other transits with valid values, K rises when the star is fainter in G. The
slope is negative for 12 of 13 stars and also in four variants of a common fit
(−1.4 to −2.3, depending on the weighting). Only the sign is therefore firm.
The excess in the events is 1.0 to 1.7 times what this relation gives for
their depth, with an uncertainty of about 0.3. The events thus lie on the
continuation of the relation or slightly above it. An occulting body would lie
at K = 0.

The RVS also yields a flux per transit, G_RVS, measured with a different
instrument and calibrated separately. In the ten event visits with valid
values it is lower by 0.70 ± 0.11 of the depth in G (without candidate 13:
0.79 ± 0.13). An error in the G photometry alone would give zero. Spots (200
to 1000 K cooler) give 0.76 to 0.85, dust with interstellar reddening 0.76, an
opaque body 1. This ratio therefore does not separate spots from dust; the
opaque body lies 2.6 standard errors away.

## 4. Four controls against an instrumental effect

All four were laid down after the result was known.

1. **Other lines.** Stray light or a background that is not fully subtracted
   makes all lines shallower, not only the calcium cores, and weighs more when
   a star is fainter. The depth of the other lines differs between the event
   spectra and the others by +0.030 ± 0.013. Stray light of the size required
   would give −0.09, a broadened image −0.26. Without candidate 5, whose
   spectra are the most precise: +0.026 ± 0.015 against −0.08.
2. **Radial velocity.** The velocities of the event transits differ from the
   median of their star by at most 1.2 km/s (mean −0.03). A shift in wavelength
   therefore does not mimic the filling.
3. **Shape.** In the mean difference spectrum the excess is confined to the
   line centres: peak 4.5% of the continuum, less than 0.1 nm wide. Stray light
   of the size required would give an excess about 0.25 nm wide, as broad as
   the lines themselves.
4. **Neighbouring stars in the same transits.** For each event transit the
   reviewer chose up to three bright stars (G < 11) that Gaia recorded within
   three minutes and 0.7 degrees of the candidate. 26 spectra of 24 stars could
   be evaluated. Their K lies on average +0.24 ± 0.20 of its scatter above the
   median of the star, +2.1 at most. This meets the rule that the reviewer had
   set for "unremarkable". Their weighted mean, +0.9% of the core flux, is
   about an eighth of the excess of the candidates, and 5% of the random
   selections reach it. A small shift common to a transit is therefore not
   excluded. With the mean of its neighbours subtracted from each candidate,
   6.0 ± 0.7% remains, positive for all eight.

In addition the check for a trend with mission time, because two events (of
candidates 2 and 13) fall into the early period: outside the events the cores
are, if anything, less filled before mid-2015 (−0.8 ± 0.4%), in the months of
the three early event spectra the other stars lie at −0.9 ± 0.4% (41
transits), and the common trend with time is −0.01 ± 0.07% per year.

My numbers for the neighbours and for the course with time agree with those
of the reviewer. For the neighbours I checked the selection list against the
per-transit values (all 27 selected exposures valid, at most 0.56 degrees and
36 s from the candidate). One exposure belongs to a star with only five
comparison spectra, fewer than any candidate has, and is left out. With it the
mean would be +0.09 ± 0.19 and the smallest value −3.9.

## 5. An error of my own, found and removed

My first version of control 1 compared each spectrum with the template made
from all comparison spectra of the star. With it, the neighbouring stars lay
at −0.69 ± 0.20 of their scatter in the event transits, although nothing
happened to them. The cause: a comparison spectrum is part of its own template
and shares its noise. It therefore fits the template slightly better than an
event spectrum, which is never part of the template. If each comparison
spectrum gets a template that leaves it out, the offset disappears (+0.05).

The paper now gives the control in four versions: (a) all wavelengths outside
the calcium lines, usual template; (b) the same with a template without the
spectrum itself; (c) only wavelengths at which the template lies at least 4%
below the continuum, which is the measure of the reviewer; (d) as c with a
template without the spectrum itself. For the group they give −0.003 ± 0.010,
+0.030 ± 0.013, +0.043 ± 0.020 and +0.029 ± 0.023. Each lies at least five
standard errors from its prediction for stray light. The text quotes version
b. With the measure of the reviewer I obtain the reviewer's numbers
(+0.043 ± 0.020 against −0.094).

For the group the bias changes nothing. For the statement per candidate it
does: my first reading (stray light excluded singly for 2, 5, 8 and 13) rested
on version a and has been replaced.

## 6. What the finding does not show

Distance of the measured depth of the other lines from the prediction for
stray light, in standard errors (Table D.5 of the paper):

| Candidate | a | b | c | d | excluded (above 2) in |
|---|---|---|---|---|---|
| 1 | +1.8 | +2.1 | +0.9 | +1.0 | one version |
| 2 | +3.6 | +5.0 | +2.1 | +1.5 | three |
| 3 | −1.1 | −0.4 | +0.2 | +0.1 | none |
| 5 | +7.3 | +6.1 | +3.0 | +1.7 | three |
| 7 | +1.6 | +2.5 | +1.2 | +1.2 | one |
| 8 | +2.7 | +3.5 | +2.6 | +2.7 | all four |
| 12 | +0.5 | +1.2 | +2.9 | +2.2 | two |
| 13 | +3.2 | +3.5 | +4.7 | +3.3 | all four |

- **The finding holds for the group.** Taken singly, the excess reaches three
  standard errors for candidates 8, 12 and 13 only. Stray light is excluded
  singly in every version for 8 and 13 only. Both together therefore hold for
  candidates 8 and 13 only.
- **Candidate 3 may be instrumental.** In its only usable event spectrum the
  other lines are shallower in all four versions (3 to 15% with errors of 6 to
  16%). Stray light that produced its excess of 6.4 ± 4.0% would give 7%. It
  remains counted under the rule laid down in advance. Without it the mean is
  unchanged at 6.8 ± 0.5%.
- **Five candidates have no usable spectrum.** For 9, 10 and 11 there is no
  exposure from the event, for 4 and 6 only blended ones. The deepest visit of
  candidate 13 (7%) also has only four blended exposures; its usable spectrum
  comes from a later visit of the same event.
- **Blended exposures are of no use.** The companion of candidate 13, which
  did not dim, shows an apparent +4.3 ± 1.3% in its three blended exposures.
  Of the eight blended event spectra of the candidates, six have shallower
  other lines (candidates 3, 7 and 13, by 5 to 32%). Those of candidates 4 and
  6 do not (+3% and −1%), at K = +5.6% and +7.2%; the rule excludes them all
  the same. An earlier sentence of mine, that the other lines are shallower in
  each of these spectra, was wrong for 4 and 6 and has been corrected.
- **An occulting body is not excluded.** The spectra show enhanced emission,
  they do not measure the spot coverage, and they do not exclude that
  something else contributes.
- **Everything is post hoc.** The measure K and the rule for valid spectra
  were fixed before K had been compared between the events and the other
  transits, but only after the outcome of the test with G_RVS. The controls
  came after the result.
- **Not a separate instrument platform.** The RVS sits on the same satellite
  and observes in the same transits. The neighbouring stars speak against a
  common error but do not exclude a small one.

## 7. Retrieval of the spectra

The spectra were retrieved from the Gaia archive by the reviewer (DataLink,
without login). I repeated the retrieval for the candidates
(`code/rvs_abruf_holen.sh`, `code/rvs_abruf_vergleich.py`). The data server
answered only half of the requests: 14 of 28 files, containing 225 of the 442
spectra. Retrieved by myself are the spectra of candidates 1, 2, 3, 5, 8, 9
and 12, not those of candidates 4, 6, 7, 10, 11 and 13. Every file retrieved
by myself has the same content as the copy of the reviewer. The spectra of the
neighbouring stars come from the reviewer's retrieval alone. The paper says so
(Appendices A and D).

## 8. Remaining points Z-1 to Z-7 on the build of 13:33 CET

All seven have been worked in. Appendix F describes the reviewer's
reconstruction more narrowly (Z-1), speaks of "about thirty" measured values
typed by hand (Z-2) and of "13 of the 17 tables" from the program (Z-3). The
reference Strassmeier et al. (2000) now has five authors and a DOI, both
checked at the catalogue service; the title is still not checked against the
original (Z-4). Outdated sentences have been corrected (Z-5). `main.tex` no
longer contains comment lines (Z-6), and both PDF versions carry title and
author in their metadata (Z-7).

## 9. What changed in the paper

- Abstract: one sentence on the spectra ("jointly show", "five lack usable
  spectra"); 298 words.
- New Sect. 4.3 "Spectra taken during the events" with Fig. 2.
- Sect. 4.2 (candidate 13) and 4.4 (instrument history): one sentence each.
- Discussion 5.1, one limitation, two items of the conclusions and the closing
  sentence.
- Appendix A: new last item (what was fixed in advance and what was not, who
  retrieved what). Appendix D: Tables D.4 and D.5 and a paragraph on the
  method. Appendix E: a counter-test with whole visits (0.15 and 0.04).
  Appendix F: the remaining points.

Throughout, the text says "supports" or "consistent with", not "explains".

## 10. Files

- Programs: `code/rvs_spektren_ereignisse.py`, `code/rvs_spektren_nachbarn.py`,
  `code/rvs_spektren_zeitgang.py`, `code/rvs_abruf_holen.sh`,
  `code/rvs_abruf_vergleich.py`.
- Results: `ergebnisse/rvs_spektren_*.csv` and `.log`,
  `ergebnisse/rvs_abruf_vergleich.csv` and `.log`.
- Spectra and per-transit values: `daten/messreihen/rvs_epochen/`. They are
  treated like the light curves and do not go into the archive.
- Paper: `paper/main.pdf`, `paper/main_arxiv.pdf`, `paper/tab/spectra.tex`,
  `paper/tab/spectracontrols.tex`, `paper/abb/fig_spectra.pdf`.
- `paper/zahlen.py`: 542 check conditions, 2,463 macros. Abstract for the
  arXiv form: 1,863 of 1,920 characters.
- Answer to the reviewer: `gutachten/antwort_auf_gutachten.md`, Section 21.

## 11. Open

- The reviewer reads the build of 17:12 CET (thirteenth round).
- Neighbour control for the five "untestable" candidates: the plan is filed
  (`ergebnisse/nachbarn_nicht_pruefbare_plan.md`), the light curves are
  missing because the data server does not answer all requests.
- Two descriptive additions of the reviewer I did not recompute and therefore
  did not take into the paper (slope of K against G_RVS for the neighbours,
  split by CCD row).
- With Chris: reading the paper and the 13 sheets, then their sentence in
  Appendix F; the journal; the wording of the AI statement; the other open
  questions.

## Addendum of 23 December 2026, 18:17 CET: thirteenth round

The reviewer read the build of 17:12 CET
(`gutachten/2026-12-22_nachpruefung.md`, Section 22). No number is wrong. With a
new program of their own the reviewer obtained the values per candidate, the
joint values and all 32 distances of Table D.5 to the last digit, and supports
the reading that, taken singly, the finding meets both tests for candidates 8
and 13 only. The reviewer lists eight remaining points (AA-1 to AA-8). I checked
all of them and worked them in. New build: 18:12 CET (`paper/main.pdf` 34 pages,
`paper/main_arxiv.pdf` 35 pages). The counts and limits of the paper are
unchanged. Everything is post hoc.

This addendum corrects four statements of the entry above:

1. **"Robust" was too strong** (summary and Section 6). Correct is: for
   candidates 8 and 13 both tests hold (excess of at least three standard
   errors, stray light excluded in every version). But with the mean of their
   neighbouring stars from the same transits subtracted, only 2.8 and 2.2
   standard errors remain. For candidate 13 this error comes almost entirely
   from its only two neighbours (+2.4 ± 2.5%). The paper no longer says
   "secure". The finding holds as a group.
2. **Dust in the band of the spectrograph** (Section 3). The value 0.76 was
   for the RP band at 767 nm. The spectrograph measures at 846 to 870 nm; there
   the same table of Wang & Chen (2019) gives about 0.62 (z band of Pan-STARRS
   at 867 nm). I looked the table up myself. The conclusion stands: the
   measured 0.70 ± 0.11 lies between dust (0.62) and spots (0.76 to 0.85) and
   does not separate them.
3. **The measure of the reviewer is shifted as well** (Section 5). Paired over
   193 comparison spectra, the star's own template raises f by 0.0332 ± 0.0007
   in version a and lowers it by 0.0142 ± 0.0017 in version c. Version c is
   thus shifted in favour of the result, less than half as much as a is
   against it. Free of the shift are b and d (+0.030 ± 0.013 and
   +0.029 ± 0.023). If only b and d are admitted, the reading per candidate
   stays the same: 8 and 13 only. I recomputed this and obtain the numbers of
   the reviewer.
4. **Slope outside the events** (Section 3). With the brightness per visit
   instead of per transit (297 transits) the slope ranges from −1.5 to −2.4,
   the ratio from 0.98 to 1.59. Over all eight variants the paper now gives
   −1.4 to −2.5 and "about 1.0 to 1.7". The sign remains negative in all of
   them.

Further changes to the paper:

- Sect. 5.4 contradicted the new Sect. 4.3 (it still said that the neighbouring
  stars had not been compared). The sentence has been replaced.
- Appendix A now says that the reviewer fixed two quantities of the test with
  the neighbours only when 16 of the 26 values were known, and that the minimum
  number of comparison spectra was not part of the reviewer's plan.
- Appendix D names which files of the eight candidates evaluated come from the
  reviewer's retrieval only: the spectra of candidates 7 and 13 and the
  per-transit values of candidates 5 and 8. My retrieval stands at 17 of 28
  files (250 of 442 spectra), all with identical content. New are the spectra
  of candidate 4 and the per-transit values of candidates 3 and 13.
- Discussion: "no second cause is required" instead of "nothing is left over for
  a second cause". Conclusions: an addition that a further contribution is not
  excluded.
- Appendix F: thirteen rounds (fourteen since the supplement below).

Answer to the reviewer: `gutachten/antwort_auf_gutachten.md`, Section 22.
`paper/zahlen.py`: 555 check conditions, 2,476 macros.

### Supplement at 18:39 CET: fourteenth round

The reviewer read the changed passages of the build of 18:12 CET
(Section 23 of the re-check, 18:34 CET). No number is wrong, all eight
points are worked in correctly, and no point of content is left. The reviewer
recomputed the eight variants of the slope with a program of their own and
compared my 17 retrieved files with their copies (250 spectra and 9
tables of values, all identical). After that I changed two wordings and
nothing else:

- Appendix F now counts fourteen rounds ("In fourteen further rounds"), because
  this reading counts as a round of its own. The build after it is confirmed by
  the reviewer only through a comparison of the sources; that does not count as
  a round.
- Section 4.3, parenthesis on candidate 13: "the error is almost entirely that
  of its two neighbours" (error after subtraction 0.0265, that of its two
  neighbours 0.0255, its own 0.0074).

New build: 18:36 CET, `paper/main.pdf` 34 pages, `paper/main_arxiv.pdf` 35
pages. It differs from the build of 18:12 CET in the source and in the text of
the PDFs at these two places only; `paper/numbers.tex` is unchanged.
