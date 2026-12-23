# Sechste Nachprüfung: Bildgüte, Blenden und Anpassungsgüte bei Kandidat 13

23. Dezember 2026, nachts (Bau des Papers von 03:17 Uhr MEZ).
Alles in diesem Eintrag ist nachträglich (post hoc). Die festgeschriebenen
Pläne, Schwellen und Programme sind unverändert, ebenso die Zählung: 31 Sterne
erfüllen die Regel, 13 sind Kandidaten, der Nenner ist 21.187.

## Kurzfassung

- Der interne Gutachter hat den Bau von 00:33 Uhr gegengelesen und
  nachgerechnet. Er fand keine falsche Zahl und vier kleine Restpunkte (S-1
  bis S-4), alle zur Infrarot-Messung von Kandidat 13 (HD 78964). Ich habe
  jeden geprüft, zwei davon mit eigenem Abruf und eigenem Programm. Alle vier
  treffen zu.
- Zusammen mit einer weiteren Prüfung von mir machen sie die Stütze aus dem
  Infraroten schwächer, als ich sie im letzten Eintrag beschrieben habe.
  Dort stand: 1,72 ± 0,36 % dunkler, 3,8 bis 4,8 Standardfehler, im
  ungünstigsten Fall 1,3 ± 0,6 %.
- Jetzt gilt: Je nachdem, welche Aufnahmen man nimmt und worauf man bezieht,
  ist der Stern in den drei frühen Besuchen 1,1 bis 1,8 % dunkler, und das
  liegt 1,6 bis 4,4 Standardfehler von null. Keine Lesart gibt eine
  Aufhellung.
- Der wichtigste Einwand: In der besser angepassten Hälfte der Aufnahmen
  zeigt das Licht beider Sterne zusammen keine gesicherte Senkung
  (0,18 ± 0,33 %). Eine zweite Messweise ohne Profilanpassung (Blenden) gibt
  0,7 bis 1,3 % bei Fehlern von 0,3 bis 0,6 %, gegen eine langsame Drift nur
  0,1 bis 0,6 %.
- Das Paper nennt die Infrarot-Senkung jetzt "likely but not secure", also
  wahrscheinlich, aber nicht gesichert. Am Rest ändert sich nichts: Es bleibt
  ein Nullergebnis mit Obergrenzen, und ein undurchsichtiger Körper bleibt
  unwahrscheinlich und nicht ausgeschlossen.

## 1. Anlass

Der Bericht steht in `gutachten/2026-12-22_nachpruefung.md`, Abschnitt 14
(23.12., 02:26 Uhr MEZ). Der Gutachter hat die Rechnung gegen die acht
Vergleichssterne aus dem letzten Eintrag mit eigenen Abrufen stellengleich
wiederholt (1,72 ± 0,36 %) und dann weiter gefragt: Sind die frühen
Aufnahmen in irgendetwas anders als die späteren? Daraus wurden S-1 bis S-4.
S-2 und S-4 sollte ich nachrechnen, bevor etwas ins Paper kommt.

Mein Programm dafür ist `code/kandidat13_w2_blenden.py`. Es holt für den
Kandidaten, den Begleiter und die acht Vergleichssterne die Einzelaufnahmen
von NEOWISE noch einmal von IRSA, diesmal mit den Spalten für Blenden,
Bildgüte und Warnzeichen, und hängt sie an die bisher benutzten Aufnahmen
(605 von 606 des Kandidaten wiedergefunden, 612 von 612 des Begleiters). Die
Grundrechnung des letzten Eintrags gibt es unverändert wieder. Was die
Spalten bedeuten, habe ich in der Dokumentation von NEOWISE bei IRSA
nachgelesen und nicht aus dem Gedächtnis genommen.

Zur Erinnerung, worum es geht. NEOWISE hat den Himmel bei 4,6 µm (Band W2)
alle sechs Monate besucht, je Besuch rund 30 Einzelaufnahmen. Die drei
"frühen" Besuche sind Januar 2014, Juli 2014 und Januar 2015, als der Stern
bei Gaia dunkler war. Die 17 "Bezugsbesuche" liegen später. Kandidat und
Begleiter stehen 10,6 Bogensekunden auseinander, das Bild eines Sterns ist
bei WISE 6,4 Bogensekunden breit, die beiden überlappen also.

## 2. Die vier Punkte des Gutachters

