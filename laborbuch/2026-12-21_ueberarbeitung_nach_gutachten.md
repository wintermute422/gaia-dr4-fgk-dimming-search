# 21. und 22. Dezember 2026: Das Paper nach dem Gutachten

Chris hat am 21. Dezember verlangt, den Entwurf vom 19. Dezember rigoros wie in
einem wissenschaftlichen Peer Review gegenlesen zu lassen, alle Befunde
festzuhalten und den Entwurf danach zu berichtigen. Das Gutachten schrieb ein
zweiter Lauf von Claude (ebenfalls Modell Claude Fable 5.2), der den Entwurf
nicht geschrieben hatte und nur die Dateien des Projekts kannte. Dieser Eintrag
hält fest, was das Gutachten fand, wie ich jeden Befund nachgeprüft habe, was
sich am Paper geändert hat, was gestrichen wurde und was Chris entscheiden
muss.

An den festgeschriebenen Regeln, Schwellen und Programmen ist nichts geändert.
Kein Kandidat ist gestrichen. Es bleibt bei 31 Sternen, die die Regel erfüllen,
13 Kandidaten und 21.187 Sternen im Nenner. Geändert hat sich, was das Paper
daraus schließt. **Alles, was in diesem Eintrag gerechnet wurde, ist
nachträglich (post hoc) entstanden** und steht im Paper so gekennzeichnet (dort
gesammelt in Anhang A, Punkt 8).

Es wurde nichts gekauft und kein Konto angelegt. Von mir ging nichts nach
außen. Chris hat das GitHub-Archiv am 22. Dezember selbst öffentlich gestellt
(Abschnitt 8).

## Kurzfassung

1. **Urteil des Gutachtens:** große Überarbeitung, keine Ablehnung. 49 Befunde:
   2 der Klasse A (schwerwiegend), 18 B, 17 C und 12 D. Die Rechnungen des
   Entwurfs stimmen. Die Befunde betreffen das, was Titel, Kurzfassung und
   Schluss daraus machten, und Prüfungen, die fehlten.
2. **Stand:** Kein Befund ist widerlegt. 40 sind umgesetzt, 4 zum Teil, 5 warten
   auf eine Entscheidung von Chris.
3. **Neuer Titel** (von Chris am 21.12. um 23:09 Uhr MEZ entschieden): "How
   often do nearby FGK dwarfs dim? A search of Gaia DR4 epoch photometry within
   100 pc with pre-specified detection rules". Das Wort "quiet" ist gestrichen.
4. **Die 0,061 Prozent sind keine belastbare Häufigkeit.** Sie sind der Anteil
   der Sterne, die Regel und Filter erfüllen. Mit anderen, ebenso vertretbaren
   Festlegungen kämen 1 bis 27 Sterne heraus, der Zufall allein liefert 2,6 der
   14 gezählten, und nur vier Kandidaten (1, 4, 6 und 13) überstehen drei
   andere Arten, die Messungen aufzubereiten.
5. **Die Sterne, die sich verdunkeln, sind nicht ruhig.** Alle 13 sind aktive,
   veränderliche Sterne. Unter den 10.593 Sternen mit einer Streuung unter dem
   Median ist kein einziger Kandidat.
6. **Sechs der 13 waren schon vor DR4 als veränderlich verzeichnet.** Ohne die
   Sterne, die schon die vorige Gaia-Veröffentlichung (DR3) als veränderlich
   führte, bleiben 7 Kandidaten unter 18.209 Sternen (0,038 Prozent). Fünf der
   Ereignisse stehen seit 2022 in den öffentlichen DR3-Messreihen.
7. **Die 783 als zu unruhig ausgeschlossenen Sterne** hatte nie jemand
   angesehen. Elf von 260 geprüften liegen in allen drei Farben mehr als 10
   Prozent unter ihrem Normalwert. Die Obergrenze für tiefe Verdunkelungen gilt
   deshalb ausdrücklich nur für Sterne mit höchstens 2 Prozent Streuung.
8. **Gerätegeschichte:** Zu dunkle Einzelbesuche sind in den beiden frühen
   Zeitabschnitten 1,6-mal so häufig wie sonst, nicht doppelt so häufig.
9. **Lange Ereignisse:** Verdunkelungen von 500 Tagen werden zu 50 bis 79
   Prozent gefunden, von 700 Tagen nur zu 19 bis 31 Prozent.
10. **Neu gefunden:** Der Bedeckungsstern unter den Regel-Sternen ist der
    bekannte Veränderliche V1177 Cen. Eine Arbeit vom 7. Dezember 2026 (Liu)
    leitet erstmals eine Häufigkeit sehr tiefer, jahrelanger Verdunkelungen
    ab; zwei Sätze des Entwurfs waren dadurch überholt.
11. **Format:** 20 Seiten (12 Haupttext mit Literatur, 8 Anhang), Kurzfassung
    298 Wörter, 74 zitierte Quellen. 275 Zahlenangaben des ersten Entwurfs sind
    entfallen, 260 sind neu, 6 haben einen anderen Wert.
12. **Archiv:** seit dem 22.12. öffentlich, umbenannt und mit Lizenzen
    versehen. Seine Versionsgeschichte wurde an diesem Tag neu erzeugt; das
    Paper legt das offen (Abschnitt 8).

## 1. Das Gutachten

Der Gutachter hat den ganzen Entwurf gelesen, die Pläne und das Laborbuch
dagegengehalten, die Hauptsuche allein nach dem Wortlaut der Pläne neu
programmiert und jede Zahl und jede Quelle nachgeprüft. Sein Nachbau trifft
alle Zahlen des Entwurfs: 34.124 brauchbare Sterne, 31 erfüllen die Regel, 13
Kandidaten, 21.187 im Nenner. Die Kette von den Ergebnistabellen bis in den
Text fand er fehlerfrei, und kein Literatureintrag ist erfunden.

Das Urteil lautet trotzdem "große Überarbeitung", weil der Entwurf an
mehreren Stellen mehr behauptete, als die Rechnungen tragen. Die beiden
schwersten Befunde:

- **"Quiet" ist nicht gedeckt.** Der Titel fragte, wie oft ruhige
  sonnenähnliche Sterne sich verdunkeln. Die 13 Kandidaten sind aber gerade
  nicht ruhig.
- **0,061 Prozent ist keine Häufigkeit.** Die Zahl hängt an Festlegungen, die
  man auch anders hätte treffen können, und ein Teil der Treffer ist Zufall.

Dazu 18 wesentliche Befunde, unter anderem: Die Kurzfassung gab auch die
Filter als vorab festgelegt aus, obwohl eine Lesart erst nach den Läufen
entschieden wurde. Der Abgleich mit bekannten Veränderlichen fehlte. Die 783
unruhigsten Sterne waren nie durchsucht worden. Die Erklärung zur KI-Nutzung
passte nicht zu dem, was das Laborbuch belegt. Die Daten lagen nur in einem
privaten Archiv.

