#!/usr/bin/env python3
"""NACHTRAEGLICH (post hoc), 22.12.2026: Rotationsphase der tiefen Durchgaenge von Gaia DR4 3224016964521247616.

Anlass ist die dritte Nachpruefung des Gutachters (Restpunkt D-1). Teil 2 von unruhige_einordnung.py stellt den
einzelnen Gaia-Durchgaengen dieses Sterns den Median der ASAS-SN-Naechte innerhalb von 20 Tagen und eine zwischen
zwei Gaia-Besuchen interpolierte NEOWISE-Erwartung gegenueber. Beides behandelt den Stern, als waere er ueber Tage
gleich hell. Er dreht sich aber in rund 3,2 Tagen und schwankt dabei um mehrere Prozent. Dieses Programm rechnet
die Phase der Drehung ein. Es aendert keine Ausgabe von unruhige_einordnung.py.

Festlegungen (alle nachtraeglich, in Kenntnis der Messreihen und des Berichts des Gutachters gewaehlt):
  - Perioden fest aus meiner eigenen Saison-Anpassung (unruhige_einordnung.py, Saison der tiefen Besuche):
    Stern 3,182 d, Begleiter 3,153 d. Gegenprobe mit +-0,03 d.
  - Naechte: Messungen der Bezugskamera (eine je Nacht), Abweichung vom Median dieser Kamera in Prozent.
  - Oertliche Welle: Konstante und Sinus an die Naechte innerhalb von +-45 Tagen um den Besuch, mindestens 6 Naechte.
  - Vergleich je Besuch: Gaia G minus Wert der oertlichen Welle zu den Zeiten der Durchgaenge (gemittelt).
    Nullpunkt: Median dieser Unterschiede ueber die Besuche nach der zweiten Enteisung (Tag 1979).
  - Gegenproben fuer die zwei fruehen tiefen Besuche mit ASAS-SN-Naechten: Welle der ganzen Saison; Welle der
    Naechte innerhalb von 20 Tagen um einen der beiden; Perioden +-0,03 d; Periode im Fenster frei gesucht.
  - Pruefgroesse fuer "belegt": Anteil der Quadratsumme, den die Welle erklaert, groesster Wert im Gitter +-5 %.
  - NEOWISE: Einzelaufnahmen wie in pruefpaket.neowise ausgewaehlt, damit die Zeiten der Aufnahmen bekannt sind.
    Erwartung fuer W2 aus der Geraden der Epochen nach Tag 1979 (wie bisher), aber mit drei Annahmen fuer G zur
    Zeit der Aufnahmen: zwischen den Gaia-Besuchen interpoliert (bisher), Gaia mit Rotationsphase (Form der
    oertlichen ASAS-SN-Welle, an die Gaia-Durchgaenge gehaengt), ASAS-SN mit Rotationsphase.
    Wahrscheinlichkeiten nach Student mit n - 2 Freiheitsgraden der Geraden.

Aufruf im Ordner code:  python unruhige_rotationsphase.py [--abruf]
  --abruf   laedt die NEOWISE-Einzelaufnahmen von IRSA (anonym, nur Koordinaten), falls sie fehlen.
Ausgaben: ../ergebnisse/unruhige/rotationsphase.log, rotationsphase_zahlen.csv
Braucht: daten/messreihen (trefferquote.SPEICHER), daten/unruhige/asassn/, daten/unruhige/neowise/.
"""
import os
import sys

import numpy as np
import pandas as pd
from scipy import stats

import begleiter_kandidat13 as bk
import suche
import trefferquote as tq
import unruhige_einordnung as ue

UN = "../ergebnisse/unruhige"
DAT = "../daten/unruhige"
STERN, BEGL = 3224016964521247616, 3224017823514705920
P_STERN, P_BEGL = 3.182, 3.153      # Tage, aus den Saison-Anpassungen in einordnung.log
DP = 0.03                           # Tage, Gegenprobe der Periode
FENSTER = 45.0                      # Tage, oertliche Welle
MIND = 6                            # Naechte
NAH = 20.0                          # Tage, wie in unruhige_einordnung.py
FRUEH = 1979.0                      # zweite Enteisung
TIEF = -10.0
N_BOOT, N_PERM = 1000, 2000
RNG = np.random.default_rng(20261223)
LOG, ZAHLEN = [], {}


def sag(text=""):
    print(text, flush=True)
    LOG.append(text)


