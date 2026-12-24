# Results

Tables and logs written by the programs in [`../code/`](../code/README.md). Logs and column names are in German; `source_id` is the Gaia DR4 identifier. Every number in the paper is read from these files.

## Start here

| File | Contents |
| --- | --- |
| [`einzelansicht/`](einzelansicht/) | One sheet per candidate ([all 13 as PDF](einzelansicht/alle_13_kandidaten.pdf)); `dr3_vergleich` compares them with the older Gaia release |
| `kandidaten_verdunkelungen.csv` | All stars that satisfy the dimming rule, with the outcome of each filter |
| `kandidaten_aufhellungen.csv`, `kandidaten_trends.csv` | The same for brightenings and slow trends |
| `zusatz_lauf.log`, `zusatz2_lauf.log` | Logs of the main runs of 19 December 2026 |

## All files by topic

| Files | Contents |
| --- | --- |
| `zusatz_sterne.csv`, `zusatz_ereignisse.csv`, `zusatz_trends.csv` | Main searches: one row per star, per event, per trend |
| `zusatz2_*.csv` | Additional checks: neighbour control, ensemble test, precision |
| `sterne_filter.csv` | Filter outcome for every star of the sample (denominator of the fractions) |
| `besuchszahlen.csv`, `reinigung_statistik.csv`, `roh_*` | Visits per star, effect of the cleaning rule, search without cleaning |
| `trefferquote_*` | Recovery rates of inserted dimmings (`dunkel`), brightenings (`hell`) and trends (`trend`); the `.npz` files hold the outcome per star |
| `kandidaten_*`, `gaia_eintraege/`, `neowise/` | Checks of single candidates: single measurements, neighbours, catalogue entries, infrared |
| `tess_*` | TESS light curves of the candidates: sectors, periods, blending; the eclipsing binary V1177 Cen |
| `begleiter_kandidat13.*`, `kandidat13_farben.*`, `neowise_begleiter13.*`, `kandidat13_w2_kalibrierung*`, `kandidat13_w2_vergleichssterne*`, `kandidat13_w2_blenden*` | Candidate 13 (HD 78964) and its companion, with the check of the NEOWISE calibration and the comparison with eight nearby stars, also by image quality and with aperture photometry |
| `katalogabgleich*` | Cross-match with SIMBAD and VizieR: one row per candidate (`_kandidaten`), wide companions (`_begleiter`), HARPS radial velocities (`_harps`), the eleven excluded stars (`_elf`), all quantities (`_zahlen`) and the log |
| `rvs_in_ereignissen*`, `weite_paare_stichprobe*`, `kandidat6_astrometrie*` | Exposures of Gaia's spectrograph during the events, frequency of wide companions in the sample, astrometry of candidate 6 |
| `rvs_spektren_*`, `rvs_abruf_vergleich*` | Gaia spectra taken during the events (Sect. 4.3 of the paper): calcium line cores per candidate, controls with other lines and neighbouring stars, course with time, comparison of two retrievals |
| `nachbarn_nicht_pruefbare*`, `kandidaten_nachbarn_gegenprobe_besuche.*` | Neighbour control for five candidates with stars outside the sample: plan (in German, `_plan.md`), result per candidate, per comparison star (`_sterne`), all quantities (`_zahlen`) and log; the check on the other eight |
| `aktivitaet*`, `zusammenhaenge.log` | Relation to stellar activity and other properties |
| `zeit*`, `nachbar_*`, `doppelte_durchgaenge.log` | Traces of the instrument in the data |
| `sammel_nachtrag.*`, `lauf_*` | Follow-up analyses of the ensemble test |
| [`gutachten/`](gutachten/) | Robustness checks prompted by the internal review: other thresholds, chance level, comparison with DR3, the stars excluded as too variable; also the scatter of a star with and without its event (`streuung_nach_einsetzen.*`, `streuung_ohne_episode.*`), the precision of the comparison with ASAS-SN (`kandidaten_asassn_genauigkeit.*`) and the numbers dropped or changed since the first draft (`gestrichene_zahlen.csv`, `geaenderte_zahlen.csv`) |
| [`fremdgutachten/`](fremdgutachten/) | Checks prompted by a review of the draft by another AI system |
| [`unruhige/`](unruhige/) | Vetting of the eleven deep dimmings among the stars excluded as too variable: quantities per star (`pruefung.csv`), moving groups (`gruppen.log`), VSX and ROSAT matches, wide companions (`weite_begleiter.csv`, `weite_begleiter_besuche.csv`), what the deep visits are (`einordnung*.csv`, `einordnung.log`; for one star with its rotational phase, `rotationsphase*`, and its single passes, `durchgaenge*`), one sheet per star (`alle_elf.pdf`) |
