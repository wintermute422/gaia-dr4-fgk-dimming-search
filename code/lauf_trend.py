"""NACHTRAEGLICH (post hoc): Der Sammeltest mit und ohne langsame Drift des Sterns.

Nicht Teil der festgeschriebenen Plaene. Entstanden am 19. Dezember 2026 beim
Gegenlesen des Papers, zusammen mit lauf_raender.py. Anlass: Die Rate der in
drei Farben bestaetigten dunklen Laeufe des Sammeltests (Zusatz B) ist am
Anfang und am Ende der Messzeit hoeher als in der Mitte, am Ende nur bei den
aktiveren Sternen. Vermutung: Der Sammeltest misst jede Abweichung am Median
ALLER Besuche. Aendert ein Stern seine Helligkeit langsam (etwa im Lauf eines
Aktivitaetszyklus), dann liegen seine ersten oder letzten Besuche am weitesten
vom Median entfernt, und dort ueberschreiten kleine Einbrueche die feste
Schwelle oefter.

Geprueft wird das so: Der Sammeltest wird dreimal gerechnet,
  0. wie festgeschrieben (Abweichung vom Median; muss sammel_nachtrag.py
     genau wiedergeben),
  1. nach Abzug einer Geraden je Stern und Farbe,
  2. nach Abzug einer Parabel je Stern und Farbe.
Gerade und Parabel werden an die Besuche ausserhalb der Ereignisse der
Hauptsuchen angepasst, mit bis zu dreimaligem Ausschluss von Ausreissern (mehr
als das Dreifache der ueblichen Schwankung des Sterns in der jeweiligen
Farbe). Die Schwelle eines Laufs (max(0,5 %, 3 x uebliche Schwankung),
Schwankung wie festgeschrieben), die Bestaetigung in drei Farben und die 200
Mischproben je Stern (gleiche Saat wie in sammel_nachtrag.py) bleiben
unveraendert.

Aufruf im Ordner code:  python lauf_trend.py            (rechnet, etwa 10 Minuten)
                        python lauf_trend.py --nur-bericht
Ausgabe: ../ergebnisse/lauf_trend.npz und Zahlen auf dem Bildschirm
(nach ../ergebnisse/lauf_trend.log umleiten).
"""
import sys
from multiprocessing import Pool
import numpy as np
import pandas as pd
from scipy.stats import poisson
import suche
import zusatzsuche as zs
import sammeltest as st
import trefferquote as tq
import aktivitaet as ak

KANTEN = np.arange(1650.0, 3751.0, 100.0)      # Zeitabschnitte von 100 Tagen
NB = len(KANTEN) - 1
GRADE = (None, 1, 2)                           # None = wie festgeschrieben
NAMEN = ("wie festgeschrieben (Median)", "nach Abzug einer Geraden", "nach Abzug einer Parabel")
FENSTER = {"anfang": (1650, 2050), "mitte": (2050, 3250), "ende": (3250, 3750)}


def _anpassung(z, y, grad, streu):
    """Polynom vom Grad grad durch (z, y), bis zu dreimal ohne Ausreisser neu angepasst. Gibt die Werte an allen z zurueck."""
    gut = np.isfinite(y)
    if gut.sum() < grad + 5:
        return np.zeros(len(y))
    x = (z - 2700.0) / 1000.0
    for _ in range(3):
        koeff = np.polyfit(x[gut], y[gut], grad)
        rest = y - np.polyval(koeff, x)
        grenze = 3.0 * (streu if np.isfinite(streu) and streu > 0 else np.nanstd(rest[gut]))
        neu = np.isfinite(y) & (np.abs(rest) <= grenze)
        if neu.sum() < grad + 5 or (neu == gut).all():
            break
        gut = neu
    return np.polyval(koeff, x)


