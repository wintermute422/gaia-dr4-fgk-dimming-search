"""Wendet den Zusatzplan 2 (Zusaetze A, B, C, E) auf alle geladenen Messreihen an.

Aufruf im Ordner code:

  python zusatz2_lauf.py --probe   Nur Sammelzahlen, keine einzelnen Sterne.
                                   Erlaubt, solange noch geladen wird.
  python zusatz2_lauf.py           Der eigentliche Lauf. Schreibt Tabellen nach
                                   ../ergebnisse/. Laeuft nur, wenn alle Sterne
                                   der Stichprobe geladen sind.

Vorher einmal:  python lade_zusatzdaten.py   (Eigenbewegung und Infrarot-Daten)

Ausgabe des eigentlichen Laufs:
  ergebnisse/zusatz2_sterne.csv      je Stern: schwache Laeufe, Infrarot-Gruppe
  ergebnisse/zusatz2_ereignisse.csv  je Ereignis der Haupt- und Aufhellungssuche:
                                     Ergebnis der Nachbar-Kontrolle
  ergebnisse/zusatz2_laeufe.csv      je schwachem Lauf: Richtung, Staerke, Nachbar-Kontrolle
  ergebnisse/zusatz2_genauigkeit_*.csv  Tabellen zur Messgenauigkeit
"""
import os
import sys
import numpy as np
import pandas as pd
from scipy.stats import fisher_exact
import reinigung
import zusatzsuche as zs
import sammeltest
import nachbarn
import infrarot
import genauigkeit
from zusatz_lauf import sterne, STICHPROBE, ZIEL

INFRAROT = "../daten/infrarot_allwise.csv"
NACHBARN = "../daten/nachbarn_gaia.csv"
NACHBAR_ANTEIL = 0.01       # Sammeltest, Bedingung 3: Nachbar mit mehr als 1 Prozent des Lichts

def lauf(quelle=None, stich=None):
    rng = np.random.default_rng(2)
    stich = pd.read_csv(STICHPROBE) if stich is None else stich
    drin = set(stich.source_id)
    zeilen, ereignisse, mess, laeufe = [], [], [], []
    for d in (sterne() if quelle is None else quelle):
        sid = int(d.source_id.iloc[0])
        if sid not in drin:
            continue
        b = reinigung.bereinige(d)
        tab = zs.besuchstabelle(b)
        zeile = {"source_id": sid, "brauchbar": False}
        s = sammeltest.stern(tab, rng) if len(tab["z"]) else None
        if s is not None:
            for l in s.pop("laeufe"):
                zeiten = b.g_obs_time[(b.g_obs_time >= l["beginn"] - 0.5) & (b.g_obs_time <= l["ende"] + 0.5)
                                      & b.g_flux.notna()].values
                laeufe.append({"source_id": sid, **l, "zeiten": zeiten})
            zeile.update(s)
            zeile["brauchbar"] = True
            # Ereignisse der Hauptsuche (dunkel) und der Aufhellungssuche (hell), mit Farbe
            gut = np.isfinite(tab["g"])
            for r in (-1, +1):
                for e in zs.finde_ereignisse(tab["z"], tab["g"], r)[0]:
                    f = zs.farbe(tab, e)
                    zeiten = b.g_obs_time[(b.g_obs_time >= e["beginn"] - 0.5) & (b.g_obs_time <= e["ende"] + 0.5)
                                          & b.g_flux.notna()].values
                    ereignisse.append({"source_id": sid, "richtung": r, "beginn": e["beginn"], "ende": e["ende"],
                                       "punkte": e["punkte"], "ausschlag": e["ausschlag"],
                                       "drei_farben": f["drei_farben"], "klasse": f["klasse"], "zeiten": zeiten})
            m = nachbarn.einzelmessungen(b, sid)
            if m is not None:
                mess.append(m)
        zeilen.append(zeile)
    s = pd.DataFrame(zeilen).drop_duplicates("source_id")
    e = pd.DataFrame(ereignisse)
    m = pd.concat(mess, ignore_index=True) if mess else pd.DataFrame()
    return s, e, m, stich, pd.DataFrame(laeufe)

