"""Zusatz D: Pruefpaket fuer einen einzelnen Kandidaten (Zusatzplan 2).

Wird erst benutzt, wenn die Suche gelaufen ist und ein Stern die Filter 1 bis 4
des Analyseplans ueberstanden hat. Es ergaenzt Schritt 5 (Gegenprobe) um vier
Fragen, die sich mit freien Archivdaten beantworten lassen:

  umgebung()   Steht ein anderer Stern in der Naehe? Fuehrt Gaia den Stern als
               Doppelstern, als veraenderlich, mit Verdacht auf Scheinsignale?
  neowise()    Infrarot-Helligkeit 2014 bis 2024 (Satellit NEOWISE, Kanaele
               W1 = 3,4 und W2 = 4,6 Mikrometer). Frischer warmer Staub leuchtet
               dort auf, waehrend der Stern im sichtbaren Licht dunkler wird.
  gaia_produkte()  Liste der weiteren DR4-Zeitreihen des Sterns (Einzelspektren,
               Einzelpositionen, Einzelgeschwindigkeiten) und Abruf.
  infrarot_im_ereignis()  Vergleicht NEOWISE waehrend und ausserhalb eines
               Ereignisses.

Aufruf zum Ausprobieren (Tabbys Stern, gehoert nicht zur Stichprobe):
  python pruefpaket.py
"""
import io
import numpy as np
import pandas as pd
import requests

GAIA_TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
GAIA_LISTE = "https://gea.esac.esa.int/data-server/datalink/links"
GAIA_DATEN = "https://gea.esac.esa.int/data-server/data"
IRSA_TAP = "https://irsa.ipac.caltech.edu/TAP/sync"
NACHBAR_RADIUS = 10.0     # Bogensekunden
MJD_2010 = 55197.0        # Gaia zaehlt Tage seit 1.1.2010 (genauer: JD 2455197,5)
W1_HELL, W2_HELL = 8.0, 7.0   # heller als das: NEOWISE ueberbelichtet, nur eingeschraenkt brauchbar

def _tap(url, adql, timeout=300):
    r = requests.post(url, data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql}, timeout=timeout)
    r.raise_for_status()
    if r.text.lstrip().startswith("<"):
        raise RuntimeError("Archiv lieferte keine Tabelle: " + r.text[:200])
    return pd.read_csv(io.StringIO(r.text))

def stern(source_id):
    return _tap(GAIA_TAP, f"""SELECT source_id, ra, dec, ref_epoch, pmra, pmdec, parallax, phot_g_mean_mag, bp_rp, ruwe,
                              phot_variable_flag FROM gaiadr4.gaia_source WHERE source_id = {int(source_id)}""").iloc[0]

def umgebung(source_id):
    """Nachbarn im Umkreis von 10 Bogensekunden und Eintraege des Sterns in den
    DR4-Tabellen zu Doppelsternen, Veraenderlichen und Scheinsignalen."""
    s = stern(source_id)
    nah = _tap(GAIA_TAP, f"""SELECT source_id, phot_g_mean_mag, parallax, pmra, pmdec,
        DISTANCE(POINT({s.ra}, {s.dec}), POINT(ra, dec)) * 3600 AS abstand
        FROM gaiadr4.gaia_source WHERE 1 = CONTAINS(POINT(ra, dec), CIRCLE({s.ra}, {s.dec}, {NACHBAR_RADIUS / 3600}))
        AND source_id <> {int(source_id)} ORDER BY abstand""")
    nah["anteil_am_licht"] = 10 ** (-0.4 * (nah.phot_g_mean_mag - s.phot_g_mean_mag))
    tabellen = {}
    for name in ("nss_two_body_orbit", "nss_acceleration_astro", "nss_non_linear_spectro", "nss_resolved_pair",
                 "vari_eclipsing_binary", "vari_flaring_star", "vari_planetary_transit", "vari_microlensing",
                 "spurious_signal"):
        try:
            tabellen[name] = int(_tap(GAIA_TAP, f"SELECT COUNT(*) AS n FROM gaiadr4.{name} WHERE source_id = {int(source_id)}").n[0])
        except Exception as fehler:          # Tabelle heisst anders oder Archiv gestoert
            tabellen[name] = f"nicht abfragbar ({type(fehler).__name__})"
    return {"stern": s, "nachbarn": nah, "tabellen": tabellen}

