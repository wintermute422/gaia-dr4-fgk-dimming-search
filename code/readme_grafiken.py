"""Zeichnet die Bilder fuer die englische README.md (Ordner abbildungen/).

Aufruf im Ordner code:  python readme_grafiken.py

Regel des Projekts: Es werden keine einzelnen Sterne der Stichprobe gezeigt.
Die Bilder zeigen nur
  - die Stichprobe als Ganzes (Himmelskarte, Farben-Helligkeits-Diagramm),
  - Tabbys Stern (gehoert nicht zur Stichprobe),
  - Trefferquoten des Einsetz-Tests auf der ganzen Stichprobe (Zahlen des
    Papers, paper/tab/eff_dim.tex),
  - ein Schaubild der Suchregel mit ERFUNDENEN Daten (steht im Bild).
"""
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

from suche import besuche, TIEFE_MIN, SIGMA_MIN

HIER = os.path.dirname(os.path.abspath(__file__))
PROJEKT = os.path.dirname(HIER)
ZIEL = os.path.join(PROJEKT, "abbildungen")
os.makedirs(ZIEL, exist_ok=True)

# Farben: dunkle Flaeche, damit die Bilder auf hellem und dunklem
# GitHub-Hintergrund gleich aussehen.
FLAECHE = "#0d1117"
TEXT = "#efefef"
TEXT2 = "#9c9c9c"
GITTER = "#2a313c"
BLAU = "#338ced"
ORANGE = "#e76624"
BLAU_RAMPE = LinearSegmentedColormap.from_list(
    "blau", ["#111a26", "#0e3d7e", "#1b64be", "#338ced", "#84b9f3", "#cce3fd"])
STERN_RAMPE = LinearSegmentedColormap.from_list(
    "stern", ["#dfeaff", "#fff6e0", "#ffd79a", "#ffab66"])

plt.rcParams.update({
    "font.family": ["Inter", "DejaVu Sans"],
    "font.size": 11,
    "figure.facecolor": FLAECHE, "axes.facecolor": FLAECHE,
    "savefig.facecolor": FLAECHE,
    "text.color": TEXT, "axes.labelcolor": TEXT2,
    "xtick.color": TEXT2, "ytick.color": TEXT2,
    "axes.edgecolor": GITTER, "grid.color": GITTER, "grid.linewidth": 0.6,
    "axes.spines.top": False, "axes.spines.right": False,
})


def titel(fig, haupt, unter, x=0.06, y=0.955):
    fig.text(x, y, haupt, fontsize=15, fontweight="semibold", va="top")
    fig.text(x, y - 0.062, unter, fontsize=10.5, color=TEXT2, va="top")


def speichern(fig, name):
    fig.savefig(os.path.join(ZIEL, name), dpi=200)
    plt.close(fig)
    print("geschrieben:", name)


def jahr(tage):
    """Gaia zaehlt Tage seit dem 1.1.2010."""
    return 2010.0 + np.asarray(tage) / 365.25


# ---------------------------------------------------------------- Stichprobe
stich = pd.read_csv(os.path.join(PROJEKT, "daten", "stichprobe_dr4.csv"))
N = len(stich)


def himmelskarte():
    fig = plt.figure(figsize=(12, 5.2))
    ax = fig.add_axes([0.02, 0.02, 0.96, 0.80], projection="mollweide")
    lam = -np.radians(((stich.ra + 180.0) % 360.0) - 180.0)  # Osten links
    phi = np.radians(stich.dec)
    groesse = np.clip(14.5 - stich.phot_g_mean_mag, 0.5, 9) ** 1.6 * 0.045
    ax.scatter(lam, phi, s=groesse, c=stich.bp_rp, cmap=STERN_RAMPE,
               vmin=0.5, vmax=1.5, alpha=0.9, linewidths=0, rasterized=True)
    ax.set_xticklabels([]); ax.set_yticklabels([])
    ax.grid(True, alpha=0.5)
    for s in ax.spines.values():
        s.set_edgecolor(GITTER)
    fig.text(0.5, 0.955, f"{N:,} Sun-like neighbours, one question", ha="center",
             va="top", fontsize=20, fontweight="semibold")
    fig.text(0.5, 0.875, "Every Sun-like star within 100 parsecs that Gaia DR4 "
             "measured well enough. All-sky map, equatorial coordinates; "
             "larger dots are brighter stars.",
             ha="center", va="top", fontsize=10.5, color=TEXT2)
    speichern(fig, "sky_map.png")


