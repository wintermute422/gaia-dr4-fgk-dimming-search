# Zwölfte Runde: Gaias Spektren aus den Ereignissen

23. Dezember 2026, 17:30 Uhr MEZ. Neuer Bau des Papers von 17:12 Uhr MEZ
(`paper/main.pdf` im A&A-Format und `paper/main_arxiv.pdf` als Fassung für
arXiv, je 34 Seiten). Keine Zählung und keine Grenze des Papers hat sich
geändert. Regeln, Schwellen und Programme der festgeschriebenen Auswertung sind
unverändert. Alles, was dieser Eintrag an Rechnungen nennt, ist nachträglich
(post hoc) und im Paper so ausgewiesen (Abschnitt 4.3 und Anhang A, letzter
Punkt).

## Kurzfassung

- Der Datenserver des Gaia-Archivs antwortete wieder. Der Gutachter hat die
  Spektren geholt, die Gaias eigener Spektrograph während der Verdunkelungen
  aufnahm, und sie nach einem vorab abgelegten Plan ausgewertet. Ich habe alles
  mit eigenen Programmen nachgerechnet und bestätigt.
- Befund: In den 11 brauchbaren Spektren aus den Ereignissen von acht
  Kandidaten sind die Kerne dreier Kalzium-Linien aufgefüllt, im Mittel um
  6,8 ± 0,5 % des Flusses im Linienkern. Keine von 200.000 zufälligen Auswahlen
  anderer Spektren derselben Sterne erreicht das.
- Aufgefüllte Kalzium-Kerne heißen: erhöhte Emission der Chromosphäre, also
  erhöhte magnetische Aktivität. Das stützt die Deutung, dass diese Sterne
  durch Flecken dunkler wurden. Ein Körper oder eine Staubwolke vor dem Stern
  würde das Spektrum nicht so verändern.
- Vier Gegenproben sprechen dagegen, dass das Messgerät den Effekt erzeugt.
- Die Grenzen sind deutlich. Der Befund gilt für die Gruppe. Einzeln ist er nur
  bei zwei Kandidaten (8 und 13) belastbar, bei Kandidat 3 kann er vom
  Instrument stammen, und fünf Kandidaten haben kein brauchbares Spektrum.
  Gedeckt ist "gestützt", nicht "erklärt" oder "bewiesen".
- Ich habe in meiner eigenen Gegenprobe eine Verzerrung gefunden und behoben
  (Abschnitt 5). Für die Gruppe ändert sie nichts, für die Aussage je Kandidat
  schon.
- Hochgeladen oder eingereicht ist nichts.

## 1. Worum es geht

Gaia misst nicht nur Helligkeiten. Das Radial Velocity Spectrometer (RVS)
nimmt von hellen Sternen bei jedem Durchgang ein Spektrum zwischen 846 und
870 nm auf. In diesem Bereich liegen drei starke Absorptionslinien des einfach
ionisierten Kalziums (das Ca-II-Triplett bei 850,0, 854,4 und 866,5 nm). DR4
veröffentlicht diese Spektren erstmals je Durchgang.

Die Linien sind ein bekanntes Maß für magnetische Aktivität. Über der
sichtbaren Oberfläche eines Sterns liegt die Chromosphäre. Ist der Stern
magnetisch aktiv, leuchtet sie in den Mitten dieser Linien, und die Linienkerne
werden weniger tief ("aufgefüllt"). Dieselbe Aktivität erzeugt dunkle Flecken.
Bei jungen, aktiven Sternen gehört beides zusammen: Mehr Flecken machen den
Stern dunkler, und zugleich steigt die Emission der Chromosphäre.

Das ergibt eine Probe. Wird ein Stern dunkler, weil Flecken ihn bedecken,
sollten seine Kalzium-Kerne während der Verdunkelung aufgefüllt sein. Schiebt
sich ein Körper oder eine Staubwolke davor, kommt weniger Licht an, aber das
auf das Kontinuum normierte Spektrum bleibt gleich. In der elften Runde war
klar geworden, dass es solche Spektren aus den Ereignissen gibt. Angesehen
hatte sie niemand.

## 2. Was der Gutachter fand

