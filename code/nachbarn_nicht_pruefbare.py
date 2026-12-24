"""Nachbar-Kontrolle fuer die fuenf nicht pruefbaren Kandidaten, mit Vergleichssternen ausserhalb der Stichprobe.

NACHTRAEGLICH (post hoc, 23. Dezember 2026). Nicht Teil der festgeschriebenen
Plaene. Der Plan dieser Pruefung wurde festgelegt, bevor eine Messreihe eines
Vergleichssterns abgerufen war: ../ergebnisse/nachbarn_nicht_pruefbare_plan.md

Worum es geht: Die festgeschriebene Nachbar-Kontrolle (Zusatzplan 2, Zusatz A,
nachbarn.py) vergleicht einen Stern mit anderen Sternen der Stichprobe, die im
selben Durchgang gemessen wurden. Fuer fuenf der 13 Kandidaten (2, 3, 4, 6, 7)
gab es in den Durchgaengen des Ereignisses keinen solchen Stern ("nicht
pruefbar"). Gaia DR4 veroeffentlicht Einzelmessungen aber fuer alle Quellen.
Dieses Programm holt deshalb Vergleichssterne ausserhalb der Stichprobe und
wendet die festgeschriebene Pruefung (nachbarn.pruefe_ereignis) unveraendert an.

  Teil 1  Gegenprobe (a): derselbe Rechenweg an den acht pruefbaren Kandidaten
          mit den Sternen der Stichprobe muss die Zahlen des festgeschriebenen
          Laufs wiedergeben (zusatz2_ereignisse.csv).
  Teil 2  Die fuenf nicht pruefbaren Kandidaten: je die acht naechsten Quellen
          mit G < 13 im Abstand von 10 Bogensekunden bis 0,7 Grad, die nicht
          zur Stichprobe gehoeren; benutzt werden die sechs naechsten mit
          mindestens zehn gueltigen Messungen. Reinigung mit der
          festgeschriebenen Regel (reinigung.bereinige), unveraendert.
  Teil 3  Kandidat 6 und sein Begleiter (G = 15,1, 21 Bogensekunden): eigene
          Rechnung, weil der Begleiter ein anderes Messfenster hat. Die
          Bedingungen G2 und G6 der Reinigungsregel sind hier durch den beim
          Begleiter haeufigsten Wert des Kennzeichens ersetzt.
  Gegenprobe (b): dieselbe Pruefung an jedem Besuch des Kandidaten ausserhalb
          des Ereignisses, als waere er ein Ereignis derselben Staerke.

Aussagekraft: "allein" gilt nur dann als aussagekraeftig, wenn eine gemeinsame
Verdunkelung von der halben Staerke des Ereignisses den dreifachen Fehler
erreicht haette (erwartetes Sigma mindestens 3).

Die Pruefung sieht nur Stoerungen, die mehrere Sterne eines Durchgangs
gemeinsam treffen. Fehler, die am einzelnen Stern haengen (Messfenster,
Belichtungssteuerung heller Sterne, Eichung bei seiner Helligkeit), sieht sie
nicht.

Eingaben:  ../daten/messreihen/alle_messreihen.pkl (nicht im Archiv),
           ../ergebnisse/kandidaten_verdunkelungen.csv, zusatz2_ereignisse.csv,
           zusatz2_sterne.csv, ../daten/stichprobe_dr4.csv
Abrufe:    ../daten/messreihen/nachbarn_nicht_pruefbare/ (Antworten des
           Gaia-Archivs ohne Anmeldung; Messreihen, nicht im Archiv)
Ausgaben:  ../ergebnisse/nachbarn_nicht_pruefbare.csv         (je Kandidat)
           ../ergebnisse/nachbarn_nicht_pruefbare_sterne.csv  (je Vergleichsstern)
           ../ergebnisse/nachbarn_nicht_pruefbare_zahlen.csv  (Kennzahlen fuer das Paper)
           ../ergebnisse/nachbarn_nicht_pruefbare.log

Aufruf im Ordner code:  python nachbarn_nicht_pruefbare.py [--abruf]
(ohne --abruf werden nur schon gespeicherte Antworten benutzt)

Ergaenzung vom 24. Dezember 2026, NACH dem Ergebnis geschrieben und nicht Teil
des Plans: Drei der 30 benutzten Vergleichssterne sind selbst veraenderlich
(uebliche Schwankung 5 bis 9 %). Die Pruefung gewichtet jede Messung mit der
Schwankung ihres Sterns und haengt kaum an ihnen, das einfache Mittel in
Prozent aber wird von ihnen bestimmt. Das Programm gibt deshalb zusaetzlich,
als Beschreibung ohne Urteil, dieselben Groessen ohne Vergleichssterne aus,
deren Schwankung ueber der Grenze liegt, die die Suche an ihre eigenen Sterne
stellt (suche.STREU_MAX, 2 %). Die Urteile und alle Zahlen des Plans bleiben
davon unberuehrt (Schluessel mit "ruhig" in der Zahlentabelle).

Ergaenzung 2 vom 24. Dezember 2026, ebenfalls NACH dem Ergebnis und nicht Teil
des Plans, angeregt von der fuenfzehnten Runde der internen Nachpruefung
(Schluessel mit "e2" in der Zahlentabelle; Beschreibung ohne Urteil):
(1) dieselbe Pruefung nur mit den Vergleichsmessungen aus derselben
Detektorreihe und demselben Teleskop wie der Kandidat; (2) nur mit
Vergleichssternen heller als G = 12, die wie die Kandidaten mit verkuerzter
Belichtung aufgenommen werden; (3) mit der mittleren Staerke des Ereignisses
in G (Spalte g der Kandidatentabelle) statt des tiefsten Besuchs (Spalte
ausschlag), mit dem das festgeschriebene Programm rechnet; (4) die Verteilung
der Kennzahl der Pruefung und des Mittels der ruhigen Vergleichssterne in den
Besuchen ausserhalb der Ereignisse (dieselben Besuche wie in Gegenprobe (b)).
Die Urteile und alle Zahlen des Plans bleiben davon unberuehrt.
"""
import os
import sys
import time

import numpy as np
import pandas as pd
import requests

import gutachten_gemeinsam as gg
import nachbarn
import reinigung as rg
import suche
import trefferquote as tq

ERG = "../ergebnisse"
ORDNER = "../daten/messreihen/nachbarn_nicht_pruefbare"
TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
DATEN = "https://gea.esac.esa.int/data-server/data"
G_GRENZE = 13.0            # Vergleichssterne: heller als G = 13 (gleiches Messfenster wie die Kandidaten)
N_HOLEN = 8                # die acht naechsten werden geholt
N_BENUTZEN = 6             # die sechs naechsten mit genug Messungen werden benutzt
RADIUS_GRAD = nachbarn.ABSTAND_MAX / 3600.0
BEGLEITER6_ABSTAND = 21.1  # Bogensekunden, aus dem Katalogabgleich (El-Badry u. a. 2021)
BEGLEITER6_G = 15.07
ABRUF = "--abruf" in sys.argv
NUR_TEIL1 = "--nur-teil1" in sys.argv   # nur die Gegenproben an den acht pruefbaren Kandidaten, ohne Abruf; schreibt nichts
ZUEGE = 100_000
STARTWERT = 20261219       # wie in kandidaten_durchgaenge.py
AUS = []


def sag(text=""):
    print(text, flush=True)
    AUS.append(text)


# --- Abrufe -------------------------------------------------------------------
def tap(adql, datei, versuche=5):
    """Anonyme synchrone ADQL-Abfrage am Gaia-Archiv; die Antwort wird gespeichert und wiederverwendet."""
    ziel = f"{ORDNER}/{datei}"
    if not (os.path.exists(ziel) and os.path.getsize(ziel) > 0):
        if not ABRUF:
            raise SystemExit(f"{ziel} fehlt; Aufruf mit --abruf")
        letzter = ""
        for v in range(versuche):
            try:
                r = requests.post(TAP, data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql}, timeout=170)
                if r.status_code == 200 and not r.text.lstrip().startswith("<"):
                    with open(ziel, "w", encoding="utf-8") as f:
                        f.write(r.text)
                    break
                letzter = f"HTTP {r.status_code}"
            except Exception as fehler:                                   # Netzfehler: noch einmal versuchen
                letzter = str(fehler)[:120]
            time.sleep(10 * (v + 1))
        else:
            raise SystemExit(f"Abfrage {datei} gescheitert: {letzter}")
    return pd.read_csv(ziel)


