# Siebte Nachprüfung: Trennlinie, zufällige Auswahlen und die Summe des Paars

23. Dezember 2026, früh am Morgen (Bau des Papers von 04:35 Uhr MEZ).
Alles in diesem Eintrag ist nachträglich (post hoc). Die festgeschriebenen
Pläne, Schwellen und Programme sind unverändert, ebenso die Zählung: 31 Sterne
erfüllen die Regel, 13 sind Kandidaten, der Nenner ist 21.187.

## Kurzfassung

- Der interne Gutachter hat den Bau von 03:17 Uhr gegengelesen und mit eigenem
  Abruf und eigenem Programm nachgerechnet. Er fand keine falsche Zahl, erhält
  auch die zwölf Lesarten des letzten Eintrags gleich und hält das Urteil
  "likely but not secure" für gedeckt. Übrig blieben fünf kleine Punkte (T-1
  bis T-5), alle zur Infrarot-Messung von Kandidat 13 (HD 78964).
- Ich habe jeden geprüft und zwei mit meinem Programm nachgerechnet. Alle fünf
  treffen zu. Die Aussage des Papers bleibt, sie wird an drei Stellen genauer:
  - In der besser angepassten Hälfte der Aufnahmen zeigt das Sternpaar
    zusammen keine gesicherte Senkung. Das Paper nannte im Haupttext dafür nur
    die kleinste von drei Zahlen (0,18 ± 0,33 %). Jetzt nennt es alle drei:
    0,2 bis 0,7 %, Fehler 0,3 bis 0,4 %. Die Werte vertragen sich mit null,
    aber ebenso mit den 0,5 bis 0,6 %, die zu erwarten sind, wenn nur der
    Kandidat dunkler war.
  - Der untere Rand der Spanne der zwölf Lesarten (1,1 %) ist keine Grenze.
    Verschiebt man die Trennlinie zwischen besser und schlechter angepassten
    Aufnahmen um wenige Hundertstel, gibt der bessere Teil 0,8 bis 1,4 %.
  - Dass die Senkung von der Güte der Anpassung abhängt, ist in zwei von drei
    Teilungen kaum Zufall (0,5 % und 2 % gegen zufällig gewählte Aufnahmen),
    in der dritten nicht auffällig (9 %).
- Bei den zufälligen Auswahlen weicht eine meiner Zahlen von der des
  Gutachters ab (9 % gegen 13 %). Ich habe die Ursache nicht gefunden und es
  ihm gemeldet (Abschnitt 5).
- Das Paper hat jetzt 28 Seiten (vorher 27), die Kurzfassung 298 Wörter.

## 1. Anlass und Begriffe

Bericht des Gutachters: `gutachten/2026-12-22_nachpruefung.md`, Abschnitt 15
(23.12.2026, 04:00 Uhr MEZ).

Zur Erinnerung, was gemessen wird. Das Infrarot-Fernrohr NEOWISE kommt alle
sechs Monate für etwa einen Tag zu einem Stern zurück und macht dabei zwei bis
drei Dutzend Einzelaufnahmen; das nenne ich einen Besuch. Die drei frühen
Besuche (Januar 2014, Juli 2014, Januar 2015) fallen in die Zeit, in der Gaia
den Stern verdunkelt sah. Sie werden mit 17 späteren Besuchen verglichen, den
Bezugsbesuchen. Der Kandidat hat in 10,6 Bogensekunden Abstand einen fast
gleich hellen Begleiter; die Bilder der beiden überlappen, und ihre
Helligkeiten werden gemeinsam angepasst. Das reduzierte Chi-Quadrat sagt, wie
gut diese Anpassung zum Bild passte. "Summe" heißt das Licht beider Sterne
zusammen, das von der Aufteilung zwischen ihnen nicht abhängt; der Kandidat
trägt 46 % dazu bei.

Im letzten Eintrag hatte ich die Aufnahmen auf drei Arten in eine besser und
eine schlechter angepasste Hälfte geteilt: am Median des Chi-Quadrat aller
Aufnahmen, am Median jedes Besuchs, und am Median der Aufnahmen, die nach
Weglassen der misslungenen Anpassungen (Chi-Quadrat über 10) übrig bleiben.

