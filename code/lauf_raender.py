"""NACHTRAEGLICH (post hoc): Schwache Laeufe am Anfang und am Ende der Messzeit.

Nicht Teil der festgeschriebenen Plaene. Entstanden am 19. Dezember 2026 beim
Gegenlesen des Papers. Anlass: Die Rate der in drei Farben bestaetigten
dunklen Laeufe des Sammeltests (Zusatz B) ist in den ersten 400 und in den
letzten 400 Tagen der Messzeit hoeher als dazwischen. Die Gaia-DR4-
Dokumentation (Abschnitt 1.3.4, Tabelle 1.13) nennt Nachfokussierungen beider
Teleskope am 11. Juli 2017 (Tag 2748) und am 3. Dezember 2018 (Tag 3258); ab
dem 17. Juli 2019 (Tag 3484) galt ein Abtastgesetz mit umgekehrter
Praezession (Abschnitt 1.3.2, Tabelle 1.10).

Gefragt wird:
  1. Wie viele Laeufe enthalten den ersten oder den letzten Besuch ihres
     Sterns (genauer: den ersten oder letzten Besuch ausserhalb der Ereignisse
     der Hauptsuchen, denn nur dort sucht der Sammeltest)?
  2. Gibt es einen Sprung an den Tagen der Nachfokussierungen oder beim
     Wechsel des Abtastgesetzes?
  3. Haengt die Rate der Laeufe vom zeitlichen Abstand zweier aufeinander
     folgender Besuche ab, und erklaert die Verteilung dieser Abstaende den
     Zeitverlauf?
  4. Sitzt der Ueberschuss am Anfang und am Ende bei den aktiven oder bei
     allen Sternen (Viertel des Aktivitaetsrangs wie in aktivitaet.py)?
  5. Zum Vergleich: Wie viele Ereignisse der Hauptsuche enthalten den ersten
     oder letzten Besuch ihres Sterns?

Die Laeufe selbst kommen unveraendert aus ergebnisse/zusatz2_laeufe.csv
(sammeltest.py, festgeschrieben), die Ereignisse aus zusatz_ereignisse.csv.
Ob der Zeitverlauf von langsamen Aenderungen der Sterne kommt, prueft
lauf_trend.py.

Aufruf im Ordner code:  python lauf_raender.py > ../ergebnisse/lauf_raender.log
Ausgabe: ../ergebnisse/lauf_raender.csv und Zahlen auf dem Bildschirm.
"""
from multiprocessing import Pool
import numpy as np
import pandas as pd
from scipy import stats
import zusatzsuche as zs
import trefferquote as tq
import aktivitaet as ak

ERG, DAT = "../ergebnisse", "../daten"
KANTEN = np.arange(1650.0, 3751.0, 100.0)
FENSTER = (("frueh", 1650, 2050), ("mitte", 2050, 3250), ("spaet", 3250, 3750))
TAGE = (("Nachfokussierung 11.07.2017", 2748.4), ("Nachfokussierung 03.12.2018", 3258.8), ("Abtastgesetz 17.07.2019", 3484.0))
KLASSEN = (0.5, 5.0, 10.0, 20.0, 30.0, 45.0, 70.0, 100.0, 1.0e4)   # Abstand zweier Besuche in Tagen


def ein_stern(k):
    """Besuchszeiten eines brauchbaren Sterns und die Maske der Besuche ausserhalb der Ereignisse der Hauptsuchen."""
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
    return k, z, frei


