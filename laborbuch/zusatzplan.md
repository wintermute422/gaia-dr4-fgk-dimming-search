# Zusatzplan: Aufhellungen, Farbe, Verblassen

Festgeschrieben am 9. Dezember 2026 mit Zustimmung von Chris, bevor ein
Kandidat angesehen wurde. Die Zahlen hier dürfen nicht mehr geändert werden.

**Grundsatz.** Der Analyseplan vom 26. November (`analyseplan.md`) bleibt
unverändert. Dieser Zusatzplan fügt drei Fragen hinzu, die mit denselben
Messreihen beantwortet werden. Programme: `code/zusatzsuche.py`,
`code/zusatz_lauf.py`, Probelauf `code/test_zusatz.py`.

**Was ich gesehen habe, bevor die Zahlen feststanden.** Nur Sammelzahlen aus
5.960 schon geladenen Sternen (wie viele Sterne eine Regel erfüllen, wie breit
die Trends streuen). Keinen einzelnen Stern der Stichprobe, keine Liste, kein
Bild. Angesehen habe ich Tabbys Stern, der nicht zur Stichprobe gehört.

## Z1: Sterne, die heller werden

**Frage.** Wie viele ruhige sonnenähnliche Sterne werden über Wochen bis
Monate deutlich heller?

**Regel.** Die Regel der Hauptsuche, gespiegelt: mindestens zwei Besuche in
Folge, die mehr als 2 Prozent über der normalen Helligkeit liegen und mehr
als das Fünffache der üblichen Schwankung. Sterne mit mehr als 2 Prozent
Dauerschwankung oder weniger als 30 Besuchen fallen heraus. Sichtbar in allen
drei Farbkanälen (siehe Z2).

**Aussortieren.** Wie in der Hauptsuche, zusätzlich: Sterne aus den
DR4-Tabellen der Flare-Sterne, der Mikrolinsen-Ereignisse und der
Gaia-Alarme werden gekennzeichnet und getrennt gezählt.

**Was nicht gesucht wird.** Kurze Ausbrüche von Minuten bis Stunden (Flares).
Die sieht Gaia nur in einem einzelnen Besuch, und das Gaia-Team hat dazu
einen eigenen Katalog veröffentlicht.

## Z2: Farbe eines Ereignisses

**Frage.** Ist eine Verdunkelung oder Aufhellung im blauen Kanal (BP) stärker
als im roten (RP)?

**Messung.** Stärke je Kanal, gemittelt über die Besuche des Ereignisses, in
denen Blau und Rot beide gemessen wurden. Fehler aus der üblichen Schwankung
des Sterns im jeweiligen Kanal.

**Sichtbar in drei Farben** heißt: Blau und Rot weichen beide in dieselbe
Richtung ab wie G, jeweils mit mindestens 3-fachem Fehler. Fehlen Blau oder
Rot im Ereignis, bleibt der Stern Kandidat und wird als "nicht prüfbar"
gekennzeichnet.

**Einordnung** (jeweils ab 3-fachem Fehler):
- *blau stärker*: Blau deutlich stärker als Rot. Passt zu feinem Staub, aber
  auch zu Sternflecken oder einem kühleren Begleiter.
- *grau*: Blau und Rot gleich stark und klar schwächer, als feiner Staub es
  verlangt (Verhältnis Blau zu Rot 1,66). Passt zu einem festen Körper oder
  zu grobem Staub.
- *rot stärker*: Rot deutlich stärker als Blau. Ungewöhnlich, spricht eher
  für einen Messfehler oder ein fremdes Objekt im Bild.
- *unentschieden*: die Messung reicht für keine Aussage.

**Präzisierung für die Hauptsuche.** Der Analyseplan verlangt "sichtbar in
allen drei Farbkanälen", nennt aber keine Zahl. Die Definition oben gilt auch
dort. Das ist keine Schwellenänderung, sondern die fehlende Zahl zu einer
schon beschlossenen Regel, festgelegt, bevor ein Kandidat angesehen wurde.

