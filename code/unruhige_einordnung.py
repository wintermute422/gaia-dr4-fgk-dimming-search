#!/usr/bin/env python3
"""NACHTRAEGLICH (post hoc), 22.12.2026: Was sind die tiefen Besuche der elf
ausgeschlossenen Sterne der Tabelle E.3?

Anlass: die zweite Nachpruefung des Gutachters (Punkte N-1 bis N-4). Dieses
Programm rechnet dessen Aussagen mit den Daten und Hilfsprogrammen des Projekts
selbst nach und uebernimmt keine Zahl aus dem Bericht. Alle Festlegungen unten
sind nachtraeglich und in Kenntnis des Berichts gewaehlt.

Teil 1 (N-1), je Stern:
  a) Nachbarbesuche: Median der uebrigen Gaia-Besuche innerhalb von +-90 Tagen
     um jeden Besuch, der in G mehr als 10 % unter dem Normalwert liegt.
  b) Einzelmessungen (Durchgaenge) innerhalb dieser Besuche.
  c) ASAS-SN (V-Band): je Beobachtungssaison (Luecken ueber 60 Tage trennen)
     das Mittel und die Rotationswelle (Sinus, Periode innerhalb von +-5 % um
     die Periode des Sterns gesucht), mit Vertauschungstest (300 Vertauschungen
     der Messwerte, dieselbe Periodensuche). Pruefgroesse ist seit der dritten
     Nachpruefung (D-2) der Anteil der Streuung, den die beste Welle erklaert;
     die fruehere Pruefgroesse (groesster Hub im Suchbereich) steht zum
     Vergleich in einordnung_saisons.csv (Spalten hub_groesster_*,
     vertauschungen_groesser_hub).
Teil 2 (N-2): 3224016964521247616 in Gaia, ASAS-SN und NEOWISE. ACHTUNG:
     Dieser Teil vergleicht einzelne Gaia-Durchgaenge mit dem Median der
     ASAS-SN-Messungen in +-20 Tagen und mit einer zwischen Gaia-Besuchen
     interpolierten Helligkeit, also OHNE die Rotationsphase. Der daraus
     gezogene Schluss ("von ASAS-SN und NEOWISE nicht bestaetigt") ist
     zurueckgenommen (dritte Nachpruefung, D-1); die Rechnung mit Phase steht
     in unruhige_rotationsphase.py. Teil 2 bleibt als Beleg stehen. Dazu eine
     Gegenprobe mit dem Begleiter 3224017823514705920 (34 Bogensekunden): das
     Verhaeltnis Stern/Begleiter in denselben Gaia-Durchgaengen und in
     denselben ASAS-SN-Aufnahmen. Die ASAS-SN-Messreihe des Begleiters holt
     --abruf (anonym, nur Koordinaten) nach ../daten/unruhige/asassn/.
Zusatz zu Teil 1 (aus N-2 gefolgert): Liegen die tiefen Besuche eines Sterns
     vor der zweiten Enteisung (Tag 1979), wird die Steigung von NEOWISE gegen
     G mit und ohne die fruehen Epochen verglichen; und fuer jeden Stern werden
     ASAS-SN-Naechte gesucht, die hoechstens 3 Tage und eine ganze Zahl von
     Umlaeufen (auf 0,1 genau) von einem tiefen Besuch entfernt sind.
Teil 3 (N-3): Schwarzkoerper-Vorhersage W2/G fuer Flecken bei den Temperaturen
     der elf Sterne (paper/fleckenfarbe.py).
Teil 4 (N-4): HIP 68549 in TESS: Welle je Umlauf und Suche nach Bedeckungen.
     Braucht die Lichtkurven der Sektoren 23 und 50 in ../daten/unruhige/tess/
     (unruhige_abruf.py tess holt sie; sie liegen nicht im Archiv). Mit
     --tess VERZEICHNIS werden sie an anderer Stelle gesucht; fehlen sie,
     entfaellt Teil 4.

Aufruf aus code/:  python3 unruhige_einordnung.py [--abruf] [--tess VERZEICHNIS]
Ausgaben in ../ergebnisse/unruhige/: einordnung.csv (je Stern),
einordnung_saisons.csv (ASAS-SN je Saison), einordnung_3224.csv (Gaia gegen
ASAS-SN je Besuch, fuer den Stern, den Begleiter und ihr Verhaeltnis),
einordnung_zahlen.csv (Einzelwerte fuer paper/zahlen.py; nur mit Teil 4
geschrieben), einordnung.log
"""
import os
import sys

import numpy as np
import pandas as pd

import begleiter_kandidat13 as bk
import trefferquote as tq

sys.path.insert(0, "../paper")
import fleckenfarbe as ff  # noqa: E402

UN = "../ergebnisse/unruhige"
DAT = "../daten/unruhige"
TIEF = -10.0          # Prozent, wie Tabelle E.3
FENSTER = 90.0        # Tage, Nachbarbesuche
LUECKE = 60.0         # Tage, trennt ASAS-SN-Saisons
MIN_SAISON = 12       # Messungen je Saison
SUCHE = 0.05          # Periodensuche +-5 %
N_PERM = 300
NAH = 20.0            # Tage, ASAS-SN-Naechte um einen Gaia-Besuch
PHASE_TAGE = 3.0      # Tage: ASAS-SN-Naechte gleicher Rotationsphase um einen tiefen Besuch
PHASE = 0.1           # Umlaeufe: so nah an einer ganzen Zahl von Umlaeufen gilt als gleiche Phase
FRUEH = 1979.0        # zweite Enteisung des Satelliten (Tag)
STERN_N2 = 3224016964521247616
BEGL_N2 = "3224017823514705920"
HIP = 1246567017319487104
RNG = np.random.default_rng(20261222)
LOG = []
ZAHLEN = {}
WELLE_ALT = {}


def sag(text=""):
    print(text, flush=True)
    LOG.append(text)


def asassn(sid):
    f = f"{DAT}/asassn/{sid}.csv"
    if not os.path.exists(f):
        return None
    d = pd.read_csv(f)
    if len(d) == 0:
        return None
    d = d[(d.flux > 0) & (d.mag_err < 0.1)].copy()
    d["t"] = d.hjd - 2455197.5
    d = d.sort_values("t").reset_index(drop=True)
    d["saison"] = np.concatenate([[0], np.cumsum(np.diff(d.t.values) > LUECKE)])
    return d


