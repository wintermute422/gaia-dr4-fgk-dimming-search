> English translation of [`../2026-12-09_drei_zusatzsuchen.md`](../2026-12-09_drei_zusatzsuchen.md). The German version is the original.

# Lab notebook, 9 December 2026: Three additional searches

Task from Chris: examine the ideas brightenings, colour and slow fading
thoroughly, including what has been published about them, then extend the
plan and the programs.

## 1. What has already been published

**Important for the whole project: two searches in Gaia DR4 are already public.**
Both come from the same GitHub account (Frostbyrne), were by their own
account made by an AI agent, and are so far not peer-reviewed work.

- *gaia-dr4-fading-stars* (version 1.0 of 7 December 2026, with Zenodo DOI,
  short note in preparation): whole sky down to G = 19, only deep and long
  dimmings (more than 0.3 magnitudes, that is about 25 percent, from about
  100 days). 76 new stars. Colour: ratio of blue to red 1.21 on average,
  "predominantly grey". Brightenings only as a reason for exclusion. No trend.
- *gaia-dr4-boyajian-analogues*: 1.37 million Sun-like stars preselected,
  20,820 light curves fully analysed, search for several short dimmings from
  5 percent. 7 candidates, one of them strong. It finds shallow dimmings
  (2 times 5 percent) in fewer than 5 percent of cases. It does not find
  Tabby's Star itself. No trend, brightenings only as a reason for exclusion.

What this means for us: the headline "first dipper search in DR4" is gone.
Our approach remains independent, because we take a complete sample of
nearby Sun-like stars, search from as little as 2 percent and state an
occurrence rate. The three additional searches cover exactly what both
projects leave out.

**On idea 1, brightenings.**
- Short outbursts (flares): Distefano et al. (arXiv:2609.20417) find 3,217
  flares on 2,818 stars in Gaia DR3; the requirement is "brighter and bluer".
  DR4 contains a table of its own for flare stars. This is covered.
- Long brightenings of quiet Sun-like stars: I found no systematic search for
  these. Individual cases are known, such as the star that swallowed a planet
  in 2020 (ZTF SLRN-2020, De et al. 2023).

**On idea 2, colour.**
- In Tabby's Star the dimmings are stronger in the blue: Bodman et al.
  (arXiv:1806.08842) measure blue to near-infrared of 1.7 to 3.1, Deeg et al.
  (arXiv:1801.00720) "1.5 to 2 times deeper in the blue". That speaks for
  fine dust and against a solid body.
- The ZTF search (Tzanidakis et al., arXiv:2508.03964) uses two colours only
  as confirmation. The two DR4 projects above measure a colour ratio. What
  would be new with us is the colour for shallow events and for trends.

**On idea 3, fading.**
- Tabby's Star faded by about 3 percent in four years during the Kepler
  period (Montet & Simon 2016), later by 0.6 percent per year with
  brightenings in between (Simon et al., arXiv:1708.07822).
- Montet et al. (arXiv:1705.07928): of about 4,000 Sun-like Kepler stars,
  roughly 10 percent show slow brightness changes due to activity cycles.
  That is the normal background against which we search.
- Petz & Kochanek (arXiv:2501.14058, 2507.07174): 15 million stars in
  ASAS-SN, 1,208 slow variables, but only from 3 percent per year. They write
  themselves that slower changes need better data.
- Gaia DR4 has no table for slow trends.

Not yet read (retrieval failed): the DR4 paper on stellar activity
(arXiv:2612.02744) and the DR4 paper on photometry (Evans et al. 2026).
Catch up on both before writing the paper. Some numbers above come from
summaries and must be checked against the original before citing.

## 2. Feasibility on the downloaded light curves (5,960 stars, aggregate numbers only)

- **Gaia is astonishingly good for trends.** The trends of all stars scatter
  by only 0.036 percent per year. The typical trend for G between 6 and 12 is
  below 0.01 percent per year, so the calibration hardly drifts. Our
  threshold of 0.2 percent per year is thus about 15 times lower than that of
  the ASAS-SN search.
- **Tabby's Star in DR4:** minus 0.14 percent per year, but not steady. First
  half minus 0.30, second half plus 0.32 percent per year, blue stronger than
  red. So our trend rule would not report it.
