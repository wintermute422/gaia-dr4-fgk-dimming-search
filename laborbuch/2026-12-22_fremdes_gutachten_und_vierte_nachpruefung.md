# Fremdes Gutachten und vierte Nachprüfung: vier Aussagen berichtigt, die Zählung bleibt

22. Dezember 2026, nachts (Bau des Papers von 23:10 Uhr MEZ). Alles in diesem
Eintrag ist nachträglich (post hoc). Die festgeschriebenen Pläne, Schwellen
und Programme sind unverändert, ebenso die Zählung: 31 Sterne erfüllen die
Regel, 13 sind Kandidaten, der Nenner ist 21.187.

## Kurzfassung

- Chris hat das Paper von einem anderen KI-System begutachten lassen und mir
  das Ergebnis am Abend geschickt: einen Bericht, ein Prüfprotokoll mit 27
  Punkten und ein Prüfskript. Das Gutachten gilt dem Bau vom Vormittag. Es
  hat die 13 Kandidaten und die Tabellen des Papers mit eigenem Programm aus
  den Gaia-Daten nachgebaut. Die Rechnungen des Papers stimmen auch dort.
- Die Einwände betreffen, was die Zahlen bedeuten, und die meisten treffen
  zu. Ich habe jeden Punkt geprüft und jede Zahl, die ins Paper ging, mit
  eigenen Programmen nachgerechnet. Das Skript des Gutachtens habe ich
  gelesen und nicht ausgeführt.
- Vier Aussagen des Papers waren zu stark oder falsch:
  1. Die Obergrenzen waren nach innen gerundet. Richtig nach außen: 0,019 %
     statt "weniger als 0,018 %", und 0,14 % statt 0,13 % für die Hälfte der
     Sterne mit der kleineren Streuung.
  2. "Die Infrarot-Messung schließt einen undurchsichtigen Körper aus"
     (Kandidat 13) ruhte zu 78 % auf einem einzigen Besuch. Ohne ihn bleiben
     2,1 bis 3,3 Standardfehler. Das Paper sagt jetzt: unwahrscheinlich,
     nicht ausgeschlossen.
  3. Die 13 Kandidaten sind aktive Sterne, aber nicht aktiver als andere
     Sterne mit gleich großer Streuung. Der Satz, ein von der Lichtkurve
     unabhängiges Aktivitätsmaß räume den Vorbehalt gegen diese Aussage aus,
     war falsch.
  4. Die elf ausgeschlossenen Sterne sind in G über 10 % tief, nicht "in
     allen drei Farben". Bei sieben liegt die mittlere Tiefe in RP unter 10 %.
- Was hält: Die Infrarot-Senkung von Kandidat 13 selbst. Der dokumentierte
  Kalibrierfehler von NEOWISE in jenen Wochen ist 0,5 % groß und trifft den
  Stern und seinen Begleiter gleich. Aufnahme für Aufnahme gegen den
  Begleiter bleiben 1,9 ± 0,4 %.
- Vierte Nachprüfung des internen Gutachters: fünf Restpunkte zum offenen
  Stern Gaia DR4 3224016964521247616, alle treffen zu. Sein tiefer Besuch vom
  20. Februar 2015 besteht aus zwei Durchgängen durch die beiden
  Gesichtsfelder von Gaia mit gleicher Tiefe. Der Unterschied zu ASAS-SN in
  jener Saison ist 4,9 ± 1,2 %. Der Stern bleibt offen.
- Das Paper hat jetzt 26 Seiten. Es bleibt ein Nullergebnis mit Obergrenzen.

## 1. Anlass und Vorgehen

Das fremde Gutachten besteht aus einem Bericht (7 Seiten, Urteil: große
Überarbeitung vor der Einreichung), einem Prüfprotokoll mit 27 Punkten (R01
bis R27, jeder mit Fundstelle, Befund, verlangter Änderung und Bedingung für
den Abschluss) und einem Prüfskript. Es bezieht sich auf den Bau vom 22.12.,
11:54 Uhr MEZ, also auf den Stand vor dem Einbau der elf ausgeschlossenen
Sterne und vor den Nachprüfungen des internen Gutachters.

Mein Vorgehen:

1. Bericht und Protokoll ganz gelesen. Das Skript Zeile für Zeile gelesen: Es
   liest die Dateien des Archivs und rechnet, es holt nichts aus dem Netz.
   Ausgeführt habe ich es nicht.
2. Jede Zahl des Gutachtens, die ins Paper sollte, mit eigenen Programmen
   nachgerechnet (`code/fremdgutachten_pruefungen.py`,
   `code/kandidat13_w2_kalibrierung.py`). Alle stimmen überein.
3. Jeden Punkt eingeordnet: Von den 27 sind 12 umgesetzt, 12 zum Teil (der
   Wortlaut ist berichtigt, eine verlangte zusätzliche Rechnung fehlt), 2
   offen, und einer liegt bei Chris und beim Archiv.
4. Neue Quellen einzeln am Original geprüft, bevor ich sie zitiere. Zwei sind
   neu im Paper: Brady, Creighton & Wiseman (2004) zur Obergrenze nach dem
   lautesten Ereignis und die Dokumentation von NEOWISE (Cutri et al.,
   Explanatory Supplement). Sechs weitere, die das Gutachten nennt, habe ich
   nicht geprüft und deshalb nicht zitiert.

## 2. Rundung der Obergrenzen

Die Hauptgrenze ist 0,0183 %. Im Paper stand "fewer than 0.018%". Das rundet
eine Obergrenze nach unten und ist damit streng genommen falsch. Alle
Obergrenzen des Papers werden jetzt nach außen gerundet (30 Zahlen in
`paper/zahlen.py`). Geändert haben sich dadurch:

| Angabe | vorher | jetzt |
|---|---|---|
| Verdunkelungen von 10 bis 40 % über 100 bis 300 Tage | unter 0,018 % | unter 0,019 % |
| dasselbe als Bruch | einer von 5.500 | einer von 5.400 |
| Hälfte mit der kleineren Streuung, 3 bis 5 % | unter 0,13 % | unter 0,14 % |

Abschnitt 3.5 des Papers beschreibt die Grenze jetzt als das, was sie ist:
eine Grenze nach dem lautesten Ereignis. Gezählt wird, wie oft ein
eingesetztes Ereignis tiefer gemessen würde als der tiefste Kandidat
(7,03 %). Diese Bauart habe ich gewählt, als die Kandidaten bekannt waren.
Jede Zelle des Gitters ist eine eigene Rechnung für eine angenommene Sorte
von Ereignissen, die Grenzen gelten nicht alle zugleich.

## 3. Kandidat 13 im Infraroten

Kandidat 13 (HD 78964) ist der einzige Kandidat, dessen Verdunkelung ein
anderes Instrument stützt: NEOWISE sah ihn bei 4,6 µm (W2) in den ersten
drei Besuchen 2014 und Anfang 2015 schwächer. Das Gutachten weist darauf
hin, dass die Dokumentation von NEOWISE für die Zeit 57000 < MJD < 57071
einen falschen Nullpunkt in W2 nennt, und der Besuch vom Januar 2015
(MJD 57029) liegt darin. Das hatte ich nicht gewusst.

### 3.1 Was ich nachgerechnet habe

Ich habe die Einzelaufnahmen des Kandidaten und seines Begleiters HD 78977
mit Umlauf- und Bildkennung neu geholt und die Tabelle der Dokumentation mit
der Abweichung je Umlauf dazu.

| Prüfung | Ergebnis |
|---|---|
| Aufnahmen beider Sterne im selben Bild | 599 von 606 |
| Senkung der drei frühen Besuche, Bild für Bild gegen den Begleiter | 1,9 ± 0,4 % (4,2 Standardfehler) |
| Dreiergruppen späterer Bezugsbesuche, die das erreichen | 0 von 15 (höchstens 0,7 %) |
| ohne je einen der drei Besuche | 1,6 bis 2,2 %, mindestens 3,0 Standardfehler |
| dokumentierte Abweichung im Januar 2015 | 5 mmag (0,5 %) |
| dokumentierte Abweichung im Juli 2014 | 2 mmag |
| Abweichung an den Bezugsbesuchen | Median 7 mmag (−3 bis 23) |
| Senkung des Kandidaten allein, um die Tabelle berichtigt (zwei Besuche) | 2,3 ± 0,3 % |
| Bezugszeitraum ohne den dritten Besuch (16 Besuche nach Tag 2200) | 1,7 ± 0,5 %, unverändert |

