# Zusatzplan 2: Nachbar-Kontrolle, Sammeltest, Infrarot-Vergleich, Prüfpaket, Messgenauigkeit

**Stand: Entwurf vom 17. Dezember 2026. Noch nicht festgeschrieben.** Die
Zahlen gelten erst, wenn Christian O. Menz zugestimmt hat. Danach dürfen sie
nicht mehr geändert werden.

**Grundsatz.** Der Analyseplan (26. November), der Zusatzplan (9. Dezember) und
die Regel für Einzelmessungen (11. Dezember) bleiben unverändert. Dieser Plan
fügt fünf Auswertungen hinzu, die dieselben Messreihen benutzen. Keine davon
ändert eine Schwelle der bisherigen Suchen, und keine entfernt einen
Kandidaten aus den Listen.

**Anlass.** Seit dem Start von DR4 sind mehrere Suchen nach Verdunkelungen
erschienen (Übersicht im Laborbuch vom 17. Dezember). Alle suchen tiefe
Ereignisse am ganzen Himmel, keine gibt eine geprüfte Häufigkeit an. Die
Zusätze stärken, was unsere Arbeit davon unterscheidet: gemessene
Fehlerquellen und Grenzen auch unterhalb der Einzelschwelle.

**Was ich gesehen habe, bevor die Zahlen feststanden.**
- Sammelzahlen der 360 Probesterne im Projektordner (wie viele schwache
  Läufe, wie breit die Streuung). Keinen einzelnen Stern, keine Liste, kein Bild.
- Den Infrarot-Katalog AllWISE für alle 40.805 Sterne, als Verteilung. Darin
  stecken keine Gaia-Messreihen.
- Tabbys Stern, der nicht zur Stichprobe gehört.

Programme: `code/nachbarn.py`, `code/sammeltest.py`, `code/infrarot.py`,
`code/pruefpaket.py`, `code/genauigkeit.py`, Lauf `code/zusatz2_lauf.py`,
Probeläufe `code/test_sammel.py` und `code/test_zusatz2.py`, Daten
`code/lade_zusatzdaten.py`.

## A: Nachbar-Kontrolle

**Frage.** Wie viel von dem, was wir messen, kommt vom Instrument und nicht
vom Stern?

**Idee.** Gaia hat zwei Teleskope mit einem Gesichtsfeld von 0,7 Grad. Zwei
Sterne der Stichprobe, die näher als 0,7 Grad beieinanderstehen, laufen oft im
selben Durchgang durch dasselbe Teleskop, innerhalb einer Minute. Was beide in
diesem Durchgang gemeinsam zeigen, kann nicht von einem der Sterne stammen. In
der Stichprobe gibt es 31.734 solche Paare. Ob die beiden Sterne räumlich
zusammengehören, spielt keine Rolle.

**Festlegungen.**
- Paar: Abstand zwischen 10 Bogensekunden und 0,7 Grad (2.520 Bogensekunden).
  Unter 10 Bogensekunden stören sich die Bilder gegenseitig.
- Gleichzeitig: Messzeiten weniger als 60 Sekunden auseinander.
- Benutzt werden die bereinigten Messungen (Regel vom 11. Dezember).

**Drei Auswertungen.**
1. *Gleichlauf.* Korrelation der gleichzeitigen Abweichungen beider Sterne,
   jede in Vielfachen der eigenen üblichen Schwankung, gekappt bei 5.
   Berichtet für alle Paare, für Paare unter 5 Bogenminuten und für Paare in
   derselben Detektorreihe. 0 heißt unabhängig.
2. *Gemeinsame Ausreißer.* Wie oft ist der Nachbar ein Ausreißer (mehr als
   3-fache Schwankung, dunkel und hell getrennt), wenn der Stern im selben
   Durchgang einer ist, verglichen mit dem Wert bei Unabhängigkeit.
3. *Prüfung jedes Ereignisses.* Für jede Verdunkelung der Hauptsuche und jede
   Aufhellung (Z1): Alle Messungen der Nachbarn in den Durchgängen des
   Ereignisses. Das Ereignis heißt **gemeinsam**, wenn die Nachbarn im Mittel
   in dieselbe Richtung abweichen, mit mindestens 3-fachem Fehler und
   mindestens der halben Stärke des Ereignisses. Sonst **allein**. Ohne
   gleichzeitig gemessenen Nachbarn: **nicht prüfbar**.

**Folge für die Kandidaten.** "Gemeinsam" ist eine Kennzeichnung. Solche
Ereignisse bleiben in der Liste und werden getrennt gezählt, wie die
Kennzeichnungen im Zusatzplan. Der Anteil "gemeinsam" unter den prüfbaren
Ereignissen ist unsere gemessene Untergrenze für den Anteil der Messeffekte.

