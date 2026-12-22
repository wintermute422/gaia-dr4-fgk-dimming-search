"""NACHTRAEGLICH (post hoc): Vergleichsblatt Gaia DR3 gegen Gaia DR4 fuer die sechs Kandidaten mit DR3-Einzelphotometrie.

Anlass: Gutachten vom 21. Dezember 2026, Befund G-006 ("Die DR3-Messreihen in
die Blaetter der Einzelansicht aufnehmen"). Die 13 Blaetter der Einzelansicht
vom 19. Dezember bleiben, wie sie sind; dieses Programm legt ein eigenes Blatt
daneben. Es rechnet nichts Neues: Die Zahlen stammen aus gutachten_dr3.py
(dr3.log, dr3_ereignisbesuche.csv, dr3_kandidaten.csv) und werden hier nur
gezeichnet und zur Kontrolle noch einmal mit denselben Funktionen bestimmt.

Gezeichnet wird je Kandidat (2, 3, 4, 6, 12, 13):
  oben   die Helligkeit in G je Besuch aus DR4 (Kreise) und aus DR3 (Quadrate),
         jeweils in Prozent gegen den Median der Besuche des eigenen Katalogs im
         gemeinsamen Zeitraum (bis zum letzten DR3-Besuch); die Ereignisbesuche
         der festgeschriebenen Suche sind grau hinterlegt
  unten  DR4 minus DR3 fuer die Besuche, die beide Kataloge haben
         (Prozentpunkte)

Eingabe: daten/messreihen/gutachten/dr3_<source_id>.csv (gutachten_gaia_abruf.py)
und die DR4-Messreihen des Projekts.

Aufruf im Ordner code:  python gutachten_dr3_blaetter.py > ../ergebnisse/gutachten/dr3_blaetter.log
Ausgabe: ../ergebnisse/einzelansicht/dr3_vergleich.png und .pdf
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import gutachten_gemeinsam as gg
import gutachten_dr3 as g3

ZIEL = gg.ERG + "/einzelansicht"
BLAU, ORANGE = "#257de0", "#f47230"      # DR4, DR3
TEXT, LEISE, RASTER = "#1f2328", "#59636e", "#d9dee3"


def komma(x, _=None):
    """Achsenbeschriftung mit Dezimalkomma und echtem Minuszeichen."""
    s = f"{x:g}".replace(".", ",")
    return s.replace("-", "\u2212")


def zahl(x, stellen=2):
    return f"{x:.{stellen}f}".replace(".", ",").replace("-", "\u2212")


if __name__ == "__main__":
    print("NACHTRAEGLICH (post hoc), Anlass: Gutachten vom 21.12.2026 (G-006). Zeichnet nur; aendert nichts an der festgeschriebenen Suche.")
    D = gg.lade()
    mit_dr3 = [s for s in gg.KANDIDATEN
               if os.path.exists(f"{g3.ORDNER}/dr3_{s}.csv") and os.path.getsize(f"{g3.ORDNER}/dr3_{s}.csv") > 0]
    print("Kandidaten mit DR3-Einzelphotometrie:", [gg.NUMMER[s] for s in mit_dr3])
    assert [gg.NUMMER[s] for s in mit_dr3] == [2, 3, 4, 6, 12, 13]

    plt.rcParams.update({"font.size": 9, "axes.edgecolor": LEISE, "axes.labelcolor": TEXT, "xtick.color": LEISE,
                         "ytick.color": LEISE, "text.color": TEXT, "axes.linewidth": 0.6, "font.family": "DejaVu Sans"})
    fig = plt.figure(figsize=(13.2, 8.6))
    aussen = fig.add_gridspec(2, 3, left=0.055, right=0.985, top=0.80, bottom=0.065, wspace=0.17, hspace=0.42)

    for platz, sid in enumerate(mit_dr3):
        nr = gg.NUMMER[sid]
        t3, info = g3.dr3_tabelle(sid)
        t4 = gg.tabelle(D["platz"][sid])
        ende3 = t3["z"].max()
        a3, a4 = g3.bezogen(t3, ende3), g3.bezogen(t4, ende3)
        funde4, _ = gg.regel(t4)
        ereignis_tage = [t4["z"][v] for e in funde4 for v in range(e["i"], e["j"] + 1)]
        im_dr3 = [z for z in ereignis_tage if z <= ende3 + 0.5]

        # gemeinsame Besuche: naechster DR4-Besuch innerhalb eines halben Tages
        gem_z, gem_d = [], []
        for z, w3 in zip(a3["z"], a3["g"]):
            m = int(np.argmin(np.abs(a4["z"] - z)))
            if abs(a4["z"][m] - z) < 0.5 and np.isfinite(a4["g"][m]) and np.isfinite(w3):
                gem_z.append(z)
                gem_d.append(100 * (a4["g"][m] - w3))
        gem_z, gem_d = np.array(gem_z), np.array(gem_d)
        streu = 1.4826 * np.median(np.abs(gem_d - np.median(gem_d)))

        innen = aussen[platz // 3, platz % 3].subgridspec(2, 1, height_ratios=[3.2, 1], hspace=0.07)
        ax, bx = fig.add_subplot(innen[0]), fig.add_subplot(innen[1])
        links, rechts = min(a3["z"].min(), a4["z"].min()) - 25, ende3 + 25
        for achse in (ax, bx):
            achse.set_xlim(links, rechts)
            achse.grid(True, color=RASTER, lw=0.5)
            achse.set_axisbelow(True)
            achse.axhline(0, color=LEISE, lw=0.7)
            for seite in ("top", "right"):
                achse.spines[seite].set_visible(False)
            achse.yaxis.set_major_formatter(FuncFormatter(komma))
            achse.tick_params(length=3, width=0.6)

        # Ereignisbesuche der festgeschriebenen Suche grau hinterlegen (zusammenhaengend je Ereignis)
        for e in funde4:
            z0, z1 = t4["z"][e["i"]], t4["z"][e["j"]]
            if z0 <= ende3 + 0.5:
                for achse in (ax, bx):
                    achse.axvspan(z0 - 4, min(z1, ende3) + 4, color="#8c959f", alpha=0.22, lw=0,
                                  label="Ereignis der Suche" if achse is ax else None)

        ax.plot(a3["z"], 100 * (a3["g"] - 1), "s", ms=7.5, mfc="none", mec=ORANGE, mew=1.5, label="Gaia DR3 (2022)", zorder=3)
        ax.plot(a4["z"], 100 * (a4["g"] - 1), "o", ms=4.2, mfc=BLAU, mec="white", mew=0.5, label="Gaia DR4 (2026)", zorder=4)
        bx.plot(gem_z, gem_d, "o", ms=3.6, mfc=TEXT, mec="white", mew=0.4, zorder=3)
        ax.tick_params(labelbottom=False)
        bx.set_xlabel("Tage seit dem 1. Januar 2010")
        grenze = max(0.6, 1.25 * np.nanmax(np.abs(gem_d)))
        bx.set_ylim(-grenze, grenze)
        if platz % 3 == 0:
            ax.set_ylabel("Helligkeit in G (%)")
            bx.set_ylabel("DR4 − DR3")

        kopf = f"Kandidat {nr}"
        if im_dr3:
            unten = (f"{len(im_dr3)} Ereignisbesuche in beiden Fassungen, {len(gem_z)} gemeinsame Besuche,\n"
                     f"Streuung DR4 − DR3: {zahl(streu)} Prozentpunkte")
        else:
            unten = (f"Ereignis erst an den Tagen {ereignis_tage[0]:.0f} und {ereignis_tage[-1]:.0f}, nach dem Ende von DR3;\n"
                     f"{len(gem_z)} gemeinsame Besuche, Streuung DR4 − DR3: {zahl(streu)} Prozentpunkte")
        ax.text(0, 1.20, kopf, transform=ax.transAxes, fontsize=10.5, fontweight="bold", color=TEXT, va="bottom", ha="left")
        ax.text(1, 1.20, f"Gaia DR4 {sid}", transform=ax.transAxes, fontsize=7.6, color=LEISE, va="bottom", ha="right")
        ax.text(0, 1.035, unten, transform=ax.transAxes, fontsize=7.8, color=LEISE, va="bottom", ha="left", linespacing=1.25)

        if platz == 0:
            griffe, namen = ax.get_legend_handles_labels()
            ordnung = [namen.index(n) for n in ("Gaia DR4 (2026)", "Gaia DR3 (2022)", "Ereignis der Suche")]
            fig.legend([griffe[i] for i in ordnung], [namen[i] for i in ordnung], loc="upper left", bbox_to_anchor=(0.047, 0.915),
                       ncol=3, frameon=False, fontsize=9, handletextpad=0.5, columnspacing=1.8, markerscale=1.25)

        print(f"Kandidat {nr:2d}: DR3 {len(a3['z'])} Besuche bis Tag {ende3:.0f}, DR4 im selben Zeitraum {len(a4['z'])}; gemeinsame {len(gem_z)}; "
              f"DR4 minus DR3: Median {np.median(gem_d):+.2f}, Streuung {streu:.2f}, groesster Betrag {np.abs(gem_d).max():.2f} Prozentpunkte; "
              f"Ereignisbesuche im DR3-Zeitraum: {len(im_dr3)} von {len(ereignis_tage)}")

    fig.text(0.055, 0.978, "Dieselben Ereignisse in zwei unabhängigen Verarbeitungen: Gaia DR3 gegen Gaia DR4", fontsize=13,
             fontweight="bold", color=TEXT, va="top", ha="left")
    fig.text(0.055, 0.944, "Sechs der 13 Kandidaten haben Einzelphotometrie in Gaia DR3 (bis Mai 2017). Oben: Helligkeit je Besuch gegen den Median "
             "des jeweiligen Katalogs im gemeinsamen Zeitraum.\n"
             "Unten: Unterschied in Prozentpunkten. Nachträglich (post hoc) gezeichnet, Anlass: Gutachten vom 21.12.2026, Befund G-006. "
             "Zahlen: ergebnisse/gutachten/dr3.log.",
             fontsize=8.4, color=LEISE, va="top", ha="left", linespacing=1.35)
    os.makedirs(ZIEL, exist_ok=True)
    fig.savefig(f"{ZIEL}/dr3_vergleich.png", dpi=150)
    fig.savefig(f"{ZIEL}/dr3_vergleich.pdf")
    print(f"geschrieben: {ZIEL}/dr3_vergleich.png und .pdf")