def naechte(sid):
    d = ue.asassn(sid)
    haupt = d.camera.value_counts().idxmax()
    h = d[d.camera == haupt].copy()
    assert h.groupby(np.floor(h.t)).size().max() == 1, "mehr als eine Messung je Nacht"
    h["rel"] = 100 * (h.flux / h.flux.median() - 1)
    return h[["t", "rel", "saison"]].reset_index(drop=True), haupt


def sinus(t, y, p):
    """Konstante und Sinus mit fester Periode. Rueckgabe: Koeffizienten, erklaerter Anteil, Reststreuung."""
    x = np.column_stack([np.ones(len(t)), np.sin(2 * np.pi * t / p), np.cos(2 * np.pi * t / p)])
    b = np.linalg.lstsq(x, y, rcond=None)[0]
    rest = y - x @ b
    return b, 1 - float(np.sum(rest ** 2) / np.sum((y - y.mean()) ** 2)), float(np.sqrt(np.sum(rest ** 2) / max(len(t) - 3, 1)))


def wert(b, p, t):
    t = np.asarray(t, dtype=float)
    return b[0] + b[1] * np.sin(2 * np.pi * t / p) + b[2] * np.cos(2 * np.pi * t / p)


def hub(b):
    return 2 * float(np.hypot(b[1], b[2]))


def phase(b, p, t):
    """Umlaeufe gegen das Minimum der Welle, zwischen -0,5 und +0,5."""
    t0 = (-np.pi / 2 - np.arctan2(b[2], b[1])) * p / (2 * np.pi)
    f = (np.asarray(t, dtype=float) - t0) / p
    return f - np.round(f)


def beste_periode(t, y, p0, breite=0.05, n_perm=0):
    """Periode mit dem groessten erklaerten Anteil im Gitter +-breite; Vertauschungstest mit derselben Pruefgroesse."""
    gitter = p0 * (1 + np.linspace(-breite, breite, 101))
    erkl = np.array([sinus(t, y, p)[1] for p in gitter])
    k = -1
    if n_perm:
        k = 0
        for _ in range(n_perm):
            yp = y[RNG.permutation(len(y))]
            k += max(sinus(t, yp, p)[1] for p in gitter[::4]) >= erkl.max()
    return float(gitter[erkl.argmax()]), float(erkl.max()), k


def gaia(a, sid):
    e = bk.einzeln(a, sid)
    e = e[np.isfinite(e.g)].reset_index(drop=True)
    e["gruppe"] = np.concatenate([[0], np.cumsum(np.diff(e.zeit.values) > suche.PAAR_STUNDEN / 24.0)])
    b = bk.besuche(e)
    assert len(b) == e.gruppe.nunique()
    b["zeiten"] = [x.zeit.values for _, x in e.groupby("gruppe")]
    return b


def oertlich(h, zeiten, p, fenster=FENSTER, mind=MIND):
    n = h[np.abs(h.t - float(np.mean(zeiten))) <= fenster]
    if len(n) < mind:
        return None
    b, erkl, rest = sinus(n.t.values, n.rel.values, p)
    return {"wert": float(np.mean(wert(b, p, zeiten))), "naechte": len(n), "hub": hub(b), "erkl": erkl, "rest": rest, "b": b,
            "phase": float(np.mean(phase(b, p, zeiten))), "median": float(n.rel.median())}


def vergleich(b, h, p, name):
    """Gaia minus ASAS-SN je Besuch, ohne Phase (Median der Naechte in +-20 d) und mit Phase (oertliche Welle)."""
    zeilen = []
    for q in b.itertuples():
        nah = h[np.abs(h.t - q.zeit) <= NAH]
        o = oertlich(h, q.zeiten, p)
        zeilen.append({"zeit": q.zeit, "n": q.n, "g": q.g, "ohne": q.g - float(nah.rel.median()) if len(nah) >= 2 else np.nan,
                       "mit": q.g - o["wert"] if o else np.nan, "naechte": o["naechte"] if o else 0, "hub": o["hub"] if o else np.nan,
                       "phase": o["phase"] if o else np.nan, "modell": o["wert"] if o else np.nan})
    t = pd.DataFrame(zeilen)
    for k in ("ohne", "mit"):
        t[k] -= t.loc[t.zeit >= FRUEH, k].median()
    sp = t[(t.zeit >= FRUEH) & t.mit.notna()]
    sag(f"{name}: {len(sp)} Besuche nach Tag {FRUEH:.0f} mit oertlicher Welle; Unterschied mit Phase: Streuung {sp.mit.std():.1f} %, groesster Betrag "
        f"{sp.mit.abs().max():.1f} %; ohne Phase (dieselben Besuche): Streuung {sp.ohne.std():.1f} %, groesster Betrag {sp.ohne.abs().max():.1f} %")
    return t


