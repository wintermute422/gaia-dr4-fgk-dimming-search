# Liste der bekannten Fehler von Gaia DR4: Durchsicht am 21. Dezember 2026

Anlass: Gutachten vom 21.12.2026, Befund G-028, Punkt 2 ("weder das Projekt noch der Gutachter haben die Liste gelesen").

Seite: https://www.cosmos.esa.int/web/gaia/dr4-known-issues (verlinkt aus der DR4-Dokumentation und von
https://cosmos.esa.int/web/gaia-users/known-issues). Abruf am 21.12.2026 gegen 22:25 UTC über den Seitenabruf des
Assistenten (der Rechner cosmos.esa.int gehört nicht zu den aus der Arbeitsumgebung erreichbaren Rechnern; die Seite ist
deshalb nicht als Datei gespeichert, hier steht die Zusammenfassung des Abrufs). Ein erster Abruf um 22:17 UTC scheiterte
mit einem Serverfehler.

Die Seite führt 35 Einträge, 34 mit "Published: 2 December 2026", der Eintrag zur fehlenden Astrometrie von rund
3 Millionen Doppelsternen mit "Updated: 21 December 2026". Stichworte der Einträge: doppelte Quellen in gaia_source;
fehlende Astrometrie für Doppelsterne; Parallaxen-Versatz bei Quasaren; fehlerhafte Zuordnung Gaia-CRF4 zu DR3;
has_epoch_photometry fälschlich "false" in crowded_field_source; uneinheitliche Kennzeichen für unzuverlässiges G;
**die Fehlerangaben der Einzelphotometrie müssen neu normiert werden (Koeffizienten getrennt veröffentlicht)**;
Vollständigkeit des B-Bands der synthetischen Photometrie; fehlende synthetische Systeme; verunreinigte Standards;
51 leere Restbilder; Nullwerte in der Umgebungsanalyse; 942 Scheinquellen der Umgebungsanalyse; unterschätzte Fehler
für Nebenquellen; fehlerhaftes Kennzeichen "matched"; has_epoch_rv fälschlich "true"; unvollständiges Kennzeichen
non_single_star; Scheineinträge in rvs_two_body_orbit; leere nss-Felder; fehlende helle Doppelstern-Lösungen; fehlende
Epochen-Kennzeichen für bestimmte Doppelstern-Lösungen; zwei Einträge zu EclipsingSpectroSBx; Phasenwinkel in Radiant;
Eros doppelt; leere oder widersprüchliche vari-Werte (unter anderem Fehlerangaben gleich null in vari_cepheid und
vari_rrlyrae, ein Fehler der Stetson-Größen in vari_summary); Kepler-Feld in der Karte der Rotationsmodulation;
**Signale des Abtastgesetzes bei Veränderlichen (rund 16 % Überschuss an Perioden nahe den Frequenzen des
Abtastgesetzes)**; falsche astrophysikalische Parameter für 71.213 Quellen; fehlende ESP-ELS-Ergebnisse; H-alpha in
ap_xp_epoch; Häufigkeiten in ap_chem; falsche Zeitstempel in den Epochen-Tabellen der astrophysikalischen Parameter;
negative dr3_source_id in gbms; Werte in lmc_smc_members.

Befund für das Paper:
1. Die Seite nennt keinen Zeitraum, in dem die Einzelphotometrie gestört oder unzuverlässig ist. Doppel-Detektionen,
   Enteisungen, Nachfokussierungen und scheinbare Verdunkelungen kommen nicht vor.
2. Der Eintrag zur Neunormierung der Fehlerangaben der Einzelphotometrie betrifft diese Arbeit nicht: Suche, Bestätigung
   in drei Farben, Trendsuche und Sammeltest rechnen durchweg mit der gemessenen Streuung der Besuche und nicht mit den
   Fehlerangaben des Katalogs (in den festgeschriebenen Programmen kommt keine Fehlerspalte der Einzelphotometrie vor).
3. Der Eintrag zu den Signalen des Abtastgesetzes betrifft Perioden der Gaia-Veränderlichentabellen. Das Paper nennt
   Rotationsperioden aus vari_rotation_modulation beschreibend (Tabellen D.2 und E.3, Median der Perioden der zu
   unruhigen Sterne in Abschnitt 4.7, Vergleich mit TESS in Anhang D). Der Vergleich mit TESS zeigt für die Kandidaten
   selbst, wie weit die Gaia-Perioden tragen; keine Kernaussage hängt an ihnen.
