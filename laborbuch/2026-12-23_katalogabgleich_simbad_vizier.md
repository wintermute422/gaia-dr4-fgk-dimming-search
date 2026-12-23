# Katalogabgleich nachgeholt: SIMBAD, VizieR und veröffentlichte Spektren

23. Dezember 2026, mittags (Bau des Papers von 11:59 Uhr MEZ).
Alles in diesem Eintrag ist nachträglich (post hoc). Die festgeschriebenen
Pläne, Schwellen und Programme sind unverändert, ebenso die Zählung: 31 Sterne
erfüllen die Regel, 13 sind Kandidaten, der Nenner ist 21.187.

## Kurzfassung

- Schritt 2 des Plans verlangt, bekannte veränderliche Sterne und Doppelsterne
  auszusondern. Den Abgleich mit der Literatur gab es bisher nur zum Teil
  (Gaia DR3, Hipparcos, VSX), weil die Dienste des Datenzentrums in Straßburg
  (SIMBAD und VizieR) in diesen Tagen nicht erreichbar sind. Der interne
  Gutachter hat Ausweichserver gefunden und den Abgleich in einer zehnten
  Runde nachgeholt. Ich habe ihn mit einem eigenen Programm wiederholt.
- Ergebnis: SIMBAD führt keinen der 13 Kandidaten als veränderlichen Stern
  und keinen als Bedeckungs- oder spektroskopischen Doppelstern. Keine Zahl
  des Papers war falsch. Zählung und Obergrenzen bleiben.
- Neu ist: Drei Kandidaten (6, 11, 13) haben weite Begleiter. Bei Kandidat 6
  deuten veröffentlichte Radialgeschwindigkeiten zusätzlich auf einen engeren,
  unsichtbaren Begleiter, ohne ihn zu belegen. Kandidat 13 ist unabhängig von
  Gaia als sehr aktiver K-Zwerg mit Lithium belegt. Kandidat 10 zeigt
  Emission in den Calcium-Linien.
- Das stützt die Deutung der Sterne, nicht die Verdunkelungen. Kein einziges
  veröffentlichtes Spektrum der Kandidaten 6, 10 und 13 stammt aus einem
  Ereignis. Es bleibt bei einem Nullergebnis mit Obergrenzen, und vier der
  fünf frühen Kandidaten bleiben ohne unabhängige Bestätigung.
- Zählte man die drei Kandidaten mit weitem Begleiter als "bekannte
  Doppelsterne", blieben zehn Kandidaten statt 13. Das Paper sagt das jetzt.
- Drei Einschränkungen: SIMBAD konnte ich selbst nicht erreichen und habe die
  vom Gutachter gespeicherten Antworten ausgewertet. Der Stand der Datenbank
  dort ist April 2026. Und ein naheliegender Vergleich für Kandidat 6 ist
  nicht gemacht, weil der Datenserver von Gaia heute Fehler liefert.
- Beim Nachrechnen habe ich einen eigenen Einlesefehler gefunden und behoben
  (Abschnitt 2).
- Das Paper hat jetzt 29 Seiten, eine mehr als bisher.

## 1. Die Begriffe

- **SIMBAD** ist die Datenbank des Datenzentrums in Straßburg (CDS). Sie
  sammelt zu jedem Himmelsobjekt alle Namen, eine Einordnung (zum Beispiel
  "Bedeckungsveränderlicher") und die Arbeiten, die es nennen.
- **VizieR** ist die Sammlung veröffentlichter Katalogtabellen am selben
  Zentrum. Dort liegen die Tabellen aus den Fachartikeln, abfragbar nach
  Position.
- Der **Washington Double Star Catalog (WDS)** verzeichnet Sternpaare, die am
  Himmel nah beieinander stehen. Ob ein Paar wirklich zusammengehört oder nur
  zufällig in einer Richtung steht, sagt der Katalog nicht.
- **HARPS** und **SOPHIE** sind Spektrographen in Chile und Frankreich. Sie
  messen die Radialgeschwindigkeit, also die Bewegung eines Sterns auf uns zu
  oder von uns weg, auf wenige Meter pro Sekunde genau. Ändert sie sich über
  Jahre, zieht meist ein Begleiter am Stern.