def neowise_aufnahmen(sid, abruf):
    """NEOWISE-Einzelaufnahmen, Auswahl wie pruefpaket.neowise (dort werden nur die Mittel je Besuch gespeichert)."""
    import pruefpaket as pp
    ziel = f"{DAT}/neowise/aufnahmen_{sid}.csv"
    if not os.path.exists(ziel):
        if not abruf:
            return None
        s = pd.read_csv("../daten/stichprobe_dr4.csv").set_index("source_id").loc[sid]
        m = pd.read_csv("../daten/stichprobe_dr4_bewegung.csv").set_index("source_id").loc[sid]
        pm = float(np.hypot(m.pmra, m.pmdec)) / 1000.0
        radius = (3.0 + 4.0 * pm) / 3600.0
        dt0 = 2019.0 - m.ref_epoch
        ra0 = s.ra + dt0 * m.pmra / 3.6e6 / np.cos(np.radians(s.dec))
        de0 = s.dec + dt0 * m.pmdec / 3.6e6
        t = pp._tap(pp.IRSA_TAP, f"""SELECT ra, dec, mjd, w1mpro, w1sigmpro, w2mpro, w2sigmpro, w1rchi2, w2rchi2,
            qual_frame, qi_fact, saa_sep, moon_masked, cc_flags FROM neowiser_p1bs_psd
            WHERE CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra0}, {de0}, {radius})) = 1""")
        jahr = 2000.0 + (t.mjd - 51544.5) / 365.25
        ra_soll = s.ra + (jahr - m.ref_epoch) * m.pmra / 3.6e6 / np.cos(np.radians(s.dec))
        de_soll = s.dec + (jahr - m.ref_epoch) * m.pmdec / 3.6e6
        ab = 3600 * np.hypot((t.ra - ra_soll) * np.cos(np.radians(s.dec)), t.dec - de_soll)
        gut = (ab < 3.0) & (t.qual_frame > 0) & (t.qi_fact > 0) & (t.saa_sep > 5) & (t.moon_masked.astype(str).str.zfill(2).str[:2] == "00")
        t = t.assign(zeit=t.mjd - pp.MJD_2010)[gut].sort_values("zeit")
        t["besuch"] = np.concatenate([[0], np.cumsum(np.diff(t.zeit.values) > 30)])
        t[["zeit", "besuch", "w1mpro", "w1sigmpro", "w2mpro", "w2sigmpro"]].to_csv(ziel, index=False)
    return pd.read_csv(ziel)


