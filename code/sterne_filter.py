"""Filter auf Sternebene fuer ALLE Sterne der Stichprobe (Schritte 1, 2 und 4
des Analyseplans), damit die Haeufigkeit auf den richtigen Nenner bezogen
werden kann: Ein Stern, den Schritt 1, 2 oder 4 ohnehin aussortiert haette,
kann kein Kandidat werden und gehoert nicht in den Nenner.

Die Regeln sind dieselben wie in kandidaten_pruefung.py (dort nur fuer die
Sterne mit Ereignis angewandt):
  s1     Gaia-Nachbar naeher als 5 Bogensekunden (daten/nachbarn_gaia.csv)
  doppel Eintrag in einer der DR4-Doppelsterntabellen (lade_doppelsterne.py)
  ver    vari_eclipsing_binary oder Gaia-Klasse ungleich SOLARLIKE
  s2     doppel oder ver
  s4     Infrarot-Ueberschuss nach infrarot.py (Zusatzplan 2, C)
  rot    in gaiadr4.vari_rotation_modulation (nur Kennzeichen)
  solar  Gaia-Klasse SOLARLIKE (nur Kennzeichen)

Entstanden NACH den eigentlichen Laeufen (19. Dezember 2026), fuer das Paper.
Voraussetzung: zusatz_lauf.py, zusatz2_lauf.py, lade_doppelsterne.py und
paper_daten.py sind gelaufen.

Aufruf im Ordner code:  python sterne_filter.py
Ausgabe: ../ergebnisse/sterne_filter.csv (eine Zeile je Stern)
"""
import pandas as pd
import suche
from kandidaten_pruefung import DOPPEL, NAH

ERG, DAT = "../ergebnisse", "../daten"

if __name__ == "__main__":
    s = pd.read_csv(f"{ERG}/zusatz_sterne.csv")[["source_id", "brauchbar", "besuche", "zu_unruhig",
                                                 "verdunkelungen", "aufhellungen"]]
    sp = pd.read_csv(f"{DAT}/stichprobe_dr4.csv")[["source_id", "phot_g_mean_mag", "bp_rp"]]
    t = sp.merge(s, on="source_id", how="left")
    t["brauchbar"] = t.brauchbar.fillna(False).astype(bool)
    t["besuche"] = t.besuche.fillna(0).astype(int)
    bz = pd.read_csv(f"{ERG}/besuchszahlen.csv")[["source_id", "roh_besuche", "roh_streu"]]
    t = t.merge(bz, on="source_id", how="left")
    t["roh_brauchbar"] = (t.roh_besuche >= 30) & (t.roh_streu <= suche.STREU_MAX)
    t = t.merge(pd.read_csv(f"{DAT}/doppelsterne_dr4.csv"), on="source_id", how="left")
    eig = pd.read_csv(f"{DAT}/dr4_eigenschaften.csv")[["source_id", "phot_variable_best_class"]]
    t = t.merge(eig, on="source_id", how="left")
    ir = pd.read_csv(f"{ERG}/zusatz2_sterne.csv")[["source_id", "infrarot"]]
    t = t.merge(ir, on="source_id", how="left")
    nb = pd.read_csv(f"{DAT}/nachbarn_gaia.csv")
    t["s1"] = t.source_id.isin(set(nb[nb.abstand < NAH].source_id))
    t["doppel"] = t[DOPPEL].any(axis=1)
    t["ver"] = t.vari_eclipsing_binary | (t.phot_variable_best_class.notna() & (t.phot_variable_best_class != "SOLARLIKE"))
    t["s2"] = t.doppel | t.ver
    t["s4"] = t.infrarot == "ueberschuss"
    t["rot"] = t.source_id.isin(set(pd.read_csv(f"{DAT}/rotation_dr4.csv").source_id))
    t["solar"] = t.phot_variable_best_class == "SOLARLIKE"
    spalten = (["source_id", "brauchbar", "besuche", "zu_unruhig", "verdunkelungen", "aufhellungen", "phot_g_mean_mag",
                "bp_rp", "roh_brauchbar"] + DOPPEL + ["vari_eclipsing_binary", "phot_variable_best_class", "infrarot",
                                                     "s1", "doppel", "ver", "s2", "s4", "rot", "solar"])
    t[spalten].to_csv(f"{ERG}/sterne_filter.csv", index=False)
    b = t.brauchbar
    neff = b & ~t.s1 & ~t.s2 & ~t.s4
    print(f"Sterne {len(t)}, brauchbar {b.sum()}, Nachbar <5 Bogensekunden {t.s1.sum()} (brauchbar {(b & t.s1).sum()}), "
          f"Schritt 2 {t.s2.sum()} (brauchbar {(b & t.s2).sum()}), Infrarot {t.s4.sum()} (brauchbar {(b & t.s4).sum()})")
    print(f"brauchbar und nach den Schritten 1, 2, 4 uebrig: {neff.sum()}")
