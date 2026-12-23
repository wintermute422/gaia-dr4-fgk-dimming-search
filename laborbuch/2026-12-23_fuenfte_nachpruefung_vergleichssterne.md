# Fünfte Nachprüfung: Kandidat 13 gegen Vergleichssterne, sechs kleine Berichtigungen

23. Dezember 2026, kurz nach Mitternacht (Bau des Papers von 00:33 Uhr MEZ).
Alles in diesem Eintrag ist nachträglich (post hoc). Die festgeschriebenen
Pläne, Schwellen und Programme sind unverändert, ebenso die Zählung: 31 Sterne
erfüllen die Regel, 13 sind Kandidaten, der Nenner ist 21.187.

## Kurzfassung

- Der interne Gutachter hat den Bau von 23:10 Uhr gegengelesen und mit
  eigenen Programmen nachgerechnet. Er fand keine falsche Zahl und sechs
  kleine Restpunkte (V-1 bis V-6). Ich habe jeden geprüft, alle sechs
  treffen zu.
- Fünf davon sind Wortlaut, Rundung und eine Zählung. Beim Nachsehen habe
  ich zwei weitere Stellen derselben Art gefunden und mit berichtigt.
- Der sechste ist eine neue Messung: die Infrarot-Senkung von Kandidat 13
  (HD 78964) gegen acht Vergleichssterne der Umgebung statt gegen seinen
  Begleiter. Der Gutachter hat sie zuerst gerechnet, ich habe sie mit einem
  eigenen Programm und eigenen Abrufen wiederholt. Ergebnis: In den drei
  frühen Besuchen ist der Stern 1,72 ± 0,36 % dunkler als später (4,8
  Standardfehler; 3,8 mit der gewöhnlichen statt der robusten Streuung).
- Die ungünstigste ehrliche Lesart steht jetzt mit im Paper: Erlaubt man dem
  Stern im Bezugszeitraum eine langsame, gleichmäßige Änderung, bleiben
  1,3 ± 0,6 % (2,2 Standardfehler).
- Was das bedeutet: Die Infrarot-Senkung ist jetzt von einer zweiten Messung
  gestützt, die nicht vom Begleiter abhängt. An der Aussage über die Ursache
  ändert das nichts. Ein undurchsichtiger Körper bleibt unwahrscheinlich und
  nicht ausgeschlossen, und das Paper bleibt ein Nullergebnis mit
  Obergrenzen.
- Meine Einordnung des fremden Gutachtens war zu günstig gezählt: Von den 27
  Punkten waren 10 umgesetzt und 14 zum Teil, nicht 12 und 12. Mit der
  neuen Messung sind es jetzt 11 und 13.

## 1. Anlass

Der Bericht steht in `gutachten/2026-12-22_nachpruefung.md`, Abschnitt 13
(23.12., 00:05 Uhr MEZ). Der Gutachter hat alle geänderten Stellen des Baus
von 23:10 Uhr gelesen und die neuen Zahlen selbst nachgerechnet: die Grenzen,
die Aktivität, die elf ausgeschlossenen Sterne, die Trends, den Sammeltest
und Kandidat 13 im Infraroten aus einem eigenen Abruf. Alles stimmt überein.
Die Restpunkte E-1 bis E-5 der vierten Nachprüfung stehen richtig im Paper.

## 2. Fünf kleine Berichtigungen und zwei eigene Funde

| Punkt | Stelle | Was dort stand | Was stimmt |
|---|---|---|---|
| V-1 | 4.5 | Anteil 0,32, wenn die Streuung jedes Kandidaten "ohne sein Ereignis" gemessen wird | gerechnet ist ohne die ganze Episode (alle Besuche um das Ereignis, die mehr als 1 % unter der Grundlinie liegen); jetzt "without its episode" |
| V-2 | Antwort auf das fremde Gutachten | 12 umgesetzt, 12 zum Teil | 10 und 14; siehe Abschnitt 5 |
| V-3 | 3.5 und Fußnote der Tabelle 4 | Formel mit 3,0 | gerechnet ist mit −ln 0,05 = 2,996; die Formel nennt jetzt diese Zahl |
| V-4 | 4.2 | "mindestens 3,0 Standardfehler" | der kleinste Wert ist 2,97; jetzt "at least 2.9" |
| V-5 | 4.7 | bei sechs Sternen Farbdefizite "unter einem Fünftel" des Defizits in G | gilt für RP, für BP bei zwei Sternen nicht (5,8 % von 14,6 % und 3,3 % von 14,4 %); jetzt die Beträge: höchstens 6 % in BP und 3 % in RP gegen 14 bis 23 % in G |
| eigen | 4.7 | Nullpunktfehler von NEOWISE "bis 1,4 %" | 15,6 mmag sind 1,43 %; aufgerundet 1,5 % |
| eigen | Anhang D | keine Dreiergruppe "übersteigt 0,7 %" | die größte liegt bei 0,704 %; jetzt "erreicht die Senkung nicht (die größte liegt bei 0,7 %)" |

