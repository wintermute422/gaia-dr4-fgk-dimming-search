# Zweite Nachprüfung eingearbeitet: was die tiefen Besuche der elf Sterne sind

22. Dezember 2026, abends. Alles in diesem Eintrag ist nachträglich (post hoc).
Die festgeschriebenen Pläne, Schwellen und Programme sind unverändert.

> Berichtigt am 22.12.2026, 21:51 Uhr MEZ: Das Urteil über den Stern
> 3224016964521247616 ("nicht bestätigt, vermutlich Messfehler", Punkt N-2)
> ist zurückgenommen. Siehe den Nachtrag am Ende und den Eintrag
> `2026-12-22_dritte_nachpruefung_rotationsphase.md`.

## Kurzfassung

- Der Gutachter hat den Bau von 16:25 Uhr nachgeprüft. Die sechs Restpunkte
  R-1 bis R-6 stehen richtig. Er nennt fünf neue Punkte, N-1 bis N-5, alle zu
  den elf "zu unruhigen" Sternen mit tiefen Besuchen. Ich habe alle fünf mit
  einem eigenen Programm nachgerechnet. Alle fünf treffen zu.
- N-1: Die elf Fälle sind nicht eine Art von Ereignis. Vier Sterne waren über
  Monate dunkler. Fünf erreichen 10 % nur in den Minima ihrer Rotation. Einer
  lässt sich nicht zuordnen. Einer ist nicht bestätigt.
- N-2: Bei Stern 3224016964521247616 zeigen ASAS-SN und NEOWISE den Stern
  normal hell, während Gaia ihn in drei Besuchen Anfang 2015 um 10 bis 11,5 %
  zu dunkel hat. Ich habe das zusätzlich am Begleiter gegengeprüft (Abschnitt
  3). Vermutlich ist es ein Messfehler der frühen Gaia-Photometrie. Die
  Ursache kenne ich nicht.
- Die Folge reicht über diesen Stern hinaus: Ein frühes Ereignis kann alle
  inneren Prüfungen des Papers bestehen (drei Farben mit Fleckenfarbe, DR3
  gleich, Nachbar in denselben Durchgängen unauffällig) und trotzdem in
  unabhängigen Daten fehlen. Von den fünf frühen unter den 13 Kandidaten ist
  nur Kandidat 13 unabhängig bestätigt (NEOWISE). Die Kandidaten 2, 9, 10 und
  11 sind es nicht.
- Das Gegenstück gibt es auch: Ein zweiter der elf Sterne hat seine tiefen
  Besuche in denselben Wochen. Bei ihm stützt ASAS-SN die Gaia-Messung
  (Abschnitt 4).
- Eine eigene Zwischenaussage habe ich beim Gegenlesen berichtigt: Der
  Unterschied zwischen Gaia und ASAS-SN im Herbst 2014 lässt sich keinem der
  beiden zuschreiben (Abschnitt 3.4).
- Mein Eintrag vom Nachmittag ist in vier Aussagen überholt (Abschnitt 8).
- Das Paper hat jetzt 24 Seiten (13 Haupttext mit Literatur, 11 Anhang), die
  Kurzfassung 297 Wörter. Bau von 19:25 Uhr MEZ.

## 1. Festlegungen der Rechnung

Programm: `code/unruhige_einordnung.py`. Alle Festlegungen sind nachträglich
und in Kenntnis der Messreihen gewählt.

- Tief heißt wie in Tabelle E.3: mehr als 10 % unter dem Normalwert in G.
- Nachbarbesuche: die übrigen Besuche innerhalb von 90 Tagen um die tiefen.
  d90 ist der Median derer, die selbst nicht tief sind.
- Klassen: M (monatelang), wenn d90 unter −6 % liegt. R (Rotationsminima),
  wenn nicht. O (offen), wenn es keine solchen Besuche gibt. U (unbestätigt)
  für den Stern aus N-2. Die Schwelle von 6 % liegt in einer Lücke: Die vier
  M-Sterne haben −8,0 bis −9,6 %, die fünf R-Sterne −4,5 bis +8,7 %. Jede
  Schwelle zwischen −4,5 und −8,0 % gibt dieselbe Einteilung.
- ASAS-SN: Lücken über 60 Tage trennen die Saisons, mindestens 12 Messungen.
  Je Saison ein Sinus, die Periode innerhalb von 5 % um die Rotationsperiode
  gesucht. Belegt nenne ich eine Welle, wenn höchstens 3 von 300
  Vertauschungen der Messwerte eine größere geben.
