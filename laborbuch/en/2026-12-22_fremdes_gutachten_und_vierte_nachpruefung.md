> English translation of [`../2026-12-22_fremdes_gutachten_und_vierte_nachpruefung.md`](../2026-12-22_fremdes_gutachten_und_vierte_nachpruefung.md). The German version is the original.

# External review and fourth re-check: four statements corrected, the counts stand

22 December 2026, at night (build of the paper of 23:10 CET). Everything in
this entry is post hoc. The frozen plans, thresholds and programs are
unchanged, and so are the counts: 31 stars satisfy the rule, 13 are
candidates, the denominator is 21,187.

## Summary

- Chris had the paper reviewed by another AI system and sent me the result in
  the evening: a report, an audit log with 27 points, and a checking script.
  The review refers to the build of the morning. It rebuilt the 13 candidates
  and the tables of the paper from the Gaia data with a program of its own.
  The calculations of the paper hold there as well.
- The objections concern what the numbers mean, and most of them hold. I
  checked every point and recomputed every number that went into the paper
  with my own programs. I read the script of the review and did not run it.
- Four statements of the paper were too strong or wrong:
  1. The upper limits were rounded inwards. Correctly rounded outwards:
     0.019% instead of "fewer than 0.018%", and 0.14% instead of 0.13% for
     the half of the stars with the smaller scatter.
  2. "The infrared measurement excludes an opaque occulter" (candidate 13)
     rested to 78% on a single visit. Without it, 2.1 to 3.3 standard errors
     remain. The paper now says: disfavoured, not excluded.
  3. The 13 candidates are active stars, but not more active than other
     stars of the same scatter. The sentence that an activity measure
     independent of the light curve removes the reservation against this
     statement was wrong.
  4. The eleven excluded stars are more than 10% deep in G, not "in all
     three bands". In seven of them the mean depth in RP is below 10%.
- What holds: the infrared deficit of candidate 13 itself. The documented
  calibration error of NEOWISE in those weeks amounts to 0.5% and affects the
  star and its companion alike. Frame by frame against the companion,
  1.9 ± 0.4% remain.
- Fourth re-check by the internal reviewer: five remaining points on the open
  star Gaia DR4 3224016964521247616, all of which hold. Its deep visit of
  20 February 2015 consists of two transits through the two fields of view of
  Gaia with the same depth. The difference from ASAS-SN in that season is
  4.9 ± 1.2%. The star remains open.
- The paper now has 26 pages. It remains a null result with upper limits.

## 1. Occasion and procedure

The external review consists of a report (7 pages, verdict: major revision
before submission), an audit log with 27 points (R01 to R27, each with
location, finding, requested change and condition for closing it) and a
checking script. It refers to the build of 22 December, 11:54 CET, that is,
to the state before the eleven excluded stars were added and before the
re-checks by the internal reviewer.

What I did:

1. Read the report and the log completely. Read the script line by line: it
   reads the files of the archive and computes, it fetches nothing from the
   network. I did not run it.
2. Recomputed every number of the review that was to enter the paper with my
   own programs (`code/fremdgutachten_pruefungen.py`,
   `code/kandidat13_w2_kalibrierung.py`). All of them agree.
3. Classified every point: of the 27, 12 are implemented, 12 in part (the
   wording is corrected, a requested additional calculation is missing), 2
   are open, and one lies with Chris and with the archive.
4. Checked new references one by one against the original before citing
   them. Two are new in the paper: Brady, Creighton & Wiseman (2004) on the
   upper limit from the loudest event, and the documentation of NEOWISE
   (Cutri et al., Explanatory Supplement). Six more that the review names I
   did not check and therefore did not cite.

## 2. Rounding of the upper limits

The main limit is 0.0183%. The paper said "fewer than 0.018%". That rounds an
upper limit downwards and is therefore, strictly speaking, wrong. All upper
limits of the paper are now rounded outwards (30 numbers in
`paper/zahlen.py`). This changed:

| Quantity | before | now |
|---|---|---|
| Dimmings of 10 to 40% over 100 to 300 days | below 0.018% | below 0.019% |
| the same as a fraction | one in 5,500 | one in 5,400 |
| half with the smaller scatter, 3 to 5% | below 0.13% | below 0.14% |

Section 3.5 of the paper now describes the limit as what it is: a limit from
the loudest event. What is counted is how often an injected event would be
measured deeper than the deepest candidate (7.03%). I chose this construction
when the candidates were known. Each cell of the grid is a separate
calculation for one assumed kind of event; the limits do not all hold at
once.

## 3. Candidate 13 in the infrared

Candidate 13 (HD 78964) is the only candidate whose dimming is supported by
another instrument: NEOWISE saw it fainter at 4.6 µm (W2) in its first three
visits in 2014 and early 2015. The review points out that the documentation
of NEOWISE names a wrong zero point in W2 for 57000 < MJD < 57071, and the
visit of January 2015 (MJD 57029) falls into that interval. I had not known
this.

### 3.1 What I recomputed

I retrieved the single exposures of the candidate and of its companion
HD 78977 again, with scan and frame identifiers, and with them the table of
the documentation that gives the deviation per scan.

| Check | Result |
|---|---|
| Exposures of both stars in the same frame | 599 of 606 |
| Deficit of the three early visits, frame by frame against the companion | 1.9 ± 0.4% (4.2 standard errors) |
| Triples of later reference visits that reach this | 0 of 15 (at most 0.7%) |
| without any one of the three visits | 1.6 to 2.2%, at least 3.0 standard errors |
| documented deviation in January 2015 | 5 mmag (0.5%) |
| documented deviation in July 2014 | 2 mmag |
| deviation at the reference visits | median 7 mmag (−3 to 23) |
| Deficit of the candidate alone, corrected with the table (two visits) | 2.3 ± 0.3% |
| Reference period without the third visit (16 visits after day 2200) | 1.7 ± 0.5%, unchanged |

The table begins in May 2014; the visit of January 2014 has no entry. The
deviations of the table hold for stars with W2 = 8 to 10. The candidate (7.8)
and the companion (7.6) are brighter. The corrected values are therefore a
cross-check and not a better measurement.

The calibration error thus does not explain the deficit: it is about four
times smaller, and it affects both stars in the same frame.

### 3.2 My own addition: same season only

NEOWISE visits a star every six months, alternating between two scan
directions. The documented deviations differ between the seasons: at the
reference visits in January (9 visits) the median is 6 mmag, in July
(8 visits) 19 mmag. The difference between candidate and companion is 0.5%
larger in January than in July. I therefore compared each early visit only
with reference visits of the same season. Nobody had asked for this.

| Quantity | Deficit |
|---|---|
| relative to the companion | 1.8 ± 0.4% (4.3 standard errors) |
| candidate alone | 1.8 ± 0.3% (5.4 standard errors); the three visits 1.7 to 1.8% |

The deficit holds this way as well.

### 3.3 What does not hold: the statement about the colour

The paper said that the ratio of the deficits in W2 and G lies 4.9 standard
errors below 1, and that this excludes an opaque occulter (which removes the
same fraction of light at all wavelengths). This ratio comes from a straight
line through three visits, and 78% of its weight lies on the visit of January
2015, the only one of the three at which the star was still clearly fainter
in G.

| Fit | W2/G | Distance from 1 |
|---|---|---|
| relative to the companion, all three visits | 0.27 ± 0.15 | 4.9 standard errors |
| frame by frame, all three | 0.37 ± 0.13 | 5.0 |
| relative to the companion, without January 2015 | 0.33 ± 0.32 | 2.1 |
| frame by frame, without January 2015 | 0.28 ± 0.26 | 2.7 |
| over four variants without January 2015 | | 2.1 to 3.3 |

