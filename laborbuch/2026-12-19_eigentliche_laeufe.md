# Laborbuch, 19. Dezember 2026: Die eigentlichen Läufe über alle 40.805 Sterne

## Anlass

Seit dem 18. Dezember, 19:06 MEZ, sind alle 2.041 Stapel geladen. Chris hat am
19. Dezember den Start der eigentlichen Läufe freigegeben und darum gebeten,
so genau und tief wie möglich auszuwerten und auch auf Zusammenhänge zu
achten, die sich erst jetzt zeigen.

Dieser Eintrag trennt deshalb streng:

- **Teil 1 bis 4: nach Plan.** Hauptsuche, Zusatzsuchen, Zusatzplan 2 und die
  Filterschritte, mit den festgeschriebenen Regeln und Zahlen, unverändert.
- **Teil 5: nachträglich.** Alles, was erst beim Ansehen der Ergebnisse
  gefragt wurde. Das ist Beschreibung, kein Test, und im Paper so auszuweisen.

Ab diesem Lauf sind einzelne Sterne der Stichprobe sichtbar. Vorher war es
keiner.

## Kurzfassung

1. **Hauptsuche.** 31 Sterne erfüllen die Regel (Verdunkelung über 2 Prozent,
   mindestens zwei Besuche, in drei Farben sichtbar oder nicht prüfbar). Nach
   den Filtern 1 bis 4 bleiben 14. Einer davon, der tiefste, ist laut TESS ein
   Bedeckungsstern. Es bleiben **13 Kandidaten**: ruhige G- und K-Zwerge, die
   über Wochen bis Monate um 2,5 bis 7 Prozent dunkler wurden.
2. **Diese 13 sehen nach Sternaktivität aus, nicht nach Staub.** Im Blauen
   sind sie im Mittel 1,4-mal so stark wie im Roten (feiner Staub: 1,66,
   Flecken: grob 1,2 bis 1,4), 12 von 13 führt Gaia als sonnenähnlich
   veränderlich, mehrere zeigen mehr als einen Einbruch. Bewiesen ist das für
   keinen einzelnen Stern. Schritt 5 (Gegenprobe, gemeinsame Einzelansicht)
   ist noch nicht abgeschlossen.
3. **Aufhellungen: keine.** Alle 14 Sterne, die die Regel erfüllen, sind enge
   Sternpaare, bei denen Gaia mal einen, mal beide Sterne misst.
4. **Trends:** 100 Sterne erfüllen die Regel, nach den Filtern 59, davon 28
   dunkler und 31 heller. Gleich viele in beide Richtungen: nach dem
   Zusatzplan spricht das für Aktivität oder Messeffekte, nicht für Staub.
5. **Sammeltest: Befund.** Alle drei Bedingungen sind erfüllt. Es gibt
   486 ± 24 mehr schwache, in drei Farben bestätigte Verdunkelungen als
   Aufhellungen, bezogen auf den Zufall.
6. **Nachträglich:** Dieser Überschuss folgt jedem Anzeichen von
   Sternaktivität, das ich prüfen konnte (Gaia-Einstufung, Aktivitätszyklus,
   Sternfarbe), und fehlt bei den heißesten Sternen und bei Sternen oberhalb
   der Hauptreihe fast ganz.
7. **Nachbar-Kontrolle:** Kein einziges Ereignis der Hauptsuche wird von
   gleichzeitig gemessenen Nachbarn mitgemacht.

## 1. Was gelaufen ist

| Lauf | Programm | Ausgabe |
| --- | --- | --- |
| Hauptsuche und Zusatzsuchen Z1 bis Z3 | `zusatz_lauf.py` | `ergebnisse/zusatz_sterne.csv`, `zusatz_ereignisse.csv`, `zusatz_trends.csv` |
| Zusatzplan 2 (A, B, C, E) | `zusatz2_lauf.py` | `ergebnisse/zusatz2_*.csv` |
| Filterschritte 1 bis 4 | `kandidaten_pruefung.py` (neu) | `ergebnisse/kandidaten_*.csv`, `ergebnisse/gaia_eintraege/` |

