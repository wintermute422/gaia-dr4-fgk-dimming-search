# Laborbuch, 11. Dezember 2026: Regel für Einzelmessungen festgeschrieben und eingebaut

## Was geschah

- **10. Dezember:** Die Bedeutung jedes Warnhinweises im Wortlaut des
  Gaia-Datenmodells nachgelesen und an 7.060 geladenen Sternen ausgezählt,
  wie oft Messungen mit dem Hinweis Ausreißer sind (`code/flag_statistik.py`,
  nur Sammelzahlen). Daraus den Entwurf `regel_einzelmessungen.md` gemacht.
- **11. Dezember:** Christian O. Menz hat die Regel per Karte festgeschrieben,
  in der Fassung mit Passprobe (G1 bis G7). An ihr wird nichts mehr geändert.
- Die Regel ist als `code/reinigung.py` eingebaut. `zusatz_lauf.py` wendet sie
  vor allen vier Suchen an und zählt zum Vergleich mit, wie viele Sterne ohne
  Bereinigung angeschlagen hätten.
- Die Trefferquoten wurden mit der Regel neu gemessen
  (`python test_zusatz.py --regel`). Die Tabelle steht im Regelblatt.

## Ergebnis

- Die Regel kostet 9 Prozent der Messungen und 6,5 Prozent der brauchbaren
  Sterne. An 7.060 Sternen schlägt die Hauptregel danach bei 23 statt 43
  Sternen an, die Aufhellungsregel bei 7 statt 55.
- Im Bereich von 2 bis 10 Prozent und bei den Trends bleiben die
  Trefferquoten gleich. Die Farbe wird etwas sicherer erkannt.
- **Eine Schwäche:** Sehr tiefe staubartige Verdunkelungen (ab etwa 20
  Prozent) findet die Suche mit der Regel etwas seltener als graue, bei 40
  Prozent um rund 10 Prozentpunkte. Die Passprobe verwirft dort einzelne
  Messungen mitten im Ereignis, weil Staub Blau stärker schwächt als Rot. Im
  Entwurf hatte ich geschrieben, eine echte Verdunkelung löse die Passprobe
  nicht aus. Das stimmt nur bis etwa 15 Prozent Tiefe. Die Regel bleibt, wie
  sie festgeschrieben ist. Aufgefangen wird die Schwäche dadurch, dass die
  Anschläge ohne Bereinigung mitgezählt und berichtet werden.

## Sammelzahlen mit der Regel (8.280 von 40.805 Sternen geladen)

Lauf `python zusatz_lauf.py --probe` auf dem Rechner mit den Messreihen. Kein
Einzelstern wurde angesehen.

| | ohne Bereinigung | mit Regel |
| --- | --- | --- |
| brauchbare Sterne | 7.425 | 6.940 |
| Sterne mit Verdunkelung | 53 | 26 |
| Sterne mit Aufhellung | 63 | 9 |

- Von den 26 Verdunkelungen sind 4 in allen drei Farben sichtbar, 20 nicht,
  2 nicht prüfbar. Von 16 Aufhellungen (an 9 Sternen) sind 3 sichtbar.
- 17 Trendkandidaten (6 dunkler, 11 heller), alle mit unentschiedener Farbe.
- Die Trends aller Sterne streuen um 0,034 Prozent pro Jahr.

## Offen

- Der nächste Filterschritt (Nachbarsterne, Blickrichtung, Eigenbewegung) ist
  noch nicht in Zahlen gefasst.
- Der eigentliche Lauf wartet, bis alle Messreihen geladen sind.
