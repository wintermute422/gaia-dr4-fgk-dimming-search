"""NACHTRAEGLICH (post hoc): Wie belastbar sind die 13 Kandidaten und die Zahl 13 von 21.187?

Anlass: Gutachten vom 21. Dezember 2026, Befunde G-001, G-002, G-007, G-009,
G-010 und G-011. Nichts hiervon stand in einem Plan; nichts hiervon aendert
die festgeschriebene Suche oder die Kandidatenliste. Jede Zahl ist im Paper
als nachtraeglich auszuweisen.

Teile (einzeln waehlbar, ohne Angabe laufen alle):
  --streuung   G-001: Wo liegen die 13 in der Schwankung (sigma_G) der Sterne
               des wirksamen Nenners? Wie viele Kandidaten gibt es unter den
               ruhigeren Sternen?
  --varianten  G-002, G-007: Zahl der Sterne, die die Regel erfuellen, wenn
               eine Festlegung anders gewaehlt wird (Mindesttiefe, Vielfaches
               der Schwankung, Zahl der Besuche in Folge, Mindestzahl der
               Besuche). Filter: Schritte 1, 2 (Lesart a) und 4; die Schritte
               3 und 5 (TESS) sind fuer neu hinzukommende Sterne nicht
               gerechnet, Zahlen ueber 13 sind deshalb Obergrenzen.
  --zufall     G-009: Wie viele Sterne erfuellen die Regel, wenn die Besuche
               jedes Sterns in zufaelliger Reihenfolge stehen (2000 Mischungen
               je Stern, G, BP und RP gemeinsam gemischt)?
  --gerade     G-010: Dieselbe Regel, wenn der Normalwert je Stern eine Gerade
               statt des Medians ist (zwei Fassungen, siehe unten).
  --doppel     G-011: Doppel-Detektionen (Eintraege, die weniger als 5 s neben
               einem anderen Eintrag desselben Sterns liegen): Anteil, Verlauf
               mit der Zeit und der Helligkeit, und die Suche ohne sie.

Aufruf im Ordner code:  python gutachten_robustheit.py > ../ergebnisse/gutachten/robustheit.log
Ausgabe: ../ergebnisse/gutachten/robustheit_*.csv und Zahlen auf dem Bildschirm.
"""
import sys
from multiprocessing import Pool
import numpy as np
import pandas as pd
import suche
import zusatzsuche as zs
import trefferquote as tq
import gutachten_gemeinsam as gg

MISCHUNGEN = 2000
SAAT = 20261221


# --- gemeinsame Vorarbeit ---------------------------------------------------
def alle_tabellen(S, auswahl):
    """Besuchstabellen der Sterne mit auswahl == True, als dict Platz -> Tabelle."""
    platz = tq.D["platz"]
    return {platz[int(sid)]: gg.tabelle(platz[int(sid)]) for sid in S.source_id[auswahl]}


def regelsterne(tabellen, besuche_min=30):
    """Menge der Plaetze, deren Stern die Regel erfuellt (mit den gerade gesetzten Schwellen)."""
    aus = set()
    for k, tab in tabellen.items():
        if len(tab["z"]) < besuche_min:
            continue
        funde, _ = gg.regel(tab)
        if funde:
            aus.add(k)
    return aus


