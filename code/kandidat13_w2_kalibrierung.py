"""Kandidat 13 (HD 78964) in NEOWISE: Nullpunkt, gleiche Aufnahmen, Hebelwirkung.

NACHTRAEGLICH (post hoc), 22. Dezember 2026. Nicht Teil der festgeschriebenen
Plaene. Anlass: das Gutachten eines fremden Sprachmodells, das Chris am
22.12.2026 eingeholt hat (dort die Punkte R08 und R09).

Drei Fragen:

 1. Die Dokumentation von NEOWISE (Explanatory Supplement, Abschnitt
    IV.2.d.ii) nennt fuer 57000 < MJD < 57071 einen falsch gesetzten Nullpunkt
    im Kanal W2 und dazu jahreszeitliche Schwankungen der Empfindlichkeit. Der
    NEOWISE-Besuch vom Januar 2015 (Tag 1832, MJD 57029) liegt in diesem
    Abschnitt. Tabelle 2 der Dokumentation gibt je Umlauf ("scan") die
    mittlere Abweichung heller Sterne von AllWISE. Wie gross ist sie an den
    Besuchen von Kandidat 13, und aendert sie das Ergebnis?
 2. Kandidat und Begleiter stehen 10,6 Bogensekunden auseinander, also auf
    denselben Aufnahmen. Bisher wurden die Mittel je Besuch verglichen
    (neowise_begleiter13.py). Hier: Aufnahme fuer Aufnahme (gleicher Umlauf,
    gleiches Bild). Ein Fehler des Nullpunkts faellt dabei heraus.
 3. Wie stark haengen die Senkung der ersten drei Besuche und das Verhaeltnis
    W2/G an einzelnen Besuchen und am Bezugszeitraum?

Rechenweg wie in kandidat13_farben.py: Bezugswert = Median der Besuche im
Bezugszeitraum, Fehler eines Besuchs = deren Streuung (1,4826 x mittlere
absolute Abweichung), Senkung = Bezugswert minus Besuch in Prozent des Lichts,
Verhaeltnis W2/G = Gerade durch den Ursprung. Zwei Bezugszeitraeume: Tag 2100
bis 5200 (wie bisher; der Besuch von Tag 2197 gehoert dann zugleich zur
Geraden) und Tag 2200 bis 5200 (getrennt davon).

Die Abweichungen der Tabelle 2 gelten fuer Sterne mit W2 = 8 bis 10; Kandidat
(7,8) und Begleiter (7,6) sind heller. Die berichtigten Werte sind deshalb
eine Gegenprobe, kein besseres Messergebnis.

Aufruf im Ordner code:  python kandidat13_w2_kalibrierung.py [--abruf]
Eingabe: ../ergebnisse/begleiter_kandidat13.csv, ../ergebnisse/neowise/besuche_*.csv,
         ../daten/neowise13/ (Einzelaufnahmen und Auszug aus Tabelle 2; mit
         --abruf neu von IRSA geholt, die Sternorte dann vom Gaia-Archiv)
Ausgabe: ../ergebnisse/kandidat13_w2_kalibrierung.log, ..._zahlen.csv, ..._besuche.csv
"""
import io
import os
import sys

import numpy as np
import pandas as pd
import requests

import pruefpaket as pp
from kandidat13_farben import ERHOLT, NEO_BEZUG, gerade, prozent, streu

ERG = "../ergebnisse"
DAT = "../daten/neowise13"
KANDIDAT = 5296896240321814144
BEGLEITER = 5296896205962076416
TABELLE2 = "https://irsa.ipac.caltech.edu/data/WISE/docs/release/NEOWISE/expsup/data/sec4_2d.table2.tbl"
BEZUG_GETRENNT = (2200.0, 5200.0)
FEHLER_VON, FEHLER_BIS = 57000.0, 57071.0      # MJD, laut Dokumentation falscher W2-Nullpunkt
ZAHLEN = {}
AUS = []


