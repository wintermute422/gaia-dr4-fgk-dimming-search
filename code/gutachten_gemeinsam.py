"""Gemeinsame Hilfen der Nachrechnungen zum Gutachten vom 21. Dezember 2026.

ALLES, WAS DIESE HILFEN BENUTZT, IST NACHTRAEGLICH (post hoc). Anlass ist das
Gutachten ueber den ersten Entwurf des Papers (gutachten/2026-12-21_gutachten.md).
Der Gutachter hat seine Zahlen mit eigenen Programmen gerechnet
(gutachten/nachrechnung/). Die Programme gutachten_*.py rechnen dieselben
Fragen unabhaengig davon mit den Bausteinen des Projekts nach. Sie aendern
nichts an der festgeschriebenen Suche: suche.py, zusatzsuche.py, reinigung.py
und die Plaene bleiben, wie sie sind. Wo eine Variante eine Schwelle der
Hauptsuche anders setzt, geschieht das nur im Arbeitsspeicher dieses Laufs
(mit_schwellen) und wird im Ergebnis als Variante gekennzeichnet.

Bausteine:
  sterne()         eine Zeile je Stern der Stichprobe: Filter der Schritte 1,
                   2 und 4, Schwankung, wirksamer Nenner (neff)
  lade()           alle Messreihen (wie trefferquote.lade), dazu die Kennnummer
                   jedes Durchgangs
  paar_eintraege() Eintraege, die weniger als 5 Sekunden neben einem anderen
                   Eintrag desselben Sterns liegen (Doppel-Detektionen)
  tabelle()        Besuche eines Sterns nach der festgeschriebenen Regel fuer
                   Einzelmessungen, wahlweise ohne bestimmte Eintraege
  regel()          Ereignisse eines Sterns, die die Regel der Hauptsuche
                   erfuellen (Verdunkelung, in drei Farben bestaetigt oder
                   nicht pruefbar), mit den festgeschriebenen Funktionen
  mit_schwellen()  setzt fuer eine Variante Schwellen der Hauptsuche im
                   Arbeitsspeicher um und danach zurueck
"""
import contextlib
import os
import numpy as np
import pandas as pd
import suche
import zusatzsuche as zs
import trefferquote as tq

ERG, DAT = "../ergebnisse", "../daten"
ZIEL = ERG + "/gutachten"
os.makedirs(ZIEL, exist_ok=True)

# Die 13 Kandidaten in der Reihenfolge von Tabelle 2 des Papers (nach der Tiefe)
KANDIDATEN = [5615710563195818880, 4810233977042500864, 5162104361086822912, 3123914505352843648,
              4000122399630461696, 5773607957721186560, 4238621005872738944, 2760001067366695808,
              3395780162751888640, 4460288666059348224, 966080462906745856, 563311284727700480,
              5296896240321814144]
NUMMER = {s: i + 1 for i, s in enumerate(KANDIDATEN)}
BEDECKER = 6162611426413334400      # erfuellt die Regel und besteht die Schritte 1, 2, 4; laut TESS Bedeckungsveraenderlicher
BEGLEITER_13 = 5296896205962076416  # HIP 44817, 10,6 Bogensekunden neben Kandidat 13
PAAR_SEKUNDEN = 5.0


def sterne():
    """Eine Zeile je Stern: Filter (sterne_filter.csv), Schwankung und Spanne
    (besuchszahlen.csv) und der wirksame Nenner des Papers (neff)."""
    s = pd.read_csv(f"{ERG}/sterne_filter.csv")
    b = pd.read_csv(f"{ERG}/besuchszahlen.csv")[["source_id", "streu", "streu_bp", "streu_rp", "spanne",
                                                 "bp_besuche", "rp_besuche"]]
    s = s.merge(b, on="source_id", how="left")
    s["filter_124"] = ~(s.s1 | s.s2 | s.s4)          # besteht die Schritte 1, 2 (Lesart a) und 4
    s["neff"] = s.brauchbar & s.filter_124
    s["kandidat"] = s.source_id.map(NUMMER).fillna(0).astype(int)
    return s


def lade(mit_kennung=False):
    """Alle Messreihen wie in trefferquote.lade(); auf Wunsch mit der Kennnummer
    (transit_id) jedes Eintrags in derselben Reihenfolge."""
    D = tq.lade()
    if mit_kennung:
        a = pd.read_pickle(tq.SPEICHER)
        a = a.iloc[np.argsort(a.source_id.values, kind="stable")]
        D["kennung"] = a.transit_id.values.astype(np.int64)
    D["platz"] = {int(x): k for k, x in enumerate(D["ids"])}
    return D


def paar_eintraege(t):
    """True fuer jeden Eintrag eines Sterns, der weniger als PAAR_SEKUNDEN neben
    einem anderen Eintrag desselben Sterns liegt. t = Zeiten der Eintraege eines
    Sterns (Tage); Eintraege ohne Zeit zaehlen nicht."""
    aus = np.zeros(len(t), bool)
    da = np.where(np.isfinite(t))[0]
    if len(da) < 2:
        return aus
    o = da[np.argsort(t[da], kind="stable")]
    nah = np.diff(t[o]) * 86400.0 < PAAR_SEKUNDEN
    aus[o[:-1]] |= nah
    aus[o[1:]] |= nah
    return aus


