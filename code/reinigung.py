"""Schritt 1: Einzelmessungen mit Warnhinweisen aussortieren.

Die Regel steht in laborbuch/regel_einzelmessungen.md und ist seit dem
11. Dezember 2026 festgeschrieben (G1 bis G7, mit Passprobe). An den Zahlen
hier wird nichts mehr geaendert.

bereinige(messungen) nimmt die Messungen EINES Sterns und gibt eine Kopie
zurueck, in der g_flux, bp_flux und rp_flux dort leer (nan) sind, wo die
Messung nicht zaehlt. Alle Suchen laufen danach wie gewohnt.
"""
import numpy as np
import pandas as pd

G_DETEKTOREN_MIN = 8        # G1: mindestens 8 der 9 Detektoren
BILDAUSWERTUNG = 4          # G2: uebliche Bildauswertung
PROC_FARBE = 1 << 7 | 1 << 10               # G3: Ersatzfarbe / Farbe zweifelhaft
PROC_STOERUNG = 1 << 11 | 1 << 12 | 1 << 14 | 1 << 15   # G4
AF_STOERUNG = 1 << 1 | 1 << 4 | 1 << 5 | 1 << 8         # G5
ACQ_FENSTER_2D = 1 << 6     # G6: uebliches Messfenster heller Sterne
XP_STOERUNG = 1 << 1 | 1 << 3 | 1 << 4 | 1 << 5 | 1 << 8 | 1 << 13
PASS_MIN = 0.01             # G7: Abweichung von (BP+RP)/G ueber 1 Prozent
PASS_SIGMA = 5.0            # G7: und ueber dem Fuenffachen der ueblichen Schwankung

def _felder(spalte, n):
    a = spalte.astype(str).str.strip("()[] ").str.split(",", expand=True)
    return a.iloc[:, :n].apply(pd.to_numeric, errors="coerce").fillna(0).astype(int).values

def masken(d):
    """Gibt drei Masken zurueck (G, BP, RP): True = Messung zaehlt."""
    p = d.transit_proc_flags.values.astype(int)
    a = d.transit_acq_flags.values.astype(int)
    c = _felder(d.phot_ccd_proc_flags, 12)
    x = _felder(d.xp_ccd_info_flags, 2)
    af = np.bitwise_or.reduce(c[:, 1:10], axis=1)
    gf, bf, rf = (d[k].values.astype(float) for k in ("g_flux", "bp_flux", "rp_flux"))
    g = np.isfinite(gf) & (d.g_n_obs.values >= G_DETEKTOREN_MIN)
    g &= (p & 15) == BILDAUSWERTUNG
    g &= (p & PROC_FARBE) == 0
    g &= (p & PROC_STOERUNG) == 0
    g &= (af & AF_STOERUNG) == 0
    g &= (a & ACQ_FENSTER_2D) != 0
    bp = np.isfinite(bf) & ((a & (1 << 1 | 1 << 3)) == 0) & ((c[:, 10] & XP_STOERUNG) == 0) & (x[:, 0] == 0)
    rp = np.isfinite(rf) & ((a & (1 << 0 | 1 << 2)) == 0) & ((c[:, 11] & XP_STOERUNG) == 0) & (x[:, 1] == 0)
    # G7, Passprobe: Blau plus Rot muessen zum Gesamtlicht passen.
    with np.errstate(divide="ignore", invalid="ignore"):
        q = (bf + rf) / gf
    da = np.isfinite(q)
    if da.sum() >= 5:
        rel = q / np.median(q[da]) - 1.0
        streu = 1.4826 * np.median(np.abs(rel[da]))
        schlecht = da & (np.abs(rel) > max(PASS_MIN, PASS_SIGMA * streu))
        g &= ~schlecht; bp &= ~schlecht; rp &= ~schlecht
    return g, bp, rp

def bereinige(messungen):
    d = messungen.copy()
    g, bp, rp = masken(d)
    for k, m in (("g_flux", g), ("bp_flux", bp), ("rp_flux", rp)):
        d[k] = d[k].astype(float).where(m)
    return d
