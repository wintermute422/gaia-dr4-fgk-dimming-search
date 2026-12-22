# 19. Dezember 2026: Das Paper, erster vollständiger Entwurf

Chris hat die Einordnung der 13 Kandidaten geteilt ("13 Kandidaten sind super,
ich gehe mit") und den Auftrag gegeben, das Paper zu schreiben, mit einem Zitat
aus Iain M. Banks' "Consider Phlebas" am Anfang, wenn es passt. Dieser Eintrag
hält fest, was jetzt vorliegt, was ich beim Schreiben noch gerechnet habe, was
sich dadurch an früheren Aussagen ändert, und was Chris entscheiden muss.

An den festgeschriebenen Regeln, Zahlen und Programmen ist nichts geändert.
Kein Kandidat ist gestrichen. **Alles, was in diesem Eintrag gerechnet wurde,
ist nachträglich (post hoc) entstanden**, also nach Ansicht der Ergebnisse, und
steht im Paper so gekennzeichnet (dort gesammelt in Anhang A). Das gilt auch
für die Trefferquote auf der ganzen Stichprobe: Der Analyseplan verlangt sie,
aber welche Tiefen und Dauern ich einsetze, habe ich erst nach den Läufen
gewählt.

Nach außen ging nichts. Es wurde nichts gekauft und kein Konto angelegt.

## Kurzfassung

1. **Der Entwurf liegt vor:** `paper/main.pdf`, 20 Seiten im Satz von
   Astronomy & Astrophysics, auf Englisch. Titel: "How often do quiet Sun-like
   stars dim? A pre-specified search of Gaia DR4 epoch photometry within
   100 pc". Haupttext samt Literatur 12 Seiten (kostenfrei sind 12), Anhang
   8 Seiten (kostenfrei sind 8), Kurzfassung 299 Wörter (erlaubt sind 300),
   69 Quellen.
2. **Die Häufigkeit:** 13 Kandidaten unter 21.187 Sternen, das sind
   0,061 Prozent (95 Prozent Sicherheit: 0,033 bis 0,105 Prozent) in
   5,2 Jahren. Der Nenner ist neu (Abschnitt 3.1).
3. **Die Obergrenze:** Verdunkelungen von 10 bis 40 Prozent über 100 bis
   300 Tage gab es bei weniger als 0,018 Prozent der Sterne, also bei weniger
   als einem von 5.500.
4. **Alle 13 Kandidaten sind chromosphärisch aktiv.** Eine Aktivitätsmessung
   aus den Gaia-Spektren, die mit den Helligkeiten nichts zu tun hat, setzt
   alle 13 in die aktivere Hälfte ihrer Farbklasse. Zufall wäre 1 zu 8.000.
5. **Kandidat 13, der tiefste (7 Prozent), ist echt und sieht nach Flecken
   aus.** Er hat einen Begleitstern, der in denselben Durchgängen gemessen
   wurde und ruhig blieb. Im Infrarot war die Verdunkelung nur 0,3-mal so tief
   wie im Sichtbaren. Das schließt einen undurchsichtigen Körper aus.
6. **Sammeltest:** Der Befund steht, aber seine Größe hängt von der
   Bezugslinie ab. Der bisher unerklärte Anstieg am Ende der Messzeit ist ein
   Randeffekt (Abschnitt 3.10).
7. **Gerätegeschichte:** Die zu dunklen Messungen vor den ersten zwei
   Enteisungen sind blau, treffen einzelne Sterne und können in beiden
   Teleskopen übereinstimmen. Weder die Nachbar-Kontrolle noch der Vergleich
   der Teleskope schützt also sicher davor.
8. **Berichtigungen:** Mehrere Aussagen der beiden Einträge von heute früh
   stimmen so nicht mehr (Abschnitt 5).
9. **Bei Chris liegen** sieben Entscheidungen (Abschnitt 7), darunter die
   Angaben zum Autor, der Wortlaut zur KI-Beteiligung und das Zitat.

## 1. Was vorliegt und wie es entsteht

| Datei in `paper/` | Inhalt |
| --- | --- |
| `main.pdf` | der gebaute Entwurf |
| `main.tex` | der Text. Er enthält keine von Hand getippte Ergebniszahl. |
| `zahlen.py` | liest die Dateien in `ergebnisse/` und `daten/` und schreibt daraus `numbers.tex` (rund 1.050 Zahlen als Textbausteine), die Tabellen in `tab/` und die Liste `zahlen.log` |
| `abbildungen.py` | zeichnet die sechs Abbildungen in `abb/` |
| `quellen/baue_bib.py` | schreibt das Literaturverzeichnis `refs.bib` und das Prüfprotokoll `quellenpruefung.md` |
| `baue.sh` | baut das PDF |
| `README.md` | Anleitung auf Englisch |

Der Grund für diesen Aufbau: Eine Zahl, die im Text steht, soll nicht von der
Zahl in der Ergebnisdatei abweichen können. `zahlen.py` bricht ab, wenn ein
Suchmuster in einem Protokoll nicht genau einmal vorkommt oder wenn zwei
Quellen derselben Zahl einander widersprechen. Ändert sich ein Ergebnis,
genügen vier Befehle (siehe `paper/README.md`), und der Text zieht nach.

**Aufbau des Papers.** Einleitung, Daten und Stichprobe, Methoden (was wann
festgeschrieben wurde, Suchregeln, Filter, Kontrollen, Einsetz-Test),
Ergebnisse (Verdunkelungen, die 13 Kandidaten, Gerätegeschichte, Häufigkeit,
Obergrenzen, Aufhellungen, Trends, Sammeltest, Kontrollen), Diskussion,
Schluss. Fünf Anhänge: A Protokoll der Festschreibungen und Liste aller
nachträglichen Entscheidungen, B Stichprobe, Regel für Einzelmessungen und
Suche ohne diese Regel, C Trefferquoten für Aufhellungen und Trends, D die
Sterne, die die Regel erfüllen, samt Einzelprüfungen, E nachträgliche
Diagnosen.

**Format.** Die Vorlage ist `aa.cls` in Fassung 9.4 vom 27. November 2025.
Deutschland ist Trägerland der Zeitschrift, deshalb sind 12 Seiten Haupttext
und 8 Seiten Anhang kostenfrei, darüber kostet jede Seite 150 Euro. Der erste
Entwurf war im Haupttext länger. Ich habe zwei Abbildungen (Stichprobe,
Zeitverlauf) und die Einzelheiten zu TESS, Infrarot und Kandidat 13 in den
Anhang verlegt und gekürzt, ohne ein Ergebnis wegzulassen.

**Vorlage nicht im Archiv.** Die drei Dateien der Vorlage (`aa.cls`, `aa.bst`,
`linenoaa.sty`) tragen den Vermerk "Copyright EDP Sciences, all rights
reserved". Sie liegen zum Bauen im Projektordner, kommen aber nicht ins
GitHub-Archiv, weil das Archiv mit dem Paper öffentlich werden soll. Das ist
meine Entscheidung, sie steht in `.gitignore` und in `paper/README.md`.

## 2. Das Zitat

Über der Einleitung steht:

> "... one of those singularly interesting Events they see so rarely these
> days." Iain M. Banks, Consider Phlebas (1987)

Der Satz stammt aus dem Anhang des Romans, der den Krieg zwischen den Idiranern
und der Kultur aus großer Entfernung zusammenfasst. Vollständig heißt es dort,
die älteren Zivilisationen der Galaxis hätten den Krieg als den
bedeutendsten Konflikt der letzten fünfzigtausend Jahre eingestuft "and one of
those singularly interesting Events they see so rarely these days".

Warum dieser Satz: Das Paper zählt, wie selten ein ruhiger Stern etwas
Auffälliges tut, und der letzte Absatz endet damit, dass Ereignisse wie bei
Tabbys Stern in der Sonnenumgebung "singular" bleiben. Der Ausschnitt sagt nur
etwas über Seltenheit. Eine Deutung der Befunde als Technik oder als Werk von
irgendwem enthält das Paper nicht, wie in den Grundregeln festgelegt.

Geprüft habe ich den Wortlaut an zwei voneinander unabhängigen Stellen im
Netz, die den Satz gleich wiedergeben, mit großem E in "Events": an dem Aufsatz
"Cultural Marxism 1: Consider Phlebas" auf eruditorumpress.com und an einer
Zitatsammlung auf GitHub, die als Fundstelle "Consider Phlebas, Appendices,
p. 507" nennt. Das Buch selbst lag mir nicht vor. **Chris sollte den Wortlaut
vor der Einreichung an seiner Ausgabe prüfen.**

Zweite Wahl, aus demselben Anhang: "A small, short war that rarely extended
throughout more than .02% of the galaxy by volume and .01% by stellar
population." Das passt zu den kleinen Prozentzahlen des Papers, ist aber ohne
den Roman kaum verständlich. Eine Fachzeitschrift kann ein Motto streichen;
dem Paper fehlt dann nichts.

## 3. Was beim Schreiben neu gerechnet wurde (alles nachträglich)

### 3.1 Der richtige Nenner: 21.187 statt 34.124 Sterne

Im Eintrag von heute früh stand "13 von 34.124, also 0,038 Prozent". Das ist
zu günstig gerechnet. Die Filterschritte 1, 2 und 4 hängen vom Stern ab, nicht
vom Ereignis: Ein Stern mit einem Nachbarn innerhalb von 5 Bogensekunden, ein
bekannter Doppelstern oder ein Stern mit Infrarot-Überschuss hätte nie
Kandidat werden können. Solche Sterne gehören nicht in den Nenner.

Ich habe die drei Filter deshalb auf alle brauchbaren Sterne angewandt
(`code/lade_doppelsterne.py`, `code/sterne_filter.py`, Ausgabe
`ergebnisse/sterne_filter.csv`): 6.781 haben einen Nachbarn, 10.600 sind
bekannte Doppelsterne oder Veränderliche im Sinn von Schritt 2, 189 haben
einen Infrarot-Überschuss (die Gruppen überschneiden sich). Es bleiben
**21.187 Sterne**, 52 Prozent der Stichprobe. Darauf bezogen sind die
13 Kandidaten **0,061 Prozent** (0,033 bis 0,105), oder 1,2 Ereignisse je
10.000 Sternjahre. Ohne die beiden Kandidaten der Klasse C sind es
0,052 Prozent.

### 3.2 Trefferquote auf der ganzen Stichprobe

Bisher gab es Trefferquoten nur aus Probeläufen mit 300 bis 360 Sternen. Jetzt
ist in jeden brauchbaren Stern ohne eigenes Ereignis (33.949 Sterne) jede
Kombination aus zehn Tiefen (2 bis 40 Prozent) und sieben Dauern (1 bis
1.000 Tage) eingesetzt worden, einmal farblos und einmal staubartig, und die
unveränderte Kette ist darübergelaufen (`code/trefferquote.py`, Tabellen
`ergebnisse/trefferquote_*.csv`). Für die Geschwindigkeit rechnet das Programm
die Besuchstabellen ohne Schleifen. Dass es dabei dasselbe liefert wie die
festgeschriebenen Programme, ist an 3.000 Sternen mit und ohne eingesetztes
Signal geprüft: 15.000 Fälle, keine Abweichung
(`ergebnisse/trefferquote_pruefe.log`).

| Dauer (Halbwertsbreite) | 3 % | 5 % | 10 % |
| --- | --- | --- | --- |
| 30 Tage | 2,9 % | 11 % | 25 % |
| 100 Tage | 46,0 % | 68,9 % | 88,0 % |
| 300 Tage | 72,8 % | 85,4 % | 97,5 % |

Kürzer als 10 Tage findet die Suche praktisch nichts (die Ereignisse fallen
zwischen die Besuche), bei 2 Prozent Tiefe nur wenige Prozent (das ist genau
die Schwelle), und 1.000 Tage lange Ereignisse gehen verloren, weil sie den
Stern "zu unruhig" machen oder den Normalwert verschieben. Die Probeläufe
hatten 43 und 95 Prozent ergeben, wo jetzt 46,0 und 97,5 stehen.

**Obergrenzen.** Kein Kandidat ist tiefer als 7,03 Prozent. Für tiefere
Ereignisse gilt deshalb: Hätte es sie gegeben, wären sie mit der gemessenen
Trefferquote aufgefallen. Gezählt wird dabei nur, was mit einer gemessenen
Tiefe über 7,03 Prozent wiedergefunden wird. Ergebnis: Verdunkelungen von 10
bis 40 Prozent über 100 bis 300 Tage, farblos oder staubartig, gab es bei
**weniger als 0,018 Prozent** der Sterne (je nach Fall 0,014 bis 0,018), also
bei weniger als einem von 5.500 in 5,2 Jahren. Für 30 Tage sind die Grenzen
schwächer (0,031 bis 0,083 Prozent). Aufhellungen von 10 Prozent: weniger als
0,016 Prozent (100 Tage) und 0,014 Prozent (300 Tage). Die groben Werte von
heute früh (0,010 Prozent) waren mit dem alten Nenner und ohne die Bedingung an
die Tiefe gerechnet.

**Trends.** Eingesetzte Trends von 0,3 Prozent pro Jahr werden zu 73 Prozent
gefunden, von 0,5 bis 0,75 zu 83 Prozent. Die 59 Trend-Kandidaten sind
0,28 Prozent der 21.187 Sterne. Weil gleich viele heller wie dunkler werden
(31 und 28), gibt es für stetig verblassende Sterne aus einer einseitigen
Ursache wie Staub eine Obergrenze von 0,08 Prozent.

### 3.3 Die Suche ohne die Regel für Einzelmessungen

Beim Festschreiben der Regel war versprochen, zu berichten, was die Suche ohne
sie findet (`code/roh_suche.py`). Ohne Regel sind 36.372 Sterne brauchbar und
226 zeigen 269 Verdunkelungen in G. Die Drei-Farben-Regel erfüllen 32 Sterne
(mit Regel: 31, in beiden Listen 24). Von den 32 betreffen die Filter 15
nicht: 12 der 13 Kandidaten, den Bedeckungsstern aus TESS und zwei weitere.
Diese zwei sind Messfehler: Bei einem liegt G in sieben Durchgängen bei der
Hälfte des Normalwerts, während Blau und Rot unverändert sind, beim anderen
zwölfmal bei 0,91. Genau diese Durchgänge wirft die Passprobe der Regel
heraus. Kandidat 7 fehlt ohne Regel, weil seine Streuung dann etwas größer ist
und nur ein Besuch über 5 Sigma kommt. **Die Regel hat also keinen tiefen
Kandidaten verschluckt.**

### 3.4 Was heißt "bekannte Veränderliche"? Drei Lesarten

Der Analyseplan sagt in Schritt 2 "bekannte Doppelsterne und Veränderliche"
und definiert das nicht. Im Paper stehen jetzt alle drei möglichen Lesarten
mit ihrem Ergebnis:

| Lesart | Was fliegt heraus | Kandidaten |
| --- | --- | --- |
| (a), umgesetzt | Bedeckungssterne und alle Gaia-Klassen außer SOLARLIKE | 13 von 21.187 |
| (b) | zusätzlich Klasse SOLARLIKE und die Flecken-Liste | 1 von 13.806 (Kandidat 2) |
| (c) | jeder Stern mit Gaias allgemeinem Kennzeichen VARIABLE | 0 von 13.354 |

Heute früh stand im Laborbuch nur "1 statt 13". Die Lesart (c) kannte ich da
noch nicht: Alle 13 Kandidaten tragen das Kennzeichen VARIABLE. Das Paper nennt
das im Abstract, in Tabelle 1, in den Grenzen und im Schluss. Begründung für
(a): Diese Kennzeichen entstehen aus denselben Messreihen, die wir
durchsuchen. Ein Stern kann sie gerade wegen seiner Verdunkelung tragen (von
den 31 Sternen, die die Regel erfüllen, tragen 28 das Kennzeichen), und (c)
würde fast jeden Stern mit einem findbaren Ereignis von vornherein entfernen.
Anhang A nennt dazu zwei Schriftstücke von vor den Läufen: Der Zusatzplan vom
9. Dezember behandelt die Flecken-Liste bei den Trends als Kennzeichen, und
eine Notiz vom 10. Dezember im Archiv sagt nach der Lektüre von Chornay u. a.,
die Klasse sei kein Ausschlussgrund. **Diese Entscheidung habe ich getroffen
und offengelegt; ausdrücklich bestätigt hat Chris sie bisher nicht.**

### 3.5 Aktivität aus den Spektren: alle 13 in der aktiveren Hälfte

Der Einwand gegen alle bisherigen Aktivitätsbelege war der Zirkelschluss: Gaias
Kennzeichen "sonnenähnlich veränderlich" kommt aus den Helligkeiten selbst.
DR4 enthält aber auch eine Messung, die davon unabhängig ist. Das Spektrometer
an Bord misst in drei Kalziumlinien im nahen Infrarot, wie viel zusätzliches
Licht aus der Chromosphäre kommt, der heißen Schicht über der Sternoberfläche.
Je stärker das Magnetfeld eines Sterns, desto mehr Flecken und desto heller
diese Linienkerne. Diesen Index (Tabelle `ap_emission`, Lanzafame u. a. 2023)
gibt es für 97 Prozent der 21.187 Sterne (`code/lade_aktivitaet.py`,
`daten/aktivitaet_dr4.csv`).

Weil der Index von der Temperatur abhängt, bekommt jeder Stern einen Rang
unter den Sternen gleicher Farbe: 0 für den ruhigsten, 1 für den aktivsten
(`code/aktivitaet.py`). Die Rechenweise habe ich festgelegt, nachdem ich die
Verteilung des Index und die Werte der 13 gesehen hatte, aber bevor eine der
Zahlen unten gerechnet war. Auch das steht im Paper.

- Die 13 Kandidaten haben Ränge von 0,51 bis 0,92, im Mittel 0,72. Dass 13
  zufällig gezogene Sterne alle über 0,5 liegen, hat die Wahrscheinlichkeit
  1 zu 8.000.
- In der aktiveren Hälfte liegen alle 13 (0,14 Prozent von 9.620 Sternen), in
  der ruhigeren keiner von 10.978 (Obergrenze 0,027 Prozent).
- Der Überschuss des Sammeltests steigt vom ruhigsten zum aktivsten Viertel
  von 0,31 ± 0,08 auf 2,72 ± 0,19 je 100 Sterne, also auf das Neunfache. Bei
  Sternen ohne jedes Helligkeits-Kennzeichen steigt er genauso (0,20 auf
  1,29). Die Abhängigkeit ist also kein Nebenprodukt der Kennzeichen.

Das ist der stärkste einzelne Hinweis darauf, dass wir Sternaktivität sehen.

### 3.6 Kandidat 13: echt, und in fünf Farben wie ein Fleck

Kandidat 13 ist HIP 44814, ein K-Zwerg in 60,5 Parsec Entfernung. Beim
Auswerten der TESS-Daten fiel auf, dass nur 42 bis 48 Prozent des Lichts in
der Messblende von ihm stammen. Der Rest kommt von HIP 44817, einem etwa
gleich hellen Stern in 10,6 Bogensekunden Abstand, mit gleicher Entfernung,
gleicher Bewegung am Himmel und gleicher Geschwindigkeit entlang der
Sichtlinie: ein echtes Paar, die beiden Sterne sind mindestens 640-mal so weit
voneinander entfernt wie die Erde von der Sonne.

Für uns ist das ein Glücksfall. Die beiden laufen 0,14 Sekunden nacheinander
über dieselbe Detektorreihe desselben Teleskops, in allen 101 gemeinsamen
Durchgängen. Der Begleiter ist also ein Vergleichsstern unter gleichen
Bedingungen (`code/begleiter_kandidat13.py`):

- Beim ersten Besuch (21. bis 23. August 2014) liegt Kandidat 13 in allen
  7 Durchgängen 6,7 bis 7,0 Prozent unter normal, in beiden Teleskopen und auf
  4 Detektorreihen. Der Begleiter liegt in 6 davon innerhalb von 0,5 Prozent
  seines Normalwerts. In einem liegt er 3,5 Prozent tiefer; ob das ein
  Messfehler oder ein kurzer Einbruch des Begleiters ist, lässt sich nicht
  sagen.
- Über die 13 Besuche bis Januar 2016 ist Kandidat 13 im Mittel 3,0 Prozent zu
  dunkel, der Begleiter 0,0 Prozent, nie mehr als 1,0 Prozent daneben.

Damit ist ein Messeffekt des Satelliten als Ursache **ausgeschlossen**. Die
Erholung dauert rund 480 Tage (16 Monate) und läuft glatt über beide
Enteisungen und Nachfokussierungen hinweg.

Dazu das Infrarot (`code/neowise_begleiter13.py`). Der Satellit NEOWISE hat
den Stern alle sechs Monate gemessen. In den ersten drei Besuchen (Januar
2014 bis Januar 2015) war er bei 4,6 Mikrometern 1,7 ± 0,3 Prozent dunkler als
später, gemessen am Begleiter 1,7 ± 0,5 Prozent (3,1 Sigma). Der erste dieser
Besuche liegt sieben Monate vor Gaias erstem Besuch. Die Episode dauerte also
wahrscheinlich zwei Jahre oder länger.

Jetzt lässt sich vergleichen, wie tief die Verdunkelung in jeder Farbe war,
bezogen auf G (`code/kandidat13_farben.py`):

| Farbe | gemessen | kühle Flecken | undurchsichtiger Körper | feiner Staub |
| --- | --- | --- | --- | --- |
| Blau (BP) | 1,19 ± 0,07 | 1,10 bis 1,19 | 1 | 1,26 |
| Rot (RP) | 0,81 ± 0,06 | 0,83 bis 0,88 | 1 | 0,76 |
| Infrarot 4,6 µm | 0,28 ± 0,09 | 0,31 bis 0,39 | 1 | 0,03 |

Ein undurchsichtiger Körper (Begleiter mit Ringen, dichte Scheibe) würde alle
Farben gleich stark abdunkeln. Das ist im Infrarot mit 8 Sigma ausgeschlossen.
Feiner Staub wie zwischen den Sternen ließe im Infrarot fast nichts übrig; das
ist mit 2,8 Sigma unwahrscheinlich, aber nicht ausgeschlossen. Grober Staub
mit Körnern über einem Mikrometer ist durch die Messung nicht ausgeschlossen;
er müsste zufällig genau das Spektrum eines Flecks nachahmen. Flecken, die 200
bis 1.000 Grad kühler sind als die Oberfläche, passen in allen drei Farben.
Für 7 Prozent Verdunkelung müssten sie zusätzlich 11 bis 19 Prozent der
sichtbaren Scheibe bedecken. Der Stern ist der chromosphärisch aktivste der
13 (Rang 0,92, sein Begleiter 0,88). Die Vergleichswerte für Flecken sind eine
grobe Rechnung mit Wärmestrahlung, kein Sternatmosphären-Modell.

Meine Deutung, im Paper so formuliert: eine Episode außergewöhnlich starker
Fleckenbedeckung auf einem jungen, aktiven K-Zwerg. Weil dies der tiefste und
am besten untersuchte Fall ist, macht er dieselbe Erklärung für die anderen
wahrscheinlicher. Bewiesen ist sie für die anderen zwölf nicht.

Zwei Dinge dazu, die früher falsch oder unvollständig waren: Die
Rotationsperiode von 31,3 Tagen, die Gaia für Kandidat 13 angibt, beruht auf
einem einzigen Abschnitt, dessen Schwankung die Verdunkelung selbst ist. Und
das Prüfpaket des Zusatzplans sucht Nachbarn im Umkreis von 10 Bogensekunden;
der Begleiter in 10,6 liegt knapp außerhalb und war deshalb nicht aufgefallen.

### 3.7 TESS und Kandidat 12

Für 12 der 13 Kandidaten gibt es TESS-Lichtkurven, zusammen 62 Stück aus den
Jahren 2018 bis 2026, jede über einen Sektor von 27 Tagen (`code/tess_kandidaten.py`,
`tess_perioden.py`, `tess_nachbarn.py`, `tess_kopfzeilen.py`; die Dateien
liegen in `daten/tess/`). Kandidat 10 hat keine. Keine Lichtkurve zeigt
Bedeckungen. Innerhalb eines Monats schwanken die zehn Kandidaten außer 12
und 13 um 0,08 bis 0,9 Prozent. Eine klare Rotationsperiode zeigen nur drei:
Kandidat 1 (6,6 Tage), 9 (8,0 Tage) und 12 (9,0 Tage). Der eine Sektor von
Kandidat 2 mit scheinbar fast 4 Prozent, den ich heute früh für einen
Messeffekt hielt, ist Sektor 98 (Ende 2025) in der Auswertung QLP: Dort sind
die beiden Umläufe des Sektors gegeneinander versetzt, auch bei Kandidat 9.
Ich halte das weiter für einen Fehler dieser Auswertung, nicht für ein
Verhalten der Sterne.

**Kandidat 12** ist der einzige, bei dem TESS während des Gaia-Ereignisses
gemessen hat (3. November bis 23. Dezember 2019, `code/tess_kandidat12.py`).
TESS zeigt eine Fleckenwelle mit 8,9 Tagen Periode und 2,2 bis 2,3 Prozent
Hub. Gaias zweiter Ereignisbesuch fällt genau in ein Minimum dieser Welle:
TESS liegt dort 1,4 Prozent unter dem Monatsmittel, Gaia 4,5 Prozent unter dem
Fünfjahresmittel. Etwa ein Drittel der Gaia-Abweichung ist also die
augenblickliche Drehstellung eines fleckigen Sterns, der Rest ein insgesamt
tieferes Niveau, das TESS nicht messen kann, weil seine Lichtkurven Monat für
Monat auf 1 gesetzt werden.

### 3.8 Infrarot im Zeitverlauf, Gaias eigene Ausreißer-Hinweise, doppelte Einträge

**NEOWISE für alle Kandidaten** (`code/neowise_kandidaten.py`): 20 bis
22 Besuche je Stern zwischen 2014 und 2024. Der Zusatzplan fragt, ob ein
Stern um sein Ereignis herum im Infrarot heller ist, wie es bei warmem Staub
nahe am Stern sein könnte. Bei keinem ist das so (höchstens 2,0
Standardfehler). Kandidat 13 ist dunkler, siehe oben.

**Gaias Hinweise** (`code/kandidaten_hinweise.py`): Die Gaia-Auswertung hat
selbst 34 der 54 Durchgänge in den Ereignisbesuchen als Ausreißer verworfen,
als sie die mittlere Helligkeit dieser Sterne berechnete (63 Prozent, sonst
1,2 Prozent). Das bestätigt, dass die Messungen abweichen, und ist der Grund,
warum unsere Regel diese Hinweise nicht benutzt. Über die Ursache sagt es
nichts.

**Doppelte Einträge** (`code/doppelte_durchgaenge.py`): 5,2 Prozent der
Einträge in den Messreihen liegen weniger als 5 Sekunden neben einem anderen
Eintrag desselben Sterns, mit anderer Kennnummer, aber gleichem Teleskop und
gleicher Detektorreihe. Bei hellen Sternen sind es 15 Prozent. In der
Dokumentation habe ich dazu nichts gefunden. Die Pläne sahen das nicht vor;
die Einträge zählen wie bisher als eigene Durchgänge. Weil die Helligkeit
eines Besuchs der Median seiner Durchgänge ist, ändert das die Zahl der
Besuche nicht.

### 3.9 Gerätegeschichte, genauer

**An der DR4-Dokumentation nachgeprüft.** Die Daten der Enteisungen und
Nachfokussierungen hatte ich bisher aus der Dokumentation zu DR2. Die
DR4-Dokumentation (Fassung 1.0 vom 30. November 2026, Abschnitte 1.3.2 und
1.3.4) bestätigt die drei Enteisungen (Tag 1726, 1979, 2425) und die zwei
Nachfokussierungen von 2014 und 2015 (Tag 1757 für das eine Teleskop, Tag 2040
für das andere). Neu sind zwei weitere Nachfokussierungen beider Teleskope am
11. Juli 2017 (Tag 2748) und am 3. Dezember 2018 (Tag 3258) und eine Änderung
des Abtastmusters ab 17. Juli 2019 (Tag 3484): Die Drehachse des Satelliten
wandert seitdem für ein Jahr in umgekehrter Richtung.

**Welche Farbe haben die zu dunklen Besuche?** (`code/zeit_farben.py`) Blau.
Vor den ersten zwei Enteisungen ist ein betroffener Besuch im Median in Blau
3,5 und 4,4 Prozent zu dunkel, in Rot dagegen praktisch normal (0,1 Prozent zu
dunkel und 0,8 Prozent zu hell). Das passt
zu Eis, das vor allem blaues Licht schluckt und von der Eichung nicht ganz
ausgeglichen wird. Folge: Die Bestätigung in Rot, die unsere Regel verlangt,
hält die meisten dieser Besuche heraus. Aber nicht alle: Besuche, die in
allen drei Farben über 2 Prozent zu dunkel sind, sind in den beiden
Zeiträumen ebenfalls drei- bis fünfmal so häufig wie später.

**Treffen sie einzelne Sterne oder ganze Durchgänge?** (`code/nachbar_zeit.py`,
`nachbar_abstand.py`) Überwiegend einzelne. Aber die Aussage von heute früh,
die Nachbar-Kontrolle "schlage nicht an", stimmt in der Summe nicht: In den
beiden Zeiträumen trifft ein dunkler Ausreißer 1,9-mal so oft mit einem des
Nachbarn zusammen, wie bei Unabhängigkeit zu erwarten wäre (362 von 4.443),
außerhalb gar nicht (331 gegen 341 erwartet). Selbst bei Paaren unter einer
Bogenminute Abstand ist aber nur jeder siebte Ausreißer gemeinsam. Die meisten
betroffenen Messungen haben also einen unbetroffenen Nachbarn im selben
Durchgang.

**Sehen beide Teleskope dasselbe?** (`code/zeit_teleskope.py`) In gut der
Hälfte der zu dunklen Besuche ist nur ein Teleskop tief. Aber Besuche, in
denen beide über 2 Prozent zu dunkel sind und auf einen Prozentpunkt
übereinstimmen, sind in den beiden Zeiträumen viermal so häufig wie später.

**Was das heißt:** Weder das Etikett "allein" der Nachbar-Kontrolle noch die
Übereinstimmung der zwei Teleskope schließt einen Geräteeffekt aus. Das ist
für jeden wichtig, der in DR4 nach Einbrüchen sucht, und steht als Punkt 7 im
Schluss des Papers.

**Die Kandidaten.** Von den 124 Verdunkelungen in G beginnen 25 in den beiden
Zeiträumen. Erwartet wären 9, denn die Zeiträume enthalten 7,4 Prozent der
Besuche (nicht 9 Prozent und nicht "etwa 12", wie heute früh geschrieben).
Von den 25 in drei Farben bestätigten Ereignissen beginnen 8 dort (erwartet
1,9), darunter 5 der 13 Kandidaten (erwartet 1,0; Wahrscheinlichkeit 0,0018).

Die Ereignisbesuche aller 13 habe ich nach Teleskop getrennt ausgezählt
(`code/kandidaten_durchgaenge.py`): Wo beide Teleskope gültig gemessen haben
(15 von 28 Besuchen, bei 11 Kandidaten), stimmen sie auf 0,3 Prozentpunkte
überein. Die Vergleichssterne der Kandidaten sind in den Ereignis-Durchgängen
im Mittel 0,18 Prozent zu dunkel, bei 7 von 8 Kandidaten mit gleichem
Vorzeichen. Das ist ein schwacher Hinweis, dass etwa ein Zwanzigstel der
gemessenen Tiefen allen Sternen eines Durchgangs gemeinsam ist.

**Die Klassen A, B, C** stehen jetzt in Tabelle 2 des Papers: 8 Sterne A,
3 Sterne B (2, 11 und 13, wobei 13 als echt nachgewiesen ist), 2 Sterne C
(9 und 10). Zu 9 und 10 ist die Lage weniger eindeutig, als ich heute früh
schrieb ("sehr wahrscheinlich Instrument"). Für ein echtes Ereignis spricht:
Beide Teleskope stimmen überein, beide Sterne sind in Rot so dunkel wie in G
(anders als die Masse der Gerätefehler), und der zweite Besuch liegt jeweils
zwischen erster Enteisung und erster Nachfokussierung, wo zu dunkle Besuche
selten sind (2 von 7.469). Dagegen spricht: Die Ereignisse sind auf die ersten
drei Monate der Mission beschränkt, die Sterne sind danach fünf Jahre
unauffällig, und die fünf gleichzeitigen Messungen von Vergleichssternen bei
Kandidat 9 sind im Mittel ebenfalls 0,3 Prozent zu dunkel. Im Paper steht deshalb: "I
suspect these two of being instrumental and cannot show it." **Das ist
schwächer als die Einordnung, der Chris zugestimmt hat.**

### 3.10 Sammeltest: Zufallserwartung, Zeitverlauf, Randeffekt

**Warum es scheinbar zu wenige helle Läufe gab** (`code/sammel_nachtrag.py`).
Die Zufallserwartung entsteht durch Mischen der Besuche eines Sterns. Ein
einzelner starker Ausreißer bleibt dabei im Topf, weil ein einzelner Besuch
kein Ereignis ist. Das Mischen kann zwei solche Ausreißer nebeneinanderlegen
und so einen "Lauf" erzeugen, den es in der echten Reihenfolge nicht geben
kann: Dort wäre er ein Ereignis der Hauptsuche gewesen und vorher
herausgenommen worden. Im Mittel entstehen so 90 dunkle und 92 helle
Schein-Läufe. Ohne sie sagt der Zufall 220 helle Läufe voraus, beobachtet
sind 229: kein Unterschuss mehr. Die Hauptzahl ändert sich dadurch kaum, von
485,8 ± 23,7 auf 474,4 ± 23,0.

**Der Anstieg am Ende der Messzeit ist ein Randeffekt** (`code/lauf_raender.py`,
`lauf_trend.py`). Heute früh stand: In den letzten 200 Tagen gibt es 1,6-mal
so viele Läufe, unerklärt. Die Auflösung:

- Die bestätigten dunklen Läufe sind nicht gleichmäßig über die Zeit verteilt.
  Über dem Zufall sind es 4,8 ± 0,5 je 10.000 Besuche vor Tag 2050,
  2,6 ± 0,2 in der Mitte und 4,2 ± 0,4 ab Tag 3250.
- Sie häufen sich am äußersten Rand: 38 Läufe enthalten den ersten Besuch
  ihres Sterns, 41 den letzten. Bei gleichmäßiger Lage wären es je 15,5. (Ich
  hatte hier zwischenzeitlich mit einer falschen Formel 20,8 erwartet; im
  Paper stand diese Zahl nie.)
- Mit den zwei neuen Nachfokussierungen hat es nichts zu tun: kein Sprung
  (24 Läufe in den 100 Tagen davor, 26 danach; 29 und 32). Der Anstieg läuft
  schon 230 Tage, als das Abtastmuster wechselt. Auch die Abstände der
  Besuche erklären ihn nicht (vorhergesagt 85 und 111 Läufe für Anfang und
  Ende, beobachtet 141 und 167).
- Der späte Anstieg sitzt nur bei den aktiven Sternen: in der aktiveren
  Hälfte 143 Läufe, wo 92,7 zu erwarten wären, in der ruhigeren 22 gegen
  23,9.

Die Erklärung: Der Sammeltest misst Abweichungen vom Median über die ganze
Messzeit. Ein Stern, der über die Jahre langsam heller oder dunkler wird,
liegt an einem Ende am weitesten unter seinem Median. Dort kommen kleine
Senken über die Schwelle, die sonst darunter geblieben wären. Aktive Sterne
ändern ihre Helligkeit langsam, mit ihrem Aktivitätszyklus.

Die Probe darauf: Ich habe den Sammeltest wiederholt und vorher von jedem
Stern in jeder Farbe eine Gerade abgezogen, zum Vergleich auch eine Parabel.
Schwellen, Farbbestätigung und Mischproben sind unverändert.

| | Median (festgeschrieben) | Gerade | Parabel |
| --- | --- | --- | --- |
| dunkle Läufe (Zufall) | 636 (160,2) | 358 (89,5) | 239 (65,7) |
| helle Läufe (Zufall) | 31 (40,4) | 31 (51,7) | 23 (47,1) |
| Schieflage | 485,3 ± 23,1 | 289,2 ± 18,6 | 197,4 ± 15,5 |
| je 100 Sterne | 1,42 ± 0,07 | 0,85 ± 0,06 | 0,58 ± 0,05 |
| ruhigstes Viertel | 0,30 ± 0,08 | 0,23 ± 0,07 | 0,17 ± 0,06 |
| aktivstes Viertel | 2,73 ± 0,19 | 1,47 ± 0,15 | 1,02 ± 0,12 |
| Überschuss je 10.000 Besuche, Anfang | 4,83 ± 0,50 | 1,96 ± 0,35 | 0,84 ± 0,24 |
| Mitte | 2,59 ± 0,20 | 2,04 ± 0,17 | 1,59 ± 0,15 |
| Ende | 4,22 ± 0,39 | 1,52 ± 0,25 | 0,75 ± 0,20 |
| Läufe mit erstem / letztem Besuch (erwartet je) | 38 / 41 (15,5) | 20 / 18 (8,6) | 7 / 9 (5,6) |

Die Spalte "Median" ist der festgeschriebene Test mit neuen Mischproben,
deshalb 485,3 statt 485,8. Mit der Geraden ist die Häufung an beiden Enden
weg, bei ruhigen wie bei aktiven Sternen. Die abgezogenen Geraden sind klein:
Zwei Drittel liegen zwischen −0,04 und +0,04 Prozent pro Jahr.

**Was daraus folgt.** Der festgeschriebene Befund bleibt: Die Schieflage ist
mit jeder Bezugslinie deutlich (mindestens 12 Unsicherheiten), und alle drei
Bedingungen des Plans sind erfüllt. Aber ihre Größe hängt davon ab, wie viel
von der langsamen Veränderung eines Sterns die Bezugslinie mitmacht: Rund
40 Prozent des Überschusses verschwinden mit der Geraden. Beide Zahlen stehen
im Paper nebeneinander, im Abstract "1,42 ± 0,07 je 100 Sterne (0,85 ± 0,06
nach Abzug einer Geraden)". Welche man "richtig" nennt, ist eine Frage der
Definition: Der Median zählt auch Senken mit, die erst durch eine langsame
Abnahme über die Schwelle kommen, die Gerade nur die kurzen.