def welle(t, y, kam, p0, suche=SUCHE, n_perm=N_PERM, gitter=None):
    """Sinus mit Kamera-Nullpunkten; beste Welle im Periodengitter und Vertauschungstest.

    y: Fluss geteilt durch den Median der Kamera in der Saison. Rueckgabe: Spitze-Spitze (Bruchteil),
    Periode, Anzahl Vertauschungen mit mindestens so grossem Wert der Pruefgroesse, Reststreuung, Anpassung
    (A, B, Nullpunkte), Kameras.

    Pruefgroesse seit der dritten Nachpruefung (D-2, 22.12.2026): der Anteil der Quadratsumme um die
    Kamera-Nullpunkte, den der Sinus erklaert; die beste Periode ist die mit dem groessten Anteil. Bis dahin
    galt der groesste Hub im Gitter. Der Hub kann dort gross werden, wo die Messungen die Phasen ungleich
    abdecken, ohne dass die Welle viel erklaert. Die alte Pruefgroesse wird mit denselben Vertauschungen
    weiter mitgerechnet und steht in WELLE_ALT (Hub, Periode, Anzahl).
    """
    kameras = sorted(set(kam))
    null = np.stack([(kam == k).astype(float) for k in kameras], axis=1)
    if gitter is None:
        gitter = p0 * (1.0 + np.linspace(-suche, suche, 101))
    perm = np.stack([y[RNG.permutation(len(y))] for _ in range(n_perm)], axis=1) if n_perm else None
    q0 = np.linalg.qr(null)[0]
    rss0 = float(np.sum(y ** 2) - np.sum((q0.T @ y) ** 2))
    rss0_perm = np.sum(perm ** 2, axis=0) - np.sum((q0.T @ perm) ** 2, axis=0) if n_perm else None
    best, best_perm = (-1.0, None, None, None, None), np.zeros(n_perm)
    alt, alt_perm = (-1.0, None), np.zeros(n_perm)
    for p in gitter:
        x = np.column_stack([np.sin(2 * np.pi * t / p), np.cos(2 * np.pi * t / p), null])
        pinv = np.linalg.pinv(x)
        b = pinv @ y
        amp = 2 * float(np.hypot(b[0], b[1]))
        erkl = 1.0 - float(np.sum((y - x @ b) ** 2)) / rss0
        if erkl > best[0]:
            best = (erkl, float(p), b, float(np.std(y - x @ b, ddof=x.shape[1])), amp)
        if amp > alt[0]:
            alt = (amp, float(p))
        if n_perm:
            bp = pinv @ perm
            best_perm = np.maximum(best_perm, 1.0 - np.sum((perm - x @ bp) ** 2, axis=0) / rss0_perm)
            alt_perm = np.maximum(alt_perm, 2 * np.hypot(bp[0], bp[1]))
    WELLE_ALT.update(hub=alt[0], periode=alt[1], anzahl=int((alt_perm >= alt[0]).sum()) if n_perm else -1, erklaert=best[0])
    return best[4], best[1], int((best_perm >= best[0]).sum()) if n_perm else -1, best[3], best[2], kameras


def saisons(sid, d, p0):
    zeilen = []
    haupt = d.camera.value_counts().idxmax()
    bezug = float(d[d.camera == haupt].flux.median())
    for s, x in d.groupby("saison"):
        if len(x) < MIN_SAISON:
            continue
        kam = x.camera.values
        y = x.flux.values / x.groupby("camera").flux.transform("median").values
        amp, p, k, rest, _, _ = welle(x.t.values, y, kam, p0)
        h = x[x.camera == haupt]
        zeilen.append({"source_id": sid, "saison": int(s), "von": float(x.t.min()), "bis": float(x.t.max()), "messungen": len(x),
                       "kameras": "+".join(sorted(set(kam))), "bezugskamera": haupt,
                       "mittel_prozent": 100 * (float(h.flux.median()) / bezug - 1) if len(h) >= 6 else np.nan,
                       "welle_prozent": 100 * amp, "periode": p, "vertauschungen_groesser": k, "reststreuung_prozent": 100 * rest,
                       "erklaert_prozent": 100 * WELLE_ALT["erklaert"], "hub_groesster_prozent": 100 * WELLE_ALT["hub"],
                       "hub_groesster_periode": WELLE_ALT["periode"], "vertauschungen_groesser_hub": WELLE_ALT["anzahl"]})
    return pd.DataFrame(zeilen)