- Vergleich Gaia gegen ASAS-SN je Besuch: Median der Aufnahmen der
  Bezugskamera innerhalb von 20 Tagen, mindestens zwei. Nullpunkt aus den
  Besuchen nach der zweiten Enteisung des Satelliten (Tag 1979).
- NEOWISE: Steigung des Flusses bei 4,6 µm (W2) gegen G. G wird zwischen
  Nachbarbesuchen interpoliert, die höchstens 150 Tage auseinanderliegen.
- Gleiche Rotationsphase: eine ASAS-SN-Nacht höchstens 3 Tage und eine ganze
  Zahl von Umläufen (auf 0,1 genau) von einem tiefen Besuch entfernt.

Tage zählen ab dem 1. Januar 2010.

## 2. N-1: Monatelang dunkler oder Rotationsminimum?

Der Satz im Anhang E, die tiefen Zustände seien "mostly changes of the mean
brightness and not rotational minima", war für die Mehrheit falsch. Die
Spalten n und Δt der Tabelle E.3 zählen aufeinanderfolgende Besuche. Sie sagen
nicht, dass der Stern dazwischen dunkel war: Ein Stern, der mit seiner
Rotation um 10 bis 20 % schwankt, liegt bei einzelnen Besuchen mehr als 10 %
unter seinem Normalwert.

| Stern | tiefe Besuche (Tag) | d90 | Folge unter −5 % | ASAS-SN in der Saison der tiefen Besuche | größte Spanne in einem Besuch | Klasse |
|---|---|---|---|---|---|---|
| 5570338906629079936 | 7 (3375 bis 3658) | −9,6 % (4 Besuche) | 314 Tage, bis zum Ende | Saison endet 188 Tage vorher | 0,1 % | M |
| 3183414542727824896 | 11 (3177 bis 3665) | −9,2 % (1) | 665 Tage, bis zum Ende | Welle 5,4 % (102 von 300), Saisonmittel −7,8 % | 0,4 % | M |
| 4896343707641120384 | 4 (3504 bis 3671) | −9,3 % (4) | 393 Tage, bis zum Ende | kein Eintrag | keine | M |
| 864798399559046144 | 2 (3575, 3614) | −8,0 % (3) | 367 Tage, bis zum Ende | Saison endet 320 Tage vorher | 6,0 % in 20 Stunden | M |
| 1972437209282328448 | 3 (2578, 2622, 2787) | −4,5 % (9) | 67 Tage | Welle 9,0 % (0 von 300) | 3,6 % in 2 Stunden | R |
| 260856423570080384 | 3 (2818, 2858, 2960) | −3,3 % (4) | 40 Tage | Welle 14,2 % (0 von 300) | 10,8 % in 6 Stunden | R |
| 65119748682966912 | 3 (2601, 2793, 2818) | −3,0 % (3) | 159 Tage | Welle 15,2 % (0 von 300) | 0,5 % | R |
| 3402663135604113920 | 2 (1881, 1908) | +8,7 % (1) | 160 Tage | Welle 21,9 % (70 von 300, 20 Messungen) | keine | R |
| 1246567017319487104 (HIP 68549) | 2 (2601, 2614) | +6,0 % (3) | 13 Tage | Eintrag ohne Messwerte; TESS 8 bis 13 % | 7,5 % in 6 Stunden | R |
| 2580008196400260224 | 2 (3641, 3667) | keine anderen Besuche | 210 Tage, bis zum Ende | Welle 10,0 % ein Jahr vorher (0 von 300) | 0,1 % | O |
| 3224016964521247616 | 3 (1877, 1906, 1928) | keine anderen Besuche | 250 Tage | Welle 5,5 % (0 von 300), Saisonmittel +2,1 % | keine | U |

"Bis zum Ende" heißt: bis zum letzten Gaia-Besuch der Reihe im Januar 2020.

**Die vier M-Sterne** sind die der Abbildung E.2. Sie bleiben 314 bis 665
Tage ohne Unterbrechung mehr als 5 % unter dem Normalwert. NEOWISE folgt bei
allen vier der Verdunkelung im Infraroten, das ist eine unabhängige
Bestätigung. Bei 3183414542727824896 liegt auch das Saisonmittel von ASAS-SN
7,8 % tiefer, und ein TESS-Sektor fällt in den dunklen Zustand: Die Rotation
macht dort höchstens 3,4 % aus. Das sind Zustände, wie sie junge, aktive
Sterne über Jahre zeigen (Aktivitätszyklen).