def hole_stern(sid, versuche=2):
    """Einzelphotometrie einer Quelle (Gaia DR4, ohne Anmeldung); die Antwort wird gespeichert und wiederverwendet.
    Rueckgabe: Pfad der Datei oder None, wenn das Archiv nicht geliefert hat."""
    ziel = f"{ORDNER}/stern_{int(sid)}.csv"
    if os.path.exists(ziel) and os.path.getsize(ziel) > 0:
        return ziel
    if not ABRUF:
        return None
    for v in range(versuche):
        t0 = time.time()
        try:
            r = requests.post(DATEN, data={"ID": f"Gaia DR4 {int(sid)}", "RETRIEVAL_TYPE": "EPOCH_PHOTOMETRY",
                                           "DATA_STRUCTURE": "DATAMODEL_STANDARD", "FORMAT": "csv"}, timeout=300)
            # Angenommen wird nur eine Tabelle mit den Spalten source_id und g_obs_time und mindestens einer Zeile.
            # Berichtigt am 24.12.2026: Die Tabelle des Archivs beginnt mit der Spalte solution_id, nicht mit source_id;
            # die erste Fassung dieser Pruefung (Anfang der Antwort gleich "source_id") wies deshalb jede Antwort ab.
            kopf = r.content[:4000].split(b"\n", 1)[0].strip().split(b",")
            if r.status_code == 200 and b"source_id" in kopf and b"g_obs_time" in kopf and r.content.count(b"\n") > 1:
                with open(ziel, "wb") as f:
                    f.write(r.content)
                print(f"    geholt: {int(sid)}, {len(r.content)} Bytes in {time.time() - t0:.0f} s", flush=True)
                return ziel
            letzter = f"HTTP {r.status_code}"
        except Exception as fehler:
            letzter = str(fehler)[:120]
        print(f"    Abruf {int(sid)}, Versuch {v + 1}: {letzter} nach {time.time() - t0:.0f} s", flush=True)
        time.sleep(15)
    return None


def lies_stern(sid):
    """Alle Spalten der gespeicherten Einzelphotometrie einer Quelle (eine Zeile je Durchgang)."""
    d = pd.read_csv(f"{ORDNER}/stern_{int(sid)}.csv")
    return d[d.source_id == int(sid)].reset_index(drop=True)


def umgebung(e, ort):
    """Quellen mit G < 13 um einen Kandidaten, nach Abstand geordnet (gespeicherte Antwort des Archivs)."""
    o = ort.loc[int(e.source_id)]
    u = tap(f"SELECT TOP 80 source_id, ra, dec, phot_g_mean_mag, bp_rp, parallax, "
            f"DISTANCE(POINT('ICRS', ra, dec), POINT('ICRS', {o.ra:.7f}, {o.dec:.7f})) AS abstand_grad "
            f"FROM gaiadr4.gaia_source WHERE 1 = CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {o.ra:.7f}, {o.dec:.7f}, {RADIUS_GRAD:.4f})) "
            f"AND phot_g_mean_mag < {G_GRENZE:.1f} ORDER BY abstand_grad", f"umgebung_K{e.nr:02d}.csv")
    assert len(u) > 0 and (u.phot_g_mean_mag < G_GRENZE).all() and (u.abstand_grad <= RADIUS_GRAD + 1e-6).all(), "Bedingung der Abfrage nicht erfuellt"
    assert (u.source_id == int(e.source_id)).any(), "der Kandidat selbst fehlt in der Antwort"   # Probe: die Abfrage trifft die richtige Stelle
    return u.assign(abstand=3600 * u.abstand_grad).sort_values("abstand").reset_index(drop=True)


def begleiter6(e, ort):
    """Der Begleiter von Kandidat 6 in Gaia DR4 (Abstand, Helligkeit und Parallaxe muessen passen, genau eine Quelle)."""
    sid = int(e.source_id)
    o = ort.loc[sid]
    u = tap(f"SELECT source_id, ra, dec, phot_g_mean_mag, bp_rp, parallax, pmra, pmdec, "
            f"DISTANCE(POINT('ICRS', ra, dec), POINT('ICRS', {o.ra:.7f}, {o.dec:.7f})) AS abstand_grad "
            f"FROM gaiadr4.gaia_source WHERE 1 = CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {o.ra:.7f}, {o.dec:.7f}, 0.012))", "umgebung_K06_begleiter.csv")
    assert (u.source_id == sid).any() and (u.abstand_grad <= 0.012 + 1e-6).all()
    u = u.assign(abstand=3600 * u.abstand_grad)
    k6 = u[u.source_id == sid].iloc[0]
    bg = u[(np.abs(u.abstand - BEGLEITER6_ABSTAND) < 1.0) & (np.abs(u.phot_g_mean_mag - BEGLEITER6_G) < 0.3) & (np.abs(u.parallax - k6.parallax) < 1.0)]
    assert len(bg) == 1, f"Begleiter nicht eindeutig: {len(bg)}"
    # Die Kennnummer aus der Spalte nehmen: eine Zeile mit lauter Zahlen wird zu Gleitkommazahlen, und die geben 19 Stellen nicht genau wieder.
    return k6, bg.iloc[0], int(bg.source_id.iloc[0])


# --- Rechenweg ----------------------------------------------------------------
def aus_speicher(a, zeilen):
    """Bereinigte Einzelmessungen eines Sterns der Stichprobe (schneller Rechenweg aus trefferquote.py,
    dort mit den festgeschriebenen Programmen verglichen)."""
    d = a.iloc[zeilen].sort_values("g_obs_time")
    g, _, _ = tq.bereinige_schnell(*(d[k].values.astype(float) for k in ("g_flux", "bp_flux", "rp_flux")),
                                   d.g0.values, d.bp0.values, d.rp0.values)
    return pd.DataFrame({"g_obs_time": d.g_obs_time.values.astype(float), "g_flux": g, "transit_id": d.transit_id.values})


def ereigniszeiten(b, e):
    """Durchgaenge des Ereignisses, wie im festgeschriebenen Lauf (zusatz2_lauf.py)."""
    return b.g_obs_time[(b.g_obs_time >= e.beginn - 0.5) & (b.g_obs_time <= e.ende + 0.5) & b.g_flux.notna()].values


def gleichzeitig(m, zeiten):
    """Zeilen von m (Einzelmessungen der Vergleichssterne), die innerhalb von 60 s um eine der Zeiten liegen."""
    drin = np.zeros(len(m), bool)
    for t in zeiten:
        drin |= np.abs(m.zeit.values - t) * 86400 < nachbarn.GLEICHZEITIG
    return drin


def erwartetes_sigma(m, zeiten, staerke):
    """Sigma, das eine gemeinsame Verdunkelung von der halben Staerke des Ereignisses ergaebe."""
    x = m[gleichzeitig(m, zeiten)]
    if len(x) == 0:
        return np.nan
    return float((nachbarn.GEMEINSAM_ANTEIL * staerke / x.streu.values).sum() / np.sqrt(len(x)))


def einzel(b, sid):
    """nachbarn.einzelmessungen() unveraendert, dazu die uebliche Schwankung des Sterns als Spalte."""
    m = nachbarn.einzelmessungen(b, sid)
    if m is None:
        return None
    return m.assign(streu=1.4826 * np.median(np.abs(m.rel.values)))


