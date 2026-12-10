# Distefano u. a. 2026: Gaia method paper: an algorithm to detect flare events in Gaia time-series

- Quelle: arXiv:2609.20417, A&A 714, A504 (2026)
- Gelesen: 2026-12-10, Volltext (HTML)
- Art: Methode

## Was die Arbeit zeigt
Die Arbeit stellt das Verfahren vor, mit dem Gaia Flares (kurze Strahlungsausbrüche) in seinen lückenhaften Messreihen findet, und wendet es auf die 474.026 Sterne mit Rotationssignal aus DR3 an (nicht DR4). Ein Flare zeigt sich als einzelner Durchgang, bei dem der Stern zugleich heller und blauer ist als sein Ruhezustand, jeweils um mehr als drei Standardabweichungen. Aus 3.314.869 Ausreißern werden 25.080 Kandidaten, davon bleiben nach einer Gegenprobe 3.217 Flares auf 2.818 Sternen (rund 0,6 % der Sterne). Die Gegenprobe prüft je Durchgang, ob die Flüsse in G, BP und RP zueinander passen ("korrigierter Überschussfaktor"). Die kleinste nachweisbare Amplitude ist etwa 0,007 mag bei G etwa 13.

## Wie belastbar
Urteil: mittel bis hoch. Begutachtet erschienen. Drei Flares sind auch in Kepler/K2-Daten zu sehen, im DR4-Katalog acht in TESS oder K2. Die Amplituden sind nur Untergrenzen, weil Gaia den Flare an beliebiger Stelle seines Verlaufs trifft. Die Untergrenze 0,007 mag ist aus den gefundenen Flares abgelesen (2,5-%-Rand), nicht durch eingespeiste Testsignale geprüft.

## Was das für uns bedeutet
Flares sind der wichtigste normale Grund für eine einzelne Aufhellung; sie sind blau und dauern Minuten bis Stunden. Unsere Regel "mindestens zwei Besuche in Folge" schließt sie nur aus, wenn die Besuche nicht 106,5 Minuten oder 4,2 Stunden auseinanderliegen. Die Passprobe zwischen G und BP+RP je Durchgang sollten wir übernehmen: Sie hat hier von 5.172 Kandidaten, die schon heller und blauer waren, 1.955 als Messfehler verworfen. Bei G unter etwa 12 wird die Empfindlichkeit wegen der Gates (verkürzte Belichtung heller Sterne) etwas schlechter.

## Verknüpfungen
- baut auf Distefano u. a. 2023 (Rotations-Pipeline) und Riello u. a. 2021 (Überschussfaktor) auf
- wird verwendet von Distefano u. a. 2026 (DR4-Aktivitätskatalog)
- verglichen mit Ilin u. a. 2021 (K2)

## Geprüfte Zahlen
- 3.217 Flares auf 2.818 Sternen aus 474.026 (Abstract, Abschnitt 4)
- 3.314.869 Ausreißer in 472.963 Sternen (Abschnitt 2.1); 25.080 Kandidaten (Abschnitt 4); 5.172 nach Helligkeits- und Farbprobe (Abschnitt 3.2)
- 364 Flares auf G-Sternen mit Energie über 10^33 erg, also nur die "Superflares", nicht alle Flares auf G-Sternen (Abschnitt 4.6 und Abschnitt 5)
- A_ref etwa 0,007 mag bei G etwa 13; gleichmäßige Empfindlichkeit für 9,5 bis 14,1 mag (Abschnitt 4.3)
- 29 Hyperflares mit A(G) >= 0,75 mag; 348 mit Temperatur (Abstract)
- Anteil flarender Sterne etwa 0,6 %, bei M-Zwergen 1,5 bis 2 % (Abschnitt 4)
