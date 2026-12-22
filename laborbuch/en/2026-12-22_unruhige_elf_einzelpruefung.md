# 22 December 2026: The eleven deep dimmings among the stars excluded as too variable, vetted one by one

On 22 December Chris asked whether the paper should not be called "as you can
see, you see nothing", and requested an honest check of the one remaining
chance of a find: the eleven stars that the search never covered because they
are "too variable" (scatter above 2%) and that dimmed by more than 10% in all
three bands (review finding G-048; paper, Sect. 4.7 and Table E.3). This entry
records what was checked and what came out.

**Everything here is post hoc.** No plan covers this vetting. I chose the
quantities, thresholds and comparisons with the light curves in view. Nothing
changes in the pre-specified rules, the 13 candidates, or the denominator.
Nothing was bought.

## Result in one sentence

None of the eleven is unexplained: all are rapidly rotating, magnetically very
active stars whose brightness changes with their spot coverage over months to
years; at least four are young stars by their kinematics (Columba and AB
Doradus groups), one is an eclipsing binary, two more are probably close
binaries.

This is not a "find" in the sense of Boyajian's star. What remains is a clean
classification: the deepest dimmings of the whole sample have a known cause,
and this can be shown with two independent instruments.

## What was checked

| Check | Data | Result |
|---|---|---|
| Is the dimming an artefact of the Gaia reduction? | Gaia's own transit selection (EPOCH_FLAGS_VARI); epoch photometry of the older release DR3 | No. For nine stars Gaia itself used every entry of the deep visits, otherwise at least 67%. For the seven stars with DR3 photometry the two releases agree transit by transit (correlation 0.98 to 1.00). |
| Does another optical instrument see the same? | ASAS-SN, V band, 2014 to 2018 (nine stars) | Yes, as far as its precision goes: median correlation with Gaia G 0.72. ASAS-SN ends in 2018, before the deepest point of the late dimmings. |
| What colour does the variation have? | Gaia BP against RP over all visits | 1.26 to 1.48 (median 1.35). Spots: 1.2 to 1.5. Interstellar-like dust: 1.66. Opaque body: 1. |
| What does the infrared see? | NEOWISE, 4.6 µm, twice a year, 2014 to 2024 | In eight of eleven the infrared follows the dimming with 0.16 to 0.39 of its depth (median 0.31). Spots predict 0.31 to 0.39, dust 0.03, an opaque body 1. In three stars the slope is not significant (one is blended with its companion, two vary faster than NEOWISE samples). |
| How fast do the stars rotate? | TESS, 2 to 6 sectors per star | Periods of 0.42 to 6.6 days. Gaia's period of 31 days for 5570338906629079936 is wrong (TESS 4.2, VSX 4.1 days). |
| Are they X-ray sources? | ROSAT, 2RXS catalogue | Ten of eleven, 6 to 26 arcsec from the star. log(L_X/L_bol) from −3.6 to −2.9: the range where the X-ray luminosity of young or rapidly rotating stars saturates (−3). |
| Are they known variables? | VSX | Eight have an entry within 18 arcsec: ROT, RS, TTS/ROT, E/RS, one just "VAR". A ninth entry lies 34 arcsec from its star. |
| Binaries? | Radial-velocity scatter in Gaia DR4; neighbours within 15 arcsec | Three stars scatter by 30 to 46 km/s. One has a companion at 8.6 arcsec with the same distance and motion. |
| Young stars? | Space motion against the groups of Gagné et al. (2018) | Four of the six stars with a stable radial velocity lie, in position (4 dispersions) and velocity (3 km/s), at Columba (three) or AB Doradus (one). In the paper's denominator, 141 of 21,098 stars do (0.67%); among all 212 "too variable" stars with a radial velocity, 59 (28%). |

## The eleven stars one by one