def teil1(a, un):
    sag("TEIL 1 (N-1): tiefe Besuche, Nachbarbesuche, Einzelmessungen, ASAS-SN je Saison")
    je_stern, alle_saisons = [], []
    for r in un.itertuples():
        sid = int(r.source_id)
        e = bk.einzeln(a, sid)
        b = bk.besuche(e)
        tief = np.where(b.g.values < TIEF)[0]
        nb, innen = [], []
        gr = np.concatenate([[0], np.cumsum(np.diff(e[np.isfinite(e.g)].zeit.values) > bk.suche.PAAR_STUNDEN / 24.0)])
        eg = e[np.isfinite(e.g)].assign(gruppe=gr)
        # D-4 (f): Die Einzelmessungen stehen in bk.einzeln gegen den Median aller Durchgaenge, die Besuche gegen den Median
        # der Besuche. Hier werden die Einzelmessungen auf den Normalwert der Besuche umgerechnet, damit beide vergleichbar sind.
        norm = float(np.nanmedian(1 + eg.groupby("gruppe").g.median().values / 100.0))
        for i in tief:
            andere = b[(np.abs(b.zeit - b.zeit[i]) <= FENSTER) & (b.index != i)]
            nb.append(float(andere.g.median()) if len(andere) else np.nan)
            m = eg[np.abs(eg.zeit - b.zeit[i]) < 0.6]
            mg = 100.0 * ((1 + m.g.values / 100.0) / norm - 1.0)
            assert abs(float(np.median(mg)) - float(b.g[i])) < 0.01, (sid, float(np.median(mg)), float(b.g[i]))
            innen.append((float(b.zeit[i]), [round(float(v), 1) for v in mg], 24 * float(m.zeit.max() - m.zeit.min())))
        spanne = max((max(v) - min(v) for _, v, _ in innen if len(v) > 1), default=np.nan)
        im_fenster = b[[bool((np.abs(b.zeit[tief] - z) <= FENSTER).any()) for z in b.zeit]]
        flach = im_fenster[im_fenster.g >= TIEF]
        unter = (b.g.values < -5.0).astype(int)
        nr = np.cumsum(np.concatenate([[1], np.diff(unter) != 0]))
        folgen = [np.where(nr == k)[0] for k in np.unique(nr[tief])]
        folge = max(folgen, key=len)
        am_ende = bool(folge[-1] == len(b) - 1)
        p0 = float(r.tess_periode_median) if np.isfinite(r.tess_periode_median) else np.nan
        zeile = {"source_id": sid, "periode": p0, "tiefe_besuche": len(tief),
                 "tage": " ".join(f"{b.zeit[i]:.0f}" for i in tief), "tiefster_prozent": float(b.g.min()),
                 "nachbarn_median_prozent": float(np.nanmedian(nb)) if np.isfinite(nb).any() else np.nan,
                 "nachbarn_min_prozent": float(np.nanmin(nb)) if np.isfinite(nb).any() else np.nan,
                 "nachbarn_max_prozent": float(np.nanmax(nb)) if np.isfinite(nb).any() else np.nan,
                 "fenster_besuche": len(im_fenster), "fenster_nicht_tief": len(flach),
                 "fenster_nicht_tief_min_prozent": float(flach.g.min()) if len(flach) else np.nan,
                 "fenster_nicht_tief_max_prozent": float(flach.g.max()) if len(flach) else np.nan,
                 "folge_unter_5_besuche": len(folge), "folge_unter_5_von": float(b.zeit[folge[0]]), "folge_unter_5_bis": float(b.zeit[folge[-1]]),
                 "folge_unter_5_tage": float(b.zeit[folge[-1]] - b.zeit[folge[0]]), "folge_bis_zum_letzten_besuch": am_ende,
                 "letzter_besuch": float(b.zeit.max()),
                 "fenster_nicht_tief_median_prozent": float(flach.g.median()) if len(flach) else np.nan,
                 "spanne_im_besuch_prozent": spanne, "tess_hub_min": r.tess_hub_min, "tess_hub_max": r.tess_hub_max}
        sag(f"\n{sid}  Periode {p0:.3f} d, {len(b)} Besuche, {len(tief)} tiefer als {abs(TIEF):.0f} % (Tage {zeile['tage']})")
        sag(f"   Median der uebrigen Besuche innerhalb von +-{FENSTER:.0f} Tagen, je tiefem Besuch: "
            + ", ".join("keiner" if not np.isfinite(v) else f"{v:+.1f}" for v in nb) + f"  ->  Median {zeile['nachbarn_median_prozent']:+.1f} %")
        sag(f"   Besuche innerhalb von +-{FENSTER:.0f} Tagen um die tiefen (diese eingeschlossen): {len(im_fenster)}, davon nicht tief: {len(flach)}"
            + (f" mit Median {flach.g.median():+.1f} % ({flach.g.min():+.1f} bis {flach.g.max():+.1f})" if len(flach) else ""))
        sag(f"   laengste Folge aufeinanderfolgender Besuche unter -5 %, die einen tiefen enthaelt: {len(folge)} Besuche, Tag {b.zeit[folge[0]]:.0f} bis {b.zeit[folge[-1]]:.0f} "
            f"({b.zeit[folge[-1]] - b.zeit[folge[0]]:.0f} Tage){', bis zum letzten Besuch der Reihe' if am_ende else ''}")
        if len(tief) == 2:
            dt = float(b.zeit[tief[1]] - b.zeit[tief[0]])
            zeile["umlaeufe_zwischen_den_beiden"] = dt / float(r.tess_periode_median)
            sag(f"   die beiden tiefen Besuche liegen {dt:.1f} Tage = {dt / float(r.tess_periode_median):.2f} Umlaeufe auseinander")
        vorher = b[(b.zeit < b.zeit[tief].min() - FENSTER) & (b.zeit >= b.zeit[tief].min() - 500)]
        if len(vorher):
            zeile["vorher_500_median_prozent"] = float(vorher.g.median())
            sag(f"   Besuche in den 500 Tagen davor (ausserhalb des Fensters): {len(vorher)}, Median {vorher.g.median():+.1f} % ({vorher.g.min():+.1f} bis {vorher.g.max():+.1f})")
        wf = f"{DAT}/neowise/besuche_{sid}.csv"
        if os.path.exists(wf):
            w = pd.read_csv(wf)
            w["rel"] = 100 * (10 ** (-0.4 * (w.w2 - w.w2.median())) - 1)
            for i in tief:
                nah = w[np.abs(w.zeit - b.zeit[i]) <= 3.0]
                for q in nah.itertuples():
                    zeile.setdefault("neowise_nah_tage", float(q.zeit - b.zeit[i]))
                    zeile.setdefault("neowise_nah_prozent", float(q.rel))
                    zeile.setdefault("neowise_nah_fehler", float(92.1 * q.w2_fehler))
                    zeile.setdefault("neowise_nah_erwartet", float(r.w2_steigung * b.g[i]))
                    zeile.setdefault("neowise_nah_gaia", float(b.g[i]))
                    sag(f"   NEOWISE {q.zeit - b.zeit[i]:+.1f} Tage vom Besuch von Tag {b.zeit[i]:.0f} (G {b.g[i]:+.1f} %): W2 {q.rel:+.1f} +- {92.1 * q.w2_fehler:.1f} %; "
                        f"mit der Steigung des Sterns ({r.w2_steigung:.2f}) erwartet {r.w2_steigung * b.g[i]:+.1f} %")
        if os.path.exists(wf) and len(tief) and b.zeit[tief].min() < FRUEH:
            # tiefe Besuche vor der zweiten Enteisung: folgt NEOWISE mit und ohne die fruehen Epochen derselben Geraden?
            w["fehler"] = 100 * 0.921 * w.w2_fehler
            w["g"] = interpoliere(b.zeit.values, b.g.values, w.zeit.values)
            ok = w[w.g.notna()]
            sp = ok[ok.zeit > FRUEH]
            alle_w = gerade(ok.g.values, ok.rel.values)
            st_w, st_f, s_w, xm, ym, sxx, kor = gerade(sp.g.values, sp.rel.values)
            zeile.update(frueh_w2_alle=alle_w[0], frueh_w2_alle_fehler=alle_w[1], frueh_w2_spaet=st_w, frueh_w2_spaet_fehler=st_f,
                         frueh_w2_epochen=len(ok), frueh_w2_epochen_spaet=len(sp), frueh_tiefe_durchgaenge_max=int(b.n.values[tief].max()))
            sag(f"   tiefe Besuche vor Tag {FRUEH:.0f} (je {', '.join(str(int(v)) for v in b.n.values[tief])} Durchgaenge): NEOWISE W2 gegen G mit allen {len(ok)} Epochen "
                f"{alle_w[0]:.2f} +- {alle_w[1]:.2f}, mit den {len(sp)} Epochen danach {st_w:.2f} +- {st_f:.2f}")
            sig_max = 0.0
            for q in ok[ok.zeit <= FRUEH].itertuples():
                erwartet = ym + st_w * (q.g - xm)
                sig = float(np.sqrt(s_w ** 2 * (1 + 1 / len(sp) + (q.g - xm) ** 2 / sxx) + q.fehler ** 2))
                sig_max = max(sig_max, abs(q.rel - erwartet) / sig)
                sag(f"      Epoche Tag {q.zeit:.0f}: Gaia G dort {q.g:+.1f} %, W2 erwartet {erwartet:+.1f} %, gemessen {q.rel:+.1f} +- {q.fehler:.1f} % "
                    f"({(q.rel - erwartet) / sig:+.1f} Standardabweichungen)")
            zeile["frueh_w2_abstand_max_sigma"] = sig_max
        for tag, werte, stunden in innen:
            if len(werte) > 1:
                sag(f"   Einzelmessungen im Besuch von Tag {tag:.0f} (gegen den Normalwert der Besuche): {werte} % innerhalb von {stunden:.1f} Stunden")
        d = asassn(sid)
        if d is None or not np.isfinite(p0):
            sag("   ASAS-SN: keine Daten")
        else:
            st = saisons(sid, d, p0)
            alle_saisons.append(st)
            kmed = d.groupby("camera").flux.transform("median")
            d["rel"] = 100 * (d.flux / kmed - 1)
            for i in tief:
                nah = d[np.abs(d.t - b.zeit[i]) <= 1.0]
                for q in nah.itertuples():
                    if abs(q.t - b.zeit[i]) <= 0.25 and abs(q.t - b.zeit[i]) < abs(zeile.get("asassn_gleichzeitig_tage", 9.0)):
                        zeile.update(asassn_gleichzeitig_tage=float(q.t - b.zeit[i]), asassn_gleichzeitig_prozent=float(q.rel), gaia_gleichzeitig_prozent=float(b.g[i]))
                    sag(f"   ASAS-SN-Nacht {q.t - b.zeit[i]:+.2f} Tage vom Besuch von Tag {b.zeit[i]:.0f} (G {b.g[i]:+.1f} %): {q.rel:+.1f} % (Kamera {q.camera})")
            for q in st.itertuples():
                sag(f"   ASAS-SN Saison Tag {q.von:.0f} bis {q.bis:.0f} ({q.messungen} Messungen, {q.kameras}): Mittel {q.mittel_prozent:+.1f} %, "
                    f"Welle {q.welle_prozent:.1f} % bei {q.periode:.3f} d ({q.vertauschungen_groesser} von {N_PERM} Vertauschungen groesser), Rest {q.reststreuung_prozent:.1f} %")
            if len(st) and len(tief):
                t0, t1 = b.zeit[tief].min(), b.zeit[tief].max()
                abst = np.maximum(0, np.maximum(st.von.values - t1, t0 - st.bis.values))
                # die Saison, die die meisten tiefen Besuche enthaelt, sonst die naechste
                drin = [int(((b.zeit[tief] >= q.von - 15) & (b.zeit[tief] <= q.bis + 15)).sum()) for q in st.itertuples()]
                k = int(np.argmax(drin)) if max(drin) > 0 else int(np.argmin(abst))
                q = st.iloc[k]
                zeile.update(asassn_von=q.von, asassn_bis=q.bis, asassn_tiefe_besuche_darin=drin[k], asassn_abstand_tage=float(abst[k]) if drin[k] == 0 else 0.0,
                             asassn_welle_prozent=q.welle_prozent, asassn_vertauschungen=int(q.vertauschungen_groesser),
                             asassn_mittel_prozent=q.mittel_prozent, asassn_welle_min_prozent=float(st.welle_prozent.min()),
                             asassn_welle_max_prozent=float(st.welle_prozent.max()))
                sag(f"   -> Saison zu den tiefen Besuchen: Tag {q.von:.0f} bis {q.bis:.0f} (enthaelt {drin[k]} von {len(tief)}; Abstand {zeile['asassn_abstand_tage']:.0f} Tage): "
                    f"Welle {q.welle_prozent:.1f} %, Mittel {q.mittel_prozent:+.1f} %")
                # ASAS-SN-Naechte derselben Rotationsphase kurz vor oder nach einem tiefen Besuch (Periode der Saison)
                if drin[k] > 0:
                    sais = d[(d.t >= q.von) & (d.t <= q.bis)]
                    smed = sais.groupby("camera").flux.transform("median")
                    sais = sais.assign(rel_saison=100 * (sais.flux / smed - 1))
                    for i in tief:
                        for n in sais[(np.abs(sais.t - b.zeit[i]) <= PHASE_TAGE) & (np.abs(sais.t - b.zeit[i]) > 0.25)].itertuples():
                            uml = (n.t - b.zeit[i]) / q.periode
                            if abs(uml - round(uml)) <= PHASE:
                                if abs(n.t - b.zeit[i]) < abs(zeile.get("asassn_phasengleich_tage", 99.0)):
                                    zeile.update(asassn_phasengleich_tage=float(n.t - b.zeit[i]), asassn_phasengleich_umlaeufe=float(uml),
                                                 asassn_phasengleich_prozent=float(n.rel), asassn_phasengleich_saison_prozent=float(n.rel_saison),
                                                 gaia_phasengleich_prozent=float(b.g[i]), gaia_phasengleich_tag=float(b.zeit[i]))
                                sag(f"   ASAS-SN-Nacht gleicher Phase: {n.t - b.zeit[i]:+.2f} Tage = {uml:+.2f} Umlaeufe (Periode {q.periode:.4f} d) vom Besuch von Tag {b.zeit[i]:.0f} "
                                    f"(G {b.g[i]:+.1f} %): {n.rel:+.1f} % gegen den Median der Kamera, {n.rel_saison:+.1f} % gegen den der Saison")
        je_stern.append(zeile)
    t = pd.DataFrame(je_stern)
    t.to_csv(f"{UN}/einordnung.csv", index=False)
    pd.concat(alle_saisons).to_csv(f"{UN}/einordnung_saisons.csv", index=False)
    return t


