# Laborbuch, 26. November 2026: Einrichtung und erster Probelauf

## Was heute passiert ist

1. **Analyseplan festgelegt.** Er steht in `analyseplan.md` in diesem Ordner.
2. **Zugriff auf die Archive geprüft.**
   - Das Gaia-Archiv der ESA ist bis zum 2. Dezember abgeschaltet. Dort steht
     nur: "temporarily unavailable due to preparations for DR4".
   - Eine Kopie des bisherigen Katalogs (Gaia DR3) liegt bei IRSA in
     Kalifornien und funktioniert. Damit habe ich heute geprobt.
   - Messreihen einzelner Sterne gibt es erst ab dem 2. Dezember. Diesen Teil
     konnte ich heute nicht mit echten Daten testen.
3. **Stichprobe gezählt.** Sonnenähnliche Sterne bis 100 Parsec, heller als
   Größenklasse 14: **42.847 Sterne**. Das sind weniger als die "einigen
   hunderttausend", die ich geschätzt hatte. 5.864 davon sind in DR3 schon
   als veränderlich markiert. Die Liste liegt in `daten/stichprobe.csv`.
4. **Suchprogramm geschrieben und an erfundenen Daten geprüft.**

## Der Probelauf, einfach erklärt

Ich habe 2.000 Messreihen erfunden, die so aussehen wie die von Gaia: etwa 45
Besuche in fünfeinhalb Jahren, kleines Rauschen, hin und wieder eine
Fehlmessung. Dann zwei Fragen:

**Schlägt die Suche Alarm, obwohl nichts da ist?** In 18 von 2.000 Fällen
(0,9 Prozent). Ursache: zwei zufällige Fehlmessungen direkt hintereinander.
Bei 42.847 Sternen wären das rund 400 falsche Kandidaten. Die Regel "muss in
allen drei Farbkanälen sichtbar sein" ist hier noch nicht eingebaut und wird
das deutlich senken.

**Finden wir eine echte Verdunkelung wieder?** Das hängt fast nur von ihrer
Dauer ab:

| Tiefe | 3 Tage | 10 Tage | 30 Tage | 100 Tage | 300 Tage |
| --- | --- | --- | --- | --- | --- |
| 7 % | 2 % | 3 % | 6 % | 50 % | 95 % |
| 10 % | 1 % | 5 % | 17 % | 67 % | 100 % |
| 20 % | 2 % | 5 % | 28 % | 82 % | 100 % |
| 40 % | 1 % | 7 % | 36 % | 91 % | 98 % |

Das Bild dazu: `probelauf_kuenstlich.png`.

## Was das bedeutet

- Gaia schaut im Schnitt nur alle paar Wochen auf einen Stern. Verdunkelungen,
  die nur Tage dauern, rutschen fast immer durch die Lücken.
- **Tabbys Stern selbst würden wir so wahrscheinlich nicht finden.** Seine
  berühmten Einbrüche dauerten nur wenige Tage.
- Gut sichtbar sind Verdunkelungen ab etwa 100 Tagen. Das ist eine andere,
  aber ebenso interessante Sorte: lange Bedeckungen durch Staubwolken,
  Scheiben oder große Begleiter.
- Unser Paper kann also ehrlich nur über lang anhaltende Verdunkelungen
  sprechen. Die Tabelle oben wird Teil des Papers, mit echten Gaia-Zeiten
  neu gerechnet.

## Offen für den 2. Dezember

- Namen der DR4-Tabellen und der Warnhinweise eintragen (`gaia_zugriff.py`).
- Prüfen, wie schnell sich 42.847 Messreihen abrufen lassen.
- Die Drei-Farben-Regel einbauen, sobald klar ist, wie die Daten aussehen.
- Entscheiden, ob wir die Stichprobe auf 200 Parsec erweitern (etwa achtmal
  so viele Sterne).