Die Tabelle beginnt im Mai 2014, der Besuch vom Januar 2014 hat keinen
Eintrag. Die Abweichungen der Tabelle gelten für Sterne mit W2 = 8 bis 10.
Der Kandidat (7,8) und der Begleiter (7,6) sind heller. Die berichtigten
Werte sind deshalb eine Gegenprobe und kein besseres Messergebnis.

Der Kalibrierfehler erklärt die Senkung also nicht: Er ist rund viermal
kleiner, und er trifft beide Sterne im selben Bild.

### 3.2 Eigene Zugabe: nur gleiche Jahreszeit

NEOWISE besucht einen Stern alle sechs Monate, abwechselnd in zwei
Abtastrichtungen. Die dokumentierten Abweichungen unterscheiden sich
zwischen den Jahreszeiten: an den Bezugsbesuchen im Januar (9 Besuche) im
Median 6 mmag, im Juli (8 Besuche) 19 mmag. Der Unterschied zwischen
Kandidat und Begleiter ist im Januar um 0,5 % größer als im Juli. Deshalb
habe ich jeden frühen Besuch nur mit Bezugsbesuchen derselben Jahreszeit
verglichen. Das hatte niemand verlangt.

| Größe | Senkung |
|---|---|
| relativ zum Begleiter | 1,8 ± 0,4 % (4,3 Standardfehler) |
| Kandidat allein | 1,8 ± 0,3 % (5,4 Standardfehler); die drei Besuche 1,7 bis 1,8 % |

Die Senkung besteht auch so.

### 3.3 Was nicht hält: die Aussage über die Farbe

Im Paper stand, das Verhältnis der Senkungen in W2 und G liege 4,9
Standardfehler unter 1, und das schließe einen undurchsichtigen Körper aus
(der in allen Farben gleich viel Licht nimmt). Dieses Verhältnis kommt aus
einer Geraden durch drei Besuche, und 78 % ihres Gewichts liegen auf dem
Besuch vom Januar 2015, dem einzigen der drei, bei dem der Stern in G noch
deutlich dunkler war.

| Anpassung | W2/G | Abstand von 1 |
|---|---|---|
| relativ zum Begleiter, alle drei Besuche | 0,27 ± 0,15 | 4,9 Standardfehler |
| Bild für Bild, alle drei | 0,37 ± 0,13 | 5,0 |
| relativ zum Begleiter, ohne Januar 2015 | 0,33 ± 0,32 | 2,1 |
| Bild für Bild, ohne Januar 2015 | 0,28 ± 0,26 | 2,7 |
| über vier Varianten ohne Januar 2015 | | 2,1 bis 3,3 |

Die Gaia-Farben allein liegen 3,6 Standardfehler von grau. Ein
undurchsichtiger Körper ist damit unwahrscheinlich, aber nicht
ausgeschlossen. So steht es jetzt im Paper ("disfavoured", nicht
"excluded"). Die Deutung als Sternflecken heißt "most simply explained".

## 4. Aktivität der Kandidaten

Alle 13 Kandidaten liegen nach dem chromosphärischen Index in der aktiveren
Hälfte ihrer Farbklasse (mittlerer Rang 0,725). Das Paper hatte daraus mehr
gemacht, als es hergibt: Es hieß, dieses Maß stamme nicht aus der Lichtkurve
und räume deshalb den Einwand aus, die Regel wähle einfach unruhige Sterne.

Das Gutachten hat zu jedem Kandidaten Vergleichssterne gezogen. Ich habe das
nachgebaut (je Kandidat ein Vergleichsstern aus seinen 25 oder 100 nächsten
Nachbarn, 100.000 Ziehungen):

| Vergleichssterne gleich in | mittlerer Rang | Anteil der Ziehungen, die 0,725 erreichen |
|---|---|---|
| Farbe, Helligkeit, Zahl der Besuche | 0,50 | 0,001 |
| dazu Streuung | 0,74 bis 0,75 | 0,67 bis 0,75 |
| dazu Streuung der Kandidaten ohne ihre Episode | 0,70 | 0,32 |