def interpoliere(z, g, t):
    """Gaia-G zur Zeit t, linear zwischen Nachbarbesuchen, die hoechstens 150 Tage auseinanderliegen."""
    aus = np.full(len(t), np.nan)
    for n, x in enumerate(t):
        davor, danach = np.where(z <= x)[0], np.where(z > x)[0]
        if len(davor) and len(danach) and z[danach[0]] - z[davor[-1]] <= 150:
            i, j = davor[-1], danach[0]
            aus[n] = g[i] + (g[j] - g[i]) * (x - z[i]) / (z[j] - z[i])
    return aus


def gerade(x, y):
    n = len(x)
    xm, ym = x.mean(), y.mean()
    sxx = float(np.sum((x - xm) ** 2))
    b = float(np.sum((x - xm) * (y - ym)) / sxx)
    rest = y - ym - b * (x - xm)
    s = float(np.sqrt(np.sum(rest ** 2) / (n - 2)))
    return b, s / np.sqrt(sxx), s, xm, ym, sxx, float(np.corrcoef(x, y)[0, 1])


def v_aus_gaia(g, farbe):
    """V aus G und BP-RP (Polynom der Gaia-Dokumentation zu EDR3, Riello u. a. 2021; Streuung 0,03 mag)."""
    return g - (-0.02704 + 0.01424 * farbe - 0.2156 * farbe ** 2 + 0.01426 * farbe ** 3)


