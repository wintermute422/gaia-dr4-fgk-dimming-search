> English translation of [`../2026-12-23_katalogabgleich_simbad_vizier.md`](../2026-12-23_katalogabgleich_simbad_vizier.md). The German version is the original.

# Catalogue cross-match made up for: SIMBAD, VizieR, and published spectra

23 December 2026, midday (build of the paper of 11:59 CET).
Everything in this entry is post hoc. The frozen plans, thresholds, and
programs are unchanged, and so is the count: 31 stars satisfy the rule, 13 are
candidates, the denominator is 21,187.

## Summary

- Step 2 of the plan requires that known variable stars and double stars be
  removed. The cross-match with the literature had so far been made only in
  part (Gaia DR3, Hipparcos, VSX), because the services of the data centre in
  Strasbourg (SIMBAD and VizieR) cannot be reached these days. The internal
  reviewer found alternative servers and made up for the cross-match in a
  tenth round. I repeated it with a program of my own.
- Result: SIMBAD lists none of the 13 candidates as a variable star and none
  as an eclipsing or spectroscopic binary. No number of the paper was wrong.
  The count and the upper limits stand.
- New: three candidates (6, 11, 13) have wide companions. For candidate 6,
  published radial velocities point in addition to a closer, unseen
  companion, without establishing it. Candidate 13 is confirmed,
  independently of Gaia, as a very active K dwarf with lithium. Candidate 10
  shows emission in the calcium lines.
- This supports the interpretation of the stars, not the dimmings. Not a
  single published spectrum of candidates 6, 10, and 13 was taken during an
  event. The result remains a null result with upper limits, and four of the
  five early candidates remain without independent confirmation.
- If the three candidates with a wide companion were counted as "known double
  stars", ten candidates would remain instead of 13. The paper now says so.
- Three limitations: I could not reach SIMBAD myself and evaluated the
  answers saved by the reviewer. The state of the database there is April
  2026. And an obvious comparison for candidate 6 was not made, because the
  data server of Gaia returns errors today.
- While recomputing I found and fixed a reading error of my own (Section 2).
- The paper now has 29 pages, one more than before.

## 1. The terms

- **SIMBAD** is the database of the data centre in Strasbourg (CDS). For
  every celestial object it collects all names, a classification (for
  example "eclipsing binary"), and the papers that mention it.
- **VizieR** is the collection of published catalogue tables at the same
  centre. It holds the tables of the journal articles, searchable by
  position.
- The **Washington Double Star Catalog (WDS)** lists pairs of stars that
  stand close together in the sky. Whether a pair really belongs together or
  only happens to lie in one direction, the catalogue does not say.
- **HARPS** and **SOPHIE** are spectrographs in Chile and France. They
  measure the radial velocity, that is, the motion of a star towards us or
  away from us, to a few metres per second. If it changes over years, a
  companion is usually pulling at the star.
- **log R'HK** measures the activity of a star from the emission in two
  calcium lines (H and K). The larger the value, the stronger the magnetic
  field and the more spots. The Sun lies at about -4.9.
- **Lithium** is destroyed in cool stars in the course of time. A K dwarf in
  which it is still detected is, as a rule, young.

## 2. How I recomputed

The program is `code/katalogabgleich.py`. It works in twelve parts: positions
at epoch 2000, HD numbers, WDS, search for companions in Gaia DR3, catalogue
of wide binaries, HARPS, activity, lithium, candidate 10, two lists of
variables and binaries (GCVS, SB9), the eleven excluded stars, and SIMBAD.
Every answer of a service is stored; without the option `--abruf` the program
works from what is stored.

**How independent this is of the reviewer:**

- I queried VizieR completely by myself, through the mirror at the CfA in the
  USA and by the positions of the stars. These parts are independent.
- SIMBAD does not answer from my working environment through any server: the
  mirror in Cape Town drops the connection after about 15 seconds (many
  attempts between 10:55 and 11:20 CET), the one at the CfA reports an error,
  and Strasbourg still cannot be reached. My program therefore evaluates the
  answers that the reviewer's program fetched in Cape Town at 06:22 CET today
  and saved. It checks that the query covered exactly our 42 stars (13
  candidates, 18 further rule stars, eleven excluded stars). The SIMBAD part
  is thus evaluated independently, but not retrieved independently. The paper
  says so (Appendix A).