def bericht(name, S, ids, treffer, brauchbar=None, zeilen=None):
    """Eine Zeile: Regelsterne unter den brauchbaren und im wirksamen Nenner, und was aus den 13 wird."""
    b = S.brauchbar.values if brauchbar is None else brauchbar
    f = S.filter_124.values
    sid = S.source_id.values
    tr = np.isin(sid, [int(ids[k]) for k in treffer])
    im_nenner = set(sid[tr & b & f].tolist())
    neu = im_nenner - set(gg.KANDIDATEN) - {gg.BEDECKER}
    z = {"variante": name, "brauchbar": int(b.sum()), "nenner": int((b & f).sum()), "regelsterne": int((tr & b).sum()),
         "regelsterne_im_nenner": len(im_nenner), "von_den_13": sum(s in im_nenner for s in gg.KANDIDATEN),
         "nicht_mehr": " ".join(str(gg.NUMMER[s]) for s in gg.KANDIDATEN if s not in im_nenner),
         "bedecker_dabei": gg.BEDECKER in im_nenner, "neu_im_nenner": len(neu),
         "neue_sterne": " ".join(str(s) for s in sorted(neu))}
    print(f"{name:44s} brauchbar {z['brauchbar']:6d}  Nenner {z['nenner']:6d}  Regelsterne {z['regelsterne']:3d}  im Nenner "
          f"{z['regelsterne_im_nenner']:3d}  davon von den 13: {z['von_den_13']:2d} (nicht mehr: {z['nicht_mehr'] or '-'}), "
          f"Bedecker {'ja' if z['bedecker_dabei'] else 'nein'}, neu {z['neu_im_nenner']}")
    if zeilen is not None:
        zeilen.append(z)
    return z


# --- G-001: Schwankung --------------------------------------------------------
def teil_streuung(S):
    print("\n=== G-001: Schwankung der 13 Kandidaten im wirksamen Nenner (nachtraeglich) ===")
    n = S[S.neff].copy()
    n["rang"] = n.streu.rank(pct=True)
    k = n[n.kandidat > 0].sort_values("kandidat")
    for r in k.itertuples():
        print(f"  Kandidat {r.kandidat:2d}: sigma_G {100 * r.streu:.3f} %  Rang {r.rang:.3f}  Schwelle der Regel {100 * max(suche.TIEFE_MIN, suche.SIGMA_MIN * r.streu):.2f} %")
    print(f"  Raenge {k.rang.min():.2f} bis {k.rang.max():.2f}; sigma_G {100 * k.streu.min():.3f} bis {100 * k.streu.max():.3f} %; "
          f"Median im Nenner {100 * n.streu.median():.3f} %")
    zeilen = []
    grenzen = [("unter dem Median", n.streu.median()), ("unteres Drittel", n.streu.quantile(1 / 3)),
               ("untere zwei Drittel", n.streu.quantile(2 / 3)), ("unter 0,28 %", 0.0028), ("unter 0,40 %", 0.0040)]
    for name, g in grenzen:
        unten, oben = n[n.streu < g], n[n.streu >= g]
        ku, ko = int((unten.kandidat > 0).sum()), int((oben.kandidat > 0).sum())
        gu = 100 * gg.obergrenze(ku) / len(unten)        # einseitig, 95 %
        go = [100 * x / len(oben) for x in gg.garwood(ko)]
        print(f"  {name:20s} (sigma_G < {100 * g:.3f} %): {ku} von {len(unten)} (95 %: unter {gu:.3f} %); darueber {ko} von {len(oben)} "
              f"= {100 * ko / len(oben):.3f} % ({go[0]:.3f} bis {go[1]:.3f} %)")
        zeilen.append({"gruppe": name, "grenze_prozent": 100 * g, "sterne_darunter": len(unten), "kandidaten_darunter": ku,
                       "obergrenze_darunter_prozent": gu, "sterne_darueber": len(oben), "kandidaten_darueber": ko,
                       "anteil_darueber_prozent": 100 * ko / len(oben), "darueber_von": go[0], "darueber_bis": go[1]})
    # Die Regel verlangt mehr als max(2 %, 5 sigma): fuer welche Sterne ist die Schwelle 2 %?
    fest = n.streu <= suche.TIEFE_MIN / suche.SIGMA_MIN
    print(f"  Schwelle genau 2 % (sigma_G <= 0,4 %): {int(fest.sum())} Sterne des Nenners ({100 * fest.mean():.1f} %), darunter "
          f"{int((n[fest].kandidat > 0).sum())} Kandidaten; Schwelle ueber 2 %: {int((~fest).sum())} Sterne, {int((n[~fest].kandidat > 0).sum())} Kandidaten")
    pd.DataFrame(zeilen).to_csv(gg.ZIEL + "/robustheit_streuung.csv", index=False)
    k[["kandidat", "source_id", "streu", "rang"]].to_csv(gg.ZIEL + "/robustheit_streuung_kandidaten.csv", index=False)