**Ein kleiner Rest ist Gerät.** Eine Häufung nur an einem Ende kann nicht von
langsamen Sternänderungen kommen, denn Sterne werden so oft heller wie
dunkler. In der ruhigeren Hälfte gibt es am Anfang 31 Läufe, wo 17,6 zu
erwarten wären, am Ende aber keinen Überschuss: 13 ± 6 Läufe, die
wahrscheinlich vom Gerät stammen. Dazu passt die Hauptsuche: Von ihren
124 Verdunkelungen enthalten 11 den ersten Besuch des Sterns und nur 1 den
letzten (erwartet je 3,1). Hat die aktivere Hälfte gleich viele solche Läufe,
sind es zusammen etwa 4 Prozent der bestätigten dunklen Läufe.

**Nebenbei aufgefallen, nicht weiterverfolgt:** Wie oft ein Lauf beginnt,
hängt vom Abstand seiner ersten zwei Besuche ab (häufig bei unter 5 Tagen und
bei 20 bis 30 Tagen, selten bei 5 bis 10 Tagen). Das ist zu erwarten, wenn die
Senken der Drehung des Sterns folgen und zwei Besuche dieselbe Seite sehen.
Es könnte aber auch an der Abtastrichtung liegen. Im Paper steht es als
ungeprüfte Beobachtung.

