> English translation of [`../2026-12-19_eigentliche_laeufe.md`](../2026-12-19_eigentliche_laeufe.md). The German version is the original.

# Lab notebook, 19 December 2026: The real runs on all 40,805 stars

## Occasion

Since 18 December, 19:06 CET, all 2,041 batches are downloaded. On 19 December
Chris released the real runs and asked for an analysis as exact and deep as
possible, also watching for relationships that only show up now.

This entry therefore separates strictly:

- **Parts 1 to 4: according to plan.** Main search, additional searches,
  additional plan 2 and the filter steps, with the fixed rules and numbers,
  unchanged.
- **Part 5: post hoc.** Everything that was only asked after seeing the
  results. That is description, not a test, and has to be declared as such in
  the paper.

From this run on, individual stars of the sample are visible. Before, none
was.

## Summary

1. **Main search.** 31 stars meet the rule (dimming above 2 percent, at least
   two visits, visible in three colours or not checkable). After filters 1 to
   4, 14 remain. One of them, the deepest, is an eclipsing binary according to
   TESS. **13 candidates** remain: quiet G and K dwarfs that became 2.5 to
   7 percent darker over weeks to months.
2. **These 13 look like stellar activity, not like dust.** In the blue they
   are on average 1.4 times as strong as in the red (fine dust: 1.66, spots:
   roughly 1.2 to 1.4), Gaia lists 12 of 13 as solar-like variable, several
   show more than one dip. This is proven for no single star. Step 5
   (cross-check, joint individual inspection) is not yet complete.
3. **Brightenings: none.** All 14 stars that meet the rule are close pairs of
   stars for which Gaia sometimes measures one and sometimes both.
4. **Trends:** 100 stars meet the rule, 59 after the filters, of which 28
   darker and 31 brighter. Equal numbers in both directions: according to the
   additional plan this speaks for activity or measurement effects, not dust.
5. **Ensemble test: a finding.** All three conditions are met. There are
   486 ± 24 more weak dimmings confirmed in three colours than brightenings,
   relative to chance.
6. **Post hoc:** this excess follows every sign of stellar activity I could
   check (Gaia classification, activity cycle, star colour) and is almost
   absent in the hottest stars and in stars above the main sequence.
7. **Neighbour control:** not a single event of the main search is shared by
   neighbours measured at the same time.

## 1. What was run

| Run | Program | Output |
| --- | --- | --- |
| Main search and additional searches Z1 to Z3 | `zusatz_lauf.py` | `ergebnisse/zusatz_sterne.csv`, `zusatz_ereignisse.csv`, `zusatz_trends.csv` |
| Additional plan 2 (A, B, C, E) | `zusatz2_lauf.py` | `ergebnisse/zusatz2_*.csv` |
| Filter steps 1 to 4 | `kandidaten_pruefung.py` (new) | `ergebnisse/kandidaten_*.csv`, `ergebnisse/gaia_eintraege/` |

The search programs are unchanged. The verbatim outputs are in
`ergebnisse/zusatz_lauf.log` and `ergebnisse/zusatz2_lauf.log`. Computed in
the cloud with the light curves from Chris's computer.

**Sample.** 40,805 stars downloaded. Of these, 5,898 have fewer than 30
visits after the rule for individual measurements, and 783 vary permanently
by more than 2 percent. **Usable: 34,124.**

**Effect of the rule for individual measurements.** Without it 36,372 stars
would have been usable, with 226 dimming and 299 brightening stars. With it
there are 116 and 60.

## 2. Main search: dimmings

| Step | Stars |
| --- | --- |
| Usable | 34,124 |
| Dimming by the rule in G | 116 (124 events) |
| of these visible in three colours | 25 |
| of these not checkable (blue or red missing in the event) | 6 |
| of these not visible in blue or red, so rule not met | 93 events |
| **Rule met** | **31** |
| after step 1: no Gaia neighbour within 5 arcseconds | 18 |
| after step 2: no known binary or variable | 14 |
| after step 4: no infrared excess | 14 |
| after TESS (steps 3 and 5): no eclipsing binary | **13** |

