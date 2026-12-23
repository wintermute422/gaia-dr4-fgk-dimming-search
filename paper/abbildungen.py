"""Zeichnet die Abbildungen des Papers (Englisch beschriftet, A&A-Spaltenbreiten).

Aufruf im Ordner paper/:  python abbildungen.py ../ergebnisse ../daten
Liest nur Ergebnisdateien und die kleinen Zwischendateien aus
code/paper_daten.py; an Zahlen wird hier nichts festgelegt.

  abb/fig_sample.pdf       Stichprobe: Farben-Helligkeits-Diagramm, Schwankung gegen Helligkeit
  abb/fig_efficiency.pdf   Trefferquote der ganzen Suche (Einsetz-Test), grau und staubartig
  abb/fig_candidates.pdf   Messreihen der 13 Kandidaten in drei Farben
  abb/fig_ensemble.pdf     Sammeltest: Ueberschuss nach Sterngruppen, Farbverhaeltnis der Laeufe
  abb/fig_time.pdf         Zeitverlauf: tiefe Einzelbesuche und bestaetigte schwache Laeufe (gemessen am Median
                           und nach Abzug einer Geraden je Stern; Anhang, nachtraeglich)
  abb/fig_thirteen.pdf     Kandidat 13 und sein Begleiter: Gaia G und NEOWISE (Anhang, nachtraeglich)

Farben: Die drei Gaia-Kanaele sind ueberall gleich (G schwarz, BP blau, RP rot,
dazu verschiedene Zeichen). Verdunkelungen schwarz, Aufhellungen orange.
Flaechen mit Zahlenwert in einer einzigen Farbe von hell nach dunkel.
"""
import sys
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, LogNorm
import fleckenfarbe as ff

ERG = sys.argv[1] if len(sys.argv) > 1 else "../ergebnisse"
DAT = sys.argv[2] if len(sys.argv) > 2 else "../daten"
BEDECKER = 6162611426413334400

SPALTE, SEITE = 88 / 25.4, 180 / 25.4            # A&A: eine Spalte 88 mm, zwei Spalten 180 mm
TINTE, GRAU, HELLGRAU = "#191919", "#666666", "#c8c8c8"
BLAU, ROT, ORANGE = "#257de0", "#ec4647", "#f47230"
FOLGE = LinearSegmentedColormap.from_list("folge", ["#eaf3fe", "#cce3fd", "#84b9f3", "#338ced", "#1b64be", "#0e3d7e"])
FOLGE.set_bad("white"); FOLGE.set_under("white")
# Enteisungen (D) und Nachfokussierungen (F): Gaia-DR4-Dokumentation, Tabelle 1.13 (OBMT in Tage umgerechnet:
# Tag = 1826.25 + (OBMT - 1717.6256) / 4); die ersten fuenf auch bei Riello u. a. 2021.
EINGRIFFE = {"D": (1726.2, 1979.5, 2425.0), "F": (1757.8, 2040.5, 2748.4, 3258.8)}

plt.rcParams.update({
    "font.family": "STIXGeneral", "mathtext.fontset": "stix", "font.size": 8, "axes.labelsize": 8,
    "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.fontsize": 7, "axes.linewidth": 0.6,
    "xtick.direction": "in", "ytick.direction": "in", "xtick.top": True, "ytick.right": True,
    "xtick.major.width": 0.5, "ytick.major.width": 0.5, "xtick.minor.width": 0.4, "ytick.minor.width": 0.4,
    "xtick.major.size": 3, "ytick.major.size": 3, "xtick.minor.size": 1.6, "ytick.minor.size": 1.6,
    "lines.linewidth": 1.0, "axes.edgecolor": TINTE, "axes.labelcolor": TINTE, "text.color": TINTE,
    "xtick.color": TINTE, "ytick.color": TINTE, "legend.frameon": False, "pdf.fonttype": 42,
    "savefig.dpi": 300, "figure.dpi": 150})


def jahr(tag):
    return 2015.0 + (np.asarray(tag, float) - 1826.25) / 365.25


def speichere(fig, name):
    fig.savefig(f"abb/{name}.pdf")
    fig.savefig(f"abb/{name}.png", dpi=200)
    plt.close(fig)
    print("geschrieben:", name)


def kandidaten():
    k = pd.read_csv(f"{ERG}/kandidaten_verdunkelungen.csv")
    return k[k.bleibt_nach_1_bis_4 & (k.source_id != BEDECKER)].sort_values("ausschlag").reset_index(drop=True)