def fehlalarm(b_kandidat, e, m):
    """Gegenprobe (b): jeder Besuch des Kandidaten ausserhalb des Ereignisses als Ereignis derselben Staerke."""
    k = b_kandidat.dropna(subset=["g_obs_time", "g_flux"]).sort_values("g_obs_time")
    gruppe = np.concatenate([[0], np.cumsum(np.diff(k.g_obs_time.values) > suche.PAAR_STUNDEN / 24.0)])
    zahl = {"gemeinsam": 0, "allein": 0, "nicht_pruefbar": 0}
    for _, v in k.assign(gruppe=gruppe).groupby("gruppe"):
        t = v.g_obs_time.values
        if t.max() >= e.beginn - 0.5 and t.min() <= e.ende + 0.5:
            continue
        zahl[nachbarn.pruefe_ereignis(m, t, -1, e.ausschlag)["nachbar"]] += 1
    return zahl


def besuche_geteilt(b_kandidat, e, m):
    """Punkt 6 des Plans: die Vergleichsmessungen m, geordnet nach den Besuchen des Kandidaten.

    Ein Besuch = Durchgaenge des Kandidaten im Abstand von weniger als suche.PAAR_STUNDEN. Zurueck: zwei Listen von
    (z, rel) je Besuch mit mindestens einer Vergleichsmessung, erst die Besuche im Ereignis, dann die uebrigen.
    Vorzeichen: positiv = dunkler. Ein Besuch zaehlt zum Ereignis, wenn einer seiner Durchgaenge im Zeitraum des
    Ereignisses liegt (wie in ereigniszeiten()); die Vergleichsmessungen im Ereignis sind damit genau die, die auch
    nachbarn.pruefe_ereignis() benutzt, wenn man die Durchgaenge des Besuchs ausserhalb des Zeitraums weglaesst."""
    k = b_kandidat.dropna(subset=["g_obs_time", "g_flux"]).sort_values("g_obs_time")
    t = k.g_obs_time.values
    gruppe = np.concatenate([[0], np.cumsum(np.diff(t) > suche.PAAR_STUNDEN / 24.0)])
    drin, sonst = [], []
    for g in np.unique(gruppe):
        tt = t[gruppe == g]
        im = (tt >= e.beginn - 0.5) & (tt <= e.ende + 0.5)
        if im.any():
            x = m[gleichzeitig(m, tt[im])]
            if len(x):
                drin.append((-x.z.values, -x.rel.values))
        if (~im).any():
            x = m[gleichzeitig(m, tt[~im])]
            if len(x):
                sonst.append((-x.z.values, -x.rel.values))
    return drin, sonst


def kennzahlen(teile, besuchsweise, zuege=None, start=STARTWERT):
    """Punkt 6: die zwei Kennzahlen aus kandidaten_durchgaenge.gegenprobe() fuer eine Liste von Kandidaten.

    teile: je Kandidat (Besuche im Ereignis, uebrige Besuche) aus besuche_geteilt(). Kennzahl = Summe der z durch die
    Wurzel der Anzahl; Mittel in Prozent. Zufallsvergleich: besuchsweise=False zieht einzelne Messungen aus den uebrigen
    gemeinsamen Durchgaengen (wie das bisherige Programm), besuchsweise=True zieht ganze Besuche, so viele wie das
    Ereignis hat (die Vergleichssterne eines Durchgangs sind nicht unabhaengig; genau das wird geprueft)."""
    zuege = ZUEGE if zuege is None else zuege
    teile = [(d, s) for d, s in teile if d and s]
    n = sum(len(z) for d, _ in teile for z, _ in d)
    if n == 0:
        return None
    rng = np.random.default_rng(start)
    beob_z = sum(z.sum() for d, _ in teile for z, _ in d) / np.sqrt(n)
    beob_rel = sum(r.sum() for d, _ in teile for _, r in d) / n
    sz, sr, sn = np.zeros(zuege), np.zeros(zuege), np.zeros(zuege)
    for d, s in teile:
        if besuchsweise:
            oz = np.array([z.sum() for z, _ in s]); orel = np.array([r.sum() for _, r in s]); on = np.array([len(z) for z, _ in s], float)
            wahl = rng.integers(0, len(s), size=(zuege, len(d)))
            sz += oz[wahl].sum(axis=1); sr += orel[wahl].sum(axis=1); sn += on[wahl].sum(axis=1)
        else:
            az = np.concatenate([z for z, _ in s]); ar = np.concatenate([r for _, r in s])
            k = sum(len(z) for z, _ in d)
            wahl = rng.integers(0, len(az), size=(zuege, k))
            sz += az[wahl].sum(axis=1); sr += ar[wahl].sum(axis=1); sn += k
    zz, rr = sz / np.sqrt(sn), sr / sn
    return {"kandidaten": len(teile), "besuche": sum(len(d) for d, _ in teile), "messungen": n, "kennzahl": float(beob_z),
            "mittel_prozent": 100 * float(beob_rel), "zufall_streuung": float(zz.std()), "p_kennzahl": float((zz >= beob_z).mean()),
            "zufall_mittel_fehler": 100 * float(rr.std()), "p_mittel": float((rr >= beob_rel).mean()),
            "dunkler": int(sum(sum(r.sum() for _, r in d) > 0 for d, _ in teile))}


def sag_kennzahlen(titel, teile):
    """Beide Zufallsvergleiche ausgeben; zurueck (einzeln, besuchsweise)."""
    a, b = kennzahlen(teile, False), kennzahlen(teile, True)
    if a is None:
        sag(f"  {titel}: keine Vergleichsmessungen")
        return None, None
    sag(f"  {titel}: {a['kandidaten']} Kandidaten, {a['besuche']} Besuche, {a['messungen']} Vergleichsmessungen in den Ereignissen; "
        f"Kennzahl {a['kennzahl']:+.2f}, Mittel {a['mittel_prozent']:+.3f} % (positiv = dunkler), dunkler bei {a['dunkler']} von {a['kandidaten']}")
    sag(f"      Zufall, einzelne Messungen gezogen: Streuung der Kennzahl {a['zufall_streuung']:.2f}, P = {a['p_kennzahl']:.5f}; "
        f"Mittel +- {a['zufall_mittel_fehler']:.3f} %, P = {a['p_mittel']:.5f}")
    sag(f"      Zufall, ganze Besuche gezogen:     Streuung der Kennzahl {b['zufall_streuung']:.2f}, P = {b['p_kennzahl']:.5f}; "
        f"Mittel +- {b['zufall_mittel_fehler']:.3f} %, P = {b['p_mittel']:.5f}")
    return a, b


def masken_schwach(d, art=None, fenster=None):
    """Wie reinigung.masken(), aber G2 (Art der Bildauswertung) und G6 (Messfenster) mit dem beim Stern
    haeufigsten Wert des Kennzeichens statt mit dem Wert heller Sterne. Mit art=rg.BILDAUSWERTUNG und
    fenster=rg.ACQ_FENSTER_2D ist es die festgeschriebene Regel (wird unten geprueft)."""
    p = d.transit_proc_flags.values.astype(int)
    a = d.transit_acq_flags.values.astype(int)
    c = rg._felder(d.phot_ccd_proc_flags, 12)
    x = rg._felder(d.xp_ccd_info_flags, 2)
    af = np.bitwise_or.reduce(c[:, 1:10], axis=1)
    gf, bf, rf = (d[k].values.astype(float) for k in ("g_flux", "bp_flux", "rp_flux"))
    art = int(pd.Series(p & 15).mode().iloc[0]) if art is None else art
    fenster = int(pd.Series(a & rg.ACQ_FENSTER_2D).mode().iloc[0]) if fenster is None else fenster
    stufen = {"alle Durchgaenge": np.ones(len(d), bool)}
    g = np.isfinite(gf) & (d.g_n_obs.values >= rg.G_DETEKTOREN_MIN)
    stufen["G1 (Fluss da, mindestens 8 Detektoren)"] = g.copy()
    g &= (p & 15) == art
    stufen["G2 (haeufigste Bildauswertung)"] = g.copy()
    g &= (p & rg.PROC_FARBE) == 0
    g &= (p & rg.PROC_STOERUNG) == 0
    g &= (af & rg.AF_STOERUNG) == 0
    stufen["G3 bis G5"] = g.copy()
    g &= (a & rg.ACQ_FENSTER_2D) == fenster
    stufen["G6 (haeufigstes Messfenster)"] = g.copy()
    bp = np.isfinite(bf) & ((a & (1 << 1 | 1 << 3)) == 0) & ((c[:, 10] & rg.XP_STOERUNG) == 0) & (x[:, 0] == 0)
    rp = np.isfinite(rf) & ((a & (1 << 0 | 1 << 2)) == 0) & ((c[:, 11] & rg.XP_STOERUNG) == 0) & (x[:, 1] == 0)
    with np.errstate(divide="ignore", invalid="ignore"):
        q = (bf + rf) / gf
    da = np.isfinite(q)
    if da.sum() >= 5:
        rel = q / np.median(q[da]) - 1.0
        streu = 1.4826 * np.median(np.abs(rel[da]))
        schlecht = da & (np.abs(rel) > max(rg.PASS_MIN, rg.PASS_SIGMA * streu))
        g &= ~schlecht
        bp &= ~schlecht
        rp &= ~schlecht
    stufen["G7 (Passprobe)"] = g.copy()
    return g, bp, rp, art, fenster, stufen