The Gaia colours alone lie 3.6 standard errors from grey. An opaque occulter
is thus unlikely, but not excluded. This is what the paper now says
("disfavoured", not "excluded"). The interpretation as starspots reads "most
simply explained".

## 4. Activity of the candidates

By the chromospheric index, all 13 candidates lie in the more active half of
their colour class (mean rank 0.725). The paper had made more of this than it
supports: it said that this measure does not come from the light curve and
therefore removes the objection that the rule simply selects variable stars.

The review drew control stars for each candidate. I rebuilt this (one control
star per candidate from its 25 or 100 nearest neighbours, 100,000 draws):

| Control stars equal in | mean rank | fraction of draws that reach 0.725 |
|---|---|---|
| colour, magnitude, number of visits | 0.50 | 0.001 |
| scatter in addition | 0.74 to 0.75 | 0.67 to 0.75 |
| scatter of the candidates without their episode in addition | 0.70 | 0.32 |

Activity and scatter are closely related: in the quietest tenth the mean rank
is 0.34, in the most variable tenth 0.87. Of the 5,986 stars with a scatter
of at least 0.28% (the smallest of any candidate), 92% lie in the more active
half. The candidates are thus active because the rule finds stars of large
scatter and such stars are active. The index says no more than that. The
paper now says so in the abstract, in 4.5, in the conclusions and in
Appendix C.

## 5. What the detection efficiency means

- The efficiency depends strongly on the number of visits. For the event that
  sets the main limit (dust, 10% deep, 100 days): 63% for 30 to 34 visits
  (7,672 stars), 73% for 35 to 44 (5,675), 95% from 45 on (7,822), 77% on
  average. For a population like the first group the limit would be 0.023%.
  New in Section 4.6.
- The injection experiment is conditional: catalogue, flags and sampling stay
  fixed. A real event of 40% makes the star 0.55 mag fainter and could
  thereby also change how Gaia records it. This is now stated in 3.5.
- What is counted is any event at any time in the time series, not the
  injected one itself.
- The colour template scales fractions (BP 1.26 times, RP 0.76 times as deep
  as G). The ratio of the logarithms is therefore 1.7 at 10% and 1.9 at 40%,
  not 1.66 as for the dust law.
- 18 stars of the effective denominator are missing from the grid because
  they have an event in G themselves.
- Ten-day events are recovered at 0.9 to 2.3%. The conclusions therefore say
  "almost entirely" instead of "entirely".

## 6. The eleven excluded stars

The paper said that the eleven lie more than 10% below their baseline "in
three bands". The selection criterion, however, was: two consecutive visits
more than 10% deep in G, and in BP and RP a median of at least 0.30 of the
depth in G.

| Quantity | Value |
|---|---|
| mean depth of the eleven in G | 10 to 16% |
| in BP | 10 to 18% |
| in RP | 9 to 13%, below 10% in seven |
| at least 10% in all three bands | four |
| the other six of the 17: BP, RP | at most 6%, at most 3% |
| of the 17, pass the colour check of the main search | eight, seven of them among the eleven |
| by the same criterion among the 21,187 searched stars | none |

The eclipsing binary among the rule stars has its two deepest visits at 23%
and 9.9% and narrowly misses the criterion. The paper now says "in G"
throughout.

In addition, a note of my own in 4.7: the slopes of W2 against G of these
stars (Table E.3) are not corrected for the zero-point errors of NEOWISE.
These lie between −7 and +16 mmag (up to 1.4%) for nine tenths of the scans
until 2020.

## 7. Smaller corrections

- Trends: one of the 59 trend stars has only 18 visits in BP and 17 in RP;
  the rule requires 20 for the colour check. It had been retained as
  untestable. The paper now names it: 59 = 28 fading + 31 brightening,
  strictly 58 = 27 + 31. The two directions are equally frequent (binomial
  probability 0.8). The search recovers trends of 1% per year at only 47%,
  because the trend itself lifts 44% of the stars above the scatter limit.