Bericht: `gutachten/2026-12-22_nachpruefung.md`, Abschnitt 21 (Stand 23.12.,
16:47 Uhr MEZ). Der Gutachter kannte die Ereignisse, ihre Tiefen und die Zahl
der RVS-Aufnahmen darin. Seinen Plan hat er in Schritten abgelegt
(`gutachten/nachpruefung/z4_plan_grvs.md`), jeden Schritt, bevor er die
betreffenden Werte zwischen Ereignissen und übrigen Durchgängen verglichen
hatte: zuerst die Probe mit dem Fluss G_RVS, dann, in Kenntnis ihres Ausgangs,
die Vorlage, die Messgröße K, die Fehlerschätzung, die Zufallsauswahlen und
die Entscheidungsregel.

Die Messgröße: K ist das Verhältnis von Spektrum zu Vorlage in den
Linienkernen (innerhalb 0,05 nm um die drei Linienmitten), abzüglich desselben
Verhältnisses in 0,25 bis 1,0 nm Abstand. K ist damit ein Anteil am Fluss der
Vorlage im Kern. Die Vorlage ist der Median der Spektren desselben Sterns
außerhalb des Ereignisses. Gezählt werden nur Spektren mit gültigem G_RVS.
Die anderen tragen alle den Vermerk "deblended or reblended transit", das
heißt, das Licht eines zweiten Sterns musste herausgerechnet werden.

Die Gegenproben (übrige Linien, Form, Nachbarsterne) und die Probe auf einen
Gang mit der Zeit hat der Gutachter festgelegt, nachdem das Ergebnis für K
bekannt war. Die Auswahl der Nachbarsterne stand, bevor deren Spektren geholt
waren.

## 3. Eigene Nachrechnung

Drei Programme, geschrieben ohne den Programmtext des Gutachters:
`code/rvs_spektren_ereignisse.py` (Kandidaten), `code/rvs_spektren_nachbarn.py`
(Nachbarsterne) und `code/rvs_spektren_zeitgang.py` (Gang mit der Zeit). Die
Ereignisse stammen aus `ergebnisse/kandidaten_verdunkelungen.csv`, nicht aus
dem Nachbau des Gutachters.

Während der Ereignisse nahm das RVS 19 Spektren von zehn Kandidaten auf. 11
davon haben ein gültiges G_RVS; sie gehören zu acht Kandidaten (1, 2, 3, 5, 7,
8, 12, 13). Die anderen acht sind als vermischt gekennzeichnet.

| Größe | Wert |
|---|---|
| Auffüllung K, gewichtetes Mittel der acht Kandidaten | 6,8 ± 0,5 % des Kernflusses |
| dasselbe in Einheiten des Kontinuums | 3,6 ± 0,3 % |
| überschüssige Äquivalentbreite | 12,2 ± 1,5 pm |
| Zufallsauswahlen, die das Mittel erreichen | 0 von 200.000 (größte 3,9 %) |
| ohne Kandidat 13 | 5,7 ± 0,6 % |
| mit gewöhnlicher statt robuster Streuung | 6,3 ± 0,7 % |
| je Linie (850,0, 854,4, 866,5 nm) | 5,4 ± 0,8 %, 8,6 ± 1,0 %, 7,2 ± 0,8 % |

Je Kandidat (Überschuss mit robustem Fehler, in Klammern der Abstand von null
in gewöhnlichen Standardfehlern):

| Kandidat | Überschuss K | Abstand |
|---|---|---|
| 1 | 2,9 ± 1,3 % | 2,0 |
| 2 | 8,1 ± 3,0 % | 2,6 |
| 3 | 6,4 ± 4,0 % | 1,8 |
| 5 | 8,3 ± 2,8 % | 2,9 |
| 7 | 5,3 ± 2,7 % | 2,0 |
| 8 | 7,8 ± 2,0 % | 3,8 |
| 12 | 6,3 ± 0,9 % | 3,6 |
| 13 | 8,3 ± 0,7 % | 5,6 |

Alle acht sind positiv. Die Werte von K stimmen je Kandidat auf vier Stellen
mit denen des Gutachters überein; `paper/zahlen.py` prüft das bei jedem Bau.