def reihen_gleich(b_kandidat, zeiten, m):
    """Wie viele der gleichzeitigen Vergleichsmessungen liefen ueber dieselbe Detektorreihe und dasselbe Teleskop?"""
    k = b_kandidat[b_kandidat.g_obs_time.isin(zeiten)]
    tel, reihe = nachbarn.teleskop_und_reihe(k.transit_id.values)
    x = m[gleichzeitig(m, zeiten)]
    n = 0
    for r in x.itertuples():
        i = int(np.argmin(np.abs(k.g_obs_time.values - r.zeit)))
        n += int(tel[i] == r.teleskop and reihe[i] == r.reihe)
    return n, len(x)


def ergaenzung2(b_kandidat, e, zeiten, alle, ruhig, g_kandidat):
    """Ergaenzung 2 vom 24.12.2026 (NACH dem Ergebnis, nicht Teil des Plans; siehe Kopf des Programms).

    Zurueck: Zahlen je Kandidat (Varianten 1 bis 3) und, fuer Variante 4, die Kennzahl der Pruefung je Besuch
    ausserhalb des Ereignisses (alle Vergleichssterne) sowie das Mittel der ruhigen Vergleichssterne je Besuch,
    ausserhalb und im Ereignis (in Prozent, positiv = dunkler)."""
    def urteil(r, se):
        return r["nachbar"] if r["nachbar"] != "allein" else ("allein" if se >= nachbarn.GEMEINSAM_SIGMA else "allein_nicht_aussagekraeftig")

    aus = {}
    k = b_kandidat[b_kandidat.g_obs_time.isin(zeiten)]
    tel, reihe = nachbarn.teleskop_und_reihe(k.transit_id.values)
    x = alle[gleichzeitig(alle, zeiten)]
    naechster = [int(np.argmin(np.abs(k.g_obs_time.values - r.zeit))) for r in x.itertuples()]
    gleich = np.array([tel[i] == r.teleskop and reihe[i] == r.reihe for i, r in zip(naechster, x.itertuples())], bool)
    for name, sub in (("reihe", x[gleich]), ("hell", alle[alle.gmag < 12.0])):
        r = nachbarn.pruefe_ereignis(sub if len(sub) else None, zeiten, -1, e.ausschlag)
        se = erwartetes_sigma(sub, zeiten, e.ausschlag) if len(sub) else np.nan
        aus.update({f"{name}_sterne": int(sub.source_id.nunique()) if len(sub) else 0, f"{name}_messungen": r["nachbar_n"],
                    f"{name}_sigma_dunkler": np.nan if r["nachbar_n"] == 0 else round(r["nachbar_sigma"], 4),     # mehr Stellen als gedruckt: kein zweites Runden
                    f"{name}_sigma_erwartet": np.nan if not np.isfinite(se) else round(se, 3), f"{name}_urteil": urteil(r, se)})
    aus["hell_g_min_abstand_mag"] = round(float((alle.gmag - g_kandidat).min()), 2)      # um wie viel der hellste Vergleichsstern schwaecher ist als der Kandidat
    r = nachbarn.pruefe_ereignis(alle, zeiten, -1, e.g)
    se = erwartetes_sigma(alle, zeiten, e.g)
    aus.update({"mittelstaerke_prozent": round(100 * e.g, 3), "mittelstaerke_sigma_erwartet": round(se, 3), "mittelstaerke_urteil": urteil(r, se)})
    kb = b_kandidat.dropna(subset=["g_obs_time", "g_flux"]).sort_values("g_obs_time")
    gruppe = np.concatenate([[0], np.cumsum(np.diff(kb.g_obs_time.values) > suche.PAAR_STUNDEN / 24.0)])
    sigma_sonst, mittel_sonst, fa_mittelstaerke = [], [], 0
    for _, v in kb.assign(gruppe=gruppe).groupby("gruppe"):
        t = v.g_obs_time.values
        if t.max() >= e.beginn - 0.5 and t.min() <= e.ende + 0.5:
            continue
        r = nachbarn.pruefe_ereignis(alle, t, -1, e.ausschlag)
        if r["nachbar_n"] > 0:
            sigma_sonst.append(r["nachbar_sigma"])
            fa_mittelstaerke += int(nachbarn.pruefe_ereignis(alle, t, -1, e.g)["nachbar"] == "gemeinsam")
        rq = nachbarn.pruefe_ereignis(ruhig if len(ruhig) else None, t, -1, e.ausschlag)
        if rq["nachbar_n"] > 0:
            mittel_sonst.append(100 * rq["nachbar_rel"])
    aus["mittelstaerke_gegenprobe_gemeinsam"] = fa_mittelstaerke
    mittel_ereignis = [100 * float(np.mean(rel)) for _, rel in besuche_geteilt(b_kandidat, e, ruhig)[0]]
    return aus, sigma_sonst, mittel_sonst, mittel_ereignis


