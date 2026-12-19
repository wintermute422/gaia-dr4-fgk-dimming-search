"""Nachbar-Kontrolle getrennt nach Abstand der beiden Sterne und nach Zeitraum.

NACHTRAEGLICH (nach den eigentlichen Laeufen, fuer das Paper, 19. Dezember
2026). Nicht Teil der festgeschriebenen Plaene.

Anlass: Kandidat 13 hat einen Begleitstern in 10,6 Bogensekunden Abstand, der
selbst zur Stichprobe gehoert und in denselben Durchgaengen gemessen wird
(begleiter_kandidat13.py). Wie viel sagt ein so naher Vergleichsstern ueber
eine Stoerung des Instruments? Dazu wird die Nachbar-Kontrolle (Zusatz A,
nachbarn.py, Auswertungen 1 und 2, Zahlen unveraendert) nach dem Abstand der
Paare aufgeteilt, einmal fuer die Zeitraeume vor den ersten zwei Enteisungen
(Tage 1660 bis 1740 und 1880 bis 2000, wie zeit_pruefung.py) und einmal fuer
die uebrige Zeit. Je enger die Paare, desto eher laufen beide Sterne ueber
denselben Detektor; teilen enge Paare ihre zu dunklen Ausreisser viel
haeufiger als weite, dann ist ein unauffaelliger naher Begleiter ein starkes
Argument gegen das Instrument.

Rechenweg wie nachbar_zeit.py (schneller Rechenweg aus trefferquote.py,
nur brauchbare Sterne). Zur Kontrolle steht in der ersten Zeile die Auswertung
ueber alle Paare und die ganze Zeit; sie muss die Zahlen des eigentlichen
Laufs wiedergeben.

Aufruf im Ordner code:  python nachbar_abstand.py
Ausgabe: ../ergebnisse/nachbar_abstand.log und nachbar_abstand.csv
"""
import numpy as np
import pandas as pd
import nachbarn
import trefferquote as tq
from nachbar_zeit import davor

GRENZEN = (10.0, 60.0, 300.0, 1200.0, 2520.0)     # Bogensekunden: 10" bis 1', 1' bis 5', 5' bis 20', 20' bis 0,7 Grad
NAMEN = ("10 Bogensek. bis 1 Bogenmin.", "1 bis 5 Bogenmin.", "5 bis 20 Bogenmin.", "20 Bogenmin. bis 0,7 Grad")


def main():
    D = tq.lade()
    brauchbar = D["sterne"].brauchbar.fillna(False).astype(bool).values
    teile = []
    for k in np.where(brauchbar)[0]:
        t, gf, bf, rf, g0, bp0, rp0 = tq.stern(k)
        g, _, _ = tq.bereinige_schnell(gf, bf, rf, g0, bp0, rp0)
        da = np.isfinite(g) & np.isfinite(t)
        if da.sum() < 10:
            continue
        rel = g[da] / np.median(g[da]) - 1.0
        streu = 1.4826 * np.median(np.abs(rel))
        if not streu > 0:
            continue
        teile.append(pd.DataFrame({"source_id": D["ids"][k], "zeit": t[da], "rel": rel, "z": rel / streu, "reihe": 0}))
    m = pd.concat(teile, ignore_index=True)
    stich = pd.read_csv("../daten/stichprobe_dr4.csv")
    p = nachbarn.paare(stich)
    g = nachbarn.gleichzeitige(m, p)
    frueh = davor(g.zeit.values)
    zeilen, text = [], []

    def zeile(name, zeitraum, teil, paare_n):
        gl = nachbarn.gleichlauf(teil)
        a = nachbarn.ausreisser(teil)
        z = {"abstand": name, "zeitraum": zeitraum, "paare": paare_n, "durchgaenge": len(teil),
             "gleichlauf": gl["gleichlauf"], "gleichlauf_fehler": gl["fehler"],
             "dunkel": a["dunkel"]["a"], "dunkel_beide": a["dunkel"]["beide"], "dunkel_erwartet": a["dunkel"]["erwartet_beide"],
             "hell": a["hell"]["a"], "hell_beide": a["hell"]["beide"], "hell_erwartet": a["hell"]["erwartet_beide"]}
        zeilen.append(z)
        s = (f"{name}, {zeitraum}: {paare_n} Paare, {len(teil)} gemeinsame Durchgaenge, "
             f"Gleichlauf {gl['gleichlauf']:.3f} +- {gl['fehler']:.3f}; "
             f"dunkle Ausreisser {z['dunkel']}, beide {z['dunkel_beide']} (erwartet {z['dunkel_erwartet']:.1f}); "
             f"helle Ausreisser {z['hell']}, beide {z['hell_beide']} (erwartet {z['hell_erwartet']:.1f})")
        print(s, flush=True)
        text.append(s)

    kopf = (f"Nachtraegliche Pruefung, nicht Teil der festgeschriebenen Plaene.\n"
            f"{m.source_id.nunique()} Sterne mit Einzelmessungen, {len(p)} Paare, "
            f"{g[['a', 'b']].drop_duplicates().shape[0]} mit gemeinsamen Durchgaengen.\n"
            f"Ausreisser = Abweichung ueber dem 3-fachen der ueblichen Schwankung des Sterns; "
            f"'beide' = der Nachbar ist im selben Durchgang ebenfalls Ausreisser.")
    print(kopf)
    zeile("alle Abstaende", "ganze Zeit", g, g[["a", "b"]].drop_duplicates().shape[0])
    for (lo, hi), name in zip(zip(GRENZEN[:-1], GRENZEN[1:]), NAMEN):
        teil = g[(g.abstand >= lo) & (g.abstand < hi)]
        n = teil[["a", "b"]].drop_duplicates().shape[0]
        fr = davor(teil.zeit.values)
        zeile(name, "vor den Enteisungen", teil[fr], teil[fr][["a", "b"]].drop_duplicates().shape[0])
        zeile(name, "uebrige Zeit", teil[~fr], n)
    pd.DataFrame(zeilen).to_csv("../ergebnisse/nachbar_abstand.csv", index=False)
    open("../ergebnisse/nachbar_abstand.log", "w", encoding="utf-8").write(kopf + "\n" + "\n".join(text) + "\n")


if __name__ == "__main__":
    main()