**Die fünf R-Sterne** erreichen 10 % nur in Rotationsminima. Ihre
Nachbarbesuche liegen zwischen 4,5 % unter und 8,7 % über dem Normalwert. Bei
drei von ihnen belegt ASAS-SN in derselben Saison eine Welle von 9 bis 15 %.
Beim vierten (3402663135604113920) sind es 21,9 %, mit 20 Messungen nicht
belegt, zwei Saisons später 16,3 % und belegt. Der fünfte, HIP 68549, hat bei
ASAS-SN einen Eintrag (180 Epochen, V = 9,65), aber die Datenbank liefert
keine Messwerte, auch beim erneuten Abruf heute nicht; TESS zeigt 8 bis 13 %.
Bei 65119748682966912 hat ASAS-SN eine Aufnahme eine Stunde nach einem tiefen
Gaia-Besuch: −10,3 % gegen −11,2 % bei Gaia. TESS hat diese Sterne erst zwei
bis sechs Jahre nach den tiefen Besuchen beobachtet. Seine Amplituden von 2
bis 9 % messen deshalb nicht die Welle von damals.

**Der offene Fall** (2580008196400260224): Die beiden tiefen Besuche sind die
letzten der Reihe, 26,1 Tage oder 3,97 Umläufe auseinander, also in gleicher
Rotationsphase. Andere Besuche innerhalb von 90 Tagen gibt es nicht. In den
500 Tagen davor lag der Median bei −4,8 %, ein Jahr vorher zeigte ASAS-SN
eine Welle von 10 %. Rotationsminima eines Sterns, dessen Mittel etwas
gesunken war, würden also genügen. Belegen lässt es sich nicht. NEOWISE maß
19 Stunden nach dem ersten der beiden Besuche −1,7 ± 0,4 %, erwartet wären
−4,9 %. Der Gutachter zählt diesen Stern als sechsten Rotationsfall. Ich
lasse ihn offen.

## 3. N-2: der nicht bestätigte Stern

Stern: Gaia DR4 3224016964521247616 (G = 10,78). Begleiter gleicher Bewegung
in 34 Bogensekunden: 3224017823514705920.

### 3.1 Was Gaia zeigt

Drei Besuche aus je einem Durchgang am 20. Februar, 21. März und 13. April
2015 (Tage 1876,826, 1905,561 und 1928,482; berichtigt am 22.12.2026, 21:51
Uhr: zuvor standen hier der 21. Februar und der 22. März, aus gerundeten
Tageszahlen gerechnet): G −10,0, −11,5 und −10,6 %. Blau 12 bis 14 %,
Rot 8 bis 10 %, das ist die Farbe von Flecken. In DR3 sind die drei
Durchgänge gleich tief, und Gaias eigene Veränderlichen-Auswertung hat alle
drei verwendet. Der Begleiter liegt in denselben Durchgängen bei +1,4, +5,5
und −1,2 %.

### 3.2 Was ASAS-SN zeigt

ASAS-SN trennt die beiden Sterne. Der Eintrag am Ort des Sterns hat im Mittel
V = 11,22 (aus Gaia erwartet: Stern allein 11,19, beide zusammen 10,39), der
am Ort des Begleiters 11,06 (erwartet 11,10). Das war beim Einbau am
Nachmittag meine offene Frage: ob ASAS-SN überhaupt den Stern misst. Es misst
ihn. Beide Messreihen haben dieselben 216 Aufnahmen. Die Kameras "ba" (162
Aufnahmen) und "be" (54) geben verschiedene Flussverhältnisse der beiden
Sterne (0,863 und 0,954). Ich verwende deshalb nur Kamera "ba".

Gaia minus ASAS-SN je Besuch, in Prozentpunkten, Nullpunkt aus den 13
späteren gemeinsamen Besuchen:

| Tag | Gaia Stern | Gaia Begleiter | ASAS-SN Stern | ASAS-SN Begleiter | Aufnahmen | Unterschied Stern | Unterschied Begleiter | Unterschied im Verhältnis |
|---|---|---|---|---|---|---|---|---|
| 1718 | −5,0 | +0,5 | +1,3 | +5,2 | 13 | −6,4 | −6,4 | −0,1 |
| 1752 | −3,2 | +0,7 | +6,8 | +3,4 | 3 | −10,2 | −4,3 | −1,4 |
| 1877 (tief) | −10,0 | +1,4 | +0,1 | −2,0 | 4 | −10,4 | +1,8 | −11,6 |
| 1906 (tief) | −11,5 | +5,5 | +4,5 | −2,3 | 3 | −16,2 | +6,1 | −21,1 |
| 13 spätere | | | | | | höchstens 3,7 (Streuung 1,8) | höchstens 6,5 (Streuung 3,5) | höchstens 5,6 (Streuung 2,9) |

Das Verhältnis Stern zu Begleiter ist die schärfere Probe: Beide Sterne
stehen in denselben Gaia-Durchgängen und in denselben ASAS-SN-Aufnahmen. Ein
Fehler des Nullpunkts einer der beiden Durchmusterungen fällt heraus. In den
beiden prüfbaren tiefen Besuchen hat Gaia das Verhältnis um 12 und 21 %
kleiner als ASAS-SN.

Der dritte tiefe Besuch (Tag 1928) ist nicht prüfbar: Die nächste Aufnahme
von ASAS-SN liegt 24 Tage davor. In der Saison der tiefen Besuche belegt
ASAS-SN eine Welle von 5,5 % mit 3,18 Tagen. Sie sagt für die drei Besuche
−2,7, −2,7 und −0,3 % voraus, nicht −10 bis −11,5 %.

### 3.3 Was NEOWISE zeigt

Mit den sieben Epochen nach Tag 1979 folgt W2 dem Gaia-Licht mit der Steigung
0,37 ± 0,04 (Korrelation 0,97). Das ist der Wert, den Flecken erwarten
lassen. Mit allen neun Epochen sind es nur 0,20 ± 0,06, weil die beiden
frühen Epochen nicht mitgehen:

| NEOWISE-Epoche | Gaia G dort | W2 erwartet | W2 gemessen | Abstand |
|---|---|---|---|---|
| Tag 1724 (21. September 2014) | −4,7 % | −1,8 % | +0,0 ± 0,2 % | 3,4 Standardabweichungen |
| Tag 1892 (8. März 2015) | −10,8 % | −4,1 % | −0,6 ± 0,5 % | 4,2 Standardabweichungen |

Die zweite Epoche liegt zwischen dem ersten und dem zweiten tiefen Besuch.

### 3.4 Der Herbst 2014: eine berichtigte Zwischenaussage

Bei den beiden früheren Besuchen (Tage 1718 und 1752) ist Gaia gegenüber
ASAS-SN für den Stern um 6 bis 10 % und für den Begleiter um 4 bis 6 % zu
dunkel, das Verhältnis der beiden stimmt auf 1,4 % überein. Ein Unterschied,
den beide Sterne teilen, gehört zu einer der Durchmusterungen und nicht zum
Stern.

Ich hatte zunächst geschrieben, NEOWISE lege nahe, dass er an Gaia liegt.
Beim Gegenlesen habe ich das an den Kandidaten geprüft
(`code/kandidaten_asassn_genauigkeit.py`) und zurückgenommen. In den letzten
vier Monaten 2014 haben ASAS-SN und Gaia drei Kandidaten gemeinsam
beobachtet:

| Kandidat | V | ASAS-SN gegen seinen Median | Gaia gegen den Normalwert |
|---|---|---|---|
| 2 | 11,1 | +5,2 bis +6,5 % | −1,6 bis −0,1 % |
| 5 | 10,2 | −5,5 bis −5,1 % | 0,0 bis +0,3 % |
| 8 | 10,3 | +7,2 bis +7,8 % | −0,2 bis +0,3 % |

ASAS-SN weicht also bei so hellen Sternen in genau diesen Monaten um 5 bis
8 % ab, während Gaia nichts zeigt. Sein Nullpunkt ist von Saison zu Saison in
dieser Größe unsicher. Dagegen steht NEOWISE mit 3,4 Standardabweichungen
(Tabelle oben). Die Daten entscheiden nicht, wem der Unterschied im Herbst
2014 gehört. So steht es jetzt im Paper. Das Verhältnis der beiden Sterne in
den tiefen Besuchen hängt von diesen Nullpunkten nicht ab.

### 3.5 Perioden

