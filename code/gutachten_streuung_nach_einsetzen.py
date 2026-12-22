"""Hebt ein Ereignis den Stern aus der ruhigeren Haelfte? (nachtraeglich, post hoc)

Anlass: Nachpruefung der Ueberarbeitung vom 22.12.2026, Restpunkt R-1. Das
Paper teilt den wirksamen Nenner nach der beobachteten Streuung sigma_G in zwei
Haelften und stellt fest, dass in der ruhigeren Haelfte kein Stern die Regel
erfuellt. Die Obergrenze dazu teilte durch die Trefferquote der Sterne, die VOR
dem Einsetzen des kuenstlichen Ereignisses unter dem Median lagen. Ein Ereignis
von Monaten vergroessert aber die Streuung des Sterns selbst. Dieses Programm
misst, wie oft ein Stern der ruhigeren Haelfte NACH dem Einsetzen noch unter
dem Median liegt, und wie oft das Ereignis gefunden wird und der Stern zugleich
unter dem Median bleibt.

Es wiederholt dazu den Einsetz-Test von trefferquote.py fuer neun graue
Gitterpunkte (3, 5 und 10 Prozent; 30, 100 und 300 Tage) mit denselben
Zufallszahlen und denselben Funktionen und haelt je Stern zusaetzlich die
Streuung fest, mit der die Regel rechnet. Die Einzelergebnisse muessen mit den
gespeicherten aus ../ergebnisse/trefferquote_dunkel.npz uebereinstimmen; das
wird geprueft. trefferquote.py und seine Ausgaben bleiben unveraendert.

Dazu eine Folgerung: Waeren die Ereignisse gleichmaessig ueber alle Sterne des
wirksamen Nenners verteilt, welcher Anteil der GEFUNDENEN liesse seinen Stern
unter dem Median, und wie wahrscheinlich waere es, dass von 13 gefundenen
keines darunter liegt? Das sagt, was das Fehlen von Kandidaten in der
ruhigeren Haelfte aussagt und was nicht.

Aufruf (aus dem Ordner code/):  python3 gutachten_streuung_nach_einsetzen.py
Ausgabe: ../ergebnisse/gutachten/streuung_nach_einsetzen.csv (eine Zeile je
Gitterpunkt), ../ergebnisse/gutachten/streuung_nach_einsetzen.npz (je Stern)
und der Bericht auf der Standardausgabe (nach
../ergebnisse/gutachten/streuung_nach_einsetzen.log umleiten).
"""
import sys
import time
from multiprocessing import Pool
import numpy as np
import pandas as pd
from scipy.stats import chi2
import trefferquote as tq

TIEFEN = [0.03, 0.05, 0.10]
DAUERN = [30, 100, 300]
KANDIDATEN = 13          # Zahl der Kandidaten des Papers (Tabelle 2), fuer die Rechnung zur gleichmaessigen Verteilung
ERG = "../ergebnisse"
AUS = ERG + "/gutachten/streuung_nach_einsetzen"


def obergrenze(n, cl=0.95):
    """Obere Grenze des Erwartungswerts einer Poisson-Zahl n (einseitig)."""
    return 0.5 * chi2.ppf(cl, 2 * (n + 1))


def nummer(staerke, dauer):
    """Nummer des grauen Gitterpunkts im Lauf --dunkel von trefferquote.py."""
    return tq.TIEFEN.index(staerke) * len(tq.DAUERN) + tq.DAUERN.index(dauer)


