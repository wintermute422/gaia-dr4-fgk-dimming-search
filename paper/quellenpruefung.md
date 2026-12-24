# Pruefliste der Quellen des Papers

Erzeugt von `quellen/baue_bib.py` (Stand 23. Dezember 2026; nach dem Gutachten um elf Quellen, fuer die Einzelpruefung der
elf ausgeschlossenen Sterne um sieben, fuer den Katalogabgleich vom 23.12.2026 um zehn und nach der elften Runde des
Gutachters um drei weitere ergaenzt). Jede Zeile ist eine Quelle
aus `refs.bib`. Spalte "geprueft":

- **crossref**: Eintrag des Verlags bei Crossref ueber die DOI einzeln abgerufen und Zeitschrift, Band, Seite und Jahr verglichen.
- **bib**: dieselbe Arbeit (gleiche DOI oder gleiche arXiv-Nummer) steht mit diesen Angaben im Literaturverzeichnis mindestens
  einer anderen Arbeit, deren Quelltext von arXiv geladen wurde.
- **arxiv**: es gibt nur den arXiv-Eintrag; die Arbeit wird als Vorabdruck zitiert.
- **seite**: auf der Internetseite der Quelle selbst gelesen; bei Katalogarbeiten (Boller u. a. 2016, Freund u. a. 2022,
  Schmitt & Liefke 2004 und, seit dem Katalogabgleich vom 23.12.2026, Trifonov u. a. 2020, Gomes da Silva u. a. 2021,
  Delgado Mena u. a. 2015, Zuniga-Fernandez u. a. 2021, Strassmeier u. a. 2000, Tokovinin 2014, Kervella u. a. 2022,
  Brandt 2021) am Eintrag des zugehoerigen Katalogs bei
  VizieR, der Zeitschrift, Band und Seite nennt. Aus diesen Arbeiten uebernimmt das Paper nur Werte der Katalogtabellen.
  Zu Strassmeier u. a. 2000 gibt es keinen arXiv-Eintrag; Autoren, Zeitschrift, Band, Seite und die DOI des Artikels sind
  am Katalogeintrag bei VizieR belegt (Tabelle METAcat, eigene Abfrage am 23.12.2026), der Titel des Artikels nicht.

Nicht zitiert, weil nicht am Original pruefbar: De u. a. 2023, Schaefer 2016, Hippke u. a. 2016, Lund u. a. 2016,
Radick u. a. 1998, Hall u. a. 2009 und Strassmeier 2009 (bei den letzten drei ist der Crossref-Eintrag bestaetigt, der Text
war aber nicht zugaenglich) sowie Projektseiten ohne Begutachtung.

Vor der Einreichung noch einmal pruefen: alle Vorabdrucke (inzwischen erschienen?), Band und Seite von Distefano u. a. 2026
(Gaia-DR4-Aktivitaet), der Vorabdruck der Gaia-DR4-Uebersicht.

Von den 102 Eintraegen in `refs.bib` zitiert das Paper zurzeit 96 (aus `main.tex` gelesen), darunter 10 Vorabdrucke: Bodman2018, GaiaDR4, Gavras2026, Chornay2026, Fabricius2026, Bell2026, WolkGuillochon2026, Mahlke2026, BurdgeHouseholder2026, Liu2026.
In `refs.bib`, aber zurzeit nicht zitiert: Tzanidakis2023, Shapiro2014, Evans2018, Madurga2026, SocasNavarro2026, ZhuLiu2026.

