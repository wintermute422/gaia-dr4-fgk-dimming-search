# Laborbuch, 7. Dezember 2026: Probelauf mit echten Messreihen

## Was heute passiert ist

1. **Der Datenserver liefert wieder, aber langsam.** In zwei Stunden kamen
   18 Stapel mit je 20 Sternen, also 360 Messreihen. Danach endete die
   erlaubte Laufzeit meines Hintergrundprogramms. Bei diesem Tempo (rund
   180 Sterne pro Stunde) bräuchten alle 40.805 Sterne gut neun Tage
   Dauerbetrieb.
2. **Die 360 Sterne sind eine Zufallsauswahl** aus der Stichprobe (fest
   gemischt, Startwert 2026). Sie liegen in `daten/messreihen/`.
3. **Trefferquote mit echten Daten gerechnet** (`code/test_echt.py`).

## Wie die echten Messreihen aussehen

- Besuche pro Stern: typisch 37 (bei Tabbys Stern waren es 58).
- Übliche Schwankung: typisch 0,18 Prozent. Gaia misst also sehr genau.
- 28 Sterne haben weniger als 30 Besuche, 11 schwanken dauerhaft zu stark.
  Übrig bleiben 323 von 360 Sternen (90 Prozent).

## Trefferquote: Anteil wiedergefundener künstlicher Verdunkelungen

Schwelle 5 Prozent (wie im Analyseplan):

| Tiefe | 3 Tage | 10 Tage | 30 Tage | 100 Tage | 300 Tage |
| --- | --- | --- | --- | --- | --- |
| 7 % | 0 % | 0 % | 3 % | 50 % | 87 % |
| 10 % | 0 % | 0 % | 7 % | 72 % | 94 % |
| 20 % | 0 % | 1 % | 23 % | 88 % | 95 % |
| 40 % | 0 % | 1 % | 35 % | 96 % | 92 % |

Schwelle 2 Prozent (zum Vergleich):

| Tiefe | 3 Tage | 10 Tage | 30 Tage | 100 Tage | 300 Tage |
| --- | --- | --- | --- | --- | --- |
| 3 % | 0 % | 0 % | 3 % | 45 % | 68 % |
| 7 % | 0 % | 1 % | 18 % | 75 % | 88 % |
| 10 % | 0 % | 1 % | 23 % | 87 % | 95 % |
| 20 % | 0 % | 2 % | 40 % | 96 % | 94 % |
| 40 % | 0 % | 3 % | 47 % | 97 % | 92 % |

## Was das bedeutet

- Die Vorhersage aus den erfundenen Daten vom 26. November stimmt: gut
  sichtbar ist nur, was etwa 100 Tage oder länger dauert.
- Mit 2 Prozent Schwelle finden wir deutlich mehr, vor allem flache und
  mittellange Verdunkelungen.
- **Ohne eingesetzte Verdunkelung schlägt die Suche bei 2 der 323 Sterne an,
  bei beiden Schwellen gleich oft.** Die niedrigere Schwelle kostet in dieser
  Auswahl also keine zusätzlichen Anschläge. Hochgerechnet wären das rund
  230 Kandidaten in der ganzen Stichprobe, vor allen weiteren Filtern.
- Ich habe mir diese zwei Sterne bewusst nicht angesehen. Der Analyseplan
  verlangt, dass die Schwelle feststeht, bevor wir Kandidaten betrachten.

## Offen

- Entscheidung von Chris: Schwelle 5 oder 2 Prozent. Das ist die eine
  erlaubte Anpassung des Analyseplans.
- Wie wir die übrigen rund 40.400 Messreihen laden.
