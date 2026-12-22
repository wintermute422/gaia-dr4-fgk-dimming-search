"""NACHTRAEGLICH (post hoc): Abrufe fuer die Einzelpruefung der elf "zu unruhigen" Sterne.

Anlass: Auftrag vom 22. Dezember 2026 (die elf Sterne aus Tabelle E.3 des
Papers, Befund G-048 des Gutachtens, einzeln pruefen). Nicht durch die
festgeschriebenen Plaene gedeckt. Geholt wird je Stern, mit den schon fuer die
13 Kandidaten benutzten Funktionen:

  ASAS-SN       Photometry Database (V-Band, etwa 2012 bis 2018), wie einzelansicht.hole_asassn
  TESS          beste Lichtkurve je Sektor bei MAST (kandidaten_pruefung.tess)
  NEOWISE       Einzelaufnahmen 2014 bis 2024, je Besuch gemittelt (pruefpaket.neowise)
  Gaia DR3      Einzelphotometrie, soweit vorhanden (pruefpaket.gaia_abruf)
  Gaia DR4      EPOCH_FLAGS_VARI: welche Durchgaenge Gaias eigene Auswertung benutzt hat
  Gaia DR4      alle Quellen im Umkreis von 15 Bogensekunden

Die Dateien sind Messreihen fremder Dienste und liegen unter daten/unruhige/
(nicht im Archiv). Ausgewertet werden sie von unruhige_pruefung.py.

Aufruf im Ordner code:  python unruhige_abruf.py [asassn] [tess] [neowise] [gaia] [umgebung]
"""
import io
import os
import sys
import time
import pandas as pd
import requests
import pruefpaket as pp
import kandidaten_pruefung as kp
import tess_kandidaten  # setzt die geduldige MAST-Abfrage

ZIEL = "../daten/unruhige"
ELF = [5570338906629079936, 3183414542727824896, 3402663135604113920, 2580008196400260224,
       65119748682966912, 4896343707641120384, 3224016964521247616, 1972437209282328448,
       864798399559046144, 260856423570080384, 1246567017319487104]


def orte():
    s = pd.read_csv("../daten/stichprobe_dr4.csv")
    return s[s.source_id.isin(ELF)].set_index("source_id").loc[ELF]


def asassn(o):
    os.makedirs(f"{ZIEL}/asassn", exist_ok=True)
    for sid, r in o.iterrows():
        if os.path.exists(f"{ZIEL}/asassn/{sid}.csv"):
            continue
        try:
            j = requests.get("https://asas-sn.osu.edu/photometry.json", params={"ra": r.ra, "dec": r.dec, "radius": 0.25}, timeout=120).json()
            treffer = j.get("results", j) if isinstance(j, dict) else j
            if not treffer:
                print(sid, "ASAS-SN: kein Eintrag", flush=True)
                continue
            pd.DataFrame(treffer).to_csv(f"{ZIEL}/asassn/eintrag_{sid}.csv", index=False)
            link = treffer[0]["link"].replace(".json", ".csv")
            if link.startswith("/"):
                link = "https://asas-sn.osu.edu" + link
            d = pd.read_csv(io.StringIO(requests.get(link, timeout=180).text))
            d.to_csv(f"{ZIEL}/asassn/{sid}.csv", index=False)
            print(sid, "ASAS-SN:", len(d), "Aufnahmen;", {k: v for k, v in treffer[0].items() if k != "link"}, flush=True)
        except Exception as e:
            print(sid, "ASAS-SN Fehler:", e, flush=True)


def tess(o):
    zeilen = []
    for sid, r in o.iterrows():
        for versuch in range(6):
            try:
                tic, kurven = kp.tess(r.ra, r.dec, sid, ziel=f"{ZIEL}/tess")
                for s, quelle, t, f in kurven:
                    zeilen.append({"source_id": sid, "tic": tic, "sektor": s, "quelle": quelle, "punkte": len(t)})
                print(sid, "TESS: TIC", tic, [(s, q) for s, q, _, _ in kurven], flush=True)
                break
            except Exception as e:
                print(sid, "TESS Versuch", versuch + 1, "gescheitert:", str(e)[:100], flush=True)
                time.sleep(20 * (versuch + 1))
        pd.DataFrame(zeilen).to_csv(f"{ZIEL}/tess_sektoren_liste.csv", index=False)


def neowise(o):
    os.makedirs(f"{ZIEL}/neowise", exist_ok=True)
    for sid in o.index:
        if os.path.exists(f"{ZIEL}/neowise/besuche_{sid}.csv"):
            continue
        for versuch in range(3):
            try:
                besuche, hinweis = pp.neowise(sid)
                besuche.to_csv(f"{ZIEL}/neowise/besuche_{sid}.csv", index=False)
                print(sid, "NEOWISE:", len(besuche), "Besuche;", "; ".join(hinweis), flush=True)
                break
            except Exception as e:
                print(sid, "NEOWISE Fehler:", str(e)[:120], flush=True)
                time.sleep(20)


def gaia(o):
    os.makedirs(f"{ZIEL}/gaia", exist_ok=True)
    for sid in o.index:
        for art, release, name in (("EPOCH_FLAGS_VARI", "Gaia DR4", "vari_flags"), ("EPOCH_PHOTOMETRY", "Gaia DR3", "dr3")):
            ziel = f"{ZIEL}/gaia/{name}_{sid}.csv"
            if os.path.exists(ziel) and os.path.getsize(ziel) > 0:
                continue
            try:
                inhalt = pp.gaia_abruf(sid, art, release, timeout=180)
                open(ziel, "wb").write(inhalt)
                print(sid, name, len(inhalt), "Bytes", flush=True)
            except Exception as e:
                print(sid, name, "nicht abrufbar:", str(e)[:100], flush=True)


def umgebung(o):
    teile = []
    for sid, r in o.iterrows():
        adql = ("select source_id, ra, dec, parallax, parallax_error, pmra, pmdec, phot_g_mean_mag, bp_rp, ruwe, radial_velocity, "
                f"distance(point(ra, dec), point({r.ra}, {r.dec})) * 3600 as abstand from gaiadr4.gaia_source "
                f"where 1 = contains(point(ra, dec), circle({r.ra}, {r.dec}, {15 / 3600}))")
        for versuch in range(3):
            try:
                d = pp._tap(pp.GAIA_TAP, adql)
                d["stern"] = sid
                teile.append(d)
                print(sid, "Umgebung:", len(d) - 1, "weitere Quellen in 15 Bogensekunden", flush=True)
                break
            except Exception as e:
                print(sid, "Umgebung Fehler:", str(e)[:100], flush=True)
                time.sleep(15)
    pd.concat(teile).to_csv(f"{ZIEL}/umgebung_dr4.csv", index=False)


if __name__ == "__main__":
    os.makedirs(ZIEL, exist_ok=True)
    o = orte()
    was = sys.argv[1:] or ["asassn", "tess", "neowise", "gaia", "umgebung"]
    for name in was:
        globals()[name](o)
