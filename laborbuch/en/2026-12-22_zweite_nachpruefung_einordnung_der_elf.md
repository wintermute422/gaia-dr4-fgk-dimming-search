> English translation of [`../2026-12-22_zweite_nachpruefung_einordnung_der_elf.md`](../2026-12-22_zweite_nachpruefung_einordnung_der_elf.md). The German version is the original.

# Second re-check worked in: what the deep visits of the eleven stars are

22 December 2026, evening. Everything in this entry is post hoc. The frozen
plans, thresholds and programs are unchanged.

> Corrected on 22 December 2026, 21:51 CET: the verdict on the star
> 3224016964521247616 ("not confirmed, probably a measurement error", point
> N-2) is withdrawn. See the addendum at the end and the entry
> `2026-12-22_dritte_nachpruefung_rotationsphase.md`.

## Summary

- The reviewer re-checked the build of 16:25. The six remaining points R-1 to
  R-6 are correct. He names five new points, N-1 to N-5, all on the eleven
  "too variable" stars with deep visits. I recomputed all five with a program
  of my own. All five hold.
- N-1: The eleven cases are not one kind of event. Four stars were fainter
  for months. Five reach 10% only at the minima of their rotation. One cannot
  be assigned. One is not confirmed.
- N-2: For star 3224016964521247616, ASAS-SN and NEOWISE show the star at its
  normal brightness, while Gaia has it 10 to 11.5% too faint in three visits
  in early 2015. I cross-checked this with the companion as well (Section 3).
  It is probably a measurement error of the early Gaia photometry. I do not
  know the cause.
- The consequence goes beyond this star: an early event can pass all internal
  tests of the paper (three bands with the colour of spots, the same in DR3,
  a neighbour in the same transits unaffected) and still be absent from
  independent data. Of the five early ones among the 13 candidates, only
  candidate 13 is confirmed independently (NEOWISE). Candidates 2, 9, 10 and
  11 are not.
- The counterpart exists too: a second one of the eleven stars has its deep
  visits in the same weeks. For it, ASAS-SN supports the Gaia measurement
  (Section 4).
- I corrected an interim statement of my own while proofreading: the
  difference between Gaia and ASAS-SN in autumn 2014 cannot be attributed to
  either of the two (Section 3.4).
- My entry of the afternoon is superseded in four statements (Section 8).
- The paper now has 24 pages (13 of main text with references, 11 of
  appendices), the abstract 297 words. Build of 19:25 CET.

## 1. Choices made for the computation

Program: `code/unruhige_einordnung.py`. All choices are post hoc and were made
with knowledge of the light curves.

- Deep means as in Table E.3: more than 10% below the baseline in G.
- Neighbouring visits: the other visits within 90 days of the deep ones. d90
  is the median of those that are not deep themselves.
- Classes: M (for months) if d90 is below −6%. R (rotational minima) if not.
  O (open) if there are no such visits. U (unconfirmed) for the star of N-2.
  The threshold of 6% lies in a gap: the four M stars have −8.0 to −9.6%, the
  five R stars −4.5 to +8.7%. Any threshold between −4.5 and −8.0% gives the
  same classification.
- ASAS-SN: gaps of more than 60 days separate the seasons, at least 12
  measurements. Per season a sinusoid, with the period searched within 5% of
  the rotation period. I call a modulation established if at most 3 of 300
  permutations of the measurements give a larger one.
- Comparison of Gaia with ASAS-SN per visit: median of the images of the
  reference camera within 20 days, at least two. Zero point from the visits
  after the second decontamination of the satellite (day 1979).
- NEOWISE: slope of the flux at 4.6 µm (W2) against G. G is interpolated
  between neighbouring visits that are at most 150 days apart.
- Same rotational phase: an ASAS-SN night at most 3 days and a whole number
  of rotations (to within 0.1) from a deep visit.

Days are counted from 1 January 2010.

## 2. N-1: fainter for months, or rotational minimum?

The sentence in Appendix E that the deep states were "mostly changes of the
mean brightness and not rotational minima" was wrong for the majority. The
columns n and Δt of Table E.3 count consecutive visits. They do not say that
the star was faint in between: a star that varies by 10 to 20% with its
rotation lies more than 10% below its baseline at single visits.