def _pruefe(tabelle, m, p, staerke):
    """Wendet die Nachbar-Kontrolle (Auswertung 3) auf jede Zeile an."""
    partner = pd.concat([p.rename(columns={"a": "x", "b": "y"}), p.rename(columns={"b": "x", "a": "y"})])
    nach = partner.groupby("x").y.apply(set).to_dict()
    gruppen = dict(tuple(m.groupby("source_id"))) if len(m) else {}
    erg = []
    for _, z in tabelle.iterrows():
        teile = [gruppen[n] for n in nach.get(z.source_id, ()) if n in gruppen]
        erg.append(nachbarn.pruefe_ereignis(pd.concat(teile) if teile else None, z.zeiten, z.richtung, z[staerke]))
    return pd.concat([tabelle.drop(columns="zeiten").reset_index(drop=True), pd.DataFrame(erg)], axis=1)

def laeufe_pruefen(s, l, m, stich):
    """Bedingung 2 des Sammeltests: Laeufe, die die Nachbarn mitmachen, fallen
    weg. Neue Spalten in s: dunkel_allein, hell_allein (und _farbig)."""
    for name in ("dunkel", "hell"):
        for art in ("", "_farbig"):
            s[name + "_allein" + art] = s[name + art]
            s[name + "_allein" + art + "_zufall"] = s[name + art + "_zufall"]
    if not len(l):
        return s, l
    l = _pruefe(l, m, nachbarn.paare(stich), "staerke")
    weg = l[l.nachbar == "gemeinsam"]
    print(f"\n   Schwache Laeufe: {len(l)}; Nachbar-Kontrolle:", l.nachbar.value_counts().to_dict())
    s = s.set_index("source_id")
    for _, z in weg.iterrows():
        name = "dunkel" if z.richtung < 0 else "hell"
        s.loc[z.source_id, name + "_allein"] -= 1
        if z.farbig:
            s.loc[z.source_id, name + "_allein_farbig"] -= 1
    return s.reset_index(), l

def nachbar_kontrolle(s, e, m, stich):
    p = nachbarn.paare(stich)
    g = nachbarn.gleichzeitige(m, p)
    print(f"\nA. Nachbar-Kontrolle: {len(p)} Paare in der Stichprobe, {g[['a','b']].drop_duplicates().shape[0]} mit gemeinsamen Durchgaengen, "
          f"{len(g)} gemeinsame Durchgaenge")
    if len(g):
        for name, teil in (("alle", g), ("unter 5 Bogenminuten", g[g.abstand < 300]), ("gleiche Detektorreihe", g[g.gleiche_reihe])):
            r = nachbarn.gleichlauf(teil)
            print(f"   Gleichlauf {name}: {r['gleichlauf']:.3f} +- {r['fehler']:.3f} ({r['durchgaenge']} Durchgaenge)")
        for name, a in nachbarn.ausreisser(g).items():
            print(f"   Ausreisser {name}: {a['a']}, davon Nachbar ebenfalls {a['beide']} (bei Unabhaengigkeit erwartet {a['erwartet_beide']:.1f})")
    if len(e):
        e = _pruefe(e, m, p, "ausschlag")
        for r, name in ((-1, "Verdunkelungen"), (1, "Aufhellungen")):
            print(f"   {name}: {(e.richtung == r).sum()}; Nachbar-Kontrolle:", e[e.richtung == r].nachbar.value_counts().to_dict())
    return e

def sammel(s, name="alle brauchbaren Sterne", vorsilbe=""):
    """vorsilbe = "_allein": ohne die Laeufe, die die Nachbarn mitmachen."""
    rng = np.random.default_rng(3)
    b = s[s.brauchbar]
    if vorsilbe:
        b = b.drop(columns=[k for k in b.columns if k.startswith(("dunkel", "hell")) and "_allein" not in k and "einzeln" not in k])
        b = b.rename(columns={k: k.replace("_allein", "") for k in b.columns})
    print(f"\nB. Sammeltest, {name}: {len(b)} Sterne")
    for art, titel in (("", "alle schwachen Laeufe"), ("_farbig", "in drei Farben bestaetigt")):
        a = sammeltest.auswertung(b, rng, art)
        print(f"   {titel}: dunkel {a['dunkel']} (Zufall {a['dunkel_zufall']:.1f}), hell {a['hell']} (Zufall {a['hell_zufall']:.1f}); "
              f"Ueberschuss dunkel {a['ueberschuss_dunkel']:.1f} +- {a['fehler_dunkel']:.1f}, hell {a['ueberschuss_hell']:.1f} +- {a['fehler_hell']:.1f}; "
              f"Schieflage {a['schieflage']:.1f} +- {a['fehler']:.1f}")

