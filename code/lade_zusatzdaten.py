"""Laedt die Zusatzdaten fuer den Zusatzplan 2 (Nachbar-Kontrolle, Infrarot).

  1. Eigenbewegung aller Sterne der Stichprobe aus Gaia DR4
     -> ../daten/stichprobe_dr4_bewegung.csv
  2. Infrarot-Helligkeiten aus dem Katalog AllWISE (Satellit WISE, 2010),
     abgefragt bei IRSA -> ../daten/infrarot_allwise.csv
  3. Alle Gaia-Quellen (DR3-Kopie bei IRSA) im Umkreis von 10 Bogensekunden
     um jeden Stern der Stichprobe -> ../daten/nachbarn_gaia.csv
     (nur mit:  python lade_zusatzdaten.py --nachbarn)

Warum die Eigenbewegung noetig ist: Nahe Sterne wandern am Himmel, im Mittel
0,09 Bogensekunden pro Jahr. WISE hat 2010 gemessen, Gaia DR4 gibt die
Position fuer 2017,5 an. Vor dem Abgleich rechnen wir jede Position auf 2010,5
zurueck und suchen dort im Umkreis von 4 Bogensekunden.

Aufruf im Ordner code:  python lade_zusatzdaten.py
Es werden keine Messreihen gelesen und keine Sterne einzeln angesehen.
"""
import io
import time
import numpy as np
import pandas as pd
import requests

STICHPROBE = "../daten/stichprobe_dr4.csv"
BEWEGUNG = "../daten/stichprobe_dr4_bewegung.csv"
INFRAROT = "../daten/infrarot_allwise.csv"
GAIA_TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
IRSA_TAP = "https://irsa.ipac.caltech.edu/TAP/sync"
RADIUS = 4.0 / 3600.0      # Suchradius in Grad
WISE_EPOCHE = 2010.5
STAPEL = 2000

SPALTEN = ("designation, ra, dec, w1mpro, w1sigmpro, w2mpro, w2sigmpro, w3mpro, w3sigmpro, "
           "w4mpro, w4sigmpro, w1snr, w2snr, w3snr, w4snr, w1rchi2, w2rchi2, w3rchi2, w4rchi2, "
           "cc_flags, ext_flg, ph_qual, nb, na, j_m_2mass, h_m_2mass, k_m_2mass, k_msig_2mass")

def bewegung():
    """Eigenbewegung (pmra, pmdec in Millibogensekunden pro Jahr) fuer die
    Auswahl der Stichprobe. Dieselbe Auswahl wie in stichprobe.py."""
    q = """SELECT TOP 200000 source_id, ref_epoch, pmra, pmdec, radial_velocity
           FROM gaiadr4.gaia_source
           WHERE parallax >= 10 AND parallax_over_error > 20
             AND phot_g_mean_mag < 14 AND bp_rp BETWEEN 0.5 AND 1.5
             AND phot_g_mean_mag + 5*LOG10(parallax/100.0) BETWEEN 2.2*bp_rp+1.4 AND 2.2*bp_rp+4.6"""
    r = requests.post(GAIA_TAP, data={"REQUEST": "doQuery", "LANG": "ADQL",
                                      "FORMAT": "csv", "QUERY": q}, timeout=900)
    r.raise_for_status()
    t = pd.read_csv(io.StringIO(r.text))
    s = pd.read_csv(STICHPROBE)[["source_id"]].merge(t, on="source_id", how="left")
    s.to_csv(BEWEGUNG, index=False)
    return s

NACHBARN = "../daten/nachbarn_gaia.csv"
NACHBAR_RADIUS = 10.0 / 3600.0
DR3_EPOCHE = 2016.0

def nachbarn_gaia(s):
    """Alle Gaia-Quellen innerhalb von 10 Bogensekunden um jeden Stern der
    Stichprobe, mit Abstand und Helligkeit. 'anteil' ist das Licht des
    Nachbarn im Verhaeltnis zum Stern (0.01 = 1 Prozent).

    Benutzt wird die Kopie von Gaia DR3 bei IRSA: Das ESA-Archiv bricht die
    entsprechende Abfrage in DR4 nach 65 Sekunden ab (17. Dezember 2026), und
    fuer die Frage 'steht dort ein anderer Stern' genuegt DR3. Der Stern selbst
    wird daran erkannt, dass er naeher als 0,5 Bogensekunden an der auf 2016
    zurueckgerechneten Position liegt und fast gleich hell ist."""
    dt = DR3_EPOCHE - s.ref_epoch
    s = s.assign(dec10=s.dec + dt * s.pmdec / 3.6e6,
                 ra10=s.ra + dt * s.pmra / 3.6e6 / np.cos(np.radians(s.dec)))
    q = ("SELECT u.sid, g.source_id AS nachbar_id, g.ra AS n_ra, g.dec AS n_dec, g.phot_g_mean_mag AS nachbar_g "
         "FROM gaia_dr3_source g, TAP_UPLOAD.t u WHERE CONTAINS(POINT('ICRS',g.ra,g.dec),"
         f"CIRCLE('ICRS',u.ra,u.dec,{NACHBAR_RADIUS:.7f}))=1")
    teile = []
    for k in range(0, len(s), STAPEL):
        d = s.iloc[k:k + STAPEL]
        for versuch in range(4):
            try:
                r = requests.post(IRSA_TAP, data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv",
                                                  "QUERY": q, "UPLOAD": "t,param:t"},
                                  files={"t": ("t.xml", _votable(d), "application/x-votable+xml")}, timeout=300)
                if r.status_code == 200 and not r.text.lstrip().startswith("<"):
                    break
            except requests.RequestException:
                pass
            time.sleep(15)
        else:
            raise RuntimeError(f"IRSA antwortet nicht (Stapel ab {k})")
        teile.append(pd.read_csv(io.StringIO(r.text)))
        print(f"{min(k + STAPEL, len(s))} von {len(s)} Sternen abgefragt", flush=True)
    n = pd.concat(teile, ignore_index=True).rename(columns={"sid": "source_id"})
    n = n.merge(s[["source_id", "ra10", "dec10", "phot_g_mean_mag"]], on="source_id")
    n["abstand"] = 3600 * np.hypot((n.n_ra - n.ra10) * np.cos(np.radians(n.dec10)), n.n_dec - n.dec10)
    selbst = (n.abstand < 0.5) & ((n.nachbar_g - n.phot_g_mean_mag).abs() < 0.3)
    n = n[~selbst].assign(anteil=lambda x: 10 ** (-0.4 * (x.nachbar_g - x.phot_g_mean_mag)))
    n = n[["source_id", "nachbar_id", "abstand", "nachbar_g", "anteil"]].sort_values(["source_id", "abstand"])
    n.to_csv(NACHBARN, index=False)
    return n