Das Gutachten, seine Nachrechnungen und meine Antwort darauf (je Befund: was
geprüft, was geändert, was offen) liegen im Projektordner unter `gutachten/`.
Im öffentlichen Archiv stehen sie nicht; ob sie dorthin kommen, entscheidet
Chris.

## 2. Wie ich die Befunde geprüft habe

Ich habe keinen Befund ungeprüft übernommen. Jeder wurde am Text, an den Plänen
und an den Daten nachvollzogen, und jede Zahl des Gutachters, die ins Paper
eingehen sollte, habe ich mit eigenen Programmen neu gerechnet. Die Zahlen
stimmen bis auf Kleinigkeiten überein. Wo meine Zahl abweicht, steht im Paper
meine.

- Neue Programme: 16 mit dem Namen `code/gutachten_*.py` und
  `code/ereignisbesuche.py`, alle mit Beschreibung im Kopf und als nachträglich
  gekennzeichnet. Berichtigt wurde `code/kandidaten_hinweise.py` (Abschnitt
  3.10). Protokolle und Tabellen liegen in `ergebnisse/gutachten/`.
- Die zehn festgeschriebenen Programme und die vier Pläne sind unverändert. Ich
  habe sie Datei für Datei mit dem Archiv verglichen; ihre letzten Einträge
  dort stammen vom 10., 11. und 17. Dezember.
- Neu geladen, alles ohne Anmeldung: aus dem Gaia-Archiv der ESA die
  Kennzeichen der Veränderlichen-Auswertung je Durchgang für die 13 Kandidaten,
  die DR3-Einzelphotometrie (es gibt sie für sechs Kandidaten), die
  DR3-Kennzeichen aller 40.805 Sterne, die DR4-Tabelle der Scheinsignale, die
  DR4-Nachbarn und die Hipparcos-Einträge; beim Veränderlichen-Verzeichnis VSX
  die Einträge an den Positionen der Kandidaten; beim Archiv MAST die Abfrage,
  in welchen Sektoren TESS die Kandidaten beobachtet hat. Die Messreihen
  darunter liegen in `daten/messreihen/gutachten/` und kommen wie alle
  Messreihen nicht ins Archiv.
- Wie bisher enthält `paper/main.tex` keine von Hand getippte Ergebniszahl.
  `paper/zahlen.py` liest alle Ergebnisdateien und bricht ab, wenn eine von
  rund 150 eingebauten Prüfungen nicht stimmt.

## 3. Was die Prüfung ergab

### 3.1 Die Kandidaten sind die unruhigeren Sterne

Die Streuung eines Sterns ist das Maß dafür, wie stark seine Helligkeit von
Besuch zu Besuch ohnehin schwankt. Bei den 13 Kandidaten beträgt sie 0,28 bis
0,84 Prozent. Der Median der 21.187 Sterne des Nenners liegt bei 0,14 Prozent.
Die Kandidaten stehen damit auf den Rängen 0,71 bis 0,94: Sie gehören alle zum
unruhigsten Drittel. Unter den 10.593 Sternen mit einer Streuung unter dem
Median erfüllt keiner die Regel, unter den 14.951 mit einer Streuung unter
0,28 Prozent auch keiner.

Für die ruhigere Hälfte folgt daraus eine Obergrenze: Weniger als 0,028
Prozent dieser Sterne zeigten ein solches Ereignis. Rechnet man ein, dass die
Suche dort graue Ereignisse von 3 bis 5 Prozent Tiefe und 100 bis 300 Tagen
Dauer zu 58 bis 100 Prozent findet, sind es weniger als 0,049 Prozent.

Das lässt zwei Lesarten zu, und das Paper nennt beide: Ruhige Sterne
verdunkeln sich nicht um einige Prozent, oder die Regel findet Ereignisse nur
dort, wo die gewöhnliche Veränderlichkeit eines Sterns ihm über die Schwelle
hilft.

### 3.2 Wie belastbar ist die Zahl 13?

Die Regel verlangt zwei Besuche in Folge, die mehr als 2 Prozent und mehr als
das Fünffache der Streuung unter dem Normalwert liegen. Was geschieht, wenn
man eine dieser Festlegungen ändert?

| Festlegung | Sterne, die die Regel dann erfüllen |
| --- | ---: |
| wie festgeschrieben | 13 |
| Tiefe ab 1,5 statt 2 Prozent | 24 |
| Tiefe ab 3 Prozent | 5 |
| Tiefe ab 5 Prozent (ursprünglicher Plan) | 1 (Kandidat 13) |
| das Vierfache der Streuung | 27 |
| das Sechsfache der Streuung | 6 |
| drei Besuche in Folge | 1 |
| mindestens 40 Besuche | 7 von 9.524 Sternen |

Dazu vier weitere Prüfungen:

- **Zufall.** Vertauscht man die Besuche jedes Sterns 2.000-mal zufällig (alle
  drei Farben gemeinsam), erfüllen im Mittel 2,56 Sterne des Nenners die Regel.
  Gezählt sind 14 (die 13 Kandidaten und der Bedeckungsstern). Für den
  einzelnen Kandidaten liegt die Wahrscheinlichkeit, dass zwei tiefe Besuche
  nur zufällig nebeneinander stehen, zwischen 0,03 und 0,21. Einige der
  Ereignisse aus zwei Besuchen können also Zufall sein.
- **Normalwert.** Die Regel misst gegen den Median des Sterns. Nimmt man
  stattdessen eine Gerade je Stern, erfüllen 8 der 13 die Regel weiter; die
  Kandidaten 2, 7, 8, 11 und 12 nicht mehr. Mit einer robusten Geraden und neu
  bestimmter Streuung bleiben 5 (1, 6, 7, 9 und 10).
- **Doppel-Detektionen.** Die "fast doppelten Einträge", die mir am 19.12.
  aufgefallen waren, sind in der DR4-Dokumentation beschrieben (Abschnitt
  15.2.3.2): Helle Sterne werden von Gaia manchmal zweimal kurz hintereinander
  erfasst. 10,4 Prozent aller Einträge gehören zu einem solchen Paar (387.972
  von 3.715.286), vor dem 4. Juli 2015 sind es 24 Prozent, danach 8 Prozent.
  Von den 55 Durchgängen in den Ereignissen der Kandidaten sind 14 solche
  Einträge. Lässt man alle weg, erfüllen 9 der 13 die Regel weiter; 5, 7, 9
  und 10 nicht.
