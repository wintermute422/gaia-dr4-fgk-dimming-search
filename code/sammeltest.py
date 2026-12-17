"""Zusatz B: Sammeltest unterhalb der Einzelschwelle (Zusatzplan 2, Entwurf).

Die Hauptsuche fragt je Stern: Gibt es ein Ereignis ueber 2 Prozent? Der
Sammeltest fragt ueber ALLE ruhigen Sterne zugleich: Gibt es mehr schwache,
zusammenhaengende Verdunkelungen als schwache, zusammenhaengende Aufhellungen,
und mehr, als der Zufall erwarten laesst?

Begriffe:
  schwacher Lauf  = mindestens LAUF_MIN Besuche in Folge, die alle in dieselbe
                    Richtung um mehr als max(AB_MIN, AB_SIGMA * streu) vom
                    Normalwert abweichen. Besuche, die zu einem Ereignis der
                    Hauptsuche oder der Aufhellungssuche gehoeren, zaehlen
                    nicht mit (die sind dort schon gezaehlt).
  Mischprobe      = dieselben Besuche eines Sterns in zufaelliger Reihenfolge.
                    Das erhaelt die Verteilung der Abweichungen (auch ihre
                    Schieflage durch Fehlmessungen), zerstoert aber jeden
                    zeitlichen Zusammenhang. Die Zahl der Laeufe in den
                    Mischproben ist die Zufallserwartung.
  Ueberschuss     = gezaehlte Laeufe minus Zufallserwartung, je Richtung.
  Schieflage      = Ueberschuss dunkel minus Ueberschuss hell. Sternflecken,
                    Zyklen und Trends machen Laeufe in beide Richtungen; nur
                    die Schieflage spricht fuer zusaetzliche Verdunkelungen.
"""
import numpy as np
import suche
import zusatzsuche as zs

AB_MIN = 0.005      # Abweichung mindestens 0,5 Prozent
AB_SIGMA = 3.0      # und mindestens das Dreifache der ueblichen Schwankung
LAUF_MIN = 2        # mindestens zwei Besuche in Folge
MISCHUNGEN = 200    # Zahl der Mischproben je Stern


def _laeufe(drin):
    """Findet Folgen von mindestens LAUF_MIN wahren Werten. Gibt eine Liste
    (erster, letzter Besuch) zurueck."""
    kanten = np.diff(np.concatenate([[0], drin.astype(int), [0]]))
    anfang, ende = np.where(kanten == 1)[0], np.where(kanten == -1)[0] - 1
    return [(i, j) for i, j in zip(anfang, ende) if j - i + 1 >= LAUF_MIN]


def _in_drei_farben(bp, rp, s_bp, s_rp, i, j, r):
    """Ist der Lauf auch in Blau und Rot zu sehen? Gleiche Definition wie im
    Zusatzplan (Z2): beide Kanaele weichen in dieselbe Richtung ab, jeweils mit
    mindestens 3-fachem Fehler, gemessen in den Besuchen mit beiden Kanaelen."""
    b, c = bp[i:j + 1], rp[i:j + 1]
    beide = np.isfinite(b) & np.isfinite(c) & (b > 0) & (c > 0)
    n = beide.sum()
    if n == 0 or not (np.isfinite(s_bp) and np.isfinite(s_rp)):
        return False
    return bool(r * np.log(b[beide]).mean() >= zs.SICHTBAR_SIGMA * s_bp / np.sqrt(n)
                and r * np.log(c[beide]).mean() >= zs.SICHTBAR_SIGMA * s_rp / np.sqrt(n))


