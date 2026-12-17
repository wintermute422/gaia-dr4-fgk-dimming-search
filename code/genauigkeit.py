"""Zusatz E: Messgenauigkeit der DR4-Einzelmessungen fuer helle Sterne.

Aus den bereinigten Einzelmessungen aller ruhigen Sterne der Stichprobe:
  streuung()  uebliche Abweichung einer Einzelmessung vom Normalwert des
              Sterns, aufgeschluesselt nach Helligkeit, Teleskop,
              Detektorreihe und Halbjahr.
  drift()     mittlere Abweichung ALLER Sterne je Halbjahr und Teleskop.
              Waere Gaias Eichung vollkommen, laege sie ueberall bei null.

Nur Sammelzahlen ueber viele Sterne, keine einzelnen Sterne.
"""
import numpy as np
import pandas as pd

HALBJAHR = 182.625
MIN_MESSUNGEN = 200       # Zellen mit weniger Messungen werden nicht ausgewiesen

def _robust(x):
    x = np.asarray(x, float)
    med = np.median(x)
    return pd.Series({"messungen": len(x), "mittel": med,
                      "streuung": 1.4826 * np.median(np.abs(x - med)),
                      "fehler_mittel": 1.2533 * 1.4826 * np.median(np.abs(x - med)) / np.sqrt(len(x))})

def vorbereiten(m, stichprobe):
    """Haengt Helligkeitsstufe (ganze Groessenklassen) und Halbjahr an."""
    m = m.merge(stichprobe[["source_id", "phot_g_mean_mag"]], on="source_id")
    m["stufe"] = np.floor(m.phot_g_mean_mag).astype(int)
    m["halbjahr"] = np.floor(m.zeit / HALBJAHR).astype(int)
    return m

def streuung(m, nach):
    """Streuung der Einzelmessungen, gruppiert nach den Spalten in 'nach'
    (zum Beispiel ["stufe"], ["stufe", "teleskop"], ["reihe"], ["halbjahr"])."""
    t = m.groupby(nach).rel.apply(_robust).unstack()
    return t[t.messungen >= MIN_MESSUNGEN]

def drift(m):
    """Mittlere Abweichung je Halbjahr und Teleskop, mit Fehler."""
    return streuung(m, ["halbjahr", "teleskop"])[["messungen", "mittel", "fehler_mittel"]]
