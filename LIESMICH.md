# Astropaper: Suche nach Sternen mit unerklärten Verdunkelungen

Stand: 9. Dezember 2026. Gaia DR4 ist seit 2. Dezember 2026 da, die Messreihen werden geladen.

## Ordner

- `laborbuch/` Was wir gemacht haben, in Alltagssprache. Hier zuerst lesen. Die Pläne: `analyseplan.md` (Hauptsuche), `zusatzplan.md` (Zusatzsuchen) und `regel_einzelmessungen.md` (welche Messungen zählen). Englische Fassung jedes Eintrags unter gleichem Dateinamen in `laborbuch/en/`; das deutsche Original gilt.
- `code/` Die Programme (Python).
- `daten/` Geladene Daten mit Herkunft.
- `literatur/` Gelesene Arbeiten: `uebersicht.md` (Zusammenschau, hier zuerst lesen), `leseliste.md` (wann und wie gelesen), `boegen/` (ein Bewertungsbogen je Arbeit).
- `paper/` Das Manuskript (noch leer).
- `abbildungen/` Die Bilder für die englische `README.md` (Startseite des GitHub-Archivs).

## Programme

| Datei | Zweck |
| --- | --- |
| `code/gaia_zugriff.py` | Holt Tabellen und Messreihen aus den Gaia-Archiven |
| `code/stichprobe.py` | Wählt die Sterne aus, die wir durchsuchen |
| `code/suche.py` | Findet Verdunkelungen in einer Messreihe |
| `code/test_kuenstlich.py` | Prüft die Suche an erfundenen Daten |
| `code/test_echt.py` | Prüft die Suche an echten Messreihen mit eingesetzten Verdunkelungen |
| `code/zusatzsuche.py` | Zusatzsuchen: Aufhellungen, Farbe, langsames Verblassen |
| `code/test_zusatz.py` | Prüft die Zusatzsuchen mit eingesetzten Signalen |
| `code/zusatz_lauf.py` | Wendet die Zusatzsuchen auf alle geladenen Sterne an (`--probe` für Sammelzahlen) |
| `code/readme_grafiken.py` | Zeichnet die Bilder für die README neu |
| `code/einrichten.bat`, `status.bat`, `stoppen.bat` | Ladeprogramm auf dem Windows-Rechner einrichten, Stand ansehen, anhalten |

## Ausführen

Einmalig: `pip install numpy scipy pandas matplotlib astropy astroquery requests`

Dann im Ordner `code`: `python stichprobe.py` und `python test_kuenstlich.py`.