### 3.11 Tabbys Stern mit der festgeschriebenen Kette

Als Probe (`code/tabbys_stern.py`): Unsere Kette findet bei Tabbys Stern
nichts. Nach der Regel für Einzelmessungen bleiben 56 Besuche (roh 58). Die
drei tiefsten liegen 1,65, 1,43 und 0,96 Prozent unter normal, jeder im
Blauen stärker als im Roten, jeder ein einzelner Besuch. Zwei davon fallen in
die Einbrüche von 2017, die vom Boden aus verfolgt wurden. Der Trend wechselt
zwischen erster und zweiter Hälfte das Vorzeichen und erfüllt die Trend-Regel
nicht. Das Paper sagt deshalb ausdrücklich: Die Obergrenzen gelten für
monatelange Verdunkelungen, nicht für die tagelangen Einbrüche, für die
Tabbys Stern bekannt ist.

## 4. Was das Paper behauptet, und was nicht

In einem Satz: Ruhige sonnenähnliche Sterne werden tatsächlich dunkler, um ein
paar Prozent bei etwa sechs von zehntausend Sternen in fünf Jahren und um
kleinere Beträge viel häufiger, und alles Messbare deutet auf ihre eigenen
Flecken.

Was es nicht behauptet:

- dass irgendeiner der zwölf anderen Kandidaten als Fleckenstern bewiesen
  ist. Staub ist für sie nicht ausgeschlossen, und der Infrarot-Filter hätte
  bei diesen Sternen nur sehr viel warmen Staub bemerkt (einen Überschuss ab
  23 bis 130 Prozent des Sternlichts bei 22 Mikrometern).