### 2.1 S-1: "mindestens 3,8 Standardfehler"

Lässt man je einen der drei frühen Besuche weg, bleibt die Senkung bei 1,92,
1,63 und 1,61 %. Im Paper stand dazu "at least 3.8σ". Das gilt nur mit der
robusten Streuung der Bezugsbesuche (4,55, 3,85, 3,82). Mit der gewöhnlichen
Standardabweichung sind es 3,62, 3,06 und 3,03. Das Paper nennt jetzt beide.

### 2.2 S-3: Warnzeichen

Die Datenbank gibt jeder Messung Warnzeichen mit. Die Vergleichssterne hatte
ich so gewählt, dass sie keines tragen. Für Kandidat und Begleiter selbst
gilt das nicht: Beide tragen bei 4,6 µm das Zeichen "h" (mögliche Störung
durch den Streulichthof eines hellen Sterns), der Kandidat in 100 % der
frühen und 98 % der Bezugsaufnahmen, der Begleiter in 98 % und 98 %. Bei den
Vergleichssternen tragen höchstens 9 % der Aufnahmen irgendein Zeichen.

Das Zeichen ist früh so häufig wie später, es erzeugt die Senkung also
nicht. Es sagt aber, dass die Messungen des Paars durchweg unter Vorbehalt
stehen. Das stand nicht im Paper und steht jetzt in Anhang D. Der Gutachter
nennt für den Kandidaten im Bezug 99 %, ich erhalte 98,3 %.

### 2.3 S-2: Bildgüte

Jede Aufnahme hat eine Note für die Bildgüte (`qi_fact`): 1 heißt scharf,
0,5 heißt, die Sternbilder sind vergrößert oder länglich. Die frühen Besuche
bestehen zu 79 % aus scharfen Aufnahmen (69, 83 und 84 %), die
Bezugsbesuche nur zu 44 %. Nur 3 der 17 Bezugsbesuche erreichen den
kleinsten frühen Anteil. Früh und später vergleicht man also Ungleiches.

Zwei Proben dazu:

- Innerhalb der Bezugsbesuche ist der Kandidat in scharfen und unscharfen
  Aufnahmen gleich hell (Unterschied 0,11 ± 0,26 %). Die Mischung allein
  erzeugt die Senkung also nicht.
- Nur mit scharfen Aufnahmen ist die Senkung 0,68, 1,93 und 1,37 %, im
  Mittel 1,32 ± 0,45 % mit der robusten Streuung (3,0 Standardfehler) und
  ± 0,67 % mit der gewöhnlichen (2,0). Zwei Bezugsbesuche sind dann dunkler
  als der schwächste frühe Besuch. Erlaubt man zusätzlich eine Gerade im
  Bezugszeitraum, bleiben 1,43 ± 0,87 % (1,6 Standardfehler). Das ist die
  vorsichtigste Lesart. Die Summe beider Sterne ist mit scharfen Aufnahmen
  0,86 ± 0,39 % dunkler.

Meine Zahlen stimmen mit denen des Gutachters überein (er: 1,3 ± 0,4 %,
gewöhnlich ± 0,7; mit Gerade 1,4 ± 0,9 %).

### 2.4 S-4: Blenden statt Profilanpassung

Bisher kamen alle Helligkeiten aus der Profilanpassung: Das Programm von
WISE legt das bekannte Bild eines Punktes an den Stern an und liest daraus
die Helligkeit ab. Bei zwei überlappenden Sternen legt es zwei solche Bilder
gleichzeitig an und teilt das Licht auf beide auf. Genau diese Aufteilung
ist die Schwachstelle.

Die Datenbank enthält daneben Blendenmessungen: alles Licht in einem Kreis
um den Stern, ohne Musterbild und ohne Aufteilung. In den drei größten
Blenden (Halbmesser 19 bis 25 Bogensekunden) liegen beide Sterne zusammen,
sie enthalten 91 bis 95 % ihres Lichts. Den Nullpunkt jeder Aufnahme nehme
ich aus derselben Blende um die acht Vergleichssterne.

| Blende | Halbmesser | um den Kandidaten | um den Begleiter |
|---|---|---|---|
| 6 | 19,25″ | 0,70 ± 0,53 % | 0,86 ± 0,60 % |
| 7 | 22,0″ | 0,87 ± 0,46 % | 1,11 ± 0,50 % |
| 8 | 24,75″ | 0,83 ± 0,52 % | 1,26 ± 0,51 % |

