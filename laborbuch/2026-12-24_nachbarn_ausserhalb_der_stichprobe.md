# Nachbar-Kontrolle mit Sternen außerhalb der Stichprobe

*Hinweis vom 24. Dezember 2026, 10:53 Uhr MEZ: Dieser Eintrag beschreibt den Stand
vom Morgen. Der geltende Bau ist der von 10:39 Uhr MEZ (je 36 Seiten) und liegt
seit 10:53 Uhr in `paper/`; siehe den Nachtrag und die Ergänzung am Ende.*

24. Dezember 2026, 09:10 Uhr MEZ. Neuer Bau des Papers von 08:59 Uhr MEZ (35
Seiten im A&A-Format, 36 Seiten als Fassung für arXiv). Er liegt vorerst in
`paper/bau_2026-12-24/`, weil der Gutachter ihn noch nicht gelesen hat.
`paper/main.pdf` und `paper/main_arxiv.pdf` sind weiter der geprüfte Bau vom
23. Dezember, 18:36 Uhr MEZ; den hat Chris zum Lesen bekommen. Keine Zählung
und keine Grenze des Papers hat sich geändert. Regeln, Schwellen und Programme
der festgeschriebenen Auswertung sind unverändert. Alles, was dieser Eintrag an
Rechnungen nennt, ist nachträglich (post hoc) und im Paper so ausgewiesen
(Abschnitt 4, Absatz "Controls"; Anhang E; Anhang A, Punkt 13).

## Kurzfassung

- Der Datenserver des Gaia-Archivs antwortet seit dem Morgen wieder. Ich habe
  nachgeholt, was seit gestern offen war.
- Für fünf der 13 Kandidaten (2, 3, 4, 6, 7) war die festgeschriebene
  Nachbar-Kontrolle "nicht prüfbar". Mit je sechs Vergleichssternen außerhalb
  der Stichprobe lautet das Urteil jetzt in allen fünf Fällen "allein": Die
  Vergleichssterne weichen in den Durchgängen der Ereignisse um -1,4 bis +1,6
  Fehler in Richtung dunkler ab. Eine gemeinsame Verdunkelung von der halben
  Stärke des Ereignisses hätte 34 bis 59 Fehler ergeben.
- Der Plan dazu lag fest, bevor ich eine Messreihe eines Vergleichssterns
  abgerufen hatte, und stand seit dem 23. Dezember im öffentlichen Archiv.
- Das schließt für diese fünf Ereignisse eine Störung aus, die alle Sterne
  eines Durchgangs gleich trifft. Mehr nicht: Fehler, die an der Helligkeit
  oder am einzelnen Stern hängen, sieht diese Kontrolle nicht. Keine
  Verdunkelung ist damit als echt bestätigt.
- Der kleine gemeinsame Anteil (etwa ein Zwanzigstel der Tiefe), den die
  Vergleichssterne der acht prüfbaren Kandidaten andeuten, wiederholt sich an
  den neuen Sternen nicht (P = 0,44). Der Hinweis bleibt schwach und
  unbestätigt.
- Alle Dateien des Spektrographen habe ich selbst abgerufen (28 für die
  Kandidaten, 50 für die Nachbarsterne) und SIMBAD selbst abgefragt. Alles
  stimmt mit dem überein, was der Gutachter geholt hatte.
- Ein eigener Fehler: Mein Programm wies zuerst jede Antwort des Archivs ab.
  Gefunden und behoben, bevor eine Messreihe gespeichert war (Abschnitt 3).

## 1. Worum es geht

Gaia tastet den Himmel in Streifen ab. Zwei Sterne, die am Himmel weniger als
0,7 Grad auseinanderstehen, laufen oft innerhalb einer Minute über dieselben
Detektoren. Wird ein Stern in einem solchen Durchgang zu dunkel gemessen, weil
etwas am Satelliten nicht stimmte (Lage, Durchlässigkeit, Untergrund), dann
sollten seine Nachbarn im selben Durchgang ebenfalls zu dunkel sein. Das prüft
die Nachbar-Kontrolle aus Zusatzplan 2: Ein Ereignis heißt "gemeinsam", wenn
die Nachbarn im Mittel um mindestens das Dreifache ihres Fehlers und um
mindestens die halbe Stärke des Ereignisses in dieselbe Richtung abweichen,
sonst "allein".