| Gaia DR4 | TESS period (d) | BP/RP | W2 against G | log L_X/L_bol | VSX | Assessment |
|---|---|---|---|---|---|---|
| 5570338906629079936 | 4.16 | 1.34 | 0.34 ± 0.05 | −3.5 | TTS/ROT | Spot cycle of a young star: steady fading 2016 to 2020, followed in the infrared, recovered by 2024. Kinematics of Columba. VSX: TTS/ROT, K0V. |
| 3183414542727824896 | 2.92 | 1.33 | 0.39 ± 0.03 | −3.6 | – | Like the first: fading by 20% from 2016 to 2019, followed in the infrared, then recovery. Velocity of AB Doradus, position marginal (4.0 dispersions). |
| 3402663135604113920 | 0.42 | 1.37 | 0.16 ± 0.02 | −3.1 | ROT | Very fast rotator (0.42 d, line broadening 99 km/s), radial velocity scatters by 46 km/s (close binary or measurement error at such broad lines). The two deep visits are the faint end of a brightening by 30% over five years. |
| 2580008196400260224 | 6.57 | 1.48 | 0.38 ± 0.09 | −3.5 | RS | Active K star (Gaia DR3: RS CVn type), slow fading, two deep visits at the end of the series; stayed about 3% fainter in the infrared until 2024. |
| 65119748682966912 | 6.11 | 1.43 | 0.04 ± 0.09 | – | ROT | Spotted star with 6.1 d rotation and 5 to 7% amplitude in TESS; the deep visits are fast changes, not a long event (hence no NEOWISE signal). Kinematics of AB Doradus. The only one without a ROSAT source. |
| 4896343707641120384 | 1.37 | 1.31 | 0.36 ± 0.05 | −3.4 | VAR | HD 27679, G star, 1.4 d rotation. Steady fading since 2016, continued in the infrared until 2022, then reversal: a cycle of more than ten years. Kinematics of Columba. |
| 3224016964521247616 | 3.21 | 1.38 | 0.20 ± 0.06 | −2.9 | ROT (34″ away) | Active K star, 3.2 d. Deep visits in 2015, then recovery over two years. Kinematics of Columba. |
| 1972437209282328448 | 0.63 | 1.39 | 0.33 ± 0.16 | −2.9 | ROT | Very fast rotator (0.63 d) in a multiple system (companion at 8.6 arcsec with the same motion, RUWE 3.1). Dimming 2016 to 2018, then recovery. NEOWISE, TESS and ASAS-SN see both stars together. |
| 864798399559046144 | 3.22 | 1.35 | 0.29 ± 0.05 | −3.5 | – | Spectroscopic binary (radial velocity scatters by 38 km/s), 3.2 d rotation: RS CVn-like. Step down in 2018, followed in the infrared. |
| 260856423570080384 | 0.47 | 1.26 | 0.25 ± 0.07 | −2.9 | ROT | Very fast rotator (0.47 d). Variation over years by 19%, followed in the infrared. |
| 1246567017319487104 | 1.83 | 1.34 | −0.02 ± 0.11 | −3.0 | E/RS | HIP 68549, in VSX an eclipsing RS CVn system of 3.665 d. TESS shows 12 to 18% amplitude per orbit: the deep visits are phases of this light curve, not an event. Should have been removed in step 2 as an eclipsing binary, but is not in Gaia's list. |

Sheets with all light curves: `ergebnisse/unruhige/alle_elf.pdf` (per star Gaia,
ASAS-SN and NEOWISE on top, TESS below; labels in German).

## What this means for the paper

1. Sect. 4.7 so far described the eleven stars without vetting and left open
   whether spots, young stars with dust, or unrecognised pairs are behind them.
   This is now decided as far as the data go: spots on very active stars. The
   infrared rules out dust and opaque bodies for eight stars.
2. New for the group as a whole: the 783 excluded stars are to a large part
   young stars (28% with the kinematics of a young group against 0.67% in the
   denominator).
3. A weakness of vetting step 2 becomes visible: HIP 68549 is an eclipsing
   binary that Gaia does not list as one. Step 2 removes only what Gaia knows.
4. The text blocks, numbers, the figure and the references are in
   `paper/umbau/unruhige/`. They are merged in the writing thread, because the
   same files are being changed there right now.

## What could not be checked

- **Literature per star.** SIMBAD and VizieR have been offline since a security
  incident at the Strasbourg data centre; the mirrors at Harvard and in South
  Africa did not respond on 22 December. I therefore do not know whether
  individual stars have been published as members of young groups or with
  lithium measurements. The full-text search of NASA ADS requires a human
  check and was not used.
- **Group membership.** The comparison of space motions is an indication, not a
  membership probability (the BANYAN Σ tool exists for that and was not run
  here), and without spectra (lithium) there is no proof of age.
- **The optical light curves after 2020.** ASAS-SN ends in 2018 in the database
  used. For the time after that there is only NEOWISE here.
- **Flares.** The count from TESS is too crude (it depends on the cadence and
  counts steep flanks of fast rotators) and is not used.

## Files

| File | Content |
|---|---|
| `code/unruhige_abruf.py` | retrieves ASAS-SN, TESS, NEOWISE, DR3 photometry, Gaia's transit selection, neighbours |
| `code/unruhige_pruefung.py` | computes all quantities per star and draws the sheets |
| `code/unruhige_gruppen.py` | compares the space motions with the denominator and with all "too variable" stars |
| `ergebnisse/unruhige/pruefung.csv`, `pruefung.log` | one row per star, all quantities |
| `ergebnisse/unruhige/gruppen.log` | numbers on the moving groups |
| `ergebnisse/unruhige/kataloge_roentgen_vsx.csv`, `kataloge_abfrage_2026-12-22.md` | VSX and ROSAT per star, with a record of the queries |
| `ergebnisse/unruhige/tess_sektoren.csv` | period and amplitude per TESS sector |
| `ergebnisse/unruhige/blatt_*.png`, `alle_elf.pdf` | sheets |
| `daten/unruhige/` | retrieved third-party light curves (not in the archive); `banyan_gruppen.csv` from the group table of Gagné et al. (2018) |

