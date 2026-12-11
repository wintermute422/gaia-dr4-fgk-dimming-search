# Regel für Einzelmessungen (Schritt 1 des Analyseplans)

**Stand: festgeschrieben am 11. Dezember 2026 von Christian O. Menz, in der Fassung mit Passprobe (G1 bis G7). An den Zahlen wird nichts mehr geändert.** Das Programm dazu ist `code/reinigung.py`.

Der Analyseplan nennt als ersten Filterschritt "Messungen mit Warnhinweisen".
Dieses Blatt legt fest, welche Hinweise gemeint sind. Die Suchregeln selbst
(Analyseplan, Zusatzplan) bleiben unverändert.

## Worauf die Regel beruht

1. **Wortlaut der Gaia-Dokumentation**, Datenmodell DR4, Tabelle
   `epoch_photometry` (Abschnitt 25.12.1, Stand 30. November 2026). Die
   Bedeutung jedes Hinweises ist dort nachgelesen, nicht mehr aus zweiter Hand.
2. **Auszählung an 7.060 geladenen Sternen der Stichprobe** (641.190
   Durchgänge), nur Sammelzahlen, kein Einzelstern angesehen. Programm:
   `code/flag_statistik.py`.

Ein Hinweis kommt nur in die Regel, wenn beides gilt:
- Er beschreibt laut Dokumentation eine Störung der Messung, die eine echte
  Helligkeitsänderung des Sterns nicht auslösen kann.
- Messungen mit diesem Hinweis sind in den Daten deutlich häufiger Ausreißer.

"Ausreißer" heißt hier: eine Einzelmessung, die mehr als 2 Prozent und mehr
als das Fünffache der üblichen Schwankung vom Normalwert des Sterns abweicht.
Über alle Messungen sind das 0,63 Prozent (dunkler) und 0,57 Prozent (heller).

## Die Regel

**Eine G-Messung zählt nicht, wenn eines davon zutrifft:**

| Nr. | Bedingung | Bedeutung laut Dokumentation | Anteil der Messungen | Ausreißer dunkel / hell |
| --- | --- | --- | --- | --- |
| G1 | kein G-Wert oder `g_n_obs` unter 8 | weniger als 8 der 9 Detektoren haben beigetragen | 1,1 % | 6 bis 36 % / 3 bis 10 % |
| G2 | `transit_proc_flags`, Bits 0 bis 3, ungleich 4 | nicht die übliche Bildauswertung | 0,5 % | 12,6 % / 7,6 % |
| G3 | `transit_proc_flags`, Bit 7 oder Bit 10 | Sternfarbe fehlte oder war zweifelhaft, Ersatzfarbe benutzt | 3,7 % | 3,2 % / 7,7 % |
| G4 | `transit_proc_flags`, Bit 11, 12, 14 oder 15 | tote Pixelspalten, auffällig niedrige Werte, Problem bei der Lagebestimmung des Bildes oder des Satelliten | 0,01 % | 44 % / 13 % (Bit 12) |
| G5 | `phot_ccd_proc_flags` eines der neun G-Detektoren, Bit 1, 4, 5 oder 8 | vorhergesagte Position verfehlt, Eichung ersetzt oder gescheitert, Satellitenereignis | 1,6 % | 6,6 % / 1,4 % (Bit 1) |
| G6 | `transit_acq_flags`, Bit 6 nicht gesetzt | nicht das übliche Messfenster heller Sterne | 0,01 % | 43 % / 7 % |

**Eine BP-Messung (blau) zählt nicht**, wenn der Wert fehlt, das Fenster fehlt
oder abgeschnitten ist (`transit_acq_flags` Bit 3 oder 1), der BP-Detektor
einen der Hinweise 1, 3, 4, 5, 8 oder 13 trägt oder `xp_ccd_info_flags`
für BP ungleich 0 ist (Sättigung, heiße Spalte). **Für RP (rot) gilt dasselbe**
mit Bit 2 oder 0 und dem RP-Detektor.

**Passprobe (G7).** Blau plus Rot müssen zum Gesamtlicht passen. Für jeden
Durchgang mit allen drei Werten wird (BP + RP) / G mit dem Normalwert des
Sterns verglichen. Weicht das Verhältnis um mehr als 1 Prozent und mehr als
das Fünffache seiner üblichen Schwankung ab, zählt der ganze Durchgang nicht.
Das betrifft 4,2 Prozent der Durchgänge; darunter sind 6,4 Prozent dunkle und
7,0 Prozent helle Ausreißer. Die übliche Schwankung des Verhältnisses liegt
bei 0,2 Prozent. Eine echte Verdunkelung, ob grau oder durch Staub, ändert
dieses Verhältnis fast nicht, weil G ungefähr die Summe aus Blau und Rot ist.

## Was bewusst nicht in der Regel steht

- **"Vom Gaia-Team als Ausreißer verworfen"** (`phot_ccd_proc_flags` Bit 6 und
  Bit 7) und die Liste `vari_epoch_flags`. Diese Hinweise entstehen, wenn eine
  Messung vom Mittel des Sterns abweicht. Eine echte Verdunkelung würde sie
  selbst auslösen. Sie zu benutzen hieße, das Gesuchte wegzufiltern. Wir
  führen sie später nur als Begleitangabe bei Kandidaten.
- **Hinweise, die fast immer oder nie gesetzt sind** und deshalb nichts
  unterscheiden: `transit_proc_flags` Bit 9 (100 Prozent) und Bit 13
  ("auffällig hohe Werte", 99,8 Prozent, bei hellen Sternen offenbar der
  Normalfall), die Streulicht- und Untergrundkorrekturen bei BP und RP.