# ------------------------------------------------------------------ Stichprobe
def fig_sample():
    sp = pd.read_csv(f"{DAT}/stichprobe_dr4.csv")
    bz = pd.read_csv(f"{ERG}/besuchszahlen.csv").merge(sp[["source_id", "phot_g_mean_mag"]], on="source_id")
    kand = kandidaten().merge(sp[["source_id", "phot_g_mean_mag", "bp_rp", "M_G"]], on="source_id")
    kand = kand.merge(bz[["source_id", "streu"]], on="source_id")
    fig, (a, b) = plt.subplots(2, 1, figsize=(SPALTE, 4.0), gridspec_kw={"hspace": 0.33})

    h = a.hist2d(sp.bp_rp, sp.M_G, bins=[np.linspace(0.5, 1.5, 81), np.linspace(2.4, 8.0, 113)],
                 cmap=FOLGE, norm=LogNorm(vmin=1, vmax=120), rasterized=True)
    x = np.array([0.5, 1.5])
    for versatz in (-1.5, 1.5):
        a.plot(x, 2.2 * x + 3.0 + versatz, color=GRAU, lw=0.6, ls=(0, (4, 2)))
    a.plot(kand.bp_rp, kand.M_G, "o", ms=4.2, mfc=ORANGE, mec="white", mew=0.7, zorder=5)
    a.set_xlim(0.45, 1.55); a.set_ylim(8.2, 2.2)
    a.set_xlabel(r"$G_{\rm BP}-G_{\rm RP}$ (mag)"); a.set_ylabel(r"$M_G$ (mag)")
    a.text(0.53, 7.75, "selection limits", color=GRAU, fontsize=7, rotation=0)
    a.plot([1.12], [2.85], "o", ms=4.2, mfc=ORANGE, mec="white", mew=0.7, zorder=5)
    a.text(1.15, 2.85, "13 dimming candidates", fontsize=7, va="center")
    a.text(0.03, 0.05, "a", transform=a.transAxes, fontsize=9, fontweight="bold")
    a.minorticks_on()

    t = bz[bz.besuche >= 30]
    b.hist2d(t.phot_g_mean_mag, 100 * t.streu, bins=[np.linspace(4.0, 13.0, 91), np.logspace(-1.6, 1.0, 105)],
             cmap=FOLGE, norm=LogNorm(vmin=1, vmax=150), rasterized=True)
    kanten = np.arange(5.0, 12.51, 0.5)
    mitte = 0.5 * (kanten[:-1] + kanten[1:])
    med = [100 * t.streu[(t.phot_g_mean_mag >= lo) & (t.phot_g_mean_mag < hi)].median() for lo, hi in zip(kanten[:-1], kanten[1:])]
    b.plot(mitte, med, color=TINTE, lw=1.1)
    b.text(11.2, 0.115, "median", fontsize=7, rotation=18)
    for wert, text in ((2.0, "scatter limit (2%)"), (0.4, r"$5\sigma = 2\%$")):
        b.axhline(wert, color=GRAU, lw=0.6, ls=(0, (4, 2)))
        b.text(4.15, wert * 1.12, text, color=GRAU, fontsize=7)
    b.plot(kand.phot_g_mean_mag, 100 * kand.streu, "o", ms=4.2, mfc=ORANGE, mec="white", mew=0.7, zorder=5)
    b.set_yscale("log"); b.set_xlim(4.0, 13.0); b.set_ylim(0.03, 8)
    b.set_yticks([0.1, 1]); b.set_yticklabels(["0.1", "1"])
    b.set_xlabel(r"$G$ (mag)"); b.set_ylabel("Visit-to-visit scatter (%)")
    b.text(0.03, 0.05, "b", transform=b.transAxes, fontsize=9, fontweight="bold")
    fig.subplots_adjust(left=0.15, right=0.975, top=0.985, bottom=0.085)
    speichere(fig, "fig_sample")


# ---------------------------------------------------------------- Trefferquote
def fig_efficiency():
    sf = pd.read_csv(f"{ERG}/sterne_filter.csv")
    neff = sf.brauchbar.astype(bool) & ~sf.s1.astype(bool) & ~sf.s2.astype(bool) & ~sf.s4.astype(bool)
    z = np.load(f"{ERG}/trefferquote_dunkel.npz")
    tab = pd.read_csv(f"{ERG}/trefferquote_dunkel.csv")
    sel = np.isin(z["source_id"], sf.source_id[neff].values)
    erg = z["ergebnis"][:, sel]
    # zwei zusaetzliche Dauern (500 und 700 Tage), nach dem Gutachten gerechnet (code/gutachten_dauer_zwischen.py)
    zz = np.load(f"{ERG}/gutachten/trefferquote_dauer_zwischen.npz")
    tabz = pd.read_csv(f"{ERG}/gutachten/trefferquote_dauer_zwischen.csv")
    assert np.array_equal(zz["source_id"], z["source_id"])
    ergz = zz["ergebnis"][:, sel]
    tiefen = [0.02, 0.03, 0.04, 0.05, 0.07, 0.10, 0.15, 0.20, 0.30, 0.40]
    dauern = [1, 3, 10, 30, 100, 300, 500, 700, 1000]
    fig, achsen = plt.subplots(1, 2, figsize=(SEITE, 2.75), sharey=True, gridspec_kw={"wspace": 0.06})
    for ax, farbe, titel in zip(achsen, ("grau", "staub"), ("Grey events", "Dust-like events")):
        feld = np.full((len(tiefen), len(dauern)), np.nan)
        for tabelle, ergebnis in ((tab, erg), (tabz, ergz)):
            for i, r in tabelle.iterrows():
                if r.farbe == farbe:
                    feld[tiefen.index(round(float(r.staerke), 4)), dauern.index(int(r.dauer))] = 100 * ((ergebnis[i] == 2) | (ergebnis[i] == 3)).mean()
        assert np.isfinite(feld).all()
        ax.pcolormesh(np.arange(len(dauern) + 1), np.arange(len(tiefen) + 1), feld, cmap=FOLGE, vmin=0, vmax=100,
                      edgecolors="white", linewidth=1.2)
        for i in range(len(tiefen)):
            for j in range(len(dauern)):
                w = feld[i, j]
                ax.text(j + 0.5, i + 0.5, f"{w:.0f}" if w >= 9.95 else f"{w:.1f}", ha="center", va="center", fontsize=7,
                        color="white" if w > 55 else TINTE)
        ax.set_xticks(np.arange(len(dauern)) + 0.5); ax.set_xticklabels([str(d) for d in dauern])
        ax.set_yticks(np.arange(len(tiefen)) + 0.5); ax.set_yticklabels([f"{100 * t:.0f}" for t in tiefen])
        ax.tick_params(length=0, top=False, right=False)
        ax.set_xlabel("Duration (FWHM, days)")
        ax.set_title(titel, fontsize=8, pad=3)
        for s in ax.spines.values():
            s.set_visible(False)
    achsen[0].set_ylabel("Injected peak depth (%)")
    fig.subplots_adjust(left=0.065, right=0.995, top=0.92, bottom=0.145)
    speichere(fig, "fig_efficiency")


