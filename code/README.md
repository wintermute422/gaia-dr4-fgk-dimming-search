# Programs

All programs are written in Python (tested with 3.13) and meant to be run from this folder, for example `python stichprobe.py`. Comments and output are in German; every file starts with a description of what it does and whether it belongs to the plans fixed in advance or was written afterwards (`NACHTRAEGLICH`, *post hoc*).

## Order of a full run

1. `stichprobe.py` selects the sample.
2. `lade_messreihen.py` downloads the light curves from the Gaia archive into `../daten/messreihen/` (about 1 GB; the archive hands them out in 2,041 batches, which took more than a week). It needs a free Gaia archive account in the environment variables `GAIA_USER` and `GAIA_PASS`. No login data are stored in this repository. On Windows, `einrichten.bat` sets up the same download as a background task.
3. `zusatz_lauf.py` and `zusatz2_lauf.py` run all searches with the fixed rules.
4. `kandidaten_pruefung.py` applies the filters, `einzelansicht.py` draws one sheet per remaining candidate.
5. `messreihen_speicher.py` packs all light curves into one table for the repeated runs; `trefferquote.py` then measures the recovery rates with inserted signals.
6. `lade_doppelsterne.py`, `paper_daten.py` and `sterne_filter.py` prepare the denominator and the data for the paper. The paper itself is built in [`../paper/`](../paper/README.md).

The result tables of all steps are already in [`../ergebnisse/`](../ergebnisse/README.md), so single steps can be checked without repeating the download.

## Fixed in advance

These programs implement the plans in [`../laborbuch/en/`](../laborbuch/en/README.md) and have been unchanged since the last plan was fixed on 17 December 2026, as the commit history shows.

| Program | Purpose |
| --- | --- |
| `stichprobe.py` | Sample selection |
| `suche.py` | The dimming rule |
| `reinigung.py` | Rule for discarding single measurements |
| `zusatzsuche.py` | Brightenings, colour, slow trends |
| `nachbarn.py`, `sammeltest.py`, `infrarot.py`, `genauigkeit.py`, `pruefpaket.py` | Neighbour control, ensemble test, infrared excess, precision, checks for a single candidate |
| `zusatz_lauf.py`, `zusatz2_lauf.py` | Apply all of the above to all stars |

## Tests with artificial signals

| Program | Purpose |
| --- | --- |
| `test_kuenstlich.py` | Search on invented light curves (runs without any download, about half a minute) |
| `test_echt.py`, `test_zusatz.py` | Signals inserted into real light curves |
| `test_sammel.py`, `test_zusatz2.py` | Ensemble test, neighbour control, infrared classification |
| `trefferquote.py` | Recovery rates of the whole chain on the full sample |

## Data access

| Program | Purpose |
| --- | --- |
| `gaia_zugriff.py` | Queries to the Gaia archives |
| `lade_messreihen.py` | Light curves of the sample |
| `lade_zusatzdaten.py`, `lade_doppelsterne.py`, `lade_aktivitaet.py`, `lade_tic.py` | Proper motions, AllWISE, neighbours; binaries; activity index; TESS Input Catalog |
| `messreihen_speicher.py` | All light curves in one table |
| `einrichten`, `laden`, `status`, `neustart`, `stoppen` (`.ps1`, `.bat`) | The same download as a background task on Windows |

## Candidates and filters