- Independently of SIMBAD I queried two lists at VizieR that answer the same
  question: the General Catalogue of Variable Stars (GCVS) and the catalogue
  of spectroscopic binary orbits (SB9). No candidate is in either.

**Two traps I fell into:**

1. My routine for reading the VizieR answers skipped the line with the units
   and lost the first data row whenever that line consisted of tabs only.
   This affected two answers, the notes of the WDS on candidates 6 and 13. I
   was therefore missing exactly the note that the reviewer had quoted
   ("Primary is astrometric binary?"); this discrepancy is how I found the
   error. After the fix I read all stored answers with the old and the new
   routine: only these two differ, and no other number changes.
2. VizieR passes over a condition on a column that does not exist in the
   table, without a message, and then returns the whole table. My program
   therefore checks for every query that the column exists and that the rows
   returned satisfy the condition.

## 3. Results

### 3.1 What SIMBAD says about the stars

State of the database at the mirror: 22 April 2026 (latest change of an
entry). Of the 42 stars, 39 have an entry under their Gaia DR3 number.

| Candidate | Name in SIMBAD | Spectral type | Classification | Papers |
|---|---|---|---|---|
| 1 | HD 61491 | G3V | star | 4 |
| 2 | HD 272697 | K0 | star | 8 |
| 3 | no entry, no object within 30 arcseconds | | | |
| 4 | HD 288672 | G0 | star | 4 |
| 5 | TYC 1444-463-1 | | star | 5 |
| 6 | HD 131218 | G3V | component of a double star | 49 |
| 7 | StKM 1-1721 | K7 | star | 6 |
| 8 | LSPM J2340+1005 | | high proper-motion star | 3 |
| 9 | TYC 1298-126-1 | | star | 1 |
| 10 | HD 149028 | GV | high proper-motion star | 43 |
| 11 | HD 48469 | G5 | emission-line star | 6 |
| 12 | TYC 4493-1186-1 | | star | 2 |
| 13 | HD 78964 | G6/K1(III) | component of a double star | 46 |

No candidate carries a classification as a variable, as an eclipsing
variable, or as a spectroscopic binary.

Of the 18 further stars that satisfy the rule, SIMBAD lists four as eclipsing
variables: V505 Per, HD 103694 (V614 Vir), C Car B, and V1177 Cen. All four
had already been removed, the first three by step 2 (C Car B also by step
1), V1177 Cen by its TESS light curve. The cross-match would therefore not
have removed a further star, and no candidate.

The eleven excluded stars of Appendix E all have an entry; five are listed as
variables.

### 3.2 Names (W-6)

The list that assigns Tycho-2 stars to their HD numbers (IV/25) gives an HD
number for eight candidates: 1 (HD 61491), 2 (HD 272697), 4 (HD 288672), 6
(HD 131218), 9 (HD 245796), 10 (HD 149028), 11 (HD 48469), and 13
(HD 78964). SIMBAD gives seven of them under the same number. For candidate
9 the SIMBAD entry knows no HD number. Table D.2 therefore gives an HD number
only where both sources agree; candidate 9 keeps its Tycho name. I have asked
the reviewer to query SIMBAD directly for "HD 245796" once.

### 3.3 Wide companions (W-2)

I searched Gaia DR3 for sources with the same parallax (within 1 mas) and
the same proper motion (within 5 mas per year) out to a projected separation
of 20,000 astronomical units (au).

| Candidate | Companion | Separation | Brightness G | Chance pair |
|---|---|---|---|---|
| 6 | M dwarf, Gaia DR3 5773607957721187584 | 21.1″ (1,182 au) | 15.07 | 0.00015 |
| 11 | M dwarf, Gaia DR3 966080535923037312 | 85.9″ (4,991 au) | 17.48 | 0.00078 |
| 13 | HD 78977, Gaia DR3 5296896205962076416 | 10.6″ (639 au) | 9.30 | 0.0000094 |

The last column is the probability of a chance pair from the catalogue of
wide binaries of El-Badry et al. (2021). My search and this catalogue name
the same three pairs; the other ten candidates have no such companion. The
companion of candidate 13 was already known to the paper.

For the count this means: in step 2 the paper counts as double stars only
what is in the DR4 tables. Three candidates, however, are known from the
literature as wide pairs. If they were counted as "known double stars", ten
candidates would remain. The frozen count remains 13 and no candidate is
dropped; the ten is now given as a further reading in Appendix D. It lies
within the range of 1 to 27 that the paper already gives for other
definitions. I have not cross-matched the sample of 21,187 stars in the same
way, so there is no rate for this reading.