def teil_phase(b, h, hb, bb):
    sag("\nTEIL 1: Rotationswelle in ASAS-SN um die tiefen Durchgaenge und Phase der Durchgaenge")
    tief = b[b.g < TIEF]
    assert len(tief) == 3 and (tief.n == 1).all()
    z = tief.zeit.values
    sag("Tiefe Durchgaenge (je ein Durchgang): " + ", ".join(f"Tag {x:.3f} ({g:+.1f} %)" for x, g in zip(z, tief.g)))
    for p in (P_STERN - DP, P_STERN, P_STERN + DP):
        sag(f"   Abstaende {z[1] - z[0]:.3f} und {z[2] - z[1]:.3f} Tage = {(z[1] - z[0]) / p:.2f} und {(z[2] - z[1]) / p:.2f} Umlaeufe von {p:.3f} d")
    ZAHLEN.update(umlaeufe_12=(z[1] - z[0]) / P_STERN, umlaeufe_23=(z[2] - z[1]) / P_STERN,
                  umlaeufe_12_lo=(z[1] - z[0]) / (P_STERN + DP), umlaeufe_12_hi=(z[1] - z[0]) / (P_STERN - DP),
                  tief1_tag=float(z[0]), tief2_tag=float(z[1]), tief3_tag=float(z[2]))
    saison = h[h.saison == h.loc[(h.t - z[0]).abs().idxmin(), "saison"]]
    ZAHLEN.update(saison_letzte_nacht=float(saison.t.max()), saison_erste_nacht=float(saison.t.min()))
    fenster = {"saison": saison, "45d_um_1": h[np.abs(h.t - z[0]) <= FENSTER], "45d_um_2": h[np.abs(h.t - z[1]) <= FENSTER],
               "20d_um_beide": h[(np.abs(h.t - z[0]) <= NAH) | (np.abs(h.t - z[1]) <= NAH)]}
    modelle = {}
    for name, n in fenster.items():
        t, y = n.t.values, n.rel.values
        bf, erkl, rest = sinus(t, y, P_STERN)
        pf, erkl_f, k = beste_periode(t, y, P_STERN, n_perm=N_PERM if len(n) >= 10 else 0)
        ph = phase(bf, P_STERN, z)
        # Wiederholungsstichproben der Naechte
        nah, phb = np.zeros(3), []
        for _ in range(N_BOOT):
            i = RNG.integers(0, len(n), len(n))
            if len(set(i)) < 4:
                continue
            bb_ = sinus(t[i], y[i], P_STERN)[0]
            phb.append(phase(bb_, P_STERN, z))
        phb = np.array(phb)
        nah = (np.abs(phb) <= 0.1).mean(axis=0)
        minimum = bf[0] - hub(bf) / 2
        mb = np.array([sinus(t[i], y[i], P_STERN)[0] for i in (RNG.integers(0, len(n), len(n)) for _ in range(N_BOOT))])
        min_f = float(np.std(mb[:, 0] - np.hypot(mb[:, 1], mb[:, 2])))
        sag(f"Fenster {name}: {len(n)} Naechte (Tag {t.min():.0f} bis {t.max():.0f}), Median {np.median(y):+.1f} %; Periode fest {P_STERN} d: Hub {hub(bf):.1f} %, "
            f"erklaert {100 * erkl:.0f} %, Rest {rest:.1f} %; Minimum der Welle {minimum:+.1f} +- {min_f:.1f} % gegen den Median der Kamera")
        sag(f"      Periode frei (+-5 %): {pf:.3f} d, erklaert {100 * erkl_f:.0f} %" + (f", {k} von {N_PERM} Vertauschungen erreichen das" if k >= 0 else ""))
        sag(f"      Phase der drei Durchgaenge gegen das Minimum: {ph[0]:+.2f}, {ph[1]:+.2f}, {ph[2]:+.2f} Umlaeufe; in den Wiederholungsstichproben "
            f"innerhalb von 0,1 am Minimum: {100 * nah[0]:.0f} %, {100 * nah[1]:.0f} %, {100 * nah[2]:.0f} %")
        modelle[name] = (bf, P_STERN)
        ZAHLEN.update({f"{name}_naechte": len(n), f"{name}_hub": hub(bf), f"{name}_erkl": 100 * erkl, f"{name}_perm": k, f"{name}_periode_frei": pf,
                       f"{name}_phase1": ph[0], f"{name}_phase2": ph[1], f"{name}_phase3": ph[2], f"{name}_minimum": minimum, f"{name}_minimum_f": min_f,
                       f"{name}_nah1": 100 * nah[0], f"{name}_nah2": 100 * nah[1]})
        if name == "45d_um_1":
            bfrei = sinus(t, y, pf)[0]
            phf = phase(bfrei, pf, z)
            sag(f"      mit der freien Periode: Hub {hub(bfrei):.1f} %, Phasen {phf[0]:+.2f}, {phf[1]:+.2f}, {phf[2]:+.2f}")
            modelle["45d_um_1_frei"] = (bfrei, pf)
    # die Naechte, mit denen das Paper bisher vergleicht
    bf = modelle["45d_um_1"][0]
    sag("ASAS-SN-Naechte innerhalb von 20 Tagen um die zwei gedeckten tiefen Durchgaenge (Abstand, Phase gegen das Minimum der Welle 45d_um_1, Helligkeit):")
    alle_ph = []
    for i in (0, 1):
        nah = h[np.abs(h.t - z[i]) <= NAH]
        ph = phase(bf, P_STERN, nah.t.values)
        alle_ph += list(ph)
        sag(f"   Tag {z[i]:.3f} (Gaia {tief.g.values[i]:+.1f} %, Phase {phase(bf, P_STERN, z[i:i + 1])[0]:+.2f}): "
            + "; ".join(f"{dt:+.1f} d, {f:+.2f}, {r:+.1f} %" for dt, f, r in zip(nah.t.values - z[i], ph, nah.rel.values)) + f"; Median {nah.rel.median():+.1f} %")
    alle_ph = np.abs(np.array(alle_ph))
    sag(f"   von diesen {len(alle_ph)} Naechten liegen {int((alle_ph > 0.25).sum())} in der hellen Haelfte der Drehung (mehr als 0,25 vom Minimum); "
        f"die naechste am Minimum: {alle_ph.min():.2f} Umlaeufe")
    ZAHLEN.update(naechte_20d=len(alle_ph), naechte_20d_hell=int((alle_ph > 0.25).sum()), naechte_20d_naechste=float(alle_ph.min()))
    w = h[np.abs(h.t - z[0]) <= FENSTER]
    sag(f"   groesster Unterschied zweier aufeinander folgender Naechte im Fenster 45d_um_1: {np.abs(np.diff(w.rel.values)).max():.1f} % "
        f"(Tag {w.t.values[np.abs(np.diff(w.rel.values)).argmax()]:.1f} auf {w.t.values[np.abs(np.diff(w.rel.values)).argmax() + 1]:.1f}); Spanne aller Naechte {np.ptp(w.rel.values):.1f} %")
    ZAHLEN.update(spanne_naechte=float(np.ptp(w.rel.values)), sprung_naechte=float(np.abs(np.diff(w.rel.values)).max()))
    # Begleiter: Phase seiner Welle zu denselben Zeiten
    zb = bb[(bb.zeit > z[0] - 1) & (bb.zeit < z[1] + 1)]
    for q in zb.itertuples():
        o = oertlich(hb, q.zeiten, P_BEGL)
        nah = hb[np.abs(hb.t - q.zeit) <= NAH]
        ph = phase(o["b"], P_BEGL, nah.t.values)
        sag(f"Begleiter, Besuch Tag {q.zeit:.3f} (Gaia {q.g:+.1f} %): oertliche Welle {o['naechte']} Naechte, Hub {o['hub']:.1f} %, erklaert {100 * o['erkl']:.0f} %; "
            f"Phase von Gaia {o['phase']:+.2f}; ASAS-SN-Naechte in 20 Tagen bei " + ", ".join(f"{f:+.2f}" for f in ph))
    return modelle, z, tief.g.values