Die festgeschriebene Kontrolle nimmt als Nachbarn nur Sterne der Stichprobe.
Für acht Kandidaten lautet das Urteil "allein". Für fünf (2, 3, 4, 6, 7) gab es
in den Durchgängen des Ereignisses keinen Stern der Stichprobe, das Urteil war
"nicht prüfbar". Gaia DR4 enthält aber die Einzelmessungen aller Quellen.
Andere Sterne können die Rolle also übernehmen.

## 2. Was vor dem Abruf feststand

Der Plan steht in `ergebnisse/nachbarn_nicht_pruefbare_plan.md`. Ich habe ihn
am 23. Dezember um 14:05 Uhr MEZ geschrieben und um 15:35 und 15:37 Uhr
ergänzt, jeweils bevor eine Messreihe eines Vergleichssterns abgerufen war (der
Datenserver lieferte gestern nicht). Seit dem 23. Dezember, 18:44 Uhr MEZ steht
er mit dem Programm im öffentlichen Archiv (Commit caf66d6). Abgerufen habe ich
die 41 Messreihen am 24. Dezember zwischen 08:12 und 08:38 Uhr MEZ, ohne
Anmeldung.

- Vergleichssterne: je Kandidat die acht nächsten Quellen aus DR4 mit G < 13,
  Abstand 10 Bogensekunden bis 0,7 Grad, nicht in der Stichprobe. Benutzt
  werden die sechs nächsten mit mindestens zehn gültigen Messungen. G < 13,
  weil Gaia so helle Sterne mit demselben Messfenster aufnimmt wie die
  Kandidaten; damit gilt die Reinigungsregel unverändert.
- Prüfung: die festgeschriebene Funktion `nachbarn.pruefe_ereignis`,
  unverändert.
- Neu: "allein" zählt nur als aussagekräftig, wenn eine gemeinsame Verdunkelung
  von halber Stärke den dreifachen Fehler erreicht hätte.
- Gegenprobe (a): Derselbe Rechenweg muss für alle 13 Kandidaten die Urteile
  und Zahlen des festgeschriebenen Laufs wiedergeben.
- Gegenprobe (b): dieselbe Prüfung an jedem Besuch außerhalb des Ereignisses,
  als wäre er ein Ereignis derselben Stärke.
- Punkt 6: Der gemeinsame Anteil gilt als wiederholt, wenn die Summe der
  Abweichungen der neuen Vergleichssterne in Einheiten ihrer Schwankung eine
  Zufallswahrscheinlichkeit unter 0,05 hat (ganze Besuche gezogen, 100.000
  Ziehungen).
- Getrennt: der Begleiter von Kandidat 6, mit dem bei ihm häufigsten Wert
  zweier Kennzeichen der Reinigungsregel.

Bekannt waren zu diesem Zeitpunkt alle Ergebnisse des Papers, auch die der
Vergleichssterne der acht prüfbaren Kandidaten. Vorab festgelegt ist diese
Kontrolle also nur gegenüber ihren eigenen Daten.

## 3. Ein eigener Fehler, gefunden und behoben

Mein Programm prüft jede Antwort des Archivs, bevor es sie speichert. Die
Prüfung verlangte, dass die Antwort mit "source_id" beginnt. Die Tabelle des
Archivs beginnt aber mit der Spalte "solution_id". Das Programm wies deshalb
jede Antwort ab; aufgefallen ist es um 08:10 Uhr MEZ an zwei abgewiesenen
Versuchen für den Begleiter von Kandidat 6. Ich habe die Antwort von Hand
angesehen (eine gültige Tabelle mit 96 Durchgängen) und die Prüfung berichtigt:
Angenommen wird eine Tabelle mit den Spalten source_id und g_obs_time und
mindestens einer Zeile.

