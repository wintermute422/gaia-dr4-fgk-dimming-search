"""Holt fuer ALLE Sterne der Stichprobe, ob sie in den Gaia-DR4-Tabellen der
Doppelsterne oder der Bedeckungsveraenderlichen stehen (Schritt 2 des
Analyseplans). Bisher (kandidaten_pruefung.py) war das nur fuer die Sterne mit
Ereignis abgefragt. Fuer die Haeufigkeit braucht man es fuer alle: Ein Stern,
den Schritt 1, 2 oder 4 ohnehin aussortiert haette, kann kein Kandidat werden
und gehoert nicht in den Nenner.

Abfrage in Stapeln von 2.000 Sternen (source_id IN (...)), ohne Anmeldung.
Ausgabe: ../daten/doppelsterne_dr4.csv mit einer Zeile je Stern und einer
Spalte (wahr/falsch) je Tabelle.

Aufruf im Ordner code:  python lade_doppelsterne.py
"""
import io
import time
import pandas as pd
import requests
from kandidaten_pruefung import DOPPEL, GAIA_TAP

TABELLEN = DOPPEL + ["vari_eclipsing_binary"]
STAPEL = 2000
ZIEL = "../daten/doppelsterne_dr4.csv"


def _tap(adql, timeout=300):
    fehler = None
    for versuch in range(4):
        try:
            r = requests.post(GAIA_TAP, data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql},
                              timeout=timeout)
            if r.status_code == 200 and not r.text.lstrip().startswith("<"):
                return pd.read_csv(io.StringIO(r.text))
            fehler = f"Status {r.status_code}"
        except requests.RequestException as f:
            fehler = str(f)
        time.sleep(10 * (versuch + 1))
    raise RuntimeError("Archiv antwortet nicht: " + str(fehler))


if __name__ == "__main__":
    ids = sorted(pd.read_csv("../daten/stichprobe_dr4.csv").source_id)
    aus = pd.DataFrame({"source_id": ids})
    for name in TABELLEN:
        drin = set()
        for i in range(0, len(ids), STAPEL):
            liste = ",".join(str(x) for x in ids[i:i + STAPEL])
            # TOP gross setzen: das Archiv kuerzt sonst grosse Antworten stillschweigend
            x = _tap(f"SELECT TOP 100000 source_id FROM gaiadr4.{name} WHERE source_id IN ({liste})")
            drin |= set(x.source_id)
        aus[name] = aus.source_id.isin(drin)
        print(name, int(aus[name].sum()), "Sterne", flush=True)
    aus.to_csv(ZIEL, index=False)
    print("geschrieben:", ZIEL)
