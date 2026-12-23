"""Wie haeufig sind weite Begleiter in der Stichprobe? Sind drei von 13 Kandidaten auffaellig?

NACHTRAEGLICH (post hoc), 23. Dezember 2026. Anlass: elfte Runde des internen
Gutachtens, Restpunkt X-2. Aendert nichts an der festgeschriebenen Suche.

Hintergrund: Drei der 13 Kandidaten (6, 11 und 13) haben einen weiten
Begleiter im Katalog von El-Badry et al. (2021, J/MNRAS/506/2269). Anhang D
des Papers sagt, mit diesen dreien als "bekannte Doppelsterne" blieben zehn
Kandidaten. Dazu fehlte die Angabe, wie haeufig solche Begleiter bei den
Sternen der Stichprobe ueberhaupt sind.

Was hier gerechnet wird:
  1. Aus dem Katalog werden alle Paare mit Parallaxe ueber 9,5 mas geholt
     (VizieR, ohne Anmeldung; Bedingung einmal an die Parallaxe des ersten und
     einmal an die des zweiten Sterns, beide Antworten vereinigt).
  2. Behalten werden Paare mit Zufallswahrscheinlichkeit R < 0,001 und Abstand
     bis 20.000 au. Diese Grenzen sind dieselben, mit denen katalogabgleich.py
     die Begleiter der drei Kandidaten beschreibt (dort: alle drei R < 0,001;
     die eigene Suche reichte bis 20.000 au).
  3. Zuordnung ueber die DR3-Kennnummer jedes Stichprobensterns
     (daten/dr3_kennzeichen.csv; der Katalog nennt Kennnummern aus EDR3, die mit
     denen aus DR3 uebereinstimmen).
  4. Anteile mit Begleiter (in jedem Abstand; weiter als 5 Bogensekunden) fuer
     die brauchbaren Sterne, fuer die Sterne nach Schritt 1 und fuer den
     wirksamen Nenner des Papers. Dazu die Wahrscheinlichkeit, bei 13 zufaellig
     gezogenen Sternen mindestens drei mit Begleiter zu finden (Binomial).
     Schritt 1 entfernt Sterne mit einem Gaia-Nachbarn innerhalb von 5
     Bogensekunden; unter den Kandidaten koennen deshalb nur weitere Begleiter
     vorkommen. Der passende Vergleich ist der Anteil im wirksamen Nenner.

Eingaben:  ../ergebnisse/sterne_filter.csv, ../daten/dr3_kennzeichen.csv,
           ../ergebnisse/katalogabgleich_kandidaten.csv
Abrufe:    ../daten/katalogabgleich/elbadry_plx1.tsv, elbadry_plx2.tsv (nicht im Archiv)
Ausgabe:   ../ergebnisse/weite_paare_stichprobe_zahlen.csv

Aufruf im Ordner code:  python weite_paare_stichprobe.py
"""
import numpy as np
import pandas as pd
from scipy.stats import binom

import gutachten_gemeinsam as gg
import katalogabgleich as ka

PLX_MIN = 9.5          # mas; die Stichprobe reicht bis 100 pc (10 mas)
R_MAX = 1e-3           # Zufallswahrscheinlichkeit des Katalogs (R_chance_align)
AU_MAX = 20000.0       # groesster Abstand
WEIT = 5.0             # Bogensekunden: Grenze von Schritt 1
SPALTEN = "Source1,Source2,Plx1,Plx2,Gmag1,Gmag2,theta,sepAU,R"


def hole(spalte, name):
    t = ka.vizier(name, "J/MNRAS/506/2269/catalog", spalten=SPALTEN, hoechstens=200000, **{spalte: f">{PLX_MIN}"})
    d = ka.eine(t, "catalog")
    assert len(d) and len(d) < 200000, (name, len(d))
    for c in ("Plx1", "Plx2", "Gmag1", "Gmag2", "theta", "sepAU", "R"):
        d[c] = d[c].map(ka.zahl)
    assert (d[spalte] > PLX_MIN).all(), f"{name}: die Bedingung an {spalte} wurde nicht angewandt"
    return d


