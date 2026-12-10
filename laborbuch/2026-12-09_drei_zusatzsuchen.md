# Laborbuch, 9. Dezember 2026: Drei Zusatzsuchen

Auftrag von Chris: die Ideen Aufhellungen, Farbe und langsames Verblassen
gründlich prüfen, auch was dazu veröffentlicht ist, dann Plan und Programme
erweitern.

## 1. Was schon veröffentlicht ist

**Wichtig für das ganze Projekt: Zwei Suchen in Gaia DR4 sind schon öffentlich.**
Beide stammen vom selben GitHub-Konto (Frostbyrne), wurden nach eigener
Angabe von einem KI-Agenten gemacht und sind bisher keine begutachteten
Arbeiten.

- *gaia-dr4-fading-stars* (Version 1.0 vom 7. Dezember 2026, mit Zenodo-DOI,
  kurze Notiz in Vorbereitung): ganzer Himmel bis G = 19, nur tiefe und lange
  Verdunkelungen (mehr als 0,3 Größenklassen, also rund 25 Prozent, ab etwa
  100 Tagen). 76 neue Sterne. Farbe: Verhältnis Blau zu Rot im Mittel 1,21,
  "überwiegend grau". Aufhellungen nur als Ausschlussgrund. Kein Trend.
- *gaia-dr4-boyajian-analogues*: 1,37 Millionen sonnenähnliche Sterne
  vorausgewählt, 20.820 Messreihen voll ausgewertet, Suche nach mehreren
  kurzen Verdunkelungen ab 5 Prozent. 7 Kandidaten, einer davon stark.
  Flache Verdunkelungen (2 mal 5 Prozent) findet sie in unter 5 Prozent der
  Fälle. Tabbys Stern selbst findet sie nicht. Kein Trend, Aufhellungen nur
  als Ausschlussgrund.

Was das für uns heißt: Die Schlagzeile "erste Dipper-Suche in DR4" ist weg.
Unser Ansatz bleibt eigenständig, weil wir eine vollständige Stichprobe naher
sonnenähnlicher Sterne nehmen, schon ab 2 Prozent suchen und eine Häufigkeit
angeben. Die drei Zusatzsuchen decken genau das ab, was beide Projekte
auslassen.

**Zu Idee 1, Aufhellungen.**
- Kurze Ausbrüche (Flares): Distefano u. a. (arXiv:2609.20417) finden in
  Gaia DR3 3.217 Flares auf 2.818 Sternen, verlangt wird "heller und blauer".
  DR4 enthält eine eigene Tabelle der Flare-Sterne. Das ist abgedeckt.
- Lange Aufhellungen ruhiger sonnenähnlicher Sterne: Dazu habe ich keine
  systematische Suche gefunden. Bekannt sind Einzelfälle, etwa der Stern, der
  2020 einen Planeten verschluckte (ZTF SLRN-2020, De u. a. 2023).

**Zu Idee 2, Farbe.**
- Bei Tabbys Stern sind die Verdunkelungen im Blauen stärker: Bodman u. a.
  (arXiv:1806.08842) messen Blau zu Nahinfrarot von 1,7 bis 3,1, Deeg u. a.
  (arXiv:1801.00720) "1,5- bis 2-mal tiefer im Blauen". Das spricht für
  feinen Staub und gegen einen festen Körper.
- Die ZTF-Suche (Tzanidakis u. a., arXiv:2508.03964) nutzt zwei Farben nur
  als Bestätigung. Die beiden DR4-Projekte oben messen ein Farbverhältnis.
  Neu wäre bei uns die Farbe für flache Ereignisse und für Trends.

**Zu Idee 3, Verblassen.**
- Tabbys Stern verblasste im Kepler-Zeitraum um rund 3 Prozent in vier
  Jahren (Montet & Simon 2016), später um 0,6 Prozent pro Jahr mit
  zwischenzeitlichen Aufhellungen (Simon u. a., arXiv:1708.07822).
