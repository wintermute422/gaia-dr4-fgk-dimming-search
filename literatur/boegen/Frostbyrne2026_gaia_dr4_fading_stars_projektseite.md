# Frostbyrne 2026: gaia-dr4-fading-stars (Projektseite, keine begutachtete Arbeit)

- Quelle: https://github.com/Frostbyrne/gaia-dr4-fading-stars (Projektseite auf GitHub, Version 1.0 vom 7. Dez. 2026)
- Gelesen: 2026-12-10, nur die Startseite (README), und nur über das Abruf-Werkzeug (ein Hilfsmodell hat sie zusammengefasst, gespeicherte Kopie von 03:03 UTC; den Wortlaut habe ich nicht selbst gesehen). Programme und Tabellen nicht geprüft.
- Art: Suche/Durchmusterung (Projektseite)

## Was die Arbeit zeigt
Eine Suche über den ganzen Himmel in den Gaia-DR4-Messreihen (2014,6 bis 2020,0) nach lang dauernden, tiefen Verdunkelungen. Ausgangsmenge: 403.061.676 Quellen der Gaia-Veränderlichkeits-Tabelle, daraus 18.413 Messreihen vorgewählt. Schwelle: Abfall in G um mehr als 0,2 mag bzw. 5 Streubreiten, über mindestens 3 Gaia-Besuche in Folge, gleichzeitig in BP und RP je mehr als 0,1 mag, Gesamttiefe über 0,3 mag (etwa 24 %), ruhige Grundlinie, keine großen Aufhellungen. Ergebnis: 76 neue Kandidaten (41 der Güte A, 35 der Güte B), dazu 17 schon bekannte. Einsetz-Test an 2.500 echten Messreihen: 72 bis 88 % Trefferquote bei 1 bis 2 mag Tiefe und etwa 300 Tagen Dauer, 34 bis 51 % bei etwa 100 Tagen, grob 13 bis 31 % bei 0,3 bis 0,5 mag; kürzer als etwa 100 Tage wird absichtlich nicht gefunden. Keine Häufigkeit angegeben.

## Wie belastbar
Gering bis mittel. Nicht begutachtet, wenige Tage alt, laut Seite von einer KI (Claude) entworfen und ausgeführt, Güteklassen ausdrücklich nur als Vorsortierung. Die Seite enthält selbst Berichtigungen und zwei nicht abgeglichene Angaben (Helligkeitsgrenze G < 19 gegen G = 15; zwei verschiedene Trefferquoten für flache Ereignisse). Positiv: Einsetz-Test, Gegenprüfung mit ZTF, offene Fehlerliste.

## Was das für uns bedeutet
Nächster Nachbar unserer Arbeit, weil gleiche Daten. Aber anderes Ziel: ganzer Himmel, alle Sterntypen, nur Ereignisse tiefer als etwa 24 % und länger als 100 Tage. Unsere Lücke (nahe sonnenähnliche Sterne, 2 bis 10 %, Aufhellungen, Trends) deckt die Seite nicht ab. Wir müssen sie als Projektseite erwähnen und ihre Fehlerquellen ernst nehmen, vor allem die zeitgleichen Schein-Ereignisse in der frühen Missionsphase.

## Verknüpfungen
- Schwesterprojekt: gaia-dr4-boyajian-analogues (gleicher Urheber).
- Gleicht ab mit ZTF, SIMBAD, AAVSO VSX, ASAS-SN, WISE.

## Geprüfte Zahlen
(alle aus der Zusammenfassung des Abruf-Werkzeugs, nicht wörtlich gesehen)
- 403.061.676 Quellen; 12.269 (A) und 6.144 (B) nach Verfeinerung; 18.413 Messreihen
- 76 neue (41 A, 35 B), 93 mit den 17 bekannten
- Schwellen: ΔG > max(0,2; 5σ), ≥ 3 Besuche, BP und RP je > 0,1 mag, Tiefe > 0,3 mag, Grundlinien-Streuung < 0,05, mindestens 20 Messungen
- Einsetz-Test: 2.500 Messreihen, Fehlalarme 0 von 2.500; Trefferquoten wie oben
- Fehlerquelle: zeitgleiche Ereignisse vor Tag 1730 (Phase mit Pol-Abtastung) entfernt