def sag(text=""):
    print(text, flush=True)
    AUS.append(text)


def aufnahmen(sid, abruf):
    """Einzelaufnahmen wie pruefpaket.neowise (gleiche Auswahl), aber mit Umlauf und Bildnummer."""
    ziel = f"{DAT}/aufnahmen_{sid}.csv"
    if abruf or not os.path.exists(ziel):
        s = pp.stern(sid)
        pm = float(np.hypot(s.pmra, s.pmdec)) / 1000.0
        radius = (3.0 + 4.0 * pm) / 3600.0
        dt0 = 2019.0 - s.ref_epoch
        ra0 = s.ra + dt0 * s.pmra / 3.6e6 / np.cos(np.radians(s.dec))
        de0 = s.dec + dt0 * s.pmdec / 3.6e6
        t = pp._tap(pp.IRSA_TAP, f"""SELECT ra, dec, mjd, w1mpro, w1sigmpro, w2mpro, w2sigmpro, w1rchi2, w2rchi2,
            qual_frame, qi_fact, saa_sep, moon_masked, cc_flags, scan_id, frame_num, nb, na, w1sat, w2sat
            FROM neowiser_p1bs_psd
            WHERE CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra0}, {de0}, {radius})) = 1""")
        jahr = 2000.0 + (t.mjd - 51544.5) / 365.25
        ra_soll = s.ra + (jahr - s.ref_epoch) * s.pmra / 3.6e6 / np.cos(np.radians(s.dec))
        de_soll = s.dec + (jahr - s.ref_epoch) * s.pmdec / 3.6e6
        ab = 3600 * np.hypot((t.ra - ra_soll) * np.cos(np.radians(s.dec)), t.dec - de_soll)
        gut = (ab < 3.0) & (t.qual_frame > 0) & (t.qi_fact > 0) & (t.saa_sep > 5) & (t.moon_masked.astype(str).str.zfill(2).str[:2] == "00")
        t = t.assign(zeit=t.mjd - pp.MJD_2010, abstand=ab)[gut].sort_values("zeit")
        t["besuch"] = np.concatenate([[0], np.cumsum(np.diff(t.zeit.values) > 30)])
        os.makedirs(DAT, exist_ok=True)
        t[["zeit", "mjd", "besuch", "scan_id", "frame_num", "w1mpro", "w1sigmpro", "w2mpro", "w2sigmpro", "w1rchi2", "w2rchi2",
           "nb", "na", "w1sat", "w2sat", "cc_flags", "abstand"]].to_csv(ziel, index=False)
    return pd.read_csv(ziel, dtype={"scan_id": str, "cc_flags": str})


