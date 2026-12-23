> English translation of [`../2026-12-23_elfte_runde_und_anhang_f.md`](../2026-12-23_elfte_runde_und_anhang_f.md). The German version is the original.

# Eleventh round: Gaia's spectra from the events, wide companions, Appendix F

23 December 2026, 13:40 CET. New build of the paper of 13:33 CET
(`paper/main.pdf`, 31 pages) and, from it, for the first time the version for
arXiv (`paper/main_arxiv.pdf`, 31 pages). No count and no limit of the paper
has changed. The rules, thresholds, and programs of the frozen analysis are
unchanged. Every computation named in this entry is post hoc and is marked as
such in the paper (Appendix A, item 11).

## Summary

- The reviewer cross-read the build of 11:59. All 26 new numbers are correct.
  The report names six remaining points on the build (X-1 to X-6) and ten
  points on the draft of the new Appendix F (Y-1 to Y-10). I checked every
  point, recomputed four of them with programs of my own, and worked in what
  holds.
- The most important correction: the sentence "no spectrum was taken during an
  event" went too far. It holds only for spectra taken from the ground.
  Gaia's own spectrograph observed ten of the 13 candidates in the dim
  visits: 19 valid exposures, five of them for candidate 13. Nobody has
  looked at these spectra. The data server of the Gaia archive did not
  deliver them on 23 December.
- Wide companions are common. 12.7% of the 21,187 stars of the effective
  sample have one. Among 13 stars one expects 1.7, and three or more occur in
  22% of cases. Three candidates with a companion are therefore not unusual.
- The hint of a closer, unseen companion of candidate 6 is weaker than
  thought. It now rests on the radial velocities alone. The astrometry adds
  nothing secure.
- Appendix F ("Use of generative AI and validation of the results") is now in
  the paper. The reviewer's ten points made it more modest throughout.
- Nothing has been uploaded or submitted.

## 1. What the reviewer found

Report: `gutachten/2026-12-22_nachpruefung.md`, Sections 19 and 20 (23
December, 13:01 CET). On the build of 11:59: no wrong number, no old number
changed, the cross-match with SIMBAD (finding G-005) counts as done. The six
remaining points concern a statement that went too far (X-1), two missing
pieces of context (X-2, X-3), an imprecise attribution (X-4), a name (X-5),
and an incomplete reference (X-6).

The most important point is an error that the reviewer made in their own
tenth round and has now found themselves. I had adopted it without noticing:
this lab notebook (entry on the catalogue cross-match, Section 3.7) and the
paper said that no spectrum of the candidates was taken during an event.
Addenda there now point here.

## 2. Gaia's spectrograph during the events (X-1)

For context: besides the cameras for the brightness, Gaia carries a
spectrograph, the Radial Velocity Spectrometer (RVS). It disperses the light
of bright stars between 846 and 870 nm. Three strong lines of ionised calcium
lie there (the infrared triplet of Ca II). The shift of the lines gives the
velocity of the star towards us or away from us. The line cores are also a
measure of magnetic activity: in an active star, emission from the
chromosphere fills them in, so that they are shallower. A comparison of the
spectra from the dim visits with the others would therefore be a direct test
of the reading "spots". Exactly this test has not been made.

DR4 lists every transit of a star through the RVS in the table
`gaiadr4.rvs_transit_description`: three detectors per transit, each with a
flag for validity and for whether the exposure entered the mean spectrum. My
program `code/rvs_in_ereignissen.py` queries the table for the 13 candidates
without a login and assigns the transits to the visits of the photometry by
the identifier of the transit. The reviewer assigns by time. The two routes
are therefore different and give the same result. "Valid" means in my
program: at least one detector valid and used.

| Candidate | Rows of the table | valid | in the visits of the event | of these valid |
|---:|---:|---:|---:|---:|
| 1 | 122 | 54 | 1 | 1 |
| 2 | 45 | 33 | 2 | 2 |
| 3 | 57 | 41 | 2 | 2 |
| 4 | 39 | 25 | 2 | 1 |
| 5 | 36 | 19 | 1 | 1 |
| 6 | 66 | 34 | 1 | 1 |
| 7 | 45 | 35 | 4 | 3 |
| 8 | 57 | 36 | 2 | 2 |
| 9 | 40 | 14 | 3 | 0 |
| 10 | 72 | 42 | 1 | 0 |
| 11 | 42 | 25 | 1 | 0 |
| 12 | 53 | 28 | 1 | 1 |
| 13 | 61 | 27 | 14 | 5 |
| Sum | 735 | 413 | 35 | 19 |

The table lists some transits twice (times less than five seconds apart): 735
rows are 707 distinct times, in the events 35 rows and 30 times. No valid
exposure is counted twice. Of the 19 valid exposures in the events, 16 have
all three detectors. For candidate 13, four of the five lie in the deepest
visit (7.0% below the baseline). Candidates 9, 10, and 11 have no valid
exposure in their events.

