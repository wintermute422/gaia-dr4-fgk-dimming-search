"""NACHTRAEGLICHE Zusatzpruefung, NICHT Teil der festgeschriebenen Plaene.

Beschlossen von Christian O. Menz am 19. Dezember 2026, NACHDEM der Probelauf
des Zusatzplans 2 (18. Dezember 2026) einen Ueberschuss schwacher, in drei
Farben bestaetigter Verdunkelungen gezeigt hatte. Die Frage ist erst durch
dieses Ergebnis entstanden. Im Paper ist die Pruefung deshalb als nachtraeglich
(post hoc) auszuweisen. Sie aendert weder die Plaene noch deren Zahlen und
entscheidet nicht ueber "Befund" oder "Obergrenze" des Sammeltests.

Frage: Sitzt der Ueberschuss bei den Sternen, die Gaia DR4 selbst als
fleckig-rotierend fuehrt (Tabelle gaiadr4.vari_rotation_modulation)?

Festgelegt am 19. Dezember 2026, vor dem ersten Rechnen dieser Pruefung:
  - Gruppe "gelistet": der Stern steht in vari_rotation_modulation.
    Gruppe "nicht gelistet": alle anderen brauchbaren Sterne.
  - Kennzahl je Gruppe: Schieflage der in drei Farben bestaetigten schwachen
    Laeufe (wie Hauptzahl des Sammeltests, sammeltest.auswertung, nach
    Bedingung 2), geteilt durch die Zahl der Sterne, in Laeufen je 100 Sterne.
  - Vergleich: Differenz der beiden Raten, Unsicherheit aus den beiden
    Gruppen-Unsicherheiten (Wurzel der Quadratsumme).
  - Nebenzahl: die gelisteten Sterne mit Aktivitaetsindex, geteilt am Median
    des Aktivitaetsindex (max_activity_index_g) der Stichprobe.
  - Keine Schwelle fuer "bestaetigt". Berichtet werden Raten, Differenz und
    der Anteil der gesamten Schieflage, der auf gelistete Sterne entfaellt.

Grenze der Pruefung: Gaias Liste stammt aus denselben Messreihen. Ein Stern
kann also gerade wegen seiner Verdunkelungen gelistet sein. Die Pruefung zeigt
nur, ob beides zusammen auftritt, nicht was die Ursache ist.

Aufruf im Ordner code:
  python flecken_pruefung.py --laden   holt die Liste (daten/rotation_dr4.csv)
  python flecken_pruefung.py --probe   nur Sammelzahlen, keine einzelnen Sterne
  python flecken_pruefung.py           wie --probe, laeuft aber nur, wenn alle
                                       Sterne geladen sind
"""
import io
import sys
import time
import numpy as np
import pandas as pd
import requests
import sammeltest

ROTATION = "../daten/rotation_dr4.csv"
GAIA_TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
STAPEL = 2000


def laden(stichprobe="../daten/stichprobe_dr4.csv"):
    """Holt fuer die Sterne der Stichprobe die Eintraege aus
    gaiadr4.vari_rotation_modulation. Abfrage in Stapeln ueber die source_id:
    der Verbund mit gaia_source bricht am ESA-Archiv nach 65 Sekunden ab."""
    s = pd.read_csv(stichprobe).source_id.tolist()
    teile = []
    for k in range(0, len(s), STAPEL):
        ids = ",".join(str(i) for i in s[k:k + STAPEL])
        q = ("SELECT TOP 5000 source_id, best_rotation_period, max_activity_index_g, mean_fit_amplitude, "
             f"num_segments, cycle_period FROM gaiadr4.vari_rotation_modulation WHERE source_id IN ({ids})")
        for versuch in range(4):
            r = requests.post(GAIA_TAP, data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q}, timeout=300)
            if r.status_code == 200 and not r.text.lstrip().startswith("<"):
                break
            time.sleep(20)
        else:
            raise RuntimeError(f"Archiv antwortet nicht (Stapel ab {k}): {r.status_code}")
        teile.append(pd.read_csv(io.StringIO(r.text)))
    t = pd.concat(teile, ignore_index=True)
    t.to_csv(ROTATION, index=False)
    print(f"{len(t)} von {len(s)} Sternen der Stichprobe stehen in vari_rotation_modulation")
    return t