# ------------------------------------------------------------------ Kandidaten
def fig_candidates():
    kand = kandidaten()
    bes = pd.read_pickle(f"{DAT}/messreihen/kandidaten_besuche.pkl")
    fig, achsen = plt.subplots(3, 5, figsize=(SEITE, 3.7), sharex=True, sharey=True,
                               gridspec_kw={"wspace": 0.05, "hspace": 0.07})
    achsen = achsen.ravel()
    stil = {"bp": dict(marker="v", color=BLAU, ms=2.3), "rp": dict(marker="s", color=ROT, ms=2.0),
            "g": dict(marker="o", color=TINTE, ms=2.4)}
    for nr, (ax, r) in enumerate(zip(achsen, kand.itertuples()), start=1):
        t = bes[int(r.source_id)]
        x = jahr(t["z"])
        ax.axvspan(jahr(r.beginn) - 0.02, jahr(r.ende) + 0.02, color="#ececec", lw=0, zorder=0)
        for art, tage in EINGRIFFE.items():
            for tag in tage:
                ax.axvline(jahr(tag), color=HELLGRAU, lw=0.5, ls="-" if art == "D" else (0, (1.5, 1.5)), zorder=1)
        ax.axhline(0, color=GRAU, lw=0.4, zorder=1)
        # Schwelle der Suchregel in G: max(2 %, 5 sigma_G); sigma_G wie in der Suche (1,4826 x MAD der Besuche)
        g_ = np.asarray(t["g"], float); g_ = g_[np.isfinite(g_)]
        streu = 1.4826 * np.median(np.abs(g_ - np.median(g_)))
        assert abs(streu - float(t["streu"]["g"])) < 1e-9, (nr, streu, t["streu"]["g"])
        ax.axhline(-100 * max(0.02, 5 * streu), color=TINTE, lw=0.5, ls=(0, (4, 2)), zorder=1)
        ax.plot(x, 100 * (t["g"] - 1), color=TINTE, lw=0.4, alpha=0.6, zorder=2)
        for kanal in ("bp", "rp", "g"):
            ax.plot(x, 100 * (t[kanal] - 1), ls="none", mew=0, zorder=3 if kanal != "g" else 4, **stil[kanal])
        ax.text(0.96, 0.07, f"{nr}", transform=ax.transAxes, fontsize=9, fontweight="bold", ha="right")
        ax.set_xlim(2014.45, 2020.2); ax.set_ylim(-9.5, 3.5)
        ax.set_xticks([2015, 2016, 2017, 2018, 2019, 2020]); ax.set_xticklabels(["2015", "", "2017", "", "2019", ""])
        ax.set_yticks([-8, -6, -4, -2, 0, 2])
        ax.minorticks_on()
    for ax in achsen[13:]:
        ax.axis("off")
    # Die Achsenbeschriftung der untersten belegten Felder
    for ax in achsen[8:13]:
        ax.tick_params(labelbottom=True)
    fig.text(0.008, 0.5, "Flux relative to the median (%)", rotation=90, va="center", fontsize=8)
    fig.text(0.34, 0.012, "Year", ha="center", fontsize=8)
    leg = achsen[13]
    y0 = 0.83
    for i, (kanal, text) in enumerate((("g", "$G$"), ("bp", r"$G_{\rm BP}$"), ("rp", r"$G_{\rm RP}$"))):
        leg.plot([0.02], [y0 - 0.13 * i], transform=leg.transAxes, ls="none", mew=0, clip_on=False, **{**stil[kanal], "ms": 4})
        leg.text(0.10, y0 - 0.13 * i, text, transform=leg.transAxes, va="center", fontsize=8)
    leg.add_patch(plt.Rectangle((-0.02, y0 - 0.43), 0.08, 0.08, transform=leg.transAxes, color="#ececec", lw=0, clip_on=False))
    leg.text(0.10, y0 - 0.39, "event found by the search", transform=leg.transAxes, va="center", fontsize=8)
    leg.plot([0.02, 0.02], [y0 - 0.56, y0 - 0.48], transform=leg.transAxes, color=GRAU, lw=0.7, clip_on=False)
    leg.text(0.10, y0 - 0.52, "decontamination", transform=leg.transAxes, va="center", fontsize=8)
    leg.plot([0.02, 0.02], [y0 - 0.69, y0 - 0.61], transform=leg.transAxes, color=GRAU, lw=0.7, ls=(0, (1.5, 1.5)), clip_on=False)
    leg.text(0.10, y0 - 0.65, "refocusing", transform=leg.transAxes, va="center", fontsize=8)
    leg.plot([-0.02, 0.06], [y0 - 0.78, y0 - 0.78], transform=leg.transAxes, color=TINTE, lw=0.5, ls=(0, (4, 2)), clip_on=False)
    leg.text(0.10, y0 - 0.78, "threshold of the rule in $G$", transform=leg.transAxes, va="center", fontsize=8)
    fig.subplots_adjust(left=0.055, right=0.995, top=0.994, bottom=0.087)
    speichere(fig, "fig_candidates")