| Star | Deep visits (day) | d90 | Sequence below −5% | ASAS-SN in the season of the deep visits | Largest span within one visit | Class |
|---|---|---|---|---|---|---|
| 5570338906629079936 | 7 (3375 to 3658) | −9.6% (4 visits) | 314 days, to the end | season ends 188 days earlier | 0.1% | M |
| 3183414542727824896 | 11 (3177 to 3665) | −9.2% (1) | 665 days, to the end | modulation 5.4% (102 of 300), seasonal mean −7.8% | 0.4% | M |
| 4896343707641120384 | 4 (3504 to 3671) | −9.3% (4) | 393 days, to the end | no entry | none | M |
| 864798399559046144 | 2 (3575, 3614) | −8.0% (3) | 367 days, to the end | season ends 320 days earlier | 6.0% in 20 hours | M |
| 1972437209282328448 | 3 (2578, 2622, 2787) | −4.5% (9) | 67 days | modulation 9.0% (0 of 300) | 3.6% in 2 hours | R |
| 260856423570080384 | 3 (2818, 2858, 2960) | −3.3% (4) | 40 days | modulation 14.2% (0 of 300) | 10.8% in 6 hours | R |
| 65119748682966912 | 3 (2601, 2793, 2818) | −3.0% (3) | 159 days | modulation 15.2% (0 of 300) | 0.5% | R |
| 3402663135604113920 | 2 (1881, 1908) | +8.7% (1) | 160 days | modulation 21.9% (70 of 300, 20 measurements) | none | R |
| 1246567017319487104 (HIP 68549) | 2 (2601, 2614) | +6.0% (3) | 13 days | entry without measurements; TESS 8 to 13% | 7.5% in 6 hours | R |
| 2580008196400260224 | 2 (3641, 3667) | no other visits | 210 days, to the end | modulation 10.0% a year earlier (0 of 300) | 0.1% | O |
| 3224016964521247616 | 3 (1877, 1906, 1928) | no other visits | 250 days | modulation 5.5% (0 of 300), seasonal mean +2.1% | none | U |

"To the end" means: to the last Gaia visit of the series in January 2020.

**The four M stars** are those of Figure E.2. They stay more than 5% below
the baseline for 314 to 665 days without interruption. NEOWISE follows the
dimming in the infrared in all four, which is an independent confirmation.
For 3183414542727824896 the seasonal mean of ASAS-SN is 7.8% lower as well,
and one TESS sector falls into the faint state: the rotation contributes at
most 3.4% there. These are states of the kind that young, active stars show
over years (activity cycles).

**The five R stars** reach 10% only at rotational minima. Their neighbouring
visits lie between 4.5% below and 8.7% above the baseline. For three of them
ASAS-SN establishes a modulation of 9 to 15% in the same season. For the
fourth (3402663135604113920) it is 21.9%, not established with 20
measurements, and 16.3% and established two seasons later. The fifth,
HIP 68549, has an entry at ASAS-SN (180 epochs, V = 9.65), but the database
returns no measurements, also not when I queried it again today; TESS shows 8
to 13%. For 65119748682966912 ASAS-SN has an image one hour after a deep Gaia
visit: −10.3% against −11.2% in Gaia. TESS observed these stars only two to
six years after the deep visits. Its amplitudes of 2 to 9% therefore do not
measure the modulation of that time.

**The open case** (2580008196400260224): the two deep visits are the last of
the series, 26.1 days or 3.97 rotations apart, that is, at the same
rotational phase. There are no other visits within 90 days. In the 500 days
before, the median was at −4.8%, and a year earlier ASAS-SN showed a
modulation of 10%. Rotational minima of a star whose mean had dropped
slightly would therefore suffice. It cannot be established. NEOWISE measured
−1.7 ± 0.4% 19 hours after the first of the two visits, where −4.9% would be
expected. The reviewer counts this star as a sixth rotational case. I leave
it open.

## 3. N-2: the star that is not confirmed

Star: Gaia DR4 3224016964521247616 (G = 10.78). Companion of the same motion
at 34 arcseconds: 3224017823514705920.

### 3.1 What Gaia shows

