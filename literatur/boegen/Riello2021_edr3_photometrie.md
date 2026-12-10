# Riello u. a. 2021: Gaia Early Data Release 3: Photometric content and validation

- Quelle: arXiv:2012.01916, Zeitschrift im arXiv-Text nicht geprüft
- Gelesen: 2026-12-10, Volltext (HTML), nur in Teilen: Abschnitte 4.3 bis 4.6 (Auszüge), 8.3, 9.3 und Anhang C.1. Ersatz für die noch nicht erschienene DR4-Arbeit zur Photometrie (Evans u. a. 2026)
- Art: Methode

## Was die Arbeit zeigt
Die Arbeit beschreibt, wie die Gaia-Helligkeiten des Vorgänger-Datensatzes (EDR3, 34 Monate) geeicht wurden. Für uns zählen vier Punkte. Erstens: Sterne heller als etwa G = 13 bekommen zweidimensionale Messfenster, und bei sehr hellen Sternen wird die Belichtung durch "Gates" verkürzt, damit der Detektor nicht überläuft; jede solche Einstellung wird getrennt geeicht, die kurzen Gates sind wegen weniger Messungen am schwierigsten. Zweitens: An den Grenzen der Fensterklassen (G = 13 und 16) können kleine Sprünge entstehen. Drittens: Fehlt bei der Bildauswertung die Farbe des Sterns, wird ein Standardwert benutzt; das verfälscht die G-Helligkeit je nach Farbe, Detektor und Blickfeld, aber für G unter 13 ist laut Arbeit keine Korrektur nötig. Viertens: Sättigung betrifft die Mittelwerte bei G unter 8.

## Wie belastbar
Urteil: hoch für EDR3, begrenzt übertragbar auf DR4. Begutachtete Standardarbeit der Photometrie-Gruppe. DR4 hat neue Eichungen und neue Fehler (Eichfehler der "sekundären" Quellen in BP/RP), die hier nicht stehen. Ich habe nur die genannten Teile gelesen.

## Was das für uns bedeutet
Unsere Sterne (G etwa 6 bis 13) liegen genau im Bereich der Gates und der zweidimensionalen Fenster. Ein Wechsel der Einstellung zwischen zwei Besuchen ist ein natürlicher Verdächtiger für scheinbare Sprünge von einigen Tausendstel. Wir sollten je Durchgang festhalten, welches Fenster und welche Farbannahme galt (Bits in transit_acq_flags und transit_proc_flags), und Ereignisse verwerfen, die mit einem Wechsel zusammenfallen. Die Mischungsgröße beta (Anteil gemischter BP/RP-Durchgänge, Vorschlag höchstens 0,1) übernehmen wir als Filter für die Farbe.

## Verknüpfungen
- wird verwendet von Holl u. a. 2023, Distefano u. a. 2026 (Flares) und Fabricius 2026 (Überschussfaktor C*)
- Nachfolger für DR4: Evans u. a. 2026 (noch nicht erschienen)

## Geprüfte Zahlen
- Quellen mit G <= 13,5 erhalten normalerweise ein 2D-Fenster und Gates (Abschnitt 4.3)
- Fensterklassen-Grenzen bei G = 13 und 16 (Abschnitt 4.6)
- Eichung der Detektorantwort besser als 1 mmag (Abschnitt 4.5); Gesamt-Eichfaktor stabil unter 1 mmag (Abschnitt 4.6)
- Standardfarbe: Korrektur nur für 13 < G < 16 und G > 16 nötig, "no correction is needed for G < 13" (Abschnitt 8.3)
- Sättigungskorrektur für G gültig bei 2,0 < G < 8 (Anhang C.1, Gleichung 24)
- kleine Stufe in BP bei G etwa 10,8 (Abschnitt 6 oder 7, nach dem Abschnitt zum Flussüberschuss)
- Mischungsanteil beta <= 0,1 als Beispielgrenze (Abschnitt 9.3)
