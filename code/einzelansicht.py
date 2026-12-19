"""Schritt 5 des Analyseplans: ein Blatt je verbleibendem Verdunkelungskandidaten.

Zeichnet für jeden Stern, der nach den Filterschritten 1 bis 4 übrig ist
(ergebnisse/kandidaten_verdunkelungen.csv, Spalte bleibt_nach_1_bis_4):
oben die ganze Gaia-Messreihe in G, BP und RP als Abweichung vom Normalwert,
in der Mitte den Ausschnitt um das gefundene Ereignis, unten die Messungen
von ASAS-SN (V-Band, Monatsmittel) zum Vergleich. Die Kopfzeilen nennen die
Kennzahlen aus den Läufen. Gestrichelte Linien markieren Eingriffe am
Satelliten (Enteisung, Nachfokussierung). Es wird nichts neu gesucht und keine Regel
geändert; die Blätter dienen nur der gemeinsamen Ansicht.

ASAS-SN: Photometry Database, https://asas-sn.osu.edu/photometry (frei, ohne
Anmeldung). Die Aufnahmen sättigen bei Sternen heller als etwa V = 10 bis 11;
die Monatsmittel streuen dann um mehrere Prozent.

Aufruf:
  python einzelansicht.py --asassn   holt die ASAS-SN-Messreihen nach daten/asassn/
  python einzelansicht.py            zeichnet die Blätter nach ergebnisse/einzelansicht/
"""
import io
import os
import sys

import numpy as np
import pandas as pd

import reinigung
from zusatz_lauf import sterne

KAND = "../ergebnisse/kandidaten_verdunkelungen.csv"
ASAS = "../daten/asassn"
ZIEL = "../ergebnisse/einzelansicht"
BEDECKUNGSSTERN = 6162611426413334400      # per TESS erkannt, siehe Laborbuch 2026-12-19
ASASSN_URL = "https://asas-sn.osu.edu/photometry"
# Enteisungen (Tag 1726, 1979, 2425) und Nachfokussierungen (Tag 1757, 2040) laut Gaia-DR2-Dokumentation,
# Abschnitt 1.3.3; nur zur Orientierung eingezeichnet, siehe zeit_pruefung.py
EINGRIFFE = (1726, 1757, 1979, 2040, 2425)


def kandidaten():
    k = pd.read_csv(KAND)
    return k[k.bleibt_nach_1_bis_4 & (k.source_id != BEDECKUNGSSTERN)].sort_values("ausschlag")


def hole_asassn():
    import requests
    os.makedirs(ASAS, exist_ok=True)
    for r in kandidaten().itertuples():
        try:
            j = requests.get(ASASSN_URL + ".json", params={"ra": r.ra, "dec": r.dec, "radius": 0.25}, timeout=120).json()
            treffer = j.get("results", j) if isinstance(j, dict) else j
            if not treffer:
                print(r.source_id, "kein Eintrag")
                continue
            link = treffer[0]["link"].replace(".json", ".csv")
            if link.startswith("/"):
                link = "https://asas-sn.osu.edu" + link
            d = pd.read_csv(io.StringIO(requests.get(link, timeout=180).text))
            d.to_csv(f"{ASAS}/{r.source_id}.csv", index=False)
            print(r.source_id, len(d), "Aufnahmen")
        except Exception as e:                      # ein fehlender Stern soll die anderen nicht aufhalten
            print(r.source_id, "Fehler:", e)


def asassn(sid):
    f = f"{ASAS}/{sid}.csv"
    if not os.path.exists(f):
        return None
    d = pd.read_csv(f)
    d = d[(d.flux > 0) & (d.mag_err < 0.1)].copy()
    d["t"] = d.hjd - 2455197.5                      # Tage seit 1.1.2010 wie bei Gaia
    teile = [x.assign(rel=x.flux / x.flux.median()) for _, x in d.groupby("camera") if len(x) >= 15]
    if not teile:
        return None
    d = pd.concat(teile)
    d["bin"] = np.floor(d.t / 30)
    b = d.groupby("bin").agg(t=("t", "mean"), rel=("rel", "median"), n=("rel", "size"),
                             s=("rel", lambda v: 1.4826 * np.median(np.abs(v - np.median(v)))))
    b = b[b.n >= 4]
    b["err"] = 1.25 * b.s / np.sqrt(b.n)
    return d, b


def kurven(ids):
    out = {}
    for d in sterne():
        sid = int(d.source_id.iloc[0])
        if sid not in ids:
            continue
        d = d.sort_values("g_obs_time")
        g, bp, rp = reinigung.masken(d)
        k = {}
        for name, ok in (("g", g), ("bp", bp), ("rp", rp)):
            f = d[name + "_flux"].values.astype(float)
            ok = ok & np.isfinite(f)
            k[name] = (d.g_obs_time.values, f / np.nanmedian(f[ok]) if ok.sum() else f * np.nan, ok)
        out[sid] = k
    return out