def teil2(a, un):
    sid = STERN_N2
    sag(f"\n\nTEIL 2 (N-2): {sid} in Gaia, ASAS-SN und NEOWISE")
    b = bk.besuche(bk.einzeln(a, sid))
    d = asassn(sid)
    haupt = d.camera.value_counts().idxmax()
    h = d[d.camera == haupt].copy()
    h["rel"] = 100 * (h.flux / h.flux.median() - 1)
    sag(f"ASAS-SN: {len(d)} Messungen, Kameras {dict(d.camera.value_counts())}; Bezugskamera {haupt} (Tag {h.t.min():.0f} bis {h.t.max():.0f}), "
        f"Abweichungen gegen den Median dieser Kamera; Gaia gegen den Median aller Besuche")
    zeilen = []
    for z, g, bp, rp in zip(b.zeit, b.g, b.bp, b.rp):
        nah = h[np.abs(h.t - z) <= NAH]
        zeilen.append({"zeit": z, "gaia_g": g, "gaia_bp": bp, "gaia_rp": rp, "asassn_naechte": len(nah),
                       "asassn_median": float(nah.rel.median()) if len(nah) >= 2 else np.nan})
    t = pd.DataFrame(zeilen)
    t["gaia_minus_asassn"] = t.gaia_g - t.asassn_median
    t.to_csv(f"{UN}/einordnung_3224.csv", index=False)
    v = t[t.asassn_median.notna()]
    frueh, spaet = v[v.zeit < FRUEH], v[v.zeit >= FRUEH]
    sag(f"Gaia-Besuche mit mindestens zwei ASAS-SN-Naechten innerhalb von +-{NAH:.0f} Tagen: {len(v)} ({len(frueh)} vor Tag {FRUEH:.0f}, {len(spaet)} danach)")
    for q in frueh.itertuples():
        sag(f"   Tag {q.zeit:6.0f}: Gaia G {q.gaia_g:+6.1f} % (BP {q.gaia_bp:+.1f}, RP {q.gaia_rp:+.1f}), ASAS-SN {q.asassn_median:+5.1f} % ({q.asassn_naechte} Naechte), Unterschied {q.gaia_minus_asassn:+6.1f}")
    sag(f"   danach: Unterschied im Median {spaet.gaia_minus_asassn.median():+.1f}, Spanne {spaet.gaia_minus_asassn.min():+.1f} bis {spaet.gaia_minus_asassn.max():+.1f}, "
        f"Betrag im Median {spaet.gaia_minus_asassn.abs().median():.1f}, hoechstens {spaet.gaia_minus_asassn.abs().max():.1f}")
    ohne = b[(b.zeit < FRUEH) & ~b.zeit.isin(v.zeit)]
    sag(f"   fruehe Besuche ohne ASAS-SN-Naechte in der Naehe: " + ", ".join(f"Tag {z:.0f} ({g:+.1f} %)" for z, g in zip(ohne.zeit, ohne.g)))
    # Naechte unmittelbar um die tiefen Besuche
    for z in b.zeit[b.g < TIEF]:
        nah = h.assign(dt=h.t - z).sort_values("dt", key=np.abs).head(3).sort_values("dt")
        sag(f"   naechste Naechte um Tag {z:.0f}: " + ", ".join(f"{q.dt:+.1f} d: {q.rel:+.1f} %" for q in nah.itertuples()))
    # je Saison
    sag("Je ASAS-SN-Saison (Bezugskamera):")
    aus = {}
    for s, x in h.groupby("saison"):
        gz = b[(b.zeit >= x.t.min() - 15) & (b.zeit <= x.t.max() + 15)]
        if len(x) < 6:
            continue
        fehler = 1.2533 * 1.4826 * float(np.median(np.abs(x.rel - x.rel.median()))) / np.sqrt(len(x))
        sag(f"   Tag {x.t.min():.0f} bis {x.t.max():.0f}: ASAS-SN {x.rel.median():+5.1f} +- {fehler:.1f} % ({len(x)} Naechte), tiefste Nacht {x.rel.min():+.1f} %; "
            + (f"Gaia {gz.g.median():+5.1f} % ({len(gz)} Besuche), Unterschied {gz.g.median() - x.rel.median():+.1f}" if len(gz) else "kein Gaia-Besuch"))
    erste = h[(h.t < FRUEH) & (h.t > 1600)]
    sag("Naechte der Saison vor Tag %.0f, die fuenf dunkelsten: " % FRUEH + ", ".join(f"Tag {q.t:.1f}: {q.rel:+.1f} %" for q in erste.sort_values("rel").head(5).itertuples()))
    sag(f"   Naechte dieser Saison mehr als 5 % unter dem Median der Kamera: {int((erste.rel < -5).sum())} von {len(erste)}; mehr als 7 %: {int((erste.rel < -7).sum())}")
    aus.update(asassn_naechte_frueh=len(erste), asassn_tiefste_nacht_frueh=float(erste.rel.min()), asassn_median_frueh=float(erste.rel.median()),
               gaia_tief_min=float(b.g[b.g < TIEF].min()), gaia_tief_max=float(b.g[b.g < TIEF].max()),
               unterschied_frueh_min=float(frueh.gaia_minus_asassn.abs().min()), unterschied_frueh_max=float(frueh.gaia_minus_asassn.abs().max()),
               unterschied_frueh_n=len(frueh), unterschied_spaet_max=float(spaet.gaia_minus_asassn.abs().max()),
               unterschied_spaet_median=float(spaet.gaia_minus_asassn.abs().median()), unterschied_spaet_n=len(spaet))
    sag(f"Saison vor Tag {FRUEH:.0f}: {len(erste)} Naechte, Median {erste.rel.median():+.1f} %, tiefste {erste.rel.min():+.1f} %")
    # Rotationswelle der ersten Saison und Perioden je Saison (Gitter 1,1 bis 10 Tage)
    gitter = 1.0 / np.linspace(1 / 10.0, 1 / 1.1, 1800)
    sag("Perioden an der Lage des Sterns (ASAS-SN, alle Kameras, Suche 1,1 bis 10 Tage, 200 Vertauschungen):")
    for s, x in d.groupby("saison"):
        if len(x) < 20:
            continue
        y = x.flux.values / x.groupby("camera").flux.transform("median").values
        amp, p, k, rest, koeff, kams = welle(x.t.values, y, x.camera.values, None, n_perm=200, gitter=gitter)
        a288 = welle(x.t.values, y, x.camera.values, None, n_perm=0, gitter=np.array([2.884]))[0]
        sag(f"   Tag {x.t.min():.0f} bis {x.t.max():.0f} ({len(x)} Messungen): staerkste Welle {100 * amp:.1f} % bei {p:.3f} d ({k} von 200 groesser), Rest {100 * rest:.1f} %; "
            f"bei 2,884 d: {100 * a288:.1f} %")
        p0 = float(un[un.source_id == sid].tess_periode_median.iloc[0])
        amp2, p2, k2, rest2, koeff2, _ = welle(x.t.values, y, x.camera.values, p0)
        sag(f"      Suche nur +-{100 * SUCHE:.0f} % um {p0:.2f} d: Welle {100 * amp2:.1f} % bei {p2:.3f} d ({k2} von {N_PERM} groesser), Rest {100 * rest2:.1f} %")
        if 1600 < x.t.min() < FRUEH:
            for z, g in zip(b.zeit[b.g < TIEF], b.g[b.g < TIEF]):
                wert = 100 * (koeff2[0] * np.sin(2 * np.pi * z / p2) + koeff2[1] * np.cos(2 * np.pi * z / p2))
                sag(f"      diese Welle sagt fuer den Gaia-Besuch von Tag {z:.0f} voraus: {wert:+.1f} % (Gaia: {g:+.1f} %)")
            aus.update(welle_erste_saison=100 * amp2, periode_erste_saison=p2, welle_erste_perm=k2, rest_erste_saison=100 * rest2)
        aus.setdefault("perioden", []).append((float(x.t.min()), p2, 100 * amp2, k2, 100 * a288))
    # NEOWISE
    w = pd.read_csv(f"{DAT}/neowise/besuche_{sid}.csv")
    w["rel"] = 100 * (10 ** (-0.4 * (w.w2 - w.w2.median())) - 1)
    w["fehler"] = 100 * 0.921 * w.w2_fehler
    w["g"] = interpoliere(b.zeit.values, b.g.values, w.zeit.values)
    ok = w[w.g.notna()]
    alle = gerade(ok.g.values, ok.rel.values)
    sp = ok[ok.zeit > FRUEH]
    st, st_f, s, xm, ym, sxx, kor = gerade(sp.g.values, sp.rel.values)
    sag(f"NEOWISE W2 gegen Gaia G (zeitlich interpoliert): alle {len(ok)} Epochen Steigung {alle[0]:.2f} +- {alle[1]:.2f}; "
        f"die {len(sp)} Epochen nach Tag {FRUEH:.0f}: {st:.2f} +- {st_f:.2f}, Korrelation {kor:.2f}, Reststreuung {s:.2f} %")
    aus.update(w2_alle=alle[0], w2_alle_f=alle[1], w2_spaet=st, w2_spaet_f=st_f, w2_spaet_n=len(sp), w2_frueh=[])
    for q in ok[ok.zeit <= FRUEH].itertuples():
        erwartet = ym + st * (q.g - xm)
        sig = float(np.sqrt(s ** 2 * (1 + 1 / len(sp) + (q.g - xm) ** 2 / sxx) + q.fehler ** 2))
        sag(f"   Epoche Tag {q.zeit:.0f} ({int(q.aufnahmen)} Aufnahmen): Gaia G dort {q.g:+.1f} %, W2 erwartet {erwartet:+.1f} %, gemessen {q.rel:+.1f} +- {q.fehler:.1f} %, "
            f"Abstand {q.rel - erwartet:+.1f} Prozentpunkte = {(q.rel - erwartet) / sig:.1f} Standardabweichungen")
        aus["w2_frueh"].append((float(q.zeit), float(q.g), float(erwartet), float(q.rel), float(q.fehler), float((q.rel - erwartet) / sig)))
    # misst ASAS-SN den Stern oder das Paar?
    ein = pd.read_csv(f"{DAT}/asassn/eintrag_{sid}.csv").iloc[0]
    r = un[un.source_id == sid].iloc[0]
    roh = pd.read_csv(f"{DAT}/weite_begleiter_dr3.csv", dtype={"Source": str})
    roh["Source"] = roh.Source.str.strip()
    bg = roh[roh.Source == BEGL_N2].iloc[0]
    v_s, v_b = v_aus_gaia(r.g_mag, r.bp_rp), v_aus_gaia(float(bg.Gmag), float(bg["BP-RP"]))
    v_paar = -2.5 * np.log10(10 ** (-0.4 * v_s) + 10 ** (-0.4 * v_b))
    sag(f"ASAS-SN mittlere Helligkeit V = {ein.mean_vmag:.2f}; aus Gaia: Stern allein V = {v_s:.2f}, Begleiter {v_b:.2f}, beide zusammen {v_paar:.2f}")
    aus.update(v_asassn=float(ein.mean_vmag), v_stern=float(v_s), v_paar=float(v_paar))
    fr = b[b.zeit < FRUEH]
    sag("Durchgaenge je Besuch vor Tag %.0f: " % FRUEH + ", ".join(f"Tag {z:.0f}: {int(n)}" for z, n in zip(fr.zeit, fr.n)))
    aus.update(tief_durchgaenge_max=int(b.n[b.g < TIEF].max()), tief_besuche=int((b.g < TIEF).sum()))
    aus.update(fruehe_besuche=len(fr), fruehe_min=float(fr.g.min()), fruehe_max=float(fr.g.max()), fruehe_von=float(fr.zeit.min()), fruehe_bis=float(fr.zeit.max()),
               bp_tief_min=float(b.bp[b.g < TIEF].min()), bp_tief_max=float(b.bp[b.g < TIEF].max()),
               rp_tief_min=float(b.rp[b.g < TIEF].min()), rp_tief_max=float(b.rp[b.g < TIEF].max()),
               asassn_naechte_ueber_5=int((erste.rel < -5).sum()), asassn_zweittiefste_frueh=float(erste.rel.sort_values().iloc[1]),
               unterschied_spaet_min_mit_vorzeichen=float(spaet.gaia_minus_asassn.min()), unterschied_spaet_max_mit_vorzeichen=float(spaet.gaia_minus_asassn.max()))
    for i, (z, g, erw, rel, fehler, sig) in enumerate(aus.pop("w2_frueh")):
        aus.update({f"w2_frueh{i + 1}_tag": z, f"w2_frueh{i + 1}_gaia": g, f"w2_frueh{i + 1}_erwartet": erw, f"w2_frueh{i + 1}_gemessen": rel,
                    f"w2_frueh{i + 1}_fehler": fehler, f"w2_frueh{i + 1}_sigma": sig})
    for i, (von, p, amp, k, a288) in enumerate(aus.pop("perioden")):
        aus.update({f"saison{i + 1}_von": von, f"saison{i + 1}_periode": p, f"saison{i + 1}_welle": amp, f"saison{i + 1}_perm": k, f"saison{i + 1}_welle_288": a288})
    aus.update(v_begl=float(v_b))
    aus.update(teil2_begleiter(a, b, d, haupt, t, un))
    for k, v in aus.items():
        ZAHLEN["n2_" + k] = v
    return aus