Three visits of one transit each on 20 February, 21 March and 13 April 2015
(days 1876.826, 1905.561 and 1928.482; corrected on 22 December 2026, 21:51:
this previously read 21 February and 22 March, computed from rounded day
numbers): G −10.0, −11.5 and −10.6%. Blue 12 to 14%, red 8 to
10%, which is the colour of spots. In DR3 the three transits are as deep, and
Gaia's own variability processing used all three. The companion lies at
+1.4, +5.5 and −1.2% in the same transits.

### 3.2 What ASAS-SN shows

ASAS-SN separates the two stars. The entry at the position of the star has a
mean of V = 11.22 (expected from Gaia: the star alone 11.19, both together
10.39), the one at the position of the companion 11.06 (expected 11.10). This
was my open question when I wrote the stars into the paper in the afternoon:
whether ASAS-SN measures the star at all. It does. Both light curves have the
same 216 images. The cameras "ba" (162 images) and "be" (54) give different
flux ratios of the two stars (0.863 and 0.954). I therefore use camera "ba"
only.

Gaia minus ASAS-SN per visit, in percentage points, zero point from the 13
later common visits:

| Day | Gaia star | Gaia companion | ASAS-SN star | ASAS-SN companion | Images | Difference star | Difference companion | Difference in the ratio |
|---|---|---|---|---|---|---|---|---|
| 1718 | −5.0 | +0.5 | +1.3 | +5.2 | 13 | −6.4 | −6.4 | −0.1 |
| 1752 | −3.2 | +0.7 | +6.8 | +3.4 | 3 | −10.2 | −4.3 | −1.4 |
| 1877 (deep) | −10.0 | +1.4 | +0.1 | −2.0 | 4 | −10.4 | +1.8 | −11.6 |
| 1906 (deep) | −11.5 | +5.5 | +4.5 | −2.3 | 3 | −16.2 | +6.1 | −21.1 |
| 13 later | | | | | | at most 3.7 (scatter 1.8) | at most 6.5 (scatter 3.5) | at most 5.6 (scatter 2.9) |

The ratio of star to companion is the sharper test: both stars are in the
same Gaia transits and in the same ASAS-SN images. An error of the zero point
of either survey cancels. In the two deep visits that can be tested, Gaia has
the ratio 12 and 21% smaller than ASAS-SN.

The third deep visit (day 1928) cannot be tested: the nearest ASAS-SN image
is 24 days earlier. In the season of the deep visits ASAS-SN establishes a
modulation of 5.5% with 3.18 days. It predicts −2.7, −2.7 and −0.3% for the
three visits, not −10 to −11.5%.

### 3.3 What NEOWISE shows

With the seven epochs after day 1979, W2 follows the Gaia light with a slope
of 0.37 ± 0.04 (correlation 0.97). This is the value expected of spots. With
all nine epochs it is only 0.20 ± 0.06, because the two early epochs do not
follow:

| NEOWISE epoch | Gaia G there | W2 expected | W2 measured | Distance |
|---|---|---|---|---|
| Day 1724 (21 September 2014) | −4.7% | −1.8% | +0.0 ± 0.2% | 3.4 standard deviations |
| Day 1892 (8 March 2015) | −10.8% | −4.1% | −0.6 ± 0.5% | 4.2 standard deviations |

The second epoch lies between the first and the second deep visit.

### 3.4 Autumn 2014: an interim statement corrected

At the two earlier visits (days 1718 and 1752), Gaia is 6 to 10% too faint
relative to ASAS-SN for the star and 4 to 6% for the companion, and the ratio
of the two agrees to 1.4%. A difference that both stars share belongs to one
of the surveys and not to the star.

I had first written that NEOWISE suggests it is Gaia's. While proofreading I
tested this on the candidates (`code/kandidaten_asassn_genauigkeit.py`) and
withdrew it. In the last four months of 2014, ASAS-SN and Gaia observed three
candidates in common:

| Candidate | V | ASAS-SN against its median | Gaia against the baseline |
|---|---|---|---|
| 2 | 11.1 | +5.2 to +6.5% | −1.6 to −0.1% |
| 5 | 10.2 | −5.5 to −5.1% | 0.0 to +0.3% |
| 8 | 10.3 | +7.2 to +7.8% | −0.2 to +0.3% |

ASAS-SN thus deviates by 5 to 8% for stars this bright in exactly these
months, while Gaia shows nothing. Its zero point is uncertain at this level
from season to season. Against this stands NEOWISE with 3.4 standard
deviations (table above). The data do not decide whose the difference of
autumn 2014 is. This is what the paper now says. The ratio of the two stars
at the deep visits does not depend on these zero points.