if __name__ == "__main__":
    print("NACHTRAEGLICH (post hoc), Anlass: elfte Runde des Gutachtens (X-2). Aendert nichts an der festgeschriebenen Suche.")
    a, b = hole("Plx1", "elbadry_plx1"), hole("Plx2", "elbadry_plx2")
    P = pd.concat([a, b]).drop_duplicates(["Source1", "Source2"]).reset_index(drop=True)
    P["bogensek"] = P.theta * 3600.0                     # der Katalog nennt den Abstand in Grad
    n_alle = len(P)
    P = P[(P.R < R_MAX) & (P.sepAU <= AU_MAX)]
    print(f"Katalog: {len(a)} Paare mit Plx1 > {PLX_MIN} mas, {len(b)} mit Plx2 > {PLX_MIN} mas, zusammen {n_alle}; "
          f"mit R < {R_MAX} und Abstand bis {AU_MAX:.0f} au: {len(P)}")
    # je Stern der weiteste und der engste Begleiter
    lang = pd.concat([P[["Source1", "bogensek", "sepAU", "R"]].rename(columns={"Source1": "dr3"}),
                      P[["Source2", "bogensek", "sepAU", "R"]].rename(columns={"Source2": "dr3"})])
    lang["dr3"] = lang.dr3.astype(np.int64)
    je = lang.groupby("dr3").bogensek.agg(["min", "max", "size"])

    S = gg.sterne()
    kz = pd.read_csv("../daten/dr3_kennzeichen.csv")[["source_id", "dr3_source_id"]]
    S = S.merge(kz, on="source_id", how="left")
    assert S.dr3_source_id.notna().all() and len(S) == 40805
    S["begl_min"] = S.dr3_source_id.map(je["min"])
    S["begl_max"] = S.dr3_source_id.map(je["max"])
    S["begleiter"] = S.begl_min.notna()
    S["begleiter_weit"] = S.begl_max > WEIT            # mindestens ein Begleiter weiter als 5 Bogensekunden
    S["begleiter_nah"] = S.begl_min <= WEIT            # mindestens ein Begleiter innerhalb von 5 Bogensekunden

    kand = pd.read_csv(gg.ERG + "/katalogabgleich_kandidaten.csv")
    k = S[S.kandidat > 0]
    assert len(k) == 13 and sorted(k.kandidat[k.begleiter]) == [6, 11, 13] and sorted(k.kandidat[k.begleiter_weit]) == [6, 11, 13]
    assert sorted(kand.kandidat[kand.elbadry_zufall.astype(str).str.len() > 0].astype(str).str.lstrip("K0").astype(int)) == [6, 11, 13]

    Z = {"paare_katalog": n_alle, "paare_benutzt": len(P), "plx_min": PLX_MIN, "r_max": R_MAX, "au_max": AU_MAX}
    gruppen = {"brauchbar": S.brauchbar, "nach_schritt1": S.brauchbar & ~S.s1, "neff": S.neff,
               "brauchbar_ohne_nah": S.brauchbar & ~S.begleiter_nah.fillna(False)}
    for name, maske in gruppen.items():
        g = S[maske]
        n = len(g)
        for art in ("begleiter", "begleiter_weit"):
            m = int(g[art].sum())
            p = m / n
            Z[f"{name}_n"] = n
            Z[f"{name}_{art}"] = m
            Z[f"{name}_{art}_prozent"] = round(100 * p, 2)
            Z[f"{name}_{art}_p3von13"] = round(float(binom.sf(2, 13, p)), 3)
            Z[f"{name}_{art}_erwartet13"] = round(13 * p, 2)
        print(f"{name}: {n} Sterne; mit Begleiter {Z[f'{name}_begleiter']} ({Z[f'{name}_begleiter_prozent']} %), "
              f"mit Begleiter weiter als {WEIT:.0f} Bogensekunden {Z[f'{name}_begleiter_weit']} ({Z[f'{name}_begleiter_weit_prozent']} %); "
              f"P(mindestens 3 von 13) = {Z[f'{name}_begleiter_p3von13']} bzw. {Z[f'{name}_begleiter_weit_p3von13']}; "
              f"erwartet unter 13: {Z[f'{name}_begleiter_erwartet13']} bzw. {Z[f'{name}_begleiter_weit_erwartet13']}")
    # was aus der Haeufigkeit wuerde, wenn Sterne mit weitem Begleiter als bekannte Doppelsterne aus Zaehler und Nenner fielen
    n_ohne = int((S.neff & ~S.begleiter).sum())
    Z.update(neff_ohne_begleiter=n_ohne, anteil_10_ohne_begleiter_prozent=round(100 * 10 / n_ohne, 4), anteil_13_neff_prozent=round(100 * 13 / int(S.neff.sum()), 4))
    print(f"Wirksamer Nenner ohne Sterne mit Begleiter: {n_ohne}; 10 Kandidaten davon: {Z['anteil_10_ohne_begleiter_prozent']} % "
          f"(gegenueber 13 von {int(S.neff.sum())}: {Z['anteil_13_neff_prozent']} %)")
    pd.DataFrame({"groesse": list(Z), "wert": [str(v) for v in Z.values()]}).to_csv(gg.ERG + "/weite_paare_stichprobe_zahlen.csv", index=False)
