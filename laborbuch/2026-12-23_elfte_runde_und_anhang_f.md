# Elfte Runde: Gaias Spektren aus den Ereignissen, weite Begleiter, Anhang F

23. Dezember 2026, 13:40 Uhr MEZ. Neuer Bau des Papers von 13:33 Uhr MEZ
(`paper/main.pdf`, 31 Seiten) und daraus erstmals die Fassung für arXiv
(`paper/main_arxiv.pdf`, 31 Seiten). Keine Zählung und keine Grenze des Papers
hat sich geändert. Regeln, Schwellen und Programme der festgeschriebenen
Auswertung sind unverändert. Alles, was dieser Eintrag an Rechnungen nennt, ist
nachträglich (post hoc) und im Paper so ausgewiesen (Anhang A, Punkt 11).

## Kurzfassung

- Der Gutachter hat den Bau von 11:59 Uhr gegengelesen. Alle 26 neuen Zahlen
  stimmen. Er nennt sechs Restpunkte zum Bau (X-1 bis X-6) und zehn Punkte zum
  Entwurf des neuen Anhangs F (Y-1 bis Y-10). Ich habe jeden Punkt geprüft, vier
  davon mit eigenen Programmen nachgerechnet, und eingearbeitet, was trägt.
- Die wichtigste Berichtigung: Der Satz "kein Spektrum stammt aus einem
  Ereignis" war zu weit. Er gilt nur für Spektren vom Boden. Gaias eigener
  Spektrograph hat zehn der 13 Kandidaten in den dunklen Besuchen aufgenommen:
  19 gültige Aufnahmen, fünf davon bei Kandidat 13. Angesehen hat diese
  Spektren niemand. Der Datenserver des Gaia-Archivs lieferte sie am 23.12.
  nicht aus.
- Weite Begleiter sind häufig. 12,7 % der 21.187 Sterne des wirksamen Nenners
  haben einen. Unter 13 Sternen erwartet man 1,7, und drei oder mehr kommen in
  22 % der Fälle vor. Drei Kandidaten mit Begleiter sind also nicht auffällig.
- Der Hinweis auf einen engeren, unsichtbaren Begleiter von Kandidat 6 ist
  schwächer als gedacht. Er stützt sich jetzt nur noch auf die
  Radialgeschwindigkeiten. Die Astrometrie trägt nichts Sicheres bei.
- Anhang F ("Use of generative AI and validation of the results") steht jetzt
  im Paper. Die zehn Hinweise des Gutachters haben ihn durchweg bescheidener
  gemacht.
- Hochgeladen oder eingereicht ist nichts.

## 1. Was der Gutachter fand

Bericht: `gutachten/2026-12-22_nachpruefung.md`, Abschnitte 19 und 20 (23.12.,
13:01 Uhr MEZ). Zum Bau von 11:59 Uhr: keine falsche Zahl, keine alte Zahl
verändert, der Abgleich mit SIMBAD (Befund G-005) gilt als umgesetzt. Die sechs
Restpunkte betreffen eine Aussage, die zu weit ging (X-1), zwei fehlende
Einordnungen (X-2, X-3), eine ungenaue Zuordnung (X-4), einen Namen (X-5) und
eine unvollständige Quellenangabe (X-6).

Der wichtigste Punkt ist ein Fehler, den der Gutachter in seiner eigenen
zehnten Runde gemacht und jetzt selbst gefunden hat. Ich hatte ihn übernommen,
ohne ihn zu bemerken: Dieses Laborbuch (Eintrag zum Katalogabgleich, Abschnitt
3.7) und das Paper sagten, kein Spektrum der Kandidaten stamme aus einem
Ereignis. Nachträge dort verweisen jetzt hierher.

## 2. Gaias Spektrograph in den Ereignissen (X-1)

Zur Einordnung: Gaia trägt neben den Kameras für die Helligkeit einen
Spektrographen, das Radial Velocity Spectrometer (RVS). Er zerlegt das Licht
heller Sterne im Bereich von 846 bis 870 nm. Dort liegen drei kräftige Linien
des ionisierten Kalziums (das infrarote Triplett des Ca II). Aus der
Verschiebung der Linien folgt die Geschwindigkeit des Sterns auf uns zu oder
von uns weg. Die Linienkerne sind außerdem ein Maß für die magnetische
Aktivität: Bei einem aktiven Stern füllt Emission aus der Chromosphäre sie
auf, sie sind dann flacher. Ein Vergleich der Spektren aus den dunklen
Besuchen mit den übrigen wäre deshalb eine direkte Probe der Deutung
"Flecken". Genau diese Probe steht aus.