Dieselben Sterne zeigen dasselbe Verhalten außerhalb der Ereignisse. Über ihre
286 anderen Durchgänge mit gültigen Werten steigt K, wenn der Stern in G
dunkler ist. Die Steigung ist bei 12 von 13 Sternen negativ und in vier
Varianten einer gemeinsamen Anpassung ebenfalls (−1,4 bis −2,3, je nach
Gewichtung). Fest ist also nur das Vorzeichen. Der Überschuss in den
Ereignissen ist das 1,0- bis 1,7-Fache dessen, was diese Beziehung für ihre
Tiefe gibt, bei einer Unsicherheit von etwa 0,3. Die Ereignisse liegen damit
auf der Fortsetzung der Beziehung oder leicht darüber. Ein bedeckender Körper
läge bei K = 0.

Das RVS liefert je Durchgang auch einen Fluss, G_RVS, gemessen mit einem
anderen Instrument und getrennt kalibriert. In den zehn Ereignis-Besuchen mit
gültigen Werten ist er um 0,70 ± 0,11 der Tiefe in G niedriger (ohne Kandidat
13: 0,79 ± 0,13). Ein Fehler allein in der G-Photometrie gäbe null. Flecken
(200 bis 1000 K kühler) geben 0,76 bis 0,85, Staub mit interstellarer Rötung
0,76, ein undurchsichtiger Körper 1. Dieses Verhältnis trennt Flecken also
nicht von Staub; der undurchsichtige Körper liegt 2,6 Standardfehler daneben.

## 4. Vier Gegenproben gegen einen Messeffekt

Alle vier wurden festgelegt, nachdem das Ergebnis bekannt war.

1. **Übrige Linien.** Fremdlicht oder ein nicht ganz abgezogener Hintergrund
   macht alle Linien flacher, nicht nur die Kalzium-Kerne, und wiegt schwerer,
   wenn ein Stern dunkler ist. Die Tiefe der übrigen Linien unterscheidet sich
   zwischen Ereignis-Spektren und den anderen um +0,030 ± 0,013. Fremdlicht der
   nötigen Größe gäbe −0,09, eine verbreiterte Abbildung −0,26. Ohne
   Kandidat 5, dessen Spektren am genauesten sind: +0,026 ± 0,015 gegen −0,08.
2. **Radialgeschwindigkeit.** Die Geschwindigkeiten der Ereignis-Durchgänge
   weichen um höchstens 1,2 km/s vom Median ihres Sterns ab (Mittel −0,03). Eine
   Verschiebung in der Wellenlänge täuscht die Auffüllung also nicht vor.
3. **Form.** Im gemittelten Differenzspektrum ist der Überschuss auf die
   Linienmitten beschränkt: Spitze 4,5 % des Kontinuums, weniger als 0,1 nm
   breit. Fremdlicht der nötigen Größe gäbe einen Überschuss von etwa 0,25 nm
   Breite, so breit wie die Linien selbst.
4. **Nachbarsterne in denselben Durchgängen.** Der Gutachter hat zu jedem
   Ereignis-Durchgang bis zu drei helle Sterne (G < 11) gewählt, die Gaia
   binnen drei Minuten und 0,7 Grad vom Kandidaten aufnahm. 26 Spektren von 24
   Sternen ließen sich auswerten. Ihr K liegt im Mittel +0,24 ± 0,20 seiner
   Streuung über dem Median des Sterns, höchstens +2,1. Das erfüllt die Regel,
   die der Gutachter für "unauffällig" gesetzt hatte. Ihr gewichtetes Mittel,
   +0,9 % des Kernflusses, ist etwa ein Achtel des Überschusses der Kandidaten,
   und 5 % der zufälligen Auswahlen erreichen es. Eine kleine gemeinsame
   Verschiebung in einem Durchgang ist damit nicht ausgeschlossen. Zieht man
   jedem Kandidaten das Mittel seiner Nachbarn ab, bleibt 6,0 ± 0,7 %, positiv
   bei allen acht.

Dazu die Probe auf einen Gang mit der Missionszeit, weil zwei Ereignisse (bei
den Kandidaten 2 und 13) in die frühe Zeit fallen: Außerhalb der Ereignisse
sind die Kerne vor Mitte 2015 eher weniger gefüllt (−0,8 ± 0,4 %), in den
Monaten der drei frühen Ereignis-Spektren liegen die anderen Sterne bei
−0,9 ± 0,4 % (41 Durchgänge), und der gemeinsame Gang mit der Zeit ist
−0,01 ± 0,07 % je Jahr.

