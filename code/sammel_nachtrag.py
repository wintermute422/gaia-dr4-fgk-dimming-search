"""NACHTRAEGLICH (post hoc): Der Sammeltest (Zusatz B), nach der Zeit aufgeloest.

Nicht Teil der festgeschriebenen Plaene. Entstanden am 19. Dezember 2026 beim
Schreiben des Papers, um zwei im Laborbuch offen gebliebene Auffaelligkeiten
zu klaeren:

  1. In den letzten 200 Tagen der Messzeit beginnen mehr bestaetigte dunkle
     Laeufe als im Mittel.
  2. Es gibt weniger helle Laeufe, als die Mischproben erwarten lassen
     (229 gegen 315,8).

Die Definitionen (schwacher Lauf, Bestaetigung in drei Farben, Mischproben)
sind die von sammeltest.py, unveraendert. Neu ist nur die Buchfuehrung:

  - Jeder Lauf wird dem Zeitabschnitt seines ersten Besuchs zugeordnet. In den
    Mischproben werden die Werte getauscht, die Zeitpunkte bleiben; ein Lauf
    einer Mischprobe gehoert also zum Zeitpunkt seines ersten Platzes. So
    gibt es eine Zufallserwartung je Zeitabschnitt.
  - Fuer jeden Lauf wird vermerkt, ob er zwei benachbarte Besuche enthaelt,
    die beide ueber der Schwelle der Hauptsuche liegen ("stark"). In der
    echten Reihenfolge kann das nicht vorkommen, weil solche Besuche als
    Ereignis der Hauptsuche (oder von Z1) vorher herausgenommen werden. In
    den Mischproben kann es vorkommen. Diese Laeufe blaehen die
    Zufallserwartung auf.

Ausgabe: ../ergebnisse/sammel_nachtrag.npz und Sammelzahlen auf dem Bildschirm.
Aufruf im Ordner code:  python sammel_nachtrag.py
"""
import sys
from multiprocessing import Pool
import numpy as np
import pandas as pd
import suche
import zusatzsuche as zs
import sammeltest as st
import trefferquote as tq

KANTEN = np.arange(1650.0, 3751.0, 100.0)      # Zeitabschnitte von 100 Tagen
NB = len(KANTEN) - 1
FENSTER = {"anfang": (1650, 2050), "mitte": (2050, 3250), "ende": (3250, 3750)}


def ein_stern(k):
    """Zaehlt Laeufe eines Sterns je Zeitabschnitt: [echt|zufall] x [dunkel|hell]
    x [alle|bestaetigt|alle ohne 'stark'|bestaetigt ohne 'stark']."""
    t, g, bp, rp, g0, bp0, rp0 = tq.stern(k)
    tab = tq.besuchstabelle_schnell(t, *tq.bereinige_schnell(g, bp, rp, g0, bp0, rp0))
    z, rel = tab["z"], tab["g"]
    if len(z) < 30:
        return None
    dunkel, info = zs.finde_ereignisse(z, rel, -1)
    hell, _ = zs.finde_ereignisse(z, rel, +1)
    if info["zu_unruhig"]:
        return None
    frei = np.ones(len(z), bool)
    for e in dunkel + hell:
        frei[e["i"]:e["j"] + 1] = False
    ab, b, c, zf = (rel - 1.0)[frei], tab["bp"][frei], tab["rp"][frei], z[frei]
    s_bp, s_rp = tab["streu"]["bp"], tab["streu"]["rp"]
    grenze = max(st.AB_MIN, st.AB_SIGMA * info["streu"])
    haupt = max(suche.TIEFE_MIN, suche.SIGMA_MIN * info["streu"])
    abschnitt = np.clip(np.digitize(zf, KANTEN) - 1, 0, NB - 1)
    rng = np.random.default_rng([20261219, int(k)])
    ordnungen = [np.arange(len(ab))] + [rng.permutation(len(ab)) for _ in range(st.MISCHUNGEN)]
    aus = np.zeros((2, 2, 4, NB))            # echt/zufall, dunkel/hell, Art, Abschnitt
    for ri, r in enumerate((-1, +1)):
        drin = r * ab > grenze
        if drin.sum() < st.LAUF_MIN:
            continue
        stark = r * ab > haupt
        for oi, o in enumerate(ordnungen):
            d, s = drin[o], stark[o]
            for i, j in st._laeufe(d):
                farbig = st._in_drei_farben(b[o], c[o], s_bp, s_rp, i, j, r)
                hat_stark = bool((s[i:j] & s[i + 1:j + 1]).any())
                w = 1.0 if oi == 0 else 1.0 / st.MISCHUNGEN
                a = abschnitt[i]              # Zeitpunkt des ersten Platzes
                aus[min(oi, 1), ri, 0, a] += w
                if farbig:
                    aus[min(oi, 1), ri, 1, a] += w
                if not hat_stark:
                    aus[min(oi, 1), ri, 2, a] += w
                    if farbig:
                        aus[min(oi, 1), ri, 3, a] += w
    besuche = np.bincount(abschnitt, minlength=NB)
    return k, aus, besuche


