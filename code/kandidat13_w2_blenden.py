"""Nachtraegliche Pruefung (post hoc), nicht Teil der festgeschriebenen Plaene.

Kandidat 13 (HD 78964, Gaia DR4 5296896240321814144) in NEOWISE W2: Proben zur
Senkung der ersten drei Besuche, die der Gutachter des Projekts in seiner
sechsten Nachpruefung gerechnet hat (Punkte S-1 bis S-4) und die hier mit
eigenem Abruf und einem Programm des Projekts nachgerechnet werden.

 1. Kleinste Sicherheit ohne je einen fruehen Besuch, mit der robusten und mit
    der gewoehnlichen Streuung der Bezugsbesuche (S-1).
 2. Warnzeichen der Einzelaufnahmen (cc_flags, Zeichen fuer W2) bei Kandidat,
    Begleiter und Vergleichssternen, fruehe Besuche gegen Bezugsbesuche (S-3).
 3. Bildguete der Aufnahmen (qi_fact: 1 = beste Guete, 0,5 = vergroesserte
    oder laengliche Sternbilder; gilt fuer die ganze Aufnahme): Mischung in den
    fruehen Besuchen und im Bezugszeitraum, Unterschied der beiden Klassen
    innerhalb der Bezugsbesuche, Senkung nur mit den besten Aufnahmen, auch
    mit einer Geraden durch die Bezugsbesuche, und das Verhaeltnis W2/G (S-2).
 4. Blenden statt Profilanpassung (S-4): Helligkeit in den acht festen Blenden
    der Datenbank (Halbmesser 5,5 bis 24,75 Bogensekunden; kein Musterbild,
    keine Aufteilung des Lichts auf zwei Sterne), um den Kandidaten und um den
    Begleiter. Nullpunkt jeder Aufnahme aus derselben Blende um die acht
    Vergleichssterne. Die grossen Blenden enthalten beide Sterne (Abstand
    10,6 Bogensekunden) und messen das Paar als Ganzes.
 5. Blende gegen Profilanpassung bei den Vergleichssternen selbst.
 6. Guete der Profilanpassung (reduziertes Chi-Quadrat): Gleichlauf mit der
    Helligkeit innerhalb der Besuche, und die Senkung getrennt fuer die besser
    und die schlechter angepasste Haelfte der Aufnahmen (zwei Arten der
    Teilung). Der Gutachter hat das gefunden und nicht fuer gesichert gehalten.
    Dazu, ueber den Gutachter hinaus: Welche Aufnahmen tragen den Gleichlauf?
    (Wenige, in denen die Anpassung misslang, meist weil der Kandidat ohne den
    Begleiter angepasst wurde.) Die Senkung ohne diese Aufnahmen, die Teilung
    nach ihrem Ausschluss und Masse, die gegen einzelne Ausreisser unempfindlich
    sind (Rangkorrelation, Steigung nach Theil und Sen).
 7. Wie fest stehen die Haelften (siebte Nachpruefung des Gutachters, T-1 und
    T-3 bis T-5)? Die Summe des Paars und der Begleiter in allen drei
    Teilungen; die Trennlinie verschoben (35. bis 65. Hundertstel); der
    Unterschied der Haelften gegen zufaellig gewaehlte Aufnahmen gleicher Zahl
    je Besuch; die Lesart "gleiche Jahreszeit" mit beiden Fehlerangaben.

Festlegungen, alle getroffen, als die Senkung bekannt war:
 - dieselben Aufnahmen, dieselben acht Vergleichssterne, dieselben Besuche und
   dieselbe Rechnung wie in kandidat13_w2_vergleichssterne.py (Bezugswert je
   Vergleichsstern aus den Aufnahmen, die er im Bezugszeitraum mit dem
   Kandidaten teilt; Nullpunkt aus mindestens drei Vergleichssternen; Median je
   Besuch aus mindestens drei Aufnahmen);
 - eine Blendenmessung entfaellt, wenn ihr Kennzeichen (w2flg_N) 4 oder mehr
   betraegt (unbrauchbare oder gesaettigte Bildpunkte, Obergrenze). 1 (eine
   weitere Quelle in der Blende) und 2 (schlechte Bildpunkte in der Blende)
   bleiben: Fast alle Messungen des Paars in den grossen Blenden tragen beide.
   Die Regel folgt dem Gutachter;
 - Teilung nach der Guete der Anpassung: am Median des Chi-Quadrat aller
   Aufnahmen des Kandidaten mit Nullpunkt, und je Besuch an dessen Median;
 - als misslungene Anpassung gilt ein reduziertes Chi-Quadrat ueber 10; die
   Grenzen 5 und 20 werden zum Vergleich gerechnet. Eine Aufnahme, in der der
   Kandidat ohne den Begleiter angepasst wurde, traegt nb = 1;
 - "grosse Blenden" sind die drei groessten (19,25, 22,0 und 24,75
   Bogensekunden). Alle acht werden berichtet.

Die neuen Spalten (Blenden, Bildguete) werden ueber Umlauf, Bildnummer und die
Helligkeit aus der Profilanpassung an die bisher benutzten Aufnahmen gehaengt.

Aufruf im Ordner code:  python kandidat13_w2_blenden.py [--abruf] [--nur-abruf]
Eingabe: ../daten/stichprobe_dr4.csv, ../ergebnisse/begleiter_kandidat13.csv,
         ../ergebnisse/kandidat13_w2_vergleichssterne_sterne.csv,
         ../daten/neowise13/ (Einzelaufnahmen aus kandidat13_w2_kalibrierung.py
         und kandidat13_w2_vergleichssterne.py; die Spalten der Blenden und der
         Bildguete werden mit --abruf neu von IRSA geholt, rund 8 Minuten)
Ausgabe: ../ergebnisse/kandidat13_w2_blenden.log, ..._zahlen.csv, ..._besuche.csv,
         ..._tabelle.csv, ..._trennlinie.csv
"""
import os
import sys
import warnings
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
from scipy.stats import spearmanr, theilslopes

import kandidat13_w2_kalibrierung as kal
import kandidat13_w2_vergleichssterne as vs
import pruefpaket as pp
from kandidat13_farben import ERHOLT, NEO_BEZUG, gerade, prozent

ERG = "../ergebnisse"
DAT = "../daten/neowise13"
HALBMESSER = [5.5, 8.25, 11.0, 13.75, 16.5, 19.25, 22.0, 24.75]     # Bogensekunden, Blenden 1 bis 8
GROSS = [6, 7, 8]
KENNZEICHEN_MAX = 3
CHI_MISSLUNGEN = 10                      # reduziertes Chi-Quadrat, ab dem eine Anpassung als misslungen gilt
CHI_GRENZEN = (5, 10, 20)                # zum Vergleich gerechnete Grenzen
ZIEHUNGEN = 20000                        # zufaellige Auswahlen je Teilung (Teil 7)
SAAT = 20261223                          # Startwert des Zufallsgenerators
ZAHLEN = vs.ZAHLEN            # vs.senkung schreibt dorthin
sag = vs.sag


def blenden_abruf(name, ra, dec, radius, abruf):
    """Einzelaufnahmen um einen Ort mit den Spalten der Blenden und der Bildguete (roh gespeichert)."""
    ziel = f"{DAT}/blenden_{name}.csv"
    if abruf or not os.path.exists(ziel):
        spalten = ", ".join(f"w2mag_{i}, w2sigm_{i}, w2flg_{i}" for i in range(1, 9))
        t = pp._tap(pp.IRSA_TAP, f"""SELECT ra, dec, mjd, scan_id, frame_num, w2mpro, w2sigmpro, w2rchi2, qual_frame, qi_fact, cc_flags,
            nb, na, w2sat, w2sky, {spalten}
            FROM neowiser_p1bs_psd
            WHERE CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra}, {dec}, {radius / 3600.0})) = 1""", timeout=600)
        os.makedirs(DAT, exist_ok=True)
        t.sort_values("mjd").to_csv(ziel, index=False)
    return pd.read_csv(ziel, dtype={"scan_id": str, "cc_flags": str})


def paaren(alt, neu, name):
    """Die neuen Spalten an die bisher benutzten Aufnahmen haengen: gleicher Umlauf, gleiches Bild, gleiche Helligkeit."""
    alt = alt.drop_duplicates(["scan_id", "frame_num"])
    m = alt.merge(neu, on=["scan_id", "frame_num"], how="left", suffixes=("", "_neu"))
    m = m[(m.w2mpro - m.w2mpro_neu).abs() < 0.0015].drop_duplicates(["scan_id", "frame_num"])
    sag(f"  {name}: {len(alt)} bisher benutzte Aufnahmen, {len(m)} im neuen Abruf wiedergefunden")
    assert len(m) >= 0.99 * len(alt)
    return m.set_index(["scan_id", "frame_num"])


def gegen_gerade(v, s, drei, ref):
    """Gerade durch die Bezugsbesuche, fruehe Besuche gegen die nach vorn verlaengerte Gerade (wie in vs, Teil 3)."""
    t_, y_ = v.zeit.values[ref] / 365.25, s.values[ref]
    tm = t_.mean()
    sxx = ((t_ - tm) ** 2).sum()
    steig = ((t_ - tm) * (y_ - y_.mean())).sum() / sxx
    rest_ = y_ - (y_.mean() + steig * (t_ - tm))
    sig = np.sqrt((rest_ ** 2).sum() / (len(t_) - 2))
    tf = v.zeit.values[drei] / 365.25
    gegen = s.values[drei] - (y_.mean() + steig * (tf - tm))
    fehler = sig * np.sqrt(1 / drei.sum() + 1 / len(t_) + (tf.mean() - tm) ** 2 / sxx)
    return float(steig), float(sig / np.sqrt(sxx)), float(gegen.mean()), float(fehler)


