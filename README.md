<p align="center">
  <img src="abbildungen/sky_map.png" alt="All-sky map of the 40,805 Sun-like stars within 100 parsecs that make up the sample" width="100%">
</p>

# How often do nearby Sun-like stars dim?

**A search of Gaia DR4 light curves of 40,805 stars within 100 parsecs, with detection rules written down before looking.**

[Read the paper draft (PDF)](paper/main_arxiv.pdf) · [Results](#what-came-out) · [Lab notebook](laborbuch/en/README.md) · [Reproduce it](#reproduce-it) · [Deutsche Übersicht](LIESMICH.md)

> **Status, 24 December 2026: working draft, not submitted, not peer reviewed.**
> The searches are complete. The paper has been revised after an internal review and a review by another AI system; the numbers below are those of the revised draft. Interpretation and wording can still change.

Stars like the Sun are supposed to be boring: their brightness barely changes by a fraction of a percent. Yet a few have been caught dimming for weeks or months without an obvious reason. The best known is Tabby's Star, which lost up to a fifth of its light in irregular dips. How common such behaviour is among the Sun's neighbours, and at depths of only a few percent, was not known. This project takes a sample limited by distance, colour and brightness, applies the same fixed rule to every star, and counts.

## What came out

| Step | Stars left |
| --- | ---: |
| Sample: F, G and K main-sequence stars within 100 parsecs | 40,805 |
| Enough visits (at least 30) and scatter of at most 2 percent | 34,124 |
| Dimming rule satisfied | 31 |
| No other star within 5 arcseconds | 18 |
| Not a listed binary or variable of another kind | 14 |
| No infrared excess | 14 |
| No eclipses in TESS data: **candidates** | **13** |

- **Thirteen stars dimmed by 2.5 to 7 percent in at least two visits in a row.** How long each event lasted is only loosely known. That is 0.061 percent of the 21,187 stars in which a candidate could have been found. It is *not* a robust occurrence rate: with other reasonable thresholds the count runs from 1 to 27, shuffling the visits of each star in time still gives about 2.6, and at most four of the thirteen survive all three alternative ways of processing the data.
- **All thirteen are active, variable stars.** They are no more active than other stars with the same scatter, but among the 10,593 stars with below-median scatter none satisfies the rule.
- **Spectra support starspots, for the group.** Gaia's own spectrograph took usable spectra of eight candidates during their events. [Taken together](laborbuch/en/2026-12-23_spektren_aus_den_ereignissen.md), they show enhanced emission in the cores of three calcium lines, a sign of magnetic activity that a passing body or dust cloud would not produce. For no single candidate is this secure, the other five have no usable spectrum, and the analysis was made after the results were known. A further cause is not excluded.
- **The deepest event is the best supported.** HD 78964 faded by 7 percent while its companion star, 11 arcseconds away and measured in the same passes, did not. Independent infrared data (NEOWISE) probably show a deficit in the same years, consistent with cool spots, but this is [not secure](laborbuch/en/2026-12-23_sechste_nachpruefung_blenden_und_bildguete.md): relative to other stars nearby it is 1.1 to 1.8 percent, 1.6 to 4.4 standard errors from zero, depending on the exposures used. An opaque body in front of the star is unlikely, but not excluded.
- **Deep, months-long dimmings are rare in stars of low variability.** Dimmings of 10 to 40 percent lasting 100 to 300 days occurred in fewer than 0.019 percent of the 21,187 stars. They do occur in more variable stars, which the search excludes: eleven of 260 such stars fell more than 10 percent below their normal brightness in Gaia's G band. [Checked one by one](laborbuch/en/2026-12-22_dritte_nachpruefung_rotationsphase.md), four were fainter for months, five only at the low points of their rotation, and two are undecided. Nothing found so far calls for an explanation other than starspots.
- **No brightening was found** once close pairs are removed.
- **Early events need independent confirmation.** Of the five candidates whose events fall early in the mission, only HD 78964 has support from another telescope, and that support is likely rather than secure. Some of the five may be instrumental; for HD 78964 and one other the Gaia spectra speak against this. For all thirteen events, stars [measured in the same passes](laborbuch/en/2026-12-24_nachbarn_ausserhalb_der_stichprobe.md) rule out a disturbance that dimmed every star alike by half the depth or more. They cannot rule out an error specific to one star.

<p align="center">
  <img src="paper/abb/fig_candidates.png" alt="Gaia light curves of the 13 candidates from 2014 to 2020 in three colour bands, with the detected dimming marked in each" width="100%">
</p>
<p align="center"><em>The 13 candidates, ordered by depth. Grey bands mark the detected events, the dashed line is the detection threshold of each star.</em></p>

## How the search works

A star is flagged when at least two visits in a row are more than 2 percent below its normal brightness *and* more than five times its own usual scatter, confirmed in all three colour bands. One low measurement alone never counts.

<p align="center">
  <img src="abbildungen/search_rule.png" alt="Illustration with invented data: a single low measurement is ignored, several low visits in a row count as a dimming event" width="85%">
</p>

**What it can and cannot see.** Gaia returns to the same star only about once a month. The search is therefore built for events lasting months. To measure this, artificial dimmings were inserted into the real light curves and searched for again:

<p align="center">
  <img src="abbildungen/recovery_rates.png" alt="Table of recovery rates: most dimmings of 100 to 300 days are found, dimmings of 10 days or of 1000 days almost never" width="68%">
</p>

Tabby's Star itself would not have been flagged: its dips lasted days, and the deepest Gaia visit is only 1.65 percent below normal ([light curve](abbildungen/tabbys_star_dr4.png)).

## What was fixed in advance, and what was not

| Date (2026) | Document | Fixes |
| --- | --- | --- |
| 26 November | [Analysis plan](laborbuch/en/analyseplan.md) | Question, sample, dimming rule, order of the filters. Six days before Gaia DR4 was released. |
| 9 December | [Additional searches](laborbuch/en/zusatzplan.md) | Brightenings, colour, slow trends |
| 11 December | [Rule for single measurements](laborbuch/en/regel_einzelmessungen.md) | Which measurements count |
| 17 December | [Additional checks](laborbuch/en/zusatzplan2.md) | Neighbour control, ensemble test, infrared comparison |
| 19 December | [Main runs](laborbuch/en/2026-12-19_eigentliche_laeufe.md) | First look at individual stars of the sample |

The one adjustment the plan allowed was used on 7 December: the depth threshold went from 5 to 2 percent after a test on 360 light curves. With the original threshold only one candidate would remain. The plans were not registered with a third party, and version control began on 10 December.

Not everything could be fixed in advance. The most consequential later choice is what counts as a "known variable" star: leaving out stars already flagged as variable in the previous Gaia release gives seven candidates instead of thirteen. Leaving out three candidates with [known wide companions](laborbuch/en/2026-12-23_katalogabgleich_simbad_vizier.md) would give ten; such companions are common, about one star in eight of the 21,187 has one. Everything decided after the results were known is marked *post hoc* in the paper and listed in its Appendix A.

## What is in this repository

| Folder | Contents |
| --- | --- |
| [`paper/`](paper/) | The manuscript ([PDF](paper/main_arxiv.pdf)) and the programs that generate its tables, its figures and most of its numbers |
| [`laborbuch/`](laborbuch/) | Lab notebook and the plans. German originals, English translations in [`laborbuch/en/`](laborbuch/en/README.md) |
| [`code/`](code/) | All programs, [grouped by purpose](code/README.md) |
| [`daten/`](daten/) | Sample list and catalogue tables, [described file by file](daten/README.md) |
| [`ergebnisse/`](ergebnisse/) | Result tables and logs of all runs, [with a guide](ergebnisse/README.md) |
| [`literatur/`](literatur/) | Literature review with one assessment sheet per paper (in German) |
| [`abbildungen/`](abbildungen/) | The figures on this page |

The working language is German, so file names, program comments and logs are too. The English pages cover everything needed to follow the work. The lab notebook is a contemporaneous record: earlier entries contain statements that later entries or the paper correct. The paper counts.

## Reproduce it

```bash
git clone https://github.com/wintermute422/gaia-dr4-fgk-dimming-search.git
cd gaia-dr4-fgk-dimming-search
pip install -r requirements.txt
cd code
python test_kuenstlich.py     # test of the search on invented light curves, no download needed
```

The light curves (about 1 GB) are not stored here. [`code/README.md`](code/README.md) explains how to retrieve them from the Gaia archive and in which order the programs run; [`paper/README.md`](paper/README.md) explains how the paper is built.

## Who is doing this

This is an independent research project by **Christian O. Menz** ([ORCID 0009-0007-0909-6685](https://orcid.org/0009-0007-0909-6685)), a computer scientist by training (Diplom, TU Darmstadt and UNSW Sydney) who leads digitalisation, data science and AI in industry.

The plans, programs, literature survey, data analysis and paper drafts were produced with the AI system Claude (Anthropic) under his direction. He defined the question, approved the plans, made the decisions recorded in the lab notebook and is responsible for the content.

Corrections and questions are welcome as [issues](https://github.com/wintermute422/gaia-dr4-fgk-dimming-search/issues).

## Citing, reuse and acknowledgements

To cite this work, use [`CITATION.cff`](CITATION.cff) ("Cite this repository" in the sidebar).

| What | Licence |
| --- | --- |
| Programs (`.py`, `.ps1`, `.bat`, `.sh`) | [MIT](LICENSE) |
| Texts, figures and the project's own result tables, including the paper draft and the lab notebook | [CC BY 4.0](LICENSE-CC-BY-4.0.txt), credit: Christian O. Menz |
| Style file `openjournal.cls` (in `paper/vorlage_ojap/` and `paper/arxiv/`), by the Open Journal of Astrophysics | LaTeX Project Public License |
| Data from Gaia, WISE, TESS, ASAS-SN, VSX and other sources (mainly in [`daten/`](daten/README.md)) | Terms of the respective provider |

This work has made use of data from the European Space Agency (ESA) mission [Gaia](https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium ([DPAC](https://www.cosmos.esa.int/web/gaia/dpac/consortium)). It also uses data from TESS, WISE/NEOWISE, ASAS-SN, Hipparcos and the AAVSO International Variable Star Index; full acknowledgements are in the [paper](paper/main_arxiv.pdf). Tabby's Star (KIC 8462852) was first described by Boyajian et al. 2016, ["Where's the flux?"](https://arxiv.org/abs/1509.03622).