| Schluessel | Arbeit | Fundstelle | arXiv | DOI | geprueft | Bemerkung |
|---|---|---|---|---|---|---|
| Boyajian2016 | Boyajian, T. S. u. a. 2016 | mnras 457, 3988 | arXiv:1509.03622 | 10.1093/mnras/stw218 | crossref | gedruckter Titel 'Planet Hunters IX' (arXiv: X) |
| Montet2016 | Montet, B. T. u. a. 2016 | apjl 830, L39 | arXiv:1608.01316 | 10.3847/2041-8205/830/2/L39 | bib |  |
| Simon2018 | Simon, J. D. u. a. 2018 | apj 853, 77 | arXiv:1708.07822 | 10.3847/1538-4357/aaa0c1 | bib |  |
| WrightSigurdsson2016 | Wright, J. T. u. a. 2016 | apjl 829, L3 | arXiv:1609.03505 | 10.3847/2041-8205/829/1/L3 | bib |  |
| Wright2018 | Wright, J. T. 2018 | Research Notes of the AAS 2, 16 | arXiv:1809.00693 | 10.3847/2515-5172/aaa83e | crossref |  |
| Wyatt2018 | Wyatt, M. C. u. a. 2018 | mnras 473, 5286 | arXiv:1710.05929 | 10.1093/mnras/stx2713 | crossref |  |
| Boyajian2018 | Boyajian, T. S. u. a. 2018 | apjl 853, L8 | arXiv:1801.00732 | 10.3847/2041-8213/aaa405 | crossref |  |
| Deeg2018 | Deeg, H. J. u. a. 2018 | aap 610, L12 | arXiv:1801.00720 | 10.1051/0004-6361/201732453 | crossref |  |
| Bodman2018 | Bodman, E. u. a. 2018 | arXiv e-print | arXiv:1806.08842 | - | arxiv | nur Vorabdruck |
| Meng2017 | Meng, H. Y. A. u. a. 2017 | apj 847, 131 | arXiv:1708.07556 | 10.3847/1538-4357/aa899c | crossref |  |
| Schaefer2018 | Schaefer, B. E. u. a. 2018 | mnras 481, 2235 | arXiv:1806.09911 | 10.1093/mnras/sty1644 | crossref |  |
| Casagrande2018 | Casagrande, L. u. a. 2018 | mnras 479, L102 | arXiv:1806.01953 | 10.1093/mnrasl/sly104 | crossref |  |
| WangChen2019 | Wang, S. u. a. 2019 | apj 877, 116 | arXiv:1904.04575 | 10.3847/1538-4357/ab1c61 | crossref |  |
| Distefano2023 | Distefano, E. u. a. 2023 | aap 674, A20 | arXiv:2206.05500 | 10.1051/0004-6361/202244178 | crossref |  |
| Lanzafame2023 | Lanzafame, A. C. u. a. 2023 | aap 674, A30 | arXiv:2206.05766 | 10.1051/0004-6361/202244156 | bib |  |
| Tzanidakis2025 | Tzanidakis, A. u. a. 2025 | apj 991, 118 | arXiv:2508.03964 | 10.3847/1538-4357/adf5bb | crossref |  |
| JoHantgen2026 | JoHantgen, B. u. a. 2026 | The Open Journal of Astrophysics 9, 156224 | arXiv:2507.19594 | 10.33232/001c.156224 | crossref | erschienen 4.2.2026 |
| PetzKochanek2025 | Petz, S. u. a. 2025 | mnras 539, 1065 | arXiv:2501.14058 | 10.1093/mnras/staf587 | bib |  |
| Petz2025 | Petz, S. u. a. 2025 | The Open Journal of Astrophysics 8, 146690 | arXiv:2507.07174 | 10.33232/001c.146690 | crossref |  |
| Schmidt2019 | Schmidt, E. G. 2019 | apjl 880, L7 | - | 10.3847/2041-8213/ab2e77 | bib |  |
| Schmidt2022 | Schmidt, E. G. 2022 | aj 163, 10 | arXiv:2111.01208 | 10.3847/1538-3881/ac3416 | bib |  |
| Tzanidakis2023 | Tzanidakis, A. u. a. 2023 | apj 955, 69 | arXiv:2306.12409 | 10.3847/1538-4357/aceda7 | bib |  |
| Rappaport2019 | Rappaport, S. u. a. 2019 | mnras 488, 2455 | arXiv:1906.11268 | 10.1093/mnras/stz1772 | bib |  |
| Kenworthy2023 | Kenworthy, M. u. a. 2023 | nat 622, 251 | arXiv:2310.08360 | 10.1038/s41586-023-06573-9 | bib |  |
| Ansdell2016 | Ansdell, M. u. a. 2016 | apj 816, 69 | arXiv:1510.08853 | 10.3847/0004-637X/816/2/69 | bib |  |
| Marshall2023 | Marshall, J. P. u. a. 2023 | apj 954, 140 | arXiv:2309.16969 | 10.3847/1538-4357/ace629 | bib |  |
| GaiaDR4 | Gaia Collaboration u. a. 2026 | arXiv e-print | arXiv:2612.06191 | - | arxiv | laut arXiv von A&A angenommen |
| Distefano2026 | Distefano, E. u. a. 2026 | aap , in press | arXiv:2612.02744 | 10.1051/0004-6361/202663209 | crossref | angenommen 10.11.2026, online 2.12.2026, noch ohne Band |
| Gavras2026 | Gavras, P. u. a. 2026 | arXiv e-print | arXiv:2612.05842 | - | arxiv | laut arXiv von A&A angenommen |
| Chornay2026 | Chornay, N. u. a. 2026 | arXiv e-print | arXiv:2612.02893 | - | arxiv | eingereicht |
| Fabricius2026 | Fabricius, C. u. a. 2026 | arXiv e-print | arXiv:2612.02792 | - | arxiv | eingereicht |
| Holl2023 | Holl, B. u. a. 2023 | aap 674, A25 | arXiv:2212.11971 | 10.1051/0004-6361/202245353 | bib |  |
| Montet2017 | Montet, B. T. u. a. 2017 | apj 851, 116 | arXiv:1705.07928 | 10.3847/1538-4357/aa9e00 | bib |  |
| Riello2021 | Riello, M. u. a. 2021 | aap 649, A3 | arXiv:2012.01916 | 10.1051/0004-6361/202039587 | bib | Aussagen zu den Kalibriereinheiten je Gate-Konfiguration am 24.12.2026 im arXiv-Volltext nachgelesen (Abschnitt 4; fuer Anhang E) |
| MaizApellaniz2023 | Ma\'\iz Apell\'aniz, J. u. a. 2023 | aap 677, A137 | arXiv:2304.14249 | 10.1051/0004-6361/202346759 | crossref |  |
| Bell2026 | Bell, A. u. a. 2026 | arXiv e-print | arXiv:2612.25147 | - | arxiv | bei ApJL eingereicht |
| WolkGuillochon2026 | Wolk, J. u. a. 2026 | arXiv e-print | arXiv:2612.21476 | - | arxiv | die im arXiv-Eintrag genannte DOI liess sich bei Crossref nicht aufloesen |
| Patel2014 | Patel, R. I. u. a. 2014 | apjs 212, 10 | arXiv:1403.3435 | 10.1088/0067-0049/212/1/10 | crossref |  |
| Mahlke2026 | Mahlke, M. u. a. 2026 | arXiv e-print | arXiv:2612.11155 | - | arxiv |  |
| GaiaMission2016 | Gaia Collaboration u. a. 2016 | aap 595, A1 | arXiv:1609.04153 | 10.1051/0004-6361/201629272 | bib | Aussagen zu den TDI-Gates (heller als G = 12) und den Messfenstern (heller als G = 13) am 24.12.2026 im arXiv-Volltext nachgelesen (fuer Anhang E) |
| GaiaDR3 | Gaia Collaboration u. a. 2023 | aap 674, A1 | arXiv:2208.00211 | 10.1051/0004-6361/202243940 | bib |  |
| Ricker2015 | Ricker, G. R. u. a. 2015 | Journal of Astronomical Telescopes, Instruments, and Systems 1, 014003 | arXiv:1406.0151 | 10.1117/1.JATIS.1.1.014003 | bib |  |
| Wright2010 | Wright, E. L. u. a. 2010 | aj 140, 1868 | arXiv:1008.0031 | 10.1088/0004-6256/140/6/1868 | bib |  |
| Mainzer2014 | Mainzer, A. u. a. 2014 | apj 792, 30 | arXiv:1406.6025 | 10.1088/0004-637X/792/1/30 | bib |  |
| Shappee2014 | Shappee, B. J. u. a. 2014 | apj 788, 48 | arXiv:1310.2241 | 10.1088/0004-637X/788/1/48 | bib |  |
| Kochanek2017 | Kochanek, C. S. u. a. 2017 | pasp 129, 104502 | arXiv:1706.07060 | 10.1088/1538-3873/aa80d9 | bib |  |
| Eyer2023 | Eyer, L. u. a. 2023 | aap 674, A13 | arXiv:2206.06416 | 10.1051/0004-6361/202244242 | bib |  |
| Rimoldini2023 | Rimoldini, L. u. a. 2023 | aap 674, A14 | arXiv:2211.17238 | 10.1051/0004-6361/202245591 | bib |  |
| Reinhold2019 | Reinhold, T. u. a. 2019 | aap 621, A21 | arXiv:1810.11250 | 10.1051/0004-6361/201833754 | crossref |  |
| Shapiro2014 | Shapiro, A. I. u. a. 2014 | aap 569, A38 | arXiv:1406.2383 | 10.1051/0004-6361/201323086 | bib |  |
| GCNS2021 | Gaia Collaboration u. a. 2021 | aap 649, A6 | arXiv:2012.02061 | 10.1051/0004-6361/202039498 | bib |  |
| Astropy2022 | Astropy Collaboration u. a. 2022 | apj 935, 167 | arXiv:2206.14220 | 10.3847/1538-4357/ac7c74 | bib |  |
| Harris2020 | Harris, C. R. u. a. 2020 | nat 585, 357 | arXiv:2006.10256 | 10.1038/s41586-020-2649-2 | bib |  |
| Virtanen2020 | Virtanen, P. u. a. 2020 | Nature Methods 17, 261 | arXiv:1907.10121 | 10.1038/s41592-019-0686-2 | bib |  |
| Bellm2019 | Bellm, E. C. u. a. 2019 | pasp 131, 018002 | arXiv:1902.01932 | 10.1088/1538-3873/aaecbe | bib |  |
| Evans2018 | Evans, D. W. u. a. 2018 | aap 616, A4 | arXiv:1804.09368 | 10.1051/0004-6361/201832756 | bib |  |
| Madurga2026 | Madurga-Favieres, C. u. a. 2026 | arXiv e-print | arXiv:2607.20643 | - | arxiv | laut arXiv von MNRAS angenommen |
| SocasNavarro2026 | Socas-Navarro, H. 2026 | arXiv e-print | arXiv:2609.02726 | - | arxiv |  |
| ZhuLiu2026 | Zhu, W. u. a. 2026 | arXiv e-print | arXiv:2610.34806 | - | arxiv |  |
| Gehrels1986 | Gehrels, N. 1986 | apj 303, 336 | - | 10.1086/164079 | crossref |  |
| Brady2004 | Brady, P. R. u. a. 2004 | Classical and Quantum Gravity 21, S1775 | - | 10.1088/0264-9381/21/20/020 | seite | arXiv-Eintrag gr-qc/0405044 (abgerufen 22.12.2026) nennt Zeitschrift, Band, Seite und DOI; beim Verlag nicht gesondert geprueft |
| Jenkins2016 | Jenkins, J. M. u. a. 2016 | Proc. SPIE 9913, 99133E | - | 10.1117/12.2233418 | crossref |  |
| Huang2020a | Huang, C. X. u. a. 2020 | Research Notes of the AAS 4, 204 | - | 10.3847/2515-5172/abca2e | crossref |  |
| Huang2020b | Huang, C. X. u. a. 2020 | Research Notes of the AAS 4, 206 | - | 10.3847/2515-5172/abca2d | crossref |  |
| Caldwell2020 | Caldwell, D. A. u. a. 2020 | Research Notes of the AAS 4, 201 | - | 10.3847/2515-5172/abc9b3 | crossref |  |
| Hunter2007 | Hunter, J. D. 2007 | Computing in Science & Engineering 9, 90 | - | 10.1109/MCSE.2007.55 | bib |  |
| Lockwood2007 | Lockwood, G. W. u. a. 2007 | apjs 171, 260 | arXiv:astro-ph/0703408 | 10.1086/516752 | crossref | Volltext (arXiv) am 21.12.2026 gelesen |
| Radick2018 | Radick, R. R. u. a. 2018 | apj 855, 75 | - | 10.3847/1538-4357/aaaae3 | crossref | nur die Zusammenfassung gelesen (Crossref-Eintrag, 21.12.2026); traegt nur die Aussage, dass junge aktive Sterne dunkler werden, wenn ihre Kalzium-Emission steigt |
| McQuillan2014 | McQuillan, A. u. a. 2014 | apjs 211, 24 | arXiv:1402.5694 | 10.1088/0067-0049/211/2/24 | crossref | Zusammenfassung gelesen |
| Evans2023 | Evans, D. W. u. a. 2023 | aap 674, A4 | arXiv:2206.05591 | 10.1051/0004-6361/202244204 | crossref | Zusammenfassung gelesen |
| Rappaport2018 | Rappaport, S. u. a. 2018 | mnras 474, 1453 | arXiv:1708.06069 | 10.1093/mnras/stx2735 | crossref | Zusammenfassung gelesen |
| Ansdell2019 | Ansdell, M. u. a. 2019 | mnras 483, 3579 | arXiv:1811.12414 | 10.1093/mnras/sty3289 | crossref | Zusammenfassung gelesen |
| Stassun2019 | Stassun, K. G. u. a. 2019 | aj 158, 138 | arXiv:1905.10694 | 10.3847/1538-3881/ab3467 | crossref | Zusammenfassung gelesen |
| Berdyugina2005 | Berdyugina, S. V. 2005 | Living Reviews in Solar Physics 2, 8 | - | 10.12942/lrsp-2005-8 | crossref | Volltext beim Verlag am 21.12.2026 gelesen; Crossref nennt keine Seite, die Artikelnummer 8 steht in der DOI |
| BurdgeHouseholder2026 | Burdge, K. B. u. a. 2026 | arXiv e-print | arXiv:2612.20959 | - | arxiv | laut arXiv bei The Open Journal of Astrophysics eingereicht; Zusammenfassung gelesen |
| Liu2026 | Liu, B. 2026 | arXiv e-print | arXiv:2612.10405 | - | arxiv | Vorabdruck vom 7.12.2026, noch nicht begutachtet; am 21.12.2026 bei der Literatursuche gefunden; Kurzfassung und Abschnitte 1, 2, 4.1, 4.4, 4.9, 5.1, 5.5, 6.3 gelesen (21. und 22.12.2026) |
| Gagne2018 | Gagn\'e, J. u. a. 2018 | apj 856, 23 | arXiv:1801.09051 | 10.3847/1538-4357/aaae09 | bib | DOI aus dem arXiv-Eintrag; die Tabelle der Gruppenparameter im arXiv-Quelltext gelesen (22.12.2026) |
| Boller2016 | Boller, T. u. a. 2016 | aap 588, A103 | arXiv:1609.09244 | 10.1051/0004-6361/201525648 | seite | Katalogeintrag J/A+A/588/A103 bei VizieR (Spiegel am CfA, 22.12.2026) nennt die Arbeit als 2016A&A...588A.103B; der arXiv-Eintrag nennt 'A&A 588, 103, 2016' und die DOI |
| Freund2022 | Freund, S. u. a. 2022 | aap 664, A105 | arXiv:2205.12874 | 10.1051/0004-6361/202142573 | seite | Katalogeintrag J/A+A/664/A105 bei VizieR (Spiegel am CfA, 22.12.2026) nennt die Arbeit als 2022A&A...664A.105F; der arXiv-Eintrag nennt 'A&A 664, A105 (2022)' und die DOI; Kurzfassung und die Stelle zur Saettigung im arXiv-Quelltext gelesen |
| SchmittLiefke2004 | Schmitt, J. H. M. M. u. a. 2004 | aap 417, 651 | arXiv:astro-ph/0308510 | 10.1051/0004-6361:20030495 | seite | Katalogeintrag J/A+A/417/651 bei VizieR (Spiegel am CfA, 22.12.2026) nennt die Arbeit als 2004A&A...417..651S; der arXiv-Eintrag nennt 'Astron.Astrophys.417:651-665,2004' und die DOI; der Umrechnungsfaktor steht im arXiv-Quelltext |
| Andrae2018 | Andrae, R. u. a. 2018 | aap 616, A8 | arXiv:1804.09374 | 10.1051/0004-6361/201732516 | bib | DOI aus dem arXiv-Eintrag; Gleichung und Koeffizienten der bolometrischen Korrektur im arXiv-Quelltext gelesen (22.12.2026) |
| Lehtinen2016 | Lehtinen, J. u. a. 2016 | aap 588, A38 | arXiv:1509.06606 | 10.1051/0004-6361/201527420 | bib | DOI aus dem arXiv-Eintrag; Kurzfassung gelesen (22.12.2026) |
| Distefano2017 | Distefano, E. u. a. 2017 | aap 606, A58 | arXiv:1706.07938 | 10.1051/0004-6361/201730967 | bib | DOI aus dem arXiv-Eintrag; Kurzfassung gelesen (22.12.2026) |
| Wenger2000 | Wenger, M. u. a. 2000 | aaps 143, 9 | arXiv:astro-ph/0002110 | 10.1051/aas:2000332 | bib | DOI aus dem arXiv-Eintrag; nur als Nachweis der Datenbank zitiert |
| Ochsenbein2000 | Ochsenbein, F. u. a. 2000 | aaps 143, 23 | arXiv:astro-ph/0002122 | 10.1051/aas:2000169 | bib | DOI aus dem arXiv-Eintrag; nur als Nachweis des Katalogdienstes zitiert |
| Mason2001 | Mason, B. D. u. a. 2001 | aj 122, 3466 | - | 10.1086/323920 | bib | kein arXiv-Eintrag; Autoren, Band, Seite und DOI aus dem Literaturverzeichnis einer anderen Arbeit (arXiv-Quelltext); der Katalogeintrag B/wds bei VizieR (Spiegel am CfA, 23.12.2026) nennt die Arbeit als 2001AJ....122.3466M. Nur als Nachweis des Katalogs zitiert; die Angaben des Papers stammen aus dem Katalog (Fassung vom 19.10.2026) |
| ElBadry2021 | El-Badry, K. u. a. 2021 | mnras 506, 2269 | arXiv:2101.05282 | 10.1093/mnras/stab323 | bib | DOI aus dem arXiv-Eintrag; der Katalogeintrag J/MNRAS/506/2269 bei VizieR (Spiegel am CfA, 23.12.2026) nennt die Arbeit als 2021MNRAS.506.2269E. Die Angaben des Papers (Paare, Zufallswahrscheinlichkeit) stammen aus dem Katalog; Kurzfassung gelesen |
| Trifonov2020 | Trifonov, T. u. a. 2020 | aap 636, A74 | arXiv:2001.05942 | 10.1051/0004-6361/201936686 | seite | Katalogeintrag J/A+A/636/A74 bei VizieR (Spiegel am CfA, 23.12.2026) nennt die Arbeit als 2020A&A...636A..74T; der arXiv-Eintrag nennt 'A&A 636, A74 (2020)' und die DOI. Die Geschwindigkeiten des Papers stammen aus dem Katalog; die Spaltenbeschreibung des Katalogs gelesen |
| GomesdaSilva2021 | Gomes da Silva, J. u. a. 2021 | aap 646, A77 | arXiv:2012.10199 | 10.1051/0004-6361/202039765 | seite | Katalogeintrag J/A+A/646/A77 bei VizieR (Spiegel am CfA, 23.12.2026) nennt die Arbeit als 2021A&A...646A..77G; der arXiv-Eintrag nennt 'A&A 646, A77 (2021)' und die DOI. Die Angaben des Papers stammen aus dem Katalog |
| DelgadoMena2015 | Delgado Mena, E. u. a. 2015 | aap 576, A69 | arXiv:1412.4618 | 10.1051/0004-6361/201425433 | seite | Katalogeintrag J/A+A/576/A69 bei VizieR (Spiegel am CfA, 23.12.2026) nennt die Arbeit als 2015A&A...576A..69D; der arXiv-Eintrag nennt 'A&A 576, A69 (2015)' und die DOI. Die Angaben des Papers stammen aus der Katalogtabelle 'Li abundances for all stars used (tables 3--6)' |
| Soubiran2018 | Soubiran, C. u. a. 2018 | aap 616, A7 | arXiv:1804.09370 | 10.1051/0004-6361/201832795 | bib | DOI aus dem arXiv-Eintrag; der Katalogeintrag J/A+A/616/A7 bei VizieR (Spiegel am CfA, 23.12.2026) nennt die Arbeit als 2018A&A...616A...7S. Die Angaben des Papers stammen aus dem Katalog |
| ZunigaFernandez2021 | Z\'u\~niga-Fern\'andez, S. u. a. 2021 | aap 645, A30 | arXiv:2010.08575 | 10.1051/0004-6361/202037830 | seite | Katalogeintrag J/A+A/645/A30 bei VizieR (Spiegel am CfA, 23.12.2026) nennt die Arbeit als 2021A&A...645A..30Z; der arXiv-Eintrag nennt 'A&A 645, A30 (2021)' und die DOI. Die Angaben des Papers (Gruppen, Rotationsdauern) stammen aus der Katalogtabelle G4 |
| Strassmeier2000 | Strassmeier, K. G. u. a. 2000 | aaps 142, 275 | - | 10.1051/aas:2000328 | seite | kein arXiv-Eintrag; der Katalogeintrag J/A+AS/142/275 bei VizieR (Tabelle METAcat, Spiegel am CfA, eigene Abfrage am 23.12.2026, 16:21 MEZ) nennt die Arbeit als 2000A&AS..142..275S, die Autoren 'Strassmeier K. G., Washuettl A., Granzer T., Scheck M., Weber M.' und als DOI des Artikels 10.1051/aas:2000328 (Spalte artdoi). Der Titel des Artikels ist dort nicht genannt und bleibt ungeprueft (das Literaturverzeichnis zeigt keine Titel). Die Angabe des Papers stammt aus dem Katalog |
| Tokovinin2014 | Tokovinin, A. 2014 | aj 147, 86 | arXiv:1401.6825 | 10.1088/0004-6256/147/4/86 | seite | der arXiv-Eintrag nennt '2014, AJ, 147, 86' und die DOI; der Katalogeintrag J/AJ/147/86 bei VizieR (Spiegel am CfA, 23.12.2026) nennt die Arbeit als 2014AJ....147...86T. Die Angabe des Papers stammt aus Tabelle 5 des Katalogs; im arXiv-Quelltext gelesen: der Abschnitt ueber astrometrische Doppelsterne (Art 'a'), der Satz zu den Fragezeichen (unsichere Faelle, bei Art 'a' verworfene Beschleunigungen) und die Tabelle der Quellenkuerzel (MK05 = Makarov & Kaplan 2005, N04) |
| Kervella2022 | Kervella, P. u. a. 2022 | aap 657, A7 | arXiv:2109.10912 | 10.1051/0004-6361/202142146 | seite | der arXiv-Eintrag nennt 'A&A 657, A7 (2022)' und die DOI; der Katalogeintrag J/A+A/657/A7 bei VizieR (Spiegel am CfA, 23.12.2026) nennt die Arbeit als 2022A&A...657A...7K. Die Angabe des Papers stammt aus der Katalogtabelle; die Spaltenbeschreibung des Katalogs gelesen |
| Brandt2021 | Brandt, T. D. 2021 | apjs 254, 42 | arXiv:2105.11662 | 10.3847/1538-4365/abf93c | seite | DOI aus dem arXiv-Eintrag (dort ohne Zeitschriftenangabe); Band und Seite aus dem Katalogeintrag J/ApJS/254/42 bei VizieR (Spiegel am CfA, 23.12.2026), der die Arbeit als 2021ApJS..254...42B nennt. Die Angabe des Papers stammt aus dem Katalog; die Spaltenbeschreibung des Katalogs gelesen |
| McKinney2010 | McKinney 2010 | Proc. 9th Python in Science Conf., 56 | - | 10.25080/Majora-92bf1922-00a | crossref | |
| Cutri2013 | Cutri u. a. 2013 | Explanatory Supplement to the AllWISE Data Release Products | - | - | seite | Autoren und Stand ('Last update: 6 January 2014') auf der IRSA-Seite des Supplements gelesen; Jahr 2013 = Jahr der Datenfreigabe, nicht gesondert nachgeprueft |
| Cutri2015 | Cutri u. a. 2015 | Explanatory Supplement to the NEOWISE Data Release Products | - | - | seite | Autoren und Stand ('Last update: 12 November 2024') auf der IRSA-Seite gelesen; Abschnitt IV.2.d.ii und Tabelle 2 am 22.12.2026 abgerufen; Jahr 2015 = Jahr der ersten Datenfreigabe, nicht gesondert nachgeprueft |
| LaCourse2016 | LaCourse 2016 | Journal of Brief Ideas, Zenodo-Eintrag 59494 | - | - | seite | nicht begutachtet; Volltext am 10.12.2026 ganz gelesen (von Chris aus dem Original kopiert) |
| GaiaDR4doc | ESA & DPAC 2026 | Gaia Data Release 4 Documentation, release 1.0 | - | - | seite | Titelseite gelesen (Herausgeber 'European Space Agency (ESA) and Gaia Data Processing and Analysis Consortium (DPAC)', Stand 30.11.2026); Abschnitte 1.3.1, 1.3.2 und 1.3.4 am 19.12.2026 abgerufen und gelesen. Die Seite 'Credit and citation instructions' nennt keine eigene Zitierweise fuer die Dokumentation |
| Watson2006 | Watson u. a. 2006 | Society for Astronomical Sciences Annual Symposium 25, 47 | - | - | seite | Zitierweise fuer das VSX, wie sie die AAVSO selbst verlangt (Dokument 'Data Usage' vom 1.10.2025, Abschnitt 'Recommended Acknowledgements', am 21.12.2026 gelesen); der Katalogeintrag des HEASARC zum VSX nennt dieselbe Arbeit (Kennung 2006SASS...25...47W). Die Arbeit selbst wurde nicht gelesen; sie wird nur als Nachweis des Verzeichnisses zitiert, kein Satz des Papers ruht auf ihrem Inhalt |