def teil_vergleich(b, bb, h, hb, modelle, z, gz):
    sag("\nTEIL 2: Gaia minus ASAS-SN je Besuch, ohne und mit Rotationsphase")
    ts = vergleich(b, h, P_STERN, "Stern")
    tb = vergleich(bb, hb, P_BEGL, "Begleiter")
    m = ts.merge(tb, on=None, how="inner", left_on=ts.zeit.round(0), right_on=tb.zeit.round(0), suffixes=("", "_b"))
    m["v_ohne"], m["v_mit"] = m.ohne - m.ohne_b, m.mit - m.mit_b
    for k in ("v_ohne", "v_mit"):
        m[k] -= m.loc[m.zeit >= FRUEH, k].median()
    sp = m[(m.zeit >= FRUEH) & m.v_mit.notna()]
    sag(f"Verhaeltnis Stern zu Begleiter: {len(sp)} Besuche nach Tag {FRUEH:.0f}; mit Phase Streuung {sp.v_mit.std():.1f} %, groesster Betrag {sp.v_mit.abs().max():.1f} %; "
        f"ohne Phase Streuung {sp.v_ohne.std():.1f} %, groesster Betrag {sp.v_ohne.abs().max():.1f} %")
    ZAHLEN.update(spaet_n=len(ts[(ts.zeit >= FRUEH) & ts.mit.notna()]), spaet_streuung=float(ts[ts.zeit >= FRUEH].mit.std()),
                  spaet_max=float(ts[ts.zeit >= FRUEH].mit.abs().max()), spaet_v_streuung=float(sp.v_mit.std()), spaet_v_max=float(sp.v_mit.abs().max()),
                  spaet_b_streuung=float(tb[tb.zeit >= FRUEH].mit.std()))
    sag("Besuche vor Tag %.0f (Unterschiede gegen den Nullpunkt der spaeteren Besuche, Prozent):" % FRUEH)
    for q in m[m.zeit < FRUEH].itertuples():
        sag(f"   Tag {q.zeit:8.3f}: Gaia Stern {q.g:+6.1f}, Begleiter {q.g_b:+5.1f}; Naechte {q.naechte}; Phase Stern {q.phase:+.2f}, Begleiter {q.phase_b:+.2f}; "
            f"Stern ohne Phase {q.ohne:+6.1f}, mit {q.mit:+6.1f}; Begleiter ohne {q.ohne_b:+5.1f}, mit {q.mit_b:+5.1f}; Verhaeltnis ohne {q.v_ohne:+6.1f}, mit {q.v_mit:+6.1f}")
    fr = m[(m.zeit < FRUEH) & (m.g < TIEF) & m.mit.notna()]
    assert len(fr) == 2
    for i, q in enumerate(fr.itertuples()):
        ZAHLEN.update({f"tief{i + 1}_ohne": q.ohne, f"tief{i + 1}_mit": q.mit, f"tief{i + 1}_v_ohne": q.v_ohne, f"tief{i + 1}_v_mit": q.v_mit,
                       f"tief{i + 1}_b_ohne": q.ohne_b, f"tief{i + 1}_b_mit": q.mit_b, f"tief{i + 1}_naechte": q.naechte, f"tief{i + 1}_hub": q.hub,
                       f"tief{i + 1}_phase": q.phase, f"tief{i + 1}_phase_b": q.phase_b})
    he = m[(m.zeit < 1826) & m.mit.notna()]
    for i, q in enumerate(he.itertuples()):
        ZAHLEN.update({f"herbst{i + 1}_ohne": q.ohne, f"herbst{i + 1}_mit": q.mit, f"herbst{i + 1}_b_ohne": q.ohne_b, f"herbst{i + 1}_b_mit": q.mit_b})
    # Gegenproben fuer die zwei tiefen Besuche: andere Fenster und Perioden
    null = float((ts.g - ts.modell)[ts.zeit >= FRUEH].median())
    sag("Gegenproben fuer die zwei tiefen Besuche (Stern allein; Unterschied Gaia minus Welle, gegen denselben Nullpunkt):")
    werte = {0: [], 1: []}
    for name, (bf, p) in modelle.items():
        d = [gz[i] - float(wert(bf, p, z[i])) - null for i in (0, 1)]
        sag(f"   Welle {name} (Periode {p:.3f} d, Hub {hub(bf):.1f} %): {d[0]:+.1f} und {d[1]:+.1f}")
        for i in (0, 1):
            werte[i].append(d[i])
        ZAHLEN.update({f"gegen_{name}_1": d[0], f"gegen_{name}_2": d[1]})
    for dp in (-DP, DP):
        d = []
        for i in (0, 1):
            o = oertlich(h, z[i:i + 1], P_STERN + dp)
            nullp = float(np.median([q.g - oertlich(h, q.zeiten, P_STERN + dp)["wert"] for q in b[b.zeit >= FRUEH].itertuples() if oertlich(h, q.zeiten, P_STERN + dp)]))
            d.append(gz[i] - o["wert"] - nullp)
            werte[i].append(d[-1])
        sag(f"   oertliche Welle mit Periode {P_STERN + dp:.3f} d: {d[0]:+.1f} und {d[1]:+.1f}")
    for i in (0, 1):
        werte[i].append(float(fr.mit.values[i]))
        ZAHLEN.update({f"tief{i + 1}_mit_min": float(np.min(np.abs(werte[i]))), f"tief{i + 1}_mit_max": float(np.max(np.abs(werte[i])))})
        sag(f"   Besuch {i + 1}: mit Phase bleiben je nach Welle {np.min(np.abs(werte[i])):.1f} bis {np.max(np.abs(werte[i])):.1f} % (ohne Phase {abs(fr.ohne.values[i]):.1f} %)")
    return ts, null