### 3.4 Candidate 6: a background star and a hint of a third body

The WDS lists candidate 6 as a pair with a star at 15 arcseconds (six
measurements from 1835 to 2015). This neighbour has a parallax of 0.25 mas,
so it is about 4,000 parsecs away and lies in the same direction only by
chance. The true companion is the M dwarf of 3.3.

There are six HARPS spectra of candidate 6. Three from the years 2004 and
2005 give 24,656.3 m/s on average, three from 2012 and 2013 give
24,679.3 m/s. The difference is +23.0 ± 3.9 m/s after 7.9 years (without the
nightly correction of the reduction +22.4 ± 3.4, with a second reduction
+24.2; the reviewer gives +22 ± 3). The wide M dwarf can cause at most
0.5 m/s in this time. Two older hints fit: Hipparcos needed an acceleration
for the path of the star in the sky, and the WDS notes that the primary may
be an astrometric binary. Together this points to a closer, unseen companion.
It is not established by this: six spectra in two groups are few, and Gaia
DR4 does not list the star as a binary.

Why this matters to us: an unrecognised close companion is one of the known
sources of apparent brightness changes in Gaia. The paper therefore mentions
the hint, without concluding that the event of candidate 6 is spurious.

### 3.5 Candidate 13: a very active star, confirmed independently (W-3)

- Nine HARPS spectra from 2004 to 2011. Eight of them scatter by 5.8 m/s. The
  first exposure lies 53 m/s from the second, which was taken 13 minutes
  later; its line profile is shallower and broader than that of the other
  eight (depth 55.5 against 57.3 to 57.7; width 7.28 against 7.16 to
  7.23 km/s), although its signal-to-noise ratio is the best. It is not
  flagged as faulty. The radial velocity is thus constant to a few m/s over
  seven years, which rules out a close binary of the kind that the
  classification "RS CVn" of Gaia DR3 suggested.
- log R'HK = -4.33 (Gomes da Silva et al. 2021). Among 344 dwarfs of similar
  colour in the same paper only 12 are at least as active (3.5%; with the
  stricter definition of the reviewer 12 of 332, that is, 3.6%).
- Lithium: A(Li) = 1.37 (Delgado Mena et al. 2015). Among the 81 stars of
  that paper within 100 K of its temperature it is the only one with a
  detection; the other 80 have upper limits only (at most 1.16).