def stern(tab, rng):
    """Zaehlt die schwachen Laeufe eines Sterns, alle und die in drei Farben
    bestaetigten. Gibt None zurueck, wenn der Stern nicht brauchbar ist
    (weniger als 30 Besuche oder zu unruhig)."""
    gut = np.isfinite(tab["g"])
    z, rel, bp, rp = tab["z"][gut], tab["g"][gut], tab["bp"][gut], tab["rp"][gut]
    if len(z) < 30:
        return None
    dunkel, info = zs.finde_ereignisse(z, rel, -1)
    hell, _ = zs.finde_ereignisse(z, rel, +1)
    if info["zu_unruhig"]:
        return None
    frei = np.ones(len(z), bool)
    for e in dunkel + hell:
        frei[e["i"]:e["j"] + 1] = False
    ab, bp, rp, zf = (rel - 1.0)[frei], bp[frei], rp[frei], z[frei]
    laeufe = []
    s_bp, s_rp = tab["streu"]["bp"], tab["streu"]["rp"]
    grenze = max(AB_MIN, AB_SIGMA * info["streu"])
    aus = {"besuche": int(frei.sum()), "streu": info["streu"]}
    ordnungen = [np.arange(len(ab))] + [rng.permutation(len(ab)) for _ in range(MISCHUNGEN)]
    for name, r in (("dunkel", -1), ("hell", +1)):
        drin = r * ab > grenze
        aus[name + "_einzeln"] = int(drin.sum())
        alle, farbig = [], []
        for o in ordnungen:
            l = _laeufe(drin[o]) if drin.sum() >= LAUF_MIN else []
            alle.append(len(l))
            farbig.append(sum(_in_drei_farben(bp[o], rp[o], s_bp, s_rp, i, j, r) for i, j in l))
        aus[name], aus[name + "_zufall"] = alle[0], float(np.mean(alle[1:]))
        aus[name + "_farbig"], aus[name + "_farbig_zufall"] = farbig[0], float(np.mean(farbig[1:]))
        # Die echten Laeufe einzeln merken (fuer die Nachbar-Kontrolle)
        for i, j in (_laeufe(drin) if drin.sum() >= LAUF_MIN else []):
            laeufe.append({"richtung": r, "beginn": zf[i], "ende": zf[j], "punkte": j - i + 1,
                           "staerke": float(r * ab[i:j + 1].mean()),
                           "farbig": _in_drei_farben(bp, rp, s_bp, s_rp, i, j, r)})
    aus["laeufe"] = laeufe
    return aus


def auswertung(t, rng, art="", ziehungen=2000):
    """t: Tabelle mit einer Zeile je Stern (Spalten wie aus stern()).
    art = ""        alle schwachen Laeufe
    art = "_farbig" nur die in drei Farben bestaetigten
    Gibt Summen, Ueberschuesse, Schieflage und deren Unsicherheit zurueck.
    Die Unsicherheit kommt aus dem Ziehen mit Zuruecklegen ueber die Sterne
    (Bootstrap), weil Laeufe desselben Sterns nicht unabhaengig sind."""
    d, h = t["dunkel" + art], t["hell" + art]
    dz, hz = t["dunkel" + art + "_zufall"], t["hell" + art + "_zufall"]
    ud, uh = (d - dz).values, (h - hz).values
    n = len(t)
    idx = rng.integers(0, n, (ziehungen, n))
    return {"sterne": n, "dunkel": int(d.sum()), "hell": int(h.sum()),
            "dunkel_zufall": float(dz.sum()), "hell_zufall": float(hz.sum()),
            "ueberschuss_dunkel": float(ud.sum()), "ueberschuss_hell": float(uh.sum()),
            "fehler_dunkel": float(ud[idx].sum(axis=1).std()), "fehler_hell": float(uh[idx].sum(axis=1).std()),
            "schieflage": float((ud - uh).sum()), "fehler": float((ud - uh)[idx].sum(axis=1).std())}


def obergrenze(schieflage, fehler, sterne, ausbeute):
    """95-Prozent-Obergrenze fuer den Anteil der Sterne mit einem Ereignis,
    das im Einsetz-Test im Mittel 'ausbeute' zusaetzliche dunkle Laeufe je
    Stern erzeugt."""
    return max(schieflage, 0.0) / (sterne * ausbeute) + 1.645 * fehler / (sterne * ausbeute)
