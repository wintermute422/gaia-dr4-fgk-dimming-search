# Plan: Nachbar-Kontrolle für die fünf nicht prüfbaren Kandidaten

Festgelegt am 23. Dezember 2026, 14:05 Uhr MEZ, vom Schreib-Thread, bevor eine
Messreihe eines Vergleichssterns abgerufen oder angesehen wurde. NACHTRÄGLICH
(post hoc): nicht Teil der festgeschriebenen Pläne. Anlass: Der Datenserver des
Gaia-Archivs antwortet wieder; der Gutachter hat angeregt, Kandidat 6 mit
seinem Begleiter in denselben Durchgängen zu vergleichen.

## Ausgangslage

Die festgeschriebene Nachbar-Kontrolle (Zusatzplan 2, Zusatz A; `nachbarn.py`)
vergleicht jeden Stern mit anderen Sternen der Stichprobe, die im selben
Durchgang gemessen wurden. Für acht der 13 Kandidaten lautet das Urteil
"allein". Für fünf (Kandidaten 2, 3, 4, 6, 7) lautet es "nicht prüfbar", weil
kein Stern der Stichprobe in den Durchgängen des Ereignisses gemessen wurde.
Gaia DR4 veröffentlicht Einzelmessungen aber für alle Quellen. Vergleichssterne
außerhalb der Stichprobe gibt es also.

## Was festliegt, bevor ich die Messreihen sehe

1. Vergleichssterne. Für jeden der fünf Kandidaten: die acht nächsten Quellen
   aus `gaiadr4.gaia_source` mit G < 13, Abstand 10 Bogensekunden bis 0,7 Grad
   (die Grenzen der festgeschriebenen Kontrolle), die nicht zur Stichprobe
   gehören. Benutzt werden davon die sechs nächsten, die nach der Reinigung
   mindestens zehn gültige Messungen in G haben (die Mindestzahl aus
   `nachbarn.einzelmessungen`). G < 13, weil Gaia bis dorthin dasselbe
   Messfenster (2D) verwendet wie bei den Kandidaten; damit gilt die
   festgeschriebene Regel für Einzelmessungen unverändert.
2. Zusätzlich und getrennt berichtet: der Begleiter von Kandidat 6 (Gaia DR3
   5773607957721187584, G = 15,07, 21,1 Bogensekunden). Er ist schwächer als 13
   und hat ein anderes Messfenster. Für ihn, und nur für ihn, ersetze ich die
   Bedingungen G2 (Art der Bildauswertung) und G6 (Messfenster heller Sterne)
   der Reinigungsregel durch den bei ihm häufigsten Wert des jeweiligen
   Kennzeichens. Das lege ich an den Kennzeichen fest, nicht an den
   Helligkeiten. Alle anderen Bedingungen (G1, G3, G4, G5, G7) bleiben.
3. Prüfung. Die festgeschriebene Funktion `nachbarn.pruefe_ereignis`,
   unverändert: Messungen der Vergleichssterne innerhalb von 60 Sekunden um die
   Durchgänge des Ereignisses; "gemeinsam", wenn sie im Mittel mit mindestens
   dreifachem Fehler und um mindestens die Hälfte der Stärke des Ereignisses in
   dieselbe Richtung abweichen, sonst "allein"; "nicht prüfbar", wenn keine
   solche Messung vorliegt. Durchgänge des Ereignisses und Stärke wie im
   festgeschriebenen Lauf (bereinigte Einzelmessungen von Beginn minus 0,5 bis
   Ende plus 0,5 Tage; Stärke = Ausschlag des Ereignisses).
4. Aussagekraft (neu, weil Vergleichssterne ungleich hell sind). "Allein" zählt
   nur dann als aussagekräftig, wenn eine gemeinsame Verdunkelung von der
   halben Stärke des Ereignisses den dreifachen Fehler erreicht hätte:
   erwartetes Sigma = Summe über die Vergleichsmessungen von (halbe Stärke /
   übliche Schwankung des Sterns), geteilt durch die Wurzel der Anzahl,
   mindestens 3. Sonst heißt das Urteil "allein, nicht aussagekräftig".
5. Gegenproben. (a) Derselbe Rechenweg, auf die acht prüfbaren Kandidaten mit
   den Sternen der Stichprobe angewandt, muss die Zahlen des festgeschriebenen
   Laufs wiedergeben (`zusatz2_ereignisse.csv`). (b) Fehlalarm: dieselbe Prüfung
   an jedem Besuch des Kandidaten außerhalb des Ereignisses, als wäre er ein
   Ereignis derselben Stärke; berichtet wird, wie oft "gemeinsam" herauskommt.

