# Astropaper: Suche nach Sternen mit unerklärten Verdunkelungen

Stand: 9. Dezember 2026. Gaia DR4 ist seit 2. Dezember 2026 da, die Messreihen werden geladen.

## Ordner

- `laborbuch/` Was wir gemacht haben, in Alltagssprache. Hier zuerst lesen. Die Pläne: `analyseplan.md` (Hauptsuche), `zusatzplan.md` (Zusatzsuchen) und `regel_einzelmessungen.md` (welche Messungen zählen). Dazu `zusatzplan2.md` (fünf Zusätze, festgeschrieben am 17. Dezember). Englische Fassung jedes Eintrags unter gleichem Dateinamen in `laborbuch/en/`; das deutsche Original gilt.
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
| `code/lade_zusatzdaten.py` | Lädt Eigenbewegung, Infrarot-Katalog AllWISE und enge Nachbarsterne für die Stichprobe |
| `code/nachbarn.py`, `sammeltest.py`, `infrarot.py`, `genauigkeit.py` | Zusatzplan 2: Nachbar-Kontrolle, Sammeltest, Infrarot-Einteilung, Messgenauigkeit |
| `code/zusatz2_lauf.py` | Wendet den Zusatzplan 2 auf alle geladenen Sterne an (`--probe` für Sammelzahlen) |
| `code/kandidaten_pruefung.py` | Filterschritte 1 bis 4 des Analyseplans für die Kandidaten der eigentlichen Läufe, TESS-Abruf für Schritt 5 |
| `code/zusammenhaenge.py` | Nachträgliche Auswertung, nicht Teil der festgeschriebenen Pläne: Überschuss des Sammeltests nach Sterneigenschaften, Farbe und Zeit |
| `code/einzelansicht.py` | Schritt 5: ein Blatt je verbleibendem Kandidaten (Gaia in drei Farben, ASAS-SN), holt mit `--asassn` die ASAS-SN-Messreihen |
| `code/zeit_pruefung.py` | Nachträgliche Prüfung, nicht Teil der festgeschriebenen Pläne: Häufigkeit tiefer Einzelbesuche über die Messzeit (Enteisungen des Satelliten) |
| `code/flecken_pruefung.py` | Nachträgliche Zusatzprüfung, nicht Teil der festgeschriebenen Pläne: Sitzt der Überschuss des Sammeltests bei Sternen, die Gaia als fleckig-rotierend führt? |
| `code/test_sammel.py`, `test_zusatz2.py` | Prüfen den Zusatzplan 2 mit eingesetzten Signalen |
| `code/pruefpaket.py` | Prüfpaket für einen einzelnen Kandidaten (Umgebung, NEOWISE, weitere DR4-Zeitreihen) |
| `code/readme_grafiken.py` | Zeichnet die Bilder für die README neu |
| `code/einrichten.bat`, `status.bat`, `stoppen.bat` | Ladeprogramm auf dem Windows-Rechner einrichten, Stand ansehen, anhalten |

## Ausführen

Einmalig: `pip install numpy scipy pandas matplotlib astropy astroquery requests`

Dann im Ordner `code`: `python stichprobe.py` und `python test_kuenstlich.py`.
