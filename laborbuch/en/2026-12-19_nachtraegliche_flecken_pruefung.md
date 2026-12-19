> English translation of [`../2026-12-19_nachtraegliche_flecken_pruefung.md`](../2026-12-19_nachtraegliche_flecken_pruefung.md). The German version is the original.

# Lab notebook, 19 December 2026: Post hoc starspot check

> **Post hoc.** This check is not part of the plans that were fixed in
> advance. The question only arose after the dry run of 18 December had shown
> an excess. Chris decided on it on 19 December. In the paper it has to be
> declared as post hoc. It changes no number of the plans and does not decide
> between "finding" and "upper limit" of the ensemble test.

## Question

In the dry run the ensemble test showed about four times as many weak
dimmings confirmed in three colours as chance would produce. My guess was:
ordinary starspots. If that is right, the excess should sit mainly with the
stars that Gaia DR4 itself lists as rotating with spots (table
`vari_rotation_modulation`: stars whose brightness varies in step with their
rotation because spots are carried around).

## Fixed before computing

Written into the header of `code/flecken_pruefung.py` before the check ran for
the first time:

- Group "listed": the star is in `vari_rotation_modulation`. Group "not
  listed": all other usable stars.
- Quantity: asymmetry of the runs confirmed in three colours (main number of
  the ensemble test after condition 2), per 100 stars.
- Comparison: difference of the two rates with uncertainty.
- Secondary number: listed stars split at the median of their activity index
  (0.0123 mag). Is the rate higher for the more active ones?
- No threshold for "confirmed".

## What I did

- Fetched the list: 11,777 of the 40,805 stars (29 percent) are in the table
  (`daten/rotation_dr4.csv`). The join with the main catalogue is aborted by
  the ESA archive after 65 seconds, hence a query in batches of 2,000
  identifiers (2 minutes).
- Since 18 December, 19:06 CET, all 2,041 batches are downloaded. I fetched
  the missing 557 batches (second file in `_to_delete`, 96 MB) and computed
  on all 40,805 stars, 34,124 of them usable.
- Only aggregate numbers are printed. No star was looked at individually and
  no tables were written.

## Result

| Group | Stars | dark | chance | bright | chance | Asymmetry | per 100 stars |
| --- | --- | --- | --- | --- | --- | --- | --- |
| all usable | 34,124 | 634 | 160.4 | 31 | 41.1 | 483.8 ± 23.7 | 1.42 ± 0.07 |
| listed | 10,173 | 351 | 80.2 | 11 | 4.3 | 264.1 ± 17.2 | 2.60 ± 0.17 |
| not listed | 23,951 | 283 | 80.2 | 20 | 36.9 | 219.7 ± 16.5 | 0.92 ± 0.07 |
| listed, activity above median | 3,949 | 138 | 33.2 | 7 | 2.6 | 100.4 ± 10.6 | 2.54 ± 0.27 |
| listed, activity up to median | 4,474 | 141 | 33.8 | 4 | 0.6 | 103.8 ± 10.5 | 2.32 ± 0.23 |

Difference listed minus not listed: 1.68 ± 0.18 per 100 stars
(9 uncertainties). The listed stars (30 percent of the stars) carry 55 percent
of the asymmetry.

With the 73 percent of the stars of the day before, almost the same rates
came out (2.60 ± 0.19 and 0.91 ± 0.08).

## Reading

1. Among the listed stars the rate is nearly three times as high. That fits
   the spot guess.
2. But the guess does not explain everything. Among the stars not listed a
   clear excess remains too, 0.92 ± 0.07 per 100 stars, which is 13
   uncertainties above zero and 45 percent of the total asymmetry.
3. Within the listed stars the rate does not measurably depend on the
   strength of the activity (2.54 ± 0.27 against 2.32 ± 0.23). With spots as
   the only cause I would have expected a clear difference.
4. The bright runs behave differently in the groups: more than chance among
   the listed (11 against 4.3), fewer among the not listed (20 against 36.9).
   The deficit of 18 December thus sits with the stars not listed.

## Limits

- Gaia's list comes from the same light curves. A star may be listed
  precisely because of its dimmings. The check shows that the two occur
  together, not what the cause is.
- "Not listed" does not mean "without spots". Gaia recognises only stars with
  sufficiently regular variation. The remainder in point 2 may therefore
  still come from spots that Gaia did not recognise as rotation. This is open.
- The check is post hoc. It was chosen after the result of the ensemble test
  was known and therefore counts as a description, not as a test.

## Became known along the way

Because all stars are now downloaded, the first row of the table already
shows the main number of the ensemble test after condition 2 for the whole
sample (483.8 ± 23.7). It will be validly reported only from the real run of
`zusatz2_lauf.py`, which is still to be done, as are the real runs of the main
search and the additional searches.

## Files

- `code/flecken_pruefung.py` (`--laden`, `--probe`), marked as post hoc in its
  header.
- `daten/rotation_dr4.csv`.
