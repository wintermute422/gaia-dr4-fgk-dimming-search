# Laborbuch, 2. Dezember 2026: Erster Tag mit Gaia DR4

## Was heute passiert ist

1. **Das ESA-Archiv ist wieder da und liefert DR4.** Die neuen Tabellen heißen
   `gaiadr4.gaia_source`, `gaiadr4.vari_summary` und so weiter. Im Programm
   `gaia_zugriff.py` ist das eingetragen.
2. **Der Abruf einer Messreihe funktioniert.** Jede Zeile ist ein Durchgang
   des Sterns durch das Teleskop, mit Helligkeit in drei Farbkanälen
   (G, BP, RP) und mehreren Spalten mit Warnhinweisen.
3. **Das Archiv ist am ersten Tag überlastet.**
   - Katalogabfragen ohne Anmeldung werden abgewiesen: Die Warteschlange für
     anonyme Nutzer ist voll (Meldung "maximum number of jobs ... (50)").
   - Ein einzelner Stern kam in Sekunden. Fünf Sterne auf einmal brauchten
     165 Sekunden. Zwanzig auf einmal waren nach fünf Minuten nicht fertig,
     den Versuch habe ich abgebrochen.
   - Bei diesem Tempo wären 42.847 Sterne nicht zu schaffen. Ich versuche es
     in einigen Tagen erneut, wenn der Ansturm nachlässt.

## Tabbys Stern in den neuen Daten

Datei: `daten/tabbys_stern_dr4.csv`, Bild: `tabbys_stern_dr4.png`.

- 93 Messungen bei 58 Besuchen, von November 2014 bis Januar 2020.
- Abstand zwischen zwei Besuchen: typisch 33 Tage, größte Lücke 67 Tage.
- Übliche Schwankung: 0,36 Prozent.
- Die drei dunkelsten Besuche:

| Zeitpunkt | Verdunkelung |
| --- | --- |
| März 2018 | 1,65 % |
| Juni 2017 | 1,43 % |
| August 2017 | 0,95 % |

Das passt zu den bekannten Einbrüchen dieses Sterns, die Teleskope am Boden
2017 und 2018 verfolgt haben (aus meinem Gedächtnis, noch nicht an der
Literatur geprüft). Gaia hat sie also gestreift, aber nie in der Tiefe
erwischt.

## Was das bedeutet

- **Unsere Suche schlägt bei Tabbys Stern nicht an**, genau wie der Probelauf
  vom 26. November vorhergesagt hat. Die Schwelle liegt bei 5 Prozent, Gaia
  sah höchstens 1,65 Prozent.
- **Gaia misst sehr genau.** Eine Verdunkelung von 1,65 Prozent ist bei
  0,36 Prozent Schwankung klar zu erkennen. Der Analyseplan erlaubt eine
  einmalige Anpassung der Schwellen nach dem Probelauf mit echten Daten.
  Eine niedrigere Schwelle (zum Beispiel 2 Prozent) würde mehr finden, aber
  auch mehr Fehlalarme bringen. Das entscheiden wir erst, wenn wir die
  Trefferquote mit echten Messreihen nachgerechnet haben, und bevor wir
  irgendeinen Kandidaten ansehen.
- **Die Besuche sind häufiger als angenommen.** Ich hatte mit 45 gerechnet,
  Tabbys Stern hat 58. Das hilft der Trefferquote etwas.

## Nächste Schritte

1. In einigen Tagen prüfen, ob der Sammelabruf schneller geworden ist.
2. Falls nicht: kostenloses Konto beim Gaia-Archiv (Chris müsste es anlegen),
   angemeldete Nutzer haben eine eigene Warteschlange.
3. Trefferquote mit echten Gaia-Zeiten neu rechnen, dann Schwellen endgültig
   festlegen.

## Nachtrag: was das Bild zusätzlich zeigt

- Der Stern wird von 2015 bis 2017 langsam um etwa ein Prozent dunkler und
  erholt sich danach. So ein langsames Verblassen ist für Tabbys Stern aus
  älteren Messungen bekannt (aus meinem Gedächtnis, zu prüfen).
- Bei den Einbrüchen 2017 und 2018 wird das blaue Licht stärker geschwächt
  als das rote. Das ist das Kennzeichen von feinem Staub und spricht gegen
  einen festen, undurchsichtigen Körper.

## Abend: Versuch mit Anmeldung

Chris hat ein kostenloses Konto beim Gaia-Archiv angelegt. Die Zugangsdaten
stehen in keiner Projektdatei. Das Programm liest sie aus den
Umgebungsvariablen `GAIA_USER` und `GAIA_PASS`.

- **Anmeldung klappt.**
- **Katalogabfragen laufen jetzt über die Warteschlange.** Die Abfrage für
  unsere Stichprobe wartete rund vier Minuten und rechnete dann fünf Minuten.
  Ohne Anmeldung wurde sie mittags noch abgewiesen.
- **Die Stichprobe aus DR4:** 43.987 Sterne in der groben Auswahl, 40.805
  nach dem Schnitt auf die Hauptreihe. Datei: `daten/stichprobe_dr4.csv`.
  In DR3 waren es 42.847. Nur 37.393 Sterne stehen in beiden Listen. Der
  Rest hat in DR4 leicht andere Messwerte oder eine neue Kennnummer. Ab
  jetzt gilt die DR4-Liste.
- **Messreihen bleiben das Nadelöhr.** Zwanzig Sterne auf einmal waren auch
  mit Anmeldung nach sieben Minuten nicht fertig. Der Datenserver ist am
  ersten Abend schlicht überlastet. Bei diesem Tempo bräuchten 40.805 Sterne
  über zehn Tage.

Nächster Versuch: Freitag, 4. Dezember.

## Nachtrag 4. Dezember, 10 Uhr

Anmeldung klappt weiterhin. Der Datenserver für die Messreihen ist aber
noch nicht benutzbar: Einzelabrufe brechen nach zehn Sekunden ohne Antwort
ab, ein Stapel von fünf Sternen endete mit einem Serverfehler (500), größere
Stapel liefen in die Zeitgrenze. Nächster Versuch: Montag, 7. Dezember.