**On step 1.** Literally as planned: any Gaia neighbour within 5 arcseconds.
13 stars drop out. For 9 of them the neighbour contributes 45 percent of the
light or more, and the light curves visibly jump between two levels. For one
it is 1 percent, for 3 the neighbour is very faint (below 0.1 percent). They
are labelled in `kandidaten_verdunkelungen.csv` and have not disappeared.

**On step 2.** Four stars drop out: two eclipsing binaries according to Gaia
(455772347387763840, 3899219736513734528), one with an orbital solution
(1559952673328183680), one listed as a pair (1090016833772307072). Two
decisions of the implementation that I disclose here:

- Gaia's class "solar-like variable" (SOLARLIKE) and the list of rotational
  modulation were **not** removed as "known variables" but labelled. Reason:
  they come from the same light curves, a star may be listed there because of
  its dimming, and they affect a third of the sample (13,708 stars). The
  additional plan treats the spot list the same way for the trends. Deciding
  otherwise gives 1 instead of 13 candidates.
- The SIMBAD catalogue was not reachable on 19 December ("Page unavailable").
  The comparison with previously known variables is therefore still missing.

**On step 4.** Of the 14, 9 have no excess and 5 are not checkable (infrared
measurement unusable). None has an excess.

**On steps 3 and 5: TESS.** The deepest candidate (6162611426413334400,
G = 8.9, two visits 26.0 days apart at 10 and 23 percent below normal,
colourless) is an eclipsing binary. In three sectors TESS shows eclipses
26 percent deep every 2.897 days (orbital period 5.795 days, both eclipses
equally deep). 26.0 days is almost exactly nine of these intervals, which is
why Gaia hit an eclipse twice in a row. Gaia does not list it as an eclipsing
binary. Figure: `ergebnisse/tess_bedeckungsstern_6162611426413334400.png`.
For the search this is a good result: the rule finds real dimmings, and the
cross-check recognises the ordinary explanation.

### The 13 remaining candidates

| Gaia DR4 | G | Temperature | Depth | Blue / red | Neighbour control | Gaia: SOLARLIKE | Gaia: rotational modulation |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 5615710563195818880 | 9.2 | 5,880 K | 2.5 % | 1.33 | alone | yes | yes (7.9 d, cycle 677 d) |
| 4810233977042500864 | 10.8 | 4,750 K | 2.5 % | 1.45 | not checkable | no | no |
| 5162104361086822912 | 11.2 | 4,850 K | 2.6 % | not checkable | not checkable | yes | no |
| 3123914505352843648 | 10.3 | 5,410 K | 2.6 % | 1.32 | not checkable | yes | no |
| 4000122399630461696 | 9.9 | 5,140 K | 2.8 % | 1.50 | alone | yes | yes |
| 5773607957721186560 | 8.6 | 5,750 K | 3.1 % | 1.37 | not checkable | yes | yes (14.1 d) |
| 4238621005872738944 | 10.8 | 4,740 K | 3.1 % | 1.52 | not checkable | yes | yes (3.8 d) |
| 2760001067366695808 | 10.1 | 5,360 K | 3.1 % | 1.46 | alone | yes | yes (15.1 d) |
| 3395780162751888640 | 9.4 | 5,390 K | 3.3 % | 1.18 | alone | yes | no |
| 4460288666059348224 | 8.4 | 5,570 K | 3.9 % | 0.97 | alone | yes | no |
| 966080462906745856 | 8.9 | 5,500 K | 4.2 % | 1.35 | alone | yes | yes (16.9 d, cycle 767 d) |
| 563311284727700480 | 9.5 | 5,690 K | 4.5 % | 1.48 | alone | yes | yes |
| 5296896240321814144 | 9.6 | 5,150 K | 7.0 % | 1.46 | alone | yes | yes (31.3 d) |

Figure of all 13 and of the eclipsing binary:
`ergebnisse/kandidaten_verdunkelungen.png` (black G, blue BP, red RP,
crosses = measurements rejected by the rule, orange = the event found).