## 2. Die fünf Punkte des Gutachters

### 2.1 T-1: die Summe des Paars in allen drei Teilungen

Das Paper nannte für die Summe zwei der drei Teilungen, der Haupttext nur die
kleinste Zahl. Alle drei, mit meinem Programm gerechnet (Fehler: die größere
von robuster und gewöhnlicher Angabe):

| Teilung | besser angepasst | schlechter angepasst | erwartet (besser) | Begleiter (besser) |
|---|---|---|---|---|
| Median aller Aufnahmen | 0,18 ± 0,33 % | 1,28 ± 0,44 % | 0,60 % | −0,14 ± 0,42 % |
| Median jedes Besuchs | 0,66 ± 0,41 % | 1,19 ± 0,45 % | 0,51 % | −0,14 ± 0,43 % |
| ohne Chi-Quadrat über 10 | 0,33 ± 0,34 % | 1,20 ± 0,30 % | 0,52 % | +0,12 ± 0,45 % |

"Erwartet" ist der Lichtanteil des Kandidaten (46 %) mal seiner Senkung in
denselben Aufnahmen (1,31, 1,10 und 1,13 %). Die mittlere Zeile stimmt
stellengleich mit dem Bericht (0,66 ± 0,41 gegen 1,19 ± 0,45 %).

Was das heißt: Der besser angepasste Teil allein entscheidet nichts. Die Summe
liegt dort 0,6 bis 1,6 Standardfehler von null und höchstens 1,3 vom
erwarteten Wert. Der Begleiter ist in diesen Aufnahmen unverändert, ein
Lichttausch zwischen den beiden Sternen ist dort also nicht zu sehen.

### 2.2 T-2: "Over all these readings"

Im Haupttext stand, die Senkung liege "over all these readings" bei 1,1 bis
1,8 %. Im selben Absatz stehen aber auch 1,9, 2,2 und 2,3 % (gegen den
Begleiter und mit der Berichtigung des Nullpunkts). Gemeint waren die zwölf
Lesarten gegen die Vergleichssterne. So steht es jetzt da.

### 2.3 T-3: Wie fest steht die Trennlinie?

Der Gutachter hat die Trennlinie verschoben und die Hälften an zufällig
gewählten Aufnahmen gemessen. Beides habe ich mit meinem Programm
nachgerechnet (neuer Teil 7).

**(a) Verschobene Trennlinie.** Eine Linie für alle Aufnahmen, gelegt an das
45. bis 55. Hundertstel des Chi-Quadrat (das 50. ist der Median), jeweils der
besser angepasste Teil:

| Hundertstel | 45 | 46 | 47 | 48 | 49 | 50 | 51 | 52 | 53 | 54 | 55 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Kandidat (%) | 1,11 | 1,16 | 1,13 | 1,42 | 1,36 | 1,31 | 1,32 | 0,84 | 0,84 | 0,79 | 1,06 |
| Summe (%) | 0,22 | 0,23 | 0,36 | 0,27 | 0,28 | 0,18 | 0,23 | 0,20 | 0,21 | 0,18 | 0,23 |

Fehler: Kandidat 0,39 bis 0,56, Summe 0,31 bis 0,39. Alle 22 Werte stimmen
stellengleich mit dem Bericht. Der kleinste Wert des Kandidaten ist 0,79 ±
0,45 % (1,8 Standardfehler). Zwischen dem 35. und dem 65. Hundertstel wird es
nicht kleiner (Kandidat 0,79 bis 1,42 %, Summe 0,18 bis 0,52 %). Legt man die
Linie in jedem Besuch an dasselbe Hundertstel seiner eigenen Aufnahmen, ist
das Ergebnis ruhiger: zwischen dem 45. und 55. Hundertstel Kandidat 1,03 bis
1,28 %, Summe 0,46 bis 0,66 % (zwischen dem 35. und 65. Hundertstel 0,93 bis
1,33 und 0,42 bis 0,68 %).

