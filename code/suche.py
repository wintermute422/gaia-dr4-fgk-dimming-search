"""Schritt 2: Verdunkelungen in einer Messreihe finden.

Regel aus dem Analyseplan:
  Mindestens zwei aufeinanderfolgende Messungen, die
    (a) mehr als 2 Prozent unter der normalen Helligkeit liegen und
    (b) mehr als das Fuenffache der ueblichen Schwankung des Sterns.
  Sterne, die insgesamt stark schwanken, fallen heraus.

Begriffe:
  fluss   = gemessene Helligkeit (mehr Fluss = heller)
  normal  = Median aller Messungen (der "typische" Wert)
  streu   = uebliche Schwankung, robust geschaetzt (MAD), damit einzelne
            Ausreisser sie nicht aufblaehen
"""
import numpy as np

TIEFE_MIN = 0.02       # 2 Prozent (am 7. Dezember 2026 von 5 auf 2 Prozent gesenkt, siehe Analyseplan)
SIGMA_MIN = 5.0        # fuenffache Schwankung
PUNKTE_MIN = 2         # zwei Messungen in Folge
STREU_MAX = 0.02       # Sterne mit mehr als 2 Prozent Dauerschwankung fallen heraus
PAAR_STUNDEN = 12.0    # Messungen innerhalb von 12 Stunden zaehlen als ein Besuch

def besuche(zeit, fluss):
    """Gaia misst oft zweimal kurz hintereinander. Solche Paare fassen wir
    zu einem 'Besuch' zusammen, damit zwei Messungen in Folge wirklich
    zwei verschiedene Zeitpunkte bedeuten."""
    ordnung = np.argsort(zeit)
    zeit, fluss = np.asarray(zeit)[ordnung], np.asarray(fluss)[ordnung]
    gruppe = np.concatenate([[0], np.cumsum(np.diff(zeit) > PAAR_STUNDEN / 24.0)])
    n = gruppe.max() + 1
    z = np.array([zeit[gruppe == i].mean() for i in range(n)])
    f = np.array([np.median(fluss[gruppe == i]) for i in range(n)])
    return z, f

def finde_verdunkelungen(zeit, fluss):
    """Gibt (liste_der_verdunkelungen, kennzahlen) zurueck."""
    z, f = besuche(zeit, fluss)
    normal = np.median(f)
    rel = f / normal                      # 1.0 = normale Helligkeit
    streu = 1.4826 * np.median(np.abs(rel - 1.0))
    info = {"besuche": len(z), "streu": streu, "zu_unruhig": streu > STREU_MAX}
    if len(z) < 30 or info["zu_unruhig"]:
        return [], info
    schwelle = 1.0 - max(TIEFE_MIN, SIGMA_MIN * streu)
    tief = rel < schwelle
    funde, i = [], 0
    while i < len(z):
        if tief[i]:
            j = i
            while j + 1 < len(z) and tief[j + 1]:
                j += 1
            if j - i + 1 >= PUNKTE_MIN:
                funde.append({"beginn": z[i], "ende": z[j], "punkte": j - i + 1,
                              "tiefe": 1.0 - rel[i:j + 1].min()})
            i = j + 1
        else:
            i += 1
    return funde, info
