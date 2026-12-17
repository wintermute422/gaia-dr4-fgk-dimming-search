# Patel, Metchev & Heinze 2014: A Sensitive Identification of Warm Debris Disks in the Solar Neighborhood through Precise Calibration of Saturated WISE Photometry

- Quelle: arXiv:1403.3435, erschienen in ApJS 212, 10
- Gelesen: 2026-12-17, Volltext (HTML): Abschnitt II (Stichprobe, Eichung, Auswahl der Überschüsse); Rest überflogen
- Art: Durchmusterung, Methode

## Was die Arbeit zeigt
Suche nach zusätzlicher Wärmestrahlung bei 12 und 22 Mikrometer unter den Hipparcos-Hauptreihensternen innerhalb von 75 Parsec, mit Daten des Satelliten WISE. Ergebnis: 220 Sterne mit warmem Staub, davon 108 neu. Für uns wichtig ist das Verfahren. Der Überschuss wird nur aus WISE-Farben bestimmt: Farbe eines Sterns minus die Normalfarbe gleich gefärbter Sterne, geteilt durch den Messfehler. Die Schwelle kommt aus den Daten selbst. Die negative Seite der Verteilung (Sterne mit scheinbar zu wenig Infrarot) kann nur Messfehler sein. Man spiegelt sie auf die positive Seite und wählt die Schwelle so, dass höchstens 0,5 Prozent der Überschüsse falsch sind. Das ergibt Schwellen von 3,16 bis 3,26 Fehlerbreiten bei 22 Mikrometer.

## Wie belastbar
Hoch. Begutachtet, viel zitiert, sorgfältige Behandlung der Störquellen (Staubwolken der Milchstraße, enge Begleiter, überbelichtete Sterne). 23 von 243 Überschüssen wurden nach Bildkontrolle verworfen.

## Was das für uns bedeutet
Wir übernehmen das Verfahren für Zusatz C in vereinfachter Form: zwei Farben statt sechs (W3 − W4 und W2 − W3), Sternfarbe aus Gaia (BP − RP), der neuere Katalog AllWISE, keine Korrektur überbelichteter Messungen, sondern Ausschluss, und statt der Bildkontrolle strengere Gütebedingungen und Ausschluss der Milchstraßenebene. Die Fehlquote setzen wir auf 2 statt 0,5 Prozent, weil unsere Gruppe sonst zu klein wird. Zwei Warnungen der Arbeit betreffen uns: Bei überbelichteten Sternen sind W1 und W2 verfälscht (darum W3 als Vergleich), und rund 10 Prozent der Überschüsse entpuppen sich bei Bildkontrolle als Fremdlicht. Der Anteil von 229 unter 24.464 prüfbaren Sternen (0,9 Prozent) liegt in der erwartbaren Größe.

## Verknüpfungen
- Grundlage für die Einteilung in Zusatz C (`code/infrarot.py`).
- Bell u. a. 2026 und Kochenin (gaia-dr4-anomalies) verbinden Infrarot-Überschuss mit Verdunkelungen.

## Geprüfte Zahlen
- 220 Sterne, 108 neu, innerhalb 75 Parsec: Abstract
- Ziel Fehlquote unter 0,5 Prozent, Schwellen 3,16 bis 3,26 bei den Farben mit 22 Mikrometer: Abschn. II.5
- 243 Überschüsse, 23 verworfen: Abschn. II.5
- W2 ab 6,7 überbelichtet und systematisch verfälscht: Abschn. II.4
