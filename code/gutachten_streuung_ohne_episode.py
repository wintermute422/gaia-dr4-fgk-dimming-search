"""Sind die 13 Kandidaten auch ausserhalb ihrer Episode unruhig? (nachtraeglich, post hoc)

Anlass: Nachpruefung der Ueberarbeitung vom 22.12.2026, Restpunkt R-1 und die
Rechnung V1 des Gutachters. Das Paper stellt fest, dass alle 13 Kandidaten
staerker streuen als der mittlere Stern des wirksamen Nenners (sigma_G 0,28 bis
0,84 Prozent gegen 0,143 Prozent). In diese Streuung geht die Verdunkelung
selbst ein. Dieses Programm rechnet die Streuung jedes Kandidaten ohne die
Besuche seiner Verdunkelung, in fuenf Abgrenzungen:

  ohne_ereignis        ohne die Besuche, die die Regel erfuellen (Tabelle 2)
  ohne_episode         ohne die zusammenhaengende Folge von Besuchen um das
                       Ereignis, die mehr als 1 Prozent unter dem Normalwert
                       liegen (dieselbe Abgrenzung wie in gutachten_kleines.py,
                       Teil Dauer)
  ohne_episode_nachbarn  wie oben, dazu je ein Besuch davor und danach
  ohne_tiefe_besuche   ohne alle Besuche mehr als 1 Prozent unter dem Normalwert
  halbe_reihe          nur die Haelfte der Besuche (erste oder zweite), in der
                       das Ereignis nicht liegt; halbe_zeit: dasselbe mit der
                       Teilung in der Mitte der Messzeit

Streuung wie in der Suche: 1,4826 mal mittlere absolute Abweichung vom Median
der verbleibenden Besuche. Fuer die halbe Reihe gibt eine Ziehung mit
Zuruecklegen (2.000 Ziehungen der Besuche) die Spanne an, in der die Streuung
bei so wenigen Besuchen liegt.

Aufruf (aus dem Ordner code/):  python3 gutachten_streuung_ohne_episode.py
Ausgabe: ../ergebnisse/gutachten/streuung_ohne_episode.csv und der Bericht auf
der Standardausgabe (nach ../ergebnisse/gutachten/streuung_ohne_episode.log
umleiten).
"""
import sys
import numpy as np
import pandas as pd
import gutachten_gemeinsam as gg

SAAT = 20261222
ZIEHUNGEN = 2000
SPALTEN = ["ohne_ereignis", "ohne_episode", "ohne_episode_nachbarn", "ohne_tiefe_besuche", "halbe_reihe", "halbe_zeit"]


def mad_sigma(x):
    x = np.asarray(x, float)
    return 1.4826 * np.median(np.abs(x - np.median(x))) if len(x) else np.nan


