"""Kopfzeilen der geladenen TESS-Lichtkurven der Kandidaten.

NACHTRAEGLICH (fuer das Paper, 19. Dezember 2026). Liest aus jeder Datei in
../daten/tess/ (von tess_kandidaten.py geladen) Sektor, Kamera, Beginn und
Ende sowie, bei SPOC und TESS-SPOC, den Anteil des Lichts in der Messblende,
der vom Zielstern stammt (CROWDSAP; 1 = nur der Zielstern). Ein TESS-Bildpunkt
ist 21 Bogensekunden gross, deshalb liegen oft Nachbarn in der Blende; die
bereinigte Helligkeit (PDCSAP) zieht deren Licht als festen Betrag ab, eine
Veraenderlichkeit des Nachbarn bleibt aber in der Kurve und wird dabei sogar
vergroessert.

Aufruf im Ordner code:  python tess_kopfzeilen.py
Ausgabe: ../ergebnisse/tess_kopfzeilen.csv (eine Zeile je Datei)
"""
import glob
import os
import pandas as pd
from astropy.io import fits

ERG = "../ergebnisse"

if __name__ == "__main__":
    zeilen = []
    for datei in sorted(glob.glob("../daten/tess/*.fits")):
        k0 = fits.getheader(datei, 0)
        k1 = fits.getheader(datei, 1)
        name = os.path.basename(datei)
        quelle = "QLP" if "qlp" in name else ("TESS-SPOC" if "tess-spoc" in name else "SPOC")
        hole = lambda schluessel: k1.get(schluessel, k0.get(schluessel))
        zeilen.append({"tic": int(hole("TICID")), "sektor": int(hole("SECTOR")), "quelle": quelle,
                       "kamera": hole("CAMERA"), "ccd": hole("CCD"),
                       "beginn": str(hole("DATE-OBS"))[:10], "ende": str(hole("DATE-END"))[:10],
                       "crowdsap": hole("CROWDSAP"), "flfrcsap": hole("FLFRCSAP"), "datei": name})
    t = pd.DataFrame(zeilen).sort_values(["tic", "sektor"])
    t.to_csv(f"{ERG}/tess_kopfzeilen.csv", index=False)
    pd.set_option("display.width", 250); pd.set_option("display.max_rows", 300)
    print(t.drop(columns="datei").to_string(index=False))
