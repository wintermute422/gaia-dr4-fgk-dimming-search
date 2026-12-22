# Abgleich der 13 Kandidaten und des Bedeckungssterns mit dem VSX (nachträglich, post hoc)

Anlass: Gutachten vom 21.12.2026, Befund G-005 (der im Analyseplan vorgesehene Abgleich mit bekannten
Veränderlichen fehlte). Der Gutachter hatte eine VSX-Tabelle vorgelegt, deren Rohantworten nicht
gespeichert waren; hier ist sie unabhängig nachvollzogen.

Quelle: International Variable Star Index (VSX) der AAVSO, https://vsx.aavso.org.
Abfrage: Umkreissuche der Schnittstelle des VSX,
`https://vsx.aavso.org/index.php?view=api.list&ra=<Grad>&dec=<Grad>&radius=0.003&format=json`
(Radius 0,003 Grad = 10,8 Bogensekunden), je Stern eine Abfrage mit der Position aus Gaia DR4
(Epoche 2017,5). Zeit: 21. Dezember 2026, zwischen 22:20 und 22:35 UTC (23:20 bis 23:35 MEZ).
Die größte Verschiebung eines der Sterne durch Eigenbewegung zwischen den Epochen 2000 und 2017,5
beträgt 3,2 Bogensekunden (Kandidat 8), liegt also weit innerhalb des Radius.

Wie abgerufen wurde: Die Rechenumgebung des Projekts erreicht vsx.aavso.org nicht (der Host steht
nicht auf der Liste erlaubter Hosts). Die Abfragen liefen deshalb über das Seitenabruf-Werkzeug des
KI-Assistenten, das die Antwort des Dienstes liest und ihren Inhalt wiedergibt. Leere Antworten
wurden wörtlich wiedergegeben (`{"VSXObjects":[]}`); bei Einträgen gab das Werkzeug die Felder
einzeln wieder, nicht die Rohantwort. Die Tabelle unten ist also von Hand aus diesen Wiedergaben
übertragen (Datei `daten/vsx_abgleich.csv`) und kein gespeicherter Rohabruf. Wer sie nachprüfen
will, ruft die oben genannte Adresse mit den Positionen der Tabelle auf.

| Nr. | Gaia DR4 | VSX-Eintrag | Typ | Bereich | Entdecker laut VSX | VSX-Nummer (OID) |
|---|---|---|---|---|---|---|
| 1 | 5615710563195818880 | keiner | | | | |
| 2 | 4810233977042500864 | Gaia DR3 4810233977042500864 | ROT | 10,74 bis 10,78 G | Gaia collaboration | 3083516 |
| 3 | 5162104361086822912 | Gaia DR3 5162104361086822912 | ROT | 11,13 bis 11,18 G | Gaia collaboration | 2889918 |
| 4 | 3123914505352843648 | Gaia DR3 3123914505352843648 | ROT | 10,27 bis 10,31 G | Gaia collaboration | 4497756 |
| 5 | 4000122399630461696 | keiner | | | | |
| 6 | 5773607957721186560 | Gaia DR3 5773607957721186560 | ROT | 8,58 bis 8,63 G | Gaia collaboration | 5448110 |
| 7 | 4238621005872738944 | keiner | | | | |
| 8 | 2760001067366695808 | keiner | | | | |
| 9 | 3395780162751888640 | keiner | | | | |
| 10 | 4460288666059348224 | keiner | | | | |
| 11 | 966080462906745856 | keiner | | | | |
| 12 | 563311284727700480 | Gaia DR3 563311284727700480 | ROT | 9,43 bis 9,46 G | Gaia collaboration | 2630406 |
| 13 | 5296896240321814144 | Gaia DR3 5296896240321814144 | RS | 9,60 bis 9,70 G | Gaia collaboration | 3972255 |
| Bedeckungsstern | 6162611426413334400 | V1177 Cen | EA | 9,08 bis 9,44: V | (nicht angegeben) | 44842 |

Ergebnis:

1. Sechs Kandidaten (2, 3, 4, 6, 12, 13) stehen im VSX, alle unter ihrer Gaia-DR3-Bezeichnung und mit
   der Gaia-Kollaboration als Entdecker: fünf als Rotationsveränderliche (ROT), Kandidat 13 als
   RS-Typ mit einem Bereich von 0,10 mag in G. Es sind dieselben sechs, die Gaia DR3 als veränderlich
   kennzeichnet (eigene Abfrage, `daten/dr3_kennzeichen.csv`). Kein Kandidat ist aus einer
   bodengebundenen Durchmusterung als veränderlich verzeichnet. Das bestätigt die Tabelle des
   Gutachters in G-005.
2. Neu gegenüber dem Gutachten: Der Bedeckungsstern Gaia DR4 6162611426413334400, den das Paper über
   TESS als Bedeckungsstern erkannt hatte (Periode 5,795 Tage), ist der bekannte Bedeckungsveränderliche
   V1177 Cen. Laut Einzelseite des VSX (https://vsx.aavso.org/index.php?view=detail.top&oid=44842):
   Typ EA, Spektraltyp G5V, 9,08 bis 9,44 V, Periode 5,7945 Tage, Epoche HJD 2452014,643, Dauer der
   Bedeckung 7 Stunden; weitere Namen unter anderem HD 116447, HIP 65403, NSV 6218, BV 0735,
   TIC 30993392, TYC 7276-1670-1; Quellen laut VSX: Strohmeier, Knigge & Ott 1965 (IBVS 115),
   Otero 2004 (IBVS 5532), Kazarovets u. a. 2008 (IBVS 5863). Position im VSX (J2000) 201,07571
   -37,28371; mit der Eigenbewegung deckt sie sich mit der DR4-Position auf 0,1 Bogensekunden.
   TIC-Nummer, HIP-Nummer und TYC-Nummer stimmen mit `ergebnisse/kandidaten_tic.csv` überein.
   Ein Abgleich mit der Literatur, wie ihn Schritt 2 des Analyseplans vorsah, hätte diesen Stern also
   schon dort entfernt. Am Ergebnis ändert das nichts (er war über TESS ausgeschieden), der Satz im
   Paper, das ihn als mit TESS gefundenen Bedeckungsstern beschreibt, wird aber ergänzt. Die im VSX
   genannten Arbeiten habe ich nicht gelesen; sie werden im Paper nicht zitiert.
3. SIMBAD und VizieR (CDS) waren am 21.12.2026 weiterhin nicht erreichbar, weder aus der
   Rechenumgebung (SIMBAD: HTTP 404 "Page unavailable"; VizieR: Verbindungsabbruch; zuletzt versucht
   gegen 22:15 UTC) noch über den Seitenabruf (Fehler der Gegenstelle). Dieser Teil des Abgleichs
   bleibt offen.
