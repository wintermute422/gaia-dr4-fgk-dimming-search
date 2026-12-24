#!/usr/bin/env python3
"""Vergleicht den eigenen Abruf der RVS-Produkte der Nachbarsterne (rvs_abruf_nachbarn_holen.sh) mit den Dateien, die
der Gutachter abgerufen hat und mit denen rvs_spektren_nachbarn.py rechnet. Nachtraeglich (post hoc), 24.12.2026.

Verglichen wird der Inhalt jeder einzelnen Tabelle (SHA-256), nicht das Archiv, in dem sie steckt: der Gutachter hat je
Kandidat mehrere Sterne in einer Anfrage geholt, der eigene Abruf fragt jeden Stern einzeln. Die Dateien stammen von
einem fremden Dienst und werden nur gelesen. Aufruf im Ordner code/:  python3 rvs_abruf_nachbarn_vergleich.py
Ausgabe: ergebnisse/rvs_abruf_vergleich_nachbarn.csv und .log
"""
import glob
import hashlib
import io
import os
import re
import zipfile

import pandas as pd

ORDNER = "../daten/messreihen/rvs_epochen"
GUT = f"{ORDNER}/nachbarn"
EIGEN = f"{ORDNER}/eigener_abruf/nachbarn"
ERG = "../ergebnisse"


def tabellen(daten):
    """Name -> SHA-256 aller Tabellen in einer Antwort des Datenservers (ein Zip-Archiv, auch geschachtelt, oder eine einzelne Tabelle)."""
    if daten[:2] != b"PK":
        return {"": hashlib.sha256(daten).hexdigest()}
    aus = {}
    with zipfile.ZipFile(io.BytesIO(daten)) as z:
        for i in z.infolist():
            aus.update({(i.filename if not k else k): v for k, v in tabellen(z.read(i)).items()})
    return aus


def stern_in(name):
    m = re.search(r"DR4_(\d+)", name)
    return int(m.group(1)) if m else None


def main():
    wahl = pd.read_csv(f"{GUT}/auswahl_gutachter.csv")
    sterne = sorted(int(s) for s in wahl.nachbar.unique())
    # Tabellen des Gutachters je Stern, ueber alle seine Buendel; steht eine Tabelle in zwei Buendeln, muss sie gleich sein
    gut = {"EPOCH_SPECTRUM_RVS": {}, "EPOCH_PARAMETERS_RVS_SINGLE": {}}
    doppelt = 0
    for art, muster in (("EPOCH_SPECTRUM_RVS", "spektren_K*.bin"), ("EPOCH_PARAMETERS_RVS_SINGLE", "param_*.bin")):
        for f in sorted(glob.glob(f"{GUT}/{muster}")):
            for name, h in tabellen(open(f, "rb").read()).items():
                s = stern_in(name)
                alt = gut[art].setdefault(s, {}).get(os.path.basename(name))
                assert alt is None or alt == h, (f, name)          # dieselbe Tabelle in zwei Buendeln: gleicher Inhalt
                doppelt += alt is not None
                gut[art][s][os.path.basename(name)] = h
    zeilen, aus = [], []
    for sid in sterne:
        for art in ("EPOCH_SPECTRUM_RVS", "EPOCH_PARAMETERS_RVS_SINGLE"):
            g = gut[art].get(sid, {})
            pfad = f"{EIGEN}/{art}_{sid}.bin"
            z = {"source_id": sid, "produkt": art, "tabellen_gutachter": len(g), "eigener_abruf": os.path.exists(pfad), "tabellen_eigen": 0, "gleich": False}
            if z["eigener_abruf"]:
                eigen = tabellen(open(pfad, "rb").read())
                assert all(stern_in(n) in (sid, None) for n in eigen), (sid, art)
                z["tabellen_eigen"] = len(eigen)
                z["gleich"] = sorted(eigen.values()) == sorted(g.values())
            zeilen.append(z)
            aus.append(f"  {sid:>19} {art:<28} Gutachter {z['tabellen_gutachter']:>3} Tabellen; eigener Abruf: "
                       + (f"{z['tabellen_eigen']:>3} Tabellen, " + ("inhaltsgleich" if z["gleich"] else "ABWEICHEND") if z["eigener_abruf"] else "fehlt"))
    t = pd.DataFrame(zeilen)
    sp = t[t.produkt == "EPOCH_SPECTRUM_RVS"]
    kopf = (f"Eigener Abruf der RVS-Produkte der {len(sterne)} Nachbarsterne gegen die Abrufe des Gutachters: {int(t.eigener_abruf.sum())} von {len(t)} Antworten "
            f"selbst abgerufen, davon {int(t.gleich.sum())} inhaltsgleich; {int(sp.tabellen_eigen.sum())} von {int(sp.tabellen_gutachter.sum())} Spektren selbst abgerufen; "
            f"{doppelt} Tabellen stehen beim Gutachter in zwei Buendeln (gleicher Inhalt)")
    print(kopf); print("\n".join(aus))
    t.to_csv(f"{ERG}/rvs_abruf_vergleich_nachbarn.csv", index=False)
    open(f"{ERG}/rvs_abruf_vergleich_nachbarn.log", "w", encoding="utf-8").write(kopf + "\n" + "\n".join(aus) + "\n")


if __name__ == "__main__":
    main()