- Montet u. a. (arXiv:1705.07928): Von rund 4.000 sonnenähnlichen
  Kepler-Sternen zeigen etwa 10 Prozent langsame Helligkeitsänderungen durch
  Aktivitätszyklen. Das ist der normale Hintergrund, gegen den wir suchen.
- Petz & Kochanek (arXiv:2501.14058, 2507.07174): 15 Millionen Sterne in
  ASAS-SN, 1.208 langsame Veränderliche, aber erst ab 3 Prozent pro Jahr.
  Sie schreiben selbst, dass langsamere Änderungen bessere Daten brauchen.
- Gaia DR4 hat keine Tabelle für langsame Trends.

Noch nicht gelesen (Abruf scheiterte): die DR4-Arbeit zur Sternaktivität
(arXiv:2612.02744) und die DR4-Arbeit zur Photometrie (Evans u. a. 2026).
Beide vor dem Schreiben des Papers nachholen. Einige Zahlen oben stammen aus
Zusammenfassungen und müssen vor dem Zitieren am Original geprüft werden.

## 2. Machbarkeit an den geladenen Messreihen (5.960 Sterne, nur Sammelzahlen)

- **Gaia ist für Trends erstaunlich gut.** Die Trends aller Sterne streuen
  nur um 0,036 Prozent pro Jahr. Der typische Trend liegt für G zwischen 6
  und 12 unter 0,01 Prozent pro Jahr, die Eichung wandert also kaum. Unsere
  Schwelle von 0,2 Prozent pro Jahr liegt damit rund 15-mal tiefer als die
  der ASAS-SN-Suche.
- **Tabbys Stern in DR4:** minus 0,14 Prozent pro Jahr, aber nicht stetig.
  Erste Hälfte minus 0,30, zweite Hälfte plus 0,32 Prozent pro Jahr, Blau
  stärker als Rot. Unsere Trendregel würde ihn also nicht melden.
- **Die Drei-Farben-Regel ist ein scharfer Filter.** Von 38 Verdunkelungen
  sind nur 2 in Blau und Rot sichtbar, von 76 Aufhellungen ebenfalls nur 2.
  Die meisten Anschläge der Suche gibt es also nur im Kanal G. Das spricht
  für Messeffekte. Hochgerechnet bleiben in der ganzen Stichprobe je rund
  14 Verdunkelungen und 14 Aufhellungen, vor den weiteren Filtern.
- **Trendregel:** 14 Sterne erfüllen sie (5 dunkler, 9 heller), hochgerechnet
  rund 100 in der ganzen Stichprobe. Bei keinem reicht die Messung für eine
  Farbaussage.
- Trends hängen stark an der Unruhe des Sterns: Unruhige Sterne haben
  zehnmal größere Trends als ruhige. Das passt zu Aktivitätszyklen.

## 3. Was gebaut wurde

- `code/zusatzsuche.py`: die drei Routinen. Die Schwellen der Hauptsuche
  werden nur gelesen. Kontrolle: Für alle 5.960 Sterne liefert die neue
  Routine dieselben Verdunkelungen wie `suche.py`.
- `code/test_zusatz.py`: Probelauf mit eingesetzten Signalen. Ergebnisse
  stehen im Zusatzplan.
- `code/zusatz_lauf.py`: wendet alles auf die geladenen Sterne an. Mit
  `--probe` nur Sammelzahlen. Ohne `--probe` schreibt es Tabellen, aber erst,
  wenn alle Sterne geladen sind.
- `laborbuch/zusatzplan.md`: der Zusatzplan. Chris hat ihn am selben Tag
  festgeschrieben.

## 4. Entscheidungen, die ich getroffen habe, und warum

- Trendschwelle 0,2 Prozent pro Jahr: Das ist gut das Fünffache der Streuung
  aller Sterne und entspricht rund 1 Prozent über die Messzeit.
- "Ruhig" (höchstens 0,5 Prozent Schwankung um die Trendlinie): Ohne diese
  Bedingung wären es rund 330 statt 100 Kandidaten, fast alle unruhige,
  fleckige Sterne. Tabbys Stern liegt mit 0,39 Prozent darunter.
