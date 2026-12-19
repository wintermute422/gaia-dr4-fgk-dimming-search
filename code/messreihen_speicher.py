"""Zwischenspeicher: alle Messreihen in EINER Tabelle (fuer schnelle Wiederholungslaeufe).

Die 2.041 Stapel (csv und zip) werden einmal gelesen und als eine einzige
Tabelle abgelegt (daten/messreihen/alle_messreihen.pkl, wird wie die Stapel
selbst nicht ins Archiv gelegt). Die Warnhinweis-Spalten werden dabei in
Zahlen zerlegt, damit die Regel fuer Einzelmessungen (reinigung.py) bei den
Einsetz-Tests nicht jedes Mal Text zerlegen muss.

Zusaetzliche Spalten:
  g0, bp0, rp0   Masken der Regel G1 bis G6 (alles ausser der Passprobe G7),
                 gerechnet mit denselben Zahlen wie reinigung.masken().
Die Passprobe G7 haengt von den Fluessen ab und wird in trefferquote.py nach
dem Einsetzen neu gerechnet. Dass beides zusammen dasselbe liefert wie
reinigung.masken(), prueft trefferquote.py --pruefe.

Aufruf im Ordner code:  python messreihen_speicher.py
"""
import glob
import sys
import zipfile
from multiprocessing import Pool
import numpy as np
import pandas as pd
import reinigung as rg

ORDNER = "../daten/messreihen"
ZIEL = ORDNER + "/alle_messreihen.pkl"
SPALTEN = ["source_id", "transit_id", "g_n_obs", "g_obs_time", "g_flux", "bp_obs_time", "bp_flux",
           "rp_obs_time", "rp_flux", "transit_acq_flags", "transit_proc_flags",
           "phot_ccd_proc_flags", "xp_ccd_info_flags"]


def lies(datei):
    teile = []
    if datei.endswith(".csv"):
        teile.append(pd.read_csv(datei, usecols=SPALTEN))
    else:
        z = zipfile.ZipFile(datei)
        for n in z.namelist():
            if n.endswith(".csv"):
                teile.append(pd.read_csv(z.open(n), usecols=SPALTEN))
    d = pd.concat(teile, ignore_index=True)
    # Masken G1 bis G6 genau wie in reinigung.masken(), nur ohne G7
    p = d.transit_proc_flags.values.astype(int)
    a = d.transit_acq_flags.values.astype(int)
    c = rg._felder(d.phot_ccd_proc_flags, 12)
    x = rg._felder(d.xp_ccd_info_flags, 2)
    af = np.bitwise_or.reduce(c[:, 1:10], axis=1)
    gf, bf, rf = (d[k].values.astype(float) for k in ("g_flux", "bp_flux", "rp_flux"))
    g = np.isfinite(gf) & (d.g_n_obs.values >= rg.G_DETEKTOREN_MIN)
    g &= (p & 15) == rg.BILDAUSWERTUNG
    g &= (p & rg.PROC_FARBE) == 0
    g &= (p & rg.PROC_STOERUNG) == 0
    g &= (af & rg.AF_STOERUNG) == 0
    g &= (a & rg.ACQ_FENSTER_2D) != 0
    bp = np.isfinite(bf) & ((a & (1 << 1 | 1 << 3)) == 0) & ((c[:, 10] & rg.XP_STOERUNG) == 0) & (x[:, 0] == 0)
    rp = np.isfinite(rf) & ((a & (1 << 0 | 1 << 2)) == 0) & ((c[:, 11] & rg.XP_STOERUNG) == 0) & (x[:, 1] == 0)
    d["g0"], d["bp0"], d["rp0"] = g, bp, rp
    return d.drop(columns=["phot_ccd_proc_flags", "xp_ccd_info_flags"])


if __name__ == "__main__":
    dateien = sorted(glob.glob(ORDNER + "/stapel_*.csv")) + sorted(glob.glob(ORDNER + "/stapel_*.zip"))
    with Pool(4) as pool:
        teile = pool.map(lies, dateien, chunksize=8)
    alle = pd.concat(teile, ignore_index=True)
    # Reihenfolge der Zeilen je Stern bleibt wie in den Dateien (wichtig fuer G7 nicht, aber sauber)
    alle = alle.drop_duplicates(["source_id", "transit_id"]) if "--ohne-doppelte" in sys.argv else alle
    alle.to_pickle(ZIEL)
    print(f"{len(dateien)} Stapel, {alle.source_id.nunique()} Sterne, {len(alle)} Messungen nach {ZIEL}")
