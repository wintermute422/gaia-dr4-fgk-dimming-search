"""Nachbar-Kontrolle getrennt nach Zeitraum.

NACHTRAEGLICH (nach den eigentlichen Laeufen, fuer das Paper). Nicht Teil der
festgeschriebenen Plaene.

Frage: Vor den ersten zwei Enteisungen des Satelliten (Tage 1660 bis 1740 und
1880 bis 2000) sind zu dunkle Einzelbesuche doppelt so haeufig wie sonst
(zeit_pruefung.py). Trifft das alle Sterne eines Durchgangs gemeinsam, oder
einzelne? Wenn gemeinsam, muessten gleichzeitig gemessene Nachbarn in diesen
Zeitraeumen viel haeufiger zusammen Ausreisser sein als sonst.

Rechenweg: wie Zusatz A (nachbarn.py, Auswertungen 1 und 2), nur getrennt nach
der Zeit des gemeinsamen Durchgangs. Die Einzelmessungen werden mit dem
schnellen Rechenweg aus trefferquote.py bereinigt (G1 bis G7), der fuer
3.000 Sterne mit den festgeschriebenen Programmen verglichen ist. Zur
Kontrolle steht in der ersten Zeile die Auswertung ueber die ganze Zeit; sie
muss die Zahlen des eigentlichen Laufs (zusatz2_lauf.log) wiedergeben. Wie
dort gehen nur die brauchbaren Sterne ein.

Aufruf im Ordner code:  python nachbar_zeit.py
Ausgabe: ../ergebnisse/nachbar_zeit.log
"""
import numpy as np
import pandas as pd
import nachbarn
import trefferquote as tq

VOR = ((1660, 1740), (1880, 2000))     # wie in zeit_pruefung.py


def davor(tag):
    tag = np.asarray(tag, float)
    return sum(((tag >= a) & (tag < e)) for a, e in VOR).astype(bool)


def main():
    D = tq.lade()
    brauchbar = D["sterne"].brauchbar.fillna(False).astype(bool).values     # wie im eigentlichen Lauf: nur brauchbare Sterne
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
    aus = []

    def zeile(name, teil):
        gl = nachbarn.gleichlauf(teil)
        a = nachbarn.ausreisser(teil)
        text = (f"{name}: {len(teil)} gemeinsame Durchgaenge, Gleichlauf {gl['gleichlauf']:.3f} +- {gl['fehler']:.3f}; "
                f"dunkle Ausreisser {a['dunkel']['a']}, beide {a['dunkel']['beide']} (erwartet {a['dunkel']['erwartet_beide']:.1f}); "
                f"helle Ausreisser {a['hell']['a']}, beide {a['hell']['beide']} (erwartet {a['hell']['erwartet_beide']:.1f})")
        print(text, flush=True)
        aus.append(text)

    kopf = (f"Nachtraegliche Pruefung, nicht Teil der festgeschriebenen Plaene.\n"
            f"{m.source_id.nunique()} Sterne mit Einzelmessungen, {len(p)} Paare, {g[['a', 'b']].drop_duplicates().shape[0]} mit gemeinsamen Durchgaengen")
    print(kopf)
    frueh = davor(g.zeit.values)
    zeile("ganze Zeit", g)
    zeile("Tage 1660 bis 1740 und 1880 bis 2000", g[frueh])
    zeile("Tage 1660 bis 1740", g[(g.zeit >= 1660) & (g.zeit < 1740)])
    zeile("Tage 1880 bis 2000", g[(g.zeit >= 1880) & (g.zeit < 2000)])
    zeile("uebrige Zeit", g[~frueh])
    open("../ergebnisse/nachbar_zeit.log", "w", encoding="utf-8").write(kopf + "\n" + "\n".join(aus) + "\n")


if __name__ == "__main__":
    main()
