"""NACHTRAEGLICH (post hoc): Tabbys Stern mit der festgeschriebenen Kette.

Nicht Teil der festgeschriebenen Plaene und nicht Teil der Stichprobe (der
Stern ist rund 450 pc entfernt). Fuer die Diskussion im Paper: Haette die
Suche den bekanntesten Stern dieser Art in Gaia DR4 gefunden?

Liest daten/tabbys_stern_dr4.csv (Gaia DR4 2081900940499099136, Messreihe vom
Gaia-Archiv) und wendet unveraendert an: Regel fuer Einzelmessungen
(reinigung.py), Besuche, Regel der Hauptsuche, Farbpruefung und Trend (Z3,
ohne den Vergleich mit allen Sternen, weil der Stern nicht zur Stichprobe
gehoert).

Aufruf im Ordner code:  python tabbys_stern.py
"""
import numpy as np
import pandas as pd
import reinigung
import suche
import zusatzsuche as zs

if __name__ == "__main__":
    d = pd.read_csv("../daten/tabbys_stern_dr4.csv")
    roh = zs.besuchstabelle(d)
    rein = reinigung.bereinige(d)
    tab = zs.besuchstabelle(rein)
    g_gueltig = int(np.isfinite(rein.g_flux.values).sum())
    print("NACHTRAEGLICH (post hoc), nicht Teil der festgeschriebenen Plaene.")
    print(f"Durchgaenge: {len(d)}, davon mit gueltigem G nach der Regel fuer Einzelmessungen: {g_gueltig}")
    print(f"Besuche: roh {len(roh['z'])}, bereinigt {len(tab['z'])}; Tage {tab['z'].min():.1f} bis {tab['z'].max():.1f}; "
          f"mittlerer Abstand (Median) {np.median(np.diff(tab['z'])):.1f} Tage")
    print("uebliche Schwankung (Prozent): " + ", ".join(f"{k.upper()} {100 * tab['streu'][k]:.2f}" for k in zs.KANAELE))
    dunkel, info = zs.finde_ereignisse(tab["z"], tab["g"], -1)
    hell, _ = zs.finde_ereignisse(tab["z"], tab["g"], +1)
    grenze = max(suche.TIEFE_MIN, suche.SIGMA_MIN * info["streu"])
    print(f"Schwelle der Hauptsuche: {100 * grenze:.2f} Prozent; Verdunkelungen: {len(dunkel)}, Aufhellungen: {len(hell)}, "
          f"zu unruhig: {info['zu_unruhig']}")
    o = np.argsort(tab["g"])[:5]
    print("tiefste Besuche (Tag, G, BP, RP in Prozent unter dem Normalwert):")
    for i in o:
        print(f"   {tab['z'][i]:8.1f}  {100 * (1 - tab['g'][i]):5.2f}  {100 * (1 - tab['bp'][i]):5.2f}  {100 * (1 - tab['rp'][i]):5.2f}")
    v = zs.verblassen(tab, dunkel + hell)
    print(f"Trend in G: {100 * v['g_steigung']:+.2f} +- {100 * v['g_fehler']:.2f} Prozent pro Jahr; "
          f"erste Haelfte {100 * v['g_haelfte1']:+.2f}, zweite Haelfte {100 * v['g_haelfte2']:+.2f}; stetig: {v['stetig']}")
    print(f"Trend in BP: {100 * v['bp_steigung']:+.2f} +- {100 * v['bp_fehler']:.2f}; in RP: {100 * v['rp_steigung']:+.2f} +- {100 * v['rp_fehler']:.2f}")