DR4 führt jeden Durchgang eines Sterns durch den RVS in der Tabelle
`gaiadr4.rvs_transit_description`: drei Detektoren je Durchgang, je mit einem
Kennzeichen für die Gültigkeit und dafür, ob die Aufnahme in das gemittelte
Spektrum einging. Mein Programm `code/rvs_in_ereignissen.py` fragt die Tabelle
für die 13 Kandidaten ohne Anmeldung ab und ordnet die Durchgänge den Besuchen
der Photometrie über die Kennnummer des Durchgangs zu. Der Gutachter ordnet
über die Zeit zu. Die beiden Wege sind also verschieden und geben dasselbe.
"Gültig" heißt bei mir: mindestens ein Detektor gültig und verwendet.

| Kandidat | Zeilen der Tabelle | gültig | in den Besuchen des Ereignisses | davon gültig |
|---:|---:|---:|---:|---:|
| 1 | 122 | 54 | 1 | 1 |
| 2 | 45 | 33 | 2 | 2 |
| 3 | 57 | 41 | 2 | 2 |
| 4 | 39 | 25 | 2 | 1 |
| 5 | 36 | 19 | 1 | 1 |
| 6 | 66 | 34 | 1 | 1 |
| 7 | 45 | 35 | 4 | 3 |
| 8 | 57 | 36 | 2 | 2 |
| 9 | 40 | 14 | 3 | 0 |
| 10 | 72 | 42 | 1 | 0 |
| 11 | 42 | 25 | 1 | 0 |
| 12 | 53 | 28 | 1 | 1 |
| 13 | 61 | 27 | 14 | 5 |
| Summe | 735 | 413 | 35 | 19 |

Die Tabelle führt einige Durchgänge doppelt (Zeiten weniger als fünf Sekunden
auseinander): 735 Zeilen sind 707 verschiedene Zeiten, in den Ereignissen 35
Zeilen und 30 Zeiten. Keine gültige Aufnahme ist doppelt gezählt. Von den 19
gültigen Aufnahmen in den Ereignissen haben 16 alle drei Detektoren. Bei
Kandidat 13 liegen vier der fünf im tiefsten Besuch (7,0 % unter dem
Normalwert). Die Kandidaten 9, 10 und 11 haben in ihren Ereignissen keine
gültige Aufnahme.

Eine Folge, die über den Hinweis des Gutachters hinausgeht: Bei allen 13
Kandidaten ist die Zahl der gültigen Aufnahmen gleich der Zahl der Durchgänge,
aus denen DR4 die mittlere Radialgeschwindigkeit bildet (`rv_nb_transits`).
Die konstante Radialgeschwindigkeit von Kandidat 13 über 27 Durchgänge schließt
also die fünf aus dem Ereignis ein. Das begrenzt, wie stark ein Begleiter den
Stern in diesen Wochen bewegt haben kann. Eine Zahl dafür habe ich nicht
gerechnet.

Die Tabelle `gaiadr4.all_source_flags` gibt für alle 13 Kandidaten an, dass
DR4 die Spektren je Durchgang bereithält. Abrufen ließen sie sich nicht: Der
Datenserver des Archivs antwortete um 13:14 Uhr MEZ weiter mit HTTP 500, wie
schon am Vormittag.

Zwei eigene Fehler unterwegs, beide vor dem Einbau gefunden:

- Das Kennzeichen `has_epoch_rvs` ist kein Wahrheitswert, sondern eine Zahl von
  0 bis 3. Mein Programm verglich es zuerst mit dem Wort "true" und meldete
  "0 von 13". Alle 13 haben den Wert 3. Was die Werte 1 bis 3 unterscheidet,
  habe ich nicht nachgeschlagen; das Paper sagt deshalb nur, das Verzeichnis
  führe die Spektren als verfügbar.
- Meine erste Prüfung auf doppelt gezählte Aufnahmen war falsch formuliert und
  schlug bei Kandidat 7 an. Ich habe sie durch eine ausdrückliche Zählung
  ersetzt (Ergebnis: keine).