# --- G-002, G-007: Varianten der Festlegungen ---------------------------------
def teil_varianten(S, D, tabellen):
    print("\n=== G-002, G-007: Regelsterne bei anderen Festlegungen (nachtraeglich; Schritte 3 und 5 nicht gerechnet) ===")
    ids, zeilen = D["ids"], []
    bericht("wie festgeschrieben (2 %, 5 sigma, 2 Besuche)", S, ids, regelsterne(tabellen), zeilen=zeilen)
    for tiefe in (0.015, 0.025, 0.03, 0.04, 0.05):
        with gg.mit_schwellen(tiefe=tiefe):
            bericht(f"Mindesttiefe {100 * tiefe:.1f} %", S, ids, regelsterne(tabellen), zeilen=zeilen)
    for sigma in (4.0, 4.5, 5.5, 6.0, 7.0):
        with gg.mit_schwellen(sigma=sigma):
            bericht(f"Vielfaches der Schwankung {sigma:.1f}", S, ids, regelsterne(tabellen), zeilen=zeilen)
    with gg.mit_schwellen(punkte=3):
        bericht("mindestens 3 Besuche in Folge", S, ids, regelsterne(tabellen), zeilen=zeilen)
    for nmin in (31, 33, 35, 40):
        b = S.brauchbar.values & (S.besuche.values >= nmin)
        bericht(f"mindestens {nmin} Besuche je Stern", S, ids, regelsterne(tabellen, nmin), brauchbar=b, zeilen=zeilen)
    pd.DataFrame(zeilen).to_csv(gg.ZIEL + "/robustheit_varianten.csv", index=False)


# --- G-009: Zufallserwartung --------------------------------------------------
def _zufall_stern(k):
    """Anteil der Mischungen, in denen der Stern die Regel erfuellt: (dunkel, hell)."""
    tab = gg.tabelle(k)
    n = len(tab["z"])
    aus = [0.0, 0.0]
    if n < 30:
        return k, aus
    _, info = zs.finde_ereignisse(tab["z"], tab["g"], -1)
    if info["zu_unruhig"]:
        return k, aus
    grenze = max(suche.TIEFE_MIN, suche.SIGMA_MIN * info["streu"])
    rng = np.random.default_rng([SAAT, int(k)])
    ordnungen = [rng.permutation(n) for _ in range(MISCHUNGEN)]
    for ri, r in enumerate((-1, +1)):
        drin = r * (tab["g"] - 1.0) > grenze
        if drin.sum() < suche.PUNKTE_MIN:
            continue
        treffer = 0
        for o in ordnungen:
            d = drin[o]
            if not (d[:-1] & d[1:]).any():
                continue
            gemischt = {"z": tab["z"], "g": tab["g"][o], "bp": tab["bp"][o], "rp": tab["rp"][o], "streu": tab["streu"]}
            if gg.regel(gemischt, r)[0]:
                treffer += 1
        aus[ri] = treffer / MISCHUNGEN
    return k, aus


