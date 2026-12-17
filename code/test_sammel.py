"""Probelauf fuer den Sammeltest (Zusatz B) mit den Probesternen.
Nur Sammelzahlen. Aufruf im Ordner code:  python test_sammel.py"""
import glob, sys
import numpy as np, pandas as pd
import reinigung, zusatzsuche as zs, sammeltest as st
from test_zusatz import mit_ereignis

rng = np.random.default_rng(17)

def lade(ordner="../daten/messreihen"):
    m = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(ordner + "/stapel_*.csv"))])
    return [d for _, d in m.groupby("source_id")]

def zaehle(sterne, veraendern=None):
    z = []
    for d in sterne:
        if veraendern is not None:
            d = veraendern(d)
        r = st.stern(zs.besuchstabelle(reinigung.bereinige(d)), rng)
        if r is not None:
            r.pop("laeufe")
            z.append(r)
    return pd.DataFrame(z)

if __name__ == "__main__":
    sterne = lade(next((a for a in sys.argv[1:] if not a.startswith("--")), "../daten/messreihen"))
    t0 = zaehle(sterne)
    print(f"Brauchbare Sterne {len(t0)}, Besuche {int(t0.besuche.sum())}")
    print(f"Einzelne Besuche ueber der Grenze: dunkel {int(t0.dunkel_einzeln.sum())}, hell {int(t0.hell_einzeln.sum())}")
    erg = {}
    for art, name in (("", "alle Laeufe"), ("_farbig", "in drei Farben bestaetigt")):
        a = erg[art] = st.auswertung(t0, rng, art)
        print(f"\n{name}:")
        print(f"  dunkel {a['dunkel']} (Zufall {a['dunkel_zufall']:.1f}), hell {a['hell']} (Zufall {a['hell_zufall']:.1f})")
        print(f"  Ueberschuss dunkel {a['ueberschuss_dunkel']:.1f} +- {a['fehler_dunkel']:.1f}, hell {a['ueberschuss_hell']:.1f} +- {a['fehler_hell']:.1f}")
        print(f"  Schieflage {a['schieflage']:.1f} +- {a['fehler']:.1f}")
    if "--kurz" in sys.argv:
        sys.exit(0)
    print("\nEinsetz-Test (graue Verdunkelung in jedem Stern): zusaetzliche bestaetigte dunkle Laeufe je Stern")
    print("Tiefe  Dauer  Ausbeute alle  Ausbeute bestaetigt")
    for tiefe in (0.005, 0.01, 0.015, 0.02):
        for dauer in (30, 100, 300):
            t1 = zaehle(sterne, lambda d: mit_ereignis(d, tiefe, dauer, -1, "grau"))
            aus = (t1.dunkel.sum() - t0.dunkel.sum()) / len(t1)
            ausf = (t1.dunkel_farbig.sum() - t0.dunkel_farbig.sum()) / len(t1)
            print(f"{100*tiefe:4.1f}%  {dauer:4d}      {aus:6.3f}        {ausf:6.3f}")
