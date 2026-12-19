# 19. Dezember 2026: Einzelansicht der 13 Kandidaten (Schritt 5)

Chris hat ASAS-SN freigegeben und um die Einzelansicht der 13 verbleibenden
Verdunkelungskandidaten gebeten. Dieser Eintrag hält fest, was ich dafür
geholt und gezeichnet habe, was ich auf den Blättern sehe, und eine
Auffälligkeit, die erst dabei sichtbar wurde. Die Einzelansicht ist laut
Analyseplan eine gemeinsame Aufgabe: Meine Einschätzungen unten sind ein
Vorschlag, Chris' Blick auf die Blätter steht noch aus.

An den festgeschriebenen Regeln und an der Kandidatenliste ändert dieser
Eintrag nichts. Kein Stern wird gestrichen.

## Was neu vorliegt

- **Ein Blatt je Stern**: `ergebnisse/einzelansicht/kandidat_NN_<Nummer>.png`,
  alle zusammen in `ergebnisse/einzelansicht/alle_13_kandidaten.pdf`.
  Oben die ganze Gaia-Messreihe in drei Farben, in der Mitte der Ausschnitt
  um das Ereignis, unten ASAS-SN. Gestrichelte Linien markieren Eingriffe am
  Satelliten (siehe unten). Programm: `code/einzelansicht.py`.
- **ASAS-SN** (Aufnahmen vom Boden, V-Band, etwa 2013 bis 2018): Für 8 der
  13 Sterne gibt es Messreihen (`daten/asassn/`), für 5 keine (vier ohne
  Eintrag, einer mit leerem Eintrag). Das Ergebnis ist ernüchternd: Die Sterne
  sind für ASAS-SN zu hell. Heller als etwa V = 10 bis 11 laufen die Aufnahmen
  in die Sättigung, die Monatsmittel springen um 3 bis 10 Prozent. Damit lässt
  sich eine Verdunkelung von 3 Prozent weder bestätigen noch widerlegen. Die
  eine Ausnahme ist Kandidat 3 (der schwächste, Streuung 1,4 Prozent): Dort
  liegt ASAS-SN im Ereignis 0,8 ± 0,3 Prozent tiefer als sonst. Das passt in
  der Richtung, ist aber schwächer als bei Gaia (2,6 Prozent).
- **TESS** für Kandidat 9 nachgeholt: 8 Sektoren von 2019 bis 2026,
  Schwankung im Monat 0,1 bis 0,4 Prozent, keine Bedeckungen. Für Kandidat 10
  bietet das Archiv keine fertige Lichtkurve an.
- **SIMBAD** war auch heute nicht erreichbar. Der Abgleich bleibt offen.

## Auffälligkeit: tiefe Besuche häufen sich vor den Enteisungen (nachträglich)

**Diese Prüfung ist nachträglich und nicht Teil der festgeschriebenen Pläne.**
Sie ist im Paper so auszuweisen. Programm: `code/zeit_pruefung.py`, Ausgabe
in `ergebnisse/zeit_pruefung.log`.

Anlass: Drei der 13 Kandidaten (9, 10 und 13) sind gleich bei ihren ersten
Besuchen dunkel, also im August bis Oktober 2014. Zwei weitere (2 und 11)
haben ihr Ereignis im Frühjahr 2015. Fünf von 13 in zwei Zeiträumen, die
zusammen nur 9 Prozent aller Messungen enthalten, wären bei Zufall etwa 1.

Hintergrund für Nicht-Astronomen: Auf Gaias Spiegeln hat sich in den ersten
Jahren Wassereis abgesetzt, das Licht schluckt. Deshalb wurden die Spiegel
mehrmals aufgeheizt ("Enteisung"), danach wurde neu scharfgestellt. Laut
Gaia-Dokumentation (DR2, Abschnitt 1.3.3) waren die Enteisungen am 23.9.2014
(Tag 1726), 3.6.2015 (Tag 1979) und 22.8.2016 (Tag 2425), die
Nachfokussierungen am 24.10.2014 (Tag 1757) und 3.8.2015 (Tag 2040). Die
Eichung der Helligkeiten gleicht den Lichtverlust im Mittel aus. Ob sie das
für jeden Stern gleich gut tut, ist eine andere Frage.

Gezählt habe ich über alle ruhigen Sterne (36.135 Sterne, 1,83 Millionen
Besuche), wie oft ein einzelner Besuch mehr als 2 Prozent unter oder über dem
Normalwert des Sterns liegt:

| Zeitraum | Besuche | mehr als 2 % dunkler, je 10.000 | mehr als 2 % heller, je 10.000 |
|---|---|---|---|
| Tag 1660 bis 1740 (vor der 1. Enteisung) | 46.467 | 71 bis 102 | 25 bis 32 |
| Tag 1740 bis 1880 | rund 128.000 | 38 bis 63 | 17 bis 32 |
| Tag 1880 bis 2000 (vor der 2. Enteisung) | 89.401 | 64 bis 85 | 15 bis 26 |
| Tag 2000 bis 3700 | rund 1,56 Mio. | 34 bis 44 | 20 bis 31 |
| beide Zeiträume vor den Enteisungen zusammen | 135.868 | 78,4 | 24,4 |
| übrige Zeit | 1.692.774 | 38,8 | 23,1 |

