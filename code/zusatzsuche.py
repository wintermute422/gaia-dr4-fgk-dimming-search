"""Zusatzsuchen zu den Gaia-Messreihen (Zusatzplan vom 9. Dezember 2026).

Drei Bausteine, die die Hauptsuche (suche.py) NICHT veraendern:

  Z1  finde_aufhellungen()  Sterne, die heller werden statt dunkler.
                            Dieselbe Regel wie in suche.py, nur gespiegelt.
  Z2  farbe()               Wie stark ist ein Ereignis im blauen (BP) und im
                            roten (RP) Kanal? Staub schluckt Blau staerker als
                            Rot, ein fester Koerper beide gleich ("grau").
  Z3  verblassen()          Stetiger Helligkeitstrend ueber die ganze Messzeit.

Begriffe:
  Besuch   = alle Messungen eines Sterns innerhalb von 12 Stunden
  rel      = Helligkeit geteilt durch die normale Helligkeit (1.0 = normal)
  streu    = uebliche Schwankung des Sterns in einem Kanal (robust, MAD)
  Kanaele  = g (alles Licht), bp (blau), rp (rot)

Die Schwellen der Hauptsuche werden aus suche.py gelesen und hier nie
geaendert. Die Zahlen dieses Moduls stehen im Zusatzplan
(laborbuch/zusatzplan.md).
"""
import numpy as np
import pandas as pd
import suche

KANAELE = ("g", "bp", "rp")

# --- Zahlen des Zusatzplans -------------------------------------------------
SICHTBAR_SIGMA = 3.0      # Z2: Ereignis gilt in BP bzw. RP als sichtbar ab 3 Sigma
FARBE_SIGMA = 3.0         # Z2: Farbunterschied gilt ab 3 Sigma als gemessen
STAUB_VERHAELTNIS = 1.66  # Z2: BP/RP-Verhaeltnis fuer feinen Staub wie zwischen
                          #     den Sternen (Casagrande & VandenBerg 2018)
TREND_BESUCHE_MIN = 30    # Z3: mindestens 30 Besuche im Kanal G
TREND_FARBBESUCHE_MIN = 20  # Z3: mindestens 20 Besuche in BP bzw. RP
TREND_SPANNE_MIN = 1460.0 # Z3: Messreihe mindestens 4 Jahre lang (in Tagen)
TREND_MIN = 0.002         # Z3: mindestens 0,2 Prozent pro Jahr (rund 1 Prozent ueber die Messzeit)
TREND_SIGMA = 5.0         # Z3: mindestens das Fuenffache des eigenen Fehlers
TREND_POP_SIGMA = 5.0     # Z3: und das Fuenffache der Streuung aller Sterne
TREND_FARBE_SIGMA = 2.0   # Z3: BP und RP zeigen denselben Trend, je ab 2 Sigma
TREND_REST_MAX = 0.005    # Z3: Schwankung um die Trendlinie hoechstens 0,5 Prozent
JAHR = 365.25


# --- Besuche in drei Kanaelen -----------------------------------------------
def besuchstabelle(messungen):
    """Macht aus den Einzelmessungen eines Sterns eine Tabelle der Besuche.

    messungen: Tabelle mit g_obs_time, g_flux, bp_flux, rp_flux (ein Stern).
    Ergebnis: dict mit
      z          Zeit je Besuch (Tage seit 1.1.2010)
      g, bp, rp  relative Helligkeit je Besuch (nan, wo der Kanal fehlt)
      streu      dict: uebliche Schwankung je Kanal
    Die Besuche sind dieselben wie in suche.besuche(), damit Hauptsuche und
    Zusatzsuche vom selben Zeitpunkt sprechen.
    """
    d = messungen.dropna(subset=["g_obs_time", "g_flux"]).sort_values("g_obs_time")
    t = d["g_obs_time"].values
    if len(t) == 0:
        return {"z": np.array([]), "g": np.array([]), "bp": np.array([]),
                "rp": np.array([]), "streu": {k: np.nan for k in KANAELE}}
    gruppe = np.concatenate([[0], np.cumsum(np.diff(t) > suche.PAAR_STUNDEN / 24.0)])
    n = gruppe.max() + 1
    tab = {"z": np.array([t[gruppe == i].mean() for i in range(n)]), "streu": {}}
    for k in KANAELE:
        f = d[k + "_flux"].values.astype(float)
        med = np.full(n, np.nan)
        for i in range(n):
            w = f[gruppe == i]
            w = w[np.isfinite(w)]
            if len(w):
                med[i] = np.median(w)
        gut = np.isfinite(med)
        normal = np.median(med[gut]) if gut.any() else np.nan
        rel = med / normal
        tab[k] = rel
        tab["streu"][k] = (1.4826 * np.median(np.abs(rel[gut] - 1.0))
                           if gut.sum() >= 5 else np.nan)
    return tab


