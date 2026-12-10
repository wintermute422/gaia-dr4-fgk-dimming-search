> English translation of [`../analyseplan.md`](../analyseplan.md). The German version is the original and the binding one.

# Analysis plan (fixed on 26 November 2026, before the release of Gaia DR4)

**Question.** How many Sun-like stars in the solar neighbourhood show a dimming
in the Gaia light curves from 2014 to 2020 that cannot be explained by a
companion star, a dust disc around a young star, or a measurement error?

**Sample.** Stars within 100 parsecs, colour BP-RP between 0.5 and 1.5,
absolute brightness at most 1.5 magnitudes away from the main sequence,
brighter than G = 14, parallax at least 20 times more precise than its error,
at least 30 visits. Counted in DR3: 42,847 stars.

**Dimming.** At least two consecutive visits that lie more than 5 percent
below the normal brightness and at the same time more than five times the
usual scatter. Visible in all three colour bands. Stars with more than
2 percent of permanent scatter drop out.

**Filtering, in this order.**
1. Measurement errors: measurements with warning flags, neighbouring star closer than 5 arcseconds.
2. Known variable stars and binary stars.
3. Regularly repeating dimmings.
4. Young stars with infrared excess (WISE).
5. Cross-check in ZTF, ASAS-SN and TESS, individual inspection by both of us.

**Test run.** Insert artificial dimmings into real light curves and report the
recovery rate by depth and duration. Look up known dippers.

**Report, whatever the outcome.** Number of stars, number of candidates after
each step, complete candidate list, upper limit on the occurrence rate.

**Own observations.** Three to five candidates, six to eight weeks, about
twice a week, with comparison stars in the same image.

**Not allowed.** Changing thresholds after we have seen candidates. Leaving
candidates out. Interpretation as technology or aliens.

**Permitted change.** The numbers above may be adjusted once after the test
run with real DR4 light curves, with a written justification here.

## Change of 7 December 2026 (the one permitted adjustment)

**The threshold for a dimming drops from 5 to 2 percent.** Decided by Chris on
7 December 2026, after the test run with 360 real DR4 light curves and before
any candidate was looked at.

Justification: Gaia measures the stars of the sample to a typical precision of
0.18 percent. In the test run the search fired equally often at both
thresholds (2 of 323 stars), while the recovery rate for inserted dimmings
was clearly higher at 2 percent. Details in the lab notebook entry of
7 December. All other rules remain unchanged. Further changes to the
thresholds are no longer allowed.