def main():
    tq.lade()
    with Pool(4) as pool:
        erg = [x for x in pool.imap(ein_stern, range(len(tq.D["ids"])), chunksize=200) if x is not None]
    ids = tq.D["ids"]
    zeilen, paare = [], []
    for k, z, frei in erg:
        zf = z[frei]
        zeilen.append((ids[k], len(z), z[0], z[-1], len(zf), zf[0], zf[-1]))
        paare.append((np.full(len(zf) - 1, ids[k], dtype=np.int64), zf[:-1], np.diff(zf)))
    st = pd.DataFrame(zeilen, columns=["source_id", "n", "erster", "letzter", "n_frei", "erster_frei", "letzter_frei"]).set_index("source_id")
    paar = pd.DataFrame({"source_id": np.concatenate([x[0] for x in paare]), "z": np.concatenate([x[1] for x in paare]),
                         "dz": np.concatenate([x[2] for x in paare])})
    besuche = np.histogram(np.concatenate([z[frei] for _, z, frei in erg]), KANTEN)[0]

    l = pd.read_csv(ERG + "/zusatz2_laeufe.csv")
    l = l.join(st, on="source_id")
    l["am_anfang"] = l.beginn <= l.erster_frei + 1e-6
    l["am_ende"] = l.ende >= l.letzter_frei - 1e-6
    l["dauer"] = l.ende - l.beginn
    schl = paar.set_index(["source_id", paar.z.round(5)]).dz
    schl = schl[~schl.index.duplicated()]
    l["abstand"] = [schl.get((s, round(z, 5)), np.nan) for s, z in zip(l.source_id, l.beginn)]
    assert l.abstand.notna().all(), "Abstand nicht fuer jeden Lauf gefunden"
    l.to_csv(ERG + "/lauf_raender.csv", index=False)
    d = l[(l.richtung == -1) & l.farbig]
    h = l[(l.richtung == +1) & l.farbig]

    print("NACHTRAEGLICH (post hoc), nicht Teil der festgeschriebenen Plaene.")
    print(f"Brauchbare Sterne {len(st)}; schwache Laeufe {len(l)}, davon dunkel und bestaetigt {len(d)}, hell und bestaetigt {len(h)}")

    print("\n1. Laeufe am ersten oder letzten Besuch (ausserhalb der Ereignisse der Hauptsuchen)")
    print(f"bestaetigte dunkle Laeufe: am ersten Besuch {int(d.am_anfang.sum())}, am letzten Besuch {int(d.am_ende.sum())}")
    print(f"bestaetigte helle Laeufe: am ersten Besuch {int(h.am_anfang.sum())}, am letzten Besuch {int(h.am_ende.sum())}")
    # Ein Lauf aus p Besuchen kann an n - p + 1 Stellen der n freien Besuche seines Sterns beginnen; genau eine davon
    # enthaelt den ersten (letzten) Besuch.
    erw_d, erw_h = (1.0 / (d.n_frei - d.punkte + 1)).sum(), (1.0 / (h.n_frei - h.punkte + 1)).sum()
    print(f"Erwartung je Ende bei gleichmaessiger Lage (Summe ueber die Laeufe von 1 / (freie Besuche des Sterns - Besuche des Laufs + 1)): "
          f"dunkel {erw_d:.1f}, hell {erw_h:.1f}")
    print(f"Poisson-Wahrscheinlichkeit fuer so viele oder mehr: dunkel am ersten Besuch {stats.poisson.sf(d.am_anfang.sum() - 1, erw_d):.2g}, "
          f"am letzten {stats.poisson.sf(d.am_ende.sum() - 1, erw_d):.2g}; hell an einem der beiden Enden "
          f"{stats.poisson.sf(h.am_anfang.sum() + h.am_ende.sum() - 1, 2 * erw_h):.2g}")
    e = d[d.am_ende]
    print(f"Laeufe am letzten Besuch: Beginn im Median {np.median(e.letzter_frei - e.beginn):.0f} Tage vor dem letzten Besuch "
          f"(Quartile {np.percentile(e.letzter_frei - e.beginn, 25):.0f} bis {np.percentile(e.letzter_frei - e.beginn, 75):.0f}), "
          f"Besuche im Median {e.punkte.median():.0f}, hoechstens {e.punkte.max()}")
    a = d[d.am_anfang]
    print(f"Laeufe am ersten Besuch: Ende im Median {np.median(a.ende - a.erster_frei):.0f} Tage nach dem ersten Besuch "
          f"(Quartile {np.percentile(a.ende - a.erster_frei, 25):.0f} bis {np.percentile(a.ende - a.erster_frei, 75):.0f}), "
          f"Besuche im Median {a.punkte.median():.0f}, hoechstens {a.punkte.max()}")
    print("Bestaetigte dunkle Laeufe je Zeitabschnitt (Beginn): alle | am ersten Besuch | am letzten Besuch")
    fach = np.clip(np.digitize(d.beginn, KANTEN) - 1, 0, len(KANTEN) - 2)
    for i in range(len(KANTEN) - 1):
        x = d[fach == i]
        print(f"  {KANTEN[i]:.0f}: {len(x):4d} | {int(x.am_anfang.sum()):3d} | {int(x.am_ende.sum()):3d}")

    print("\n2. Beginn bestaetigter dunkler Laeufe in den 100 Tagen vor und nach besonderen Tagen")
    for name, tag in TAGE:
        vor, nach = ((d.beginn >= tag - 100) & (d.beginn < tag)).sum(), ((d.beginn >= tag) & (d.beginn < tag + 100)).sum()
        bv, bn = ((paar.z >= tag - 100) & (paar.z < tag)).sum(), ((paar.z >= tag) & (paar.z < tag + 100)).sum()
        print(f"{name} (Tag {tag:.0f}): davor {vor}, danach {nach}; Besuche mit Nachfolger davor {bv}, danach {bn}")

    print("\n3. Abstand der ersten beiden Besuche eines Laufs")
    kl_p, kl_d = np.digitize(paar.dz, KLASSEN), np.digitize(d.abstand, KLASSEN)
    mitte_p, mitte_d = (paar.z >= 2050) & (paar.z < 3250), (d.beginn >= 2050) & (d.beginn < 3250)
    rate = {}
    print("Abstand (Tage) | Besuchspaare Tag 2050-3250 | bestaetigte dunkle Laeufe | Laeufe je 10.000 Paare")
    for i in range(1, len(KLASSEN)):
        n_p, n_d = int((mitte_p & (kl_p == i)).sum()), int((mitte_d & (kl_d == i)).sum())
        rate[i] = n_d / n_p if n_p else 0.0
        print(f"  {KLASSEN[i-1]:.1f} bis {KLASSEN[i]:.0f}: {n_p:7d} | {n_d:4d} | {1e4 * rate[i]:.2f}")
    print("Aus den Abstaenden vorhergesagte Laeufe je Zeitabschnitt (Raten aus Tag 2050-3250) | beobachtet")
    for i in range(len(KANTEN) - 1):
        im = (paar.z >= KANTEN[i]) & (paar.z < KANTEN[i + 1])
        vor = sum(rate[j] * (im & (kl_p == j)).sum() for j in rate)
        print(f"  {KANTEN[i]:.0f}: {vor:6.1f} | {int(((d.beginn >= KANTEN[i]) & (d.beginn < KANTEN[i + 1])).sum())}")
    for name, lo, hi in FENSTER:
        im = (paar.z >= lo) & (paar.z < hi)
        vor = sum(rate[j] * (im & (kl_p == j)).sum() for j in rate)
        print(f"Zeitfenster {name} (Tag {lo} bis {hi}): aus den Abstaenden vorhergesagt {vor:.2f}, beobachtet {int(((d.beginn >= lo) & (d.beginn < hi)).sum())}")

    print("\n4. Nach Viertel des Aktivitaetsrangs (bestaetigte dunkle Laeufe; Erwartung = Rate des Viertels in Tag 2050-3250 mal Besuche)")
    akt = pd.read_csv(f"{DAT}/aktivitaet_dr4.csv")
    sf = pd.read_csv(f"{ERG}/sterne_filter.csv")
    b = sf.merge(akt, on="source_id", how="left")
    b = b[b.brauchbar & b.activityindex.notna()].reset_index(drop=True)
    b["rang"], _ = ak.raenge(b)
    b = b[b.rang.notna()]
    viertel = pd.Series(np.minimum((b.rang.values * 4).astype(int), 3) + 1, index=b.source_id.values)
    dv = d.join(viertel.rename("viertel"), on="source_id")
    bes = {name: besuche[(KANTEN[:-1] >= lo) & (KANTEN[:-1] < hi)].sum() for name, lo, hi in FENSTER}
    print(f"Besuche: frueh {bes['frueh']}, mitte {bes['mitte']}, spaet {bes['spaet']}")
    tafel = {}
    for q in (1, 2, 3, 4):
        x = dv[dv.viertel == q]
        n = {name: int(((x.beginn >= lo) & (x.beginn < hi)).sum()) for name, lo, hi in FENSTER}
        tafel[q] = n
        print(f"Viertel {q}: {int((viertel == q).sum())} Sterne; frueh {n['frueh']} (erwartet {n['mitte'] * bes['frueh'] / bes['mitte']:.1f}), "
              f"mitte {n['mitte']}, spaet {n['spaet']} (erwartet {n['mitte'] * bes['spaet'] / bes['mitte']:.1f}); "
              f"am ersten Besuch {int(x.am_anfang.sum())}, am letzten {int(x.am_ende.sum())}")
    for name, qs in (("ruhigere Haelfte (Viertel 1 und 2)", (1, 2)), ("aktivere Haelfte (Viertel 3 und 4)", (3, 4))):
        n = {f: sum(tafel[q][f] for q in qs) for f in ("frueh", "mitte", "spaet")}
        ef, es = n["mitte"] * bes["frueh"] / bes["mitte"], n["mitte"] * bes["spaet"] / bes["mitte"]
        print(f"{name}: frueh {n['frueh']} (erwartet {ef:.1f}; Poisson-Wahrscheinlichkeit fuer so viele oder mehr {stats.poisson.sf(n['frueh'] - 1, ef):.2g}), "
              f"spaet {n['spaet']} (erwartet {es:.1f}; {stats.poisson.sf(n['spaet'] - 1, es):.2g})")
    n1 = tafel[1]
    ef = n1["mitte"] * bes["frueh"] / bes["mitte"]
    print(f"ruhigstes Viertel allein: frueh {n1['frueh']} (erwartet {ef:.1f}; Poisson-Wahrscheinlichkeit {stats.poisson.sf(n1['frueh'] - 1, ef):.2g})")

    print("\n5. Ereignisse der Hauptsuche (in G) am ersten oder letzten Besuch ihres Sterns")
    ev = pd.read_csv(ERG + "/zusatz_ereignisse.csv").join(st, on="source_id")
    ev = ev[ev.n.notna()]
    for name, x in (("Verdunkelungen", ev[ev.richtung == -1]), ("Verdunkelungen, in drei Farben bestaetigt", ev[(ev.richtung == -1) & (ev.drei_farben == "ja")]),
                    ("Aufhellungen", ev[ev.richtung == 1])):
        na, ne = int((x.beginn <= x.erster + 1e-6).sum()), int((x.ende >= x.letzter - 1e-6).sum())
        erw = (1.0 / (x.n - x.punkte + 1)).sum()
        print(f"{name}: {len(x)} Ereignisse, am ersten Besuch {na}, am letzten {ne}, bei gleichmaessiger Lage erwartet je {erw:.1f} "
              f"(Poisson-Wahrscheinlichkeit {stats.poisson.sf(na - 1, erw):.2g} und {stats.poisson.sf(ne - 1, erw):.2g})")


if __name__ == "__main__":
    main()
