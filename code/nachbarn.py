"""Zusatz A: Nachbar-Kontrolle (Zusatzplan 2).

Idee: Zwei Sterne der Stichprobe, die am Himmel weniger als 0,7 Grad
auseinanderstehen, laufen oft im selben Durchgang durch dasselbe der beiden
Gaia-Teleskope, innerhalb einer Minute. Was beide im selben Durchgang
gemeinsam zeigen, kann nicht von einem der Sterne stammen. Es ist ein
Messeffekt (Eichung, Lage des Satelliten, Streulicht).

Drei Auswertungen:
  1. gleichlauf()    Wie stark laufen die Abweichungen gleichzeitig gemessener
                     Nachbarn gemeinsam? (Anteil der Schwankung, der vom
                     Instrument kommt.)
  2. ausreisser()    Ist ein Nachbar haeufiger Ausreisser, wenn der Stern im
                     selben Durchgang Ausreisser ist?
  3. pruefe_ereignis() Fuer jedes gefundene Ereignis: Zeigen die Nachbarn in
                     denselben Durchgaengen dasselbe?
"""
import numpy as np
import pandas as pd
from scipy.spatial import cKDTree

ABSTAND_MIN = 10.0        # Bogensekunden: darunter stoeren sich die Bilder gegenseitig
ABSTAND_MAX = 2520.0      # Bogensekunden = 0,7 Grad, Breite des Gesichtsfelds
GLEICHZEITIG = 60.0       # Sekunden: Messungen im selben Durchgang
AUSREISSER_SIGMA = 3.0    # Ausreisser fuer Auswertung 2
GEMEINSAM_SIGMA = 3.0     # Auswertung 3: Nachbarn weichen im Mittel mit 3-fachem Fehler in dieselbe Richtung ab
GEMEINSAM_ANTEIL = 0.5    # und um mindestens die Haelfte der Staerke des Ereignisses
DECKEL = 5.0              # Abweichungen werden fuer den Gleichlauf bei 5 Sigma gekappt


def teleskop_und_reihe(transit_id):
    """Liest aus der Kennnummer eines Durchgangs, welches der beiden Teleskope
    (0 oder 1) und welche der sieben Detektorreihen (1 bis 7) gemessen hat.
    Geprueft an den Probesternen: 106,5 Minuten spaeter misst immer das andere
    Teleskop, die Reihen 1 bis 7 kommen gleich haeufig vor."""
    t = np.asarray(transit_id).astype(np.int64)
    return (t >> 15) & 3, (t >> 12) & 7


def paare(stichprobe):
    """Alle Paare von Sternen der Stichprobe mit Abstand zwischen ABSTAND_MIN
    und ABSTAND_MAX. Ob die beiden raeumlich zusammengehoeren, spielt keine
    Rolle: Es zaehlt nur, dass sie gemeinsam gemessen werden."""
    ra, de = np.radians(stichprobe.ra.values), np.radians(stichprobe.dec.values)
    u = np.c_[np.cos(de) * np.cos(ra), np.cos(de) * np.sin(ra), np.sin(de)]
    p = cKDTree(u).query_pairs(2 * np.sin(np.radians(ABSTAND_MAX / 3600) / 2), output_type="ndarray")
    sep = np.degrees(2 * np.arcsin(np.linalg.norm(u[p[:, 0]] - u[p[:, 1]], axis=1) / 2)) * 3600
    ids = stichprobe.source_id.values
    t = pd.DataFrame({"a": ids[p[:, 0]], "b": ids[p[:, 1]], "abstand": sep})
    return t[t.abstand >= ABSTAND_MIN].reset_index(drop=True)


def einzelmessungen(messungen_bereinigt, source_id):
    """Macht aus den bereinigten Messungen eines Sterns eine schlanke Tabelle:
    Zeit, Abweichung vom Normalwert (rel), Abweichung in Vielfachen der
    ueblichen Schwankung (z), Teleskop, Detektorreihe."""
    d = messungen_bereinigt.dropna(subset=["g_obs_time", "g_flux"])
    if len(d) < 10:
        return None
    rel = d.g_flux.values / np.median(d.g_flux.values) - 1.0
    streu = 1.4826 * np.median(np.abs(rel))
    tel, reihe = teleskop_und_reihe(d.transit_id.values)
    return pd.DataFrame({"source_id": source_id, "zeit": d.g_obs_time.values, "rel": rel,
                         "z": rel / streu if streu > 0 else np.nan, "teleskop": tel, "reihe": reihe})


