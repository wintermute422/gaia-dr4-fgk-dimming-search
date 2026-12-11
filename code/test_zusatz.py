"""Probelauf fuer die Zusatzsuchen (Z1 bis Z3) mit den 360 Probesternen.

Wie test_echt.py: Wir setzen kuenstliche Signale in echte Messreihen ein und
zaehlen, wie viele die Routinen wiederfinden und richtig einordnen.

  Teil A  Aufhellungen: Trefferquote nach Hoehe und Dauer.
  Teil B  Farbe: Wie oft wird ein graues bzw. ein staubartiges Ereignis
          richtig erkannt?
  Teil C  Verblassen: Trefferquote nach Trend pro Jahr, und wie oft die
          Regel OHNE eingesetzten Trend anschlaegt.

Es werden nur Sammelzahlen ausgegeben, keine einzelnen Sterne.
Aufruf im Ordner code:  python test_zusatz.py
Mit --regel wird nach dem Einsetzen die Regel fuer Einzelmessungen
(reinigung.py) angewendet, wie im eigentlichen Lauf. Dann gibt es zusaetzlich
Teil H: Verdunkelungen der Hauptsuche, grau und staubartig.
"""
import glob
import sys
import reinigung
import numpy as np
import pandas as pd
import suche
import zusatzsuche as zs

rng = np.random.default_rng(11)
REGEL = "--regel" in sys.argv

def unt(d):
    return zs.untersuche_stern(reinigung.bereinige(d) if REGEL else d)
STAUB = zs.STAUB_VERHAELTNIS
# Staerke je Kanal relativ zu G. Staub: Blau staerker, Rot schwaecher als G.
# (Verhaeltnis BP zu RP = 1,66; G liegt dazwischen.)
FARBEN = {"grau": {"g": 1.0, "bp": 1.0, "rp": 1.0},
          "staub": {"g": 1.0, "bp": 1.26, "rp": 1.26 / STAUB}}

def lade(ordner="../daten/messreihen"):
    m = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(ordner + "/stapel_00[01]*.csv"))])
    return [d for _, d in m.groupby("source_id")]

def mit_ereignis(d, staerke, dauer, richtung, farbe):
    """Setzt eine glockenfoermige Verdunkelung (richtung -1) oder Aufhellung
    (+1) der Halbwertsbreite 'dauer' Tage ein."""
    t = d.g_obs_time.values
    mitte = rng.uniform(np.nanmin(t), np.nanmax(t))
    form = np.exp(-0.5 * ((t - mitte) / (dauer / 2.355)) ** 2)
    e = d.copy()
    for k in zs.KANAELE:
        e[k + "_flux"] = d[k + "_flux"].values * (1 + richtung * staerke * FARBEN[farbe][k] * form)
    return e

def mit_trend(d, pro_jahr, farbe):
    t = d.g_obs_time.values
    e = d.copy()
    for k in zs.KANAELE:
        e[k + "_flux"] = d[k + "_flux"].values * (1 + pro_jahr * FARBEN[farbe][k] * (t - np.nanmean(t)) / zs.JAHR)
    return e

