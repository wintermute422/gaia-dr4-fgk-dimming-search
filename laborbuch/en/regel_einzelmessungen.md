> English translation of [`../regel_einzelmessungen.md`](../regel_einzelmessungen.md). The German version is the original.

# Rule for individual measurements (step 1 of the analysis plan)

**Status: fixed on 11 December 2026 by Christian O. Menz, in the version with the consistency check (G1 to G7). The numbers will not be changed any more.** The program is `code/reinigung.py`.

The analysis plan names "measurements with warning flags" as the first
filtering step. This sheet defines which flags are meant. The search rules
themselves (analysis plan, supplementary plan) remain unchanged.

## What the rule is based on

1. **The wording of the Gaia documentation**, DR4 data model, table
   `epoch_photometry` (section 25.12.1, as of 30 November 2026).
2. **A count over 7,060 downloaded stars of the sample** (641,190 transits),
   aggregate numbers only, no individual star looked at. Program:
   `code/flag_statistik.py`.

A flag enters the rule only if both hold:
- According to the documentation it describes a disturbance of the
  measurement that a real brightness change of the star cannot trigger.
- Measurements with this flag are clearly more often outliers in the data.

"Outlier" here means: a single measurement that deviates from the star's
normal value by more than 2 percent and by more than five times the star's
usual scatter. Over all measurements that is 0.63 percent (dimmer) and 0.57
percent (brighter).

## The rule

**A G measurement does not count if any of these applies:**

| No. | Condition | Meaning according to the documentation | Share of measurements | Outliers dim / bright |
| --- | --- | --- | --- | --- |
| G1 | no G value, or `g_n_obs` below 8 | fewer than 8 of the 9 detectors contributed | 1.1 % | 6 to 36 % / 3 to 10 % |
| G2 | `transit_proc_flags`, bits 0 to 3, not equal to 4 | not the usual image analysis | 0.5 % | 12.6 % / 7.6 % |
| G3 | `transit_proc_flags`, bit 7 or bit 10 | star colour missing or doubtful, default colour used | 3.7 % | 3.2 % / 7.7 % |
| G4 | `transit_proc_flags`, bit 11, 12, 14 or 15 | dead pixel columns, anomalously low samples, problem with the initial centroid or the satellite attitude | 0.01 % | 44 % / 13 % (bit 12) |
| G5 | `phot_ccd_proc_flags` of one of the nine G detectors, bit 1, 4, 5 or 8 | predicted position missed, calibration replaced or failed, satellite event | 1.6 % | 6.6 % / 1.4 % (bit 1) |
| G6 | `transit_acq_flags`, bit 6 not set | not the usual window for bright stars | 0.01 % | 43 % / 7 % |

**A BP measurement (blue) does not count** if the value is missing, the
window is missing or truncated (`transit_acq_flags` bit 3 or 1), the BP
detector carries one of the flags 1, 3, 4, 5, 8 or 13, or `xp_ccd_info_flags`
for BP is not 0 (saturation, hot column). **The same holds for RP (red)** with
bit 2 or 0 and the RP detector.

**Consistency check (G7).** Blue plus red must match the total light. For
every transit with all three values, (BP + RP) / G is compared with the
star's normal value. If the ratio deviates by more than 1 percent and by more
than five times its usual scatter, the whole transit does not count. This
affects 4.2 percent of the transits; among them 6.4 percent are dim and 7.0
percent bright outliers. The usual scatter of the ratio is 0.2 percent.

## What is deliberately not in the rule

- **"Rejected as an outlier by the Gaia team"** (`phot_ccd_proc_flags` bit 6
  and bit 7) and the list `vari_epoch_flags`. These flags arise when a
  measurement deviates from the star's mean. A real dimming would trigger
  them itself. Using them would mean filtering out what we are looking for.
  We will only carry them along as side information for candidates.