def gleichzeitige(m, p):
    """Sucht fuer jedes Paar die Messungen im selben Durchgang.
    m: Tabelle aller Einzelmessungen (einzelmessungen() aller Sterne).
    Ergebnis: eine Zeile je gemeinsamem Durchgang mit den Abweichungen beider."""
    gruppen = {sid: g.sort_values("zeit") for sid, g in m.groupby("source_id")}
    teile = []
    for a, b, sep in zip(p.a.values, p.b.values, p.abstand.values):
        if a not in gruppen or b not in gruppen:
            continue
        x, y = gruppen[a], gruppen[b]
        ty = y.zeit.values
        i = np.clip(np.searchsorted(ty, x.zeit.values), 1, len(ty) - 1)
        i = np.where(np.abs(x.zeit.values - ty[i - 1]) < np.abs(x.zeit.values - ty[i]), i - 1, i)
        nah = np.abs(x.zeit.values - ty[i]) * 86400 < GLEICHZEITIG
        if nah.any():
            teile.append(pd.DataFrame({"a": a, "b": b, "abstand": sep, "zeit": x.zeit.values[nah],
                                       "z_a": x.z.values[nah], "z_b": y.z.values[i[nah]],
                                       "rel_a": x.rel.values[nah], "rel_b": y.rel.values[i[nah]],
                                       "gleiche_reihe": x.reihe.values[nah] == y.reihe.values[i[nah]]}))
    spalten = ["a", "b", "abstand", "zeit", "z_a", "z_b", "rel_a", "rel_b", "gleiche_reihe"]
    return pd.concat(teile, ignore_index=True) if teile else pd.DataFrame(columns=spalten)


def gleichlauf(g):
    """Auswertung 1: Korrelation der gleichzeitigen Abweichungen (gekappt bei
    DECKEL Sigma, damit einzelne Ausreisser sie nicht bestimmen). 0 = die
    Sterne schwanken unabhaengig, 1 = alles ist gemeinsam."""
    g = g.dropna(subset=["z_a", "z_b"])
    if len(g) < 20:
        return {"durchgaenge": len(g), "gleichlauf": np.nan, "fehler": np.nan}
    a, b = np.clip(g.z_a, -DECKEL, DECKEL), np.clip(g.z_b, -DECKEL, DECKEL)
    r = float(np.corrcoef(a, b)[0, 1])
    return {"durchgaenge": len(g), "gleichlauf": r, "fehler": float((1 - r ** 2) / np.sqrt(len(g) - 1))}


def ausreisser(g):
    """Auswertung 2: Wie oft ist B ein dunkler (heller) Ausreisser, wenn A im
    selben Durchgang einer ist, verglichen mit der Grundrate."""
    aus = {}
    for name, r in (("dunkel", -1), ("hell", +1)):
        a, b = r * g.z_a > AUSREISSER_SIGMA, r * g.z_b > AUSREISSER_SIGMA
        aus[name] = {"a": int(a.sum()), "beide": int((a & b).sum()),
                     "grundrate": float(b.mean()) if len(g) else np.nan,
                     "erwartet_beide": float(a.sum() * b.mean()) if len(g) else np.nan}
    return aus


def pruefe_ereignis(m_nachbarn, zeiten_stern, richtung, staerke):
    """Auswertung 3: Zeigen die Nachbarn in den Durchgaengen eines Ereignisses
    dasselbe?

    m_nachbarn:   Einzelmessungen aller Nachbarn des Sterns
    zeiten_stern: Zeiten der Einzelmessungen des Sterns waehrend des Ereignisses
    richtung:     -1 Verdunkelung, +1 Aufhellung
    staerke:      mittlere Abweichung des Sterns im Ereignis (positiv gezaehlt)

    Ergebnis 'gemeinsam': die Nachbarn weichen im Mittel in dieselbe Richtung
    ab, mit mindestens GEMEINSAM_SIGMA-fachem Fehler und mindestens
    GEMEINSAM_ANTEIL der Staerke des Ereignisses. 'nicht_pruefbar': kein
    Nachbar wurde in diesen Durchgaengen gemessen."""
    if m_nachbarn is None or len(m_nachbarn) == 0:
        return {"nachbar": "nicht_pruefbar", "nachbar_n": 0, "nachbar_rel": np.nan, "nachbar_sigma": np.nan}
    tn = m_nachbarn.zeit.values
    drin = np.zeros(len(tn), bool)
    for t in zeiten_stern:
        drin |= np.abs(tn - t) * 86400 < GLEICHZEITIG
    x = m_nachbarn[drin]
    if len(x) == 0:
        return {"nachbar": "nicht_pruefbar", "nachbar_n": 0, "nachbar_rel": np.nan, "nachbar_sigma": np.nan}
    mittel = richtung * x.rel.mean()
    sigma = richtung * x.z.sum() / np.sqrt(len(x))
    gemeinsam = sigma >= GEMEINSAM_SIGMA and mittel >= GEMEINSAM_ANTEIL * staerke
    return {"nachbar": "gemeinsam" if gemeinsam else "allein", "nachbar_n": int(len(x)),
            "nachbar_rel": float(mittel), "nachbar_sigma": float(sigma)}