Vor den ersten beiden Enteisungen sind tiefe Besuche also doppelt so häufig
wie sonst, und die Rate fällt jeweils innerhalb von Tagen nach der Enteisung
auf den Normalwert. Helle Ausreißer sind nicht häufiger. Der Effekt ist bei
hellen Sternen am stärksten (G 5 bis 9: 104 gegen 35 je 10.000; G 11 bis 12:
59 gegen 34). Vor der dritten Enteisung (Tag 2425) ist nichts zu sehen; da
war laut Dokumentation auch kaum noch Eis.

Sterne können nicht wissen, wann Gaia geheizt wird. Ein Teil der tiefen
Besuche in diesen Zeiträumen kommt also vom Instrument, nicht vom Stern. Wie
genau, weiß ich nicht: Die Nachbar-Kontrolle (Zusatz A) schlägt nicht an,
weil nicht alle Sterne eines Durchgangs betroffen sind, sondern einzelne
(rund 0,4 Prozent der Besuche zusätzlich). Das ist meine Beschreibung, keine
Erklärung; in den DR4-Begleitarbeiten habe ich dazu noch nichts gefunden,
die Arbeit zur DR4-Photometrie (Evans u. a.) erscheint erst 2027.

**Was das für die bisherigen Zahlen heißt:**

- **Hauptsuche**: Von den 124 Verdunkelungen in G beginnen 25 in den beiden
  Zeiträumen; bei gleichmäßiger Verteilung wären es etwa 12. Rund ein Dutzend
  ist also vermutlich instrumentell, welche, lässt sich nicht sagen. Von den
  31 Sternen, die die Regel erfüllen, beginnen 8 dort, von den 13 Kandidaten 5.
- **Sammeltest (Befund)**: bleibt. Die in drei Farben bestätigten dunklen
  Läufe sind nicht gehäuft: 59 von 636 beginnen in den beiden Zeiträumen,
  erwartet wären 55. Bei allen dunklen Läufen (auch unbestätigten) liegt die
  Rate dort dagegen bei 48 bis 54 je 100.000 Messungen gegen 29 bis 36
  sonst. Die Bestätigung in drei Farben, die der Plan für die Hauptzahl
  verlangt, hält den Effekt offenbar heraus.
- Das erklärt nicht den Anstieg der Läufe in den letzten 200 Tagen; der ist
  bei Einzelbesuchen schwach (44 gegen 38 je 10.000).

## Die 13 Sterne einzeln

Tage zählen ab 1.1.2010. "Blau/Rot" ist die Tiefe in BP und RP. Meine
Einordnung steht in der letzten Spalte: **A** = Verlauf über viele Besuche,
außerhalb der auffälligen Zeiträume oder weit über sie hinaus, für mich ein
echtes Verhalten des Sterns; **B** = echt wirkend, aber Beginn oder
Schwerpunkt in einem auffälligen Zeitraum; **C** = Verdacht auf
Instrumenteffekt.

| Nr. | Stern (Gaia DR4) | G | Was die Messreihe zeigt | Blau/Rot | Sonstiges | Einordnung |
|---|---|---|---|---|---|---|
| 1 | 5615710563195818880 | 9,2 | sinkt ab Tag 2740 über rund 150 Tage auf −2,5 %, bei Tag 2950 wieder bei −0,5 % | 2,7/2,0 | Drehung 7,9 d, Zyklus 677 d; TESS 0,8 % | A |
| 2 | 4810233977042500864 | 10,8 | breite Senke Tag 1760 bis 2350, bis −2,5 %, danach jahrelang flach; auch Trend-Kandidat | 2,7/1,9 | keine Gaia-Klasse; TESS 0,3 % | B (dauert weit über die 2. Enteisung hinaus, glatt) |
| 3 | 5162104361086822912 | 11,2 | zwei Phasen, Tag 2193 bis 2392 und Tag 2720 bis 2725, bis −2,6 % | nicht prüfbar | ASAS-SN im Ereignis −0,8 ± 0,3 %; TESS 0,2 % | A |
| 4 | 3123914505352843648 | 10,3 | ab Tag 2078 bei −2 %, tiefster Punkt −2,7 % (Tag 2130), Erholung über 400 Tage | 2,6/2,0 | TESS sehr ruhig (0,1 %); nicht als fleckig gelistet | A |
| 5 | 4000122399630461696 | 9,9 | kurze Senke Tag 3405 bis 3455, −2,8 %, davor und danach normal | 3,3/2,2 | als fleckig gelistet; TESS 0,3 % | A |
| 6 | 5773607957721186560 | 8,6 | wiederkehrend: −1 % (Tag 1800), −3,1 % (Tag 2533, Abstieg ab 2374), −1 % (Tag 2900) | 3,6/2,6 | Drehung 14,1 d; TESS 0,3 % | A |
| 7 | 4238621005872738944 | 10,8 | Senke Tag 3010 bis 3062, −3,2 %; später noch einmal −1,5 % | 3,4/2,2 | schneller Dreher (3,8 d), also jung und aktiv | A |
| 8 | 2760001067366695808 | 10,1 | langsamer Abstieg ab Tag 2900 auf −3,2 % (Tag 3485), 17 Tage später schon wieder −0,6 % | 3,0/2,0 | Drehung 15,1 d; TESS 0,2 % | A (schnelle Erholung auffällig) |
| 9 | 3395780162751888640 | 9,4 | nur die ersten zwei Besuche tief (Tag 1715: −2,8 %, Tag 1749: −3,3 %), ab Tag 1907 normal, danach 5 Jahre flach | 3,5/2,9 | TESS 0,1 bis 0,4 % | C |
| 10 | 4460288666059348224 | 8,4 | wie 9: Tag 1716 bis 1751 bei −3,4 bis −3,8 %, ab Tag 1821 normal | 3,2/3,3 (grau) | kein TESS, kein ASAS-SN | C |
| 11 | 966080462906745856 | 8,9 | −1,4 % zu Beginn, −2,5 % (Tag 1887), −4,3 % (Tag 1910), −3,6 % (Tag 1939), −0,9 % (Tag 2069) | 4,2/3,1 | Zyklus 767 d; TESS 0,2 % | B |
| 12 | 563311284727700480 | 9,5 | sinkt ab Tag 3380 stetig auf −4,5 % (Tag 3627), letzter Besuch −2,5 %; Ende der Daten | 4,6/3,1 | aktivster Stern der Liste (TESS 1,4 %) | A |
| 13 | 5296896240321814144 | 9,6 | beginnt bei −7,0 % (Tag 1693), dann −4,9 % (1772), −4,1 % (1858), −2,6 % (1888), −1,3 % (2090), normal ab Tag 2150 | 6,4/4,4 | Drehung 31,3 d; TESS 0,1 bis 0,4 % | B (Beginn nicht beobachtet) |

