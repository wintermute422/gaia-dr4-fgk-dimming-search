# Astropaper: Suche nach Sternen mit unerklärten Verdunkelungen

Stand: 24. Dezember 2026. Alle Messreihen sind geladen, die Läufe mit den festgeschriebenen Regeln sind gelaufen, und das Paper liegt nach einer internen Begutachtung in überarbeiteter Fassung in `paper/` (nicht eingereicht, nicht extern begutachtet). Die Ergebnisse stehen auf der [Startseite](README.md) (englisch).

## Ordner

- `laborbuch/` Was wir gemacht haben, in Alltagssprache. Hier zuerst lesen. Die Pläne: `analyseplan.md` (Hauptsuche), `zusatzplan.md` (Zusatzsuchen) und `regel_einzelmessungen.md` (welche Messungen zählen). Dazu `zusatzplan2.md` (fünf Zusätze, festgeschrieben am 17. Dezember). Englische Fassung jedes Eintrags unter gleichem Dateinamen in `laborbuch/en/`; das deutsche Original gilt.
- `code/` Die Programme (Python).
- `ergebnisse/` Protokolle und Tabellen aller Läufe, die Einzelblätter der 13 Kandidaten.
- `daten/` Geladene Daten mit Herkunft: Stichprobe, Kataloge für die Filter, TESS-Dateien der Kandidaten (`tess/`), ASAS-SN (`asassn/`). In `daten/messreihen/` liegen alle Gaia-Messreihen: `stapel_alle.tar` (die 2.041 Stapel, wie sie vom Gaia-Archiv kamen) und `alle_messreihen.pkl` (dieselben Daten als eine Tabelle, gebaut von `code/messreihen_speicher.py` mit pandas 3.0). Messreihen und TESS-Dateien kommen nicht ins GitHub-Archiv.
- `literatur/` Gelesene Arbeiten: `uebersicht.md` (Zusammenschau, hier zuerst lesen), `leseliste.md` (wann und wie gelesen), `boegen/` (ein Bewertungsbogen je Arbeit).
- `paper/` Das Manuskript (überarbeiteter Entwurf vom 24. Dezember 2026, zum Lesen: `paper/main_arxiv.pdf`; die Zeitschrift steht noch nicht fest) samt den Programmen, die die Tabellen, die Abbildungen und die meisten Zahlen darin aus `ergebnisse/` erzeugen. Anleitung in `paper/README.md`. Die Vorlagendateien `aa.cls`, `aa.bst` und `linenoaa.sty` liegen zum Bauen hier, kommen aber wegen des Urheberrechts nicht ins GitHub-Archiv.
- `abbildungen/` Die Bilder für die englische `README.md` (Startseite des GitHub-Archivs).

## Programme