ASAS-SN zeigt am Ort des Sterns in zwei von vier Saisons eine belegte Welle
mit 3,18 und 3,21 Tagen (eine dritte Saison liegt mit 2 bis 6 von 300
Vertauschungen, je nach Lauf des Zufallstests, an der Grenze; ich zähle sie
nicht). Am Ort des Begleiters
sind es in allen vier Saisons 3,10 bis 3,15 Tage. Der VSX-Eintrag (3,15 Tage)
liegt am Ort des Begleiters. Bei den 2,88 Tagen, die Gaia für den Stern
angibt, zeigt ASAS-SN höchstens 2,1 %. In Tabelle E.3 steht jetzt 3,2 Tage
aus ASAS-SN, mit Fußnote.

### 3.6 Urteil

Zwei unabhängige Instrumente haben den Stern bei den ersten beiden der drei
tiefen Besuche normal hell, Gaia hat ihn ein Zehntel zu dunkel. Die drei
Besuche sind vermutlich ein Messfehler. Die Ursache kenne ich nicht. Im
Paper steht "probably instrumental, from a cause that I do not know". Der
Stern bleibt in Tabelle E.3, gekennzeichnet mit U.

## 4. Der zweite Stern mit tiefen Besuchen Anfang 2015

Das stand nicht im Bericht des Gutachters, folgt aber aus N-2: Auch
3402663135604113920 hat seine beiden tiefen Besuche in diesen Wochen (Tage
1881 und 1908, je ein Durchgang, −13,5 und −13,8 %). Ich habe ihn deshalb
gleich geprüft. Hier stimmen die unabhängigen Daten mit Gaia überein:

- ASAS-SN hat den Stern 1,24 Tage oder 2,97 Umläufe vor dem zweiten tiefen
  Besuch 19,9 % unter seinem Median (13,6 % unter dem der Saison). Die
  Periode ist 0,418 Tage.
- NEOWISE gibt mit allen elf Epochen und mit den neun nach Tag 1979 dieselbe
  Steigung, 0,16 ± 0,02. Die beiden frühen Epochen liegen 1,6 und 0,5
  Standardabweichungen neben der Geraden.

Die frühe Zeit ist also nicht durchweg falsch. Beides steht im Paper (Anhang
E, ein Halbsatz in 4.3).

Nächte gleicher Phase gibt es noch bei zwei R-Sternen: bei
260856423570080384 hat ASAS-SN 3,98 Umläufe vor einem tiefen Besuch −11,2 %
(Gaia −10,8 %), bei 1972437209282328448 2,02 Umläufe vorher −5,9 % (Gaia
−10,1 %). Beim zweiten misst ASAS-SN das Paar von 8,6 Bogensekunden zusammen,
der Wert ist deshalb verdünnt und weder Bestätigung noch Widerspruch.

## 5. Wie genau ASAS-SN die Kandidaten prüfen kann

Aus derselben Rechnung (`code/kandidaten_asassn_genauigkeit.py`): Für acht
der 13 Kandidaten gibt es Messreihen von ASAS-SN. Der Unterschied Gaia minus
ASAS-SN streut von Besuch zu Besuch:

| Kandidat | V | Streuung | größter Betrag |
|---|---|---|---|
| 1 | 9,06 | 3,4 % | 5,8 % |
| 2 | 11,08 | 5,8 % | 15,0 % |
| 3 | 11,44 | 0,9 % | 2,1 % |
| 4 | 10,53 | 3,0 % | 6,6 % |
| 5 | 10,16 | 3,3 % | 5,9 % |
| 7 | 11,10 | 2,5 % | 5,7 % |
| 8 | 10,25 | 4,2 % | 8,5 % |
| 9 | 9,62 | 3,0 % | 6,5 % |

Die Ereignisse dieser Kandidaten sind 2,5 bis 3,3 % tief. Nur bei Kandidat 3
ist ASAS-SN genau genug, das stand schon im Paper. Der Satz dort, die anderen
seien "too bright", war als Grund ungenau (die Kandidaten 2 und 7 sind mit
V = 11,1 kaum heller als Kandidat 3). Er nennt jetzt die Streuung. Für die
frühen Kandidaten 2 und 9 heißt das: ASAS-SN kann sie weder bestätigen noch
widerlegen. Kandidat 10 hat einen Eintrag ohne Messwerte, 11 und 13 haben
keinen.

## 6. N-3 bis N-5