def punkt(arg):
    """Wie trefferquote.ereignis_punkt (grau, dunkel), dazu die Streuung nach dem Einsetzen."""
    nr, staerke, dauer, auswahl = arg
    D, zs = tq.D, tq.zs
    ruhig = D["ruhig"]
    u = np.random.default_rng([tq.SAAT, nr]).uniform(size=len(ruhig))   # dieselben Zufallszahlen wie im Lauf
    f = tq.FARBEN["grau"]
    aus = np.zeros(len(auswahl), np.uint8)
    streu = np.full(len(auswahl), np.nan, np.float64)
    for a, m in enumerate(auswahl):
        k = ruhig[m]
        t, g, bp, rp, g0, bp0, rp0 = tq.stern(k)
        mitte = D["tmin"][k] + u[m] * (D["tmax"][k] - D["tmin"][k])
        form = -staerke * tq.glocke(t, mitte, dauer)
        tab = tq.besuchstabelle_schnell(t, *tq.bereinige_schnell(g * (1 + f["g"] * form), bp * (1 + f["bp"] * form),
                                                                   rp * (1 + f["rp"] * form), g0, bp0, rp0))
        funde, info = zs.finde_ereignisse(tab["z"], tab["g"], -1)
        streu[a] = info["streu"] if len(tab["z"]) else np.nan
        if len(tab["z"]) < 30 or info["zu_unruhig"]:
            aus[a] = tq.UNBRAUCHBAR
            continue
        bester = tq.NICHT
        for e in funde:
            fa = zs.farbe(tab, e)
            bester = max(bester, {"ja": tq.DREI_FARBEN, "nicht_pruefbar": tq.NICHT_PRUEFBAR, "nein": tq.NUR_G}[fa["drei_farben"]])
        aus[a] = bester
    return nr, aus, streu


def ohne_ereignis(auswahl):
    """Streuung derselben Sterne ohne eingesetztes Ereignis, auf demselben Rechenweg."""
    D, zs = tq.D, tq.zs
    streu = np.full(len(auswahl), np.nan)
    for a, m in enumerate(auswahl):
        t, g, bp, rp, g0, bp0, rp0 = tq.stern(D["ruhig"][m])
        tab = tq.besuchstabelle_schnell(t, *tq.bereinige_schnell(g, bp, rp, g0, bp0, rp0))
        streu[a] = zs.finde_ereignisse(tab["z"], tab["g"], -1)[1]["streu"]
    return streu