def tabelle2(umlaeufe, abruf):
    """Abweichung je Umlauf aus Tabelle 2 der Dokumentation, nur fuer die benutzten Umlaeufe gespeichert."""
    ziel = f"{DAT}/nullpunkt_umlaeufe.csv"
    if abruf or not os.path.exists(ziel):
        r = requests.get(TABELLE2, timeout=600)
        r.raise_for_status()
        zeilen = []
        for z in r.text.splitlines():
            if z.startswith("\\") or z.startswith("|") or not z.strip():
                continue
            p = z.split()
            if len(p) == 7:
                zeilen.append(p)
        t = pd.DataFrame(zeilen, columns=["scan_id", "mjd", "temperatur", "w1dmag", "w1dmagerr", "w2dmag", "w2dmagerr"])
        for c in t.columns[1:]:
            t[c] = pd.to_numeric(t[c], errors="coerce")
        kopf = f"Tabelle 2 hat {len(t)} Umlaeufe von MJD {t.mjd.min():.1f} bis {t.mjd.max():.1f}"
        im = t[(t.mjd > FEHLER_VON) & (t.mjd < FEHLER_BIS)]
        davor = t[(t.mjd > FEHLER_VON - 71) & (t.mjd <= FEHLER_VON)]
        danach = t[(t.mjd >= FEHLER_BIS) & (t.mjd < FEHLER_BIS + 71)]
        kopf += (f"; W2 im Abschnitt {FEHLER_VON:.0f} bis {FEHLER_BIS:.0f}: Median {1000 * im.w2dmag.median():+.1f}, "
                 f"71 Tage davor {1000 * davor.w2dmag.median():+.1f}, 71 Tage danach {1000 * danach.w2dmag.median():+.1f} Tausendstel")
        jahr = 2000.0 + (t.mjd - 51544.5) / 365.25
        for a, b in ((2014.3, 2016.0), (2016.0, 2020.0), (2020.0, 2024.7)):
            m = (jahr >= a) & (jahr < b)
            lo, hi = np.percentile(1000 * t.w2dmag[m].dropna(), [5, 95])
            kopf += f"; W2 {a:.1f} bis {b:.1f}: 5. bis 95. Hundertstel {lo:+.1f} bis {hi:+.1f}"
        t = t[t.scan_id.isin(set(umlaeufe))]
        os.makedirs(DAT, exist_ok=True)
        with open(ziel, "w", encoding="utf-8") as f:
            f.write("# " + kopf + "\n")
            t.to_csv(f, index=False)
    kopf = open(ziel, encoding="utf-8").readline().lstrip("# ").strip()
    return pd.read_csv(ziel, comment="#", dtype={"scan_id": str}), kopf


def je_besuch(t, spalte):
    """Median und Fehler je Besuch wie in pruefpaket.neowise (mindestens 3 Aufnahmen)."""
    zeilen = []
    for nr, b in t.groupby("besuch"):
        m = b[spalte].dropna()
        ok = len(m) >= 3
        zeilen.append({"besuch": nr, "wert": m.median() if ok else np.nan,
                       "fehler": 1.2533 * 1.4826 * (m - m.median()).abs().median() / np.sqrt(len(m)) if ok else np.nan, "n": len(m)})
    return pd.DataFrame(zeilen).set_index("besuch")