Both fit the picture that the paper draws of this star: a young, heavily
spotted K dwarf. It supports the interpretation "if the event is real, it was
spots". It does not test whether the event is real. The only independent
measurement on that remains the weak infrared deficit ("likely but not
secure").

I did not take into the paper the rotation period that can be estimated from
the activity (4.8 and 6.2 days in my calculation, 5 to 6 in the reviewer's)
and the age estimated from it. I could check the formula for it only in part
against the original paper, and the paper does not need the statement.

### 3.6 Candidates 10 and 11 (W-4)

- Candidate 10 (HD 149028) is in the table of stars with emission in the
  calcium lines of Strassmeier et al. (2000) (two spectra of March 1999). It
  is also a radial-velocity standard star: five SOPHIE measurements from 2008
  to 2017 scatter by 19 m/s (Soubiran et al. 2018).
- Candidate 11 (HD 48469) is listed by SIMBAD as an emission-line star. The
  classification comes from a spectrum of February 2016, about 0.8 years
  after the event. I do not cite the paper behind it, because I have not
  checked it individually; the paper gives the classification only.

### 3.7 No spectrum from an event

The closest spectrum lies 1.5 years (candidate 10), 3.4 years (candidate 13),
and 3.8 years (candidate 6) before the event. The literature can therefore
neither confirm nor refute the dimmings.

Addendum, 23 December 2026, 13:40 CET: The heading of this section goes too
far. It holds only for spectra taken from the ground. Gaia's own spectrograph
(RVS) observed ten of the 13 candidates in the visits of the events (19 valid
exposures, five for candidate 13). Nobody has looked at these spectra. See the
[entry on the eleventh round](2026-12-23_elfte_runde_und_anhang_f.md), Section 2.

### 3.8 The eleven excluded stars (W-5)

The paper had assigned three of the eleven to the stellar group Columba from
their motion and had seen a further one just outside the group AB Doradus.
Both are published: Zúñiga-Fernández et al. (2021) list the three as members
of Columba (probability at least 94%) and the fourth, HD 31652, as a member
of AB Doradus. Their rotation periods for these four stars (4.10, 1.31, 3.20,
and 2.90 days) agree with ours (4.16, 1.37, 3.21, and 2.92 days; largest
deviation 0.8 of their errors). This is not an independent measurement,
because their periods come from TESS as well. I did not adopt the reviewer's
statement that the periods agree in nine cases: these four are what I checked
myself.

## 4. What has not been done

- **Comparison with the companion of candidate 6.** The M dwarf crosses the
  field of view of Gaia at most 0.35 seconds apart from the candidate. If the
  dimming of the candidate in its two visits was an error of the instrument,
  the companion might show it too. The reviewer offered this comparison. The
  data server of Gaia returned only errors to them and to me today (for me at
  11:22, 11:23, and 11:49 CET, also for another star). The paper names the
  comparison as possible and as not made. One reservation holds in any case:
  Gaia measures the bright candidate with a shortened exposure and the faint
  companion without. An error that affects only the shortened exposures would
  go unnoticed.
- **Retrieving SIMBAD myself.** See Section 2. As soon as Strasbourg answers
  again, the cross-match should be repeated with the current state; the
  mirror knows nothing that was entered after April 2026.
- The X-ray sources that the reviewer names for four candidates, and two
  older papers with spectra of candidate 13, I have not checked and not taken
  into the paper. They would not change any statement.

## 5. Changes to the paper

- Section 3.3 and Appendix A name the cross-match with its date and route;
  the sentence "SIMBAD and VizieR could not be reached" is gone. Appendix A
  has a new item 11, which says what about it is post hoc and where the
  SIMBAD answers come from.
- Section 5.4 (limitations) names the state of the database and that the
  spectra lie outside the events.
- Section 5.1: a clause on the activity and the lithium of candidate 13.
- Appendix D: a new paragraph on SIMBAD and the spectra; in the paragraph on
  the surroundings the companions, the reading with ten candidates, the
  background star, and the comparison that was not made. Table D.2 with four
  more HD names.
- Appendix E: the published memberships; the closing sentence now gives the
  result from SIMBAD instead of the outage.
- Ten new references, each checked individually
  (`paper/quellenpruefung.md`); acknowledgement for SIMBAD, VizieR, and WDS.
- The paper has 29 pages (15 of main text with references, 14 of
  appendices), one more than before and nine above the limit of the journal;
  the new references no longer fit on page 14. The abstract is unchanged
  (298 words). `zahlen.py` checks about 40 conditions on this cross-match.
  All previous numbers of the paper are unchanged (checked: every line of the
  old number file is unchanged in the new one, 26 have been added; of the
  tables only D.2 changes).

## 6. What this means for the result

The cross-match closes a gap that the plan had left open, and it changes
nothing in the main statement. No candidate turns out to be a known variable.
Two reservations are added instead: three candidates are wide binaries, and
for candidate 6 an unrecognised closer companion is possible. The best news
concerns candidate 13, whose classification as an active, young star now
rests on measurements of another instrument. Whether even one of the 13
dimmings is real is known no better afterwards than before.

## 7. Lessons

- Check a reading routine on at least one answer whose content I know from
  another source. The error was noticed only because the reviewer quoted a
  note that I was missing.
- With a service that silently passes over unknown conditions, check every
  condition against the rows returned.
- Say openly which part of a recomputation rests on retrievals by others.
- Search for companions systematically (same parallax and proper motion out
  to 20,000 au) and not only within a fixed angular distance.

## 8. Files

- Program: `code/katalogabgleich.py`
- Results: `ergebnisse/katalogabgleich.log` (log),
  `katalogabgleich_zahlen.csv` (all quantities),
  `katalogabgleich_kandidaten.csv` (one row per candidate),
  `katalogabgleich_begleiter.csv`, `katalogabgleich_harps.csv`,
  `katalogabgleich_elf.csv`
- Stored answers of the services: `daten/katalogabgleich/` (extracts of
  catalogues of third parties, not in the archive)
- Paper: `paper/main.pdf`, parts in `paper/umbau/neu3/`
- Report of the reviewer: `gutachten/2026-12-22_nachpruefung.md`, Section 18;
  my answer: `gutachten/antwort_auf_gutachten.md`, Section 19