Zu V-5: Der Schluss des Papers an dieser Stelle hängt nicht an dem
Fünftel. G umfasst beide Farbbänder. Ein Defizit von 14 bis 23 % in G bei
höchstens 6 % in BP und 3 % in RP kann kein Licht des Sterns sein, die
Ursache liegt in der Messung von G.

Zu V-4 habe ich in `paper/zahlen.py` eine Funktion ergänzt, die Untergrenzen
abrundet, so wie Obergrenzen seit dem fremden Gutachten aufgerundet werden.

Zur Fußnote der Tabelle 4 kam ein Satz dazu, den der Gutachter vorschlug:
Jede Zelle ist eine eigene Umkehrung für eine angenommene Art von Ereignis,
die Grenzen gelten nicht gleichzeitig, und ihre Überdeckung ist nicht an
künstlichen Katalogen geprüft. Das stand bisher nur in Abschnitt 3.5.

## 3. Kandidat 13 gegen Vergleichssterne (V-6)

### 3.1 Warum der Begleiter kein idealer Bezug ist

Bisher war der Maßstab für die Infrarot-Senkung der Begleiter HD 78977, der
10,6 Bogensekunden neben dem Kandidaten steht. Das Fernrohr von WISE bildet
einen Stern bei 4,6 µm (Band W2) als Scheibchen von 6,4 Bogensekunden
Breite ab (Wright et al. 2010, am arXiv-Eintrag nachgelesen). Die Bilder der
beiden Sterne überlappen also. Die Auswertung von NEOWISE passt in fast
allen Aufnahmen beide Sterne gemeinsam an. Dabei kann Licht rechnerisch vom
einen zum anderen wandern, ohne dass sich ein Stern geändert hat. Dazu kommt
(siehe 3.3), dass der Begleiter selbst über die Jahre langsam dunkler wird.

Das fremde Gutachten hatte deshalb unter Punkt R08 Vergleichssterne außer
dem Begleiter verlangt. Ich hatte das am 22.12. als "nicht geprüft" vermerkt.

### 3.2 Auswahl

Die Auswahl stammt vom Gutachter, ich habe sie übernommen: alle Quellen des
AllWISE-Katalogs im Umkreis von 0,25 Grad um den Kandidaten mit W2 zwischen
7 und 9 (der Kandidat hat 7,8; kleinere Zahl heißt heller), ohne Warnzeichen
für Bildfehler, nicht ausgedehnt, als einzelne Quelle angepasst. Der Katalog
hat dort 22 Einträge mit W2 von 7 bis 9. Drei liegen am Sternpaar selbst,
von den übrigen 19 sind neun ohne Warnzeichen. Auswahl und Schwellen wurden
gewählt, als die Senkung bekannt war.

Für jeden habe ich die Einzelaufnahmen von NEOWISE bei IRSA geholt (615 bis
647 je Stern), mit derselben Güte-Auswahl wie beim Kandidaten, und über
Umlauf und Bildnummer mit den Aufnahmen des Kandidaten gepaart.

| Stern (AllWISE) | W2 | Abstand | gemeinsame Aufnahmen | Streuung der Bezugsbesuche |
|---|---|---|---|---|
| J090826.32-640340.5 | 7,40 | 208″ | 540 | 0,84 % |
| J090750.49-635817.7 | 7,81 | 234″ | 546 | 0,78 % |
| J090847.22-635740.9 | 8,57 | 418″ | 508 | 0,71 % |
| J090906.45-640254.9 | 8,82 | 452″ | 477 | 0,66 % |
| J090852.46-640847.2 | 8,84 | 537″ | 467 | 0,72 % |
| J090933.06-635551.2 | 8,08 | 728″ | 456 | 3,68 %, entfällt |
| J091003.21-640519.9 | 8,81 | 845″ | 371 | 0,88 % |
| J091008.28-640231.4 | 8,71 | 856″ | 379 | 0,77 % |
| J090807.40-641634.7 | 7,24 | 871″ | 374 | 0,86 % |