One consequence that goes beyond the reviewer's point: for all 13 candidates
the number of valid exposures equals the number of transits from which DR4
forms the mean radial velocity (`rv_nb_transits`). The constant radial
velocity of candidate 13 over 27 transits therefore includes the five from
the event. This limits how strongly a companion can have moved the star in
these weeks. I have not computed a number for it.

The table `gaiadr4.all_source_flags` states for all 13 candidates that DR4
holds the spectra per transit. They could not be retrieved: the data server
of the archive still answered with HTTP 500 at 13:14 CET, as it had in the
morning.

Two errors of my own on the way, both found before the text was changed:

- The flag `has_epoch_rvs` is not a truth value but a number from 0 to 3. My
  program first compared it with the word "true" and reported "0 of 13". All
  13 have the value 3. I have not looked up what distinguishes the values 1
  to 3; the paper therefore says only that the table marks the spectra as
  available.
- My first check for exposures counted twice was wrongly formulated and
  triggered at candidate 7. I replaced it by an explicit count (result:
  none).

## 3. How common wide companions are (X-2)

Since the catalogue cross-match the paper has said: three candidates (6, 11,
13) have wide companions with a common motion; if they were counted as known
binaries, ten would remain. The number for comparison was missing: how common
is this in the sample? Without it, "three of 13" reads like a finding.

My program `code/weite_paare_stichprobe.py` takes from the catalogue of wide
pairs of El-Badry et al. (2021) all pairs with a parallax above 9.5 mas
(26,292), keeps those with a chance-alignment probability below 0.001 and a
separation of up to 20,000 au (23,870, the same limits as for the
candidates), and matches them with our sample.

| Set | Stars | with a wide companion | Fraction | expected among 13 | P(three or more) |
|---|---:|---:|---:|---:|---:|
| usable stars | 34,124 | 6,171 | 18.1% | 2.35 | 0.43 |
| of these, companion farther than 5 arcseconds | 34,124 | 3,477 | 10.2% | 1.32 | 0.14 |
| after step 1 (no Gaia neighbours within 5 arcseconds) | 27,343 | 3,185 | 11.6% | 1.51 | 0.19 |
| effective sample | 21,187 | 2,695 | 12.7% | 1.65 | 0.22 |

The reviewer had named the first two rows (17.9% and 10.1%; the small
difference arises because I search for pairs by the parallax of the first or
of the second star). The 13 candidates, however, come from the effective
sample. The fitting number for comparison is therefore the last row, and it
is in the paper. If all stars with a wide companion were taken out of the
numerator and the denominator, 10 of 18,492 stars (0.054%) would remain in
place of 13 of 21,187 (0.061%). The frozen count remains 13.

## 4. Candidate 6: what the astrometry yields (X-3)

