"""Hinweise der Gaia-Auswertung an den Messungen der Kandidaten-Ereignisse.

NACHTRAEGLICH (nach den eigentlichen Laeufen, fuer das Paper). Loest Punkt 5
des Pruefpakets ein (Zusatzplan 2, D) und die Ankuendigung im Regelblatt:
Die Hinweise "von der Gaia-Auswertung als Ausreisser verworfen"
(phot_ccd_proc_flags, Bit 6 und Bit 7) werden in der Suche bewusst nicht
benutzt, weil eine echte Verdunkelung sie selbst ausloesen wuerde. Hier werden
sie fuer die Sterne, die die Filter 1 bis 4 ueberstanden haben, als
Nebeninformation ausgezaehlt.

Je Stern: wie viele gueltige G-Durchgaenge in den Ereignis-Besuchen liegen,
bei wie vielen davon mindestens einer der neun G-Detektoren Bit 6 oder Bit 7
traegt, und dieselben Zahlen ausserhalb des Ereignisses.

Die Liste vari_epoch_flags steht nicht in den geladenen Messreihen und ist
hier nicht ausgewertet (nachgeholt am 21.12.2026 in gutachten_vari_flags.py).

Berichtigt am 21. Dezember 2026 (Gutachten, Befund G-036): Die Durchgaenge
eines Ereignisses werden ueber die Zugehoerigkeit zu den Ereignisbesuchen
bestimmt (ereignisbesuche.py), nicht mehr ueber ein Zeitfenster von einem
halben Tag um die mittleren Zeiten. Das Zeitfenster liess beim ersten Besuch
von Kandidat 13, der laenger als einen Tag dauert, einen Durchgang aus
(54 statt 55 Ereignis-Durchgaenge).

Aufruf im Ordner code:  python kandidaten_hinweise.py
Ausgabe: ../ergebnisse/kandidaten_gaia_hinweise.csv
"""
import glob
import zipfile
import numpy as np
import pandas as pd
import reinigung as rg
import trefferquote as tq
import ereignisbesuche as eb

ERG, ORDNER = "../ergebnisse", "../daten/messreihen"


def lies_stapel(nummer):
    for datei in glob.glob(f"{ORDNER}/stapel_{nummer}.*"):
        if datei.endswith(".csv"):
            return pd.read_csv(datei)
        z = zipfile.ZipFile(datei)
        return pd.concat([pd.read_csv(z.open(n)) for n in z.namelist() if n.endswith(".csv")], ignore_index=True)
    raise FileNotFoundError(nummer)


if __name__ == "__main__":
    k = pd.read_csv(f"{ERG}/kandidaten_verdunkelungen.csv")
    k = k[k.bleibt_nach_1_bis_4].sort_values("ausschlag")
    liste = pd.read_csv("../daten/stapel_liste.csv", dtype=str)
    wo = {int(s): r.stapel for r in liste.itertuples() for s in r.source_ids.split()}
    D = tq.lade()
    zeilen = []
    for sid, ereignisse in k.groupby("source_id", sort=False):
        d = lies_stapel(wo[int(sid)])
        d = d[d.source_id == sid].copy()
        g, _, _ = rg.masken(d)
        c = rg._felder(d.phot_ccd_proc_flags, 12)
        af = np.bitwise_or.reduce(c[:, 1:10], axis=1)
        b6, b7 = (af & (1 << 6)) != 0, (af & (1 << 7)) != 0
        t = d.g_obs_time.values.astype(float)
        im = np.zeros(len(d), bool)
        for e in ereignisse.itertuples():
            im |= eb.dazu(t, eb.spannen(D, sid, e.beginn, e.ende))
        zeilen.append({"source_id": sid, "ausschlag": ereignisse.ausschlag.max(),
                       "ereignis_durchgaenge": int((im & np.isfinite(t)).sum()), "ereignis_gueltig": int((im & g).sum()),
                       "ereignis_bit6": int((im & g & b6).sum()), "ereignis_bit7": int((im & g & b7).sum()),
                       "ereignis_bit6_oder_7_alle": int((im & (b6 | b7)).sum()),
                       "sonst_gueltig": int((~im & g).sum()), "sonst_bit6": int((~im & g & b6).sum()),
                       "sonst_bit7": int((~im & g & b7).sum())})
    aus = pd.DataFrame(zeilen)
    aus.to_csv(f"{ERG}/kandidaten_gaia_hinweise.csv", index=False)
    pd.set_option("display.width", 250)
    print(aus.to_string())
    print("Summe:", aus.drop(columns=["source_id", "ausschlag"]).sum().to_dict())