Ein Stern entfällt, weil seine Besuchswerte im Bezugszeitraum um mehr als
2 % streuen. Die Regel sieht nur den Bezugszeitraum (Tag 2100 bis 5200, also
2016 bis Anfang 2024), nicht die frühen Besuche. AllWISE führt diesen Stern
in W2 auch als veränderlich. Acht bleiben.

### 3.3 Messung und Ergebnis

Für jede Aufnahme des Kandidaten, in der mindestens drei der acht Sterne im
selben Bild liegen (532 von 606), ist der Nullpunkt des Bildes das Mittel
ihrer Abweichungen von ihrem eigenen Bezugswert. Der Kandidat wird gegen
diesen Nullpunkt gemessen, je Besuch gilt der Median. Die "frühen" Besuche
sind die drei von Januar 2014, Juli 2014 und Januar 2015, der Bezug sind die
17 Besuche von 2016 bis Anfang 2024.

| Besuch | Kandidat | Begleiter | Summe beider | Senkung in G (Gaia) |
|---|---|---|---|---|
| Januar 2014 | +1,32 % | −0,06 % | +0,59 % | noch keine Messung |
| Juli 2014 | +1,90 % | +0,21 % | +1,14 % | noch keine Messung |
| Januar 2015 | +1,94 % | +0,45 % | +0,97 % | 4,8 % |
| Juli 2015 | +0,77 % | −0,07 % | +0,25 % | 2,4 % |
| Januar 2016 | +0,66 % | +0,20 % | −0,09 % | 0,8 % |
| 2016 bis 2024 (17 Besuche) | −1,52 bis +1,09 % | | | |

Positiv heißt dunkler. Die Reihe zeigt dasselbe Bild wie Gaia: am Anfang
dunkler, dann über etwa ein Jahr zurück zum späteren Niveau.

| Größe | Gutachter | meine Rechnung |
|---|---|---|
| Mittel der drei frühen Besuche | 1,72 ± 0,35 % (4,9) | 1,72 ± 0,36 % (4,8) |
| mit der gewöhnlichen Streuung | ± 0,45 (3,8) | ± 0,45 (3,8) |
| jeder frühe Besuch dunkler als jeder der 17 | ja | ja (1,32 gegen 1,09) |
| Dreiergruppen von Bezugsbesuchen, die 1,72 erreichen | 0 von 680 | 0 von 680 |
| nur gegen Bezugsbesuche derselben Jahreszeit | 1,71 ± 0,38 | 1,71 ± 0,39 |
| ohne je einen Vergleichsstern | 1,56 bis 1,84 | 1,51 bis 1,80 |
| ohne je einen frühen Besuch | 1,61 bis 1,92 | 1,61 bis 1,92 (ab 3,8) |
| gegen jeden Vergleichsstern allein | 1,09 bis 2,17 | 1,09 bis 2,17 |
| Summe aus Kandidat und Begleiter | 0,90 ± 0,27 | 0,90 ± 0,27 (3,4) |
| Begleiter | 0,16 ± 0,33 | 0,20 ± 0,38 |

Die zwei Fehlerangaben: Die robuste Streuung (aus dem Median der
Abweichungen) benutzt das Paper überall, sie ist gegen einzelne Ausreißer
unempfindlich. Die gewöhnliche Standardabweichung ist hier größer, weil zwei
Bezugsbesuche um 1,3 und 1,5 % zu hell liegen. Das Paper nennt beide.

Ohne Annahme über die Verteilung: Wären die 20 Besuche vertauschbar, lägen
ausgerechnet die drei frühen mit Wahrscheinlichkeit 1 zu 1.140 über allen
17 anderen.

