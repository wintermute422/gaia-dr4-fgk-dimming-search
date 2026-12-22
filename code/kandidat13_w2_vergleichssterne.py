"""Nachtraegliche Pruefung (post hoc), nicht Teil der festgeschriebenen Plaene.

Kandidat 13 (HD 78964, Gaia DR4 5296896240321814144) in NEOWISE W2: die Senkung
der ersten drei Besuche gegen Vergleichssterne der Umgebung statt gegen den
Begleiter HD 78977. Anlass: Das fremde Gutachten (Punkt R08) verlangte
Vergleichssterne ausser dem Begleiter; der Gutachter des Projekts hat sie in
seiner fuenften Nachpruefung gerechnet (Punkt V-6) und um eine Bestaetigung
mit einem Programm des Projekts gebeten. Der Begleiter ist kein idealer
Vergleichsstern: Sein Sternbild ueberlappt mit dem des Kandidaten, und er ist
selbst veraenderlich.

Vorgehen:
 1. Vergleichssterne: alle Quellen des AllWISE-Katalogs im Umkreis von 0,25
    Grad um den Kandidaten mit W2 zwischen 7 und 9, ohne Bildfehler
    (cc_flags 0000), nicht ausgedehnt (ext_flg 0), einzeln angepasst (nb 1,
    na 0), ohne Kandidat und Begleiter. Auswahl und Schwellen folgen dem
    Gutachter; sie sind gewaehlt worden, als die Senkung bekannt war.
 2. Einzelaufnahmen jedes Vergleichssterns aus der NEOWISE-Datenbank (IRSA),
    gleiche Guete-Auswahl wie beim Kandidaten, Paarung ueber Umlauf und Bild.
 3. Ein Vergleichsstern entfaellt, wenn seine Besuchswerte im Bezugszeitraum
    um mehr als 2 % streuen. Die Regel sieht nur den Bezugszeitraum.
 4. Nullpunkt je Aufnahme: Mittel der Abweichungen der Vergleichssterne von
    ihrem eigenen Bezugswert (mindestens drei im Bild). Kandidat, Begleiter und
    die Summe beider gegen diesen Nullpunkt, Median je Besuch.
 5. Senkung der drei fruehen Besuche gegen die Bezugsbesuche, mit der robusten
    und der gewoehnlichen Streuung der Bezugsbesuche, gegen alle Dreiergruppen
    von Bezugsbesuchen, ohne je einen Vergleichsstern, ohne je einen fruehen
    Besuch, nur gegen Bezugsbesuche derselben Jahreszeit.
 6. Verhaeltnis W2/G mit dieser Reihe, mit und ohne den Besuch vom Januar 2015.
 7. Was die Berichtigung nach Tabelle 2 der Dokumentation an den
    Vergleichssternen selbst bewirkt.
 8. Guete der Profilanpassung, Saettigung und Entmischung in den Aufnahmen
    von Kandidat und Begleiter, fruehe Besuche gegen Bezugsbesuche.

Aufruf im Ordner code:  python kandidat13_w2_vergleichssterne.py [--abruf] [--nur-abruf]
Eingabe: ../daten/stichprobe_dr4.csv, ../ergebnisse/begleiter_kandidat13.csv,
         ../daten/neowise13/ (Einzelaufnahmen von Kandidat und Begleiter aus
         kandidat13_w2_kalibrierung.py; die der Vergleichssterne und der Auszug
         aus AllWISE werden mit --abruf neu von IRSA geholt)
Ausgabe: ../ergebnisse/kandidat13_w2_vergleichssterne.log, ..._zahlen.csv,
         ..._besuche.csv, ..._sterne.csv
"""
import itertools
import os
import sys
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd

import kandidat13_w2_kalibrierung as kal
import pruefpaket as pp
from kandidat13_farben import ERHOLT, NEO_BEZUG, gerade, prozent, streu

ERG = "../ergebnisse"
DAT = "../daten/neowise13"
RADIUS = 0.25                 # Grad
W2_VON, W2_BIS = 7.0, 9.0
STREU_MAX = 2.0               # Prozent, Streuung der Bezugsbesuche eines Vergleichssterns
MIN_STERNE = 3                # Vergleichssterne je Aufnahme
ZAHLEN = {}
AUS = []


def sag(text=""):
    print(text, flush=True)
    AUS.append(text)