def hole_begleiter():
    """ASAS-SN-Messreihe am Ort des Begleiters laden (Photometry Database, anonym, nur Koordinaten)."""
    import io

    import requests
    ziel = f"{DAT}/asassn/{BEGL_N2}.csv"
    if os.path.exists(ziel):
        return
    roh = pd.read_csv(f"{DAT}/weite_begleiter_dr3.csv", dtype={"Source": str})
    roh["Source"] = roh.Source.str.strip()
    bg = roh[roh.Source == BEGL_N2].iloc[0]
    j = requests.get("https://asas-sn.osu.edu/photometry.json", params={"ra": float(bg.RA_ICRS), "dec": float(bg.DE_ICRS), "radius": 0.25}, timeout=100).json()
    treffer = j.get("results", j) if isinstance(j, dict) else j
    if not treffer:
        sag("ASAS-SN: kein Eintrag am Ort des Begleiters")
        return
    pd.DataFrame(treffer).to_csv(f"{DAT}/asassn/eintrag_{BEGL_N2}.csv", index=False)
    link = treffer[0]["link"].replace(".json", ".csv")
    if link.startswith("/"):
        link = "https://asas-sn.osu.edu" + link
    pd.read_csv(io.StringIO(requests.get(link, timeout=100).text)).to_csv(ziel, index=False)