Aktivität und Streuung hängen eng zusammen: Im ruhigsten Zehntel ist der
mittlere Rang 0,34, im unruhigsten 0,87. Von den 5.986 Sternen mit einer
Streuung ab 0,28 % (der kleinsten eines Kandidaten) liegen 92 % in der
aktiveren Hälfte. Die Kandidaten sind also aktiv, weil die Regel Sterne mit
großer Streuung findet und solche Sterne aktiv sind. Mehr sagt der Index
nicht. Das Paper sagt das jetzt in der Kurzfassung, in 4.5, im Schluss und
in Anhang C.

## 5. Was die Trefferquote bedeutet

- Die Trefferquote hängt stark an der Zahl der Besuche. Für das Ereignis, das
  die Hauptgrenze setzt (Staub, 10 % tief, 100 Tage): 63 % bei 30 bis 34
  Besuchen (7.672 Sterne), 73 % bei 35 bis 44 (5.675), 95 % ab 45 (7.822),
  im Mittel 77 %. Für eine Population wie die erste Gruppe wäre die Grenze
  0,023 %. Neu in Abschnitt 4.6.
- Der Einsetzversuch ist bedingt: Katalog, Kennzeichen und Abtastung bleiben
  fest. Ein echtes Ereignis von 40 % macht den Stern 0,55 mag schwächer und
  könnte damit auch ändern, wie Gaia ihn aufnimmt. Das steht jetzt in 3.5.
- Gezählt wird irgendein Ereignis irgendwann in der Messreihe, nicht das
  eingesetzte selbst.
- Die Farbvorlage skaliert Bruchteile (BP 1,26-mal, RP 0,76-mal so tief wie
  G). Das Verhältnis der Logarithmen ist deshalb 1,7 bei 10 % und 1,9 bei
  40 %, nicht 1,66 wie beim Staubgesetz.
- 18 Sterne des wirksamen Nenners fehlen im Gitter, weil sie selbst ein
  Ereignis in G haben.
- Zehn-Tage-Ereignisse werden zu 0,9 bis 2,3 % gefunden. Im Schluss steht
  deshalb "almost entirely" statt "entirely".

## 6. Die elf ausgeschlossenen Sterne

Im Paper stand, die elf lägen "in three bands" mehr als 10 % unter ihrer
Grundlinie. Das Auswahlkriterium war aber: zwei aufeinanderfolgende Besuche
über 10 % in G, und in BP und RP im Median mindestens 0,30 der Tiefe in G.

| Größe | Wert |
|---|---|
| mittlere Tiefe der elf in G | 10 bis 16 % |
| in BP | 10 bis 18 % |
| in RP | 9 bis 13 %, unter 10 % bei sieben |
| in allen drei Farben ab 10 % | vier |
| die übrigen sechs der 17: BP, RP | höchstens 6 %, höchstens 3 % |
| von den 17 bestehen die Farbprüfung der Hauptsuche | acht, davon sieben unter den elf |
| nach demselben Kriterium unter den 21.187 durchsuchten Sternen | keiner |

Der Bedeckungsstern unter den Regel-Sternen hat seine zwei tiefsten Besuche
bei 23 % und 9,9 % und verfehlt das Kriterium knapp. Das Paper sagt jetzt
überall "in G".

Dazu ein eigener Hinweis in 4.7: Die Steigungen W2 gegen G dieser Sterne
(Tabelle E.3) sind nicht um die Nullpunktfehler von NEOWISE berichtigt. Die
liegen für neun Zehntel der Umläufe bis 2020 zwischen −7 und +16 mmag (bis
1,4 %).

## 7. Kleinere Berichtigungen

- Trends: Einer der 59 Trendsterne hat nur 18 Besuche in BP und 17 in RP,
  die Regel verlangt 20 für die Farbprüfung. Er war als nicht prüfbar
  behalten. Das Paper nennt ihn jetzt: 59 = 28 dunkler + 31 heller, streng
  58 = 27 + 31. Die Richtungen sind gleich häufig (Binomialwahrscheinlichkeit
  0,8). Trends von 1 % pro Jahr findet die Suche nur zu 47 %, weil 44 % der
  Sterne durch den Trend selbst über die Streuungsgrenze geraten.
