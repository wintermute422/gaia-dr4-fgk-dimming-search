"""Probelauf mit kuenstlichen Daten.

Wir erfinden Messreihen, die so aussehen wie die von Gaia (rund 5,5 Jahre,
unregelmaessige Besuche, kleines Rauschen, gelegentliche Ausreisser),
setzen kuenstliche Verdunkelungen hinein und zaehlen:
  1. Wie viele finden wir wieder?        (Trefferquote)
  2. Wie oft schlaegt die Suche Alarm, obwohl nichts da ist? (Fehlalarme)
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from suche import finde_verdunkelungen

rng = np.random.default_rng(42)
DAUER = 5.5 * 365.25

def gaia_zeiten(n_besuche):
    """Besuche zufaellig verteilt, aber mit Mindestabstand; viele als Doppelmessung."""
    t = np.sort(rng.uniform(0, DAUER, n_besuche))
    doppelt = rng.random(n_besuche) < 0.6
    return np.sort(np.concatenate([t, t[doppelt] + 106.5 / 1440.0]))

def messreihe(n_besuche=45, rauschen=0.003, ausreisser=0.01):
    t = gaia_zeiten(n_besuche)
    f = 1.0 + rng.normal(0, rauschen, t.size)
    schlecht = rng.random(t.size) < ausreisser          # einzelne Fehlmessungen
    f[schlecht] -= rng.uniform(0.05, 0.5, schlecht.sum())
    return t, f

def mit_verdunkelung(t, f, tiefe, dauer):
    mitte = rng.uniform(0.1 * DAUER, 0.9 * DAUER)
    form = np.exp(-0.5 * ((t - mitte) / (dauer / 2.355)) ** 2)   # glockenfoermig
    return f * (1.0 - tiefe * form)

if __name__ == "__main__":
    N = 2000
    alarme = sum(len(finde_verdunkelungen(*messreihe())[0]) > 0 for _ in range(N))
    print(f"Fehlalarme ohne Verdunkelung: {alarme} von {N} ({100*alarme/N:.2f} %)")

    tiefen = [0.07, 0.10, 0.20, 0.40]
    dauern = [3, 10, 30, 100, 300]
    quote = np.zeros((len(tiefen), len(dauern)))
    for a, tiefe in enumerate(tiefen):
        for b, dauer in enumerate(dauern):
            treffer = 0
            for _ in range(400):
                t, f = messreihe()
                treffer += len(finde_verdunkelungen(t, mit_verdunkelung(t, f, tiefe, dauer))[0]) > 0
            quote[a, b] = treffer / 400
    print("Trefferquote (Zeilen: Tiefe, Spalten: Dauer in Tagen", dauern, ")")
    for tiefe, zeile in zip(tiefen, quote):
        print(f"  {int(tiefe*100):3d} %: " + "  ".join(f"{100*q:5.1f}" for q in zeile))

    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    t, f = messreihe(); f = mit_verdunkelung(t, f, 0.20, 60)
    funde, _ = finde_verdunkelungen(t, f)
    ax[0].plot(t, f, "k.", ms=4)
    for v in funde:
        ax[0].axvspan(v["beginn"] - 5, v["ende"] + 5, color="tab:red", alpha=0.25)
    ax[0].set_xlabel("Tage seit Beginn"); ax[0].set_ylabel("Helligkeit (1 = normal)")
    ax[0].set_title("Beispiel: kuenstliche Verdunkelung, 20 %, 60 Tage")
    for tiefe, zeile in zip(tiefen, quote):
        ax[1].plot(dauern, 100 * zeile, "o-", label=f"Tiefe {int(tiefe*100)} %")
    ax[1].set_xscale("log"); ax[1].set_xlabel("Dauer der Verdunkelung (Tage)")
    ax[1].set_ylabel("wiedergefunden (%)"); ax[1].set_ylim(0, 100); ax[1].legend()
    ax[1].set_title("Trefferquote bei 45 Gaia-Besuchen")
    fig.tight_layout(); fig.savefig("../laborbuch/probelauf_kuenstlich.png", dpi=130)