## 3. Wie häufig weite Begleiter sind (X-2)

Das Paper sagte seit dem Katalogabgleich: Drei Kandidaten (6, 11, 13) haben
weite Begleiter mit gemeinsamer Bewegung; zählte man sie als bekannte
Doppelsterne, blieben zehn. Es fehlte die Vergleichszahl: Wie häufig ist das
in der Stichprobe? Ohne sie liest sich "drei von 13" wie ein Befund.

Mein Programm `code/weite_paare_stichprobe.py` holt aus dem Katalog weiter
Paare von El-Badry u. a. (2021) alle Paare mit einer Parallaxe über 9,5 mas
(26.292), behält die mit einer Zufallswahrscheinlichkeit unter 0,001 und einem
Abstand bis 20.000 au (23.870, dieselben Schranken wie bei den Kandidaten) und
gleicht sie mit unserer Stichprobe ab.

| Menge | Sterne | mit weitem Begleiter | Anteil | erwartet unter 13 | P(drei oder mehr) |
|---|---:|---:|---:|---:|---:|
| brauchbare Sterne | 34.124 | 6.171 | 18,1 % | 2,35 | 0,43 |
| davon Begleiter weiter als 5 Bogensekunden | 34.124 | 3.477 | 10,2 % | 1,32 | 0,14 |
| nach Schritt 1 (keine Gaia-Nachbarn bis 5 Bogensekunden) | 27.343 | 3.185 | 11,6 % | 1,51 | 0,19 |
| wirksamer Nenner | 21.187 | 2.695 | 12,7 % | 1,65 | 0,22 |

Der Gutachter hatte die ersten beiden Zeilen genannt (17,9 % und 10,1 %; der
kleine Unterschied kommt daher, dass ich Paare über die Parallaxe des ersten
oder des zweiten Sterns suche). Die 13 Kandidaten stammen aber aus dem
wirksamen Nenner. Die passende Vergleichszahl ist deshalb die letzte Zeile, und
sie steht im Paper. Nähme man alle Sterne mit weitem Begleiter aus Zähler und
Nenner, blieben 10 von 18.492 Sternen (0,054 %) statt 13 von 21.187 (0,061 %).
Die festgeschriebene Zählung bleibt 13.

## 4. Kandidat 6: was die Astrometrie hergibt (X-3)

Kandidat 6 (HD 131218) zeigt in sechs veröffentlichten Spektren eine
Geschwindigkeitsänderung von 23 ± 4 m/s in acht Jahren. Der weite Begleiter
kann das nicht bewirken. Das Paper nannte daneben zwei astrometrische
Hinweise: die Lösung mit Beschleunigung aus Hipparcos und einen Vermerk im
Doppelsternkatalog WDS ("Primary is astrometric binary?"). Der Gutachter hat
gezeigt, dass beides dieselbe Quelle ist, und ich habe es mit dem Programm
`code/kandidat6_astrometrie.py` an drei Katalogen nachgeprüft:

- Der WDS-Vermerk verweist auf Tokovinin (2014). Dessen Tabelle führt das
  innere System mit der Art "a?", also als Beschleunigung mit Fragezeichen.
  Im Text der Arbeit steht, was das heißt: Das Fragezeichen kennzeichnet
  zweifelhafte Fälle, bei dieser Art verworfene Beschleunigungen. Die
  Anmerkung zum Eintrag hält außerdem fest, dass zwei ältere Messungen eine
  konstante Radialgeschwindigkeit ergaben.
- Kervella u. a. (2022) vergleichen die Eigenbewegung aus den Positionen von
  Hipparcos und Gaia mit der von Gaia allein. Ein unsichtbarer Begleiter
  würde beide auseinanderziehen. Die Abweichung beträgt 1,4 Standardfehler
  (17 ± 12 m/s); die Arbeit führt den Stern nicht als Doppelsternkandidaten.
- Brandt (2021) prüft dasselbe mit anderer Eichung: Chi-Quadrat 5,5 bei zwei
  Freiheitsgraden, Wahrscheinlichkeit 0,06 für eine gleichförmige Bewegung.

Das Paper sagt deshalb jetzt: Die Astrometrie trägt nichts Sicheres bei. Der
Hinweis auf einen engeren Begleiter ruht auf den sechs Spektren und ist damit
nicht belegt.