**Zu 9 und 10.** Beide sind hell, beide sind genau bei den Besuchen vor der
ersten Nachfokussierung (Tag 1757) um gut 3 Prozent dunkel und danach für
immer unauffällig, Kandidat 10 in allen Farben gleich stark. Einen Stern,
der zufällig bis zum Tag der Nachfokussierung dunkel ist, halte ich für
unwahrscheinlich, zwei erst recht. Dagegen spricht nur, dass die
Nachbar-Kontrolle bei beiden "allein" meldet (5 und 4 gleichzeitig gemessene
Nachbarn ohne Einbruch). Meine Einschätzung: sehr wahrscheinlich Instrument.
Sie bleiben in der Liste, mit diesem Vermerk.

**Zu 13.** Der tiefste Kandidat. Der Verlauf ist eine stetige Erholung über
rund 450 Tage und geht glatt über beide Enteisungen und Nachfokussierungen
hinweg. Das spricht für den Stern und gegen das Instrument. Unklar bleibt,
wie viel der 7 Prozent bei den allerersten Besuchen (Tag 1693 bis 1695, vor
der ersten Enteisung) echt ist. Blau ist deutlich tiefer als Rot
(Verhältnis 1,46). Für einen langsam drehenden, in TESS ruhigen Stern sind
4 bis 5 Prozent über Monate viel. Für mich der interessanteste der Liste.

**Zu 12.** Die Verdunkelung läuft am Ende der DR4-Daten (Dezember 2019)
noch. Was danach kam, weiß niemand aus Gaia. TESS zeigt den Stern 2019 bis
2024 mit 1 bis 2,5 Prozent Schwankung im Monat, also dauerhaft aktiv.

**Gesamtbild.** Elf der 13 zeigen ein Verhalten über viele Besuche, das ich
für echt halte: Abstieg und Erholung über Wochen bis Monate, im Blauen
tiefer als im Roten, bei Sternen, die Gaia überwiegend als fleckig führt.
Das bleibt das Bild "Fleckenaktivität", bewiesen ist es weiter für keinen
einzelnen Stern. Zwei (9 und 10) halte ich für einen Instrumenteffekt. Ein
Stern wie Tabbys Stern (kurze, tiefe, unregelmäßige Einbrüche) ist nicht
dabei.

## Offen

- Chris' eigene Durchsicht der 13 Blätter; danach gemeinsame Einordnung.
- Ob und wie die Zeiträume vor den Enteisungen im Paper behandelt werden.
  Die festgeschriebene Regel schließt sie nicht aus, also bleibt die
  Kandidatenliste, wie sie ist; möglich ist eine zusätzliche, als
  nachträglich gekennzeichnete Angabe "ohne diese Zeiträume".
- SIMBAD-Abgleich; NEOWISE und Gaia-Einzelspektren (Prüfpaket D) für die 13.
  Der NEOWISE-Abruf lief heute nicht durch.
- Unabhängige Daten für 9, 10 und 13 aus 2014/15: ASAS-SN reicht nicht.
  Zu prüfen wären KELT, SuperWASP-Archiv und die ASAS-SN-Rohaufnahmen.
- Trefferquoten und Obergrenzen auf der ganzen Stichprobe; Anstieg der Läufe
  am Ende der Messzeit.
