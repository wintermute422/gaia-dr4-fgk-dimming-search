> English translation of [`../2026-12-23_arxiv_fassung_und_anhang_zur_pruefung.md`](../2026-12-23_arxiv_fassung_und_anhang_zur_pruefung.md). The German version is the original.

# Version for arXiv and the Open Journal of Astrophysics, appendix on validation

23 December 2026, 12:55 CET. No new build of the paper: `paper/main.pdf`
remains the build of 11:59 CET. This entry concerns the form in which the
paper is submitted, and a new appendix that is still a draft. The numbers,
rules, thresholds, and programs of the analysis are unchanged.

## Summary

- On 23 December Chris decided where the paper goes: to a journal that is
  free or cheap for authors, and to arXiv before that. Astronomy &
  Astrophysics is thereby out, because page charges would be due there for
  this paper. The proposed route is: arXiv first, then the Open Journal of
  Astrophysics (OJAp), a free, refereed journal that takes papers from arXiv.
  Chris has not yet finally confirmed which journal it will be. Submission is
  sequential, never to two journals at once.
- The paper can now be converted by a program from the previous version into
  the style file of the OJAp. The wording and all numbers stay the same, and
  this has been checked (Section 3).
- Where AI was used, the OJAp requires an account of how the results were
  tested. For this there is a draft of a new Appendix F. It is not yet in the
  paper (Section 4).
- Nothing has been uploaded or submitted. Only Chris can do that, and arXiv
  requires an endorsement first.

## 1. What the journal and arXiv require

Read on 23 December 2026:

- Author page of the OJAp (astro.theoj.org/for-authors): the first submission
  may have any format that arXiv accepts. For the final version the journal
  prefers its own style file. It states no length limit. The licence at arXiv
  should be CC BY. There is no copy-editing. The paper must not be under
  consideration at another journal.
- Rule of the OJAp on AI (post of the managing editor of 18 May 2026,
  https://telescoper.blog/2026/05/18/on-the-use-of-generative-ai/, with the
  same wording on the author page): no ban. The use must be stated in the
  acknowledgements. If AI was used for calculation, analysis, or figures, the
  journal requires "an account of what steps you have taken to test and
  validate these methods". Papers with invented references or with
  instructions to a language model in the text are not accepted.
- arXiv also publishes the source. Comments in the source therefore do not
  belong in it. The abstract in the form may have at most 1,920 characters.
