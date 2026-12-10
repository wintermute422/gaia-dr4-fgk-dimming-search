# Distefano u. a. 2026: Gaia Data Release 4: A galactic census of stellar magnetic activity

- Quelle: arXiv:2612.02744, A&A (angenommen 10. November 2026)
- Gelesen: 2026-12-10, Volltext (HTML)
- Art: Katalog

## Was die Arbeit zeigt
Der DR4-Katalog der magnetisch aktiven Sterne (Tabelle vari_rotation_modulation) enthält 18.295.881 Quellen: 17.018.280 Rotationsperioden, 3.118.934 Kandidaten für Aktivitätszyklen (langsame Helligkeitswellen wie der 11-Jahres-Zyklus der Sonne), 89.355 Sterne mit Flares. Zyklen werden in der ganzen G-Reihe mit einem Lomb-Scargle-Periodogramm (Suche nach Sinuswellen) gesucht, nur zwischen 200 Tagen und 0,75 mal der Messdauer (1866 Tage, also bis etwa 1400 Tage); behalten wird, was eine Fehlalarm-Wahrscheinlichkeit unter 10^-4 hat. Zusätzlich misst der Katalog je Abschnitt von 140 Tagen, ob ein Stern beim Dunklerwerden röter wird (positiver Wert, Flecken) oder blauer ("blueing variables"). Etwa 15 % der Sterne mit gesichertem Zusammenhang werden beim Dunklerwerden blauer; die Ursache ist ungeklärt.

## Wie belastbar
Urteil: mittel (Rotationsperioden hoch, Zyklen gering). Die Zyklusperioden wurden mit Kepler, ZTF und ASAS-SN verglichen: Die Übereinstimmung (28 %, 10 %, 17 %) ist nicht besser als Zufall (p = 0,574; 0,790; 0,191). Die Autoren nennen die Zyklen deshalb "Kandidaten" und warnen, dass bei langen Perioden zufällige Langzeitänderungen oder stetige Trends nicht auszuschließen sind. Eine Amplitude des Zyklus wird nicht veröffentlicht, eine eigene Zahl für sonnenähnliche Sterne nicht genannt.

## Was das für uns bedeutet
Ein Eintrag in cycle_period ist kein Beweis für einen Zyklus: Ein stetiger Trend über 5,5 Jahre kann dort als "Zyklus" von rund 1400 Tagen landen. Wir sollten unsere Trend-Sterne gegen cycle_period abgleichen und das Farbverhalten (Flecken röten beim Verdunkeln) als normalen Hintergrund ansetzen. Die Filter gegen Scheinsignale (phot_g_corr_ipd, phot_g_corr_exf) übernehmen wir.

## Verknüpfungen
- baut auf Lanzafame u. a. 2018, Distefano u. a. 2023 und Distefano u. a. 2026 (Flares) auf
- verwendet Holl u. a. 2023 (Scheinperioden, corr_ipd, corr_exf) und Messina 2008 (Deutung Flecken/Fackeln)
- Beispielstern KIC 3853405 (Abb. 3) als "Zyklus"; bei Montet u. a. 2017 ist derselbe Stern ein Kontakt-Doppelstern mit über 5 % Aufhellung

## Geprüfte Zahlen
- 17.018.280 / 3.118.934 / 89.355 / 52.840 (Abstract); 18.295.881 Quellen (Abschnitt 5)
- Suchbereich 200 d bis 0,75 T; T = 1866 d; etwa 1,3 Zyklen; FAP < 10^-4 (Abschnitt 2.8)
- Spalten cycle_period, cycle_period_error, cycle_period_fap (Abschnitt 2.8)
- Vergleich: 189, 97, 372 gemeinsame Sterne (Abschnitt 3.4)
- |corr_ipd| < 0,42 entfernt etwa 90 % der Scheinperioden bei 30,9; 41,5; 53,7 d (Abschnitt 2.4); Ausschluss bei > 0,7 (Abschnitt 4.1)
- Übergangsamplituden 0,0087 und 0,031 mag (Abschnitt 4.1)
- blauer beim Verdunkeln: 15 % unter -0,3; 12 % unter -0,5; 3 % unter -0,7 (Abschnitt 4.2)
- nahe Sterne: 86.721 Rotation, 29.635 Zyklus, 2646 Flares (Tabelle 2)