Die Programme der Suche sind unverändert. Die Wortlaute der Ausgaben liegen
in `ergebnisse/zusatz_lauf.log` und `ergebnisse/zusatz2_lauf.log`. Gerechnet
wurde in der Cloud mit den Messreihen von Chris' Rechner.

**Stichprobe.** 40.805 Sterne geladen. Davon haben 5.898 nach der Regel für
Einzelmessungen weniger als 30 Besuche, 783 schwanken dauerhaft um mehr als
2 Prozent. **Brauchbar: 34.124.**

**Wirkung der Regel für Einzelmessungen.** Ohne sie wären 36.372 Sterne
brauchbar gewesen, mit 226 Verdunkelungs- und 299 Aufhellungssternen. Mit ihr
sind es 116 und 60.

## 2. Hauptsuche: Verdunkelungen

| Schritt | Sterne |
| --- | --- |
| Brauchbar | 34.124 |
| Verdunkelung nach der Regel in G | 116 (124 Ereignisse) |
| davon in drei Farben sichtbar | 25 |
| davon nicht prüfbar (Blau oder Rot fehlt im Ereignis) | 6 |
| davon in Blau oder Rot nicht sichtbar, also Regel nicht erfüllt | 93 Ereignisse |
| **Regel erfüllt** | **31** |
| nach Schritt 1: kein Gaia-Nachbar innerhalb von 5 Bogensekunden | 18 |
| nach Schritt 2: kein bekannter Doppelstern oder Veränderlicher | 14 |
| nach Schritt 4: kein Infrarot-Überschuss | 14 |
| nach TESS (Schritt 3 und 5): kein Bedeckungsstern | **13** |

**Zu Schritt 1.** Wörtlich nach Plan: jeder Gaia-Nachbar innerhalb von
5 Bogensekunden. 13 Sterne fallen weg. Bei 9 davon trägt der Nachbar
45 Prozent des Lichts oder mehr bei, und die Messreihen springen sichtbar
zwischen zwei Niveaus. Bei einem ist es 1 Prozent, bei 3 ist der Nachbar
sehr schwach (unter 0,1 Prozent). Sie sind in `kandidaten_verdunkelungen.csv` gekennzeichnet und
nicht verschwunden.

**Zu Schritt 2.** Vier Sterne fallen weg: zwei Bedeckungssterne laut Gaia
(455772347387763840, 3899219736513734528), einer mit Bahnlösung
(1559952673328183680), einer als Paar geführt (1090016833772307072).
Zwei Entscheidungen der Umsetzung, die ich hier offenlege:

- Gaias Klasse "sonnenähnlich veränderlich" (SOLARLIKE) und die Liste der
  Flecken-Rotation habe ich **nicht** als "bekannte Veränderliche"
  aussortiert, sondern gekennzeichnet. Grund: Sie stammen aus denselben
  Messreihen, ein Stern kann wegen seiner Verdunkelung dort stehen, und sie
  treffen ein Drittel der Stichprobe (13.708 Sterne). Der Zusatzplan
  behandelt die Flecken-Liste bei den Trends genauso. Wer anders entscheidet,
  kommt auf 1 statt 13 Kandidaten.