def tabelle(k, behalten=None):
    """Besuche des Sterns mit dem Platz k nach der festgeschriebenen Kette
    (Regel fuer Einzelmessungen G1 bis G7, Besuche wie in der Suche).
    behalten: Maske ueber die Eintraege des Sterns; Eintraege mit False werden
    vor der Reinigung weggelassen (fuer Varianten)."""
    t, g, bp, rp, g0, bp0, rp0 = tq.stern(k)
    if behalten is not None:
        t, g, bp, rp, g0, bp0, rp0 = (x[behalten] for x in (t, g, bp, rp, g0, bp0, rp0))
    return tq.besuchstabelle_schnell(t, *tq.bereinige_schnell(g, bp, rp, g0, bp0, rp0))


def besuchsnummern(k, behalten=None):
    """Zu welchem Besuch gehoert jeder Eintrag des Sterns? Gibt (nr, g, bp, rp) zurueck:
    nr = Nummer des Besuchs je Eintrag in der Zaehlung von tabelle() (-1: der Eintrag
    zaehlt in G nicht), g, bp, rp = Fluesse nach der Regel fuer Einzelmessungen."""
    t, g, bp, rp, g0, bp0, rp0 = tq.stern(k)
    if behalten is not None:
        g0, bp0, rp0 = g0 & behalten, bp0 & behalten, rp0 & behalten
        g, bp, rp = (np.where(behalten, x, np.nan) for x in (g, bp, rp))
    gr, br, rr = tq.bereinige_schnell(g, bp, rp, g0, bp0, rp0)
    nr = np.full(len(t), -1)
    da = np.where(np.isfinite(t) & np.isfinite(gr))[0]
    if len(da):
        o = da[np.argsort(t[da], kind="stable")]
        nr[o] = np.concatenate([[0], np.cumsum(np.diff(t[o]) > suche.PAAR_STUNDEN / 24.0)])
    return nr, gr, br, rr


def regel(tab, richtung=-1):
    """Ereignisse eines Sterns, die die Regel der Hauptsuche erfuellen: Regel in
    G (zusatzsuche.finde_ereignisse) und in BP und RP bestaetigt oder nicht
    pruefbar (zusatzsuche.farbe). Gibt (ereignisse, info) zurueck; info wie
    finde_ereignisse (Besuche, Schwankung, zu unruhig)."""
    if len(tab["z"]) == 0:
        return [], {"besuche": 0, "streu": np.nan, "zu_unruhig": True}
    funde, info = zs.finde_ereignisse(tab["z"], tab["g"], richtung)
    aus = []
    for e in funde:
        f = zs.farbe(tab, e)
        if f["drei_farben"] != "nein":
            aus.append({**e, **f})
    return aus, info


@contextlib.contextmanager
def mit_schwellen(tiefe=None, sigma=None, punkte=None):
    """Setzt Schwellen der Hauptsuche fuer eine Variante im Arbeitsspeicher um.
    Die Dateien suche.py und zusatzsuche.py bleiben unveraendert."""
    alt = (suche.TIEFE_MIN, suche.SIGMA_MIN, suche.PUNKTE_MIN)
    try:
        if tiefe is not None:
            suche.TIEFE_MIN = tiefe
        if sigma is not None:
            suche.SIGMA_MIN = sigma
        if punkte is not None:
            suche.PUNKTE_MIN = punkte
        yield
    finally:
        suche.TIEFE_MIN, suche.SIGMA_MIN, suche.PUNKTE_MIN = alt


def garwood(n, anteil=0.95):
    """Exaktes Poisson-Intervall (Garwood) fuer n gezaehlte Faelle."""
    from scipy.stats import chi2
    a = 1.0 - anteil
    unten = 0.0 if n == 0 else 0.5 * chi2.ppf(a / 2, 2 * n)
    oben = 0.5 * chi2.ppf(1 - a / 2, 2 * n + 2)
    return unten, oben


def obergrenze(n, anteil=0.95):
    """Einseitige Poisson-Obergrenze fuer n gezaehlte Faelle (n = 0: 3,0 bei 95 %), wie bei den Obergrenzen des Papers."""
    from scipy.stats import chi2
    return 0.5 * chi2.ppf(anteil, 2 * n + 2)


def zeile_kandidaten(menge):
    """Text: welche der 13 Kandidaten in der Menge von source_ids enthalten sind und welche nicht."""
    drin = [NUMMER[s] for s in KANDIDATEN if s in menge]
    raus = [NUMMER[s] for s in KANDIDATEN if s not in menge]
    return f"{len(drin)} der 13 (nicht mehr: {', '.join(map(str, raus)) if raus else 'keiner'})"
