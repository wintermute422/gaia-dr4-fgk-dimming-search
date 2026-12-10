> English translation of [`../2026-12-07_probelauf_mit_echten_messreihen.md`](../2026-12-07_probelauf_mit_echten_messreihen.md). The German version is the original.

# Lab notebook, 7 December 2026: Test run with real light curves

## What happened today

1. **The data server delivers again, but slowly.** In two hours, 18 batches of
   20 stars each arrived, that is 360 light curves. After that the permitted
   running time of my background program ended. At this pace (about 180 stars
   per hour) all 40,805 stars would need a good nine days of continuous
   operation.
2. **The 360 stars are a random selection** from the sample (shuffled with a
   fixed seed, 2026). They are in `daten/messreihen/`.
3. **Recovery rate calculated with real data** (`code/test_echt.py`).

## What the real light curves look like

- Visits per star: typically 37 (Tabby's Star had 58).
- Usual scatter: typically 0.18 percent. So Gaia measures very precisely.
- 28 stars have fewer than 30 visits, 11 vary too strongly all the time.
  That leaves 323 of 360 stars (90 percent).

## Recovery rate: share of artificial dimmings found again

Threshold 5 percent (as in the analysis plan):

| Depth | 3 days | 10 days | 30 days | 100 days | 300 days |
| --- | --- | --- | --- | --- | --- |
| 7 % | 0 % | 0 % | 3 % | 50 % | 87 % |
| 10 % | 0 % | 0 % | 7 % | 72 % | 94 % |
| 20 % | 0 % | 1 % | 23 % | 88 % | 95 % |
| 40 % | 0 % | 1 % | 35 % | 96 % | 92 % |

Threshold 2 percent (for comparison):

| Depth | 3 days | 10 days | 30 days | 100 days | 300 days |
| --- | --- | --- | --- | --- | --- |
| 3 % | 0 % | 0 % | 3 % | 45 % | 68 % |
| 7 % | 0 % | 1 % | 18 % | 75 % | 88 % |
| 10 % | 0 % | 1 % | 23 % | 87 % | 95 % |
| 20 % | 0 % | 2 % | 40 % | 96 % | 94 % |
| 40 % | 0 % | 3 % | 47 % | 97 % | 92 % |

## What this means

- The prediction from the invented data of 26 November holds: only what lasts
  about 100 days or longer is well visible.
- With a 2 percent threshold we find clearly more, above all shallow and
  medium-length dimmings.
- **Without an inserted dimming the search fires on 2 of the 323 stars,
  equally often at both thresholds.** So in this selection the lower
  threshold costs no additional detections. Extrapolated, that would be about
  230 candidates in the whole sample, before all further filters.
- I deliberately did not look at these two stars. The analysis plan demands
  that the threshold is fixed before we look at candidates.

## Open

- Decision by Chris: threshold 5 or 2 percent. This is the one permitted
  adjustment of the analysis plan.
- How we download the remaining roughly 40,400 light curves.