def farben_helligkeit():
    fig = plt.figure(figsize=(7.2, 6.4))
    ax = fig.add_axes([0.12, 0.11, 0.70, 0.70])
    hb = ax.hexbin(stich.bp_rp, stich.M_G, gridsize=60, cmap=BLAU_RAMPE,
                   mincnt=1, linewidths=0.2, edgecolors=FLAECHE)
    ax.invert_yaxis()
    ax.set_xlabel("Colour  BP − RP  (bluer  ←   → redder)")
    ax.set_ylabel("Absolute brightness  M_G  (mag; brighter is up)")
    ax.grid(True, alpha=0.6); ax.set_axisbelow(True)
    # Die Sonne: BP-RP = 0,82, M_G = 4,67 (Casagrande & VandenBerg 2018)
    ax.scatter([0.82], [4.67], s=90, facecolors="none", edgecolors=TEXT,
               linewidths=1.6, zorder=5)
    ax.scatter([0.82], [4.67], s=8, color=TEXT, zorder=5)
    ax.annotate("the Sun would sit here", (0.82, 4.67), xytext=(0.93, 3.1),
                color=TEXT, fontsize=10.5,
                arrowprops=dict(arrowstyle="-", color=TEXT2, lw=0.8,
                                shrinkB=7))
    cax = fig.add_axes([0.85, 0.11, 0.022, 0.70])
    cb = fig.colorbar(hb, cax=cax)
    cb.set_label("Stars per cell"); cb.outline.set_visible(False)
    titel(fig, "The sample: stars like the Sun",
          f"Colour and true brightness of all {N:,} sample stars (Gaia DR4).",
          x=0.12)
    speichern(fig, "sample_colour_magnitude.png")


# -------------------------------------------------------------- Tabbys Stern
def tabbys_stern():
    t = pd.read_csv(os.path.join(PROJEKT, "daten", "tabbys_stern_dr4.csv"))
    fig = plt.figure(figsize=(10, 5.4))
    ax = fig.add_axes([0.08, 0.12, 0.80, 0.66])
    reihen = [("rp", "red (RP)", ORANGE, 1.4, 4),
              ("bp", "blue (BP)", BLAU, 1.4, 4),
              ("g", "all light (G)", TEXT, 2.0, 5)]
    for kanal, name, farbe, breite, punkt in reihen:
        ok = t[f"{kanal}_flux"].notna()
        z, f = besuche(t.loc[ok, f"{kanal}_obs_time"].values,
                       t.loc[ok, f"{kanal}_flux"].values)
        rel = (f / np.median(f) - 1.0) * 100.0
        ax.plot(jahr(z), rel, color=farbe, lw=breite, marker="o", ms=punkt,
                markeredgecolor=FLAECHE, markeredgewidth=0.8,
                zorder=3 if kanal == "g" else 2)
        ax.text(jahr(z[-1]) + 0.07, rel[-1], name, color=TEXT, fontsize=10,
                va="center")
        ax.plot([jahr(z[-1]) + 0.02, jahr(z[-1]) + 0.055], [rel[-1]] * 2,
                color=farbe, lw=2.5, solid_capstyle="round")
        if kanal == "g":
            i = int(np.argmin(rel))
            monat = ["January", "February", "March", "April", "May", "June",
                     "July", "August", "September", "October", "November",
                     "December"][int((jahr(z[i]) % 1) * 12)]
            ax.annotate(f"deepest visit: −{-rel[i]:.2f} %\n"
                        f"({monat} {int(jahr(z[i]))})",
                        (jahr(z[i]), rel[i]), xytext=(2018.75, -1.75),
                        color=TEXT, fontsize=10, va="center",
                        arrowprops=dict(arrowstyle="-", color=TEXT2, lw=0.8,
                                        shrinkB=5))
    ax.axhline(0, color=TEXT2, lw=0.8)
    ax.axhline(-TIEFE_MIN * 100, color=TEXT2, lw=1.0, ls=(0, (4, 3)))
    ax.text(2014.85, -TIEFE_MIN * 100 - 0.07, "our search threshold: −2 %",
            color=TEXT2, fontsize=10, va="top")
    ax.set_ylabel("Brightness relative to normal (%)")
    ax.set_ylim(-2.6, 1.4); ax.set_xlim(2014.7, 2020.25)
    ax.grid(True, axis="y", alpha=0.6); ax.set_axisbelow(True)
    titel(fig, "Tabby's Star as Gaia saw it",
          "KIC 8462852 in Gaia DR4, one point per visit. Not part of our "
          "sample; shown as the famous example.\nIts dips last days, Gaia "
          "returns about once a month, so Gaia only grazed them.", x=0.08)
    speichern(fig, "tabbys_star_dr4.png")


