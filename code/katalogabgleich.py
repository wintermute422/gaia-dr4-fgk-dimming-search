"""Abgleich der Kandidaten mit SIMBAD und mit Katalogen bei VizieR; weite Begleiter in Gaia DR3.

NACHTRAEGLICH (post hoc), 23. Dezember 2026. Nicht Teil der festgeschriebenen Plaene.

Anlass: Der Abgleich mit der Literatur war im Paper auf Gaia DR3, Hipparcos und das VSX beschraenkt, weil SIMBAD und
VizieR im Dezember 2026 an ihrer Hauptadresse nicht antworteten. Der interne Gutachter hat ihn am 23.12.2026 ueber
Spiegel nachgeholt (zehnte Runde, Punkte W-1 bis W-6). Dieses Programm rechnet seine Angaben mit eigenen Abfragen nach.

Was es tut (alles fuer die 13 Kandidaten, Teil 9 und 10 auch fuer die 18 uebrigen Regel-Sterne und die elf tiefen
Faelle unter den "zu unruhigen" Sternen):
  1. Orte zur Epoche 2000 aus Ort, Eigenbewegung und Epoche von Gaia DR4.
  2. HD-Nummern der Tycho-2-Sterne (IV/25, Fabricius et al. 2002).
  3. Washington Double Star Catalog (B/wds) im Umkreis von 60 Bogensekunden, mit Anmerkungen.
  4. Gaia DR3 (I/355) bis 20 000 au in Projektion um jeden Kandidaten: Begleiter gleicher Parallaxe (innerhalb von 1 mas)
     und Eigenbewegung (innerhalb von 5 mas/Jahr), dieselbe Bedingung wie bei den elf Sternen
     (unruhige_weite_begleiter.py), hier ohne Grenze in der Helligkeit; dazu, was am Ort des WDS-Nachbarn steht.
  5. Katalog weiter Doppelsterne (El-Badry et al. 2021, J/MNRAS/506/2269).
  6. HARPS-Radialgeschwindigkeiten (Trifonov et al. 2020, J/A+A/636/A74): Streuung, Unterschied frueh gegen spaet.
  7. Chromosphaerische Aktivitaet (Gomes da Silva et al. 2021, J/A+A/646/A77): log R'HK und der Rang unter den
     Zwergen aehnlicher Farbe; Rotationsdauer aus der Aktivitaet nach Mamajek & Hillenbrand (2008).
  8. Lithium (Delgado Mena et al. 2015, J/A+A/576/A69) fuer Kandidat 13 und die Sterne aehnlicher Temperatur dort.
  9. Kandidat 10: Sterne mit Ca-II-Emission (Strassmeier et al. 2000, J/A+AS/142/275) und die Standardsterne der
     Radialgeschwindigkeit (Soubiran et al. 2018, J/A+A/616/A7).
 10. Bekannte Veraenderliche und spektroskopische Doppelsterne unabhaengig von SIMBAD: GCVS (B/gcvs) und SB9 (B/sb9).
 11. Die elf Sterne: Zugehoerigkeit zu jungen Gruppen und Rotationsdauern (Messina et al. 2010, 2011;
     Zuniga-Fernandez et al. 2021).
 12. SIMBAD ueber TAP (Objekttypen, Namen, Zahl der Arbeiten). Antwortet kein SIMBAD-Dienst, wertet das Programm die
     Antworten aus, die das Programm des internen Gutachters am 23.12.2026 am Spiegel in Kapstadt geholt hat
     (../daten/katalogabgleich/simbad_gutachter/), und sagt das in der Ausgabe.

Aufruf im Ordner code:  python katalogabgleich.py [--abruf]
  ohne --abruf werden die abgelegten Antworten gelesen (../daten/katalogabgleich/, nicht im Archiv, weil es Auszuege
  fremder Dienste sind); mit --abruf wird alles neu geholt (anonym, nur Koordinaten, Sternkennungen und Katalognamen,
  rund zehn Minuten).

Ausgaben: ../ergebnisse/katalogabgleich.log, katalogabgleich_zahlen.csv, katalogabgleich_kandidaten.csv,
          katalogabgleich_begleiter.csv, katalogabgleich_harps.csv, katalogabgleich_elf.csv
"""
import io
import os
import subprocess
import sys
import time

import numpy as np
import pandas as pd

DAT, ERG = "../daten", "../ergebnisse"
ABLAGE = f"{DAT}/katalogabgleich"
VIZIER = ["https://vizier.cfa.harvard.edu/viz-bin/asu-tsv", "https://vizier.idia.ac.za/viz-bin/asu-tsv"]
SIMBAD = ["https://simbad.idia.ac.za/simbad/sim-tap/sync", "https://simbad.cfa.harvard.edu/simbad/sim-tap/sync",
          "https://simbad.cds.unistra.fr/simbad/sim-tap/sync"]
FREMD = f"{ABLAGE}/simbad_gutachter"   # gespeicherte SIMBAD-Antworten aus gutachten/nachpruefung/w_abrufe_zehnte.tar.gz (w1_simbad_abruf.py)
BEDECKER = 6162611426413334400          # laut TESS ein Bedeckungsstern, kein Kandidat (wie in paper/zahlen.py)
AU_MAX = 20000.0                        # Suchradius fuer Begleiter in au (Projektion)
DPLX, DPM = 1.0, 5.0                    # Begleiter: Parallaxe innerhalb von 1 mas, Eigenbewegung innerhalb von 5 mas/Jahr
UMKREIS = 20.0                          # Bogensekunden fuer die Zuordnung in Einzelkatalogen (Orte zur Epoche 2000)
DBV = 0.10                              # Vergleichssterne der Aktivitaet: B-V innerhalb von 0.10
DTEFF = 100.0                           # Vergleichssterne beim Lithium: Temperatur innerhalb von 100 K
ABRUF = "--abruf" in sys.argv
AUS, ZAHLEN = [], {}


def sag(text=""):
    print(text, flush=True)
    AUS.append(text)


def tabellen(text):
    """Zerlegt eine asu-tsv-Antwort in {Tabellenname: DataFrame}; alle Spalten als Text. Eine Tabelle besteht aus Kopfzeile,
    Einheitenzeile, Strichzeile und Datenzeilen. Die Einheitenzeile kann nur aus Tabulatoren und Leerzeichen bestehen und darf
    deshalb nicht als Leerzeile uebergangen werden: die Daten beginnen nach der Strichzeile."""
    aus, name, block = {}, None, []

    def fertig():
        striche = [i for i, z in enumerate(block) if z.strip() and not z.replace("-", "").strip()]
        if name and striche and striche[0] >= 1:
            daten = [z for z in block[striche[0] + 1:] if z.strip()]
            d = pd.read_csv(io.StringIO("\n".join([block[0]] + daten)), sep="\t", dtype=str, keep_default_na=False, quoting=3)
            d.columns = [{"_r": "abst", "_RA": "ra_k", "_DE": "de_k"}.get(c.strip(), c.strip()) for c in d.columns]   # Namen ohne Unterstrich vorn
            aus[name] = d.apply(lambda s: s.str.strip())

    for z in text.splitlines():
        if z.startswith("#Name:"):
            fertig()
            name, block = z.split(":", 1)[1].strip(), []
        elif z.startswith("#") or z == "":
            continue
        else:
            block.append(z)
    fertig()
    return aus