def teil_zufall(S, D):
    print(f"\n=== G-009: Zufallserwartung der Hauptsuche ({MISCHUNGEN} Mischungen der Besuchsfolge je Stern; nachtraeglich) ===")
    plaetze = [D["platz"][int(s)] for s in S.source_id[S.brauchbar]]
    with Pool(4) as pool:
        erg = dict(pool.imap_unordered(_zufall_stern, plaetze, chunksize=200))
    p = pd.DataFrame({"source_id": [int(D["ids"][k]) for k in plaetze], "p_dunkel": [erg[k][0] for k in plaetze],
                      "p_hell": [erg[k][1] for k in plaetze]})
    t = S.merge(p, on="source_id", how="inner")
    t.loc[:, ["source_id", "kandidat", "neff", "verdunkelungen", "aufhellungen", "p_dunkel", "p_hell"]][
        (t.p_dunkel > 0) | (t.p_hell > 0)].to_csv(gg.ZIEL + "/robustheit_zufall.csv", index=False)
    kand = t.kandidat > 0
    bed = t.source_id == gg.BEDECKER
    regel_d = pd.read_csv(gg.ERG + "/kandidaten_verdunkelungen.csv").source_id.unique()
    hat_regel = t.source_id.isin(regel_d)
    for name, m in (("alle brauchbaren Sterne", np.ones(len(t), bool)), ("wirksamer Nenner", t.neff.values)):
        print(f"  {name}: Verdunkelungen erwartet {t.p_dunkel[m].sum():.2f} (Sterne mit p > 0: {int((t.p_dunkel[m] > 0).sum())}), "
              f"Aufhellungen erwartet {t.p_hell[m].sum():.2f}")
    n = t.neff.values
    print(f"  wirksamer Nenner, Verdunkelungen: aus den 13 Kandidaten selbst {t.p_dunkel[n & kand].sum():.2f}, aus dem Bedeckungsveraenderlichen "
          f"{t.p_dunkel[n & bed].sum():.2f}, aus allen uebrigen Sternen {t.p_dunkel[n & ~kand & ~bed].sum():.2f}")
    print(f"  alle brauchbaren: aus den 31 Sternen, die die Regel erfuellen, {t.p_dunkel[hat_regel].sum():.2f}; aus den uebrigen {t.p_dunkel[~hat_regel].sum():.2f}")
    print("  Beobachtet: 31 brauchbare Sterne erfuellen die Regel, im wirksamen Nenner 14 (13 Kandidaten und der Bedeckungsveraenderliche); "
          "Aufhellungen: 14 brauchbare, im Nenner 0.")
    for r in t[kand].sort_values("kandidat").itertuples():
        print(f"    Kandidat {r.kandidat:2d}: p = {r.p_dunkel:.3f}")


# --- G-010: Gerade statt Median -----------------------------------------------
def _gerade(z, y, streu):
    """Gerade durch (z, y), bis zu dreimal ohne Ausreisser (mehr als 3 x streu) neu angepasst;
    Rechenweg wie lauf_trend._anpassung mit Grad 1. Gibt die Koeffizienten zurueck oder None."""
    gut = np.isfinite(y)
    if gut.sum() < 6:
        return None
    x = (z - 2700.0) / 1000.0
    for _ in range(3):
        koeff = np.polyfit(x[gut], y[gut], 1)
        rest = y - np.polyval(koeff, x)
        grenze = 3.0 * (streu if np.isfinite(streu) and streu > 0 else np.nanstd(rest[gut]))
        neu = np.isfinite(y) & (np.abs(rest) <= grenze)
        if neu.sum() < 6 or (neu == gut).all():
            break
        gut = neu
    return koeff


def _mit_gerade(tab):
    """Tabelle, in der jede Farbe durch ihre eigene Gerade geteilt ist. Die Gerade wird an die
    Besuche ausserhalb der Ereignisse der festgeschriebenen Suchen angepasst und an allen Besuchen ausgewertet."""
    z = tab["z"]
    dunkel, info = zs.finde_ereignisse(z, tab["g"], -1)
    hell, _ = zs.finde_ereignisse(z, tab["g"], +1)
    frei = np.ones(len(z), bool)
    for e in dunkel + hell:
        frei[e["i"]:e["j"] + 1] = False
    x = (z - 2700.0) / 1000.0
    neu = {"z": z, "streu": dict(tab["streu"])}
    for kanal in zs.KANAELE:
        y = np.where(frei, tab[kanal] - 1.0, np.nan)
        koeff = _gerade(z, y, tab["streu"][kanal])
        if koeff is None:
            neu[kanal] = tab[kanal].copy()
            continue
        rel = tab[kanal] / (1.0 + np.polyval(koeff, x))
        neu[kanal] = rel / np.nanmedian(rel[frei])
    return neu, info