- **Gaias eigene Auswahl.** Gaias Veränderlichen-Auswertung hat nur 36 der 55
  Ereignis-Durchgänge benutzt (65 Prozent), von den übrigen Durchgängen
  derselben Sterne aber 92 Prozent. Nur mit den benutzten erfüllen 8 der 13 die
  Regel; 3, 5, 7, 9 und 10 nicht. Zusatzplan 2 hatte diese Prüfung zugesagt,
  im ersten Entwurf fehlte sie.

Die drei anderen Aufbereitungen (Gerade, ohne Doppel-Detektionen, nur Gaias
Auswahl) überstehen gemeinsam nur die Kandidaten 1, 4, 6 und 13.

### 3.3 Was vorher bekannt war

Der Analyseplan nimmt "bekannte Veränderliche" aus, ohne zu sagen, was das
heißt. Am 19.12. hatte ich die Lesart (a) umgesetzt: Nur wer in DR4 als
Bedeckungsstern oder ähnlich geführt wird, fällt weg. Das Gutachten nennt die
naheliegendere Lesart, die im Entwurf fehlte: bekannt ist, was schon vor DR4
als veränderlich verzeichnet war. Im Paper heißt sie jetzt (d).

- DR3 führte 5.454 Sterne der Stichprobe als veränderlich. Ohne sie hat der
  Nenner 18.209 Sterne und 7 Kandidaten (1, 5, 7, 8, 9, 10 und 11), also 0,038
  Prozent (95 Prozent Sicherheit: 0,015 bis 0,079).
- Die anderen sechs (2, 3, 4, 6, 12 und 13) stehen auch im
  Veränderlichen-Verzeichnis VSX der AAVSO, alle unter ihrer DR3-Bezeichnung
  und mit Gaia als einziger Quelle: fünf als Rotationsveränderliche, Kandidat
  13 als Veränderlicher vom Typ RS Canum Venaticorum mit 9,60 bis 9,70 mag. Aus
  bodengebundenen Durchmusterungen ist keiner bekannt.
- Auch Lesart (d) läuft zum Teil im Kreis: Fünf der sechs Ereignisse liegen im
  Zeitraum von DR3, und das Kennzeichen "veränderlich" kann dann von der
  Verdunkelung selbst stammen. Das Paper sagt das.
- Für diese sechs Sterne gibt es seit 2022 öffentliche DR3-Messreihen. Sie
  sind eine frühere Auswertung derselben Beobachtungen, keine unabhängige
  Messung. Alle zwölf Ereignisbesuche der Kandidaten 2, 3, 4, 6 und 13 stehen
  dort mit derselben Tiefe (Abweichung höchstens 0,3 Prozentpunkte, wenn man
  beide auf den Normalwert im DR3-Zeitraum bezieht); das Ereignis von Kandidat
  12 liegt nach dem Ende von DR3. Diese fünf Ereignisse sind also keine
  Eigenheit der DR4-Kalibration. Auf die DR3-Messreihen allein angewandt,
  erfüllt nur Kandidat 3 die Regel, vor allem weil die Streuung über den
  kürzeren Zeitraum bei den anderen größer ist. Vergleichsblatt:
  `ergebnisse/einzelansicht/dr3_vergleich.pdf`.
- Drei Kandidaten sind Hipparcos-Sterne (6, 10 und 13). Hipparcos führt das
  Paar von Kandidat 13 (HD 78964 und HD 78977) als CCDM 09080−6402, mit dem
  Vermerk, die Veränderlichkeit rühre vom Doppelstern her. Kandidat 6
  (HD 131218) steht dort als CCDM 14596−7831 mit einer Beschleunigungslösung.
  Das kann auf einen unsichtbaren Begleiter hinweisen; DR4 führt keinen, und
  die Astrometrie des Sterns ist unauffällig.
- Anzeichen für einen unaufgelösten Begleiter (auffällige Astrometrie,
  mehrgipflige Bilder oder doppellinige Spektren) tragen 959 Sterne des
  Nenners, aber keiner der 13.

Der Abgleich mit SIMBAD und VizieR steht weiter aus: Das Rechenzentrum in
Straßburg war vom 19. bis 22.12. von hier aus nicht erreichbar.

### 3.4 Die 783 ausgeschlossenen Sterne

Der Analyseplan schließt Sterne mit mehr als 2 Prozent Streuung aus. Das sind
783 Sterne, und niemand hatte sie je angesehen. Bei ihnen kann die Regel
nichts finden, weil das Fünffache ihrer Streuung überall über 10 Prozent liegt.

- 260 der 783 bestehen die Filterschritte 1, 2 und 4. Gaia führt 253 davon als
  sonnenähnlich veränderlich. Wo Gaia eine Rotationsperiode angibt (196
  Sterne), beträgt sie im Median 2,8 Tage (im Nenner 4,7). Es sind also schnell
  rotierende, sehr aktive Sterne.
- 17 liegen in mindestens zwei Besuchen in Folge mehr als 10 Prozent unter
  ihrem Normalwert: sechs nur in G (also nicht vom Stern), elf in allen drei
  Farben, 10 bis 18 Prozent am tiefsten Besuch. Die längste Folge umfasst elf
  Besuche über 489 Tage; vier Sterne sind am Ende der Messreihe noch tief.
- Ich habe die Messreihen der elf gezeichnet und angesehen
  (`ergebnisse/gutachten/unruhige_elf.pdf`). Es sind keine Einbrüche aus einem
  festen Niveau, sondern die dunklen Enden großer Schwankungen: Die Sterne
  ändern sich insgesamt um 14 bis 28 Prozent.
- 57 der 260 ändern sich stetig um 1,1 bis 4,6 Prozent je Jahr, 27 werden
  dunkler und 30 heller.

Folge fürs Paper: Die Obergrenze für tiefe Verdunkelungen gilt nur für Sterne
mit höchstens 2 Prozent Streuung. Unter den unruhigeren kommen Verdunkelungen
über 10 Prozent vor. Einzeln geprüft sind diese Sterne nicht; das Paper
beschreibt sie und nennt die elf in einer Tabelle.

### 3.5 Gerätegeschichte

Am 19.12. hatte ich gefunden, dass einzelne zu dunkle Besuche vor den ersten
beiden Enteisungen des Satelliten doppelt so häufig sind wie sonst. Die Zahl
stammte aus einer engeren Auswahl von Sternen als der Rest des Papers. Mit den
Besuchen und den brauchbaren Sternen des Papers gerechnet:

- 106 ± 3 gegen 67 ± 1 zu dunkle Besuche je 10.000, also das 1,6-Fache.
- Erste Besuche einer Messreihe sind immer häufiger zu dunkel, auch wenn die
  Reihe erst nach der ersten Enteisung beginnt (101 ± 11 gegen 61 ± 1 je
  10.000 bei inneren Besuchen). Das ist zum Teil ein Randeffekt des Medians.
  Im ersten Zeitabschnitt lässt sich der Überschuss deshalb nicht vom Anfang
  der Reihen trennen.