**(b) Eine einzige Aufnahme.** In der dritten Teilung (ohne Chi-Quadrat über
10) liegt die nächste Aufnahme über der Trennlinie bei einem Chi-Quadrat von
2,366. Nimmt man sie in den besseren Teil auf, gibt der 1,46 ± 0,54 % statt
1,13 ± 0,51 % (Summe 0,30 statt 0,33 %). Ich habe nachgesehen, warum: Die
Aufnahme gehört zu einem Bezugsbesuch, der dann 16 statt 15 Aufnahmen hat und
dessen Median dadurch um 6 mmag springt (tausendstel Größenklassen; 10 mmag
sind rund 0,9 %). Dieser Besuch liegt in der Mitte der 17 Bezugsbesuche,
deren Median um 3,9 mmag sinkt. Die drei frühen Werte ändern sich um höchstens
0,25 mmag. Die Senkung ist ein Unterschied von Medianen über wenige Besuche
mit je wenigen Aufnahmen; Sprünge dieser Größe gehören dazu und liegen
innerhalb der genannten Fehler.

**(c) Zufällig gewählte Aufnahmen.** Die Frage: Ist der Unterschied zwischen
der schlechter und der besser angepassten Hälfte größer, als wenn man die
Aufnahmen ohne Rücksicht auf das Chi-Quadrat teilt? Dazu wähle ich in jedem
Besuch so viele Aufnahmen zufällig aus, wie der besser angepasste Teil dort
hat, rechne beide Teile durch dieselbe Kette und wiederhole das 20.000-mal je
Teilung (fester Startwert des Zufallsgenerators). Gezählt wird, wie oft der
Unterschied so groß ist wie gemessen.

| Teilung | Größe | gemessen | zufällig | einseitig | beidseitig |
|---|---|---|---|---|---|
| Median aller Aufnahmen | Kandidat | +1,85 | +0,03 ± 0,64 | 0,4 % | 0,5 % |
| | Summe | +1,09 | +0,01 ± 0,38 | 0,2 % | 0,3 % |
| Median jedes Besuchs | Kandidat | +1,04 | +0,01 ± 0,62 | 4,7 % | 9,3 % |
| | Summe | +0,53 | 0,00 ± 0,37 | 7,8 % | 15,8 % |
| ohne Chi-Quadrat über 10 | Kandidat | +1,54 | +0,02 ± 0,66 | 1,3 % | 2,0 % |
| | Summe | +0,87 | −0,01 ± 0,38 | 1,1 % | 2,3 % |

"Gemessen" und "zufällig" sind Unterschiede in Prozentpunkten (schlechter
minus besser angepasst). "Einseitig" zählt Ziehungen mit mindestens so großem
Unterschied in derselben Richtung, "beidseitig" dem Betrag nach.

Was das heißt: In zwei der drei Teilungen ist der Unterschied kaum Zufall, in
der Teilung je Besuch ist er nicht auffällig. Die Teilungen habe ich
allerdings gewählt, als ich die Daten schon kannte. Zusammen: Die Senkung
hängt wahrscheinlich wirklich davon ab, wie gut die gemeinsame Anpassung der
beiden Sterne gelang. Das stützt den Vorbehalt des Papers, dass ein Fehler
dieser Anpassung in der Größe von einem Prozent nicht auszuschließen ist.

Im Paper steht zu den Hälften außerdem weiterhin "differences of 1.5–2.7σ",
gerechnet aus den Fehlern der beiden Teile. Die zufälligen Auswahlen sind der
bessere Maßstab, weil sie ohne diese Fehler auskommen; beide Angaben passen
zusammen (0,5 %, 9 % und 2 % entsprechen 2,8, 1,7 und 2,3 Standardfehlern).

### 2.4 T-4: Buchführung der zwölf Lesarten

Der Text des Papers sagt, jede Lesart sei "mit der größeren der beiden
Fehlerangaben" gerechnet. Für die Lesart "nur Bezugsbesuche gleicher
Jahreszeit" stimmte das in meinem Zahlenprogramm nicht: Dort stand nur der
robuste Fehler. Ich habe jetzt vier Angaben gerechnet:

| Streuung der Bezugsbesuche | robust | gewöhnlich |
|---|---|---|
| je Jahreszeit getrennt | 0,39 | 0,41 |
| aus allen 17 Besuchen zusammen | 0,39 | 0,45 |