**Grenzen.** Die Kontrolle sieht nur Störungen, die das ganze Gesichtsfeld
treffen. Störungen eines einzelnen Detektors, eines einzelnen Bildes oder
durch einen engen Nachbarstern sieht sie nicht. Im Probelauf mit künstlichen
Nachbarn erkennt sie eine gemeinsame Verdunkelung in 92 bis 100 Prozent der
Fälle und nennt keine einzige alleinige Verdunkelung "gemeinsam".

## B: Sammeltest unterhalb der Einzelschwelle

**Frage.** Gibt es über alle ruhigen Sterne zusammen mehr schwache,
zusammenhängende Verdunkelungen als schwache, zusammenhängende Aufhellungen,
und mehr, als der Zufall erwarten lässt?

**Festlegungen.**
- Brauchbare Sterne wie in der Hauptsuche (mindestens 30 Besuche, höchstens
  2 Prozent Dauerschwankung), bereinigte Messreihen.
- Besuche, die zu einem Ereignis der Hauptsuche oder von Z1 gehören, zählen
  nicht mit. Sie sind dort schon gezählt.
- **Schwacher Lauf:** mindestens 2 Besuche in Folge, die alle in dieselbe
  Richtung um mehr als 0,5 Prozent und mehr als das 3-Fache der üblichen
  Schwankung abweichen.
- **In drei Farben bestätigt:** Blau und Rot weichen im Lauf in dieselbe
  Richtung ab, jeweils mit mindestens 3-fachem Fehler (Definition von Z2).
- **Zufallserwartung:** dieselben Besuche des Sterns in 200 zufälligen
  Reihenfolgen. Das erhält die Verteilung der Abweichungen samt ihrer
  Schieflage durch Fehlmessungen und zerstört nur den zeitlichen Zusammenhang.
- **Überschuss** je Richtung: gezählte Läufe minus Zufallserwartung.
  **Schieflage:** Überschuss dunkel minus Überschuss hell. Unsicherheit durch
  Ziehen mit Zurücklegen über die Sterne (2.000-mal).

**Hauptzahl.** Die Schieflage der in drei Farben bestätigten Läufe. Alle
anderen Zahlen (alle Läufe, beide Richtungen einzeln) werden mitberichtet.

**Wann wir von einem Befund sprechen.** Nur wenn alle drei Bedingungen gelten:
1. Die Hauptzahl liegt mindestens 3 Unsicherheiten über null.
2. Sie bleibt über 3 Unsicherheiten, wenn alle Läufe wegfallen, die die
   Nachbar-Kontrolle (A, Auswertung 3) als "gemeinsam" kennzeichnet. Die
   Zufallserwartung bleibt dabei unverändert.
3. Sie bleibt über 3 Unsicherheiten ohne Sterne mit einem Gaia-Nachbarn
   innerhalb von 10 Bogensekunden, der mehr als 1 Prozent des Lichts beiträgt.
   Das trifft 6.297 der 40.805 Sterne (Liste aus Gaia DR3 bei IRSA,
   `daten/nachbarn_gaia.csv`).

Sonst berichten wir eine Obergrenze. Ein Befund hieße: Es gibt mehr schwache
Verdunkelungen als Aufhellungen. Über die Ursache (Staub, Sternflecken, ein
unerkannter Messeffekt) sagt der Test nichts.

**Obergrenze.** Aus dem Einsetz-Test folgt, wie viele bestätigte dunkle Läufe
ein Ereignis gegebener Tiefe und Dauer im Mittel erzeugt (Ausbeute). Die
Obergrenze für den Anteil der Sterne mit einem solchen Ereignis ist
(Schieflage, mindestens null, plus 1,645 Unsicherheiten), geteilt durch
(Zahl der Sterne mal Ausbeute). Berichtet für 0,5, 1, 1,5 und 2 Prozent Tiefe
und 30, 100 und 300 Tage Dauer.

**Probelauf (300 brauchbare Probesterne, nur Sammelzahlen).**

| | dunkel | Zufall | hell | Zufall | Schieflage |
| --- | --- | --- | --- | --- | --- |
| alle schwachen Läufe | 13 | 7,2 | 1 | 1,2 | 6,0 ± 3,1 |
| in drei Farben bestätigt | 5 | 2,3 | 0 | 0,1 | 2,7 ± 2,0 |

Einzelne Besuche über der Grenze sind schon vor jeder Lauf-Bildung
unsymmetrisch: 173 dunkle gegen 67 helle. Fehlmessungen fallen also
überwiegend zu dunkel aus. Genau deshalb vergleicht der Test mit gemischten
Reihenfolgen und nicht einfach dunkel mit hell.

