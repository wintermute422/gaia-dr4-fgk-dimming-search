# Huijse u. a. 2026: Gaia Data Release 4: A neural network's view on organising 100 million variable sources using photometry and spectroscopy

- Quelle: arXiv:2612.03624, Zeitschrift im Text nicht geprüft
- Gelesen: 2026-12-10, Volltext (HTML); gelesen wurden Abstract, Abschnitt 4.1 mit Tabelle 1 und Stichwortsuche zu Scheinsignalen
- Art: Methode

## Was die Arbeit zeigt
Ein neuronales Netz ordnet 101.836.005 veränderliche Quellen ohne vorgegebene Klassen nach Ähnlichkeit ihrer Lichtkurven und Spektren (Tabelle vari_unsupervised, 18 Kennzahlen je Quelle). Für uns wichtig ist Abschnitt 4.1: Dort wird ein Filter gegen Abtastwinkel-Scheinsignale allein aus der DR4-Tabelle spurious_signal geeicht. Er nutzt zwei Größen: phot_g_scanangle_sig24 (wie deutlich die G-Helligkeit vom Abtastwinkel abhängt) und astro_scanangle_sig35 (dasselbe für die Positionsmessung). Für Quellen heller als G = 15 gilt als Scheinsignal: sig24 über 7,984, oder sig24 zwischen 5,469 und 7,984 und zugleich sig35 über 3,715. Für G ab 15: sig24 über 7,206. Der Filter markiert 18,17 % der hellen und 44,96 % der schwachen Quellen.

## Wie belastbar
Urteil: mittel. Die Schwellen stammen aus einem flachen Entscheidungsbaum, geeicht an Quellen, deren stärkste Periode auf einer bekannten Scheinfrequenz liegt. Stark periodische echte Veränderliche werden selten markiert (höchstens 2,2 %), schwach periodische und unregelmäßige aber zu 2 bis 20 %. Der Filter ist für periodische Signale gebaut, nicht für einzelne Einbrüche. Leere Werte bedeuten "unter der Veröffentlichungsgrenze" und zählen als 1.

## Was das für uns bedeutet
Das ist die einzige Arbeit, die feste Zahlenschwellen für die neuen DR4-Spalten nennt. Wir können sie als zweite, unabhängige Regel neben phot_g_corr_ipd und phot_g_corr_exf verwenden. Weil unsere Sterne heller als G = 15 sind, gilt die erste Zeile. Vorsicht: Rund jeder fünfte helle Veränderliche wird markiert; als harter Ausschluss kostet das echte Fälle. Besser als Warnspalte führen.

## Verknüpfungen
- baut auf Holl u. a. 2023 auf und erweitert dessen Kennzahlen für DR4
- verweist auf die DR4-Dokumentation, Abschnitt 15.19 (Tabelle spurious_signal)
- verwendet Gavras u. a. 2026 und vergleicht mit Chornay u. a. 2026

## Geprüfte Zahlen
- 101.836.005 Quellen in vari_unsupervised; Trennung bei G = 15 (Abstract)
- spurious_signal für 1,98 Milliarden Quellen (Abschnitt 4.1)
- Schwellen 7,984; 5,469; 3,715; 7,206 (Tabelle 1)
- markiert: 18,17 % hell, 44,96 % schwach; es bleiben 57.786.405 Quellen (Abschnitt 4.1)
- Scheinfrequenzen: Kamm zwischen 0,005 und 0,1 pro Tag (200 bis 10 Tage), dazu Vielfache von 4 pro Tag, am stärksten 12 und 16 pro Tag (Abschnitt 4.1)
- 44 % der schwachen "konstanten" Quellen und 62 % der schwachen Galaxien werden markiert (Abschnitt 4.1)