# ------------------------------------------------------------- Trefferquoten
def trefferquoten():
    # Einsetz-Test auf der ganzen Stichprobe (trefferquote.py, graue
    # Verdunkelungen). Gelesen wird Tabelle paper/tab/eff_dim.tex, die
    # paper/zahlen.py schreibt, damit Bild und Paper dieselben Zahlen zeigen.
    # Spalten dort: Tiefe, dann Dauer 1, 3, 10, 30, 100, 300, 1000 Tage.
    dauer = ["10 days", "30 days", "100 days", "300 days", "1000 days"]
    tiefen = [3, 5, 10, 20, 40]
    zeilen = {}
    with open(os.path.join(PROJEKT, "paper", "tab", "eff_dim.tex")) as f:
        for zeile in f:
            if "Dust-like" in zeile:
                break
            teile = zeile.strip().rstrip("\\").split("&")
            if len(teile) == 8:
                zeilen[int(teile[0])] = [float(x) for x in teile[3:]]
    tiefe = [f"{t} %" for t in tiefen]
    quote = np.array([zeilen[t] for t in tiefen])
    fig = plt.figure(figsize=(8.2, 5.6))
    ax = fig.add_axes([0.16, 0.12, 0.78, 0.62])
    ax.imshow(quote, cmap=BLAU_RAMPE, vmin=0, vmax=100, aspect="auto",
              origin="lower")
    for i in range(5):
        for j in range(5):
            ax.text(j, i, f"{quote[i, j]:.0f} %", ha="center", va="center",
                    fontsize=12, fontweight="medium",
                    color="#0d1117" if quote[i, j] > 60 else TEXT)
    ax.set_xticks(range(5), dauer); ax.set_yticks(range(5), tiefe)
    ax.set_xticks(np.arange(-.5, 5), minor=True)
    ax.set_yticks(np.arange(-.5, 5), minor=True)
    ax.grid(which="minor", color=FLAECHE, linewidth=3)
    ax.tick_params(which="both", length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_xlabel("How long the dimming lasts")
    ax.set_ylabel("How deep it is")
    titel(fig, "What the search can and cannot see",
          "Share of artificial dimmings recovered after injecting them into "
          "the real light curves.\nShort events slip through the gaps between "
          "visits, very long ones hide in the star's own scatter.", x=0.06)
    speichern(fig, "recovery_rates.png")


# ------------------------------------------------------- Schaubild der Regel
def schaubild_regel():
    rng = np.random.default_rng(2026)
    n = 40
    t = np.sort(2014.6 + (np.arange(n) + rng.uniform(0.1, 0.9, n)) * 5.5 / n)
    streu = 0.18
    rel = rng.normal(0, streu, n)
    mitte, halb, tief = 2017.75, 0.33, 3.2
    drin = np.abs(t - mitte) < halb
    rel[drin] -= tief * (1 - ((t[drin] - mitte) / halb) ** 2) ** 0.5
    rel[8] = -2.9                                   # einzelne Fehlmessung
    schwelle = -max(TIEFE_MIN * 100, SIGMA_MIN * streu)
    unter = rel < schwelle

    fig = plt.figure(figsize=(10, 5.0))
    ax = fig.add_axes([0.08, 0.13, 0.86, 0.63])
    ax.axhspan(-streu, streu, color=TEXT2, alpha=0.16, lw=0)
    ax.axhline(schwelle, color=TEXT2, lw=1.0, ls=(0, (4, 3)))
    ax.plot(t, rel, color=GITTER, lw=1.0, zorder=1)
    ax.scatter(t[~unter], rel[~unter], s=34, color=BLAU, edgecolors=FLAECHE,
               linewidths=0.8, zorder=3)
    ax.scatter(t[unter], rel[unter], s=60, color=ORANGE, edgecolors=FLAECHE,
               linewidths=0.8, zorder=4)
    ax.text(2020.12, schwelle - 0.1, "threshold: 2 % below normal,\nor 5× "
            "the usual scatter if that is more", color=TEXT2, fontsize=10,
            va="top", ha="right")
    ax.text(2020.12, 0.32, "usual scatter", color=TEXT2, fontsize=10,
            ha="right", va="bottom")
    ax.annotate("one low visit alone:\nignored (could be a glitch)",
                (t[8], rel[8]), xytext=(2015.35, -3.75), color=TEXT,
                fontsize=10, va="center",
                arrowprops=dict(arrowstyle="-", color=TEXT2, lw=0.8,
                                shrinkB=6))
    k = np.where(unter & drin)[0]
    ax.annotate(f"{len(k)} low visits in a row:\ncounted as a dimming event",
                (t[k].mean(), rel[k].min()), xytext=(2018.3, -4.0),
                color=TEXT, fontsize=10, va="center",
                arrowprops=dict(arrowstyle="-", color=TEXT2, lw=0.8,
                                shrinkB=8))
    ax.set_ylim(-4.6, 1.2); ax.set_xlim(2014.45, 2020.2)
    ax.set_ylabel("Brightness relative to normal (%)")
    ax.grid(True, axis="y", alpha=0.6); ax.set_axisbelow(True)
    titel(fig, "The rule, in one picture",
          "Illustration with invented data, not a real star. Each dot is one "
          "Gaia visit, roughly one a month for 5.5 years.", x=0.08)
    speichern(fig, "search_rule.png")


if __name__ == "__main__":
    himmelskarte()
    farben_helligkeit()
    tabbys_stern()
    trefferquoten()
    schaubild_regel()
