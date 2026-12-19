"""Nachträgliche Prüfung (post hoc): Hängen tiefe Einzelbesuche von der Messzeit ab?

NICHT Teil der festgeschriebenen Pläne (analyseplan.md, zusatzplan.md,
zusatzplan2.md). Die Frage kam am 19.12.2026 bei der Einzelansicht der
13 Kandidaten auf: Drei von ihnen sind gleich in den ersten Wochen der
Messzeit dunkel. Im Paper ist diese Prüfung als nachträglich auszuweisen.

Was gezählt wird: je Stern und halbem Tag ein Besuch (Median der gültigen
G-Messungen nach reinigung.masken), bezogen auf den Median des Sterns.
Nur Sterne mit mindestens 30 Messungen und robuster Streuung unter 1 %.
Je Zeitfenster der Anteil der Besuche, die mehr als 2 % (1 %) unter oder
über dem Normalwert liegen.

Bekannte Eingriffe am Satelliten (Gaia-DR2-Dokumentation, Abschnitt 1.3.3,
Tabelle 1.6; Tage seit 1.1.2010): Enteisung 23.9.2014 (Tag 1726),
Nachfokussierung 24.10.2014 (Tag 1757), Enteisung 3.6.2015 (Tag 1979),
Nachfokussierung 3.8.2015 (Tag 2040), Enteisung 22.8.2016 (Tag 2425).

Aufruf:  python zeit_pruefung.py            (liest alle Stapel, einige Minuten)
"""
import numpy as np
import pandas as pd
import reinigung
from zusatz_lauf import sterne

EINGRIFFE = {"Enteisung 1": 1726, "Nachfokussierung 1": 1757, "Enteisung 2": 1979,
             "Nachfokussierung 2": 2040, "Enteisung 3": 2425}
VOR_ENTEISUNG = ((1660, 1740), (1880, 2000))   # Zeiträume mit erhöhter Rate (nachträglich abgelesen)


def besuche():
    teile = []
    for d in sterne():
        g, _, _ = reinigung.masken(d)
        d = d[g & np.isfinite(d.g_flux.values)]
        if len(d) < 30:
            continue
        rel = d.g_flux.values / np.median(d.g_flux.values) - 1
        if 1.4826 * np.median(np.abs(rel - np.median(rel))) >= 0.01:
            continue
        t = pd.DataFrame({"source_id": d.source_id.values, "tag": np.floor(d.g_obs_time.values * 2) / 2, "rel": rel,
                          "mag": -2.5 * np.log10(np.median(d.g_flux.values)) + 25.69})
        teile.append(t.groupby(["source_id", "tag"], as_index=False).agg(rel=("rel", "median"), mag=("mag", "first")))
    return pd.concat(teile, ignore_index=True)


def zeile(d):
    return (f"{len(d):8d} {1e4 * (d.rel < -0.02).mean():7.1f} {1e4 * (d.rel > 0.02).mean():7.1f}"
            f" {1e4 * (d.rel < -0.01).mean():7.1f} {1e4 * (d.rel > 0.01).mean():7.1f}")


def bericht(b):
    print("Nachträgliche Prüfung, nicht Teil der festgeschriebenen Pläne.")
    print(f"{b.source_id.nunique()} Sterne, {len(b)} Besuche")
    print("Fenster (Tage)   Besuche   je 10.000 Besuche: <-2 %   >+2 %   <-1 %   >+1 %")
    for a in list(range(1660, 2100, 20)) + list(range(2100, 3700, 200)):
        e = a + (20 if a < 2100 else 200)
        d = b[(b.tag >= a) & (b.tag < e)]
        if len(d):
            print(f"{a:5d} bis {e:5d} {zeile(d)}")
    vor = np.zeros(len(b), bool)
    for a, e in VOR_ENTEISUNG:
        vor |= ((b.tag >= a) & (b.tag < e)).values
    print("vor den ersten zwei Enteisungen:", zeile(b[vor]))
    print("übrige Zeit:                    ", zeile(b[~vor]))
    print("nach Helligkeit (G), vor Tag 1760 | ab Tag 2100")
    for lo, hi in ((5, 9), (9, 10), (10, 11), (11, 12), (12, 14)):
        d = b[(b.mag >= lo) & (b.mag < hi)]
        print(f"G {lo:2d} bis {hi:2d}: {zeile(d[d.tag < 1760])} | {zeile(d[d.tag >= 2100])}")


if __name__ == "__main__":
    bericht(besuche())