- dass es keine Sterne wie Tabbys Stern gibt. Kurze Einbrüche sieht die Suche
  nicht.
- dass die nachträglichen Zusammenhänge Tests wären. Sie sind Beschreibungen.

Die Grenzen stehen im Paper als eigene Liste (Abschnitt 5.4), darunter: Die
Festschreibung ist dokumentiert, aber nirgends außerhalb hinterlegt worden,
und das Archiv steht erst seit dem 10. Dezember unter Versionskontrolle; es
gibt keinen Abgleich mit der Literatur; die im Plan vorgesehene
Nachbeobachtung hat nicht stattgefunden.

## 5. Berichtigungen an den beiden Einträgen von heute früh

Die alten Einträge bleiben unverändert stehen. Hier steht, was an ihnen nicht
mehr gilt.

| Eintrag | Dort stand | Richtig ist |
| --- | --- | --- |
| Läufe, Schritt 1 | Bei 9 Sternen "trägt der Nachbar 45 Prozent des Lichts oder mehr bei", bei 3 ist er "sehr schwach" | Die Zahl ist das Verhältnis Nachbar zu Stern, nicht der Anteil am Gesamtlicht; bei sechs der neun ist der Nachbar der hellere. Von den übrigen vier haben zwei einen Nachbarn innerhalb einer Bogensekunde ohne veröffentlichte Helligkeit, zwei einen in über 4 Bogensekunden mit 1 Prozent und unter 0,01 Prozent. |
| Läufe, Schritt 2 | "Wer anders entscheidet, kommt auf 1 statt 13" | Es gibt eine dritte Lesart mit 0 Kandidaten (Abschnitt 3.4). |
| Läufe, Tabelle der 13 | Blau zu Rot bei Kandidat 9: 1,18; bei Kandidat 6: 1,37 | 1,31 und 1,36. Das Verhältnis zählt nach dem Zusatzplan nur Besuche, in denen beide Farben gemessen sind; 1,18 war das Verhältnis der Mittelwerte aus verschieden vielen Besuchen. |
| Läufe, Gemeinsamkeiten | "Alle sind Einzelsterne ... Ein Begleitstern als Ursache scheidet damit aus" | Gilt für enge Begleiter. Kandidat 13 hat einen weiten Begleiter in 10,6 Bogensekunden. |
| Läufe und Einzelansicht | Kandidat 13 erholt sich "über rund 600 Tage" und "rund 450 Tage"; Rotationsperiode 31,3 Tage | Rund 480 Tage. Die Periode ist die Verdunkelung selbst (Abschnitt 3.6). |
| Läufe | Kandidat 12 "kommt nicht zurück" | Tiefpunkt am 6. Dezember 2019 mit −4,5 Prozent, letzter Besuch −2,5 Prozent: am Ende der Daten noch nicht vorbei, aber auf dem Rückweg. |
| Läufe, Häufigkeit | 0,038 Prozent; Obergrenze 0,010 Prozent | 0,061 Prozent und 0,018 Prozent (Abschnitte 3.1, 3.2). |
| Läufe, Teil 5 | Anstieg der Läufe am Ende und Unterschuss heller Läufe "nicht erklärt" | Beide erklärt (Abschnitt 3.10). |
| Einzelansicht | Zwei Nachfokussierungen | Vier, dazu ein Wechsel des Abtastmusters (Abschnitt 3.9). |
| Einzelansicht | Die Nachbar-Kontrolle "schlägt nicht an" | In der Summe schon: 1,9-facher Zufall in den beiden Zeiträumen. |
| Einzelansicht | Die beiden Zeiträume enthalten "9 Prozent aller Messungen"; von 124 Ereignissen wären dort "etwa 12" zu erwarten | 7,4 Prozent der Besuche; erwartet 9. |
| Einzelansicht | Bestätigte Läufe "nicht gehäuft: 59 von 636, erwartet 55" | Erwartet 47; die Häufung ist grenzwertig (Wahrscheinlichkeit 0,05). Das größere Bild steht in Abschnitt 3.10. |
| Einzelansicht | Kandidaten 9 und 10 "sehr wahrscheinlich Instrument" | Verdacht, nicht belegt (Abschnitt 3.9). |