What the 13 have in common:

- All are single stars as far as Gaia can tell: the line-of-sight velocity of
  each varies by less than 1 km/s (13 to 51 measurements per star). A
  companion star as the cause is thereby ruled out.
- The dimming is slow. In the individual view the dip does not last two
  visits but months, with gradual decline and recovery. For
  5296896240321814144 the light curve starts 7 percent below normal and
  recovers over about 600 days. For 563311284727700480 the brightness falls
  at the end of the observing time and does not come back.
- Several show more than one dip (5162104361086822912 three,
  5773607957721186560 several, 4810233977042500864 a long one at the start).
- Blue is stronger than red in 11 of the 12 measurable ones, on average
  1.4 times.
- The neighbour control says "alone" for 8: neighbouring stars measured at
  the same time do not share the dimming. An instrumental effect is thereby
  very unlikely for these 8.
- TESS (11 of the 13 evaluated, 1 to 12 sectors of 27 days each, 2018 to
  2026; table `ergebnisse/tess_kandidaten.csv`): no eclipse in any of them.
  Variation within a month 0.1 to 0.8 percent for 10 stars, on average
  1.4 percent for 563311284727700480 (clear spot wave). One single sector of
  4810233977042500864 shows 3.9 percent, the other five 0.3 percent; I take
  this to be a measurement effect of that one reduction (unchecked). For two
  stars (3395780162751888640, 4460288666059348224) the archive did not
  answer. TESS has only observed since July 2018 and says nothing about the
  Gaia events themselves, only about the behaviour of the star afterwards.

**Assessment.** The picture fits episodes of heavy spot coverage (activity)
on G and K dwarfs: slow, recurring, stronger in the blue, in stars that Gaia
lists as spotted anyway. It fits poorly with passing dust as in Tabby's Star,
whose dips last days. This is my assessment, not a proof. For each single
star it remains open what it was. According to the plan all 13 stay on the
candidate list.

**Occurrence.** 13 of 34,124 usable stars, i.e. 0.038 percent (with counting
statistics 0.020 to 0.065 percent). For comparison the recovery rate from the
test run: an injected dimming of 3 percent over 100 days was found in
45 percent of cases, one of 10 percent in 87 percent. Deep dimmings above
10 percent that do not come from a companion: **none** in the sample after
filtering. For events of 10 percent depth and 100 days duration this gives an
upper limit of about 0.010 percent of the stars (95 percent confidence; 3.0
divided by 34,124 times 0.87), for 300 days 0.009 percent. The final upper
limits belong in the paper and need the recovery rate on the whole sample.

## 3. Additional searches

**Z1, brightenings.** 60 stars with 98 brightenings in G. Visible in three
colours 18, not checkable 3: the rule is met by 21 events in **14 stars**.
After step 1, 8 remain, after step 2 **none**: Gaia lists all 14 as a pair of
stars (`nss_multiplicity`). In the individual view the brightness of all of
them jumps between exactly two fixed levels (about 1.0 and 1.3, or 1.0 and
2.3). This is what it looks like when Gaia, depending on the viewing
direction, measures one star of a close pair alone or both together. Figure:
`ergebnisse/aufhellungen_doppelsterne.png`. None is in Gaia's tables of
microlensing events or alerts.
Result: **no brightening** among 34,124 stars. Upper limit for a brightening
of 10 percent over 100 days (recovery rate 87 percent): about 0.010 percent
of the stars.

**Z2, colour.** Of the 25 dimmings visible in three colours, 5 are "grey" and
20 "undecided", none "blue stronger" in the sense of the rule (3 times the
error for the single event). The five grey ones are the deep ones, i.e.
eclipses and pairs. The colour of a single weak event cannot be decided with
Gaia, as predicted in the test run. Taken together it can (part 5).

**Z3, trends.**

| Step | Stars | darker | brighter |
| --- | --- | --- | --- |
| Rule met | 100 | 47 | 53 |
| after step 1 (neighbour) | 76 | | |
| after steps 1, 2 and 4 | 59 | 28 | 31 |

