"""NACHTRAEGLICH (post hoc): Messreihen der elf "zu unruhigen" Sterne mit tiefen Verdunkelungen in drei Farben.

Anlass: Gutachten vom 21. Dezember 2026, Befund G-048 ("die Messreihen der elf
Sterne selbst ansehen"). Die Suche schliesst Sterne mit mehr als 2 % Schwankung
aus (Analyseplan); gutachten_unruhige.py beschreibt diese Gruppe und findet elf
Sterne, die die Filterschritte 1, 2 und 4 bestehen und in mindestens zwei
aufeinanderfolgenden Besuchen in allen drei Farben mehr als 10 % unter ihrem
Normalwert liegen (Tabelle E.3 des Papers). Dieses Programm rechnet nichts
Neues, es zeichnet ihre Messreihen: Helligkeit je Besuch in G, BP und RP in
Prozent gegen den Median des Sterns, die Folgen unter -10 % grau hinterlegt.

Die Sterne sind damit nicht durchsucht und nicht einzeln geprueft: Es
entstehen keine Kandidaten.

Aufruf im Ordner code:  python gutachten_unruhige_blaetter.py > ../ergebnisse/gutachten/unruhige_blaetter.log
Ausgabe: ../ergebnisse/gutachten/unruhige_elf.png und .pdf
"""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import gutachten_gemeinsam as gg
import gutachten_unruhige as gu

BLAU, ORANGE = "#257de0", "#f47230"      # BP, RP
TEXT, LEISE, RASTER = "#191919", "#666666", "#dddddd"


def komma(x, _=None):
    return f"{x:g}".replace(".", ",").replace("-", "\u2212")


def zahl(x, stellen=1):
    return f"{x:.{stellen}f}".replace(".", ",").replace("-", "\u2212")


if __name__ == "__main__":
    print("NACHTRAEGLICH (post hoc), Anlass: Gutachten vom 21.12.2026 (G-048). Zeichnet nur; aendert nichts an der festgeschriebenen Suche.")
    U = pd.read_csv(gg.ZIEL + "/unruhige_sterne.csv")
    elf = U[U.alle_farben.astype(str) == "True"].sort_values("tiefster_besuch_prozent", ascending=False)
    assert len(elf) == 11
    D = gg.lade()

    plt.rcParams.update({"font.size": 8.5, "axes.edgecolor": LEISE, "axes.labelcolor": TEXT, "xtick.color": LEISE,
                         "ytick.color": LEISE, "text.color": TEXT, "axes.linewidth": 0.6, "font.family": "DejaVu Sans"})
    fig, achsen = plt.subplots(4, 3, figsize=(13.2, 13.4), sharex=True)
    fig.subplots_adjust(left=0.055, right=0.985, top=0.875, bottom=0.042, wspace=0.16, hspace=0.52)
    achsen = achsen.ravel()

    for ax, r in zip(achsen, elf.itertuples()):
        sid = int(r.source_id)
        tab = gg.tabelle(D["platz"][sid])
        z = tab["z"]
        ax.grid(True, color=RASTER, lw=0.5)
        ax.set_axisbelow(True)
        ax.axhline(0, color=LEISE, lw=0.7)
        ax.axhline(-10, color=LEISE, lw=0.7, ls=(0, (4, 3)))
        for seite in ("top", "right"):
            ax.spines[seite].set_visible(False)
        tief = (1.0 - tab["g"]) > gu.TIEF
        for i, j in gu.laeufe(tief):
            ax.axvspan(z[i] - 6, z[j] + 6, color="#8c959f", alpha=0.22, lw=0, label="mindestens zwei Besuche in Folge unter −10 %")
        ax.plot(z, 100 * (tab["bp"] - 1), "^", ms=4.3, mfc=BLAU, mec="white", mew=0.4, label="BP", zorder=3)
        ax.plot(z, 100 * (tab["rp"] - 1), "s", ms=3.9, mfc=ORANGE, mec="white", mew=0.4, label="RP", zorder=3)
        ax.plot(z, 100 * (tab["g"] - 1), "o", ms=4.6, mfc=TEXT, mec="white", mew=0.5, label="G", zorder=4)
        ax.yaxis.set_major_formatter(FuncFormatter(komma))
        ax.tick_params(length=3, width=0.6, labelbottom=True)
        per = r.rotationsperiode
        per_text = f"Rotation {zahl(per)} Tage" if np.isfinite(per) and per > 0 else "keine Rotationsperiode"
        ax.text(0, 1.215, f"Gaia DR4 {sid}", transform=ax.transAxes, fontsize=9.3, fontweight="bold", va="bottom", ha="left")
        ax.text(0, 1.03, f"G = {zahl(r.g_mag, 2)} mag, BP−RP = {zahl(r.bp_rp, 2)}, Schwankung {zahl(r.streu_prozent)} %\n"
                f"tiefster Besuch −{zahl(r.tiefster_besuch_prozent)} %, {per_text}", transform=ax.transAxes, fontsize=7.6,
                color=LEISE, va="bottom", ha="left", linespacing=1.3)
        g_min, g_max = np.nanmin(100 * (tab["g"] - 1)), np.nanmax(100 * (tab["g"] - 1))
        print(f"{sid}: {len(z)} Besuche, G {g_min:+.1f} bis {g_max:+.1f} %, Folgen unter -10 %: "
              + "; ".join(f"Tage {z[i]:.0f} bis {z[j]:.0f} ({j - i + 1} Besuche{', bis zum letzten Besuch' if j == len(z) - 1 else ''})" for i, j in gu.laeufe(tief)))

    for ax in achsen[:11]:
        if ax in achsen[::3]:
            ax.set_ylabel("Helligkeit gegen den Median (%)")
    for ax in achsen[8:11]:
        ax.set_xlabel("Tage seit dem 1. Januar 2010")
    leer = achsen[11]
    leer.axis("off")
    griffe, namen = achsen[0].get_legend_handles_labels()
    ordnung = [namen.index(n) for n in ("G", "BP", "RP", "mindestens zwei Besuche in Folge unter −10 %")]
    leer.legend([griffe[i] for i in ordnung], [namen[i] for i in ordnung], loc="upper left", frameon=False, fontsize=9, markerscale=1.3,
                bbox_to_anchor=(0.0, 0.98), handletextpad=0.6, labelspacing=0.7)
    leer.text(0.0, 0.42, "Gestrichelt: −10 %.\nDiese Sterne wurden nicht durchsucht und nicht einzeln\ngeprüft; das Blatt beschreibt sie nur.",
              transform=leer.transAxes, fontsize=8.6, color=LEISE, va="top", ha="left", linespacing=1.4)

    fig.text(0.055, 0.982, "Die elf „zu unruhigen“ Sterne mit Verdunkelungen über 10 % in allen drei Farben", fontsize=13, fontweight="bold",
             va="top", ha="left")
    fig.text(0.055, 0.959, "Von der Suche laut Analyseplan ausgeschlossen (Schwankung über 2 %). Helligkeit je Besuch in G, BP und RP gegen den Median des Sterns. "
             "Nachträglich (post hoc) gezeichnet,\nAnlass: Gutachten vom 21.12.2026, Befund G-048. Zahlen: ergebnisse/gutachten/unruhige.log und Tabelle E.3 des Papers.",
             fontsize=8.4, color=LEISE, va="top", ha="left", linespacing=1.35)
    fig.savefig(gg.ZIEL + "/unruhige_elf.png", dpi=150)
    fig.savefig(gg.ZIEL + "/unruhige_elf.pdf")
    print("geschrieben:", gg.ZIEL + "/unruhige_elf.png und .pdf")
