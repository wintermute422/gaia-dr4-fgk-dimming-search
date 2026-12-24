# Paper draft

"How often do nearby FGK dwarfs dim? A search of *Gaia* DR4 epoch photometry within 100 pc with pre-specified detection rules",
by Christian O. Menz. Revised draft of 23 December 2026, in the layout of *Astronomy & Astrophysics*. Not submitted, not peer reviewed.

The first complete draft of 19 December 2026 was revised after an internal review of 21 December 2026. What the review
found, what was changed, and what was cut is recorded in the lab notebook
([German](../laborbuch/2026-12-21_ueberarbeitung_nach_gutachten.md),
[English](../laborbuch/en/2026-12-21_ueberarbeitung_nach_gutachten.md)). The reviewer then checked the revision
finding by finding; the six corrections that followed on 22 December 2026 are described in a separate entry
([German](../laborbuch/2026-12-22_nachpruefung_und_einbau_der_elf.md),
[English](../laborbuch/en/2026-12-22_nachpruefung_und_einbau_der_elf.md)). The most important one: the upper limit for the half of the stars with the smaller scatter is
0.13%, not 0.049%, because an injected event itself raises the scatter of a star.

Also on 22 December 2026, the eleven stars that had been excluded as too variable and that lie more than 10% below
their baseline in consecutive visits were vetted one by one
([German](../laborbuch/2026-12-22_unruhige_elf_einzelpruefung.md),
[English](../laborbuch/en/2026-12-22_unruhige_elf_einzelpruefung.md)), and the result was checked and added to the paper
(Sect. 4.7, Appendix E with Fig. E.2 and Table E.3). While this was written into the paper, three of the eleven turned
out to have a wide companion of the same parallax and proper motion (`../code/unruhige_weite_begleiter.py`).

A second re-check by the reviewer on the same evening corrected the picture of these eleven stars
([German](../laborbuch/2026-12-22_zweite_nachpruefung_einordnung_der_elf.md),
[English](../laborbuch/en/2026-12-22_zweite_nachpruefung_einordnung_der_elf.md); `../code/unruhige_einordnung.py`,
`../code/kandidaten_asassn_genauigkeit.py`).
They are not one kind of event. Four were fainter for months. Five reach 10% only at the minima of their rotational
modulation. Two cannot be assigned. For none of the eleven does anything call for an explanation other than starspots.

A third re-check on the same night corrected one statement of the second
([German](../laborbuch/2026-12-22_dritte_nachpruefung_rotationsphase.md),
[English](../laborbuch/en/2026-12-22_dritte_nachpruefung_rotationsphase.md); `../code/unruhige_rotationsphase.py`).
Until then this paper said of one of the eleven stars that ASAS-SN and NEOWISE showed it at its usual brightness
during its deep visits, and that these visits were therefore probably an error of the early *Gaia* photometry. That
conclusion is withdrawn. The comparison had ignored the rotation of the star: its deep transits fall at the minimum of
a rotational modulation of 9-13% that ASAS-SN recorded in the same weeks, while the ASAS-SN nights near them sample
other phases. With the phase allowed for, *Gaia* is still 5-6% fainter than ASAS-SN at these transits (3-6% at all
four visits of that season), and the data do not say which survey is right. The star is now counted as undecided.

A fourth re-check on the same night added five points on that star, and a review written by another AI system at the
request of the author was checked point by point
([German](../laborbuch/2026-12-22_fremdes_gutachten_und_vierte_nachpruefung.md),
[English](../laborbuch/en/2026-12-22_fremdes_gutachten_und_vierte_nachpruefung.md);
`../code/unruhige_durchgaenge_3224.py`, `../code/kandidat13_w2_kalibrierung.py`,
`../code/fremdgutachten_pruefungen.py`). For the star: its deep visit of 20 February 2015 consists of two transits
through the two fields of view of *Gaia*, 1.8 hours apart and equally deep, of which the frozen cleaning rule had
rejected one. The comparison with ASAS-SN now carries uncertainties: over that season *Gaia* is 4.9 ± 1.2% fainter
(5.6 ± 1.2% after converting *G* to *V*), against 1.2 ± 0.7% for its companion.

