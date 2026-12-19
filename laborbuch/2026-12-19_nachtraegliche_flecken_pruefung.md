# Laborbuch, 19. Dezember 2026: Nachträgliche Flecken-Prüfung

> **Nachträglich (post hoc).** Diese Prüfung gehört nicht zu den
> festgeschriebenen Plänen. Die Frage ist erst entstanden, nachdem der
> Probelauf vom 18. Dezember einen Überschuss gezeigt hatte. Chris hat sie am
> 19. Dezember beschlossen. Im Paper ist sie als nachträglich auszuweisen. Sie
> ändert keine Zahl der Pläne und entscheidet nicht über "Befund" oder
> "Obergrenze" des Sammeltests.

## Frage

Der Sammeltest zeigte im Probelauf rund viermal so viele schwache, in drei
Farben bestätigte Verdunkelungen wie der Zufall erwarten lässt. Meine
Vermutung war: gewöhnliche Sternflecken. Wenn das stimmt, sollte der
Überschuss vor allem bei den Sternen sitzen, die Gaia DR4 selbst als
fleckig-rotierend führt (Tabelle `vari_rotation_modulation`: Sterne, deren
Helligkeit im Takt der Drehung schwankt, weil Flecken mitwandern).

## Festlegung vor dem Rechnen

Aufgeschrieben im Kopf von `code/flecken_pruefung.py`, bevor die Prüfung zum
ersten Mal lief:

- Gruppe "gelistet": der Stern steht in `vari_rotation_modulation`. Gruppe
  "nicht gelistet": alle anderen brauchbaren Sterne.
- Kennzahl: Schieflage der in drei Farben bestätigten Läufe (Hauptzahl des
  Sammeltests nach Bedingung 2), je 100 Sterne.
- Vergleich: Differenz der beiden Raten mit Unsicherheit.
- Nebenzahl: gelistete Sterne geteilt am Median ihres Aktivitätsindex
  (0,0123 mag). Ist die Rate bei den aktiveren höher?
- Keine Schwelle für "bestätigt".

## Was ich gemacht habe

- Liste geholt: 11.777 der 40.805 Sterne (29 Prozent) stehen in der Tabelle
  (`daten/rotation_dr4.csv`). Der Verbund mit dem Hauptkatalog bricht am
  ESA-Archiv nach 65 Sekunden ab, deshalb Abfrage in Stapeln von 2.000
  Kennnummern (2 Minuten).
- Seit dem 18. Dezember, 19:06 MEZ, sind alle 2.041 Stapel geladen. Ich habe
  die fehlenden 557 Stapel dazugeholt (zweite Datei in `_to_delete`, 96 MB)
  und auf allen 40.805 Sternen gerechnet, davon 34.124 brauchbar.
- Ausgegeben werden nur Sammelzahlen. Kein Stern wurde einzeln angesehen, es
  wurden keine Tabellen geschrieben.

## Ergebnis

| Gruppe | Sterne | dunkel | Zufall | hell | Zufall | Schieflage | je 100 Sterne |
| --- | --- | --- | --- | --- | --- | --- | --- |
| alle brauchbaren | 34.124 | 634 | 160,4 | 31 | 41,1 | 483,8 ± 23,7 | 1,42 ± 0,07 |
| gelistet | 10.173 | 351 | 80,2 | 11 | 4,3 | 264,1 ± 17,2 | 2,60 ± 0,17 |
| nicht gelistet | 23.951 | 283 | 80,2 | 20 | 36,9 | 219,7 ± 16,5 | 0,92 ± 0,07 |
| gelistet, Aktivität über Median | 3.949 | 138 | 33,2 | 7 | 2,6 | 100,4 ± 10,6 | 2,54 ± 0,27 |
| gelistet, Aktivität bis Median | 4.474 | 141 | 33,8 | 4 | 0,6 | 103,8 ± 10,5 | 2,32 ± 0,23 |

Differenz gelistet minus nicht gelistet: 1,68 ± 0,18 je 100 Sterne
(9 Unsicherheiten). Auf die gelisteten Sterne (30 Prozent der Sterne)
entfallen 55 Prozent der Schieflage.

Mit den 73 Prozent der Sterne vom Vortag kamen fast dieselben Raten heraus
(2,60 ± 0,19 und 0,91 ± 0,08).

## Lesart

1. Bei den gelisteten Sternen ist die Rate knapp dreimal so hoch. Das passt
   zur Flecken-Vermutung.
2. Die Vermutung erklärt aber nicht alles. Auch bei den nicht gelisteten
   Sternen bleibt ein klarer Überschuss, 0,92 ± 0,07 je 100 Sterne, das sind
   13 Unsicherheiten über null und 45 Prozent der gesamten Schieflage.
3. Innerhalb der gelisteten Sterne hängt die Rate nicht messbar von der
   Stärke der Aktivität ab (2,54 ± 0,27 gegen 2,32 ± 0,23). Bei Flecken als
   einziger Ursache hätte ich einen deutlichen Unterschied erwartet.
4. Die hellen Läufe verhalten sich in den Gruppen verschieden: bei den
   gelisteten mehr als der Zufall (11 gegen 4,3), bei den nicht gelisteten
   weniger (20 gegen 36,9). Der Unterschuss vom 18. Dezember sitzt also bei
   den nicht gelisteten Sternen.

## Grenzen

- Gaias Liste stammt aus denselben Messreihen. Ein Stern kann gerade wegen
  seiner Verdunkelungen gelistet sein. Die Prüfung zeigt, dass beides
  zusammen auftritt, nicht was die Ursache ist.
- "Nicht gelistet" heißt nicht "ohne Flecken". Gaia erkennt nur Sterne mit
  genügend regelmäßiger Schwankung. Der Rest in Punkt 2 kann also weiter von
  Flecken stammen, die Gaia nicht als Drehung erkannt hat. Das ist offen.
- Die Prüfung ist nachträglich. Sie wurde gewählt, nachdem das Ergebnis des
  Sammeltests bekannt war, und zählt deshalb als Beschreibung, nicht als Test.

## Nebenbei bekannt geworden

Weil jetzt alle Sterne geladen sind, zeigt die erste Zeile der Tabelle schon
die Hauptzahl des Sammeltests nach Bedingung 2 für die ganze Stichprobe
(483,8 ± 23,7). Gültig berichtet wird sie erst aus dem eigentlichen Lauf von
`zusatz2_lauf.py`, der noch aussteht, ebenso wie die eigentlichen Läufe der
Hauptsuche und der Zusatzsuchen.

## Dateien

- `code/flecken_pruefung.py` (`--laden`, `--probe`), im Kopf als nachträglich
  gekennzeichnet.
- `daten/rotation_dr4.csv`.
