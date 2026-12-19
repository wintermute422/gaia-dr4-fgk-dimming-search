> English translation of [`../2026-12-19_einzelansicht_13_kandidaten.md`](../2026-12-19_einzelansicht_13_kandidaten.md). The German version is the original.

# 19 December 2026: Individual inspection of the 13 candidates (step 5)

Chris has allowed access to ASAS-SN and asked for the individual inspection
of the 13 remaining dimming candidates. This entry records what I fetched
and drew for it, what I see on the sheets, and an oddity that only became
visible in the process. According to the analysis plan the individual
inspection is a joint task: my assessments below are a proposal, Chris's own
look at the sheets is still to come.

This entry changes nothing in the fixed rules or in the candidate list. No
star is dropped.

## What is new

- **One sheet per star**: `ergebnisse/einzelansicht/kandidat_NN_<number>.png`,
  all together in `ergebnisse/einzelansicht/alle_13_kandidaten.pdf`. Top: the
  whole Gaia light curve in three colours; middle: the section around the
  event; bottom: ASAS-SN. Dashed lines mark interventions on the satellite
  (see below). Program: `code/einzelansicht.py`.
- **ASAS-SN** (ground-based images, V band, about 2013 to 2018): light curves
  exist for 8 of the 13 stars (`daten/asassn/`), none for 5 (four without an
  entry, one with an empty entry). The result is sobering: the stars are too
  bright for ASAS-SN. Brighter than about V = 10 to 11 the images saturate,
  and the monthly means jump by 3 to 10 percent. A dimming of 3 percent can
  therefore be neither confirmed nor refuted. The one exception is
  candidate 3 (the faintest, scatter 1.4 percent): there ASAS-SN lies
  0.8 ± 0.3 percent lower during the event than otherwise. The direction
  fits, but it is weaker than in Gaia (2.6 percent).
- **TESS** added for candidate 9: 8 sectors from 2019 to 2026, variation
  within a month 0.1 to 0.4 percent, no eclipses. For candidate 10 the
  archive offers no ready-made light curve.
- **SIMBAD** was not reachable today either. That comparison remains open.

## Oddity: deep visits cluster before the decontaminations (post hoc)

**This check is post hoc and not part of the fixed plans.** It has to be
labelled as such in the paper. Program: `code/zeit_pruefung.py`, output in
`ergebnisse/zeit_pruefung.log`.

Reason: three of the 13 candidates (9, 10 and 13) are dark right at their
first visits, that is in August to October 2014. Two more (2 and 11) have
their event in spring 2015. Five of 13 in two periods that together contain
only 9 percent of all measurements would be about 1 by chance.

Background for non-astronomers: in the first years water ice settled on
Gaia's mirrors and absorbed light. The mirrors were therefore heated several
times ("decontamination"), followed by refocusing. According to the Gaia
documentation (DR2, section 1.3.3) the decontaminations were on
23 Sep 2014 (day 1726), 3 Jun 2015 (day 1979) and 22 Aug 2016 (day 2425),
the refocusings on 24 Oct 2014 (day 1757) and 3 Aug 2015 (day 2040). The
brightness calibration compensates the loss of light on average. Whether it
does so equally well for every star is a different question.

Over all quiet stars (36,135 stars, 1.83 million visits) I counted how often
a single visit lies more than 2 percent below or above the star's normal
value:

| Period | Visits | more than 2 % darker, per 10,000 | more than 2 % brighter, per 10,000 |
|---|---|---|---|
| Day 1660 to 1740 (before the 1st decontamination) | 46,467 | 71 to 102 | 25 to 32 |
| Day 1740 to 1880 | about 128,000 | 38 to 63 | 17 to 32 |
| Day 1880 to 2000 (before the 2nd decontamination) | 89,401 | 64 to 85 | 15 to 26 |
| Day 2000 to 3700 | about 1.56 million | 34 to 44 | 20 to 31 |
| both periods before the decontaminations together | 135,868 | 78.4 | 24.4 |
| rest of the time | 1,692,774 | 38.8 | 23.1 |