- The class of A&A (`aa.cls`) belongs to the publisher ("all rights
  reserved") and prints "© ESO" and "A&A proofs" on the page. Neither fits a
  paper that does not go to A&A.

## 2. The style file of the OJAp

The journal offers its style file through a storage service that is not
enabled in my working environment. But it accompanies every published paper
of the OJAp in the source at arXiv. I took it from the source of
arXiv:2612.31075: `openjournal.cls`, according to its first line the version
of 24 October 2026. It is under the LaTeX Project Public License, so it may
be passed on, and it is now under `paper/vorlage_ojap/`. I have not changed
it.

The class adds two things of its own accord that are not mine: at the top of
the first page "Version" with the date of compilation, and at the end the
paragraph "This paper was built using the Open Journal of Astrophysics LaTeX
template ...". The title is set in capitals; the unit symbol "pc" stays in
lower case.

## 3. Conversion and checks

`paper/arxiv_fassung.py` reads `main.tex` (the version in the format of A&A)
and writes the folder `paper/arxiv/` from it. Only what depends on the class
is converted:

- preamble and title block (title and subtitle become one title);
- the abstract: the five parts of the A&A structure become one paragraph,
  without the labels "Context", "Aims" and so on, as is usual at the OJAp;
- the acknowledgements, the start of the appendix, and the table notes;
- the reference list: the content of `main.bbl` is inserted;
- all comments are removed;
- tables that are wider than the column are scaled down to its width.

`paper/baue_arxiv.sh` compiles the result in an empty folder that contains
only the files of the package, and writes `main_arxiv.pdf` and
`arxiv_pruefung.txt`.

Checked on the state of the build of 11:59 CET:

| Check | Result |
|---|---|
| Compilation in the empty folder | 0 errors, 0 undefined references |
| Pages | 29 (likewise 29 in the format of A&A) |
| Overfull lines | 0 |
| Tables and figures | 15 and 7, as before |
| Words of the source | 27,941 and 27,938 |
| Decimal numbers in the text of the two PDFs | 1,930 each, the same |

The difference in the words consists of exactly five: the new version lacks
"Received" and "accepted" (the date line of A&A), the "1" at the author's
name, and the "pc" of the title (it now comes from a macro there), and the
heading "Acknowledgements" is added. With A&A the labels of the abstract are
not in the source but come from the class; they therefore do not show up in
the comparison.

I looked at the whole PDF page by page in an overview, and at pages 1, 5, 6,
and 29 enlarged.

What went wrong on the way and how it is solved:

- With the default font of the class (Computer Modern), seven tables were 6
  to 43 pt wider than the column, because they are set for the narrower font
  of A&A, and the paper had 32 pages. The new version therefore loads the
  same font as the previous one (`txfonts`). After that, five tables were
  still 1 to 12 pt too wide (column 245.3 pt, full width 513.1 pt); they are
  scaled down by at most 5%.
- `amsmath` must be loaded before `txfonts` and `hyperref` before
  `orcidlink`, otherwise the compilation stops.
- The command `\ion` of the class expects a number; the paper writes
  `\ion{Ca}{ii}` as with A&A. The new version defines it as before.
- For one large figure in the appendix the class reports "A float is stuck".
  It is set nevertheless; all 22 tables and figures are in the PDF.

The same program writes the abstract as plain text for the form of arXiv to
`paper/arxiv_kurzfassung.txt`: numbers inserted, formulae in `$...$`, 1,842
characters.

## 4. Appendix F: how the results were tested (draft)

The draft is called "Use of generative AI and validation of the results" and
names what was actually tested in this project:

1. Rules, thresholds, and vetting steps stood in dated documents before any
   individual light curve of the sample was looked at. Every departure and
   every post hoc analysis is in Appendix A.
2. Tests with a known answer: inserted artificial dimmings, on which the
   upper limits rest; four known eclipsing binaries among the stars that
   satisfy the rule; and Boyajian's star, for which the chain finds no event,
   which is reported as such.
3. The measured numbers in text and tables are, apart from a few rounded
   statements, not typed by hand. `zahlen.py` computes them from the result
   files and writes them as macros (2,281 at present). It contains 454
   consistency conditions at present and stops when one does not hold. The
   appendix says "more than 2000" and "more than 400".
4. Independent recomputation: a separate session of the same AI system
   examined the first draft like a referee, rebuilt the main search from the
   wording of the plans alone, without reading the programs of the project,
   and reproduced its numbers. Its report had 49 points. In ten further
   rounds up to 23 December it re-checked the revised versions and made the
   catalogue cross-match. A second, different AI system reviewed the draft of
   22 December at Chris's request. Numbers from these reviews entered the
   paper only after the programs of the project had recomputed them.
5. Each reference was checked individually before it was cited
   (`quellenpruefung.md`).
6. Plans, programs, result files, and this lab notebook are public.

The last paragraph says what these steps do not replace: all checks come
from programs and from AI systems. The two sessions of the same system share
its training, and the second system is a language model as well. An error
that such systems have in common would therefore not have been noticed.
Where the paper rests on a judgement and not on a fixed rule, it is the
judgement of the AI system.

Before I wrote the sentence on the numbers, I searched the parts of the
paper for literally typed decimal numbers and percentages. There are 245.
Almost all are specifications (thresholds such as 2%, the grid of the
inserted events, 4.6 µm, 95%) or values from cited papers. A few are rounded
statements about results. The appendix therefore does not say "no number is
typed" but "with few exceptions for rounded statements".

Two sentences can only be confirmed by Chris: what Chris checked personally,
and whether an astronomer read the paper before submission. So far the draft
contains only "No astronomer examined the analysis before submission." on
this, and no sentence on Chris's own checking. The question has been put to
Chris.

The draft is under `paper/umbau/arxiv_entwurf/`, together with a trial
version of the whole paper in the new format (30 pages). I have asked the
internal reviewer to read it as well, above all the sentences on the
reviewer's own work.

## 5. Open

- The cross-reading of the build of 11:59 CET by the reviewer. After it
  comes a single new build with Appendix F, the pointer in the
  acknowledgements, and the package for arXiv.
- Chris: the question on Appendix F, reading the whole paper, the endorsement
  for arXiv.
- Once the route is settled, the public archive should also show the version
  in the new format as its main PDF. The present `main.pdf` still carries
  "© ESO" and "A&A proofs" from the class of A&A.
