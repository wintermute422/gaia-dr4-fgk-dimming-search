# Gaia Collaboration u. a. 2026: Gaia Data Release 4. Content and Properties

- Quelle: arXiv:2612.06191, A&A (laut Literaturliste einer Begleitarbeit "accepted", Gaia-DR4-Sonderausgabe)
- Gelesen: 2026-12-10, Volltext (HTML); gelesen wurden Abstract, Abschnitte 1, 2, 3.3, 4 (Anfang), 7, 9.3, 11
- Art: Übersicht

## Was die Arbeit zeigt
Die Arbeit ist der Wegweiser zum vierten Gaia-Datensatz (DR4). Er beruht auf 66 Monaten Messung (etwa 25. Juli 2014 bis 20. Januar 2020) und enthält 2,8 Milliarden Quellen, davon 2 Milliarden in der geprüften Haupttabelle gaia_source. Erstmals sind die Messreihen (Einzelmessungen je Durchgang) für praktisch alle Quellen veröffentlicht, in G, BP und RP. 281 Millionen Quellen gelten als veränderlich, weitere 111 Millionen als möglicherweise veränderlich; 27 Millionen sind in 36 Klassen eingeteilt. Die Arbeit warnt ausdrücklich vor Scheinsignalen durch das Abtastmuster (Drehung in 6 Stunden, Kreiselbewegung der Drehachse in 63 Tagen) und verweist dafür auf die neue Tabelle spurious_signal. Für BP und RP gibt es bei hellen Sternen einen Eichfehler der "sekundären" Quellen (Quellen, die nicht zur inneren Eichung dienten).

## Wie belastbar
Urteil: hoch (als Beschreibung), aber lückenhaft für unsere Frage. Es ist die offizielle Beschreibung des Datensatzes. Sie sagt selbst, dass die Zeit für eine gründliche Prüfung knapp war und "wahrscheinlich viele" unentdeckte Fehler bleiben. Die eigentliche Arbeit zur Photometrie (Evans u. a. 2026) und die Übersicht zur Veränderlichkeit (Eyer u. a. 2026) sind noch nicht erschienen.

## Was das für uns bedeutet
Wir zitieren sie für Zeitraum und Umfang. Die Genauigkeit je Einzelmessung und die Bedeutung der Flag-Spalten stehen hier nicht; dafür brauchen wir die Online-Dokumentation. Wichtig: Die von der Veränderlichen-Gruppe benutzte, gereinigte G-Reihe ist nicht veröffentlicht, lässt sich aber mit der Tabelle vari_epoch_flags nachbauen. Die Liste bekannter Fehler (dr4-known-issues) müssen wir vor der Auswertung lesen.

## Verknüpfungen
- baut auf Holl u. a. 2023 auf (Scheinsignale, Abschnitt 3.3)
- verweist auf Gavras u. a. 2026, Chornay u. a. 2026, Huijse u. a. 2026, Distefano u. a. 2026 (Abschnitt 9.3)
- verweist auf Fabricius 2026 (Prüfung des Katalogs, Abschnitt 11) und Evans u. a. 2026 (Photometrie, "in prep.")

## Geprüfte Zahlen
- 66 Monate; Beginn etwa 25.07.2014 10:30 UTC, Ende etwa 20.01.2020 22:00 UTC (Abschnitt 4)
- 2,8 Milliarden Quellen, 2 Milliarden in gaia_source (Abstract)
- 281 Millionen veränderlich, 111 Millionen möglicherweise, 27 Millionen in 36 Klassen (Abschnitt 9.3)
- 18 Millionen sonnenähnliche Veränderliche (Abschnitt 9.3)
- Unsicherheit in G für G < 13 um Faktor 2 bis 3 besser als DR3 (Abschnitt 7.2)
- BP/RP: künstlicher Boden von 40 bis 50 mmag bei sekundären Quellen; Einzelmessungen "ad hoc" korrigiert (Abschnitt 7.2)
- Umrechnung auf endgültige Filterkurven: G +0,0036, BP +0,0060, RP +0 (Gleichung 2)
