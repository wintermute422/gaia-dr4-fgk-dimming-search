"""Filterschritte 1 bis 4 des Analyseplans fuer die Kandidaten der eigentlichen
Laeufe (19. Dezember 2026), und Hilfen fuer Schritt 5 (Gegenprobe mit TESS).

Voraussetzung: zusatz_lauf.py und zusatz2_lauf.py sind gelaufen (../ergebnisse/).

  python kandidaten_pruefung.py --laden   holt die Gaia-Eintraege der Kandidaten
                                          (Doppelsterne, Veraenderliche) nach
                                          ../ergebnisse/gaia_eintraege/
  python kandidaten_pruefung.py           wendet die Filter an und schreibt
                                          ../ergebnisse/kandidaten_*.csv

Wie die Schritte umgesetzt sind (festgehalten am 19. Dezember 2026):
  Regel      Ereignis der Hauptsuche (dunkel) bzw. von Z1 (hell), drei Farben
             "ja" oder "nicht_pruefbar" (Zusatzplan, Z2).
  Schritt 1  Messungen mit Warnhinweisen: schon durch reinigung.py. Dazu:
             Gaia-Nachbar naeher als 5 Bogensekunden (daten/nachbarn_gaia.csv),
             woertlich nach Plan, auch wenn der Nachbar sehr schwach ist.
  Schritt 2  Doppelsterne: Eintrag in einer der DR4-Tabellen nss_two_body_orbit,
             nss_acceleration_astro, nss_non_linear_spectro, nss_resolved_pair,
             nss_multiple_orbits, nss_multiplicity, rvs_two_body_orbit.
             Veraenderliche: vari_eclipsing_binary oder Gaia-Klasse ungleich
             SOLARLIKE. Die Klasse SOLARLIKE und die Liste der Flecken-Rotation
             werden NICHT aussortiert, sondern gekennzeichnet: sie stammen aus
             denselben Messreihen und wuerden ein Drittel der Stichprobe treffen.
             (SIMBAD war am 19. Dezember nicht erreichbar; dieser Abgleich fehlt.)
  Schritt 3  Regelmaessige Wiederkehr: von Hand und mit TESS (siehe Laborbuch).
  Schritt 4  Infrarot-Ueberschuss nach infrarot.py (Zusatzplan 2, C).
"""
import io
import json
import os
import sys
import time
import urllib.parse
import numpy as np
import pandas as pd
import requests

ERG = "../ergebnisse"
EINTRAEGE = ERG + "/gaia_eintraege"
GAIA_TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
DOPPEL = ["nss_two_body_orbit", "nss_acceleration_astro", "nss_non_linear_spectro", "nss_resolved_pair",
          "nss_multiple_orbits", "nss_multiplicity", "rvs_two_body_orbit"]
WEITERE = ["vari_classifier_result", "vari_eclipsing_binary", "vari_flaring_star", "vari_short_timescale",
           "vari_microlensing", "vari_yso", "vari_rad_vel_statistics", "spurious_signal", "science_alerts",
           "gaia_exoplanet_candidates", "optical_pair"]
NAH = 5.0


def _tap(adql, timeout=300):
    for versuch in range(3):
        r = requests.post(GAIA_TAP, data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql}, timeout=timeout)
        if r.status_code == 200 and not r.text.lstrip().startswith("<"):
            return pd.read_csv(io.StringIO(r.text))
        time.sleep(5)
    raise RuntimeError(f"Archiv antwortet mit {r.status_code}")


def kandidaten():
    """Alle Ereignisse, die die Regel erfuellen, und die Trendkandidaten."""
    s = pd.read_csv(ERG + "/zusatz_sterne.csv")
    e = pd.read_csv(ERG + "/zusatz_ereignisse.csv")
    e = e[e.source_id.isin(s[s.brauchbar].source_id) & (e.drei_farben != "nein")]
    return e, pd.read_csv(ERG + "/zusatz_trends.csv")