- Im zweiten Zeitabschnitt schon: Dort beträgt die Rate 97 ± 4 je 10.000 für
  Besuche ab dem fünften eines Sterns.
- Der Überschuss kommt nicht von den Doppel-Detektionen (ohne sie 111 ± 4
  gegen 67 ± 1).
- Im Frühjahr 2015 gab es weitere Änderungen an Bord: neue Software der
  Video-Verarbeitungseinheiten (Tage 1939 bis 1943) und neue Parameter für die
  erste CCD-Reihe (Tage 1956 und 1965). Sie haben den Überschuss nicht
  ausgelöst: Er beträgt davor 96 ± 6 und danach 96 ± 7 je 10.000.
- Kandidaten 9 und 10: Unter 1.918 brauchbaren Sternen mit Besuchen in beiden
  Zeitfenstern sind sechs in beiden mehr als 2 Prozent zu dunkel, die zwei
  Kandidaten eingeschlossen. Wären die Besuche eines Sterns unabhängig, wären
  1,3 bis 1,8 zu erwarten. Nach der Rate, mit der die ersten zwei Besuche
  einer beliebigen Reihe beide zu dunkel sind, wären es 3,8. Solche
  Paare sind also am Anfang einer Messreihe gewöhnlich. Die beiden Ereignisse
  lassen sich von einem Geräte- oder Randeffekt nicht unterscheiden, aber auch
  nicht als solcher nachweisen. Kein Kandidat wird gestrichen.

### 3.6 Kandidat 13

Die Verdunkelung bleibt echt, aber der Entwurf hatte ihre Sicherheit zu hoch
angegeben.

- "Ein Geräteeffekt ist ausgeschlossen" folgte nicht aus dem Begleiter allein.
  Das Paper sagt jetzt: Der Begleiter, der in denselben Durchgängen gemessen
  wurde, zeigt die Verdunkelung nicht (in den 13 gemeinsamen Besuchen bis
  Dezember 2015 ist der Kandidat im Mittel 3,0 Prozent zu dunkel, der Begleiter
  nie mehr als 1,0 Prozent von seinem Median entfernt). Dass es auch kein
  Fehler ist, der nur diesen Stern trifft, folgt aus drei weiteren
  Beobachtungen: Die Verdunkelung steht schon in der DR3-Auswertung, die
  Erholung verläuft glatt über zwei Enteisungen und zwei Nachfokussierungen,
  und der Stern war auch im Infraroten dunkler.
- Ein undurchsichtiger Körper ist bei 4,6 Mikrometern mit 4,9 Standardfehlern
  ausgeschlossen, wenn man vorsichtig relativ zum Begleiter misst (ohne diesen
  Bezug 8). Der Entwurf nannte nur die größere Zahl.
- Die DR3-Messreihe misst die Farbe besser als DR4: Die Verdunkelung ist im
  Blauen 1,23 ± 0,04-mal und im Roten 0,90 ± 0,03-mal so tief wie in G, das
  Verhältnis also 1,36 ± 0,06. Staub wie im interstellaren Medium (1,66) liegt
  damit etwa 5 Standardfehler entfernt.
- Der Stern ist in DR3 und im VSX als RS-Veränderlicher verzeichnet. Das sind
  enge Doppelsterne mit großen Flecken. Seine Radialgeschwindigkeit ist über 27
  Durchgänge konstant, was gegen einen engen Doppelstern spricht.

### 3.7 Dauer, Farbe, Infrarot, ASAS-SN, TESS

- **Dauer.** Die Dauer der Ereignisse ist nicht gemessen. Der Abstand zwischen
  erstem und letztem Ereignisbesuch (14 bis 164 Tage) ist eine untere Grenze.
  Der Abstand der einschließenden Besuche (97 bis 199 Tage, bei den zehn
  Ereignissen, die nicht am ersten Besuch beginnen) ist eine obere Grenze für
  die Zeit jenseits der Schwelle. Um das Ereignis herum liegen die Sterne in
  zwei bis elf Besuchen in Folge mehr als 1 Prozent unter dem Normalwert, über
  34 bis 416 Tage (Median 168). "Über Wochen bis Monate" steht deshalb nicht
  mehr in der Kurzfassung.
- **Farbe.** Bei elf der zwölf Ereignisse mit gemessener Farbe ist die
  Verdunkelung im Blauen stärker als im Roten. Das mittlere Verhältnis ist
  1,38 ± 0,04, ohne Kandidat 10 1,41 ± 0,02. Die elf Werte streuen nur um 0,08,
  viel weniger als ihre formalen Fehler (0,18 bis 0,32). Mit dieser gemessenen
  Streuung liegt das Mittel 10 Standardfehler unter dem Wert für Staub.
  Kandidat 10 fällt mit 0,97 heraus.
- **Infrarot.** Flecken sagen voraus, dass ein Stern auch im Infraroten etwas
  dunkler wird. Für die zwölf Kandidaten außer 13 zusammen: Um das Ereignis
  sind sie bei 3,4 Mikrometern 4,6 ± 1,3 Tausendstel Größenklassen dunkler als
  sonst, bei 4,6 Mikrometern 1,1 ± 1,4. Trägt man die Infrarot-Helligkeit der
  nicht überbelichteten Sterne gegen ihre Gaia-Messreihe auf, ergeben sich
  Steigungen von 0,37 ± 0,11 und 0,41 ± 0,10, mit Vorzeichen und Größe wie bei
  Flecken. Die Gegenprobe mit der Gaia-Reihe eines anderen Kandidaten liefert
  0,06 ± 0,18 und 0,12 ± 0,18. Der Hinweis ist also je Band weniger als zwei
  Standardabweichungen stark: ein Hinweis, kein Nachweis.
- **Infrarot-Überschuss.** "Ohne Infrarot-Überschuss" gilt nur eingeschränkt:
  30 Prozent des Nenners und vier der 13 Kandidaten lassen sich nicht prüfen,
  und der Test sieht nur große Überschüsse. Das Paper sagt jetzt "kein
  nachgewiesener Überschuss".
- **ASAS-SN.** Die Zahl im Entwurf (Kandidat 3 sei während des Ereignisses
  0,8 ± 0,3 Prozent dunkler) hatte kein Programm hinter sich. Neu gerechnet:
  Die 13 Messungen innerhalb von drei Tagen um die Ereignisbesuche sind
  1,2 ± 0,3 Prozent dunkler als die übrigen. Aber von 102 gleich langen
  Fenstern an anderen Stellen derselben Messreihe sind sieben mindestens so
  dunkel. Das Paper sagt jetzt: weder Bestätigung noch Widerlegung.
