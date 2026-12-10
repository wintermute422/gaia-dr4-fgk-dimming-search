> English translation of [`../2026-12-02_gaia_dr4_erster_tag.md`](../2026-12-02_gaia_dr4_erster_tag.md). The German version is the original.

# Lab notebook, 2 December 2026: First day with Gaia DR4

## What happened today

1. **The ESA archive is back and delivers DR4.** The new tables are called
   `gaiadr4.gaia_source`, `gaiadr4.vari_summary` and so on. This has been
   entered in the program `gaia_zugriff.py`.
2. **Retrieving a light curve works.** Each row is one pass of the star
   through the telescope, with brightness in three colour bands (G, BP, RP)
   and several columns of warning flags.
3. **The archive is overloaded on the first day.**
   - Catalogue queries without login are rejected: the queue for anonymous
     users is full (message "maximum number of jobs ... (50)").
   - A single star arrived in seconds. Five stars at once took 165 seconds.
     Twenty at once were not finished after five minutes; I aborted that
     attempt.
   - At this pace 42,847 stars would not be manageable. I will try again in a
     few days, when the rush eases.

## Tabby's Star in the new data

File: `daten/tabbys_stern_dr4.csv`, picture: [`tabbys_stern_dr4.png`](../tabbys_stern_dr4.png).

- 93 measurements in 58 visits, from November 2014 to January 2020.
- Gap between two visits: typically 33 days, largest gap 67 days.
- Usual scatter: 0.36 percent.
- The three darkest visits:

| Time | Dimming |
| --- | --- |
| March 2018 | 1.65 % |
| June 2017 | 1.43 % |
| August 2017 | 0.95 % |

This fits the known dips of this star, which telescopes on the ground
followed in 2017 and 2018 (from my memory, not yet checked against the
literature). So Gaia grazed them but never caught them at depth.

## What this means

- **Our search does not fire on Tabby's Star**, exactly as the test run of
  26 November predicted. The threshold is 5 percent, Gaia saw at most
  1.65 percent.
- **Gaia measures very precisely.** A dimming of 1.65 percent is clearly
  recognisable at 0.36 percent scatter. The analysis plan allows a one-time
  adjustment of the thresholds after the test run with real data. A lower
  threshold (for example 2 percent) would find more but also bring more false
  alarms. We decide that only once we have recalculated the recovery rate
  with real light curves, and before we look at any candidate.
- **The visits are more frequent than assumed.** I had reckoned with 45,
  Tabby's Star has 58. That helps the recovery rate a little.

## Next steps

1. Check in a few days whether bulk retrieval has become faster.
2. If not: a free account at the Gaia archive (Chris would have to create
   it); logged-in users have a queue of their own.
3. Recalculate the recovery rate with real Gaia timings, then fix the
   thresholds for good.

## Addendum: what the picture also shows

- From 2015 to 2017 the star slowly gets about one percent fainter and
  recovers afterwards. Such slow fading is known for Tabby's Star from older
  measurements (from my memory, to be checked).
- During the dips of 2017 and 2018 the blue light is weakened more than the
  red. That is the hallmark of fine dust and speaks against a solid, opaque
  body.

## Evening: attempt with login

Chris has created a free account at the Gaia archive. The login details are
not in any project file. The program reads them from the environment
variables `GAIA_USER` and `GAIA_PASS`.

- **Login works.**
- **Catalogue queries now run through the queue.** The query for our sample
  waited about four minutes and then computed for five minutes. Without
  login it was still rejected at midday.
- **The sample from DR4:** 43,987 stars in the rough selection, 40,805 after
  the cut on the main sequence. File: `daten/stichprobe_dr4.csv`. In DR3 it
  was 42,847. Only 37,393 stars appear in both lists. The rest have slightly
  different measured values or a new identifier in DR4. From now on the DR4
  list applies.
- **Light curves remain the bottleneck.** Twenty stars at once were not
  finished after seven minutes even with login. The data server is simply
  overloaded on the first evening. At this pace 40,805 stars would need more
  than ten days.

Next attempt: Friday, 4 December.

## Addendum 4 December, 10 a.m.

Login still works. But the data server for the light curves is not usable
yet: single retrievals break off after ten seconds without an answer, a batch
of five stars ended with a server error (500), larger batches ran into the
time limit. Next attempt: Monday, 7 December.