def laden():
    e, t = kandidaten()
    ids = ",".join(str(i) for i in sorted(set(e.source_id) | set(t.source_id)))
    os.makedirs(EINTRAEGE, exist_ok=True)
    g = _tap("SELECT source_id, ra, dec, pm, ruwe, phot_variable_best_class, ipd_frac_multi_peak, radial_velocity, "
             "radial_velocity_error, rv_nb_transits, teff, logg, mh, vbroad, fraction_double_lined "
             f"FROM gaiadr4.gaia_source WHERE source_id IN ({ids})")
    g.to_csv(EINTRAEGE + "/gaia_source.csv", index=False)
    for name in DOPPEL + WEITERE:
        try:
            x = _tap(f"SELECT * FROM gaiadr4.{name} WHERE source_id IN ({ids})")
            x.to_csv(f"{EINTRAEGE}/{name}.csv", index=False)
            print(name, len(x), "Zeilen,", x.source_id.nunique(), "Sterne")
        except Exception as fehler:
            print(name, "nicht abfragbar:", fehler)


def _kennzeichen(t):
    nb = pd.read_csv("../daten/nachbarn_gaia.csv")
    nah = nb[nb.abstand < NAH].groupby("source_id").agg(nachbar_abstand=("abstand", "min"), nachbar_licht=("anteil", "sum"))
    t = t.join(nah, on="source_id")
    t["schritt1_nachbar"] = t.nachbar_abstand.notna()
    doppel = set()
    for name in DOPPEL:
        doppel |= set(pd.read_csv(f"{EINTRAEGE}/{name}.csv").source_id)
    g = pd.read_csv(EINTRAEGE + "/gaia_source.csv")
    t = t.merge(g[["source_id", "ra", "dec", "ruwe", "phot_variable_best_class", "radial_velocity_error", "rv_nb_transits", "teff"]],
                on="source_id", how="left")
    ecl = set(pd.read_csv(EINTRAEGE + "/vari_eclipsing_binary.csv").source_id)
    t["doppelstern"] = t.source_id.isin(doppel)
    t["veraenderlich"] = t.source_id.isin(ecl) | (t.phot_variable_best_class.notna() & (t.phot_variable_best_class != "SOLARLIKE"))
    t["schritt2"] = t.doppelstern | t.veraenderlich
    rot = pd.read_csv("../daten/rotation_dr4.csv")
    t["gaia_solarlike"] = t.phot_variable_best_class == "SOLARLIKE"
    t["gaia_flecken_rotation"] = t.source_id.isin(rot.source_id)
    ir = pd.read_csv(ERG + "/zusatz2_sterne.csv")[["source_id", "infrarot"]]
    t = t.merge(ir, on="source_id", how="left")
    t["schritt4_infrarot"] = t.infrarot == "ueberschuss"
    t["bleibt_nach_1_bis_4"] = ~(t.schritt1_nachbar | t.schritt2 | t.schritt4_infrarot)
    return t


def filtern():
    e, tr = kandidaten()
    e2 = pd.read_csv(ERG + "/zusatz2_ereignisse.csv")[["source_id", "beginn", "nachbar"]]
    e = e.merge(e2, on=["source_id", "beginn"], how="left").rename(columns={"nachbar": "nachbar_kontrolle"})
    for r, name in ((-1, "verdunkelungen"), (1, "aufhellungen")):
        t = _kennzeichen(e[e.richtung == r].copy())
        t.to_csv(f"{ERG}/kandidaten_{name}.csv", index=False)
        st = t.drop_duplicates("source_id")
        n1 = st[~st.schritt1_nachbar]
        n2 = n1[~n1.schritt2]
        n4 = n2[~n2.schritt4_infrarot]
        print(f"{name}: Regel erfuellt {len(st)} Sterne ({len(t)} Ereignisse); nach Schritt 1 {len(n1)}; nach Schritt 2 {len(n2)}; "
              f"nach Schritt 4 {len(n4)}; davon Gaia-Klasse SOLARLIKE {int(n4.gaia_solarlike.sum())}, "
              f"Flecken-Rotation gelistet {int(n4.gaia_flecken_rotation.sum())}")
    t = _kennzeichen(tr.copy())
    t.to_csv(ERG + "/kandidaten_trends.csv", index=False)
    b = t[t.bleibt_nach_1_bis_4]
    print(f"trends: Regel erfuellt {len(t)}; nach Schritt 1 {int((~t.schritt1_nachbar).sum())}; nach Schritt 1, 2 und 4 {len(b)}: "
          f"dunkler {int((b.g_steigung_korr < 0).sum())}, heller {int((b.g_steigung_korr > 0).sum())}; "
          f"SOLARLIKE {int(b.gaia_solarlike.sum())}, Flecken-Rotation gelistet {int(b.gaia_flecken_rotation.sum())}")