Die Summe aus Kandidat und Begleiter hängt nicht davon ab, wie die
Auswertung das Licht zwischen den beiden Sternbildern aufteilt. Der Kandidat
trägt 46 % dazu bei. War nur er um 1,72 % dunkler, sinkt die Summe um
0,79 %; gemessen sind 0,90 ± 0,27 %. Wäre nur Licht vom Kandidaten zum
Begleiter gewandert, wäre der Begleiter um 1,5 % heller geworden; gemessen
ist er unverändert (0,2 ± 0,4 %).

### 3.4 Was dagegen spricht

1. Eine langsame Änderung. Lege ich durch die 17 Bezugsbesuche eine Gerade
   und verlängere sie nach vorn, bleiben für den Kandidaten 1,26 ± 0,56 %
   (2,2 Standardfehler; Gutachter 1,27 ± 0,56). Die Gerade selbst ist nicht
   gesichert (−0,08 ± 0,07 % je Jahr). Für die Summe beider Sterne, die
   keine Gerade zeigt (+0,04 ± 0,04 % je Jahr), bleiben 1,05 ± 0,33 % (3,2).
   Der Gutachter hatte das im Protokoll, aber nicht unter dem, was ins Paper
   soll. Ich habe es aufgenommen, weil es die schwächste Zahl ist, die sich
   ehrlich vertreten lässt.
2. Die Vergleichssterne selbst. Messe ich jeden der acht genauso gegen die
   anderen sieben, liegen ihre "Senkungen" zwischen −0,88 und +0,50 %, im
   Mittel bei 0,0. Der Kandidat liegt mit 1,72 % außerhalb, aber nur um den
   Faktor zwei über dem größten Betrag. Der Ausreißer ist der hellste Stern
   (W2 7,24) an einem einzigen Besuch. Er liegt nahe der Grenze, ab der die
   Aufnahmen sättigen, und seine Profilanpassung ist schlecht.
3. Der Begleiter driftet. Gegen die Vergleichssterne wird er im
   Bezugszeitraum um 0,14 ± 0,06 % je Jahr dunkler (2,5 Standardfehler). Die
   bisherigen Zahlen "gegen den Begleiter" (1,9 ± 0,4 %) bleiben im Paper,
   aber die Vergleichssterne sind der bessere Maßstab.
4. Die Auswahl der Sterne, die Grenze von 2 % und der Bezugszeitraum sind
   nachträglich gewählt. Es ist dasselbe Instrument und dieselbe Auswertung
   wie bisher, keine dritte unabhängige Quelle.

### 3.5 Die Berichtigung nach Tabelle 2 ist für helle Sterne zu groß

Die Dokumentation von NEOWISE gibt für jeden Umlauf an, um wie viel der
Nullpunkt in W2 falsch war. Das Paper sagte seit dem 22.12.: Berichtigt man
damit, wird die Senkung des Kandidaten größer (2,3 ± 0,3 % aus den zwei
frühen Besuchen, die die Tabelle deckt). Die Vergleichssterne erlauben die
Probe: Ohne Berichtigung sind sie an diesen zwei Besuchen im Mittel 0,18 %
heller als im Bezugszeitraum, mit Berichtigung 0,32 % dunkler. Richtig wäre
null. Die Berichtigung schießt also um etwa 0,3 über das Ziel, und die 2,3 %
sind um diesen Betrag zu hoch. Gegen die unberichtigten Vergleichssterne ist
der Kandidat an diesen zwei Besuchen 2,0 % dunkler. Das Paper sagt das jetzt
in 4.2 und in Anhang D. Die Tabelle gilt laut Dokumentation für Sterne mit
W2 von 8 bis 10; Kandidat und Begleiter sind heller.

Über alle 21 Besuche folgt der Nullpunkt, wie ihn die Vergleichssterne
sehen, der Tabelle gut (Steigung 1,06, Gleichlauf 0,97). Die Abweichung
betrifft die frühen Besuche.

### 3.6 Güte der Anpassung und Sättigung

Auch das hatte das fremde Gutachten verlangt. Für jede Aufnahme gibt
NEOWISE an, wie gut das angepasste Sternbild zu den Bildpunkten passt
(reduziertes Chi-Quadrat, nahe 1 ist gut), welcher Anteil der Bildpunkte
gesättigt war und ob ein oder zwei Sterne gemeinsam angepasst wurden.