The external review had recomputed the candidates and the tables and found the numbers correct. Its objections
concern what the numbers are said to mean, and most of them hold. What changed in the paper:

- All upper limits are now rounded upwards: the main limit is 0.019% (was 0.018%), the limit for the half of the stars
  with the smaller scatter 0.14% (was 0.13%).
- The infrared deficit of candidate 13 (1.9 ± 0.4% at 4.6 µm) withstands the documented zero-point errors of NEOWISE
  and a comparison restricted to visits of the same season. The earlier statement that it excludes an opaque occulter
  did not hold: 78% of the weight of that fit lies on one visit, and without it the result is 2.1 to 3.3 standard
  errors from grey. An opaque occulter is now called disfavoured, not excluded.
- The 13 candidates are active stars, but not more active than other stars of the same photometric scatter. Their
  activity therefore says nothing beyond the fact that the rule selects variable stars.
- The eleven excluded stars are more than 10% below their baseline in *G*, not in all three bands (in seven of them
  the median deficit in RP is below 10%).
- The detection efficiency depends strongly on the number of visits: for the event that sets the main limit it is
  63% for stars with 30 to 34 visits and 95% for stars with 45 or more.

A fifth re-check on 23 December 2026 found no wrong number in that build and six small points
([German](../laborbuch/2026-12-23_fuenfte_nachpruefung_vergleichssterne.md),
[English](../laborbuch/en/2026-12-23_fuenfte_nachpruefung_vergleichssterne.md);
`../code/kandidat13_w2_vergleichssterne.py`). Five concern wording and rounding, for example a formula that printed
3.0 where 2.996 was used, and a lower bound of 2.97 standard errors that was quoted as "at least 3.0". The sixth is a
new measurement, asked for by the external review and first made by the internal reviewer: against eight field stars
in the same NEOWISE frames, instead of against its companion, candidate 13 is 1.7 ± 0.4% fainter at 4.6 µm in its
three early visits (4.8 standard errors with the robust scatter of the later visits, 3.8 with their standard
deviation), and 1.3 ± 0.6% if a linear trend over the later visits is allowed for. The summed light of candidate and
companion falls by 0.9 ± 0.3%. What the paper says about the cause is unchanged: an opaque occulter is disfavoured,
not excluded.

A sixth re-check on the same day again found no wrong number, and four small points on candidate 13
([German](../laborbuch/2026-12-23_sechste_nachpruefung_blenden_und_bildguete.md),
[English](../laborbuch/en/2026-12-23_sechste_nachpruefung_blenden_und_bildguete.md);
`../code/kandidat13_w2_blenden.py`). Together with a further check of my own they make the infrared support for that
event weaker than the paragraph above suggests. The early NEOWISE visits contain more exposures of the best image
quality than the later ones (79% against 44%); with such exposures alone the deficit is 1.3 ± 0.7%. The deficit is
smaller in the better-fitted half of the exposures (1.1 to 1.3%) than in the other half (2.1 to 3.2%), and in the
better-fitted half the summed light of candidate and companion shows no significant deficit (0.2 to 0.7% in three
divisions, with errors of 0.3 to 0.4%). Aperture
photometry of the pair as a whole, which involves no profile fit, gives 0.7 to 1.3% with errors of 0.3 to 0.6%, and
only 0.1 to 0.6% against a linear trend. Both stars carry a warning flag for scattered light in nearly all exposures.
Over twelve readings the deficit of the candidate is 1.1 to 1.8% and lies 1.6 to 4.4 standard errors from zero; no
reading gives a brightening. The paper now calls the infrared deficit likely but not secure. Its other conclusions
are unchanged: a null result with upper limits.

