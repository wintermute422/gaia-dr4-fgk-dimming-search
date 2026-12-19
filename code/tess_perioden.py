"""Periodische Helligkeitswechsel der Kandidaten in den TESS-Lichtkurven.

NACHTRAEGLICH (fuer das Paper, 19. Dezember 2026). Nicht Teil der
festgeschriebenen Plaene.

Fuer jede geladene Lichtkurve von SPOC und TESS-SPOC (tess_kandidaten.py; die
QLP-Kurven sind geglaettet und fuer langsame Wechsel unbrauchbar) wird in den
2-Stunden-Abschnitten nach einer Periode zwischen 1 und 13 Tagen gesucht
(Lomb-Scargle-Periodogramm; laenger als die Haelfte eines Sektors von 27 Tagen
laesst sich nicht pruefen, und die Bereinigung der Kurven daempft so langsame
Wechsel). Ausgegeben werden die Periode der hoechsten Spitze, ihre Hoehe
(0 bis 1; ab etwa 0,5 beherrscht ein einziger regelmaessiger Wechsel die
Kurve) und der Hub der angepassten Sinuskurve.

Aufruf im Ordner code:  python tess_perioden.py
Ausgabe: ../ergebnisse/tess_perioden.csv
"""
import numpy as np
import pandas as pd
from astropy.io import fits
from astropy.timeseries import LombScargle
import tess_kandidaten as tk

ERG = "../ergebnisse"

if __name__ == "__main__":
    kopf = pd.read_csv(f"{ERG}/tess_kopfzeilen.csv")
    tic = pd.read_csv(f"{ERG}/kandidaten_tic.csv")[["source_id", "ID"]].rename(columns={"ID": "tic"})
    kopf = kopf.merge(tic, on="tic")
    zeilen = []
    for r in kopf[kopf.quelle != "QLP"].itertuples():
        d = fits.open(f"../daten/tess/{r.datei}")[1].data
        f = d["PDCSAP_FLUX"]
        gut = (d["QUALITY"] == 0) & np.isfinite(d["TIME"]) & np.isfinite(f)
        zeit, rel = np.asarray(d["TIME"][gut], float), np.asarray(f[gut] / np.nanmedian(f[gut]), float)
        nr = np.floor(zeit / tk.ABSCHNITT).astype(np.int64)
        b = pd.DataFrame({"nr": nr, "zeit": zeit, "rel": rel}).groupby("nr").agg(zeit=("zeit", "mean"), rel=("rel", "median"), n=("rel", "size"))
        b = b[b.n >= 2]
        z = {"source_id": r.source_id, "tic": r.tic, "sektor": r.sektor, "quelle": r.quelle, "crowdsap": r.crowdsap,
             "tage": float(b.zeit.max() - b.zeit.min()), "abschnitte": len(b)}
        if len(b) >= 100 and z["tage"] >= 15:
            frequenz = np.linspace(1 / 13.0, 1.0, 4000)
            ls = LombScargle(b.zeit.values, b.rel.values)
            staerke = ls.power(frequenz)
            i = int(np.argmax(staerke))
            modell = ls.model(b.zeit.values, frequenz[i])
            z.update(periode=1 / frequenz[i], hoehe=float(staerke[i]), sinus_hub=float(modell.max() - modell.min()),
                     am_rand=bool(i == 0))
        zeilen.append(z)
    t = pd.DataFrame(zeilen).sort_values(["source_id", "sektor"])
    t.to_csv(f"{ERG}/tess_perioden.csv", index=False)
    pd.set_option("display.width", 250); pd.set_option("display.max_rows", 300)
    print(t.round(4).to_string(index=False))