Meine Zahlen zu den Nachbarn und zum Gang mit der Zeit stimmen mit denen des
Gutachters überein. Bei den Nachbarn habe ich seine Auswahlliste gegen die
Werte je Durchgang geprüft (alle 27 gewählten Aufnahmen gültig, höchstens
0,56 Grad und 36 s vom Kandidaten). Eine Aufnahme gehört zu einem Stern mit
nur fünf Vergleichsspektren, weniger als jeder Kandidat hat, und bleibt
draußen. Mit ihr wäre das Mittel +0,09 ± 0,19 und der kleinste Wert −3,9.

## 5. Ein eigener Fehler, gefunden und behoben

Meine erste Fassung der Gegenprobe 1 verglich jedes Spektrum mit der Vorlage
aus allen Vergleichsspektren des Sterns. Damit lagen die Nachbarsterne in den
Ereignis-Durchgängen bei −0,69 ± 0,20 ihrer Streuung, obwohl bei ihnen nichts
geschah. Die Ursache: Ein Vergleichsspektrum steckt in seiner eigenen Vorlage
und teilt deren Rauschen. Es passt deshalb etwas besser zu ihr als ein
Ereignis-Spektrum, das nie in der Vorlage steckt. Bekommt jedes
Vergleichsspektrum eine Vorlage, die es selbst auslässt, verschwindet der
Versatz (+0,05).

Das Paper führt die Gegenprobe jetzt in vier Fassungen: (a) alle Wellenlängen
außerhalb der Kalzium-Linien, übliche Vorlage; (b) dasselbe mit Vorlage ohne
das Spektrum selbst; (c) nur Wellenlängen, an denen die Vorlage mindestens 4 %
unter dem Kontinuum liegt, das ist das Maß des Gutachters; (d) wie c mit
Vorlage ohne das Spektrum selbst. Für die Gruppe geben sie −0,003 ± 0,010,
+0,030 ± 0,013, +0,043 ± 0,020 und +0,029 ± 0,023. Jede liegt mindestens fünf
Standardfehler von ihrer Vorhersage für Fremdlicht entfernt. Der Text nennt
Fassung b. Mit dem Maß des Gutachters erhalte ich seine Zahlen (+0,043 ± 0,020
gegen −0,094).

Für die Gruppe ändert die Verzerrung nichts. Für die Aussage je Kandidat schon:
Meine erste Lesart (Fremdlicht einzeln ausgeschlossen bei 2, 5, 8 und 13) ruhte
auf Fassung a und ist ersetzt.

## 6. Was der Befund nicht zeigt

Abstand der gemessenen Tiefe der übrigen Linien von der Vorhersage für
Fremdlicht, in Standardfehlern (Tabelle D.5 des Papers):

| Kandidat | a | b | c | d | ausgeschlossen (über 2) in |
|---|---|---|---|---|---|
| 1 | +1,8 | +2,1 | +0,9 | +1,0 | einer Fassung |
| 2 | +3,6 | +5,0 | +2,1 | +1,5 | drei |
| 3 | −1,1 | −0,4 | +0,2 | +0,1 | keiner |
| 5 | +7,3 | +6,1 | +3,0 | +1,7 | drei |
| 7 | +1,6 | +2,5 | +1,2 | +1,2 | einer |
| 8 | +2,7 | +3,5 | +2,6 | +2,7 | allen vier |
| 12 | +0,5 | +1,2 | +2,9 | +2,2 | zwei |
| 13 | +3,2 | +3,5 | +4,7 | +3,3 | allen vier |

- **Der Befund gilt für die Gruppe.** Einzeln erreicht der Überschuss drei
  Standardfehler nur bei den Kandidaten 8, 12 und 13. Fremdlicht ist einzeln in
  jeder Fassung nur bei 8 und 13 ausgeschlossen. Beides zusammen gilt also nur
  für die Kandidaten 8 und 13.
- **Kandidat 3 kann instrumentell sein.** In seinem einzigen brauchbaren
  Ereignis-Spektrum sind die übrigen Linien in allen vier Fassungen flacher (3
  bis 15 % bei Fehlern von 6 bis 16 %). Fremdlicht, das seinen Überschuss von
  6,4 ± 4,0 % erzeugte, gäbe 7 %. Er bleibt nach der vorab festgelegten Regel
  gezählt. Ohne ihn ist das Mittel unverändert 6,8 ± 0,5 %.