- **"Keine Eichung für einen Detektor"** (Bit 3 bei G, 5,8 Prozent): Die
  Ausreißerrate ist dort nicht erhöht (0,72 Prozent), der Mittelwert kommt
  aus den übrigen Detektoren.

## Wirkung (7.060 Sterne, nur Sammelzahlen)

| | ohne Regel | G1 bis G6 | G1 bis G7 (mit Passprobe) |
| --- | --- | --- | --- |
| G-Messungen, die zählen | 99,9 % | 94,6 % | 91,1 % |
| Besuche je Stern (Median) | 37 | 36 | 36 |
| übliche Schwankung (Median) | 0,173 % | 0,161 % | 0,160 % |
| brauchbare Sterne (mindestens 30 Besuche, ruhig) | 6.322 | 6.073 | 5.909 |
| Ausreißer unter den zählenden Messungen, dunkel / hell | 0,63 % / 0,57 % | 0,41 % / 0,27 % | 0,28 % / 0,15 % |
| Sterne, bei denen die Hauptregel anschlägt | 43 | 27 | 23 |
| Sterne, bei denen die Aufhellungsregel anschlägt | 55 | 15 | 7 |

Die Regel kostet 9 Prozent der Messungen und 6,5 Prozent der brauchbaren
Sterne. Sie entfernt 60 Prozent der dunklen und 77 Prozent der hellen
Ausreißer.

**Der größte Einzelposten ist G3.** Der Farbhinweis hängt am Stern, nicht an
der einzelnen Messung: 4,6 Prozent der Sterne tragen ihn bei mehr als der
Hälfte ihrer Durchgänge, die übrigen nie. Diese Sterne fallen mit der Regel
ganz aus der Suche. Sie werden im Paper als eigene Gruppe "nicht prüfbar"
gezählt, nicht verschwiegen.

**Trefferquote (nachgemessen am 11. Dezember, nach dem Festschreiben).**
Im Einsetz-Test an 360 Probesternen wird das künstliche Ereignis zuerst
eingesetzt und dann die Regel angewendet, wie im eigentlichen Lauf
(`python test_zusatz.py --regel`).

| Suche | ohne Regel | mit Regel |
| --- | --- | --- |
| Aufhellung 3 %, 100 Tage | 45 % | 48 % |
| Aufhellung 10 %, 300 Tage | 96 % | 97 % |
| Verdunkelung grau, 3 %, 100 Tage | 45 % | 43 % |
| Verdunkelung grau, 10 %, 300 Tage | 95 % | 95 % |
| Verdunkelung staubartig, 10 %, 300 Tage | (nicht gemessen) | 96 % |
| Verdunkelung staubartig, 40 %, 100 Tage | (nicht gemessen) | 86 % (grau: 98 %) |
| Verdunkelung staubartig, 40 %, 300 Tage | (nicht gemessen) | 83 % (grau: 92 %) |
| Trend 0,2 % pro Jahr | 35 % | 37 % |
| Trend 0,5 % pro Jahr | 77 % | 79 % |
| Farbe richtig erkannt, grau 10 % | 86 % | 93 % |
| Farbe richtig erkannt, staubartig 10 % | 94 % | 95 % |
| Trendregel schlägt ohne Einsetzen an | 1 von 323 | 0 von 300 |

Im Bereich, um den es uns geht (2 bis 10 Prozent, Trends), macht die Regel
die Suche nicht blinder, und die Farbe wird etwas sicherer erkannt.

**Eine Schwäche, die erst dieser Test gezeigt hat:** Sehr tiefe staubartige
Verdunkelungen (ab etwa 20 Prozent) werden etwas seltener gefunden als graue,
bei 40 Prozent um rund 10 Prozentpunkte. Grund: Staub schwächt Blau stärker
als Rot, und bei so tiefen Ereignissen verschiebt das die Passprobe um mehr
als 1 Prozent, sodass sie einzelne Messungen mitten im Ereignis verwirft. Im
Entwurf stand, eine echte Verdunkelung ändere das Verhältnis "fast nicht".
Das stimmt bis etwa 15 Prozent Tiefe, darüber nicht mehr. Aufgefangen wird
das dadurch, dass wir die Anschläge ohne Bereinigung mitzählen und berichten
(nächster Abschnitt): Ein so tiefes Ereignis schlägt dort an.

## Wie die Regel angewendet wird

- Alle vier Suchen laufen auf den bereinigten Messreihen.
- Zusätzlich berichten wir, wie viele Sterne ohne Bereinigung angeschlagen
  hätten. Es fällt also keine Zahl unter den Tisch.
- Nach dem Festschreiben wird an der Regel nichts mehr geändert.

## Grenzen

- Die Arbeit des Gaia-Teams zur DR4-Photometrie erscheint erst 2027. Die
  Regel stützt sich auf das Datenmodell und unsere eigene Auszählung.
- Die Liste der bekannten Fehler von DR4 (ESA-Seite) habe ich nicht gelesen.
  Sie betrifft laut Datenmodell die angegebenen Messfehler, die wir nicht
  verwenden.
- Die Regel entfernt Störungen, die Gaia selbst markiert. Scheinsignale durch
  Nachbarsterne und Blickrichtung fängt erst der nächste Filterschritt ab.
- Die Schwellen (8 Detektoren, 1 Prozent und Fünffaches bei der Passprobe)
  sind an den Sammelzahlen von 7.060 Sternen gewählt, also an einem Sechstel
  der Stichprobe, ohne Blick auf einzelne Sterne.
