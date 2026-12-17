# Laborbuch, 17. Dezember 2026: Was andere mit DR4 machen, und fünf Zusätze fürs erste Paper

## Anlass

Chris wollte wissen, was sich mit den geladenen Messreihen noch machen lässt,
und bat darum, dafür die laufenden und neuen Arbeiten anzusehen. Aus der
Ideenliste hat er am selben Tag entschieden: Alles verfolgen, was noch ins
erste Paper passt.

## Was seit dem 2. Dezember erschienen ist

In zwei Wochen sind mindestens fünf KI-gestützte Einzelprojekte und mehrere
Fachartikel zu Verdunkelungen in den DR4-Messreihen erschienen. Gelesen habe
ich Kurzfassungen und Zusammenfassungen der Projektseiten, drei Arbeiten im
Volltext (Bögen in `literatur/boegen/`).

| Arbeit | Was gemacht wurde |
| --- | --- |
| Wolk & Guillochon (arXiv:2612.21476) | Ein roter Zwerg fällt 2019 für vier Monate auf 6 Prozent. Vier Instrumente, Einzelspektren, Infrarot. |
| Elghamry, ELG-64 (alphaXiv, 17.12.) | Ganzer Himmel, lange farblose Verdunkelungen um mehr als die Hälfte. Ein F-Stern in 2,7 Kiloparsec. |
| Kochenin, gaia-dr4-anomalies (GitHub) | Weiße Zwerge und tiefe Einbrüche, dazu Aufleuchten im Infraroten. Nennt einen möglicherweise gestörten Zeitraum (Tag 1953 bis 1959). |
| Kühne, gaia-dr4-anomaly-search (GitHub) | 57,9 Millionen Sterne, Mikrolinsen und lange Verdunkelungen. Fand fast nur schon Gemeldetes. |
| Bell u. a. (arXiv:2612.25147) | Kometendurchgänge bei 2 von 25 Sternen mit extremem Staubgürtel (TESS). |
| Burdge & Householder (arXiv:2612.20959) | Periodensuche in 1,64 Milliarden Messreihen. |
| Mahlke u. a. (arXiv:2612.11155) | DR4-Einzelspektren nur teilweise geeicht. |

**Befund.** Alle suchen tiefe Ereignisse am ganzen Himmel. Keine Arbeit nimmt
eine vollständige nahe Stichprobe, keine sucht bei sonnenähnlichen Sternen
unter 5 Prozent, keine nennt eine geprüfte Häufigkeit. Unsere Lücke besteht
also weiter. Die Seite von Frostbyrne (gaia-dr4-boyajian-analogues) ließ sich
wieder nicht abrufen.

Zum gestörten Zeitraum: In den 360 Probesternen liegen 3 von 118 Messungen
des Fensters stark zu tief, erwartet wären 1 bis 2. Das entscheidet nichts
und wird mit allen Sternen geprüft (Zusatz E).

## Die fünf Zusätze

Die Regeln stehen in `zusatzplan2.md`. Kurz:

- **A, Nachbar-Kontrolle.** Sterne der Stichprobe, die näher als 0,7 Grad
  beieinanderstehen, werden oft im selben Durchgang gemessen. Was beide
  gemeinsam zeigen, kommt vom Instrument. Es gibt 31.734 solche Paare.
- **B, Sammeltest.** Über alle Sterne zusammen: Gibt es mehr schwache,
  zusammenhängende Verdunkelungen (ab 0,5 Prozent) als Aufhellungen, und mehr
  als bei zufälliger Reihenfolge der Besuche?
- **C, Infrarot-Vergleich.** Die Stichprobe wird vorab nach Wärmestrahlung
  eingeteilt: 229 Sterne mit Überschuss, 26.109 ohne, 14.467 nicht prüfbar.
  Verglichen wird, wie oft die Suche in beiden Gruppen anschlägt.
- **D, Prüfpaket je Kandidat.** Umgebung, Nachbar-Kontrolle, Infrarot über die
  Zeit (NEOWISE), weitere DR4-Zeitreihen.
- **E, Messgenauigkeit.** Tabellen zur Streuung der Einzelmessungen nach
  Helligkeit, Teleskop, Detektorreihe und Halbjahr.

## Was dabei herauskam (nur Sammelzahlen, kein einzelner Stern der Stichprobe)

- **Ich hatte die Sternpaare zuerst zu eng gedacht.** In der Ideenliste stand
  "500 bis 2.000 Paare, die räumlich zusammengehören". Für die Kontrolle
  zählt aber nur, dass zwei Sterne im selben Durchgang gemessen werden. Das
  gilt für alle Paare bis 0,7 Grad Abstand, und davon gibt es 31.734. Bei zwei
  Probesternpaaren mit rund 40 Bogenminuten Abstand fielen 15 und 45 Prozent
  der Messungen in denselben Durchgang.
- **Die Kennnummer eines Durchgangs verrät Teleskop und Detektorreihe.**
  Geprüft: 106,5 Minuten später misst immer das andere Teleskop (3.222 von
  3.222 Fällen), die Reihen 1 bis 7 kommen gleich häufig vor.