### 3.5 Periods

At the position of the star, ASAS-SN shows an established modulation with
3.18 and 3.21 days in two of four seasons (a third season is at the limit
with 2 to 6 of 300 permutations, depending on the run of the random test; I
do not count it). At the position of the companion it is 3.10 to 3.15 days in
all four seasons. The VSX entry (3.15 days) is at the position of the
companion. At the 2.88 days that Gaia gives for the star, ASAS-SN shows at
most 2.1%. Table E.3 now has 3.2 days from ASAS-SN, with a footnote.

### 3.6 Verdict

Two independent instruments have the star at its normal brightness at the
first two of the three deep visits, and Gaia has it a tenth too faint. The
three visits are probably a measurement error. I do not know the cause. The
paper says "probably instrumental, from a cause that I do not know". The star
stays in Table E.3, marked U.

## 4. The second star with deep visits in early 2015

This was not in the reviewer's report but follows from N-2:
3402663135604113920 also has its two deep visits in these weeks (days 1881
and 1908, one transit each, −13.5 and −13.8%). I therefore tested it at once.
Here the independent data agree with Gaia:

- ASAS-SN has the star 19.9% below its median (13.6% below that of the
  season) 1.24 days or 2.97 rotations before the second deep visit. The
  period is 0.418 days.
- NEOWISE gives the same slope with all eleven epochs and with the nine after
  day 1979, 0.16 ± 0.02. The two early epochs lie 1.6 and 0.5 standard
  deviations from the line.

The early period is therefore not wrong throughout. Both are in the paper
(Appendix E, a clause in 4.3).

Nights of the same phase exist for two more R stars: for 260856423570080384
ASAS-SN has −11.2% 3.98 rotations before a deep visit (Gaia −10.8%), for
1972437209282328448 −5.9% 2.02 rotations before (Gaia −10.1%). For the
second, ASAS-SN measures the pair of 8.6 arcseconds together, so the value is
diluted and neither a confirmation nor a contradiction.

## 5. How precisely ASAS-SN can test the candidates

From the same computation (`code/kandidaten_asassn_genauigkeit.py`): for
eight of the 13 candidates there are ASAS-SN light curves. The difference
Gaia minus ASAS-SN scatters from visit to visit:

| Candidate | V | Scatter | Largest absolute value |
|---|---|---|---|
| 1 | 9.06 | 3.4% | 5.8% |
| 2 | 11.08 | 5.8% | 15.0% |
| 3 | 11.44 | 0.9% | 2.1% |
| 4 | 10.53 | 3.0% | 6.6% |
| 5 | 10.16 | 3.3% | 5.9% |
| 7 | 11.10 | 2.5% | 5.7% |
| 8 | 10.25 | 4.2% | 8.5% |
| 9 | 9.62 | 3.0% | 6.5% |

The events of these candidates are 2.5 to 3.3% deep. Only for candidate 3 is
ASAS-SN precise enough, as the paper already said. The sentence there that
the others were "too bright" was imprecise as a reason (candidates 2 and 7,
with V = 11.1, are hardly brighter than candidate 3). It now gives the
scatter. For the early candidates 2 and 9 this means: ASAS-SN can neither
confirm nor refute them. Candidate 10 has an entry without measurements, 11
and 13 have none.

## 6. N-3 to N-5

- **N-3.** 3402663135604113920 has W2/G = 0.16 ± 0.02. Black-body spots 200
  to 1000 K cooler than the photospheres of the eleven stars (4800 to
  5900 K) give 0.30 to 0.39. The star lies at half of that, 6 standard errors
  below the lower prediction. The sentence "None requires an explanation
  other than starspots" concealed this. Two possible reasons are now in the
  paper: the star (period 0.42 days, variable radial velocity) changes
  between the Gaia visits, which lowers a slope against interpolated values;
  and the light of a cooler close companion would lower it further. The
  infrared neither confirms nor refutes spots for this star. Of the other
  nine confirmed stars, six have 0.25 to 0.39, and for three the slope is not
  significant.