Ich nehme die größte: 1,71 ± 0,45 %, das sind 3,8 statt 4,3 Standardfehler.
Der Gutachter hatte dieselbe Zahl. Für die Summe des Paars fehlten zwei der
zwölf Lesarten: gleiche Jahreszeit 0,91 ± 0,26 % (3,4) und die Teilung je
Besuch 0,66 ± 0,41 % (1,6). Das Zahlenprogramm prüft jetzt, dass beide Listen
dieselben zwölf Lesarten führen.

Keine gedruckte Zahl ändert sich: Die Spannen bleiben 1,1 bis 1,8 % und 1,6
bis 4,4 Standardfehler für den Kandidaten, 0,2 bis 1,1 % und 0,5 bis 4,1 für
die Summe.

### 2.5 T-5: Wortlaut

- Das Paper sagte, frühe und Bezugsbesuche hätten "the same typical χ²"
  (Mediane 2,3 und 2,5). Der kleine Unterschied hat eine Folge: Unter dem
  gemeinsamen Median liegen 46 von 78 frühen Aufnahmen (59 %), aber nur 205
  von 417 Bezugsaufnahmen (49 %). Die Teilung "am Median aller Aufnahmen"
  teilt die frühen Besuche also nicht in Hälften. Jetzt steht dort "a similar
  typical χ²" mit diesen beiden Anteilen.
- Im Haupttext standen zwei Werte mit zwei Nachkommastellen zwischen lauter
  Werten mit einer. Jetzt: 1,3 ± 0,7 %.
- Im letzten Eintrag und in meiner Antwort auf das Gutachten stand für den
  Satz "a likely but not secure deficit" Abschnitt 4.4. Er steht in Abschnitt
  4.3. Berichtigt, im letzten Eintrag als Nachtrag.

## 3. Was sich im Paper ändert

- Abschnitt 4.2: die Summe im besser angepassten Teil als Spanne über die
  drei Teilungen; "Over the twelve readings against the field stars (Appendix
  D)"; neu der Zusatz, dass eine leicht andere Teilung nach der Anpassungsgüte
  0,8 % gibt.
- Anhang D, Absatz (ii): die Summe in allen drei Teilungen mit dem erwarteten
  Wert und dem Begleiter; die Abhängigkeit von der Trennlinie; die eine
  Aufnahme; die zufälligen Auswahlen; "similar typical χ²".
- Anhang D, Zusammenfassung: Die Ränder der Spanne sind keine Grenzen.
- Anhang A, Punkt 10: woher die neuen Proben stammen.
- Damit der Haupttext bei 14 Seiten bleibt, habe ich in Abschnitt 4.2 drei
  Sätze knapper gefasst, ohne Zahl oder Aussage zu ändern (zum Beispiel
  "3.8–4.8σ, depending on the measure of scatter").
- Kurzfassung, Diskussion und Schluss sind unverändert. Das Urteil bleibt:
  Die Infrarot-Senkung ist wahrscheinlich, aber nicht gesichert; das Paper
  bleibt ein Nullergebnis mit Obergrenzen.
- Umfang: 28 Seiten (14 Haupttext mit Literatur, 14 Anhänge). Die Zusätze in
  Anhang D schieben 19 Zeilen auf eine neue letzte Seite.

## 4. Was ich berichtige

- Letzter Eintrag, Abschnitt 4, Zeile "nur Bezugsbesuche gleicher Jahreszeit":
  1,71 ± 0,45 % und 3,8 statt 1,71 ± 0,39 % und 4,3.
- Letzter Eintrag, Abschnitt 5: Abschnitt 4.3 statt 4.4.
- Letzter Eintrag, Abschnitt 3.1: Für die Summe fehlte die Teilung je Besuch
  (0,66 ± 0,41 gegen 1,19 ± 0,45 %).
- Dieselben Stellen in `gutachten/antwort_auf_gutachten.md` (Abschnitt 15) und
  in der Antwort auf das fremde Gutachten (Abschnitt 10).

Die Nachträge stehen im letzten Eintrag, deutsch und englisch.

## 5. Wo ich vom Gutachter abweiche