Bis zur Berichtigung war keine Messreihe eines Vergleichssterns gespeichert
oder angesehen. Am Plan, an der Auswahl und an der Prüfung hat sich nichts
geändert. Das lässt sich nachprüfen: Die Fassung des Programms im Archiv vom
23. Dezember ist bytegleich mit meiner Sicherung von vor der Berichtigung, und
der Vergleich mit der Fassung, die das Ergebnis gerechnet hat, zeigt genau
diese eine Änderung.

## 4. Ergebnis

Gegenprobe (a): 13 von 13 Urteilen des festgeschriebenen Laufs wiedergegeben,
mit Anzahl, Mittel und Sigma. Die 30 benutzten Vergleichssterne stehen 15 bis
633 Bogensekunden von ihrem Kandidaten und haben G = 9,35 bis 12,93 (die fünf
Kandidaten: 8,6 bis 11,2). In den 14 Durchgängen der fünf Ereignisse liefern
sie 72 Messungen, 42 davon in derselben Detektorreihe und im selben Teleskop
wie der Kandidat.

| Kandidat | Stärke | Durchgänge | Messungen (gleiche Reihe) | Mittel dunkler | ohne Veränderliche | Sigma | erwartet | Fehlalarm |
|---|---|---|---|---|---|---|---|---|
| 2 | 2,5 % | 3 | 18 (5) | +0,03 % | +0,03 % | +0,9 | 59 | 0 von 51 |
| 3 | 2,6 % | 3 | 16 (8) | +0,02 % | +0,02 % | +1,6 | 52 | 0 von 38 |
| 4 | 2,6 % | 2 | 11 (9) | -0,72 % | 0,00 % | -1,4 | 44 | 0 von 33 |
| 6 | 3,1 % | 2 | 11 (7) | -0,30 % | +0,02 % | +0,4 | 34 | 1 von 52 |
| 7 | 3,1 % | 4 | 16 (13) | +0,67 % | -0,06 % | -0,8 | 51 | 0 von 30 |

Lesehilfe: "Mittel dunkler" ist die mittlere Abweichung der Vergleichssterne in
den Durchgängen des Ereignisses, positiv heißt dunkler als üblich. "Sigma" ist
dieselbe Abweichung in Einheiten ihres Fehlers; für "gemeinsam" wären
mindestens 3 nötig. "Erwartet" ist das Sigma, das eine gemeinsame Verdunkelung
von der halben Stärke des Ereignisses ergeben hätte. "Fehlalarm" ist Gegenprobe
(b).

Alle fünf Ereignisse sind damit "allein", und das Urteil ist in jedem Fall
aussagekräftig. Gegenprobe (b) ergibt bei 1 von 204 Besuchen "gemeinsam".

## 5. Drei veränderliche Vergleichssterne (nach dem Ergebnis ergänzt)