- **Fünf Kandidaten haben kein brauchbares Spektrum.** Bei 9, 10 und 11 gibt es
  keine Aufnahme aus dem Ereignis, bei 4 und 6 nur vermischte. Auch der tiefste
  Besuch von Kandidat 13 (7 %) hat nur vier vermischte Aufnahmen; sein
  brauchbares Spektrum stammt aus einem späteren Besuch desselben Ereignisses.
- **Vermischte Aufnahmen taugen nicht.** Der Begleiter von Kandidat 13, der
  nicht dunkler wurde, zeigt in seinen drei vermischten Aufnahmen scheinbar
  +4,3 ± 1,3 %. Von den acht vermischten Ereignis-Spektren der Kandidaten haben
  sechs flachere übrige Linien (Kandidaten 3, 7 und 13, um 5 bis 32 %). Die der
  Kandidaten 4 und 6 haben das nicht (+3 % und −1 %), bei K = +5,6 % und
  +7,2 %; die Regel schließt sie trotzdem aus. Ein früherer Satz von mir, in
  jedem dieser Spektren seien die übrigen Linien flacher, war für 4 und 6 falsch
  und ist berichtigt.
- **Ein bedeckender Körper ist nicht ausgeschlossen.** Die Spektren zeigen
  erhöhte Emission, sie messen nicht die Fleckenbedeckung, und sie schließen
  nicht aus, dass noch etwas anderes beiträgt.
- **Alles ist nachträglich.** Die Messgröße K und die Regel für gültige
  Spektren standen fest, bevor K zwischen Ereignissen und übrigen Durchgängen
  verglichen wurde, aber erst nach dem Ausgang der Probe mit G_RVS. Die
  Gegenproben kamen nach dem Ergebnis.
- **Kein fremdes Instrument.** Das RVS sitzt auf demselben Satelliten und
  beobachtet in denselben Durchgängen. Die Nachbarsterne sprechen gegen einen
  gemeinsamen Fehler, schließen einen kleinen aber nicht aus.

## 7. Abruf der Spektren

Die Spektren hat der Gutachter aus dem Gaia-Archiv geholt (DataLink, ohne
Anmeldung). Ich habe den Abruf für die Kandidaten wiederholt
(`code/rvs_abruf_holen.sh`, `code/rvs_abruf_vergleich.py`). Der Datenserver
beantwortete nur die Hälfte der Anfragen: 14 von 28 Dateien, darin 225 der 442
Spektren. Selbst geholt sind die Spektren der Kandidaten 1, 2, 3, 5, 8, 9 und
12, nicht die der Kandidaten 4, 6, 7, 10, 11 und 13. Jede selbst geholte Datei
ist inhaltsgleich mit der Kopie des Gutachters. Die Spektren der Nachbarsterne
stammen allein aus seinem Abruf. So steht es im Paper (Anhang A und D).

## 8. Restpunkte Z-1 bis Z-7 zum Bau von 13:33 Uhr

Alle sieben sind eingearbeitet. Anhang F beschreibt den Nachbau des Gutachters
enger (Z-1), nennt "about thirty" von Hand getippte Messwerte (Z-2) und "13 of
the 17 tables" aus dem Programm (Z-3). Die Quellenangabe Strassmeier et al.
(2000) hat jetzt fünf Autoren und einen DOI, beides am Katalogdienst geprüft;
der Titel ist weiter nicht am Original geprüft (Z-4). Überholte Sätze sind
berichtigt (Z-5). `main.tex` enthält keine Kommentarzeilen mehr (Z-6), und
beide PDF-Fassungen tragen Titel und Autor in den Metadaten (Z-7).

## 9. Was sich im Paper geändert hat