## 5. Kleinere Punkte

- **X-4.** Von den vier bekannten Doppelsternen unter den 31 Regel-Sternen
  hatte das Paper drei pauschal Schritt 2 zugeordnet. Richtig ist: V505 Per
  und HD 103694 fielen in Schritt 2, C Car B schon in Schritt 1 (Nachbar in
  4,07 Bogensekunden; Schritt 2 hätte den Stern ebenfalls entfernt), V1177 Cen
  über seine TESS-Lichtkurve. `zahlen.py` prüft das jetzt an der
  Ergebnistabelle.
- **X-5, nicht übernommen.** Der Gutachter schlug wahlweise eine Fußnote mit
  der Nummer HD 245796 für Kandidat 9 vor. Er hat die Nummer am HD-Katalog
  bestätigt. SIMBAD führt sie nicht, und die Arbeit, auf die sich die Zuordnung
  stützt, habe ich nicht am Original geprüft. Die Tabelle behält den
  Tycho-Namen.
- **X-6, offen.** Mitautoren und DOI von Strassmeier u. a. (2000) konnte ich
  nicht belegen: Die beiden Nachschlagedienste für DOIs waren über meinen
  Abrufdienst gedrosselt, und die Beschreibung des Katalogs liegt nur in
  Straßburg, das nicht antwortet. Der Eintrag bleibt, wie er war (erster Autor
  und "et al.", ohne DOI). Angaben aus dem Gedächtnis des Gutachters habe ich
  nicht übernommen.

Drei neue Quellen stehen im Literaturverzeichnis (Tokovinin 2014, Kervella
u. a. 2022, Brandt 2021), jede einzeln an ihrem arXiv-Eintrag und am
Katalogeintrag geprüft. Das Verzeichnis hat jetzt 102 Einträge, 96 davon sind
zitiert.

## 6. Anhang F: was die zehn Hinweise geändert haben

Der Anhang beschreibt, wie die Ergebnisse geprüft wurden. Das Open Journal of
Astrophysics verlangt eine solche Beschreibung, wenn KI für Rechnung,
Auswertung oder Abbildungen eingesetzt wurde. Mein Entwurf von heute Mittag
war an mehreren Stellen günstiger, als die Sache hergibt. Die Hinweise des
Gutachters und was daraus wurde:

- **Nachbau durch den Gutachter (Y-1).** Der Entwurf ließ den Nachbau der
  Suche unabhängiger erscheinen, als er war. Drei Festlegungen stehen nicht in
  den Plänen, sondern im Paper, und der Gutachter rechnete auf der Datenkopie
  dieses Projekts. Vom Wortlaut her kamen fünf Lesarten in Frage.
  Welche die des Projekts ist, erkannte er am Vergleich mit meinen Tabellen,
  also nicht blind. Die anderen Lesarten geben 29 bis 31 Regel-Sterne; die 13
  Kandidaten erfüllen die Regel in allen fünf. So steht es jetzt im Anhang.
- **Vorab festgelegt (Y-5).** Der Satz nennt jetzt die Ausnahmen: Sammelzahlen
  der Stichprobe waren bekannt, die Schwelle wurde einmal gesenkt, der
  Sammeltest nach einem Probelauf festgelegt, die Lesart eines Filterschritts
  und der Nenner erst nach den Ergebnissen. Hinterlegt bei Dritten war nichts.
- **Proben mit bekannter Antwort (Y-6).** Boyajians Stern ist keine bestandene
  Probe: In DR4 liegt kein Besuch mehr als 1,65 % unter seinem Normalwert, das
  ist unter der Schwelle von 2 %. Ein Wiederfund einer bekannten monatelangen
  Verdunkelung an echten Daten fehlt. Der Anhang sagt das.
- **Zahlen von Hand (Y-7).** "Mit wenigen Ausnahmen" war zu günstig. Jetzt
  heißt es: Die meisten gemessenen Zahlen schreibt ein Programm; von Hand
  stehen die Konstanten der Regeln, Literaturwerte, gerundete Angaben und
  einige Messwerte in den Anhängen. Vier davon prüft `zahlen.py` jetzt, eine
  ist zum Makro geworden. `paper/README.md` behauptete noch, keine Zahl stehe
  von Hand im Text; das ist berichtigt.
