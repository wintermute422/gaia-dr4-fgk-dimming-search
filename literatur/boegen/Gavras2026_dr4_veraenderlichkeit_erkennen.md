# Gavras u. a. 2026: Gaia Data Release 4: General variability detection

- Quelle: arXiv:2612.05842, A&A (angenommen 24. November 2026)
- Gelesen: 2026-12-10, Volltext (HTML)
- Art: Methode

## Was die Arbeit zeigt
Die Arbeit beschreibt, wie Gaia DR4 für rund zwei Milliarden Quellen entscheidet, ob sie veränderlich sind. Aus der G-Messreihe (mindestens fünf saubere Durchgänge) werden Kennzahlen berechnet, etwa die Streuung und der Abbe-Wert (misst, ob aufeinanderfolgende Messungen zusammenhängen; kleine Werte bedeuten glatte, langsame Änderung). Weil die Messfehler nicht sauber bekannt sind, werden die Wahrscheinlichkeiten nicht aus der Theorie, sondern aus der Verteilung der Daten selbst in Helligkeitsstufen von 0,1 mag abgeleitet. Zwei lernende Sortierprogramme (für "primäre" und "sekundäre" Quellen getrennt) vergeben eine Wahrscheinlichkeit phot_variable_score. Ab 0,5 heißt die Quelle VARIABLE (291 Millionen), von 0,045 bis 0,5 POSSIBLE (112 Millionen).

## Wie belastbar
Urteil: mittel bis hoch. Die Fehlerrate auf dem Übungssatz ist klein (0,60 % bei primären, 3,05 % bei sekundären Quellen). Aber Scheinsignale wurden absichtlich nicht entfernt: 37 Millionen (13 %) der VARIABLE-Quellen haben einen starken Zusammenhang mit dem Abtastwinkel, und rund 34 Millionen ohne Klasse "könnten Scheinveränderliche sein". Der Schwellenwert 0,5 ist nicht geeicht.

## Was das für uns bedeutet
Die Flagge phot_variable_flag taugt für uns nur als Zusatzangabe, nicht als Filter: Sie sagt nichts über Art oder Echtheit der Änderung. Übernehmen sollten wir das Vorgehen, Schwellen aus den Daten selbst je Helligkeitsstufe zu eichen, und die Abbe-Kennzahl als einfachen Test auf langsame, glatte Änderungen. Die Schwellen 0,5 bis 0,8 für phot_g_corr_ipd und phot_g_corr_exf sind die offizielle Spanne zum Aussortieren von Scheinsignalen.

## Verknüpfungen
- baut auf Holl u. a. 2023 auf (Abtastwinkel-Signale)
- wird verwendet von Chornay u. a. 2026 (Klassen) und Huijse u. a. 2026
- verweist für die Reinigung der Messreihen auf die Dokumentation, Abschnitt 15.2.3.2, und auf Eyer u. a. 2026 (noch nicht erschienen)

## Geprüfte Zahlen
- im Mittel 60,52 Durchgänge je Quelle, 5 bis 310; Zeitspanne im Mittel 1784,8 d (Abschnitt 2)
- 90 % der Quellen haben mehr als elf Durchgänge in G (Abschnitt 2)
- VARIABLE 291 (281) Millionen, POSSIBLE 112 (111) Millionen, NON_VARIABLE 1549 Millionen (Abschnitt 4)
- Schwellen 0,5 und 0,045 (Abschnitt 4)
- Scheinsignal-Filter: obere Schwellen zwischen 0,5 und 0,8 für |phot_g_corr_ipd| und phot_g_corr_exf (Abschnitt 2)
- 37 Millionen (13 %) VARIABLE mit |spearman_g_ipd| >= 0,8 (Abschnitt 4)
- mittlere Spannweite: POSSIBLE 0,05 mag, VARIABLE 0,20 mag (Abschnitt 4)
- SOLARLIKE: 6.758.593 Quellen, davon 0,568 mit auffällig kleinem Abbe-Wert (Tabelle 1)