## Was die Urteile bedeuten

- "gemeinsam": Das Ereignis dieses Kandidaten erfüllt das festgeschriebene
  Merkmal einer Störung, die alle Sterne eines Durchgangs trifft. Das kommt
  ins Paper, deutlich. Der Kandidat bleibt in der Zählung, weil der Plan
  "gemeinsam" als Kennzeichen führt und nicht als Ausschlussgrund.
- "allein", aussagekräftig: Eine Störung, die alle Sterne dieser Durchgänge
  gleich trifft, ist in dieser Höhe ausgeschlossen. Mehr nicht.
- "allein, nicht aussagekräftig" oder "nicht prüfbar": kein Erkenntnisgewinn,
  wird so berichtet.

## Was die Prüfung nicht kann

Sie sieht nur Störungen, die mehrere Sterne eines Durchgangs gemeinsam treffen
(Lage des Satelliten, Durchlässigkeit, Untergrund). Fehler, die am einzelnen
Stern hängen (sein Messfenster, die Belichtungssteuerung heller Sterne, die
Eichung bei seiner Helligkeit), sieht sie nicht. Die Kandidaten haben G von
rund 8 bis 10 und werden mit verkürzter Belichtung gemessen; Vergleichssterne
zwischen G = 12 und 13 nicht, der Begleiter von Kandidat 6 erst recht nicht.
Die Einschränkung steht schon im Paper und gilt hier unverändert.

## Nachtrag vom 23. Dezember 2026, 15:35 Uhr MEZ

Geschrieben, bevor eine Messreihe eines Vergleichssterns abgerufen war: Der
Datenserver bricht seit etwa 14:15 Uhr jede Anfrage ab, im Ordner der Abrufe
liegt keine einzige Messreihe.

Berichtigung zu Punkt 2: Der Begleiter von Kandidat 6 hat in DR4 dieselbe
Kennnummer wie in DR3 (5773607957721187584), G = 15,10, Abstand 21,07
Bogensekunden. Mein Programm hatte die Nummer beim Lesen einer Tabellenzeile
verfälscht (Rundung als Gleitkommazahl); das ist behoben. Laut
`gaiadr4.all_source_flags` gibt es für ihn und für alle 40 gewählten
Vergleichssterne Einzelmessungen.

Anlass für den neuen Punkt 6: Beim Nachlesen fiel mir auf, dass Anhang E des
Papers zu den acht prüfbaren Kandidaten nur eine von zwei gerechneten
Kennzahlen nennt. Die 27 Vergleichsmessungen in den Ereignissen sind im Mittel
0,18 % zu dunkel (bei sieben von acht Kandidaten mit diesem Vorzeichen). Das
Paper nennt dazu die Zufallswahrscheinlichkeit für das Mittel (0,07) und
spricht von einem schwachen Hinweis. `kandidaten_durchgaenge.py` hat aber auch
die Summe der Abweichungen in Einheiten der Schwankung jedes Sterns gerechnet
(genauere Sterne zählen mehr); deren Zufallswahrscheinlichkeit ist 0,007. Das
Paper nennt also die schwächere der beiden Zahlen. Das berichtige ich im
nächsten Bau, unabhängig vom Ausgang dieser Prüfung.

6. Wiederholung an unabhängigen Sternen. Wenn ein kleiner Teil der gemessenen
   Tiefen allen Sternen eines Durchgangs gemeinsam ist, müssen auch die neuen
   Vergleichssterne der fünf Kandidaten in den Durchgängen der Ereignisse etwas
   zu dunkel sein. Ich rechne dieselben zwei Kennzahlen auf demselben Weg wie
   `kandidaten_durchgaenge.py`: Messungen der benutzten Vergleichssterne
   innerhalb von 60 Sekunden um die Durchgänge des Kandidaten im Ereignis,
   verglichen mit Stichproben gleicher Größe aus den übrigen gemeinsamen
   Durchgängen (100.000 Ziehungen, Startwert 20261219).
   - Hauptkennzahl: Summe der Abweichungen in Einheiten der Schwankung, geteilt
     durch die Wurzel der Anzahl, einseitig in Richtung dunkler. Der Befund
     gilt als wiederholt, wenn die Zufallswahrscheinlichkeit unter 0,05 liegt.
   - Nebenkennzahl: das Mittel in Prozent mit seinem Zufallsfehler. Nach den
     acht prüfbaren Kandidaten erwartet: etwa +0,18 %.
   - Als Beschreibung, ohne Urteil: beide Kennzahlen für alle 13 Kandidaten
     zusammen, und für die neuen Vergleichssterne getrennt nach G < 12 und
     G ≥ 12.
   - Gegenprobe des Rechenwegs: Für die acht prüfbaren Kandidaten muss mein
     Programm die Werte aus `kandidaten_nachbarn_gegenprobe.csv` wiedergeben
     (27 Messungen, Kennzahl 3,89, Mittel 0,178 %).
   Einschränkung, vorab festgehalten: Die neuen Vergleichssterne sind meist
   schwächer (G 9,3 bis 12,9) als die Sterne der Stichprobe. Gaia belichtet
   Sterne heller als etwa G = 12 verkürzt, und die Eichung läuft je
   Belichtungsstufe getrennt. Bleibt die Wiederholung aus, schließt das einen
   gemeinsamen Anteil unter gleich hellen Sternen nicht aus. Tritt sie ein,
   spricht das für eine Störung des ganzen Durchgangs.