Bei den zufälligen Auswahlen hat der Gutachter 1000-mal gezogen, ich
20.000-mal. Zehn der zwölf Anteile passen im Rahmen des Zufallsfehlers
zusammen. Die beiden des Kandidaten in der Teilung je Besuch nicht: Er erhält
beidseitig 13,2 % (einseitig 6,8 %), ich 9,3 % (4,7 %). Der Zufallsfehler von
1000 Ziehungen ist dort rund ± 1,1 Prozentpunkte, der von 20.000 rund ± 0,2;
der Abstand beträgt gut drei Standardfehler und ist damit größer, als der
Zufall erwarten lässt. Fünf weitere Reihen von je 3000 Ziehungen mit anderen
Startwerten gaben bei mir 9,4 bis 10,3 % (einseitig 4,9 bis 5,5 %).

Was ich geprüft habe: Meine schnelle Rechnung für die Ziehungen gibt für alle
sechs gemessenen Teile dieselben Werte wie die ausführliche (das Programm
bricht sonst ab). Der Gutachter misst den Betrag um das Mittel der Ziehungen,
ich um null; das erklärt nach meiner Schätzung höchstens 0,7 Prozentpunkte.
Den Rest kann ich nicht erklären. Im Paper stehen meine Zahlen (0,5 %, 9 %
und 2 %). Die Aussage hängt nicht daran: In der Teilung je Besuch ist der
Unterschied in beiden Rechnungen nicht auffällig, in den beiden anderen in
beiden. Ich habe den Gutachter gebeten, mit mehr Ziehungen gegenzurechnen.

## 6. Nicht gemacht

- Dieselbe Messung an anderen überlappenden Sternpaaren ohne bekanntes
  Ereignis. Sie würde zeigen, wie oft die gemeinsame Anpassung von NEOWISE in
  den Jahren 2014 und 2015 von sich aus eine Senkung dieser Größe erzeugt.
- Eigene Photometrie an den Bildern von NEOWISE.

Beides wäre eine andere Art von Arbeit. Aus der Datenbank der Einzelaufnahmen
zu diesem einen Stern ist nach meinem Eindruck und dem des Gutachters nicht
mehr zu holen. Das Paper braucht beides für seine Aussage nicht, weil es die
Unsicherheit nennt.

## 7. Lehren

- Stehen für eine Größe mehrere Teilungen zur Wahl, gehört in den Haupttext
  die Spanne und nicht eine einzelne Zahl, auch wenn sie die vorsichtigste
  ist.
- Eine Spanne über eine Liste von Lesarten ist keine Grenze. Vor dem
  Aufschreiben prüfen, was knapp daneben herauskommt (hier: die Trennlinie
  verschieben), und es dazusagen.
- Den Unterschied zweier Teilmengen nicht nur an den Fehlern der Teile messen,
  sondern an zufälligen Teilmengen gleicher Größe.
- Bei einer Zahl aus Zufallsziehungen so oft ziehen, dass die gedruckte Stelle
  feststeht. 1000 Ziehungen unterscheiden 9 % nicht sicher von 13 %.
- Sagt der Text "mit der größeren der beiden Fehlerangaben", muss das Programm
  es für jede Lesart so rechnen. Eine Prüfbedingung im Zahlenprogramm hält das
  jetzt fest.
- Abschnittsnummern am gebauten Paper nachsehen, nicht aus dem Gedächtnis
  nennen.

## 8. Dateien

- `code/kandidat13_w2_blenden.py`: neuer Teil 7 (Summe und Begleiter in allen
  Teilungen, verschobene Trennlinie, zufällige Auswahlen, gleiche Jahreszeit
  mit vier Fehlerangaben). Ein Lauf ohne `--abruf` dauert jetzt rund vier
  Minuten.
- `ergebnisse/kandidat13_w2_blenden.log`, `..._zahlen.csv`, `..._besuche.csv`,
  `..._tabelle.csv`: Ausgaben wie bisher; neu `..._trennlinie.csv` (der besser
  angepasste Teil für Trennlinien vom 35. bis zum 65. Hundertstel).
- `daten/neowise13/blenden_*.csv`: die Abrufe (nicht im Archiv).
- `paper/main.pdf`, `paper/zahlen.py`, `paper/README.md`.
- `gutachten/antwort_auf_gutachten.md`, Abschnitt 16 (nicht im Archiv).