def umgebung(abruf):
    """Saubere AllWISE-Quellen um den Kandidaten (Auszug gespeichert)."""
    ziel = f"{DAT}/umgebung_allwise.csv"
    if abruf or not os.path.exists(ziel):
        st = pd.read_csv("../daten/stichprobe_dr4.csv").set_index("source_id")
        ra, dec = float(st.ra[kal.KANDIDAT]), float(st.dec[kal.KANDIDAT])
        t = pp._tap(pp.IRSA_TAP, f"""SELECT designation, ra, dec, w1mpro, w2mpro, w2sigmpro, cc_flags, ext_flg, nb, na, ph_qual, var_flg, w2sat
            FROM allwise_p3as_psd
            WHERE CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra}, {dec}, {RADIUS})) = 1 AND w2mpro > 6.0 AND w2mpro < 10.0""")
        t["abstand_grad"] = np.hypot((t.ra - ra) * np.cos(np.radians(dec)), t.dec - dec)
        orte = {sid: (float(st.ra[sid]), float(st.dec[sid])) for sid in (kal.KANDIDAT, kal.BEGLEITER)}
        t["ist_ziel"] = False
        for sid, (r0, d0) in orte.items():
            t["ist_ziel"] |= 3600 * np.hypot((t.ra - r0) * np.cos(np.radians(d0)), t.dec - d0) < 10.0
        os.makedirs(DAT, exist_ok=True)
        t.sort_values("abstand_grad").to_csv(ziel, index=False)
    return pd.read_csv(ziel, dtype={"cc_flags": str, "ph_qual": str, "var_flg": str})


def aufnahmen_ort(name, ra, dec, abruf):
    """Einzelaufnahmen eines Vergleichssterns, gleiche Auswahl wie kal.aufnahmen, Ort aus AllWISE ohne Eigenbewegung."""
    ziel = f"{DAT}/vergleich_{name.replace(' ', '_')}.csv"
    if abruf or not os.path.exists(ziel):
        t = pp._tap(pp.IRSA_TAP, f"""SELECT ra, dec, mjd, w1mpro, w1sigmpro, w2mpro, w2sigmpro, w1rchi2, w2rchi2,
            qual_frame, qi_fact, saa_sep, moon_masked, cc_flags, scan_id, frame_num, nb, na, w1sat, w2sat
            FROM neowiser_p1bs_psd
            WHERE CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra}, {dec}, {5.0 / 3600.0})) = 1""", timeout=600)
        ab = 3600 * np.hypot((t.ra - ra) * np.cos(np.radians(dec)), t.dec - dec)
        gut = (ab < 3.0) & (t.qual_frame > 0) & (t.qi_fact > 0) & (t.saa_sep > 5) & (t.moon_masked.astype(str).str.zfill(2).str[:2] == "00")
        t = t.assign(zeit=t.mjd - pp.MJD_2010, abstand=ab)[gut].sort_values("zeit")
        t[["zeit", "mjd", "scan_id", "frame_num", "w1mpro", "w1sigmpro", "w2mpro", "w2sigmpro", "w2rchi2", "nb", "na", "w2sat",
           "cc_flags", "abstand"]].to_csv(ziel, index=False)
    return pd.read_csv(ziel, dtype={"scan_id": str, "cc_flags": str})


def je_besuch(werte, besuch):
    """Median je Besuch (mindestens 3 Aufnahmen), sonst NaN."""
    g = pd.DataFrame({"w": werte, "b": besuch}).dropna().groupby("b").w
    return g.median().where(g.size() >= 3)


def senkung(v, x, name, kennung, ausfuehrlich=True):
    """Senkung der drei fruehen Besuche fuer eine Reihe je Besuch (Tausendstel Groessenklassen, positiv = dunkler)."""
    x = pd.Series(np.asarray(x, dtype=float), index=v.index)
    ref = ((v.zeit >= NEO_BEZUG[0]) & (v.zeit < NEO_BEZUG[1]) & np.isfinite(x)).values
    drei = ((v.zeit < 1900) & np.isfinite(x)).values
    s = pd.Series(prozent(x - np.median(x[ref])), index=v.index)
    n3, nref = int(drei.sum()), int(ref.sum())
    rob, gew = float(prozent(streu(x[ref]))), float(s[ref].std())
    mittel = float(s[drei].mean())
    f_rob, f_gew = rob * np.sqrt(1 / n3 + 1.57 / nref), gew * np.sqrt(1 / n3 + 1.57 / nref)
    werte = s[ref].values
    gruppen = np.array([np.mean(c) for c in itertools.combinations(werte, n3)])
    ZAHLEN.update({f"{kennung}_mittel": mittel, f"{kennung}_fehler": f_rob, f"{kennung}_sigma": mittel / f_rob, f"{kennung}_fehler_gew": f_gew,
                   f"{kennung}_sigma_gew": mittel / f_gew, f"{kennung}_rausch": rob, f"{kennung}_rausch_gew": gew, f"{kennung}_n3": n3,
                   f"{kennung}_nref": nref, f"{kennung}_gruppen": len(gruppen), f"{kennung}_gruppen_groesser": int((gruppen >= mittel).sum()),
                   f"{kennung}_gruppen_max": float(gruppen.max()), f"{kennung}_bezug_max": float(werte.max()),
                   f"{kennung}_frueh_min": float(s[drei].min()), f"{kennung}_frueh_max": float(s[drei].max())})
    for i, a in enumerate(s[drei].values, start=1):
        ZAHLEN[f"{kennung}_besuch{i}"] = float(a)
    if ausfuehrlich:
        sag(f"  {name}: die ersten {n3}: " + ", ".join(f"{a:+.2f}" for a in s[drei]) + f" %; Mittel {mittel:+.2f} +- {f_rob:.2f} % "
            f"({mittel / f_rob:.1f}-facher Fehler; mit der gewoehnlichen Streuung +- {f_gew:.2f}, {mittel / f_gew:.1f}); Streuung eines "
            f"Bezugsbesuchs {rob:.2f} % robust, {gew:.2f} % gewoehnlich ({nref} Besuche); {int((gruppen >= mittel).sum())} von {len(gruppen)} "
            f"Dreiergruppen von Bezugsbesuchen erreichen das Mittel (groesste {gruppen.max():+.2f} %); groesster einzelner Bezugsbesuch "
            f"{werte.max():+.2f} %")
    return s, drei, ref


