# Katalogabfragen zu den elf Sternen, 22. Dezember 2026

Nachträglich (post hoc), Auftrag vom 22.12.2026. Die Werte stehen in `kataloge_roentgen_vsx.csv`.

- **VSX** (AAVSO, International Variable Star Index): Abfrage über die Schnittstelle
  `https://vsx.aavso.org/index.php?view=api.list&ra=…&dec=…&radius=0.005&format=json` (Radius 18 Bogensekunden)
  für jeden der elf Orte aus Gaia DR4, am 22.12.2026 gegen 13:05 MEZ, über einen Browser
  (aus der Cloud ist der Dienst gesperrt). Für die drei Sterne ohne Treffer zusätzlich mit Radius 0,02 Grad
  (72 Bogensekunden): bei 3224016964521247616 erscheint dann ASASSN-V J053746.52+023125.9 (ROT, 3,154 Tage) in
  34 Bogensekunden Abstand; ob der Eintrag denselben Stern meint, ist offen (die Periode liegt nahe bei der
  Gaia-Periode von 2,88 Tagen, ASAS-SN löst 16 Bogensekunden auf).
- **ROSAT** (Zweiter ROSAT-Durchmusterungskatalog 2RXS, Boller et al. 2016): Kegelsuche bei HEASARC,
  `https://heasarc.gsfc.nasa.gov/cgi-bin/vo/cone/coneGet.pl?table=rass2rxs&RA=…&DEC=…&SR=0.012` (Radius 43
  Bogensekunden), ebenfalls über den Browser. Zehn der elf Sterne haben eine Quelle in 6 bis 26 Bogensekunden
  Abstand; 65119748682966912 hat auch in 3 Bogenminuten keine.
- **SIMBAD und VizieR**: nicht abfragbar. Das Datenzentrum in Straßburg ist nach eigener Auskunft
  (`https://cds.unistra.fr/`, Stand 7.12.2026) wegen eines Sicherheitsvorfalls abgeschaltet; die dort genannten
  Ausweichserver (simbad.cfa.harvard.edu, simbad.idia.ac.za) antworteten am 22.12.2026 zwischen 13:00 und 13:35 MEZ
  weder aus der Cloud noch im Browser. Die Literatur zu den einzelnen Sternen (Lithium, Spektren, frühere
  Zuordnung zu Bewegungsgruppen) ist deshalb NICHT geprüft.
- **NASA ADS / SciX**: die Volltextsuche verlangt eine Prüfung "sind Sie ein Mensch"; nicht benutzt.
- **TIC** (MAST): Kennungen in `tic_kennungen.txt`.