A seventh re-check confirmed these numbers and the wording "likely but not secure", and left five small points on the
same passage ([German](../laborbuch/2026-12-23_siebte_nachpruefung_trennlinie_und_zufallsauswahl.md),
[English](../laborbuch/en/2026-12-23_siebte_nachpruefung_trennlinie_und_zufallsauswahl.md)). The values of the
better-fitted half depend on the exact dividing line: moved by a few percentiles, it gives 0.8 to 1.4% for the
candidate and 0.2 to 0.4% for the summed light, so that the lower end of the range of twelve readings is not a
bound. Against 20,000 random selections of the same number of exposures per visit, a difference between the better
and the more poorly fitted part as large as observed occurs in fewer than 1%, about 10%, and about 2% of the cases
for the three divisions; in two of them the dependence of the deficit on the fit quality is therefore unlikely to be
chance. These fractions are given coarsely because the last digit of a fraction from 20,000 draws depends on the
seed: the archived run gives 0.48 ± 0.05%, 9.28 ± 0.21%, and 2.00 ± 0.10%, whereas larger runs with other seeds
(100,000 draws in a cross-check, 200,000 to 1.2 million in the eighth re-check) give 0.4%, 9.6 to 9.7%, and 2.0%.
With a different seed, the check in `zahlen.py` described below would stop in about 5% of the cases although the
statements hold (count of the ninth re-check, which left no further point); in that case draw more often rather than
widen the limits. The verdict of the paper is unchanged.

On 23 December 2026 the cross-match with SIMBAD and with catalogues at VizieR was made up for. It had not been
possible before, because the services at CDS were unreachable; it was made through mirrors, first by the internal
reviewer (tenth round) and then with `../code/katalogabgleich.py`
([German](../laborbuch/2026-12-23_katalogabgleich_simbad_vizier.md),
[English](../laborbuch/en/2026-12-23_katalogabgleich_simbad_vizier.md)). SIMBAD (database as of April 2026) lists no
candidate as a variable star or as an eclipsing or spectroscopic binary; the four eclipsing binaries it lists among
the 18 other stars that satisfy the rule had already been removed. Three candidates (6, 11 and 13) have wide
companions with a common proper motion, and for candidate 6 published radial velocities point to a closer, unseen
companion without establishing it. Published spectra describe candidate 13
as a very active K dwarf with lithium, which fits the reading of its event as spots and does not test the event
itself. No published ground-based spectrum of candidates 6, 10 and 13 was taken during an event. The counts and limits
of the paper are unchanged; the new text (Sect. 3.3, 5.4, Appendices A, D and E) and ten new references add a page.

The eleventh round of the internal review (23 December 2026) read that build and the draft of a new Appendix F. Its
points were checked with programs of this project and worked in on the same day
([German](../laborbuch/2026-12-23_elfte_runde_und_anhang_f.md),
[English](../laborbuch/en/2026-12-23_elfte_runde_und_anhang_f.md)). *Gaia*'s own spectrograph did observe during the
events: DR4 lists 19 valid RVS exposures in the event visits of ten candidates, five of them for candidate 13
(`../code/rvs_in_ereignissen.py`). According to the DR4 table of source flags the epoch spectra exist; the data server
of the archive did not deliver them that morning. They were examined in the twelfth round (below). Wide companions are common (12.7% of the stars of the
effective sample have one in the catalogue of El-Badry et al. 2021, so that three among 13 candidates are not unusual;
`../code/weite_paare_stichprobe.py`). For candidate 6 the astrometry adds nothing secure to the radial velocities: the
catalogue note goes back to the Hipparcos acceleration solution, and the proper motions of Hipparcos and *Gaia* show
no significant anomaly (`../code/kandidat6_astrometrie.py`). The new Appendix F, "Use of generative AI and validation
of the results", says which steps were taken to test the results, how far each of them reaches, and what they do not
replace. No count or limit of the paper changed; three references were added.