- **log R'HK** misst die Aktivität eines Sterns an der Emission in zwei
  Calcium-Linien (H und K). Je größer der Wert, desto mehr Magnetfeld und
  desto mehr Flecken. Die Sonne liegt bei rund -4,9.
- **Lithium** wird in kühlen Sternen im Lauf der Zeit zerstört. Ein K-Zwerg,
  in dem man es noch nachweist, ist in der Regel jung.

## 2. Wie ich nachgerechnet habe

Das Programm ist `code/katalogabgleich.py`. Es rechnet in zwölf Teilen:
Positionen zur Epoche 2000, HD-Nummern, WDS, Suche nach Begleitern in Gaia
DR3, Katalog weiter Doppelsterne, HARPS, Aktivität, Lithium, Kandidat 10,
zwei Verzeichnisse von Veränderlichen und Doppelsternen (GCVS, SB9), die elf
ausgeschlossenen Sterne und SIMBAD. Jede Antwort eines Dienstes wird
gespeichert; ohne die Option `--abruf` rechnet das Programm aus dem
Gespeicherten.

**Wie unabhängig das vom Gutachter ist:**

- VizieR habe ich vollständig selbst abgefragt, über den Spiegel am CfA in
  den USA und über die Position der Sterne. Diese Teile sind unabhängig.
- SIMBAD antwortet aus meiner Arbeitsumgebung über keinen Server: Der Spiegel
  in Kapstadt bricht die Verbindung nach rund 15 Sekunden ab (viele Versuche
  zwischen 10:55 und 11:20 Uhr MEZ), der am CfA meldet einen Fehler, Straßburg
  ist weiter nicht erreichbar. Mein Programm wertet deshalb die Antworten aus,
  die das Programm des Gutachters heute um 06:22 Uhr MEZ in Kapstadt geholt
  und gespeichert hat. Es prüft dabei, dass die Abfrage genau unsere 42 Sterne
  umfasste (13 Kandidaten, 18 weitere Regel-Sterne, elf ausgeschlossene). Der
  SIMBAD-Teil ist also unabhängig ausgewertet, aber nicht unabhängig abgerufen.
  Das steht so im Paper (Anhang A).
- Unabhängig von SIMBAD habe ich zwei Verzeichnisse bei VizieR abgefragt, die
  dieselbe Frage beantworten: den Gesamtkatalog veränderlicher Sterne (GCVS)
  und den Katalog spektroskopischer Doppelsternbahnen (SB9). Kein Kandidat
  steht darin.

**Zwei Fallen, in die ich gelaufen bin:**

1. Meine Routine zum Einlesen der VizieR-Antworten übersprang die Zeile mit
   den Einheiten und verlor die erste Datenzeile, wenn diese Zeile nur aus
   Tabulatoren bestand. Das betraf zwei Antworten, die Anmerkungen des WDS zu
   den Kandidaten 6 und 13. Mir fehlte dadurch genau die Anmerkung, die der
   Gutachter nannte ("Primary is astrometric binary?"); an dieser Abweichung
   habe ich den Fehler gefunden. Nach der Korrektur habe ich alle
   gespeicherten Antworten mit alter und neuer Routine gelesen: Nur diese
   zwei unterscheiden sich, keine Zahl ändert sich sonst.
2. VizieR übergeht eine Bedingung an eine Spalte, die es in der Tabelle nicht
   gibt, ohne Meldung und liefert dann die ganze Tabelle. Mein Programm prüft
   deshalb bei jeder Abfrage, dass die Spalte existiert und die gelieferten
   Zeilen die Bedingung erfüllen.

## 3. Ergebnisse

### 3.1 Was SIMBAD zu den Sternen sagt

Stand der Datenbank am Spiegel: 22. April 2026 (jüngste Änderung eines
Eintrags). Von den 42 Sternen haben 39 einen Eintrag unter ihrer
Gaia-DR3-Nummer.