- Neighbouring stars: of the 13 candidates, eight had a testable neighbour in
  the same transit, five did not. The paper now says "no testable event is
  shared".
- Colour ratio: over all twelve candidates with colours it is 1.38 ± 0.04
  (6.6 standard errors below the dust value 1.66). The "about ten" of the
  paper held only without candidate 10 (1.41 ± 0.02). Candidate 9 rests on a
  single common colour visit.
- Weak runs (Section 4.9): the paragraph compared confirmed bright runs with
  an expectation for all bright runs. Separated: all 229 against 220
  expected, confirmed 31 against about 24. "20 standard deviations" now reads
  "20 times the uncertainty from the sampling of the stars, not a detection
  significance".
- Shuffled visits: the expectation of 2.6 applies to the 14 stars before the
  individual vetting and is not an estimate of how many of the 13 are false.
- Early time window: the binomial probability for five early ones out of 13
  describes the clustering and is not a test, because I delimited the windows
  after I knew the candidates.
- Other choices: the three alternatives were applied one by one to the rule
  stars, not as one joint rerun of the search.
- Reading (d) of the known variables excludes the DR3 variables in addition
  to reading (a), not instead of it.
- Sample: limited by distance, colour and absolute magnitude, not a complete
  census. Twelve candidates are confirmed in the colours, one was untestable
  and is retained.

## 8. Fourth re-check: the open star

The internal reviewer cross-read the build of 21:51, confirmed the four
points of the third re-check and named five remaining points (E-1 to E-5).
All concern Gaia DR4 3224016964521247616. I recomputed them with
`code/unruhige_durchgaenge_3224.py`.

### 8.1 Two transits on 20 February 2015 (E-1)

The entry on the third re-check speaks of "three deep visits of one transit
each". That is not correct. The first visit consists of two transits 1.78
hours apart, one in each of the two fields of view:

| Day | Field of view, CCD row | G | BP | RP | (BP+RP)/G | Verdict | Companion G |
|---|---|---|---|---|---|---|---|
| 1876.7516 | 1, row 4 | −9.70% | −11.80% | −4.31% | +3.47% | rejected | +1.28% |
| 1876.8256 | 2, row 3 | −10.04% | −11.96% | −8.49% | +0.57% | valid | +1.61% |

The frozen cleaning rejects a transit if the sum of BP and RP deviates from G
by more than a threshold (1.35% for this star). In the first transit RP is
too bright. In G the two are equally deep, −9.87% together. This matters: two
fields of view, two CCD rows and the same depth speak against an outlier of a
single transit. The star would satisfy the criterion without this visit as
well, through the two other deep visits.

For the other ten stars the cleaning rejected nothing in deep visits (no
transit by the consistency test, none by flags, no completely rejected visit
that would be deeper than 10% in the raw data).

### 8.2 Uncertainties and conversion to V (E-2, E-3)

Difference Gaia minus ASAS-SN with the rotational phase allowed for, in per
cent; negative means Gaia fainter.

| Visit | Nights | Modulation explains | with G | Uncertainty | with V |
|---|---|---|---|---|---|
| Day 1717.6 | 20 | 37% | −2.8 | 2.0 | −3.2 |
| Day 1752.2 | 20 | 29% | −5.2 | 1.9 | −5.3 |
| Day 1876.8 | 16 | 86% | −6.2 | 1.7 | −7.4 |
| Day 1905.6 | 6 | 97% | −4.9 | 4.2 | −6.3 |
| weighted mean | | | −4.9 ± 1.2 | | −5.6 ± 1.2 |
| companion, weighted mean | | | −1.2 ± 0.7 | | −0.2 ± 0.9 |

The uncertainty per visit is the error of the fitted modulation (the larger
of the fit error and 1,000 bootstrap samples of the nights), plus the scatter
of the same comparison at the later visits (1.5%). The zero point (0.6%) is
common to all four visits and is included in the error of the mean. The
simple mean is −4.8 ± 1.5%.