- **N-3.** 3402663135604113920 hat W2/G = 0,16 ± 0,02. Schwarzkörper-Flecken,
  200 bis 1000 K kühler als die Photosphären der elf Sterne (4800 bis
  5900 K), geben 0,30 bis 0,39. Der Stern liegt bei der Hälfte, 6
  Standardfehler unter der unteren Vorhersage. Der Satz "None requires an
  explanation other than starspots" verdeckte das. Zwei mögliche Gründe
  stehen jetzt im Paper: Der Stern (Periode 0,42 Tage, veränderliche
  Radialgeschwindigkeit) ändert sich zwischen den Gaia-Besuchen, das drückt
  eine Steigung gegen interpolierte Werte; und das Licht eines kühleren engen
  Begleiters würde sie weiter senken. Das Infrarot bestätigt oder widerlegt
  Flecken bei diesem Stern nicht. Von den übrigen neun bestätigten Sternen
  haben sechs 0,25 bis 0,39, bei dreien ist die Steigung nicht signifikant.
- **N-4.** HIP 68549 ist im VSX als bedeckender RS-CVn-Stern mit 3,67 Tagen
  geführt. TESS (Sektoren 23 und 50) zeigt eine glatte Welle von 8 bis 13 %
  mit 1,83 Tagen, der halben VSX-Periode, und nach deren Abzug keine
  wiederkehrende Senke tiefer als 1 %. Die Lichtkurven sind um die 39 %
  Fremdlicht in der Blende bereinigt. Im Paper steht jetzt "listed as an
  eclipsing RS CVn system", nicht mehr "eclipsing".
- **N-5.** (1) Röntgenquellen: sechs Sterne liegen innerhalb von 10
  Bogensekunden einer ROSAT-Quelle, zwei weitere in 16 und 26, bei zwei
  Paaren liegt die Quelle näher am Begleiter. "Ten X-ray sources" war zu
  fest. (2) "All very active": Neun der zehn sind nach chromosphärischem
  Index oder Röntgenquelle sehr aktiv, der zehnte (1972437209282328448) hat
  keinen eigenen Beleg. (3) Gaias Periodentabelle hat Perioden für acht der
  elf; vier stimmen auf 6 % mit TESS überein, vier nicht. (4) "Young or
  members of close binaries" verallgemeinerte: Hinweise darauf gibt es bei
  sechs der zehn. (5) Die Rötung in K−W3 ist nichts Besonderes der elf: Von
  242 anderen ausgeschlossenen Sternen liegen 89 % über dem Median der
  Vergleichssterne. Die kinematische Vergleichsgruppe ist nicht auf ruhige
  Radialgeschwindigkeit beschränkt, das steht jetzt da. Ein fünfter Stern
  (3183414542727824896) hat die Geschwindigkeit von AB Doradus (1,8 km/s),
  liegt aber mit 4,0 Streuungen knapp außerhalb der Ortsgrenze.

## 7. Wo ich vom Bericht des Gutachters abweiche

- 2580008196400260224 zähle ich nicht als sechsten Rotationsfall, sondern als
  offen (Abschnitt 2).
- Bei 3402663135604113920 ist die Welle von ASAS-SN in der Saison der tiefen
  Besuche in meinem Test nicht belegt (70 von 300 Vertauschungen). Der
  Gutachter nennt 19,7 % und 1 von 300. Die Nacht gleicher Phase (Abschnitt
  4) hängt nicht an diesem Test.
- NEOWISE widerspricht bei mir mit 3,4 und 4,2 Standardabweichungen, nicht
  mit 5. Die Steigung ohne die frühen Epochen ist 0,37 ± 0,04 (Gutachter:
  0,38 ± 0,04).
- "ASAS-SN zeigt ihn im Frühjahr 2015 normal hell" gilt für die ersten beiden
  tiefen Besuche. Der dritte ist von ASAS-SN und NEOWISE nicht gedeckt. In
  der Saison gibt es eine Nacht bei −6,5 % (die erste, Tag 1679), die
  anderen 54 liegen bei −3,2 % oder höher.
- Neu gegenüber dem Bericht: die Gegenprobe mit dem Begleiter (3.2), der
  Befund zum Herbst 2014 (3.4), der zweite frühe Stern (4) und die
  Genauigkeit von ASAS-SN bei den Kandidaten (5).

## 8. Was mein Eintrag vom Nachmittag jetzt falsch sagt

Der Eintrag `2026-12-22_nachpruefung_und_einbau_der_elf.md` ist in diesen
Aussagen überholt (dort steht ein Hinweis):

