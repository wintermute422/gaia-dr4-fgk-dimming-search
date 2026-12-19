"""Holt fuer die Sterne, die die Filter 1 bis 4 ueberstehen, den Eintrag im TESS-Eingangskatalog (TIC).

Entstanden am 19. Dezember 2026 fuers Paper (Tabelle der Kandidaten: TIC-Nummer,
andere Namen wie HIP oder TYC, Helligkeit V). Die Zuordnung laeuft ueber die
Gaia-Nummer, die der TIC fuehrt (dort aus Gaia DR2; fuer diese Sterne dieselbe
Nummer wie in DR4); fehlt sie im Umkreis von 0,006 Grad, wird der hellste
Eintrag genommen und die Spalte gaia_treffer ist False.

Aufruf im Ordner code:  python lade_tic.py
Ausgabe: ../ergebnisse/kandidaten_tic.csv
Der MAST-Dienst ist langsam (bis zu zwei Minuten je Abruf).
"""
import time
import pandas as pd
from kandidaten_pruefung import _mast

SPALTEN = ("ID", "HIP", "TYC", "UCAC", "TWOMASS", "ALLWISE", "GAIA", "Tmag", "Vmag", "Teff", "rad", "mass", "lumclass", "d",
           "SPFlag", "objType")


def main():
    k = pd.read_csv("../ergebnisse/kandidaten_verdunkelungen.csv").drop_duplicates("source_id")
    k = k[k.bleibt_nach_1_bis_4]
    aus = []
    for _, z in k.iterrows():
        t = None
        for versuch in range(3):
            try:
                t = _mast("Mast.Catalogs.Tic.Cone", {"ra": z.ra, "dec": z.dec, "radius": 0.006})
                break
            except Exception:
                time.sleep(10)
        if not t:
            print(z.source_id, "keine Antwort", flush=True)
            continue
        tt = [x for x in t if str(x.get("GAIA")) == str(z.source_id)] or sorted(t, key=lambda x: x["Tmag"] or 99)[:1]
        x = tt[0]
        zeile = {"source_id": z.source_id, "gaia_treffer": str(x.get("GAIA")) == str(z.source_id)}
        zeile.update({c: x.get(c) for c in SPALTEN})
        aus.append(zeile)
        print(zeile, flush=True)
    pd.DataFrame(aus).to_csv("../ergebnisse/kandidaten_tic.csv", index=False)


if __name__ == "__main__":
    main()