- **TESS.** Die Messreihen (im Mittel fünf Sektoren, also rund 140 Tage je
  Stern) schließen nur Bedeckungen mit Perioden unter einem Sektor aus.
  Kandidat 10 hat TESS nie beobachtet.

### 3.8 Lange Ereignisse und die Obergrenzen

Der Entwurf gab den Empfindlichkeitsbereich an beiden Enden zu weit an. Das
Raster des Einsetz-Tests sprang von 300 auf 1.000 Tage. Ich habe 500 und 700
Tage nachgerechnet (`code/gutachten_dauer_zwischen.py`, dieselben Sterne,
Tiefen und Farben, unabhängige Zufallszahlen; die bestehenden Ergebnisdateien
bleiben unberührt).

| Dauer | grau, 3 % | grau, 5 % | grau, 10 % | Obergrenze für tiefe Ereignisse |
| --- | ---: | ---: | ---: | --- |
| 300 Tage | 73 % | 85 % | 97,5 % | (Teil der Hauptangabe: unter 0,018 %) |
| 500 Tage | 50 % | 65 % | 79 % | 0,018 bis 0,036 % |
| 700 Tage | 19 % | 24 % | 31 % | 0,046 bis 0,093 % |
| 1.000 Tage | höchstens 7 % | | | mindestens zehnmal schwächer |

Der Entwurf erklärte den Abfall damit, dass sich der Normalwert verschiebe.
Das war ungenau. Der wahre Grund (`code/gutachten_dauer_grund.py`, an 3.529
Sternen): Ein langes Ereignis verbreitert die Streuung des Sterns selbst. Ein
graues Ereignis von 3 Prozent und 700 Tagen hebt den Median der Streuung von
0,14 auf 1,0 Prozent, sodass die Schwelle bei 76 Prozent der Sterne über der
Tiefe des Ereignisses liegt. Ein Ereignis von 10 Prozent hebt die Streuung bei
15 Prozent (500 Tage) und 66 Prozent (700 Tage) der Sterne über die Grenze von
2 Prozent. Ein langes, tiefes Ereignis in einem ruhigen Stern verschiebt ihn
also in die Gruppe der ausgeschlossenen Sterne von Abschnitt 3.4.

Die Kurzfassung sagt jetzt: Ereignisse unter einem Monat oder über zwei Jahren
werden meist übersehen.

### 3.9 Aktivität und Sammeltest

- Die Aussage "alle 13 in der aktiveren Hälfte" bleibt richtig, aber die
  Grenze "eine Hälfte" hatte ich gezogen, nachdem ich die Werte kannte. Die
  Wahrscheinlichkeit dafür (1 zu 10.000) und die Obergrenze für die weniger
  aktive Hälfte (unter 0,027 Prozent) stehen deshalb nicht mehr im Paper.
  Unabhängig von jeder Grenze ist der mittlere Rang der 13: 0,72 (Ränge 0,51
  bis 0,92). Für 13 zufällig gezogene Sterne hat ein so hohes Mittel die
  Wahrscheinlichkeit 7 × 10⁻⁴. Nach Vierteln des Rangs stehen 0, 0, 7 und 6
  Kandidaten unter 5.163, 5.815, 5.049 und 4.571 Sternen.
- Im Sammeltest steigt der Überschuss vom am wenigsten zum am stärksten
  aktiven Viertel auf das 9 ± 2-Fache (mit einer Geraden als Normalwert auf
  das 6,5 ± 2,1-Fache).
- Zwei Zahlen, die Zusatzplan 2 angesagt hatte, fehlten im Entwurf und stehen
  jetzt im Paper: Innerhalb der Sterne mit Rotationsmodulation hängt der
  Überschuss nicht messbar vom photometrischen Aktivitätsindex ab (2,54 ± 0,27
  gegen 2,32 ± 0,23 je 100 Sterne); der Gleichlauf zweier Sterne in derselben
  CCD-Reihe beträgt 0,014 ± 0,002.
- Das Paper sagt jetzt offen, dass vor der Festschreibung des Sammeltests ein
  Probelauf des Tests selbst vorlag (300 Sterne, fünf bestätigte dunkle Läufe
  gegen 2,3 erwartete, kein heller). Die Richtung des Ergebnisses war also
  vorweggenommen.

### 3.10 Weitere Punkte

- **55 statt 54 Ereignis-Durchgänge.** Der Entwurf wählte die Durchgänge eines
  Ereignisses über ein Zeitfenster und verfehlte einen. `ereignisbesuche.py`
  bestimmt sie jetzt über die Zugehörigkeit zum Besuch: 55 Durchgänge, von
  denen Gaias Verarbeitung bei 34 (62 Prozent) mindestens eine Einzelmessung
  als Ausreißer verworfen hat. Das festgeschriebene Programm der
  Nachbar-Kontrolle behält sein Zeitfenster; das Paper legt die Abweichung
  offen.
- **Scheinsignale.** Gaia liefert eine Tabelle, die anzeigt, ob die Helligkeit
  eines Sterns mit der Abtastrichtung zusammenhängt. Kein Kandidat
  überschreitet die Schwellen der Dokumentation. Bei vier Kandidaten (1, 8, 9
  und 11) liegt eine der Kennzahlen im obersten Zehntel des Nenners, erwartet
  wären 1,3. Im Vergleich nur mit ähnlich unruhigen Sternen sind es noch zwei.
- **Nachbarn mit DR4.** Die Gegenprobe des ersten Filterschritts mit DR4 statt
  DR3 ändert nichts an den 13.
- **Trends.** Die Trendsuche kann steile Trends nicht finden (sie verlangt
  höchstens 0,5 Prozent Streuung um die Gerade). Das Paper nennt jetzt den
  Bereich, für den die Grenze gilt.

## 4. Was sich am Paper geändert hat

- **Titel und Untertitel** ohne "quiet"; "pre-specified" bezieht sich nur noch
  auf die Suchregeln. Im ganzen Text heißt die Stichprobe einheitlich "FGK
  main-sequence stars".
- **Kurzfassung** neu: Die Regel war vorab festgelegt; eine Filterentscheidung,
  die Robustheitsprüfungen und die Obergrenzen sind nachträglich. Sie nennt die
  Spanne 1 bis 27, den Zufall, die vier robusten Kandidaten, die 7 von 18.209,
  die elf tiefen Fälle unter den ausgeschlossenen Sternen und beide Enden des
  Empfindlichkeitsbereichs.
- **Neue Abschnitte:** 4.4 "How robust is the count?" mit Tabelle 3 (15
  Varianten) und 4.7 "The stars excluded as too variable". Abschnitt 4.5 heißt
  jetzt "Fraction of stars with a candidate event" und sagt ausdrücklich, dass
  0,061 Prozent keine Häufigkeit ist.