- **The three-colour rule is a sharp filter.** Of 38 dimmings only 2 are
  visible in blue and red, of 76 brightenings likewise only 2. So most
  detections of the search exist only in the G band. That points to
  measurement effects. Extrapolated, about 14 dimmings and 14 brightenings
  each remain in the whole sample, before the further filters.
- **Trend rule:** 14 stars satisfy it (5 fainter, 9 brighter), extrapolated
  about 100 in the whole sample. For none of them is the measurement good
  enough for a statement about colour.
- Trends depend strongly on how restless the star is: restless stars have
  trends ten times larger than quiet ones. That fits activity cycles.

## 3. What was built

- `code/zusatzsuche.py`: the three routines. The thresholds of the main
  search are only read. Check: for all 5,960 stars the new routine yields the
  same dimmings as `suche.py`.
- `code/test_zusatz.py`: test run with inserted signals. Results are in the
  supplementary plan.
- `code/zusatz_lauf.py`: applies everything to the downloaded stars. With
  `--probe` only aggregate numbers. Without `--probe` it writes tables, but
  only once all stars have been downloaded.
- `laborbuch/zusatzplan.md`: the supplementary plan. Chris fixed it on the
  same day.

## 4. Decisions I made, and why

- Trend threshold 0.2 percent per year: that is a good five times the scatter
  of all stars and corresponds to about 1 percent over the measuring period.
- "Quiet" (at most 0.5 percent scatter around the trend line): without this
  condition there would be about 330 instead of 100 candidates, almost all
  restless, spotted stars. Tabby's Star, at 0.39 percent, lies below it.
- A statement about colour only from 3 times the error: with 2 times the
  error, grey events were classified as coloured too often in the test run,
  because stars vary slightly in colour by themselves.

## 5. Noticed in passing

- The data server of the Gaia archive has been reporting errors since this
  morning (503, then 500), from my side as well. The download program waits
  and tries again every 15 minutes. Status: 5,960 of 40,805 stars.
- The fading-stars project does not fetch the light curves one by one from
  the archive but reads specific parts of the large bulk files. That could
  speed up our download considerably. To be checked.

## Open

- Which warning flags on individual measurements lead to exclusion (step 1
  of the analysis plan) has not yet been put into numbers.

## Addendum on the same day

- **Chris has fixed the supplementary plan.**
- **DR4 paper on stellar activity read** (arXiv:2612.02744). With DR4 the
  Gaia team publishes about 17 million rotation periods, 3.1 million possible
  activity cycles and 89,355 flare stars (tables `vari_rotation_modulation`
  and `vari_flaring_star`). The cycles are wavy lines fitted to the mean
  brightness. The authors write themselves that they cannot safely tell long
  cycles from a steady trend, and their cycles agree with Kepler, ASAS-SN and
  ZTF no better than chance.
  Consequences for us: slow brightness changes as such are no longer
  anything new. What remains new is the question of steady trends in quiet
  stars without a cycle. Every trend candidate is checked against this table
  (already in the supplementary plan under "Filtering"). The table also
  contains, for every star, whether it gets bluer or redder as it brightens.
  That is an independent cross-check for our colour measurement.
- The same paper points out that the light curves in the archive have not
  gone through the cleaning steps of the Gaia team. So the rule for warning
  flags on individual measurements (step 1 of the analysis plan) is important
  and still open.
- **Faster download:** the bulk files are presumably on a different server of
  the archive, which neither my environment nor the connection to Chris's
  computer is allowed to reach. Not pursued further. The data server is
  still reporting errors at 1 p.m.
- I have not yet found the DR4 paper on photometry (Evans et al. 2026).

## Addendum, 10 December 2026: numbers checked against the originals

- **Correction on Montet et al. (arXiv:1705.07928):** above it says "of about
  4,000 stars, roughly 10 percent". The exact figures are 3,845 stars, of
  which 463, that is 12 percent, show slow brightness changes. The paper also
  deliberately discarded straight-line trends. So it says nothing about how
  common steady trends are.
- The other numbers in section 1 agree with the originals. The list is in
  `literatur/uebersicht.md`, section 8.
- The DR4 paper on photometry (Evans et al.) has not appeared yet. ESA
  announces it for 2027.