Candidate 6 (HD 131218) shows, in six published spectra, a velocity change of
23 ± 4 m/s in eight years. The wide companion cannot cause this. The paper
named two astrometric hints beside it: the acceleration solution from
Hipparcos and a note in the double-star catalogue WDS ("Primary is
astrometric binary?"). The reviewer showed that both are the same source, and
I rechecked it with the program `code/kandidat6_astrometrie.py` in three
catalogues:

- The WDS note refers to Tokovinin (2014). The table of that work lists the
  inner system with the type "a?", that is, as an acceleration with a
  question mark. The text of the work says what this means: the question
  mark marks doubtful cases, for this type rejected accelerations. The
  comment on the entry also records that two older measurements gave a
  constant radial velocity.
- Kervella et al. (2022) compare the proper motion from the positions of
  Hipparcos and Gaia with that of Gaia alone. An unseen companion would pull
  the two apart. The difference amounts to 1.4 standard errors (17 ± 12
  m/s); the work does not list the star as a binary candidate.
- Brandt (2021) tests the same with a different calibration: chi-squared 5.5
  for two degrees of freedom, a probability of 0.06 for a uniform motion.

The paper therefore now says: the astrometry adds nothing secure. The hint of
a closer companion rests on the six spectra and is thus not established.

## 5. Smaller points

- **X-4.** Of the four known binaries among the 31 rule stars, the paper had
  attributed three to step 2 across the board. Correct is: V505 Per and
  HD 103694 fell in step 2, C Car B already in step 1 (neighbour at 4.07
  arcseconds; step 2 would have removed the star as well), V1177 Cen through
  its TESS light curve. `zahlen.py` now checks this against the table of
  results.
- **X-5, not adopted.** The reviewer suggested, as an option, a footnote with
  the number HD 245796 for candidate 9. The reviewer confirmed the number in
  the HD catalogue. SIMBAD does not list it, and I have not checked the work
  on which the assignment rests in the original. The table keeps the Tycho
  name.
- **X-6, open.** I could not verify the co-authors and the DOI of Strassmeier
  et al. (2000): the two look-up services for DOIs were rate-limited through
  my fetch service, and the description of the catalogue is held only in
  Strasbourg, which does not answer. The entry stays as it was (first author
  and "et al.", without a DOI). I did not adopt details from the reviewer's
  memory.

Three new references are in the bibliography (Tokovinin 2014, Kervella et al.
2022, Brandt 2021), each checked individually against its arXiv record and
the catalogue entry. The bibliography now has 102 entries, of which 96 are
cited.

## 6. Appendix F: what the ten points changed

The appendix describes how the results were checked. The Open Journal of
Astrophysics requires such a description when AI was used for computation,
analysis, or figures. My draft from midday was, in several places, more
favourable than the facts allow. The reviewer's points and what became of
them:

- **Re-implementation by the reviewer (Y-1).** The draft made the
  re-implementation of the search appear more independent than it was. Three
  definitions are not in the plans but in the paper, and the reviewer
  computed on this project's copy of the data. From the wording, five
  readings were possible. Which one is the project's was recognised by
  comparing with my tables, hence not blindly. The other readings give 29 to
  31 rule stars; the 13 candidates satisfy the rule in all five. The appendix
  now says so.
- **Fixed in advance (Y-5).** The sentence now names the exceptions:
  aggregate numbers of the sample were known, the threshold was lowered once,
  the ensemble test was fixed after a trial run, the reading of one vetting
  step and the denominator only after the results. Nothing was registered
  with a third party.
- **Tests with a known answer (Y-6).** Boyajian's star is not a passed test:
  in DR4 no visit lies more than 1.65% below its baseline, which is below the
  threshold of 2%. A recovery of a known months-long dimming in real data is
  missing. The appendix says this.
- **Numbers typed by hand (Y-7).** "With few exceptions" was too favourable.
  It now reads: a program writes most of the measured numbers; typed by hand
  are the constants of the rules, values from the literature, rounded
  statements, and some measured values in the appendices. `zahlen.py` now
  checks four of them, one has become a macro. `paper/README.md` still
  claimed that no number is typed by hand in the text; this is corrected.
- **External review (Y-4).** The second AI system had the first review and my
  reply in front of it and was therefore not independent of them. According
  to its report it retrieved 35 stars from the archive itself. I read its
  program and did not run it.
- **Findings (Y-3).** 49 points; no error in the computations of the main
  chain, one miscount in an auxiliary program, factual errors in the abstract
  and the conclusions; about two thirds concerned statements that went beyond
  the computations, and missing checks.
- **What the steps do not replace (Y-9).** The last paragraph now also names:
  a single copy of the data, no blindness of the reviews, judgements of the
  AI system in the individual inspection of the 13 light curves. The review
  reports are not part of the public archive.
- **Smaller items (Y-2, Y-8, Y-10).** "Eleven further rounds"; for the
  references the content was compared only for the works that carry
  statements, not with the same depth for each; the figures are now in the
  list.

On 23 December at 13:00 CET Chris decided: first read the paper and the 13
light curves, then name what Chris checked personally. The appendix therefore
contains no sentence about the author's own checking. The sentence "No
astronomer examined the analysis before submission" is provisional.

## 7. Build and version for arXiv

- `paper/main.pdf`: 31 pages in the A&A layout (15 of main text with
  references, 16 of appendices), no warning, abstract 298 words. `zahlen.py`
  now has 475 consistency conditions (21 more) and writes 2,294 macros (13
  more).
- `paper/main_arxiv.pdf` and the package `paper/arxiv/`: 31 pages in the
  style file of the Open Journal of Astrophysics, no error, no overfull
  line, all 15 tables and 7 figures. The wording is the same apart from the
  words of the layout (29,734 against 29,731 words), and the text of the two
  PDFs contains the same 1,947 decimal numbers. The source of the package
  contains no comments.
- The abstract for the arXiv form is unchanged (1,842 of 1,920 characters).

## 8. Open

- The RVS spectra per transit and the comparison with the companion of
  candidate 6 in the same transits: both depend on the data server of the
  Gaia archive. The reviewer is trying the retrieval as well.
- X-6 (reference Strassmeier et al. 2000).
- The reviewer will cross-read this build (twelfth round).
- With Chris: the author's own sentence in Appendix F, the journal, the
  reading of "known variable", whether the review reports are published, the
  endorsement for arXiv. Nothing is uploaded without Chris's explicit yes.

## Files

- Programs: `code/rvs_in_ereignissen.py`, `code/weite_paare_stichprobe.py`,
  `code/kandidat6_astrometrie.py`
- Results: `ergebnisse/rvs_in_ereignissen.csv`,
  `rvs_in_ereignissen_zahlen.csv`, `weite_paare_stichprobe_zahlen.csv`,
  `kandidat6_astrometrie_zahlen.csv`, each with a log (`.log`)
- Stored answers of the services: `daten/katalogabgleich/` (excerpts from
  third-party catalogues, not in the archive)
- Paper: `paper/main.pdf`, `paper/main_arxiv.pdf`, `paper/arxiv/`,
  `paper/arxiv_pruefung.txt`; parts in `paper/umbau/neu3/` (new: `F_ai.tex`)
- Reviewer's report: `gutachten/2026-12-22_nachpruefung.md`, Sections 19 and
  20; my reply: `gutachten/antwort_auf_gutachten.md`, Section 20