(Fehler mit der gewöhnlichen Streuung; mit der robusten 0,32 bis 0,55 %.)

Erwartet sind 0,8 %, wenn nur der Kandidat um 1,7 % dunkler wurde, und 0,
wenn die Profilanpassung bloß Licht zwischen den beiden Bildern verschoben
hat. Das Paar ist in allen sechs Messungen dunkler, 0,7 bis 1,3 %, bei 1,3
bis 2,5 Standardfehlern. Alle sechs Werte stimmen auf zwei Stellen mit denen
des Gutachters überein.

Gegenproben:

- Jeder Vergleichsstern gegen die anderen sieben, in denselben Blenden:
  −1,06 bis +0,51 %. Einzelne ruhige Sterne streuen also um fast so viel,
  wie das Paar abweicht.
- Ohne je einen Vergleichsstern: 0,5 bis 1,3 %.
- Nur gegen Bezugsbesuche gleicher Jahreszeit: 0,8 bis 1,2 %.
- Gegen eine freie Gerade durch die Bezugsbesuche (von mir hinzugefügt):
  nur 0,1 bis 0,6 %, bei Fehlern von 0,6 bis 0,8 %. Mit dieser Lesart
  stützen die Blenden nichts.
- Fast alle Messungen in den großen Blenden tragen die Kennzeichen
  "schlechte Bildpunkte" und "weitere Quelle", beim Paar wie bei den
  Vergleichssternen. Strenger auswählen kann man deshalb nicht.
- Kleine Blenden, die die beiden Sterne trennen könnten, rauschen zu stark:
  In der kleinsten (5,5″) streut eine Einzelaufnahme um 4 %, und der
  Unterschied zwischen Kandidat und Begleiter ist −0,6 ± 1,8 %. Welcher der
  beiden Sterne dunkler war, sagen die Blenden nicht.

Die Blenden sind eine schwache Stütze, mehr nicht.

## 3. Was ich darüber hinaus geprüft habe

### 3.1 Die Güte der Profilanpassung

Der Gutachter hat in seinem Bericht eine Beobachtung notiert, aus der er
ausdrücklich keine Forderung ableitet: Die Senkung hängt davon ab, wie gut
die Profilanpassung in einer Aufnahme gelungen ist. Das Maß dafür ist das
reduzierte Chi-Quadrat der Anpassung (1 heißt: passt im Rahmen des
Rauschens; hier typisch 2 bis 3). Ich habe das nachgerechnet und bestätigt:

| Teilung der Aufnahmen | besser angepasst | schlechter angepasst |
|---|---|---|
| am Median aller Aufnahmen | 1,31 ± 0,52 % | 3,16 ± 0,63 % |
| je Besuch an dessen Median | 1,10 ± 0,39 % | 2,14 ± 0,55 % |
| ohne misslungene Anpassungen (siehe unten) | 1,13 ± 0,51 % | 2,66 ± 0,58 % |

Die Unterschiede liegen bei 1,5 bis 2,7 Standardfehlern. Für die Summe
beider Sterne gilt dasselbe: 0,18 ± 0,33 % in der besser angepassten Hälfte
gegen 1,28 ± 0,44 % in der schlechteren (ohne misslungene Anpassungen
0,33 ± 0,34 gegen 1,20 ± 0,30 %). In den Aufnahmen, denen man am ehesten
trauen würde, ist eine Senkung des Paars also nicht nachweisbar.

### 3.2 Woran der Zusammenhang hängt

Der Gutachter nennt einen Gleichlauf von −0,64 zwischen der Helligkeit des
Kandidaten innerhalb eines Besuchs und dem Chi-Quadrat (über 417
Bezugsaufnahmen): schlechtere Anpassung, hellerer Stern. Ich erhalte
dieselbe Zahl, wollte aber wissen, welche Aufnahmen sie tragen. Es sind
acht:

- In 8 der 417 Bezugsaufnahmen wurde der Kandidat ohne den Begleiter
  angepasst. Die Anpassung ist dort misslungen (Chi-Quadrat 46 bis 2071),
  und der Kandidat kommt 0,23 bis 0,59 Größenklassen zu hell heraus, weil
  ihm Licht des Begleiters zugeschlagen wird. In den 78 frühen Aufnahmen
  kommt das nicht vor.
