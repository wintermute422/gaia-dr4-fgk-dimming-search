"""Sind die zu dunklen Besuche vor den ersten zwei Enteisungen in beiden Teleskopen zu sehen?

NACHTRAEGLICH (nach den eigentlichen Laeufen, fuer das Paper, 19. Dezember
2026). Nicht Teil der festgeschriebenen Plaene.

Gaia hat zwei Teleskope. Bei einem Besuch laeuft ein Stern meist erst durch
das eine und 106,5 Minuten spaeter durch das andere, ueber verschiedene
Detektoren. Wird ein Stern wirklich dunkler, zeigen es beide. Ein Messfehler
in einem einzelnen Durchgang trifft nur eines. zeit_pruefung.py und
zeit_farben.py haben gezeigt, dass zu dunkle Besuche vor den ersten zwei
Enteisungen gehaeuft auftreten. Hier wird ausgezaehlt, ob diese Haeufung aus
Besuchen besteht, in denen beide Teleskope uebereinstimmen, oder aus solchen,
in denen nur eines abweicht.

Auswahl wie zeit_farben.py: brauchbare Sterne mit Schwankung in G bis
0,4 Prozent (Schwelle der Hauptsuche dann genau 2 Prozent). Reinigung und
Besuche wie in der Suche. Fuer jeden Besuch mit gueltigen Messungen aus beiden
Teleskopen wird je Teleskop der Median gebildet, bezogen auf den Normalwert
des Sterns (Median der Besuche).

Einteilung der Besuche, deren Besuchswert mehr als 2 Prozent zu dunkel ist:
  beide    beide Teleskope fuer sich mehr als 2 Prozent zu dunkel
  eines    eines mehr als 2 Prozent zu dunkel, das andere weniger als 1 Prozent
  dazwischen   alles uebrige
Zusaetzlich: Besuche, in denen beide Teleskope mehr als 2 Prozent zu dunkel
sind UND sich um weniger als 1 Prozentpunkt unterscheiden ("einig").

Aufruf im Ordner code:  python zeit_teleskope.py > ../ergebnisse/zeit_teleskope.log
Nebenprodukt: ../ergebnisse/zeit_teleskope.csv (dieselbe Tabelle).
"""
import numpy as np
import pandas as pd
import nachbarn
import suche
import trefferquote as tq
from zeit_farben import ZEITRAEUME, SCHWELLE, STREU_MAX

ERG = "../ergebnisse"


def besuche_mit_teleskopen():
    a = pd.read_pickle(tq.SPEICHER)
    a = a.iloc[np.argsort(a.source_id.values, kind="stable")].reset_index(drop=True)
    ids, anfang = np.unique(a.source_id.values, return_index=True)
    ende = np.concatenate([anfang[1:], [len(a)]])
    s = pd.read_csv(ERG + "/zusatz_sterne.csv").set_index("source_id").reindex(ids)
    brauchbar = s.brauchbar.fillna(False).astype(bool).values
    T = a.g_obs_time.values.astype(float)
    G, BP, RP = (a[k].values.astype(float) for k in ("g_flux", "bp_flux", "rp_flux"))
    G0, BP0, RP0 = a.g0.values, a.bp0.values, a.rp0.values
    TEL = nachbarn.teleskop_und_reihe(a.transit_id.values)[0]
    teile, n_sterne = [], 0
    for k in np.where(brauchbar)[0]:
        i, j = anfang[k], ende[k]
        g, _, _ = tq.bereinige_schnell(G[i:j], BP[i:j], RP[i:j], G0[i:j], BP0[i:j], RP0[i:j])
        t, tel = T[i:j], TEL[i:j]
        da = np.isfinite(t) & np.isfinite(g)
        t, g, tel = t[da], g[da], tel[da]
        o = np.argsort(t, kind="stable")
        t, g, tel = t[o], g[o], tel[o]
        gruppe = np.concatenate([[0], np.cumsum(np.diff(t) > suche.PAAR_STUNDEN / 24.0)])
        d = pd.DataFrame({"gruppe": gruppe, "t": t, "g": g, "tel": tel})
        b = d.groupby("gruppe").agg(z=("t", "mean"), g=("g", "median"))
        normal = np.median(b.g.values)
        rel = b.g.values / normal - 1.0
        streu = 1.4826 * np.median(np.abs(rel))
        if len(b) < 30 or not streu <= STREU_MAX:
            continue
        n_sterne += 1
        je = d.groupby(["gruppe", "tel"]).g.median().unstack("tel") / normal - 1.0
        je = je.reindex(columns=[0, 1])
        teile.append(np.c_[np.full(len(b), k), b.z.values, rel, je[0].values, je[1].values])
    return pd.DataFrame(np.concatenate(teile), columns=["k", "z", "g", "tel0", "tel1"]), n_sterne


if __name__ == "__main__":
    print("Nachtraegliche Pruefung, nicht Teil der festgeschriebenen Plaene.")
    b, n_sterne = besuche_mit_teleskopen()
    zwei = b.dropna(subset=["tel0", "tel1"])
    print(f"{n_sterne} brauchbare Sterne mit Schwankung in G bis 0,4 Prozent; {len(b)} Besuche, "
          f"davon {len(zwei)} mit gueltigen Messungen aus beiden Teleskopen")
    print("Raten je 10.000 Besuche. dunkel = Besuchswert mehr als 2 Prozent unter dem Normalwert.")
    zeilen = []
    for name, lo, hi in ZEITRAEUME:
        t = zwei[(zwei.z >= lo) & (zwei.z < hi)]
        e = b[(b.z >= lo) & (b.z < hi) & (b.tel0.isna() | b.tel1.isna())]
        n = len(t)
        dunkel = t.g < -SCHWELLE
        tief, hoch = np.minimum(t.tel0, t.tel1), np.maximum(t.tel0, t.tel1)
        beide = dunkel & (hoch < -SCHWELLE)
        eines = dunkel & (tief < -SCHWELLE) & (hoch > -0.01)
        einig = beide & ((hoch - tief) < 0.01)
        zeile = {"zeitraum": name, "tag_von": lo, "tag_bis": hi, "besuche_zwei_teleskope": n, "dunkel": int(dunkel.sum()),
                 "beide": int(beide.sum()), "einig": int(einig.sum()), "eines": int(eines.sum()),
                 "dazwischen": int((dunkel & ~beide & ~eines).sum()),
                 "besuche_ein_teleskop": len(e), "dunkel_ein_teleskop": int((e.g < -SCHWELLE).sum())}
        zeilen.append(zeile)
        r = lambda x, m=n: 1e4 * x / m if m else np.nan
        print(f"{name}: {n} Besuche mit beiden Teleskopen; dunkel {zeile['dunkel']} ({r(zeile['dunkel']):.1f}); "
              f"beide Teleskope dunkel {zeile['beide']} ({r(zeile['beide']):.1f} +- {r(np.sqrt(zeile['beide'])):.1f}), "
              f"davon einig {zeile['einig']} ({r(zeile['einig']):.1f} +- {r(np.sqrt(zeile['einig'])):.1f}); "
              f"nur eines {zeile['eines']} ({r(zeile['eines']):.1f}); dazwischen {zeile['dazwischen']} ({r(zeile['dazwischen']):.1f}). "
              f"Besuche mit nur einem Teleskop: {len(e)}, dunkel {zeile['dunkel_ein_teleskop']} "
              f"({r(zeile['dunkel_ein_teleskop'], len(e)):.1f})")
    pd.DataFrame(zeilen).to_csv(f"{ERG}/zeit_teleskope.csv", index=False)