# --- Z1: Aufhellungen (und, zur Kontrolle, Verdunkelungen) -------------------
def finde_ereignisse(z, rel, richtung):
    """Sucht Ereignisse nach der Regel der Hauptsuche.

    richtung = -1: dunkler (muss dasselbe liefern wie suche.finde_verdunkelungen)
    richtung = +1: heller
    Rueckgabe: (liste, kennzahlen). Jedes Ereignis hat erster/letzter Besuch
    (i, j), Beginn, Ende, Zahl der Besuche und die groesste Abweichung.
    """
    rel = np.asarray(rel, float)
    streu = 1.4826 * np.median(np.abs(rel - 1.0))
    info = {"besuche": len(z), "streu": streu, "zu_unruhig": streu > suche.STREU_MAX}
    if len(z) < 30 or info["zu_unruhig"]:
        return [], info
    grenze = max(suche.TIEFE_MIN, suche.SIGMA_MIN * streu)
    ab = richtung * (rel - 1.0)          # positiv = in Suchrichtung
    drin = ab > grenze
    funde, i = [], 0
    while i < len(z):
        if drin[i]:
            j = i
            while j + 1 < len(z) and drin[j + 1]:
                j += 1
            if j - i + 1 >= suche.PUNKTE_MIN:
                funde.append({"i": i, "j": j, "beginn": z[i], "ende": z[j],
                              "punkte": j - i + 1, "richtung": richtung,
                              "ausschlag": ab[i:j + 1].max()})
            i = j + 1
        else:
            i += 1
    return funde, info


def finde_aufhellungen(zeit, fluss):
    """Z1: wie suche.finde_verdunkelungen, aber fuer hellere Besuche."""
    z, f = suche.besuche(zeit, fluss)
    return finde_ereignisse(z, f / np.median(f), +1)


# --- Z2: Farbe eines Ereignisses --------------------------------------------
def _farbvergleich(a_bp, e_bp, a_rp, e_rp):
    """Vergleicht die Staerke in Blau (a_bp) und Rot (a_rp), beide positiv
    gezaehlt. Liefert Verhaeltnis und zwei Pruefgroessen:
      z_grau  > 0: Blau staerker als Rot (in Vielfachen des Messfehlers)
      z_staub = 0: passt genau zu feinem Staub (Blau 1,66-mal so stark)"""
    z_grau = (a_bp - a_rp) / np.hypot(e_bp, e_rp)
    z_staub = (a_bp - STAUB_VERHAELTNIS * a_rp) / np.hypot(e_bp, STAUB_VERHAELTNIS * e_rp)
    verh = a_bp / a_rp if a_rp > 0 else np.nan
    if z_grau > FARBE_SIGMA:
        klasse = "blau_staerker"
    elif z_grau < -FARBE_SIGMA:
        klasse = "rot_staerker"
    elif z_staub < -FARBE_SIGMA:
        klasse = "grau"            # gleich stark UND klar schwaecher als Staub
    else:
        klasse = "unentschieden"
    return {"bp_zu_rp": verh, "z_grau": z_grau, "z_staub": z_staub,
            "klasse": klasse, "staub_moeglich": bool(abs(z_staub) <= FARBE_SIGMA)}