- **Flags that are almost always or never set** and therefore distinguish
  nothing: `transit_proc_flags` bit 9 (100 percent) and bit 13 ("anomalously
  high samples", 99.8 percent, apparently the normal case for bright stars),
  the stray-light and background corrections for BP and RP.
- **"No calibration for one detector"** (bit 3 for G, 5.8 percent): the
  outlier rate is not raised there (0.72 percent).

## Effect (7,060 stars, aggregate numbers only)

| | without rule | G1 to G6 | G1 to G7 (with consistency check) |
| --- | --- | --- | --- |
| G measurements that count | 99.9 % | 94.6 % | 91.1 % |
| visits per star (median) | 37 | 36 | 36 |
| usual scatter (median) | 0.173 % | 0.161 % | 0.160 % |
| usable stars (at least 30 visits, quiet) | 6,322 | 6,073 | 5,909 |
| outliers among counting measurements, dim / bright | 0.63 % / 0.57 % | 0.41 % / 0.27 % | 0.28 % / 0.15 % |
| stars where the main rule triggers | 43 | 27 | 23 |
| stars where the brightening rule triggers | 55 | 15 | 7 |

The rule costs 9 percent of the measurements and 6.5 percent of the usable
stars. It removes 60 percent of the dim and 77 percent of the bright outliers.

**The largest single item is G3.** The colour flag belongs to the star, not to
the single measurement: 4.6 percent of the stars carry it on more than half
of their transits, the others never. With the rule these stars drop out of
the search entirely. In the paper they are counted as a separate group "not
testable", not concealed.

**Recovery rates (measured on 11 December, after fixing).** In the injection
test on 360 test stars the artificial event is injected first and the rule
applied afterwards, as in the real run (`python test_zusatz.py --regel`).

| Search | without rule | with rule |
| --- | --- | --- |
| Brightening 3 %, 100 days | 45 % | 48 % |
| Brightening 10 %, 300 days | 96 % | 97 % |
| Dimming grey, 3 %, 100 days | 45 % | 43 % |
| Dimming grey, 10 %, 300 days | 95 % | 95 % |
| Dimming dust-like, 10 %, 300 days | (not measured) | 96 % |
| Dimming dust-like, 40 %, 100 days | (not measured) | 86 % (grey: 98 %) |
| Dimming dust-like, 40 %, 300 days | (not measured) | 83 % (grey: 92 %) |
| Trend 0.2 % per year | 35 % | 37 % |
| Trend 0.5 % per year | 77 % | 79 % |
| Colour correctly recognised, grey 10 % | 86 % | 93 % |
| Colour correctly recognised, dust-like 10 % | 94 % | 95 % |
| Trend rule triggers without injection | 1 of 323 | 0 of 300 |

In the range we care about (2 to 10 percent, trends) the rule does not make
the search blinder, and colour is recognised somewhat more reliably.

**A weakness that only this test revealed:** very deep dust-like dimmings
(from about 20 percent) are found somewhat less often than grey ones, at 40
percent by about 10 percentage points. Reason: dust weakens blue more than
red, and for such deep events this shifts the consistency check by more than
1 percent, so that it rejects single measurements in the middle of the event.
The draft said a real dimming "hardly changes" the ratio. That is true up to
about 15 percent depth, not beyond. This is caught by also counting and
reporting the triggers without cleaning (next section): such a deep event
triggers there.

## How the rule is applied

- All four searches run on the cleaned light curves.
- In addition we report how many stars would have triggered without cleaning.
  So no number is dropped.
- After fixing, nothing in the rule is changed.

## Limits

- The Gaia team's paper on DR4 photometry will not appear until 2027. The
  rule rests on the data model and our own count.
- I have not read the list of known issues of DR4 (ESA page). According to
  the data model it concerns the quoted measurement errors, which we do not
  use.
- The rule removes disturbances that Gaia itself marks. Spurious signals from
  neighbouring stars and scan direction are caught only by the next filtering
  step.
- The thresholds (8 detectors, 1 percent and five times for the consistency
  check) were chosen on the aggregate numbers of 7,060 stars, about a sixth
  of the sample, without looking at individual stars.