def main():
    D = gg.lade()
    med = pd.read_csv(gg.ZIEL + "/robustheit_streuung.csv").set_index("gruppe").loc["unter dem Median"]
    grenze = float(med.grenze_prozent)
    katalog = pd.read_csv(gg.ZIEL + "/robustheit_streuung_kandidaten.csv").set_index("source_id").streu
    rng = np.random.default_rng(SAAT)
    zeilen = []
    for sid in gg.KANDIDATEN:
        tab = gg.tabelle(D["platz"][sid])
        funde, _ = gg.regel(tab)
        e = max(funde, key=lambda f: f["ausschlag"])           # das Ereignis aus Tabelle 2
        z, g = tab["z"], tab["g"]
        n, i, j = len(z), e["i"], e["j"]
        a, b = i, j                                            # Episode: Folge von Besuchen mehr als 1 % zu dunkel
        while a > 0 and g[a - 1] < 0.99:
            a -= 1
        while b + 1 < n and g[b + 1] < 0.99:
            b += 1
        nr = np.arange(n)
        mitte = n // 2
        zeitmitte = 0.5 * (z[0] + z[-1])
        if j < mitte:
            halb = nr >= mitte
        elif i >= mitte:
            halb = nr < mitte
        else:
            halb = np.zeros(n, bool)                           # das Ereignis liegt ueber der Mitte
        if z[j] < zeitmitte:
            halbzeit = z >= zeitmitte
        elif z[i] >= zeitmitte:
            halbzeit = z < zeitmitte
        else:
            halbzeit = np.zeros(n, bool)
        masken = {"ohne_ereignis": (nr < i) | (nr > j), "ohne_episode": (nr < a) | (nr > b),
                  "ohne_episode_nachbarn": (nr < a - 1) | (nr > b + 1), "ohne_tiefe_besuche": g >= 0.99,
                  "halbe_reihe": halb, "halbe_zeit": halbzeit}
        zeile = {"kandidat": gg.NUMMER[sid], "source_id": sid, "besuche": n, "streu": 100 * mad_sigma(g),
                 "ereignisbesuche": j - i + 1, "episode_besuche": b - a + 1}
        assert abs(zeile["streu"] - 100 * katalog[sid]) < 1e-9 and abs(zeile["streu"] - 100 * tab["streu"]["g"]) < 1e-9
        for name, mk in masken.items():
            zeile[name] = 100 * mad_sigma(g[mk]) if mk.any() else np.nan
            zeile[name + "_besuche"] = int(mk.sum())
        for name in ("halbe_reihe", "halbe_zeit"):
            x = g[masken[name]]
            zeile[name + "_episode_besuche"] = int((masken[name] & (nr >= a) & (nr <= b)).sum())
            if len(x):
                zieh = np.array([100 * mad_sigma(rng.choice(x, len(x))) for _ in range(ZIEHUNGEN)])
                zeile[name + "_von"], zeile[name + "_bis"] = np.percentile(zieh, [16, 84])
                zeile[name + "_anteil_unter_median"] = float((zieh < grenze).mean())
        zeilen.append(zeile)
    T = pd.DataFrame(zeilen)
    T.to_csv(gg.ZIEL + "/streuung_ohne_episode.csv", index=False)

    print("NACHTRAEGLICH (post hoc), Anlass: Nachpruefung vom 22.12.2026, Restpunkt R-1. Aendert nichts an der festgeschriebenen Suche.")
    print(f"Streuung der 13 Kandidaten in Prozent; Median des wirksamen Nenners {grenze:.4f} %")
    print(" Nr  Besuche  ganze   Ereignis  Episode   ohne      ohne     ohne Episode  ohne tiefe  halbe Reihe ohne Ereignis          halbe Messzeit ohne Ereignis")
    print("              Reihe   Besuche   Besuche   Ereignis  Episode  und Nachbarn  Besuche     (Besuche; 16 bis 84 %; unter Median)  (Besuche; 16 bis 84 %; unter Median)")
    for r in T.itertuples():
        def halb(name):
            if not getattr(r, name + "_besuche"):
                return "      (Ereignis ueber der Mitte)      "
            return (f"{getattr(r, name):.3f} ({getattr(r, name + '_besuche'):2d}; {getattr(r, name + '_von'):.3f} bis "
                    f"{getattr(r, name + '_bis'):.3f}; {100 * getattr(r, name + '_anteil_unter_median'):3.0f} %)")
        print(f" {r.kandidat:2d}  {r.besuche:7d}  {r.streu:.3f}  {r.ereignisbesuche:8d}  {r.episode_besuche:7d}   {r.ohne_ereignis:.3f}     {r.ohne_episode:.3f}    "
              f"{r.ohne_episode_nachbarn:.3f}         {r.ohne_tiefe_besuche:.3f}       {halb('halbe_reihe')}   {halb('halbe_zeit')}")
    print()
    for name in SPALTEN:
        x = T[name].dropna()
        unter = T[T[name] < grenze].kandidat.tolist()
        print(f"  {name:22s}: {x.min():.3f} bis {x.max():.3f} %; unter dem Median: "
              + (", ".join(f"Kandidat {k}" for k in unter) if unter else "keiner")
              + (f"; ohne Wert: {', '.join(str(k) for k in T[T[name].isna()].kandidat)}" if T[name].isna().any() else ""))
    print(f"  Episoden-Besuche in der gewaehlten Haelfte (halbe_reihe): "
          + ", ".join(f"Kandidat {r.kandidat}: {r.halbe_reihe_episode_besuche}" for r in T.itertuples() if r.halbe_reihe_episode_besuche))


if __name__ == "__main__":
    sys.exit(main())
