"""Wendet die Zusatzsuchen (Z1 bis Z3) auf alle geladenen Messreihen an.

Vorher laeuft Schritt 1, die Regel fuer Einzelmessungen (reinigung.py).
Die Zahlen ohne Bereinigung werden zum Vergleich mitgezaehlt.

Aufruf im Ordner code:

  python zusatz_lauf.py --probe   Nur Sammelzahlen, keine einzelnen Sterne.
                                  Erlaubt, solange noch geladen wird.
  python zusatz_lauf.py           Der eigentliche Lauf. Schreibt die Tabellen
                                  nach ../ergebnisse/. Laeuft nur, wenn alle
                                  Sterne der Stichprobe geladen sind, damit
                                  niemand vorab Kandidaten sieht.

Ausgabe des eigentlichen Laufs:
  ergebnisse/zusatz_sterne.csv      eine Zeile je Stern: Kennzahlen und Trend
  ergebnisse/zusatz_ereignisse.csv  eine Zeile je Verdunkelung oder Aufhellung,
                                    mit Staerke und Farbe
  ergebnisse/zusatz_trends.csv      die Sterne, die die Trendregel erfuellen
"""
import glob
import os
import sys
import zipfile
import numpy as np
import pandas as pd
import zusatzsuche as zs
import reinigung

ORDNER = "../daten/messreihen"
STICHPROBE = "../daten/stichprobe_dr4.csv"
ZIEL = "../ergebnisse"

def sterne():
    """Liefert nacheinander die Messungen jedes geladenen Sterns."""
    for f in sorted(glob.glob(ORDNER + "/stapel_*.csv")):
        for _, d in pd.read_csv(f).groupby("source_id"):
            yield d
    for f in sorted(glob.glob(ORDNER + "/stapel_*.zip")):
        z = zipfile.ZipFile(f)
        for n in z.namelist():
            if n.endswith(".csv"):
                for _, d in pd.read_csv(z.open(n)).groupby("source_id"):
                    yield d

def lauf():
    stich = pd.read_csv(STICHPROBE).set_index("source_id")
    zeilen, ereignisse = [], []
    for d in sterne():
        sid = int(d.source_id.iloc[0])
        if sid not in stich.index:
            continue
        roh, _ = zs.untersuche_stern(d)          # nur zum Mitzaehlen, ohne Bereinigung
        zeile, er = zs.untersuche_stern(reinigung.bereinige(d))   # Schritt 1: Regel fuer Einzelmessungen
        zeile["roh_besuche"] = roh.get("besuche", 0)
        zeile["roh_brauchbar"] = bool(roh.get("besuche", 0) >= 30 and not roh.get("zu_unruhig", True))
        zeile["roh_verdunkelungen"] = roh.get("verdunkelungen", 0)
        zeile["roh_aufhellungen"] = roh.get("aufhellungen", 0)
        zeile["source_id"] = sid
        zeile["phot_g_mean_mag"] = stich.phot_g_mean_mag[sid]
        zeile["bp_rp"] = stich.bp_rp[sid]
        zeilen.append(zeile)
        ereignisse += [{"source_id": sid, **e} for e in er]
    s = pd.DataFrame(zeilen).drop_duplicates("source_id")
    e = pd.DataFrame(ereignisse)
    brauchbar = (s.besuche >= 30) & (~s.zu_unruhig.fillna(True).astype(bool))
    s["brauchbar"] = brauchbar
    t = zs.eiche_trends(s[brauchbar & np.isfinite(s.g_steigung)])
    s = s.join(t[["g_steigung_korr", "pop_streu", "pop_sigma"]])
    s["trendkandidat"] = False
    s.loc[t.index, "trendkandidat"] = t.apply(zs.trendkandidat, axis=1)
    return s, e, len(stich)

def sammelzahlen(s, e, gesamt):
    b = s[s.brauchbar]
    print(f"Geladen {len(s)} von {gesamt} Sternen, brauchbar {len(b)}")
    print(f"Sterne mit Verdunkelung {(b.verdunkelungen > 0).sum()}, mit Aufhellung {(b.aufhellungen > 0).sum()}")
    r = s[s.roh_brauchbar]
    print(f"Zum Vergleich ohne Bereinigung: brauchbar {len(r)}, mit Verdunkelung {(r.roh_verdunkelungen > 0).sum()}, "
          f"mit Aufhellung {(r.roh_aufhellungen > 0).sum()}; durch die Regel nicht mehr pruefbar {len(r) - len(b)}")
    if len(e):
        e = e[e.source_id.isin(b.source_id)]
        for r, name in ((-1, "Verdunkelungen"), (1, "Aufhellungen")):
            x = e[e.richtung == r]
            print(f"  {name}: {len(x)}; in drei Farben sichtbar {(x.drei_farben == 'ja').sum()}, "
                  f"nicht sichtbar {(x.drei_farben == 'nein').sum()}, nicht pruefbar {(x.drei_farben == 'nicht_pruefbar').sum()}")
            print("    Farbklassen der sichtbaren:", x[x.drei_farben == "ja"].klasse.value_counts().to_dict())
    k = s[s.trendkandidat]
    print(f"Trendkandidaten {len(k)}: dunkler {(k.g_steigung_korr < 0).sum()}, heller {(k.g_steigung_korr > 0).sum()}")
    print("  Farbklassen:", k.klasse.value_counts().to_dict())
    m = np.isfinite(s.g_steigung_korr)
    print(f"Streuung der Trends aller Sterne: {100 * 1.4826 * s.g_steigung_korr[m].abs().median():.3f} Prozent pro Jahr")

if __name__ == "__main__":
    s, e, gesamt = lauf()
    sammelzahlen(s, e, gesamt)
    if "--probe" in sys.argv:
        sys.exit(0)
    if len(s) < gesamt:
        print(f"\nNoch nicht alle Sterne geladen ({len(s)} von {gesamt}). "
              "Es werden keine Tabellen geschrieben. Fuer Sammelzahlen: --probe")
        sys.exit(1)
    os.makedirs(ZIEL, exist_ok=True)
    s.to_csv(ZIEL + "/zusatz_sterne.csv", index=False)
    e.to_csv(ZIEL + "/zusatz_ereignisse.csv", index=False)
    s[s.trendkandidat].to_csv(ZIEL + "/zusatz_trends.csv", index=False)
    print("Tabellen geschrieben nach", ZIEL)