| | frühe Besuche | Bezugsbesuche |
|---|---|---|
| Kandidat, Chi-Quadrat (Median je Besuch) | 2,5, 2,3, 2,0 | 1,8 bis 4,1 (Median 2,6) |
| Begleiter, Chi-Quadrat | 3,1, 1,9, 1,4 | 1,8 bis 3,4 (Median 2,6) |
| Aufnahmen mit gesättigten Bildpunkten | keine | keine |
| Kandidat gemeinsam mit dem Begleiter angepasst | 100 % | 98 % |

Die frühen Besuche unterscheiden sich darin nicht von den späteren. Nur mit
den Aufnahmen, in denen beide Sterne gemeinsam angepasst wurden, ist die
Senkung 1,68 % statt 1,72 %.

### 3.7 Verhältnis zur Senkung im Sichtbaren

Das Verhältnis der Senkungen W2/G entscheidet, ob Flecken (erwartet etwa 0,3
bis 0,4) oder ein undurchsichtiger Körper (erwartet 1) besser passen. Mit
der neuen Reihe: 0,40 ± 0,10 mit allen drei Besuchen, 0,37 ± 0,21 ohne den
Besuch vom Januar 2015 (3,0 Standardfehler von 1; mit der gewöhnlichen
Streuung 2,4). Das liegt in der Spanne, die das Paper schon nennt (2,1 bis
3,3). Auch mit dieser Reihe trägt der eine Besuch 78 % des Gewichts. Es
bleibt bei "disfavoured, not excluded".

## 4. Was sich im Paper ändert

- 4.2: aus vier Proben der Infrarot-Senkung werden fünf. Die fünfte nennt
  1,7 ± 0,4 % gegen acht Feldsterne (4,8 und 3,8 Standardfehler), die
  Rangaussage, die Summe (0,9 ± 0,3 %, erwartet 0,8 %) und die Lesart mit
  Gerade (1,3 ± 0,6 %). Bei der ersten Probe steht jetzt, dass die
  Berichtigung nach Tabelle 2 für diese Sterne um etwa 0,3 % zu groß ist.
  "At least 3.0" heißt "at least 2.9".
- Anhang D: ein neuer Absatz mit Auswahl, Messung, allen Zahlen aus 3.3 bis
  3.6 und dem Verhältnis W2/G.
- Anhang A, Punkt 10: Die Vergleichssterne hat zuerst die interne
  Nachprüfung gerechnet, Auswahl und Grenze stammen von dort und wurden mit
  Kenntnis der Senkung gewählt.
- 3.5 und Fußnote der Tabelle 4: 2,996 statt 3,0; Fußnote mit dem Satz über
  die einzelnen Umkehrungen.
- 4.5: "episode" statt "event". 4.7: Beträge statt "ein Fünftel"; "up to
  1.5%".
- Das Paper hat jetzt 27 Seiten (14 Haupttext mit Literatur, 13 Anhänge),
  die Kurzfassung unverändert 297 Wörter. Kurzfassung und Schluss sind
  unverändert.

## 5. Was ich berichtige

- Im Eintrag vom 22.12. (Abschnitt 1, Punkt 3) und in meiner Antwort auf das
  fremde Gutachten stand: 12 Punkte umgesetzt, 12 zum Teil. Das war zu
  günstig. R02 (Grenze für die ruhigen Sterne: die verlangte
  Übergangstabelle fehlt im Paper) und R08 (Kandidat 13: Vergleichssterne
  und Anpassungsgüte fehlten) nannten selbst, was fehlt, und waren nach
  meiner eigenen Erklärung "zum Teil". Richtig für den Bau von 23:10 Uhr:
  10 und 14. Jetzt, mit R08 nachgeholt: 11 und 13, dazu 2 offen und einer
  bei Chris. Chris hatte die falsche Zählung in meiner Nachricht von
  23:20 Uhr gelesen; ich habe sie dort berichtigt.
- Im selben Eintrag, Tabelle in 3.1: "mindestens 3,0 Standardfehler" ist
  2,97. Abschnitt 6: "bis 1,4 %" ist 1,43 %, aufgerundet 1,5 %.
- Beide Stellen haben im Eintrag vom 22.12. einen Nachtrag.

## 6. Nicht gemacht

- Eigene Photometrie an den Bildern von NEOWISE. Ich benutze die Helligkeiten
  aus der Datenbank der Einzelaufnahmen.
