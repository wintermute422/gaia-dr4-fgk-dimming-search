"""Zusatz C: Sterne mit zusaetzlicher Waermestrahlung (Infrarot-Ueberschuss).

Ein Staubguertel um einen Stern (Truemmerscheibe) verraet sich dadurch, dass
der Stern im mittleren Infrarot heller ist, als seine Oberflaeche allein
erklaert. Wir benutzen den Katalog AllWISE des Satelliten WISE (Aufnahmen von
2010) mit den Kanaelen W3 (12 Mikrometer) und W4 (22 Mikrometer), dazu W2 (4,6 Mikrometer) als
Vergleich fuer W3.

Verfahren nach Patel, Metchev & Heinze 2014 (arXiv:1403.3435), vereinfacht:
  1. Farbe = Helligkeitsunterschied zweier Kanaele, z. B. W3 - W4.
     Ohne Staub haengt sie nur schwach von der Sternfarbe (BP-RP) ab.
  2. Normalfarbe: Median der Farbe in Stufen von BP-RP ueber alle Sterne.
  3. Ueberschuss = Farbe minus Normalfarbe, geteilt durch den Messfehler.
  4. Die Schwelle kommt aus den Daten: Die negative Seite der Verteilung
     (Sterne, die scheinbar 'zu wenig' Infrarot haben) kann nur Messfehler
     sein. Wir spiegeln sie und waehlen die kleinste Schwelle, bei der
     hoechstens FEHLQUOTE der Sterne darueber Messfehler waeren.
"""
import numpy as np
import pandas as pd

FARBEN = {"w4": ("w3mpro", "w3sigmpro", "w4mpro", "w4sigmpro"),      # 22 Mikrometer
          "w3": ("w2mpro", "w2sigmpro", "w3mpro", "w3sigmpro")}      # 12 Mikrometer
FEHLQUOTE = 0.02       # hoechstens 2 Prozent falsche Ueberschuesse
STUFE = 0.1            # Breite der BP-RP-Stufen
SCHWELLE_MIN = 3.0     # nie unter 3-fachem Fehler

BREITE_MIN = 10.0      # galaktische Breite mindestens 10 Grad (Staubwolken der Milchstrasse)
ANPASSUNG_MAX = 2.0    # Guete der Helligkeitsbestimmung (rchi2) hoechstens 2
W2_HELL = 6.7          # W2 heller als 6,7: ueberbelichtet, nicht benutzt
W3_HELL = 3.8          # W3 heller als 3,8: ueberbelichtet, nicht benutzt

def galaktische_breite(ra, dec):
    ra, dec = np.radians(ra), np.radians(dec)
    pol_ra, pol_dec = np.radians(192.85948), np.radians(27.12825)
    return np.degrees(np.arcsin(np.sin(dec) * np.sin(pol_dec)
                                + np.cos(dec) * np.cos(pol_dec) * np.cos(ra - pol_ra)))

def brauchbar(t, kanal):
    """Messung in beiden Kanaelen der Farbe vorhanden und unverdaechtig:
    Fehlerangabe da, genau eine Quelle im Bild angepasst (nb = 1, na = 0),
    keine ausgedehnte Quelle, kein Hinweis auf Bildfehler (cc_flags), gute
    Anpassung, nicht ueberbelichtet, nicht in der Ebene der Milchstrasse."""
    a, ea, b, eb = FARBEN[kanal]
    cc = t.cc_flags.astype(str).str.zfill(4)
    gut = t[[a, ea, b, eb]].notna().all(axis=1) & (t.ext_flg == 0) & (t.nb == 1) & (t.na == 0)
    gut &= (t.w3mpro > W3_HELL) & (cc.str[2] == "0") & (t.w3rchi2 < ANPASSUNG_MAX)
    gut &= np.abs(galaktische_breite(t.ra, t.dec)) >= BREITE_MIN
    if kanal == "w4":
        gut &= (cc.str[3] == "0") & (t.w4rchi2 < ANPASSUNG_MAX)
    else:
        gut &= (cc.str[1] == "0") & (t.w2mpro > W2_HELL) & (t.w2rchi2 < ANPASSUNG_MAX)
    return gut

def ueberschuss(t, kanal):
    """Fuegt die Spalten sigma_<kanal> (Ueberschuss in Vielfachen des Fehlers)
    und ex_<kanal> (Ueberschuss in Groessenklassen) an. Gibt die Schwelle zurueck."""
    a, ea, b, eb = FARBEN[kanal]
    gut = brauchbar(t, kanal)
    farbe = (t[a] - t[b]).where(gut)
    stufe = np.floor(t.bp_rp / STUFE)
    normal = farbe.groupby(stufe).transform("median")
    n = farbe.groupby(stufe).transform("count")
    streu = 1.4826 * (farbe - normal).abs().groupby(stufe).transform("median")
    ex = farbe - normal
    fehler = np.sqrt(t[ea] ** 2 + t[eb] ** 2 + (1.2533 * streu) ** 2 / n.clip(lower=1))
    sig = (ex / fehler).where(n >= 20)
    t["ex_" + kanal], t["sigma_" + kanal] = ex, sig
    x = sig.dropna().values
    for s in np.arange(SCHWELLE_MIN, 10.01, 0.1):
        oben, unten = (x >= s).sum(), (x <= -s).sum()
        if oben > 0 and unten / oben <= FEHLQUOTE:
            return round(float(s), 1), int(oben), int(unten)
    return np.nan, 0, 0

def einteilen(t):
    """Teilt die Sterne ein: 'ueberschuss' (22 oder 12 Mikrometer ueber der
    Schwelle), 'kein' (in mindestens einem Kanal pruefbar, nichts gefunden),
    'nicht_pruefbar'. Gibt Tabelle und Schwellen zurueck."""
    t = t.copy()
    schwellen = {k: ueberschuss(t, k) for k in FARBEN}
    hat = np.zeros(len(t), bool)
    pruefbar = np.zeros(len(t), bool)
    for k, (s, _, _) in schwellen.items():
        hat |= (t["sigma_" + k] >= s).fillna(False).values
        pruefbar |= t["sigma_" + k].notna().values
    t["infrarot"] = np.where(hat, "ueberschuss", np.where(pruefbar, "kein", "nicht_pruefbar"))
    return t, schwellen