- **Fehlmessungen fallen überwiegend zu dunkel aus.** In 300 brauchbaren
  Probesternen liegen 173 einzelne Besuche um mehr als 0,5 Prozent und das
  3-Fache der Schwankung zu tief, aber nur 67 zu hoch. Ein einfacher Vergleich
  dunkel gegen hell wäre also verfälscht. Der Sammeltest vergleicht deshalb
  mit gemischten Reihenfolgen derselben Besuche.
- **Im Probelauf gibt es einen kleinen Überschuss dunkler Läufe:** 13 gegen
  7,2 erwartete, bei den in drei Farben bestätigten 5 gegen 2,3. Das sind
  knapp 2 Unsicherheiten. Bei allen Sternen wird sich zeigen, ob das bleibt
  und ob es die Nachbar-Kontrolle übersteht. Ich rechne eher mit einem
  Messeffekt.
- **Der Sammeltest reicht bis etwa 1 Prozent Tiefe.** Ein Ereignis von 1
  Prozent und 100 Tagen erzeugt im Mittel 0,33 bestätigte Läufe je Stern.
  Ohne Schieflage ergäbe das bei 37.000 Sternen eine Obergrenze von rund 0,3
  Prozent der Sterne. Für 0,5 Prozent Tiefe ist der Test fast blind.
- **Infrarot:** 40.535 von 40.805 Sternen haben ein Gegenstück in AllWISE.
  Die erste Fassung der Einteilung war unbrauchbar: Ohne Gütebedingungen gab
  es bei 22 Mikrometer 110 Sterne mit scheinbar zu wenig Infrarot gegen 520
  mit zu viel, die Fehlquote war also nie unter 20 Prozent. Mit Bedingungen an
  die Güte der Helligkeitsbestimmung und ohne die Milchstraßenebene bleiben
  227 gegen 1. Die Farbe mit der 2MASS-Helligkeit Ks war nicht zu retten und
  ist durch W2 − W3 ersetzt.
- **Der Infrarot-Vergleich ist schwach.** Bei rund 190 brauchbaren Sternen mit
  Überschuss ist 1 Anschlag durch Zufall zu erwarten. Der Test schlägt erst
  an, wenn diese Sterne sich etwa fünfmal so oft verdunkeln. Das steht so im
  Planentwurf.
- **Messgenauigkeit im Probelauf:** Streuung 0,15 bis 0,28 Prozent je nach
  Helligkeit, das Mittel aller Sterne je Halbjahr bleibt innerhalb von ±0,02
  Prozent. Für die Trendsuche (Schwelle 0,2 Prozent pro Jahr) ist das eine
  gute Nachricht.
- **Prüfpaket an Tabbys Stern** (nicht in der Stichprobe): Nachbar in 1,9
  Bogensekunden mit 0,5 Prozent des Lichts. In NEOWISE 21 Besuche von 2014 bis
  2024, auf etwa 0,4 Prozent gleich hell, kein Aufleuchten während der
  Einbrüche 2017 und 2018.

## Fehler und Sackgassen

- Im ersten Probelauf der Nachbar-Kontrolle erkannte sie gemeinsame
  Verdunkelungen nur in 5 bis 20 Prozent der Fälle. Der Fehler lag im Test,
  nicht in der Kontrolle: Stern und künstlicher Nachbar bekamen das Ereignis
  zu verschiedenen Zeiten. Nach der Korrektur 92 bis 100 Prozent.
- Beim Prüfpaket lieferte NEOWISE zuerst nur leere Werte. Eine
  Qualitätsangabe kam als Zahl 0 statt als Text "00" an, wodurch alle
  Aufnahmen verworfen wurden.
- Die erste Abfrage der Eigenbewegungen lieferte nur 38.023 von 40.805
  Sternen, weil das Archiv die Antwort stillschweigend kürzte. Mit der
  Hauptreihen-Bedingung in der Abfrage kommen alle 40.805.
- Der Datenserver des Gaia-Archivs war den ganzen Tag gestört (Fehler 500).
  Der Abruf der DR4-Einzelspektren und Einzelpositionen im Prüfpaket ist
  deshalb programmiert, aber ungetestet.
- Die Abfrage aller engen Gaia-Nachbarn (innerhalb 10 Bogensekunden) brach
  das ESA-Archiv nach 65 Sekunden ab, auch für einen halben Grad Himmel. Die
  Liste kommt jetzt aus der Kopie von Gaia DR3 bei IRSA: 6.297 der 40.805
  Sterne haben einen Nachbarn mit mehr als 1 Prozent ihres Lichts.

## Festgeschrieben

Christian O. Menz hat den Zusatzplan 2 am Abend des 17. Dezember per Karte
festgeschrieben, mit der Wahl "nur kennzeichnen": Ereignisse, die die
Nachbarsterne mitmachen, bleiben in der Kandidatenliste und werden getrennt
gezählt. An den Zahlen des Plans wird nichts mehr geändert.

## Offen

- Gaia-Teil des Prüfpakets testen, sobald der Datenserver wieder läuft.
- `zusatz2_lauf.py --probe` auf den rund 22.000 schon geladenen Sternen auf
  Chris' Rechner laufen lassen. Erst dort gibt es genug Paare für A.
- Die neuen Arbeiten, die ich nur aus Kurzfassungen kenne, als Bögen nachtragen.