def blaetter():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    os.makedirs(ZIEL, exist_ok=True)
    k = kandidaten()
    kv = kurven(set(k.source_id))
    stich = pd.read_csv("../daten/stichprobe_dr4.csv").set_index("source_id")
    rot = pd.read_csv("../daten/rotation_dr4.csv").set_index("source_id")
    tess = pd.read_csv("../ergebnisse/tess_kandidaten.csv")
    for nr, r in enumerate(k.itertuples(), 1):
        sid, c, a = r.source_id, kv[r.source_id], asassn(r.source_id)
        fig, ax = plt.subplots(3, 1, figsize=(11, 9.5), gridspec_kw={"height_ratios": [3, 3, 2]})
        tg, fg, okg = c["g"]
        for axx, zoom in ((ax[0], False), (ax[1], True)):
            for name, col, lab in (("g", "k", "Gaia G (alles Licht)"), ("bp", "tab:blue", "Gaia BP (blau)"),
                                   ("rp", "tab:red", "Gaia RP (rot)")):
                t, f, ok = c[name]
                axx.plot(t[ok], 100 * (f[ok] - 1), "o", ms=5 if name == "g" else 3.5, color=col,
                         alpha=.9 if name == "g" else .55, label=lab)
            axx.axvspan(r.beginn - 3, r.ende + 3, color="orange", alpha=.25, label="gefundenes Ereignis")
            axx.axhline(0, color="gray", lw=.6)
            axx.axhline(-2, color="gray", lw=.6, ls=":")
            for i, tag in enumerate(EINGRIFFE):
                axx.axvline(tag, color="purple", lw=.8, ls="--", alpha=.6,
                            label="Eingriff am Satelliten" if i == 0 else None)
            axx.set_ylim(min(100 * (np.nanmin(fg[okg]) - 1), -3) - 1.5, 4)
            axx.set_ylabel("Abweichung (%)")
            if zoom:
                axx.set_xlim(r.beginn - 350, r.ende + 350)
                axx.set_title("Ausschnitt um das Ereignis", fontsize=9)
        if a is not None:
            d, b = a
            ax[2].errorbar(b.t, 100 * (b.rel - 1), 100 * b.err, fmt="s", ms=4, color="tab:green",
                           label=f"ASAS-SN (V), Monatsmittel, {len(d)} Aufnahmen")
            m = (b.t > r.beginn - 350) & (b.t < r.ende + 350)
            ax[1].errorbar(b.t[m], 100 * (b.rel[m] - 1), 100 * b.err[m], fmt="s", ms=4, color="tab:green", alpha=.8,
                           label="ASAS-SN Monatsmittel")
        ax[2].plot(tg[okg], 100 * (fg[okg] - 1), "o", ms=3, color="k", alpha=.5, label="Gaia G")
        ax[2].axvspan(r.beginn - 3, r.ende + 3, color="orange", alpha=.25)
        ax[2].axhline(0, color="gray", lw=.6)
        ax[2].set_ylim(-12, 8)
        ax[2].set_ylabel("Abweichung (%)")
        ax[2].set_xlabel("Tage seit 1. Januar 2010 (1700 = Aug. 2014, 3650 = Dez. 2019)")
        for axx in ax:
            axx.legend(fontsize=7, ncol=5, loc="upper right")
        s = stich.loc[sid]
        ro = rot.loc[sid] if sid in rot.index else None
        tt = tess[tess.source_id == sid]
        txt = (f"Kandidat {nr}: Gaia DR4 {sid}   G = {s.phot_g_mean_mag:.1f}, BP−RP = {s.bp_rp:.2f}, {r.teff:.0f} K, "
               f"Entfernung {1000 / s.parallax:.0f} pc\n")
        farbe = f"Blau {100 * r.bp:.1f} %, Rot {100 * r.rp:.1f} %" if np.isfinite(r.bp) else "Farbe nicht prüfbar"
        txt += (f"Ereignis: Tag {r.beginn:.0f} bis {r.ende:.0f}, {r.punkte} Besuche, tiefster {100 * r.ausschlag:.1f} %; "
                f"{farbe}; Nachbar-Kontrolle: {r.nachbar_kontrolle}\n")
        klasse = r.phot_variable_best_class if isinstance(r.phot_variable_best_class, str) else "keine"
        txt += f"Gaia: Klasse {klasse}; Flecken-Rotation {'gelistet' if ro is not None else 'nicht gelistet'}"
        if ro is not None and np.isfinite(ro.best_rotation_period) and ro.best_rotation_period > 0:
            txt += f" (Drehung {ro.best_rotation_period:.1f} d"
            txt += f", Zyklus {ro.cycle_period:.0f} d)" if np.isfinite(ro.cycle_period) else ")"
        txt += (f"; TESS: {len(tt)} Sektoren, Schwankung im Monat {100 * tt.spanne.median():.1f} %" if len(tt)
                else "; TESS: keine Daten geladen")
        fig.suptitle(txt, fontsize=9, x=0.01, ha="left")
        fig.tight_layout(rect=(0, 0, 1, 0.91))
        fig.savefig(f"{ZIEL}/kandidat_{nr:02d}_{sid}.png", dpi=110)
        plt.close(fig)
        print(nr, sid)


if __name__ == "__main__":
    hole_asassn() if "--asassn" in sys.argv else blaetter()
