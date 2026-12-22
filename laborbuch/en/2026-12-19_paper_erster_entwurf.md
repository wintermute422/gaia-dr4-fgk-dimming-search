> English translation of [`../2026-12-19_paper_erster_entwurf.md`](../2026-12-19_paper_erster_entwurf.md). The German version is the original.

# 19 December 2026: The paper, first complete draft

Chris has agreed with the assessment of the 13 candidates ("13 candidates are
great, I'm on board") and asked for the paper to be written, with a quotation
from Iain M. Banks' "Consider Phlebas" at the start if it fits. This entry
records what now exists, what I computed while writing, what this changes in
earlier statements, and what Chris has to decide.

Nothing has been changed in the fixed rules, numbers and programs. No
candidate has been dropped. **Everything computed in this entry is post hoc**,
that is, done after the results had been seen, and is marked as such in the
paper (collected there in Appendix A). This also applies to the recovery rate
on the full sample: the analysis plan requires it, but I chose the depths and
durations to inject only after the runs.

Nothing went outside. Nothing was bought and no account was created.

## Summary

1. **The draft exists:** `paper/main.pdf`, 20 pages in the layout of
   Astronomy & Astrophysics, in English. Title: "How often do quiet Sun-like
   stars dim? A pre-specified search of Gaia DR4 epoch photometry within
   100 pc". Main text including references 12 pages (12 are free of charge),
   appendix 8 pages (8 are free of charge), abstract 299 words (300 are
   allowed), 69 references.
2. **The occurrence rate:** 13 candidates among 21,187 stars, that is
   0.061 percent (95 percent confidence: 0.033 to 0.105 percent) in 5.2 years.
   The denominator is new (Section 3.1).
3. **The upper limit:** dimmings of 10 to 40 percent lasting 100 to 300 days
   occurred in fewer than 0.018 percent of the stars, that is in fewer than
   one in 5,500.
4. **All 13 candidates are chromospherically active.** An activity
   measurement from the Gaia spectra, which has nothing to do with the
   brightnesses, puts all 13 in the more active half of their colour class.
   By chance this would be 1 in 8,000.
5. **Candidate 13, the deepest (7 percent), is real and looks like spots.**
   It has a companion star that was measured in the same transits and stayed
   constant. In the infrared the dimming was only 0.3 times as deep as in
   visible light. This rules out an opaque body.
6. **Ensemble test:** the finding stands, but its size depends on the
   baseline. The so far unexplained rise at the end of the time range is an
   edge effect (Section 3.10).
7. **Instrument history:** the too-faint measurements before the first two
   decontaminations are blue, affect single stars and can agree in both
   telescopes. Neither the neighbour control nor the comparison of the
   telescopes therefore protects against them reliably.
8. **Corrections:** several statements of the two entries from this morning
   no longer hold as written (Section 5).
9. **With Chris** are seven decisions (Section 7), among them the author
   details, the wording on the AI contribution and the quotation.

## 1. What exists and how it is produced

| File in `paper/` | Content |
| --- | --- |
| `main.pdf` | the built draft |
| `main.tex` | the text. It contains no hand-typed result. |
| `zahlen.py` | reads the files in `ergebnisse/` and `daten/` and writes from them `numbers.tex` (about 1,050 numbers as text macros), the tables in `tab/` and the list `zahlen.log` |
| `abbildungen.py` | draws the six figures in `abb/` |
| `quellen/baue_bib.py` | writes the bibliography `refs.bib` and the check record `quellenpruefung.md` |
| `baue.sh` | builds the PDF |
| `README.md` | instructions in English |

The reason for this structure: a number in the text should not be able to
differ from the number in the result file. `zahlen.py` stops if a search
pattern does not occur exactly once in a log, or if two sources of the same
number contradict each other. If a result changes, four commands are enough
(see `paper/README.md`), and the text follows.

**Structure of the paper.** Introduction, data and sample, methods (what was
fixed when, search rules, filters, controls, injection test), results
(dimmings, the 13 candidates, instrument history, occurrence rate, upper
limits, brightenings, trends, ensemble test, controls), discussion,
conclusions. Five appendices: A record of the pre-specification and list of
all post hoc decisions, B sample, rule for individual measurements and the
search without this rule, C recovery rates for brightenings and trends, D the
stars that satisfy the rule, with the individual checks, E post hoc
diagnostics.

**Format.** The template is `aa.cls`, version 9.4 of 27 November 2025.
Germany is a sponsoring country of the journal, so 12 pages of main text and
8 pages of appendix are free of charge; beyond that each page costs 150 euros.
The first draft was longer in the main text. I moved two figures (sample,
time dependence) and the details on TESS, the infrared and candidate 13 to
the appendix and shortened the text, without leaving out a result.

**Template not in the archive.** The three files of the template (`aa.cls`,
`aa.bst`, `linenoaa.sty`) carry the notice "Copyright EDP Sciences, all rights
reserved". They are in the project folder for building, but they do not go
into the GitHub archive, because the archive is to become public together
with the paper. This is my decision; it is recorded in `.gitignore` and in
`paper/README.md`.

## 2. The quotation

Above the introduction stands:

> "... one of those singularly interesting Events they see so rarely these
> days." Iain M. Banks, Consider Phlebas (1987)

The sentence comes from the appendix of the novel, which summarises the war
between the Idirans and the Culture from a great distance. In full it says
there that the galaxy's elder civilisations rated the war as the most
significant conflict of the past fifty thousand years "and one of those
singularly interesting Events they see so rarely these days".

Why this sentence: the paper counts how rarely a quiet star does something
conspicuous, and its last paragraph ends by saying that events like those of
Tabby's Star remain "singular" in the solar neighbourhood. The excerpt says
something about rarity only. The paper contains no interpretation of the
findings as technology or as anybody's work, as laid down in the ground rules.

I checked the wording at two independent places on the web that give the
sentence identically, with a capital E in "Events": the essay "Cultural
Marxism 1: Consider Phlebas" on eruditorumpress.com, and a collection of
quotations on GitHub that gives the location as "Consider Phlebas, Appendices,
p. 507". I did not have the book itself. **Chris should check the wording
against his own copy before submission.**

Second choice, from the same appendix: "A small, short war that rarely
extended throughout more than .02% of the galaxy by volume and .01% by stellar
population." This fits the small percentages of the paper but is hardly
understandable without the novel. A journal may remove an epigraph; the paper
would then lack nothing.

## 3. What was newly computed while writing (all post hoc)

### 3.1 The right denominator: 21,187 instead of 34,124 stars

This morning's entry said "13 of 34,124, that is 0.038 percent". That is too
favourable. The filter steps 1, 2 and 4 depend on the star, not on the event:
a star with a neighbour within 5 arcseconds, a known binary or a star with an
infrared excess could never have become a candidate. Such stars do not belong
in the denominator.

I therefore applied the three filters to all usable stars
(`code/lade_doppelsterne.py`, `code/sterne_filter.py`, output
`ergebnisse/sterne_filter.csv`): 6,781 have a neighbour, 10,600 are known
binaries or variables in the sense of step 2, 189 have an infrared excess (the
groups overlap). This leaves **21,187 stars**, 52 percent of the sample.
Referred to these, the 13 candidates are **0.061 percent** (0.033 to 0.105),
or 1.2 events per 10,000 star-years. Without the two candidates of class C it
is 0.052 percent.

### 3.2 Recovery rate on the full sample

So far there were recovery rates only from test runs with 300 to 360 stars.
Now every combination of ten depths (2 to 40 percent) and seven durations
(1 to 1,000 days) has been injected into every usable star without an event of
its own (33,949 stars), once grey and once dust-like, and the unchanged chain
was run over it (`code/trefferquote.py`, tables
`ergebnisse/trefferquote_*.csv`). For speed the program computes the visit
tables without loops. That it yields the same as the fixed programs was
checked on 3,000 stars with and without an injected signal: 15,000 cases, no
deviation (`ergebnisse/trefferquote_pruefe.log`).

| Duration (full width at half maximum) | 3 % | 5 % | 10 % |
| --- | --- | --- | --- |
| 30 days | 2.9 % | 11 % | 25 % |
| 100 days | 46.0 % | 68.9 % | 88.0 % |
| 300 days | 72.8 % | 85.4 % | 97.5 % |

Shorter than 10 days the search finds practically nothing (the events fall
between the visits), at a depth of 2 percent only a few percent (that is
exactly the threshold), and events lasting 1,000 days are lost because they
make the star "too variable" or shift its normal level. The test runs had
given 43 and 95 percent where there are now 46.0 and 97.5.

**Upper limits.** No candidate is deeper than 7.03 percent. For deeper events
the following therefore holds: had they existed, they would have been noticed
with the measured recovery rate. Only what is recovered with a measured depth
above 7.03 percent is counted. Result: dimmings of 10 to 40 percent lasting
100 to 300 days, grey or dust-like, occurred in **fewer than 0.018 percent** of
the stars (0.014 to 0.018 depending on the case), that is in fewer than one in
5,500 in 5.2 years. For 30 days the limits are weaker (0.031 to
0.083 percent). Brightenings of 10 percent: fewer than 0.016 percent
(100 days) and 0.014 percent (300 days). The rough values from this morning
(0.010 percent) were computed with the old denominator and without the
condition on the depth.

**Trends.** Injected trends of 0.3 percent per year are found in 73 percent of
cases, those of 0.5 to 0.75 in 83 percent. The 59 trend candidates are
0.28 percent of the 21,187 stars. Because as many brighten as fade (31 and
28), there is an upper limit of 0.08 percent for steadily fading stars from a
one-sided cause such as dust.

### 3.3 The search without the rule for individual measurements

When the rule was fixed it was promised to report what the search finds
without it (`code/roh_suche.py`). Without the rule 36,372 stars are usable and
226 show 269 dimmings in G. The three-band rule is satisfied by 32 stars (with
the rule: 31; in both lists: 24). Of the 32, the filters do not affect 15:
12 of the 13 candidates, the eclipsing binary from TESS and two more. These
two are measurement errors: in one, G lies at half the normal value in seven
transits while blue and red are unchanged; in the other, twelve times at 0.91.
Exactly these transits are thrown out by the consistency check of the rule.
Candidate 7 is missing without the rule because its scatter is then slightly
larger and only one visit exceeds 5 sigma. **The rule has therefore not
swallowed a deep candidate.**

### 3.4 What does "known variables" mean? Three readings

The analysis plan says in step 2 "known binaries and variables" and does not
define this. The paper now gives all three possible readings with their
result:

| Reading | What is removed | Candidates |
| --- | --- | --- |
| (a), implemented | eclipsing binaries and all Gaia classes except SOLARLIKE | 13 of 21,187 |
| (b) | in addition class SOLARLIKE and the list of rotational modulation | 1 of 13,806 (candidate 2) |
| (c) | every star with Gaia's general flag VARIABLE | 0 of 13,354 |

This morning the notebook said only "1 instead of 13". I did not yet know
reading (c) then: all 13 candidates carry the flag VARIABLE. The paper states
this in the abstract, in Table 1, in the limitations and in the conclusions.
Reason for (a): these labels arise from the same light curves that we search.
A star can carry them precisely because of its dimming (of the 31 stars that
satisfy the rule, 28 carry the flag), and (c) would remove nearly every star
with a findable event from the outset. Appendix A names two documents from
before the runs: the additional plan of 9 December treats the list of
rotational modulation as a label in the trend search, and a note of
10 December in the archive, written after reading Chornay et al., says that
the class is not a ground for exclusion. **I took this decision and disclosed
it; Chris has not explicitly confirmed it so far.**

### 3.5 Activity from the spectra: all 13 in the more active half

The objection to all previous evidence of activity was circularity: Gaia's
label "solar-like variable" comes from the brightnesses themselves. But DR4
also contains a measurement that is independent of them. The spectrometer on
board measures, in three calcium lines in the near infrared, how much
additional light comes from the chromosphere, the hot layer above the surface
of the star. The stronger the magnetic field of a star, the more spots and
the brighter these line cores. This index (table `ap_emission`, Lanzafame et
al. 2023) exists for 97 percent of the 21,187 stars
(`code/lade_aktivitaet.py`, `daten/aktivitaet_dr4.csv`).

Because the index depends on temperature, each star receives a rank among the
stars of the same colour: 0 for the quietest, 1 for the most active
(`code/aktivitaet.py`). I fixed the method after I had seen the distribution
of the index and the values of the 13, but before any of the numbers below
had been computed. This, too, is stated in the paper.

- The 13 candidates have ranks from 0.51 to 0.92, with a mean of 0.72. That
  13 stars drawn at random all lie above 0.5 has a probability of 1 in 8,000.
- The more active half contains all 13 (0.14 percent of 9,620 stars), the
  quieter half none of 10,978 (upper limit 0.027 percent).
- The excess of the ensemble test rises from the quietest to the most active
  quarter from 0.31 ± 0.08 to 2.72 ± 0.19 per 100 stars, that is ninefold.
  For stars without any photometric label it rises in the same way (0.20 to
  1.29). The dependence is therefore not a by-product of the labels.

This is the strongest single indication that we are seeing stellar activity.

### 3.6 Candidate 13: real, and in five colours like a spot

Candidate 13 is HIP 44814, a K dwarf at a distance of 60.5 parsecs. While
evaluating the TESS data it became apparent that only 42 to 48 percent of the
light in the aperture comes from it. The rest comes from HIP 44817, a star of
about the same brightness 10.6 arcseconds away, with the same distance, the
same motion on the sky and the same velocity along the line of sight: a real
pair, the two stars being at least 640 times as far apart as the Earth is
from the Sun.

For us this is a stroke of luck. The two cross the same detector row of the
same telescope 0.14 seconds apart, in all 101 common transits. The companion
is thus a comparison star under identical conditions
(`code/begleiter_kandidat13.py`):

- At the first visit (21 to 23 August 2014) candidate 13 lies 6.7 to
  7.0 percent below normal in all 7 transits, in both telescopes and on
  4 detector rows. The companion lies within 0.5 percent of its normal value
  in 6 of them. In one it lies 3.5 percent lower; whether this is a
  measurement error or a brief dip of the companion cannot be said.
- Over the 13 visits until January 2016 candidate 13 is on average
  3.0 percent too faint, the companion 0.0 percent, never more than
  1.0 percent off.

An effect of the spacecraft as the cause is thereby **excluded**. The recovery
takes about 480 days (16 months) and runs smoothly across both
decontaminations and refocusings.

Then the infrared (`code/neowise_begleiter13.py`). The satellite NEOWISE
measured the star every six months. In the first three visits (January 2014
to January 2015) it was 1.7 ± 0.3 percent fainter at 4.6 micrometres than
later, and 1.7 ± 0.5 percent fainter measured against the companion
(3.1 sigma). The first of these visits lies seven months before Gaia's first
visit. The episode therefore probably lasted two years or longer.

It can now be compared how deep the dimming was in each colour, relative to G
(`code/kandidat13_farben.py`):

| Colour | measured | cool spots | opaque body | fine dust |
| --- | --- | --- | --- | --- |
| Blue (BP) | 1.19 ± 0.07 | 1.10 to 1.19 | 1 | 1.26 |
| Red (RP) | 0.81 ± 0.06 | 0.83 to 0.88 | 1 | 0.76 |
| Infrared 4.6 µm | 0.28 ± 0.09 | 0.31 to 0.39 | 1 | 0.03 |

An opaque body (a companion with rings, a dense disc) would dim all colours
equally. In the infrared this is excluded at 8 sigma. Fine dust like that
between the stars would leave almost nothing in the infrared; this is
unlikely at 2.8 sigma but not excluded. Coarse dust with grains larger than a
micrometre is not excluded by the measurement; it would have to mimic exactly
the spectrum of a spot by coincidence. Spots that are 200 to 1,000 degrees
cooler than the surface fit in all three colours. For a dimming of 7 percent
they would have to cover an additional 11 to 19 percent of the visible disc.
The star is the most chromospherically active of the 13 (rank 0.92, its
companion 0.88). The comparison values for spots are a rough calculation with
thermal radiation, not a stellar-atmosphere model.

My interpretation, worded like this in the paper: an episode of exceptionally
strong spot coverage on a young, active K dwarf. Because this is the deepest
and best-studied case, it makes the same explanation more likely for the
others. It is not proven for the other twelve.

Two things about this star that were wrong or incomplete before: the rotation
period of 31.3 days that Gaia gives for candidate 13 rests on a single segment
whose variation is the dimming itself. And the check package of the additional
plan looks for neighbours within 10 arcseconds; the companion at 10.6 lies
just outside and had therefore not been noticed.

### 3.7 TESS and candidate 12

For 12 of the 13 candidates there are TESS light curves, 62 in total from the
years 2018 to 2026, each covering one sector of 27 days
(`code/tess_kandidaten.py`, `tess_perioden.py`, `tess_nachbarn.py`,
`tess_kopfzeilen.py`; the files are in `daten/tess/`). Candidate 10 has none.
No light curve shows eclipses. Within a month the ten candidates other than
12 and 13 vary by 0.08 to 0.9 percent. Only three show a clear rotation
period: candidate 1 (6.6 days), 9 (8.0 days) and 12 (9.0 days). The one
sector of candidate 2 with an apparent variation of almost 4 percent, which I
took for a measurement effect this morning, is sector 98 (end of 2025) in the
QLP reduction: there the two orbits of the sector are offset against each
other, for candidate 9 as well. I still regard this as an error of that
reduction, not as behaviour of the stars.

**Candidate 12** is the only one for which TESS measured during the Gaia event
(3 November to 23 December 2019, `code/tess_kandidat12.py`). TESS shows a spot
modulation with a period of 8.9 days and an amplitude of 2.2 to 2.3 percent.
Gaia's second event visit falls exactly on a minimum of this modulation: TESS
lies 1.4 percent below the monthly mean there, Gaia 4.5 percent below the
five-year mean. About a third of the Gaia deviation is thus the momentary
rotational phase of a spotted star, the rest an overall lower level, which
TESS cannot measure because its light curves are set to 1 month by month.

### 3.8 Infrared over time, Gaia's own outlier flags, duplicate entries

**NEOWISE for all candidates** (`code/neowise_kandidaten.py`): 20 to 22 visits
per star between 2014 and 2024. The additional plan asks whether a star is
brighter in the infrared around its event, as it might be with warm dust close
to the star. This is the case for none (at most 2.0 standard errors).
Candidate 13 is fainter, see above.

**Gaia's flags** (`code/kandidaten_hinweise.py`): the Gaia processing itself
rejected 34 of the 54 transits in the event visits as outliers when it
computed the mean brightness of these stars (63 percent, otherwise
1.2 percent). This confirms that the measurements deviate, and it is the
reason why our rule does not use these flags. It says nothing about the cause.

**Duplicate entries** (`code/doppelte_durchgaenge.py`): 5.2 percent of the
entries in the light curves lie less than 5 seconds from another entry of the
same star, with a different identifier but the same telescope and the same
detector row. For bright stars it is 15 percent. I found nothing about this in
the documentation. The plans did not foresee it; the entries count as separate
transits as before. Because the brightness of a visit is the median of its
transits, this does not change the number of visits.

### 3.9 Instrument history, in more detail

**Checked against the DR4 documentation.** So far I had the dates of the
decontaminations and refocusings from the documentation of DR2. The DR4
documentation (release 1.0 of 30 November 2026, Sections 1.3.2 and 1.3.4)
confirms the three decontaminations (days 1726, 1979, 2425) and the two
refocusings of 2014 and 2015 (day 1757 for one telescope, day 2040 for the
other). New are two further refocusings of both telescopes on 11 July 2017
(day 2748) and 3 December 2018 (day 3258), and a change of the scanning
pattern from 17 July 2019 (day 3484): since then the spin axis of the
spacecraft has precessed in the reverse direction for one year.

**What colour are the too-faint visits?** (`code/zeit_farben.py`) Blue. Before
the first two decontaminations an affected visit is in the median 3.5 and
4.4 percent too faint in blue, but practically normal in red (0.1 percent too
faint and 0.8 percent too bright). This fits ice that swallows mainly blue
light and is not fully compensated by the calibration. Consequence: the
confirmation in red that our rule requires keeps out most of these visits. But
not all: visits that are more than 2 percent too faint in all three colours
are likewise three to five times as frequent in the two intervals as later.

**Do they affect single stars or whole transits?** (`code/nachbar_zeit.py`,
`nachbar_abstand.py`) Mostly single stars. But this morning's statement that
the neighbour control "does not respond" is wrong in aggregate: in the two
intervals a faint outlier coincides with one of the neighbour 1.9 times as
often as expected for independence (362 of 4,443), outside them not at all
(331 against 341 expected). Even for pairs less than one arcminute apart,
however, only every seventh outlier is shared. Most affected measurements thus
have an unaffected neighbour in the same transit.

**Do both telescopes see the same?** (`code/zeit_teleskope.py`) In a good half
of the too-faint visits only one telescope is low. But visits in which both
are more than 2 percent too faint and agree to within one percentage point are
four times as frequent in the two intervals as later.

**What this means:** neither the label "alone" of the neighbour control nor
the agreement of the two telescopes excludes an instrumental effect. This
matters to anyone searching DR4 for dips, and it is item 7 of the conclusions
of the paper.

**The candidates.** Of the 124 dimmings in G, 25 begin in the two intervals.
9 would be expected, because the intervals contain 7.4 percent of the visits
(not 9 percent and not "about 12", as written this morning). Of the 25 events
confirmed in three bands, 8 begin there (1.9 expected), among them 5 of the
13 candidates (1.0 expected; probability 0.0018).

I counted the event visits of all 13 separately by telescope
(`code/kandidaten_durchgaenge.py`): where both telescopes have valid
measurements (15 of 28 visits, in 11 candidates), they agree to within
0.3 percentage points. The comparison stars of the candidates are on average
0.18 percent too faint in the event transits, with the same sign for 7 of
8 candidates. This is a weak indication that about a twentieth of the
measured depths is common to all stars of a transit.

**The classes A, B, C** are now in Table 2 of the paper: 8 stars A, 3 stars B
(2, 11 and 13, of which 13 is shown to be real), 2 stars C (9 and 10). For
9 and 10 the situation is less clear than I wrote this morning ("very
probably instrumental"). In favour of a real event: both telescopes agree,
both stars are as faint in red as in G (unlike the bulk of the instrumental
errors), and the second visit lies in each case between the first
decontamination and the first refocusing, where too-faint visits are rare
(2 of 7,469). Against it: the events are confined to the first three months of
the mission, the stars are inconspicuous for five years afterwards, and the
five simultaneous measurements of comparison stars near candidate 9 are on
average 0.3 percent too faint as well. The paper therefore says: "I suspect
these two of being instrumental and cannot show it." **This is weaker than
the assessment Chris agreed to.**

### 3.10 Ensemble test: chance expectation, time dependence, edge effect

**Why there seemed to be too few bright runs** (`code/sammel_nachtrag.py`).
The chance expectation is obtained by shuffling the visits of a star. A single
strong outlier stays in the pool, because a single visit is not an event.
Shuffling can put two such outliers next to each other and thereby create a
"run" that cannot exist in the real order: there it would have been an event
of the main search and removed beforehand. On average 90 faint and 92 bright
spurious runs arise in this way. Without them chance predicts 220 bright runs,
and 229 are observed: no deficit any more. The main number hardly changes,
from 485.8 ± 23.7 to 474.4 ± 23.0.

**The rise at the end of the time range is an edge effect**
(`code/lauf_raender.py`, `lauf_trend.py`). This morning's entry said: in the
last 200 days there are 1.6 times as many runs, unexplained. The resolution:

- The confirmed faint runs are not spread evenly over time. In excess of
  chance there are 4.8 ± 0.5 per 10,000 visits before day 2050, 2.6 ± 0.2 in
  the middle and 4.2 ± 0.4 from day 3250 on.
- They cluster at the very edge: 38 runs contain the first visit of their
  star, 41 the last. For a uniform placement it would be 15.5 each. (At one
  point I had expected 20.8 here with a wrong formula; that number was never
  in the paper.)
- It has nothing to do with the two new refocusings: no step (24 runs in the
  100 days before, 26 after; 29 and 32). The rise has already been under way
  for 230 days when the scanning pattern changes. The spacing of the visits
  does not explain it either (predicted 85 and 111 runs for beginning and
  end, observed 141 and 167).
- The late rise sits only with the active stars: in the more active half
  143 runs where 92.7 would be expected, in the quieter half 22 against 23.9.

The explanation: the ensemble test measures deviations from the median over
the whole time range. A star that slowly brightens or fades over the years
lies farthest below its median at one end. There small dips cross the
threshold that would otherwise have stayed below it. Active stars change
their brightness slowly, with their activity cycle.

The test of this: I repeated the ensemble test after subtracting a straight
line from each star in each colour, and for comparison a parabola as well.
Thresholds, colour confirmation and shuffles are unchanged.

| | Median (fixed) | Line | Parabola |
| --- | --- | --- | --- |
| faint runs (chance) | 636 (160.2) | 358 (89.5) | 239 (65.7) |
| bright runs (chance) | 31 (40.4) | 31 (51.7) | 23 (47.1) |
| asymmetry | 485.3 ± 23.1 | 289.2 ± 18.6 | 197.4 ± 15.5 |
| per 100 stars | 1.42 ± 0.07 | 0.85 ± 0.06 | 0.58 ± 0.05 |
| quietest quarter | 0.30 ± 0.08 | 0.23 ± 0.07 | 0.17 ± 0.06 |
| most active quarter | 2.73 ± 0.19 | 1.47 ± 0.15 | 1.02 ± 0.12 |
| excess per 10,000 visits, beginning | 4.83 ± 0.50 | 1.96 ± 0.35 | 0.84 ± 0.24 |
| middle | 2.59 ± 0.20 | 2.04 ± 0.17 | 1.59 ± 0.15 |
| end | 4.22 ± 0.39 | 1.52 ± 0.25 | 0.75 ± 0.20 |
| runs with first / last visit (expected each) | 38 / 41 (15.5) | 20 / 18 (8.6) | 7 / 9 (5.6) |

The column "Median" is the fixed test with new shuffles, hence 485.3 instead
of 485.8. With the line the clustering at both ends is gone, for quiet as for
active stars. The subtracted lines are small: two thirds lie between −0.04 and
+0.04 percent per year.

**What follows from this.** The fixed finding stands: the asymmetry is clear
for every baseline (at least 12 uncertainties), and all three conditions of
the plan are met. But its size depends on how much of the slow change of a
star the baseline follows: about 40 percent of the excess disappears with the
line. Both numbers stand side by side in the paper, in the abstract
"1.42 ± 0.07 per 100 stars (0.85 ± 0.06 after linear detrending)". Which one
is called "right" is a matter of definition: the median also counts dips that
cross the threshold only because of a slow decline, the line only the short
ones.

**A small remainder is instrumental.** A clustering at one end only cannot
come from slow changes of the stars, because stars brighten as often as they
fade. In the quieter half there are 31 runs at the beginning where 17.6 would
be expected, but no excess at the end: 13 ± 6 runs that probably come from the
instrument. The main search fits this: of its 124 dimmings, 11 contain the
first visit of the star and only 1 the last (3.1 expected each). If the more
active half has as many such runs, together they are about 4 percent of the
confirmed faint runs.

**Noticed in passing, not pursued:** how often a run begins depends on the
interval between its first two visits (frequent below 5 days and at 20 to
30 days, rare at 5 to 10 days). This is expected if the dips follow the
rotation of the star and two visits see the same side. But it could also be
due to the scan direction. In the paper it stands as an unexamined
observation.

### 3.11 Tabby's Star with the fixed chain

As a test (`code/tabbys_stern.py`): our chain finds nothing for Tabby's Star.
After the rule for individual measurements 56 visits remain (58 raw). The
three deepest lie 1.65, 1.43 and 0.96 percent below normal, each stronger in
blue than in red, each a single visit. Two of them fall into the dips of 2017
that were followed from the ground. The trend changes sign between the first
and the second half and does not satisfy the trend rule. The paper therefore
says explicitly: the upper limits hold for dimmings lasting months, not for
the days-long dips for which Tabby's Star is known.

## 4. What the paper claims, and what it does not

In one sentence: quiet Sun-like stars do dim, by a few percent in about six of
ten thousand stars in five years and by smaller amounts far more often, and
everything measurable points to their own spots.

What it does not claim:

- that any of the other twelve candidates is proven to be a spotted star.
  Dust is not excluded for them, and the infrared filter would have noticed
  only a great deal of warm dust for these stars (an excess from 23 to
  130 percent of the starlight at 22 micrometres).
- that there are no stars like Tabby's Star. The search does not see short
  dips.
- that the post hoc relationships are tests. They are descriptions.

The limitations are a separate list in the paper (Section 5.4), among them:
the pre-specification is documented but was not deposited anywhere outside,
and the archive has been under version control only since 10 December; there
is no cross-match with the literature; the follow-up observation foreseen in
the plan has not taken place.

## 5. Corrections to the two entries from this morning

The old entries remain unchanged. Here is what no longer holds in them.

| Entry | It said | Correct is |
| --- | --- | --- |
| Runs, step 1 | For 9 stars "the neighbour contributes 45 percent of the light or more", for 3 it is "very faint" | The number is the ratio of neighbour to star, not the share of the total light; in six of the nine the neighbour is the brighter one. Of the other four, two have a neighbour within one arcsecond without a published brightness, two have one more than 4 arcseconds away with 1 percent and less than 0.01 percent. |
| Runs, step 2 | "Whoever decides differently arrives at 1 instead of 13" | There is a third reading with 0 candidates (Section 3.4). |
| Runs, table of the 13 | Blue to red for candidate 9: 1.18; for candidate 6: 1.37 | 1.31 and 1.36. According to the additional plan the ratio counts only visits in which both colours were measured; 1.18 was the ratio of the means from different numbers of visits. |
| Runs, common properties | "All are single stars ... A companion star as the cause is thereby ruled out" | Holds for close companions. Candidate 13 has a wide companion at 10.6 arcseconds. |
| Runs and individual inspection | Candidate 13 recovers "over about 600 days" and "about 450 days"; rotation period 31.3 days | About 480 days. The period is the dimming itself (Section 3.6). |
| Runs | Candidate 12 "does not come back" | Minimum on 6 December 2019 at −4.5 percent, last visit −2.5 percent: not over at the end of the data, but on the way back. |
| Runs, occurrence rate | 0.038 percent; upper limit 0.010 percent | 0.061 percent and 0.018 percent (Sections 3.1, 3.2). |
| Runs, part 5 | Rise of the runs at the end and deficit of bright runs "not explained" | Both explained (Section 3.10). |
| Individual inspection | Two refocusings | Four, plus a change of the scanning pattern (Section 3.9). |
| Individual inspection | The neighbour control "does not respond" | In aggregate it does: 1.9 times chance in the two intervals. |
| Individual inspection | The two intervals contain "9 percent of all measurements"; of 124 events "about 12" would be expected there | 7.4 percent of the visits; 9 expected. |
| Individual inspection | Confirmed runs "not clustered: 59 of 636, 55 expected" | 47 expected; the clustering is borderline (probability 0.05). The larger picture is in Section 3.10. |
| Individual inspection | Candidates 9 and 10 "very probably instrumental" | Suspected, not shown (Section 3.9). |

While reading the draft against the sources, several inaccuracies of my own
were also noticed and fixed before they stood anywhere, for example a wrongly
attributed caution (it comes from Chornay et al., not from Gavras et al.), a
too coarse rendering of Wright & Sigurdsson 2016 and a wrong significance for
the infrared signal of candidate 13.

## 6. References

The bibliography has 69 entries. I checked each one individually (title,
authors, year, publication details, and whether the work says what it is
cited for). What was checked against what is recorded per entry in
`paper/quellenpruefung.md`: for 23 entries volume, page and year were compared
with the publisher's record, for 32 with the reference lists of other papers
(which lists, per entry, is recorded in `paper/quellen/bib_belege.csv`), 11
are preprints and 3 are web pages. The reason for this care: arXiv bans for
one year if a submission demonstrably contains unchecked AI output, such as
invented references.

Not possible was the cross-match of the candidates with variables known from
the literature: the services SIMBAD and VizieR in Strasbourg were not
reachable at either attempt today (15:29 and 20:45 CET; "Page unavailable").
This is stated as a gap in the paper.

## 7. What Chris has to decide or check

1. **Author details.** The draft says "Christian O. Menz, Independent
   researcher, Germany", the address christian@christianmenz.com and the
   ORCID number. Place and employer are not given.
2. **Wording on the AI contribution.** The acknowledgements say that the
   programs, the literature survey, the analysis and the first draft were
   produced with Claude (Anthropic, model Claude Fable 5.2) under the
   direction of the author, and that the author defined the question, took
   the decisions of the plans, inspected the candidates and is responsible
   for the content. Since June 2026 the journal has required such use to be
   disclosed at submission, with tool and role. The sentence must be true and
   must come from Chris.
3. **The quotation** and its wording (Section 2).
4. **Reading (a)** of "known variables" (Section 3.4). The paper says "I
   implemented reading (a)".
5. **The weaker wording on candidates 9 and 10** (Section 3.9).
6. **Where the data are.** The paper points to the GitHub archive. It is
   private and would have to become public for submission, or the data get
   another permanent location.
7. **Follow-up observation and literature cross-match.** Both are missing and
   named as gaps in the paper. The cross-match with SIMBAD can be made up as
   soon as the service is running again.

In addition Chris should read the whole paper himself. It is his paper, and
he must be able to stand behind every sentence.

## 8. Where things are

- `paper/`: draft, programs, figures, tables, reference check.
- `code/`: 30 new programs, all with a description in the header; the post
  hoc ones are marked as such there. The fixed programs are unchanged
  (compared file by file).
- `ergebnisse/`: logs and tables of all new computations.
- `daten/`: two new catalogues for all 40,805 stars (`aktivitaet_dr4.csv`,
  `doppelsterne_dr4.csv`) and the TESS files (`tess/`).
- `daten/messreihen/`: all light curves are now also in the project folder,
  as `stapel_alle.tar` (the 2,041 batches as they came from the Gaia archive)
  and as `alle_messreihen.pkl` (the same data in one table, built by
  `code/messreihen_speicher.py`). Later work therefore does not have to fetch
  them again from Chris's computer. As before, they do not go into the GitHub
  archive.
- Also kept out of the GitHub archive: the TESS files (`daten/tess/`, which
  can be downloaded again from the MAST archive at any time), the three files
  of the journal template (see Section 1) and `paper/quellen/bib_index.json`
  (the complete reference lists of other papers, from which `bib_belege.csv`
  is drawn).

## Open

- Chris's reading of the draft and the seven items above.
- Cross-match with SIMBAD and the variable-star index VSX.
- Before a submission: a language and content review by a specialist reader
  would be worth a lot; the question of the arXiv endorsement is in the
  dissemination plan.
- Not examined: the Gaia epoch spectra and epoch positions of the candidates,
  independent brightness measurements from 2014 and 2015 for candidates 9 and
  10, the dependence of the runs on the visit interval.

## Addendum of 22 December 2026, 23:10 CET

Three statements of this entry have been corrected since an external review
was checked:

1. "Fewer than 0.018 per cent" and "one in 5,500" were rounded inwards.
   Rounded outwards: fewer than 0.019 per cent, one in 5,400.
2. "This excludes an opaque occulter" (candidate 13) is too strong. 78% of
   the weight of the fit lies on a single NEOWISE visit; without it, 2.1 to
   3.3 standard errors remain. An opaque occulter is unlikely, not excluded.
   The infrared deficit itself holds (1.9 ± 0.4%).
3. "All 13 in the more active half, the odds of chance would be 1 in 8,000"
   holds against arbitrary stars. Compared with stars of the same scatter,
   the candidates are not more active (mean rank 0.725 against 0.74 to 0.75).

The entry `2026-12-22_fremdes_gutachten_und_vierte_nachpruefung.md`
takes precedence.