- Ohne diese acht ist der Gleichlauf +0,03. Die Rangkorrelation aller
  Aufnahmen, die einzelne Ausreißer nicht überbewertet, ist −0,12. Die
  robuste Steigung (nach Theil und Sen) ist −12 Tausendstel Größenklassen je
  Faktor zehn im Chi-Quadrat (95 %: −21 bis −3).
- Die Senkung selbst merkt von den acht nichts, weil ich je Besuch den
  Median nehme: Ohne Aufnahmen mit Chi-Quadrat über 5, 10 und 20 ist sie
  1,69, 1,80 und 1,73 % (Summe 1,00, 0,99 und 0,89 %).

Die Zahl −0,64 beschreibt also acht misslungene Anpassungen und keinen
allgemeinen Zusammenhang. Der Unterschied zwischen den Hälften bleibt aber
auch ohne sie bestehen (dritte Zeile der Tabelle oben). Eine Ursache dafür
habe ich nicht gefunden. Das typische Chi-Quadrat ist früh und später
gleich (Mediane 2,3 und 2,5). Die schwache Steigung hat in den frühen
Besuchen das andere Vorzeichen (+18, −2 bis +40) und ist dort nicht
gesichert. Rechnet man alle Aufnahmen mit der robusten Steigung auf gleiches
Chi-Quadrat um, bleiben 1,47 ± 0,42 % (Summe 0,59 ± 0,38 %).

Zwei Vorbehalte gehören dazu. Wer nach dem Chi-Quadrat auswählt, wählt
womöglich auch nach der Helligkeit aus, keine der Hälften ist also
unverzerrt. Und es wurden hier viele Teilmengen angesehen; unter vielen
findet sich immer eine, die abweicht. Ich schließe daraus nur, dass die
Größe der Senkung von der Auswahl der Aufnahmen abhängt.

Zuerst hatte ich die Umrechnung auf gleiches Chi-Quadrat mit der
gewöhnlichen Ausgleichsgeraden gemacht (−97 Tausendstel je Faktor zehn) und
1,13 ± 0,56 % erhalten. Diese Gerade ist von den acht Aufnahmen bestimmt.
Die Zahl ist deshalb nicht im Paper.

### 3.3 Blende gegen Profilanpassung bei einzeln stehenden Sternen

Die Vergleichssterne stehen einzeln, bei ihnen sollten beide Messweisen
dasselbe geben. In den frühen Besuchen sind sie aber in den großen Blenden
0,7 bis 0,9 % heller als in der Profilanpassung, bezogen auf die
Bezugsbesuche (1,7 bis 2,5 Standardfehler). Die beiden Messweisen laufen
also um etwa so viel auseinander, wie die gesuchte Wirkung groß ist. Auch
das hat der Gutachter zuerst gesehen.

## 4. Was das für die Aussage bedeutet

Alle Lesarten der Senkung des Kandidaten gegen die acht Vergleichssterne,
je mit der größeren der beiden Fehlerangaben:

| Lesart | Senkung | Standardfehler von null |
|---|---|---|
| alle Aufnahmen | 1,72 ± 0,45 % | 3,8 |
| nur Bezugsbesuche gleicher Jahreszeit | 1,71 ± 0,39 % | 4,3 |
| freie Gerade im Bezugszeitraum | 1,26 ± 0,56 % | 2,2 |
| nur scharfe Aufnahmen | 1,32 ± 0,67 % | 2,0 |
| nur scharfe Aufnahmen, mit Gerade | 1,43 ± 0,87 % | 1,6 |
| besser angepasste Hälfte (Median aller) | 1,31 ± 0,52 % | 2,5 |
| besser angepasste Hälfte (je Besuch) | 1,10 ± 0,39 % | 2,8 |
| besser angepasste Hälfte ohne misslungene | 1,13 ± 0,51 % | 2,2 |
| auf gleiches Chi-Quadrat umgerechnet | 1,47 ± 0,42 % | 3,5 |
| ohne Chi-Quadrat über 5 | 1,69 ± 0,40 % | 4,2 |
| ohne Chi-Quadrat über 10 | 1,80 ± 0,41 % | 4,4 |
| ohne Chi-Quadrat über 20 | 1,73 ± 0,45 % | 3,8 |