def farbe(tab, ereignis):
    """Z2: Staerke eines Ereignisses in G, BP und RP.

    Staerke = -ln(rel) fuer Verdunkelungen (bei kleinen Werten gleich dem
    Anteil des fehlenden Lichts), +ln(rel) fuer Aufhellungen, gemittelt ueber
    die Besuche des Ereignisses. Der Fehler folgt aus der ueblichen
    Schwankung des Sterns im jeweiligen Kanal.

    Fuer den Vergleich Blau gegen Rot zaehlen nur Besuche, in denen BEIDE
    Kanaele gemessen wurden. Sonst wuerden Blau und Rot verschiedene Stellen
    des Ereignisses sehen und eine Farbe vortaeuschen.
    """
    i, j, r = ereignis["i"], ereignis["j"], ereignis["richtung"]
    aus = {}
    werte = {k: tab[k][i:j + 1] for k in KANAELE}
    gut = {k: np.isfinite(werte[k]) & (werte[k] > 0) for k in KANAELE}
    for k in KANAELE:
        n = int(gut[k].sum())
        s = tab["streu"][k]
        aus[k + "_n"] = n
        if n == 0 or not np.isfinite(s):
            aus[k] = aus[k + "_fehler"] = np.nan
            continue
        aus[k] = r * np.log(werte[k][gut[k]]).mean()
        aus[k + "_fehler"] = s / np.sqrt(n)
    beide = gut["bp"] & gut["rp"]
    nb = int(beide.sum())
    aus["farb_n"] = nb
    if nb == 0 or not all(np.isfinite(tab["streu"][k]) for k in ("bp", "rp")):
        aus.update({"drei_farben": "nicht_pruefbar", "klasse": "nicht_pruefbar",
                    "bp_zu_rp": np.nan, "z_grau": np.nan, "z_staub": np.nan,
                    "staub_moeglich": False})
        return aus
    a = {k: r * np.log(werte[k][beide]).mean() for k in ("bp", "rp")}
    e = {k: tab["streu"][k] / np.sqrt(nb) for k in ("bp", "rp")}
    sichtbar = all(a[k] / e[k] >= SICHTBAR_SIGMA for k in ("bp", "rp"))
    aus["drei_farben"] = "ja" if sichtbar else "nein"
    aus.update(_farbvergleich(a["bp"], e["bp"], a["rp"], e["rp"]))
    if not sichtbar:
        aus["klasse"] = "unentschieden"
    return aus


# --- Z3: stetiger Trend -----------------------------------------------------
def _gerade(t, y):
    """Gerade durch die Punkte; gibt Steigung und ihren Fehler zurueck."""
    tm = t - t.mean()
    s = (tm * (y - y.mean())).sum() / (tm ** 2).sum()
    rest = y - y.mean() - s * tm
    fehler = np.sqrt((rest ** 2).sum() / (len(t) - 2) / (tm ** 2).sum())
    return s, fehler, rest


def trend(z, rel, maske=None, besuche_min=TREND_BESUCHE_MIN):
    """Trend eines Kanals in Anteil pro Jahr (-0.005 = 0,5 % dunkler pro Jahr).

    maske: Besuche, die NICHT mitzaehlen (zum Beispiel gefundene Ereignisse).
    Einzelne Ausreisser (mehr als 5-fache Schwankung um die Gerade) werden in
    zwei Durchgaengen entfernt. Zusaetzlich: Trend der ersten und der zweiten
    Haelfte der Messzeit, um einen stetigen Verlauf von einer Stufe zu trennen.
    """
    gut = np.isfinite(rel)
    if maske is not None:
        gut &= ~np.asarray(maske, bool)
    t, y = np.asarray(z)[gut] / JAHR, np.asarray(rel)[gut]
    leer = {"steigung": np.nan, "fehler": np.nan, "n": int(gut.sum()),
            "spanne": (t.max() - t.min()) * JAHR if len(t) else 0.0,
            "haelfte1": np.nan, "haelfte2": np.nan, "rest": np.nan}
    if len(t) < besuche_min or leer["spanne"] < TREND_SPANNE_MIN:
        return leer
    for _ in range(2):
        s, e, rest = _gerade(t, y)
        sig = 1.4826 * np.median(np.abs(rest - np.median(rest)))
        behalten = np.abs(rest) <= 5 * max(sig, 1e-6)
        if behalten.all() or behalten.sum() < besuche_min:
            break
        t, y = t[behalten], y[behalten]
    s, e, rest = _gerade(t, y)
    mitte = 0.5 * (t.min() + t.max())
    h = []
    for teil in (t < mitte, t >= mitte):
        h.append(_gerade(t[teil], y[teil])[0] if teil.sum() >= 8 else np.nan)
    return {"steigung": s, "fehler": e, "n": len(t), "spanne": (t.max() - t.min()) * JAHR,
            "haelfte1": h[0], "haelfte2": h[1],
            "rest": 1.4826 * np.median(np.abs(rest - np.median(rest)))}


