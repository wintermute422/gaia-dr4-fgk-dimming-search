> English translation of [`../2026-12-11_regel_einzelmessungen.md`](../2026-12-11_regel_einzelmessungen.md). The German version is the original.

# Lab notebook, 11 December 2026: Rule for individual measurements fixed and built in

## What happened

- **10 December:** read the meaning of every warning flag in the wording of
  the Gaia data model and counted, over 7,060 downloaded stars, how often
  measurements with the flag are outliers (`code/flag_statistik.py`,
  aggregate numbers only). Turned this into the draft
  `regel_einzelmessungen.md`.
- **11 December:** Christian O. Menz fixed the rule by decision card, in the
  version with the consistency check (G1 to G7). It will not be changed any
  more.
- The rule is built in as `code/reinigung.py`. `zusatz_lauf.py` applies it
  before all four searches and, for comparison, also counts how many stars
  would have triggered without cleaning.
- The recovery rates were measured again with the rule
  (`python test_zusatz.py --regel`). The table is in the rule sheet.

## Result

- The rule costs 9 percent of the measurements and 6.5 percent of the usable
  stars. Over 7,060 stars the main rule then triggers for 23 instead of 43
  stars, the brightening rule for 7 instead of 55.
- In the range from 2 to 10 percent and for the trends the recovery rates
  stay the same. Colour is recognised somewhat more reliably.
- **A weakness:** very deep dust-like dimmings (from about 20 percent) are
  found somewhat less often with the rule than grey ones, at 40 percent by
  about 10 percentage points. The consistency check rejects single
  measurements in the middle of the event there, because dust weakens blue
  more than red. In the draft I had written that a real dimming does not
  trigger the consistency check. That is true only up to about 15 percent
  depth. The rule stays as fixed. The weakness is caught by also counting and
  reporting the triggers without cleaning.

## Aggregate numbers with the rule (8,280 of 40,805 stars downloaded)

Run `python zusatz_lauf.py --probe` on the computer holding the light curves.
No individual star was looked at.

| | without cleaning | with rule |
| --- | --- | --- |
| usable stars | 7,425 | 6,940 |
| stars with a dimming | 53 | 26 |
| stars with a brightening | 63 | 9 |

- Of the 26 dimmings, 4 are visible in all three colours, 20 are not, 2 are
  not testable. Of 16 brightenings (on 9 stars), 3 are visible.
- 17 trend candidates (6 dimmer, 11 brighter), all with undecided colour.
- The trends of all stars scatter by 0.034 percent per year.

## Open

- The next filtering step (neighbouring stars, scan direction, proper motion)
  has not yet been put into numbers.
- The real run waits until all light curves are downloaded.