- Nachbarsterne: Von den 13 Kandidaten hatten acht einen prüfbaren Nachbarn
  im selben Durchgang, fünf nicht. Das Paper sagt jetzt "kein prüfbares
  Ereignis wird geteilt".
- Farbverhältnis: Über alle zwölf Kandidaten mit Farbe ist es 1,38 ± 0,04
  (6,6 Standardfehler unter dem Staubwert 1,66). Die "rund zehn" des Papers
  galten nur ohne Kandidat 10 (1,41 ± 0,02). Kandidat 9 ruht auf einem
  einzigen gemeinsamen Farbbesuch.
- Schwache Läufe (Abschnitt 4.9): Der Absatz verglich bestätigte helle Läufe
  mit einer Erwartung für alle hellen Läufe. Getrennt: alle 229 gegen 220
  erwartet, bestätigte 31 gegen etwa 24. "20 Standardabweichungen" heißt
  jetzt "das 20-Fache der Unsicherheit aus der Ziehung der Sterne, keine
  Entdeckungssignifikanz".
- Vertauschte Besuche: Die Erwartung 2,6 gilt für die 14 Sterne vor der
  Einzelprüfung und ist keine Schätzung, wie viele der 13 falsch sind.
- Frühes Zeitfenster: Die Binomialwahrscheinlichkeit für fünf frühe von 13
  beschreibt die Häufung und ist kein Test, weil ich die Fenster abgegrenzt
  habe, nachdem ich die Kandidaten kannte.
- Andere Festlegungen: Die drei Alternativen wurden einzeln auf die
  Regel-Sterne angewandt, nicht als ein gemeinsamer neuer Lauf der Suche.
- Lesart (d) der bekannten Veränderlichen schließt die DR3-Veränderlichen
  zusätzlich zu Lesart (a) aus, nicht stattdessen.
- Stichprobe: nach Entfernung, Farbe und absoluter Helligkeit begrenzt, keine
  vollständige Erfassung. Zwölf Kandidaten sind in den Farben bestätigt,
  einer war nicht prüfbar und ist behalten.

## 8. Vierte Nachprüfung: der offene Stern

Der interne Gutachter hat den Bau von 21:51 Uhr gegengelesen, die vier
Punkte der dritten Nachprüfung bestätigt und fünf Restpunkte genannt (E-1
bis E-5). Alle betreffen Gaia DR4 3224016964521247616. Ich habe sie mit
`code/unruhige_durchgaenge_3224.py` nachgerechnet.

### 8.1 Zwei Durchgänge am 20. Februar 2015 (E-1)

Der Eintrag zur dritten Nachprüfung nennt "drei tiefe Besuche aus je einem
Durchgang". Das stimmt nicht. Der erste Besuch besteht aus zwei Durchgängen
im Abstand von 1,78 Stunden, einem in jedem der beiden Gesichtsfelder:

| Tag | Gesichtsfeld, CCD-Reihe | G | BP | RP | (BP+RP)/G | Urteil | Begleiter G |
|---|---|---|---|---|---|---|---|
| 1876,7516 | 1, Reihe 4 | −9,70 % | −11,80 % | −4,31 % | +3,47 % | verworfen | +1,28 % |
| 1876,8256 | 2, Reihe 3 | −10,04 % | −11,96 % | −8,49 % | +0,57 % | gültig | +1,61 % |

Die festgeschriebene Reinigung verwirft einen Durchgang, wenn die Summe von
BP und RP um mehr als eine Schwelle von G abweicht (für diesen Stern 1,35 %).
Beim ersten Durchgang ist RP zu hell. In G sind beide gleich tief, zusammen
−9,87 %. Das ist wichtig: Zwei Gesichtsfelder, zwei CCD-Reihen und dieselbe
Tiefe sprechen gegen einen Ausreißer eines einzelnen Durchgangs. Der Stern
würde das Kriterium auch ohne diesen Besuch erfüllen, über die zwei anderen
tiefen Besuche.

