# Laborbuch, 18. Dezember 2026: Probelauf des Zusatzplans 2 auf 29.680 Sternen

## Anlass

Der Zusatzplan 2 ist seit dem 17. Dezember festgeschrieben. Im Projektordner
lagen nur 360 Messreihen, zu wenig für die Nachbar-Kontrolle. Chris hat den
Zugriff auf seinen Rechner freigegeben, auf dem das Ladeprogramm läuft.

## Was ich gemacht habe

- Stand auf dem Rechner um 09:25 MEZ: 1.484 von 2.041 Stapeln, 29.680 Sterne
  der Stichprobe (73 Prozent).
- Die neuen Programme, die drei Zusatztabellen und den Plan in den Ordner auf
  dem Rechner kopiert. Das Ladeprogramm und die Zugangsdatei nicht angerührt.
- Auf dem Rechner fehlt in der Rechenumgebung, die ich dort benutzen darf, das
  Paket scipy, und es lässt sich dort nicht nachladen. Deshalb habe ich die
  geladenen Stapel zu einer Datei gepackt (`_to_delete/messreihen_probelauf_2026-12-18.tar`,
  263 MB, kann gelöscht werden) und in der Cloud gerechnet. Die Messreihen
  liegen weiter nicht im Projektordner und nicht im Archiv.
- `python zusatz2_lauf.py --probe`, unverändertes Programm. Ausgegeben werden
  nur Sammelzahlen. Kein Stern wurde einzeln angesehen, es wurden keine
  Tabellen geschrieben.

Brauchbar (mindestens 30 Besuche, nicht zu unruhig) sind 24.819 der 29.680
Sterne.

## A: Nachbar-Kontrolle

Von 31.734 Paaren der Stichprobe haben 12.295 schon gemeinsame Durchgänge,
zusammen 605.520.

| Kennzahl | Wert |
| --- | --- |
| Gleichlauf, alle Paare | 0,014 ± 0,001 |
| Gleichlauf, Abstand unter 5 Bogenminuten | 0,014 ± 0,005 |
| Gleichlauf, gleiche Detektorreihe | 0,014 ± 0,003 |
| dunkle Ausreißer, Nachbar ebenfalls | 395 von 12.828 (bei Unabhängigkeit 254) |
| helle Ausreißer, Nachbar ebenfalls | 309 von 10.848 (bei Unabhängigkeit 190) |

Lesart: Es gibt einen gemeinsamen Anteil der Messfehler, er ist klein. Der
Gleichlauf ist eine Korrelation (0 = unabhängig, 1 = alles gemeinsam), und etwa 1 Prozent der
Ausreißer tritt bei beiden zugleich auf (141 und 119 mehr als bei
Unabhängigkeit). Abstand und Detektorreihe ändern daran nichts Messbares.

Ereignisse der Hauptsuche und der Aufhellungssuche (nur gezählt):

| | Zahl | allein | gemeinsam | nicht prüfbar |
| --- | --- | --- | --- | --- |
| Verdunkelungen | 88 | 52 | 0 | 36 |
| Aufhellungen | 78 | 49 | 0 | 29 |

Kein einziges Ereignis wird von den Nachbarn mitgemacht. Bei gut 40 Prozent
gibt es keinen Nachbarn, der zur selben Zeit gemessen wurde.

## B: Sammeltest

| Sterne | Läufe | dunkel | Zufall | hell | Zufall | Schieflage |
| --- | --- | --- | --- | --- | --- | --- |
| alle 24.819 | alle schwachen | 873 | 439,2 | 164 | 219,7 | 489,5 ± 30,0 |
| alle 24.819 | in drei Farben bestätigt | 459 | 111,5 | 20 | 26,5 | **354,0 ± 19,6** |
| ohne "gemeinsame" Läufe (Bedingung 2) | alle schwachen | 866 | 439,2 | 162 | 219,7 | 484,5 ± 30,0 |
| ohne "gemeinsame" Läufe (Bedingung 2) | bestätigt | 457 | 111,5 | 20 | 26,5 | **352,0 ± 19,6** |
| ohne enge Nachbarn, 21.480 Sterne (Bedingung 3) | alle schwachen | 647 | 240,5 | 94 | 137,9 | 450,4 ± 25,8 |
| ohne enge Nachbarn, 21.480 Sterne (Bedingung 3) | bestätigt | 416 | 98,6 | 15 | 18,6 | **321,0 ± 19,0** |

Von 1.037 schwachen Läufen kennzeichnet die Nachbar-Kontrolle 9 als
"gemeinsam", 621 als "allein", 407 sind nicht prüfbar.

Die Hauptzahl liegt in allen drei Fassungen bei rund 17 bis 18
Unsicherheiten über null. Im Probelauf wären damit alle drei Bedingungen des
Plans erfüllt. Das ist noch kein Ergebnis: Es fehlen 27 Prozent der Sterne,
und gültig ist erst der eigentliche Lauf.