def verblassen(tab, ereignisse=()):
    """Z3: Trend in allen drei Kanaelen. Besuche gefundener Ereignisse zaehlen
    nicht mit, damit eine einzelne Verdunkelung keinen Trend vortaeuscht."""
    maske = np.zeros(len(tab["z"]), bool)
    for e in ereignisse:
        maske[e["i"]:e["j"] + 1] = True
    aus = {}
    for k in KANAELE:
        mindest = TREND_BESUCHE_MIN if k == "g" else TREND_FARBBESUCHE_MIN
        for name, wert in trend(tab["z"], tab[k], maske, mindest).items():
            aus[f"{k}_{name}"] = wert
    s = aus["g_steigung"]
    aus["gesamt"] = s * aus["g_spanne"] / JAHR if np.isfinite(s) else np.nan
    aus["stetig"] = bool(np.isfinite(s) and np.sign(aus["g_haelfte1"]) == np.sign(s)
                         and np.sign(aus["g_haelfte2"]) == np.sign(s))
    farbig = all(np.isfinite(aus[k + "_steigung"]) for k in ("bp", "rp"))
    if not np.isfinite(s) or not farbig:
        aus.update({"drei_farben": "nicht_pruefbar", "klasse": "nicht_pruefbar",
                    "bp_zu_rp": np.nan, "z_grau": np.nan, "z_staub": np.nan,
                    "staub_moeglich": False})
        return aus
    r = np.sign(s)
    gleich = all(r * aus[k + "_steigung"] / aus[k + "_fehler"] >= TREND_FARBE_SIGMA
                 for k in ("bp", "rp"))
    aus["drei_farben"] = "ja" if gleich else "nein"
    aus.update(_farbvergleich(r * aus["bp_steigung"], aus["bp_fehler"],
                              r * aus["rp_steigung"], aus["rp_fehler"]))
    if not gleich:
        aus["klasse"] = "unentschieden"
    return aus


def eiche_trends(tabelle, helligkeit="phot_g_mean_mag"):
    """Zieht von jedem Trend den typischen Trend gleich heller Sterne ab.

    Grund: Wenn Gaias Eichung ueber die Jahre leicht wandert, zeigen ALLE
    Sterne aehnlicher Helligkeit denselben Scheintrend. Den messen wir als
    Median je Helligkeitsstufe (1 Groessenklasse breit) und ziehen ihn ab.
    Die Streuung der uebrigen Trends (robust) ist das Mass dafuer, was
    'normal' ist. Neue Spalten: g_steigung_korr, pop_streu, pop_sigma.
    """
    t = tabelle.copy()
    stufe = np.floor(t[helligkeit])
    t["g_steigung_korr"] = np.nan
    t["pop_streu"] = np.nan
    for _, idx in t.groupby(stufe).groups.items():
        w = t.loc[idx, "g_steigung"].dropna()
        if len(w) < 20:              # zu wenige Sterne: keine eigene Eichung
            w = t["g_steigung"].dropna()
        med = w.median()
        t.loc[idx, "g_steigung_korr"] = t.loc[idx, "g_steigung"] - med
        t.loc[idx, "pop_streu"] = 1.4826 * (w - med).abs().median()
    t["pop_sigma"] = t["g_steigung_korr"] / t["pop_streu"]
    return t


def trendkandidat(zeile):
    """Die Kandidatenregel des Zusatzplans fuer Z3 (gilt fuer beide Richtungen;
    'Verblasser' sind die mit negativem Trend). Sterne, bei denen BP und RP
    nicht pruefbar sind, bleiben Kandidaten und werden so gekennzeichnet."""
    s = zeile["g_steigung_korr"]
    return bool(np.isfinite(s)
                and abs(s) >= TREND_MIN
                and abs(zeile["g_steigung"]) >= TREND_SIGMA * zeile["g_fehler"]
                and abs(zeile["pop_sigma"]) >= TREND_POP_SIGMA
                and zeile["g_rest"] <= TREND_REST_MAX
                and zeile["stetig"]
                and zeile["drei_farben"] != "nein")


# --- alles fuer einen Stern -------------------------------------------------
def untersuche_stern(messungen):
    """Wendet Z1 bis Z3 auf einen Stern an. Gibt (zeile, ereignisse) zurueck:
    zeile = Kennzahlen und Trend, ereignisse = Liste mit Farbe je Ereignis."""
    tab = besuchstabelle(messungen)
    zeile = {"besuche": len(tab["z"]), "streu": tab["streu"]["g"]}
    if len(tab["z"]) == 0:
        return zeile, []
    dunkel, info = finde_ereignisse(tab["z"], tab["g"], -1)
    hell, _ = finde_ereignisse(tab["z"], tab["g"], +1)
    zeile["zu_unruhig"] = info["zu_unruhig"]
    zeile["verdunkelungen"], zeile["aufhellungen"] = len(dunkel), len(hell)
    ereignisse = []
    for e in dunkel + hell:
        ereignisse.append({**{k: v for k, v in e.items() if k not in ("i", "j")},
                           **farbe(tab, e)})
    zeile.update(verblassen(tab, dunkel + hell))
    return zeile, ereignisse