In the twelfth round (23 December 2026) the data server answered again, and the internal review retrieved and
analysed these spectra according to a plan it had filed beforehand. This project recomputed everything with programs
of its own and added a new Sect. 4.3, a figure and two tables
([German](../laborbuch/2026-12-23_spektren_aus_den_ereignissen.md),
[English](../laborbuch/en/2026-12-23_spektren_aus_den_ereignissen.md)). In the 11 unblended spectra taken during the
events of eight candidates, the cores of the Ca II infrared triplet are filled in relative to the other spectra of
the same star, on average by 6.8 ± 0.5% of the core flux; no random selection of other spectra reaches this. This is
enhanced chromospheric emission, which supports a dimming by magnetically active regions (starspots) and is not what
an occulting body or dust produces. Four controls speak against an instrumental origin (other lines unchanged, radial
velocities unchanged, excess confined to the line centres, other stars recorded in the same transits unremarkable),
and there is no trend with time. The limits: the evidence is that of the group. Taken singly, the excess reaches three
standard errors for three candidates and stray light is excluded in every version of the control for two; both hold
for candidates 8 and 13 only, and even for these the excess is 2.8 and 2.2 standard errors once the mean of the
neighbouring stars is subtracted. For candidate 3 the filling may be instrumental. Five candidates (4, 6, 9, 10, 11)
and the deepest visit of candidate 13 have no usable spectrum. The whole analysis is post hoc, and an occulting body
is not excluded by it. No count or limit of the paper changed.

In the thirteenth round (23 December 2026, evening) the internal review recomputed these numbers with a new program
of its own, found none wrong, and left eight small points, which are worked in (addendum at the end of the same lab
notebook entry). Three of them concern content: for the single candidates the wording is now the one given above;
the ratio expected for interstellar-like dust in the wavelength range of the spectrograph is about 0.62 (not 0.76,
which holds for the *G*_RP band), so that the measured ratio of the depths, 0.70 ± 0.11, lies between dust and spots
and still does not separate them; and of the four versions of the line control two are shifted by the way the
template is built, one against the result and one in its favour, so that the paper quotes one of the two unshifted
versions and names the other. A fourteenth round read the changed passages, found no number wrong and no point of
content left, and asked for two wordings (the count of rounds in Appendix F and one parenthesis in Sect. 4.3). The
build of 23 December 2026, 18:36 CET, differs from the one that was read (18:12 CET) at these two places only.