def teil2_begleiter(a, b, d, haupt, t, un):
    """Gegenprobe zu N-2: Stern gegen Begleiter, in Gaia (dieselben Durchgaenge) und in ASAS-SN (dieselben Aufnahmen)."""
    aus = {}
    db = asassn(BEGL_N2)
    if db is None:
        sag("Gegenprobe mit dem Begleiter entfaellt: seine ASAS-SN-Messreihe fehlt (mit --abruf laden).")
        return aus
    sag(f"\nGegenprobe mit dem Begleiter {BEGL_N2} (ASAS-SN-Messreihe an seinem Ort, {len(db)} Messungen)")
    bb = bk.besuche(bk.einzeln(a, int(BEGL_N2)))
    # dieselben ASAS-SN-Aufnahmen der Bezugskamera
    s1 = d[d.camera == haupt].assign(k=lambda x: (x.hjd * 1e4).round().astype("int64"))
    s2 = db[db.camera == haupt].assign(k=lambda x: (x.hjd * 1e4).round().astype("int64"))
    m = s1.merge(s2[["k", "flux"]], on="k", suffixes=("", "_b"))
    m["verh"] = m.flux / m.flux_b
    for spalte, name in (("flux", "rel_s"), ("flux_b", "rel_b"), ("verh", "rel_v")):
        m[name] = 100 * (m[spalte] / m[spalte].median() - 1)
    sag(f"Aufnahmen der Kamera {haupt} mit beiden Sternen: {len(m)} von {len(s1)}; Flussverhaeltnis Stern/Begleiter im Median {m.verh.median():.3f}")
    for kam in sorted(set(d.camera) - {haupt}):
        x1 = d[d.camera == kam].assign(k=lambda x: (x.hjd * 1e4).round().astype("int64"))
        x2 = db[db.camera == kam].assign(k=lambda x: (x.hjd * 1e4).round().astype("int64"))
        mm = x1.merge(x2[["k", "flux"]], on="k", suffixes=("", "_b"))
        sag(f"   Kamera {kam}: {len(mm)} gemeinsame Aufnahmen, Flussverhaeltnis im Median {(mm.flux / mm.flux_b).median():.3f} (nicht verwendet: anderes Verhaeltnis als Kamera {haupt})")
    # dieselben Gaia-Besuche
    zeilen = []
    for z, g in zip(b.zeit, b.g):
        j = int(np.argmin(np.abs(bb.zeit.values - z)))
        gb = float(bb.g.values[j]) if abs(bb.zeit.values[j] - z) < 0.05 else np.nan
        nah = m[np.abs(m.t - z) <= NAH]
        ok = len(nah) >= 2
        zeilen.append({"zeit": z, "gaia_begleiter_g": gb, "gaia_verhaeltnis": 100 * ((1 + g / 100) / (1 + gb / 100) - 1),
                       "asassn_bilder_paar": len(nah), "asassn_stern": float(nah.rel_s.median()) if ok else np.nan,
                       "asassn_begleiter": float(nah.rel_b.median()) if ok else np.nan, "asassn_verhaeltnis": float(nah.rel_v.median()) if ok else np.nan})
    p = pd.DataFrame(zeilen)
    spaet = (p.zeit >= FRUEH) & p.asassn_verhaeltnis.notna() & p.gaia_begleiter_g.notna()
    for name, gaia, asn in (("stern", b.g.values, p.asassn_stern), ("begleiter", p.gaia_begleiter_g, p.asassn_begleiter), ("verhaeltnis", p.gaia_verhaeltnis, p.asassn_verhaeltnis)):
        u = gaia - asn
        p["unterschied_" + name] = u - u[spaet].median()
    t = t.merge(p, on="zeit", how="left")
    t.to_csv(f"{UN}/einordnung_3224.csv", index=False)
    v = t[t.unterschied_verhaeltnis.notna()]
    fr, sp = v[v.zeit < FRUEH], v[v.zeit >= FRUEH]
    sag(f"Gaia minus ASAS-SN je gemeinsamem Besuch (Nullpunkt: Median der {len(sp)} Besuche nach Tag {FRUEH:.0f}); Stern, Begleiter, Verhaeltnis Stern/Begleiter:")
    for q in fr.itertuples():
        sag(f"   Tag {q.zeit:6.0f}: Gaia Stern {q.gaia_g:+6.1f} %, Begleiter {q.gaia_begleiter_g:+5.1f} %; ASAS-SN Stern {q.asassn_stern:+5.1f} %, Begleiter {q.asassn_begleiter:+5.1f} % "
            f"({q.asassn_bilder_paar} Aufnahmen); Unterschied Stern {q.unterschied_stern:+6.1f}, Begleiter {q.unterschied_begleiter:+5.1f}, Verhaeltnis {q.unterschied_verhaeltnis:+6.1f}")
    for name in ("stern", "begleiter", "verhaeltnis"):
        u = sp["unterschied_" + name]
        sag(f"   danach, {name}: Spanne {u.min():+.1f} bis {u.max():+.1f}, Streuung {u.std():.1f}, groesster Betrag {u.abs().max():.1f}")
    tief = fr[fr.gaia_g < TIEF]
    flach = fr[fr.gaia_g >= TIEF]
    sag(f"   tiefe Besuche mit ASAS-SN-Aufnahmen: {len(tief)} von {int((b.g < TIEF).sum())}")
    # ASAS-SN im Zeitraum der tiefen Besuche
    z_tief = b.zeit[b.g < TIEF]
    w = m[(m.t >= z_tief.min() - 30) & (m.t <= z_tief.max() + 30)]
    f_w = w.rel_v.std() / np.sqrt(len(w))
    sag(f"ASAS-SN zwischen Tag {z_tief.min() - 30:.0f} und {z_tief.max() + 30:.0f} (30 Tage um die tiefen Besuche): {len(w)} Aufnahmen, Stern {w.rel_s.median():+.1f} %, "
        f"Begleiter {w.rel_b.median():+.1f} %, Verhaeltnis im Mittel {w.rel_v.mean():+.1f} +- {f_w:.1f} %; Gaia-Verhaeltnis in den tiefen Besuchen "
        + ", ".join(f"{x:+.1f}" for x in t.gaia_verhaeltnis[t.gaia_g < TIEF]) + " % (gegen den Median aller Besuche)")
    aus.update(paar_bilder=len(m), paar_verhaeltnis=float(m.verh.median()), verh_tief_n=len(tief),
               verh_tief_min=float(tief.unterschied_verhaeltnis.abs().min()), verh_tief_max=float(tief.unterschied_verhaeltnis.abs().max()),
               stern_tief_min=float(tief.unterschied_stern.abs().min()), stern_tief_max=float(tief.unterschied_stern.abs().max()),
               verh_flach_n=len(flach), verh_flach_max=float(flach.unterschied_verhaeltnis.abs().max()),
               stern_flach_min=float(flach.unterschied_stern.abs().min()), stern_flach_max=float(flach.unterschied_stern.abs().max()),
               begl_flach_min=float(flach.unterschied_begleiter.abs().min()), begl_flach_max=float(flach.unterschied_begleiter.abs().max()),
               begl_flach_vorzeichen=float(flach.unterschied_begleiter.max()),
               verh_spaet_n=len(sp), verh_spaet_max=float(sp.unterschied_verhaeltnis.abs().max()), verh_spaet_streuung=float(sp.unterschied_verhaeltnis.std()),
               stern_spaet_max=float(sp.unterschied_stern.abs().max()), begl_spaet_max=float(sp.unterschied_begleiter.abs().max()),
               begl_spaet_min_mit_vorzeichen=float(sp.unterschied_begleiter.min()),
               fenster_bilder=len(w), fenster_verh=float(w.rel_v.mean()), fenster_verh_f=float(f_w), fenster_stern=float(w.rel_s.median()))
    # Rotation: Stern und Begleiter je Saison, dieselbe Suche
    p0 = float(un[un.source_id == STERN_N2].tess_periode_median.iloc[0])
    sag(f"Rotationswelle je Saison am Ort des Begleiters (Suche +-{100 * SUCHE:.0f} % um {p0:.2f} d wie beim Stern):")
    per = []
    for s, x in db.groupby("saison"):
        if len(x) < 20:
            continue
        y = x.flux.values / x.groupby("camera").flux.transform("median").values
        amp, pp, k, rest, _, _ = welle(x.t.values, y, x.camera.values, p0)
        sag(f"   Tag {x.t.min():.0f} bis {x.t.max():.0f} ({len(x)} Messungen): Welle {100 * amp:.1f} % bei {pp:.3f} d ({k} von {N_PERM} groesser), Rest {100 * rest:.1f} %")
        per.append((pp, 100 * amp, k))
    for i, (pp, amp, k) in enumerate(per):
        aus.update({f"begl_saison{i + 1}_periode": pp, f"begl_saison{i + 1}_welle": amp, f"begl_saison{i + 1}_perm": k})
    ein = pd.read_csv(f"{DAT}/asassn/eintrag_{BEGL_N2}.csv").iloc[0]
    aus.update(v_asassn_begl=float(ein.mean_vmag))
    sag(f"ASAS-SN mittlere Helligkeit am Ort des Begleiters V = {ein.mean_vmag:.2f}")
    return aus


def teil3(un):
    sag("\n\nTEIL 3 (N-3): Schwarzkoerper-Vorhersage W2/G fuer Flecken")
    for d in (200, 500, 1000, 1500):
        sag(f"   5150 K (Kandidat 13), Fleck {d} K kuehler: {ff.infrarot_zu_g(ff.W2_NM, 5150.0, 5150.0 - d):.3f}")
    werte = []
    for r in un.itertuples():
        v = [float(ff.infrarot_zu_g(ff.W2_NM, r.teff, r.teff - d)) for d in (200, 1000)]
        werte.append(v)
        sag(f"   {int(r.source_id)}  Teff {r.teff:.0f} K: W2/G fuer Flecken 200 bis 1000 K kuehler (wie im Paper fuer Kandidat 13) {min(v):.2f} bis {max(v):.2f}; gemessen {r.w2_steigung:.2f} +- {r.w2_steigung_fehler:.2f}"
            f" (Abstand zur unteren Vorhersage {(min(v) - r.w2_steigung) / r.w2_steigung_fehler:+.1f} Standardfehler)")
    werte = np.array(werte)
    sag(f"   Spanne ueber die elf Sterne: {werte.min():.2f} bis {werte.max():.2f} (Teff {un.teff.min():.0f} bis {un.teff.max():.0f} K)")
    ZAHLEN.update(n3_vorhersage_min=float(werte.min()), n3_vorhersage_max=float(werte.max()), n3_teff_min=float(un.teff.min()), n3_teff_max=float(un.teff.max()))
    return float(werte.min()), float(werte.max())


