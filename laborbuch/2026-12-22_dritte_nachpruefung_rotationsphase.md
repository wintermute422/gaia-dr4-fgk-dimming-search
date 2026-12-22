# Dritte Nachprüfung: der "nicht bestätigte" Stern ist kein Messfehler

22. Dezember 2026, spätabends (Bau des Papers von 21:51 Uhr MEZ). Alles in
diesem Eintrag ist nachträglich (post hoc). Die festgeschriebenen Pläne,
Schwellen und Programme sind unverändert.

## Kurzfassung

- Der Eintrag zur zweiten Nachprüfung vom selben Abend nannte einen der elf
  "zu unruhigen" Sterne, Gaia DR4 3224016964521247616, "von ASAS-SN und
  NEOWISE nicht bestätigt, vermutlich ein Messfehler der frühen
  Gaia-Photometrie". Das nehme ich zurück. Der Schluss war falsch begründet.
- Der Fehler: Ich hatte einzelne Gaia-Durchgänge mit dem Median der
  ASAS-SN-Nächte in 20 Tagen Umkreis verglichen, ohne die Drehung des Sterns
  einzurechnen. Der Stern dreht sich in 3,18 Tagen und schwankt dabei um 9
  bis 13 %. Die zwei tiefen Durchgänge, die ASAS-SN abdeckt, liegen genau im
  Minimum dieser Welle. Die ASAS-SN-Nächte in ihrer Nähe liegen in anderen
  Phasen, meist in der hellen Hälfte.
- Gefunden hat das der Gutachter in seiner dritten Nachprüfung (Punkt D-1).
  Er hatte den Punkt N-2 selbst aufgebracht und nimmt ihn zurück. Ich hatte
  N-2 nachgerechnet, bestätigt und mit einer eigenen Gegenprobe noch
  verschärft. Wir haben den Fehler beide nicht bemerkt.
- Mit der Phase gerechnet bleibt ein Unterschied: Gaia hat den Stern bei den
  zwei tiefen Durchgängen 6,2 und 4,9 % dunkler als ASAS-SN (je nach Auswahl
  der Nächte 3,7 bis 10,2 %), ohne Phase waren es 10 und 16 %. Ein
  Unterschied von 3 bis 6 % besteht bei allen vier Besuchen der ersten
  ASAS-SN-Saison. Welche der beiden Durchmusterungen recht hat, sagen die
  Daten nicht. NEOWISE entscheidet es auch nicht.
- Neue Einordnung: Der Stern ist offen (Klasse O). Die elf Fälle sind jetzt
  vier monatelange Verdunkelungen, fünf Rotationsminima und zwei offene.
  Kein Fund, und kein nachgewiesener Messfehler.