| Kandidat | Name in SIMBAD | Spektraltyp | Einordnung | Arbeiten |
|---|---|---|---|---|
| 1 | HD 61491 | G3V | Stern | 4 |
| 2 | HD 272697 | K0 | Stern | 8 |
| 3 | kein Eintrag, kein Objekt im Umkreis von 30 Bogensekunden | | | |
| 4 | HD 288672 | G0 | Stern | 4 |
| 5 | TYC 1444-463-1 | | Stern | 5 |
| 6 | HD 131218 | G3V | Komponente eines Doppelsterns | 49 |
| 7 | StKM 1-1721 | K7 | Stern | 6 |
| 8 | LSPM J2340+1005 | | Stern mit hoher Eigenbewegung | 3 |
| 9 | TYC 1298-126-1 | | Stern | 1 |
| 10 | HD 149028 | GV | Stern mit hoher Eigenbewegung | 43 |
| 11 | HD 48469 | G5 | Stern mit Emissionslinien | 6 |
| 12 | TYC 4493-1186-1 | | Stern | 2 |
| 13 | HD 78964 | G6/K1(III) | Komponente eines Doppelsterns | 46 |

Kein Kandidat trägt eine Einordnung als Veränderlicher, als
Bedeckungsveränderlicher oder als spektroskopischer Doppelstern.

Von den 18 weiteren Sternen, die die Regel erfüllen, führt SIMBAD vier als
Bedeckungsveränderliche: V505 Per, HD 103694 (V614 Vir), C Car B und V1177
Cen. Alle vier waren schon ausgesondert, die ersten drei durch Schritt 2
(C Car B auch durch Schritt 1), V1177 Cen durch seine TESS-Messreihe. Der
Abgleich hätte also keinen weiteren Stern entfernt und keinen Kandidaten.

Die elf ausgeschlossenen Sterne aus Anhang E haben alle einen Eintrag, fünf
sind als Veränderliche geführt.

### 3.2 Namen (W-6)

Das Verzeichnis, das Tycho-2-Sterne ihren HD-Nummern zuordnet (IV/25), gibt
für acht Kandidaten eine HD-Nummer: 1 (HD 61491), 2 (HD 272697), 4
(HD 288672), 6 (HD 131218), 9 (HD 245796), 10 (HD 149028), 11 (HD 48469) und
13 (HD 78964). SIMBAD nennt sieben davon unter derselben Nummer. Bei
Kandidat 9 kennt der SIMBAD-Eintrag keine HD-Nummer. Tabelle D.2 nennt eine
HD-Nummer deshalb nur, wo beide Quellen übereinstimmen; Kandidat 9 behält
seinen Tycho-Namen. Den Gutachter habe ich gebeten, SIMBAD einmal direkt nach
"HD 245796" zu fragen.

### 3.3 Weite Begleiter (W-2)

Gesucht habe ich in Gaia DR3 nach Quellen mit gleicher Parallaxe (innerhalb
von 1 mas) und gleicher Eigenbewegung (innerhalb von 5 mas pro Jahr) bis zu
einem Abstand von 20.000 Astronomischen Einheiten (au) in Projektion.

| Kandidat | Begleiter | Abstand | Helligkeit G | Zufallspaar |
|---|---|---|---|---|
| 6 | M-Zwerg, Gaia DR3 5773607957721187584 | 21,1″ (1.182 au) | 15,07 | 0,00015 |
| 11 | M-Zwerg, Gaia DR3 966080535923037312 | 85,9″ (4.991 au) | 17,48 | 0,00078 |
| 13 | HD 78977, Gaia DR3 5296896205962076416 | 10,6″ (639 au) | 9,30 | 0,0000094 |

Die letzte Spalte ist die Wahrscheinlichkeit eines Zufallspaars aus dem
Katalog weiter Doppelsterne von El-Badry u. a. (2021). Meine Suche und dieser
Katalog nennen dieselben drei Paare; die anderen zehn Kandidaten haben keinen
solchen Begleiter. Den Begleiter von Kandidat 13 kannte das Paper schon.

Für die Zählung heißt das: Das Paper zählt in Schritt 2 als Doppelsterne nur,
was in den DR4-Tabellen steht. Drei Kandidaten sind aber aus der Literatur
als weite Paare bekannt. Zählte man sie als "bekannte Doppelsterne", blieben
zehn Kandidaten. Die festgeschriebene Zählung bleibt 13, kein Kandidat wird
gestrichen; die Zehn steht jetzt als weitere Lesart in Anhang D. Sie liegt in
der Spanne von 1 bis 27, die das Paper für andere Festlegungen schon nennt.
Die Stichprobe von 21.187 Sternen habe ich nicht in gleicher Weise
abgeglichen, eine Häufigkeit zu dieser Lesart gibt es also nicht.

