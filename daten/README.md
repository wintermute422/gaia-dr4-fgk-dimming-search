# Data

Catalogue tables for the 40,805 stars of the sample. `source_id` is the Gaia DR4 identifier and joins all tables unless noted.

**Not included** because of their size, and available from the original archives: the Gaia light curves (`messreihen/`, about 1 GB, see [`../code/README.md`](../code/README.md)) and the TESS light curves of the candidates (`tess/`, `code/tess_kandidaten.py`).

| File | Contents | Source |
| --- | --- | --- |
| `stichprobe_dr4.csv` | **The sample**: position, parallax, magnitude, colour | Gaia DR4 |
| `stichprobe.csv` | Earlier version of the sample from Gaia DR3, used for tests before DR4 | Gaia DR3 |
| `stichprobe_dr4_bewegung.csv` | Proper motions and radial velocities | Gaia DR4 |
| `dr4_eigenschaften.csv` | Further properties: variability class, astrometric quality, stellar parameters | Gaia DR4 |
| `doppelsterne_dr4.csv` | Entries in the DR4 tables of binaries and eclipsing variables | Gaia DR4 |
| `rotation_dr4.csv` | Rotation periods from rotational modulation | Gaia DR4 |
| `aktivitaet_dr4.csv` | Chromospheric activity index | Gaia DR4 |
| `scheinsignale_dr4.csv` | Indicators of spurious photometric signals | Gaia DR4 |
| `dr3_kennzeichen.csv` | What was known in DR3: variability flags and classes | Gaia DR3 |
| `nachbarn_gaia.csv`, `nachbarn_dr4.csv` | Close neighbours of the sample stars (DR3), and of the stars that passed all filters (DR4) | Gaia DR3, DR4 |
| `infrarot_allwise.csv` | Infrared magnitudes | AllWISE |
| `vsx_abgleich.csv` | Match of the candidates with the variable star index | AAVSO VSX |
| `asassn/` | Ground-based photometry of nine stars; mostly saturated | ASAS-SN |
| `unruhige/` | Data for the eleven deep dimmings among the stars excluded as too variable. In the archive: Gaia DR4 catalogue entries, neighbours, Gaia DR3 sources within 60 arcseconds (`weite_begleiter_dr3.csv`) and the parameters of young moving groups (`banyan_gruppen.csv`, from Gagné et al. 2018). Not in the archive: the retrieved light curves | Gaia DR4, Gaia DR3 (via VizieR), ASAS-SN, MAST, IRSA, arXiv:1801.09051 |
| `katalogabgleich/` | Not in the archive: stored answers of SIMBAD, VizieR and the Gaia archive (extracts of catalogues of third parties), read by `code/katalogabgleich.py`, `rvs_in_ereignissen.py`, `weite_paare_stichprobe.py` and `kandidat6_astrometrie.py` | SIMBAD, VizieR, Gaia DR4 |
| `tesscut_abfrage/`, `tic_fassung/` | Saved query results for the candidates | MAST |
| `stapel_liste.csv` | Which star was downloaded in which batch | this project |
| `tabbys_stern_dr4.csv` | Gaia light curve of Tabby's Star | Gaia DR4 |

The data remain subject to the terms of their providers; see the acknowledgements in the [paper](../paper/main_arxiv.pdf).