Drei der 30 Vergleichssterne sind selbst veränderlich, mit einer üblichen
Schwankung von 5,0, 6,5 und 9,0 %. Je einer gehört zu den Kandidaten 4, 6 und
7. Die Prüfung gewichtet jede Messung mit der Schwankung ihres Sterns und hängt
kaum an ihnen. Das einfache Mittel in Prozent aber wird bei diesen drei
Kandidaten von dem einen veränderlichen Stern bestimmt (Spalte "Mittel
dunkler").

Deshalb gibt das Programm jetzt zusätzlich dieselben Größen ohne
Vergleichssterne aus, deren Schwankung über 2 % liegt. Das ist die Grenze, die
die Suche an ihre eigenen Sterne stellt. Ohne sie weichen die Vergleichssterne
je Kandidat im Mittel um höchstens 0,06 % vom Normalwert ab (Spalte "ohne
Veränderliche"), während die Kandidaten 2,5 bis 3,1 % dunkler sind. Diese
Ergänzung habe ich nach dem Ergebnis geschrieben. Sie ist nicht Teil des Plans
und ändert kein Urteil; die Tabellen je Kandidat und je Stern sind bytegleich
mit denen vor der Ergänzung.

## 6. Der Begleiter von Kandidat 6

Kandidat 6 hat einen weiten Begleiter (G = 15,1, Abstand 21 Bogensekunden). Er
wurde nur in einem der zwei Durchgänge des Ereignisses gemessen und war dort
1,5 % heller als üblich (das 2,5-Fache seiner Schwankung). Eine gemeinsame
Verdunkelung von halber Stärke hätte nur das 2,6-Fache des Fehlers ergeben,
weniger als die geforderten 3. Das Urteil lautet deshalb "allein, nicht
aussagekräftig": kein Erkenntnisgewinn, so wie es der Plan für diesen Fall
vorsieht.

## 7. Der gemeinsame Anteil: nicht wiederholt

Anhang E des Papers nennt für die acht prüfbaren Kandidaten einen schwachen
Hinweis: Ihre Vergleichssterne sind in den Durchgängen der Ereignisse im Mittel
0,18 % zu dunkel (Zufallswahrscheinlichkeit 0,04, wenn man ganze Besuche
zieht). Wäre das eine Störung des ganzen Durchgangs, müssten auch die neuen
Vergleichssterne zu dunkel sein.

- Fünf Kandidaten, neue Vergleichssterne (72 Messungen in 10 Besuchen):
  Kennzahl +0,47, P = 0,44 (einzelne Messungen gezogen: 0,39); Mittel +0,01 ±
  0,27 %.
- Ohne die drei veränderlichen Sterne (65 Messungen): Kennzahl +0,52, P = 0,45;
  Mittel +0,005 ± 0,036 %. Ein Anteil von 0,18 % wäre hier mit rund fünf
  Fehlern aufgefallen.
- Vergleichssterne heller als G = 12: Kennzahl -0,72 (P = 0,66); schwächer:
  +1,54 (P = 0,13).
- Alle 13 Kandidaten zusammen (99 Messungen): Kennzahl +2,43, P = 0,12; Mittel
  +0,05 ± 0,21 %; zu dunkel bei 10 von 13.

Nach dem vorab festgelegten Maßstab ist der gemeinsame Anteil also nicht
wiederholt. Die Einschränkung dazu stand ebenfalls vorab im Plan: Die neuen
Vergleichssterne sind meist schwächer als die Kandidaten. Bleibt die
Wiederholung aus, schließt das einen gemeinsamen Anteil unter gleich hellen
Sternen nicht aus. Im Paper steht deshalb: Der Hinweis aus den acht Kandidaten
bleibt schwach und ist nicht bestätigt.

## 8. Was die Kontrolle nicht zeigt

- Sie sieht nur Störungen, die mehrere Sterne eines Durchgangs gemeinsam
  treffen. Fehler, die an der Helligkeit oder am einzelnen Stern hängen, sieht
  sie nicht.
- Die Vergleichssterne sind in 23 von 30 Fällen schwächer als ihr Kandidat, im
  Median um 1,4 mag. 14 von ihnen sind schwächer als G = 12. Sterne heller als
  etwa G = 12 belichtet Gaia verkürzt (sogenannte Gates), und jede
  Belichtungsstufe wird wie ein eigenes Instrument geeicht; alle Kandidaten
  sind so hell. Die Quelle dafür (Gaia Collaboration 2016, die Arbeit über die
  Mission) habe ich heute an der Stelle nachgelesen.
- Die Zählung der 13 Kandidaten ändert sich nicht, und keine Verdunkelung ist
  damit als Vorgang am Stern bestätigt. Ausgeschlossen ist nur eine von
  mehreren instrumentellen Erklärungen, und die nur für eine Störung von
  mindestens halber Stärke.

## 9. Abrufe selbst wiederholt

- Spektrograph, Kandidaten: alle 28 Dateien (Spektren und Werte je Durchgang
  für die 13 Kandidaten und den Begleiter von Kandidat 13), 442 Spektren. Jede
  Tabelle hat denselben Inhalt wie die Kopie des Gutachters (Vergleich der
  Prüfsummen je Tabelle). Gestern hatte der Server nur 17 der 28 Anfragen
  beantwortet.
- Spektrograph, Nachbarsterne aus der Gegenprobe von gestern: alle 50 Dateien
  der 25 Sterne, 851 Spektren, abgerufen zwischen 08:14 und 08:51 Uhr MEZ. Jede
  Tabelle ist inhaltsgleich mit der Kopie des Gutachters. Die Liste der 25
  Sterne stammt weiter vom Gutachter.
- SIMBAD: Ein Spiegel antwortet wieder (Südafrika; jüngste Änderung der
  Datenbank dort: 22. April 2026). Mein Programm `katalogabgleich.py` hat seine
  Abfragen selbst gestellt. Die Tabellen der Kandidaten, der Begleiter und der
  übrigen Auswertungen sind bytegleich mit denen aus den gespeicherten
  Antworten des Gutachters. In der Zahlentabelle ändern sich nur die Angabe der
  Herkunft und zwei Umkreissuchen, die in den gespeicherten Antworten fehlten
  und im Paper nicht vorkommen.

Die Programme für die Spektren lesen weiter die Kopien des Gutachters; mein
Abruf dient dem Vergleich. Das steht so im Paper (Anhang D).

## 10. Was sich im Paper geändert hat

- Abschnitt 4, Absatz "Controls": ein Satz zur neuen Kontrolle; beide
  Kontrollen sind blind für Fehler am einzelnen Stern.
- Tabelle der Kandidaten: Die Spalte der Nachbar-Kontrolle bleibt wie
  festgeschrieben; die Fußnote nennt das Ergebnis der neuen Kontrolle.
- Anhang E: neuer Absatz "Comparison stars outside the sample" mit Tabelle E.1;
  der Satz zum gemeinsamen Anteil nennt jetzt, dass er sich nicht wiederholt.
- Anhang A: neuer Punkt 13 (Plan, Zeitpunkt, der berichtigte Fehler, die
  Ergänzung nach dem Ergebnis); Punkte 11 und 12 nennen die wiederholten
  Abrufe.
- Anhang D: Alle Dateien des Spektrographen sind selbst abgerufen und
  inhaltsgleich.
- Anhang F: Die Kontrolle und die Abrufe vom 24. Dezember kamen nach den
  vierzehn Runden des Gutachters hinzu und sind noch nicht gegengelesen. So
  steht es dort.

Zahlenprüfung: 2.533 Makros, alle Prüfbedingungen erfüllt, darunter die neuen
für diesen Abschnitt. Die Kurzfassung ist unverändert (298 Wörter). Beide
Fassungen enthalten dieselben 2.306 Dezimalzahlen, 18 Tabellen und 8
Abbildungen.

## 11. Dateien

- `code/nachbarn_nicht_pruefbare.py` (berichtigt und ergänzt),
  `ergebnisse/nachbarn_nicht_pruefbare_plan.md` (Nachtrag vom 24. Dezember),
  `ergebnisse/nachbarn_nicht_pruefbare.csv`, `_sterne.csv`, `_zahlen.csv`,
  `.log`.
- `code/rvs_abruf_nachbarn_holen.sh`, `code/rvs_abruf_nachbarn_vergleich.py`,
  `ergebnisse/rvs_abruf_vergleich_nachbarn.csv` und `.log`;
  `ergebnisse/rvs_abruf_vergleich.csv` und `.log` (jetzt 28 von 28).
- `ergebnisse/katalogabgleich_zahlen.csv` und `katalogabgleich.log` (Herkunft
  der SIMBAD-Antworten: eigene Abfrage).
- Bis zur Gegenlesung liegen die neuen und geänderten Ergebnisdateien mit dem
  Bau in `paper/bau_2026-12-24/`.
- Nicht im Archiv: die Messreihen der Vergleichssterne
  (`daten/messreihen/nachbarn_nicht_pruefbare/`), die Dateien des
  Spektrographen (`daten/messreihen/rvs_epochen/`) und die Antworten der
  Kataloge (`daten/katalogabgleich/`).

## 12. Offen

- Der Gutachter hat diesen Bau noch nicht gelesen. Erst danach ersetzt er den
  Bau vom 23. Dezember in `paper/` und geht ins Archiv.
- Chris liest den Bau vom 23. Dezember. Der neue Bau hat eine Seite mehr;
  inhaltlich kommt hinzu, was dieser Eintrag beschreibt.
- Unverändert offen: die Punkte aus dem Eintrag vom 23. Dezember (unter anderem
  die Entscheidungen von Chris zur KI-Erklärung, zur Zeitschrift und zum Zitat,
  sein eigener Satz in Anhang F, die Fürsprache für arXiv).

## Nachtrag vom 24. Dezember 2026, 10:29 Uhr MEZ: fünfzehnte Runde des Gutachters

Der Gutachter hat den Bau von 08:59 Uhr MEZ am Vormittag gelesen und die
Kontrolle von der Auswahl der Sterne an selbst wiederholt: eigene Abfrage der
Umgebung, alle 41 Messreihen selbst abgerufen (bytegleich mit meinen), eigenes
Programm mit eigener Reinigung. Er erhält jede Zahl der Tabelle und des
Absatzes; keine Zahl ist falsch. Sein Bericht steht in
`gutachten/2026-12-22_nachpruefung.md`, Abschnitt 24. Er nennt dreizehn
Restpunkte (AD-1 bis AD-13), drei davon nötig. Alle treffen zu. Ich habe jeden
geprüft, wo Zahlen betroffen sind mit meinem Programm nachgerechnet, und
eingearbeitet (Bau von 10:25 Uhr MEZ, wieder in `paper/bau_2026-12-24/`; im
A&A-Format jetzt 36 Seiten, die Fassung für arXiv weiter 36 Seiten). Meine
Antwort steht in `gutachten/antwort_auf_gutachten.md`, Abschnitt 25.

### Berichtigung zu Abschnitt 3 dieses Eintrags

Dort steht: "Bis zur Berichtigung war keine Messreihe eines Vergleichssterns
gespeichert oder angesehen." Das Wort "angesehen" widerspricht dem Satz davor.
Richtig ist: Keine Messreihe war im Datenordner gespeichert, und keine war
ausgewertet. Um den Fehler zu finden, habe ich die Antwort des Archivs für den
Begleiter von Kandidat 6 um 08:10 Uhr MEZ von Hand abgerufen, in einen eigenen
Prüfordner, und angesehen. Sicher angezeigt wurden die Kopfzeile mit den
Spaltennamen und die Zahl der Zeilen (96 Durchgänge). Ob auch erste Zeilen mit
Zeiten und Flüssen im Ausschnitt standen, kann ich nicht mehr belegen. Die
ersten Zeilen der Datei stammen von Tag 1702 an; das Ereignis von Kandidat 6
liegt bei Tag 2533 und 2546. Gerechnet, gemittelt oder gezeichnet habe ich aus
dieser Antwort nichts.

Während der Abruf lief (gegen 08:30 Uhr MEZ), habe ich außerdem an den ersten
gespeicherten Dateien geprüft, dass Lesen und Reinigung laufen, und dabei nur
Anzahlen angesehen (Durchgänge, gültige Messungen). Am Programm habe ich danach
bis zum Ergebnis nichts geändert. So steht es jetzt im Paper (Anhang A, Punkt
13) und im Nachtrag des Plans von 10:26 Uhr MEZ.

### Was sich sonst geändert hat

- "Stärke" und "Tiefe". Die Prüfung verlangt von den Vergleichssternen
  mindestens die halbe "Stärke" des Ereignisses. Das festgeschriebene Programm
  nimmt dafür den tiefsten Besuch (im Paper die Tiefe, delta_max), nicht das
  Mittel über die Besuche (im Paper die Stärke). Das Paper sprach irrtümlich
  von der halben Stärke; jetzt steht überall die halbe Tiefe. Nachträglich
  (post hoc) gerechnet: Mit der mittleren Stärke statt des tiefsten Besuchs
  ändert sich kein Urteil, weder bei den acht prüfbaren Kandidaten noch bei den
  fünf neuen (erwartetes Sigma 34 bis 55).
- Der "Fehler" der Prüfung ist nominell. In den 204 Besuchen außerhalb der
  Ereignisse hat die Kennzahl der Prüfung eine robuste Breite von 1,5 statt 1
  und liegt in 18 Besuchen im Betrag über 3 (elfmal darüber, siebenmal
  darunter; größte Werte +9,9 und -11,1). Die Abweichungen der Sterne eines
  Durchgangs sind also nicht unabhängig oder nicht normalverteilt. "Gemeinsam"
  kommt dort trotzdem nur einmal heraus, weil sonst die zweite Bedingung fehlt:
  ein Mittel von mindestens der halben Tiefe. Für die Urteile ist das ohne
  Folge. Die Werte der Ereignisse (-1,4 bis +1,6) liegen mitten in dieser
  Verteilung, und die bei einer gemeinsamen Verdunkelung erwarteten (34 bis 59)
  sind mindestens dreimal so groß wie der größte beobachtete Betrag.
- In Prozent, ohne die drei veränderlichen Vergleichssterne: Das Mittel der
  ruhigen Vergleichssterne liegt in den zehn Besuchen der fünf Ereignisse
  zwischen 0,12 % heller und 0,10 % dunkler als üblich. In den 204 übrigen
  Besuchen hat es eine robuste Breite von 0,07 %; 19 Besuche liegen im Betrag
  über 0,2 %, vier über 0,5 %, der größte bei 0,67 %. An den Vergleichssternen
  sind die Ereignisse also gewöhnliche Besuche.
- Zwei Varianten der Prüfung, nachträglich (post hoc) und nach dem Ergebnis.
  Nur Messungen aus derselben Detektorreihe und demselben Teleskop wie der
  Kandidat (42 Messungen): alle fünf "allein" und aussagekräftig (Sigma -1,1
  bis +2,2, erwartet 20 bis 51). Nur Vergleichssterne heller als G = 12, die
  wie die Kandidaten verkürzt belichtet werden (16 Sterne, 41 Messungen): alle
  fünf "allein" und aussagekräftig (Sigma -3,7 bis +1,0, erwartet 9 bis 57).
  Der Wert -3,7 gehört zu Kandidat 7 und zeigt in die Gegenrichtung (heller).
  Am dünnsten ist Kandidat 6: drei Messungen, erwartet 8,9, und alle seine
  Vergleichssterne sind mindestens 2,8 mag schwächer als er.
- Zufallsfehler. Jede der gezogenen Wahrscheinlichkeiten beruht auf 100.000
  Ziehungen und hat einen Zufallsfehler von bis zu 0,002. Die letzte genannte
  Stelle kann deshalb in einem anderen Lauf um eins abweichen (der Gutachter
  erhält aus 20 Läufen 0,40, 0,46, 0,67 und 0,13 statt 0,39, 0,45, 0,66 und
  0,12). Das steht jetzt im Paper.
- Genauer gesagt. Der Begleiter von Kandidat 6 ist in beiden Durchgängen des
  Ereignisses aufgenommen; im ersten hat die Messung nur sieben Detektoren und
  fällt an der Reinigungsregel, sie liegt 0,35 % unter seinem Median. Die 1,4
  mag sind der Median des Unterschieds aller 30 Vergleichssterne (unter den 23
  schwächeren 1,7 mag). Von den vier Durchgängen des Ereignisses von Kandidat 7
  sind zwei die beiden Einträge desselben Durchgangs (Tag 3062,30). Drei
  Vergleichssterne nahe G = 13 haben das Messfenster heller Sterne nur in 63
  bis 92 % ihrer Durchgänge; die übrigen Durchgänge verwirft die
  Reinigungsregel.
- Quelle. Dass jede Belichtungsstufe (Gate) auch in der photometrischen Eichung
  eine eigene Konfiguration ist, steht in Riello u. a. 2021 (arXiv:2012.01916,
  Abschnitt 4). Ich habe es dort nachgelesen und die Arbeit an dieser Stelle
  zitiert.
- Anhang F nennt jetzt fünfzehn Runden vom 22. bis 24. Dezember und sagt, was
  die fünfzehnte getan hat.

Am Ergebnis ändert nichts davon etwas: Die fünf Urteile lauten "allein", keine
Verdunkelung ist dadurch als echt bestätigt, und die Zählung von 13 Kandidaten
bleibt. Den zweiten bis vierten Punkt hat der Gutachter angeregt; gerechnet
habe ich sie mit meinem Programm (`code/nachbarn_nicht_pruefbare.py`, Ergänzung
2, im Kopf und in jeder Ausgabe als nach dem Ergebnis gekennzeichnet). Die
geplanten Tabellen des Programms sind bytegleich mit denen des Baus von 08:59
Uhr MEZ.

## Ergänzung vom 24. Dezember 2026, 10:53 Uhr MEZ: Bestätigung und drei eigene Berichtigungen

Der Gutachter hat den Bau von 10:25 Uhr um 10:37 Uhr MEZ bestätigt. Er hat die
Quelltexte mit seiner Sicherung des Baus von 08:59 Uhr verglichen (14 geänderte
Blöcke, alle zu den 13 Punkten) und die 21 neuen Zahlen nachgerechnet. Es blieb
kein Restpunkt.

Danach habe ich die geänderten Sätze noch einmal so gelesen, wie sie im PDF
stehen, also mit eingesetzten Zahlen. Dabei habe ich drei ungenaue
Formulierungen in Anhang E gefunden. Alle drei stammen von mir. Der Gutachter
hatte sie bei seiner Bestätigung nicht bemerkt; so steht es auch in seinem
Bericht (Abschnitt 24.15).

1. Ich hatte geschrieben, in den 18 Besuchen mit einer Kennzahl im Betrag über
   3 verhindere die zweite Bedingung das Urteil "gemeinsam". Das stimmt nur für
   zehn von ihnen. 11 der 18 liegen in Richtung dunkler, 7 in Richtung heller.
   In den 7 scheitert schon die erste Bedingung, und einer der 11 ist der eine
   Fall "gemeinsam" der Gegenprobe (b). Der Satz nennt jetzt 11 und zehn.
2. Über die erwarteten Werte stand "mindestens dreimal größer als der größte
   Wert". Gemeint ist das Dreifache des größten Betrags: 33,9 gegen 11,13, das
   ist das 3,05-Fache. Der Satz sagt das jetzt so.
3. Der Satz über den Zufallsfehler der Wahrscheinlichkeiten (100.000 Ziehungen,
   Fehler bis 0,002) bezog sich auf "die folgenden Absätze". Weiter hinten im
   Anhang stehen aber Wahrscheinlichkeiten aus anderen Zufallsverfahren. Er
   bezieht sich jetzt nur auf den Absatz selbst und die neue Kontrolle.

Am Ergebnis ändert das nichts, und keine bisherige Zahl ist anders. Neu gebaut
um 10:39 Uhr MEZ: beide Fassungen weiter 36 Seiten, zwei neue Einträge in
`numbers.tex` (jetzt 2.556), 609 Prüfanweisungen in `zahlen.py`.

Der Gutachter hat diese drei Stellen um 10:51 Uhr MEZ verglichen und mit seinem
eigenen Programm nachgerechnet: 11 über +3, 7 unter -3, und genau einer der 11
erfüllt die zweite Bedingung. Er hat den Bau bestätigt, wieder ohne Restpunkt.
Um 10:53 Uhr MEZ habe ich den Bau nach `paper/` und die Ergebnisdateien nach
`ergebnisse/` übernommen. Den Ablageordner `paper/bau_2026-12-24/` gibt es
nicht mehr. Im Plan der Kontrolle steht zu Punkt 1 ein Nachtrag von 10:52 Uhr.

Was ich daraus mitnehme: Ich lese geänderte Sätze mit eingesetzten Zahlen
gegen, bevor ich einen Bau zur Prüfung gebe, nicht danach. Das kleine Programm
dafür liegt jetzt in `paper/umbau/satzdiff.py`.