Bei den anderen zehn Sternen hat die Reinigung in tiefen Besuchen nichts
verworfen (kein Durchgang durch die Passprobe, keiner durch Kennzeichen, kein
ganz verworfener Besuch, der roh tiefer als 10 % läge).

### 8.2 Unsicherheiten und Umrechnung auf V (E-2, E-3)

Unterschied Gaia minus ASAS-SN mit Rotationsphase, in Prozent, negativ heißt:
Gaia dunkler.

| Besuch | Nächte | Welle erklärt | mit G | Unsicherheit | mit V |
|---|---|---|---|---|---|
| Tag 1717,6 | 20 | 37 % | −2,8 | 2,0 | −3,2 |
| Tag 1752,2 | 20 | 29 % | −5,2 | 1,9 | −5,3 |
| Tag 1876,8 | 16 | 86 % | −6,2 | 1,7 | −7,4 |
| Tag 1905,6 | 6 | 97 % | −4,9 | 4,2 | −6,3 |
| gewichtetes Mittel | | | −4,9 ± 1,2 | | −5,6 ± 1,2 |
| Begleiter, gewichtetes Mittel | | | −1,2 ± 0,7 | | −0,2 ± 0,9 |

Die Unsicherheit je Besuch ist der Fehler der angepassten Welle (der größere
aus Anpassung und 1.000 Wiederholungsstichproben der Nächte) und dazu die
Streuung desselben Vergleichs an den späteren Besuchen (1,5 %). Der Nullpunkt
(0,6 %) ist allen vier Besuchen gemeinsam und steckt im Fehler des Mittels.
Das einfache Mittel ist −4,8 ± 1,5 %.

Zuerst hatte ich nur den Fehler der Welle genommen (1,2, 1,1, 0,7 und 3,9 %)
und so in den Bau von 22:58 Uhr geschrieben. Das war zu klein, der Gutachter
rechnet die Streuung der späteren Besuche zu Recht dazu. Der Bau von 23:10
Uhr ist berichtigt.

ASAS-SN misst im V-Band, Gaia im breiteren G-Band. Ein Stern mit Flecken
schwankt in V stärker, bei diesem Stern 1,18-mal so stark (aus dem
Farbpolynom der Gaia-Dokumentation und den Steigungen seiner eigenen Besuche
in BP und RP). Mit der Umrechnung wird der Unterschied größer, nicht kleiner.

Über die vier Besuche der ersten Saison von ASAS-SN ist Gaia also rund 5 %
dunkler, etwa vier Standardfehler. Beim Begleiter ist kein gesicherter
Unterschied. Welche Messung stimmt, sagen die Daten weiterhin nicht.

### 8.3 Wiederholungsstichproben mit freier Periode (E-5)

Die Angabe "in mindestens 88 % der Stichproben liegen beide Durchgänge
innerhalb von 0,1 Umläufen am Minimum" gilt für die feste Periode. Lasse ich
die Periode in jeder Stichprobe frei (±5 %), liegen beide in 80 % der 1.000
Stichproben innerhalb von 0,1 Umläufen (einzeln 94 und 80 %) und in 97 %
innerhalb von 0,2. Im Herbst 2014 erklärt die Welle nur 37 und 29 % der
Streuung der Nächte, die Berichtigung um die Phase ist dort schwach. Beides
steht jetzt in Anhang E. Die Fußnote g der Tabelle E.3 ist neu gefasst (E-4).

## 9. Was sich im Paper ändert

- Kurzfassung: Ziel ohne Anspruch auf eine Häufigkeit; "This yield is not a
  robust rate"; die Kandidaten sind aktiv "like most stars of similar
  scatter"; Infrarot "consistent with starspots"; die elf "in G"; Grenzen
  0,019 % und 0,14 %. 297 Wörter.
- 2 und 3: Begriff "candidate", Stichprobe, Lesart (d), Abschnitt 3.5 neu
  (Vorlage, bedingter Versuch, Grenze nach dem lautesten Ereignis, Rundung).
- 4.1 bis 4.9: die Punkte der Abschnitte 2 bis 8 dieses Eintrags.
- 5 und Schluss: Kandidat 13 ("disfavoured and not as excluded"),
  Aktivität, Schlusspunkte 1 bis 4 und 7, letzter Satz.