## Z3: Langsames Verblassen

**Frage.** Wie viele ruhige sonnenähnliche Sterne werden über die 5,5 Jahre
stetig dunkler (oder heller)?

**Messung.** Gerade durch die Besuche eines Sterns, Ergebnis in Prozent pro
Jahr. Besuche gefundener Ereignisse zählen nicht mit. Einzelne Ausreißer
werden entfernt. Von jedem Trend wird der typische Trend gleich heller Sterne
abgezogen, damit eine wandernde Eichung von Gaia nicht als Trend erscheint.

**Regel.** Alle Bedingungen zugleich:
1. Mindestens 30 Besuche über mindestens 4 Jahre.
2. Trend mindestens 0,2 Prozent pro Jahr (rund 1 Prozent über die Messzeit).
3. Trend mindestens das Fünffache seines eigenen Fehlers.
4. Trend mindestens das Fünffache der Streuung aller Sterne gleicher Helligkeit.
5. Stetig: erste und zweite Hälfte der Messzeit zeigen dieselbe Richtung.
6. Blau und Rot zeigen denselben Trend, jeweils mit mindestens 2-fachem
   Fehler (mindestens 20 Besuche je Farbe; sonst "nicht prüfbar").
7. Ruhig: Schwankung um die Trendlinie höchstens 0,5 Prozent.

Gezählt werden beide Richtungen. Sind Verblasser und Aufheller etwa gleich
häufig, spricht das für Sternaktivität oder Messeffekte, nicht für Staub.

**Aussortieren.** Wie in der Hauptsuche. Sterne mit bekannter
Flecken-Rotation (DR4-Tabelle) werden gekennzeichnet und getrennt gezählt,
weil Aktivitätszyklen die naheliegende Erklärung sind.

## Für alle drei

**Bericht, egal wie es ausgeht.** Zahl der Sterne, Zahl der Kandidaten nach
jedem Schritt, vollständige Listen, Trefferquoten aus dem Probelauf und eine
Obergrenze für die Häufigkeit.

**Nicht erlaubt.** Zahlen ändern, nachdem wir Kandidaten gesehen haben.
Kandidaten weglassen. Deutung als Technik oder Außerirdische.

**Reihenfolge.** Der eigentliche Lauf (`zusatz_lauf.py` ohne `--probe`)
startet erst, wenn alle 40.805 Messreihen geladen sind.

## Trefferquoten aus dem Probelauf (319 ruhige Probesterne)

Aufhellungen, Anteil wiedergefunden:

| Höhe | 3 Tage | 10 Tage | 30 Tage | 100 Tage | 300 Tage |
| --- | --- | --- | --- | --- | --- |
| 3 % | 0 % | 0 % | 5 % | 45 % | 68 % |
| 7 % | 0 % | 0 % | 17 % | 77 % | 89 % |
| 10 % | 0 % | 1 % | 23 % | 87 % | 96 % |
| 20 % | 0 % | 2 % | 39 % | 96 % | 96 % |

Farbe gefundener Verdunkelungen (100 und 300 Tage):

| eingesetzt | Tiefe | richtig erkannt | falsch erkannt | unentschieden |
| --- | --- | --- | --- | --- |
| grau | 3 % | 67 % | 7 % | 26 % |
| grau | 10 % | 86 % | 7 % | 7 % |
| staubartig | 3 % | 74 % | 2 % | 23 % |
| staubartig | 10 % | 94 % | 1 % | 5 % |

Verblassen, Anteil als Kandidat gefunden:

| Trend pro Jahr | 0,1 % | 0,2 % | 0,3 % | 0,5 % | 1,0 % |
| --- | --- | --- | --- | --- | --- |
| gefunden | 1 % | 35 % | 71 % | 77 % | 80 % |

Die Trendregel schlägt ohne eingesetzten Trend bei 1 von 323 Probesternen an.