TESS_ORDNER = "../daten/unruhige/tess"
# HIP 68549 = TIC 233434517: Sektor 23 im Takt von 2 Minuten (SPOC), Sektor 50 aus den Vollbildern (TESS-SPOC)
TESS_HIP = {23: "tess2020078014623-s0023-0000000233434517-0177-s_lc.fits",
            50: "hlsp_tess-spoc_tess_phot_0000000233434517-s0050_tess_v1_lc.fits"}


def teil4(verzeichnis):
    from astropy.io import fits
    sag(f"\n\nTEIL 4 (N-4): HIP 68549 in TESS (Dateien aus {verzeichnis})")
    aus = {}
    for sektor, name in TESS_HIP.items():
        with fits.open(f"{verzeichnis}/{name}") as hd:
            x = hd[1].data
            t, f, q = np.array(x["TIME"], float), np.array(x["PDCSAP_FLUX"], float), np.array(x["QUALITY"])
            crowd = hd[1].header.get("CROWDSAP")
        ok = np.isfinite(t) & np.isfinite(f) & (q == 0)
        t, f = t[ok], f[ok] / np.nanmedian(f[ok])
        # auf 30 Minuten mitteln
        k = np.floor((t - t[0]) / (30 / 1440.0)).astype(int)
        tb = pd.DataFrame({"k": k, "t": t, "f": f}).groupby("k").agg(t=("t", "mean"), f=("f", "mean"), n=("f", "size")).reset_index(drop=True)
        frequenzen = np.linspace(1 / 10.0, 1 / 0.3, 4000)
        from astropy.timeseries import LombScargle
        staerke = LombScargle(tb.t.values, tb.f.values).power(frequenzen)
        p = 1 / frequenzen[np.argmax(staerke)]
        umlauf = np.floor((tb.t - tb.t.min()) / p).astype(int)
        hub = [100 * (x.f.max() - x.f.min()) for _, x in tb.groupby(umlauf) if x.t.max() - x.t.min() > 0.8 * p]
        # glatte Welle abziehen (gleitender Median ueber 0,35 Tage), dann mit der VSX-Periode falten
        glatt = np.array([np.median(tb.f.values[np.abs(tb.t.values - z) <= 0.175]) for z in tb.t.values])
        rest = 100 * (tb.f.values - glatt)
        tiefste = {}
        for per in (3.6655, p):
            phase = ((tb.t.values % per) / per * per * 24).astype(int)      # Stundenfaecher
            g = pd.DataFrame({"ph": phase, "r": rest}).groupby("ph").r.agg(["mean", "std", "size"])
            g = g[g["size"] >= 4]
            i = g["mean"].idxmin()
            tiefste[per] = (float(g["mean"][i]), float(g["std"][i] / np.sqrt(g["size"][i])))
        sag(f"   Sektor {sektor}: {len(tb)} Halbstundenmittel ueber {tb.t.max() - tb.t.min():.1f} Tage, CROWDSAP {crowd}; Periode {p:.3f} d; "
            f"Hub je Umlauf {min(hub):.1f} bis {max(hub):.1f} % ({len(hub)} Umlaeufe)")
        sag(f"      nach Abzug der Welle: Streuung der Halbstundenmittel {np.std(rest):.2f} %, tiefstes Stundenmittel gefaltet mit 3,6655 d: "
            f"{tiefste[3.6655][0]:+.2f} +- {tiefste[3.6655][1]:.2f} %, mit {p:.3f} d: {tiefste[p][0]:+.2f} +- {tiefste[p][1]:.2f} %; tiefster einzelner Wert {rest.min():+.1f} %")
        aus[sektor] = (p, min(hub), max(hub), tiefste[3.6655][0], tiefste[3.6655][1])
        ZAHLEN.update({f"n4_s{sektor}_periode": float(p), f"n4_s{sektor}_hub_min": float(min(hub)), f"n4_s{sektor}_hub_max": float(max(hub)),
                       f"n4_s{sektor}_tiefstes_stundenmittel": tiefste[3.6655][0], f"n4_s{sektor}_tiefstes_fehler": tiefste[3.6655][1],
                       f"n4_s{sektor}_fremdlicht_prozent": 100 * (1 - float(crowd))})
    return aus


def main():
    un = pd.read_csv(f"{UN}/pruefung.csv")
    a = pd.read_pickle(tq.SPEICHER)
    sag("NACHTRAEGLICH (post hoc), 22.12.2026: Einordnung der tiefen Besuche der elf ausgeschlossenen Sterne")
    sag(f"Festlegungen: tief = mehr als {abs(TIEF):.0f} % unter dem Normalwert in G; Nachbarbesuche +-{FENSTER:.0f} Tage; ASAS-SN-Saisons durch Luecken ueber "
        f"{LUECKE:.0f} Tage getrennt, mindestens {MIN_SAISON} Messungen; Periodensuche +-{100 * SUCHE:.0f} %; {N_PERM} Vertauschungen; "
        f"Pruefgroesse: erklaerter Anteil der Streuung (bis zur dritten Nachpruefung: groesster Hub)")
    if "--abruf" in sys.argv:
        hole_begleiter()
    t = teil1(a, un)
    n2 = teil2(a, un)
    lo, hi = teil3(un)
    ordner = sys.argv[sys.argv.index("--tess") + 1] if "--tess" in sys.argv else TESS_ORDNER
    if all(os.path.exists(f"{ordner}/{name}") for name in TESS_HIP.values()):
        teil4(ordner)
    else:
        sag(f"\n\nTEIL 4 entfaellt: die TESS-Lichtkurven von HIP 68549 fehlen in {ordner} (unruhige_abruf.py tess holt sie).")
    sag("\n\nZUSAMMENFASSUNG TEIL 1")
    for q in t.sort_values("nachbarn_median_prozent").itertuples():
        w = "keine ASAS-SN-Saison" if not np.isfinite(getattr(q, "asassn_welle_prozent", np.nan)) else \
            f"ASAS-SN Welle {q.asassn_welle_prozent:.1f} % ({q.asassn_vertauschungen} von {N_PERM}), Mittel {q.asassn_mittel_prozent:+.1f} %, Abstand {q.asassn_abstand_tage:.0f} d"
        sag(f"   {q.source_id}: Nachbarn {q.nachbarn_median_prozent:+5.1f} %, Spanne im Besuch {q.spanne_im_besuch_prozent:4.1f} %, TESS {q.tess_hub_min:.0f} bis {q.tess_hub_max:.0f} %; {w}")
    if any(k.startswith("n4_") for k in ZAHLEN):
        pd.Series(ZAHLEN, name="wert").rename_axis("groesse").to_csv(f"{UN}/einordnung_zahlen.csv")
    else:
        sag("Ohne Teil 4 bleibt einordnung_zahlen.csv unveraendert.")
    with open(f"{UN}/einordnung.log", "w") as f:
        f.write("\n".join(LOG) + "\n")


if __name__ == "__main__":
    main()