def ein_stern(k):
    """Zaehlt Laeufe eines Sterns je Zeitabschnitt:
    [Variante] x [echt|zufall] x [dunkel|hell] x [alle|bestaetigt|alle ohne 'stark'|bestaetigt ohne 'stark'] x [Abschnitt]."""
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
    aus = np.zeros((len(GRADE), 2, 2, 4, NB))
    rand = np.zeros((len(GRADE), 2, 2))        # echte bestaetigte Laeufe: [Variante, dunkel|hell, am ersten|am letzten Besuch]
    rand_erw = np.zeros((len(GRADE), 2))       # dazu die Erwartung je Ende bei gleichmaessiger Lage: Summe von 1 / (n - p + 1)
    steigung = np.nan
    for vi, grad in enumerate(GRADE):
        if grad is None:
            a_, b_, c_ = ab, b, c
        else:
            fit_g = _anpassung(zf, ab, grad, info["streu"])
            a_ = ab - fit_g
            a_ = a_ - np.nanmedian(a_)
            # in Blau und Rot wird durch den eigenen Verlauf geteilt (die Werte bleiben um 1)
            b_ = b / (1.0 + _anpassung(zf, b - 1.0, grad, s_bp))
            c_ = c / (1.0 + _anpassung(zf, c - 1.0, grad, s_rp))
            if grad == 1:
                steigung = (fit_g[-1] - fit_g[0]) / max(zf[-1] - zf[0], 1.0) * 365.25
        rng = np.random.default_rng([20261219, int(k)])
        ordnungen = [np.arange(len(a_))] + [rng.permutation(len(a_)) for _ in range(st.MISCHUNGEN)]
        for ri, r in enumerate((-1, +1)):
            drin = r * a_ > grenze
            if drin.sum() < st.LAUF_MIN:
                continue
            stark = r * a_ > haupt
            for oi, o in enumerate(ordnungen):
                d, s = drin[o], stark[o]
                for i, j in st._laeufe(d):
                    farbig = st._in_drei_farben(b_[o], c_[o], s_bp, s_rp, i, j, r)
                    hat_stark = bool((s[i:j] & s[i + 1:j + 1]).any())
                    w = 1.0 if oi == 0 else 1.0 / st.MISCHUNGEN
                    a = abschnitt[i]              # Zeitpunkt des ersten Platzes
                    aus[vi, min(oi, 1), ri, 0, a] += w
                    if farbig:
                        aus[vi, min(oi, 1), ri, 1, a] += w
                    if not hat_stark:
                        aus[vi, min(oi, 1), ri, 2, a] += w
                        if farbig:
                            aus[vi, min(oi, 1), ri, 3, a] += w
                    if oi == 0 and farbig:
                        rand_erw[vi, ri] += 1.0 / (len(a_) - (j - i + 1) + 1)
                        if i == 0:
                            rand[vi, ri, 0] += 1
                        if j == len(a_) - 1:
                            rand[vi, ri, 1] += 1
    besuche = np.bincount(abschnitt, minlength=NB)
    return k, aus, rand, steigung, besuche, rand_erw


def schieflage(a, maske, art_echt, art_zufall, rng):
    """Schieflage (dunkler Ueberschuss minus heller Ueberschuss) samt Fehler aus 2000 Ziehungen der Sterne."""
    x = a[:, :, :, :, maske].sum(axis=4)              # Sterne x 2 x 2 x 4
    je = (x[:, 0, 0, art_echt] - x[:, 1, 0, art_zufall]) - (x[:, 0, 1, art_echt] - x[:, 1, 1, art_zufall])
    idx = rng.integers(0, len(je), (2000, len(je)))
    return je.sum(), je[idx].sum(axis=1).std()