def teil_herbst2015(b, h, w):
    sag("\nGegenprobe: die Besuche nach der zweiten Enteisung im Herbst 2015 (Tag 1979 bis 2200)")
    x = b[(b.zeit >= FRUEH) & (b.zeit < 2200)]
    for q in x.itertuples():
        nah = h[np.abs(h.t - q.zeit) <= NAH]
        sag(f"   Tag {q.zeit:.1f}: Gaia {q.g:+.1f} % ({int(q.n)} Durchgaenge); ASAS-SN in +-20 Tagen {nah.rel.median():+.1f} % ({len(nah)} Naechte)")
    e = w[(w.zeit >= FRUEH) & (w.zeit < 2200)]
    for q in e.itertuples():
        sag(f"   NEOWISE Tag {q.zeit:.0f}: W2 {q.rel:+.1f} +- {q.fehler:.1f} % ({int(q.aufnahmen)} Aufnahmen)")
    nah = [float(h[np.abs(h.t - q.zeit) <= NAH].rel.median()) for q in x.itertuples()]
    ZAHLEN.update(herbst15_gaia_min=float(x.g.max()), herbst15_gaia_max=float(x.g.min()), herbst15_asassn_min=max(nah), herbst15_asassn_max=min(nah),
                  herbst15_n=len(x), herbst15_w2=float(e.rel.iloc[0]) if len(e) else np.nan, herbst15_w2_f=float(e.fehler.iloc[0]) if len(e) else np.nan)