Beim Gegenlesen des Entwurfs gegen die Quellen sind außerdem mehrere eigene
Ungenauigkeiten aufgefallen und behoben worden, bevor sie irgendwo standen,
zum Beispiel eine falsch zugeordnete Warnung (sie stammt von Chornay u. a.,
nicht von Gavras u. a.), eine zu grobe Wiedergabe von Wright & Sigurdsson
2016 und eine falsche Signifikanz für das Infrarot-Signal von Kandidat 13.

## 6. Quellen

Das Literaturverzeichnis hat 69 Einträge. Jeden habe ich einzeln geprüft
(Titel, Autoren, Jahr, Fundstelle, und ob die Arbeit das sagt, wofür sie
zitiert wird). Was woran geprüft wurde, steht je Eintrag in
`paper/quellenpruefung.md`: Bei 23 Einträgen sind Band, Seite und Jahr am
Eintrag des Verlags abgeglichen, bei 32 an den Literaturverzeichnissen anderer
Arbeiten (welche Verzeichnisse das je Eintrag sind, steht in
`paper/quellen/bib_belege.csv`), 11 sind Vorabdrucke und 3 Internetseiten. Der
Grund für diese Sorgfalt: arXiv sperrt für ein Jahr, wenn eine Einreichung
nachweislich ungeprüfte KI-Ausgabe enthält, etwa erfundene Quellen.