def bericht(alle, rand, steigung, besuche, ids, rand_erw):
    print("NACHTRAEGLICH (post hoc), nicht Teil der festgeschriebenen Plaene.")
    print(f"Brauchbare Sterne {alle.shape[0]}")
    mitte = 0.5 * (KANTEN[:-1] + KANTEN[1:])
    ganz = np.ones(NB, bool)
    for vi, name in enumerate(NAMEN):
        a = alle[:, vi]
        ges = a.sum(axis=(0, 4))
        rng = np.random.default_rng(4)
        print(f"\n== {name} ==")
        print(f"alle schwachen Laeufe: dunkel {ges[0,0,0]:.0f} (Zufall {ges[1,0,0]:.1f}; ohne 'starke' Paare {ges[1,0,2]:.1f}), "
              f"hell {ges[0,1,0]:.0f} (Zufall {ges[1,1,0]:.1f}; ohne 'starke' Paare {ges[1,1,2]:.1f})")
        print(f"in drei Farben bestaetigt: dunkel {ges[0,0,1]:.0f} (Zufall {ges[1,0,1]:.1f}; ohne 'starke' Paare {ges[1,0,3]:.1f}), "
              f"hell {ges[0,1,1]:.0f} (Zufall {ges[1,1,1]:.1f}; ohne 'starke' Paare {ges[1,1,3]:.1f})")
        s, f = schieflage(a, ganz, 1, 1, rng)
        print(f"Schieflage bestaetigt, Zufall wie im Plan: {s:.1f} +- {f:.1f}")
        s, f = schieflage(a, ganz, 1, 3, rng)
        print(f"Schieflage bestaetigt, Zufall ohne 'starke' Paare: {s:.1f} +- {f:.1f}")
        print(f"bestaetigte dunkle Laeufe am ersten Besuch {rand[:,vi,0,0].sum():.0f}, am letzten {rand[:,vi,0,1].sum():.0f}; "
              f"bestaetigte helle am ersten {rand[:,vi,1,0].sum():.0f}, am letzten {rand[:,vi,1,1].sum():.0f}")
        print(f"bei gleichmaessiger Lage der Laeufe erwartet je Ende: dunkel {rand_erw[:,vi,0].sum():.1f}, hell {rand_erw[:,vi,1].sum():.1f}")
        for fname, (lo, hi) in FENSTER.items():
            m = (mitte >= lo) & (mitte < hi)
            s, f = schieflage(a, m, 1, 3, rng)
            print(f"Zeitfenster {fname} (Tag {lo} bis {hi}): Besuche {besuche[m].sum()}, bestaetigte dunkle {a[:,0,0,1][:,m].sum():.0f} "
                  f"(Zufall {a[:,1,0,3][:,m].sum():.1f}), helle {a[:,0,1,1][:,m].sum():.0f} (Zufall {a[:,1,1,3][:,m].sum():.1f}), "
                  f"Schieflage {s:.1f} +- {f:.1f}, je 10.000 Besuche {1e4*s/besuche[m].sum():.2f} +- {1e4*f/besuche[m].sum():.2f}")
    b4 = alle.sum(axis=0)                             # Variante x 2 x 2 x 4 x NB
    print("\nJe Zeitabschnitt (100 Tage): Besuche | bestaetigte dunkle Laeufe echt (Zufall ohne 'starke'): Median | Gerade | Parabel")
    for i in range(NB):
        print(f"  {KANTEN[i]:.0f}: {besuche[i]:7d} | " + " | ".join(f"{b4[vi,0,0,1,i]:4.0f} ({b4[vi,1,0,3,i]:5.1f})" for vi in range(len(GRADE))))
    s = steigung[np.isfinite(steigung)]
    print(f"\nangepasste Steigung in G (Prozent pro Jahr): Median {100*np.median(s):.3f}, 16. bis 84. Hundertstel {100*np.percentile(s,16):.3f} bis "
          f"{100*np.percentile(s,84):.3f}; Betrag ueber 0,1 bei {100*np.mean(np.abs(s) > 0.001):.1f} % der Sterne")
    n0, n1 = alle[:, 0, 0, 0, 1].sum(axis=1), alle[:, 1, 0, 0, 1].sum(axis=1)
    weg, bleibt = (n0 > 0) & (n1 == 0), (n0 > 0) & (n1 > 0)
    print(f"Sterne mit bestaetigtem dunklem Lauf: {int((n0 > 0).sum())}; davon nach Abzug der Geraden ohne Lauf {int(weg.sum())} "
          f"(Betrag der Steigung im Median {100*np.nanmedian(np.abs(steigung[weg])):.3f} Prozent pro Jahr, {100*np.mean(steigung[weg] < 0):.0f} % werden dunkler), "
          f"weiter mit Lauf {int(bleibt.sum())} (Betrag der Steigung im Median {100*np.nanmedian(np.abs(steigung[bleibt])):.3f}); "
          f"alle Sterne: {100*np.nanmedian(np.abs(steigung)):.3f}")

    # Schieflage je 100 Sterne nach Viertel des Aktivitaetsrangs (Rang wie in aktivitaet.py; Zufall wie im Plan)
    akt = pd.read_csv("../daten/aktivitaet_dr4.csv")
    sf = pd.read_csv("../ergebnisse/sterne_filter.csv")
    b = sf.merge(akt, on="source_id", how="left")
    b = b[b.brauchbar & b.activityindex.notna()].reset_index(drop=True)
    b["rang"], _ = ak.raenge(b)
    b = b[b.rang.notna()]
    viertel = pd.Series(np.minimum((b.rang.values * 4).astype(int), 3) + 1, index=b.source_id.values).reindex(ids).values
    print("\nSchieflage der bestaetigten Laeufe je 100 Sterne (Zufall wie im Plan), alle Sterne und nach Viertel des Aktivitaetsrangs:")
    for vi, name in enumerate(NAMEN):
        x = alle[:, vi].sum(axis=4)
        je = (x[:, 0, 0, 1] - x[:, 1, 0, 1]) - (x[:, 0, 1, 1] - x[:, 1, 1, 1])
        teile = [f"alle {100*je.mean():.2f} +- {100*je.std()/np.sqrt(len(je)):.2f}"]
        werte = []
        for q in (1, 2, 3, 4):
            m = viertel == q
            werte.append(100 * je[m].mean())
            teile.append(f"Viertel {q}: {100*je[m].mean():.2f} +- {100*je[m].std()/np.sqrt(m.sum()):.2f}")
        print(f"{name}: " + "; ".join(teile) + f"; Faktor {werte[3]/werte[0]:.1f}")
    print("\nBestaetigte dunkle Laeufe vor Tag 2050 im ruhigsten Viertel (Erwartung aus der Rate in Tag 2050-3250):")
    m = viertel == 1
    bf, bm = besuche[mitte < 2050].sum(), besuche[(mitte >= 2050) & (mitte < 3250)].sum()
    for vi, name in enumerate(NAMEN):
        nf = alle[m, vi, 0, 0, 1][:, mitte < 2050].sum()
        nm = alle[m, vi, 0, 0, 1][:, (mitte >= 2050) & (mitte < 3250)].sum()
        print(f"{name}: {nf:.0f} (erwartet {nm * bf / bm:.1f})")
    # dasselbe fuer die ruhigere und die aktivere Haelfte, am Anfang und am Ende der Messzeit
    print("\nBestaetigte dunkle Laeufe am Anfang (vor Tag 2050) und am Ende (ab Tag 3250) nach Haelfte des Aktivitaetsrangs "
          "(Erwartung aus der Rate der Haelfte in Tag 2050-3250; Poisson-Wahrscheinlichkeit fuer so viele oder mehr):")
    fr, mi, sp = mitte < 2050, (mitte >= 2050) & (mitte < 3250), mitte >= 3250
    for vi, name in enumerate(NAMEN):
        teile = []
        for hname, m in (("ruhigere Haelfte", (viertel == 1) | (viertel == 2)), ("aktivere Haelfte", (viertel == 3) | (viertel == 4))):
            x = alle[m, vi, 0, 0, 1].sum(axis=0)
            nm = x[mi].sum()
            for zname, zm in (("frueh", fr), ("spaet", sp)):
                erw = nm * besuche[zm].sum() / besuche[mi].sum()
                teile.append(f"{hname} {zname} {x[zm].sum():.0f} (erwartet {erw:.1f}; {poisson.sf(x[zm].sum() - 1, erw):.2g})")
        print(f"{name}: " + "; ".join(teile))