| Program | Purpose |
| --- | --- |
| `kandidaten_pruefung.py`, `sterne_filter.py` | Filter steps for the candidates and for every star |
| `einzelansicht.py` | One sheet per candidate |
| `kandidaten_durchgaenge.py`, `ereignisbesuche.py`, `kandidaten_hinweise.py` | The single measurements behind each event |
| `neowise_kandidaten.py`, `tess_*.py` | Infrared and TESS light curves of the candidates |
| `begleiter_kandidat13.py`, `kandidat13_farben.py`, `neowise_begleiter13.py`, `kandidat13_w2_kalibrierung.py`, `kandidat13_w2_vergleichssterne.py` | Candidate 13 (HD 78964) and its companion star; the last one compares it at 4.6 µm with eight nearby stars instead (`--abruf` fetches the exposures from IRSA again, about ten minutes) |
| `katalogabgleich.py` | Cross-match of the candidates and the eleven excluded stars with SIMBAD and with catalogues at VizieR: names, known variables and binaries, wide companions, published radial velocities, activity and lithium (`--abruf` queries the services again; without it the program needs the stored answers, which are not in the archive) |
| `rvs_in_ereignissen.py`, `weite_paare_stichprobe.py`, `kandidat6_astrometrie.py` | Post hoc: which candidates Gaia's own spectrograph observed during the events, how common wide companions are in the sample, and what astrometric catalogues say about candidate 6 (query the Gaia archive and VizieR, no login needed) |
| `rvs_spektren_ereignisse.py`, `rvs_spektren_nachbarn.py`, `rvs_spektren_zeitgang.py`, `rvs_abruf_holen.sh`, `rvs_abruf_vergleich.py`, `rvs_abruf_nachbarn_holen.sh`, `rvs_abruf_nachbarn_vergleich.py` | Post hoc: Gaia spectra of the candidates during and outside their events, other stars recorded in the same transits, the course with time, and a repeated retrieval compared with the first (need the epoch spectra, which are not in the archive) |
| `nachbarn_nicht_pruefbare.py` | Post hoc: neighbour control for the five candidates without a comparison star in the sample, with stars outside the sample (`--abruf` retrieves their light curves, which are not in the archive) |
| `kandidat13_w2_blenden.py` | Candidate 13 at 4.6 µm by image quality, quality of the profile fit and aperture photometry, with shifted dividing lines and random selections of exposures as a control (about four minutes; `--abruf` first fetches the exposures again, about eight more) |

## Analyses made after the results were known

| Program | Purpose |
| --- | --- |
| `aktivitaet.py`, `flecken_pruefung.py`, `zusammenhaenge.py` | Relation to stellar activity, rotation and colour |
| `zeit_*.py`, `nachbar_zeit.py`, `nachbar_abstand.py`, `doppelte_durchgaenge.py` | Traces of the instrument in the data |
| `sammel_nachtrag.py`, `lauf_raender.py`, `lauf_trend.py` | Ensemble test over time, at the edges of the time series, and with a trend removed |
| `roh_suche.py`, `flag_statistik.py`, `tabbys_stern.py` | Search without cleaning, statistics of the quality flags, Tabby's Star |
| `paper_daten.py`, `paper_nachtrag.py` | Counts for the paper |
| `gutachten_*.py` | Robustness checks prompted by the internal review of the first draft (labels G-001 to G-049 in the comments refer to its findings); `gutachten_gestrichene_zahlen.py` lists the numbers dropped or changed since the first draft, `gutachten_streuung_nach_einsetzen.py` and `gutachten_streuung_ohne_episode.py` test how an event changes the scatter of its own star |
| `unruhige_abruf.py`, `unruhige_pruefung.py`, `unruhige_gruppen.py`, `unruhige_weite_begleiter.py`, `unruhige_einordnung.py`, `unruhige_rotationsphase.py`, `unruhige_durchgaenge_3224.py` | Vetting of the eleven deep dimmings among the stars excluded as too variable: retrieval of ASAS-SN, TESS, NEOWISE and DR3 data, the quantities per star, and the comparison of space motions with young moving groups, and the search for wide companions measured in the same passes, and what the deep visits are (months-long dimming, rotational minimum or undecided), with the rotational phase of one disputed star |
| `fremdgutachten_pruefungen.py` | Checks prompted by a review of the draft by another AI system: rounding of the limits, activity against control stars of equal scatter, recovery by number of visits, trends, colours |
| `kandidaten_asassn_genauigkeit.py` | How precisely a Gaia visit of a candidate can be compared with ASAS-SN |
| `readme_grafiken.py` | The figures of the main page |