- **Neue Tabellen im Anhang:** D.3 (je Kandidat: Streuung, Schwelle, Rang,
  Zufallswahrscheinlichkeit, Dauergrenzen, welche Varianten er übersteht,
  DR3-Einträge) und E.3 (die elf tiefen Fälle).
- **Abschnitt 4.3** (Gerätegeschichte) mit den Zahlen aus Abschnitt 3.5 oben.
- **Schluss:** sieben Punkte in derselben Vorsicht wie die Kurzfassung. Der
  Schlusssatz widerspricht Abschnitt 5.2 nicht mehr.
- **Erklärung zur KI-Nutzung** (Danksagung): Sie sagt jetzt, was das Laborbuch
  belegt. Pläne, Programme, Literaturübersicht, Auswertung samt der
  Einzelansicht der Messreihen, das interne Gutachten und die Entwürfe stammen
  vom KI-System, unter Leitung des Autors. Der Autor hat die Frage gestellt,
  die Pläne beauftragt und gebilligt, an den im Laborbuch festgehaltenen
  Stellen entschieden und verantwortet den Inhalt. Dazu ein Satz zur Ich-Form.
- **Datenverfügbarkeit:** Archiv mit neuer Adresse und Lizenzen (Abschnitt 8).
- **Abschnitt 3.1:** ein offener Satz zur Versionsgeschichte (Abschnitt 8).
- **Anhang A** nennt jetzt alle acht Gruppen nachträglicher Entscheidungen,
  darunter die Rechnungen nach dem Gutachten, und sagt, dass "Besuch",
  "Normalwert" und "Streuung" nicht im Wortlaut der Pläne, sondern im
  Suchprogramm festgelegt sind, das seit dem 10. Dezember unverändert im Archiv
  liegt.

Vorläufige Stellen sind im Quelltext mit einem Kommentar "VORLAEUFIG"
gekennzeichnet (acht Stellen).

## 5. Was gestrichen wurde

Der Umfang durfte nicht wachsen: Maßgeblich war die Grenze von Astronomy &
Astrophysics, 12 Seiten Haupttext und 8 Seiten Anhang (zu den Kosten siehe
Abschnitt 7, Punkt 12). Für die neuen Abschnitte und Tabellen ist der übrige
Text gekürzt. Nichts davon betrifft die festgeschriebene Zählung.

Weil jede Zahl im Text aus `paper/numbers.tex` kommt, lässt sich vollständig
angeben, was entfallen ist. `code/gutachten_gestrichene_zahlen.py` vergleicht
die beiden Fassungen und schreibt nach `ergebnisse/gutachten/`:

- `gestrichene_zahlen.csv`: die 275 Zahlenangaben des ersten Entwurfs, die im
  neuen Text fehlen, jede mit Wert und dem Satz, in dem sie stand. 170 standen
  in den Anhängen, 105 im Haupttext.
- `geaenderte_zahlen.csv`: Von den 1.050 Zahlen des ersten Entwurfs haben sechs
  einen anderen Wert, alle wegen der 55 statt 54 Ereignis-Durchgänge. Die
  anderen 1.044 sind unverändert.

Insgesamt benutzte der erste Entwurf 674 Zahlenangaben, die neue Fassung 659;
399 stehen in beiden, 260 sind neu.

Was entfallen ist, nach Sachgebiet:

- **Auf Verlangen des Gutachtens:** die Raten je Sternjahr; die Angabe "unter
  0,027 Prozent" für die weniger aktive Hälfte; zwei Wahrscheinlichkeiten zu
  den frühen Zeitabschnitten, die nur beschreibend waren.
- **In den Anhang verlegt:** die Abbildung der Trefferquoten mit den
  Einzelheiten des Einsetz-Tests (Anhang C) und die Tabelle des Sammeltests
  (Anhang E).
- **Einleitung:** der Satz über Wiederkehr und mögliche Begleiter bei Tabbys
  Stern mit drei Vorabdrucken von 2026, der Riesenstern Gaia17bpp und ein
  Halbsatz über Modelle aus Flecken und Fackeln. Fünf Arbeiten sind dadurch
  nicht mehr zitiert.
- **Ergebnisteil:** die Anteile für Teilgruppen der Kandidaten (ohne Klasse C;
  Klasse A mit Kandidat 13); Obergrenzen für Aufhellungen von 5 Prozent und
  für Trends; die Zahl der Radialgeschwindigkeits-Messungen; der Überschuss
  des Sammeltests nach Farbe und Lage zur Hauptreihe in Zahlen (ein Satz ohne
  Zahlen bleibt).
- **Anhänge D und E:** Einzelheiten zu TESS (Messreihen je Auswertekette,
  Anteil des Zielsterns am Fluss, tiefste Punkte) und zu NEOWISE (Fehler je
  Band, Einzelwerte); bei Kandidat 13 die Korrelation mit dem Begleiter und
  der Fleckenanteil; beim Sammeltest die Raten in drei Zeitfenstern, die
  Abhängigkeit vom Messtakt, die Prüfung auf Stufen an den Nachfokussierungen
  und die Nachbar-Kontrolle nach Abstand; der Vergleich der beiden
  Gesichtsfelder für die Ereignisbesuche aller 13 Kandidaten; bei Tabbys Stern
  die Farben der drei schwächsten Besuche.

Alle entfallenen Zahlen werden weiter von `zahlen.py` erzeugt. Die früheren
Laborbucheinträge, die sie herleiten, bleiben gültig, soweit Abschnitt 7 unten
nichts anderes sagt.

## 6. Literatur

- **Neu zitiert sind 14 Arbeiten**, darunter die vom Gutachten vermisste
  Literatur zur Langzeit-Photometrie sonnenähnlicher Sterne (Lockwood u. a.
  2007, Radick u. a. 2018, McQuillan u. a. 2014), zur Fleckenbedeckung
  (Berdyugina 2005), zu Exokometen (Rappaport u. a. 2018, Ansdell u. a. 2019)
  und zu den Eigenschaften der Gaia-Photometrie (Evans u. a. 2023, Fabricius
  u. a. 2026, Eyer u. a. 2023, Rimoldini u. a. 2023). Jede habe ich einzeln bei
  Crossref oder arXiv bestätigt und gelesen, bevor ein Satz auf ihr ruht.
  `paper/quellenpruefung.md` nennt je Eintrag, wie er geprüft ist.
- **Sechs vorgeschlagene Arbeiten sind bewusst nicht zitiert**: drei konnte
  ich nicht lesen, drei braucht kein Satz des Papers.