def main():
    beginn = time.time()
    tq.lade()
    D = tq.D
    ids = D["ids"][D["ruhig"]]
    sf = pd.read_csv(ERG + "/sterne_filter.csv")
    neff = sf.brauchbar.astype(bool) & ~sf.s1.astype(bool) & ~sf.s2.astype(bool) & ~sf.s4.astype(bool)
    ids_eff = sf.source_id[neff].values
    auswahl = np.where(np.isin(ids, ids_eff))[0]            # Sterne des Nenners ohne eigenes Ereignis
    ids_a = ids[auswahl]
    med = pd.read_csv(ERG + "/gutachten/robustheit_streuung.csv").set_index("gruppe").loc["unter dem Median"]
    grenze = med.grenze_prozent / 100
    n_med = int(med.sterne_darunter)
    katalog = pd.read_csv(ERG + "/besuchszahlen.csv").set_index("source_id").streu.reindex(ids_a).values

    # Gespeicherte Ergebnisse des Laufs --dunkel
    alt = np.load(ERG + "/trefferquote_dunkel.npz")
    assert np.array_equal(alt["source_id"], ids)
    gitter = pd.read_csv(ERG + "/trefferquote_dunkel.csv")

    punkte = [(nummer(ti, da), ti, da, auswahl) for ti in TIEFEN for da in DAUERN]
    for nr, ti, da, _ in punkte:
        z = gitter.iloc[nr]
        assert z.farbe == "grau" and abs(z.staerke - ti) < 1e-9 and int(z.dauer) == da, (nr, ti, da)
    with Pool(4) as pool:
        vorher = np.concatenate(pool.map(ohne_ereignis, np.array_split(auswahl, 8)))
        erg = {nr: (aus, streu) for nr, aus, streu in pool.imap_unordered(punkt, punkte)}

    # Pruefungen: gleiche Streuung wie im Katalog der Suche, gleiche Einzelergebnisse wie im gespeicherten Lauf
    abw = np.nanmax(np.abs(vorher - katalog))
    assert abw < 1e-12, abw
    unter = vorher < grenze                                  # ruhigere Haelfte, vor dem Einsetzen
    assert 0.995 * n_med <= unter.sum() <= n_med, (unter.sum(), n_med)
    gleich = sum(int((erg[nr][0] == alt["ergebnis"][nr][auswahl]).sum()) for nr, *_ in punkte)
    assert gleich == len(punkte) * len(auswahl), (gleich, len(punkte) * len(auswahl))

    zeilen = []
    for nr, ti, da, _ in punkte:
        aus, streu = erg[nr]
        gefunden = (aus == tq.NICHT_PRUEFBAR) | (aus == tq.DREI_FARBEN)
        bleibt = streu < grenze                              # nach dem Einsetzen weiter unter dem Median
        u_ = unter
        z = dict(nummer=nr, staerke=ti, dauer=da, sterne_nenner=len(auswahl), sterne_unter_median=int(u_.sum()),
                 gefunden=int(gefunden[u_].sum()),
                 ueber_median_gehoben=int((~bleibt)[u_].sum()),
                 unbrauchbar=int((aus == tq.UNBRAUCHBAR)[u_].sum()),
                 gefunden_und_darunter=int((gefunden & bleibt)[u_].sum()),
                 gefunden_und_gehoben=int((gefunden & ~bleibt)[u_].sum()),
                 streuung_vorher_median=float(np.median(vorher[u_])),
                 streuung_nachher_median=float(np.nanmedian(streu[u_])),
                 faktor_median=float(np.nanmedian(streu[u_] / vorher[u_])))
        z["trefferquote"] = z["gefunden"] / z["sterne_unter_median"]
        z["anteil_gehoben"] = z["ueber_median_gehoben"] / z["sterne_unter_median"]
        z["trefferquote_streng"] = z["gefunden_und_darunter"] / z["sterne_unter_median"]
        z["grenze_prozent"] = 100 * obergrenze(0) / (n_med * z["trefferquote"])
        z["grenze_streng_prozent"] = 100 * obergrenze(0) / (n_med * z["trefferquote_streng"])
        # ganze Auswahl (alle Sterne des Nenners ohne eigenes Ereignis): Anteil, der nach dem Einsetzen ueber dem Median liegt
        z["nenner_gefunden"] = int(gefunden.sum())
        z["nenner_gefunden_unter_median_nachher"] = int((gefunden & bleibt).sum())
        # Was es hiesse, wenn die Ereignisse gleichmaessig ueber alle Sterne des Nenners verteilt waeren: Anteil der
        # GEFUNDENEN Ereignisse, die ihren Stern unter dem Median lassen, und Wahrscheinlichkeit, dass von so vielen
        # gefundenen Ereignissen, wie es Kandidaten gibt, keines darunter liegt.
        z["nenner_trefferquote"] = z["nenner_gefunden"] / z["sterne_nenner"]
        z["anteil_gefundener_unter_median"] = z["nenner_gefunden_unter_median_nachher"] / z["nenner_gefunden"]
        z["wahrscheinlichkeit_alle_kandidaten_darueber"] = (1 - z["anteil_gefundener_unter_median"]) ** KANDIDATEN
        zeilen.append(z)
    t = pd.DataFrame(zeilen)
    t.to_csv(AUS + ".csv", index=False)
    np.savez_compressed(AUS + ".npz", source_id=ids_a, streuung_vorher=vorher,
                        nummer=np.array([p[0] for p in punkte]), staerke=np.array([p[1] for p in punkte]),
                        dauer=np.array([p[2] for p in punkte]),
                        ergebnis=np.array([erg[p[0]][0] for p in punkte]),
                        streuung_nachher=np.array([erg[p[0]][1] for p in punkte]).astype(np.float32))

    print("NACHTRAEGLICH (post hoc), Anlass: Nachpruefung vom 22.12.2026, Restpunkt R-1. Aendert nichts an der "
          "festgeschriebenen Suche und nichts an trefferquote.py.")
    print(f"Sterne des Nenners ohne eigenes Ereignis: {len(auswahl)}; davon vor dem Einsetzen unter dem Median "
          f"(sigma_G < {100 * grenze:.4f} %): {int(unter.sum())} (im Nenner: {n_med}); Rechenzeit {time.time() - beginn:.0f} s")
    print(f"Pruefung 1: Streuung ohne Ereignis gleich der Streuung der Suche (besuchszahlen.csv), groesste Abweichung {abw:.1e}")
    print(f"Pruefung 2: {gleich} von {len(punkte) * len(auswahl)} Einzelergebnissen gleich dem gespeicherten Lauf (trefferquote_dunkel.npz)")
    print(f"Obergrenze fuer null Funde (95 %): {obergrenze(0):.3f} Sterne")
    print()
    print("Sterne der ruhigeren Haelfte, graue Ereignisse. Angaben in Prozent dieser Sterne; Grenzen in Prozent der "
          f"{n_med} Sterne unter dem Median:")
    print(" Tiefe  Dauer  gefunden  ueber den Median  gefunden und     gefunden und  unbrauchbar  Streuung nachher  Grenze    Grenze")
    print("   %     Tage            gehoben           weiter darunter  gehoben                    /vorher (Median)           streng")
    for z in zeilen:
        n = z["sterne_unter_median"]
        print(f"  {100 * z['staerke']:4.0f}  {z['dauer']:5d}  {100 * z['trefferquote']:7.1f}  {100 * z['anteil_gehoben']:15.1f}  "
              f"{100 * z['trefferquote_streng']:15.1f}  {100 * z['gefunden_und_gehoben'] / n:12.1f}  {100 * z['unbrauchbar'] / n:11.2f}  "
              f"{z['faktor_median']:16.2f}  {z['grenze_prozent']:6.3f}  {z['grenze_streng_prozent']:8.3f}")
    vier = [z for z in zeilen if z["staerke"] in (0.03, 0.05) and z["dauer"] in (100, 300)]
    print()
    print("Fuer 3 bis 5 Prozent und 100 bis 300 Tage (die vier Gitterpunkte der Aussage im Paper):")
    print(f"  Trefferquote {100 * min(z['trefferquote'] for z in vier):.0f} bis {100 * max(z['trefferquote'] for z in vier):.0f} %; "
          f"Grenze im unguenstigsten Fall {max(z['grenze_prozent'] for z in vier):.3f} %")
    for da in (100, 300):
        w = [z for z in vier if z["dauer"] == da]
        print(f"  {da} Tage: {100 * min(z['anteil_gehoben'] for z in w):.0f} bis {100 * max(z['anteil_gehoben'] for z in w):.0f} % "
              f"der Sterne ueber den Median gehoben; Streuung im Median {min(z['faktor_median'] for z in w):.2f}- bis "
              f"{max(z['faktor_median'] for z in w):.2f}-fach")
    print(f"  gefunden und weiter unter dem Median: {100 * min(z['trefferquote_streng'] for z in vier):.0f} bis "
          f"{100 * max(z['trefferquote_streng'] for z in vier):.0f} %; Grenze im unguenstigsten Fall "
          f"{max(z['grenze_streng_prozent'] for z in vier):.3f} %")
    print()
    print(f"Gleichmaessig ueber alle {len(auswahl)} Sterne des Nenners verteilte Ereignisse (jeder Stern gleich wahrscheinlich):")
    print(" Tiefe  Dauer  gefunden  davon nach dem Einsetzen  Wahrscheinlichkeit, dass von")
    print(f"   %     Tage     %      unter dem Median, %       {KANDIDATEN} gefundenen keines darunter liegt")
    for z in zeilen:
        print(f"  {100 * z['staerke']:4.0f}  {z['dauer']:5d}  {100 * z['nenner_trefferquote']:6.1f}  "
              f"{100 * z['anteil_gefundener_unter_median']:14.1f}            {z['wahrscheinlichkeit_alle_kandidaten_darueber']:.2e}")
    for da in (100, 300):
        w = [z for z in vier if z["dauer"] == da]
        print(f"  3 bis 5 Prozent, {da} Tage: {100 * min(z['anteil_gefundener_unter_median'] for z in w):.0f} bis "
              f"{100 * max(z['anteil_gefundener_unter_median'] for z in w):.0f} % der gefundenen bleiben unter dem Median; "
              f"keines von {KANDIDATEN}: {100 * min(z['wahrscheinlichkeit_alle_kandidaten_darueber'] for z in w):.3f} bis "
              f"{100 * max(z['wahrscheinlichkeit_alle_kandidaten_darueber'] for z in w):.3f} %")


if __name__ == "__main__":
    sys.exit(main())