def main():
    os.makedirs(ORDNER, exist_ok=True)
    sag("NACHTRAEGLICH (post hoc), 23.12.2026. Plan: ergebnisse/nachbarn_nicht_pruefbare_plan.md (vor dem Abruf festgelegt).")
    sag("Nachbar-Kontrolle mit Vergleichssternen ausserhalb der Stichprobe; Pruefung: nachbarn.pruefe_ereignis, unveraendert.")
    stich = pd.read_csv("../daten/stichprobe_dr4.csv")
    drin = set(stich.source_id)
    ort = stich.set_index("source_id")
    erg = pd.read_csv(f"{ERG}/kandidaten_verdunkelungen.csv")
    erg = erg[erg.source_id.isin(gg.KANDIDATEN)].assign(nr=lambda d: d.source_id.map(gg.NUMMER)).sort_values("nr").reset_index(drop=True)
    assert len(erg) == 13
    fest = pd.read_csv(f"{ERG}/zusatz2_ereignisse.csv")
    offen = [e for e in erg.itertuples() if e.nachbar_kontrolle == "nicht_pruefbar"]
    assert [e.nr for e in offen] == [2, 3, 4, 6, 7]

    # --- Abrufphase: erst wenn alle Messreihen da sind, wird gerechnet ------------
    wahl = {}
    for e in offen:
        u = umgebung(e, ort)
        wahl[e.nr] = (u, u[(u.abstand >= nachbarn.ABSTAND_MIN) & ~u.source_id.isin(drin)].head(N_HOLEN).reset_index(drop=True))
    k6, bg, bg_id = begleiter6(erg[erg.nr == 6].iloc[0], ort)
    assert int(erg[erg.nr == 6].source_id.iloc[0]) == 5773607957721186560
    liste = [(6, bg_id)] + [(nr, int(x)) for nr, (_, w) in wahl.items() for x in w.source_id]
    fehlt, in_folge = [], 0
    for nr, x in ([] if NUR_TEIL1 else liste):
        if in_folge >= 2:                      # zwei Quellen in Folge ohne Antwort: das Archiv liefert gerade nicht, nicht weiter belasten
            fehlt.append((nr, x))
            continue
        if hole_stern(x) is None:
            fehlt.append((nr, x))
            in_folge += 1
        else:
            in_folge = 0
    if fehlt:
        raise SystemExit(f"Abrufphase unvollstaendig: {len(fehlt)} von {len(liste)} Messreihen fehlen noch. Nichts gerechnet, nichts geschrieben.")
    brauchbar = set(pd.read_csv(f"{ERG}/zusatz2_sterne.csv").query("brauchbar == True").source_id)
    a = pd.read_pickle(tq.SPEICHER)
    zeilen = a.groupby("source_id").indices
    kand = {int(e.source_id): aus_speicher(a, zeilen[int(e.source_id)]) for e in erg.itertuples()}

    # --- Teil 1: Gegenprobe (a) -------------------------------------------------
    sag()
    sag("Teil 1, Gegenprobe (a): derselbe Rechenweg an den pruefbaren Kandidaten mit den Sternen der Stichprobe")
    p = nachbarn.paare(stich)
    partner = pd.concat([p.rename(columns={"a": "x", "b": "y"}), p.rename(columns={"b": "x", "a": "y"})])
    nach = partner.groupby("x").y.apply(set).to_dict()
    stimmt = 0
    e2_fest_gleich = 0
    pruefbar = []
    teile_acht = []
    for e in erg.itertuples():
        sid = int(e.source_id)
        f = fest[(fest.source_id == sid) & (fest.richtung == -1) & (np.abs(fest.beginn - e.beginn) < 1e-6)].iloc[0]
        teile = [einzel(aus_speicher(a, zeilen[n]), n) for n in sorted(nach.get(sid, ())) if n in brauchbar and n in zeilen]
        teile = [t for t in teile if t is not None]
        r = nachbarn.pruefe_ereignis(pd.concat(teile) if teile else None, ereigniszeiten(kand[sid], e), -1, e.ausschlag)
        gleich = (r["nachbar"] == f.nachbar and r["nachbar_n"] == int(f.nachbar_n)
                  and (r["nachbar_n"] == 0 or (abs(r["nachbar_rel"] - f.nachbar_rel) < 1e-6 and abs(r["nachbar_sigma"] - f.nachbar_sigma) < 1e-4)))
        stimmt += int(gleich)
        # Ergaenzung 2 (nach dem Ergebnis): dasselbe mit der mittleren Staerke statt des tiefsten Besuchs
        e2_fest_gleich += int(nachbarn.pruefe_ereignis(pd.concat(teile) if teile else None, ereigniszeiten(kand[sid], e), -1, e.g)["nachbar"] == f.nachbar)
        if f.nachbar != "nicht_pruefbar":
            pruefbar.append(e.nr)
            teile_acht.append(besuche_geteilt(kand[sid], e, pd.concat(teile)))
        sag(f"  Kandidat {e.nr:2d}: festgeschrieben {f.nachbar} (n = {int(f.nachbar_n)}"
            + (f", Mittel {100 * f.nachbar_rel:+.2f} %, Sigma {f.nachbar_sigma:+.2f}" if f.nachbar_n > 0 else "")
            + f"); hier {r['nachbar']} (n = {r['nachbar_n']}"
            + (f", Mittel {100 * r['nachbar_rel']:+.2f} %, Sigma {r['nachbar_sigma']:+.2f}" if r["nachbar_n"] > 0 else "")
            + f"): {'stimmt' if gleich else 'WEICHT AB'}")
    sag(f"  Uebereinstimmung mit dem festgeschriebenen Lauf: {stimmt} von 13 (pruefbar dort: Kandidaten {', '.join(map(str, pruefbar))})")
    assert [e.nr for e in offen] == [e.nr for e in erg.itertuples() if e.nr not in pruefbar]
    del a
    sag()
    sag("  Punkt 6, Gegenprobe des Rechenwegs: die zwei Kennzahlen fuer die acht pruefbaren Kandidaten (Sterne der Stichprobe)")
    acht_e, acht_b = sag_kennzahlen("acht pruefbare Kandidaten", teile_acht)
    alt = pd.read_csv(f"{ERG}/kandidaten_nachbarn_gegenprobe.csv").iloc[0]
    passt = (acht_e["messungen"] == int(alt.messungen) and abs(acht_e["kennzahl"] - alt.auffaelligkeit) < 1e-6
             and abs(acht_e["mittel_prozent"] - alt.mittel_prozent) < 1e-6 and acht_e["dunkler"] == int(alt.vorzeichen_positiv)
             and abs(acht_e["p_kennzahl"] - alt.p_auffaelligkeit) < 0.002 and abs(acht_e["p_mittel"] - alt.p_mittel) < 0.006)
    sag(f"  kandidaten_nachbarn_gegenprobe.csv: {int(alt.messungen)} Messungen, Kennzahl {alt.auffaelligkeit:+.2f}, Mittel {alt.mittel_prozent:+.3f} %, "
        f"P = {alt.p_auffaelligkeit:.5f} und {alt.p_mittel:.5f}: {'wiedergegeben' if passt else 'WEICHT AB'}")
    assert passt, "Punkt 6: die Kennzahlen der acht pruefbaren Kandidaten weichen vom bisherigen Programm ab"
    # Diese Tabelle haengt nur an den gespeicherten Messreihen der Stichprobe, nicht am Abruf der neuen Vergleichssterne.
    pd.DataFrame([{"zufallsvergleich": art, **d} for art, d in (("einzelne_messungen", acht_e), ("ganze_besuche", acht_b))]).to_csv(
        f"{ERG}/kandidaten_nachbarn_gegenprobe_besuche.csv", index=False)
    if NUR_TEIL1:
        open(f"{ERG}/kandidaten_nachbarn_gegenprobe_besuche.log", "w", encoding="utf-8").write("\n".join(AUS) + "\n")
        return

    # --- Teil 2: Vergleichssterne ausserhalb der Stichprobe ---------------------
    sag()
    sag(f"Teil 2: die nicht pruefbaren Kandidaten ({', '.join(str(e.nr) for e in offen)}) mit Vergleichssternen ausserhalb der Stichprobe")
    sag(f"  Auswahl: die {N_HOLEN} naechsten Quellen mit G < {G_GRENZE:.0f}, {nachbarn.ABSTAND_MIN:.0f} Bogensekunden bis {RADIUS_GRAD:.1f} Grad, nicht in der Stichprobe; "
        f"benutzt die {N_BENUTZEN} naechsten mit mindestens zehn gueltigen Messungen")
    zeilen_k, zeilen_s, zahlen = [], [], {}
    probe_id = None
    teile_neu = {}
    teile_ruhig = {}           # Ergaenzung vom 24.12.2026 (nach dem Ergebnis): ohne veraenderliche Vergleichssterne
    e2_sigma, e2_mittel, e2_ereignis = [], [], []     # Ergaenzung 2 vom 24.12.2026 (nach dem Ergebnis)
    for e in offen:
        sid = int(e.source_id)
        u, w8 = wahl[e.nr]
        n_stich = int((u.source_id.isin(drin) & (u.source_id != sid)).sum())
        sag()
        sag(f"  Kandidat {e.nr} ({sid}): Ereignis Tage {e.beginn:.2f} bis {e.ende:.2f}, Staerke {100 * e.ausschlag:.2f} %; "
            f"Umgebung: {len(u)} Quellen mit G < {G_GRENZE:.0f} in der Antwort (hoechstens 80), davon {n_stich} aus der Stichprobe")
        zeiten = ereigniszeiten(kand[sid], e)
        ms = []
        for w in w8.itertuples():
            d = lies_stern(w.source_id)
            m = einzel(rg.bereinige(d).sort_values("g_obs_time"), int(w.source_id)) if len(d) else None
            benutzt = m is not None and len(ms) < N_BENUTZEN
            if benutzt:
                m = m.assign(gmag=float(w.phot_g_mean_mag))
                ms.append(m)
                if e.nr == 6 and len(ms) == 1:
                    probe_id = int(w.source_id)
            x = m[gleichzeitig(m, zeiten)] if m is not None else None
            zeilen_s.append({"kandidat": e.nr, "vergleichsstern": int(w.source_id), "abstand_bogensek": round(w.abstand, 1), "g_mag": round(w.phot_g_mean_mag, 2),
                             "durchgaenge": len(d), "gueltig_g": 0 if m is None else len(m), "benutzt": benutzt,
                             "streuung_prozent": np.nan if m is None else round(100 * m.streu.iloc[0], 3),
                             "im_ereignis_n": 0 if x is None else len(x),
                             "im_ereignis_mittel_prozent": np.nan if x is None or len(x) == 0 else round(100 * x.rel.mean(), 3)})
            sag(f"    Vergleichsstern {int(w.source_id)}: Abstand {w.abstand:7.1f}\", G {w.phot_g_mean_mag:5.2f}, Durchgaenge {len(d):3d}, gueltig {0 if m is None else len(m):3d}"
                + ("" if m is None else f", Schwankung {100 * m.streu.iloc[0]:.2f} %, im Ereignis {len(x)} Messungen"
                   + (f" (Mittel {100 * x.rel.mean():+.2f} %)" if len(x) else ""))
                + ("" if benutzt else "  [nicht benutzt]"))
        alle = pd.concat(ms) if ms else None
        r = nachbarn.pruefe_ereignis(alle, zeiten, -1, e.ausschlag)
        se = erwartetes_sigma(alle, zeiten, e.ausschlag) if alle is not None else np.nan
        fa = fehlalarm(kand[sid], e, alle) if alle is not None else {"gemeinsam": 0, "allein": 0, "nicht_pruefbar": 0}
        gl, gn = reihen_gleich(kand[sid], zeiten, alle) if alle is not None else (0, 0)
        urteil = r["nachbar"] if r["nachbar"] != "allein" else ("allein" if se >= nachbarn.GEMEINSAM_SIGMA else "allein_nicht_aussagekraeftig")
        if alle is not None:
            teile_neu[e.nr] = tuple(besuche_geteilt(kand[sid], e, x) for x in (alle, alle[alle.gmag < 12.0], alle[alle.gmag >= 12.0]))
            assert sum(len(z) for z, _ in teile_neu[e.nr][0][0]) == r["nachbar_n"], (e.nr, r["nachbar_n"])
        sag(f"    Durchgaenge des Ereignisses: {len(zeiten)}; Vergleichsmessungen darin: {r['nachbar_n']} (dieselbe Detektorreihe und dasselbe Teleskop: {gl})")
        if r["nachbar_n"] > 0:
            sag(f"    Vergleichssterne im Ereignis: Mittel {-100 * r['nachbar_rel']:+.2f} % (negativ = dunkler), Sigma in Richtung dunkler {r['nachbar_sigma']:+.2f}; "
                f"noetig fuer 'gemeinsam': Sigma mindestens {nachbarn.GEMEINSAM_SIGMA:.0f} und mindestens {100 * nachbarn.GEMEINSAM_ANTEIL * e.ausschlag:.2f} % dunkler")
            sag(f"    Aussagekraft: eine gemeinsame Verdunkelung von {100 * nachbarn.GEMEINSAM_ANTEIL * e.ausschlag:.2f} % haette Sigma {se:.1f} ergeben")
        sag(f"    URTEIL Kandidat {e.nr}: {urteil}")
        sag(f"    Gegenprobe (b), Besuche ausserhalb des Ereignisses: gemeinsam {fa['gemeinsam']}, allein {fa['allein']}, nicht pruefbar {fa['nicht_pruefbar']}")
        if alle is not None:
            # Ergaenzung vom 24.12.2026, nach dem Ergebnis und nicht Teil des Plans (Beschreibung ohne Urteil): dieselbe
            # Rechnung ohne Vergleichssterne mit einer ueblichen Schwankung ueber suche.STREU_MAX (siehe Kopf des Programms).
            ruhig = alle[alle.streu <= suche.STREU_MAX]
            n_weg = int(alle[alle.streu > suche.STREU_MAX].source_id.nunique())
            rr = nachbarn.pruefe_ereignis(ruhig if len(ruhig) else None, zeiten, -1, e.ausschlag)
            ser = erwartetes_sigma(ruhig, zeiten, e.ausschlag) if len(ruhig) else np.nan
            teile_ruhig[e.nr] = besuche_geteilt(kand[sid], e, ruhig)
            sag(f"    Ergaenzung (nach dem Ergebnis, nur Beschreibung): ohne {n_weg} Vergleichssterne mit Schwankung ueber {100 * suche.STREU_MAX:.0f} %: "
                f"{rr['nachbar_n']} Messungen" + (f", Mittel {-100 * rr['nachbar_rel']:+.2f} % (negativ = dunkler), Sigma in Richtung dunkler {rr['nachbar_sigma']:+.2f}, "
                                                  f"erwartetes Sigma {ser:.1f}; es bliebe bei '{rr['nachbar']}'" if rr["nachbar_n"] > 0 else ""))
            zahlen.update({f"K{e.nr:02d}_ruhig_sterne_weggelassen": n_weg, f"K{e.nr:02d}_ruhig_vergleichsmessungen": rr["nachbar_n"],
                           f"K{e.nr:02d}_ruhig_mittel_prozent": np.nan if rr["nachbar_n"] == 0 else round(-100 * rr["nachbar_rel"], 6),
                           f"K{e.nr:02d}_mittel_prozent_genau": np.nan if r["nachbar_n"] == 0 else round(-100 * r["nachbar_rel"], 6),   # dasselbe Mittel wie in der Tabelle je Kandidat, mit mehr Stellen
                           f"K{e.nr:02d}_ruhig_sigma_dunkler": np.nan if rr["nachbar_n"] == 0 else round(rr["nachbar_sigma"], 2),
                           f"K{e.nr:02d}_ruhig_sigma_erwartet": np.nan if not np.isfinite(ser) else round(ser, 1), f"K{e.nr:02d}_ruhig_urteil": rr["nachbar"]})
            # Ergaenzung 2 vom 24.12.2026 (nach dem Ergebnis, nicht Teil des Plans; siehe Kopf des Programms)
            z2, s2, m2, me2 = ergaenzung2(kand[sid], e, zeiten, alle, ruhig, float(ort.phot_g_mean_mag[sid]))
            e2_sigma += s2
            e2_mittel += m2
            e2_ereignis += me2
            zahlen.update({f"K{e.nr:02d}_e2_{name}": wert for name, wert in z2.items()})
            sag(f"    Ergaenzung 2 (nach dem Ergebnis, nur Beschreibung): gleiche Reihe {z2['reihe_messungen']} Messungen, Sigma {z2['reihe_sigma_dunkler']:+.2f}, erwartet {z2['reihe_sigma_erwartet']:.1f}, {z2['reihe_urteil']}; "
                f"Sterne heller als G = 12: {z2['hell_sterne']} Sterne, {z2['hell_messungen']} Messungen, Sigma {z2['hell_sigma_dunkler']:+.2f}, erwartet {z2['hell_sigma_erwartet']:.1f}, {z2['hell_urteil']}")
            sag(f"      mit der mittleren Staerke {z2['mittelstaerke_prozent']:.2f} % statt des tiefsten Besuchs: erwartetes Sigma {z2['mittelstaerke_sigma_erwartet']:.1f}, {z2['mittelstaerke_urteil']}, "
                f"Gegenprobe (b) gemeinsam {z2['mittelstaerke_gegenprobe_gemeinsam']}; hellster Vergleichsstern {z2['hell_g_min_abstand_mag']:+.2f} mag gegen den Kandidaten")
        zeilen_k.append({"kandidat": e.nr, "source_id": sid, "vergleich": "ausserhalb_der_stichprobe", "beginn": e.beginn, "ende": e.ende,
                         "staerke_prozent": round(100 * e.ausschlag, 3), "durchgaenge_ereignis": len(zeiten), "vergleichssterne": len(ms),
                         "vergleichsmessungen": r["nachbar_n"], "gleiche_reihe": gl,
                         "mittel_prozent": np.nan if r["nachbar_n"] == 0 else round(-100 * r["nachbar_rel"], 3),
                         "sigma_dunkler": np.nan if r["nachbar_n"] == 0 else round(r["nachbar_sigma"], 2),
                         "sigma_erwartet": np.nan if not np.isfinite(se) else round(se, 1), "urteil": urteil,
                         "gegenprobe_gemeinsam": fa["gemeinsam"], "gegenprobe_allein": fa["allein"], "gegenprobe_nicht_pruefbar": fa["nicht_pruefbar"]})

    # --- Punkt 6 des Plans: Wiederholung an unabhaengigen Sternen ---------------
    sag()
    sag("  Punkt 6: sind die neuen Vergleichssterne in den Ereignissen zu dunkel? (Urteil: Kennzahl, ganze Besuche gezogen, P < 0.05)")
    kz = {"acht": (acht_e, acht_b)}
    kz["fuenf"] = sag_kennzahlen("fuenf Kandidaten, neue Vergleichssterne", [t[0] for t in teile_neu.values()])
    kz["fuenf_hell"] = sag_kennzahlen("  davon Vergleichssterne mit G < 12", [t[1] for t in teile_neu.values()])
    kz["fuenf_schwach"] = sag_kennzahlen("  davon Vergleichssterne mit G >= 12", [t[2] for t in teile_neu.values()])
    kz["dreizehn"] = sag_kennzahlen("alle 13 Kandidaten (acht mit Sternen der Stichprobe, fuenf mit neuen)", teile_acht + [t[0] for t in teile_neu.values()])
    wiederholt = kz["fuenf"][1] is not None and kz["fuenf"][1]["p_kennzahl"] < 0.05
    sag(f"  URTEIL Punkt 6: der gemeinsame Anteil ist an den neuen Vergleichssternen {'wiederholt' if wiederholt else 'NICHT wiederholt'}")
    zahlen["punkt6_wiederholt"] = bool(wiederholt)
    # Ergaenzung vom 24.12.2026 (nach dem Ergebnis, Beschreibung ohne Urteil; siehe Kopf des Programms)
    kz["fuenf_ruhig"] = sag_kennzahlen(f"Ergaenzung (nach dem Ergebnis, nur Beschreibung): fuenf Kandidaten ohne Vergleichssterne mit Schwankung ueber {100 * suche.STREU_MAX:.0f} %",
                                       list(teile_ruhig.values()))
    zahlen["ruhig_grenze_prozent"] = 100 * suche.STREU_MAX
    # Ergaenzung 2 vom 24.12.2026 (nach dem Ergebnis, nur Beschreibung): Verteilungen in den Besuchen ausserhalb der Ereignisse
    sg, mi, me = np.array(e2_sigma), np.array(e2_mittel), np.array(e2_ereignis)
    breite = lambda v: float(1.4826 * np.median(np.abs(v - np.median(v))))
    zahlen.update({"e2_fest_mittelstaerke_gleich": e2_fest_gleich,
                   "e2_besuche_kennzahl": len(sg), "e2_kennzahl_breite": round(breite(sg), 3), "e2_kennzahl_ueber3": int((np.abs(sg) > 3).sum()),
                   "e2_kennzahl_ueber_plus3": int((sg > 3).sum()), "e2_kennzahl_unter_minus3": int((sg < -3).sum()),
                   "e2_kennzahl_max": round(float(sg.max()), 2), "e2_kennzahl_min": round(float(sg.min()), 2),
                   "e2_besuche_ruhig": len(mi), "e2_ruhig_breite_prozent": round(breite(mi), 4),
                   "e2_ruhig_ueber_02": int((np.abs(mi) > 0.2).sum()), "e2_ruhig_ueber_05": int((np.abs(mi) > 0.5).sum()),
                   "e2_ruhig_betrag_max_prozent": round(float(np.abs(mi).max()), 4),
                   "e2_ereignisbesuche_ruhig": len(me), "e2_ereignis_ruhig_min_prozent": round(float(me.min()), 4),
                   "e2_ereignis_ruhig_max_prozent": round(float(me.max()), 4)})
    sag(f"  Ergaenzung 2 (nach dem Ergebnis, nur Beschreibung): mit der mittleren Staerke statt des tiefsten Besuchs gibt die Pruefung {e2_fest_gleich} von 13 Urteilen des festgeschriebenen Laufs wieder")
    sag(f"    Kennzahl der Pruefung in {len(sg)} Besuchen ausserhalb der Ereignisse: robuste Breite {breite(sg):.2f}, im Betrag ueber 3 in {int((np.abs(sg) > 3).sum())} "
        f"({int((sg > 3).sum())} darueber, {int((sg < -3).sum())} darunter), groesste Werte {sg.max():+.1f} und {sg.min():+.1f}")
    sag(f"    Mittel der ruhigen Vergleichssterne (positiv = dunkler): in {len(mi)} Besuchen ausserhalb der Ereignisse robuste Breite {breite(mi):.3f} %, "
        f"im Betrag ueber 0,2 % in {int((np.abs(mi) > 0.2).sum())}, ueber 0,5 % in {int((np.abs(mi) > 0.5).sum())}, groesster Betrag {np.abs(mi).max():.2f} %; "
        f"in den {len(me)} Besuchen der Ereignisse zwischen {me.min():+.3f} und {me.max():+.3f} %")
    for name, paar in kz.items():
        for art, d in zip(("einzeln", "besuche"), paar):
            for schluessel, wert in (d or {}).items():
                zahlen[f"punkt6_{name}_{art}_{schluessel}"] = wert

    # --- Teil 3: Kandidat 6 und sein Begleiter ----------------------------------
    e = erg[erg.nr == 6].iloc[0]
    sid = int(e.source_id)
    sag()
    sag("Teil 3: Kandidat 6 und sein Begleiter (weites Paar, El-Badry u. a. 2021)")
    sag(f"  Begleiter: Gaia DR4 {bg_id}, Abstand {bg.abstand:.2f}\", G {bg.phot_g_mean_mag:.2f}, BP-RP {bg.bp_rp:.2f}, "
        f"Parallaxe {bg.parallax:.3f} mas (Kandidat {k6.parallax:.3f}), Eigenbewegung ({bg.pmra:+.2f}, {bg.pmdec:+.2f}) mas/Jahr "
        f"(Kandidat ({k6.pmra:+.2f}, {k6.pmdec:+.2f}))")
    d = lies_stern(bg_id).sort_values("g_obs_time").reset_index(drop=True)
    # Probe des eigenen Nachbaus der Reinigungsregel: mit den Werten heller Sterne muss er die festgeschriebene Regel wiedergeben
    assert probe_id is not None, "kein Vergleichsstern von Kandidat 6 fuer die Probe"
    probe = lies_stern(probe_id)
    g1, b1, r1 = rg.masken(probe)
    g2, b2, r2, _, _, _ = masken_schwach(probe, art=rg.BILDAUSWERTUNG, fenster=rg.ACQ_FENSTER_2D)
    assert (g1 == g2).all() and (b1 == b2).all() and (r1 == r2).all(), "Nachbau der Reinigungsregel weicht ab"
    sag(f"  Probe: der Nachbau der Reinigungsregel gibt mit den Werten heller Sterne die festgeschriebene Regel wieder ({len(probe)} Durchgaenge eines Vergleichssterns)")
    g, _, _, art, fenster, stufen = masken_schwach(d)
    sag(f"  Begleiter: haeufigste Bildauswertung (untere 4 Bit) = {art} (helle Sterne: {rg.BILDAUSWERTUNG}), "
        f"Messfenster-Kennzeichen = {fenster} (helle Sterne: {rg.ACQ_FENSTER_2D})")
    sag("  Durchgaenge nach den Stufen der Reinigung: " + "; ".join(f"{n}: {int(m.sum())}" for n, m in stufen.items()))
    b = d.assign(g_flux=d.g_flux.astype(float).where(g))
    m = einzel(b, bg_id)
    zeiten = ereigniszeiten(kand[sid], e)
    if m is None:
        r, se, fa, gl, urteil = {"nachbar": "nicht_pruefbar", "nachbar_n": 0, "nachbar_rel": np.nan, "nachbar_sigma": np.nan}, np.nan, {"gemeinsam": 0, "allein": 0, "nicht_pruefbar": 0}, 0, "nicht_pruefbar"
        sag("  Begleiter: weniger als zehn gueltige Messungen")
    else:
        r = nachbarn.pruefe_ereignis(m, zeiten, -1, e.ausschlag)
        se = erwartetes_sigma(m, zeiten, e.ausschlag)
        fa = fehlalarm(kand[sid], e, m)
        gl, _ = reihen_gleich(kand[sid], zeiten, m)
        urteil = r["nachbar"] if r["nachbar"] != "allein" else ("allein" if se >= nachbarn.GEMEINSAM_SIGMA else "allein_nicht_aussagekraeftig")
        x = m[gleichzeitig(m, zeiten)]
        sag(f"  Begleiter: {len(m)} gueltige Messungen in G, uebliche Schwankung {100 * m.streu.iloc[0]:.2f} %")
        sag(f"  Durchgaenge des Ereignisses von Kandidat 6: {len(zeiten)}; Begleiter im selben Durchgang gemessen: {len(x)} (dieselbe Detektorreihe und dasselbe Teleskop: {gl})")
        kk = kand[sid].dropna(subset=["g_flux"])
        krel = 100 * (kk.g_flux.values / np.median(kk.g_flux.values) - 1.0)
        for t in zeiten:
            i = int(np.argmin(np.abs(m.zeit.values - t)))
            dt = (m.zeit.values[i] - t) * 86400
            kr = krel[int(np.argmin(np.abs(kk.g_obs_time.values - t)))]
            sag(f"    Tag {t:9.4f}: Kandidat {kr:+.2f} %, Begleiter "
                + (f"{100 * m.rel.values[i]:+.2f} % ({m.z.values[i]:+.1f} Sigma, {dt:+.2f} s)" if abs(dt) < nachbarn.GLEICHZEITIG else "nicht gemessen oder verworfen"))
        if r["nachbar_n"] > 0:
            sag(f"  Begleiter im Ereignis: Mittel {-100 * r['nachbar_rel']:+.2f} % (negativ = dunkler), Sigma in Richtung dunkler {r['nachbar_sigma']:+.2f}; "
                f"eine gemeinsame Verdunkelung von {100 * nachbarn.GEMEINSAM_ANTEIL * e.ausschlag:.2f} % haette Sigma {se:.1f} ergeben")
        sag(f"  URTEIL Kandidat 6 gegen seinen Begleiter: {urteil}")
        sag(f"  Gegenprobe (b), Besuche ausserhalb des Ereignisses: gemeinsam {fa['gemeinsam']}, allein {fa['allein']}, nicht pruefbar {fa['nicht_pruefbar']}")
        zeilen_s.append({"kandidat": 6, "vergleichsstern": bg_id, "abstand_bogensek": round(bg.abstand, 1), "g_mag": round(bg.phot_g_mean_mag, 2),
                         "durchgaenge": len(d), "gueltig_g": len(m), "benutzt": True, "streuung_prozent": round(100 * m.streu.iloc[0], 3),
                         "im_ereignis_n": len(x), "im_ereignis_mittel_prozent": np.nan if len(x) == 0 else round(100 * x.rel.mean(), 3)})
    zeilen_k.append({"kandidat": 6, "source_id": sid, "vergleich": "begleiter", "beginn": e.beginn, "ende": e.ende,
                     "staerke_prozent": round(100 * e.ausschlag, 3), "durchgaenge_ereignis": len(zeiten), "vergleichssterne": int(m is not None),
                     "vergleichsmessungen": r["nachbar_n"], "gleiche_reihe": gl,
                     "mittel_prozent": np.nan if r["nachbar_n"] == 0 else round(-100 * r["nachbar_rel"], 3),
                     "sigma_dunkler": np.nan if r["nachbar_n"] == 0 else round(r["nachbar_sigma"], 2),
                     "sigma_erwartet": np.nan if not np.isfinite(se) else round(se, 1), "urteil": urteil,
                     "gegenprobe_gemeinsam": fa["gemeinsam"], "gegenprobe_allein": fa["allein"], "gegenprobe_nicht_pruefbar": fa["nicht_pruefbar"]})

    # --- Zusammenfassung --------------------------------------------------------
    k = pd.DataFrame(zeilen_k)
    s = pd.DataFrame(zeilen_s)
    k.to_csv(f"{ERG}/nachbarn_nicht_pruefbare.csv", index=False)
    s.to_csv(f"{ERG}/nachbarn_nicht_pruefbare_sterne.csv", index=False)
    h = k[k.vergleich == "ausserhalb_der_stichprobe"]
    sag()
    sag("Zusammenfassung")
    sag(f"  Gegenprobe (a): {stimmt} von 13 Urteilen des festgeschriebenen Laufs wiedergegeben")
    for urteil in ("gemeinsam", "allein", "allein_nicht_aussagekraeftig", "nicht_pruefbar"):
        nr = h.kandidat[h.urteil == urteil].tolist()
        sag(f"  {urteil}: {len(nr)}" + (f" (Kandidaten {', '.join(map(str, nr))})" if nr else ""))
    sag(f"  Gegenprobe (b) ueber alle fuenf: gemeinsam {int(h.gegenprobe_gemeinsam.sum())}, allein {int(h.gegenprobe_allein.sum())}, "
        f"nicht pruefbar {int(h.gegenprobe_nicht_pruefbar.sum())}")
    zahlen.update({"gegenprobe_a_stimmt": stimmt, "n_kandidaten": len(h),
                   **{f"n_{u}": int((h.urteil == u).sum()) for u in ("gemeinsam", "allein", "allein_nicht_aussagekraeftig", "nicht_pruefbar")},
                   "gegenprobe_b_gemeinsam": int(h.gegenprobe_gemeinsam.sum()), "gegenprobe_b_allein": int(h.gegenprobe_allein.sum()),
                   "gegenprobe_b_nicht_pruefbar": int(h.gegenprobe_nicht_pruefbar.sum())})
    for z in k.itertuples():
        kurz = f"K{z.kandidat:02d}" + ("_begleiter" if z.vergleich == "begleiter" else "")
        for spalte in ("durchgaenge_ereignis", "vergleichssterne", "vergleichsmessungen", "gleiche_reihe", "mittel_prozent", "sigma_dunkler",
                       "sigma_erwartet", "urteil", "staerke_prozent", "gegenprobe_gemeinsam", "gegenprobe_allein", "gegenprobe_nicht_pruefbar"):
            zahlen[f"{kurz}_{spalte}"] = getattr(z, spalte)
    zahlen.update({"begleiter6_source_id": bg_id, "begleiter6_abstand": round(float(bg.abstand), 2), "begleiter6_g": round(float(bg.phot_g_mean_mag), 2),
                   "begleiter6_streuung_prozent": np.nan if m is None else round(100 * float(m.streu.iloc[0]), 3),
                   "begleiter6_gueltig": 0 if m is None else len(m), "begleiter6_bildauswertung": art, "begleiter6_fenster": fenster})
    pd.DataFrame({"groesse": list(zahlen), "wert": list(zahlen.values())}).to_csv(f"{ERG}/nachbarn_nicht_pruefbare_zahlen.csv", index=False)
    open(f"{ERG}/nachbarn_nicht_pruefbare.log", "w", encoding="utf-8").write("\n".join(AUS) + "\n")


if __name__ == "__main__":
    main()