def infrarot_vergleich(s, e, stich):
    if not os.path.exists(INFRAROT):
        print("\nC. Infrarot-Daten fehlen (erst lade_zusatzdaten.py ausfuehren)")
        return s
    t, schwellen = infrarot.einteilen(stich.merge(pd.read_csv(INFRAROT), on="source_id", how="left"))
    s = s.merge(t[["source_id", "infrarot", "sigma_w4", "sigma_w3"]], on="source_id", how="left")
    print(f"\nC. Infrarot-Vergleich. Schwellen: 22 Mikrometer {schwellen['w4'][0]} Sigma, 12 Mikrometer {schwellen['w3'][0]} Sigma")
    print("   ganze Stichprobe:", t.infrarot.value_counts().to_dict())
    b = s[s.brauchbar]
    print("   geladen und brauchbar:", b.infrarot.value_counts().to_dict())
    if len(e):
        ok = e[e.drei_farben != "nein"]
        for r, name in ((-1, "Verdunkelung"), (1, "Aufhellung")):
            hat = b.source_id.isin(ok[ok.richtung == r].source_id)
            x = [[int((hat & (b.infrarot == gr)).sum()), int((~hat & (b.infrarot == gr)).sum())] for gr in ("ueberschuss", "kein")]
            pw = fisher_exact(x, alternative="greater")[1] if min(sum(x[0]), sum(x[1])) > 0 else np.nan
            print(f"   Sterne mit {name}: mit Ueberschuss {x[0][0]} von {sum(x[0])}, ohne {x[1][0]} von {sum(x[1])}; "
                  f"Zufallswahrscheinlichkeit (einseitig) {pw:.3f}")
    for gr in ("ueberschuss", "kein"):
        if (b.infrarot == gr).sum() >= 20:
            sammel(s[s.infrarot == gr], f"Infrarot-Gruppe '{gr}'")
    return s

def messgenauigkeit(m, stich, schreiben=False):
    if not len(m):
        return
    g = genauigkeit.vorbereiten(m, stich)
    print("\nE. Messgenauigkeit (Abweichung einer Einzelmessung vom Normalwert, in Prozent)")
    tabellen = {"helligkeit": genauigkeit.streuung(g, ["stufe"]), "teleskop": genauigkeit.streuung(g, ["teleskop"]),
                "reihe": genauigkeit.streuung(g, ["reihe"]), "halbjahr": genauigkeit.drift(g)}
    for name, t in tabellen.items():
        print(f"   nach {name}:")
        print((t.assign(**{k: 100 * t[k] for k in t.columns if k != "messungen"}).round(4)).to_string().replace("\n", "\n      "))
        if schreiben:
            t.to_csv(f"{ZIEL}/zusatz2_genauigkeit_{name}.csv")

if __name__ == "__main__":
    s, e, m, stich, l = lauf()
    gesamt = len(stich)
    print(f"Geladen {len(s)} von {gesamt} Sternen, brauchbar {int(s.brauchbar.sum())}")
    probe = "--probe" in sys.argv
    if not probe and len(s) < gesamt:
        print(f"Noch nicht alle Sterne geladen ({len(s)} von {gesamt}). Es werden keine Tabellen geschrieben. Fuer Sammelzahlen: --probe")
        sys.exit(1)
    if not probe:
        os.makedirs(ZIEL, exist_ok=True)
    e = nachbar_kontrolle(s, e, m, stich)
    sammel(s)                                                   # Bedingung 1
    s, l = laeufe_pruefen(s, l, m, stich)
    sammel(s, "ohne Laeufe, die die Nachbarn mitmachen", "_allein")   # Bedingung 2
    if os.path.exists(NACHBARN):                                # Bedingung 3
        n = pd.read_csv(NACHBARN)
        eng = set(n[n.anteil > NACHBAR_ANTEIL].source_id)
        s["enger_nachbar"] = s.source_id.isin(eng)
        sammel(s[~s.enger_nachbar], "ohne Sterne mit engem Nachbarn (10 Bogensekunden, ueber 1 Prozent des Lichts)", "_allein")
    else:
        print("\n   Nachbarliste fehlt (lade_zusatzdaten.py --nachbarn): Bedingung 3 nicht geprueft")
    s = infrarot_vergleich(s, e, stich)
    messgenauigkeit(m, stich, schreiben=not probe)
    if not probe:
        s.to_csv(ZIEL + "/zusatz2_sterne.csv", index=False)
        e.to_csv(ZIEL + "/zusatz2_ereignisse.csv", index=False)
        l.to_csv(ZIEL + "/zusatz2_laeufe.csv", index=False)
        print("Tabellen geschrieben nach", ZIEL)