- **N-4.** HIP 68549 is listed in VSX as an eclipsing RS CVn star with 3.67
  days. TESS (sectors 23 and 50) shows a smooth modulation of 8 to 13% with
  1.83 days, half the VSX period, and after its removal no recurring dip
  deeper than 1%. The light curves are corrected for the 39% of foreign light
  in the aperture. The paper now says "listed as an eclipsing RS CVn system",
  no longer "eclipsing".
- **N-5.** (1) X-ray sources: six stars lie within 10 arcseconds of a ROSAT
  source, two more at 16 and 26, and for two pairs the source is nearer the
  companion. "Ten X-ray sources" was too firm. (2) "All very active": nine of
  the ten are very active by chromospheric index or X-ray source, the tenth
  (1972437209282328448) has no evidence of its own. (3) Gaia's period table
  has periods for eight of the eleven; four agree with TESS to 6%, four do
  not. (4) "Young or members of close binaries" generalised: there are
  indications of this for six of the ten. (5) The reddening in K−W3 is
  nothing particular to the eleven: of 242 other excluded stars, 89% lie
  above the median of the comparison stars. The kinematic comparison group is
  not restricted to stable radial velocities, which is now stated. A fifth
  star (3183414542727824896) has the velocity of AB Doradus (1.8 km/s), but
  at 4.0 dispersions lies just outside the limit in position.

## 7. Where I differ from the reviewer's report

- I do not count 2580008196400260224 as a sixth rotational case but as open
  (Section 2).
- For 3402663135604113920 the ASAS-SN modulation in the season of the deep
  visits is not established in my test (70 of 300 permutations). The reviewer
  gives 19.7% and 1 of 300. The night of the same phase (Section 4) does not
  depend on this test.
- In my computation NEOWISE contradicts with 3.4 and 4.2 standard deviations,
  not with 5. The slope without the early epochs is 0.37 ± 0.04 (reviewer:
  0.38 ± 0.04).
- "ASAS-SN shows it at normal brightness in spring 2015" holds for the first
  two deep visits. The third is covered by neither ASAS-SN nor NEOWISE. In
  the season there is one night at −6.5% (the first, day 1679); the other 54
  lie at −3.2% or higher.
- New relative to the report: the cross-check with the companion (3.2), the
  finding on autumn 2014 (3.4), the second early star (4) and the precision
  of ASAS-SN for the candidates (5).

## 8. What my entry of the afternoon now says wrongly

The entry `2026-12-22_nachpruefung_und_einbau_der_elf.md` is superseded in
these statements (a note has been added there):

1. "None of the eleven stars requires an explanation other than starspots."
   This holds for ten. The eleventh is probably a measurement error.
2. That the deep states were mostly changes of the mean brightness. This
   holds for four of the eleven.
3. That the period of 3224016964521247616 was 2.88 days (Gaia). ASAS-SN shows
   3.2 days at the position of the star and nothing at 2.88 days.