- **Liu 2026** (arXiv:2612.10405, vom 7. Dezember 2026, fünf Tage nach DR4):
  Unter 219.000 Sternen mit hundert Jahren Harvard-Fotoplatten findet die
  Arbeit eine Verdunkelung des G0-Zwergs YZ Cep um 1,1 Größenklassen über 17
  Jahre und leitet als erste eine auf die Trefferquote korrigierte Häufigkeit
  ab: (1,3 bis 1,7) × 10⁻⁵ je Stern und Jahrhundert für Verdunkelungen von 1
  bis 2,5 Größenklassen und 12 bis 20 Jahren. Zwei Sätze des Entwurfs ("keine
  Arbeit leitet eine Häufigkeit ab", "ich kenne keine frühere Grenze") waren
  damit überholt und sind berichtigt. Gefunden bei einer Gegenprüfung im
  arXiv-Verzeichnis am 22.12. (`literatur/arxiv_suche_2026-12-22.md`); Bogen
  in `literatur/boegen/`.
- **Montet u. a. 2017** war im Entwurf falsch wiedergegeben ("einige Zehntel
  Prozent bei den meisten sonnenähnlichen Kepler-Sternen"). Die Arbeit sagt:
  Rund 10 Prozent von 3.845 Sternen mit Rotationsperiode zeigen messbare
  Langzeit-Änderungen. Berichtigt.
- **Vier Sätze der Einleitung** sagten mehr oder anderes als die zitierten
  Arbeiten und sind an den Originalen berichtigt.
- **Suchen anderer Gruppen in den DR4-Messreihen:** Das Paper sagt in einem
  Satz, dass solche Suchen laufen, ohne Namen und Adressen. Geprüfte
  Fundstellen habe ich nicht; zwei Suchen im Netz (21. und 22.12.) ergaben
  keine. Ob und wie sie genannt werden, entscheidet Chris.

Stand: 80 Einträge in `refs.bib`, 74 zitiert, davon zehn Vorabdrucke und eine
Arbeit im Druck. Vor einer Einreichung müssen die Vorabdrucke neu geprüft und
die Literatursuche wiederholt werden. Das Feld ändert sich wöchentlich.

## 7. Berichtigungen an früheren Einträgen

Diese Aussagen aus den Einträgen vom 19. Dezember gelten so nicht mehr:

1. **"Häufigkeit 0,061 Prozent".** Die Zahl stimmt, ist aber der Anteil der
   Sterne, die Regel und Filter erfüllen, keine belastbare Häufigkeit
   (Abschnitt 3.2).
2. **"Ruhige sonnenähnliche Sterne".** Die Kandidaten gehören zum unruhigsten
   Drittel (Abschnitt 3.1).
3. **"Doppelt so häufig" vor den Enteisungen.** Das galt für eine engere
   Auswahl von 36.135 Sternen (78 gegen 39 je 10.000). Mit den Abgrenzungen des
   Papers ist es das 1,6-Fache (Abschnitt 3.5).
4. **"Fast doppelte Einträge".** Es sind dokumentierte Doppel-Detektionen, und
   sie machen 10,4 Prozent der Einträge aus (Abschnitt 3.2).
5. **54 Ereignis-Durchgänge, davon 63 Prozent mit Ausreißer-Hinweis.** Richtig
   sind 55 und 62 Prozent (Abschnitt 3.10).
6. **ASAS-SN bei Kandidat 3: "0,8 ± 0,3 Prozent dunkler".** Neu gerechnet
   1,2 ± 0,3 Prozent, aber ohne Aussagekraft (Abschnitt 3.7).
7. **Kandidat 13: "Geräteeffekt ausgeschlossen".** Die Begründung war zu kurz
   und die Sicherheit zu hoch angegeben (Abschnitt 3.6).
8. **Mehrere Episoden bei den Kandidaten 3, 6 und 7.** Eine zweite Folge
   dunkler Besuche haben nur 3 und 6.
9. **Der Abfall der Trefferquote bei langen Ereignissen** kommt von der
   verbreiterten Streuung, nicht von einem verschobenen Normalwert (Abschnitt
   3.8).
10. **Der Bedeckungsstern** Gaia DR4 6162611426413334400, am 19.12. mit TESS
    gefunden, ist der bekannte Algol-Veränderliche V1177 Cen (HD 116447,
    Periode 5,7945 Tage). Der im Plan vorgesehene Abgleich mit der Literatur
    hätte ihn schon im zweiten Filterschritt entfernt.
11. **Kennungen im Archiv.** Alle Einträge des Archivs haben seit dem 22.12. neue
    Kennungen (Abschnitt 8).
12. **Kosten bei Astronomy & Astrophysics.** Der Eintrag vom 19.12. nennt 12
    Seiten Haupttext und 8 Seiten Anhang als kostenfrei. Das ist seit dem
    22.12. nicht mehr sicher: Nach einer Auskunft der Redaktion an Chris
    sollen für dieses Paper auch innerhalb dieser Grenze Seitengebühren
    anfallen. Nach der veröffentlichten Regel der Zeitschrift, wie sie für den
    Verbreitungsplan am 19. und 22.12. nachgelesen wurde, fallen innerhalb der
    Grenze keine Gebühren an, wenn die erste Zugehörigkeit des Erstautors in
    einem Trägerland liegt, und Deutschland ist eines. Der Widerspruch ist
    noch nicht geklärt. Ob das Paper bei dieser Zeitschrift erscheint, ist
    damit offen. Die Seitengrenze hält der Entwurf ein.

## 8. Das Archiv: öffentlich, umbenannt, Versionsgeschichte neu erzeugt

Am 22. Dezember hat Chris angeordnet, das GitHub-Archiv aufzuräumen und
öffentlich zu stellen. Das Aufräumen lief getrennt von der Arbeit am Paper,
mit Claude Opus 5.6. Was das Paper betrifft:

- **Adresse:** Chris hat das Archiv umbenannt. Es liegt jetzt unter
  https://github.com/wintermute422/gaia-dr4-fgk-dimming-search und ist laut
  GitHub seit 11:51 Uhr MEZ öffentlich. Die alte Adresse leitet weiter.
- **Lizenzen** (Chris, 11:49 Uhr MEZ): MIT für die Programme, CC BY 4.0 für
  Texte, Abbildungen und eigene Tabellen.
- **Versionsgeschichte:** Zwei Fassungen der Startseite (README) vom 10.
  Dezember beschrieben das Projekt mit Worten, die Chris nicht wollte. Auf
  seinen Wunsch wurden diese beiden Fassungen in der Versionsgeschichte
  geändert. Dadurch haben alle Einträge neue Kennungen.

Ich habe die neue Geschichte gegen meinen Abzug der alten geprüft: 14 Einträge
bis zum 19. Dezember, bei jedem dieselben Zeitangaben und dieselbe Nachricht.
Inhaltlich weicht nur die Datei `README.md` in zwei Einträgen ab. Alle
anderen Dateien, darunter Pläne, Programme und Laborbuch, sind in jedem
Eintrag gleich.

| Eintrag | Kennung seit dem 22.12. |
| --- | --- |
| erster Stand, 10.12. | f6666ef |
| eigentliche Läufe, 19.12. | 4c3d624 |
| Einzelansicht der 13 Kandidaten, 19.12. | 9496a6c |
| erster Entwurf des Papers, 19.12. | 22221a3 |

**Folge fürs Paper.** Das Paper stützt die Aussage, die Regeln hätten vor den
Läufen festgestanden, auf datierte Pläne. Bei einer Drittstelle hinterlegt
waren sie nie. Die Versionsgeschichte seit dem 10. Dezember war bisher ein
Beleg dafür; das Archiv war aber bis zum 22. Dezember privat, und seine
öffentliche Geschichte ist an diesem Tag neu erzeugt worden. Ein Leser kann
die Zeitangaben also nicht unabhängig prüfen. Abschnitt 3.1 des Papers sagt
das jetzt offen: Die Dateien stehen seit dem 10. Dezember unter
Versionskontrolle, in einem bis zum 22. Dezember privaten Archiv; an diesem
Tag wurde die Geschichte neu erzeugt, nachdem die Beschreibung des Projekts in
zwei frühen Fassungen einer Übersichtsdatei umformuliert worden war, bei sonst
unverändertem Inhalt und unveränderten Zeitangaben; die Datierung der Pläne
ruht damit allein auf den Aufzeichnungen des Projekts.

Der Satz ist als vorläufig gekennzeichnet. Den Wortlaut entscheidet Chris.

## 9. Was Chris entscheiden oder prüfen muss

Das Gutachten stellt zehn Fragen an den Autor. Entschieden sind der Titel
(21.12.), die Selbstbeschreibung im Archiv und das öffentliche Archiv (22.12.).
Bei den übrigen steht im Paper vorläufig, was der Gutachter empfiehlt. Punkt 8
kommt nicht aus dem Gutachten. Punkt 9 galt mit der Kürzung auf 12 und 8
Seiten als erledigt und ist seit der Auskunft der Redaktion wieder offen.

1. **Lesart "bekannter Veränderlicher".** Vorläufig bleibt (a) die Hauptzahl
   (13 von 21.187), und (d) wird überall mitberichtet (7 von 18.209).
2. **Erklärung zur KI-Nutzung.** Der Wortlaut muss von Chris kommen. Dazu
   gehört, dass er die 13 Einzelblätter in `ergebnisse/einzelansicht/` selbst
   durchsieht und das hier festhält.
3. **Die 783 ausgeschlossenen Sterne:** vorläufig als Beschreibung, nicht als
   eigenes Ergebnis.
4. **Dauerhafter Ort der Daten:** ein Abzug mit DOI (zum Beispiel Zenodo),
   Tabellen für das Datenzentrum CDS, und ob Gutachten und Antwort ins
   öffentliche Archiv kommen.
5. **Suchen anderer Gruppen:** ob und wie sie genannt werden.
6. **Das Zitat vor der Einleitung:** ob es bleibt. Sein Wortlaut ist weiter
   nur an zwei Internetquellen geprüft, nicht am Buch.
7. **Anschrift** im Kopf des Papers. Die Redaktion von A&A verlangt in der
   Zugehörigkeit mindestens Ort und Land; im Entwurf steht bisher nur das
   Land.
8. **Der neue Satz zur Versionsgeschichte** in Abschnitt 3.1.
9. **Zeitschrift und Kosten** (Abschnitt 7, Punkt 12). Wechselt die
   Zeitschrift, ändern sich Vorlage und Seitengrenze des Papers.

Dazu bleibt: Chris sollte das Paper selbst ganz lesen.

## 10. Ablage

- `paper/`: überarbeiteter Entwurf (`main.tex`, `main.pdf`), Zahlen, Tabellen,
  Abbildungen, Quellenprüfung; `paper/README.md` beschreibt den Bau.
- `code/gutachten_*.py`, `code/ereignisbesuche.py`: die neuen Programme.
- `ergebnisse/gutachten/`: Protokolle und Tabellen dazu, das Blatt der elf
  tiefen Fälle (`unruhige_elf.pdf`), die Mitschriften der Abfragen beim VSX
  und der Liste bekannter Fehler von DR4, der Zahlenvergleich der beiden
  Fassungen.
- `ergebnisse/einzelansicht/dr3_vergleich.pdf`: DR3 gegen DR4 für die sechs
  Kandidaten mit DR3-Messreihen.
- `literatur/arxiv_suche_2026-12-22.md` und ein neuer Bogen zu Liu 2026.
- Nur im Projektordner, nicht im Archiv: `gutachten/` (Gutachten,
  Nachrechnungen des Gutachters, meine Antwort), die Fassung vor dem
  Gutachten (`paper/*_vor_gutachten*`; im Archiv ist das der Eintrag 22221a3)
  und die Arbeitsdateien der Überarbeitung (`paper/umbau/`).

## Offen

- Die neun Punkte aus Abschnitt 9 und Chris' Durchsicht des ganzen Texts.
- Die Nachprüfung der Überarbeitung durch den Gutachter, Befund für Befund.
- Abgleich mit SIMBAD und VizieR, sobald das Rechenzentrum erreichbar ist.
- Bekannte Objekte mit monatelanger Verdunkelung durch die festgeschriebene
  Kette schicken; bisher lief nur Tabbys Stern hindurch.
- Für die 13 Kandidaten: Einzelspektren und Einzelastrometrie von DR4, Archive
  anderer Durchmusterungen (KELT, SuperWASP, ZTF), Nachbeobachtung.
- Vor einer Einreichung: Vorabdrucke neu prüfen, Literatursuche wiederholen,
  Angaben zum Archiv am endgültigen Stand prüfen, Durchsicht durch einen
  Fachleser.

## Nachtrag vom 22.12.2026, 23:10 Uhr MEZ

Drei Angaben dieses Eintrags sind seit der Prüfung eines fremden Gutachtens
berichtigt:

1. Die Obergrenzen waren nach innen gerundet. Die Hauptgrenze ist nach außen
   gerundet 0,019 %, nicht 0,018 %; die Spanne für 500 Tage 0,018 bis 0,037 %,
   für 700 Tage 0,047 bis 0,093 %.
2. "Ein undurchsichtiger Körper ist bei 4,6 Mikrometern mit 4,9
   Standardfehlern ausgeschlossen" ist zu stark: 78 % des Gewichts liegen auf
   einem Besuch, ohne ihn bleiben 2,1 bis 3,3 Standardfehler.
3. Die Aussage "alle 13 in der aktiveren Hälfte" bleibt richtig, sagt aber
   nichts über die Streuung hinaus: Sterne gleicher Streuung sind genauso
   aktiv.

Maßgeblich ist der Eintrag
`2026-12-22_fremdes_gutachten_und_vierte_nachpruefung.md`.
