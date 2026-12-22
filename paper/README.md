# Paper draft

"How often do nearby FGK dwarfs dim? A search of *Gaia* DR4 epoch photometry within 100 pc with pre-specified detection rules",
by Christian O. Menz. Revised draft of 22 December 2026, in the layout of *Astronomy & Astrophysics*. Not submitted, not peer reviewed.

The first complete draft of 19 December 2026 was revised after an internal review of 21 December 2026. What the review
found, what was changed, and what was cut is recorded in the lab notebook
([German](../laborbuch/2026-12-21_ueberarbeitung_nach_gutachten.md),
[English](../laborbuch/en/2026-12-21_ueberarbeitung_nach_gutachten.md)).

| File | Content |
|---|---|
| `main.tex` | The complete source of the text. It contains no hand-typed result: every number is a macro from `numbers.tex`, and the larger tables are read from `tab/`. |
| `main.pdf` | The built draft (20 pages: 12 of main text with references, 8 of appendices). |
| `numbers.tex`, `tab/` | Written by `zahlen.py` from the files in `../ergebnisse/` (including `../ergebnisse/gutachten/`, the calculations made for the revision) and `../daten/`. Do not edit by hand. |
| `zahlen.log` | The same numbers as a plain list, one macro per line. |
| `abb/` | Figures, drawn by `abbildungen.py` (`fleckenfarbe.py` is the black-body estimate for starspots used by `zahlen.py` and in one of the figures). |
| `refs.bib` | Written by `quellen/baue_bib.py`: 80 entries, of which the paper cites 74. |
| `quellenpruefung.md` | For each reference: how it was checked against the original, and which entries are cited (in German). |
| `quellen/` | How the references were checked. `hole_arxiv.py` fetched the arXiv record of each paper (`ids.txt`, and `ids_gutachten.txt` for those added in the revision; `arxiv_angaben.json`); `bib_abgleich.py` looked the same papers up in the reference lists of other papers; `bib_belege.py` wrote `bib_belege.csv`, which names every such entry for the 32 references checked in that way. Rows marked "nein" there cite the preprint or, for Ricker et al., the 2014 conference version of the same paper. |
| `baue.sh` | Builds the PDF (pdflatex, bibtex, pdflatex twice). |
| `abstract_woerter.py` | Counts the words of the abstract: 298. The journal class counts two more and allows 300. |

## How to rebuild

Run from this folder, after the programs in `../code/` have written their results:

```
python zahlen.py ../ergebnisse ../daten      # numbers.tex, tab/*.tex, zahlen.log
python abbildungen.py ../ergebnisse ../daten # abb/*.pdf and abb/*.png (optionally followed by names: sample candidates efficiency ensemble time thirteen)
(cd quellen && python baue_bib.py)           # refs.bib, quellenpruefung.md
bash baue.sh main                            # main.pdf
```

`zahlen.py` contains about 150 consistency checks and stops with an error if one of them fails, for example if a
number quoted in a sentence no longer agrees with the table it comes from.

`zahlen.py` and `abbildungen.py` need the light curves of the stars that satisfy the search rule
(`../daten/messreihen/kandidaten_besuche.pkl`, written by `../code/paper_daten.py`). The light curves are not part of
this archive; they can be retrieved from the *Gaia* archive with `../code/lade_messreihen.py`.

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
`../ergebnisse/gutachten/`. All of them are post hoc.

## Post hoc material

Everything decided or computed after the results were known is marked "post hoc" in the text and listed in
Appendix A of the paper. The frozen plans are in `../laborbuch/` (German original) and `../laborbuch/en/`.