def rate(b, rng):
    """Schieflage der bestaetigten Laeufe nach Bedingung 2, je 100 Sterne."""
    b = b.drop(columns=[k for k in b.columns if k.startswith(("dunkel", "hell")) and "_allein" not in k and "einzeln" not in k])
    b = b.rename(columns={k: k.replace("_allein", "") for k in b.columns})
    a = sammeltest.auswertung(b, rng, "_farbig")
    n = len(b)
    return {"sterne": n, "dunkel": a["dunkel"], "dunkel_zufall": a["dunkel_zufall"], "hell": a["hell"],
            "hell_zufall": a["hell_zufall"], "schieflage": a["schieflage"], "fehler": a["fehler"],
            "rate": 100 * a["schieflage"] / n, "rate_fehler": 100 * a["fehler"] / n}


def vergleich(s, rot):
    """s: Sterntabelle aus zusatz2_lauf (nach laeufe_pruefen). Gibt die Zeilen
    der Auswertung zurueck."""
    rng = np.random.default_rng(4)
    b = s[s.brauchbar].merge(rot[["source_id", "max_activity_index_g"]].assign(gelistet=True), on="source_id", how="left")
    b["gelistet"] = b.gelistet.fillna(False).astype(bool)
    median = float(rot.max_activity_index_g.median())
    gruppen = [("alle brauchbaren", b), ("gelistet", b[b.gelistet]), ("nicht gelistet", b[~b.gelistet]),
               ("gelistet, Aktivitaet ueber Median", b[b.gelistet & (b.max_activity_index_g > median)]),
               ("gelistet, Aktivitaet bis Median", b[b.gelistet & (b.max_activity_index_g <= median)])]
    zeilen = [{"gruppe": name, **rate(teil.drop(columns=["gelistet", "max_activity_index_g"]), rng)}
              for name, teil in gruppen if len(teil) >= 20]
    return pd.DataFrame(zeilen).set_index("gruppe"), median


def bericht(t, median):
    print("\nNACHTRAEGLICHE Flecken-Pruefung (nicht Teil der festgeschriebenen Plaene)")
    print(f"Median des Aktivitaetsindex der gelisteten Sterne der Stichprobe: {median:.4f} mag")
    for name, z in t.iterrows():
        print(f"   {name}: {int(z.sterne)} Sterne; bestaetigt dunkel {int(z.dunkel)} (Zufall {z.dunkel_zufall:.1f}), "
              f"hell {int(z.hell)} (Zufall {z.hell_zufall:.1f}); Schieflage {z.schieflage:.1f} +- {z.fehler:.1f}; "
              f"je 100 Sterne {z.rate:.2f} +- {z.rate_fehler:.2f}")
    if {"gelistet", "nicht gelistet"} <= set(t.index):
        g, n = t.loc["gelistet"], t.loc["nicht gelistet"]
        d, f = g.rate - n.rate, float(np.hypot(g.rate_fehler, n.rate_fehler))
        print(f"   Differenz gelistet minus nicht gelistet: {d:.2f} +- {f:.2f} je 100 Sterne ({d / f:.1f} Unsicherheiten)")
        print(f"   Anteil der Schieflage bei gelisteten Sternen: {100 * g.schieflage / (g.schieflage + n.schieflage):.0f} Prozent "
              f"(Anteil der gelisteten an den Sternen: {100 * g.sterne / (g.sterne + n.sterne):.0f} Prozent)")


if __name__ == "__main__":
    if "--laden" in sys.argv:
        laden()
        sys.exit(0)
    import zusatz2_lauf as z2
    s, e, m, stich, l = z2.lauf()
    print(f"Geladen {len(s)} von {len(stich)} Sternen, brauchbar {int(s.brauchbar.sum())}")
    if "--probe" not in sys.argv and len(s) < len(stich):
        print("Noch nicht alle Sterne geladen. Fuer Sammelzahlen: --probe")
        sys.exit(1)
    s, l = z2.laeufe_pruefen(s, l, m, stich)
    bericht(*vergleich(s, pd.read_csv(ROTATION)))
