"""Doppelt gefuehrte Durchgaenge in den DR4-Messreihen der Stichprobe.

NACHTRAEGLICH bemerkt (19. Dezember 2026, beim Vergleich von Kandidat 13 mit
seinem Begleiter). Reine Bestandsaufnahme, aendert nichts an der Suche.

Manche Durchgaenge stehen zweimal in der Messreihe eines Sterns: gleiche Zeit
(auf Sekunden), gleiches Teleskop, gleiche Detektorreihe, aber zwei
Kennnummern (transit_id) und leicht verschiedene Helligkeiten. Die Suche
fasst Messungen innerhalb von 12 Stunden zu einem Besuch zusammen und nimmt
den Median; ein doppelter Durchgang zaehlt dort also doppelt, mehr nicht.

Aufruf im Ordner code:  python doppelte_durchgaenge.py > ../ergebnisse/doppelte_durchgaenge.log
"""
import numpy as np
import pandas as pd
import nachbarn
import trefferquote as tq

if __name__ == "__main__":
    a = pd.read_pickle(tq.SPEICHER)
    a = a[np.isfinite(a.g_obs_time.values.astype(float))].sort_values(["source_id", "g_obs_time"]).reset_index(drop=True)
    t = a.g_obs_time.values.astype(float)
    gleich = np.concatenate([(np.diff(a.source_id.values) == 0) & (np.abs(np.diff(t)) * 86400 < 5), [False]])
    i = np.where(gleich)[0]
    tel, reihe = nachbarn.teleskop_und_reihe(a.transit_id.values)
    print("Bestandsaufnahme, nachtraeglich. Durchgaenge mit Zeitangabe in G:", len(a))
    print(f"Paare von Eintraegen desselben Sterns, die weniger als 5 Sekunden auseinanderliegen: {len(i)} "
          f"({100 * len(i) / len(a):.2f} Prozent der Eintraege)")
    print(f"  davon gleiche Kennnummer: {int((a.transit_id.values[i] == a.transit_id.values[i + 1]).sum())}; "
          f"gleiches Teleskop und gleiche Detektorreihe: {int(((tel[i] == tel[i + 1]) & (reihe[i] == reihe[i + 1])).sum())}")
    v = a.g_flux.values[i].astype(float) / a.g_flux.values[i + 1].astype(float)
    p = np.nanpercentile(v, [5, 50, 95])
    print(f"  Verhaeltnis der beiden Helligkeiten in G: Median {p[1]:.4f}, 5. bis 95. Perzentil {p[0]:.4f} bis {p[2]:.4f}")
    mag = pd.read_csv("../daten/stichprobe_dr4.csv").set_index("source_id").phot_g_mean_mag
    m_paar, m_alle = mag.reindex(a.source_id.values[i]).values, mag.reindex(a.source_id.values).values
    for lo, hi in ((0, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 15)):
        n = ((m_alle >= lo) & (m_alle < hi)).sum()
        print(f"  G {lo} bis {hi}: {100 * ((m_paar >= lo) & (m_paar < hi)).sum() / max(n, 1):.2f} Prozent der Eintraege")