def _robuste_gerade(tab):
    """Fassung 3: je Farbe eine robuste Gerade durch ALLE Besuche (Theil-Sen: Median der Steigungen aller
    Besuchspaare mit mehr als einem Tag Abstand, Lage aus dem Median der Reste). Anders als _mit_gerade braucht
    sie die Ereignisse der festgeschriebenen Suche nicht zu kennen; dafuer ziehen lange Ereignisse sie mit.
    Die Schwankung wird danach neu bestimmt."""
    z = tab["z"]
    neu = {"z": z, "streu": {}}
    for kanal in zs.KANAELE:
        y = tab[kanal]
        gut = np.isfinite(y)
        if gut.sum() < 5:
            neu[kanal] = y.copy()
            neu["streu"][kanal] = tab["streu"][kanal]
            continue
        t, w = z[gut], y[gut]
        i, j = np.triu_indices(len(t), 1)
        dt = t[j] - t[i]
        weit = dt > 1.0
        m = np.median((w[j] - w[i])[weit] / dt[weit])
        c = np.median(w - m * (t - t.mean()))
        rel = y / (c + m * (z - t.mean()))
        rel = rel / np.nanmedian(rel)
        neu[kanal] = rel
        neu["streu"][kanal] = 1.4826 * np.median(np.abs(rel[gut] - 1.0))
    return neu


def teil_gerade(S, D, tabellen):
    print("\n=== G-010: Regel mit einer Geraden je Stern als Normalwert (nachtraeglich) ===")
    ids = D["ids"]
    fest, eigen, robust = set(), set(), set()
    schwelle_fest = {}
    for k, tab in tabellen.items():
        if gg.regel(_robuste_gerade(tab))[0]:
            robust.add(k)
        neu, info = _mit_gerade(tab)
        # Fassung 1: Schwankung und damit Schwelle wie festgeschrieben (Verfahren des Sammeltest-Nachtrags)
        grenze = max(suche.TIEFE_MIN, suche.SIGMA_MIN * info["streu"])
        drin = (1.0 - neu["g"]) > grenze
        i, n = 0, len(drin)
        while i < n:
            if drin[i]:
                j = i
                while j + 1 < n and drin[j + 1]:
                    j += 1
                if j - i + 1 >= suche.PUNKTE_MIN:
                    e = {"i": i, "j": j, "richtung": -1}
                    if zs.farbe(neu, e)["drei_farben"] != "nein":
                        fest.add(k)
                i = j + 1
            else:
                i += 1
        # Fassung 2: Schwankung nach Abzug der Geraden neu bestimmt (in allen drei Farben)
        neu2 = dict(neu)
        neu2["streu"] = {}
        for kanal in zs.KANAELE:
            gut = np.isfinite(neu[kanal])
            neu2["streu"][kanal] = 1.4826 * np.median(np.abs(neu[kanal][gut] - 1.0)) if gut.sum() >= 5 else np.nan
        if gg.regel(neu2)[0]:
            eigen.add(k)
        if int(ids[k]) in gg.NUMMER:
            schwelle_fest[gg.NUMMER[int(ids[k])]] = (100 * grenze, 100 * max(suche.TIEFE_MIN, suche.SIGMA_MIN * neu2["streu"]["g"]),
                                                     100 * (1 - neu["g"].min()))
    zeilen = []
    bericht("Gerade, Schwankung wie festgeschrieben", S, ids, fest, zeilen=zeilen)
    bericht("Gerade, Schwankung neu bestimmt", S, ids, eigen, zeilen=zeilen)
    bericht("robuste Gerade durch alle Besuche", S, ids, robust, zeilen=zeilen)
    for nr in sorted(schwelle_fest):
        a, b, c = schwelle_fest[nr]
        print(f"    Kandidat {nr:2d}: Schwelle fest {a:.2f} %, neu {b:.2f} %, tiefster Besuch unter der Geraden {c:.2f} %")
    pd.DataFrame(zeilen).to_csv(gg.ZIEL + "/robustheit_gerade.csv", index=False)


