#!/usr/bin/env python3
"""Vergleicht den eigenen Abruf der RVS-Produkte (rvs_abruf_holen.sh) mit den Dateien, die der Gutachter abgerufen hat
und mit denen rvs_spektren_ereignisse.py rechnet. Nachtraeglich (post hoc), 23.12.2026, zwoelfte Runde.

Verglichen wird der Inhalt jeder einzelnen Tabelle (SHA-256), nicht das Archiv, in dem sie steckt. Die Dateien stammen von
einem fremden Dienst und werden nur gelesen. Aufruf im Ordner code/:  python3 rvs_abruf_vergleich.py
Ausgabe: ergebnisse/rvs_abruf_vergleich.csv und .log
"""
import hashlib
import io
import os
import zipfile

import pandas as pd

import gutachten_gemeinsam as gg

ORDNER = "../daten/messreihen/rvs_epochen"
EIGEN = f"{ORDNER}/eigener_abruf"
ERG = "../ergebnisse"
BEGLEITER13 = 5296896205962076416


def tabellen(daten):
    """Name -> SHA-256 aller Tabellen in einer Antwort des Datenservers (ein Zip-Archiv, auch geschachtelt, oder eine einzelne Tabelle)."""
    if daten[:2] != b"PK":
        return {"": hashlib.sha256(daten).hexdigest()}
    aus = {}
    with zipfile.ZipFile(io.BytesIO(daten)) as z:
        for i in z.infolist():
            aus.update({(i.filename if not k else k): v for k, v in tabellen(z.read(i)).items()})
    return aus


def main():
    sterne = [(str(nr), int(sid)) for sid, nr in sorted(gg.NUMMER.items(), key=lambda x: x[1])] + [("13B", BEGLEITER13)]
    assert len(sterne) == 14
    with zipfile.ZipFile(f"{ORDNER}/parameter_alle.zip") as z:
        par_gutachter = {i.filename: hashlib.sha256(z.read(i)).hexdigest() for i in z.infolist()}
    zeilen, aus = [], []
    for nr, sid in sterne:
        for art in ("EPOCH_SPECTRUM_RVS", "EPOCH_PARAMETERS_RVS_SINGLE"):
            if art == "EPOCH_SPECTRUM_RVS":
                gut = tabellen(open(f"{ORDNER}/spektren_{sid}.zip", "rb").read())
            else:
                gut = {k: v for k, v in par_gutachter.items() if str(sid) in k}
            pfad = f"{EIGEN}/{art}_{sid}.bin"
            z = {"nr": nr, "source_id": sid, "produkt": art, "tabellen_gutachter": len(gut), "eigener_abruf": os.path.exists(pfad),
                 "tabellen_eigen": 0, "gleich": False}
            if z["eigener_abruf"]:
                eigen = tabellen(open(pfad, "rb").read())
                z["tabellen_eigen"] = len(eigen)
                z["gleich"] = sorted(eigen.values()) == sorted(gut.values())
            zeilen.append(z)
            aus.append(f"  {nr:>3} {art:<28} Gutachter {z['tabellen_gutachter']:>3} Tabellen; eigener Abruf: "
                       + (f"{z['tabellen_eigen']:>3} Tabellen, " + ("inhaltsgleich" if z["gleich"] else "ABWEICHEND") if z["eigener_abruf"] else "fehlt"))
    t = pd.DataFrame(zeilen)
    kopf = (f"Eigener Abruf der RVS-Produkte gegen die Abrufe des Gutachters: {int(t.eigener_abruf.sum())} von {len(t)} Antworten selbst abgerufen, "
            f"davon {int(t.gleich.sum())} inhaltsgleich; {int(t.tabellen_eigen[t.produkt == 'EPOCH_SPECTRUM_RVS'].sum())} Spektren selbst abgerufen")
    print(kopf); print("\n".join(aus))
    t.to_csv(f"{ERG}/rvs_abruf_vergleich.csv", index=False)
    open(f"{ERG}/rvs_abruf_vergleich.log", "w", encoding="utf-8").write(kopf + "\n" + "\n".join(aus) + "\n")


if __name__ == "__main__":
    main()