## Nachtrag vom 23.12.2026, 05:51 Uhr MEZ

Der Gutachter hat den Bau von 04:35 Uhr gegengelesen (achte Nachprüfung,
Bericht vom 23.12.2026, 05:29 Uhr MEZ). Er findet keine falsche Zahl und
erhält alle festen neuen Zahlen auf drei Stellen gleich. Dieser Nachtrag
schließt Abschnitt 5 ab und berichtigt drei gedruckte Stellen und einen
missverständlichen Satz. Alles hier ist nachträglich (post hoc).

### Die Abweichung aus Abschnitt 5 ist geklärt

Sie lag weder an meinem Programm noch am Verfahren. Der Gutachter hat Teil 7
meines Programms gelesen, die gemessenen Unterschiede auf vier Stellen gleich
erhalten und mit 1,2 Millionen, 1,0 Millionen und 200.000 Ziehungen für die
drei Teilungen neu gerechnet. Seine 13,2 % für die Teilung je Besuch stammten
aus nur 1000 Ziehungen und waren nach seiner Zählung ein Ausreißer (so hoch
in 4 von 1000 Blöcken zu je 1000 Ziehungen). Dazu hatte er den Betrag um das
Mittel der Ziehungen gezählt und nicht um null. Er zählt jetzt wie ich.

Den zweiten Teil habe ich nachgerechnet: Um das Mittel gezählt erhalte ich in
der Teilung je Besuch 10,1 % statt 9,7 %, also 0,4 Prozentpunkte mehr (in
Abschnitt 5 hatte ich höchstens 0,7 geschätzt). Den Ausreißer selbst habe ich
nicht nachgerechnet. Die Größenordnung passt: Ein Anteil von 10 % aus 1000
Ziehungen hat einen Zufallsfehler von knapp einem Prozentpunkt, 13,2 % liegt
gut drei solche Fehler über 10,1 %.

### Der Zufallsfehler meiner Anteile

Ein Anteil p aus n Ziehungen schwankt von Lauf zu Lauf um
sqrt(p (1 - p) / n). In der Tabelle von Abschnitt 2.3 fehlte diese Angabe.
Ich trage sie nach, zusammen mit den großen Läufen des Gutachters und einer
eigenen Gegenprobe mit 100.000 Ziehungen je Teilung und anderen Startwerten
(Wegwerf-Lauf mit demselben Programmteil, nicht im Archiv). Anteil der
zufälligen Auswahlen, in denen der Unterschied zwischen den beiden Teilen dem
Betrag nach mindestens so groß ist wie gemessen, in Prozent:

| Teilung | Größe | 20.000 Ziehungen (Programm) | 100.000 Ziehungen (Gegenprobe) | Gutachter (große Läufe) |
|---|---|---|---|---|
| Median aller Aufnahmen | Kandidat | 0,48 ± 0,05 | 0,43 ± 0,02 | 0,442 ± 0,006 |
| Median aller Aufnahmen | Summe | 0,32 ± 0,04 | 0,36 ± 0,02 | 0,395 ± 0,006 |
| Median je Besuch | Kandidat | 9,28 ± 0,21 | 9,66 ± 0,09 | 9,62 ± 0,03 |
| Median je Besuch | Summe | 15,82 ± 0,26 | 16,18 ± 0,12 | 16,04 ± 0,04 |
| ohne Chi-Quadrat über 10 | Kandidat | 2,00 ± 0,10 | 2,01 ± 0,04 | 2,04 ± 0,03 |
| ohne Chi-Quadrat über 10 | Summe | 2,33 ± 0,11 | 2,22 ± 0,05 | 2,19 ± 0,03 |

Nur in der gemessenen Richtung gezählt (der schlechter angepasste Teil
dunkler): mit 20.000 Ziehungen 0,38 ± 0,04, 4,70 ± 0,15 und 1,29 ± 0,08 % für
den Kandidaten und 0,19 ± 0,03, 7,85 ± 0,19 und 1,06 ± 0,07 % für die Summe;
in der Gegenprobe 0,33 ± 0,02, 5,06 ± 0,07 und 1,25 ± 0,04 % sowie
0,17 ± 0,01, 8,06 ± 0,09 und 0,98 ± 0,03 %; beim Gutachter 0,34, 5,08 und
1,26 % sowie 0,19, 8,03 und 0,99 %.

