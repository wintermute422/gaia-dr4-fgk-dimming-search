"""Welche Farbe haben die zu dunklen Einzelbesuche vor den ersten zwei Enteisungen?

NACHTRAEGLICH (nach den eigentlichen Laeufen, fuer das Paper). Nicht Teil der
festgeschriebenen Plaene.

zeit_pruefung.py hat gezeigt: Vor den ersten zwei Enteisungen des Satelliten
(23.9.2014 = Tag 1726 und 3.6.2015 = Tag 1979) sind Einzelbesuche, die mehr
als 2 Prozent zu dunkel sind, etwa doppelt so haeufig wie spaeter. Auf den
Spiegeln sass in dieser Zeit Wassereis. Eis schluckt blaues Licht staerker als
rotes. Wenn der Effekt vom Eis kommt, muesste er in G und BP zu sehen sein,
in RP kaum. Hier wird das ausgezaehlt.

Auswahl: brauchbare Sterne, deren Schwelle in der Hauptsuche genau 2 Prozent
ist (uebliche Schwankung in G hoechstens 0,4 Prozent), damit "mehr als
2 Prozent zu dunkel" bei jedem Stern ein Ausreisser von mindestens dem
Fuenffachen der Schwankung ist. Gezaehlt werden nur Besuche, in denen alle
drei Farben gemessen sind. Besuche und Reinigung wie in der Suche
(schneller Rechenweg aus trefferquote.py).

Zeitraeume: vor der ersten Enteisung (Tage 1660 bis 1730), zwischen erster
Enteisung und erster Nachfokussierung (1740 bis 1760), danach (1760 bis 1880),
vor der zweiten Enteisung (1880 bis 1980), danach (2000 bis 2100), Rest der
Messzeit (2100 bis 3700). In den Tagen 1730 bis 1740 und 1980 bis 1990 gibt es
keine Messungen (Enteisung).

Zweiter Teil: die Verdunkelungen der Hauptsuche (zusatz_ereignisse.csv), die
in den Zeitraeumen von zeit_pruefung.py beginnen (Tage 1660 bis 1740 und 1880
bis 2000), getrennt danach, ob sie in drei Farben bestaetigt sind.

Aufruf im Ordner code:  python zeit_farben.py > ../ergebnisse/zeit_farben.log
Nebenprodukt: ../ergebnisse/zeit_farben.csv (dieselbe Tabelle).
"""
import numpy as np
import pandas as pd
import trefferquote as tq

ERG = "../ergebnisse"
ZEITRAEUME = (("vor Enteisung 1", 1660, 1730), ("Enteisung 1 bis Nachfokussierung 1", 1740, 1760), ("danach", 1760, 1880),
              ("vor Enteisung 2", 1880, 1980), ("nach Enteisung 2", 2000, 2100), ("Rest der Messzeit", 2100, 3700))
SCHWELLE = 0.02
STREU_MAX = 0.004          # Schwelle der Hauptsuche = max(2 Prozent, 5 mal Schwankung) ist dann genau 2 Prozent


def besuche_aller_sterne():
    D = tq.lade()
    s = D["sterne"]
    teile = []
    for k in np.where(s.brauchbar.fillna(False).values)[0]:
        t, g, bp, rp, g0, bp0, rp0 = tq.stern(k)
        tab = tq.besuchstabelle_schnell(t, *tq.bereinige_schnell(g, bp, rp, g0, bp0, rp0))
        if not tab["streu"]["g"] <= STREU_MAX:
            continue
        n = len(tab["z"])
        teile.append(np.c_[np.full(n, k), tab["z"], tab["g"] - 1, tab["bp"] - 1, tab["rp"] - 1])
    b = pd.DataFrame(np.concatenate(teile), columns=["k", "z", "g", "bp", "rp"])
    b["mag"] = s.phot_g_mean_mag.values[b.k.astype(int)]
    return b, int(b.k.nunique())


if __name__ == "__main__":
    print("Nachtraegliche Pruefung, nicht Teil der festgeschriebenen Plaene.")
    b, n_sterne = besuche_aller_sterne()
    b = b.dropna(subset=["g", "bp", "rp"])
    print(f"{n_sterne} brauchbare Sterne mit Schwankung in G bis 0,4 Prozent; {len(b)} Besuche mit allen drei Farben")
    print("Raten je 10.000 Besuche. dunkel = mehr als 2 Prozent unter dem Normalwert.")
    zeilen = []
    for name, lo, hi in ZEITRAEUME:
        for auswahl, maske in (("alle", np.ones(len(b), bool)), ("G unter 9", (b.mag < 9).values), ("G ab 9", (b.mag >= 9).values)):
            t = b[((b.z >= lo) & (b.z < hi)).values & maske]
            n = len(t)
            gd = t.g < -SCHWELLE
            zeile = {"zeitraum": name, "tag_von": lo, "tag_bis": hi, "auswahl": auswahl, "besuche": n,
                     "g_dunkel": int(gd.sum()),
                     "g_dunkel_rp_normal": int((gd & (t.rp > -0.005)).sum()),
                     "alle_drei_dunkel": int((gd & (t.bp < -SCHWELLE) & (t.rp < -SCHWELLE)).sum()),
                     "bp_dunkel": int((t.bp < -SCHWELLE).sum()), "rp_dunkel": int((t.rp < -SCHWELLE).sum()),
                     "median_bp_bei_g_dunkel": float(100 * t.bp[gd].median()) if gd.any() else np.nan,
                     "median_rp_bei_g_dunkel": float(100 * t.rp[gd].median()) if gd.any() else np.nan}
            zeilen.append(zeile)
            r = lambda x: 1e4 * x / n
            print(f"{name}, {auswahl}: {n} Besuche; G dunkel {zeile['g_dunkel']} ({r(zeile['g_dunkel']):.1f}); "
                  f"davon RP normal (ueber -0,5 Prozent) {zeile['g_dunkel_rp_normal']} ({r(zeile['g_dunkel_rp_normal']):.1f}); "
                  f"G, BP und RP dunkel {zeile['alle_drei_dunkel']} ({r(zeile['alle_drei_dunkel']):.1f}); "
                  f"BP dunkel {zeile['bp_dunkel']} ({r(zeile['bp_dunkel']):.1f}); RP dunkel {zeile['rp_dunkel']} ({r(zeile['rp_dunkel']):.1f}); "
                  f"Median bei G dunkel: BP {zeile['median_bp_bei_g_dunkel']:+.2f} Prozent, RP {zeile['median_rp_bei_g_dunkel']:+.2f} Prozent")
    pd.DataFrame(zeilen).to_csv(f"{ERG}/zeit_farben.csv", index=False)

    # Zweiter Teil: Ereignisse der Hauptsuche
    ev = pd.read_csv(f"{ERG}/zusatz_ereignisse.csv")
    d = ev[ev.richtung == -1]
    frueh = ((d.beginn >= 1660) & (d.beginn < 1740)) | ((d.beginn >= 1880) & (d.beginn < 2000))
    print("\nVerdunkelungen der Hauptsuche in G nach Beginn (Tage 1660 bis 1740 und 1880 bis 2000 gegen uebrige Zeit):")
    for name, m in (("in den Zeitraeumen", frueh), ("uebrige Zeit", ~frueh)):
        t = d[m]
        print(f"   {name}: {len(t)} Ereignisse; in drei Farben bestaetigt {int((t.drei_farben == 'ja').sum())}, "
              f"nicht bestaetigt {int((t.drei_farben == 'nein').sum())}, nicht pruefbar {int((t.drei_farben == 'nicht_pruefbar').sum())}")