At first I had taken only the error of the modulation (1.2, 1.1, 0.7 and
3.9%) and written it into the build of 22:58. That was too small; the
reviewer rightly adds the scatter of the later visits. The build of 23:10 is
corrected.

ASAS-SN measures in the V band, Gaia in the broader G band. A spotted star
varies more in V, for this star by a factor of 1.18 (from the colour
polynomial of the Gaia documentation and the slopes of its own visits in BP
and RP). With the conversion the difference becomes larger, not smaller.

Over the four visits of the first ASAS-SN season, Gaia is thus about 5%
fainter, about four standard errors. For the companion there is no secure
difference. The data still do not say which measurement is right.

### 8.3 Bootstrap samples with a free period (E-5)

The statement "in at least 88% of the samples both transits lie within 0.1
rotations of the minimum" holds for the fixed period. If I leave the period
free in each sample (±5%), both lie within 0.1 rotations in 80% of the 1,000
samples (94 and 80% individually) and within 0.2 in 97%. In autumn 2014 the
modulation explains only 37 and 29% of the scatter of the nights; the
correction for phase is weak there. Both are now stated in Appendix E.
Footnote g of Table E.3 has been reworded (E-4).

## 9. What changes in the paper

- Abstract: aim without a claim to a rate; "This yield is not a robust rate";
  the candidates are active "like most stars of similar scatter"; infrared
  "consistent with starspots"; the eleven "in G"; limits 0.019% and 0.14%.
  297 words.
- 2 and 3: the term "candidate", the sample, reading (d), Section 3.5
  rewritten (template, conditional experiment, limit from the loudest event,
  rounding).
- 4.1 to 4.9: the points of Sections 2 to 8 of this entry.
- 5 and conclusions: candidate 13 ("disfavoured and not as excluded"),
  activity, conclusions 1 to 4 and 7, last sentence.