# --- G-011: Doppel-Detektionen --------------------------------------------------
def teil_doppel(S, D):
    print("\n=== G-011: Doppel-Detektionen (Eintraege < 5 s neben einem anderen Eintrag desselben Sterns; nachtraeglich) ===")
    ids, n = D["ids"], len(D["ids"])
    t_alle = D["t"]
    paar = np.zeros(len(t_alle), bool)
    nah105 = 0
    for k in range(n):
        i, j = D["anfang"][k], D["ende"][k]
        paar[i:j] = gg.paar_eintraege(t_alle[i:j])
        tt = np.sort(t_alle[i:j][np.isfinite(t_alle[i:j])])
        d = np.diff(tt) * 1440.0
        nah105 += int(((d >= gg.PAAR_SEKUNDEN / 60.0) & (d < 105.0)).sum())
    mit_zeit = np.isfinite(t_alle)
    print(f"  Eintraege {len(t_alle)}, mit Zeit in G {int(mit_zeit.sum())}; in einem Paar: {int(paar.sum())} "
          f"({100 * paar.sum() / len(t_alle):.2f} % aller Eintraege, {100 * paar.sum() / mit_zeit.sum():.2f} % der Eintraege mit Zeit); "
          f"Paare: {int(paar.sum()) // 2}")
    print(f"  Zum Vergleich: aufeinanderfolgende Eintraege desselben Sterns mit 5 s bis 105 min Abstand: {nah105}")
    mag = pd.read_csv(gg.DAT + "/stichprobe_dr4.csv").set_index("source_id").phot_g_mean_mag.reindex(ids).values
    mag_e = np.repeat(mag, D["ende"] - D["anfang"])
    zeilen = []
    print("  Anteil der Paar-Eintraege nach Zeit (Tage seit 1.1.2010):")
    kanten = list(range(1600, 2100, 100)) + [2010, 2100, 2400, 2800, 3200, 3700]
    for a, e in ((1600, 1700), (1700, 1800), (1800, 1900), (1900, 2000), (2000, 2010), (2010, 2020), (2020, 2100),
                 (2100, 2400), (2400, 2800), (2800, 3200), (3200, 3700), (1660, 1740), (1880, 2000), (1600, 2010), (2010, 3700)):
        m = mit_zeit & (t_alle >= a) & (t_alle < e)
        zeilen.append({"tag_von": a, "tag_bis": e, "eintraege": int(m.sum()), "anteil_paar_prozent": 100 * paar[m].mean() if m.any() else np.nan})
        print(f"    Tage {a:4d} bis {e:4d}: {int(m.sum()):8d} Eintraege, {zeilen[-1]['anteil_paar_prozent']:5.1f} % in Paaren")
    ausser = mit_zeit & ~(((t_alle >= 1660) & (t_alle < 1740)) | ((t_alle >= 1880) & (t_alle < 2000)))
    print(f"    ausserhalb der beiden fruehen Abschnitte: {100 * paar[ausser].mean():.1f} %")
    print("  Anteil nach Helligkeit, vor und ab Tag 2010 (4. Juli 2015):")
    for lo, hi in ((0, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13)):
        m = mit_zeit & (mag_e >= lo) & (mag_e < hi)
        v, s = m & (t_alle < 2010), m & (t_alle >= 2010)
        print(f"    G {lo:2d} bis {hi:2d}: alle {100 * paar[m].mean():5.1f} %, vor Tag 2010 {100 * paar[v].mean():5.1f} %, danach {100 * paar[s].mean():5.1f} %")
        zeilen.append({"tag_von": -lo, "tag_bis": -hi, "eintraege": int(m.sum()), "anteil_paar_prozent": 100 * paar[m].mean(),
                       "vor_2010": 100 * paar[v].mean(), "ab_2010": 100 * paar[s].mean()})
    pd.DataFrame(zeilen).to_csv(gg.ZIEL + "/doppel_anteile.csv", index=False)

    # Besuche, die nur aus Paar-Eintraegen bestehen (brauchbare Sterne, gueltige G-Messungen)
    nur_paar = besuche = 0
    ohne, einer = {}, {}
    zahl = {}
    for k in range(n):
        i, j = D["anfang"][k], D["ende"][k]
        t, g, bp, rp, g0, bp0, rp0 = tq.stern(k)
        p = paar[i:j]
        ohne[k] = gg.tabelle(k, ~p)
        # nur den ersten Eintrag jedes Paares behalten (der zweite ist der spaetere oder, bei gleicher Zeit, der spaeter gefuehrte)
        zweit = np.zeros(j - i, bool)
        da = np.where(np.isfinite(t))[0]
        o = da[np.argsort(t[da], kind="stable")]
        zweit[o[1:]] = np.diff(t[o]) * 86400.0 < gg.PAAR_SEKUNDEN
        einer[k] = gg.tabelle(k, ~zweit)
        gr, _, _ = tq.bereinige_schnell(g, bp, rp, g0, bp0, rp0)
        gut = np.isfinite(t) & np.isfinite(gr)
        if gut.sum():
            o2 = np.argsort(t[gut], kind="stable")
            tt, pp = t[gut][o2], p[gut][o2]
            gruppe = np.concatenate([[0], np.cumsum(np.diff(tt) > suche.PAAR_STUNDEN / 24.0)])
            alle_paar = np.bincount(gruppe, weights=~pp) == 0
            zahl[k] = (len(alle_paar), int(alle_paar.sum()))
    b = S.set_index("source_id").brauchbar.reindex(ids).fillna(False).values
    besuche = sum(zahl[k][0] for k in zahl if b[k])
    nur_paar = sum(zahl[k][1] for k in zahl if b[k])
    print(f"  Besuche brauchbarer Sterne: {besuche}; davon nur aus Paar-Eintraegen: {nur_paar} ({100 * nur_paar / besuche:.2f} %)")

    zeilen = []
    for name, tabs in (("ohne alle Paar-Eintraege", ohne), ("je Paar nur der erste Eintrag", einer)):
        brauchbar_k = np.zeros(n, bool)
        treffer = set()
        for k, tab in tabs.items():
            if len(tab["z"]) < 30:
                continue
            funde, info = gg.regel(tab)
            if info["zu_unruhig"]:
                continue
            brauchbar_k[k] = True
            if funde:
                treffer.add(k)
        bneu = pd.Series(brauchbar_k, index=ids).reindex(S.source_id.values).values
        bericht(name, S, ids, treffer, brauchbar=bneu, zeilen=zeilen)
        for s in gg.KANDIDATEN:
            tab = tabs[D["platz"][s]]
            funde, info = gg.regel(tab)
            print(f"    Kandidat {gg.NUMMER[s]:2d}: Besuche {len(tab['z']):3d}, sigma_G {100 * info['streu']:.3f} %, erfuellt die Regel: {'ja' if funde else 'nein'}")
    pd.DataFrame(zeilen).to_csv(gg.ZIEL + "/robustheit_doppel.csv", index=False)

    # Ereignisbesuche der 13: Wie viele gueltige Eintraege, wie viele davon in Paaren?
    print("  Ereignisbesuche der 13 Kandidaten: gueltige G-Eintraege und Anteil in Paaren")
    ev = pd.read_csv(gg.ERG + "/kandidaten_verdunkelungen.csv")
    aus = []
    for s in gg.KANDIDATEN:
        k = D["platz"][s]
        i, j = D["anfang"][k], D["ende"][k]
        t, g, bp, rp, g0, bp0, rp0 = tq.stern(k)
        gr, _, _ = tq.bereinige_schnell(g, bp, rp, g0, bp0, rp0)
        gut = np.isfinite(t) & np.isfinite(gr)
        tab = gg.tabelle(k)
        normal = np.nanmedian([np.median(gr[gut & (np.abs(t - z) < 0.5)]) for z in tab["z"]])
        for e in ev[ev.source_id == s].itertuples():
            for z in tab["z"][(tab["z"] >= e.beginn - 0.01) & (tab["z"] <= e.ende + 0.01)]:
                # Eintraege dieses Besuchs: dieselbe Kette von Eintraegen mit weniger als 12 Stunden Abstand
                tt = np.sort(t[gut])
                gruppe = np.concatenate([[0], np.cumsum(np.diff(tt) > suche.PAAR_STUNDEN / 24.0)])
                mitten = np.bincount(gruppe, weights=tt) / np.bincount(gruppe)
                gi = int(np.argmin(np.abs(mitten - z)))
                lo, hi = tt[gruppe == gi].min(), tt[gruppe == gi].max()
                m = gut & (t >= lo - 1e-9) & (t <= hi + 1e-9)
                einzel = m & ~paar[i:j]
                aus.append({"kandidat": gg.NUMMER[s], "besuch_tag": z, "eintraege": int(m.sum()), "in_paaren": int((m & paar[i:j]).sum()),
                            "g_alle_prozent": 100 * (np.median(gr[m]) / normal - 1),
                            "g_ohne_paare_prozent": 100 * (np.median(gr[einzel]) / normal - 1) if einzel.any() else np.nan})
                print(f"    Kandidat {gg.NUMMER[s]:2d}, Tag {z:8.2f}: {int(m.sum())} Eintraege, davon {int((m & paar[i:j]).sum())} in Paaren; "
                      f"G {aus[-1]['g_alle_prozent']:+.2f} %, ohne Paar-Eintraege {aus[-1]['g_ohne_paare_prozent']:+.2f} %")
    a = pd.DataFrame(aus)
    a.to_csv(gg.ZIEL + "/doppel_ereignisbesuche.csv", index=False)
    print(f"  Ereignis-Eintraege zusammen: {int(a.eintraege.sum())}, davon in Paaren {int(a.in_paaren.sum())}; Ereignisbesuche nur aus Paaren: "
          f"{int((a.eintraege == a.in_paaren).sum())} von {len(a)}")


if __name__ == "__main__":
    teile = [a for a in sys.argv[1:] if a.startswith("--")] or ["--streuung", "--varianten", "--zufall", "--gerade", "--doppel"]
    print("NACHTRAEGLICH (post hoc), Anlass: Gutachten vom 21.12.2026. Aendert nichts an der festgeschriebenen Suche.")
    S = gg.sterne()
    print(f"Sterne {len(S)}, brauchbar {int(S.brauchbar.sum())}, wirksamer Nenner {int(S.neff.sum())}, Kandidaten im Nenner {int((S.neff & (S.kandidat > 0)).sum())}")
    if "--streuung" in teile:
        teil_streuung(S)
    if len(teile) > 1 or teile[0] != "--streuung":
        D = gg.lade()
        tabellen = alle_tabellen(S, S.brauchbar) if {"--varianten", "--gerade"} & set(teile) else None
        if "--varianten" in teile:
            teil_varianten(S, D, tabellen)
        if "--gerade" in teile:
            teil_gerade(S, D, tabellen)
        if "--zufall" in teile:
            teil_zufall(S, D)
        if "--doppel" in teile:
            teil_doppel(S, D)