def auswertung(v, reihe, name, bezug, senk_g, kennung):
    """Senkung der ersten drei Besuche und Verhaeltnis zu G fuer eine Reihe (Tausendstel Groessenklassen, positiv = dunkler)."""
    x = v[reihe]
    ref = (v.zeit >= bezug[0]) & (v.zeit < bezug[1]) & np.isfinite(x)
    rausch = prozent(streu(x[ref]))
    s = pd.Series(prozent(x - np.median(x[ref])), index=v.index)
    drei = (v.zeit < 1900) & np.isfinite(x)
    n3, nref = int(drei.sum()), int(ref.sum())
    mittel = s[drei].mean()
    f = rausch * np.sqrt(1 / n3 + 1.57 / nref)
    # Gegenprobe ohne Annahme ueber die Verteilung: je n3 aufeinanderfolgende Besuche des Bezugszeitraums
    werte = s[ref].values
    folgen = np.array([werte[i:i + n3].mean() for i in range(len(werte) - n3 + 1)])
    groesser = int((folgen >= mittel).sum())
    sag(f"  {name}: Streuung eines Besuchs {rausch:.2f} % ({nref} Besuche); die ersten {n3}: "
        + ", ".join(f"{a:+.2f}" for a in s[drei]) + f" %; Mittel {mittel:+.2f} +- {f:.2f} % ({mittel / f:.1f}-facher Fehler); "
        f"{groesser} von {len(folgen)} Folgen aus {n3} aufeinanderfolgenden Bezugsbesuchen erreichen das Mittel "
        f"(groesste {folgen.max():+.2f} %)")
    ZAHLEN.update({f"{kennung}_rausch": rausch, f"{kennung}_n3": n3, f"{kennung}_nref": nref, f"{kennung}_mittel": mittel,
                   f"{kennung}_fehler": f, f"{kennung}_sigma": mittel / f, f"{kennung}_folgen": len(folgen),
                   f"{kennung}_folgen_groesser": groesser, f"{kennung}_folgen_max": float(folgen.max())})
    for i, a in zip(v.index[drei], s[drei]):
        ZAHLEN[f"{kennung}_besuch{i}"] = float(a)
    # ohne je einen der fruehen Besuche
    for i in v.index[drei]:
        m = drei & (v.index != i)
        fm = rausch * np.sqrt(1 / m.sum() + 1.57 / nref)
        ZAHLEN[f"{kennung}_ohne{i}_mittel"], ZAHLEN[f"{kennung}_ohne{i}_fehler"] = float(s[m].mean()), float(fm)
    sag("      ohne je einen der fruehen Besuche: " + "; ".join(
        f"ohne Tag {v.zeit[i]:.0f}: {ZAHLEN[f'{kennung}_ohne{i}_mittel']:+.2f} +- {ZAHLEN[f'{kennung}_ohne{i}_fehler']:.2f}" for i in v.index[drei]))
    # Verhaeltnis zur Senkung in G
    innen = (v.zeit < ERHOLT) & np.isfinite(senk_g) & np.isfinite(x)
    xs, ys = senk_g[innen].values, s[innen].values
    k, e, n = gerade(ys, xs, rausch)
    hebel = xs ** 2 / (xs ** 2).sum()
    sag(f"      W/G aus {n} Besuchen (Tage " + ", ".join(f"{t:.0f}" for t in v.zeit[innen]) + f"): {k:.3f} +- {e:.3f}, "
        f"Abstand zu 1: {(1 - k) / e:.1f}-facher Fehler; Gewicht der Besuche " + ", ".join(f"{100 * h:.1f} %" for h in hebel))
    ZAHLEN.update({f"{kennung}_wg": k, f"{kennung}_wg_fehler": e, f"{kennung}_wg_n": n, f"{kennung}_wg_abstand": (1 - k) / e,
                   f"{kennung}_wg_hebel_max": float(hebel.max())})
    teile = []
    for i in v.index[innen]:
        m = innen & (v.index != i)
        k1, e1, n1 = gerade(s[m].values, senk_g[m].values, rausch)
        ZAHLEN.update({f"{kennung}_wg_ohne{i}": k1, f"{kennung}_wg_ohne{i}_fehler": e1, f"{kennung}_wg_ohne{i}_abstand": (1 - k1) / e1})
        teile.append(f"ohne Tag {v.zeit[i]:.0f}: {k1:.3f} +- {e1:.3f} ({(1 - k1) / e1:.1f})")
    sag("      " + "; ".join(teile))
    return s


