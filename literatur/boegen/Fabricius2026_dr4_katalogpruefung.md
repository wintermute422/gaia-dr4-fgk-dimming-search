# Fabricius u. a. 2026: Gaia Data Release 4: Catalogue validation

- Quelle: arXiv:2612.02792, Zeitschrift im Text nicht genannt (laut Gaia Collaboration 2026 "submitted")
- Gelesen: 2026-12-10, Volltext (HTML); gelesen wurden Abstract-Bereich, Abschnitt 5 (Photometrie, 5.1 bis 5.4) und Stichwortsuche nach Messreihen und Flags im übrigen Text
- Art: Übersicht

## Was die Arbeit zeigt
Die Arbeit ist die übergreifende Qualitätsprüfung des DR4-Katalogs durch das Gaia-Konsortium. Für die Photometrie prüft sie fast nur die Mittelwerte, nicht die Messreihen. In gaia_source gehen im Mittel 498 Einzelmessungen in G (das sind Messungen einzelner Detektoren, bis zu neun je Durchgang), 41 in BP und 37 in RP in den Mittelwert ein. BP und RP entstehen durch Aufsummieren kleiner Spektren und sind deshalb anfällig für Nachbarsterne bis 1,5 bis 2 Bogensekunden Abstand; G trennt Quellen schon ab 0,1 bis 0,2 Bogensekunden. Welche Durchgänge von Nachbarn betroffen sind, steht je Durchgang in der Tabelle xp_epoch_crowding. Als Prüfgröße empfiehlt die Arbeit den korrigierten Überschussfaktor C* (Summe der Flüsse BP+RP geteilt durch G, farbbereinigt); er steht in DR4 nicht mehr als Spalte, sondern muss berechnet werden.

## Wie belastbar
Urteil: hoch für das, was geprüft wurde; für Messreihen schwach, weil sie dazu fast nichts sagt. Es ist eine interne Prüfung durch die Hersteller selbst, unter Zeitdruck. Die Arbeit räumt ein, dass C* nur eine Unstimmigkeit zwischen den Kanälen anzeigt, nicht deren Ursache.

## Was das für uns bedeutet
Unsere Farbmessung (BP gegen RP) ist empfindlicher gegen Nachbarsterne als G. Wir sollten für jeden Kandidaten xp_epoch_crowding abfragen und C* je Durchgang berechnen: Passt BP+RP nicht zu G, ist die Messung verdächtig. Paare bis 3,6 Bogensekunden liegen im selben Messfenster; betroffen ist vor allem der schwächere Stern. Farbbeziehungen aus DR3 dürfen wir nicht auf DR4 übertragen.

## Verknüpfungen
- baut auf Riello u. a. 2021 auf (Definition von C*, Abschnitt 6 und 9.4 dort)
- verweist auf Evans u. a. 2026 (Photometrie, noch nicht erschienen) für das Polynom zu C*
- wird von Gaia Collaboration 2026 (Abschnitt 11) als Pflichtlektüre empfohlen

## Geprüfte Zahlen
- gaia_source: 2.000.033.276 Quellen; im Mittel 498 Messungen in G, 41 in BP, 37 in RP (Abschnitt 5)
- all_source_photometry: 2.750.168.309 Quellen; im Mittel 359 / 29 / 27 (Abschnitt 5)
- BP/RP anfällig für Nachbarn bis 1,5 bis 2 Bogensekunden; G trennt ab 100 bis 200 Millibogensekunden (Abschnitt 5.4)
- Paare enger als 3,6 Bogensekunden liegen im selben Fenster (Abschnitt 5.4)
- RP gegen aufsummiertes RP-Spektrum: unter 0,005 mag für G heller als 16 (Abschnitt 5.3)
- Archiv-Funktion gaia_phot_bp_rp_excess_factor_corr berechnet C* (Abschnitt 5.4)