# --- Schritt 5: Gegenprobe mit TESS (Archiv MAST) ---------------------------
MAST = "https://mast.stsci.edu/api/v0/invoke"


def _mast(dienst, parameter):
    anfrage = {"service": dienst, "params": parameter, "format": "json", "pagesize": 2000, "page": 1}
    r = requests.post(MAST, data="request=" + urllib.parse.quote(json.dumps(anfrage)),
                      headers={"Content-type": "application/x-www-form-urlencoded", "Accept": "text/plain"}, timeout=120)
    return r.json()["data"]


def tess(ra, dec, source_id, ziel="../daten/tess"):
    """Laedt die TESS-Lichtkurven eines Sterns (je Sektor die beste Quelle:
    SPOC 2 Minuten, sonst TESS-SPOC, sonst QLP). Braucht das Paket astropy.
    Rueckgabe: TIC-Nummer und Liste (sektor, quelle, zeit, relative_helligkeit)."""
    from astropy.io import fits
    os.makedirs(ziel, exist_ok=True)
    t = _mast("Mast.Catalogs.Tic.Cone", {"ra": ra, "dec": dec, "radius": 0.006})
    t = [x for x in t if str(x.get("GAIA")) == str(source_id)] or sorted(t, key=lambda x: x["Tmag"] or 99)[:1]
    if not t:
        return None, []
    tic = str(t[0]["ID"])
    o = _mast("Mast.Caom.Filtered.Position", {
        "columns": "obsid,obs_collection,provenance_name,target_name,sequence_number,t_exptime",
        "filters": [{"paramName": "obs_collection", "values": ["TESS", "HLSP"]},
                    {"paramName": "dataproduct_type", "values": ["timeseries"]}],
        "position": f"{ra}, {dec}, 0.003"})
    rang = {"SPOC": 0, "TESS-SPOC": 1, "QLP": 2}
    beste = {}
    for x in o:
        if str(x["target_name"]).lstrip("0") != tic or x["provenance_name"] not in rang:
            continue
        s = x["sequence_number"]
        if s not in beste or rang[x["provenance_name"]] < rang[beste[s]["provenance_name"]]:
            beste[s] = x
    kurven = []
    for s, x in sorted(beste.items()):
        p = [y for y in _mast("Mast.Caom.Products", {"obsid": x["obsid"]})
             if y["productFilename"].endswith(("_lc.fits", "_llc.fits")) and "fast" not in y["productFilename"]]
        if not p:
            continue
        datei = f"{ziel}/{p[0]['productFilename']}"
        if not os.path.exists(datei):
            r = requests.get("https://mast.stsci.edu/api/v0.1/Download/file", params={"uri": p[0]["dataURI"]}, timeout=300)
            open(datei, "wb").write(r.content)
        d = fits.open(datei)[1].data
        f = d[next(k for k in ("PDCSAP_FLUX", "KSPSAP_FLUX", "DET_FLUX", "SAP_FLUX") if k in d.names)]   # bereinigte Spalte, wenn vorhanden
        gut = (d["QUALITY"] == 0) & np.isfinite(d["TIME"]) & np.isfinite(f)
        kurven.append((s, x["provenance_name"], d["TIME"][gut], f[gut] / np.nanmedian(f[gut])))
    return tic, kurven


if __name__ == "__main__":
    if "--laden" in sys.argv:
        laden()
    else:
        filtern()