# ------------------------------------------------------------------ Sammeltest
def fig_ensemble():
    g = pd.read_csv("tab/ensemble_groups.csv").set_index("kurz")
    lf = pd.read_csv(f"{ERG}/lauf_farbverhaeltnisse.csv")
    fig, (a, b) = plt.subplots(2, 1, figsize=(SPALTE, 3.7), gridspec_kw={"hspace": 0.36, "height_ratios": [1.6, 1.0]})
    viertel = ("Lowest quarter", "Second quarter", "Third quarter", "Highest quarter")
    zeilen = [("all", "All usable stars"), None,
              ("rotcyc", "Rotation table, with cycle"), ("rotnocyc", "Rotation table, no cycle"),
              ("solar", "Class SOLARLIKE only"), ("none", "Neither"), None,
              *[(f"actq{b_}", text) for b_, text in zip("abcd", viertel)], None,
              *[(f"actnoneq{b_}", text) for b_, text in zip("abcd", viertel)]]
    y, marken, namen = 0.0, [], []
    kopf = {2: "By photometric variability entry (Gaia DR4)", 7: "By Ca II activity index (spectroscopic)",
            12: "By Ca II activity, stars without such an entry"}
    for i, z in enumerate(zeilen):
        if i in kopf:
            a.text(0.15, y - 0.02, kopf[i], fontsize=7, color=GRAU, va="center", ha="left", style="italic")
            y += 1.0
        if z is None:
            y += 0.35
            continue
        r = g.loc[z[0]]
        a.errorbar(r.je_100, y, xerr=r.fehler, fmt="o", ms=3.6, color=TINTE, mec="white", mew=0.5, elinewidth=0.8, capsize=0)
        marken.append(y); namen.append(z[1])
        y += 1.0
    a.axvline(0, color=GRAU, lw=0.5)
    a.set_yticks(marken); a.set_yticklabels(namen)
    a.set_ylim(y - 0.4, -0.7)
    a.set_xlim(-0.3, 6.0)
    a.tick_params(axis="y", length=0, right=False)
    a.set_xlabel("Excess runs per 100 stars")
    a.minorticks_on(); a.tick_params(axis="y", which="minor", left=False, right=False)
    a.text(0.955, 0.035, "a", transform=a.transAxes, fontsize=9, fontweight="bold")

    v = (lf.bp / lf.rp).values
    kanten = np.arange(0.0, 3.01, 0.125)
    b.hist(np.clip(v, kanten[0], kanten[-1] - 1e-6), bins=kanten, color="#9aa0a6", edgecolor="white", linewidth=0.5)
    oben = b.get_ylim()[1] * 1.40
    b.axvspan(ff.verhaeltnis(5400.0, 4000.0), ff.verhaeltnis(5400.0, 5399.0), color=ORANGE, alpha=0.22, lw=0, zorder=0)
    for wert, text, ha in ((1.0, "grey", "right"), (1.66, "interstellar-like dust", "left")):
        b.axvline(wert, color=TINTE, lw=0.7, ls=(0, (4, 2)))
        b.text(wert + (-0.04 if ha == "right" else 0.04), oben * 0.95, text, ha=ha, va="top", fontsize=7)
    b.text(1.27, oben * 0.52, "cool spots", ha="center", va="bottom", fontsize=7, rotation=90)
    b.axvline(np.median(v), color=TINTE, lw=1.0)
    b.text(1.565, oben * 0.50, "median", ha="center", va="bottom", fontsize=7, rotation=90)
    b.set_ylim(0, oben); b.set_xlim(0, 3.0)
    b.set_xlabel(r"Depth ratio $G_{\rm BP}/G_{\rm RP}$ of a run"); b.set_ylabel("Number of runs")
    b.minorticks_on()
    b.text(0.955, 0.70, "b", transform=b.transAxes, fontsize=9, fontweight="bold")
    fig.subplots_adjust(left=0.40, right=0.975, top=0.99, bottom=0.085)
    # die untere Flaeche nutzt die ganze Breite
    p = b.get_position()
    b.set_position([0.15, p.y0, 0.975 - 0.15, p.height])
    speichere(fig, "fig_ensemble")