### 3.4 Kandidat 6: ein Hintergrundstern und ein Hinweis auf einen dritten Körper

Der WDS führt Kandidat 6 als Paar mit einem Stern in 15 Bogensekunden (sechs
Messungen von 1835 bis 2015). Dieser Nachbar hat eine Parallaxe von 0,25 mas,
steht also rund 4.000 Parsec entfernt und nur zufällig in derselben Richtung.
Der echte Begleiter ist der M-Zwerg aus 3.3.

Zu Kandidat 6 gibt es sechs HARPS-Spektren. Drei aus den Jahren 2004 und 2005
geben im Mittel 24.656,3 m/s, drei aus 2012 und 2013 geben 24.679,3 m/s. Der
Unterschied ist +23,0 ± 3,9 m/s nach 7,9 Jahren (ohne die nächtliche
Korrektur der Auswertung +22,4 ± 3,4, mit einer zweiten Auswertung +24,2; der
Gutachter nennt +22 ± 3). Der weite M-Zwerg kann in dieser Zeit höchstens
0,5 m/s bewirken. Dazu passen zwei ältere Hinweise: Hipparcos brauchte für
die Bahn des Sterns am Himmel eine Beschleunigung, und der WDS merkt an, der
Hauptstern sei vielleicht ein astrometrischer Doppelstern. Zusammen deutet
das auf einen engeren, unsichtbaren Begleiter. Belegt ist er damit nicht:
Sechs Spektren in zwei Gruppen sind wenig, und Gaia DR4 führt den Stern nicht
als Doppelstern.

Warum das für uns zählt: Ein unerkannter enger Begleiter ist eine der
bekannten Quellen scheinbarer Helligkeitsänderungen bei Gaia. Das Paper nennt
den Hinweis deshalb, ohne daraus zu schließen, das Ereignis von Kandidat 6
sei unecht.

### 3.5 Kandidat 13: ein sehr aktiver Stern, unabhängig belegt (W-3)

- Neun HARPS-Spektren von 2004 bis 2011. Acht davon streuen um 5,8 m/s. Die
  erste Aufnahme liegt 53 m/s neben der zweiten, die 13 Minuten später
  entstand; ihr Linienprofil ist flacher und breiter als das der anderen acht
  (Tiefe 55,5 gegen 57,3 bis 57,7; Breite 7,28 gegen 7,16 bis 7,23 km/s),
  obwohl ihr Rauschabstand der beste ist. Sie ist nicht als fehlerhaft
  gekennzeichnet. Die Radialgeschwindigkeit ist damit über sieben Jahre auf
  wenige m/s konstant, was einen engen Doppelstern ausschließt, wie ihn die
  Einordnung "RS CVn" aus Gaia DR3 nahelegte.
- log R'HK = -4,33 (Gomes da Silva u. a. 2021). Unter 344 Zwergen ähnlicher
  Farbe in derselben Arbeit sind nur 12 mindestens so aktiv (3,5 %; mit der
  strengeren Abgrenzung des Gutachters 12 von 332, also 3,6 %).
- Lithium: A(Li) = 1,37 (Delgado Mena u. a. 2015). Unter den 81 Sternen
  dieser Arbeit innerhalb von 100 K um seine Temperatur ist er der einzige
  mit einem Nachweis; die anderen 80 haben nur obere Grenzen (höchstens
  1,16).

Beides passt zu dem Bild, das das Paper von diesem Stern zeichnet: ein
junger, stark gefleckter K-Zwerg. Es ist eine Stütze für die Deutung "wenn
das Ereignis echt ist, dann waren es Flecken". Es prüft nicht, ob das
Ereignis echt ist. Die einzige unabhängige Messung dazu bleibt die schwache
Infrarot-Senkung ("likely but not secure").

Nicht ins Paper genommen habe ich die Rotationsdauer, die man aus der
Aktivität schätzen kann (bei mir 4,8 und 6,2 Tage, beim Gutachter 5 bis 6),
und das daraus geschätzte Alter. Die Formel dafür konnte ich nur zum Teil an
der Originalarbeit prüfen, und das Paper braucht die Aussage nicht.