if __name__ == "__main__":
    sterne = lade()
    erst = [unt(d) for d in sterne]
    ruhig = [d for d, (z, er) in zip(sterne, erst)
             if z["besuche"] >= 30 and not z["zu_unruhig"] and not er]
    print(f"Sterne {len(sterne)}, ruhig und ohne eigenes Ereignis {len(ruhig)}")

    print("\nTeil A: Aufhellungen wiedergefunden (Prozent), Spalten = Dauer in Tagen")
    dauern = [3, 10, 30, 100, 300]
    print("  Hoehe   " + "  ".join(f"{x:5d}" for x in dauern))
    for hoehe in (0.03, 0.07, 0.10, 0.20, 0.40):
        z = []
        for dauer in dauern:
            tr = n = 0
            for d in ruhig:
                e = mit_ereignis(d, hoehe, dauer, +1, "grau")
                if REGEL:
                    e = reinigung.bereinige(e)
                dd = e.dropna(subset=["g_obs_time", "g_flux"])
                tr += len(zs.finde_aufhellungen(dd.g_obs_time.values, dd.g_flux.values)[0]) > 0
                n += 1
            z.append(100 * tr / n)
        print(f"  {hoehe:4.0%}    " + "  ".join(f"{q:5.1f}" for q in z))

    if REGEL:
        print("\nTeil H: Verdunkelungen wiedergefunden (Prozent), Spalten = Dauer in Tagen")
        for farbe in ("grau", "staub"):
            print("  " + farbe + "   " + "  ".join(f"{x:5d}" for x in dauern))
            for tiefe in (0.03, 0.07, 0.10, 0.20, 0.40):
                z = []
                for dauer in dauern:
                    tr = 0
                    for d in ruhig:
                        e = reinigung.bereinige(mit_ereignis(d, tiefe, dauer, -1, farbe))
                        dd = e.dropna(subset=["g_obs_time", "g_flux"])
                        tr += len(suche.finde_verdunkelungen(dd.g_obs_time.values, dd.g_flux.values)[0]) > 0
                    z.append(100 * tr / len(ruhig))
                print(f"  {tiefe:4.0%}    " + "  ".join(f"{q:5.1f}" for q in z))

    print("\nTeil B: Farbe gefundener Verdunkelungen (Dauer 100 und 300 Tage gemischt)")
    print("  eingesetzt  Tiefe  gefunden  drei Farben | grau  blau staerker  rot staerker  unentschieden")
    for farbe in ("grau", "staub"):
        for tiefe in (0.03, 0.05, 0.10, 0.20):
            zahl = {"grau": 0, "blau_staerker": 0, "rot_staerker": 0, "unentschieden": 0, "nicht_pruefbar": 0}
            gef = drei = 0
            for dauer in (100, 300):
                for d in ruhig:
                    _, er = unt(mit_ereignis(d, tiefe, dauer, -1, farbe))
                    er = [x for x in er if x["richtung"] < 0]
                    if not er:
                        continue
                    x = max(er, key=lambda q: q["ausschlag"])
                    gef += 1
                    drei += x["drei_farben"] == "ja"
                    zahl[x["klasse"]] += 1
            print(f"  {farbe:10s}  {tiefe:4.0%}   {gef:5d}    {100*drei/max(gef,1):5.1f} %   | "
                  f"{100*zahl['grau']/max(gef,1):5.1f}  {100*zahl['blau_staerker']/max(gef,1):8.1f}"
                  f"  {100*zahl['rot_staerker']/max(gef,1):12.1f}  {100*zahl['unentschieden']/max(gef,1):10.1f}")

    print("\nTeil C: Verblassen")
    grund = pd.DataFrame([z for z, _ in erst])
    grund["phot_g_mean_mag"] = 9.0     # Probelauf: eine gemeinsame Eichung fuer alle
    brauchbar = grund[(grund.besuche >= 30) & (~grund.zu_unruhig.fillna(True).astype(bool))
                      & np.isfinite(grund.g_steigung)]
    geeicht = zs.eiche_trends(brauchbar)
    med = (brauchbar.g_steigung - geeicht.g_steigung_korr).iloc[0]
    pop = geeicht.pop_streu.iloc[0]
    print(f"  Typischer Trend aller Probesterne {100*med:+.4f} %/Jahr, Streuung {100*pop:.4f} %/Jahr")
    print(f"  Regel schlaegt ohne Einsetzen an bei {int(geeicht.apply(zs.trendkandidat, axis=1).sum())} von {len(geeicht)} Sternen")
    print("  eingesetzt  %/Jahr  als Kandidat gefunden | davon grau  blau staerker  unentschieden")
    for farbe in ("grau", "staub"):
        for pj in (0.001, 0.002, 0.003, 0.005, 0.01):
            tr = n = 0
            zahl = {"grau": 0, "blau_staerker": 0, "rot_staerker": 0, "unentschieden": 0, "nicht_pruefbar": 0}
            for d in ruhig:
                z, _ = unt(mit_trend(d, -pj, farbe))
                if not np.isfinite(z.get("g_steigung", np.nan)):
                    continue
                z["g_steigung_korr"] = z["g_steigung"] - med
                z["pop_sigma"] = z["g_steigung_korr"] / pop
                n += 1
                if zs.trendkandidat(z):
                    tr += 1
                    zahl[z["klasse"]] += 1
            print(f"  {farbe:10s}  {100*pj:4.1f}    {100*tr/n:5.1f} %              | "
                  f"{100*zahl['grau']/max(tr,1):5.1f}  {100*zahl['blau_staerker']/max(tr,1):8.1f}  {100*zahl['unentschieden']/max(tr,1):10.1f}")