Ausbeute an bestätigten dunklen Läufen je Stern (graue Verdunkelung eingesetzt):

| Tiefe | 30 Tage | 100 Tage | 300 Tage |
| --- | --- | --- | --- |
| 0,5 % | 0,003 | 0,017 | 0,043 |
| 1,0 % | 0,047 | 0,327 | 0,472 |
| 1,5 % | 0,103 | 0,490 | 0,613 |
| 2,0 % | 0,147 | 0,583 | 0,710 |

Daraus die erwartete Schärfe bei rund 37.000 brauchbaren Sternen, falls keine
Schieflage auftritt: Obergrenze etwa 0,3 Prozent der Sterne für 1 Prozent
Tiefe und 100 Tage, 0,2 Prozent für 1 Prozent und 300 Tage, 0,14 Prozent für
2 Prozent und 300 Tage. Für 0,5 Prozent Tiefe ist der Test fast blind.

**Grenzen.** Der Probelauf zeigt schon bei 300 Sternen einen kleinen
Überschuss dunkler Läufe (knapp 2 Unsicherheiten). Bei allen Sternen wird
eine Schieflage dieser Größe deutlich messbar sein. Ob sie von den Sternen
kommt, entscheiden erst die Bedingungen 2 und 3. Ich rechne eher mit einem
Messeffekt.

## C: Vergleich nach Infrarot-Überschuss

**Frage.** Verdunkeln sich Sterne mit einem warmen Staubgürtel häufiger als
Sterne ohne?

**Begründung.** Bell u. a. 2026 finden vorüberziehende Kometen bei 2 von 25
Sternen mit extremem Staubgürtel. Im Analyseplan ist der Infrarot-Überschuss
nur ein Filter (Schritt 4). Hier wird die Stichprobe **vorab** eingeteilt,
ohne Blick auf die Messreihen.

**Einteilung** (Verfahren nach Patel u. a. 2014, vereinfacht).
- Daten: Katalog AllWISE, Abgleich an der auf 2010,5 zurückgerechneten
  Position, Umkreis 4 Bogensekunden. Gefunden: 40.535 von 40.805 Sternen.
- Farben: W3 − W4 (Überschuss bei 22 Mikrometer) und W2 − W3 (bei 12 Mikrometer).
- Brauchbar ist eine Farbe, wenn: beide Messungen mit Fehlerangabe, genau
  eine Quelle angepasst (nb = 1, na = 0), keine ausgedehnte Quelle, kein
  Hinweis auf Bildfehler, Güte der Anpassung unter 2, nicht überbelichtet
  (W3 schwächer als 3,8, W2 schwächer als 6,7), galaktische Breite mindestens
  10 Grad.
- Normalfarbe: Median in Stufen von 0,1 in BP − RP. Überschuss = Farbe minus
  Normalfarbe, geteilt durch den Messfehler.
- Schwelle: der kleinste Wert ab 3, bei dem die gespiegelte negative Seite
  höchstens 2 Prozent der positiven ausmacht. Ergebnis: **3,0** bei 22
  Mikrometer (227 Sterne darüber, 1 gespiegelt darunter) und **5,0** bei 12
  Mikrometer (5 darüber, 0 darunter).

| Gruppe | Sterne |
| --- | --- |
| mit Überschuss | 229 |
| kein Überschuss | 26.109 |
| nicht prüfbar | 14.467 |

Diese Einteilung ist mit dem Festschreiben eingefroren.

**Vergleich.**
- *Hauptvergleich:* Anteil der brauchbaren Sterne mit mindestens einer
  Verdunkelung der Hauptsuche (in drei Farben sichtbar oder nicht prüfbar), mit
  Überschuss gegen ohne. Einseitiger exakter Test nach Fisher. Von einem
  Unterschied sprechen wir ab einer Zufallswahrscheinlichkeit unter 1 Prozent.
- *Gegenprobe:* derselbe Vergleich für Aufhellungen. Dort erwarten wir keinen
  Unterschied.
- *Zweitvergleich:* der Sammeltest (B) getrennt für beide Gruppen.

**Was der Vergleich leisten kann.** Wenig, und das gehört in den Bericht. Von
229 Sternen werden etwa 190 brauchbar sein. Bei der bisherigen Anschlagsrate
(0,4 Prozent) wäre 1 Stern durch Zufall zu erwarten. Der Test schlägt erst
bei 4 oder mehr an, also wenn Sterne mit Überschuss sich mindestens etwa
fünfmal so oft verdunkeln. Jeder einzelne Anschlag in dieser Gruppe ist aber
für sich ein Kandidat erster Ordnung.