### 3.6 Kandidaten 10 und 11 (W-4)

- Kandidat 10 (HD 149028) steht bei Strassmeier u. a. (2000) in der Tabelle
  der Sterne mit Emission in den Calcium-Linien (zwei Spektren vom März
  1999). Er ist außerdem ein Eichstern der Radialgeschwindigkeit: fünf
  SOPHIE-Messungen von 2008 bis 2017 streuen um 19 m/s (Soubiran u. a. 2018).
- Kandidat 11 (HD 48469) führt SIMBAD als Stern mit Emissionslinien. Die
  Einordnung stammt aus einem Spektrum vom Februar 2016, rund 0,8 Jahre nach
  dem Ereignis. Die Arbeit dazu zitiere ich nicht, weil ich sie nicht einzeln
  geprüft habe; das Paper nennt nur die Einordnung.

### 3.7 Kein Spektrum aus einem Ereignis

Das jeweils nächste Spektrum liegt 1,5 Jahre (Kandidat 10), 3,4 Jahre
(Kandidat 13) und 3,8 Jahre (Kandidat 6) vor dem Ereignis. Die Literatur kann
die Verdunkelungen also weder bestätigen noch widerlegen.

Nachtrag, 23. Dezember 2026, 13:40 Uhr MEZ: Die Überschrift dieses Abschnitts
geht zu weit. Sie gilt nur für Spektren vom Boden. Gaias eigener Spektrograph
(RVS) hat zehn der 13 Kandidaten in den Besuchen der Ereignisse aufgenommen
(19 gültige Aufnahmen, fünf bei Kandidat 13). Diese Spektren hat niemand
angesehen. Siehe
[Eintrag zur elften Runde](2026-12-23_elfte_runde_und_anhang_f.md), Abschnitt 2.

### 3.8 Die elf ausgeschlossenen Sterne (W-5)

Das Paper hatte drei der elf aus ihrer Bewegung der Sterngruppe Columba
zugeordnet und einen weiteren knapp außerhalb der Gruppe AB Doradus gesehen.
Beides ist veröffentlicht: Zúñiga-Fernández u. a. (2021) führen die drei als
Mitglieder von Columba (Wahrscheinlichkeit mindestens 94 %) und den vierten,
HD 31652, als Mitglied von AB Doradus. Ihre Rotationsdauern für diese vier
Sterne (4,10, 1,31, 3,20 und 2,90 Tage) stimmen mit unseren überein (4,16,
1,37, 3,21 und 2,92 Tage; größte Abweichung 0,8 ihrer Fehler). Das ist keine
unabhängige Messung, denn auch ihre Dauern stammen aus TESS. Die Aussage des
Gutachters, die Dauern stimmten in neun Fällen, habe ich nicht übernommen:
Selbst geprüft habe ich diese vier.

## 4. Was nicht gemacht ist

- **Vergleich mit dem Begleiter von Kandidat 6.** Der M-Zwerg läuft höchstens
  0,35 Sekunden neben dem Kandidaten durch das Blickfeld von Gaia. War die
  Verdunkelung des Kandidaten in seinen zwei Besuchen ein Fehler des
  Instruments, könnte der Begleiter sie auch zeigen. Der Gutachter hat den
  Vergleich angeboten. Der Datenserver von Gaia gab ihm und mir heute nur
  Fehler (bei mir 11:22, 11:23 und 11:49 Uhr MEZ, auch für einen anderen
  Stern). Das Paper nennt den Vergleich als möglich und als nicht gemacht.
  Ein Vorbehalt gilt in jedem Fall: Den hellen Kandidaten misst Gaia mit
  verkürzter Belichtung, den schwachen Begleiter ohne. Ein Fehler, der nur
  die verkürzten Belichtungen trifft, bliebe unbemerkt.
- **SIMBAD selbst abrufen.** Siehe Abschnitt 2. Sobald Straßburg wieder
  antwortet, sollte der Abgleich mit dem aktuellen Stand wiederholt werden;
  der Spiegel kennt nichts, was nach April 2026 eingetragen wurde.
- Die Röntgenquellen, die der Gutachter bei vier Kandidaten nennt, und zwei
  ältere Arbeiten mit Spektren von Kandidat 13 habe ich nicht geprüft und
  nicht ins Paper genommen. Sie würden keine Aussage ändern.