# ------------------------------------------------------------------ Zeitverlauf
def fig_time():
    zv = pd.read_csv(f"{ERG}/zeitverlauf_besuche.csv")
    sn = np.load(f"{ERG}/sammel_nachtrag.npz")
    a4, bes4, kanten4 = sn["laeufe"].astype(float), sn["besuche"], sn["kanten"]
    fig, (a, b) = plt.subplots(2, 1, figsize=(SPALTE, 3.8), sharex=True, gridspec_kw={"hspace": 0.07})

    breite = 4                                    # 4 x 10 Tage
    n = len(zv) // breite
    gr = zv.iloc[:n * breite].groupby(np.arange(n * breite) // breite).sum()
    x = jahr(zv.tag_von.values[:n * breite].reshape(n, breite).mean(axis=1) + 5)
    genug = gr.alle_besuche.values > 3000
    for spalte, farbe, zeichen, text, voll in (("alle_dunkel2", TINTE, "o", "more than 2% fainter", True),
                                              ("alle_hell2", ORANGE, "s", "more than 2% brighter", False)):
        rate = 1e4 * gr[spalte].values / gr.alle_besuche.values
        fehler = 1e4 * np.sqrt(gr[spalte].values) / gr.alle_besuche.values
        a.errorbar(x[genug], rate[genug], yerr=fehler[genug], fmt=zeichen, ms=2.8, color=farbe, mfc=farbe if voll else "white",
                   mew=0.7, elinewidth=0.5, lw=0.5, ls="-", label=text)
    a.set_ylabel(r"Deviating visits per $10^4$")
    a.set_ylim(0, 125)
    a.text(2016.75, 54, "more than 2% fainter", fontsize=7)
    a.text(2016.75, 8, "more than 2% brighter", fontsize=7, color=TINTE)
    a.text(0.965, 0.87, "a", transform=a.transAxes, fontsize=9, fontweight="bold")

    b4 = a4.sum(axis=0)
    echt, zufall = b4[0, 0, 1], b4[1, 0, 3]                 # bestaetigte dunkle Laeufe, Zufall ohne 'starke' Paare
    mitte = jahr(0.5 * (kanten4[:-1] + kanten4[1:]))
    voll = bes4 > 30000
    lt = np.load(f"{ERG}/lauf_trend.npz")                   # dieselbe Zaehlung nach Abzug einer Geraden je Stern
    assert (lt["kanten"] == kanten4).all() and (lt["besuche"] == bes4).all()
    gerade = lt["laeufe"].astype(float).sum(axis=0)[1, 0, 0, 1]
    assert (lt["laeufe"].astype(float).sum(axis=0)[0, 0, 0, 1] == echt).all()
    b.step(jahr(kanten4[:-1][voll].tolist() + [kanten4[1:][voll][-1]]),
           (1e4 * zufall[voll] / bes4[voll]).tolist() + [1e4 * zufall[voll][-1] / bes4[voll][-1]], where="post", color=GRAU, lw=0.9,
           label="chance (shuffled visits)")
    b.errorbar(mitte[voll], 1e4 * echt[voll] / bes4[voll], yerr=1e4 * np.sqrt(echt[voll]) / bes4[voll], fmt="o", ms=3.0,
               color=TINTE, mew=0, elinewidth=0.6, label="median baseline (pre-specified)")
    b.errorbar(mitte[voll] + 0.035, 1e4 * gerade[voll] / bes4[voll], yerr=1e4 * np.sqrt(gerade[voll]) / bes4[voll], fmt="o", ms=3.0,
               mfc="white", mec=BLAU, mew=0.8, ecolor=BLAU, elinewidth=0.6, label="linear baseline per star")
    griffe, namen = b.get_legend_handles_labels()
    folge = [namen.index(x) for x in ("median baseline (pre-specified)", "linear baseline per star", "chance (shuffled visits)")]
    b.legend([griffe[i] for i in folge], [namen[i] for i in folge], loc="upper center", bbox_to_anchor=(0.56, 1.0), frameon=True,
             facecolor="white", edgecolor="none", framealpha=1.0, borderpad=0.2,
             fontsize=6.5, handletextpad=0.4, labelspacing=0.25, borderaxespad=0.3)
    b.set_ylabel(r"Runs per $10^4$ visits"); b.set_xlabel("Year")
    b.set_ylim(0, 12)
    b.text(0.965, 0.87, "b", transform=b.transAxes, fontsize=9, fontweight="bold")
    for ax in (a, b):
        for art, tage in EINGRIFFE.items():
            for tag in tage:
                ax.axvline(jahr(tag), color=GRAU, lw=0.6, ls="-" if art == "D" else (0, (1.5, 1.5)), zorder=0)
        ax.set_xlim(2014.45, 2020.2)
        ax.minorticks_on()
    for art, tage in EINGRIFFE.items():
        for tag in tage:
            a.text(jahr(tag) + (-0.025 if art == "D" else 0.025), 117, art, fontsize=6.5, color=GRAU,
                   ha="right" if art == "D" else "left", va="center")
    fig.subplots_adjust(left=0.135, right=0.975, top=0.985, bottom=0.095)
    speichere(fig, "fig_time")


# ------------------------------------------------- Kandidat 13 und sein Begleiter
def fig_thirteen():
    """Gaia G je Besuch und NEOWISE W2 (dazu W1 des Kandidaten) fuer Kandidat 13 und seinen Begleiter."""
    g = pd.read_csv(f"{ERG}/begleiter_kandidat13.csv")
    n = pd.read_csv(f"{ERG}/neowise_begleiter13.csv")
    ref = (n.zeit >= 2100) & (n.zeit < 5200)                    # Bezugszeitraum wie in kandidat13_farben.py

    def fluss(spalte):                                          # Tausendstel Groessenklassen -> Prozent, gegen den Bezugszeitraum
        return 100.0 * (10 ** (-0.4 * (n[spalte] - np.median(n[spalte][ref])) / 1000.0) - 1.0)

    def fehler(spalte):
        return 100.0 * (10 ** (0.4 * n[spalte] / 1000.0) - 1.0)

    fig, (a, b) = plt.subplots(2, 1, figsize=(SEITE, 3.1), sharex=True, gridspec_kw={"hspace": 0.07})
    for ax in (a, b):
        for art, tage in EINGRIFFE.items():
            for tag in tage:
                ax.axvline(jahr(tag), color=HELLGRAU, lw=0.5, ls="-" if art == "D" else (0, (1.5, 1.5)), zorder=1)
        ax.axhline(0, color=GRAU, lw=0.4, zorder=1)
    a.plot(g.jahr, g.b_g, ls="none", marker="s", ms=3.0, mfc="white", mec=BLAU, mew=0.8, zorder=3)
    a.plot(g.jahr, g.g, color=TINTE, lw=0.5, alpha=0.6, zorder=4)
    a.plot(g.jahr, g.g, ls="none", marker="o", ms=3.0, color=TINTE, mew=0, zorder=5)
    a.set_ylim(-8.5, 5.0); a.set_yticks([-8, -6, -4, -2, 0, 2, 4])
    a.set_ylabel(r"$G$ flux, deviation (%)")
    a.plot([2020.75], [-4.3], ls="none", marker="o", ms=3.0, color=TINTE, mew=0)
    a.text(2020.95, -4.3, "candidate 13 (HIP 44814)", fontsize=7, va="center")
    a.plot([2020.75], [-6.2], ls="none", marker="s", ms=3.0, mfc="white", mec=BLAU, mew=0.8)
    a.text(2020.95, -6.2, "companion (HIP 44817), same transits", fontsize=7, va="center")
    a.text(0.012, 0.09, "a", transform=a.transAxes, fontsize=9, fontweight="bold")

    b.errorbar(n.jahr + 0.03, fluss("b_w2"), yerr=fehler("b_w2_fehler"), ls="none", marker="s", ms=3.0, mfc="white", mec=BLAU,
               mew=0.8, ecolor=BLAU, elinewidth=0.5, zorder=3)
    b.errorbar(n.jahr - 0.03, fluss("k_w1"), yerr=fehler("k_w1_fehler"), ls="none", marker="D", ms=2.6, mfc="white", mec=GRAU,
               mew=0.7, ecolor=GRAU, elinewidth=0.5, zorder=4)
    b.errorbar(n.jahr, fluss("k_w2"), yerr=fehler("k_w2_fehler"), ls="none", marker="o", ms=3.0, color=TINTE, mew=0,
               elinewidth=0.6, zorder=5)
    b.set_ylim(-4.6, 3.2); b.set_yticks([-4, -2, 0, 2])
    b.set_ylabel("Infrared flux, deviation (%)"); b.set_xlabel("Year")
    b.plot([2015.95], [-2.6], ls="none", marker="o", ms=3.0, color=TINTE, mew=0)
    b.text(2016.15, -2.6, "candidate 13, $W2$", fontsize=7, va="center")
    b.plot([2015.95], [-3.7], ls="none", marker="D", ms=2.6, mfc="white", mec=GRAU, mew=0.7)
    b.text(2016.15, -3.7, "candidate 13, $W1$", fontsize=7, va="center")
    b.plot([2018.35], [-2.6], ls="none", marker="s", ms=3.0, mfc="white", mec=BLAU, mew=0.8)
    b.text(2018.55, -2.6, "companion, $W2$", fontsize=7, va="center")
    b.text(0.012, 0.09, "b", transform=b.transAxes, fontsize=9, fontweight="bold")
    b.set_xlim(2013.8, 2024.75); b.set_xticks(range(2014, 2025))
    for ax in (a, b):
        ax.minorticks_on()
    fig.subplots_adjust(left=0.062, right=0.993, top=0.985, bottom=0.115)
    speichere(fig, "fig_thirteen")


# ------------------------------------------- vier der elf "zu unruhigen" Sterne: Gaia und NEOWISE
# Baustein aus paper/umbau/unruhige/abbildung_unruhige.py (Thread "Tiefe Verdunkelungen unruhiger Sterne pruefen"), post hoc.
# Daten: daten/unruhige/besuche_gaia_elf.csv und besuche_neowise_elf.csv (unruhige_pruefung.py; Messreihen, nicht im Archiv).
def fig_restless():
    """Gaia G, BP, RP je Besuch und NEOWISE W2 fuer die vier Sterne mit der laengsten tiefen Verdunkelung
    (post hoc, Auftrag vom 22.12.2026). W2 ist nicht skaliert: Flecken lassen im Infraroten etwa ein Drittel
    der Tiefe in G erwarten."""
    g = pd.read_csv(f"{DAT}/unruhige/besuche_gaia_elf.csv")
    n = pd.read_csv(f"{DAT}/unruhige/besuche_neowise_elf.csv")
    sterne = [5570338906629079936, 3183414542727824896, 4896343707641120384, 864798399559046144]
    fig, achsen = plt.subplots(2, 2, figsize=(SEITE, 3.6), sharex=True, gridspec_kw={"hspace": 0.07, "wspace": 0.16})
    for ax, sid, buchstabe in zip(achsen.ravel(), sterne, "abcd"):
        a, b = g[g.source_id == sid], n[n.source_id == sid]
        ax.axhline(0, color=GRAU, lw=0.4, zorder=1)
        ax.plot(jahr(a.zeit), 100 * (a.bp - 1), ls="none", marker="^", ms=2.4, color=BLAU, mew=0, zorder=3)
        ax.plot(jahr(a.zeit), 100 * (a.rp - 1), ls="none", marker="s", ms=2.2, color=ROT, mew=0, zorder=3)
        ax.plot(jahr(a.zeit), 100 * (a.g - 1), ls="none", marker="o", ms=2.8, color=TINTE, mew=0, zorder=4)
        fehler = 100 * (10 ** (0.4 * b.w2_fehler) - 1)
        ax.errorbar(jahr(b.zeit), 100 * (b.w2_rel - 1), yerr=fehler, ls="none", marker="D", ms=2.8, mfc="white", mec=TINTE,
                    mew=0.7, ecolor=TINTE, elinewidth=0.5, zorder=5)
        ax.text(0.97, 0.90, f"{buchstabe}   Gaia DR4 {sid}", transform=ax.transAxes, fontsize=7, ha="right")
        ax.set_xlim(2013.8, 2024.75); ax.set_xticks(range(2014, 2025, 2)); ax.minorticks_on()
    for ax in achsen[:, 0]:
        ax.set_ylabel("Flux, deviation (%)")
    for ax in achsen[1]:
        ax.set_xlabel("Year")
    a0 = achsen[1, 1]
    for x, marke, farbe, name, voll in ((0.04, "o", TINTE, "$G$", True), (0.13, "^", BLAU, r"$G_\mathrm{BP}$", True),
                                        (0.25, "s", ROT, r"$G_\mathrm{RP}$", True), (0.37, "D", TINTE, "$W2$", False)):
        a0.plot([x], [0.10], transform=a0.transAxes, ls="none", marker=marke, ms=2.8, color=farbe, mew=0 if voll else 0.7,
                mfc=farbe if voll else "white", mec=farbe, clip_on=False)
        a0.text(x + 0.025, 0.10, name, transform=a0.transAxes, fontsize=7, va="center")
    fig.subplots_adjust(left=0.062, right=0.993, top=0.985, bottom=0.105)
    speichere(fig, "fig_restless")


def fig_spectra():
    """Gaias Spektren aus den Ereignissen (post hoc, zwoelfte Runde vom 23.12.2026; rvs_spektren_ereignisse.py).
    (a) Mittel der Differenz Spektrum minus Vorlage ueber die elf Ereignis-Spektren mit gueltigem G_RVS und die
        drei Linien des Ca-II-Tripletts, gegen den Abstand von der Linienmitte; Baender: 5000 Zufallsstapel aus
        Spektren derselben Sterne ausserhalb der Ereignisse (68 und 95 Prozent).
    (b) Auffuellung K je Durchgang gegen die Helligkeit in G im selben Durchgang, je Stern auf den Median
        ausserhalb der Ereignisse bezogen; die Gerade ist nur an die Durchgaenge ausserhalb der Ereignisse angepasst."""
    st = pd.read_csv(f"{ERG}/rvs_spektren_stapel.csv")
    z = pd.read_csv(f"{ERG}/rvs_spektren_zahlen.csv").set_index("groesse").wert
    d = pd.read_csv(f"{DAT}/messreihen/rvs_epochen/rvs_spektren_durchgaenge.csv")
    ev = pd.read_csv(f"{ERG}/rvs_spektren_ereignis_durchgaenge.csv")
    fig, (a, b) = plt.subplots(1, 2, figsize=(SEITE, 2.55), gridspec_kw={"wspace": 0.24})

    a.fill_between(st.abstand_nm, 100 * st["zufall_2.5"], 100 * st["zufall_97.5"], color=HELLGRAU, alpha=0.45, lw=0, zorder=1)
    a.fill_between(st.abstand_nm, 100 * st["zufall_16"], 100 * st["zufall_84"], color=HELLGRAU, alpha=0.9, lw=0, zorder=2)
    a.axhline(0, color=GRAU, lw=0.4, zorder=3)
    for spalte, strich in (("ereignis_850", (0, (1, 1.2))), ("ereignis_854", (0, (4, 1.5))), ("ereignis_866", (0, (4, 1.2, 1, 1.2)))):
        a.plot(st.abstand_nm, 100 * st[spalte], color=GRAU, lw=0.7, ls=strich, zorder=4)
    a.plot(st.abstand_nm, 100 * st.ereignis, color=TINTE, lw=1.2, marker="o", ms=2.6, mew=0, zorder=5)
    a.set_xlim(-0.6, 0.6); a.set_ylim(-2.6, 6.4); a.minorticks_on()
    a.set_xlabel("Distance from line centre (nm)"); a.set_ylabel("Event minus template (% of continuum)")
    for y, strich, name in ((0.90, (0, (1, 1.2)), "850.0 nm"), (0.82, (0, (4, 1.5)), "854.4 nm"), (0.74, (0, (4, 1.2, 1, 1.2)), "866.5 nm")):
        a.plot([0.70, 0.78], [y, y], transform=a.transAxes, color=GRAU, lw=0.7, ls=strich, clip_on=False)
        a.text(0.80, y, name, transform=a.transAxes, fontsize=7, va="center")
    a.plot([0.70, 0.78], [0.66, 0.66], transform=a.transAxes, color=TINTE, lw=1.2, marker="o", ms=2.6, mew=0)
    a.text(0.80, 0.66, "mean", transform=a.transAxes, fontsize=7, va="center")
    a.text(-0.57, -2.15, "grey: random stacks, 68 and 95%", fontsize=7, color=GRAU, va="center")
    a.text(0.03, 0.90, "a", transform=a.transAxes, fontsize=9, fontweight="bold")

    w = d[d.gewertet & np.isfinite(d.g_rel)]
    aus = w[~w.im_ereignis]
    med = aus.groupby("nr")[["K", "g_rel"]].median()
    x = 100 * (aus.g_rel.values - med.g_rel.reindex(aus.nr).values); y = 100 * (aus.K.values - med.K.reindex(aus.nr).values)
    assert len(aus) == int(z["steigung_n"])
    b.axhline(0, color=GRAU, lw=0.4, zorder=1); b.axvline(0, color=GRAU, lw=0.4, zorder=1)
    b.plot(x, y, ls="none", marker="o", ms=2.0, color=GRAU, mew=0, alpha=0.75, zorder=2)
    xs = np.array([x.min(), x.max()]); b.plot(xs, z["steigung"] * xs, color=TINTE, lw=0.9, zorder=3)
    xs = np.array([-7.7, x.min()]); b.plot(xs, z["steigung"] * xs, color=TINTE, lw=0.9, ls=(0, (3, 2)), zorder=3)
    gut, vermischt = ev[ev.grvs_gueltig], ev[~ev.grvs_gueltig & np.isfinite(ev.g_mehr_prozent)]
    b.plot(vermischt.g_mehr_prozent, 100 * vermischt.K_mehr, ls="none", marker="o", ms=4.0, mfc="white", mec=TINTE, mew=0.7, zorder=4)
    b.plot(gut.g_mehr_prozent, 100 * gut.K_mehr, ls="none", marker="o", ms=4.2, color=TINTE, mec="white", mew=0.5, zorder=5)
    b.set_xlim(-7.9, 2.6); b.set_ylim(-9, 21.5); b.minorticks_on()
    b.set_xlabel("$G$ flux in the same transit, deviation (%)"); b.set_ylabel("Filling of the line cores $K$ (%)")
    for yy, marke, name in ((0.90, dict(ms=4.2, color=TINTE, mec="white", mew=0.5), "event transits"),
                            (0.82, dict(ms=4.0, mfc="white", mec=TINTE, mew=0.7), "event transits, blended"),
                            (0.74, dict(ms=2.0, color=GRAU, mew=0, alpha=0.75), "other transits")):
        b.plot([0.50], [yy], transform=b.transAxes, ls="none", marker="o", clip_on=False, **marke)
        b.text(0.535, yy, name, transform=b.transAxes, fontsize=7, va="center")
    b.text(0.03, 0.90, "b", transform=b.transAxes, fontsize=9, fontweight="bold")
    fig.subplots_adjust(left=0.068, right=0.993, top=0.975, bottom=0.155)
    speichere(fig, "fig_spectra")


if __name__ == "__main__":
    welche = sys.argv[3:] or ["sample", "efficiency", "candidates", "ensemble", "time", "thirteen", "restless", "spectra"]
    for name in welche:
        globals()["fig_" + name]()