Zusammen: 1,1 bis 1,8 %, 1,6 bis 4,4 Standardfehler. Die schlechter
angepassten Hälften allein geben 2,1 bis 3,2 %. Die Summe beider Sterne ist
in den entsprechenden Lesarten 0,2 bis 1,1 % dunkler (0,5 bis 4,1
Standardfehler), in den Blenden 0,7 bis 1,3 %, gegen eine Gerade 0,1 bis
0,6 %.

Was dafür spricht, dass die Senkung echt ist: Keine einzige Lesart gibt eine
Aufhellung, die Rechnung mit allen Aufnahmen liegt bei knapp vier
Standardfehlern, und Gaia selbst zeigt den Stern in denselben Jahren
dunkler. Was dagegen spricht: Die Lesarten sind nicht unabhängig, sie
benutzen dieselben Aufnahmen. Die vorsichtigeren liegen bei zwei
Standardfehlern. Das Paar als Ganzes zeigt in den besser angepassten
Aufnahmen nichts. Beide Sterne tragen ein Warnzeichen. Und die zwei
Messweisen unterscheiden sich bei ruhigen Sternen um fast ein Prozent.

Mein Urteil: Die Infrarot-Senkung ist wahrscheinlich, aber nicht gesichert.
Ein Fehler der gemeinsamen Profilanpassung zweier überlappender Sterne in
der Größe von einem Prozent lässt sich mit diesen Daten nicht ausschließen.
Der Gutachter ordnet die Senkung bei 1,3 bis 1,7 % und zwei bis knapp fünf
Standardfehlern ein. Mein unterer Rand liegt tiefer, weil ich die besser
angepassten Hälften und die Lesart "scharfe Aufnahmen mit Gerade" mitzähle.

Für die Deutung heißt das: Kandidat 13 bleibt der einzige der fünf frühen
Kandidaten mit einer Stütze von einem anderen Instrument, aber diese Stütze
ist schwächer als bisher beschrieben. Die Aussage über Flecken steht jetzt
unter der Bedingung, dass die Senkung echt ist. Das Verhältnis der
Senkungen in W2 und G ist mit scharfen Aufnahmen 0,26 ± 0,26 ohne den
Besuch vom Januar 2015 (1,8 bis 2,8 Standardfehler von 1). Ein
undurchsichtiger Körper bleibt damit unwahrscheinlich und nicht
ausgeschlossen.

## 5. Was sich im Paper ändert

- Kurzfassung: "coincides with a likely 4.6 µm deficit" (298 Wörter).
- Abschnitt 4.2: Der erste Satz sagt jetzt "appears to have been fainter in
  the infrared as well". Nach der fünften Probe stehen drei weitere
  (Bildgüte, Anpassungsgüte, Blenden), die Spanne 1,1 bis 1,8 % und 1,6 bis
  4,4 Standardfehler und das Urteil "likely but not secure".
- Tabelle der Kandidaten (Fußnote), Abschnitt 4.4, Diskussion, Grenze (v) und
  Schluss: überall "likely" oder "probably" statt einer festen Aussage. Die
  Grenze (v) nennt 1,6 bis 4,4 Standardfehler statt "about four".
- Anhang D: beide Fehlerangaben bei S-1, die Warnzeichen, drei neue Absätze
  (Bildgüte, Anpassungsgüte, Blenden) und eine Zusammenfassung.
- Anhang A, Punkt 10: Herkunft der neuen Proben.

Bau: 27 Seiten (14 Haupttext mit Literatur, 13 Anhänge), keine Warnungen.
Die Zahlen kommen aus `paper/zahlen.py` (130 neue Werte, mit
Prüfbedingungen, die den Bau abbrechen, wenn eine Aussage des Textes nicht
mehr zu den Zahlen passt).

## 6. Was ich berichtige

- Eintrag zur fünften Nachprüfung, Kurzfassung: "Die Infrarot-Senkung ist
  jetzt von einer zweiten Messung gestützt, die nicht vom Begleiter
  abhängt." Die Messung steht, aber ihre Größe und Sicherheit hängen an der
  Auswahl der Aufnahmen. Nachtrag dort.
- Derselbe Eintrag nennt 1,3 ± 0,6 % als ungünstigste Lesart. Ungünstiger
  sind 1,10 ± 0,39 % (besser angepasste Hälfte) und 1,43 ± 0,87 % (scharfe
  Aufnahmen mit Gerade, 1,6 Standardfehler).