- Damit entfällt das Beispiel, auf das sich die Warnung zu den frühen
  Kandidaten stützte ("ein frühes Ereignis besteht alle inneren Prüfungen und
  fehlt trotzdem in fremden Daten"). Richtig bleibt: Vier der fünf frühen
  Kandidaten (2, 9, 10, 11) haben keine unabhängige Bestätigung.
- Nebenbei (D-2): Mit der üblichen Prüfgröße ist die Rotationswelle des
  vierten Rotationssterns in der Saison seiner tiefen Besuche belegt. Jetzt
  haben vier der fünf eine belegte Welle von 9 bis 22 %.

## 1. Anlass

Der Gutachter-Thread hat den Bau von 19:25 Uhr gegengelesen. Sein Bericht
steht in `gutachten/2026-12-22_nachpruefung.md`, Abschnitt 11. N-1, N-3 bis
N-5 und meine Zusätze (b) bis (d) sind bestätigt. Vier neue Punkte:

- D-1 (inhaltlich): Der "nicht bestätigte" Stern ist sehr wahrscheinlich
  kein Messfehler. Der Vergleich rechnet die Rotationsphase nicht ein.
- D-2: Mit der erklärten Streuung als Prüfgröße ist die Welle von
  3402663135604113920 in der Saison der tiefen Besuche belegt.
- D-3: "4,2 Standardabweichungen" aus sieben Epochen ist nach Student eine
  Wahrscheinlichkeit von 0,8 %, nicht von 0,003 %.
- D-4: sieben Kleinigkeiten.

Ich habe nichts aus dem Bericht übernommen, sondern D-1 mit einem neuen
Programm des Projekts nachgerechnet (`code/unruhige_rotationsphase.py`) und
D-2 im Programm der Einordnung umgestellt (`code/unruhige_einordnung.py`).

## 2. D-1: die tiefen Durchgänge mit Rotationsphase

### 2.1 Die Durchgänge

Der Stern hat drei tiefe Besuche aus je einem Durchgang:

| Tag | Datum (UT) | G |
|---|---|---|
| 1876,826 | 20. Februar 2015, rund 19:50 Uhr | −10,0 % |
| 1905,561 | 21. März 2015, rund 13:30 Uhr | −11,5 % |
| 1928,482 | 13. April 2015, rund 11:35 Uhr | −10,6 % |

Die Abstände, 28,735 und 22,921 Tage, sind 9,03 und 7,20 Umläufe von
3,182 Tagen (9,12 und 7,27 bei 3,152 Tagen; 8,95 und 7,14 bei 3,212 Tagen).
Der erste und der zweite Durchgang liegen also in derselben Rotationsphase,
der dritte nicht. Andere Besuche innerhalb von 90 Tagen gibt es nicht.

### 2.2 Die Welle in ASAS-SN

ASAS-SN hat den Stern mit der Kamera ba in 162 Nächten gemessen, je Nacht
einmal, mit einem Fehler von rund 1,8 %. Die erste Saison reicht von Tag
1679 bis Tag 1904, endet also 1,3 Tage vor dem zweiten Durchgang. Ich habe
einen Sinus mit fester Periode von 3,182 Tagen angepasst (die Periode aus
den Saisons, siehe Eintrag zur zweiten Nachprüfung). Die Phase zähle ich in
Umläufen vom Minimum der Welle, von −0,5 bis +0,5.

| Auswahl der Nächte | Nächte | Hub | erklärt | Minimum | Phase der Durchgänge 1, 2, 3 |
|---|---|---|---|---|---|
| ganze Saison (Tag 1679 bis 1904) | 55 | 5,6 % | 39 % | −1,0 ± 0,6 % | +0,00, +0,03, +0,23 |
| ±45 Tage um Durchgang 1 (Tag 1833 bis 1904) | 16 | 9,1 % | 86 % | −3,6 ± 0,8 % | −0,03, +0,00, +0,21 |
| ±45 Tage um Durchgang 2 (Tag 1872 bis 1904) | 6 | 12,8 % | 97 % | −6,3 ± 3,9 % | −0,04, −0,01, +0,19 |
| ±20 Tage um beide (Tag 1857 bis 1904) | 7 | 11,3 % | 96 % | −5,3 ± 2,8 % | −0,06, −0,03, +0,18 |

"Hub" ist der Abstand zwischen Maximum und Minimum der Welle, "Minimum" ihr
tiefster Punkt gegen den Median der Kamera. Bei den 16 Nächten erreicht
keine von 2.000 Vertauschungen der Messwerte den erklärten Anteil. Mit
freier Periode ergeben sich 3,195 Tage, 89 % und Phasen von −0,05 und −0,06.
In Wiederholungsstichproben der Nächte liegen die ersten beiden Durchgänge
in 100 % (16 Nächte) und in 89 bis 93 % (6 Nächte) der Fälle innerhalb von
0,1 Umläufen am Minimum, der dritte in keinem.

Die Welle ändert sich im Lauf der Saison: Über alle 55 Nächte erklärt ein
Sinus nur 39 %, in den Wochen der Durchgänge 86 bis 97 %. Das ist bei
Flecken, die entstehen und vergehen, zu erwarten.

### 2.3 Wo ASAS-SN gemessen hat

Die sieben ASAS-SN-Nächte innerhalb von 20 Tagen um die zwei Durchgänge:

| Durchgang | Abstand der Nacht | Phase | ASAS-SN |
|---|---|---|---|
| Tag 1876,826 (Gaia −10,0 %, Phase −0,03) | −19,5 Tage | −0,15 | −1,1 % |
| | −4,5 Tage | −0,45 | +6,7 % |
| | −2,5 Tage | +0,18 | −3,2 % |
| | +2,5 Tage | −0,25 | +1,3 % |
| Tag 1905,561 (Gaia −11,5 %, Phase +0,00) | −7,3 Tage | −0,29 | +1,2 % |
| | −4,3 Tage | −0,35 | +4,5 % |
| | −1,3 Tage | −0,41 | +5,5 % |

Keine dieser Nächte liegt näher als 0,15 Umläufe am Minimum, vier liegen in
der hellen Hälfte der Drehung (mehr als 0,25 vom Minimum). Ihr Median ist
+0,1 % und +4,5 %. Diesen Median hatte ich mit Gaia verglichen. Zwei
aufeinander folgende Nächte unterscheiden sich um bis zu 9,9 % (Tag 1872,3
auf 1874,3).

Beim Begleiter (Gaia DR4 3224017823514705920, 34 Bogensekunden entfernt,
Periode 3,153 Tage) ist es umgekehrt. Gaia traf ihn bei +0,24 und +0,45
Umläufen von seinem Minimum, also nahe dem Maximum, und ASAS-SN maß ihn
meist nahe dem Minimum (Phasen +0,07, −0,18, +0,46, +0,04 und +0,14, +0,09,
+0,03). Deshalb hat meine Gegenprobe mit dem Verhältnis Stern zu Begleiter
den scheinbaren Widerspruch vergrößert statt geprüft.

### 2.4 Gaia minus ASAS-SN, ohne und mit Phase

"Mit Phase" heißt: Sinus an die ASAS-SN-Nächte innerhalb von 45 Tagen um
den Besuch angepasst (mindestens sechs Nächte), am Zeitpunkt des
Gaia-Durchgangs ausgewertet. Der Nullpunkt kommt aus den Besuchen nach Tag
1979. Angaben in Prozent, negativ heißt: Gaia dunkler als ASAS-SN.

| Besuch | Gaia | Stern ohne | Stern mit | Begleiter ohne | Begleiter mit | Verhältnis ohne | Verhältnis mit |
|---|---|---|---|---|---|---|---|
| Tag 1717,606 | −5,0 | −6,4 | −2,8 | −6,8 | −0,6 | +1,2 | −3,2 |
| Tag 1752,186 | −3,2 | −10,2 | −5,2 | −4,8 | −1,7 | −4,6 | −4,5 |
| Tag 1876,826 | −10,0 | −10,4 | −6,2 | +1,4 | −1,1 | −10,9 | −6,0 |
| Tag 1905,561 | −11,5 | −16,2 | −4,9 | +5,7 | −1,5 | −21,0 | −4,4 |

Zum Vergleich die Besuche nach Tag 1979: Für den Stern (10 Besuche) streut
der Unterschied mit Phase um 1,5 % (größter Betrag 3,1 %), ohne Phase um
2,1 % (3,7 %). Für den Begleiter (11 Besuche) sind es 0,9 % (1,9 %) mit und
3,7 % (6,9 %) ohne Phase. Für das Verhältnis (10 Besuche) 1,5 % (3,6 %) mit
und 3,4 % (5,5 %) ohne. Die Rechnung mit Phase ist also auch dort die
genauere, wo nichts strittig ist.

Wie fest stehen die 6,2 und 4,9 %? Mit anderen Wellen ergibt sich für die
zwei tiefen Besuche:

| Welle | Besuch 1 | Besuch 2 |
|---|---|---|
| ganze Saison (Hub 5,6 %) | −8,7 | −10,2 |
| 16 Nächte (Hub 9,1 %) | −6,2 | −7,5 |
| 16 Nächte, freie Periode 3,195 Tage | −6,3 | −7,8 |
| 6 Nächte (Hub 12,8 %) | −3,7 | −4,9 |
| 7 Nächte (Hub 11,3 %) | −4,8 | −5,9 |
| örtliche Welle, Periode 3,152 Tage | −7,6 | −6,0 |
| örtliche Welle, Periode 3,212 Tage | −6,4 | −5,5 |

Mit Phase bleiben also 3,7 bis 8,7 % und 4,9 bis 10,2 %, je nach Welle.
Auch der kleinste Wert liegt über dem größten Unterschied der späteren
Besuche (3,1 %).

Was das heißt: Der größere Teil des scheinbaren Widerspruchs war Phase. Es
bleibt ein Unterschied von 3 bis 6 % zwischen Gaia und ASAS-SN, und zwar bei
allen vier Besuchen der ersten ASAS-SN-Saison, auch bei den zwei vom Herbst
2014, die nicht tief sind. Der Begleiter stimmt mit Phase bei allen vier
Besuchen auf 1,7 % überein. Der Unterschied gehört also zum Stern, nicht zum
Durchgang. Ob Gaia den Stern in dieser Saison zu dunkel oder ASAS-SN ihn zu
hell hat, ist nicht zu entscheiden: ASAS-SN weicht in den letzten vier
Monaten 2014 bei drei Kandidaten ähnlicher Helligkeit um 5 bis 8 % von
seinem Median ab, während Gaia sie auf 1,6 % an ihrem Normalwert hat (Eintrag
zur zweiten Nachprüfung, Abschnitt 3).

### 2.5 NEOWISE mit Phase

Für NEOWISE habe ich die Einzelaufnahmen neu von IRSA geholt (272 Aufnahmen
in 21 Besuchen, anonym, nur Koordinaten). Sie geben dieselben Besuche wie die
gespeicherte Tabelle. Die Gerade von W2 gegen G aus den sieben Epochen nach
Tag 1979 hat die Steigung 0,37 ± 0,04 (Reststreuung 0,42 %, fünf
Freiheitsgrade). Ohne die Epoche mit dem tiefsten G (Tag 2086) ist sie
0,35 ± 0,08: Die Steigung hängt an dieser einen Epoche, der Wert bleibt.

Bisher hatte ich G zwischen den Gaia-Besuchen interpoliert. Im März 2015
heißt das: zwischen zwei Rotationsminima. Jetzt drei Annahmen für G zu den
Zeiten der Aufnahmen: (1) interpoliert wie bisher, (2) "Gaia mit Phase":
die Form der ASAS-SN-Welle, an die nächsten Gaia-Durchgänge gehängt,
(3) "ASAS-SN mit Phase": die Welle auf dem Niveau von ASAS-SN. Die
Wahrscheinlichkeiten sind nach Student mit fünf Freiheitsgraden gerechnet
und enthalten die Unsicherheit der Geraden (D-3).

| Epoche | gemessen W2 | Annahme | G | W2 erwartet | P |
|---|---|---|---|---|---|
| 20.9.2014 (Tag 1723,91; 11 Aufnahmen, 0,02 bis 0,29 Umläufe vom Minimum) | +0,0 ± 0,2 % | interpoliert | −4,7 % | −1,8 ± 0,5 % | 0,019 |
| | | Gaia mit Phase | −4,7 ± 0,1 % | −1,9 ± 0,5 % | 0,019 |
| | | ASAS-SN mit Phase | −1,1 ± 0,4 % | −0,5 ± 0,5 % | 0,35 |
| 7.3.2015 (Tag 1891,65; 13 Aufnahmen, 0,24 bis 0,49 Umläufe vom Minimum) | −0,6 ± 0,5 % | interpoliert | −10,8 % | −4,1 ± 0,6 % | 0,009 |
| | | Gaia mit Phase | −2,6 ± 1,5 % | −1,1 ± 0,7 % | 0,63 |
| | | ASAS-SN mit Phase | +3,6 ± 0,5 % | +1,2 ± 0,5 % | 0,051 |

Im März 2015 maß NEOWISE den Stern nahe dem Maximum seiner Drehung. Mit
Phase passt die Messung zu Gaia (P = 0,63) und schlechter zu ASAS-SN
(P = 0,05). Im September 2014 ist es umgekehrt: Sie passt zu ASAS-SN
(P = 0,35) und nicht zu Gaia (P = 0,02). NEOWISE entscheidet also nicht.
Die "4,2 Standardabweichungen" des früheren Eintrags entsprechen P = 0,009,
und sie galten einer Erwartung, die die Phase nicht kannte.

### 2.6 Gegenprobe: Herbst 2015

Nach der zweiten Enteisung stimmen alle drei überein. Gaia hat den Stern an
drei Besuchen (Tag 2075, 2107, 2127) 6 bis 10 % unter dem Normalwert
(−7,5, −6,3, −9,8 %), ASAS-SN in 20 Tagen Umkreis 7,4 bis 7,7 % unter seinem
Median (8 bis 13 Nächte), NEOWISE bei Tag 2086 um 2,8 ± 0,9 % bei 4,6 µm.
Die mittlere Helligkeit des Sterns ändert sich also wirklich um solche
Beträge. Eine Saison, in der er ein paar Prozent dunkler war, wäre nichts
Besonderes.

### 2.7 Was daraus folgt

- Die zwei prüfbaren tiefen Durchgänge sind zumindest zum großen Teil
  Rotationsminima eines Sterns mit einer Welle von 9 bis 13 %.
- Offen ist, ob der Stern Anfang 2015 zusätzlich ein paar Prozent dunkler
  war, als ASAS-SN ihn hat. Das ist der verbleibende Unterschied von 3 bis
  6 %.
- Offen ist der dritte Durchgang (13. April 2015): Er liegt 7,2 Umläufe nach
  dem zweiten, also rund 0,2 Umläufe hinter dem fortgeschriebenen Minimum,
  und weder ASAS-SN (Saison zu Ende) noch NEOWISE decken ihn ab.
- Ein Messfehler ist damit weder nachgewiesen noch ausgeschlossen. Nach der
  Regel der zweiten Nachprüfung (keine anderen Besuche innerhalb von 90
  Tagen) ist der Stern "offen", Klasse O.

Der Gutachter schreibt zu D-1 selbst: "D-1 ist eine Deutung, kein Beweis."
Dem schließe ich mich an. Seine Zahlen und meine stimmen in allem
Wesentlichen überein (Welle 9,1 % aus 16 Nächten, 13 % aus sechs; Phasen
−0,03 und 0,00; mit Phase 3 bis 8 % bei ihm, 3,7 bis 10,2 % bei mir, weil
ich die Welle der ganzen Saison mitzähle). Bei NEOWISE im März 2015 hat er
P = 0,53 für Gaia und 0,02 für ASAS-SN, ich 0,63 und 0,05: Ich nehme den
Fehler der Epoche aus der gespeicherten Tabelle (0,5 %), er einen kleineren
(0,3 %). Über ihn hinaus habe ich die Epoche vom September 2014, die zwei
Herbstbesuche mit Phase, den Begleiter mit Phase und den Herbst 2015
gerechnet. Die ersten beiden sprechen gegen eine einfache Lesart "Gaia hat
recht": Sie zeigen den Unterschied der Niveaus in der ganzen ersten Saison.

## 3. D-2: Prüfgröße des Vertauschungstests

Der Test für eine Rotationswelle nahm bisher den größten Hub im Suchbereich
der Periode als Prüfgröße. Bei wenigen Nächten kann ein Sinus mit großem Hub
entstehen, wo die Nächte die Phasen ungleich abdecken. Jetzt ist die
Prüfgröße der Anteil der Streuung, den die beste Welle erklärt, und die
beste Periode ist die mit dem größten Anteil. Die alte Prüfgröße rechnet das
Programm aus denselben Vertauschungen weiter mit; sie steht in
`einordnung_saisons.csv` und stimmt für alle 42 Saisons mit dem früheren
Lauf überein.

Das Urteil (höchstens 3 von 300 Vertauschungen) ändert sich in zwei der 42
Saisons:

| Stern | Saison | Nächte | alt | neu |
|---|---|---|---|---|
| 3402663135604113920 | Tag 1811 bis 1913 (mit den tiefen Besuchen) | 20 | 70 von 300 | 0 von 300 |
| 3224016964521247616 | Tag 2407 bis 2656 | 48 | 2 von 300 | 5 von 300 |

Die erste Änderung geht ins Paper: Die Welle von 21,9 % bei 0,418 Tagen
(71 % erklärt) ist belegt. Damit haben vier der fünf Rotationssterne in der
Saison ihrer tiefen Besuche eine belegte Welle, von 9 bis 22 %. Die zweite
Saison wird im Paper nicht verwendet. Kleine Änderungen an Hub und Periode
einzelner Saisons (die beste Periode kann eine andere sein) stehen in den
Ergebnisdateien; keine Aussage des Papers hängt daran. Die Wahl der
Prüfgröße ist nachträglich und steht in Anhang A, Punkt 9.

## 4. D-3 und D-4

- D-3: Abstände von einer Geraden durch sieben Epochen gebe ich als
  Wahrscheinlichkeit nach Student mit fünf Freiheitsgraden an, mit der Zahl
  der Epochen. Im Paper steht kein "4,2σ" mehr.
- D-4 a: Spalte A der Tabelle E.3 ist jetzt für jeden Stern gefüllt, dessen
  ASAS-SN-Saison die tiefen Besuche enthält. Neu ist "(5)" für
  3183414542727824896 (nicht belegt) und "9-13" für den zweiten offenen
  Stern (Fußnote: 6 % über die ganze Saison).
- D-4 b: Die zwei Maße für TESS sind jetzt benannt: Hub innerhalb einzelner
  Umläufe (HIP 68549: 8 bis 13 %) und Spanne zwischen dem 5. und dem 95.
  Perzentil je Sektor (die anderen vier: 2 bis 9 %).
- D-4 c: Bei 2,9 Tagen zeigt ASAS-SN eine Welle von höchstens 2,1 %, nicht
  "keine über 2 %".
- D-4 d: "in zwei der vier Saisons mit mindestens 20 Nächten", dazu der
  Hinweis, dass eine dritte knapp ist (5 von 300).
- D-4 e: Die Daten in Abschnitt 3.1 des Eintrags zur zweiten Nachprüfung
  waren falsch (21. Februar und 22. März statt 20. Februar und 21. März
  2015). Ursache: Ich hatte die Kalendertage aus auf ganze Tage gerundeten
  Tageszahlen gerechnet. Dort berichtigt.
- D-4 f: Im Protokoll der Einordnung standen die Einzelmessungen eines
  Besuchs gegen den Median aller Durchgänge, die Besuche gegen den Median
  der Besuche. Jetzt stehen beide gegen den Normalwert der Besuche. Dadurch
  ändert sich die Spanne innerhalb eines Besuchs bei drei Sternen um 0,1 bis
  0,3 Prozentpunkte (0,1 auf 0,2; 6,0 auf 5,7; 7,5 auf 7,4); die Zahlen des
  Papers (drei Sterne über 3 %, höchstens 11 %) bleiben.
- D-4 g (die Rotationswelle von 3402663135604113920 bei 4,6 µm) habe ich
  nicht gerechnet. Der Satz im Paper bleibt: Die Steigung von 0,16 ± 0,02
  ist nicht erklärt und kann durch die schnelle Drehung nach unten verzerrt
  sein.

## 5. Was sich im Paper ändert

- Kurzfassung: "four for months, five at rotational minima, two undecided".
  Der Halbsatz über den Messfehler ist gestrichen (286 Wörter).
- 4.2 (Kandidat 13): Der Verweis auf das frühe Ereignis, dem ASAS-SN und
  NEOWISE widersprächen, ist gestrichen. Dass DR3 und der glatte Verlauf
  einen Fehler am einzelnen Stern nicht streng ausschließen, steht weiter
  da, jetzt mit der Begründung, dass alle diese Prüfungen an denselben
  Durchgängen hängen.
- 4.3: Vier der fünf frühen Kandidaten haben keine unabhängige Bestätigung,
  weil drei Farben, DR3 und Nachbarstern alles Prüfungen innerhalb von Gaia
  sind und ASAS-SN für so helle Sterne zu ungenau ist. Das Beispiel eines
  nachweislich falschen frühen Ereignisses gibt es nicht mehr.
- 4.7, 5.2, Schluss: zwei offene Fälle statt einem offenen und einem nicht
  bestätigten. Die Aussagen über Farbe, Infrarot, Aktivität und Jugend
  gelten jetzt für alle elf (zehn von elf sehr aktiv, sieben mit Hinweis auf
  Jugend oder engen Begleiter, sieben mit W2/G von 0,25 bis 0,39).
- Schluss, letzter Punkt: statt des Beispiels die Lehre, dass man einzelne
  Gaia-Durchgänge eines rotierenden Sterns nur mit Rotationsphase mit
  lückenhaften Messungen vom Boden vergleichen kann (ohne Phase 10 bis 16 %,
  mit Phase 5 bis 6 %).
- Anhang A, Punkt 9: die dritte Nachprüfung, das Rotationsmodell und die
  geänderte Prüfgröße als nachträgliche Festlegungen, mit dem Hinweis, dass
  eine frühere Fassung des Papers den Stern "probably instrumental" nannte.
- Anhang E: neuer Absatz über den Stern (ersetzt "The case that is not
  confirmed"), Tabelle E.3 mit Klasse O, Spalte A und zwei Fußnoten.

Bau von 21:51 Uhr MEZ: 24 Seiten, keine Warnungen, Kurzfassung 286 Wörter.

## 6. Was ich zurücknehme

- Eintrag zur zweiten Nachprüfung, Kurzfassung und Abschnitt 3: das Urteil
  "nicht bestätigt, vermutlich Messfehler" und meinen Zusatz (a), das
  Verhältnis Stern zu Begleiter weiche um 12 und 21 % ab und hänge nicht an
  Nullpunkten. Das Verhältnis hängt nicht an Nullpunkten, aber an den
  Phasen beider Sterne, und die lagen entgegengesetzt.
- Die Nachträge von 19:14 Uhr in den Einträgen
  `2026-12-22_nachpruefung_und_einbau_der_elf.md` und
  `2026-12-22_unruhige_elf_einzelpruefung.md`, soweit sie dasselbe sagen.
- Meine Nachricht an Chris von 19:30 Uhr ("vermutlich ein früher Messfehler
  von Gaia, der alle internen Prüfungen besteht"). Berichtigt am selben
  Abend.
- Der Bau von 19:25 Uhr, der seit dem Abend im öffentlichen Archiv liegt,
  enthält die zurückgenommene Aussage an mehreren Stellen (Kurzfassung, 4.2,
  4.3, 4.7, 5.2, Schluss, Anhang E). Der Archiv-Thread ist verständigt.

## 7. Lehren

- Einzelne Gaia-Durchgänge eines rotierenden Sterns nie mit Mitteln oder
  Medianen fremder Messungen vergleichen, ohne die Rotationsphase
  einzurechnen. Das gilt auch für Erwartungen, die zwischen Gaia-Besuchen
  interpoliert sind.
- Eine Gegenprobe mit einem Vergleichsstern hilft nur, wenn der
  Vergleichsstern selbst ruhig ist. Dieser Begleiter schwankt um 7 %.
- Kalendertage aus der genauen Tageszahl rechnen, nicht aus der gerundeten.
- Schreiber und Gutachter sind dasselbe Modell. Wir haben den Fehler beide
  übersehen, bis der Gutachter jede Zahl seines Berichts noch einmal gegen
  die Protokolle hielt. Ein Fachleser bleibt nötig.

## 8. Nicht geprüft

- Ob der dritte Durchgang zu einer Welle passt: Dafür fehlen Messungen.
- Woher der Unterschied der Niveaus in der ersten ASAS-SN-Saison kommt.
- Ob es unter den Kandidaten oder den übrigen ausgeschlossenen Sternen
  frühe Ereignisse gibt, die nachweislich falsch sind. Ich kenne keines.
- D-4 g (siehe oben).

## 9. Dateien

- `code/unruhige_rotationsphase.py` (neu): Aufruf aus `code/` mit
  `python3 unruhige_rotationsphase.py [--abruf]`. Ausgaben:
  `ergebnisse/unruhige/rotationsphase.log` und `rotationsphase_zahlen.csv`.
  Die Einzelaufnahmen von NEOWISE liegen in
  `daten/unruhige/neowise/aufnahmen_3224016964521247616.csv` (fremde
  Messreihe, nicht im Archiv; `--abruf` holt sie neu).
- `code/unruhige_einordnung.py` (geändert: Prüfgröße, Nullpunkt der
  Einzelmessungen im Protokoll, Hinweis zu Teil 2), dazu neu geschrieben
  `ergebnisse/unruhige/einordnung.csv`, `einordnung_saisons.csv` (vier neue
  Spalten), `einordnung_zahlen.csv`, `einordnung.log`.
- `paper/zahlen.py`, `paper/numbers.tex`, `paper/tab/toovariable.tex`,
  `paper/main.tex`, `paper/main.pdf`.
- Bericht des Gutachters: `gutachten/2026-12-22_nachpruefung.md`,
  Abschnitt 11. Meine Antwort: `gutachten/antwort_auf_gutachten.md`,
  Abschnitt 12.

## Nachtrag vom 22.12.2026, 23:10 Uhr MEZ

Vier Ergänzungen aus der vierten Nachprüfung des Gutachters:

1. Abschnitt 2.1, "drei tiefe Besuche aus je einem Durchgang": Der erste
   Besuch besteht aus zwei Durchgängen. Tag 1876,7516 (Gesichtsfeld 1): G
   −9,70 %, BP −11,80 %, RP −4,31 %, von der Reinigung verworfen. Tag
   1876,8256 (Gesichtsfeld 2): −10,04 %, −11,96 %, −8,49 %, gültig. Zusammen
   −9,87 %. Zwei Gesichtsfelder mit gleicher Tiefe sprechen gegen einen
   Ausreißer eines einzelnen Durchgangs.
2. Abschnitt 2.4: Die vier Unterschiede "mit Phase" haben Unsicherheiten von
   2,0, 1,9, 1,7 und 4,2 %. Das gewichtete Mittel ist −4,9 ± 1,2 % für den
   Stern und −1,2 ± 0,7 % für den Begleiter.
3. Der Vergleich setzt G gleich V. V schwankt bei diesem Stern 1,18-mal so
   stark. Mit Umrechnung wird der Unterschied größer: −5,6 ± 1,2 %.
4. "In mindestens 88 % der Stichproben" gilt für die feste Periode. Mit
   freier Periode liegen beide Durchgänge in 80 % der Stichproben innerhalb
   von 0,1 Umläufen am Minimum, in 97 % innerhalb von 0,2. Im Herbst 2014
   erklärt die Welle nur 37 und 29 % der Streuung der Nächte.

Der Stern bleibt offen.

Maßgeblich ist der Eintrag
`2026-12-22_fremdes_gutachten_und_vierte_nachpruefung.md`.