def bericht(a, besuche):
    ges = a.sum(axis=(0, 4))
    print("NACHTRAEGLICH (post hoc), nicht Teil der festgeschriebenen Plaene.")
    print(f"Brauchbare Sterne {len(a)}")
    for name, art in (("alle schwachen Laeufe", 0), ("in drei Farben bestaetigt", 1)):
        print(f"{name}: dunkel {ges[0,0,art]:.0f} (Zufall {ges[1,0,art]:.1f}), hell {ges[0,1,art]:.0f} (Zufall {ges[1,1,art]:.1f})")
    print("Laeufe der Mischproben mit zwei benachbarten 'starken' Besuchen (in echter Reihenfolge unmoeglich):")
    print(f"  alle: dunkel {ges[1,0,0]-ges[1,0,2]:.1f}, hell {ges[1,1,0]-ges[1,1,2]:.1f};  bestaetigt: dunkel {ges[1,0,1]-ges[1,0,3]:.1f}, hell {ges[1,1,1]-ges[1,1,3]:.1f}")
    print(f"  (echte Reihenfolge, Kontrolle: {ges[0,0,0]-ges[0,0,2]:.0f} und {ges[0,1,0]-ges[0,1,2]:.0f})")
    rng = np.random.default_rng(4)

    def schieflage(maske_abschnitt, art_echt, art_zufall):
        x = a[:, :, :, :, maske_abschnitt].sum(axis=4)        # Sterne x 2 x 2 x 4
        je = (x[:, 0, 0, art_echt] - x[:, 1, 0, art_zufall]) - (x[:, 0, 1, art_echt] - x[:, 1, 1, art_zufall])
        idx = rng.integers(0, len(je), (2000, len(je)))
        return je.sum(), je[idx].sum(axis=1).std()

    alle = np.ones(NB, bool)
    for name, ae, az in (("alle Laeufe, Zufall wie im Plan", 0, 0), ("alle Laeufe, Zufall ohne 'starke' Paare", 0, 2),
                         ("bestaetigt, Zufall wie im Plan", 1, 1), ("bestaetigt, Zufall ohne 'starke' Paare", 1, 3)):
        s, f = schieflage(alle, ae, az)
        print(f"Schieflage {name}: {s:.1f} +- {f:.1f}")
    mitte = 0.5 * (KANTEN[:-1] + KANTEN[1:])
    for name, (lo, hi) in FENSTER.items():
        m = (mitte >= lo) & (mitte < hi)
        s, f = schieflage(m, 1, 3)
        print(f"Zeitfenster {name} (Tag {lo} bis {hi}): Besuche {besuche[m].sum()}, bestaetigte dunkle {a[:,0,0,1][:,m].sum():.0f} "
              f"(Zufall {a[:,1,0,3][:,m].sum():.1f}), helle {a[:,0,1,1][:,m].sum():.0f} (Zufall {a[:,1,1,3][:,m].sum():.1f}), "
              f"Schieflage {s:.1f} +- {f:.1f}, je 10.000 Besuche {1e4*s/besuche[m].sum():.2f} +- {1e4*f/besuche[m].sum():.2f}")
    print("\nJe Zeitabschnitt (100 Tage): Besuche | bestaetigt dunkel echt, Zufall | alle hell echt, Zufall (ohne 'starke') | alle dunkel echt, Zufall")
    b4 = a.sum(axis=0)
    for i in range(NB):
        print(f"  {KANTEN[i]:.0f}: {besuche[i]:7d} | {b4[0,0,1,i]:5.0f} {b4[1,0,3,i]:6.1f} | {b4[0,1,0,i]:5.0f} {b4[1,1,2,i]:6.1f} | {b4[0,0,0,i]:5.0f} {b4[1,0,2,i]:6.1f}")


if __name__ == "__main__":
    if "--nur-bericht" in sys.argv:              # nur die gespeicherten Zaehlungen neu auswerten
        z = np.load("../ergebnisse/sammel_nachtrag.npz")
        bericht(z["laeufe"].astype(float), z["besuche"])
        sys.exit(0)
    tq.lade()
    with Pool(4) as pool:
        erg = [x for x in pool.imap(ein_stern, range(len(tq.D["ids"])), chunksize=200) if x is not None]
    ks = np.array([x[0] for x in erg])
    a = np.array([x[1] for x in erg])            # Sterne x 2 x 2 x 4 x NB
    besuche = np.array([x[2] for x in erg]).sum(axis=0)
    np.savez_compressed("../ergebnisse/sammel_nachtrag.npz", source_id=tq.D["ids"][ks], laeufe=a.astype(np.float32),
                        besuche=besuche, kanten=KANTEN)
    bericht(a, besuche)