**Grenzen.** WISE findet nur warmen Staub und nur, wenn er mindestens etwa 30
Prozent zur Helligkeit bei 22 Mikrometer beiträgt (Einsetz-Test: 30 Prozent
werden zu 30 Prozent gefunden, 100 Prozent zu 72 Prozent). Kalte Staubgürtel
wie der Kuipergürtel bleiben unsichtbar. Ein Drittel der Stichprobe ist nicht
prüfbar, vor allem wegen der Milchstraßenebene und zu schwacher Sterne.

## D: Prüfpaket je Kandidat

Für jeden Stern, der die Filter 1 bis 4 des Analyseplans übersteht. Es ergänzt
Schritt 5 (Gegenprobe und Einzelansicht) und entscheidet nichts von selbst.

1. **Umgebung.** Gaia-Nachbarn innerhalb von 10 Bogensekunden mit ihrem Anteil
   am Licht. Einträge des Sterns in den DR4-Tabellen zu Doppelsternen,
   Veränderlichen und Scheinsignalen.
2. **Nachbar-Kontrolle** (A, Auswertung 3).
3. **Infrarot über die Zeit.** NEOWISE-Einzelaufnahmen 2014 bis 2024, je Besuch
   gemittelt. Vergleich der Besuche im Ereignis (200 Tage Rand) mit allen
   anderen. Aufleuchten ab 3-fachem Fehler wird vermerkt.
4. **Weitere DR4-Zeitreihen**, soweit für den Stern vorhanden: Einzelspektren in
   Blau und Rot (ändert sich die Farbe wie bei Staub?), Einzelpositionen
   (wandert der Lichtschwerpunkt im Ereignis? dann war es ein Nachbarstern),
   Einzelgeschwindigkeiten.
5. **Kennzeichnungen des Gaia-Teams** an den Messungen des Ereignisses
   (`vari_epoch_flags`, Bit 6 und 7), wie im Regelblatt angekündigt.

Das Ergebnis jedes Punktes steht bei jedem Kandidaten in der Liste.

**Stand.** Punkt 1 und 3 sind an Tabbys Stern ausprobiert: Nachbar in 1,9
Bogensekunden mit 0,5 Prozent des Lichts; im Infraroten über zehn Jahre auf
etwa 0,4 Prozent gleich hell, kein Aufleuchten während der Einbrüche 2017 und
2018. Punkt 4 ist programmiert, aber ungetestet, weil der Datenserver des
Gaia-Archivs am 17. Dezember gestört war.

**Grenzen.** Mehr als die Hälfte unserer Sterne ist für NEOWISE zu hell (W1
heller als 8). Die Werte sind dann verfälscht, Änderungen aber noch grob
erkennbar. Die DR4-Einzelspektren sind nach Mahlke u. a. 2026 nur teilweise
geeicht.

## E: Messgenauigkeit heller Sterne

Beschreibend, ohne Regel. Aus den bereinigten Einzelmessungen aller brauchbaren
Sterne: übliche Abweichung einer Einzelmessung vom Normalwert des Sterns, nach
Helligkeitsstufe, Teleskop, Detektorreihe und Halbjahr. Dazu die mittlere
Abweichung aller Sterne je Halbjahr und Teleskop als Maß für eine wandernde
Eichung. Zellen mit weniger als 200 Messungen werden nicht ausgewiesen.

Probelauf (300 Sterne): Streuung 0,15 bis 0,28 Prozent je nach Helligkeit,
Mittel je Halbjahr innerhalb von ±0,02 Prozent. Die Tabellen kommen als Anhang
ins Paper und dienen dem Einsetz-Test und der Trendsuche (Z3) als Beleg.

## Für alle fünf

**Bericht, egal wie es ausgeht.** Alle oben genannten Zahlen, auch wenn sie
nichts zeigen.

**Nicht erlaubt.** Zahlen ändern, nachdem wir Kandidaten gesehen haben.
Kandidaten wegen einer Kennzeichnung weglassen. Deutung als Technik oder
Außerirdische.

**Reihenfolge.** `zusatz2_lauf.py --probe` (nur Sammelzahlen) ist jederzeit
erlaubt. Der eigentliche Lauf startet erst, wenn alle 40.805 Messreihen
geladen sind.

## Offene Entscheidung

Soll "gemeinsam" (A) nur kennzeichnen, wie hier vorgeschlagen, oder soll es
ein Ereignis als Messfehler aus der Kandidatenliste nehmen? Mein Vorschlag ist
die Kennzeichnung, weil der Analyseplan keine neuen Ausschlussgründe vorsieht.