- Eintrag vom 22.12., Kurzfassung: "Was hält: Die Infrarot-Senkung von
  Kandidat 13 selbst." Sie ist wahrscheinlich, nicht gesichert. Nachtrag
  dort.
- Der Satz des Papers "The profile fits do not distinguish the early visits"
  galt nur für das typische Chi-Quadrat. Er heißt jetzt so.

## 7. Nicht gemacht

- Eigene Photometrie an den Bildern von WISE, zum Beispiel beide Sterne mit
  festgehaltenem Abstand anpassen. Das wäre der direkte Weg, die Frage zu
  entscheiden, und ist eine Arbeit für sich.
- Eine Kontrolle an anderen überlappenden Sternpaaren ohne bekanntes
  Ereignis: Wie oft zeigt ein solches Paar in drei aufeinanderfolgenden
  Besuchen eine scheinbare Senkung dieser Größe?
- Die Messungen bei 3,4 µm (W1) habe ich für diese Proben nicht wiederholt.

## 8. Lehren

- Einen Korrelationskoeffizienten erst nennen, wenn klar ist, welche Punkte
  ihn tragen. Hier waren es 8 von 417.
- Eine Umrechnung mit einer gewöhnlichen Ausgleichsgeraden erbt deren
  Ausreißer.
- Wenn zwei Gruppen verglichen werden, zuerst prüfen, ob sie gleich
  zusammengesetzt sind (hier: Bildgüte 79 gegen 44 %).
- Bei überlappenden Sternen die Summe mit einer zweiten Messweise prüfen und
  den Nullpunkt in derselben Messweise bestimmen.
- "Gestützt" hatte ich nach einer einzigen Rechnung geschrieben. Erst die
  Gegenproben zeigen, wie viel eine Stütze trägt.

## 9. Dateien

- `code/kandidat13_w2_blenden.py`: das Programm (Teile 0 bis 6).
- `ergebnisse/kandidat13_w2_blenden.log`, `..._zahlen.csv`,
  `..._besuche.csv`, `..._tabelle.csv`: Ausgaben.
- `daten/neowise13/blenden_*.csv`: die Abrufe (nicht im Archiv; das Programm
  holt sie mit `--abruf` neu, rund acht Minuten).
- `paper/main.pdf`, `paper/zahlen.py`, `paper/README.md`.
- `gutachten/antwort_auf_gutachten.md`, Abschnitt 15 (nicht im Archiv).


## Nachtrag vom 23.12.2026, 04:45 Uhr MEZ

Die siebte Nachprüfung des Gutachters berichtigt und ergänzt diesen Eintrag
(Einzelheiten im Eintrag
`2026-12-23_siebte_nachpruefung_trennlinie_und_zufallsauswahl.md`):

- Abschnitt 4, Tabelle, Zeile "nur Bezugsbesuche gleicher Jahreszeit": Richtig
  ist 1,71 ± 0,45 % und 3,8 Standardfehler statt 1,71 ± 0,39 % und 4,3. Dort
  stand der kleinere Fehler, obwohl die Tabelle den größeren ankündigt. Die
  Spanne "1,6 bis 4,4 Standardfehler" ändert sich dadurch nicht.
- Abschnitt 5: Der Satz "a likely but not secure deficit" steht in Abschnitt
  4.3 des Papers, nicht in 4.4.
- Abschnitt 3.1: Für die Summe beider Sterne fehlte die Teilung je Besuch,
  0,66 ± 0,41 % in der besser und 1,19 ± 0,45 % in der schlechter angepassten
  Hälfte. Über alle drei Teilungen zeigt die Summe in der besseren Hälfte 0,2
  bis 0,7 % (Fehler 0,3 bis 0,4 %). Das verträgt sich mit null, aber auch mit
  den 0,5 bis 0,6 %, die zu erwarten sind, wenn nur der Kandidat dunkler war.
  Der Satz "ist eine Senkung des Paars also nicht nachweisbar" bleibt richtig,
  sagt aber nur die Hälfte.
- Kurzfassung und Abschnitt 4: Der untere Rand der Spanne (1,1 %) ist keine
  Grenze. Mit leicht verschobener Trennlinie zwischen besser und schlechter
  angepassten Aufnahmen gibt der bessere Teil 0,8 bis 1,4 %.
- Abschnitt 5: Das Paper hat seit dem Bau von 04:35 Uhr MEZ 28 Seiten.