Nicht möglich war der Abgleich der Kandidaten mit bekannten Veränderlichen
aus der Literatur: Die Dienste SIMBAD und VizieR in Straßburg waren bei
beiden Versuchen heute (15:29 und 20:45 MEZ) nicht erreichbar ("Page
unavailable"). Das steht als Lücke im Paper.

## 7. Was Chris entscheiden oder prüfen muss

1. **Angaben zum Autor.** Im Entwurf steht "Christian O. Menz, Independent
   researcher, Germany", die Adresse christian@christianmenz.com und die
   ORCID-Nummer. Ort oder Arbeitgeber stehen nicht darin.
2. **Wortlaut zur KI-Beteiligung.** In der Danksagung steht, dass Programme,
   Literaturübersicht, Auswertung und erster Entwurf mit Claude (Anthropic,
   Modell Claude Fable 5.2) unter Leitung des Autors entstanden sind und dass
   der Autor die Frage gestellt, die Entscheidungen der Pläne getroffen, die
   Kandidaten angesehen hat und für den Inhalt verantwortlich ist. Die
   Zeitschrift verlangt seit Juni 2026, eine solche Nutzung bei der
   Einreichung offenzulegen, mit Werkzeug und Rolle. Der Satz muss stimmen
   und von Chris kommen.
3. **Das Zitat** und sein Wortlaut (Abschnitt 2).
4. **Lesart (a)** von "bekannte Veränderliche" (Abschnitt 3.4). Das Paper
   sagt "I implemented reading (a)".
5. **Die schwächere Formulierung zu den Kandidaten 9 und 10** (Abschnitt 3.9).
6. **Wo die Daten liegen.** Das Paper verweist auf das GitHub-Archiv. Es ist
   privat und müsste zur Einreichung öffentlich werden, oder die Daten
   bekommen einen anderen festen Ort.
7. **Nachbeobachtung und Literaturabgleich.** Beides fehlt und ist im Paper
   als Lücke benannt. Den Abgleich mit SIMBAD kann man nachholen, sobald der
   Dienst wieder läuft.

Dazu sollte Chris das Paper selbst ganz lesen. Es ist sein Paper, und er muss
jeden Satz vertreten können.

## 8. Ablage

- `paper/`: Entwurf, Programme, Abbildungen, Tabellen, Quellenprüfung.
- `code/`: 30 neue Programme, alle mit Beschreibung im Kopf; die
  nachträglichen sind dort als solche gekennzeichnet. Die festgeschriebenen
  Programme sind unverändert (Datei für Datei verglichen).
- `ergebnisse/`: Protokolle und Tabellen aller neuen Rechnungen.
- `daten/`: zwei neue Kataloge für alle 40.805 Sterne (`aktivitaet_dr4.csv`,
  `doppelsterne_dr4.csv`) und die TESS-Dateien (`tess/`).
- `daten/messreihen/`: Alle Messreihen liegen jetzt auch im Projektordner,
  als `stapel_alle.tar` (die 2.041 Stapel, wie sie vom Gaia-Archiv kamen) und
  als `alle_messreihen.pkl` (dieselben Daten in einer Tabelle, gebaut von
  `code/messreihen_speicher.py`). Spätere Arbeit muss sie damit nicht neu von
  Chris' Rechner holen. Ins GitHub-Archiv kommen sie wie bisher nicht.
- Nicht ins GitHub-Archiv kommen außerdem die TESS-Dateien (`daten/tess/`,
  jederzeit neu vom Archiv MAST ladbar), die drei Dateien der
  Zeitschriftenvorlage (siehe Abschnitt 1) und `paper/quellen/bib_index.json`
  (die vollständigen Literaturverzeichnisse anderer Arbeiten, aus denen
  `bib_belege.csv` gezogen ist).

## Offen

- Chris' Durchsicht des Entwurfs und die sieben Punkte oben.
- Abgleich mit SIMBAD und dem Veränderlichen-Verzeichnis VSX.
- Vor einer Einreichung: Eine Durchsicht durch einen Fachleser, sprachlich
  und inhaltlich, wäre viel wert; die Frage der Fürsprache bei arXiv steht im
  Verbreitungsplan.
- Nicht untersucht: die Gaia-Einzelspektren und Einzelpositionen der
  Kandidaten, unabhängige Helligkeitsmessungen von 2014 und 2015 für die
  Kandidaten 9 und 10, die Abhängigkeit der Läufe vom Besuchsabstand.

## Nachtrag vom 22.12.2026, 23:10 Uhr MEZ

Drei Angaben dieses Eintrags sind seit der Prüfung eines fremden Gutachtens
berichtigt:

1. "Weniger als 0,018 Prozent" und "einer von 5.500" waren nach innen
   gerundet. Nach außen gerundet: weniger als 0,019 Prozent, einer von 5.400.
2. "Das schließt einen undurchsichtigen Körper aus" (Kandidat 13) ist zu
   stark. 78 % des Gewichts der Anpassung liegen auf einem einzigen
   NEOWISE-Besuch, ohne ihn bleiben 2,1 bis 3,3 Standardfehler. Ein
   undurchsichtiger Körper ist unwahrscheinlich, nicht ausgeschlossen. Die
   Infrarot-Senkung selbst hält stand (1,9 ± 0,4 %).
3. "Alle 13 in der aktiveren Hälfte, Zufall wäre 1 zu 8.000" gilt gegen
   beliebige Sterne. Verglichen mit Sternen gleicher Streuung sind die
   Kandidaten nicht aktiver (mittlerer Rang 0,725 gegen 0,74 bis 0,75).

Maßgeblich ist der Eintrag
`2026-12-22_fremdes_gutachten_und_vierte_nachpruefung.md`.