- Kurzfassung: ein Satz zu den Spektren ("jointly show", "five lack usable
  spectra"); 298 Wörter.
- Neuer Abschnitt 4.3 "Spectra taken during the events" mit Abbildung 2.
- Abschnitt 4.2 (Kandidat 13) und 4.4 (Instrumentengeschichte): je ein Satz.
- Diskussion 5.1, eine Grenze, zwei Punkte des Schlusses und der Schlusssatz.
- Anhang A: neuer letzter Punkt (was vorab festlag und was nicht, wer was
  abgerufen hat). Anhang D: Tabellen D.4 und D.5 und ein Absatz zur Methode.
  Anhang E: eine Gegenprobe mit ganzen Besuchen (0,15 und 0,04). Anhang F: die
  Restpunkte.

Durchgehend steht "supports" oder "consistent with", nicht "explains".

## 10. Dateien

- Programme: `code/rvs_spektren_ereignisse.py`, `code/rvs_spektren_nachbarn.py`,
  `code/rvs_spektren_zeitgang.py`, `code/rvs_abruf_holen.sh`,
  `code/rvs_abruf_vergleich.py`.
- Ergebnisse: `ergebnisse/rvs_spektren_*.csv` und `.log`,
  `ergebnisse/rvs_abruf_vergleich.csv` und `.log`.
- Spektren und Werte je Durchgang: `daten/messreihen/rvs_epochen/`. Sie werden
  wie die Messreihen behandelt und gehen nicht ins Archiv.
- Paper: `paper/main.pdf`, `paper/main_arxiv.pdf`, `paper/tab/spectra.tex`,
  `paper/tab/spectracontrols.tex`, `paper/abb/fig_spectra.pdf`.
- `paper/zahlen.py`: 542 Prüfbedingungen, 2.463 Makros. Kurzfassung fürs
  arXiv-Formular: 1.863 von 1.920 Zeichen.
- Antwort an den Gutachter: `gutachten/antwort_auf_gutachten.md`, Abschnitt 21.

## 11. Offen

- Der Gutachter liest den Bau von 17:12 Uhr gegen (dreizehnte Runde).
- Nachbar-Kontrolle für die fünf "nicht prüfbaren" Kandidaten: Plan liegt
  (`ergebnisse/nachbarn_nicht_pruefbare_plan.md`), die Messreihen fehlen, weil
  der Datenserver nicht alle Anfragen beantwortet.
- Zwei beschreibende Zusätze des Gutachters habe ich nicht nachgerechnet und
  deshalb nicht ins Paper genommen (Steigung von K gegen G_RVS bei den
  Nachbarn, Aufteilung nach CCD-Zeile).
- Bei Chris: das Paper und die 13 Blätter lesen, danach der eigene Satz in
  Anhang F; die Zeitschrift; der Wortlaut der KI-Erklärung; die übrigen offenen
  Fragen.

## Nachtrag vom 23. Dezember 2026, 18:17 Uhr MEZ: dreizehnte Runde

Der Gutachter hat den Bau von 17:12 Uhr gegengelesen
(`gutachten/2026-12-22_nachpruefung.md`, Abschnitt 22). Keine Zahl ist falsch.
Er hat die Werte je Kandidat, die gemeinsamen Werte und alle 32 Abstände der
Tabelle D.5 mit einem neuen eigenen Programm stellengleich erhalten und trägt
die Lesart, dass der Befund einzeln nur bei den Kandidaten 8 und 13 beide Proben
erfüllt. Er nennt acht Restpunkte (AA-1 bis AA-8). Ich habe alle geprüft und
eingearbeitet. Neuer Bau: 18:12 Uhr MEZ (`paper/main.pdf` 34 Seiten,
`paper/main_arxiv.pdf` 35 Seiten). Zählung und Grenzen des Papers sind
unverändert. Alles ist nachträglich (post hoc).

Dieser Nachtrag berichtigt vier Aussagen des Eintrags oben:

1. **"Belastbar" war zu stark** (Kurzfassung und Abschnitt 6). Richtig ist: Bei
   den Kandidaten 8 und 13 treffen beide Proben zu (Überschuss ab drei
   Standardfehlern, Fremdlicht in jeder Fassung ausgeschlossen). Zieht man aber
   das Mittel ihrer Nachbarsterne aus denselben Durchgängen ab, bleiben nur
   2,8 und 2,2 Standardfehler. Bei Kandidat 13 stammt dieser Fehler fast ganz
   von seinen nur zwei Nachbarn (+2,4 ± 2,5 %). Das Paper sagt nicht mehr
   "secure". Tragfähig ist der Befund als Gruppe.
2. **Staub im Band des Spektrographen** (Abschnitt 3). Der Wert 0,76 galt für
   das RP-Band bei 767 nm. Der Spektrograph misst bei 846 bis 870 nm; dort gibt
   dieselbe Tabelle von Wang & Chen (2019) etwa 0,62 (z-Band von Pan-STARRS bei
   867 nm). Ich habe die Tabelle selbst nachgeschlagen. Der Schluss bleibt: Der
   Messwert 0,70 ± 0,11 liegt zwischen Staub (0,62) und Flecken (0,76 bis 0,85)
   und trennt beide nicht.
3. **Auch das Maß des Gutachters ist verschoben** (Abschnitt 5). Gepaart über
   193 Vergleichsspektren hebt die eigene Vorlage f in Fassung a um
   0,0332 ± 0,0007 und senkt es in Fassung c um 0,0142 ± 0,0017. Fassung c ist
   also zugunsten des Ergebnisses verschoben, weniger als halb so stark wie a
   dagegen. Ohne Verschiebung sind b und d (+0,030 ± 0,013 und +0,029 ± 0,023).
   Lässt man nur b und d gelten, bleibt die Lesart je Kandidat dieselbe: nur 8
   und 13. Ich habe das nachgerechnet und erhalte die Zahlen des Gutachters.
4. **Steigung außerhalb der Ereignisse** (Abschnitt 3). Mit der Helligkeit je
   Besuch statt je Durchgang (297 Durchgänge) reicht die Steigung von −1,5 bis
   −2,4, das Verhältnis von 0,98 bis 1,59. Über alle acht Fassungen nennt das
   Paper jetzt −1,4 bis −2,5 und "etwa 1,0 bis 1,7". Das Vorzeichen bleibt in
   allen negativ.

Weitere Änderungen am Paper:

- Abschnitt 5.4 widersprach dem neuen Abschnitt 4.3 (dort stand noch, die
  Nachbarsterne seien nicht verglichen worden). Der Satz ist ersetzt.
- Anhang A nennt jetzt, dass der Gutachter zwei Größen der Probe mit den
  Nachbarn erst festlegte, als 16 der 26 Werte bekannt waren, und dass die
  Mindestzahl an Vergleichsspektren nicht in seinem Plan stand.
- Anhang D nennt, welche Dateien der acht ausgewerteten Kandidaten nur aus dem
  Abruf des Gutachters stammen: die Spektren der Kandidaten 7 und 13 und die
  Werte je Durchgang der Kandidaten 5 und 8. Mein Abruf steht bei 17 von 28
  Dateien (250 von 442 Spektren), alle inhaltsgleich. Hinzugekommen sind die
  Spektren von Kandidat 4 und die Werte je Durchgang der Kandidaten 3 und 13.
- Diskussion: "no second cause is required" statt "nothing is left over for a
  second cause". Schluss: Zusatz, dass ein weiterer Beitrag nicht ausgeschlossen
  ist.
- Anhang F: dreizehn Runden (seit der Ergänzung unten vierzehn).

Antwort an den Gutachter: `gutachten/antwort_auf_gutachten.md`, Abschnitt 22.
`paper/zahlen.py`: 555 Prüfbedingungen, 2.476 Makros.

### Ergänzung um 18:39 Uhr MEZ: vierzehnte Runde

Der Gutachter hat die geänderten Stellen des Baus von 18:12 Uhr gegengelesen
(Abschnitt 23 der Nachprüfung, 18:34 Uhr MEZ). Keine Zahl ist falsch, alle acht
Punkte sind richtig eingearbeitet, es gibt keinen inhaltlichen Restpunkt mehr.
Er hat die acht Fassungen der Steigung mit eigenem Programm nachgerechnet und
meine 17 Abrufdateien mit seinen Kopien verglichen (250 Spektren und 9
Wertetabellen, alle gleich). Zwei Wortlautstellen habe ich danach geändert,
sonst nichts:

- Anhang F zählt jetzt vierzehn Runden ("In fourteen further rounds"), weil
  diese Gegenlesung als eigene Runde zählt. Den Bau danach bestätigt der
  Gutachter nur noch durch einen Vergleich der Quelltexte; das zählt nicht als
  Runde.
- Abschnitt 4.3, Klammer zu Kandidat 13: "the error is almost entirely that of
  its two neighbours" (Fehler nach Abzug 0,0265, der seiner zwei Nachbarn
  0,0255, sein eigener 0,0074).

Neuer Bau: 18:36 Uhr MEZ, `paper/main.pdf` 34 Seiten, `paper/main_arxiv.pdf` 35
Seiten. Er unterscheidet sich vom Bau von 18:12 Uhr im Quelltext und im Text
der PDFs nur an diesen zwei Stellen; `paper/numbers.tex` ist unverändert.
