"""Zugriff auf Gaia-Daten ueber einfache Web-Anfragen (nur 'requests').

  abfrage(adql)        -> Tabelle (pandas) aus dem Sternkatalog
  messreihe(source_id) -> Helligkeitsmessungen eines Sterns ueber die Zeit

QUELLE waehlt das Archiv:
  "irsa" : Kopie von Gaia DR3 bei IRSA (Caltech). Laeuft heute.
  "esa"  : Gaia-Archiv der ESA. Bis 2. Dezember 2026 wegen der
           Vorbereitung von DR4 abgeschaltet; danach die Quelle fuer DR4.
"""
import io
import os
import time
import zipfile
import requests
import pandas as pd

QUELLE = "irsa"
TAP = {"irsa": "https://irsa.ipac.caltech.edu/TAP/sync",
       "esa": "https://gea.esac.esa.int/tap-server/tap/sync"}
TABELLE = {"irsa": "gaia_dr3_source", "esa": "gaiadr4.gaia_source"}
ESA_DATEN = "https://gea.esac.esa.int/data-server/data"
RELEASE = "Gaia DR4"   # seit 2. Dezember 2026

SITZUNG = requests.Session()

def anmelden():
    """Meldet sich am ESA-Archiv an. Benutzername und Passwort stehen NICHT
    im Programm, sondern kommen aus den Umgebungsvariablen GAIA_USER und
    GAIA_PASS. Angemeldete Nutzer haben eine eigene Warteschlange."""
    r = SITZUNG.post("https://gea.esac.esa.int/tap-server/login",
                     data={"username": os.environ["GAIA_USER"],
                           "password": os.environ["GAIA_PASS"]}, timeout=60)
    r.raise_for_status()

def abfrage_warteschlange(adql, warte=30, max_min=60):
    """Grosse Abfrage am ESA-Archiv: wird eingereiht und spaeter abgeholt."""
    r = SITZUNG.post("https://gea.esac.esa.int/tap-server/tap/async",
                     data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv",
                           "PHASE": "RUN", "QUERY": adql},
                     timeout=120, allow_redirects=False)
    job = r.headers["Location"]
    for _ in range(int(max_min * 60 / warte)):
        stand = SITZUNG.get(job + "/phase", timeout=60).text.strip()
        if stand == "COMPLETED":
            return pd.read_csv(io.StringIO(SITZUNG.get(job + "/results/result", timeout=600).text))
        if stand in ("ERROR", "ABORTED"):
            raise RuntimeError("Abfrage gescheitert: " + stand)
        time.sleep(warte)
    raise TimeoutError("Abfrage nicht rechtzeitig fertig")

def abfrage(adql, timeout=900):
    r = requests.post(TAP[QUELLE], data={"REQUEST": "doQuery", "LANG": "ADQL",
                                         "FORMAT": "csv", "QUERY": adql}, timeout=timeout)
    r.raise_for_status()
    text = r.text
    if text.lstrip().startswith("<"):
        raise RuntimeError("Archiv lieferte keine Tabelle: " + text[:300])
    return pd.read_csv(io.StringIO(text))

def messreihen(source_ids, timeout=600):
    """Messreihen mehrerer Sterne in einem Abruf (ESA-Archiv, Gaia DR4).

    Jede Zeile ist ein 'Transit': ein Durchgang des Sterns durch das
    Gaia-Teleskop, mit Helligkeit in drei Farbkanaelen (G, BP, RP).
    Zeitangabe: Tage seit 1. Januar 2010 (so zaehlt Gaia).
    """
    ids = ",".join(f"{RELEASE} {int(i)}" for i in source_ids)
    r = SITZUNG.post(ESA_DATEN, data={"ID": ids,
                                       "RETRIEVAL_TYPE": "EPOCH_PHOTOMETRY",
                                       "DATA_STRUCTURE": "DATAMODEL_STANDARD",
                                       "FORMAT": "csv"}, timeout=timeout)
    if r.status_code != 200 or r.content.lstrip()[:1] == b"<":
        raise RuntimeError(f"Archiv antwortet mit {r.status_code}: {r.text[:200]}")
    try:                                   # mehrere Sterne kommen als ZIP
        z = zipfile.ZipFile(io.BytesIO(r.content))
        return pd.concat([pd.read_csv(z.open(n)) for n in z.namelist()
                          if n.endswith(".csv")], ignore_index=True)
    except zipfile.BadZipFile:             # ein Stern kommt als einfache Tabelle
        return pd.read_csv(io.StringIO(r.text))

def messreihe(source_id, timeout=120):
    return messreihen([source_id], timeout=timeout)


def alle_messreihen(ordner="../daten/messreihen"):
    """Liest alle schon geladenen Stapel (.csv und .zip) als eine Tabelle."""
    import glob
    teile = [pd.read_csv(f) for f in sorted(glob.glob(ordner + "/stapel_*.csv"))]
    for f in sorted(glob.glob(ordner + "/stapel_*.zip")):
        z = zipfile.ZipFile(f)
        teile += [pd.read_csv(z.open(n)) for n in z.namelist() if n.endswith(".csv")]
    return pd.concat(teile, ignore_index=True)
