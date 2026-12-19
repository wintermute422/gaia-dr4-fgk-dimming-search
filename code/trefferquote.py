"""Trefferquote der ganzen Suche auf der ganzen Stichprobe (Einsetz-Test).

Fuer die Obergrenzen im Paper: In JEDEN brauchbaren Stern wird ein
kuenstliches Signal eingesetzt, dann laeuft die unveraenderte Kette
  Regel fuer Einzelmessungen (reinigung.py)  ->  Besuche  ->  Regel der
  Hauptsuche (suche.py / zusatzsuche.finde_ereignisse)  ->  Farbpruefung (Z2)
und es wird gezaehlt, wie oft das Signal als Kandidat herauskommt.

  --dunkel   Verdunkelungen, grau und staubartig        (Hauptsuche)
  --hell     Aufhellungen, grau                         (Z1)
  --trend    stetige Trends, grau und staubartig        (Z3)
  --pruefe   Vergleich des schnellen Rechenwegs mit den festgeschriebenen
             Programmen an den ersten 150 Stapeln (rund 3.000 Sterne)

Das Signal hat dieselbe Form wie in test_zusatz.py (Glocke, Halbwertsbreite =
"Dauer", Mitte zufaellig in der Messzeit des Sterns; Staub: Blau 1,26-fach,
Rot 1,26/1,66-fach). Neu ist nur, dass alle brauchbaren Sterne drankommen
statt 360 Probesterne, und dass die Farbpruefung mitgezaehlt wird.

Schneller Rechenweg: Die Warnhinweise sind in messreihen_speicher.py schon in
Masken zerlegt (G1 bis G6). Hier wird nur die Passprobe G7 nach dem Einsetzen
neu gerechnet und die Besuchstabelle ohne Schleifen gebildet. Alle Regeln
selbst (finde_ereignisse, farbe, verblassen, trendkandidat) sind die
festgeschriebenen Funktionen. An Zahlen wird hier nichts festgelegt ausser dem
Gitter der eingesetzten Signale.

Ausgabe: ../ergebnisse/trefferquote_<art>.csv (eine Zeile je Gitterpunkt) und
../ergebnisse/trefferquote_<art>.npz (Ergebnis je Stern und Gitterpunkt, bei
Verdunkelungen und Aufhellungen dazu die gemessene Tiefe des besten Fundes,
das ist der groesste Ausschlag eines Besuchs, wie in der Kandidatenliste).
Dieser Test ist NACH den eigentlichen Laeufen entstanden (19. Dezember 2026).
"""
import sys
import glob
import zipfile
from multiprocessing import Pool
import numpy as np
import pandas as pd
import reinigung as rg
import suche
import zusatzsuche as zs

SPEICHER = "../daten/messreihen/alle_messreihen.pkl"
ERG = "../ergebnisse"
STAUB = zs.STAUB_VERHAELTNIS
FARBEN = {"grau": {"g": 1.0, "bp": 1.0, "rp": 1.0},
          "staub": {"g": 1.0, "bp": 1.26, "rp": 1.26 / STAUB}}     # wie in test_zusatz.py
TIEFEN = [0.02, 0.03, 0.04, 0.05, 0.07, 0.10, 0.15, 0.20, 0.30, 0.40]
DAUERN = [1, 3, 10, 30, 100, 300, 1000]
TRENDS = [0.001, 0.002, 0.003, 0.005, 0.0075, 0.01, 0.02]
SAAT = 20261219

# Ergebnis je Stern und Gitterpunkt
NICHT, NUR_G, NICHT_PRUEFBAR, DREI_FARBEN, UNBRAUCHBAR = 0, 1, 2, 3, 255

D = {}   # gemeinsame Daten der Rechenprozesse


# --- schneller Rechenweg ----------------------------------------------------
def bereinige_schnell(gf, bf, rf, g0, bp0, rp0):
    """Wie reinigung.bereinige(): g0, bp0, rp0 sind die Masken G1 bis G6;
    hier kommt die Passprobe G7 dazu (sie haengt von den Fluessen ab)."""
    g, bp, rp = g0, bp0, rp0
    with np.errstate(divide="ignore", invalid="ignore"):
        q = (bf + rf) / gf
    da = np.isfinite(q)
    if da.sum() >= 5:
        rel = q / np.median(q[da]) - 1.0
        streu = 1.4826 * np.median(np.abs(rel[da]))
        schlecht = da & (np.abs(rel) > max(rg.PASS_MIN, rg.PASS_SIGMA * streu))
        g, bp, rp = g & ~schlecht, bp & ~schlecht, rp & ~schlecht
    return np.where(g, gf, np.nan), np.where(bp, bf, np.nan), np.where(rp, rf, np.nan)