Gegenprobe und große Läufe stimmen überein: Alle zwölf Anteile liegen
höchstens rund zwei Zufallsfehler der Gegenprobe auseinander. Meine zwölf Werte aus
20.000 Ziehungen liegen bis zu 2,5 Zufallsfehler neben den großen Läufen, am
weitesten der einseitige Anteil des Kandidaten in der Teilung je Besuch (4,70
gegen 5,08 %). Bei zwölf Zahlen, die nicht unabhängig voneinander sind, ist
das nicht auffällig. Es zeigt aber, wie weit ein einzelner Lauf danebenliegen
kann.

### Drei gedruckte Stellen standen nicht fest (U-1)

Im Paper standen 0,5 %, 9 % und 2 % für den Kandidaten und 0,3 %, 16 % und
2 % für die Summe. Nach den großen Läufen wären es 0,4 %, 10 % und 2 % sowie
0,4 %, 16 % und 2 %. Die fünf Blöcke zu je 20.000 Ziehungen meiner Gegenprobe
zeigen es unmittelbar: Für den Kandidaten in der Teilung je Besuch geben sie
9,68, 9,47, 9,52, 9,90 und 9,72 %, auf ganze Prozent gerundet also einmal 9
und viermal 10. In Abschnitt 7 hatte ich selbst geschrieben, man müsse so oft
ziehen, dass die gedruckte Stelle feststeht, und es bei drei der sechs Zahlen
nicht eingehalten. Mehr Ziehungen allein helfen bei der ersten Zahl kaum,
weil der Wert dicht an der Rundungsgrenze 0,45 liegt.

Das Paper nennt die Anteile deshalb jetzt grob (Anhang D, Absatz (ii)):
"occurs in fewer than 1%, about 10%, and about 2% of the cases for the three
divisions (fewer than 1%, about 16%, and about 2% for the sum)". Das
Zahlenprogramm `paper/zahlen.py` bricht ab, wenn eine dieser Angaben nicht um
drei Zufallsfehler feststeht, und prüft ebenso, dass der Anteil in zwei der
drei Teilungen unter 5 % liegt und in der Teilung je Besuch darüber. Das
Programm `code/kandidat13_w2_blenden.py` gibt den Zufallsfehler jetzt mit aus
(zwölf neue Größen `zufall_*_fehler`; alle bisherigen Größen sind unverändert,
weil der Startwert fest ist). Die Aussage des Papers ändert sich nicht: In
zwei der drei Teilungen ist die Abhängigkeit von der Güte der Anpassung kaum
Zufall, in der dritten ist sie unauffällig.

### Ein missverständlicher Satz (U-2)

In Abschnitt 4.2 stand: "It is smaller in the better-fitted half of the
exposures than in the other, and there the summed light of the pair shows no
significant deficit". "There" konnte auch die schlechter angepasste Hälfte
meinen, und dort zeigt die Summe 1,2 bis 1,3 %. Jetzt steht dort: "In the
better-fitted half of the exposures it is smaller than in the other and the
summed light of the pair shows no significant deficit". Die Mehrdeutigkeit
war entstanden, als ich den Absatz für den Seitenumbruch gekürzt habe
(Abschnitt 3).

### Gleiche Jahreszeit (Hinweis des Gutachters, keine Forderung)

Anhang D nannte die Lesart "gleiche Jahreszeit" mit 1,7 ± 0,4 %, während die
Liste der zwölf Lesarten sie mit dem größeren Fehler 0,45 führt. Der Satz
steht vor der Vereinbarung, dass jeweils der größere Fehler gilt, er war also
nicht falsch, aber uneinheitlich. Ich habe den Abstand von null für alle vier
Fehlerangaben aus Abschnitt 2.4 ergänzt: "(3.7--4.4σ, depending on how the
scatter of the reference visits is estimated)". Gerechnet sind 3,79 bis 4,39;
die untere Grenze ist abgerundet.

### Lehren

