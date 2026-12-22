# Paper draft

"How often do nearby FGK dwarfs dim? A search of *Gaia* DR4 epoch photometry within 100 pc with pre-specified detection rules",
by Christian O. Menz. Revised draft of 22 December 2026, in the layout of *Astronomy & Astrophysics*. Not submitted, not peer reviewed.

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

| File | Content |
|---|---|
| `main.tex` | The complete source of the text. It contains no hand-typed result: every number is a macro from `numbers.tex`, and the larger tables are read from `tab/`. |
| `main.pdf` | The built draft (24 pages: 13 of main text with references, 11 of appendices). This exceeds the limit of A&A (12 + 8); the text has not been shortened to fit, because the choice of journal is open. |
| `numbers.tex`, `tab/` | Written by `zahlen.py` from the files in `../ergebnisse/` (including `../ergebnisse/gutachten/`, the calculations made for the revision) and `../daten/`. Do not edit by hand. |
| `zahlen.log` | The same numbers as a plain list, one macro per line. |
| `abb/` | Figures, drawn by `abbildungen.py` (`fleckenfarbe.py` is the black-body estimate for starspots used by `zahlen.py` and in one of the figures). |
| `refs.bib` | Written by `quellen/baue_bib.py`: 87 entries, of which the paper cites 81. |
| `quellenpruefung.md` | For each reference: how it was checked against the original, and which entries are cited (in German). |
| `quellen/` | How the references were checked. `hole_arxiv.py` fetched the arXiv record of each paper (`ids.txt`, `ids_gutachten.txt` for those added in the revision, and `ids_unruhige.txt` for the seven added with the vetting of the eleven excluded stars; `arxiv_angaben.json`); `bib_abgleich.py` looked the same papers up in the reference lists of other papers; `bib_belege.py` wrote `bib_belege.csv`, which names every such entry for the 36 references checked in that way. Rows marked "nein" there cite the preprint or, for Ricker et al., the 2014 conference version of the same paper. |
| `baue.sh` | Builds the PDF (pdflatex, bibtex, pdflatex twice). |
| `abstract_woerter.py` | Counts the words of the abstract: 286. The journal class counts about two more and allows 300. |

## How to rebuild

Run from this folder, after the programs in `../code/` have written their results:

```
python zahlen.py ../ergebnisse ../daten      # numbers.tex, tab/*.tex, zahlen.log
python abbildungen.py ../ergebnisse ../daten # abb/*.pdf and abb/*.png (optionally followed by names: sample candidates efficiency ensemble time thirteen restless)
(cd quellen && python baue_bib.py)           # refs.bib, quellenpruefung.md
bash baue.sh main                            # main.pdf
```

`zahlen.py` contains about 260 consistency checks and stops with an error if one of them fails, for example if a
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