if __name__ == "__main__":
    abruf = "--abruf" in sys.argv
    sag("Nachtraegliche Pruefung (post hoc), nicht Teil der festgeschriebenen Plaene.")
    sag("Kandidat 13 (HD 78964) in NEOWISE: Nullpunkt, gleiche Aufnahmen, Hebelwirkung einzelner Besuche")
    k, b = aufnahmen(KANDIDAT, abruf), aufnahmen(BEGLEITER, abruf)
    sag(f"\nEinzelaufnahmen: Kandidat {len(k)} in {k.besuch.nunique()} Besuchen, Begleiter {len(b)} in {b.besuch.nunique()} Besuchen")

    # Gegenprobe: dieselben Besuchswerte wie die gespeicherten des festgeschriebenen Pruefpakets
    for sid, t in ((KANDIDAT, k), (BEGLEITER, b)):
        alt = pd.read_csv(f"{ERG}/neowise/besuche_{sid}.csv")
        neu = je_besuch(t, "w2mpro")
        assert len(alt) == len(neu) and (alt.aufnahmen.values == t.groupby("besuch").size().values).all(), sid
        assert np.allclose(alt.w2.values, neu.wert.values, atol=1e-9, equal_nan=True), sid
        assert np.allclose(alt.w1.values, je_besuch(t, "w1mpro").wert.values, atol=1e-9, equal_nan=True), sid
    sag("Die Mittel je Besuch stimmen mit den gespeicherten des Pruefpakets ueberein (beide Sterne, W1 und W2).")

    # ------------------------------------------------- 1. Tabelle 2: Abweichung je Umlauf
    tab, kopf = tabelle2(set(k.scan_id) | set(b.scan_id), abruf)
    sag(f"\nTEIL 1: Abweichungen des Nullpunkts laut Dokumentation (Tabelle 2)\n  {kopf}")
    for t in (k, b):
        j = tab.set_index("scan_id").reindex(t.scan_id.values)
        t["rest_w1"], t["rest_w2"] = j.w1dmag.values, j.w2dmag.values
        t["w1_korr"], t["w2_korr"] = t.w1mpro - t.rest_w1, t.w2mpro - t.rest_w2
    sag(f"  Aufnahmen ohne Eintrag in Tabelle 2: Kandidat {int(k.rest_w2.isna().sum())}, Begleiter {int(b.rest_w2.isna().sum())} "
        f"(die Tabelle beginnt bei MJD 56784, der erste Besuch liegt davor)")

    # ------------------------------------------------- 2. gleiche Aufnahmen
    paar = k.merge(b, on=["scan_id", "frame_num"], suffixes=("_k", "_b"))
    paar["besuch"] = paar.besuch_k
    paar["d_w1"], paar["d_w2"] = paar.w1mpro_k - paar.w1mpro_b, paar.w2mpro_k - paar.w2mpro_b
    sag(f"\nTEIL 2: gleiche Aufnahmen\n  Aufnahmen mit beiden Sternen (gleicher Umlauf, gleiches Bild): {len(paar)} "
        f"von {len(k)} des Kandidaten und {len(b)} des Begleiters")
    ZAHLEN.update(aufnahmen_k=len(k), aufnahmen_b=len(b), aufnahmen_paar=len(paar), besuche=int(k.besuch.nunique()))

    v = pd.DataFrame({"zeit": k.groupby("besuch").zeit.mean(), "aufnahmen_k": k.groupby("besuch").size(),
                      "aufnahmen_b": b.groupby("besuch").size(), "aufnahmen_paar": paar.groupby("besuch").size()})
    v["mjd"] = v.zeit + pp.MJD_2010
    v["jahr"] = 2015.0 + (v.zeit - 1826.25) / 365.25
    for kanal in ("w1", "w2"):
        v[f"rest_{kanal}"] = 1000 * k.groupby("besuch")[f"rest_{kanal}"].mean()
        v[f"rest_{kanal}_spanne"] = 1000 * (k.groupby("besuch")[f"rest_{kanal}"].max() - k.groupby("besuch")[f"rest_{kanal}"].min())
        v[f"k_{kanal}"] = 1000 * je_besuch(k, f"{kanal}mpro").wert
        v[f"b_{kanal}"] = 1000 * je_besuch(b, f"{kanal}mpro").wert
        v[f"kk_{kanal}"] = 1000 * je_besuch(k, f"{kanal}_korr").wert
        v[f"bk_{kanal}"] = 1000 * je_besuch(b, f"{kanal}_korr").wert
        v[f"d_{kanal}"] = v[f"k_{kanal}"] - v[f"b_{kanal}"]
        jp = je_besuch(paar, f"d_{kanal}")
        v[f"dp_{kanal}"], v[f"dp_{kanal}_fehler"] = 1000 * jp.wert, 1000 * jp.fehler
    v = v.reset_index(drop=True)
    assert (v.aufnahmen_paar >= 3).all()

    g = pd.read_csv(f"{ERG}/begleiter_kandidat13.csv")
    bezug_g = float(np.nanmedian(g[g.zeit >= ERHOLT].g))
    v["s_g"] = np.where((v.zeit >= g.zeit.min()) & (v.zeit <= g.zeit.max()), np.interp(v.zeit, g.zeit.values, bezug_g - g.g.values), np.nan)

    sag("  Besuch  Tag    MJD      Jahr   Aufn. K/B/beide   Abweichung W1  W2 (Spanne)   K W2 roh  K W2 berichtigt  B W2 roh  K-B Mittel  K-B gleiche Aufn.")
    med = {c: np.nanmedian(v[c]) for c in ("k_w2", "kk_w2", "b_w2", "d_w2", "dp_w2")}
    for i, r in v.iterrows():
        im = "*" if FEHLER_VON < r.mjd < FEHLER_BIS else " "
        sag(f"  {i:4d}  {r.zeit:6.0f} {r.mjd:8.1f}{im} {r.jahr:7.2f}   {int(r.aufnahmen_k):3d}/{int(r.aufnahmen_b):3d}/{int(r.aufnahmen_paar):3d}        "
            f"{r.rest_w1:+5.1f} {r.rest_w2:+5.1f} ({r.rest_w2_spanne:4.1f})    {r.k_w2 - med['k_w2']:+6.1f}    {r.kk_w2 - med['kk_w2']:+6.1f}        "
            f"{r.b_w2 - med['b_w2']:+6.1f}   {r.d_w2 - med['d_w2']:+6.1f}     {r.dp_w2 - med['dp_w2']:+6.1f} +- {r.dp_w2_fehler:.1f}")
    sag("  (Tausendstel Groessenklassen gegen den Median aller Besuche, positiv = dunkler; * = im Abschnitt mit falschem W2-Nullpunkt)")
    im = (v.mjd > FEHLER_VON) & (v.mjd < FEHLER_BIS)
    assert im.sum() == 1 and abs(v.zeit[im].iloc[0] - 1832.35) < 0.5
    ref = (v.zeit >= NEO_BEZUG[0]) & (v.zeit < NEO_BEZUG[1])
    sag(f"  Abweichung W2 am Besuch im fehlerhaften Abschnitt (Tag {v.zeit[im].iloc[0]:.0f}): {v.rest_w2[im].iloc[0]:+.1f} Tausendstel "
        f"= {prozent(v.rest_w2[im].iloc[0]):.2f} %; an den uebrigen Besuchen bis Tag 2200: "
        + ", ".join(f"{a:+.1f}" for a in v.rest_w2[(v.zeit < ERHOLT) & ~im]) + f"; im Bezugszeitraum Median {np.nanmedian(v.rest_w2[ref]):+.1f}, "
        f"Spanne {v.rest_w2[ref].min():+.1f} bis {v.rest_w2[ref].max():+.1f}")
    ZAHLEN.update(rest_w2_fehlerabschnitt=float(v.rest_w2[im].iloc[0]), rest_w2_fehlerabschnitt_prozent=float(prozent(v.rest_w2[im].iloc[0])),
                  rest_w2_bezug_median=float(np.nanmedian(v.rest_w2[ref])), rest_w2_bezug_min=float(v.rest_w2[ref].min()),
                  rest_w2_bezug_max=float(v.rest_w2[ref].max()), rest_w1_fehlerabschnitt=float(v.rest_w1[im].iloc[0]),
                  rest_w2_juli2014=float(v.rest_w2[1]), rest_w2_juni2015=float(v.rest_w2[3]), rest_w2_januar2016=float(v.rest_w2[4]),
                  tag_fehlerabschnitt=float(v.zeit[im].iloc[0]), mjd_fehlerabschnitt=float(v.mjd[im].iloc[0]))
    # folgt der Stern den dokumentierten Abweichungen? Steigung der rohen Besuchswerte gegen die Abweichung im Bezugszeitraum
    for reihe, name in (("k_w2", "Kandidat"), ("b_w2", "Begleiter"), ("dp_w2", "Kandidat minus Begleiter (gleiche Aufnahmen)")):
        x, y = v.rest_w2[ref].values, v[reihe][ref].values
        st = np.polyfit(x, y, 1)[0]
        r_ = np.corrcoef(x, y)[0, 1]
        sag(f"  {name}: Steigung der Besuchswerte gegen die dokumentierte Abweichung im Bezugszeitraum {st:+.2f} (Gleichlauf {r_:+.2f}; 1 = folgt ihr ganz)")
        ZAHLEN[f"folgt_{reihe}"], ZAHLEN[f"folgt_{reihe}_r"] = float(st), float(r_)

    # ------------------------------------------------- 3. Senkung und Verhaeltnis, Hebelwirkung
    sag("\nTEIL 3: Senkung der ersten Besuche und Verhaeltnis W2/G (Prozent des Lichts, positiv = dunkler)")
    for bezug, bname, bk in ((NEO_BEZUG, "wie bisher", "a"), (BEZUG_GETRENNT, "getrennt von der Geraden", "b")):
        sag(f" Bezugszeitraum Tag {bezug[0]:.0f} bis {bezug[1]:.0f} ({bname}):")
        for reihe, name in (("k_w2", "Kandidat allein, roh"), ("kk_w2", "Kandidat allein, um Tabelle 2 berichtigt"),
                            ("b_w2", "Begleiter allein, roh"), ("d_w2", "Kandidat minus Begleiter, Mittel je Besuch"),
                            ("dp_w2", "Kandidat minus Begleiter, gleiche Aufnahmen"),
                            ("k_w1", "W1: Kandidat allein, roh"), ("kk_w1", "W1: Kandidat allein, berichtigt")):
            v[f"s_{reihe}_{bk}"] = auswertung(v, reihe, name, bezug, v.s_g, f"{reihe}_{bk}")
    # die bisherigen Zahlen des Papers muessen herauskommen
    alt = pd.read_csv(f"{ERG}/kandidat13_farben.csv").set_index("groesse")
    assert abs(ZAHLEN["k_w2_a_mittel"] - alt.wert["senkung_erste_drei_k_w2"]) < 0.02 and abs(ZAHLEN["k_w2_a_wg"] - alt.wert["verhaeltnis_k_w2_ohne_juli"]) < 0.005
    assert abs(ZAHLEN["d_w2_a_mittel"] - alt.wert["senkung_erste_drei_d_w2"]) < 0.02 and abs(ZAHLEN["d_w2_a_wg"] - alt.wert["verhaeltnis_d_w2_ohne_juli"]) < 0.005
    sag("\nDie bisherigen Zahlen des Papers (kandidat13_farben.py) kommen mit dem Bezugszeitraum 2100 bis 5200 wieder heraus.")

    # ------------------------------------------------- 4. Jahreszeit (Abtastrichtung)
    sag("\nTEIL 4: Jahreszeit. NEOWISE besucht den Stern im Januar und im Juli aus entgegengesetzter Richtung; die dokumentierte "
        "Abweichung des Nullpunkts und der Unterschied Kandidat minus Begleiter wechseln beide mit der Jahreszeit.")
    v["januar"] = ((v.jahr % 1) < 0.25) | ((v.jahr % 1) > 0.75)
    ref = (v.zeit >= NEO_BEZUG[0]) & (v.zeit < NEO_BEZUG[1])
    drei = v.zeit < 1900
    assert v.januar[drei].tolist() == [True, False, True] and drei.sum() == 3
    for jz, jname in ((True, "Januar"), (False, "Juli")):
        r = ref & (v.januar == jz)
        sag(f"  Bezugsbesuche im {jname} ({int(r.sum())}): dokumentierte Abweichung W2 Median {np.nanmedian(v.rest_w2[r]):+.1f}; "
            f"Kandidat minus Begleiter (gleiche Aufnahmen) Median {np.median(v.dp_w2[r]):.1f}, Streuung {streu(v.dp_w2[r]):.1f} Tausendstel")
        ZAHLEN[f"jz_rest_w2_{jname.lower()}"] = float(np.nanmedian(v.rest_w2[r]))
        ZAHLEN[f"jz_dp_w2_median_{jname.lower()}"] = float(np.median(v.dp_w2[r]))
        ZAHLEN[f"jz_n_{jname.lower()}"] = int(r.sum())
    ZAHLEN["jz_dp_w2_unterschied"] = float(prozent(ZAHLEN["jz_dp_w2_median_januar"] - ZAHLEN["jz_dp_w2_median_juli"]))
    for reihe, name in (("dp_w2", "Kandidat minus Begleiter, gleiche Aufnahmen"), ("d_w2", "Kandidat minus Begleiter, Mittel je Besuch"),
                        ("k_w2", "Kandidat allein, roh")):
        senk, var = [], 0.0
        for jz in (True, False):
            r, f_ = ref & (v.januar == jz), drei & (v.januar == jz)
            rausch = float(prozent(streu(v[reihe][r])))
            senk += [float(a) for a in prozent(v[reihe][f_] - np.median(v[reihe][r]))]
            # jeder fruehe Besuch mit der Streuung seiner Jahreszeit; der Median der Bezugsbesuche ist den fruehen Besuchen einer Jahreszeit gemeinsam
            var += f_.sum() * rausch ** 2 + f_.sum() ** 2 * 1.57 * rausch ** 2 / r.sum()
        mittel, fehler = float(np.mean(senk)), float(np.sqrt(var) / len(senk))
        sag(f"  {name}: jeder fruehe Besuch gegen den Median der Bezugsbesuche derselben Jahreszeit: "
            + ", ".join(f"{a:+.2f}" for a in senk) + f" % (Januar 2014, Januar 2015, Juli 2014); Mittel {mittel:+.2f} +- {fehler:.2f} % "
            f"({mittel / fehler:.1f}-facher Fehler)")
        ZAHLEN.update({f"jz_{reihe}_mittel": mittel, f"jz_{reihe}_fehler": fehler, f"jz_{reihe}_sigma": mittel / fehler,
                       f"jz_{reihe}_min": float(min(senk)), f"jz_{reihe}_max": float(max(senk))})
    # zweite Sicht: wie viel der Senkung erklaert die Abhaengigkeit des Unterschieds von der dokumentierten Abweichung, wenn sie echt ist?
    x, y = v.rest_w2[ref].values, v.dp_w2[ref].values
    st, ab = np.polyfit(x, y, 1)
    rest = y - (st * x + ab)
    st_f = float(np.sqrt(rest.var(ddof=2) / ((x - x.mean()) ** 2).sum()))
    fr = drei & np.isfinite(v.rest_w2)
    beitrag = float(prozent(st * (v.rest_w2[fr].mean() - x.mean())))
    sag(f"  Steigung des Unterschieds gegen die dokumentierte Abweichung {st:+.2f} +- {st_f:.2f}; auf die {int(fr.sum())} gedeckten fruehen Besuche "
        f"angewandt, erklaert sie {beitrag:+.2f} % der Senkung von {ZAHLEN['dp_w2_a_mittel']:.2f} %")
    ZAHLEN.update(folgt_dp_w2_fehler=st_f, folgt_dp_w2_beitrag=beitrag)

    v.round(3).to_csv(f"{ERG}/kandidat13_w2_kalibrierung_besuche.csv", index=False)
    pd.DataFrame({"groesse": list(ZAHLEN.keys()), "wert": [float(x) for x in ZAHLEN.values()]}).to_csv(
        f"{ERG}/kandidat13_w2_kalibrierung_zahlen.csv", index=False)
    open(f"{ERG}/kandidat13_w2_kalibrierung.log", "w", encoding="utf-8").write("\n".join(AUS) + "\n")