- Anhang A: Punkt 9 ergänzt (vierte Nachprüfung), neuer Punkt 10. Er nennt
  das fremde Gutachten ("written by another AI system at the request of the
  author") und zählt auf, was daraufhin gerechnet wurde.
- Anhang C, D, E: Vergleichssterne, Prüfungen der Infrarot-Senkung, die zwei
  Durchgänge und die Unsicherheiten.
- Literatur: 89 Einträge, 83 zitiert.
- 26 Seiten (14 Haupttext mit Literatur, 12 Anhänge). Die Grenze von A&A
  (12 + 8) ist überschritten. Gekürzt habe ich nicht, weil die Zeitschrift
  offen ist.

## 10. Was ich zurücknehme oder berichtige

- "Weniger als 0,018 %" und "einer von 5.500" (Einträge vom 19.12. und
  21.12.): nach außen gerundet 0,019 % und einer von 5.400.
- "0,13 %" für die Hälfte mit kleiner Streuung (Eintrag
  `2026-12-22_nachpruefung_und_einbau_der_elf.md`): 0,14 %.
- "Schließt einen undurchsichtigen Körper aus" (Einträge vom 19.12. und
  21.12.): unwahrscheinlich, nicht ausgeschlossen.
- "Alle 13 in der aktiveren Hälfte, Zufall wäre 1 zu 8.000" (Eintrag vom
  19.12.): Die Zahl gilt gegen beliebige Sterne. Gegen Sterne gleicher
  Streuung ist nichts Besonderes daran.
- "In allen drei Farben um mehr als 10 %" für die elf Sterne (Eintrag
  `2026-12-22_unruhige_elf_einzelpruefung.md`): in G.
- "Drei tiefe Besuche aus je einem Durchgang" (Einträge zur zweiten und
  dritten Nachprüfung): Der erste besteht aus zwei Durchgängen.

Die betroffenen Einträge haben einen Nachtrag mit Verweis hierher.

## 11. Nicht gemacht

Das fremde Gutachten verlangt an mehreren Stellen mehr, als ich gerechnet
habe. Offen sind:

- ein neuer Lauf der ganzen Kette mit den anderen Festlegungen gemeinsam
  statt einzeln;
- Einsetzversuche mit einem Potenzgesetz für die Farbe, mit anderen Profilen
  (Kasten, asymmetrisch, wiederkehrend) und mit zeitgenauer Zuordnung des
  wiedergefundenen Ereignisses;
- die Einzelprüfung (Schritte 3 und 5) an eingesetzten Ereignissen;
- eine Überdeckungsprüfung der Obergrenzen an künstlichen Katalogen;
- ein Nullmodell mit zeitlich korrelierten Messfehlern für den Sammeltest und
  für die vertauschten Besuche;
- Prüfungen an SIMBAD und VSX (von hier am 22.12. nicht erreichbar);
- für Kandidat 13: Güte der Profilanpassung je NEOWISE-Aufnahme und weitere
  Vergleichssterne außer dem Begleiter;
- eine Vergleichstabelle mit anderen Suchen und die Wünsche an die
  Abbildungen.

Nicht übernommen habe ich den vorgeschlagenen Titel. Den Titel hat Chris am
21.12. entschieden.

## 12. Lehren

- Obergrenzen immer nach außen runden.
- Eine Gerade durch drei Punkte hängt an dem Punkt mit dem längsten Hebel.
  Vor jeder Aussage "schließt aus" prüfen, was ohne jeden einzelnen Punkt
  bleibt.
- Eine Aussage über eine Eigenschaft der Kandidaten braucht Vergleichssterne,
  die in dem gleich sind, wonach die Regel auswählt. Hier ist das die
  Streuung.
- Vor dem Gebrauch fremder Messreihen die Dokumentation auf bekannte
  Kalibrierfehler im fraglichen Zeitraum lesen.
- Unsicherheiten eines Vergleichs daran messen, wie gut derselbe Vergleich
  dort wiederkehrt, wo nichts Besonderes ist, nicht nur am Fehler der
  Anpassung.
- Verworfene Durchgänge ansehen, bevor man von "einem Durchgang" schreibt.
- Ein Gutachter, der anders gebaut ist, findet anderes. Der interne
  Gutachter und ich hatten die Rundung, den Hebel des einen Besuchs und die
  Vergleichssterne in vier Runden nicht bemerkt.

## 13. Dateien

- `code/fremdgutachten_pruefungen.py` (neu), Ausgaben
  `ergebnisse/fremdgutachten/pruefungen.log` und `pruefungen_zahlen.csv`:
  Rundung, Aktivität, Trefferquote nach Besuchszahl, Trends, Nachbarn,
  Farbverhältnis, Tiefen der ausgeschlossenen Sterne, Läufe.
- `code/kandidat13_w2_kalibrierung.py` (neu), Ausgaben
  `ergebnisse/kandidat13_w2_kalibrierung.log`, `..._zahlen.csv` und
  `..._besuche.csv`. Die Einzelaufnahmen und der Auszug aus der Tabelle der
  Nullpunktfehler liegen in `daten/neowise13/` (fremde Messreihen, nicht im
  Archiv; die Option `--abruf` holt sie neu).
- `code/unruhige_durchgaenge_3224.py` (neu), Ausgaben in
  `ergebnisse/unruhige/`: `durchgaenge_3224.log`,
  `durchgaenge_3224_zahlen.csv`, `durchgaenge_tiefe_besuche_elf.csv`.
- `paper/zahlen.py` (rund 160 neue Zahlen mit Prüfbedingungen),
  `paper/numbers.tex`, `paper/quellen/baue_bib.py`, `paper/refs.bib`,
  `paper/main.tex`, `paper/main.pdf`, `paper/README.md`.

## Nachtrag vom 23.12.2026, 00:45 Uhr MEZ

Die fünfte Nachprüfung des internen Gutachters hat in diesem Eintrag drei
Stellen gefunden, die nicht stimmen, und zwei sind seither überholt.
Einzelheiten im Eintrag `2026-12-23_fuenfte_nachpruefung_vergleichssterne.md`.

- Abschnitt 1, Punkt 3: "12 umgesetzt, 12 zum Teil" war zu günstig gezählt.
  Zwei Punkte (R02 und R08) nannten selbst, was fehlt. Richtig für den Bau
  von 23:10 Uhr: 10 umgesetzt, 14 zum Teil, 2 offen, einer bei Chris. Seit
  dem Bau vom 23.12., 00:33 Uhr: 11 und 13.
- Abschnitt 3.1, Tabelle: "mindestens 3,0 Standardfehler" ist 2,97 und war
  nach innen gerundet. Das Paper sagt jetzt "at least 2.9".
- Abschnitt 6, letzter Absatz: "bis 1,4 %" ist 1,43 %. Das Paper sagt jetzt
  "up to 1.5%".
- Abschnitt 3.1, Zeile "um die Tabelle berichtigt": Die 2,3 ± 0,3 % sind um
  etwa 0,3 zu hoch. Dieselbe Berichtigung macht acht Vergleichssterne an
  diesen zwei Besuchen um 0,3 % zu dunkel.
- Abschnitt 11: Die Güte der Profilanpassung und Vergleichssterne außer dem
  Begleiter sind nachgeholt. Gegen acht Vergleichssterne ist der Kandidat in
  den drei frühen Besuchen 1,72 ± 0,36 % dunkler; mit einer erlaubten
  Geraden im Bezugszeitraum 1,3 ± 0,6 %.

## Nachtrag vom 23.12.2026, 03:25 Uhr MEZ

- Kurzfassung: "Was hält: Die Infrarot-Senkung von Kandidat 13 selbst." Nach
  der sechsten Nachprüfung ist sie wahrscheinlich, aber nicht gesichert:
  über zwölf Lesarten 1,1 bis 1,8 % und 1,6 bis 4,4 Standardfehler, und in
  der besser angepassten Hälfte der Aufnahmen zeigt die Summe beider Sterne
  keine gesicherte Senkung. Siehe
  `2026-12-23_sechste_nachpruefung_blenden_und_bildguete.md`.
- Abschnitt 11: Eine zweite Messweise ohne Profilanpassung (Blenden) und die
  Warnzeichen der Einzelaufnahmen sind inzwischen geprüft, im selben
  Eintrag.