Of the 59, Gaia lists 56 as SOLARLIKE and 39 with rotational modulation, 15
of them with an activity cycle. The trends lie between 0.20 and 0.62 percent
per year. The colour is undecided for all. The scatter of the trends of all
stars is 0.035 percent per year.
The additional plan says: "If faders and brighteners are about equally
frequent, this speaks for stellar activity or measurement effects, not for
dust." That is exactly what happened. There is no excess of faders.

## 4. Additional plan 2

**A, neighbour control.** 23,160 of the 31,734 pairs have common transits,
1,127,694 in total.

| Quantity | Value |
| --- | --- |
| Co-movement, all pairs | 0.013 ± 0.001 |
| Co-movement, separation below 5 arcminutes | 0.020 ± 0.004 |
| Co-movement, same detector row | 0.014 ± 0.002 |
| dark outliers, neighbour too | 693 of 23,692 (471 if independent) |
| bright outliers, neighbour too | 535 of 19,908 (347 if independent) |
| dimmings of the main search (124) | 84 alone, 0 shared, 40 not checkable |
| brightenings (98) | 77 alone, 0 shared, 21 not checkable |
| weak runs (1,401) | 987 alone, 11 shared, 403 not checkable |

The shared part of the measurement errors is small and no event of the main
search goes back to it.

**B, ensemble test.**

| Stars | Runs | dark | chance | bright | chance | Asymmetry |
| --- | --- | --- | --- | --- | --- | --- |
| all 34,124 | all weak | 1,172 | 607.3 | 229 | 315.8 | 651.4 ± 35.6 |
| all 34,124 | confirmed in three colours | 636 | 160.4 | 31 | 41.1 | **485.8 ± 23.7** |
| condition 2: without "shared" runs | confirmed | 634 | 160.4 | 31 | 41.1 | **483.8 ± 23.7** |
| condition 3: without close neighbours (29,568 stars) | confirmed | 573 | 139.7 | 21 | 27.1 | **439.5 ± 21.8** |

All three conditions of the plan are met (each about 20 uncertainties above
zero). **According to the plan this is a finding:** there are more weak
dimmings than brightenings, 1.42 ± 0.07 additional ones per 100 stars. The
test says nothing about the cause. See part 5.

**C, infrared.** Usable: 189 with excess, 21,898 without, 12,037 not
checkable. Stars with a dimming: 0 of 189 against 18 of 21,898. With a
brightening: 0 of 189 against 10 of 21,898. No difference, as expected
without weight. Ensemble test by group (confirmed runs): 2.6 ± 1.7 for 189
stars against 326.2 ± 19.2 for 21,898, i.e. 1.4 against 1.5 per 100 stars.
Stars with a warm dust belt do **not** show more weak dimmings.

**D, check package.** Used for the 13 candidates: surroundings, Gaia tables,
velocities. NEOWISE and the Gaia epoch spectra are still to be done.

**E, measurement precision.** 3.09 million individual measurements. Scatter
0.17 percent at G = 6 to 9, 0.22 percent at G = 10, 0.27 percent at G = 11,
clearly worse brighter than G = 6 (0.35 to 0.83 percent). Telescope 1:
0.187 percent, telescope 2: 0.207 percent. Detector rows 0.186 to
0.214 percent. Half-year means per telescope within ±0.01 percent. Tables:
`ergebnisse/zusatz2_genauigkeit_*.csv`.

## 5. Post hoc: where does the excess of the ensemble test come from?

> Everything in this part is **post hoc**, asked after seeing the results.
> Program: `code/zusammenhaenge.py`, marked as such in its header. Quantity
> throughout: excess of dark runs confirmed in three colours (after condition
> 2, dark minus bright, minus chance) per 100 stars.

**By Gaia's own classification.**

| Group | Stars | per 100 |
| --- | --- | --- |
| listed with rotational modulation, with activity cycle | 2,623 | 3.89 ± 0.38 |
| listed with rotational modulation, without cycle | 7,550 | 2.15 ± 0.18 |
| not listed, but class SOLARLIKE | 1,605 | 5.01 ± 0.58 |
| neither | 22,346 | 0.62 ± 0.06 |