def vizier(name, quelle, spalten=None, hoechstens=2000, **bed):
    """Eine Abfrage; die Rohantwort liegt danach unter ABLAGE/name.tsv. bed: c='ra dec' mit rs=Bogensekunden, oder
    Bedingungen Spalte='Wert'. Eine Antwort ohne Tabelle gilt nur dann als 'nichts gefunden', wenn der Dienst die Abfrage
    angenommen hat (Kopf mit '#INFO' und keine Fehlermeldung)."""
    datei = f"{ABLAGE}/{name}.tsv"
    pruef = dict(bed)
    if ABRUF or not os.path.exists(datei):
        arg = ["--data-urlencode", f"-source={quelle}", "--data-urlencode", f"-out.max={hoechstens}"]
        arg += ["--data-urlencode", f"-out={spalten}"] if spalten else ["--data-urlencode", "-out.all"]
        bed = dict(bed)
        if "c" in bed:
            arg += ["--data-urlencode", f"-c={bed.pop('c')}", "--data-urlencode", f"-c.rs={bed.pop('rs')}",
                    "--data-urlencode", "-out.add=_r", "--data-urlencode", "-sort=_r"]
        for k, v in bed.items():
            arg += ["--data-urlencode", f"{k}={v}"]
        for versuch in range(6):
            r = subprocess.run(["curl", "-sS", "-m", "200", "-G", VIZIER[versuch % 2]] + arg, capture_output=True, text=True)
            if r.returncode == 0 and "#INFO" in r.stdout:
                break
            time.sleep(4)
        else:
            raise RuntimeError(f"keine Antwort von VizieR fuer {name}: {r.stderr[:200]}")
        with open(datei, "w", encoding="utf-8") as f:
            f.write(r.stdout)
        time.sleep(0.3)
    text = open(datei, encoding="utf-8").read()
    fehler = [z for z in text.splitlines() if z.startswith("#INFO\tError")]
    assert "#INFO" in text and not fehler, f"VizieR hat die Abfrage {name} nicht angenommen: {fehler[:2]}"
    assert "c" not in pruef or any(z.startswith("#INFO\t-c=") for z in text.splitlines()), f"{name}: der Ort wurde nicht verstanden"
    aus = tabellen(text)
    # Der Dienst uebergeht eine Bedingung an eine Spalte, die es nicht gibt, ohne Meldung. Deshalb hier pruefen, dass jede
    # Bedingung an eine vorhandene Spalte ging und dass die Zeilen eine Gleichheitsbedingung erfuellen.
    for sp, wert in pruef.items():
        if sp in ("c", "rs"):
            continue
        for tn, d in aus.items():
            assert sp in d.columns, f"{name}: die Spalte {sp} gibt es in {tn} nicht, die Bedingung wurde uebergangen"
            if str(wert)[:1] not in "<>=!":
                gleich = d[sp].map(lambda x: x == str(wert) or (np.isfinite(zahl(x)) and np.isfinite(zahl(wert)) and zahl(x) == zahl(wert)))
                assert gleich.all(), f"{name}: Zeilen in {tn} erfuellen {sp}={wert} nicht"
    return aus


def eine(t, endung):
    """Die Tabelle, deren Name auf endung endet, oder ein leerer DataFrame."""
    for n, d in t.items():
        if n.endswith(endung):
            return d
    return pd.DataFrame()