## Addendum of 22 December 2026, 16:25 CET

I am writing this addendum from the thread that writes the paper. When I built the
results into the paper I re-checked the building blocks and corrected or extended some
statements of this entry. The details are in
[`2026-12-22_nachpruefung_und_einbau_der_elf.md`](2026-12-22_nachpruefung_und_einbau_der_elf.md),
Sections 3 to 5; where the two entries disagree, that one applies. Everything is
post hoc.

- **Companions.** The search for neighbours here reached 15 arcseconds. Within 60
  arcseconds, three of the eleven stars have a companion at the same distance and with
  the same motion: 1972437209282328448 (8.6 arcseconds, already named above),
  1246567017319487104 (20.8 arcseconds) and 3224016964521247616 (33.8 arcseconds).
  Two of the companions are themselves stars of the sample; in the five deep visits of
  their neighbour they do not dim with it.
- **Attribution for 3224016964521247616.** The VSX entry at 34 arcseconds (ROT,
  3.15 days) belongs to the companion 3224017823514705920, not to the star. TESS does
  not separate the two (the sectors give 0.57 to 11.5 days); for the star itself Gaia
  gives 2.88 days. The ROSAT source lies nearer the companion (14 against 22
  arcseconds).
- **Attribution for 1972437209282328448.** The period of 0.63 days belongs to the
  unresolved pair, and the ROSAT source lies nearer the companion (3 against 10
  arcseconds). The paper therefore says "ten rotate rapidly" and not "all eleven".
- **Moving groups.** Four of six is not significant against the excluded stars
  themselves (59 of 212, 28%; probability 0.05). The statement that the excluded stars
  are predominantly young is therefore not supported, and the paper does not make it.
- **Infrared colours.** K − W3 of the ten stars that WISE resolves lies at the 74th to
  97th percentile of comparable stars: a small but consistent difference whose cause
  remains open.

This does not change the result of this entry: none of the eleven stars needs an
explanation other than spots.

## Addendum of 22 December 2026, 19:14 CET

I am writing this addendum, too, from the thread that writes the paper. The second
re-check by the reviewer has superseded the result of this entry ("no unexplained case,
all eleven are very active spotted stars") in several points. The entry
`2026-12-22_zweite_nachpruefung_einordnung_der_elf.md` is authoritative:

- The eleven cases are not one kind of event. Four stars were fainter for months, five
  reach 10% only at the minima of their rotation, and one is open.
- The deep visits of 3224016964521247616 are not confirmed by ASAS-SN and NEOWISE and
  are probably a measurement error of the early Gaia photometry. For the other ten,
  starspots remain the explanation.
- For 3402663135604113920 the infrared slope of 0.16 ± 0.02 is half of what is expected
  of spots; the infrared neither confirms nor refutes spots there.
- HIP 68549 shows no eclipses in TESS (below 1%); "eclipsing" is only what VSX lists.
- "Ten X-ray sources" was too firm: six lie within 10 arcseconds, two more at 16 and 26,
  and for two pairs the source is nearer the companion. Nine of the ten are very active
  by chromospheric index or X-ray source.

## Addendum of 22 December 2026, 21:51 CET

The addendum of 19:14 calls one of the eleven stars (3224016964521247616)
"not confirmed" and its deep visits probably a measurement error of the early
Gaia photometry. This is withdrawn: the comparison with ASAS-SN and NEOWISE
had not allowed for the rotational phase of the star. The star now counts as
open; the count is four stars fainter for months, five rotational minima and
two open cases. Very active by chromospheric index or X-ray source are ten of
the eleven. The entry `2026-12-22_dritte_nachpruefung_rotationsphase.md`
takes precedence.

## Addendum of 22 December 2026, 23:10 CET

I write this addendum, too, from the thread that writes the paper. The eleven
stars lie more than 10% below their baseline in G, not "in all three bands":
the selection criterion required in BP and RP only at least 0.30 of the depth
in G. In the median they are 10 to 16% deep in G, 10 to 18% in BP and 9 to 13%
in RP, and in seven of them RP is below 10%. The slopes in the infrared are not
corrected for the documented zero-point errors of NEOWISE (up to 1.4%).

The entry `2026-12-22_fremdes_gutachten_und_vierte_nachpruefung.md`
takes precedence.