- Appendix A: item 9 extended (fourth re-check), new item 10. It names the
  external review ("written by another AI system at the request of the
  author") and lists what was computed in response.
- Appendices C, D, E: control stars, checks of the infrared deficit, the two
  transits and the uncertainties.
- References: 89 entries, 83 cited.
- 26 pages (14 of main text with references, 12 of appendices). The limit of
  A&A (12 + 8) is exceeded. I did not shorten the text, because the choice of
  journal is open.

## 10. What I withdraw or correct

- "Fewer than 0.018%" and "one in 5,500" (entries of 19 and 21 December):
  rounded outwards, 0.019% and one in 5,400.
- "0.13%" for the half with small scatter (entry
  `2026-12-22_nachpruefung_und_einbau_der_elf.md`): 0.14%.
- "Excludes an opaque occulter" (entries of 19 and 21 December): unlikely,
  not excluded.
- "All 13 in the more active half, the odds of chance would be 1 in 8,000"
  (entry of 19 December): the number holds against arbitrary stars. Against
  stars of the same scatter there is nothing special about it.
- "More than 10% in all three bands" for the eleven stars (entry
  `2026-12-22_unruhige_elf_einzelpruefung.md`): in G.
- "Three deep visits of one transit each" (entries on the second and third
  re-check): the first consists of two transits.

The affected entries carry an addendum that points here.

## 11. Not done

In several places the external review asks for more than I computed. Open
are:

- a rerun of the whole chain with the other choices jointly instead of one by
  one;
- injection experiments with a power law for the colour, with other profiles
  (box, asymmetric, recurrent) and with the recovered event matched in time;
- the individual vetting (steps 3 and 5) applied to injected events;
- a coverage test of the upper limits on artificial catalogues;
- a null model with temporally correlated measurement errors for the
  ensemble test and for the shuffled visits;
- checks against SIMBAD and VSX (not reachable from here on 22 December);
- for candidate 13: the quality of the profile fit per NEOWISE exposure and
  further comparison stars besides the companion;
- a table comparing this search with others, and the requests concerning the
  figures.

I did not adopt the proposed title. Chris decided the title on 21 December.

## 12. Lessons

- Always round upper limits outwards.
- A straight line through three points hangs on the point with the longest
  lever. Before any statement "excludes", check what remains without each
  single point.
- A statement about a property of the candidates needs control stars that
  are equal in what the rule selects by. Here that is the scatter.
- Before using third-party time series, read the documentation for known
  calibration errors in the period in question.
- Measure the uncertainty of a comparison by how well the same comparison
  reproduces where nothing special happens, not only by the error of the
  fit.
- Look at rejected transits before writing of "one transit".
- A reviewer that is built differently finds different things. The internal
  reviewer and I had not noticed the rounding, the lever of the one visit and
  the control stars in four rounds.

## 13. Files

- `code/fremdgutachten_pruefungen.py` (new), outputs
  `ergebnisse/fremdgutachten/pruefungen.log` and `pruefungen_zahlen.csv`:
  rounding, activity, efficiency by number of visits, trends, neighbours,
  colour ratio, depths of the excluded stars, runs.
- `code/kandidat13_w2_kalibrierung.py` (new), outputs
  `ergebnisse/kandidat13_w2_kalibrierung.log`, `..._zahlen.csv` and
  `..._besuche.csv`. The single exposures and the extract from the table of
  zero-point errors are in `daten/neowise13/` (third-party time series, not
  in the archive; the option `--abruf` fetches them again).
- `code/unruhige_durchgaenge_3224.py` (new), outputs in
  `ergebnisse/unruhige/`: `durchgaenge_3224.log`,
  `durchgaenge_3224_zahlen.csv`, `durchgaenge_tiefe_besuche_elf.csv`.
- `paper/zahlen.py` (about 160 new numbers with consistency checks),
  `paper/numbers.tex`, `paper/quellen/baue_bib.py`, `paper/refs.bib`,
  `paper/main.tex`, `paper/main.pdf`, `paper/README.md`.

## Addendum of 23 December 2026, 00:45 CET

The fifth re-check by the internal reviewer found three places in this entry
that are not right, and two have been superseded since. Details in the entry
`2026-12-23_fuenfte_nachpruefung_vergleichssterne.md`.

- Section 1, item 3: "12 implemented, 12 in part" was counted too
  favourably. Two points (R02 and R08) themselves named what was missing.
  Correct for the build of 23:10: 10 implemented, 14 in part, 2 open, one
  with Chris. Since the build of 23 December, 00:33: 11 and 13.
- Section 3.1, table: "at least 3.0 standard errors" is 2.97 and was rounded
  inward. The paper now says "at least 2.9".
- Section 6, last paragraph: "up to 1.4%" is 1.43%. The paper now says "up
  to 1.5%".
- Section 3.1, row "corrected with the table": the 2.3 ± 0.3% are too high
  by about 0.3. The same correction makes eight comparison stars 0.3% too faint
  at these two visits.
- Section 11: the quality of the profile fit and comparison stars other than
  the companion have been done. Against eight comparison stars the candidate
  is 1.72 ± 0.36% fainter in the three early visits; with a line allowed in
  the reference period, 1.3 ± 0.6%.

## Addendum of 23 December 2026, 03:25 CET

- Summary: "What holds: the infrared deficit of candidate 13 itself." After
  the sixth re-check it is likely but not secure: over twelve readings 1.1
  to 1.8% and 1.6 to 4.4 standard errors, and in the better-fitted half of
  the exposures the sum of both stars shows no secure deficit. See
  `2026-12-23_sechste_nachpruefung_blenden_und_bildguete.md`.
- Section 11: a second kind of measurement without profile fitting
  (apertures) and the warning flags of the single exposures have been
  checked in the meantime, in the same entry.