def zahl(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return np.nan


def simbad(name, adql):
    """Eine TAP-Abfrage an SIMBAD; gibt einen DataFrame zurueck oder None, wenn kein Dienst antwortet und nichts abgelegt ist."""
    datei = f"{ABLAGE}/simbad_{name}.tsv"
    if ABRUF or not os.path.exists(datei):
        for basis in SIMBAD:
            r = subprocess.run(["curl", "-sS", "-L", "-m", "120", basis, "--data-urlencode", "request=doQuery", "--data-urlencode", "lang=adql",
                                "--data-urlencode", "format=tsv", "--data-urlencode", f"query={adql}"], capture_output=True, text=True)
            if r.returncode == 0 and r.stdout and "<html" not in r.stdout[:300].lower() and "\t" in r.stdout.splitlines()[0] + "\t":
                with open(datei, "w", encoding="utf-8") as f:
                    f.write(f"# {basis}\n" + r.stdout)
                break
        else:
            return None
    text = open(datei, encoding="utf-8").read()
    return pd.read_csv(io.StringIO("\n".join(z for z in text.splitlines() if not z.startswith("#"))), sep="\t", dtype=str, keep_default_na=False).apply(lambda s: s.str.strip().str.strip('"'))


def winkel(ra1, de1, ra2, de2):
    """Abstand in Bogensekunden und Positionswinkel in Grad (von Nord ueber Ost) von Stern 1 zu Stern 2."""
    a1, d1, a2, d2 = np.radians([ra1, de1, ra2, de2])
    x = np.cos(d1) * np.sin(d2) - np.sin(d1) * np.cos(d2) * np.cos(a2 - a1)
    y = np.sin(a2 - a1) * np.cos(d2)
    s = np.arccos(np.clip(np.sin(d1) * np.sin(d2) + np.cos(d1) * np.cos(d2) * np.cos(a2 - a1), -1, 1))
    return float(np.degrees(s) * 3600), float(np.degrees(np.arctan2(y, x)) % 360)


if __name__ == "__main__":
    os.makedirs(ABLAGE, exist_ok=True)
    sag("Abgleich mit SIMBAD und VizieR, weite Begleiter (nachtraeglich, 23.12.2026)")
    sag("=" * 78)

    # ------------------------------------------------------------------ Sternlisten und Orte zur Epoche 2000
    k = pd.read_csv(f"{ERG}/kandidaten_verdunkelungen.csv")
    kand = k[k.bleibt_nach_1_bis_4 & (k.source_id != BEDECKER)].sort_values("ausschlag").reset_index(drop=True)
    assert len(kand) == 13 and k.source_id.nunique() == 31
    elf = pd.read_csv(f"{ERG}/unruhige/einordnung.csv")
    assert len(elf) == 11
    stich = pd.read_csv(f"{DAT}/stichprobe_dr4.csv").set_index("source_id")
    bew = pd.read_csv(f"{DAT}/stichprobe_dr4_bewegung.csv").set_index("source_id")
    dr3 = pd.read_csv(f"{DAT}/dr3_kennzeichen.csv").set_index("source_id")
    tic = pd.read_csv(f"{ERG}/kandidaten_tic.csv").set_index("source_id")

    def stern(sid, marke):
        s, b = stich.loc[sid], bew.loc[sid]
        dt = float(b.ref_epoch) - 2000.0
        de0 = float(s.dec) - float(b.pmdec) * dt / 3.6e6
        ra0 = float(s.ra) - float(b.pmra) * dt / 3.6e6 / np.cos(np.radians(float(s.dec)))
        return dict(marke=marke, source_id=int(sid), dr3=int(dr3.dr3_source_id[sid]), ra=float(s.ra), dec=float(s.dec), plx=float(s.parallax),
                    pmra=float(b.pmra), pmdec=float(b.pmdec), g=float(s.phot_g_mean_mag), ra0=ra0, de0=de0, epoche=float(b.ref_epoch))

    K = pd.DataFrame([stern(r.source_id, f"K{i + 1:02d}") for i, r in kand.iterrows()])
    K["von"] = 2010.0 + kand.beginn.values / 365.25      # Ereignis: Tage seit J2010.0 (Zeitzaehlung der Gaia-Messreihen)
    K["bis"] = 2010.0 + kand.ende.values / 365.25

    def abstand_ereignis(marke, jahre):
        """Kleinster Abstand in Jahren zwischen Aufnahmen und Ereignis (0 = im Ereignis; negativ = davor)."""
        r = K[K.marke == marke].iloc[0]
        d = [0.0 if r.von <= j <= r.bis else (j - r.von if j < r.von else j - r.bis) for j in jahre]
        return min(d, key=abs)
    R = pd.DataFrame([stern(s, f"R{i + 1:02d}") for i, s in enumerate(sorted(set(k.source_id) - set(kand.source_id)))])
    U = pd.DataFrame([stern(s, f"U{i + 1:02d}") for i, s in enumerate(elf.source_id)])
    assert len(R) == 18
    ZAHLEN.update(n_kandidaten=len(K), n_regel_uebrige=len(R), n_elf=len(U), dr3_gleich_dr4=int((pd.concat([K, R, U]).dr3 == pd.concat([K, R, U]).source_id).sum()))
    sag(f"Sterne: {len(K)} Kandidaten, {len(R)} uebrige Regel-Sterne, {len(U)} unruhige; Gaia-DR3-Kennung gleich der DR4-Kennung bei "
        f"{ZAHLEN['dr3_gleich_dr4']} von {len(K) + len(R) + len(U)}; Epoche {K.epoche.iloc[0]:.1f}; groesste Verschiebung bis 2000: "
        f"{max(winkel(r.ra, r.dec, r.ra0, r.de0)[0] for r in pd.concat([K, R, U]).itertuples()):.1f} Bogensekunden")
    ort = lambda r: f"{r.ra0:.6f} {r.de0:+.6f}"
    zeile = {r.marke: dict(kandidat=int(r.marke[1:]), source_id=r.source_id) for r in K.itertuples()}

    # ------------------------------------------------------------------ 2. HD-Nummern (W-6)
    sag("\n2. HD-Nummern der Tycho-2-Sterne (IV/25)")
    for r in K.itertuples():
        tyc = tic.TYC.get(r.source_id)
        hip = tic.HIP.get(r.source_id)
        zeile[r.marke].update(tyc=tyc if isinstance(tyc, str) else "", hip=int(hip) if np.isfinite(zahl(hip)) else "")
        if not isinstance(tyc, str):
            continue
        t1, t2, t3 = (int(x) for x in tyc.split("-"))
        d = eine(vizier(f"hd_{r.marke}", "IV/25/tyc2_hd", TYC1=t1, TYC2=t2, TYC3=t3), "tyc2_hd")
        hd = sorted(set(d.HD)) if len(d) else []
        zeile[r.marke]["hd"] = " ".join(hd)
        merk = "; ".join(f"n_HD={z.n_HD}, n_TYC={z.n_TYC}, Kennzeichen '{z.f_TYC}{z.Rem}{z.Note}', Ort {winkel(r.ra0, r.de0, zahl(z.ra_k), zahl(z.de_k))[0]:.1f} Bogensekunden vom Kandidaten" for z in d.itertuples())
        sag(f"  {r.marke} TYC {tyc}" + (f" HIP {int(hip)}" if np.isfinite(zahl(hip)) else "") + ": " + (", ".join(f"HD {h}" for h in hd) + f" ({merk})" if hd else "keine HD-Nummer"))
    ZAHLEN["n_mit_hd"] = sum(bool(z.get("hd")) for z in zeile.values())

    # ------------------------------------------------------------------ 3. WDS
    sag("\n3. Washington Double Star Catalog (B/wds) bis 60 Bogensekunden")
    for r in K.itertuples():
        d = eine(vizier(f"wds_{r.marke}", "B/wds/wds", c=ort(r), rs=60), "wds")
        zeile[r.marke]["wds"] = " ".join(sorted(set(d.WDS))) if len(d) else ""
        for w in d.itertuples():
            sag(f"  {r.marke} WDS {w.WDS} {w.Disc} {w.Comp}: {w.Nobs} Messungen {w.Obs1} bis {w.Obs2}, Abstand {w.sep1} -> {w.sep2}, Winkel {w.pa1} -> {w.pa2}, "
                f"{w.mag1} und {w.mag2} mag, Kennzeichen '{w.Notes}', {w.abst} Bogensekunden vom Kandidaten")
            ZAHLEN.update({f"wds_{r.marke}_{w.Comp or 'AB'}_{a}": b for a, b in (("name", w.WDS), ("entdecker", w.Disc), ("n", w.Nobs), ("jahr1", w.Obs1), ("jahr2", w.Obs2),
                                                                                ("sep1", w.sep1), ("sep2", w.sep2), ("pa1", w.pa1), ("pa2", w.pa2), ("mag1", w.mag1), ("mag2", w.mag2), ("kennzeichen", w.Notes))})
            nt = eine(vizier(f"wdsnotes_{r.marke}", "B/wds/notes", WDS=w.WDS), "notes")
            for n in nt.itertuples():
                sag(f"      Anmerkung: {' | '.join(str(x) for x in n[1:] if str(x))[:300]}")
            ZAHLEN[f"wds_{r.marke}_anmerkungen"] = " || ".join(f"{n.Text} [{n.RefCode}]" for n in nt.itertuples())
    ZAHLEN["n_mit_wds"] = sum(bool(z.get("wds")) for z in zeile.values())

    # ------------------------------------------------------------------ 4. Gaia DR3: Begleiter gleicher Bewegung
    sag(f"\n4. Gaia DR3 (I/355) bis {AU_MAX:.0f} au: Parallaxe innerhalb von {DPLX:.0f} mas und Eigenbewegung innerhalb von {DPM:.0f} mas/Jahr")
    begleiter = []
    for r in K.itertuples():
        radius = AU_MAX * r.plx / 1000.0
        d = eine(vizier(f"dr3_{r.marke}", "I/355/gaiadr3", spalten="Source,RA_ICRS,DE_ICRS,Plx,e_Plx,pmRA,pmDE,Gmag,BP-RP,RUWE", hoechstens=20000,
                        c=f"{r.ra:.6f} {r.dec:+.6f}", rs=f"{radius:.0f}", Plx=f">{r.plx - 3 * DPLX:.2f}"), "gaiadr3")
        assert len(d) and (d.Source == str(r.dr3)).sum() == 1, f"{r.marke}: der Kandidat fehlt in der Antwort"
        ich = d[d.Source == str(r.dr3)].iloc[0]
        for c in d.itertuples():
            if c.Source == str(r.dr3):
                continue
            dplx = zahl(c.Plx) - zahl(ich.Plx)
            dpm = float(np.hypot(zahl(c.pmRA) - zahl(ich.pmRA), zahl(c.pmDE) - zahl(ich.pmDE)))
            if abs(dplx) < DPLX and dpm < DPM:
                sep, pa = winkel(zahl(ich.RA_ICRS), zahl(ich.DE_ICRS), zahl(c.RA_ICRS), zahl(c.DE_ICRS))
                kms = 4.74047 * dpm / zahl(ich.Plx)
                begleiter.append(dict(kandidat=int(r.marke[1:]), source_id=r.source_id, begleiter_dr3=c.Source, abstand=sep, winkel=pa, au=sep * 1000 / zahl(ich.Plx),
                                      plx=zahl(c.Plx), e_plx=zahl(c.e_Plx), dplx=dplx, dpm=dpm, dkms=kms, g=zahl(c.Gmag), bp_rp=zahl(d.loc[c.Index, "BP-RP"]), ruwe=zahl(c.RUWE)))
                sag(f"  {r.marke}: Gaia DR3 {c.Source} in {sep:.1f} Bogensekunden ({sep * 1000 / zahl(ich.Plx):.0f} au, Winkel {pa:.0f} Grad), Parallaxe {zahl(c.Plx):.2f} +- "
                    f"{zahl(c.e_Plx):.2f} (Kandidat {zahl(ich.Plx):.2f}), Eigenbewegung um {dpm:.2f} mas/Jahr ({kms:.2f} km/s) verschieden, G = {zahl(c.Gmag):.2f}, "
                    f"BP-RP = {zahl(d.loc[c.Index, 'BP-RP']):.2f}")
        zeile[r.marke]["quellen_dr3_im_umkreis"] = len(d) - 1
    B = pd.DataFrame(begleiter)
    ZAHLEN.update(n_kandidaten_mit_begleiter=int(B.kandidat.nunique()), kandidaten_mit_begleiter=" ".join(str(x) for x in sorted(B.kandidat.unique())))
    for b in B.itertuples():
        zeile[f"K{b.kandidat:02d}"].update(begleiter_dr3=b.begleiter_dr3, begleiter_abstand=round(b.abstand, 2), begleiter_au=round(b.au), begleiter_g=round(b.g, 2))
        ZAHLEN.update({f"begleiter_K{b.kandidat:02d}_{a}": v for a, v in (("dr3", b.begleiter_dr3), ("abstand", b.abstand), ("au", b.au), ("g", b.g), ("bp_rp", b.bp_rp),
                                                                         ("plx", b.plx), ("dpm", b.dpm), ("dkms", b.dkms), ("winkel", b.winkel))})
    sag(f"  Kandidaten mit Begleiter: {ZAHLEN['kandidaten_mit_begleiter']} ({len(B)} Begleiter); die anderen {13 - B.kandidat.nunique()} haben keinen")

    # was am Ort des WDS-Nachbarn von Kandidat 6 steht (ohne Bedingung an die Parallaxe)
    r6 = K[K.marke == "K06"].iloc[0]
    d6 = eine(vizier("dr3_K06_umkreis30", "I/355/gaiadr3", spalten="Source,RA_ICRS,DE_ICRS,Plx,e_Plx,pmRA,pmDE,Gmag,BP-RP", hoechstens=500,
                     c=f"{r6.ra:.6f} {r6.dec:+.6f}", rs="30"), "gaiadr3")
    ich = d6[d6.Source == str(r6.dr3)].iloc[0]
    sag("  Umgebung von Kandidat 6 bis 30 Bogensekunden (alle Quellen):")
    for c in d6.itertuples():
        if c.Source == str(r6.dr3):
            continue
        sep, pa = winkel(zahl(ich.RA_ICRS), zahl(ich.DE_ICRS), zahl(c.RA_ICRS), zahl(c.DE_ICRS))
        sag(f"    Gaia DR3 {c.Source}: {sep:.1f} Bogensekunden, Winkel {pa:.0f} Grad, G = {zahl(c.Gmag):.2f}, Parallaxe {zahl(c.Plx):.2f} +- {zahl(c.e_Plx):.2f} mas")
        if zahl(c.Gmag) < 13 and abs(sep - zahl(ZAHLEN.get("wds_K06_AB_sep2", "nan"))) < 1.5:
            ZAHLEN.update(wdsnachbar_K06_dr3=c.Source, wdsnachbar_K06_abstand=sep, wdsnachbar_K06_winkel=pa, wdsnachbar_K06_g=zahl(c.Gmag), wdsnachbar_K06_plx=zahl(c.Plx),
                          wdsnachbar_K06_e_plx=zahl(c.e_Plx), wdsnachbar_K06_pc=1000 / zahl(c.Plx))

    # ------------------------------------------------------------------ 5. El-Badry et al. (2021)
    sag("\n5. Katalog weiter Doppelsterne (El-Badry et al. 2021)")
    for r in K.itertuples():
        d = eine(vizier(f"elbadry_{r.marke}", "J/MNRAS/506/2269/catalog", spalten="Source1,Source2,Plx1,Plx2,Gmag1,Gmag2,theta,sepAU,BinType,R",
                        c=f"{r.ra:.6f} {r.dec:+.6f}", rs=f"{AU_MAX * r.plx / 1000.0:.0f}"), "catalog")
        d = d[(d.Source1 == str(r.dr3)) | (d.Source2 == str(r.dr3))] if len(d) else d
        zeile[r.marke]["elbadry_zufall"] = ""
        for e in d.itertuples():
            partner = e.Source2 if e.Source1 == str(r.dr3) else e.Source1
            sag(f"  {r.marke}: Paar mit Gaia {partner}, {zahl(e.theta) * 3600:.1f} Bogensekunden, {zahl(e.sepAU):.0f} au, Art {e.BinType}, Wahrscheinlichkeit eines Zufallspaars {zahl(e.R):.1e}")
            zeile[r.marke]["elbadry_zufall"] = f"{zahl(e.R):.1e}"
            ZAHLEN.update({f"elbadry_{r.marke}_partner": partner, f"elbadry_{r.marke}_au": zahl(e.sepAU), f"elbadry_{r.marke}_zufall": zahl(e.R), f"elbadry_{r.marke}_bogensek": zahl(e.theta) * 3600})
    ZAHLEN["n_elbadry"] = sum(bool(z.get("elbadry_zufall")) for z in zeile.values())
    assert set(B.kandidat) == {int(m[1:]) for m, z in zeile.items() if z.get("elbadry_zufall")}, "eigene Begleitersuche und Katalog nennen nicht dieselben Kandidaten"
    for b in B.itertuples():
        assert ZAHLEN[f"elbadry_K{b.kandidat:02d}_partner"] == b.begleiter_dr3

    # ------------------------------------------------------------------ 6. HARPS (Trifonov et al. 2020)
    sag("\n6. HARPS-Radialgeschwindigkeiten (Trifonov et al. 2020); RVdrsnzp = Geschwindigkeit der Standardauswertung mit Nachtkorrektur, m/s")
    harps = []
    for r in K.itertuples():
        d = eine(vizier(f"harps_liste_{r.marke}", "J/A+A/636/A74/list", c=ort(r), rs=UMKREIS), "list")
        zeile[r.marke]["harps_n"] = 0
        if not len(d):
            continue
        name = d.iloc[0].Name
        rv = eine(vizier(f"harps_{r.marke}", "J/A+A/636/A74/rvbank", Name=name, hoechstens=5000), "rvbank")
        rv = rv[rv.Name == name].copy()
        for c in ("BJD", "RVdrsnzp", "e_RVdrsnzp", "RVdrs", "e_RVdrs", "DRVmlcnzp", "e_DRVmlcnzp", "Halpha", "Contrast", "FWHMDRS", "dLW", "SNRDRS"):
            rv[c] = rv[c].map(zahl)
        rv = rv.sort_values("BJD").reset_index(drop=True)
        rv["jahr"] = 2000.0 + (rv.BJD - 2451545.0) / 365.25
        rv.insert(0, "kandidat", int(r.marke[1:]))
        harps.append(rv[["kandidat", "Name", "BJD", "jahr", "RVdrsnzp", "e_RVdrsnzp", "RVdrs", "e_RVdrs", "DRVmlcnzp", "e_DRVmlcnzp", "Halpha", "Contrast", "FWHMDRS", "dLW", "SNRDRS"]])
        naechst = abstand_ereignis(r.marke, rv.jahr)
        ZAHLEN[f"harps_{r.marke}_abstand_ereignis"] = naechst
        zeile[r.marke].update(harps_n=len(rv), harps_von=round(rv.jahr.min(), 2), harps_bis=round(rv.jahr.max(), 2))
        sag(f"  {r.marke} = {name}: {len(rv)} Spektren, {rv.jahr.min():.2f} bis {rv.jahr.max():.2f}; Streuung aller {rv.RVdrsnzp.std(ddof=1):.1f} m/s "
            f"(SERVAL {rv.DRVmlcnzp.std(ddof=1):.1f}), mittlerer Einzelfehler {rv.e_RVdrsnzp.mean():.1f} m/s; Ereignis {r.von:.2f} bis {r.bis:.2f}, "
            f"naechstes Spektrum {abs(naechst):.1f} Jahre {'davor' if naechst < 0 else 'danach' if naechst > 0 else 'IM EREIGNIS'}")
        sag("      " + "; ".join(f"{j:.3f}: {v:.1f}" for j, v in zip(rv.jahr, rv.RVdrsnzp)))
        ZAHLEN.update({f"harps_{r.marke}_n": len(rv), f"harps_{r.marke}_von": rv.jahr.min(), f"harps_{r.marke}_bis": rv.jahr.max(), f"harps_{r.marke}_streu_alle": rv.RVdrsnzp.std(ddof=1),
                       f"harps_{r.marke}_streu_alle_serval": rv.DRVmlcnzp.std(ddof=1), f"harps_{r.marke}_name": name})
        if r.marke == "K13":
            ohne = rv.iloc[1:]
            ZAHLEN.update(harps_K13_erste_minus_zweite=rv.RVdrsnzp[0] - rv.RVdrsnzp[1], harps_K13_erste_zweite_minuten=(rv.BJD[1] - rv.BJD[0]) * 1440,
                          harps_K13_streu_ohne_erste=ohne.RVdrsnzp.std(ddof=1), harps_K13_streu_ohne_erste_serval=ohne.DRVmlcnzp.std(ddof=1),
                          harps_K13_n_bis_2005=int((ohne.jahr < 2006).sum()), harps_K13_streu_bis_2005=ohne.RVdrsnzp[ohne.jahr < 2006].std(ddof=1),
                          harps_K13_spaet_minus_frueh=ohne.RVdrsnzp[ohne.jahr > 2006].mean() - ohne.RVdrsnzp[ohne.jahr < 2006].mean(), harps_K13_n_spaet=int((ohne.jahr > 2006).sum()),
                          harps_K13_spanne_ohne_erste=ohne.RVdrsnzp.max() - ohne.RVdrsnzp.min(), harps_K13_streu_ohne_erste_drs=ohne.RVdrs.std(ddof=1),
                          harps_K13_erste_minus_zweite_drs=rv.RVdrs[0] - rv.RVdrs[1])
            # Linienprofil der ersten Aufnahme gegen die anderen acht: Tiefe (Contrast), Breite (FWHM der DRS, dLW von SERVAL), Rauschabstand
            for kurz, sp_ in (("kontrast", "Contrast"), ("fwhm", "FWHMDRS"), ("dlw", "dLW"), ("snr", "SNRDRS")):
                ZAHLEN.update({f"harps_K13_{kurz}_erste": rv[sp_][0], f"harps_K13_{kurz}_andere_min": ohne[sp_].min(), f"harps_K13_{kurz}_andere_max": ohne[sp_].max()})
            sag("      Linienprofil der ersten Aufnahme gegen die anderen acht: " + "; ".join(
                f"{sp_} {ZAHLEN[f'harps_K13_{kurz}_erste']:.2f} gegen {ZAHLEN[f'harps_K13_{kurz}_andere_min']:.2f} bis {ZAHLEN[f'harps_K13_{kurz}_andere_max']:.2f}"
                for kurz, sp_ in (("kontrast", "Contrast"), ("fwhm", "FWHMDRS"), ("dlw", "dLW"), ("snr", "SNRDRS"))))
            sag(f"      erste Aufnahme {ZAHLEN['harps_K13_erste_minus_zweite']:+.1f} m/s gegen die zweite, {ZAHLEN['harps_K13_erste_zweite_minuten']:.0f} Minuten spaeter; ohne die erste: "
                f"Streuung {ZAHLEN['harps_K13_streu_ohne_erste']:.1f} m/s (SERVAL {ZAHLEN['harps_K13_streu_ohne_erste_serval']:.1f}), Spanne {ZAHLEN['harps_K13_spanne_ohne_erste']:.1f} m/s; "
                f"{ZAHLEN['harps_K13_n_bis_2005']} bis 2005: {ZAHLEN['harps_K13_streu_bis_2005']:.1f} m/s; {ZAHLEN['harps_K13_n_spaet']} danach liegt {ZAHLEN['harps_K13_spaet_minus_frueh']:+.1f} m/s darueber")
        if r.marke == "K06":
            fr, sp = rv[rv.jahr < 2008], rv[rv.jahr >= 2008]
            diff = sp.RVdrsnzp.mean() - fr.RVdrsnzp.mean()
            fehler = float(np.hypot(sp.RVdrsnzp.std(ddof=1) / np.sqrt(len(sp)), fr.RVdrsnzp.std(ddof=1) / np.sqrt(len(fr))))
            diff_s = sp.DRVmlcnzp.mean() - fr.DRVmlcnzp.mean()
            diff_d = sp.RVdrs.mean() - fr.RVdrs.mean()
            fehler_d = float(np.hypot(sp.RVdrs.std(ddof=1) / np.sqrt(len(sp)), fr.RVdrs.std(ddof=1) / np.sqrt(len(fr))))
            # groesste Wirkung des weiten Begleiters auf die Radialgeschwindigkeit: G m / r^2 mal Zeit, mit r = Abstand in Projektion
            # (der wahre Abstand ist groesser), Masse grosszuegig 0.5 Sonnenmassen (ein M-Zwerg mit M_G = 11.3 hat rund 0.2)
            b6 = B[B.kandidat == 6].iloc[0]
            beschl = 6.674e-11 * 0.5 * 1.989e30 / (b6.au * 1.496e11) ** 2
            ZAHLEN.update(harps_K06_diff_drs=diff_d, harps_K06_diff_drs_fehler=fehler_d, harps_K06_begleiter_hoechstens=beschl * (sp.jahr.mean() - fr.jahr.mean()) * 3.156e7,
                          harps_K06_begleiter_mg=b6.g - 5 * np.log10(100.0 / b6.plx))
            ZAHLEN.update(harps_K06_n_frueh=len(fr), harps_K06_n_spaet=len(sp), harps_K06_mittel_frueh=fr.RVdrsnzp.mean(), harps_K06_mittel_spaet=sp.RVdrsnzp.mean(), harps_K06_diff=diff,
                          harps_K06_diff_fehler=fehler, harps_K06_diff_serval=diff_s, harps_K06_jahre=sp.jahr.mean() - fr.jahr.mean(), harps_K06_frueh_bis=fr.jahr.max(), harps_K06_spaet_von=sp.jahr.min())
            sag(f"      {len(fr)} Spektren bis {fr.jahr.max():.1f}: Mittel {fr.RVdrsnzp.mean():.1f} m/s; {len(sp)} ab {sp.jahr.min():.1f}: {sp.RVdrsnzp.mean():.1f} m/s; Unterschied {diff:+.1f} +- {fehler:.1f} m/s "
                f"(SERVAL {diff_s:+.1f}; ohne Nachtkorrektur {diff_d:+.1f} +- {fehler_d:.1f}) nach {ZAHLEN['harps_K06_jahre']:.1f} Jahren; der Begleiter in {b6.au:.0f} au "
                f"(M_G = {ZAHLEN['harps_K06_begleiter_mg']:.1f}) kann in dieser Zeit hoechstens {ZAHLEN['harps_K06_begleiter_hoechstens']:.2f} m/s bewirken (mit 0.5 Sonnenmassen gerechnet)")
    H = pd.concat(harps, ignore_index=True)
    ZAHLEN["kandidaten_mit_harps"] = " ".join(str(x) for x in sorted(H.kandidat.unique()))

    # ------------------------------------------------------------------ 7. Aktivitaet (Gomes da Silva et al. 2021)
    sag("\n7. Chromosphaerische Aktivitaet (Gomes da Silva et al. 2021)")
    akt = eine(vizier("gomes_alle", "J/A+A/646/A77/catalog", spalten="Star,Nobs,Nnights,DateStart,DateEnd,B-V,SpType,Teff,logg,SMWmed,e_SMW,logRHKmed,logRHKwmean,e_logRHK,_RA,_DE", hoechstens=5000), "catalog")
    for c in ("B-V", "Teff", "logg", "SMWmed", "logRHKmed", "ra_k", "de_k"):
        akt[c] = akt[c].map(zahl)
    sag(f"  Katalog: {len(akt)} Sterne, {int(akt.logRHKmed.notna().sum())} mit log R'HK")
    ZAHLEN["gomes_n"] = len(akt)

    def rotation(logrhk, bv):
        """Rotationsdauer in Tagen nach Mamajek & Hillenbrand (2008): Rossby-Zahl aus log R'HK (Gl. 5 fuer den aktiven, Gl. 7 fuer den
        sehr aktiven Ast; beide am Text des Vorabdrucks arXiv:0807.1686 geprueft), mal Umwaelzzeit nach Noyes et al. (1984).
        ACHTUNG: Die Koeffizienten der Umwaelzzeit stehen nicht bei Mamajek & Hillenbrand und sind hier NICHT an der Quelle geprueft
        (Noyes et al. 1984 war nicht erreichbar). Die Rotationsdauer steht deshalb nur im Protokoll und nicht im Paper."""
        x = 1.0 - bv
        tau = 10 ** (1.362 - 0.166 * x + 0.025 * x ** 2 - 5.323 * x ** 3) if x > 0 else 10 ** (1.362 - 0.14 * x)
        aktiv = (0.808 - 2.966 * (logrhk + 4.52)) * tau
        sehr = (0.233 - 0.689 * (logrhk + 4.23)) * tau
        return aktiv, sehr, tau

    for r in K.itertuples():
        d = akt[[winkel(r.ra0, r.de0, a, b)[0] < UMKREIS if np.isfinite(a) else False for a, b in zip(akt.ra_k, akt.de_k)]]
        zeile[r.marke]["logrhk"] = ""
        if not len(d):
            continue
        a = d.iloc[0]
        vergleich = akt[(akt["B-V"] - a["B-V"]).abs() <= DBV]
        vergleich = vergleich[vergleich.logRHKmed.notna()]
        streng = vergleich[vergleich.logg >= 4.2]              # die Grenze, die der Gutachter gewaehlt hat
        vergleich = vergleich[vergleich.logg >= 4.0]
        n_aktiver = int((vergleich.logRHKmed >= a.logRHKmed).sum())
        ZAHLEN.update({f"gomes_{r.marke}_n_vergleich_42": len(streng), f"gomes_{r.marke}_n_mindestens_so_aktiv_42": int((streng.logRHKmed >= a.logRHKmed).sum()),
                       f"gomes_{r.marke}_anteil_42": float((streng.logRHKmed >= a.logRHKmed).mean()), f"gomes_{r.marke}_abstand_ereignis": abstand_ereignis(r.marke, [zahl(a.DateStart[:4]), zahl(a.DateEnd[:4]) + 1])})
        p_akt, p_sehr, tau = rotation(a.logRHKmed, a["B-V"])
        zeile[r.marke]["logrhk"] = round(a.logRHKmed, 2)
        ZAHLEN.update({f"gomes_{r.marke}_{x}": y for x, y in (("stern", a.Star), ("nobs", a.Nobs), ("naechte", a.Nnights), ("smw", a.SMWmed), ("logrhk", a.logRHKmed), ("bv", a["B-V"]), ("teff", a.Teff),
                                                              ("logg", a.logg), ("n_vergleich", len(vergleich)), ("n_mindestens_so_aktiv", n_aktiver), ("anteil", n_aktiver / len(vergleich)),
                                                              ("median_vergleich", vergleich.logRHKmed.median()), ("rot_aktiv", p_akt), ("rot_sehr_aktiv", p_sehr), ("tau", tau),
                                                              ("von", a.DateStart[:10]), ("bis", a.DateEnd[:10]))})
        sag(f"  {r.marke} = {a.Star}: S = {a.SMWmed:.3f}, log R'HK = {a.logRHKmed:.2f} (B-V = {a['B-V']:.3f}, {a.Teff:.0f} K, log g = {a.logg:.2f}, {a.Nobs} Spektren in {a.Nnights} Naechten, "
            f"{a.DateStart[:10]} bis {a.DateEnd[:10]}); unter {len(vergleich)} Zwergen (log g >= 4.0) mit B-V innerhalb von {DBV} (Median {vergleich.logRHKmed.median():.2f}) sind "
            f"{n_aktiver} mindestens so aktiv, den Stern mitgezaehlt ({100 * n_aktiver / len(vergleich):.1f} %); Rotationsdauer aus der Aktivitaet {p_akt:.1f} Tage (aktiver Ast) "
            f"oder {p_sehr:.1f} Tage (sehr aktiver Ast), Umwaelzzeit {tau:.1f} Tage (Umwaelzzeit nicht an der Quelle geprueft, nur zur Einordnung); mit log g >= 4.2: {int((streng.logRHKmed >= a.logRHKmed).sum())} von {len(streng)} "
            f"({100 * float((streng.logRHKmed >= a.logRHKmed).mean()):.1f} %)")

    # ------------------------------------------------------------------ 8. Lithium (Delgado Mena et al. 2015)
    sag("\n8. Lithium (Delgado Mena et al. 2015)")
    li = eine(vizier("li576_alle", "J/A+A/576/A69/stars", hoechstens=5000), "stars")
    for c in ("Teff", "A(Li)", "ra_k", "de_k"):
        li[c] = li[c].map(zahl)
    r13 = K[K.marke == "K13"].iloc[0]
    d = li[[winkel(r13.ra0, r13.de0, a, b)[0] < UMKREIS if np.isfinite(a) else False for a, b in zip(li.ra_k, li.de_k)]]
    assert len(d) == 1
    a = d.iloc[0]
    nah = li[(li.Teff - a.Teff).abs() <= DTEFF]
    nachweis = nah[nah["l_A(Li)"] == ""]
    grenzen = nah[nah["l_A(Li)"] != ""]
    ZAHLEN.update(li_K13_stern=a.Star, li_K13_a=a["A(Li)"], li_K13_grenze=a["l_A(Li)"], li_K13_teff=a.Teff, li_n_katalog=len(li), li_n_nah=len(nah), li_n_nachweis=len(nachweis),
                  li_n_grenzen=len(grenzen), li_grenzen_median=grenzen["A(Li)"].median(), li_grenzen_max=grenzen["A(Li)"].max(), li_nachweise=" ".join(sorted(nachweis.Star)))
    sag(f"  K13 = {a.Star}: A(Li) = {a['A(Li)']:.2f} bei {a.Teff:.0f} K, Kennzeichen der Grenze '{a['l_A(Li)']}' (leer = Nachweis); Katalog {len(li)} Sterne; innerhalb von {DTEFF:.0f} K: "
        f"{len(nah)} Sterne, davon {len(nachweis)} mit Nachweis ({', '.join(sorted(nachweis.Star))}) und {len(grenzen)} mit oberer Grenze (Median {grenzen['A(Li)'].median():.2f}, groesste {grenzen['A(Li)'].max():.2f})")

    # ------------------------------------------------------------------ 9. Kandidat 10
    sag("\n9. Kandidat 10: Ca-II-Emission (Strassmeier et al. 2000) und Standardsterne der Radialgeschwindigkeit (Soubiran et al. 2018)")
    r10 = K[K.marke == "K10"].iloc[0]
    st = vizier("strassmeier_K10", "J/A+AS/142/275", c=ort(r10), rs=UMKREIS)
    ZAHLEN["strassmeier_K10_tabellen"] = len(st)
    # in welcher Tabelle der Stern steht, entscheidet ueber die Aussage: tablea1 = "Stars with CaII H&K emission", tablea2 = "Stars without emission"
    ZAHLEN["strassmeier_K10_tabelle"] = " ".join(n.split("/")[-1] for n, d in st.items() if len(d))
    ZAHLEN["strassmeier_K10_zeilen"] = sum(len(d) for d in st.values())
    ZAHLEN["strassmeier_K10_namen"] = " ".join(sorted({str(z.Name) for d in st.values() for z in d.itertuples()}))
    for n, d in st.items():
        for z in d.itertuples():
            sag(f"  {n}: " + "; ".join(f"{c}={v}" for c, v in zip(d.columns, z[1:]) if str(v) and c not in ("recno",))[:420])
    for r in K.itertuples():
        d = eine(vizier(f"soubiran_{r.marke}", "J/A+A/616/A7/rvstdcat", c=f"{r.ra:.6f} {r.dec:+.6f}", rs=UMKREIS), "rvstdcat")
        zeile[r.marke]["rv_standard"] = ""
        for z in d.itertuples():
            if z.Source != str(r.dr3):
                continue
            zeile[r.marke]["rv_standard"] = z.ID
            mes = eine(vizier(f"soubiran_mes_{r.marke}", "J/A+A/616/A7/rvstdmes", ID=z.ID, hoechstens=2000), "rvstdmes")
            ZAHLEN.update({f"soubiran_{r.marke}_{a}": b for a, b in (("id", z.ID), ("rv", zahl(z.RV)), ("streu", zahl(z.s_RV)), ("n", int(z.N)), ("tage", zahl(z.Tbase)), ("art", z.Flag))})
            zusatz = ""
            if len(mes):
                jd = mes[[c for c in mes.columns if c.upper().startswith("JD") or c.upper().startswith("BJD") or c == "MJD"][0]].map(zahl)
                jahr = 2000.0 + ((jd if jd.max() > 2400000 else jd + 2400000.5 if jd.max() < 100000 else jd + 2400000) - 2451545.0) / 365.25
                inst = sorted(set(mes[[c for c in mes.columns if c.lower().startswith("inst")][0]])) if any(c.lower().startswith("inst") for c in mes.columns) else []
                ZAHLEN.update({f"soubiran_{r.marke}_von": jahr.min(), f"soubiran_{r.marke}_bis": jahr.max(), f"soubiran_{r.marke}_instrumente": " ".join(inst), f"soubiran_{r.marke}_n_mes": len(mes)})
                naechst = abstand_ereignis(r.marke, jahr)
                ZAHLEN[f"soubiran_{r.marke}_abstand_ereignis"] = naechst
                zusatz = (f"; Einzelmessungen: {len(mes)} ({', '.join(f'{j:.2f}' for j in sorted(jahr))}), Instrumente {', '.join(inst)}; Ereignis {r.von:.2f} bis {r.bis:.2f}, "
                          f"naechste Messung {abs(naechst):.1f} Jahre {'davor' if naechst < 0 else 'danach' if naechst > 0 else 'IM EREIGNIS'}")
            sag(f"  {r.marke} = {z.ID}: RV {zahl(z.RV):.3f} km/s, Streuung {1000 * zahl(z.s_RV):.0f} m/s aus {z.N} Messungen ueber {zahl(z.Tbase):.0f} Tage, Art '{z.Flag}'{zusatz}")
    ZAHLEN["kandidaten_rv_standard"] = " ".join(m[1:].lstrip("0") for m, z in zeile.items() if z.get("rv_standard"))

    # ------------------------------------------------------------------ 10. GCVS und SB9 fuer alle 31 Regel-Sterne
    sag("\n10. Bekannte Veraenderliche (GCVS) und spektroskopische Doppelsterne (SB9) unter den 31 Regel-Sternen, unabhaengig von SIMBAD")
    bekannt = {}
    for r in pd.concat([K, R]).itertuples():
        g = eine(vizier(f"gcvs_{r.marke}", "B/gcvs/gcvs_cat", c=ort(r), rs=UMKREIS), "gcvs_cat")
        s = eine(vizier(f"sb9_{r.marke}", "B/sb9/main", c=ort(r), rs=UMKREIS), "main")
        eintrag = []
        for z in g.itertuples():
            eintrag.append(f"GCVS {z.GCVS} (Typ {z.VarType}, {z.abst} Bogensekunden)")
        for z in s.itertuples():
            eintrag.append(f"SB9 Nr. {z.Seq} ({getattr(z, 'Name', '')}, {z.abst} Bogensekunden)")
        if eintrag:
            bekannt[r.marke] = eintrag
            sag(f"  {r.marke} (Gaia DR4 {r.source_id}): " + "; ".join(eintrag))
        if r.marke.startswith("K"):
            zeile[r.marke]["gcvs_sb9"] = "; ".join(eintrag)
    ZAHLEN.update(n_kandidaten_gcvs_sb9=sum(m.startswith("K") for m in bekannt), n_regel_gcvs_sb9=sum(m.startswith("R") for m in bekannt),
                  regel_gcvs_sb9=" ".join(str(R.source_id[R.marke == m].iloc[0]) for m in sorted(bekannt) if m.startswith("R")))
    sag(f"  Kandidaten mit Eintrag: {ZAHLEN['n_kandidaten_gcvs_sb9']} von 13; uebrige Regel-Sterne mit Eintrag: {ZAHLEN['n_regel_gcvs_sb9']} von 18")

    # ------------------------------------------------------------------ 11. Die elf unruhigen Sterne: Gruppen und Rotationsdauern
    sag("\n11. Die elf unruhigen Sterne in Messina et al. (2010, 2011) und Zuniga-Fernandez et al. (2021)")
    pruef = pd.read_csv(f"{ERG}/unruhige/pruefung.csv").set_index("source_id")
    GRUPPE = {"COL": "COL", "Columba": "COL", "ABD": "ABDMG", "ABDMG": "ABDMG", "AB Dor": "ABDMG"}

    def paper_gruppe(sid):
        """Gruppe nach der eigenen Pruefung (unruhige_pruefung.py): innerhalb von 3 km/s und 4 Streuungen im Ort; 'knapp' = 4.0 Streuungen."""
        g = str(pruef.gruppen_nah.get(sid, ""))
        for kurz in ("COL", "ABDMG"):
            for teil in g.split(";"):
                if teil.strip().startswith(kurz + " ("):
                    dv, ort = float(teil.split("dv ")[1].split(" km")[0]), float(teil.split("Ort ")[1].split(" Streu")[0])
                    if dv <= 3.0 and ort < 4.0:
                        return kurz
                    if dv <= 3.0 and ort < 4.05:
                        return kurz + " knapp"
        return ""

    elfzeilen = []
    for r in U.itertuples():
        e = dict(marke=r.marke, source_id=r.source_id, periode_paper=float(elf.periode[elf.source_id == r.source_id].iloc[0]), gruppe_paper=paper_gruppe(r.source_id))
        m10 = vizier(f"elf_m10_{r.marke}", "J/A+A/520/A15", c=ort(r), rs=UMKREIS)
        m11 = vizier(f"elf_m11_{r.marke}", "J/A+A/532/A10", c=ort(r), rs=UMKREIS)
        z21 = eine(vizier(f"elf_z21_{r.marke}", "J/A+A/645/A30/sacysb", c=ort(r), rs=UMKREIS), "sacysb")
        per, ta = eine(m10, "periods"), eine(m10, "tablea")
        tb = eine(m11, "tableb1")
        e.update(m10_name=(per.Target.iloc[0] if len(per) else ta.Target.iloc[0] if len(ta) else ""), m10_gruppe=(ta.Assoc.iloc[0] if len(ta) else per.MGR.iloc[0] if len(per) else ""),
                 m10_periode=zahl(per.Per.iloc[0]) if len(per) else np.nan, m11_gruppe=tb.Assoc.iloc[0] if len(tb) else "", m11_periode=zahl(tb.Per.iloc[0]) if len(tb) else np.nan,
                 z21_name=z21.Name.iloc[0] if len(z21) else "", z21_periode=zahl(z21.Per.iloc[0]) if len(z21) else np.nan, z21_periode_fehler=zahl(z21.e_Per.iloc[0]) if len(z21) else np.nan,
                 z21_gruppe_sacy=z21.SACYMG.iloc[0].strip("-") if len(z21) else "", z21_wahrsch_sacy=zahl(z21.SACYprob.iloc[0]) if len(z21) else np.nan,
                 z21_gruppe_banyan=z21.BANMG.iloc[0].strip("-") if len(z21) else "", z21_wahrsch_banyan=zahl(z21.BANprob.iloc[0]) if len(z21) else np.nan,
                 z21_rv=zahl(z21["RV-med-ccf"].iloc[0]) if len(z21) else np.nan, z21_rv_n=z21["o_RV-med-ccf"].iloc[0] if len(z21) else "")
        ver = sorted({GRUPPE.get(x, x) for x in (e["m10_gruppe"], e["m11_gruppe"], e["z21_gruppe_sacy"], e["z21_gruppe_banyan"]) if x})
        e["gruppe_veroeffentlicht"] = " ".join(ver)
        elfzeilen.append(e)
        teile = []
        if e["m10_name"]:
            teile.append(f"Messina 2010: {e['m10_name']}, Gruppe {e['m10_gruppe']}" + (f", Periode {e['m10_periode']:.2f} Tage" if np.isfinite(e["m10_periode"]) else ""))
        if e["m11_gruppe"]:
            teile.append(f"Messina 2011: Gruppe {e['m11_gruppe']}" + (f", Periode {e['m11_periode']:.2f} Tage" if np.isfinite(e["m11_periode"]) else ""))
        if e["z21_name"]:
            teile.append(f"Zuniga-Fernandez 2021: {e['z21_name']}, Periode {e['z21_periode']:.2f} +- {e['z21_periode_fehler']:.2f} Tage, Gruppe (SACY) '{e['z21_gruppe_sacy']}'"
                         + (f" {e['z21_wahrsch_sacy']:.3f}" if np.isfinite(e["z21_wahrsch_sacy"]) else "") + f", Gruppe (BANYAN) '{e['z21_gruppe_banyan']}'"
                         + (f" {e['z21_wahrsch_banyan']:.3f}" if np.isfinite(e["z21_wahrsch_banyan"]) else "") + f", RV {e['z21_rv']:.2f} km/s aus {e['z21_rv_n']} Spektren")
        sag(f"  {r.marke} (Gaia DR4 {r.source_id}): Periode im Paper {e['periode_paper']:.2f} Tage, Gruppe im Paper '{e['gruppe_paper']}'" + ("; " + "; ".join(teile) if teile else "; in keinem der drei Kataloge"))
    E = pd.DataFrame(elfzeilen)
    col, knapp = E[E.gruppe_paper == "COL"], E[E.gruppe_paper.str.endswith("knapp")]
    mitz = E[E.z21_name != ""]
    verh = mitz.z21_periode / mitz.periode_paper
    ZAHLEN.update(n_elf_m10=int((E.m10_name != "").sum()), n_elf_m11=int((E.m11_gruppe != "").sum()), n_elf_z21=len(mitz),
                  elf_n_col_paper=len(col), elf_n_col_veroeffentlicht=int((col.gruppe_veroeffentlicht == "COL").sum()), elf_col_wahrsch_min=float(col.z21_wahrsch_sacy.min()),
                  elf_col_wahrsch_banyan_min=float(col.z21_wahrsch_banyan.min()), elf_n_knapp=len(knapp), elf_knapp_source_id=int(knapp.source_id.iloc[0]), elf_knapp_name=knapp.z21_name.iloc[0],
                  elf_knapp_gruppe_veroeffentlicht=knapp.gruppe_veroeffentlicht.iloc[0], elf_knapp_wahrsch_banyan=float(knapp.z21_wahrsch_banyan.iloc[0]),
                  elf_abd_paper_veroeffentlicht=" ".join(E.gruppe_veroeffentlicht[E.gruppe_paper == "ABDMG"]), elf_z21_perioden=" ".join(f"{x:.2f}" for x in mitz.z21_periode),
                  elf_z21_perioden_paper=" ".join(f"{x:.2f}" for x in mitz.periode_paper), elf_z21_verhaeltnis_min=float(verh.min()), elf_z21_verhaeltnis_max=float(verh.max()),
                  elf_z21_abweichung_in_fehlern_max=float(((mitz.z21_periode - mitz.periode_paper).abs() / mitz.z21_periode_fehler).max()))
    sag(f"  Im Paper Columba: {len(col)}, davon als Columba veroeffentlicht: {ZAHLEN['elf_n_col_veroeffentlicht']} (Wahrscheinlichkeit SACY mindestens {ZAHLEN['elf_col_wahrsch_min']:.3f}, "
        f"BANYAN mindestens {ZAHLEN['elf_col_wahrsch_banyan_min']:.3f}); der Stern knapp ausserhalb (Gaia DR4 {ZAHLEN['elf_knapp_source_id']} = {ZAHLEN['elf_knapp_name']}) ist veroeffentlicht als "
        f"'{ZAHLEN['elf_knapp_gruppe_veroeffentlicht']}' (BANYAN {ZAHLEN['elf_knapp_wahrsch_banyan']:.3f}); der AB-Dor-Stern des Papers: '{ZAHLEN['elf_abd_paper_veroeffentlicht']}' (leer = in keinem der drei Kataloge)")
    sag(f"  Perioden bei Zuniga-Fernandez gegen das Paper: {ZAHLEN['elf_z21_perioden']} gegen {ZAHLEN['elf_z21_perioden_paper']} Tage; Verhaeltnis {verh.min():.3f} bis {verh.max():.3f}; "
        f"groesste Abweichung {ZAHLEN['elf_z21_abweichung_in_fehlern_max']:.1f} ihrer Fehler")

    # ------------------------------------------------------------------ 12. SIMBAD
    sag("\n12. SIMBAD (TAP)")
    alle = pd.concat([K, R, U], ignore_index=True)
    liste = ", ".join(f"'Gaia DR3 {x}'" for x in alle.dr3)
    grund = simbad("grund", f"SELECT i.id, b.oid, b.main_id, b.otype, b.sp_type, b.nbref, b.ra, b.dec FROM ident AS i JOIN basic AS b ON b.oid = i.oidref WHERE i.id IN ({liste})")
    lies = lambda datei: pd.read_csv(datei, dtype=str, keep_default_na=False).apply(lambda sp: sp.str.strip())
    if grund is not None:
        oids = ", ".join(sorted(set(grund.oid)))
        typen = simbad("typen", f"SELECT oidref, otype FROM otypes WHERE oidref IN ({oids})")
        namen = simbad("namen", f"SELECT oidref, id FROM ident WHERE oidref IN ({oids})")
        stand = simbad("stand", "SELECT MAX(update_date) AS neueste FROM basic")
        umkreis = lambda r: simbad(f"umkreis_{r.marke}", f"SELECT main_id, otype FROM basic WHERE CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {r.ra0:.6f}, {r.de0:.6f}, {30 / 3600:.6f})) = 1")
        ZAHLEN.update(simbad_herkunft="eigene Abfrage", simbad_quelle=open(f"{ABLAGE}/simbad_grund.tsv").readline().strip("# \n"), simbad_stand=stand.neueste.iloc[0] if stand is not None else "")
    elif os.path.exists(f"{FREMD}/grund.csv"):
        # Kein SIMBAD-Dienst antwortet von hier. Ausgewertet werden die gespeicherten Antworten des Gutachters; die Abfragen stehen daneben (*.adql).
        grund = lies(f"{FREMD}/grund.csv").rename(columns={"gaia_id": "id"})
        typen, namen = lies(f"{FREMD}/typen.csv"), lies(f"{FREMD}/namen.csv")
        abgefragt = set(open(f"{FREMD}/grund.adql", encoding="utf-8").read().split("'")[1::2])
        assert abgefragt == {f"Gaia DR3 {x}" for x in alle.dr3}, "die gespeicherte Abfrage galt nicht genau den 42 Sternen"
        umkreis = lambda r: lies(f"{FREMD}/umkreis_{r.marke}.csv") if os.path.exists(f"{FREMD}/umkreis_{r.marke}.csv") else None
        ZAHLEN.update(simbad_herkunft="gespeicherte Antworten des Gutachters", simbad_quelle=open(f"{FREMD}/abruf.log", encoding="utf-8").readline().strip("- \n"),
                      simbad_stand=lies(f"{FREMD}/stand_basic.csv").neueste.iloc[0])
    if grund is None:
        ZAHLEN["simbad_ausgewertet"] = 0
        sag("  Kein SIMBAD-Dienst antwortet (Strassburg, Harvard, Kapstadt), und es liegt keine Antwort ab. Dieser Teil ist NICHT gerechnet.")
    else:
        grund["dr3"] = grund["id"].str.replace("Gaia DR3 ", "").astype("int64")
        assert grund.dr3.is_unique and set(grund.dr3) <= set(alle.dr3)
        ZAHLEN.update(simbad_ausgewertet=1, simbad_n_gefunden=len(grund))
        sag(f"  Herkunft: {ZAHLEN['simbad_herkunft']} ({ZAHLEN['simbad_quelle']}); juengste Aenderung eines Eintrags in SIMBAD: {ZAHLEN['simbad_stand']}")
        sag(f"  Unter ihrer Gaia-DR3-Kennung gefunden: {len(grund)} von {len(alle)}")
        VERAENDERLICH = ("V*", "EB*", "SB*", "RS*", "BY*", "Ro*", "Er*", "El*", "Pu*", "LP*", "Ir*", "Or*", "TT*", "Y*O", "Ce*", "dS*", "RR*", "Mi*", "CV*", "WU*", "Al*", "bL*", "Ae*", "Be*", "No*", "SN*")
        for r in alle.itertuples():
            g = grund[grund.dr3 == r.dr3]
            if not len(g):
                um = umkreis(r)
                ZAHLEN[f"simbad_{r.marke}_eintrag"] = 0
                ZAHLEN[f"simbad_{r.marke}_umkreis30"] = len(um) if um is not None else -1
                sag(f"  {r.marke} (Gaia DR4 {r.source_id}): kein Eintrag unter der Gaia-DR3-Kennung; im Umkreis von 30 Bogensekunden: "
                    + ("nicht abgefragt" if um is None else ", ".join(um.main_id) if len(um) else "kein Objekt"))
                if r.marke.startswith("K"):
                    zeile[r.marke].update(simbad_name="", simbad_typen="")
                continue
            g = g.iloc[0]
            ty = sorted(set(typen.otype[typen.oidref == g.oid]))
            nm = sorted(set(namen.id[namen.oidref == g.oid]))
            kurz = [n for n in nm if n.split()[0] in ("HD", "HIP", "CCDM", "WDS", "V*", "**", "BD", "CD", "CPD", "StKM", "LSPM", "Wolf", "G")]
            ZAHLEN.update({f"simbad_{r.marke}_eintrag": 1, f"simbad_{r.marke}_name": g.main_id, f"simbad_{r.marke}_typ": g.otype, f"simbad_{r.marke}_typen": " ".join(ty),
                           f"simbad_{r.marke}_arbeiten": g.nbref, f"simbad_{r.marke}_sptyp": g.sp_type, f"simbad_{r.marke}_hd": " ".join(n for n in nm if n.startswith("HD "))})
            if r.marke.startswith("K"):
                zeile[r.marke].update(simbad_name=g.main_id, simbad_typen=" ".join(ty), simbad_arbeiten=g.nbref, simbad_sptyp=g.sp_type)
            sag(f"  {r.marke}: {g.main_id}, Haupttyp {g.otype}, alle Typen [{' '.join(ty)}], Spektraltyp '{g.sp_type}', {g.nbref} Arbeiten; " + ", ".join(kurz)[:260])
        hat = lambda marke, was: any(t in was for t in str(ZAHLEN.get(f"simbad_{marke}_typen", "")).split())
        ZAHLEN.update(simbad_n_kandidaten_eintrag=sum(ZAHLEN.get(f"simbad_{m}_eintrag", 0) for m in K.marke),
                      simbad_kandidaten_ohne=" ".join(m for m in K.marke if not ZAHLEN.get(f"simbad_{m}_eintrag", 0)),
                      simbad_kandidaten_veraenderlich=" ".join(m for m in K.marke if hat(m, VERAENDERLICH)), simbad_regel_veraenderlich=" ".join(m for m in R.marke if hat(m, VERAENDERLICH)),
                      simbad_kandidaten_doppelt=" ".join(m for m in K.marke if hat(m, ("**",))), simbad_regel_doppelt=" ".join(m for m in R.marke if hat(m, ("**",))),
                      simbad_kandidaten_emission=" ".join(m for m in K.marke if hat(m, ("Em*",))), simbad_elf_veraenderlich=" ".join(m for m in U.marke if hat(m, VERAENDERLICH)),
                      simbad_n_elf_eintrag=sum(ZAHLEN.get(f"simbad_{m}_eintrag", 0) for m in U.marke))
        sag(f"  Kandidaten mit Eintrag: {ZAHLEN['simbad_n_kandidaten_eintrag']} von 13 (ohne: [{ZAHLEN['simbad_kandidaten_ohne']}]); als veraenderlich, bedeckend oder spektroskopisch doppelt gefuehrt: "
            f"Kandidaten [{ZAHLEN['simbad_kandidaten_veraenderlich']}], uebrige Regel-Sterne [{ZAHLEN['simbad_regel_veraenderlich']}], die elf [{ZAHLEN['simbad_elf_veraenderlich']}]")
        sag(f"  Als Komponente eines Doppelsterns (**): Kandidaten [{ZAHLEN['simbad_kandidaten_doppelt']}], uebrige Regel-Sterne [{ZAHLEN['simbad_regel_doppelt']}]; mit Emissionslinien (Em*): "
            f"Kandidaten [{ZAHLEN['simbad_kandidaten_emission']}]")
        ks = k.set_index("source_id")
        for m in ZAHLEN["simbad_regel_veraenderlich"].split():
            sid = int(R.source_id[R.marke == m].iloc[0])
            weg = [t for t, ja in (("Schritt 1", bool(ks.schritt1_nachbar[sid])), ("Schritt 2", bool(ks.schritt2[sid])), ("Schritt 4", bool(ks.schritt4_infrarot[sid])),
                                   ("TESS", sid == BEDECKER)) if ja]
            assert weg, f"{m} ist in SIMBAD ein Doppelstern, aber von keinem Schritt entfernt"
            ZAHLEN[f"simbad_{m}_entfernt_durch"] = " und ".join(weg)
            sag(f"  {m} = {ZAHLEN[f'simbad_{m}_name']} (Gaia DR4 {sid}): entfernt durch {' und '.join(weg)}")
        ZAHLEN["simbad_n_regel_veraenderlich"] = len(ZAHLEN["simbad_regel_veraenderlich"].split())
        ZAHLEN["simbad_n_regel_doppelt"] = len(ZAHLEN["simbad_regel_doppelt"].split())
        # Gegenprobe der Namen: HD-Nummer aus dem Tycho-2-Abgleich (Teil 2) gegen die HD-Nummer in SIMBAD
        for m in K.marke:
            hd_s, hd_t = ZAHLEN.get(f"simbad_{m}_hd", "").replace("HD ", "").strip(), zeile[m].get("hd", "")
            if hd_s != hd_t:
                sag(f"  Namen: {m} hat in IV/25 die HD-Nummer '{hd_t}', in SIMBAD '{hd_s}'")
        ZAHLEN["hd_nur_in_iv25"] = " ".join(m for m in K.marke if zeile[m].get("hd", "") and not ZAHLEN.get(f"simbad_{m}_hd", ""))

    # ------------------------------------------------------------------ Ausgabe
    Z = pd.DataFrame(sorted(zeile.values(), key=lambda z: z["kandidat"]))
    Z.to_csv(f"{ERG}/katalogabgleich_kandidaten.csv", index=False)
    B.round(4).to_csv(f"{ERG}/katalogabgleich_begleiter.csv", index=False)
    H.round(4).to_csv(f"{ERG}/katalogabgleich_harps.csv", index=False)
    E.to_csv(f"{ERG}/katalogabgleich_elf.csv", index=False)
    pd.DataFrame(sorted(ZAHLEN.items()), columns=["groesse", "wert"]).to_csv(f"{ERG}/katalogabgleich_zahlen.csv", index=False)
    with open(f"{ERG}/katalogabgleich.log", "w", encoding="utf-8") as f:
        f.write("\n".join(AUS) + "\n")