def neowise(source_id, s=None):
    """Alle NEOWISE-Einzelaufnahmen des Sterns, zu Besuchen zusammengefasst
    (WISE kommt alle sechs Monate fuer ein bis zwei Tage vorbei).

    Der Stern wandert; gesucht wird deshalb in einem Kreis, der seine Bahn von
    2014 bis 2024 abdeckt, und jede Aufnahme muss naeher als 3 Bogensekunden
    an der fuer diesen Tag berechneten Position liegen."""
    s = stern(source_id) if s is None else s
    pm = float(np.hypot(s.pmra, s.pmdec)) / 1000.0
    radius = (3.0 + 4.0 * pm) / 3600.0
    dt0 = 2019.0 - s.ref_epoch
    ra0 = s.ra + dt0 * s.pmra / 3.6e6 / np.cos(np.radians(s.dec))
    de0 = s.dec + dt0 * s.pmdec / 3.6e6
    t = _tap(IRSA_TAP, f"""SELECT ra, dec, mjd, w1mpro, w1sigmpro, w2mpro, w2sigmpro, w1rchi2, w2rchi2,
        qual_frame, qi_fact, saa_sep, moon_masked, cc_flags FROM neowiser_p1bs_psd
        WHERE CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra0}, {de0}, {radius})) = 1""")
    jahr = 2000.0 + (t.mjd - 51544.5) / 365.25
    ra_soll = s.ra + (jahr - s.ref_epoch) * s.pmra / 3.6e6 / np.cos(np.radians(s.dec))
    de_soll = s.dec + (jahr - s.ref_epoch) * s.pmdec / 3.6e6
    ab = 3600 * np.hypot((t.ra - ra_soll) * np.cos(np.radians(s.dec)), t.dec - de_soll)
    gut = (ab < 3.0) & (t.qual_frame > 0) & (t.qi_fact > 0) & (t.saa_sep > 5) & (t.moon_masked.astype(str).str.zfill(2).str[:2] == "00")
    t = t.assign(zeit=t.mjd - MJD_2010)[gut].sort_values("zeit")      # Zeit wie bei Gaia: Tage seit 2010
    t["besuch"] = np.concatenate([[0], np.cumsum(np.diff(t.zeit.values) > 30)]) if len(t) else []
    zeilen = []
    for _, b in t.groupby("besuch"):
        z = {"zeit": b.zeit.mean(), "aufnahmen": len(b)}
        for k in ("w1", "w2"):
            m = b[k + "mpro"].dropna()
            z[k] = m.median() if len(m) >= 3 else np.nan
            z[k + "_fehler"] = 1.2533 * 1.4826 * (m - m.median()).abs().median() / np.sqrt(len(m)) if len(m) >= 3 else np.nan
        zeilen.append(z)
    besuche = pd.DataFrame(zeilen)
    hinweis = []
    if len(besuche) and besuche.w1.median() < W1_HELL:
        hinweis.append("W1 ueberbelichtet")
    if len(besuche) and besuche.w2.median() < W2_HELL:
        hinweis.append("W2 ueberbelichtet")
    return besuche, hinweis

def infrarot_im_ereignis(besuche, beginn, ende, rand=200.0):
    """Vergleicht die NEOWISE-Besuche waehrend eines Ereignisses (Beginn bis
    Ende, je 'rand' Tage davor und danach mitgezaehlt, weil WISE nur alle sechs
    Monate misst) mit allen uebrigen. Positiv = im Ereignis heller im Infrarot."""
    drin = (besuche.zeit >= beginn - rand) & (besuche.zeit <= ende + rand)
    aus = {"besuche_im_ereignis": int(drin.sum()), "besuche_sonst": int((~drin).sum())}
    for k in ("w1", "w2"):
        a, b = besuche.loc[drin, k].dropna(), besuche.loc[~drin, k].dropna()
        if len(a) == 0 or len(b) < 4:
            aus[k + "_heller"] = aus[k + "_sigma"] = np.nan
            continue
        streu = 1.4826 * (b - b.median()).abs().median()
        aus[k + "_heller"] = float(b.median() - a.mean())          # Groessenklassen
        aus[k + "_sigma"] = float(aus[k + "_heller"] / (streu * np.sqrt(1 / len(a) + 1.57 / len(b)))) if streu > 0 else np.nan
    return aus

def gaia_produkte(source_id, release="Gaia DR4", timeout=120):
    """Fragt das Gaia-Archiv, welche Zeitreihen es fuer den Stern anbietet
    (Helligkeiten, Einzelspektren BP/RP, Einzelspektren RVS, Einzelpositionen).
    Gibt die Liste zurueck, wie das Archiv sie liefert."""
    r = requests.get(GAIA_LISTE, params={"ID": f"{release} {int(source_id)}", "RESPONSEFORMAT": "csv"}, timeout=timeout)
    r.raise_for_status()
    if not r.text.strip():
        raise RuntimeError("Archiv lieferte eine leere Liste")
    return r.text

def gaia_abruf(source_id, art, release="Gaia DR4", timeout=600):
    """Laedt ein Produkt aus der Liste von gaia_produkte(); 'art' ist der dort
    genannte Name (bei den Helligkeiten: EPOCH_PHOTOMETRY)."""
    r = requests.post(GAIA_DATEN, data={"ID": f"{release} {int(source_id)}", "RETRIEVAL_TYPE": art,
                                         "DATA_STRUCTURE": "DATAMODEL_STANDARD", "FORMAT": "csv"}, timeout=timeout)
    if r.status_code != 200 or r.content.lstrip()[:1] == b"<":
        raise RuntimeError(f"Archiv antwortet mit {r.status_code}")
    return r.content

if __name__ == "__main__":
    TABBY = 2081900940499099136
    u = umgebung(TABBY)
    print("Tabbys Stern: G =", round(float(u["stern"].phot_g_mean_mag), 2))
    print("Nachbarn innerhalb 10 Bogensekunden:")
    print(u["nachbarn"][["abstand", "phot_g_mean_mag", "anteil_am_licht"]].round(4).to_string(index=False))
    print("Eintraege in DR4-Tabellen:", u["tabellen"])
    b, hinweis = neowise(TABBY, u["stern"])
    print(f"NEOWISE: {len(b)} Besuche, {int(b.aufnahmen.sum())} Aufnahmen", hinweis)
    print(b.round(3).to_string(index=False))
    # Verdunkelungen 2017/2018 (Gaia-Tage 2690 bis 3010): Infrarot waehrenddessen?
    print("Infrarot waehrend der Einbrueche 2017/18:", infrarot_im_ereignis(b, 2690, 3010, rand=0))
    try:
        print(gaia_produkte(TABBY)[:1500])
    except Exception as fehler:
        print("Gaia-Produktliste heute nicht abrufbar:", fehler)