1. "Keiner der elf Sterne braucht eine andere Erklärung als Sternflecken."
   Das gilt für zehn. Der elfte ist vermutlich ein Messfehler.
2. Die tiefen Zustände seien überwiegend Änderungen der mittleren Helligkeit.
   Das gilt für vier der elf.
3. Die Periode von 3224016964521247616 sei 2,88 Tage (Gaia). ASAS-SN zeigt am
   Ort des Sterns 3,2 Tage und bei 2,88 Tagen nichts.
4. Die Begleiter-Probe ("zwei Begleiter verdunkeln in den fünf tiefen
   Besuchen nicht mit") schließe einen Messfehler aus. Sie schließt nur einen
   Fehler aus, den alle Sterne eines Durchgangs teilen. Drei der fünf Besuche
   sind die des unbestätigten Sterns.

## 9. Was sich im Paper geändert hat

- Kurzfassung: die elf Fälle nach Art aufgeteilt; Kandidat 13 "alone among
  five early events" von NEOWISE bestätigt. 297 Wörter.
- Abschnitt 3: ASAS-SN ist für die Kandidaten zu ungenau, nicht "too bright".
- 4.2: Die Echtheit von Kandidat 13 ruht auf NEOWISE, nicht auf DR3, der
  glatten Erholung oder dem Begleiter.
- 4.3: Vier der fünf frühen Kandidaten ohne unabhängige Bestätigung.
- 4.7, 5.2, Schlusspunkte 3, 4 und 7: die vier Arten; "probably
  instrumental"; Warnung vor frühen Ereignissen mit diesem Beispiel.
- Anhang A, Punkt 9: die Festlegungen aus Abschnitt 1 als post hoc. Die drei
  zuletzt getroffenen (Nächte gleicher Phase, NEOWISE mit und ohne die frühen
  Epochen, Vergleich der Kandidaten mit ASAS-SN samt dem Fenster der letzten
  vier Monate 2014) habe ich um 19:25 Uhr nachgetragen. Der Bau von 19:14 Uhr
  nannte sie dort noch nicht; sonst sind beide Fassungen gleich.
- Anhang D: Streuung des Vergleichs mit ASAS-SN bei den Kandidaten.
- Anhang E: Tabelle E.3 mit den neuen Spalten d90, A (Welle bei ASAS-SN) und
  der Klasse; Fußnoten zu Periode, W2/G und HIP 68549. Die Unterschrift der
  Abbildung E.2 sagt, dass sie die vier monatelang dunklen Sterne zeigt.
  Neue Absätze zu den Klassen und zum unbestätigten Stern.

Geprüft nach dem letzten Bau: 24 Seiten, keine LaTeX-Warnung, keine
überlaufende Zeile, kein offener Verweis; `zahlen.py` läuft mit allen
Prüfbedingungen durch.

## 10. Grenzen und nicht Geprüftes

- Die Ursache der drei zu dunklen Durchgänge kenne ich nicht. Ich habe keine
  Angaben zu den einzelnen Durchgängen jenseits dessen geprüft, was die
  festgeschriebene Kette verwendet.
- Der dritte tiefe Besuch des unbestätigten Sterns ist durch nichts
  Unabhängiges gedeckt. Dass er wie die beiden anderen ein Fehler ist, ist
  ein Schluss, keine Messung.
- NEOWISE für den Begleiter habe ich nicht abgerufen.
- ASAS-SN selbst ist bei diesen Helligkeiten nicht fehlerfrei: Die erste
  Saison des Sterns (8 Aufnahmen, vor Beginn der Gaia-Reihe) liegt 13,9 %
  über den späteren. Der Vergleich in 3.2 stützt sich deshalb auf das
  Verhältnis der beiden Sterne und auf die 13 späteren Besuche als Maß.
- Wie häufig solche Fehler in den frühen Daten sind, weiß ich nicht. Geprüft
  sind zwei Sterne mit tiefen frühen Besuchen: einer widerlegt, einer
  gestützt. Die übrigen 249 ausgeschlossenen Sterne und die frühen Besuche
  der Stichprobe habe ich nicht gegen ASAS-SN geprüft.
- Die Kandidaten 2, 9, 10 und 11 bleiben ohne unabhängige Bestätigung
  (Abschnitt 5).
- Die Klassengrenze ist nachträglich gewählt. Der offene Fall lässt sich mit
  den vorhandenen Daten nicht entscheiden.
- TESS hat die R-Sterne erst Jahre später beobachtet.
- Weiter ungeprüft: Spektren, Lithium, Literatur zu den einzelnen Sternen
  (SIMBAD war nicht erreichbar).
- Der Gutachter liest diese Änderungen noch gegen.

## 11. Dateien

- `paper/`: `main.tex`, `main.pdf`, `numbers.tex`, `zahlen.py`, `zahlen.log`,
  `tab/toovariable.tex`, `README.md`.
- `code/unruhige_einordnung.py` (N-1 bis N-4, Abschnitte 2 bis 4 und 6),
  `code/kandidaten_asassn_genauigkeit.py` (Abschnitte 3.4 und 5).
- `ergebnisse/unruhige/`: `einordnung.csv` (je Stern),
  `einordnung_saisons.csv` (ASAS-SN je Saison), `einordnung_3224.csv` (Gaia
  gegen ASAS-SN je Besuch für Stern, Begleiter und Verhältnis),
  `einordnung_zahlen.csv`, `einordnung.log`.
- `ergebnisse/gutachten/`: `kandidaten_asassn_genauigkeit.csv`,
  `kandidaten_asassn_genauigkeit_besuche.csv`, `.log`.
- Nicht im Archiv, weil fremde Messreihen: `daten/unruhige/asassn/` (neu
  darin die Messreihe des Begleiters, mit `--abruf` anonym geholt),
  `daten/unruhige/neowise/`, `daten/unruhige/tess/`.
- Bericht des Gutachters: `gutachten/2026-12-22_nachpruefung.md`, Abschnitt
  10; meine Antwort: `gutachten/antwort_auf_gutachten.md`, Abschnitt 11
  (beide nicht im Archiv).

## Nachtrag vom 22.12.2026, 21:51 Uhr MEZ

Die dritte Nachprüfung hat das Urteil dieses Eintrags über den Stern
3224016964521247616 überholt. Der Eintrag
`2026-12-22_dritte_nachpruefung_rotationsphase.md` geht diesem vor:

1. "Nicht bestätigt, vermutlich ein Messfehler der frühen Gaia-Photometrie"
   (Kurzfassung, Abschnitt 3) nehme ich zurück. Der Vergleich in Abschnitt 3
   rechnet die Rotationsphase nicht ein. Die zwei tiefen Durchgänge, die
   ASAS-SN abdeckt, liegen im Minimum einer Rotationswelle von 9 bis 13 %,
   die ASAS-SN-Nächte in ihrer Nähe in anderen Phasen. Mit Phase bleiben 3
   bis 6 % Unterschied zwischen Gaia und ASAS-SN, und NEOWISE entscheidet
   nicht. Der Stern ist offen (Klasse O); die Zählung ist vier monatelang,
   fünf Rotationsminima, zwei offen.
2. Mein Zusatz, das Verhältnis Stern zu Begleiter weiche um 12 und 21 % ab
   und hänge nicht an Nullpunkten, verschärfte den Fehler: Der Begleiter
   wurde von Gaia nahe seinem Maximum und von ASAS-SN nahe seinem Minimum
   gemessen.
3. Die Folgerung, ein frühes Ereignis könne nachweislich falsch sein, obwohl
   es alle inneren Prüfungen besteht, hat kein Beispiel mehr. Dass vier der
   fünf frühen Kandidaten keine unabhängige Bestätigung haben, bleibt.
4. Die Welle von 3402663135604113920 in der Saison der tiefen Besuche ist mit
   der geänderten Prüfgröße belegt (0 von 300 statt 70 von 300).
5. Die Kalendertage in Abschnitt 3.1 sind oben berichtigt.

Das Paper (Bau 21:51 Uhr MEZ) ist entsprechend geändert.

## Nachtrag vom 22.12.2026, 23:10 Uhr MEZ

"Drei Besuche aus je einem Durchgang" (Abschnitt 3) stimmt nicht: Der Besuch
vom 20. Februar 2015 besteht aus zwei Durchgängen durch die beiden
Gesichtsfelder im Abstand von 1,78 Stunden, beide rund 10 % tief in G. Die
Reinigung hatte den ersten verworfen, weil RP nicht zu G passt.

Maßgeblich ist der Eintrag
`2026-12-22_fremdes_gutachten_und_vierte_nachpruefung.md`.