- Farbaussage erst ab 3-fachem Fehler: Mit 2-fachem Fehler wurden graue
  Ereignisse im Probelauf zu oft als farbig eingestuft, weil Sterne von sich
  aus leicht farbig schwanken.

## 5. Nebenbei bemerkt

- Der Datenserver des Gaia-Archivs meldet heute seit dem Morgen Fehler
  (503, dann 500), auch von meiner Seite aus. Das Ladeprogramm wartet und
  versucht es alle 15 Minuten. Stand: 5.960 von 40.805 Sternen.
- Das Projekt fading-stars holt die Messreihen nicht einzeln vom Archiv,
  sondern liest gezielt Teile der großen Sammeldateien. Das könnte unseren
  Download stark beschleunigen. Prüfen.

## Offen

- Welche Warnhinweise an Einzelmessungen zum Aussortieren führen (Schritt 1
  des Analyseplans) ist noch nicht in Zahlen gefasst.

## Nachtrag am selben Tag

- **Chris hat den Zusatzplan festgeschrieben.**
- **DR4-Arbeit zur Sternaktivität gelesen** (arXiv:2612.02744). Das
  Gaia-Team veröffentlicht mit DR4 rund 17 Millionen Rotationsperioden,
  3,1 Millionen mögliche Aktivitätszyklen und 89.355 Flare-Sterne (Tabellen
  `vari_rotation_modulation` und `vari_flaring_star`). Die Zyklen sind
  Wellenlinien, die an die mittlere Helligkeit angepasst wurden. Die Autoren
  schreiben selbst, dass sie lange Zyklen nicht sicher von einem stetigen
  Trend unterscheiden können, und ihre Zyklen stimmen mit Kepler, ASAS-SN und
  ZTF nicht besser überein als der Zufall.
  Folgen für uns: Langsame Helligkeitsänderungen an sich sind nichts Neues
  mehr. Neu bleibt die Frage nach stetigen Trends bei ruhigen Sternen ohne
  Zyklus. Jeder Trendkandidat wird gegen diese Tabelle geprüft (steht schon
  im Zusatzplan unter "Aussortieren"). Die Tabelle enthält außerdem für jeden
  Stern, ob er beim Hellerwerden blauer oder röter wird. Das ist eine
  unabhängige Gegenprobe für unsere Farbmessung.
- Dieselbe Arbeit weist darauf hin, dass die Messreihen im Archiv nicht die
  Reinigungsschritte des Gaia-Teams durchlaufen haben. Die Regel für
  Warnhinweise an Einzelmessungen (Schritt 1 des Analyseplans) ist also
  wichtig und noch offen.
- **Schnellerer Download:** Die Sammeldateien liegen vermutlich auf einem
  anderen Server des Archivs, den weder meine Umgebung noch die Verbindung zu
  Chris' Rechner erreichen darf. Nicht weiterverfolgt. Der Datenserver
  meldet um 13 Uhr weiterhin Fehler.
- Die DR4-Arbeit zur Photometrie (Evans u. a. 2026) habe ich noch nicht
  gefunden.

## Nachtrag, 10. Dezember 2026: Zahlen am Original geprüft

- **Berichtigung zu Montet u. a. (arXiv:1705.07928):** Oben steht "von rund
  4.000 Sternen etwa 10 Prozent". Genau sind es 3.845 Sterne, von denen 463,
  also 12 Prozent, langsame Helligkeitsänderungen zeigen. Die Arbeit hat
  außerdem geradlinige Trends absichtlich verworfen. Sie sagt also nichts
  darüber, wie häufig stetige Trends sind.
- Die übrigen Zahlen aus Abschnitt 1 stimmen mit den Originalen überein.
  Die Liste steht in `literatur/uebersicht.md`, Abschnitt 8.
- Die DR4-Arbeit zur Photometrie (Evans u. a.) ist noch nicht erschienen.
  Die ESA kündigt sie für 2027 an.