if __name__ == "__main__":
    if "--nur-bericht" in sys.argv:              # nur die gespeicherten Zaehlungen neu auswerten
        z = np.load("../ergebnisse/lauf_trend.npz")
        bericht(z["laeufe"].astype(float), z["rand"].astype(float), z["steigung"], z["besuche"], z["source_id"], z["rand_erwartung"])
        sys.exit(0)
    tq.lade()
    with Pool(4) as pool:
        erg = [x for x in pool.imap(ein_stern, range(len(tq.D["ids"])), chunksize=200) if x is not None]
    ks = np.array([x[0] for x in erg])
    a = np.array([x[1] for x in erg])            # Sterne x Variante x 2 x 2 x 4 x NB
    rand = np.array([x[2] for x in erg])
    steigung = np.array([x[3] for x in erg])
    besuche = np.array([x[4] for x in erg]).sum(axis=0)
    rand_erw = np.array([x[5] for x in erg])
    np.savez_compressed("../ergebnisse/lauf_trend.npz", source_id=tq.D["ids"][ks], laeufe=a.astype(np.float32),
                        rand=rand.astype(np.float32), rand_erwartung=rand_erw, steigung=steigung, besuche=besuche, kanten=KANTEN)
    bericht(a, rand, steigung, besuche, tq.D["ids"][ks], rand_erw)