Englische, nach Zweck geordnete Übersicht: [`code/README.md`](code/README.md). Tabellen in `daten/` und `ergebnisse/` sind dort jeweils in einer eigenen `README.md` beschrieben.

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
| `code/messreihen_speicher.py`, `trefferquote.py` | Alle Messreihen als eine Tabelle; Trefferquote der ganzen Suche auf der ganzen Stichprobe (Einsetz-Test fürs Paper, Gitter nach den Läufen gewählt) |
| `code/lade_doppelsterne.py`, `sterne_filter.py`, `lade_aktivitaet.py`, `lade_tic.py` | Kataloge für alle Sterne: Doppelstern-Tabellen, Filter 1, 2 und 4 je Stern (Nenner der Häufigkeit), Aktivitätsindex, TESS-Katalog |
| `code/roh_suche.py` | Hauptsuche ohne die Regel für Einzelmessungen (Bericht fürs Paper) |
| `code/paper_daten.py`, `paper_nachtrag.py` | Zwischendaten und Zählungen fürs Paper (nachträglich) |
| `code/aktivitaet.py` | Nachträglich: Kandidaten und Sammeltest nach chromosphärischer Aktivität |
| `code/begleiter_kandidat13.py`, `neowise_begleiter13.py`, `kandidat13_farben.py` | Nachträglich: Kandidat 13 und sein Begleitstern, Infrarot, Wellenlängenabhängigkeit |
| `code/tess_kandidaten.py`, `tess_perioden.py`, `tess_nachbarn.py`, `tess_kopfzeilen.py`, `tess_kandidat12.py` | TESS-Lichtkurven der Kandidaten: Kennzahlen, Perioden, Fremdlicht, Kandidat 12 während seines Ereignisses |
| `code/neowise_kandidaten.py`, `kandidaten_hinweise.py`, `kandidaten_durchgaenge.py` | Prüfungen je Kandidat: Infrarot im Zeitverlauf, Ausreißer-Hinweise der Gaia-Auswertung, Ereignisbesuche nach Teleskop und Vergleichssterne |
| `code/katalogabgleich.py` | Nachträglich: Abgleich mit SIMBAD und VizieR (bekannte Veränderliche und Doppelsterne, weite Begleiter, veröffentlichte Spektren); Ergebnisse in `ergebnisse/katalogabgleich*` |
| `code/rvs_in_ereignissen.py`, `weite_paare_stichprobe.py`, `kandidat6_astrometrie.py` | Nachträglich: Aufnahmen von Gaias Spektrograph während der Ereignisse, Häufigkeit weiter Begleiter in der Stichprobe, Astrometrie von Kandidat 6 |
| `code/rvs_spektren_*.py`, `rvs_abruf_*` | Nachträglich: Gaias Spektren aus den Ereignissen, Gegenproben mit Nachbarsternen und über die Zeit, wiederholter Abruf; Ergebnisse in `ergebnisse/rvs_spektren_*` |
| `code/nachbarn_nicht_pruefbare.py` | Nachträglich: Nachbar-Kontrolle für fünf Kandidaten mit Vergleichssternen außerhalb der Stichprobe; Plan und Ergebnis in `ergebnisse/nachbarn_nicht_pruefbare*` |
| `code/zeit_farben.py`, `zeit_teleskope.py`, `nachbar_zeit.py`, `nachbar_abstand.py`, `doppelte_durchgaenge.py` | Nachträglich: Farbe und Teleskop-Übereinstimmung der zu dunklen frühen Besuche, Nachbar-Kontrolle nach Zeitraum und Abstand, doppelt geführte Einträge |
| `code/sammel_nachtrag.py`, `lauf_raender.py`, `lauf_trend.py` | Nachträglich: Sammeltest nach der Zeit, Läufe an den Rändern der Messzeit, Sammeltest mit Gerade oder Parabel als Bezugslinie |
| `code/gutachten_*.py`, `ereignisbesuche.py` | Nachträglich: Nachrechnungen zur internen Begutachtung des ersten Entwurfs (andere Schwellen, Zufallserwartung, Vergleich mit Gaia DR3, ausgeschlossene unruhige Sterne); Ergebnisse in `ergebnisse/gutachten/` |
| `code/unruhige_*.py` | Nachträglich: Einzelprüfung der elf tiefen Verdunkelungen unter den ausgeschlossenen unruhigen Sternen (Abruf, Kennzahlen, Bewegungsgruppen, weite Begleiter, Einordnung der tiefen Besuche, Rotationsphase); Ergebnisse in `ergebnisse/unruhige/` |
| `code/kandidaten_asassn_genauigkeit.py` | Nachträglich: Wie genau sich ein Gaia-Besuch der Kandidaten mit ASAS-SN vergleichen lässt |
| `code/fremdgutachten_pruefungen.py`, `kandidat13_w2_kalibrierung.py`, `kandidat13_w2_vergleichssterne.py`, `kandidat13_w2_blenden.py` | Nachträglich: Rechnungen zum Gutachten eines anderen KI-Systems (Rundung der Grenzen, Aktivität gegen Vergleichssterne, Infrarot-Kalibrierung bei Kandidat 13 und sein Vergleich mit acht Sternen der Umgebung, Bildgüte und Blenden) |
| `code/tabbys_stern.py` | Nachträglich: Tabbys Stern mit der festgeschriebenen Kette |
| `paper/zahlen.py`, `abbildungen.py`, `quellen/baue_bib.py`, `baue.sh` | Zahlen, Abbildungen, Literaturverzeichnis und PDF des Papers |
| `code/einrichten.bat`, `status.bat`, `stoppen.bat` | Ladeprogramm auf dem Windows-Rechner einrichten, Stand ansehen, anhalten |

## Ausführen

Einmalig: `pip install -r requirements.txt`

Dann im Ordner `code`: `python stichprobe.py` und `python test_kuenstlich.py`.

Für Läufe über alle Sterne braucht es die Messreihen. Sie liegen nicht im GitHub-Archiv und lassen sich mit `code/lade_messreihen.py` neu laden. Im Projektordner: die Stapel aus `daten/messreihen/stapel_alle.tar` in einen Ordner `daten/messreihen/` neben `code/` entpacken. Das Paper bauen: siehe `paper/README.md`.

## Lizenz

Programme: [MIT](LICENSE). Texte, Abbildungen und eigene Ergebnistabellen: [CC BY 4.0](LICENSE-CC-BY-4.0.txt), Namensnennung Christian O. Menz. Die Stildatei `openjournal.cls` (in `paper/vorlage_ojap/` und `paper/arxiv/`) stammt vom Open Journal of Astrophysics und steht unter der LaTeX Project Public License. Für die Daten von Gaia, WISE, TESS, ASAS-SN, VSX und anderen gelten die Bedingungen der jeweiligen Anbieter.