Before the first two decontaminations deep visits are thus twice as frequent
as otherwise, and the rate drops to the normal value within days after each
decontamination. Bright outliers are not more frequent. The effect is
strongest for bright stars (G 5 to 9: 104 against 35 per 10,000; G 11 to 12:
59 against 34). Nothing is visible before the third decontamination
(day 2425); according to the documentation there was hardly any ice left by
then.

Stars cannot know when Gaia is being heated. Part of the deep visits in
these periods therefore comes from the instrument, not from the star. How
exactly, I do not know: the neighbour control (addition A) does not respond,
because not all stars of a transit are affected but individual ones (about
0.4 percent of the visits in addition). This is my description, not an
explanation; I have not yet found anything on it in the DR4 companion
papers, and the paper on the DR4 photometry (Evans et al.) will only appear
in 2027.

**What this means for the numbers so far:**

- **Main search**: of the 124 dimmings in G, 25 begin in the two periods;
  with an even distribution it would be about 12. Roughly a dozen are
  therefore presumably instrumental; which ones cannot be said. Of the
  31 stars that meet the rule, 8 begin there, of the 13 candidates 5.
- **Ensemble test (finding)**: stands. The dark runs confirmed in three
  colours are not clustered: 59 of 636 begin in the two periods, 55 would be
  expected. For all dark runs (including unconfirmed ones), by contrast, the
  rate there is 48 to 54 per 100,000 measurements against 29 to 36
  otherwise. The confirmation in three colours, which the plan requires for
  the main number, evidently keeps the effect out.
- This does not explain the rise of runs in the last 200 days; for single
  visits it is weak (44 against 38 per 10,000).

## The 13 stars one by one

Days count from 1 Jan 2010. "Blue/red" is the depth in BP and RP. My
classification is in the last column: **A** = a course over many visits,
outside the conspicuous periods or far beyond them, for me a real behaviour
of the star; **B** = looks real, but onset or centre in a conspicuous
period; **C** = suspected instrumental effect.

| No. | Star (Gaia DR4) | G | What the light curve shows | Blue/red | Other | Class |
|---|---|---|---|---|---|---|
| 1 | 5615710563195818880 | 9.2 | declines from day 2740 over about 150 days to −2.5 %, back at −0.5 % by day 2950 | 2.7/2.0 | rotation 7.9 d, cycle 677 d; TESS 0.8 % | A |
| 2 | 4810233977042500864 | 10.8 | broad depression day 1760 to 2350, down to −2.5 %, flat for years afterwards; also a trend candidate | 2.7/1.9 | no Gaia class; TESS 0.3 % | B (lasts far beyond the 2nd decontamination, smooth) |
| 3 | 5162104361086822912 | 11.2 | two phases, day 2193 to 2392 and day 2720 to 2725, down to −2.6 % | not checkable | ASAS-SN during the event −0.8 ± 0.3 %; TESS 0.2 % | A |
| 4 | 3123914505352843648 | 10.3 | at −2 % from day 2078, deepest point −2.7 % (day 2130), recovery over 400 days | 2.6/2.0 | TESS very quiet (0.1 %); not listed as spotted | A |
| 5 | 4000122399630461696 | 9.9 | short depression day 3405 to 3455, −2.8 %, normal before and after | 3.3/2.2 | listed as spotted; TESS 0.3 % | A |
| 6 | 5773607957721186560 | 8.6 | recurring: −1 % (day 1800), −3.1 % (day 2533, decline from 2374), −1 % (day 2900) | 3.6/2.6 | rotation 14.1 d; TESS 0.3 % | A |
| 7 | 4238621005872738944 | 10.8 | depression day 3010 to 3062, −3.2 %; later once more −1.5 % | 3.4/2.2 | fast rotator (3.8 d), hence young and active | A |
| 8 | 2760001067366695808 | 10.1 | slow decline from day 2900 to −3.2 % (day 3485), already back at −0.6 % 17 days later | 3.0/2.0 | rotation 15.1 d; TESS 0.2 % | A (fast recovery conspicuous) |
| 9 | 3395780162751888640 | 9.4 | only the first two visits low (day 1715: −2.8 %, day 1749: −3.3 %), normal from day 1907, then flat for 5 years | 3.5/2.9 | TESS 0.1 to 0.4 % | C |
| 10 | 4460288666059348224 | 8.4 | like 9: day 1716 to 1751 at −3.4 to −3.8 %, normal from day 1821 | 3.2/3.3 (grey) | no TESS, no ASAS-SN | C |
| 11 | 966080462906745856 | 8.9 | −1.4 % at the start, −2.5 % (day 1887), −4.3 % (day 1910), −3.6 % (day 1939), −0.9 % (day 2069) | 4.2/3.1 | cycle 767 d; TESS 0.2 % | B |
| 12 | 563311284727700480 | 9.5 | declines steadily from day 3380 to −4.5 % (day 3627), last visit −2.5 %; end of data | 4.6/3.1 | most active star of the list (TESS 1.4 %) | A |
| 13 | 5296896240321814144 | 9.6 | starts at −7.0 % (day 1693), then −4.9 % (1772), −4.1 % (1858), −2.6 % (1888), −1.3 % (2090), normal from day 2150 | 6.4/4.4 | rotation 31.3 d; TESS 0.1 to 0.4 % | B (onset not observed) |