def besuchstabelle_schnell(t, g, bp, rp):
    """Wie zusatzsuche.besuchstabelle(), aber ohne Schleife ueber die Besuche."""
    da = np.isfinite(t) & np.isfinite(g)
    if not da.any():
        return {"z": np.array([]), "g": np.array([]), "bp": np.array([]), "rp": np.array([]),
                "streu": {k: np.nan for k in zs.KANAELE}}
    t, kan = t[da], {"g": g[da], "bp": bp[da], "rp": rp[da]}
    o = np.argsort(t, kind="stable")
    t = t[o]
    gruppe = np.concatenate([[0], np.cumsum(np.diff(t) > suche.PAAR_STUNDEN / 24.0)])
    n = gruppe[-1] + 1
    groesse = np.bincount(gruppe, minlength=n)
    anfang = np.concatenate([[0], np.cumsum(groesse)[:-1]])
    tab = {"z": np.bincount(gruppe, weights=t, minlength=n) / groesse, "streu": {}}
    for k in zs.KANAELE:
        f = kan[k][o]
        zahl = np.bincount(gruppe, weights=np.isfinite(f), minlength=n).astype(int)
        fs = f[np.lexsort((f, gruppe))]            # je Besuch aufsteigend, Luecken (nan) hinten
        unten = np.minimum(anfang + np.maximum(zahl - 1, 0) // 2, len(fs) - 1)
        oben = np.minimum(anfang + zahl // 2, len(fs) - 1)
        med = np.where(zahl > 0, 0.5 * (fs[unten] + fs[oben]), np.nan)
        gut = np.isfinite(med)
        normal = np.median(med[gut]) if gut.any() else np.nan
        rel = med / normal
        tab[k] = rel
        tab["streu"][k] = 1.4826 * np.median(np.abs(rel[gut] - 1.0)) if gut.sum() >= 5 else np.nan
    return tab


def glocke(t, mitte, dauer):
    return np.exp(-0.5 * ((t - mitte) / (dauer / 2.355)) ** 2)


# --- Daten ------------------------------------------------------------------
def lade():
    a = pd.read_pickle(SPEICHER)
    a = a.iloc[np.argsort(a.source_id.values, kind="stable")].reset_index(drop=True)
    ids, anfang = np.unique(a.source_id.values, return_index=True)
    ende = np.concatenate([anfang[1:], [len(a)]])
    D.update(ids=ids, anfang=anfang, ende=ende,
             t=a.g_obs_time.values.astype(float), g=a.g_flux.values.astype(float),
             bp=a.bp_flux.values.astype(float), rp=a.rp_flux.values.astype(float),
             g0=a.g0.values, bp0=a.bp0.values, rp0=a.rp0.values)
    s = pd.read_csv(ERG + "/zusatz_sterne.csv").set_index("source_id").reindex(ids)
    D["sterne"] = s
    # Ruhige Sterne ohne eigenes Ereignis: nur dort ist ein Fund sicher das eingesetzte Signal
    ruhig = (s.brauchbar.fillna(False).astype(bool) & (s.verdunkelungen.fillna(0) == 0)
             & (s.aufhellungen.fillna(0) == 0)).values
    D["ruhig"] = np.where(ruhig)[0]
    with np.errstate(invalid="ignore"):
        D["tmin"] = np.array([np.nanmin(D["t"][i:j]) for i, j in zip(anfang, ende)])
        D["tmax"] = np.array([np.nanmax(D["t"][i:j]) for i, j in zip(anfang, ende)])
        D["tmittel"] = np.array([np.nanmean(D["t"][i:j]) for i, j in zip(anfang, ende)])
    return D


def stern(k):
    i, j = D["anfang"][k], D["ende"][k]
    return (D["t"][i:j], D["g"][i:j], D["bp"][i:j], D["rp"][i:j],
            D["g0"][i:j], D["bp0"][i:j], D["rp0"][i:j])


# --- Einsetz-Tests ----------------------------------------------------------
def ereignis_punkt(punkt):
    """Ein Gitterpunkt (Nummer, Richtung, Farbe, Staerke, Dauer): alle ruhigen Sterne."""
    nr, richtung, farbe, staerke, dauer = punkt
    rng = np.random.default_rng([SAAT, nr])
    ruhig = D["ruhig"]
    u = rng.uniform(size=len(ruhig))
    aus = np.zeros(len(ruhig), np.uint8)
    verh = np.full(len(ruhig), np.nan, np.float32)
    tiefe = np.full(len(ruhig), np.nan, np.float32)     # groesster Ausschlag des besten Fundes
    f = FARBEN[farbe]
    for m, k in enumerate(ruhig):
        t, g, bp, rp, g0, bp0, rp0 = stern(k)
        mitte = D["tmin"][k] + u[m] * (D["tmax"][k] - D["tmin"][k])
        form = richtung * staerke * glocke(t, mitte, dauer)
        tab = besuchstabelle_schnell(t, *bereinige_schnell(g * (1 + f["g"] * form), bp * (1 + f["bp"] * form),
                                                             rp * (1 + f["rp"] * form), g0, bp0, rp0))
        funde, info = zs.finde_ereignisse(tab["z"], tab["g"], richtung)
        if len(tab["z"]) < 30 or info["zu_unruhig"]:
            aus[m] = UNBRAUCHBAR
            continue
        bester = NICHT
        t_kand = t_g = -1.0
        for e in funde:
            fa = zs.farbe(tab, e)
            wert = {"ja": DREI_FARBEN, "nicht_pruefbar": NICHT_PRUEFBAR, "nein": NUR_G}[fa["drei_farben"]]
            if wert > bester:
                bester = wert
                verh[m] = fa["bp_zu_rp"]
            if wert >= NICHT_PRUEFBAR:
                t_kand = max(t_kand, e["ausschlag"])     # tiefster Fund, der die Regel erfuellt
            else:
                t_g = max(t_g, e["ausschlag"])
        aus[m] = bester
        if bester >= NICHT_PRUEFBAR:
            tiefe[m] = t_kand
        elif bester == NUR_G:
            tiefe[m] = t_g
    return nr, aus, verh, tiefe


def trend_punkt(punkt):
    """Ein Gitterpunkt (Nummer, Farbe, Trend pro Jahr mit Vorzeichen): alle ruhigen Sterne."""
    nr, farbe, pro_jahr = punkt
    ruhig = D["ruhig"]
    s = D["sterne"]
    med = (s.g_steigung - s.g_steigung_korr).values      # Eichung des eigentlichen Laufs (je Helligkeitsstufe)
    pop = s.pop_streu.values
    aus = np.zeros(len(ruhig), np.uint8)
    f = FARBEN[farbe]
    for m, k in enumerate(ruhig):
        t, g, bp, rp, g0, bp0, rp0 = stern(k)
        form = pro_jahr * (t - D["tmittel"][k]) / zs.JAHR
        tab = besuchstabelle_schnell(t, *bereinige_schnell(g * (1 + f["g"] * form), bp * (1 + f["bp"] * form),
                                                             rp * (1 + f["rp"] * form), g0, bp0, rp0))
        dunkel, info = zs.finde_ereignisse(tab["z"], tab["g"], -1)
        hell, _ = zs.finde_ereignisse(tab["z"], tab["g"], +1)
        if len(tab["z"]) < 30 or info["zu_unruhig"]:
            aus[m] = UNBRAUCHBAR
            continue
        z = zs.verblassen(tab, dunkel + hell)
        if not np.isfinite(z["g_steigung"]) or not np.isfinite(med[k]):
            continue
        z["g_steigung_korr"] = z["g_steigung"] - med[k]
        z["pop_sigma"] = z["g_steigung_korr"] / pop[k]
        if zs.trendkandidat(z) and np.sign(z["g_steigung_korr"]) == np.sign(pro_jahr):
            aus[m] = DREI_FARBEN if z["drei_farben"] == "ja" else NICHT_PRUEFBAR
        elif dunkel or hell:
            aus[m] = NUR_G                       # hier: als Ereignis statt als Trend gefunden
    return nr, aus, None, None


def lauf(art):
    lade()
    if art == "trend":
        punkte = [(nr, farbe, r * tr) for nr, (farbe, r, tr) in enumerate(
            (fa, r, tr) for fa in ("grau", "staub") for r in (-1, +1) for tr in TRENDS)]
        arbeit = trend_punkt
    else:
        richtung = -1 if art == "dunkel" else +1
        farben = ("grau", "staub") if art == "dunkel" else ("grau",)
        punkte = [(nr, richtung, fa, ti, da) for nr, (fa, ti, da) in enumerate(
            (fa, ti, da) for fa in farben for ti in TIEFEN for da in DAUERN)]
        arbeit = ereignis_punkt
    with Pool(4) as pool:
        erg = dict((nr, (aus, verh, tiefe)) for nr, aus, verh, tiefe in pool.imap_unordered(arbeit, punkte))
    zeilen = []
    for p in punkte:
        aus = erg[p[0]][0]
        n = len(aus)
        z = ({"farbe": p[1], "trend_pro_jahr": p[2]} if art == "trend" else
             {"farbe": p[2], "staerke": p[3], "dauer": p[4]})
        z.update(sterne=n, unbrauchbar=int((aus == UNBRAUCHBAR).sum()),
                 nur_g=int((aus == NUR_G).sum()), nicht_pruefbar=int((aus == NICHT_PRUEFBAR).sum()),
                 drei_farben=int((aus == DREI_FARBEN).sum()))
        z["in_g_gefunden"] = z["nur_g"] + z["nicht_pruefbar"] + z["drei_farben"] if art != "trend" else np.nan
        z["kandidat"] = z["nicht_pruefbar"] + z["drei_farben"]
        z["trefferquote"] = z["kandidat"] / n
        if art != "trend":
            v = erg[p[0]][1]
            z["bp_zu_rp_median"] = float(np.nanmedian(v)) if np.isfinite(v).any() else np.nan
        zeilen.append(z)
    t = pd.DataFrame(zeilen)
    t.to_csv(f"{ERG}/trefferquote_{art}.csv", index=False)
    mehr = {} if art == "trend" else {"tiefe": np.array([erg[p[0]][2] for p in punkte]),
                                      "bp_zu_rp": np.array([erg[p[0]][1] for p in punkte])}
    np.savez_compressed(f"{ERG}/trefferquote_{art}.npz", source_id=D["ids"][D["ruhig"]],
                        ergebnis=np.array([erg[p[0]][0] for p in punkte]), **mehr)
    print(f"{art}: {len(punkte)} Gitterpunkte, je {len(D['ruhig'])} ruhige Sterne ohne eigenes Ereignis")
    print(t.to_string())


# --- Vergleich mit den festgeschriebenen Programmen ---------------------------
def pruefe(stapel=150):
    lade()
    nummer = {int(s): k for k, s in enumerate(D["ids"])}
    rng = np.random.default_rng(5)
    faelle = [None, (-1, "staub", 0.20, 100), (-1, "grau", 0.05, 30), (+1, "grau", 0.10, 10), (-1, "staub", 0.40, 300)]
    dateien = (sorted(glob.glob("../daten/messreihen/stapel_*.csv")) + sorted(glob.glob("../daten/messreihen/stapel_*.zip")))[:stapel]
    sterne = abweichend = verglichen = 0
    for datei in dateien:
        if datei.endswith(".csv"):
            teile = [pd.read_csv(datei)]
        else:
            zf = zipfile.ZipFile(datei)
            teile = [pd.read_csv(zf.open(n)) for n in zf.namelist() if n.endswith(".csv")]
        for _, d in pd.concat(teile, ignore_index=True).groupby("source_id", sort=False):
            k = nummer[int(d.source_id.iloc[0])]
            t, g, bp, rp, g0, bp0, rp0 = stern(k)
            sterne += 1
            for fall in faelle:
                if fall is None:
                    fl = {"g": g, "bp": bp, "rp": rp}
                else:
                    r, farbe, staerke, dauer = fall
                    form = r * staerke * glocke(t, rng.uniform(D["tmin"][k], D["tmax"][k]), dauer)
                    fl = {c: x * (1 + FARBEN[farbe][c] * form) for c, x in (("g", g), ("bp", bp), ("rp", rp))}
                e = d.copy()
                for c in zs.KANAELE:
                    e[c + "_flux"] = fl[c]
                soll = zs.besuchstabelle(rg.bereinige(e))
                ist = besuchstabelle_schnell(t, *bereinige_schnell(fl["g"], fl["bp"], fl["rp"], g0, bp0, rp0))
                verglichen += 1
                gleich = len(soll["z"]) == len(ist["z"])
                if gleich and len(soll["z"]):
                    gleich = (np.allclose(soll["z"], ist["z"], rtol=1e-12, atol=0)
                              and all(np.array_equal(soll[c], ist[c], equal_nan=True) for c in zs.KANAELE)
                              and all((soll["streu"][c] == ist["streu"][c]) or
                                      (np.isnan(soll["streu"][c]) and np.isnan(ist["streu"][c])) for c in zs.KANAELE))
                abweichend += not gleich
    print(f"Vergleich: {sterne} Sterne, {verglichen} Faelle (ohne und mit eingesetztem Signal), abweichend: {abweichend}")


if __name__ == "__main__":
    if "--pruefe" in sys.argv:
        pruefe()
    for art in ("dunkel", "hell", "trend"):
        if "--" + art in sys.argv:
            lauf(art)
