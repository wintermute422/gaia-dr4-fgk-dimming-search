"""Trefferquote fuer Dauern zwischen 300 und 1000 Tagen (nachtraeglich, post hoc).

Anlass: Gutachten vom 21.12.2026, Befund G-021. Der Einsetz-Test des Papers
(trefferquote.py, 19.12.2026) tastet die Dauern 1, 3, 10, 30, 100, 300 und
1000 Tage ab; zwischen 300 und 1000 Tagen faellt die Trefferquote von ueber
70 Prozent auf unter 10 Prozent, ohne dass ein Stuetzpunkt dazwischen liegt.
Der Gutachter nennt Stuetzpunkte bei 500 und 700 Tagen "wuenschenswert, als
gekennzeichnete Zusatzrechnung". Das ist diese Rechnung.

Es wird nichts neu festgelegt ausser den beiden zusaetzlichen Dauern. Alles
andere ist trefferquote.py: dieselben Sterne (alle brauchbaren ohne eigenes
Ereignis), dieselben Tiefen und Farben, dieselbe Signalform (Glocke, Dauer =
Halbwertsbreite, Mitte zufaellig in der Messzeit des Sterns), dieselbe
unveraenderte Kette von der Regel fuer Einzelmessungen bis zur Farbpruefung.
Die Gitterpunkte tragen die Nummern ab 1000, damit ihre Zufallszahlen von
denen des urspruenglichen Gitters unabhaengig sind.

Aufruf (aus dem Ordner code/):  python3 gutachten_dauer_zwischen.py
Ausgabe: ../ergebnisse/gutachten/trefferquote_dauer_zwischen.csv (eine Zeile je
Gitterpunkt, alle ruhigen Sterne) und .npz (Ergebnis und gemessene Tiefe je
Stern und Gitterpunkt). Die Auswertung fuer das Paper (nur die Sterne des
Nenners, Obergrenzen) macht paper/zahlen.py wie beim urspruenglichen Gitter.
"""
import sys
import time
from multiprocessing import Pool
import numpy as np
import pandas as pd
import trefferquote as tq

DAUERN_NEU = [500, 700]
ERSTE_NUMMER = 1000
AUS = "../ergebnisse/gutachten/trefferquote_dauer_zwischen"


def main():
    beginn = time.time()
    tq.lade()
    punkte = [(ERSTE_NUMMER + nr, -1, fa, ti, da) for nr, (fa, ti, da) in enumerate(
        (fa, ti, da) for fa in ("grau", "staub") for ti in tq.TIEFEN for da in DAUERN_NEU)]
    with Pool(4) as pool:
        erg = dict((nr, (aus, verh, tiefe)) for nr, aus, verh, tiefe in pool.imap_unordered(tq.ereignis_punkt, punkte))
    zeilen = []
    for p in punkte:
        aus = erg[p[0]][0]
        n = len(aus)
        z = {"nummer": p[0], "farbe": p[2], "staerke": p[3], "dauer": p[4], "sterne": n,
             "unbrauchbar": int((aus == tq.UNBRAUCHBAR).sum()), "nur_g": int((aus == tq.NUR_G).sum()),
             "nicht_pruefbar": int((aus == tq.NICHT_PRUEFBAR).sum()), "drei_farben": int((aus == tq.DREI_FARBEN).sum())}
        z["in_g_gefunden"] = z["nur_g"] + z["nicht_pruefbar"] + z["drei_farben"]
        z["kandidat"] = z["nicht_pruefbar"] + z["drei_farben"]
        z["trefferquote"] = z["kandidat"] / n
        v = erg[p[0]][1]
        z["bp_zu_rp_median"] = float(np.nanmedian(v)) if np.isfinite(v).any() else np.nan
        zeilen.append(z)
    t = pd.DataFrame(zeilen)
    t.to_csv(AUS + ".csv", index=False)
    np.savez_compressed(AUS + ".npz", source_id=tq.D["ids"][tq.D["ruhig"]],
                        ergebnis=np.array([erg[p[0]][0] for p in punkte]),
                        tiefe=np.array([erg[p[0]][2] for p in punkte]),
                        bp_zu_rp=np.array([erg[p[0]][1] for p in punkte]))
    print(f"Dauern {DAUERN_NEU} Tage: {len(punkte)} Gitterpunkte, je {len(tq.D['ruhig'])} ruhige Sterne ohne eigenes Ereignis; "
          f"Rechenzeit {time.time() - beginn:.0f} s")
    print(t.to_string())


if __name__ == "__main__":
    sys.exit(main())