Keines dieser Ergebnisse ändert die Zählung der 13 Kandidaten.

## Zweiter Nachtrag vom 23. Dezember 2026, 15:37 Uhr MEZ

Weiterhin vor dem ersten Abruf einer Vergleichsmessreihe (der Datenserver
liefert nicht). Gerechnet habe ich inzwischen nur mit den gespeicherten
Messreihen der Stichprobe, also an den acht prüfbaren Kandidaten.

Präzisierung zu Punkt 6, Zufallsvergleich. Das bisherige Programm zieht
einzelne Messungen aus den übrigen gemeinsamen Durchgängen. Die
Vergleichssterne eines Besuchs sind aber nicht unabhängig voneinander; genau
ein solcher gemeinsamer Anteil wird ja geprüft. Bei sechs Vergleichssternen je
Durchgang macht das den Zufallsvergleich zu eng. Für das Urteil ziehe ich
deshalb ganze Besuche des Kandidaten (Durchgänge im Abstand von weniger als
`suche.PAAR_STUNDEN`): je Kandidat so viele Besuche außerhalb des Ereignisses,
wie das Ereignis Besuche mit Vergleichsmessungen hat, mit Zurücklegen; die
Kennzahlen aus allen Vergleichsmessungen der gezogenen Besuche. Die Ziehung
einzelner Messungen gebe ich daneben an.

- Für das Urteil "wiederholt" in Punkt 6 gilt: Hauptkennzahl, Ziehung ganzer
  Besuche, Zufallswahrscheinlichkeit unter 0,05.

Was das für die acht prüfbaren Kandidaten heißt (27 Vergleichsmessungen in 13
Besuchen, Kennzahl 3,89, Mittel 0,178 %; mein Programm gibt die Werte von
`kandidaten_nachbarn_gegenprobe.csv` wieder):

| Zufallsvergleich | Hauptkennzahl | Mittel |
|---|---|---|
| einzelne Messungen gezogen (bisher) | P = 0,007 | P = 0,07 |
| ganze Besuche gezogen | P = 0,036 | P = 0,15 |

Damit nehme ich den Satz aus dem ersten Nachtrag zurück, das Paper nenne "die
schwächere der beiden Zahlen" und unterschätze den Hinweis. Die 0,007 ist zu
günstig, weil die Vergleichssterne eines Besuchs auch sonst gemeinsam
schwanken. "Schwacher Hinweis" im Paper bleibt richtig. Im nächsten Bau nenne
ich beide Kennzahlen mit beiden Zufallsvergleichen.

## Nachtrag vom 24. Dezember 2026, 09:00 Uhr MEZ (nach dem Ergebnis)

Der Datenserver antwortet seit dem Morgen des 24. Dezember wieder. Die 41
Messreihen (40 Vergleichssterne und der Begleiter von Kandidat 6) habe ich
zwischen 08:12 und 08:38 Uhr MEZ abgerufen; danach hat das Programm gerechnet.

Was sich am Programm vor dem Ergebnis geändert hat: eine Stelle. Die Prüfung,
ob eine Antwort des Archivs eine Tabelle ist, verlangte, dass die Antwort mit
"source_id" beginnt. Die Tabelle beginnt aber mit der Spalte "solution_id"; das
Programm wies deshalb jede Antwort ab (zwei Versuche für den Begleiter von
Kandidat 6 am Morgen des 24. Dezember). Berichtigt um 08:10 Uhr MEZ: Angenommen
wird eine Tabelle mit den Spalten source_id und g_obs_time und mindestens einer
Zeile. Bis dahin war keine Messreihe eines Vergleichssterns gespeichert oder
angesehen. Die Fassung des Programms von vor dem Abruf liegt im Archiv (Stand
vom 23. Dezember, 18:44 Uhr MEZ); der Vergleich zeigt genau diese eine
Änderung.

