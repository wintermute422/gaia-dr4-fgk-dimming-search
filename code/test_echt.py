"""Probelauf mit echten Gaia-DR4-Messreihen.

Wie test_kuenstlich.py, aber die Zeitpunkte und das Rauschen stammen von
echten Sternen aus unserer Stichprobe. Wir setzen kuenstliche Verdunkelungen
in die echten Messreihen ein und zaehlen, wie viele die Suche wiederfindet.
Vorher zaehlen wir, wie oft die Suche OHNE eingesetzte Verdunkelung anschlaegt.
Die Schwelle laesst sich umstellen, um 5 % und 2 % zu vergleichen.
"""
import glob, sys
import numpy as np
import pandas as pd
import suche

rng = np.random.default_rng(7)

def lade():
    m = pd.concat([pd.read_csv(f) for f in sorted(glob.glob("../daten/messreihen/stapel_*.csv"))])
    m = m.dropna(subset=["g_obs_time", "g_flux"])
    return [(s, d.g_obs_time.values, d.g_flux.values) for s, d in m.groupby("source_id")]

def einsetzen(t, f, tiefe, dauer):
    mitte = rng.uniform(t.min(), t.max())
    return f * (1 - tiefe * np.exp(-0.5 * ((t - mitte) / (dauer / 2.355)) ** 2))

if __name__ == "__main__":
    sterne = lade()
    print("Sterne:", len(sterne))
    for schwelle in (0.05, 0.02):
        suche.TIEFE_MIN = schwelle
        infos = [suche.finde_verdunkelungen(t, f) for _, t, f in sterne]
        brauchbar = [s for s, (fu, i) in zip(sterne, infos) if i["besuche"] >= 30 and not i["zu_unruhig"]]
        alarme = [(s[0], fu) for s, (fu, i) in zip(sterne, infos) if fu]
        print(f"\nSchwelle {schwelle:.0%}: brauchbar {len(brauchbar)}, "
              f"Anschlaege ohne Einsetzen {len(alarme)}")
        if schwelle == 0.05:
            b = [i["besuche"] for _, i in infos]; st = [i["streu"] for _, i in infos]
            print("Besuche Median", np.median(b), " Streuung Median %.4f" % np.median(st),
                  " zu unruhig:", sum(i["zu_unruhig"] for _, i in infos),
                  " unter 30 Besuche:", sum(i["besuche"] < 30 for _, i in infos))
        ruhig = [s for s, (fu, i) in zip(sterne, infos) if not fu and i["besuche"] >= 30 and not i["zu_unruhig"]]
        dauern = [3, 10, 30, 100, 300]
        for tiefe in (0.03, 0.07, 0.10, 0.20, 0.40):
            if tiefe <= schwelle: continue
            z = []
            for dauer in dauern:
                tr = n = 0
                for _ in range(3):
                    for _, t, f in ruhig:
                        tr += len(suche.finde_verdunkelungen(t, einsetzen(t, f, tiefe, dauer))[0]) > 0; n += 1
                z.append(100 * tr / n)
            print(f"  Tiefe {tiefe:.0%}: " + "  ".join(f"{q:5.1f}" for q in z))