**On 9 and 10.** Both are bright, both are darker by a good 3 percent
exactly at the visits before the first refocusing (day 1757) and
inconspicuous forever after, candidate 10 equally strongly in all colours.
I consider one star that happens to be dark until the day of the refocusing
unlikely, and two even more so. The only thing speaking against it is that
the neighbour control reports "alone" for both (5 and 4 simultaneously
measured neighbours without a dip). My assessment: very probably
instrumental. They stay in the list, with this note.

**On 13.** The deepest candidate. Its course is a steady recovery over about
450 days and runs smoothly across both decontaminations and refocusings.
That speaks for the star and against the instrument. What remains unclear is
how much of the 7 percent at the very first visits (day 1693 to 1695, before
the first decontamination) is real. Blue is clearly deeper than red
(ratio 1.46). For a slowly rotating star that is quiet in TESS, 4 to
5 percent over months is a lot. For me the most interesting one in the list.

**On 12.** The dimming is still going on at the end of the DR4 data
(December 2019). What came afterwards nobody knows from Gaia. TESS shows the
star from 2019 to 2024 with 1 to 2.5 percent variation within a month, that
is, permanently active.

**Overall picture.** Eleven of the 13 show a behaviour over many visits that
I consider real: decline and recovery over weeks to months, deeper in the
blue than in the red, in stars that Gaia mostly lists as spotted. This
remains the picture "starspot activity"; it is still not proven for any
single star. Two (9 and 10) I consider an instrumental effect. A star like
Tabby's star (short, deep, irregular dips) is not among them.

## Open

- Chris's own inspection of the 13 sheets; then a joint classification.
- Whether and how the periods before the decontaminations are treated in the
  paper. The fixed rule does not exclude them, so the candidate list stays
  as it is; an additional statement "without these periods", labelled as
  post hoc, is possible.
- SIMBAD comparison; NEOWISE and Gaia epoch spectra (check package D) for
  the 13. The NEOWISE query did not complete today.
- Independent data for 9, 10 and 13 from 2014/15: ASAS-SN is not enough.
  KELT, the SuperWASP archive and the ASAS-SN raw images would be worth
  checking.
- Recovery rates and upper limits on the whole sample; the rise of runs at
  the end of the observing time.