def teil_neowise(b, h, null, auf):
    sag("\nTEIL 3: NEOWISE mit Rotationsphase")
    w = pd.read_csv(f"{DAT}/neowise/besuche_{STERN}.csv")
    w["rel"] = 100 * (10 ** (-0.4 * (w.w2 - w.w2.median())) - 1)
    w["fehler"] = 100 * 0.921 * w.w2_fehler
    w["g"] = ue.interpoliere(b.zeit.values, b.g.values, w.zeit.values)
    ok = w[w.g.notna()]
    sp = ok[ok.zeit > FRUEH]
    st, st_f, s, xm, ym, sxx, kor = ue.gerade(sp.g.values, sp.rel.values)
    fg = len(sp) - 2
    sag(f"Gerade W2 gegen G aus den {len(sp)} Epochen nach Tag {FRUEH:.0f}: Steigung {st:.2f} +- {st_f:.2f}, Reststreuung {s:.2f} %, {fg} Freiheitsgrade")
    ohne = sp[sp.zeit != sp.loc[sp.g.idxmin(), "zeit"]]
    st2 = ue.gerade(ohne.g.values, ohne.rel.values)
    sag(f"   ohne die Epoche mit dem tiefsten G (Tag {sp.loc[sp.g.idxmin(), 'zeit']:.0f}): {st2[0]:.2f} +- {st2[1]:.2f}")
    ZAHLEN.update(w2_steigung=st, w2_steigung_f=st_f, w2_fg=fg, w2_steigung_ohne=st2[0], w2_steigung_ohne_f=st2[1])
    if auf is None:
        sag("Die Einzelaufnahmen fehlen (mit --abruf laden); Teil 3 endet hier.")
        return w
    # Gegenprobe: meine Auswahl gibt dieselben Besuche wie die gespeicherte Tabelle
    for bes, x in auf.groupby("besuch"):
        q = w.iloc[(w.zeit - x.zeit.mean()).abs().argmin()]
        assert abs(q.zeit - x.zeit.mean()) < 1e-6 and int(q.aufnahmen) == len(x), "Einzelaufnahmen passen nicht zur gespeicherten Tabelle"
    sag(f"Einzelaufnahmen: {len(auf)} in {auf.besuch.nunique()} Besuchen, stimmen mit der gespeicherten Tabelle der Besuche ueberein")
    tief = b[b.g < TIEF]
    for q in ok[ok.zeit <= FRUEH].itertuples():
        x = auf[np.abs(auf.zeit - q.zeit) < 15]
        zeiten = x.zeit.values
        o = oertlich(h, zeiten, P_STERN)
        if o is None:
            sag(f"   Epoche Tag {q.zeit:.0f}: keine oertliche Welle (zu wenige Naechte)")
            continue
        ph = phase(o["b"], P_STERN, zeiten)
        # (1) G interpoliert wie bisher; (2) Gaia mit Phase: Form der Welle an die naechsten Gaia-Besuche gehaengt; (3) ASAS-SN mit Phase
        nachbarn = b.iloc[(b.zeit - q.zeit).abs().argsort()[:2]]
        g_phase = float(np.mean([gq.g + o["wert"] - float(np.mean(wert(o["b"], P_STERN, gq.zeiten))) for gq in nachbarn.itertuples()]))
        g_asassn = o["wert"] + null
        # Unsicherheit der Welle: Wiederholungsstichproben der Naechte
        n = h[np.abs(h.t - float(np.mean(zeiten))) <= FENSTER]
        dg, da = [], []
        for _ in range(N_BOOT):
            i = RNG.integers(0, len(n), len(n))
            if len(set(i)) < 4:
                continue
            bb_ = sinus(n.t.values[i], n.rel.values[i], P_STERN)[0]
            wm = float(np.mean(wert(bb_, P_STERN, zeiten)))
            dg.append(float(np.mean([gq.g + wm - float(np.mean(wert(bb_, P_STERN, gq.zeiten))) for gq in nachbarn.itertuples()])))
            da.append(wm + null)
        sag(f"   Epoche Tag {q.zeit:.2f}: {len(x)} Aufnahmen ueber {np.ptp(zeiten):.2f} Tage, Abstand vom Minimum {np.abs(ph).min():.2f} bis {np.abs(ph).max():.2f} Umlaeufe, "
            f"im Mittel {np.abs(ph).mean():.2f} (0,5 = Maximum; oertliche Welle: {o['naechte']} Naechte, Hub {o['hub']:.1f} %); gemessen W2 {q.rel:+.1f} +- {q.fehler:.1f} %")
        for name, g, gf in (("G interpoliert (bisher)", q.g, 0.0), ("Gaia mit Phase", g_phase, float(np.std(dg))), ("ASAS-SN mit Phase", g_asassn, float(np.std(da)))):
            erw = ym + st * (g - xm)
            sig = float(np.sqrt(s ** 2 * (1 + 1 / len(sp) + (g - xm) ** 2 / sxx) + q.fehler ** 2 + (st * gf) ** 2))
            tw = (q.rel - erw) / sig
            pw = 2 * float(stats.t.sf(abs(tw), fg))
            sag(f"      {name}: G {g:+.1f} +- {gf:.1f} %, W2 erwartet {erw:+.1f} +- {np.sqrt(sig ** 2 - q.fehler ** 2):.1f} %, Abstand {q.rel - erw:+.1f} = {tw:+.1f} Standardfehler, "
                f"P = {pw:.3f} (Student, {fg} Freiheitsgrade; normal gerechnet {2 * stats.norm.sf(abs(tw)):.5f})")
            kurz = {"G interpoliert (bisher)": "interp", "Gaia mit Phase": "gaia", "ASAS-SN mit Phase": "asassn"}[name]
            ZAHLEN.update({f"w2_{q.zeit:.0f}_{kurz}_erwartet": erw, f"w2_{q.zeit:.0f}_{kurz}_fehler": float(np.sqrt(sig ** 2 - q.fehler ** 2)),
                           f"w2_{q.zeit:.0f}_{kurz}_t": tw, f"w2_{q.zeit:.0f}_{kurz}_p": pw, f"w2_{q.zeit:.0f}_{kurz}_g": g})
        ZAHLEN.update({f"w2_{q.zeit:.0f}_gemessen": q.rel, f"w2_{q.zeit:.0f}_gemessen_f": q.fehler, f"w2_{q.zeit:.0f}_phase_min": float(np.abs(ph).min()),
                       f"w2_{q.zeit:.0f}_phase_max": float(np.abs(ph).max()), f"w2_{q.zeit:.0f}_phase_mittel": float(np.abs(ph).mean()), f"w2_{q.zeit:.0f}_aufnahmen": len(x), f"w2_{q.zeit:.0f}_naechte": o["naechte"],
                       f"w2_{q.zeit:.0f}_hub": o["hub"]})
    return w


