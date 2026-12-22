"""Warum findet die Suche lange Ereignisse seltener? (nachtraeglich, post hoc)

Anlass: Gutachten vom 21.12.2026, Befund G-021, und die Zusatzrechnung
gutachten_dauer_zwischen.py. Der Entwurf des Papers erklaerte den Abfall der
Trefferquote oberhalb von 300 Tagen damit, dass lange Ereignisse "die Streuung
ueber 2 Prozent heben oder den Normalwert verschieben". Dieses Programm misst,
was tatsaechlich geschieht: Es setzt graue Ereignisse wie trefferquote.py ein
und haelt je Stern fest, ob er unbrauchbar wird (Streuung ueber 2 Prozent oder
weniger als 30 Besuche), wie gross seine Streuung sigma_G vorher und nachher
ist, ob die Schwelle der Regel, max(2 %, 5 sigma_G), ueber der eingesetzten
Tiefe liegt, und ob die Regel in G erfuellt ist.

Es ist eine Diagnose an jedem sechsten Stern des Nenners ohne eigenes Ereignis
(dieselbe Sternliste wie beim Einsetz-Test, Auswahl nach der Reihenfolge, nicht
nach Eigenschaften), mit eigenen Zufallszahlen. Die Trefferquoten des Papers
stammen weiter aus trefferquote.py und gutachten_dauer_zwischen.py.

Aufruf (aus dem Ordner code/):  python3 gutachten_dauer_grund.py
Ausgabe: ../ergebnisse/gutachten/dauer_grund.csv und der Bericht auf der
Standardausgabe (nach ../ergebnisse/gutachten/dauer_grund.log umleiten).
"""
import sys
import time
from multiprocessing import Pool
import numpy as np
import pandas as pd
import trefferquote as tq

TIEFEN = [0.03, 0.05, 0.10, 0.40]
DAUERN = [100, 300, 500, 700, 1000]
JEDER = 6
SAAT = 20261222
AUS = "../ergebnisse/gutachten/dauer_grund.csv"


def streuung(x):
    """sigma_G wie in der Suche: 1,4826 mal mittlere absolute Abweichung vom Median, bezogen auf den Median."""
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    return 1.4826 * np.median(np.abs(x - np.median(x))) / np.median(x)


def punkt(arg):
    nr, staerke, dauer, sterne = arg
    D, zs = tq.D, tq.zs
    rng = np.random.default_rng([SAAT, nr])
    f = tq.FARBEN["grau"]
    n = len(sterne)
    unruhig = wenige = erfuellt = schwelle_ueber_tiefe = schwelle_ueber_zwei = 0
    vorher, nachher = [], []
    for k in sterne:
        t, g, bp, rp, g0, bp0, rp0 = tq.stern(k)
        mitte = D["tmin"][k] + rng.uniform() * (D["tmax"][k] - D["tmin"][k])
        form = -staerke * tq.glocke(t, mitte, dauer)
        tab0 = tq.besuchstabelle_schnell(t, *tq.bereinige_schnell(g, bp, rp, g0, bp0, rp0))
        tab = tq.besuchstabelle_schnell(t, *tq.bereinige_schnell(g * (1 + f["g"] * form), bp * (1 + f["bp"] * form),
                                                                   rp * (1 + f["rp"] * form), g0, bp0, rp0))
        funde, info = zs.finde_ereignisse(tab["z"], tab["g"], -1)
        a, b = streuung(tab0["g"]), streuung(tab["g"])
        vorher.append(a)
        nachher.append(b)
        if len(tab["z"]) < 30:
            wenige += 1
            continue
        if info["zu_unruhig"]:
            unruhig += 1
            continue
        schwelle = max(0.02, 5 * b)
        schwelle_ueber_zwei += schwelle > 0.02
        schwelle_ueber_tiefe += schwelle > staerke
        erfuellt += len(funde) > 0
    return dict(nummer=nr, staerke=staerke, dauer=dauer, sterne=n,
                unbrauchbar_streuung=unruhig, unbrauchbar_besuche=wenige,
                schwelle_ueber_2_prozent=schwelle_ueber_zwei, schwelle_ueber_tiefe=schwelle_ueber_tiefe,
                regel_in_g_erfuellt=erfuellt,
                streuung_vorher_median=float(np.median(vorher)), streuung_nachher_median=float(np.median(nachher)))


def main():
    beginn = time.time()
    tq.lade()
    sf = pd.read_csv("../ergebnisse/sterne_filter.csv")
    neff = sf.brauchbar.astype(bool) & ~sf.s1.astype(bool) & ~sf.s2.astype(bool) & ~sf.s4.astype(bool)
    ids = tq.D["ids"][tq.D["ruhig"]]
    im_nenner = tq.D["ruhig"][np.isin(ids, sf.source_id[neff].values)]
    sterne = im_nenner[::JEDER]
    punkte = [(nr, ti, da, sterne) for nr, (ti, da) in enumerate((ti, da) for ti in TIEFEN for da in DAUERN)]
    with Pool(4) as pool:
        zeilen = pool.map(punkt, punkte)
    t = pd.DataFrame(zeilen).sort_values(["staerke", "dauer"])
    t.to_csv(AUS, index=False)
    print(f"Sterne des Nenners ohne eigenes Ereignis: {len(im_nenner)}; davon jeder {JEDER}.: {len(sterne)}; "
          f"{len(punkte)} Gitterpunkte (grau); Rechenzeit {time.time() - beginn:.0f} s")
    z = t.copy()
    for s in ("unbrauchbar_streuung", "unbrauchbar_besuche", "schwelle_ueber_2_prozent", "schwelle_ueber_tiefe", "regel_in_g_erfuellt"):
        z[s] = (100 * z[s] / z.sterne).round(1)
    z["streuung_vorher_median"] = (100 * z.streuung_vorher_median).round(3)
    z["streuung_nachher_median"] = (100 * z.streuung_nachher_median).round(3)
    z["staerke"] = (100 * z.staerke).round(0)
    print("Angaben in Prozent der Sterne (Streuung: Median in Prozent):")
    print(z.drop(columns=["nummer", "sterne"]).to_string(index=False))


if __name__ == "__main__":
    sys.exit(main())