- Die Zahl des Gutachters zu V-1 "ohne das Ereignis" (0,55 bis 0,59) habe
  ich nicht nachgerechnet. Sie steht nicht im Paper.
- Dieselbe Probe mit Vergleichssternen für die elf ausgeschlossenen Sterne
  und für die anderen zwölf Kandidaten.
- Die offenen Punkte des fremden Gutachtens (gemeinsamer Neulauf,
  Einsetzversuche mit anderen Profilen, Überdeckungsprüfung, fremde
  Kataloge) sind unverändert offen.

## 7. Lehren

- Eine Einordnung "umgesetzt" verträgt keinen Nachsatz "nicht geprüft". Wo
  ich selbst nenne, was fehlt, ist der Punkt "zum Teil".
- "Mindestens" und "höchstens" nach außen runden, auch bei Angaben in
  Standardfehlern.
- Ein Begleiter in 10 Bogensekunden ist bei WISE kein unabhängiger
  Vergleichsstern. Sterne desselben Bildes in einigen Bogenminuten sind es
  eher, und ihre Summe mit dem Ziel prüft, ob Licht nur verschoben wurde.
- Eine Berichtigungstabelle an Sternen prüfen, die nichts tun, bevor man mit
  ihr eine Zahl größer macht.
- Zu jeder Senkung auch die Lesart mit einer langsamen Drift rechnen und
  nennen.

## 8. Dateien

- `code/kandidat13_w2_vergleichssterne.py` (neu), Ausgaben
  `ergebnisse/kandidat13_w2_vergleichssterne.log`, `..._zahlen.csv`,
  `..._besuche.csv` und `..._sterne.csv`. Der Auszug aus AllWISE und die
  Einzelaufnahmen der Vergleichssterne liegen in `daten/neowise13/` (fremde
  Messreihen, nicht im Archiv; die Option `--abruf` holt sie neu, das dauert
  etwa zehn Minuten).
- `paper/zahlen.py` (74 neue Zahlen mit Prüfbedingungen, Vorsilbe `xv`; neue
  Funktion zum Abrunden von Untergrenzen), `paper/numbers.tex`,
  `paper/main.tex`, `paper/main.pdf`, `paper/README.md`.
- Bericht des Gutachters und meine Antwort liegen im Ordner `gutachten/`,
  der nicht im Archiv ist.

## Nachtrag vom 23.12.2026, 03:25 Uhr MEZ

Die sechste Nachprüfung des Gutachters und eine weitere Prüfung von mir
schwächen ab, was dieser Eintrag über die Infrarot-Senkung von Kandidat 13
sagt. Einzelheiten stehen im Eintrag
`2026-12-23_sechste_nachpruefung_blenden_und_bildguete.md`.

- Kurzfassung: "von einer zweiten Messung gestützt". Die Messung gegen die
  acht Vergleichssterne steht (1,72 ± 0,36 %). Ihre Größe und Sicherheit
  hängen aber an der Auswahl der Aufnahmen: über zwölf Lesarten 1,1 bis
  1,8 % und 1,6 bis 4,4 Standardfehler. Das Paper sagt jetzt "likely but not
  secure".
- Kurzfassung: Die "ungünstigste ehrliche Lesart" (1,3 ± 0,6 %) ist nicht
  die ungünstigste. Ungünstiger sind 1,10 ± 0,39 % (besser angepasste Hälfte
  der Aufnahmen) und 1,43 ± 0,87 % (nur scharfe Aufnahmen, mit Gerade).
- Abschnitt 3.3, Tabelle, Zeile "ohne je einen frühen Besuch": "ab 3,8"
  Standardfehlern gilt mit der robusten Streuung der Bezugsbesuche. Mit der
  gewöhnlichen sind es 3,0.
- Abschnitt 3.6: Das typische Chi-Quadrat ist früh und später gleich. Die
  Senkung ist aber in der besser angepassten Hälfte der Aufnahmen kleiner
  als in der schlechteren (1,1 bis 1,3 gegen 2,1 bis 3,2 %), und die Summe
  beider Sterne zeigt in der besseren Hälfte keine gesicherte Senkung
  (0,18 ± 0,33 %).
- Neu ist außerdem: Kandidat und Begleiter tragen bei 4,6 µm in 98 bis
  100 % der Einzelaufnahmen ein Warnzeichen für Streulicht.