if __name__ == "__main__":
    abruf = "--abruf" in sys.argv or "--nur-abruf" in sys.argv
    st = pd.read_csv("../daten/stichprobe_dr4.csv").set_index("source_id")
    sterne = pd.read_csv(f"{ERG}/kandidat13_w2_vergleichssterne_sterne.csv")
    sterne = sterne[sterne.benutzt].reset_index(drop=True)
    namen = list(sterne.designation)
    assert len(namen) == 8
    orte = [(str(sid), float(st.ra[sid]), float(st.dec[sid]), 6.0) for sid in (kal.KANDIDAT, kal.BEGLEITER)]
    orte += [(r.designation, float(r.ra), float(r.dec), 5.0) for r in sterne.itertuples()]
    with ThreadPoolExecutor(max_workers=3) as pool:
        neu = list(pool.map(lambda o: blenden_abruf(*o, abruf), orte))
    if "--nur-abruf" in sys.argv:
        for o, t in zip(orte, neu):
            print(o[0], len(t), "Zeilen")
        sys.exit(0)

    sag("Nachtraegliche Pruefung (post hoc), nicht Teil der festgeschriebenen Plaene.")
    sag("Kandidat 13 (HD 78964) in NEOWISE W2: Warnzeichen, Bildguete und Blenden statt Profilanpassung")

    # ------------------------------------------------- Grundlage wie in kandidat13_w2_vergleichssterne.py
    k, b = kal.aufnahmen(kal.KANDIDAT, False), kal.aufnahmen(kal.BEGLEITER, False)
    bild = k.set_index(["scan_id", "frame_num"])
    kk = bild[~bild.index.duplicated()]
    v = pd.DataFrame({"zeit": k.groupby("besuch").zeit.mean(), "aufnahmen_k": k.groupby("besuch").size()})
    v["jahr"] = 2015.0 + (v.zeit - 1826.25) / 365.25
    v["januar"] = ((v.jahr % 1) < 0.25) | ((v.jahr % 1) > 0.75)
    bezug_besuche = set(v.index[(v.zeit >= NEO_BEZUG[0]) & (v.zeit < NEO_BEZUG[1])])
    fruehe = list(v.index[v.zeit < 1900])
    assert len(bezug_besuche) == 17 and len(fruehe) == 3 and (v.index == sorted(v.index)).all()
    im_bezug = kk.besuch.isin(bezug_besuche)
    frueh = kk.besuch.isin(fruehe)

    sag("\nTEIL 0: neue Spalten an die bisher benutzten Aufnahmen gehaengt")
    K = paaren(k, neu[0], "Kandidat").reindex(kk.index)
    B = paaren(b, neu[1], "Begleiter")
    S = {}
    for r, t in zip(sterne.itertuples(), neu[2:]):
        S[r.designation] = paaren(vs.aufnahmen_ort(r.designation, r.ra, r.dec, False), t, r.designation)
    B = B.reindex(kk.index)
    for n in namen:                                   # die Bildguete gilt fuer die ganze Aufnahme
        gem = S[n].index.intersection(kk.index)
        assert (S[n].qi_fact.reindex(gem).values == K.qi_fact.reindex(gem).values)[K.qi_fact.reindex(gem).notna().values].all()
    qi = K.qi_fact
    ZAHLEN.update(aufnahmen_k=len(kk), aufnahmen_k_gepaart=int(K.w2mpro_neu.notna().sum()), aufnahmen_b_gepaart=int(B.w2mpro_neu.notna().sum()))

    def kette(mag_k, mag_stern, kennung, name, maske=None, spalten=None, ausfuehrlich=True):
        """Senkung einer Reihe (Helligkeit je Aufnahme, Index wie kk) gegen den Nullpunkt der Vergleichssterne."""
        spalten = spalten or namen
        ok = pd.Series(True, index=kk.index) if maske is None else maske.reindex(kk.index).fillna(False).astype(bool)
        rest = {}
        for n in spalten:
            m = mag_stern[n].reindex(kk.index)[ok]
            bezugswert = float(m[im_bezug[ok]].median())
            rest[n] = 1000 * (m - bezugswert)
        R = pd.DataFrame(rest)
        z = R.mean(axis=1).where(R.notna().sum(axis=1) >= min(vs.MIN_STERNE, len(spalten))).reindex(kk.index)
        d = (1000 * mag_k.reindex(kk.index) - z).where(ok)
        reihe = vs.je_besuch(d.values, kk.besuch.values).reindex(v.index)
        s, drei, ref = vs.senkung(v, reihe, name, kennung, ausfuehrlich)
        return {"R": R, "z": z, "d": d, "reihe": reihe, "s": s, "drei": drei, "ref": ref}

    def selbst_und_ohne(mag_k, mag_stern, kennung, maske=None):
        """Jeder Vergleichsstern gegen die anderen sieben; die Reihe ohne je einen Vergleichsstern."""
        selbst, ohne = [], []
        for n in namen:
            andere = [a for a in namen if a != n]
            kette(mag_stern[n], mag_stern, f"{kennung}_selbst_{n}", "", maske, andere, False)
            selbst.append(ZAHLEN[f"{kennung}_selbst_{n}_mittel"])
            kette(mag_k, mag_stern, f"{kennung}_ohne_{n}", "", maske, andere, False)
            ohne.append((ZAHLEN[f"{kennung}_ohne_{n}_mittel"], ZAHLEN[f"{kennung}_ohne_{n}_sigma"], ZAHLEN[f"{kennung}_ohne_{n}_sigma_gew"],
                         ZAHLEN[f"{kennung}_ohne_{n}_gruppen_groesser"]))
        ZAHLEN.update({f"{kennung}_selbst_min": min(selbst), f"{kennung}_selbst_max": max(selbst), f"{kennung}_selbst_std": float(np.std(selbst, ddof=1)),
                       f"{kennung}_ohne_min": min(a for a, *_ in ohne), f"{kennung}_ohne_max": max(a for a, *_ in ohne),
                       f"{kennung}_ohne_sigma_min": min(a[1] for a in ohne), f"{kennung}_ohne_sigma_gew_min": min(a[2] for a in ohne),
                       f"{kennung}_ohne_gruppen_max": max(a[3] for a in ohne)})
        return selbst, ohne

    pro_k, pro_b = K.w2mpro, B.w2mpro
    pro_stern = {n: S[n].w2mpro for n in namen}
    summe_pro = -2.5 * np.log10(10 ** (-0.4 * pro_k) + 10 ** (-0.4 * pro_b))
    anteil = float(10 ** (-0.4 * pro_k[im_bezug].median()) / (10 ** (-0.4 * pro_k[im_bezug].median()) + 10 ** (-0.4 * pro_b[im_bezug].median())))

    # ------------------------------------------------- 1. Profilanpassung wie bisher; kleinste Sicherheit ohne je einen fruehen Besuch
    sag("\nTEIL 1: Profilanpassung, alle Aufnahmen (muss kandidat13_w2_vergleichssterne.py wiedergeben); ohne je einen fruehen Besuch")
    alle = kette(pro_k, pro_stern, "pk", "Kandidat")
    kette(pro_b, pro_stern, "pb", "Begleiter")
    kette(summe_pro, pro_stern, "ps", "Summe")
    s_k, drei, ref = alle["s"], alle["drei"], alle["ref"]
    assert drei.sum() == 3 and ref.sum() == 17 and abs(ZAHLEN["pk_mittel"] - 1.7186) < 0.001
    teile = []
    for i in range(3):
        m = drei.copy()
        m[np.where(drei)[0][i]] = False
        mi = float(s_k[m].mean())
        f_rob, f_gew = (ZAHLEN[f"pk_{a}"] * np.sqrt(1 / m.sum() + 1.57 / ref.sum()) for a in ("rausch", "rausch_gew"))
        ZAHLEN.update({f"pk_ohne_besuch{i + 1}_mittel": mi, f"pk_ohne_besuch{i + 1}_sigma": mi / f_rob, f"pk_ohne_besuch{i + 1}_sigma_gew": mi / f_gew})
        teile.append(f"{mi:+.2f} % ({mi / f_rob:.2f} robust, {mi / f_gew:.2f} gewoehnlich)")
    ZAHLEN.update(pk_ohne_besuch_sigma_min=min(ZAHLEN[f"pk_ohne_besuch{i}_sigma"] for i in (1, 2, 3)),
                  pk_ohne_besuch_sigma_gew_min=min(ZAHLEN[f"pk_ohne_besuch{i}_sigma_gew"] for i in (1, 2, 3)))
    sag("  Kandidat ohne je einen der fruehen Besuche: " + "; ".join(teile))
    sag(f"  kleinste Sicherheit: {ZAHLEN['pk_ohne_besuch_sigma_min']:.2f} robust, {ZAHLEN['pk_ohne_besuch_sigma_gew_min']:.2f} gewoehnlich")

    # ------------------------------------------------- 2. Warnzeichen
    sag("\nTEIL 2: Warnzeichen der Einzelaufnahmen (cc_flags, zweites Zeichen = W2; h = Streulichthof eines hellen Sterns)")
    for kennung, name, t in (("k", "Kandidat", kk), ("b", "Begleiter", b.drop_duplicates(["scan_id", "frame_num"]).set_index(["scan_id", "frame_num"]))):
        w2z = t.cc_flags.str[1]
        fr, bz = t.besuch.isin(fruehe), t.besuch.isin(bezug_besuche)
        ZAHLEN.update({f"cc_{kennung}_h_frueh": float((w2z[fr] == "h").mean()), f"cc_{kennung}_h_bezug": float((w2z[bz] == "h").mean()),
                       f"cc_{kennung}_h_alle": float((w2z == "h").mean()), f"cc_{kennung}_ohne": int((w2z == "0").sum()), f"cc_{kennung}_n": len(t),
                       f"cc_{kennung}_ohne_frueh": int((w2z[fr] == "0").sum())})
        sag(f"  {name}: 'h' in {100 * (w2z[fr] == 'h').mean():.1f} % der fruehen ({int(fr.sum())}) und {100 * (w2z[bz] == 'h').mean():.1f} % der "
            f"Bezugsaufnahmen ({int(bz.sum())}); ohne Warnzeichen in W2: {int((w2z == '0').sum())} von {len(t)} (frueh {int((w2z[fr] == '0').sum())}); "
            f"Werte: {t.cc_flags.value_counts().to_dict()}")
    anteile = []
    for n in namen:
        w2z = S[n].cc_flags.reindex(S[n].index.intersection(kk.index)).str[1]
        anteile.append(float((w2z != "0").mean()))
    ZAHLEN.update(cc_stern_max=max(anteile), cc_stern_min=min(anteile))
    sag(f"  Vergleichssterne: Anteil der gemeinsamen Aufnahmen mit einem Warnzeichen in W2 je Stern {100 * min(anteile):.1f} bis {100 * max(anteile):.1f} %")
    um = vs.umgebung(False)
    sag("  AllWISE-Eintraege am Ort des Paars: " + "; ".join(f"{r.designation} W2 {r.w2mpro:.2f} cc_flags {r.cc_flags}" for r in um[um.ist_ziel].itertuples()))

    # ------------------------------------------------- 3. Bildguete
    sag("\nTEIL 3: Bildguete der Aufnahmen (qi_fact)")
    mit_z = alle["z"].notna()
    sag(f"  Werte von qi_fact in den {len(kk)} Aufnahmen des Kandidaten: {qi.value_counts(dropna=False).to_dict()}")
    je = pd.DataFrame({"qi1": (qi == 1.0), "b": kk.besuch, "z": mit_z})
    v["anteil_qi1"] = je.groupby("b").qi1.mean().reindex(v.index)
    v["anteil_qi1_mit_nullpunkt"] = je[je.z].groupby("b").qi1.mean().reindex(v.index)
    a_frueh, a_bezug = float((qi[frueh] == 1.0).mean()), float((qi[im_bezug] == 1.0).mean())
    ZAHLEN.update(qi1_frueh=a_frueh, qi1_bezug=a_bezug, qi1_frueh_mit_z=float((qi[frueh & mit_z] == 1.0).mean()),
                  qi1_bezug_mit_z=float((qi[im_bezug & mit_z] == 1.0).mean()),
                  qi1_bezug_besuche_ueber_frueh_min=int((v.anteil_qi1[sorted(bezug_besuche)] >= v.anteil_qi1[fruehe].min()).sum()))
    for i, f in enumerate(fruehe, start=1):
        ZAHLEN[f"qi1_frueh{i}"] = float(v.anteil_qi1[f])
    sag("  Anteil der Aufnahmen mit qi_fact = 1: fruehe Besuche " + ", ".join(f"{100 * v.anteil_qi1[f]:.0f} %" for f in fruehe)
        + f", zusammen {100 * a_frueh:.0f} %; Bezugszeitraum {100 * a_bezug:.0f} % (je Besuch "
        + ", ".join(f"{100 * a:.0f}" for a in v.anteil_qi1[sorted(bezug_besuche)]) + f"); nur Aufnahmen mit Nullpunkt: frueh "
        f"{100 * ZAHLEN['qi1_frueh_mit_z']:.0f} %, Bezug {100 * ZAHLEN['qi1_bezug_mit_z']:.0f} %; {ZAHLEN['qi1_bezug_besuche_ueber_frueh_min']} der 17 "
        f"Bezugsbesuche erreichen den kleinsten fruehen Anteil")

    def klassen(d, name, kennung):
        """Unscharfe minus scharfe Aufnahmen desselben Besuchs (mindestens 3 je Klasse), Mittel ueber die Bezugsbesuche."""
        unt = []
        for bes in sorted(bezug_besuche):
            x1 = d[(kk.besuch == bes) & (qi == 1.0)].dropna()
            x5 = d[(kk.besuch == bes) & (qi == 0.5)].dropna()
            if len(x1) >= 3 and len(x5) >= 3:
                unt.append(float(prozent(x5.median() - x1.median())))
        m, f = float(np.mean(unt)), float(np.std(unt, ddof=1) / np.sqrt(len(unt)))
        ZAHLEN.update({f"qi_unterschied_{kennung}": m, f"qi_unterschied_{kennung}_fehler": f, f"qi_unterschied_{kennung}_n": len(unt)})
        if name:
            sag(f"  {name}: unscharfe minus scharfe Aufnahmen desselben Bezugsbesuchs {m:+.2f} +- {f:.2f} % ({len(unt)} Besuche)")
        return m

    klassen(alle["d"], "Kandidat", "k")
    klassen(1000 * pro_b - alle["z"], "Begleiter", "b")
    klassen(1000 * summe_pro - alle["z"], "Summe", "s")
    st_unt = []
    for n in namen:
        andere = [a for a in namen if a != n]
        r_ = kette(pro_stern[n], pro_stern, f"tmp_{n}", "", None, andere, False)
        st_unt.append(klassen(r_["d"], "", f"stern_{n}"))
    ZAHLEN.update(qi_unterschied_stern_min=min(st_unt), qi_unterschied_stern_max=max(st_unt))
    sag(f"  Vergleichssterne, jeder gegen die anderen sieben: {min(st_unt):+.2f} bis {max(st_unt):+.2f} %")
    ZAHLEN["qi_verschiebung"] = (a_frueh - a_bezug) * ZAHLEN["qi_unterschied_k"]
    ZAHLEN["qi_verschiebung_fehler"] = (a_frueh - a_bezug) * ZAHLEN["qi_unterschied_k_fehler"]
    sag(f"  Die ungleiche Mischung ({100 * (a_frueh - a_bezug):.0f} Prozentpunkte) verschiebt die Senkung damit um "
        f"{-ZAHLEN['qi_verschiebung']:+.2f} +- {ZAHLEN['qi_verschiebung_fehler']:.2f} Prozentpunkte")

    sag("  Nur Aufnahmen mit qi_fact = 1 (Bezugswerte, Nullpunkt und Besuchswerte neu aus diesen Aufnahmen):")
    scharf = kette(pro_k, pro_stern, "q1k", "Kandidat", qi == 1.0)
    scharf_b = kette(pro_b, pro_stern, "q1b", "Begleiter", qi == 1.0)
    scharf_s = kette(summe_pro, pro_stern, "q1s", "Summe", qi == 1.0)
    s1, d1, r1 = scharf["s"], scharf["drei"], scharf["ref"]
    ZAHLEN.update(q1k_bezug_ueber_frueh_min=int((s1[r1] > s1[d1].min()).sum()),
                  q1_aufnahmen_frueh=", ".join(str(int(((qi == 1.0) & (kk.besuch == f) & scharf["d"].notna()).sum())) for f in fruehe))
    sag(f"    Aufnahmen in den fruehen Besuchen: {ZAHLEN['q1_aufnahmen_frueh']}; Bezugsbesuche ueber dem kleinsten fruehen Besuch: "
        f"{ZAHLEN['q1k_bezug_ueber_frueh_min']} (groesster {s1[r1].max():+.2f} %, kleinster frueher {s1[d1].min():+.2f} %)")
    teile = []
    for i in range(int(d1.sum())):
        m = d1.copy()
        m[np.where(d1)[0][i]] = False
        teile.append(float(s1[m].mean()))
    ZAHLEN.update(q1k_ohne_besuch_min=min(teile), q1k_ohne_besuch_max=max(teile))
    sag("    ohne je einen fruehen Besuch: " + ", ".join(f"{a:+.2f}" for a in teile) + " %")
    for kennung, name, erg in (("pk", "alle Aufnahmen, Kandidat", alle), ("q1k", "nur qi_fact = 1, Kandidat", scharf), ("q1s", "nur qi_fact = 1, Summe", scharf_s)):
        steig, sf, g, gf = gegen_gerade(v, erg["s"], erg["drei"], erg["ref"])
        ZAHLEN.update({f"{kennung}_trend": steig, f"{kennung}_trend_fehler": sf, f"{kennung}_gegen_gerade": g, f"{kennung}_gegen_gerade_fehler": gf,
                       f"{kennung}_gegen_gerade_sigma": g / gf})
        sag(f"    Gerade durch die Bezugsbesuche, {name}: Steigung {steig:+.3f} +- {sf:.3f} % je Jahr; fruehe Besuche gegen die verlaengerte "
            f"Gerade {g:+.2f} +- {gf:.2f} % ({g / gf:.1f})")
    unscharf = kette(pro_k, pro_stern, "q5k", "nur qi_fact = 0,5, Kandidat", qi == 0.5)
    ZAHLEN["q5_aufnahmen_frueh"] = ", ".join(str(int(((qi == 0.5) & (kk.besuch == f) & unscharf["d"].notna()).sum())) for f in fruehe)
    sag(f"    (unscharfe Aufnahmen in den fruehen Besuchen: {ZAHLEN['q5_aufnahmen_frueh']})")

    g = pd.read_csv(f"{ERG}/begleiter_kandidat13.csv")
    bezug_g = float(np.nanmedian(g[g.zeit >= ERHOLT].g))
    v["s_g"] = np.where((v.zeit >= g.zeit.min()) & (v.zeit <= g.zeit.max()), np.interp(v.zeit, g.zeit.values, bezug_g - g.g.values), np.nan)
    for kennung, name, erg in (("pk", "alle Aufnahmen", alle), ("q1k", "nur qi_fact = 1", scharf)):
        s_ = erg["s"]
        innen = ((v.zeit < ERHOLT) & np.isfinite(v.s_g) & np.isfinite(s_)).values
        assert innen.sum() == 3
        for rk, rausch in (("", ZAHLEN[f"{kennung}_rausch"]), ("_gew", ZAHLEN[f"{kennung}_rausch_gew"])):
            kq, e, _ = gerade(s_[innen].values, v.s_g[innen].values, rausch)
            m = innen.copy()
            m[np.where(innen)[0][0]] = False
            k1, e1, _ = gerade(s_[m].values, v.s_g[m].values, rausch)
            ZAHLEN.update({f"{kennung}_wg{rk}": kq, f"{kennung}_wg{rk}_fehler": e, f"{kennung}_wg{rk}_abstand": (1 - kq) / e, f"{kennung}_wg{rk}_ohne": k1,
                           f"{kennung}_wg{rk}_ohne_fehler": e1, f"{kennung}_wg{rk}_ohne_abstand": (1 - k1) / e1})
        sag(f"  Verhaeltnis W2/G, {name}: {ZAHLEN[f'{kennung}_wg']:.2f} +- {ZAHLEN[f'{kennung}_wg_fehler']:.2f} (gewoehnlich +- "
            f"{ZAHLEN[f'{kennung}_wg_gew_fehler']:.2f}); ohne Januar 2015 {ZAHLEN[f'{kennung}_wg_ohne']:.2f} +- {ZAHLEN[f'{kennung}_wg_ohne_fehler']:.2f} "
            f"({ZAHLEN[f'{kennung}_wg_ohne_abstand']:.1f} Fehler von 1; gewoehnlich +- {ZAHLEN[f'{kennung}_wg_gew_ohne_fehler']:.2f}, "
            f"{ZAHLEN[f'{kennung}_wg_gew_ohne_abstand']:.1f})")

    # ------------------------------------------------- 4. Blenden statt Profilanpassung
    sag(f"\nTEIL 4: Blenden statt Profilanpassung (Messungen mit Kennzeichen ueber {KENNZEICHEN_MAX} entfallen)")

    def blende(t, i, grenze=KENNZEICHEN_MAX):
        return t[f"w2mag_{i}"].where((t[f"w2flg_{i}"] <= grenze) & t[f"w2sigm_{i}"].notna())

    zeilen = []
    for i in range(1, 9):
        ap_stern = {n: blende(S[n], i) for n in namen}
        licht_stern = float(np.median([np.nanmedian(10 ** (-0.4 * (ap_stern[n] - pro_stern[n]))) for n in namen]))
        for kennung, name, T in (("k", "Kandidat", K), ("b", "Begleiter", B)):
            ap = blende(T, i)
            kz = T[f"w2flg_{i}"]
            licht_paar = float(np.nanmedian(10 ** (-0.4 * (ap - summe_pro))[im_bezug]))
            eigen = anteil if kennung == "k" else 1 - anteil            # Anteil des Sterns in der Mitte am Licht des Paars
            mitte_anteil = min(1.0, eigen * licht_stern / licht_paar)   # sein Anteil am Licht in der Blende
            kand_anteil = mitte_anteil if kennung == "k" else 1 - mitte_anteil
            ken = f"ap{i}{kennung}"
            erg = kette(ap, ap_stern, ken, f"Blende {i} ({HALBMESSER[i - 1]:.2f} Bogensekunden) um den {name}en")
            steig, sf, gg, gf = gegen_gerade(v, erg["s"], erg["drei"], erg["ref"])
            senk, var = [], 0.0
            x = erg["reihe"]
            for jz in (True, False):
                r_, f_ = erg["ref"] & (v.januar.values == jz), erg["drei"] & (v.januar.values == jz)
                rausch = float(prozent(vs.streu(x[r_])))
                senk += [float(a) for a in prozent(x[f_] - np.median(x[r_]))]
                var += f_.sum() * rausch ** 2 + f_.sum() ** 2 * 1.57 * rausch ** 2 / r_.sum()
            innerhalb = erg["d"] - erg["d"].groupby(kk.besuch).transform("median")
            streu_aufnahme = float(prozent(vs.streu(innerhalb[im_bezug])))
            kz_stern = pd.concat([S[n][f"w2flg_{i}"].reindex(S[n].index.intersection(kk.index)) for n in namen])
            ZAHLEN.update({f"{ken}_licht_paar": licht_paar, f"{ken}_licht_stern": licht_stern, f"{ken}_kand_anteil": kand_anteil,
                           f"{ken}_erwartet": kand_anteil * ZAHLEN["pk_mittel"], f"{ken}_entfallen": float(((kz > KENNZEICHEN_MAX) | ap.isna()).mean()),
                           f"{ken}_entfallen_frueh": float(((kz > KENNZEICHEN_MAX) | ap.isna())[frueh].mean()),
                           f"{ken}_kennzeichen1": float((kz.fillna(0).astype(int) & 1 > 0).mean()),
                           f"{ken}_kennzeichen2": float((kz.fillna(0).astype(int) & 2 > 0).mean()),
                           f"{ken}_stern_kennzeichen1": float((kz_stern.fillna(0).astype(int) & 1 > 0).mean()),
                           f"{ken}_stern_kennzeichen2": float((kz_stern.fillna(0).astype(int) & 2 > 0).mean()),
                           f"{ken}_stern_entfallen": float((kz_stern.fillna(99) > KENNZEICHEN_MAX).mean()),
                           f"{ken}_streu_aufnahme": streu_aufnahme,
                           f"{ken}_gegen_gerade": gg, f"{ken}_gegen_gerade_fehler": gf, f"{ken}_jz_mittel": float(np.mean(senk)),
                           f"{ken}_jz_fehler": float(np.sqrt(var) / len(senk))})
            sag(f"    Anteil am Licht des Paars {100 * licht_paar:.0f} % (einzelne Sterne: {100 * licht_stern:.0f} % ihres Lichts); erwartet, wenn nur der "
                f"Kandidat um {ZAHLEN['pk_mittel']:.2f} % dunkler ist: {ZAHLEN[f'{ken}_erwartet']:.2f} %; entfallene Messungen "
                f"{100 * ZAHLEN[f'{ken}_entfallen']:.1f} % (frueh {100 * ZAHLEN[f'{ken}_entfallen_frueh']:.1f} %), mit schlechten Bildpunkten "
                f"{100 * ZAHLEN[f'{ken}_kennzeichen2']:.0f} % und mit einer weiteren Quelle in der Blende {100 * ZAHLEN[f'{ken}_kennzeichen1']:.0f} % "
                f"(Vergleichssterne: {100 * ZAHLEN[f'{ken}_stern_kennzeichen2']:.0f} % und {100 * ZAHLEN[f'{ken}_stern_kennzeichen1']:.0f} %, entfallen "
                f"{100 * ZAHLEN[f'{ken}_stern_entfallen']:.1f} %); Streuung einer Aufnahme innerhalb der Bezugsbesuche {streu_aufnahme:.1f} %; "
                f"gleiche Jahreszeit {np.mean(senk):+.2f} +- {np.sqrt(var) / len(senk):.2f} %; gegen eine Gerade {gg:+.2f} +- {gf:.2f} %")
            v[f"{ken}"] = erg["s"]
            zeile = {"blende": i, "halbmesser": HALBMESSER[i - 1], "mitte": name, "licht_paar": licht_paar, "erwartet": ZAHLEN[f"{ken}_erwartet"]}
            zeile.update({a: ZAHLEN[f"{ken}_{a}"] for a in ("mittel", "fehler", "sigma", "fehler_gew", "sigma_gew", "besuch1", "besuch2", "besuch3",
                                                         "gruppen_groesser", "gruppen", "jz_mittel", "jz_fehler", "gegen_gerade", "gegen_gerade_fehler")})
            if i in GROSS:
                selbst, ohne = selbst_und_ohne(ap, ap_stern, ken)
                zeile.update({a: ZAHLEN[f"{ken}_{a}"] for a in ("selbst_min", "selbst_max", "selbst_std", "ohne_min", "ohne_max", "ohne_sigma_min",
                                                             "ohne_sigma_gew_min", "ohne_gruppen_max")})
                sag(f"    die Vergleichssterne selbst, jeder gegen die anderen sieben: " + ", ".join(f"{a:+.2f}" for a in selbst)
                    + f" % (Standardabweichung {ZAHLEN[f'{ken}_selbst_std']:.2f}); ohne je einen Vergleichsstern {ZAHLEN[f'{ken}_ohne_min']:+.2f} bis "
                    f"{ZAHLEN[f'{ken}_ohne_max']:+.2f} % (mindestens {ZAHLEN[f'{ken}_ohne_sigma_min']:.1f} robust, {ZAHLEN[f'{ken}_ohne_sigma_gew_min']:.1f} "
                    f"gewoehnlich; hoechstens {ZAHLEN[f'{ken}_ohne_gruppen_max']} Dreiergruppen erreichen den Wert)")
            zeilen.append(zeile)
    tabelle = pd.DataFrame(zeilen)
    gr = tabelle[tabelle.blende.isin(GROSS)]
    ZAHLEN.update(ap_gross_min=float(gr.mittel.min()), ap_gross_max=float(gr.mittel.max()), ap_gross_fehler_min=float(min(gr.fehler.min(), gr.fehler_gew.min())),
                  ap_gross_fehler_max=float(max(gr.fehler.max(), gr.fehler_gew.max())), ap_gross_sigma_min=float(min(gr.sigma.min(), gr.sigma_gew.min())),
                  ap_gross_sigma_max=float(max(gr.sigma.max(), gr.sigma_gew.max())), ap_gross_sigma_gew_max=float(gr.sigma_gew.max()),
                  ap_gross_licht_min=float(gr.licht_paar.min()), ap_gross_licht_max=float(gr.licht_paar.max()),
                  ap_gross_erwartet_min=float(gr.erwartet.min()), ap_gross_erwartet_max=float(gr.erwartet.max()),
                  ap_gross_selbst_min=float(gr.selbst_min.min()), ap_gross_selbst_max=float(gr.selbst_max.max()),
                  ap_gross_selbst_std_min=float(gr.selbst_std.min()), ap_gross_selbst_std_max=float(gr.selbst_std.max()),
                  ap_gross_ohne_min=float(gr.ohne_min.min()), ap_gross_ohne_max=float(gr.ohne_max.max()),
                  ap_gross_ohne_sigma_min=float(min(gr.ohne_sigma_min.min(), gr.ohne_sigma_gew_min.min())),
                  ap_gross_gruppen_min=int(gr.gruppen_groesser.min()), ap_gross_gruppen_max=int(gr.gruppen_groesser.max()),
                  ap_gross_ohne_gruppen_max=int(gr.ohne_gruppen_max.max()), ap_gross_jz_min=float(gr.jz_mittel.min()), ap_gross_jz_max=float(gr.jz_mittel.max()),
                  ap_gross_gerade_min=float(gr.gegen_gerade.min()), ap_gross_gerade_max=float(gr.gegen_gerade.max()),
                  ap_gross_gerade_fehler_min=float(gr.gegen_gerade_fehler.min()), ap_gross_gerade_fehler_max=float(gr.gegen_gerade_fehler.max()))
    sag(f"\n  Zusammen, die drei grossen Blenden um beide Sterne: Paar {ZAHLEN['ap_gross_min']:+.2f} bis {ZAHLEN['ap_gross_max']:+.2f} % dunkler "
        f"(Fehler {ZAHLEN['ap_gross_fehler_min']:.2f} bis {ZAHLEN['ap_gross_fehler_max']:.2f}; {ZAHLEN['ap_gross_sigma_min']:.1f} bis "
        f"{ZAHLEN['ap_gross_sigma_max']:.1f} Fehler von null, mit der gewoehnlichen Streuung hoechstens {ZAHLEN['ap_gross_sigma_gew_max']:.1f}); "
        f"Anteil am Licht des Paars {100 * ZAHLEN['ap_gross_licht_min']:.0f} bis {100 * ZAHLEN['ap_gross_licht_max']:.0f} %; erwartet "
        f"{ZAHLEN['ap_gross_erwartet_min']:.2f} bis {ZAHLEN['ap_gross_erwartet_max']:.2f} %; {ZAHLEN['ap_gross_gruppen_min']} bis "
        f"{ZAHLEN['ap_gross_gruppen_max']} von 680 Dreiergruppen erreichen den Wert; Vergleichssterne selbst {ZAHLEN['ap_gross_selbst_min']:+.2f} bis "
        f"{ZAHLEN['ap_gross_selbst_max']:+.2f} %; ohne je einen Vergleichsstern {ZAHLEN['ap_gross_ohne_min']:+.2f} bis {ZAHLEN['ap_gross_ohne_max']:+.2f} % "
        f"(mindestens {ZAHLEN['ap_gross_ohne_sigma_min']:.1f} Fehler); gleiche Jahreszeit {ZAHLEN['ap_gross_jz_min']:+.2f} bis "
        f"{ZAHLEN['ap_gross_jz_max']:+.2f} %; gegen eine Gerade {ZAHLEN['ap_gross_gerade_min']:+.2f} bis {ZAHLEN['ap_gross_gerade_max']:+.2f} % "
        f"(Fehler {ZAHLEN['ap_gross_gerade_fehler_min']:.2f} bis {ZAHLEN['ap_gross_gerade_fehler_max']:.2f})")

    sag("  Kleine Blenden, die beiden Sterne getrennt: Unterschied der Blenden um Kandidat und Begleiter in derselben Aufnahme (ohne Vergleichssterne)")
    for i in (1, 2):
        d = 1000 * (blende(K, i) - blende(B, i))
        reihe = vs.je_besuch(d.values, kk.besuch.values).reindex(v.index)
        vs.senkung(v, reihe, f"Blende {i} ({HALBMESSER[i - 1]:.2f}), Kandidat minus Begleiter", f"ap{i}diff")
        je_jz = []
        for jz in (True, False):
            r_, f_ = ref & (v.januar.values == jz), drei & (v.januar.values == jz)
            je_jz += [float(a) for a in prozent(reihe[f_] - np.median(reihe[r_]))]
        ZAHLEN[f"ap{i}diff_jz_mittel"] = float(np.mean(je_jz))
        sag(f"    nur gegen Bezugsbesuche derselben Jahreszeit: " + ", ".join(f"{a:+.2f}" for a in je_jz) + f" %, Mittel {np.mean(je_jz):+.2f} %")

    # ------------------------------------------------- 5. Blende gegen Profilanpassung bei den Vergleichssternen
    sag("\nTEIL 5: Blende gegen Profilanpassung bei den Vergleichssternen selbst (Nullpunkt aus der Blende minus Nullpunkt aus der Profilanpassung)")
    for i in GROSS:
        erg = kette(blende(K, i), {n: blende(S[n], i) for n in namen}, f"tmp_ap{i}", "", None, None, False)
        unter = erg["z"] - alle["z"]
        reihe = vs.je_besuch(unter.values, kk.besuch.values).reindex(v.index)
        vs.senkung(v, reihe, f"Blende {i} ({HALBMESSER[i - 1]:.2f}), Vergleichssterne: Blende minus Profilanpassung", f"ap{i}_gegen_pro")
        je_stern = []
        for n in namen:                                    # zweite Rechenweise: Median je Besuch und Stern, dann Mittel ueber die Sterne
            un = (1000 * (blende(S[n], i) - S[n].w2mpro)).reindex(kk.index)
            jb = vs.je_besuch(un.values, kk.besuch.values).reindex(v.index)
            je_stern.append((jb - np.nanmedian(jb.values[ref])).values)
        mitt = prozent(np.nanmean(np.array(je_stern), axis=0))
        ZAHLEN.update({f"ap{i}_gegen_pro_stern_mittel": float(mitt[drei].mean()), f"ap{i}_gegen_pro_stern_streu": float(np.std(mitt[ref], ddof=1)),
                       f"ap{i}_gegen_pro_stern_min": float(mitt[drei].min()), f"ap{i}_gegen_pro_stern_max": float(mitt[drei].max())})
        sag(f"    zweite Rechenweise (Median je Besuch und Stern, Mittel ueber die acht): fruehe Besuche " + ", ".join(f"{a:+.2f}" for a in mitt[drei])
            + f" %, Mittel {mitt[drei].mean():+.2f} %; Bezugsbesuche {mitt[ref].min():+.2f} bis {mitt[ref].max():+.2f} %, Standardabweichung "
            f"{np.std(mitt[ref], ddof=1):.2f} %")
    ZAHLEN.update(ap_gegen_pro_mittel_min=min(ZAHLEN[f"ap{i}_gegen_pro_{a}mittel"] for i in GROSS for a in ("", "stern_")),
                  ap_gegen_pro_mittel_max=max(ZAHLEN[f"ap{i}_gegen_pro_{a}mittel"] for i in GROSS for a in ("", "stern_")),
                  ap_gegen_pro_sigma_min=min(abs(ZAHLEN[f"ap{i}_gegen_pro_{a}"]) for i in GROSS for a in ("sigma", "sigma_gew")),
                  ap_gegen_pro_sigma_max=max(abs(ZAHLEN[f"ap{i}_gegen_pro_{a}"]) for i in GROSS for a in ("sigma", "sigma_gew")))
    ZAHLEN.update(ap_gegen_pro_min=min(ZAHLEN[f"ap{i}_gegen_pro_besuch{j}"] for i in GROSS for j in (1, 2, 3)),
                  ap_gegen_pro_max=max(ZAHLEN[f"ap{i}_gegen_pro_besuch{j}"] for i in GROSS for j in (1, 2, 3)),
                  ap_gegen_pro_rausch_max=max(ZAHLEN[f"ap{i}_gegen_pro_rausch_gew"] for i in GROSS))
    sag(f"  Zusammen: In den drei fruehen Besuchen weichen Blende und Profilanpassung bei den Vergleichssternen um {ZAHLEN['ap_gegen_pro_min']:+.2f} bis "
        f"{ZAHLEN['ap_gegen_pro_max']:+.2f} % voneinander ab (negativ: in der Blende heller); von Besuch zu Besuch streut der Unterschied im "
        f"Bezugszeitraum um hoechstens {ZAHLEN['ap_gegen_pro_rausch_max']:.2f} %; Mittel der drei fruehen Besuche je nach Blende und Rechenweise "
        f"{ZAHLEN['ap_gegen_pro_mittel_min']:+.2f} bis {ZAHLEN['ap_gegen_pro_mittel_max']:+.2f} % ({ZAHLEN['ap_gegen_pro_sigma_min']:.1f} bis "
        f"{ZAHLEN['ap_gegen_pro_sigma_max']:.1f} Fehler in der ersten Rechenweise)")

    # ------------------------------------------------- 6. Guete der Profilanpassung
    sag("\nTEIL 6: Guete der Profilanpassung (reduziertes Chi-Quadrat der Anpassung, w2rchi2)")
    lchi = np.log10(K.w2rchi2.where(K.w2rchi2 > 0))

    def gleichlauf(d, lc, maske):
        """Gleichlauf zwischen der Abweichung einer Aufnahme vom Median ihres Besuchs und dem Logarithmus des Chi-Quadrat."""
        res = d - d.groupby(kk.besuch).transform("median")
        gut = maske & res.notna() & lc.notna()
        steig = np.polyfit(lc[gut], res[gut], 1)[0]
        return float(np.corrcoef(res[gut], lc[gut])[0, 1]), int(gut.sum()), float(steig)

    for kennung, name, maske in (("bezug", "Bezugsbesuche", im_bezug), ("frueh", "fruehe Besuche", frueh)):
        r_, n_, st_ = gleichlauf(alle["d"], lchi, maske)
        ZAHLEN.update({f"chi_gleichlauf_{kennung}": r_, f"chi_gleichlauf_{kennung}_n": n_, f"chi_steigung_{kennung}": st_})
        sag(f"  Kandidat, {name}: Gleichlauf {r_:+.2f} ueber {n_} Aufnahmen (Steigung {st_:+.0f} Tausendstel Groessenklassen je Faktor zehn im Chi-Quadrat; "
            f"negativ: schlechtere Anpassung, hellerer Stern)")
    gl_stern = []
    for n in namen:
        andere = [a for a in namen if a != n]
        r_ = kette(pro_stern[n], pro_stern, f"tmp_chi_{n}", "", None, andere, False)
        gl_stern.append(gleichlauf(r_["d"], np.log10(S[n].w2rchi2.where(S[n].w2rchi2 > 0)).reindex(kk.index), im_bezug)[0])
    gl_ap = {i: gleichlauf(kette(blende(K, i), {n: blende(S[n], i) for n in namen}, f"tmp_chiap{i}", "", None, None, False)["d"], lchi, im_bezug)[0] for i in (1, 8)}
    ZAHLEN.update(chi_gleichlauf_stern_min=min(gl_stern), chi_gleichlauf_stern_max=max(gl_stern), chi_gleichlauf_ap1=gl_ap[1], chi_gleichlauf_ap8=gl_ap[8])
    sag(f"  Vergleichssterne (jeder gegen die anderen sieben), Bezugsbesuche: Gleichlauf {min(gl_stern):+.2f} bis {max(gl_stern):+.2f}; Kandidat in den "
        f"Blenden 1 und 8 gegen das Chi-Quadrat seiner Profilanpassung: {gl_ap[1]:+.2f} und {gl_ap[8]:+.2f}")
    chi_k = K.w2rchi2.where(mit_z)
    med_alle = float(chi_k.median())
    med_besuch = chi_k.groupby(kk.besuch).transform("median")
    for art, name, grenze in (("alle", f"am Median aller Aufnahmen ({med_alle:.2f})", med_alle), ("besuch", "je Besuch an dessen Median", med_besuch)):
        kette(pro_k, pro_stern, f"chi_{art}_gut", f"besser angepasste Haelfte, Teilung {name}", chi_k <= grenze)
        kette(pro_k, pro_stern, f"chi_{art}_schlecht", f"schlechter angepasste Haelfte, Teilung {name}", chi_k > grenze)
        unt = ZAHLEN[f"chi_{art}_schlecht_mittel"] - ZAHLEN[f"chi_{art}_gut_mittel"]
        f_rob = float(np.hypot(ZAHLEN[f"chi_{art}_schlecht_fehler"], ZAHLEN[f"chi_{art}_gut_fehler"]))
        f_gew = float(np.hypot(ZAHLEN[f"chi_{art}_schlecht_fehler_gew"], ZAHLEN[f"chi_{art}_gut_fehler_gew"]))
        nfr = [", ".join(str(int((m_ & (kk.besuch == f) & alle["d"].notna()).sum())) for f in fruehe) for m_ in (chi_k <= grenze, chi_k > grenze)]
        ZAHLEN.update({f"chi_{art}_unterschied": unt, f"chi_{art}_unterschied_fehler": f_rob, f"chi_{art}_unterschied_fehler_gew": f_gew,
                       f"chi_{art}_unterschied_sigma": unt / f_rob, f"chi_{art}_unterschied_sigma_gew": unt / f_gew})
        sag(f"    Unterschied schlechter minus besser: {unt:+.2f} +- {f_rob:.2f} % ({unt / f_rob:.1f}; gewoehnlich +- {f_gew:.2f}, {unt / f_gew:.1f}); "
            f"Aufnahmen in den fruehen Besuchen: besser {nfr[0]}, schlechter {nfr[1]}")
    kette(summe_pro, pro_stern, "chi_alle_gut_s", "Summe, besser angepasste Haelfte (Teilung am Median aller Aufnahmen)", chi_k <= med_alle)
    kette(summe_pro, pro_stern, "chi_alle_schlecht_s", "Summe, schlechter angepasste Haelfte", chi_k > med_alle)
    for kennung, name, mag in (("b", "Begleiter", pro_b), ("s", "Summe", summe_pro)):
        r_, n_, st_ = gleichlauf(1000 * mag - alle["z"], lchi, im_bezug)
        ZAHLEN.update({f"chi_gleichlauf_{kennung}_bezug": r_, f"chi_steigung_{kennung}_bezug": st_})
        sag(f"  {name}, Bezugsbesuche, gegen das Chi-Quadrat der Anpassung des Kandidaten: Gleichlauf {r_:+.2f} (Steigung {st_:+.0f} Tausendstel "
            f"Groessenklassen je Faktor zehn)")
    # Chi-Quadrat frueh und im Bezug; die Beziehung aus dem Bezugszeitraum auf alle Aufnahmen angewandt
    lmed_frueh, lmed_bezug = float(lchi[frueh & mit_z].median()), float(lchi[im_bezug & mit_z].median())
    ZAHLEN.update(chi_median_frueh=10 ** lmed_frueh, chi_median_bezug=10 ** lmed_bezug)
    for kennung, name, mag in (("k", "Kandidat", pro_k), ("s", "Summe", summe_pro)):
        steig = ZAHLEN["chi_steigung_bezug"] if kennung == "k" else ZAHLEN["chi_steigung_s_bezug"]
        ber = kette(mag - steig / 1000 * (lchi - lmed_bezug), pro_stern, f"chi_ber_{kennung}", f"{name}, auf gleiches Chi-Quadrat umgerechnet "
                    f"(Steigung des Bezugszeitraums, {steig:+.0f})")
    sag(f"    (Median des Chi-Quadrat: fruehe Aufnahmen {10 ** lmed_frueh:.2f}, Bezugsaufnahmen {10 ** lmed_bezug:.2f})")
    # dieselbe Teilung fuer die Blenden: Sie kennen keine Anpassung
    for i in GROSS:
        for kennung, name, T in (("k", "Kandidat", K), ("b", "Begleiter", B)):
            for art, maske in (("gut", chi_k <= med_alle), ("schlecht", chi_k > med_alle)):
                kette(blende(T, i), {n: blende(S[n], i) for n in namen}, f"chi_ap{i}{kennung}_{art}", "", maske, None, False)
            sag(f"  Blende {i} um den {name}en, Teilung am Median aller Aufnahmen: besser angepasste Haelfte "
                f"{ZAHLEN[f'chi_ap{i}{kennung}_gut_mittel']:+.2f} +- {ZAHLEN[f'chi_ap{i}{kennung}_gut_fehler']:.2f} % (gewoehnlich +- "
                f"{ZAHLEN[f'chi_ap{i}{kennung}_gut_fehler_gew']:.2f}), schlechter angepasste {ZAHLEN[f'chi_ap{i}{kennung}_schlecht_mittel']:+.2f} +- "
                f"{ZAHLEN[f'chi_ap{i}{kennung}_schlecht_fehler']:.2f} % (+- {ZAHLEN[f'chi_ap{i}{kennung}_schlecht_fehler_gew']:.2f})")
    ZAHLEN.update(chi_ap_gut_min=min(ZAHLEN[f"chi_ap{i}{a}_gut_mittel"] for i in GROSS for a in "kb"),
                  chi_ap_gut_max=max(ZAHLEN[f"chi_ap{i}{a}_gut_mittel"] for i in GROSS for a in "kb"),
                  chi_ap_schlecht_min=min(ZAHLEN[f"chi_ap{i}{a}_schlecht_mittel"] for i in GROSS for a in "kb"),
                  chi_ap_schlecht_max=max(ZAHLEN[f"chi_ap{i}{a}_schlecht_mittel"] for i in GROSS for a in "kb"))
    ZAHLEN.update(chi_unterschied_sigma_min=min(abs(ZAHLEN[f"chi_{a}_unterschied_{b}"]) for a in ("alle", "besuch") for b in ("sigma", "sigma_gew")),
                  chi_unterschied_sigma_max=max(abs(ZAHLEN[f"chi_{a}_unterschied_{b}"]) for a in ("alle", "besuch") for b in ("sigma", "sigma_gew")))

    # Welche Aufnahmen tragen den Gleichlauf? Misslungene Anpassungen, und was ohne sie bleibt.
    sag("\n  Misslungene Anpassungen: Kandidat ohne den Begleiter angepasst (nb = 1) oder sehr grosses Chi-Quadrat")
    rest_k = alle["d"] - alle["d"].groupby(kk.besuch).transform("median")
    rest_s = (1000 * summe_pro - alle["z"])
    rest_s = rest_s - rest_s.groupby(kk.besuch).transform("median")
    for kennung, name, maske in (("bezug", "Bezugsbesuche", im_bezug), ("frueh", "fruehe Besuche", frueh)):
        g = maske & rest_k.notna() & lchi.notna()
        allein = g & (K.nb == 1)
        rang = float(spearmanr(lchi[g], rest_k[g])[0])
        ts = theilslopes(rest_k[g].values, lchi[g].values)
        gs = g & rest_s.notna()
        ts_s = theilslopes(rest_s[gs].values, lchi[gs].values)
        ohne_allein, bis20 = g & ~allein, g & (K.w2rchi2 <= 20)
        r_ohne = float(np.corrcoef(lchi[ohne_allein], rest_k[ohne_allein])[0, 1])
        r_20 = float(np.corrcoef(lchi[bis20], rest_k[bis20])[0, 1])
        ZAHLEN.update({f"chi_allein_{kennung}": int(allein.sum()), f"chi_rang_{kennung}": rang, f"chi_theilsen_{kennung}": float(ts[0]),
                       f"chi_theilsen_{kennung}_lo": float(ts[2]), f"chi_theilsen_{kennung}_hi": float(ts[3]),
                       f"chi_theilsen_s_{kennung}": float(ts_s[0]), f"chi_theilsen_s_{kennung}_lo": float(ts_s[2]), f"chi_theilsen_s_{kennung}_hi": float(ts_s[3]),
                       f"chi_gleichlauf_ohne_allein_{kennung}": r_ohne, f"chi_gleichlauf_bis20_{kennung}": r_20})
        for gr in CHI_GRENZEN:
            ZAHLEN[f"chi_ueber{gr}_{kennung}"] = int((g & (K.w2rchi2 > gr)).sum())
        text = f"  {name}: {int(allein.sum())} von {int(g.sum())} Aufnahmen ohne den Begleiter angepasst"
        if allein.any():
            ZAHLEN.update({f"chi_allein_{kennung}_chi_min": float(K.w2rchi2[allein].min()), f"chi_allein_{kennung}_chi_max": float(K.w2rchi2[allein].max()),
                           f"chi_allein_{kennung}_abw_min": float(-rest_k[allein].max()), f"chi_allein_{kennung}_abw_max": float(-rest_k[allein].min()),
                           f"chi_allein_{kennung}_abw_mittel": float(-rest_k[allein].mean())})
            text += (f" (Chi-Quadrat {K.w2rchi2[allein].min():.0f} bis {K.w2rchi2[allein].max():.0f}; der Kandidat ist dort {-rest_k[allein].max():.0f} bis "
                     f"{-rest_k[allein].min():.0f} Tausendstel Groessenklassen heller als der Median seines Besuchs)")
        sag(text + f"; Chi-Quadrat ueber {'/'.join(str(a) for a in CHI_GRENZEN)}: "
            + "/".join(str(ZAHLEN[f"chi_ueber{gr}_{kennung}"]) for gr in CHI_GRENZEN) + f" Aufnahmen; Abweichung ueber 100 Tausendstel: "
            f"{int((g & (rest_k.abs() > 100)).sum())}")
        sag(f"    Gleichlauf aller {ZAHLEN[f'chi_gleichlauf_{kennung}']:+.2f}, ohne die allein angepassten {r_ohne:+.2f}, ohne Chi-Quadrat ueber 20 {r_20:+.2f}; "
            f"Rangkorrelation aller {rang:+.2f}; Steigung nach Theil und Sen {ts[0]:+.0f} ({ts[2]:+.0f} bis {ts[3]:+.0f}) Tausendstel je Faktor zehn, "
            f"Summe {ts_s[0]:+.0f} ({ts_s[2]:+.0f} bis {ts_s[3]:+.0f})")
    sag("  Die gewoehnliche Ausgleichsgerade oben (und die Umrechnung auf gleiches Chi-Quadrat mit ihr) ist also von wenigen misslungenen Anpassungen bestimmt.")
    for gr in CHI_GRENZEN:
        kette(pro_k, pro_stern, f"chi_ohne{gr}_k", f"Kandidat ohne Aufnahmen mit Chi-Quadrat ueber {gr}", chi_k <= gr)
        kette(summe_pro, pro_stern, f"chi_ohne{gr}_s", f"Summe ohne Aufnahmen mit Chi-Quadrat ueber {gr}", chi_k <= gr)
    for kennung in "ks":
        for art in ("mittel", "fehler", "fehler_gew", "sigma", "sigma_gew"):
            werte = [ZAHLEN[f"chi_ohne{gr}_{kennung}_{art}"] for gr in CHI_GRENZEN]
            ZAHLEN.update({f"chi_ohne_{kennung}_{art}_min": min(werte), f"chi_ohne_{kennung}_{art}_max": max(werte)})
    med10 = float(chi_k[chi_k <= CHI_MISSLUNGEN].median())
    ZAHLEN["chi_ohne10_median"] = med10
    for kennung, name, mag in (("k", "Kandidat", pro_k), ("s", "Summe", summe_pro)):
        kette(mag, pro_stern, f"chi_ohne10_gut_{kennung}", f"{name}, ohne Chi-Quadrat ueber {CHI_MISSLUNGEN}, besser angepasste Haelfte (bis {med10:.2f})",
              chi_k <= med10)
        kette(mag, pro_stern, f"chi_ohne10_schlecht_{kennung}", f"{name}, ohne Chi-Quadrat ueber {CHI_MISSLUNGEN}, schlechter angepasste Haelfte",
              (chi_k > med10) & (chi_k <= CHI_MISSLUNGEN))
        unt = ZAHLEN[f"chi_ohne10_schlecht_{kennung}_mittel"] - ZAHLEN[f"chi_ohne10_gut_{kennung}_mittel"]
        f_rob = float(np.hypot(ZAHLEN[f"chi_ohne10_schlecht_{kennung}_fehler"], ZAHLEN[f"chi_ohne10_gut_{kennung}_fehler"]))
        f_gew = float(np.hypot(ZAHLEN[f"chi_ohne10_schlecht_{kennung}_fehler_gew"], ZAHLEN[f"chi_ohne10_gut_{kennung}_fehler_gew"]))
        ZAHLEN.update({f"chi_ohne10_unterschied_{kennung}": unt, f"chi_ohne10_unterschied_{kennung}_sigma": unt / f_rob,
                       f"chi_ohne10_unterschied_{kennung}_sigma_gew": unt / f_gew})
        sag(f"    Unterschied schlechter minus besser: {unt:+.2f} % ({unt / f_rob:.1f} robust, {unt / f_gew:.1f} gewoehnlich)")
    for kennung, name, mag in (("k", "Kandidat", pro_k), ("s", "Summe", summe_pro)):
        steig = ZAHLEN["chi_theilsen_bezug"] if kennung == "k" else ZAHLEN["chi_theilsen_s_bezug"]
        kette(mag - steig / 1000 * (lchi - lmed_bezug), pro_stern, f"chi_ber_ts_{kennung}", f"{name}, auf gleiches Chi-Quadrat umgerechnet mit der "
              f"Steigung nach Theil und Sen ({steig:+.0f})")

    # ------------------------------------------------- 7. Wie fest stehen die Haelften? (siebte Nachpruefung, T-1, T-3, T-4, T-5)
    sag("\nTEIL 7: Summe und Begleiter in allen Teilungen; verschobene Trennlinie; zufaellig gewaehlte Aufnahmen; gleiche Jahreszeit")
    # (a) Summe des Paars und Begleiter in der Teilung je Besuch; was fuer die Summe zu erwarten ist, wenn nur der Kandidat dunkler war
    kette(summe_pro, pro_stern, "chi_besuch_gut_s", "Summe, besser angepasste Haelfte (Teilung je Besuch an dessen Median)", chi_k <= med_besuch)
    kette(summe_pro, pro_stern, "chi_besuch_schlecht_s", "Summe, schlechter angepasste Haelfte (Teilung je Besuch)", chi_k > med_besuch)
    teilungen = {"alle": (chi_k <= med_alle, chi_k > med_alle), "besuch": (chi_k <= med_besuch, chi_k > med_besuch),
                 "ohne10": (chi_k <= med10, (chi_k > med10) & (chi_k <= CHI_MISSLUNGEN))}
    gut_k = {"alle": "chi_alle_gut", "besuch": "chi_besuch_gut", "ohne10": "chi_ohne10_gut_k"}
    gut_s = {"alle": "chi_alle_gut_s", "besuch": "chi_besuch_gut_s", "ohne10": "chi_ohne10_gut_s"}
    schlecht_k = {"alle": "chi_alle_schlecht", "besuch": "chi_besuch_schlecht", "ohne10": "chi_ohne10_schlecht_k"}
    schlecht_s = {"alle": "chi_alle_schlecht_s", "besuch": "chi_besuch_schlecht_s", "ohne10": "chi_ohne10_schlecht_s"}
    for art, (gut_, schlecht_) in teilungen.items():
        kette(pro_b, pro_stern, f"chi_{art}_gut_b", f"Begleiter, besser angepasste Haelfte (Teilung {art})", gut_)
        erw = anteil * ZAHLEN[f"{gut_k[art]}_mittel"]
        ZAHLEN[f"chi_{art}_gut_s_erwartet"] = erw
        gf_ = max(ZAHLEN[f"{gut_s[art]}_fehler"], ZAHLEN[f"{gut_s[art]}_fehler_gew"])
        sag(f"    Teilung {art}: Summe in der besseren Haelfte {ZAHLEN[f'{gut_s[art]}_mittel']:+.2f} +- {gf_:.2f} % (groesserer Fehler; "
            f"{ZAHLEN[f'{gut_s[art]}_mittel'] / gf_:.1f}); erwartet, wenn nur der Kandidat um die {ZAHLEN[f'{gut_k[art]}_mittel']:.2f} % derselben "
            f"Aufnahmen dunkler war: {erw:.2f} %")
    ZAHLEN.update(chi_gut_s_min=min(ZAHLEN[f"{gut_s[a]}_mittel"] for a in teilungen), chi_gut_s_max=max(ZAHLEN[f"{gut_s[a]}_mittel"] for a in teilungen),
                  chi_gut_s_erwartet_min=min(ZAHLEN[f"chi_{a}_gut_s_erwartet"] for a in teilungen),
                  chi_gut_s_erwartet_max=max(ZAHLEN[f"chi_{a}_gut_s_erwartet"] for a in teilungen))

    # (b) dieselbe Kette ohne Ausgabe, fuer viele Auswahlen
    ST = np.column_stack([pro_stern[n].reindex(kk.index).values.astype(float) for n in namen])
    ziel = {"k": pro_k.reindex(kk.index).values.astype(float), "s": summe_pro.reindex(kk.index).values.astype(float)}
    bes, bes_liste, bez_auf = kk.besuch.values, list(v.index), im_bezug.values
    ref_v = np.array([b in bezug_besuche for b in bes_liste])
    fr_v = np.array([b in fruehe for b in bes_liste])
    pos = {b: np.where(bes == b)[0] for b in bes_liste}
    wurzel = lambda n3, nref: np.sqrt(1 / n3 + 1.57 / nref)

    def schnell(ok, mit_fehler=False):
        """Senkung (Prozent) von Kandidat und Summe fuer die Aufnahmen der Maske ok; dieselbe Rechnung wie kette()."""
        aus = {}
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            M = np.where(ok[:, None], ST, np.nan)
            R = 1000 * (M - np.nanmedian(M[bez_auf], axis=0))
            z = np.where(np.isfinite(R).sum(axis=1) >= vs.MIN_STERNE, np.nanmean(R, axis=1), np.nan)
        for w in ziel:
            d = np.where(ok, 1000 * ziel[w] - z, np.nan)
            x = np.full(len(bes_liste), np.nan)
            for i, b in enumerate(bes_liste):
                w_ = d[pos[b]]
                w_ = w_[np.isfinite(w_)]
                if len(w_) >= 3:
                    x[i] = np.median(w_)
            ref, drei = ref_v & np.isfinite(x), fr_v & np.isfinite(x)
            s = prozent(x - np.median(x[ref]))
            aus[w] = float(np.mean(s[drei]))
            if mit_fehler:
                rob, gew = float(prozent(vs.streu(x[ref]))), float(np.std(s[ref], ddof=1))
                aus[w + "_fehler"] = max(rob, gew) * wurzel(drei.sum(), ref.sum())
        return aus

    chi_arr = chi_k.reindex(kk.index).values.astype(float)
    masken = {a: (g_.reindex(kk.index).fillna(False).values.astype(bool), s_.reindex(kk.index).fillna(False).values.astype(bool))
              for a, (g_, s_) in teilungen.items()}
    for art, (g_, s_) in masken.items():                 # die schnelle Rechnung muss kette() wiedergeben
        e_g, e_s = schnell(g_), schnell(s_)
        assert abs(e_g["k"] - ZAHLEN[f"{gut_k[art]}_mittel"]) < 1e-9 and abs(e_g["s"] - ZAHLEN[f"{gut_s[art]}_mittel"]) < 1e-9, art
        assert abs(e_s["k"] - ZAHLEN[f"{schlecht_k[art]}_mittel"]) < 1e-9 and abs(e_s["s"] - ZAHLEN[f"{schlecht_s[art]}_mittel"]) < 1e-9, art

    # (c) Anteil der fruehen und der Bezugsaufnahmen unter dem gemeinsamen Median (T-5)
    g_alle = masken["alle"][0]
    mz = mit_z.values
    ZAHLEN.update(chi_unter_median_frueh=float(g_alle[frueh.values & mz].mean()), chi_unter_median_bezug=float(g_alle[bez_auf & mz].mean()),
                  chi_unter_median_frueh_n=int(g_alle[frueh.values & mz].sum()), chi_unter_median_bezug_n=int(g_alle[bez_auf & mz].sum()),
                  chi_frueh_n=int((frueh.values & mz).sum()), chi_bezug_n=int((bez_auf & mz).sum()))
    sag(f"  Unter dem gemeinsamen Median des Chi-Quadrat ({med_alle:.2f}) liegen {ZAHLEN['chi_unter_median_frueh_n']} von {ZAHLEN['chi_frueh_n']} "
        f"fruehen Aufnahmen ({100 * ZAHLEN['chi_unter_median_frueh']:.0f} %) und {ZAHLEN['chi_unter_median_bezug_n']} von {ZAHLEN['chi_bezug_n']} "
        f"Bezugsaufnahmen ({100 * ZAHLEN['chi_unter_median_bezug']:.0f} %)")

    # (d) die Trennlinie verschoben: eine Linie fuer alle Aufnahmen, und je Besuch am selben Hundertstel seiner Aufnahmen
    zeilen = []
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        for q in range(35, 66):
            e1 = schnell(chi_arr <= np.nanpercentile(chi_arr, q), True)
            linie_b = np.full(len(kk), np.nan)
            for b in bes_liste:
                if np.isfinite(chi_arr[pos[b]]).any():
                    linie_b[pos[b]] = np.nanpercentile(chi_arr[pos[b]], q)
            e2 = schnell(chi_arr <= linie_b, True)
            zeilen.append({"hundertstel": q, "k_alle": e1["k"], "k_alle_fehler": e1["k_fehler"], "s_alle": e1["s"], "s_alle_fehler": e1["s_fehler"],
                           "k_besuch": e2["k"], "k_besuch_fehler": e2["k_fehler"], "s_besuch": e2["s"], "s_besuch_fehler": e2["s_fehler"]})
    linie = pd.DataFrame(zeilen).set_index("hundertstel")
    assert abs(linie.k_alle[50] - ZAHLEN["chi_alle_gut_mittel"]) < 1e-9 and abs(linie.k_besuch[50] - ZAHLEN["chi_besuch_gut_mittel"]) < 1e-9
    for name, von, bis in (("eng", 45, 55), ("weit", 35, 65)):
        teil = linie.loc[von:bis]
        for sp in ("k_alle", "s_alle", "k_besuch", "s_besuch"):
            ZAHLEN.update({f"linie_{name}_{sp}_min": float(teil[sp].min()), f"linie_{name}_{sp}_max": float(teil[sp].max()),
                           f"linie_{name}_{sp}_fehler_min": float(teil[sp + "_fehler"].min()), f"linie_{name}_{sp}_fehler_max": float(teil[sp + "_fehler"].max()),
                           f"linie_{name}_{sp}_sigma_min": float((teil[sp] / teil[sp + "_fehler"]).min())})
        sag(f"  Trennlinie am {von}. bis {bis}. Hundertstel des Chi-Quadrat, besser angepasster Teil: eine Linie fuer alle Aufnahmen Kandidat "
            f"{teil.k_alle.min():.2f} bis {teil.k_alle.max():.2f} %, Summe {teil.s_alle.min():.2f} bis {teil.s_alle.max():.2f} %; je Besuch am selben "
            f"Hundertstel Kandidat {teil.k_besuch.min():.2f} bis {teil.k_besuch.max():.2f} %, Summe {teil.s_besuch.min():.2f} bis {teil.s_besuch.max():.2f} %")
    sag("    eine Linie, 45. bis 55.: Kandidat " + ", ".join(f"{a:.2f}" for a in linie.k_alle.loc[45:55]) + "; Summe "
        + ", ".join(f"{a:.2f}" for a in linie.s_alle.loc[45:55]) + f"; Fehler {linie.k_alle_fehler.loc[45:55].min():.2f} bis "
        f"{linie.k_alle_fehler.loc[45:55].max():.2f} und {linie.s_alle_fehler.loc[45:55].min():.2f} bis {linie.s_alle_fehler.loc[45:55].max():.2f}")
    q_min = int(linie.k_alle.loc[45:55].idxmin())
    ZAHLEN.update(linie_eng_k_alle_min_hundertstel=q_min, linie_eng_k_alle_min_fehler=float(linie.k_alle_fehler[q_min]),
                  linie_eng_k_alle_min_sigma=float(linie.k_alle[q_min] / linie.k_alle_fehler[q_min]))
    sag(f"    kleinster Wert des Kandidaten am {q_min}. Hundertstel: {linie.k_alle[q_min]:.2f} +- {linie.k_alle_fehler[q_min]:.2f} % "
        f"({linie.k_alle[q_min] / linie.k_alle_fehler[q_min]:.1f}-fach); kleinstes Vielfaches des Fehlers zwischen dem 45. und 55.: "
        f"{(linie.k_alle / linie.k_alle_fehler).loc[45:55].min():.2f}, zwischen dem 35. und 65.: {(linie.k_alle / linie.k_alle_fehler).min():.2f}")
    linie.round(4).to_csv(f"{ERG}/kandidat13_w2_blenden_trennlinie.csv")
    # eine einzige Aufnahme mehr: die naechste ueber der Linie der Teilung ohne misslungene Anpassungen
    drueber = np.sort(chi_arr[np.isfinite(chi_arr) & (chi_arr > med10)])[0]
    e_mehr = schnell(chi_arr <= drueber, True)
    ist_bezug = bool(bez_auf[np.where(chi_arr == drueber)[0][0]])
    ZAHLEN.update(chi_ohne10_eine_mehr_k=e_mehr["k"], chi_ohne10_eine_mehr_k_fehler=e_mehr["k_fehler"], chi_ohne10_eine_mehr_s=e_mehr["s"],
                  chi_ohne10_eine_mehr_chi=float(drueber), chi_ohne10_eine_mehr_bezug=int(ist_bezug))
    sag(f"  Teilung ohne misslungene Anpassungen: mit der naechsten Aufnahme ueber der Linie (Chi-Quadrat {drueber:.3f}, "
        f"{'Bezugsbesuch' if ist_bezug else 'frueher Besuch'}) gibt der besser angepasste Teil {e_mehr['k']:.2f} +- {e_mehr['k_fehler']:.2f} % statt "
        f"{ZAHLEN['chi_ohne10_gut_k_mittel']:.2f} % (Summe {e_mehr['s']:.2f} statt {ZAHLEN['chi_ohne10_gut_s_mittel']:.2f} %)")

    # (e) Massstab: in jedem Besuch gleich viele Aufnahmen zufaellig statt nach dem Chi-Quadrat gewaehlt.
    #     Jeder Anteil p aus n Ziehungen hat den Zufallsfehler sqrt(p (1 - p) / n); er wird mit ausgegeben, weil die letzte
    #     Stelle eines Anteils sonst vom Startwert abhaengt (achte Nachpruefung des Gutachters, U-1).
    zufallsfehler = lambda p: float(np.sqrt(p * (1 - p) / ZIEHUNGEN))
    rng = np.random.default_rng(SAAT)
    for art, (g_, s_) in masken.items():
        topf = g_ | s_
        gemessen = {w: ZAHLEN[f"{(schlecht_k if w == 'k' else schlecht_s)[art]}_mittel"] - ZAHLEN[f"{(gut_k if w == 'k' else gut_s)[art]}_mittel"] for w in "ks"}
        unt, gut_zufall = {"k": [], "s": []}, {"k": [], "s": []}
        for _ in range(ZIEHUNGEN):
            zg = np.zeros(len(kk), dtype=bool)
            for b in bes_liste:
                idx = pos[b][topf[pos[b]]]
                n_gut = int(g_[idx].sum())
                if n_gut:
                    zg[rng.choice(idx, size=n_gut, replace=False)] = True
            e_g, e_s = schnell(zg), schnell(topf & ~zg)
            for w in "ks":
                unt[w].append(e_s[w] - e_g[w])
                gut_zufall[w].append(e_g[w])
        for w in "ks":
            u = np.array(unt[w])
            ZAHLEN.update({f"zufall_{art}_{w}_gemessen": gemessen[w], f"zufall_{art}_{w}_mittel": float(np.nanmean(u)), f"zufall_{art}_{w}_streu": float(np.nanstd(u)),
                           f"zufall_{art}_{w}_einseitig": float(np.mean(u >= gemessen[w])), f"zufall_{art}_{w}_beidseitig": float(np.mean(np.abs(u) >= abs(gemessen[w])))})
            for seite in ("einseitig", "beidseitig"):
                ZAHLEN[f"zufall_{art}_{w}_{seite}_fehler"] = zufallsfehler(ZAHLEN[f"zufall_{art}_{w}_{seite}"])
        for w, gut_ in (("k", gut_k), ("s", gut_s)):
            gz = np.array(gut_zufall[w])
            ZAHLEN.update({f"zufall_{art}_gut_{w}_mittel": float(np.nanmean(gz)), f"zufall_{art}_gut_{w}_streu": float(np.nanstd(gz)),
                           f"zufall_{art}_gut_{w}_so_klein": float(np.mean(gz <= ZAHLEN[f"{gut_[art]}_mittel"]))})
        sag(f"  Teilung {art}, {ZIEHUNGEN} zufaellige Auswahlen gleicher Zahl je Besuch: Unterschied schlechter minus besser Kandidat "
            f"{gemessen['k']:+.2f} % (zufaellig {ZAHLEN[f'zufall_{art}_k_mittel']:+.2f} +- {ZAHLEN[f'zufall_{art}_k_streu']:.2f}; so gross in "
            f"{100 * ZAHLEN[f'zufall_{art}_k_einseitig']:.2f} +- {100 * ZAHLEN[f'zufall_{art}_k_einseitig_fehler']:.2f} %, dem Betrag nach in "
            f"{100 * ZAHLEN[f'zufall_{art}_k_beidseitig']:.2f} +- {100 * ZAHLEN[f'zufall_{art}_k_beidseitig_fehler']:.2f} %); Summe "
            f"{gemessen['s']:+.2f} % ({ZAHLEN[f'zufall_{art}_s_mittel']:+.2f} +- {ZAHLEN[f'zufall_{art}_s_streu']:.2f}; "
            f"{100 * ZAHLEN[f'zufall_{art}_s_einseitig']:.2f} +- {100 * ZAHLEN[f'zufall_{art}_s_einseitig_fehler']:.2f} %, "
            f"{100 * ZAHLEN[f'zufall_{art}_s_beidseitig']:.2f} +- {100 * ZAHLEN[f'zufall_{art}_s_beidseitig_fehler']:.2f} %); Summe im besseren Teil "
            f"{ZAHLEN[f'{gut_s[art]}_mittel']:+.2f} % (zufaellig {ZAHLEN[f'zufall_{art}_gut_s_mittel']:+.2f} +- {ZAHLEN[f'zufall_{art}_gut_s_streu']:.2f}; "
            f"so klein in {100 * ZAHLEN[f'zufall_{art}_gut_s_so_klein']:.2f} %); Kandidat im besseren Teil {ZAHLEN[f'{gut_k[art]}_mittel']:+.2f} % "
            f"(zufaellig {ZAHLEN[f'zufall_{art}_gut_k_mittel']:+.2f} +- {ZAHLEN[f'zufall_{art}_gut_k_streu']:.2f}; so klein in "
            f"{100 * ZAHLEN[f'zufall_{art}_gut_k_so_klein']:.1f} %)")
    ZAHLEN["zufall_ziehungen"] = ZIEHUNGEN

    # (f) gleiche Jahreszeit mit beiden Fehlerangaben, Kandidat und Summe (T-4)
    alle_s = kette(summe_pro, pro_stern, "tmp_s_alle", "", None, None, False)
    for kennung, name, erg in (("k", "Kandidat", alle), ("s", "Summe", alle_s)):
        senk, var_r, var_g, rest, gewicht = [], 0.0, 0.0, [], 0.0
        x = erg["reihe"]
        for jz in (True, False):
            r_, f_ = erg["ref"] & (v.januar.values == jz), erg["drei"] & (v.januar.values == jz)
            rob = float(prozent(vs.streu(x[r_])))
            gew = float(np.std(prozent(x[r_] - np.median(x[r_])), ddof=1))
            senk += [float(a) for a in prozent(x[f_] - np.median(x[r_]))]
            var_r += f_.sum() * rob ** 2 + f_.sum() ** 2 * 1.57 * rob ** 2 / r_.sum()
            var_g += f_.sum() * gew ** 2 + f_.sum() ** 2 * 1.57 * gew ** 2 / r_.sum()
            rest += [float(a) for a in (x[r_] - np.median(x[r_]))]
            gewicht += (f_.sum() / erg["drei"].sum()) ** 2 * 1.57 / r_.sum()
        # dieselbe Rechnung mit EINER Streuung aus allen Bezugsbesuchen (jeder um den Median seiner Jahreszeit); so rechnet der Gutachter
        w_ = np.sqrt(1 / erg["drei"].sum() + gewicht)
        rob_alle, gew_alle = float(prozent(vs.streu(np.array(rest)))) * w_, float(np.std(prozent(np.array(rest)), ddof=1)) * w_
        fehler = {"fehler": float(np.sqrt(var_r) / len(senk)), "fehler_gew": float(np.sqrt(var_g) / len(senk)), "fehler_alle": rob_alle,
                  "fehler_gew_alle": gew_alle}
        ZAHLEN.update({f"jz_{kennung}_mittel": float(np.mean(senk)), f"jz_{kennung}_fehler_max": max(fehler.values()),
                       **{f"jz_{kennung}_{a}": b for a, b in fehler.items()}})
        sag(f"  {name}, jeder fruehe Besuch nur gegen Bezugsbesuche derselben Jahreszeit: {np.mean(senk):+.2f} %; Fehler mit der Streuung je Jahreszeit "
            f"{fehler['fehler']:.2f} (robust) und {fehler['fehler_gew']:.2f} (gewoehnlich), mit einer Streuung aus allen Bezugsbesuchen "
            f"{rob_alle:.2f} (robust) und {gew_alle:.2f} (gewoehnlich); groesster {max(fehler.values()):.2f} ({np.mean(senk) / max(fehler.values()):.1f}-fach)")

    # ------------------------------------------------- Ausgabe
    with open(f"{ERG}/kandidat13_w2_blenden.log", "w", encoding="utf-8") as f:
        f.write("\n".join(vs.AUS) + "\n")
    pd.DataFrame(sorted((a, w) for a, w in ZAHLEN.items() if not a.startswith("tmp_")), columns=["groesse", "wert"]).to_csv(
        f"{ERG}/kandidat13_w2_blenden_zahlen.csv", index=False)
    v["pk"], v["q1k"], v["q1s"] = alle["s"], scharf["s"], scharf_s["s"]
    v.round(4).to_csv(f"{ERG}/kandidat13_w2_blenden_besuche.csv")
    tabelle.round(4).to_csv(f"{ERG}/kandidat13_w2_blenden_tabelle.csv", index=False)