if __name__ == "__main__":
    abruf = "--abruf" in sys.argv or "--nur-abruf" in sys.argv
    sag("Nachtraegliche Pruefung (post hoc), nicht Teil der festgeschriebenen Plaene.")
    sag("Kandidat 13 (HD 78964) in NEOWISE W2 gegen Vergleichssterne der Umgebung")
    um = umgebung(abruf)
    sauber = um[(um.w2mpro >= W2_VON) & (um.w2mpro <= W2_BIS) & (um.cc_flags == "0000") & (um.ext_flg == 0) & (um.nb == 1) & (um.na == 0)
                & ~um.ist_ziel].reset_index(drop=True)
    sag(f"\nTEIL 1: AllWISE-Quellen in {RADIUS} Grad mit W2 von 6 bis 10: {len(um)}; davon W2 {W2_VON:.0f} bis {W2_BIS:.0f}: "
        f"{int(((um.w2mpro >= W2_VON) & (um.w2mpro <= W2_BIS)).sum())} (mit Kandidat und Begleiter); sauber und ohne die beiden: {len(sauber)}")
    with ThreadPoolExecutor(max_workers=3) as pool:
        reihen = list(pool.map(lambda r: aufnahmen_ort(r.designation, r.ra, r.dec, abruf), sauber.itertuples()))
    if "--nur-abruf" in sys.argv:
        for r, t in zip(sauber.itertuples(), reihen):
            print(r.designation, f"W2 {r.w2mpro:.2f}", len(t), "Aufnahmen")
        sys.exit(0)

    k, b = kal.aufnahmen(kal.KANDIDAT, False), kal.aufnahmen(kal.BEGLEITER, False)
    tab, _ = kal.tabelle2(set(k.scan_id) | set(b.scan_id), False)
    k = k.assign(rest_w2=tab.set_index("scan_id").reindex(k.scan_id.values).w2dmag.values)
    bild = k.set_index(["scan_id", "frame_num"])
    v = pd.DataFrame({"zeit": k.groupby("besuch").zeit.mean(), "aufnahmen_k": k.groupby("besuch").size()})
    v["jahr"] = 2015.0 + (v.zeit - 1826.25) / 365.25
    v["januar"] = ((v.jahr % 1) < 0.25) | ((v.jahr % 1) > 0.75)
    v["rest_w2"] = 1000 * k.groupby("besuch").rest_w2.mean()
    bezug_besuche = set(v.index[(v.zeit >= NEO_BEZUG[0]) & (v.zeit < NEO_BEZUG[1])])
    fruehe = list(v.index[v.zeit < 1900])
    assert len(bezug_besuche) == 17 and len(fruehe) == 3 and v.januar[fruehe].tolist() == [True, False, True]

    # ------------------------------------------------- 2. die Vergleichssterne: Paarung, Bezugswert, Streuung
    sag("\nTEIL 2: Vergleichssterne (W2 aus AllWISE; Streuung = gewoehnliche Streuung der Besuchswerte im Bezugszeitraum)")
    rest = {}                       # Abweichung je Aufnahme vom eigenen Bezugswert, Index (scan_id, frame_num)
    zeilen = []
    for r, t in zip(sauber.itertuples(), reihen):
        t = t.drop_duplicates(["scan_id", "frame_num"]).set_index(["scan_id", "frame_num"])
        gem = t.index.intersection(bild.index)
        m = t.w2mpro.reindex(gem)
        bes = bild.besuch.reindex(gem)
        im_bezug = bes.isin(bezug_besuche).values
        bezugswert = float(m[im_bezug].median())
        jb = je_besuch(1000 * (m - bezugswert).values, bes.values)
        streu_bezug = float(prozent(jb.reindex(sorted(bezug_besuche))).std())
        nutz = streu_bezug <= STREU_MAX
        zeilen.append({"designation": r.designation, "ra": r.ra, "dec": r.dec, "w2_allwise": r.w2mpro, "var_flg": r.var_flg,
                       "abstand_grad": r.abstand_grad, "aufnahmen": len(t), "aufnahmen_gemeinsam": len(gem), "w2_bezug": bezugswert,
                       "streuung_bezug_prozent": streu_bezug, "benutzt": nutz})
        sag(f"  {r.designation}: W2 {r.w2mpro:.2f}, {3600 * r.abstand_grad:5.0f} Bogensekunden entfernt, {len(t)} Aufnahmen, "
            f"{len(gem)} im selben Bild wie der Kandidat, Streuung {streu_bezug:.2f} %{'' if nutz else '  -> entfaellt (ueber 2 %)'}")
        if nutz:
            rest[r.designation] = 1000 * (m - bezugswert)
    sterne = pd.DataFrame(zeilen)
    namen = list(rest)
    assert len(namen) >= 5
    ZAHLEN.update(n_sauber=len(sauber), n_benutzt=len(namen), w2_min=float(sterne[sterne.benutzt].w2_allwise.min()),
                  w2_max=float(sterne[sterne.benutzt].w2_allwise.max()), streu_max_benutzt=float(sterne[sterne.benutzt].streuung_bezug_prozent.max()),
                  streu_min_benutzt=float(sterne[sterne.benutzt].streuung_bezug_prozent.min()),
                  streu_entfallen=float(sterne[~sterne.benutzt].streuung_bezug_prozent.max()) if (~sterne.benutzt).any() else np.nan,
                  abstand_max_grad=float(sterne[sterne.benutzt].abstand_grad.max()))
    R = pd.DataFrame(rest)                                   # Zeilen: Aufnahmen, Spalten: Vergleichssterne

    def nullpunkt(spalten):
        teil = R[spalten]
        return teil.mean(axis=1).where(teil.notna().sum(axis=1) >= min(MIN_STERNE, len(spalten)))

    # ------------------------------------------------- 3. Kandidat, Begleiter, Summe gegen den Nullpunkt der Vergleichssterne
    sag(f"\nTEIL 3: Senkung der drei fruehen Besuche gegen die {len(namen)} Vergleichssterne (Prozent des Lichts, positiv = dunkler)")
    bb = b.drop_duplicates(["scan_id", "frame_num"]).set_index(["scan_id", "frame_num"])
    kk = bild[~bild.index.duplicated()]
    mk, mb = kk.w2mpro, bb.w2mpro.reindex(kk.index)
    summe = -2.5 * np.log10(10 ** (-0.4 * mk) + 10 ** (-0.4 * mb))
    im_bezug = kk.besuch.isin(bezug_besuche)
    anteil = float(10 ** (-0.4 * mk[im_bezug].median()) / (10 ** (-0.4 * mk[im_bezug].median()) + 10 ** (-0.4 * mb[im_bezug].median())))
    z = nullpunkt(namen).reindex(kk.index)
    ZAHLEN.update(aufnahmen_mit_nullpunkt=int(z.notna().sum()), aufnahmen_k=len(kk), anteil_kandidat=anteil,
                  sterne_je_aufnahme_median=float(R.reindex(kk.index).notna().sum(axis=1)[z.notna()].median()))
    sag(f"  Aufnahmen des Kandidaten mit mindestens {MIN_STERNE} Vergleichssternen im selben Bild: {int(z.notna().sum())} von {len(kk)} "
        f"(Median {ZAHLEN['sterne_je_aufnahme_median']:.0f} Vergleichssterne je Aufnahme)")
    assert (v.index == sorted(v.index)).all()
    reihen_v = {}
    for kennung, name, mag in (("k", "Kandidat", mk), ("b", "Begleiter", mb), ("s", "Summe aus Kandidat und Begleiter", summe)):
        d = 1000 * mag - z
        v[f"{kennung}_w2"] = je_besuch(d.values, kk.besuch.values).reindex(v.index)
        reihen_v[kennung] = senkung(v, v[f"{kennung}_w2"], name, kennung)
    s_k, drei, ref = reihen_v["k"]
    assert drei.sum() == 3 and ref.sum() == 17
    ZAHLEN["k_jeder_fruehe_dunkler"] = float(s_k[drei].min() > s_k[ref].max())
    sag(f"  Jeder der drei fruehen Besuche des Kandidaten ist dunkler als jeder der {int(ref.sum())} Bezugsbesuche: "
        f"{'ja' if s_k[drei].min() > s_k[ref].max() else 'nein'} (kleinster frueher {s_k[drei].min():+.2f} %, groesster Bezugsbesuch {s_k[ref].max():+.2f} %)")
    erwartet = anteil * ZAHLEN["k_mittel"]
    getauscht = -anteil / (1 - anteil) * ZAHLEN["k_mittel"]
    ZAHLEN.update(s_erwartet=erwartet, b_bei_tausch=getauscht, b_abstand_tausch=(ZAHLEN["b_mittel"] - getauscht) / ZAHLEN["b_fehler"])
    sag(f"  Der Kandidat traegt {100 * anteil:.0f} % zum Licht beider Sterne bei. Ist nur er um {ZAHLEN['k_mittel']:.2f} % dunkler, sinkt die Summe "
        f"um {erwartet:.2f} % (gemessen {ZAHLEN['s_mittel']:.2f} +- {ZAHLEN['s_fehler']:.2f}). Waere das Licht nur zwischen den beiden Sternbildern "
        f"getauscht, waere der Begleiter um {-getauscht:.2f} % heller; gemessen {ZAHLEN['b_mittel']:+.2f} +- {ZAHLEN['b_fehler']:.2f} %, "
        f"{ZAHLEN['b_abstand_tausch']:.1f} Fehler davon entfernt.")

    # langsame Aenderung im Bezugszeitraum: Gerade durch die Bezugsbesuche, fruehe Besuche gegen die verlaengerte Gerade;
    # dazu nur die erste Haelfte der Bezugsbesuche als Bezug
    sag("  Probe auf eine langsame Aenderung im Bezugszeitraum (Gerade durch die Bezugsbesuche, nach vorn verlaengert):")
    for kennung, name in (("k", "Kandidat"), ("b", "Begleiter"), ("s", "Summe")):
        s_, dr_, rf_ = reihen_v[kennung]
        t_, y_ = v.zeit.values[rf_] / 365.25, s_.values[rf_]
        tm = t_.mean()
        sxx = ((t_ - tm) ** 2).sum()
        steig = ((t_ - tm) * (y_ - y_.mean())).sum() / sxx
        rest_ = y_ - (y_.mean() + steig * (t_ - tm))
        sig = np.sqrt((rest_ ** 2).sum() / (len(t_) - 2))
        tf = v.zeit.values[dr_] / 365.25
        gegen = s_.values[dr_] - (y_.mean() + steig * (tf - tm))
        fehler = sig * np.sqrt(1 / dr_.sum() + 1 / len(t_) + (tf.mean() - tm) ** 2 / sxx)
        halb = np.sort(v.zeit.values[rf_])[len(t_) // 2]
        erste = rf_ & (v.zeit.values <= halb)
        gegen_erste = float((s_.values[dr_] - np.median(s_.values[erste])).mean())
        ZAHLEN.update({f"{kennung}_trend": float(steig), f"{kennung}_trend_fehler": float(sig / np.sqrt(sxx)), f"{kennung}_gegen_gerade": float(gegen.mean()),
                       f"{kennung}_gegen_gerade_fehler": float(fehler), f"{kennung}_gegen_gerade_sigma": float(gegen.mean() / fehler),
                       f"{kennung}_gegen_erste_haelfte": gegen_erste, f"{kennung}_erste_haelfte_n": int(erste.sum())})
        sag(f"    {name}: Steigung {steig:+.3f} +- {sig / np.sqrt(sxx):.3f} Prozent je Jahr ({steig / (sig / np.sqrt(sxx)):+.1f}); fruehe Besuche gegen die "
            f"verlaengerte Gerade " + ", ".join(f"{a_:+.2f}" for a_ in gegen) + f" %, Mittel {gegen.mean():+.2f} +- {fehler:.2f} ({gegen.mean() / fehler:.1f}); "
            f"gegen die erste Haelfte der Bezugsbesuche allein ({int(erste.sum())} Besuche bis Tag {halb:.0f}) {gegen_erste:+.2f} %")
    # Rangprobe ohne Annahme ueber die Verteilung: Waeren die 20 Besuche vertauschbar, laegen die drei fruehen mit Wahrscheinlichkeit
    # 1 / (20 ueber 3) alle ueber allen 17 Bezugsbesuchen
    import math
    ZAHLEN["k_rang_wahrscheinlichkeit"] = 1.0 / math.comb(int(ref.sum() + drei.sum()), int(drei.sum()))
    ZAHLEN["k_rang_eins_zu"] = float(math.comb(int(ref.sum() + drei.sum()), int(drei.sum())))
    sag(f"  Rangprobe: Bei vertauschbaren Besuchen laegen die {int(drei.sum())} fruehen mit Wahrscheinlichkeit 1 zu "
        f"{math.comb(int(ref.sum() + drei.sum()), int(drei.sum()))} alle ueber allen {int(ref.sum())} Bezugsbesuchen")
    # ohne je einen fruehen Besuch
    teile = []
    for i in range(3):
        m = drei.copy()
        m[np.where(drei)[0][i]] = False
        mi = float(s_k[m].mean())
        fi = ZAHLEN["k_rausch"] * np.sqrt(1 / m.sum() + 1.57 / ref.sum())
        ZAHLEN[f"k_ohne_besuch{i + 1}_mittel"], ZAHLEN[f"k_ohne_besuch{i + 1}_sigma"] = mi, mi / fi
        teile.append(f"{mi:+.2f} +- {fi:.2f} ({mi / fi:.1f})")
    sag("  Kandidat ohne je einen der fruehen Besuche: " + "; ".join(teile))
    # nur gleiche Jahreszeit
    senk, var = [], 0.0
    x = v.k_w2
    for jz in (True, False):
        r_, f_ = ref & (v.januar.values == jz), drei & (v.januar.values == jz)
        rausch = float(prozent(streu(x[r_])))
        senk += [float(a) for a in prozent(x[f_] - np.median(x[r_]))]
        var += f_.sum() * rausch ** 2 + f_.sum() ** 2 * 1.57 * rausch ** 2 / r_.sum()
    ZAHLEN.update(k_jz_mittel=float(np.mean(senk)), k_jz_fehler=float(np.sqrt(var) / len(senk)))
    ZAHLEN["k_jz_sigma"] = ZAHLEN["k_jz_mittel"] / ZAHLEN["k_jz_fehler"]
    sag(f"  Kandidat, jeder fruehe Besuch nur gegen Bezugsbesuche derselben Jahreszeit: " + ", ".join(f"{a:+.2f}" for a in senk)
        + f" %; Mittel {ZAHLEN['k_jz_mittel']:+.2f} +- {ZAHLEN['k_jz_fehler']:.2f} % ({ZAHLEN['k_jz_sigma']:.1f})")

    # ------------------------------------------------- 4. haengt es an einem Vergleichsstern? Zeigen die Vergleichssterne selbst etwas?
    sag("\nTEIL 4: einzelne Vergleichssterne")
    ohne, einzeln, selbst = [], [], []
    for n in namen:
        andere = [a for a in namen if a != n]
        d = 1000 * mk - nullpunkt(andere).reindex(kk.index)
        so, dr, rf = senkung(v, je_besuch(d.values, kk.besuch.values).reindex(v.index), "", f"ohne_{n}", ausfuehrlich=False)
        ohne.append((ZAHLEN[f"ohne_{n}_mittel"], ZAHLEN[f"ohne_{n}_sigma"]))
        d1 = 1000 * mk - R[n].reindex(kk.index)
        senkung(v, je_besuch(d1.values, kk.besuch.values).reindex(v.index), "", f"gegen_{n}", ausfuehrlich=False)
        einzeln.append((ZAHLEN[f"gegen_{n}_mittel"], ZAHLEN[f"gegen_{n}_gruppen_groesser"]))
        ds = R[n] - nullpunkt(andere)
        senkung(v, je_besuch(ds.reindex(kk.index).values, kk.besuch.values).reindex(v.index), "", f"selbst_{n}", ausfuehrlich=False)
        selbst.append(ZAHLEN[f"selbst_{n}_mittel"])
        sag(f"  {n}: Kandidat gegen diesen Stern allein {einzeln[-1][0]:+.2f} % ({einzeln[-1][1]} Dreiergruppen erreichen das); Kandidat ohne diesen "
            f"Stern {ohne[-1][0]:+.2f} % ({ohne[-1][1]:.1f}); der Stern selbst gegen die anderen {selbst[-1]:+.2f} %")
    ZAHLEN.update(ohne_stern_min=min(a for a, _ in ohne), ohne_stern_max=max(a for a, _ in ohne), ohne_stern_sigma_min=min(c for _, c in ohne),
                  einzeln_min=min(a for a, _ in einzeln), einzeln_max=max(a for a, _ in einzeln),
                  einzeln_gruppen_groesser=int(sum(c for _, c in einzeln)), selbst_min=min(selbst), selbst_max=max(selbst),
                  selbst_mittel=float(np.mean(selbst)))
    sag(f"  Zusammen: Kandidat gegen einen einzelnen Vergleichsstern {ZAHLEN['einzeln_min']:+.2f} bis {ZAHLEN['einzeln_max']:+.2f} %; ohne je einen "
        f"Vergleichsstern {ZAHLEN['ohne_stern_min']:+.2f} bis {ZAHLEN['ohne_stern_max']:+.2f} % (mindestens {ZAHLEN['ohne_stern_sigma_min']:.1f} Fehler); "
        f"die Vergleichssterne selbst {ZAHLEN['selbst_min']:+.2f} bis {ZAHLEN['selbst_max']:+.2f} %, im Mittel {ZAHLEN['selbst_mittel']:+.2f} %")

    # ------------------------------------------------- 5. Verhaeltnis W2/G mit dieser Reihe
    sag("\nTEIL 5: Verhaeltnis der Senkungen W2/G mit der Reihe gegen die Vergleichssterne")
    g = pd.read_csv(f"{ERG}/begleiter_kandidat13.csv")
    bezug_g = float(np.nanmedian(g[g.zeit >= ERHOLT].g))
    v["s_g"] = np.where((v.zeit >= g.zeit.min()) & (v.zeit <= g.zeit.max()), np.interp(v.zeit, g.zeit.values, bezug_g - g.g.values), np.nan)
    innen = ((v.zeit < ERHOLT) & np.isfinite(v.s_g) & np.isfinite(v.k_w2)).values
    assert innen.sum() == 3
    for rname, rausch, rk in (("robuste Streuung", ZAHLEN["k_rausch"], ""), ("gewoehnliche Streuung", ZAHLEN["k_rausch_gew"], "_gew")):
        kq, e, n = gerade(s_k[innen].values, v.s_g[innen].values, rausch)
        hebel = v.s_g[innen].values ** 2 / (v.s_g[innen].values ** 2).sum()
        erster = np.where(innen)[0][0]
        m = innen.copy()
        m[erster] = False
        k1, e1, n1 = gerade(s_k[m].values, v.s_g[m].values, rausch)
        ZAHLEN.update({f"wg{rk}": kq, f"wg{rk}_fehler": e, f"wg{rk}_abstand": (1 - kq) / e, f"wg{rk}_ohne": k1, f"wg{rk}_ohne_fehler": e1,
                       f"wg{rk}_ohne_abstand": (1 - k1) / e1, "wg_hebel_max": float(hebel.max()), "wg_tag_erster": float(v.zeit.values[erster])})
        sag(f"  {rname}: alle drei Besuche {kq:.2f} +- {e:.2f} ({(1 - kq) / e:.1f} Fehler von 1); ohne den Besuch von Tag "
            f"{v.zeit.values[erster]:.0f} {k1:.2f} +- {e1:.2f} ({(1 - k1) / e1:.1f}); Gewicht dieses Besuchs {100 * hebel.max():.0f} %")

    # ------------------------------------------------- 6. die Berichtigung nach Tabelle 2 an den Vergleichssternen selbst
    sag("\nTEIL 6: Wirkung der Berichtigung nach Tabelle 2 (rohe Werte je Stern, ohne Nullpunkt der Vergleichssterne)")
    restw = k.drop_duplicates(["scan_id", "frame_num"]).set_index(["scan_id", "frame_num"]).rest_w2
    gedeckt = [i for i in fruehe if np.isfinite(v.rest_w2[i])]
    roh, korr = [], []
    for n in namen + ["Kandidat"]:
        m_roh = (R[n].reindex(kk.index) if n != "Kandidat" else 1000 * (mk - mk[im_bezug].median()))
        for liste, werte in ((roh, m_roh), (korr, m_roh - 1000 * restw.reindex(kk.index))):
            jb = je_besuch(werte.values, kk.besuch.values).reindex(v.index)
            bez = np.nanmedian(jb[sorted(bezug_besuche)])
            liste.append(float(np.mean(prozent(jb[gedeckt] - bez))))
    ZAHLEN.update(korr_vergleich_roh=float(np.mean(roh[:-1])), korr_vergleich_berichtigt=float(np.mean(korr[:-1])),
                  korr_vergleich_min=float(min(korr[:-1])), korr_vergleich_max=float(max(korr[:-1])),
                  korr_kandidat_roh=roh[-1], korr_kandidat_berichtigt=korr[-1], korr_n_besuche=len(gedeckt))
    sag(f"  An den {len(gedeckt)} fruehen Besuchen, die die Tabelle deckt: Vergleichssterne roh im Mittel {np.mean(roh[:-1]):+.2f} %, berichtigt "
        f"{np.mean(korr[:-1]):+.2f} % ({min(korr[:-1]):+.2f} bis {max(korr[:-1]):+.2f}); Kandidat roh {roh[-1]:+.2f} %, berichtigt {korr[-1]:+.2f} %")
    # folgt der Nullpunkt der Vergleichssterne der Tabelle?
    zb = je_besuch(z.values, kk.besuch.values).reindex(v.index)
    ok = np.isfinite(zb) & np.isfinite(v.rest_w2)
    st = float(np.polyfit(v.rest_w2[ok], zb[ok], 1)[0])
    ZAHLEN.update(nullpunkt_steigung=st, nullpunkt_gleichlauf=float(np.corrcoef(v.rest_w2[ok], zb[ok])[0, 1]))
    sag(f"  Der Nullpunkt je Besuch, wie ihn die Vergleichssterne sehen, folgt der Tabelle mit Steigung {st:.2f} "
        f"(Gleichlauf {ZAHLEN['nullpunkt_gleichlauf']:+.2f}, {int(ok.sum())} Besuche)")

    # ------------------------------------------------- 7. Guete der Profilanpassung und Saettigung (Punkt R08 des fremden Gutachtens)
    sag("\nTEIL 7: Guete der Profilanpassung, Saettigung und Entmischung in W2, fruehe Besuche gegen Bezugsbesuche")
    for kennung, name, t in (("k", "Kandidat", k), ("b", "Begleiter", b)):
        t = t.copy()
        t["frueh"], t["bezug"] = t.zeit < 1900, (t.zeit >= NEO_BEZUG[0]) & (t.zeit < NEO_BEZUG[1])
        je = t.groupby("besuch").agg(zeit=("zeit", "mean"), chi=("w2rchi2", "median"), sat=("w2sat", lambda x: float((x > 0).mean())),
                                     nb=("nb", "median"), na=("na", lambda x: float((x > 0).mean())), n=("w2mpro", "size"))
        fr, bz = je[je.zeit < 1900], je[(je.zeit >= NEO_BEZUG[0]) & (je.zeit < NEO_BEZUG[1])]
        ZAHLEN.update({f"guete_{kennung}_chi_frueh_min": float(fr.chi.min()), f"guete_{kennung}_chi_frueh_max": float(fr.chi.max()),
                       f"guete_{kennung}_chi_bezug_min": float(bz.chi.min()), f"guete_{kennung}_chi_bezug_max": float(bz.chi.max()),
                       f"guete_{kennung}_chi_bezug_median": float(bz.chi.median()),
                       f"guete_{kennung}_sat_frueh": float((t.w2sat[t.frueh] > 0).mean()), f"guete_{kennung}_sat_bezug": float((t.w2sat[t.bezug] > 0).mean()),
                       f"guete_{kennung}_sat_max": float(t.w2sat.max()),
                       f"guete_{kennung}_nb2_frueh": float((t.nb[t.frueh] >= 2).mean()), f"guete_{kennung}_nb2_bezug": float((t.nb[t.bezug] >= 2).mean()),
                       f"guete_{kennung}_na_frueh": float((t.na[t.frueh] > 0).mean()), f"guete_{kennung}_na_bezug": float((t.na[t.bezug] > 0).mean())})
        sag(f"  {name}: Median des reduzierten Chi-Quadrat je Besuch, frueh " + ", ".join(f"{x:.2f}" for x in fr.chi)
            + f"; Bezug {bz.chi.min():.2f} bis {bz.chi.max():.2f} (Median {bz.chi.median():.2f}). Aufnahmen mit gesaettigten Bildpunkten: frueh "
            f"{100 * (t.w2sat[t.frueh] > 0).mean():.0f} %, Bezug {100 * (t.w2sat[t.bezug] > 0).mean():.0f} % (groesster Anteil {t.w2sat.max():.3f}). "
            f"Mit zwei Komponenten angepasst (nb >= 2): frueh {100 * (t.nb[t.frueh] >= 2).mean():.0f} %, Bezug {100 * (t.nb[t.bezug] >= 2).mean():.0f} %; "
            f"aktiv entmischt (na > 0): frueh {100 * (t.na[t.frueh] > 0).mean():.0f} %, Bezug {100 * (t.na[t.bezug] > 0).mean():.0f} %")
    # haengt die Senkung an der Art der Anpassung? Nur Aufnahmen, in denen der Kandidat mit zwei Komponenten angepasst wurde, und nur die uebrigen
    for kennung, name, maske in (("nb2", "nur Aufnahmen mit zwei Komponenten", kk.nb >= 2), ("nb1", "nur Aufnahmen mit einer Komponente", kk.nb < 2)):
        d = (1000 * mk - z).where(maske)
        x = je_besuch(d.values, kk.besuch.values).reindex(v.index)
        if np.isfinite(x[fruehe]).sum() == 3 and np.isfinite(x[sorted(bezug_besuche)]).sum() >= 10:
            senkung(v, x, f"Kandidat gegen die Vergleichssterne, {name}", f"k_{kennung}")
        else:
            sag(f"  Kandidat, {name}: zu wenige Besuche mit mindestens 3 solchen Aufnahmen (frueh {int(np.isfinite(x[fruehe]).sum())}, "
                f"Bezug {int(np.isfinite(x[sorted(bezug_besuche)]).sum())})")
            ZAHLEN[f"k_{kennung}_moeglich"] = 0.0

    v.round(3).to_csv(f"{ERG}/kandidat13_w2_vergleichssterne_besuche.csv")
    sterne.round(5).to_csv(f"{ERG}/kandidat13_w2_vergleichssterne_sterne.csv", index=False)
    pd.DataFrame({"groesse": list(ZAHLEN.keys()), "wert": [float(x) for x in ZAHLEN.values()]}).to_csv(
        f"{ERG}/kandidat13_w2_vergleichssterne_zahlen.csv", index=False)
    with open(f"{ERG}/kandidat13_w2_vergleichssterne.log", "w", encoding="utf-8") as f:
        f.write("\n".join(AUS) + "\n")