Was die Zahl sagt: Bei den ruhigen Sternen gibt es rund viermal so viele
schwache, in drei Farben sichtbare Verdunkelungen über mehrere Besuche, wie
der Zufall erwarten lässt, im Mittel etwa eine zusätzliche je 70 Sterne. Bei
den Aufhellungen gibt es keinen Überschuss, eher etwas weniger als der Zufall.

Was die Zahl nicht sagt: die Ursache. So steht es im Plan. Meine Einschätzung,
ungeprüft: Am nächsten liegen gewöhnliche Sternflecken. Ein Stern mit
Fleckengruppen ist die meiste Zeit normal hell und zeitweise etwas dunkler,
und Flecken halten Wochen bis Monate. Das ergäbe genau dieses Bild, dunkle
Läufe ohne helles Gegenstück. Gegen einen reinen Messeffekt sprechen die
Bestätigung in drei Farben, die Nachbar-Kontrolle (nur 9 von 630 prüfbaren
Läufen gemeinsam) und Bedingung 3. Meine Vermutung vom 17. Dezember ("eher
ein Messeffekt") hat der Probelauf also nicht gestützt.

Auffällig ist der Unterschuss heller Läufe (164 gegen 219,7 erwartet). Helle
Abweichungen stehen also seltener nebeneinander als bei zufälliger
Reihenfolge. Eine Erklärung habe ich nicht. Der Plan bleibt unverändert, die
Beobachtung gehört in den Bericht.

## C: Infrarot-Vergleich

Schwellen wie am 17. Dezember (22 Mikrometer 3,0 Sigma, 12 Mikrometer 5,0
Sigma). Geladen und brauchbar: 145 mit Überschuss, 15.869 ohne, 8.805 nicht
prüfbar.

| | mit Überschuss | ohne | Zufallswahrscheinlichkeit |
| --- | --- | --- | --- |
| Sterne mit Verdunkelung (drei Farben nicht widerlegt) | 0 von 145 | 12 von 15.869 | 1,000 |
| Sterne mit Aufhellung | 0 von 145 | 9 von 15.869 | 1,000 |

Wie erwartet ohne Aussagekraft: Bei einer Rate von 12 in 15.869 wären unter
145 Sternen 0,1 zu erwarten.

Sammeltest nach Gruppen, alle schwachen Läufe: mit Überschuss 7 dunkle
(Zufall 1,6), Schieflage 5,4 ± 2,5 bei 145 Sternen, also 3,7 je 100 Sterne;
ohne Überschuss Schieflage 308,8 ± 23,1 bei 15.869 Sternen, also 1,9 je 100
Sterne. In drei Farben bestätigt: 1,8 ± 1,4 gegen 232,8 ± 15,9. Der
Unterschied liegt bei gut einer Unsicherheit und ist damit keiner.

## E: Messgenauigkeit

2,25 Millionen Einzelmessungen.

| Helligkeit G | Messungen | Streuung |
| --- | --- | --- |
| 3 | 957 | 0,84 % |
| 4 | 4.005 | 0,56 % |
| 5 | 10.958 | 0,34 % |
| 6 | 53.362 | 0,17 % |
| 7 | 208.388 | 0,17 % |
| 8 | 457.540 | 0,17 % |
| 9 | 565.638 | 0,17 % |
| 10 | 592.733 | 0,22 % |
| 11 | 341.402 | 0,28 % |
| 12 | 13.759 | 0,19 % |

- Teleskop 1: Streuung 0,187 Prozent, Teleskop 2: 0,207 Prozent. Mittelwerte
  gleich auf 0,001 Prozent.
- Detektorreihen: Streuung 0,186 bis 0,215 Prozent (Reihen 1 und 2 am
  höchsten), Mittelwerte innerhalb von ±0,005 Prozent.
- Halbjahre: Mittelwerte je Teleskop innerhalb von ±0,01 Prozent. Eine Drift
  der Messungen über die Jahre ist damit um mehr als das Zehnfache kleiner
  als die Trendschwelle von 0,2 Prozent pro Jahr.

## Offen

- Der eigentliche Lauf, sobald alle 40.805 Sterne geladen sind (Stand heute
  Morgen: Rest etwa 17 Stunden Ladezeit).
- Gaia-Teil des Prüfpakets testen.
- Bögen für die nur aus Kurzfassungen bekannten Arbeiten.
- Vorschlag, nicht beschlossen: Als gekennzeichnete Zusatzprüfung außerhalb
  der festgeschriebenen Pläne ließe sich nachsehen, ob der Überschuss dunkler
  Läufe bei den Sternen sitzt, die der DR4-Katalog als rotierend mit Flecken
  führt. Das würde die Flecken-Erklärung stützen oder schwächen.
