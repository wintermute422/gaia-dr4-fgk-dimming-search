"""TESS-Lichtkurven der Verdunkelungskandidaten: Kennzahlen je Sektor.

NACHTRAEGLICH (nach den eigentlichen Laeufen, fuer das Paper). Ersetzt die
am 19. Dezember von Hand gerechnete Tabelle tess_kandidaten.csv durch eine
mit festgehaltener Rechenvorschrift:

  Je Stern und Sektor die beste vorhandene Lichtkurve bei MAST (SPOC 2 Minuten,
  sonst TESS-SPOC, sonst QLP; Funktion kandidaten_pruefung.tess). Nur
  Messpunkte mit QUALITY = 0. Die Lichtkurve wird durch ihren Median geteilt
  und in Abschnitte von 2 Stunden zusammengefasst (Median je Abschnitt,
  mindestens 2 Punkte). Kennzahlen des Sektors:
    spanne   Abstand zwischen dem 5. und dem 95. Perzentil der Abschnitte
    streu    1,4826 mal mittlere absolute Abweichung der Abschnitte vom Median
    tiefster tiefster Abschnitt, als Anteil unter dem Median des Sektors

Aufruf im Ordner code:  python tess_kandidaten.py
Ausgabe: ../ergebnisse/tess_sektoren.csv (eine Zeile je Stern und Sektor)
Die geladenen Dateien liegen in ../daten/tess/ (nicht fuer das Archiv).
MAST antwortet oft erst nach Minuten; deshalb lange Wartezeiten, mehrere
Versuche und sechs Sterne zugleich.
"""
import json
import time
import urllib.parse
from multiprocessing import Pool
import numpy as np
import pandas as pd
import requests
import kandidaten_pruefung as kp

ERG = "../ergebnisse"
ABSCHNITT = 2.0 / 24.0


def _mast_geduldig(dienst, parameter):
    """Wie kandidaten_pruefung._mast, aber mit 5 Minuten Wartezeit."""
    anfrage = {"service": dienst, "params": parameter, "format": "json", "pagesize": 2000, "page": 1}
    r = requests.post(kp.MAST, data="request=" + urllib.parse.quote(json.dumps(anfrage)),
                      headers={"Content-type": "application/x-www-form-urlencoded", "Accept": "text/plain"}, timeout=300)
    return r.json()["data"]


kp._mast = _mast_geduldig


def kennzahlen(zeit, rel):
    nr = np.floor(zeit / ABSCHNITT).astype(np.int64)
    d = pd.DataFrame({"nr": nr, "rel": rel}).groupby("nr").rel.agg(["median", "size"])
    w = d[d["size"] >= 2]["median"].values
    if len(w) < 20:
        return None
    med = np.median(w)
    return {"abschnitte": len(w), "spanne": float(np.percentile(w, 95) - np.percentile(w, 5)),
            "streu": float(1.4826 * np.median(np.abs(w - med))), "tiefster": float(med - w.min())}


def stern(argumente):
    sid, ra, dec = argumente
    tic, kurven, fehler = None, None, None
    for versuch in range(8):
        try:
            tic, kurven = kp.tess(ra, dec, sid)
            break
        except Exception as f:
            fehler = f
            print(sid, "Versuch", versuch + 1, "gescheitert:", str(f)[:100], flush=True)
            time.sleep(15 * (versuch + 1))
    if kurven is None:
        print(sid, "FEHLER", fehler, flush=True)
        return [{"source_id": sid, "tic": None, "sektor": None, "quelle": "fehler"}]
    print(sid, "TIC", tic, "Sektoren", len(kurven), flush=True)
    if not kurven:
        return [{"source_id": sid, "tic": tic, "sektor": None, "quelle": "keine"}]
    zeilen = []
    for sektor, quelle, zeit, rel in kurven:
        zeit, rel = np.asarray(zeit, float), np.asarray(rel, float)
        z = {"source_id": sid, "tic": tic, "sektor": int(sektor), "quelle": quelle, "punkte": len(zeit),
             "jahr": round(2018.0 + (float(np.median(zeit)) + 2457000.0 - 2458119.5) / 365.25, 2),
             "takt_min": round(float(np.median(np.diff(zeit))) * 1440.0, 1)}
        kz = kennzahlen(zeit, rel)
        if kz:
            z.update(kz)
        zeilen.append(z)
    pd.DataFrame(zeilen).to_csv(f"../daten/tess/kennzahlen_{sid}.csv", index=False)
    return zeilen


if __name__ == "__main__":
    k = pd.read_csv(f"{ERG}/kandidaten_verdunkelungen.csv")
    k = k[k.bleibt_nach_1_bis_4].drop_duplicates("source_id").sort_values("ausschlag")
    aufgaben = [(int(r.source_id), float(r.ra), float(r.dec)) for r in k.itertuples()]
    with Pool(6) as pool:
        ergebnisse = pool.map(stern, aufgaben, chunksize=1)
    t = pd.DataFrame([z for teil in ergebnisse for z in teil])
    t.to_csv(f"{ERG}/tess_sektoren.csv", index=False)
    pd.set_option("display.width", 250); pd.set_option("display.max_rows", 300)
    print(t.to_string())