- **Fremdes Gutachten (Y-4).** Das zweite KI-System hatte das erste Gutachten
  und meine Antwort vor sich, war also nicht unabhängig davon. Laut seinem
  Bericht holte es 35 Sterne selbst vom Archiv. Sein Programm habe ich gelesen
  und nicht ausgeführt.
- **Befunde (Y-3).** 49 Punkte; kein Fehler in den Rechnungen der Kernkette,
  ein Zählfehler in einem Nebenprogramm, sachliche Fehler in Kurzfassung und
  Schluss; rund zwei Drittel betrafen Aussagen, die über die Rechnungen
  hinausgingen, und fehlende Prüfungen.
- **Was die Schritte nicht ersetzen (Y-9).** Der letzte Absatz nennt jetzt
  auch: eine einzige Datenkopie, keine Blindheit der Begutachtungen, Urteile
  des KI-Systems bei der Einzelansicht der 13 Messreihen. Die Gutachten sind
  nicht Teil des öffentlichen Archivs.
- **Kleineres (Y-2, Y-8, Y-10).** "Elf weitere Runden"; bei den Quellen ist der
  Inhalt nur für die tragenden Arbeiten verglichen, nicht für jede gleich
  tief; die Abbildungen stehen jetzt in der Aufzählung.

Chris hat am 23.12. um 13:00 Uhr MEZ entschieden: erst das Paper und die 13
Messreihen lesen, dann benennen, was er selbst geprüft hat. Der Anhang enthält
deshalb keinen Satz über seine eigene Prüfung. Der Satz "No astronomer examined
the analysis before submission" ist vorläufig.

## 7. Bau und Fassung für arXiv

- `paper/main.pdf`: 31 Seiten im A&A-Format (15 Haupttext mit Literatur, 16
  Anhänge), keine Warnung, Kurzfassung 298 Wörter. `zahlen.py` hat jetzt 475
  Prüfbedingungen (21 mehr) und schreibt 2.294 Makros (13 mehr).
- `paper/main_arxiv.pdf` und das Paket `paper/arxiv/`: 31 Seiten in der
  Stildatei des Open Journal of Astrophysics, kein Fehler, keine zu breite
  Zeile, alle 15 Tabellen und 7 Abbildungen. Der Wortlaut ist bis auf die
  Wörter des Layouts gleich (29.734 gegen 29.731 Wörter), und der Text beider
  PDFs enthält dieselben 1.947 Dezimalzahlen. Der Quelltext des Pakets
  enthält keine Kommentare.
- Die Kurzfassung für das Formular von arXiv ist unverändert (1.842 von 1.920
  Zeichen).

## 8. Offen

- Die Spektren des RVS je Durchgang und der Vergleich mit dem Begleiter von
  Kandidat 6 in denselben Durchgängen: beides hängt am Datenserver des
  Gaia-Archivs. Der Gutachter versucht den Abruf ebenfalls.
- X-6 (Quellenangabe Strassmeier u. a. 2000).
- Der Gutachter liest diesen Bau gegen (zwölfte Runde).
- Bei Chris: sein eigener Satz in Anhang F, die Zeitschrift, die Lesart von
  "known variable", ob die Gutachten veröffentlicht werden, die Fürsprache für
  arXiv. Ohne sein ausdrückliches Ja wird nichts hochgeladen.

## Ablage

- Programme: `code/rvs_in_ereignissen.py`, `code/weite_paare_stichprobe.py`,
  `code/kandidat6_astrometrie.py`
- Ergebnisse: `ergebnisse/rvs_in_ereignissen.csv`,
  `rvs_in_ereignissen_zahlen.csv`, `weite_paare_stichprobe_zahlen.csv`,
  `kandidat6_astrometrie_zahlen.csv`, je mit Protokoll (`.log`)
- Gespeicherte Antworten der Dienste: `daten/katalogabgleich/` (Auszüge aus
  Katalogen Dritter, nicht im Archiv)
- Paper: `paper/main.pdf`, `paper/main_arxiv.pdf`, `paper/arxiv/`,
  `paper/arxiv_pruefung.txt`; Teile in `paper/umbau/neu3/` (neu: `F_ai.tex`)
- Bericht des Gutachters: `gutachten/2026-12-22_nachpruefung.md`, Abschnitte
  19 und 20; meine Antwort: `gutachten/antwort_auf_gutachten.md`, Abschnitt 20