- Der Sternkatalog SIMBAD war am 19. Dezember nicht erreichbar ("Page
  unavailable"). Der Abgleich mit früher bekannten Veränderlichen fehlt also
  noch.

**Zu Schritt 4.** Von den 14 haben 9 keinen Überschuss, 5 sind nicht prüfbar
(Infrarot-Messung unbrauchbar). Keiner hat einen Überschuss.

**Zu Schritt 3 und 5: TESS.** Der tiefste Kandidat (6162611426413334400,
G = 8,9, zwei Besuche im Abstand von 26,0 Tagen bei 10 und 23 Prozent unter
normal, farblos) ist ein Bedeckungsstern. TESS zeigt in drei Sektoren
Bedeckungen von 26 Prozent Tiefe alle 2,897 Tage (Umlaufzeit 5,795 Tage, beide
Bedeckungen gleich tief). 26,0 Tage sind fast genau neun dieser Abstände,
deshalb traf Gaia zweimal hintereinander eine Bedeckung. Gaia führt ihn nicht
als Bedeckungsstern. Bild: `ergebnisse/tess_bedeckungsstern_6162611426413334400.png`.
Für die Suche ist das ein guter Befund: Die Regel findet echte Verdunkelungen,
und die Gegenprobe erkennt die gewöhnliche Erklärung.

### Die 13 verbliebenen Kandidaten

| Gaia DR4 | G | Temperatur | Tiefe | Blau / Rot | Nachbar-Kontrolle | Gaia: SOLARLIKE | Gaia: Flecken-Rotation |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 5615710563195818880 | 9,2 | 5.880 K | 2,5 % | 1,33 | allein | ja | ja (7,9 d, Zyklus 677 d) |
| 4810233977042500864 | 10,8 | 4.750 K | 2,5 % | 1,45 | nicht prüfbar | nein | nein |
| 5162104361086822912 | 11,2 | 4.850 K | 2,6 % | nicht prüfbar | nicht prüfbar | ja | nein |
| 3123914505352843648 | 10,3 | 5.410 K | 2,6 % | 1,32 | nicht prüfbar | ja | nein |
| 4000122399630461696 | 9,9 | 5.140 K | 2,8 % | 1,50 | allein | ja | ja |
| 5773607957721186560 | 8,6 | 5.750 K | 3,1 % | 1,37 | nicht prüfbar | ja | ja (14,1 d) |
| 4238621005872738944 | 10,8 | 4.740 K | 3,1 % | 1,52 | nicht prüfbar | ja | ja (3,8 d) |
| 2760001067366695808 | 10,1 | 5.360 K | 3,1 % | 1,46 | allein | ja | ja (15,1 d) |
| 3395780162751888640 | 9,4 | 5.390 K | 3,3 % | 1,18 | allein | ja | nein |
| 4460288666059348224 | 8,4 | 5.570 K | 3,9 % | 0,97 | allein | ja | nein |
| 966080462906745856 | 8,9 | 5.500 K | 4,2 % | 1,35 | allein | ja | ja (16,9 d, Zyklus 767 d) |
| 563311284727700480 | 9,5 | 5.690 K | 4,5 % | 1,48 | allein | ja | ja |
| 5296896240321814144 | 9,6 | 5.150 K | 7,0 % | 1,46 | allein | ja | ja (31,3 d) |

Bild aller 13 und des Bedeckungssterns: `ergebnisse/kandidaten_verdunkelungen.png`
(schwarz G, blau BP, rot RP, Kreuze = von der Regel verworfene Messungen,
orange = das gefundene Ereignis).

Was die 13 gemeinsam haben:

- Alle sind Einzelsterne, soweit Gaia das sagen kann: Die Geschwindigkeit
  entlang der Sichtlinie schwankt bei jedem um weniger als 1 km/s (13 bis 51
  Messungen je Stern). Ein Begleitstern als Ursache scheidet damit aus.
- Die Verdunkelung ist langsam. In der Einzelansicht dauert der Einbruch
  nicht zwei Besuche, sondern Monate, mit allmählichem Abstieg und Anstieg.
  Bei 5296896240321814144 beginnt die Messreihe 7 Prozent unter normal und
  erholt sich über rund 600 Tage. Bei 563311284727700480 fällt die Helligkeit
  am Ende der Messzeit und kommt nicht zurück.
- Mehrere zeigen mehr als einen Einbruch (5162104361086822912 drei,
  5773607957721186560 mehrere, 4810233977042500864 einen langen am Anfang).
- Blau ist bei 11 der 12 messbaren stärker als Rot, im Mittel 1,4-fach.
- Die Nachbar-Kontrolle sagt bei 8 "allein": Gleichzeitig gemessene
  Nachbarsterne machen die Verdunkelung nicht mit. Ein Messeffekt des
  Instruments ist für diese 8 damit sehr unwahrscheinlich.
- TESS (11 der 13 ausgewertet, je 1 bis 12 Sektoren von 27 Tagen, 2018 bis
  2026; Tabelle `ergebnisse/tess_kandidaten.csv`): bei keinem eine
  Bedeckung. Schwankung innerhalb eines Monats bei 10 Sternen 0,1 bis
  0,8 Prozent, bei 563311284727700480 im Mittel 1,4 Prozent (deutliche
  Fleckenwelle). Ein einzelner Sektor von 4810233977042500864 zeigt
  3,9 Prozent, die fünf anderen 0,3 Prozent; das halte ich für einen
  Messeffekt dieser einen Auswertung (ungeprüft). Für zwei Sterne
  (3395780162751888640, 4460288666059348224) kam vom Archiv keine Antwort.
  TESS misst erst seit Juli 2018 und sagt über die Gaia-Ereignisse selbst
  nichts, nur über das Verhalten des Sterns danach.

**Einordnung.** Das Bild passt zu Episoden starker Fleckenbedeckung
(Aktivität) auf G- und K-Zwergen: langsam, wiederkehrend, im Blauen stärker,
bei Sternen, die Gaia ohnehin als fleckig führt. Es passt schlecht zu
vorüberziehendem Staub wie bei Tabbys Stern, dessen Einbrüche Tage dauern.
Das ist meine Einschätzung, kein Nachweis. Für jeden einzelnen Stern bleibt
offen, was es war. Nach dem Plan bleiben alle 13 auf der Kandidatenliste.

**Häufigkeit.** 13 von 34.124 brauchbaren Sternen, also 0,038 Prozent (bei
Zählstatistik 0,020 bis 0,065 Prozent). Zum Vergleich die Trefferquote aus
dem Probelauf: Eine eingesetzte Verdunkelung von 3 Prozent über 100 Tage
wurde zu 45 Prozent gefunden, von 10 Prozent zu 87 Prozent. Tiefe
Verdunkelungen über 10 Prozent, die nicht von einem Begleiter stammen, gibt
es in der Stichprobe nach Filterung **keine**. Daraus folgt für Ereignisse
von 10 Prozent Tiefe und 100 Tagen Dauer eine Obergrenze von rund
0,010 Prozent der Sterne (95 Prozent Sicherheit; 3,0 geteilt durch 34.124
mal 0,87), für 300 Tage 0,009 Prozent. Die endgültigen Obergrenzen gehören
ins Paper und brauchen die Trefferquote auf der ganzen Stichprobe.

## 3. Zusatzsuchen

**Z1, Aufhellungen.** 60 Sterne mit 98 Aufhellungen in G. In drei Farben
sichtbar 18, nicht prüfbar 3: Die Regel erfüllen 21 Ereignisse an
**14 Sternen**. Nach Schritt 1 bleiben 8, nach Schritt 2 **keiner**: Alle 14
führt Gaia als Sternpaar (`nss_multiplicity`). In der Einzelansicht springt
die Helligkeit bei allen zwischen genau zwei festen Niveaus (etwa 1,0 und
1,3 oder 1,0 und 2,3). So sieht es aus, wenn Gaia je nach Blickrichtung
einen Stern eines engen Paares allein oder beide zusammen misst. Bild:
`ergebnisse/aufhellungen_doppelsterne.png`. Keiner steht in Gaias Tabellen
der Mikrolinsen oder Alarme.
Ergebnis: **keine Aufhellung** unter 34.124 Sternen. Obergrenze für eine
Aufhellung von 10 Prozent über 100 Tage (Trefferquote 87 Prozent): rund
0,010 Prozent der Sterne.

**Z2, Farbe.** Von den 25 in drei Farben sichtbaren Verdunkelungen sind 5
"grau" und 20 "unentschieden", keine "blau stärker" im Sinn der Regel
(3-facher Fehler am Einzelereignis). Die fünf grauen sind die tiefen, also
Bedeckungen und Paare. Die Farbe eines einzelnen schwachen Ereignisses ist
mit Gaia nicht entscheidbar, wie im Probelauf vorhergesagt. Zusammen
genommen ist sie es (Teil 5).

**Z3, Trends.**

| Schritt | Sterne | dunkler | heller |
| --- | --- | --- | --- |
| Regel erfüllt | 100 | 47 | 53 |
| nach Schritt 1 (Nachbar) | 76 | | |
| nach Schritt 1, 2 und 4 | 59 | 28 | 31 |

Von den 59 führt Gaia 56 als SOLARLIKE und 39 in der Flecken-Rotation, 15
davon mit Aktivitätszyklus. Die Trends liegen zwischen 0,20 und 0,62 Prozent
pro Jahr. Die Farbe ist bei allen unentschieden. Die Streuung der Trends
aller Sterne beträgt 0,035 Prozent pro Jahr.
Der Zusatzplan sagt dazu: "Sind Verblasser und Aufheller etwa gleich häufig,
spricht das für Sternaktivität oder Messeffekte, nicht für Staub." Genau das
ist eingetreten. Einen Überschuss an Verblassern gibt es nicht.

## 4. Zusatzplan 2

**A, Nachbar-Kontrolle.** 23.160 der 31.734 Paare haben gemeinsame
Durchgänge, zusammen 1.127.694.

| Kennzahl | Wert |
| --- | --- |
| Gleichlauf, alle Paare | 0,013 ± 0,001 |
| Gleichlauf, Abstand unter 5 Bogenminuten | 0,020 ± 0,004 |
| Gleichlauf, gleiche Detektorreihe | 0,014 ± 0,002 |
| dunkle Ausreißer, Nachbar ebenfalls | 693 von 23.692 (bei Unabhängigkeit 471) |
| helle Ausreißer, Nachbar ebenfalls | 535 von 19.908 (bei Unabhängigkeit 347) |
| Verdunkelungen der Hauptsuche (124) | 84 allein, 0 gemeinsam, 40 nicht prüfbar |
| Aufhellungen (98) | 77 allein, 0 gemeinsam, 21 nicht prüfbar |
| schwache Läufe (1.401) | 987 allein, 11 gemeinsam, 403 nicht prüfbar |

Der gemeinsame Anteil der Messfehler ist klein und kein Ereignis der
Hauptsuche geht auf ihn zurück.

**B, Sammeltest.**

| Sterne | Läufe | dunkel | Zufall | hell | Zufall | Schieflage |
| --- | --- | --- | --- | --- | --- | --- |
| alle 34.124 | alle schwachen | 1.172 | 607,3 | 229 | 315,8 | 651,4 ± 35,6 |
| alle 34.124 | in drei Farben bestätigt | 636 | 160,4 | 31 | 41,1 | **485,8 ± 23,7** |
| Bedingung 2: ohne "gemeinsame" Läufe | bestätigt | 634 | 160,4 | 31 | 41,1 | **483,8 ± 23,7** |
| Bedingung 3: ohne enge Nachbarn (29.568 Sterne) | bestätigt | 573 | 139,7 | 21 | 27,1 | **439,5 ± 21,8** |

Alle drei Bedingungen des Plans sind erfüllt (jeweils rund 20
Unsicherheiten über null). **Das ist nach dem Plan ein Befund:** Es gibt mehr
schwache Verdunkelungen als Aufhellungen, 1,42 ± 0,07 zusätzliche je 100
Sterne. Über die Ursache sagt der Test nichts. Dazu Teil 5.

**C, Infrarot.** Brauchbar: 189 mit Überschuss, 21.898 ohne, 12.037 nicht
prüfbar. Sterne mit Verdunkelung: 0 von 189 gegen 18 von 21.898. Mit
Aufhellung: 0 von 189 gegen 10 von 21.898. Kein Unterschied, wie erwartet
ohne Aussagekraft. Sammeltest nach Gruppen (bestätigte Läufe): 2,6 ± 1,7 bei
189 Sternen gegen 326,2 ± 19,2 bei 21.898, also 1,4 gegen 1,5 je 100 Sterne.
Sterne mit warmem Staubgürtel zeigen **nicht** mehr schwache Verdunkelungen.

**D, Prüfpaket.** Für die 13 Kandidaten benutzt: Umgebung, Gaia-Tabellen,
Geschwindigkeiten. NEOWISE und die Gaia-Einzelspektren stehen noch aus.

**E, Messgenauigkeit.** 3,09 Millionen Einzelmessungen. Streuung 0,17 Prozent
bei G = 6 bis 9, 0,22 Prozent bei G = 10, 0,27 Prozent bei G = 11, heller
als G = 6 deutlich schlechter (0,35 bis 0,83 Prozent). Teleskop 1:
0,187 Prozent, Teleskop 2: 0,207 Prozent. Detektorreihen 0,186 bis
0,214 Prozent. Halbjahresmittel je Teleskop innerhalb von ±0,01 Prozent.
Tabellen: `ergebnisse/zusatz2_genauigkeit_*.csv`.

## 5. Nachträglich: Woher kommt der Überschuss des Sammeltests?

> Alles in diesem Teil ist **nachträglich** (post hoc), gefragt nach Ansicht
> der Ergebnisse. Programm: `code/zusammenhaenge.py`, im Kopf so
> gekennzeichnet. Kennzahl überall: Überschuss in drei Farben bestätigter
> dunkler Läufe (nach Bedingung 2, dunkel minus hell, minus Zufall) je 100
> Sterne.

**Nach Gaias eigener Einstufung.**

| Gruppe | Sterne | je 100 |
| --- | --- | --- |
| in der Flecken-Rotation gelistet, mit Aktivitätszyklus | 2.623 | 3,89 ± 0,38 |
| in der Flecken-Rotation gelistet, ohne Zyklus | 7.550 | 2,15 ± 0,18 |
| nicht gelistet, aber Klasse SOLARLIKE | 1.605 | 5,01 ± 0,58 |
| weder noch | 22.346 | 0,62 ± 0,06 |

**Nach Sternfarbe** (links heiß, rechts kühl).

| BP−RP | 0,50–0,65 | 0,65–0,75 | 0,75–0,85 | 0,85–0,95 | 0,95–1,05 | 1,05–1,2 | 1,2–1,5 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| je 100 | 0,06 ± 0,13 | 0,64 ± 0,14 | 0,86 ± 0,14 | 1,51 ± 0,19 | 1,91 ± 0,21 | 1,76 ± 0,19 | 1,94 ± 0,16 |

Bei den heißesten Sternen der Stichprobe (F-Sterne) gibt es keinen
Überschuss. Er setzt bei sonnenähnlichen Sternen ein und ist bei K-Zwergen
am größten. So verhält sich Fleckenaktivität: Sie braucht eine tiefe
äußere Konvektionszone, die F-Sternen fehlt.

**"Weder noch", nach Farbe.** 0,12 ± 0,08 (BP−RP bis 0,75), 0,24 ± 0,07 (bis
0,95), 0,85 ± 0,13 (bis 1,2), 1,52 ± 0,19 (bis 1,5). Der Rest, den die
Flecken-Prüfung vom Morgen bei den nicht gelisteten Sternen übrig ließ,
sitzt also fast ganz bei den kühlen Zwergen, bei denen Gaias Liste
unvollständiger ist. Bei heißen, nicht gelisteten Sternen ist er nahe null.

**Nach Lage zur Hauptreihe.** Sterne, die mehr als 0,4 Größenklassen über der
Hauptreihe liegen (entwickelte Sterne und unaufgelöste Paare): 0,10 ± 0,11
und 0,25 ± 0,10. Auf und unter der Hauptreihe: 1,2 bis 2,1.

**Farbe der Verdunkelungen.** Für die 634 bestätigten dunklen Läufe: Blau ist
im Mittel 1,35 ± 0,04-mal so stark wie Rot (Median der Einzelwerte 1,43), bei
den gelisteten Sternen 1,40 ± 0,01. Farblos wäre 1,0, feiner Staub wie
zwischen den Sternen 1,66. Für Flecken, die 500 bis 1.200 Grad kühler sind
als die Umgebung, ergibt eine grobe Rechnung mit Wärmestrahlung 1,2 bis 1,4.
Das Verhältnis passt zu Flecken und liegt deutlich unter feinem Staub.
Grober Staub wäre damit nicht ausgeschlossen.

**Dauer und Stärke.** Median 34 Tage zwischen erstem und letztem Besuch
(mittlere Hälfte 25 bis 63 Tage), Stärke im Median 1,4 Prozent.

**Über die Zeit.** Je 200 Tage ab Mitte 2014: 63, 68, 67, 45, 55, 52, 53, 56,
72, 97 Läufe. Die letzten 200 Tage (zweite Hälfte 2019) haben rund 1,6-mal
so viele wie der Durchschnitt. Das ist auffällig und nicht erklärt. Es kann
ein Rest eines Messeffekts sein oder am Rand der Messzeit liegen. Im Paper
ist es zu nennen und mit den DR4-Begleitartikeln abzugleichen, sobald sie
erscheinen.

**Weitere Abhängigkeiten.** Mehr Überschuss bei metallreicheren Sternen
(0,3 bei [M/H] unter −0,5 bis 2,0 über +0,2; nicht von der Farbe getrennt),
bei mehr Besuchen (erwartbar: mehr Gelegenheiten), keine Abhängigkeit von
der galaktischen Breite.

**Was daraus folgt, und was nicht.** Der Überschuss des Sammeltests und die
13 Kandidaten der Hauptsuche erzählen dieselbe Geschichte: Ruhig wirkende
G- und K-Zwerge haben Episoden von Wochen bis Monaten, in denen sie um ein
halbes bis einige Prozent dunkler sind, im Blauen stärker, und fast nie
entsprechend heller. Die Hauptsuche sieht davon die Spitze (13 Sterne über
2 Prozent), der Sammeltest die Breite (rund 1,4 je 100 Sterne ab
0,5 Prozent). Alles, was ich prüfen konnte, deutet auf Fleckenaktivität.
Nicht gezeigt ist, dass es bei jedem Stern so ist. Ein kleiner Anteil
anderer Ursachen ließe sich in dieser Menge nicht erkennen.

Für das Paper heißt das: Das Hauptergebnis ist voraussichtlich kein
einzelner seltsamer Stern, sondern eine gemessene Häufigkeit schwacher,
einseitiger Verdunkelungen bei sonnenähnlichen Sternen, ihre Abhängigkeit
von Farbe und Aktivität, und Obergrenzen für tiefe Ereignisse. Das ist eine
Lücke, die keine der anderen DR4-Arbeiten füllt.

## Offen

- Schritt 5 abschließen: Einzelansicht der 13 Kandidaten durch Chris und
  mich; ASAS-SN (deckt 2014 bis 2020 ab, von hier nicht erreichbar);
  SIMBAD-Abgleich, sobald der Dienst wieder läuft; TESS für die letzten zwei.
- NEOWISE und Gaia-Einzelspektren für die 13 (Prüfpaket D).
- Trefferquoten und Obergrenzen auf der ganzen Stichprobe rechnen.
- Den Anstieg der Läufe am Ende der Messzeit klären.
- Entscheidung über Nachbeobachtung: Die 13 sind hell (G = 8,4 bis 11,2) und
  für kleine Teleskope gut erreichbar. Ob eine Messung über Wochen bei
  Schwankungen von wenigen Prozent den Aufwand lohnt, ist zu besprechen.