def main():
    a = pd.read_pickle(tq.SPEICHER)
    sag("NACHTRAEGLICH (post hoc), 22.12.2026: Rotationsphase der tiefen Durchgaenge von Gaia DR4 %d" % STERN)
    sag(f"Festlegungen: Perioden fest {P_STERN} d (Stern) und {P_BEGL} d (Begleiter), Gegenprobe +-{DP} d; oertliche Welle aus den Naechten in +-{FENSTER:.0f} Tagen, "
        f"mindestens {MIND}; Nullpunkt aus den Besuchen nach Tag {FRUEH:.0f}; {N_BOOT} Wiederholungsstichproben, {N_PERM} Vertauschungen")
    h, haupt = naechte(STERN)
    hb, hauptb = naechte(BEGL)
    assert haupt == hauptb
    b, bb = gaia(a, STERN), gaia(a, BEGL)
    sag(f"ASAS-SN Kamera {haupt}: {len(h)} Naechte (Stern), {len(hb)} (Begleiter); Gaia: {len(b)} Besuche (Stern), {len(bb)} (Begleiter)")
    modelle, z, gz = teil_phase(b, h, hb, bb)
    ts, null = teil_vergleich(b, bb, h, hb, modelle, z, gz)
    auf = neowise_aufnahmen(STERN, "--abruf" in sys.argv)
    w = teil_neowise(b, h, null, auf)
    teil_herbst2015(b, h, w)
    pd.Series(ZAHLEN, name="wert").rename_axis("groesse").to_csv(f"{UN}/rotationsphase_zahlen.csv")
    with open(f"{UN}/rotationsphase.log", "w") as f:
        f.write("\n".join(LOG) + "\n")


if __name__ == "__main__":
    main()
