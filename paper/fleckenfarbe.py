"""Farbverhaeltnis eines kuehlen Sternflecks, grob als Schwarzkoerper gerechnet.

Fuer die Diskussion im Paper (NACHTRAEGLICH, nur zur Einordnung): Ein Fleck der
Temperatur T_f auf einer Sternoberflaeche der Temperatur T_p, der den Anteil f
der Scheibe bedeckt, senkt das Licht bei der Wellenlaenge lam um f * kontrast.
Das Verhaeltnis der Senkungen in BP und RP haengt dann nicht von f ab.

Vereinfachungen: Schwarzkoerper statt Sternspektren; jede Gaia-Farbe wird durch
EINE Wellenlaenge vertreten (die "pivot wavelength" aus Riello u. a. 2021,
Tabelle der Nullpunkte: G 621,79 nm, BP 510,97 nm, RP 776,91 nm); keine
Randverdunkelung, keine hellen Fackeln. Die Zahlen sind deshalb nur ein
Anhaltspunkt.

Nachtrag (19. Dezember 2026, fuer Kandidat 13): dieselbe Rechnung fuer die
Infrarot-Kanaele von WISE (W1 3,35 und W2 4,60 Mikrometer, Wright u. a. 2010).
Im Infraroten ist ein kuehler Fleck viel weniger dunkel als im Sichtbaren; das
Verhaeltnis der Senkung in W2 zu der in G unterscheidet deshalb Flecken
(etwa 0,3 bis 0,4) von feinem Staub (0,03 nach Wang & Chen 2019, Tabelle 3:
A_W2/A_V = 0,026 und A_G/A_V = 0,789) und von einem undurchsichtigen
Koerper (1).
"""
import numpy as np
from scipy.optimize import brentq

HC_K = 1.438776877e7          # h c / k in nm K
G_NM, BP_NM, RP_NM = 621.79, 510.97, 776.91
W1_NM, W2_NM = 3350.0, 4600.0


def kontrast(lam_nm, t_stern, t_fleck):
    """1 - B(lam, T_fleck) / B(lam, T_stern)."""
    return 1.0 - np.expm1(HC_K / (lam_nm * t_stern)) / np.expm1(HC_K / (lam_nm * t_fleck))


def verhaeltnis(t_stern, t_fleck):
    """Senkung in BP geteilt durch Senkung in RP."""
    return kontrast(BP_NM, t_stern, t_fleck) / kontrast(RP_NM, t_stern, t_fleck)


def infrarot_zu_g(lam_nm, t_stern, t_fleck):
    """Senkung bei lam (W1 oder W2) geteilt durch Senkung in G."""
    return kontrast(lam_nm, t_stern, t_fleck) / kontrast(G_NM, t_stern, t_fleck)


def temperaturdifferenz(t_stern, verh):
    """Um wie viel kuehler der Fleck sein muss, damit BP/RP = verh herauskommt."""
    return t_stern - brentq(lambda t: verhaeltnis(t_stern, t) - verh, 2500.0, t_stern - 1.0)


if __name__ == "__main__":
    for tp in (4700.0, 5400.0, 5900.0):
        print(tp, [round(float(verhaeltnis(tp, tp - d)), 3) for d in (1, 200, 500, 1000, 1500)])
    for d in (1, 200, 500, 1000, 1500):
        print("5150 K, Fleck", d, "K kuehler: W1/G", round(float(infrarot_zu_g(W1_NM, 5150.0, 5150.0 - d)), 3),
              "W2/G", round(float(infrarot_zu_g(W2_NM, 5150.0, 5150.0 - d)), 3),
              "BP/RP", round(float(verhaeltnis(5150.0, 5150.0 - d)), 3), "Kontrast in G", round(float(kontrast(G_NM, 5150.0, 5150.0 - d)), 3))