Ergebnis in Kürze (Einzelheiten in `nachbarn_nicht_pruefbare.log` und im
Laborbuch vom 24. Dezember):

- Gegenprobe (a): 13 von 13 Urteilen des festgeschriebenen Laufs wiedergegeben.
- Alle fünf Kandidaten "allein" und aussagekräftig: gemessen -1,4 bis +1,6 Sigma in
  Richtung dunkler, bei halber Stärke erwartet 34 bis 59.
- Gegenprobe (b): 1 von 204 Besuchen außerhalb der Ereignisse "gemeinsam".
- Begleiter von Kandidat 6: nur in einem der zwei Durchgänge gemessen (1,5 % heller
  als üblich); erwartetes Sigma 2,6, also "allein, nicht aussagekräftig".
- Punkt 6: nicht wiederholt (Kennzahl +0,47, ganze Besuche gezogen: P = 0,44;
  Mittel +0,01 ± 0,27 %).

Nach dem Ergebnis ergänzt, nicht Teil des Plans, nur Beschreibung: Drei der 30
benutzten Vergleichssterne sind selbst veränderlich (übliche Schwankung 5 bis 9
%). Die Prüfung gewichtet mit der Schwankung und hängt kaum an ihnen, das
einfache Mittel in Prozent aber schon. Das Programm gibt deshalb zusätzlich
dieselben Größen ohne Vergleichssterne mit einer Schwankung über 2 % aus (die
Grenze, die die Suche an ihre eigenen Sterne stellt). Ohne sie weichen die
Vergleichssterne je Kandidat im Mittel höchstens 0,06 % vom Normalwert ab, und
Punkt 6 ergibt +0,005 ± 0,036 % (Kennzahl +0,52, P = 0,45). Die Urteile und
alle Zahlen des Plans sind davon unberührt; die Tabellen je Kandidat und je
Stern sind bytegleich mit denen vor der Ergänzung.

Berichtigung zu "Was die Prüfung nicht kann": Dort steht, die Kandidaten hätten
G von rund 8 bis 10. Die fünf Kandidaten dieser Prüfung haben G = 8,6 bis 11,2,
alle 13 liegen zwischen 8,4 und 11,2. An der Einschränkung ändert das nichts:
Alle sind heller als G = 12. Von den 30 benutzten Vergleichssternen sind 23
schwächer als ihr Kandidat (im Median um 1,4 mag) und 14 schwächer als G = 12.

## Nachtrag vom 24. Dezember 2026, 10:26 Uhr MEZ (nach der Gegenlesung)

Der Gutachter hat diese Kontrolle am Vormittag des 24. Dezember von der Auswahl
der Sterne an mit eigenen Abrufen und eigenem Programm wiederholt (fünfzehnte
Runde; `gutachten/2026-12-22_nachpruefung.md`, Abschnitt 24). Er erhält jede
Zahl. Vier Dinge stelle ich hier richtig oder ergänze sie.

**Berichtigung zum Nachtrag von 09:00 Uhr.** Dort steht, bis zur Berichtigung
der Annahmeprüfung sei keine Messreihe "gespeichert oder angesehen" gewesen.
Richtig ist: Keine war im Datenordner gespeichert, und keine war ausgewertet.
Um den Fehler zu finden, habe ich aber die Antwort des Archivs für den
Begleiter von Kandidat 6 um 08:10 Uhr MEZ von Hand abgerufen (in einen eigenen
Prüfordner) und angesehen. Sicher angezeigt wurden die Kopfzeile mit den
Spaltennamen und die Zahl der Zeilen (96 Durchgänge). Ob auch erste Zeilen der
Tabelle mit Zeiten und Flüssen im Ausschnitt standen, kann ich nicht mehr
belegen; die ersten Zeilen der Datei stammen von Tag 1702 an, das Ereignis von
Kandidat 6 liegt bei Tag 2533 und 2546. Gerechnet, gemittelt oder gezeichnet
habe ich daraus nichts. Während der Abruf lief (gegen 08:30 Uhr MEZ), habe ich
außerdem an den ersten gespeicherten Dateien geprüft, dass Lesen und Reinigung
laufen, und dabei nur Anzahlen angesehen (Durchgänge, gültige Messungen). Am
Programm habe ich danach bis zum Ergebnis nichts geändert.