**By star colour** (hot on the left, cool on the right).

| BP−RP | 0.50–0.65 | 0.65–0.75 | 0.75–0.85 | 0.85–0.95 | 0.95–1.05 | 1.05–1.2 | 1.2–1.5 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| per 100 | 0.06 ± 0.13 | 0.64 ± 0.14 | 0.86 ± 0.14 | 1.51 ± 0.19 | 1.91 ± 0.21 | 1.76 ± 0.19 | 1.94 ± 0.16 |

Among the hottest stars of the sample (F stars) there is no excess. It sets
in at Sun-like stars and is largest for K dwarfs. This is how spot activity
behaves: it needs a deep outer convection zone, which F stars lack.

**"Neither", by colour.** 0.12 ± 0.08 (BP−RP up to 0.75), 0.24 ± 0.07 (up to
0.95), 0.85 ± 0.13 (up to 1.2), 1.52 ± 0.19 (up to 1.5). The remainder that
this morning's spot check left among the stars not listed thus sits almost
entirely with the cool dwarfs, for which Gaia's list is less complete. For
hot stars not listed it is close to zero.

**By position relative to the main sequence.** Stars lying more than
0.4 magnitudes above the main sequence (evolved stars and unresolved pairs):
0.10 ± 0.11 and 0.25 ± 0.10. On and below the main sequence: 1.2 to 2.1.

**Colour of the dimmings.** For the 634 confirmed dark runs: blue is on
average 1.35 ± 0.04 times as strong as red (median of the single values
1.43), for the listed stars 1.40 ± 0.01. Colourless would be 1.0, fine dust
as between the stars 1.66. For spots 500 to 1,200 degrees cooler than their
surroundings, a rough black-body calculation gives 1.2 to 1.4. The ratio
fits spots and lies clearly below fine dust. Coarse dust would not be ruled
out by it.

**Duration and strength.** Median 34 days between first and last visit
(middle half 25 to 63 days), median strength 1.4 percent.

**Over time.** Per 200 days from mid-2014: 63, 68, 67, 45, 55, 52, 53, 56,
72, 97 runs. The last 200 days (second half of 2019) have about 1.6 times
the average. This is conspicuous and not explained. It may be the remainder
of a measurement effect or be due to the edge of the observing time. In the
paper it has to be mentioned and compared with the DR4 companion papers once
they appear.

**Further dependences.** More excess for more metal-rich stars (0.3 for
[M/H] below −0.5 up to 2.0 above +0.2; not separated from colour), for more
visits (expected: more opportunities), no dependence on galactic latitude.

**What follows, and what does not.** The excess of the ensemble test and the
13 candidates of the main search tell the same story: G and K dwarfs that
appear quiet have episodes of weeks to months in which they are half a
percent to a few percent darker, more strongly in the blue, and almost never
correspondingly brighter. The main search sees the tip of this (13 stars
above 2 percent), the ensemble test the breadth (about 1.4 per 100 stars from
0.5 percent). Everything I could check points to spot activity. It is not
shown that this holds for every star. A small share of other causes could
not be recognised in this crowd.

For the paper this means: the main result is probably not a single strange
star, but a measured occurrence of weak, one-sided dimmings in Sun-like
stars, its dependence on colour and activity, and upper limits for deep
events. This is a gap that none of the other DR4 works fills.

## Open

- Complete step 5: individual inspection of the 13 candidates by Chris and
  me; ASAS-SN (covers 2014 to 2020, not reachable from here); SIMBAD
  comparison once the service is back; TESS for the last two.
- NEOWISE and Gaia epoch spectra for the 13 (check package D).
- Compute recovery rates and upper limits on the whole sample.
- Clarify the rise of the runs at the end of the observing time.
- Decision on follow-up observation: the 13 are bright (G = 8.4 to 11.2) and
  well within reach of small telescopes. Whether monitoring over weeks is
  worth the effort for variations of a few percent has to be discussed.
