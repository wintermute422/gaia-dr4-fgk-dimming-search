> English translation of [`../2026-12-18_probelauf_zusatzplan2.md`](../2026-12-18_probelauf_zusatzplan2.md). The German version is the original.

# Lab notebook, 18 December 2026: Dry run of additional plan 2 on 29,680 stars

## Occasion

Additional plan 2 has been fixed since 17 December. The project folder held
only 360 light curves, too few for the neighbour control. Chris granted access
to his computer, where the download program is running.

## What I did

- State on the computer at 09:25 CET: 1,484 of 2,041 batches, 29,680 stars of
  the sample (73 percent).
- Copied the new programs, the three additional tables and the plan into the
  folder on the computer. The download program and the credentials file were
  not touched.
- The computing environment I may use on that computer lacks the scipy package
  and cannot fetch it. I therefore packed the downloaded batches into one file
  (`_to_delete/messreihen_probelauf_2026-12-18.tar`, 263 MB, can be deleted)
  and computed in the cloud. The light curves are still neither in the project
  folder nor in the archive.
- `python zusatz2_lauf.py --probe`, program unchanged. Only aggregate numbers
  are printed. No star was looked at individually and no tables were written.

Usable (at least 30 visits, not too restless): 24,819 of the 29,680 stars.

## A: Neighbour control

Of the 31,734 pairs in the sample, 12,295 already have common transits,
605,520 in total.

| Quantity | Value |
| --- | --- |
| Co-movement, all pairs | 0.014 ± 0.001 |
| Co-movement, separation below 5 arcminutes | 0.014 ± 0.005 |
| Co-movement, same detector row | 0.014 ± 0.003 |
| dark outliers, neighbour too | 395 of 12,828 (254 if independent) |
| bright outliers, neighbour too | 309 of 10,848 (190 if independent) |

Reading: the measurement errors have a shared part, and it is small. The
co-movement is a correlation (0 = independent, 1 = everything shared), and roughly 1 percent
of the outliers occur in both at once (141 and 119 more than if independent).
Separation and detector row make no measurable difference.

Events of the main search and of the brightening search (counted only):

| | Number | alone | shared | not checkable |
| --- | --- | --- | --- | --- |
| Dimmings | 88 | 52 | 0 | 36 |
| Brightenings | 78 | 49 | 0 | 29 |

Not a single event is shared by the neighbours. For a good 40 percent there is
no neighbour measured at the same time.

## B: Ensemble test

| Stars | Runs | dark | chance | bright | chance | Asymmetry |
| --- | --- | --- | --- | --- | --- | --- |
| all 24,819 | all weak | 873 | 439.2 | 164 | 219.7 | 489.5 ± 30.0 |
| all 24,819 | confirmed in three colours | 459 | 111.5 | 20 | 26.5 | **354.0 ± 19.6** |
| without "shared" runs (condition 2) | all weak | 866 | 439.2 | 162 | 219.7 | 484.5 ± 30.0 |
| without "shared" runs (condition 2) | confirmed | 457 | 111.5 | 20 | 26.5 | **352.0 ± 19.6** |
| without close neighbours, 21,480 stars (condition 3) | all weak | 647 | 240.5 | 94 | 137.9 | 450.4 ± 25.8 |
| without close neighbours, 21,480 stars (condition 3) | confirmed | 416 | 98.6 | 15 | 18.6 | **321.0 ± 19.0** |

Of 1,037 weak runs the neighbour control labels 9 as "shared", 621 as "alone",
and 407 are not checkable.

In all three versions the main number lies about 17 to 18 uncertainties above
zero. In the dry run all three conditions of the plan would thus be met. This
is not yet a result: 27 percent of the stars are missing, and only the real
run counts.

What the number says: among the quiet stars there are about four times as many
weak dimmings over several visits, visible in three colours, as chance would
produce, on average about one additional one per 70 stars. For brightenings
there is no excess, rather slightly fewer than chance.

What the number does not say: the cause. That is how the plan puts it. My
assessment, unchecked: ordinary starspots are the nearest explanation. A star
with spot groups is at normal brightness most of the time and somewhat darker
at times, and spots last weeks to months. That would give exactly this
picture, dark runs without a bright counterpart. Against a pure measurement
effect speak the confirmation in three colours, the neighbour control (only 9
of 630 checkable runs shared) and condition 3. My guess of 17 December
("rather a measurement effect") was therefore not supported by the dry run.

The deficit of bright runs is notable (164 against 219.7 expected). Bright
deviations thus stand next to each other less often than in random order. I
have no explanation. The plan stays unchanged; the observation belongs in the
report.

## C: Infrared comparison

Thresholds as on 17 December (22 micrometres 3.0 sigma, 12 micrometres 5.0
sigma). Downloaded and usable: 145 with excess, 15,869 without, 8,805 not
checkable.

| | with excess | without | chance probability |
| --- | --- | --- | --- |
| Stars with a dimming (three colours not refuted) | 0 of 145 | 12 of 15,869 | 1.000 |
| Stars with a brightening | 0 of 145 | 9 of 15,869 | 1.000 |

As expected this carries no weight: at a rate of 12 in 15,869, 0.1 would be
expected among 145 stars.

Ensemble test by group, all weak runs: with excess 7 dark (chance 1.6),
asymmetry 5.4 ± 2.5 for 145 stars, i.e. 3.7 per 100 stars; without excess
asymmetry 308.8 ± 23.1 for 15,869 stars, i.e. 1.9 per 100 stars. Confirmed in
three colours: 1.8 ± 1.4 against 232.8 ± 15.9. The difference is a good one
uncertainty and therefore none.

## E: Measurement precision

2.25 million individual measurements.

| Brightness G | Measurements | Scatter |
| --- | --- | --- |
| 3 | 957 | 0.84 % |
| 4 | 4,005 | 0.56 % |
| 5 | 10,958 | 0.34 % |
| 6 | 53,362 | 0.17 % |
| 7 | 208,388 | 0.17 % |
| 8 | 457,540 | 0.17 % |
| 9 | 565,638 | 0.17 % |
| 10 | 592,733 | 0.22 % |
| 11 | 341,402 | 0.28 % |
| 12 | 13,759 | 0.19 % |

- Telescope 1: scatter 0.187 percent, telescope 2: 0.207 percent. Means equal
  to within 0.001 percent.
- Detector rows: scatter 0.186 to 0.215 percent (rows 1 and 2 highest), means
  within ±0.005 percent.
- Half-years: means per telescope within ±0.01 percent. A drift of the
  measurements over the years is thus more than ten times smaller than the
  trend threshold of 0.2 percent per year.

## Open

- The real run, once all 40,805 stars are downloaded (state this morning:
  about 17 hours of download time left).
- Test the Gaia part of the check package.
- Assessment sheets for the works known only from abstracts.
- Proposal, not decided: as a labelled extra check outside the fixed plans one
  could look whether the excess of dark runs sits with the stars that the DR4
  catalogue lists as rotating with spots. That would support or weaken the
  spot explanation.