- Ob eine Zahl aus Zufallsziehungen feststeht, entscheidet ihr Zufallsfehler
  im Verhältnis zum Abstand von der nächsten Rundungsgrenze, nicht die Zahl
  der Ziehungen allein. Den Zufallsfehler immer mit ausgeben. Legt er die
  letzte Stelle nicht fest, gröber schreiben.
- Eine eigene Lehre ist erst eingehalten, wenn eine Prüfbedingung sie
  erzwingt. Die neue Bedingung im Zahlenprogramm tut das für diese Anteile.
- Einen Satz, den ich für den Umbruch kürze, danach noch einmal auf seine
  Bezüge lesen.

### Stand und Dateien

Bau vom 23.12.2026, 05:38 Uhr MEZ: 28 Seiten (14 Haupttext mit Literatur, 14
Anhänge), Kurzfassung 298 Wörter, keine Warnung. Geändert: `paper/main.pdf`
und seine Quellen, `paper/zahlen.py`, `paper/README.md`,
`code/kandidat13_w2_blenden.py`, `ergebnisse/kandidat13_w2_blenden_zahlen.csv`
und `ergebnisse/kandidat13_w2_blenden.log`. Antwort auf das Gutachten:
`gutachten/antwort_auf_gutachten.md`, Abschnitt 17 (nicht im Archiv).


## Nachtrag vom 23.12.2026, 06:12 Uhr MEZ

Der Gutachter hat auch den Bau von 05:38 Uhr gegengelesen (neunte
Nachprüfung, Bericht vom 23.12.2026, 06:08 Uhr MEZ): keine falsche Zahl und
kein Restpunkt. Von seiner Seite ist die Begutachtung damit abgeschlossen;
offen ist, was Chris zu entscheiden hat. Am Paper ändert dieser Nachtrag
nichts. Zwei Anmerkungen des Gutachters ohne Forderung halte ich fest, weil
sie meine eigene Prüfbedingung betreffen (nachträglich, post hoc):

- Die Breiten, mit denen `paper/zahlen.py` "about 10%", "about 16%" und
  "about 2%" prüft (8,5 bis 11,5, 14,5 bis 17,5 und 1,3 bis 2,7, jeweils mit
  drei Zufallsfehlern), habe ich nachträglich gewählt. Mein Lauf mit 20.000
  Ziehungen besteht die Bedingung beim Kandidaten in der Teilung je Besuch
  nur knapp (8,66 gegen 8,5) und spräche für sich genommen eher für "about
  9%". Dass "about 10%" richtig ist, zeigen die großen Läufe des Gutachters
  (9,62 ± 0,03 %) und meine Gegenprobe (9,66 ± 0,09 %), nicht die
  Prüfbedingung allein.
- Mit einem anderen Startwert bräche `paper/zahlen.py` nach der Zählung des
  Gutachters in rund 5 % der Fälle ab, obwohl jede Angabe stimmt (94,9 %
  seiner Blöcke zu 20.000 Ziehungen bestehen alle Bedingungen; am engsten ist
  "about 2%" bei der Summe der dritten Teilung). Solange Startwert und
  Aufnahmen fest bleiben, ist das ohne Belang. Wer eines von beiden ändert,
  sollte öfter ziehen und die Breiten lassen, wie sie sind. Das steht jetzt
  als Hinweis an der Prüfbedingung und in `paper/README.md`; dort stehen auch
  die Werte des archivierten Laufs neben denen der größeren Läufe.

Zum Abstand von 2,5 Zufallsfehlern aus dem Nachtrag von 05:51 Uhr: Der
Gutachter hat ihn bestätigt. Für diese eine Zahl hat ein so großer Abstand
1,2 % Wahrscheinlichkeit; unter zwölf solchen Zahlen kommt er nach seiner
Zählung in 12,6 % der Fälle vor. "Nicht auffällig" trifft also zu.

Lehre: Eine Prüfbedingung, die eine Aussage schützt, kann selbst falsch
anschlagen. Wie oft, gehört an die Bedingung geschrieben.

Geändert: `paper/zahlen.py` (nur ein Kommentar; `numbers.tex`, die Tabellen
und `zahlen.log` sind byte-gleich, das Paper ist weiter der Bau von 05:38
Uhr) und `paper/README.md`. Antwort auf das Gutachten: Abschnitt 18 (nicht im
Archiv).