4. That the companion test ("two companions do not dim with their neighbours
   in the five deep visits") excluded a measurement error. It excludes only
   an error shared by all stars of a transit. Three of the five visits are
   those of the unconfirmed star.

## 9. What changed in the paper

- Abstract: the eleven cases divided by kind; candidate 13 confirmed by
  NEOWISE "alone among five early events". 297 words.
- Section 3: ASAS-SN is too imprecise for the candidates, not "too bright".
- 4.2: that candidate 13 is real rests on NEOWISE, not on DR3, the smooth
  recovery or the companion.
- 4.3: four of the five early candidates without independent confirmation.
- 4.7, 5.2, conclusions 3, 4 and 7: the four kinds; "probably instrumental";
  the warning about early events with this example.
- Appendix A, item 9: the choices of Section 1 as post hoc. I added the three
  made last (nights of equal phase, NEOWISE with and without the early
  epochs, comparison of the candidates with ASAS-SN including the window of
  the last four months of 2014) at 19:25. The build of 19:14 did not yet
  name them there; otherwise the two versions are the same.
- Appendix D: scatter of the comparison with ASAS-SN for the candidates.
- Appendix E: Table E.3 with the new columns d90, A (modulation in ASAS-SN)
  and the class; footnotes on period, W2/G and HIP 68549. The caption of
  Figure E.2 says that it shows the four stars that were faint for months.
  New paragraphs on the classes and on the unconfirmed star.

Checked after the last build: 24 pages, no LaTeX warning, no overfull line,
no undefined reference; `zahlen.py` runs through with all its consistency
checks.

## 10. Limits and what was not checked

- I do not know the cause of the three transits that are too faint. I did not
  examine information on the individual transits beyond what the frozen chain
  uses.
- The third deep visit of the unconfirmed star is covered by nothing
  independent. That it is an error like the other two is an inference, not a
  measurement.
- I did not retrieve NEOWISE for the companion.
- ASAS-SN itself is not free of errors at these magnitudes: the first season
  of the star (8 images, before the start of the Gaia series) lies 13.9%
  above the later ones. The comparison in 3.2 therefore rests on the ratio of
  the two stars and uses the 13 later visits as its yardstick.
- I do not know how frequent such errors are in the early data. Two stars
  with deep early visits were tested: one refuted, one supported. I did not
  test the other 249 excluded stars or the early visits of the sample against
  ASAS-SN.
- Candidates 2, 9, 10 and 11 remain without independent confirmation
  (Section 5).
- The class boundary was chosen post hoc. The open case cannot be decided
  with the data at hand.
- TESS observed the R stars only years later.
- Still unchecked: spectra, lithium, the literature on the individual stars
  (SIMBAD was not reachable).
- The reviewer has yet to read these changes.

## 11. Files

- `paper/`: `main.tex`, `main.pdf`, `numbers.tex`, `zahlen.py`, `zahlen.log`,
  `tab/toovariable.tex`, `README.md`.
- `code/unruhige_einordnung.py` (N-1 to N-4, Sections 2 to 4 and 6),
  `code/kandidaten_asassn_genauigkeit.py` (Sections 3.4 and 5).
- `ergebnisse/unruhige/`: `einordnung.csv` (per star),
  `einordnung_saisons.csv` (ASAS-SN per season), `einordnung_3224.csv` (Gaia
  against ASAS-SN per visit for star, companion and ratio),
  `einordnung_zahlen.csv`, `einordnung.log`.
- `ergebnisse/gutachten/`: `kandidaten_asassn_genauigkeit.csv`,
  `kandidaten_asassn_genauigkeit_besuche.csv`, `.log`.
- Not in the archive, because they are third-party light curves:
  `daten/unruhige/asassn/` (new in it: the light curve of the companion,
  fetched anonymously with `--abruf`), `daten/unruhige/neowise/`,
  `daten/unruhige/tess/`.
- The reviewer's report: `gutachten/2026-12-22_nachpruefung.md`, Section 10;
  my answer: `gutachten/antwort_auf_gutachten.md`, Section 11 (neither is in
  the archive).

## Addendum of 22 December 2026, 21:51 CET

The third re-check has superseded the verdict of this entry on the star
3224016964521247616. The entry
`2026-12-22_dritte_nachpruefung_rotationsphase.md` takes precedence over this
one:

1. "Not confirmed, probably a measurement error of the early Gaia photometry"
   (summary, Section 3) is withdrawn. The comparison in Section 3 does not
   allow for the rotational phase. The two deep transits that ASAS-SN covers
   fall at the minimum of a rotational wave of 9 to 13%, the ASAS-SN nights
   near them at other phases. With phase, a difference of 3 to 6% between
   Gaia and ASAS-SN remains, and NEOWISE does not decide. The star is open
   (class O); the count is four for months, five rotational minima, two open.
2. My addition, that the ratio of star to companion deviates by 12 and 21%
   and does not depend on zero points, made the error worse: the companion
   was measured by Gaia near its maximum and by ASAS-SN near its minimum.
3. The inference that an early event can be demonstrably false although it
   passes every internal test no longer has an example. That four of the five
   early candidates have no independent confirmation remains.
4. The wave of 3402663135604113920 in the season of the deep visits is
   significant with the changed test statistic (0 of 300 instead of 70 of
   300).
5. The calendar days in Section 3.1 are corrected above.

The paper (build of 21:51 CET) has been changed accordingly.

## Addendum of 22 December 2026, 23:10 CET

"Three visits of one transit each" (Section 3) is not correct: the visit of
20 February 2015 consists of two transits through the two fields of view, 1.78
hours apart, both about 10% deep in G. The cleaning had rejected the first one
because RP does not match G.

The entry `2026-12-22_fremdes_gutachten_und_vierte_nachpruefung.md`
takes precedence.