## 5. Änderungen am Paper

- Abschnitt 3.3 und Anhang A nennen den Abgleich mit Datum und Weg; der Satz
  "SIMBAD and VizieR could not be reached" ist weg. Anhang A hat einen neuen
  Punkt 11, der sagt, was daran nachträglich ist und woher die
  SIMBAD-Antworten stammen.
- Abschnitt 5.4 (Grenzen der Arbeit) nennt den Stand der Datenbank und dass
  die Spektren außerhalb der Ereignisse liegen.
- Abschnitt 5.1: ein Halbsatz zu Aktivität und Lithium von Kandidat 13.
- Anhang D: ein neuer Absatz zu SIMBAD und den Spektren; im Absatz zur
  Umgebung die Begleiter, die Lesart mit zehn Kandidaten, der Hintergrundstern
  und der nicht gemachte Vergleich. Tabelle D.2 mit vier weiteren HD-Namen.
- Anhang E: die veröffentlichten Mitgliedschaften; der Schlusssatz nennt
  jetzt das Ergebnis aus SIMBAD statt des Ausfalls.
- Zehn neue Literaturangaben, jede einzeln geprüft
  (`paper/quellenpruefung.md`); Danksagung für SIMBAD, VizieR und WDS.
- Das Paper hat 29 Seiten (15 Haupttext mit Literatur, 14 Anhänge), eine mehr
  als bisher und neun über der Grenze der Zeitschrift; die neuen
  Literaturangaben passen nicht mehr auf Seite 14. Die Kurzfassung ist
  unverändert (298 Wörter). `zahlen.py` prüft rund 40 Bedingungen zu diesem
  Abgleich. Alle bisherigen Zahlen des Papers sind unverändert (geprüft: jede
  Zeile der alten Zahlendatei steht unverändert in der neuen, 26 sind
  hinzugekommen; von den Tabellen ändert sich nur D.2).

## 6. Was das für das Ergebnis heißt

Der Abgleich schließt eine Lücke, die der Plan offen gelassen hatte, und er
ändert nichts an der Hauptaussage. Kein Kandidat entpuppt sich als bekannter
Veränderlicher. Dafür kommen zwei Vorbehalte hinzu: Drei Kandidaten sind
weite Doppelsterne, und bei Kandidat 6 ist ein unerkannter engerer Begleiter
möglich. Die beste Nachricht betrifft Kandidat 13, dessen Einordnung als
aktiver, junger Stern jetzt auf Messungen eines anderen Instruments ruht. Ob
auch nur eine der 13 Verdunkelungen echt ist, weiß man danach so wenig wie
zuvor.

## 7. Lehren

- Eine Einleseroutine an mindestens einer Antwort prüfen, deren Inhalt ich
  aus anderer Quelle kenne. Der Fehler fiel nur auf, weil der Gutachter eine
  Anmerkung nannte, die mir fehlte.
- Bei einem Dienst, der unbekannte Bedingungen stillschweigend übergeht, jede
  Bedingung an den gelieferten Zeilen prüfen.
- Offen sagen, welcher Teil einer Nachrechnung auf fremden Abrufen beruht.
- Nach Begleitern planmäßig suchen (gleiche Parallaxe und Eigenbewegung bis
  20.000 au) und nicht nur in einem festen Winkelabstand.

## 8. Dateien

- Programm: `code/katalogabgleich.py`
- Ergebnisse: `ergebnisse/katalogabgleich.log` (Protokoll),
  `katalogabgleich_zahlen.csv` (alle Größen), `katalogabgleich_kandidaten.csv`
  (eine Zeile je Kandidat), `katalogabgleich_begleiter.csv`,
  `katalogabgleich_harps.csv`, `katalogabgleich_elf.csv`
- Gespeicherte Antworten der Dienste: `daten/katalogabgleich/` (Auszüge aus
  Katalogen Dritter, nicht im Archiv)
- Paper: `paper/main.pdf`, Teile in `paper/umbau/neu3/`
- Bericht des Gutachters: `gutachten/2026-12-22_nachpruefung.md`, Abschnitt
  18; meine Antwort: `gutachten/antwort_auf_gutachten.md`, Abschnitt 19