def _votable(d):
    zeilen = "".join(f"<TR><TD>{i}</TD><TD>{r:.7f}</TD><TD>{c:.7f}</TD></TR>"
                     for i, r, c in zip(d.source_id, d.ra10, d.dec10))
    return ('<?xml version="1.0"?><VOTABLE version="1.3" xmlns="http://www.ivoa.net/xml/VOTable/v1.3">'
            '<RESOURCE><TABLE><FIELD name="sid" datatype="long"/>'
            '<FIELD name="ra" datatype="double" unit="deg"/><FIELD name="dec" datatype="double" unit="deg"/>'
            "<DATA><TABLEDATA>" + zeilen + "</TABLEDATA></DATA></TABLE></RESOURCE></VOTABLE>")

def infrarot(s):
    """Gleicht die Stichprobe in Stapeln mit AllWISE ab. Bei mehreren Treffern
    zaehlt der naechstgelegene."""
    dt = WISE_EPOCHE - s.ref_epoch
    s = s.assign(dec10=s.dec + dt * s.pmdec / 3.6e6,
                 ra10=s.ra + dt * s.pmra / 3.6e6 / np.cos(np.radians(s.dec)))
    q = ("SELECT u.sid, " + ", ".join("w." + k.strip() for k in SPALTEN.split(",")) +
         " FROM allwise_p3as_psd w, TAP_UPLOAD.t u WHERE CONTAINS(POINT('ICRS',w.ra,w.dec),"
         f"CIRCLE('ICRS',u.ra,u.dec,{RADIUS:.7f}))=1")
    teile = []
    for k in range(0, len(s), STAPEL):
        d = s.iloc[k:k + STAPEL]
        for versuch in range(4):
            try:
                r = requests.post(IRSA_TAP, data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv",
                                                  "QUERY": q, "UPLOAD": "t,param:t"},
                                  files={"t": ("t.xml", _votable(d), "application/x-votable+xml")}, timeout=300)
                if r.status_code == 200 and not r.text.lstrip().startswith("<"):
                    break
            except requests.RequestException:
                pass
            time.sleep(15)
        else:
            raise RuntimeError(f"IRSA antwortet nicht (Stapel ab {k})")
        teile.append(pd.read_csv(io.StringIO(r.text)))
        print(f"{min(k + STAPEL, len(s))} von {len(s)} Sternen abgeglichen", flush=True)
    w = pd.concat(teile, ignore_index=True).rename(columns={"sid": "source_id", "ra": "wise_ra", "dec": "wise_dec"})
    w = w.merge(s[["source_id", "ra10", "dec10"]], on="source_id")
    w["abstand"] = 3600 * np.hypot((w.wise_ra - w.ra10) * np.cos(np.radians(w.dec10)), w.wise_dec - w.dec10)
    w = w.sort_values("abstand").drop_duplicates("source_id").drop(columns=["ra10", "dec10"])
    w.sort_values("source_id").to_csv(INFRAROT, index=False)
    return w

if __name__ == "__main__":
    import sys
    if "--nachbarn" in sys.argv:
        n = nachbarn_gaia(pd.read_csv(STICHPROBE).merge(pd.read_csv(BEWEGUNG), on="source_id"))
        print(f"{len(n)} Nachbarn bei {n.source_id.nunique()} Sternen; mit mehr als 1 Prozent des Lichts: "
              f"{n[n.anteil > 0.01].source_id.nunique()} Sterne")
        sys.exit(0)
    b = bewegung()
    print(f"Eigenbewegung fuer {b.pmra.notna().sum()} von {len(b)} Sternen")
    s = pd.read_csv(STICHPROBE).merge(b, on="source_id")
    w = infrarot(s)
    print(f"AllWISE-Gegenstueck fuer {len(w)} von {len(s)} Sternen, mittlerer Abstand {w.abstand.median():.2f} Bogensekunden")