**"Stärke" ist der tiefste Besuch.** Der Plan sagt "Stärke = Ausschlag des
Ereignisses", und so rechnet das festgeschriebene Programm (zusatz2_lauf.py
übergibt den Ausschlag). Das Paper nennt diese Größe Tiefe (delta_max) und
nennt "Stärke" das Mittel über die Besuche; es sprach hier irrtümlich von der
halben Stärke und ist berichtigt. Mit der mittleren Stärke in G statt des
tiefsten Besuchs ändert sich kein Urteil, weder bei den acht prüfbaren
Kandidaten noch bei den fünf neuen (erwartetes Sigma 34 bis 55, Gegenprobe
(b) 1 von 204).

**Ergänzung 2, nach dem Ergebnis, nicht Teil des Plans, nur Beschreibung**
(angeregt vom Gutachter, mit meinem Programm gerechnet; Schlüssel mit "e2" in
der Zahlentabelle; die Tabellen je Kandidat und je Stern sind bytegleich mit
denen davor, alle 245 bisherigen Zahlen unverändert):

- Der "Fehler" der Prüfung ist nominell. In den 204 Besuchen außerhalb der
  Ereignisse hat dieselbe Kennzahl eine robuste Breite von 1,5 statt 1 und
  liegt in 18 im Betrag über 3 (elfmal darüber, siebenmal darunter; größte
  Werte +9,9 und -11,1). "Gemeinsam" verhindert dort die zweite Bedingung, das
  Mittel von mindestens der halben Tiefe. Die Werte der Ereignisse (-1,4 bis
  +1,6) liegen mitten in dieser Verteilung, die erwarteten (34 bis 59) weit
  außerhalb.
- In Prozent: Das Mittel der ruhigen Vergleichssterne liegt in den zehn
  Besuchen der Ereignisse zwischen 0,12 % heller und 0,10 % dunkler. In den
  204 übrigen Besuchen hat es eine robuste Breite von 0,07 %; über 0,2 % im
  Betrag liegen 19, über 0,5 % vier, der größte Betrag ist 0,67 %.
- Nur Messungen derselben Detektorreihe und desselben Teleskops (42): alle
  fünf "allein" und aussagekräftig (Sigma -1,1 bis +2,2, erwartet 20 bis 51).
- Nur Vergleichssterne heller als G = 12 (16 Sterne, 41 Messungen): alle fünf
  "allein" und aussagekräftig (Sigma -3,7 bis +1,0, erwartet 9 bis 57). Der
  Wert -3,7 gehört zu Kandidat 7 und zeigt in die Gegenrichtung (heller). Am
  dünnsten ist Kandidat 6: drei Messungen, erwartet 8,9, und alle seine
  Vergleichssterne sind mindestens 2,8 mag schwächer als er.

**Genauer gesagt.** Der Begleiter von Kandidat 6 ist in beiden Durchgängen des
Ereignisses aufgenommen; im ersten hat die Messung nur sieben Detektoren und
fällt an der Reinigungsregel (G1), sie liegt 0,35 % unter seinem Median. Die
1,4 mag im Nachtrag von 09:00 Uhr sind der Median des Unterschieds aller 30
Vergleichssterne; unter den 23 schwächeren sind es 1,7 mag. Von den vier
Durchgängen des Ereignisses von Kandidat 7 sind zwei die beiden Einträge
desselben Durchgangs (Tag 3062,30); es sind also 13 Durchgänge durch die
Brennebene, nicht 14. Drei der benutzten Vergleichssterne (G = 12,69, 12,80 und
12,93) haben das Messfenster heller Sterne nur in 92, 92 und 63 % ihrer
Durchgänge, ein vierter (G = 12,67) in 97 %; die übrigen Durchgänge verwirft
die Reinigungsregel (G6).

## Nachtrag vom 24. Dezember 2026, 10:52 Uhr MEZ (Berichtigung des Nachtrags von 10:26 Uhr)

Im Nachtrag von 10:26 Uhr steht, in den 18 Besuchen mit einer Kennzahl im
Betrag über 3 verhindere die zweite Bedingung das Urteil "gemeinsam". Das ist
ungenau. 11 der 18 liegen in Richtung dunkler, 7 in Richtung heller. In zehn
der 11 verhindert nur die zweite Bedingung das Urteil; der elfte ist der eine
Fall "gemeinsam" der Gegenprobe (b). In den 7 in Richtung heller scheitert
schon die erste Bedingung. Das Paper nennt es seit dem Bau von 10:39 Uhr so.
An den Zahlen und Urteilen ändert das nichts.