On 24 December 2026 the data server of the *Gaia* archive answered again, and three things were added, all of them
post hoc ([German](../laborbuch/2026-12-24_nachbarn_ausserhalb_der_stichprobe.md),
[English](../laborbuch/en/2026-12-24_nachbarn_ausserhalb_der_stichprobe.md)). First, a control for the five candidates
that the pre-specified neighbour control could not test (2, 3, 4, 6 and 7), with comparison stars outside the sample.
Its plan (`../ergebnisse/nachbarn_nicht_pruefbare_plan.md`) was in this archive before any light curve of these stars
had been stored. For all five events the comparison stars show no dimming in the transits of the event, where a common
dimming of half the depth of the event would have been 34 to 59 times their nominal error. This excludes, for these
five events, a disturbance of half their depth that affects all stars of a transit alike, and nothing more. 23 of the
30 comparison stars are fainter than their candidate, so an error that depends on the brightness of the single star is
not excluded; no dimming is confirmed as real, and the count of 13 candidates does not change. A weak hint from the
eight testable candidates, that neighbouring stars share a small part of the dimming, is not reproduced with the new
comparison stars. Second, this project retrieved all epoch spectra itself (28 of 28 files for the candidates, 50 files
for the 25 neighbouring stars); every table has the same content as the copy of the internal review. Third, the
program of the catalogue cross-match asked SIMBAD itself through a mirror; its tables came out byte-identical. In its
fifteenth round the internal review repeated the new control independently (its own query for the comparison stars,
its own retrieval of all light curves, its own program), found no number wrong and left thirteen points. Three of them
were necessary corrections of wording: one sentence about what had been seen before the result, the word "strength"
where the program uses the depth of the deepest visit, and the count of the rounds. All thirteen are worked in
(addendum at the end of the same lab notebook entry); among them are two variants of the control, one with only the
measurements taken in the same CCD row and field of view as the candidate and one with only the comparison stars
brighter than *G* = 12, in which all five events remain without a common dimming. The review confirmed the build of
10:25 CET by comparing its sources with those of the build it had read (08:59 CET) and by recomputing the 21 new
numbers. Reading the changed sentences once more, this project then found three of them in Appendix E to be inexact,
which the review had not noticed, and corrected them (the split of the 18 visits by direction, "three times as large
as", and the range of a remark on random draws). The build of 24 December 2026, 10:39 CET, differs from the confirmed
one in these three sentences and two new numbers only; the review compared them as well.

| File | Content |
|---|---|
| `main.tex` | The complete source of the text. Most measured numbers are macros from `numbers.tex`, and the larger tables are read from `tab/`. A few measured values in the appendices and in the account of the trial runs are typed by hand (Appendix F of the paper says so); some of them are covered by checks in `zahlen.py`. |
| `main.pdf` | The built draft in the layout of A&A (36 pages: 17 of main text with references, 19 of appendices). A&A is no longer the intended journal, so its page limit (12 + 8) does not apply and the text has not been shortened. The version meant for arXiv is `main_arxiv.pdf`. |
| `main_arxiv.pdf`, `arxiv/` | The same paper in the style of the Open Journal of Astrophysics (36 pages) and the source package it is compiled from (`ms.tex`, `numbers.tex`, `openjournal.cls`, `tab/`, `abb/`); see "The version for arXiv" below. Not uploaded anywhere. |
| `arxiv_pruefung.txt` | Report of `arxiv_fassung.py` and `baue_arxiv.sh`: comparison of the wording and of the numbers of the two versions, errors and warnings of the build. |
| `numbers.tex`, `tab/` | Written by `zahlen.py` from the files in `../ergebnisse/` (including `../ergebnisse/gutachten/`, the calculations made for the revision) and `../daten/`. Do not edit by hand. |
| `zahlen.log` | The same numbers as a plain list, one macro per line. |
| `abb/` | Figures, drawn by `abbildungen.py` (`fleckenfarbe.py` is the black-body estimate for starspots used by `zahlen.py` and in one of the figures). |
| `refs.bib` | Written by `quellen/baue_bib.py`: 102 entries, of which the paper cites 96. |
| `quellenpruefung.md` | For each reference: how it was checked against the original, and which entries are cited (in German). |
| `quellen/` | How the references were checked. `hole_arxiv.py` fetched the arXiv record of each paper (`ids.txt`, `ids_gutachten.txt` for those added in the revision, `ids_unruhige.txt` for the seven added with the vetting of the eleven excluded stars, `ids_zehn.txt` for the eight added with the catalogue cross-match of 23 December 2026, and `ids_elf.txt` for the three added in the eleventh round; `arxiv_angaben.json`); `bib_abgleich.py` looked the same papers up in the reference lists of other papers; `bib_belege.py` wrote `bib_belege.csv`, which names every such entry for the 36 references checked in that way. Rows marked "nein" there cite the preprint or, for Ricker et al., the 2014 conference version of the same paper. |
| `baue.sh` | Builds the PDF (pdflatex, bibtex, pdflatex twice). |
| `abstract_woerter.py` | Counts the words of the abstract: 298. The journal class counts about two more and allows 300. |
| `arxiv_fassung.py`, `baue_arxiv.sh` | Convert `main.tex` into the version for arXiv and the Open Journal of Astrophysics (class `openjournal.cls`) and compile it in an empty folder; see "The version for arXiv" below. |
| `vorlage_ojap/openjournal.cls` | The style file of the Open Journal of Astrophysics (version of 24 October 2026, LaTeX Project Public License), unchanged, taken from the source of a published paper of that journal at arXiv (arXiv:2612.31075). |
| `arxiv_kurzfassung.txt` | The abstract as plain text for the submission form of arXiv, written by `arxiv_fassung.py`: 1,842 characters (the form allows 1,920). |

## How to rebuild

Run from this folder, after the programs in `../code/` have written their results:

```
python zahlen.py ../ergebnisse ../daten      # numbers.tex, tab/*.tex, zahlen.log
python abbildungen.py ../ergebnisse ../daten # abb/*.pdf and abb/*.png (optionally followed by names: sample candidates efficiency ensemble time thirteen restless)
(cd quellen && python baue_bib.py)           # refs.bib, quellenpruefung.md
bash baue.sh main                            # main.pdf
```

### The version for arXiv

Astronomy & Astrophysics is no longer the intended journal (decision of the author of 23 December 2026: a journal that is
free or cheap for authors, and arXiv before that). The class of A&A prints "A&A proofs" and "© ESO" on the pages and
may not be redistributed, so the paper is converted for arXiv into the style file of the Open Journal of Astrophysics:

```
bash baue_arxiv.sh                           # arxiv/ (the package), main_arxiv.pdf, arxiv_pruefung.txt, arxiv_kurzfassung.txt
```

`arxiv_fassung.py` changes only what depends on the class: preamble, title block, abstract (the five parts of the A&A
structure become one paragraph without the labels), acknowledgements, the start of the appendix, table notes, and the
reference list (the content of `main.bbl` is inserted). All comments are removed, because arXiv publishes the source, and
tables wider than the column are scaled down to its width (by at most 5%). The wording is not touched. `baue_arxiv.sh`
compiles the result in an empty folder that holds only the files of the package and compares the two versions:
checked on the build of 24 December 2026, 10:39 CET, the new version has 36 pages, the words of the source differ in five
places that belong to the layout ("Received", "accepted", the "1" at the author's name, and the "pc" of the title are
gone, the heading "Acknowledgements" is added), and the text of the two PDFs contains the same 2,318 decimal numbers.
The package is in `arxiv/`, the compiled version is `main_arxiv.pdf`. Nothing has been
uploaded or submitted. Lab notebook: [German](../laborbuch/2026-12-23_arxiv_fassung_und_anhang_zur_pruefung.md),
[English](../laborbuch/en/2026-12-23_arxiv_fassung_und_anhang_zur_pruefung.md).

`zahlen.py` contains about 470 consistency checks and stops with an error if one of them fails, for example if a
number quoted in a sentence no longer agrees with the table it comes from.

`zahlen.py` and `abbildungen.py` need the light curves of the stars that satisfy the search rule
(`../daten/messreihen/kandidaten_besuche.pkl`, written by `../code/paper_daten.py`). The light curves are not part of
this archive; they can be retrieved from the *Gaia* archive with `../code/lade_messreihen.py`. Figure E.2 and the
numbers for the eleven excluded stars need the files that `../code/unruhige_abruf.py` and
`../code/unruhige_pruefung.py` write to `../daten/unruhige/` and `../ergebnisse/unruhige/`; the two files with the
visits of these stars (`besuche_gaia_elf.csv`, `besuche_neowise_elf.csv`) are light curves and not in the archive
either. The numbers on what the deep visits of these stars are come from `../ergebnisse/unruhige/einordnung*.csv`,
which `../code/unruhige_einordnung.py` writes from the ASAS-SN, NEOWISE and TESS light curves in `../daten/unruhige/`
(not in the archive; `unruhige_abruf.py` and the option `--abruf` of that program fetch them again), and, for the
star whose deep transits are compared with ASAS-SN and NEOWISE at their rotational phase, from
`../ergebnisse/unruhige/rotationsphase_zahlen.csv`, which `../code/unruhige_rotationsphase.py` writes (its option
`--abruf` fetches the single NEOWISE exposures of that star). How precisely a
*Gaia* visit of a candidate can be compared with ASAS-SN is in
`../ergebnisse/gutachten/kandidaten_asassn_genauigkeit.csv`, written by `../code/kandidaten_asassn_genauigkeit.py` from
the ASAS-SN light curves in `../daten/asassn/`.

The numbers of the catalogue cross-match of 23 December 2026 (SIMBAD entries, names, wide companions, published
radial velocities, activity indices and lithium abundances) come from `../ergebnisse/katalogabgleich_zahlen.csv` and
`../ergebnisse/katalogabgleich_kandidaten.csv`, written by `../code/katalogabgleich.py`. With the option `--abruf`
that program queries catalogues at a VizieR mirror and asks SIMBAD; without it, it reads the answers it has stored in
`../daten/katalogabgleich/`. These stored answers are extracts of catalogues of third parties and are not in the
archive. On 23 December 2026 no SIMBAD mirror answered from the machine on which the program ran, and it
evaluated the SIMBAD answers that the program of the internal reviewer had saved on the same morning
(`../daten/katalogabgleich/simbad_gutachter/`, also not in the archive). On 24 December 2026 a mirror answered
and the program asked SIMBAD itself (database as of April 2026; the log names the address). The tables of the
candidates, of the companions and of the other evaluations are byte-identical with those from the saved
answers. In `katalogabgleich_zahlen.csv` only the origin of the answers changes, and two cone searches are
added that the saved answers did not contain and that the paper does not use. A later rerun with `--abruf` may
meet a newer state of the database.

The numbers of the eleventh round (23 December 2026) come from three files. `../ergebnisse/rvs_in_ereignissen_zahlen.csv`
is written by `../code/rvs_in_ereignissen.py`, which needs the light curves and asks the *Gaia* archive for the table
of RVS transits of the 13 candidates. `../ergebnisse/weite_paare_stichprobe_zahlen.csv` is written by
`../code/weite_paare_stichprobe.py`, which fetches the pairs of El-Badry et al. (2021) with a parallax above 9.5 mas
from VizieR. `../ergebnisse/kandidat6_astrometrie_zahlen.csv` is written by `../code/kandidat6_astrometrie.py` from
three catalogues at VizieR. The stored answers are in `../daten/katalogabgleich/` and, like the others there, not in
the archive.

The numbers of the twelfth round (23 December 2026, Sect. 4.3) come from `../ergebnisse/rvs_spektren_*.csv`. They are
written by three programs: `../code/rvs_spektren_ereignisse.py` (the spectra of the candidates; about three minutes),
`../code/rvs_spektren_nachbarn.py` (other stars recorded in the same transits) and `../code/rvs_spektren_zeitgang.py`
(the course with time). All three read the epoch spectra and per-transit values of the RVS under
`../daten/messreihen/rvs_epochen/`, which are treated like the light curves and are not in the archive. These files
were retrieved from the *Gaia* archive by the internal review (products `EPOCH_SPECTRUM_RVS` and
`EPOCH_PARAMETERS_RVS_SINGLE`, by DataLink, without login). `../code/rvs_abruf_holen.sh` repeats the retrieval for the
candidates, and `../code/rvs_abruf_vergleich.py` compares the result with the copies of the review
(`../ergebnisse/rvs_abruf_vergleich.csv`): on 23 December 2026 the data server answered 17 of the 28 requests, on
24 December all 28, and every table has the same content as the copy of the review (442 spectra).
`../code/rvs_abruf_nachbarn_holen.sh` and `../code/rvs_abruf_nachbarn_vergleich.py` do the same for the 25
neighbouring stars (50 files, 851 spectra, all with the same content;
`../ergebnisse/rvs_abruf_vergleich_nachbarn.csv`). The evaluating programs still read the copies of the review;
the retrieval of this project serves the comparison. The selection list of the neighbouring stars is that of the
review; the program checks the list against the per-transit values and recomputes the rest.

The numbers of the control with comparison stars outside the sample (24 December 2026) come from
`../ergebnisse/nachbarn_nicht_pruefbare_zahlen.csv`, `nachbarn_nicht_pruefbare.csv` and
`nachbarn_nicht_pruefbare_sterne.csv`, written by `../code/nachbarn_nicht_pruefbare.py`. With the option `--abruf`
that program selects the comparison stars with a query to the *Gaia* archive and retrieves their light curves
(without login); without it, it computes from the light curves stored under
`../daten/messreihen/nachbarn_nicht_pruefbare/`, which are not in the archive. The plan
(`../ergebnisse/nachbarn_nicht_pruefbare_plan.md`) was filed before the retrieval; its addenda of 24 December
record the result and the corrections. In the file of numbers, the keys that contain `ruhig`, `_genau` or `e2`
belong to supplements written after the result had been seen (Appendix A of the paper lists them).

Three further inputs were added on the night of 22 December 2026. `../ergebnisse/unruhige/durchgaenge_3224_zahlen.csv`
(written by `../code/unruhige_durchgaenge_3224.py`) holds the single transits of the deep visits of the eleven
excluded stars, including those that the cleaning rejected, and the comparison of one of them with ASAS-SN with
uncertainties. `../ergebnisse/kandidat13_w2_kalibrierung_zahlen.csv` (written by
`../code/kandidat13_w2_kalibrierung.py`) holds the checks of the infrared deficit of candidate 13; that program reads
the single NEOWISE exposures of the candidate and its companion and the zero-point residuals per scan from
`../daten/neowise13/`, which is not in the archive (the option `--abruf` fetches all three again from IRSA).
`../ergebnisse/fremdgutachten/pruefungen_zahlen.csv` (written by `../code/fremdgutachten_pruefungen.py`) holds the
remaining recomputations: activity ranks against matched control stars, efficiency by number of visits, median depths
per band of the excluded stars, and the counts of the trend and ensemble sections.

One more input was added on 23 December 2026. `../ergebnisse/kandidat13_w2_vergleichssterne_zahlen.csv` (written by
`../code/kandidat13_w2_vergleichssterne.py`) holds the comparison of candidate 13 with field stars. That program reads
an extract of the AllWISE catalogue around the candidate and the single NEOWISE exposures of nine stars, also from
`../daten/neowise13/` (not in the archive; the option `--abruf` fetches them again from IRSA, which takes about ten
minutes), and it uses the exposures and the residuals that `kandidat13_w2_kalibrierung.py` has stored there.

A further input was added on 23 December 2026 with the sixth re-check. `../ergebnisse/kandidat13_w2_blenden_zahlen.csv`
and `../ergebnisse/kandidat13_w2_blenden_tabelle.csv` (written by `../code/kandidat13_w2_blenden.py`) hold the checks
of the warning flags, of the image quality, of the quality of the profile fits, and of the aperture magnitudes of
candidate 13 and its companion. That program reads the single NEOWISE exposures of the pair and of the eight
comparison stars once more, with the columns of the apertures and of the image quality
(`../daten/neowise13/blenden_*.csv`, not in the archive; the option `--abruf` fetches them again from IRSA, which
takes about eight minutes). Since the seventh re-check the same program also writes
`../ergebnisse/kandidat13_w2_blenden_trennlinie.csv` (the better-fitted part for dividing lines between the 35th and
the 65th percentile of the fit quality) and draws 20,000 random selections per division with a fixed seed; it
prints each fraction with its random error, and `zahlen.py` checks that the coarse fractions quoted in the paper hold
by three such errors. A run without `--abruf` takes about four minutes.

The A&A class files (`aa.cls`, `aa.bst`, `linenoaa.sty`; version 9.4 of 27 November 2025) are copyrighted by
EDP Sciences and therefore not included here. They are part of the LaTeX macro package on the A&A author pages
and have to be placed in this folder before building.

Also not included is `quellen/bib_index.json`, the index of the complete reference lists of those other papers.
`bib_abgleich.py` rebuilds it from their arXiv sources.

## The first draft and the revision

The first draft of 19 December 2026 is the state of this folder in the archive entry `22221a3`.
`../code/gutachten_gestrichene_zahlen.py` compares the numbers of the two versions. Its output is in
`../ergebnisse/gutachten/`: `gestrichene_zahlen.csv` lists the 275 numbers of the first draft that the revised text no
longer contains, each with the sentence it stood in, and `geaenderte_zahlen.csv` the six numbers whose value changed.

The calculations made for the revision are the programs `../code/gutachten_*.py`, with their logs and tables in
`../ergebnisse/gutachten/`. All of them are post hoc. Two of them were added for the re-check of 22 December 2026:
`gutachten_streuung_nach_einsetzen.py` (the scatter of a star after an event has been injected) and
`gutachten_streuung_ohne_episode.py` (the scatter of the 13 candidates outside their dimming episode).

## Post hoc material

Everything decided or computed after the results were known is marked "post hoc" in the text and listed in
Appendix A of the paper. The frozen plans are in `../laborbuch/` (German original) and `../laborbuch/en/`.
