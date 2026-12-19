"""Zwischendaten und Zaehlungen fuers Paper (NACHTRAEGLICH entstanden, 19.12.2026).

Liest die Messreihen aller Sterne einmal (ueber trefferquote.lade(), also mit
der festgeschriebenen Regel fuer Einzelmessungen und denselben Besuchen wie
die Suche) und legt kleine Dateien ab, aus denen paper/zahlen.py und
paper/abbildungen.py Zahlen, Tabellen und Abbildungen bauen:

  ergebnisse/reinigung_statistik.csv    Wie viele Durchgaenge die Regel fuer
                                        Einzelmessungen uebrig laesst
  ergebnisse/besuchszahlen.csv          je Stern: Besuche und Schwankung, roh
                                        und bereinigt, Besuche in BP und RP,
                                        Laenge der Messreihe
  ergebnisse/zeitverlauf_besuche.csv    je 10 Tage: Besuche und wie viele davon
                                        mehr als 2 Prozent (1 Prozent) unter
                                        oder ueber dem Normalwert liegen, auch
                                        nach Helligkeit. Auswahl und Zaehlweise
                                        genau wie in zeit_pruefung.py (Sterne
                                        mit mindestens 30 gueltigen Messungen
                                        und Schwankung unter 1 Prozent, je
                                        Stern und halbem Tag ein Besuch), nur
                                        in gleich breiten Zeitfenstern
  ergebnisse/lauf_farbverhaeltnisse.csv Staerke in G, BP, RP je bestaetigtem
                                        dunklem schwachem Lauf (Sammeltest),
                                        gerechnet wie zusammenhaenge.farbverhaeltnis()
  daten/messreihen/kandidaten_besuche.pkl  Besuche (G, BP, RP) der 31 Sterne,
                                        die die Regel der Hauptsuche erfuellen
                                        (Messreihen, kommt nicht ins Archiv)

Hier wird nichts gesucht und nichts festgelegt; es wird nur gezaehlt.
Aufruf im Ordner code:  python paper_daten.py
"""
import numpy as np
import pandas as pd
import suche
import trefferquote as tq

ERG = "../ergebnisse"
HELL_STUFEN = ((5, 9), (9, 10), (10, 11), (11, 12), (12, 14))   # Helligkeitsklassen wie in zeit_pruefung.py

if __name__ == "__main__":
    D = tq.lade()
    ids = D["ids"]
    n = len(ids)
    s = D["sterne"]
    brauchbar = s.brauchbar.fillna(False).astype(bool).values
    mag = s.phot_g_mean_mag.values

    # --- Regel fuer Einzelmessungen: Zaehlung ueber alle Durchgaenge
    gf, bf, rf = D["g"], D["bp"], D["rp"]
    zahl = {"sterne": n, "durchgaenge": len(gf), "mit_g": int(np.isfinite(gf).sum()),
            "mit_bp": int(np.isfinite(bf).sum()), "mit_rp": int(np.isfinite(rf).sum()),
            "g_nach_g1_bis_g6": int(D["g0"].sum()), "bp_nach_fenster_und_ccd": int(D["bp0"].sum()),
            "rp_nach_fenster_und_ccd": int(D["rp0"].sum())}
    je_stern = D["ende"] - D["anfang"]
    zahl["durchgaenge_je_stern_mittel"] = float(je_stern.mean())
    zahl["durchgaenge_je_stern_median"] = float(np.median(je_stern))

    kanten = np.arange(1660.0, 3681.0, 10.0)
    nb = len(kanten) - 1
    spalten = ["alle"] + [f"g{lo}_{hi}" for lo, hi in HELL_STUFEN]
    zeit = {sp: np.zeros((nb, 5), int) for sp in spalten}          # Besuche, <-2 %, >+2 %, <-1 %, >+1 %
    g7 = b7 = r7 = 0
    zeit_sterne = 0
    zeilen = []
    for k in range(n):
        t, g, bp, rp, g0, bp0, rp0 = tq.stern(k)
        roh = tq.besuchstabelle_schnell(t, g, bp, rp)
        gr, br, rr = tq.bereinige_schnell(g, bp, rp, g0, bp0, rp0)
        g7 += int(np.isfinite(gr).sum()); b7 += int(np.isfinite(br).sum()); r7 += int(np.isfinite(rr).sum())
        tab = tq.besuchstabelle_schnell(t, gr, br, rr)
        z = tab["z"]
        zeilen.append((ids[k], len(roh["z"]), roh["streu"]["g"], len(z), tab["streu"]["g"],
                       int(np.isfinite(tab["bp"]).sum()) if len(z) else 0,
                       int(np.isfinite(tab["rp"]).sum()) if len(z) else 0,
                       tab["streu"]["bp"], tab["streu"]["rp"],
                       (z.max() - z.min()) if len(z) else np.nan))
        # Zeitverlauf wie zeit_pruefung.py: gueltige G-Messungen, mindestens 30, Schwankung unter 1 Prozent
        da = np.isfinite(gr)
        if da.sum() >= 30:
            normal = np.median(gr[da])
            rel = gr[da] / normal - 1.0
            if 1.4826 * np.median(np.abs(rel - np.median(rel))) < 0.01:
                halbtag = np.floor(t[da] * 2) / 2
                bes = pd.Series(rel).groupby(halbtag).median()
                tag, ab = bes.index.values, bes.values
                helligkeit = -2.5 * np.log10(normal) + 25.69
                i = np.digitize(tag, kanten) - 1
                gut = (i >= 0) & (i < nb)
                werte = np.c_[np.ones(len(tag)), ab < -0.02, ab > 0.02, ab < -0.01, ab > 0.01][gut].astype(int)
                ziele = ["alle"] + [f"g{lo}_{hi}" for lo, hi in HELL_STUFEN if lo <= helligkeit < hi]
                for sp in ziele:
                    np.add.at(zeit[sp], i[gut], werte)
                zeit_sterne += 1
    zahl.update(g_nach_g1_bis_g7=g7, bp_gueltig=b7, rp_gueltig=r7)
    pd.Series(zahl).to_csv(ERG + "/reinigung_statistik.csv", header=["wert"])
    print(pd.Series(zahl).to_string())

    b = pd.DataFrame(zeilen, columns=["source_id", "roh_besuche", "roh_streu", "besuche", "streu", "bp_besuche",
                                      "rp_besuche", "streu_bp", "streu_rp", "spanne"])
    b["brauchbar"] = brauchbar
    b.to_csv(ERG + "/besuchszahlen.csv", index=False)
    print(f"brauchbar {brauchbar.sum()}; Besuche brauchbarer Sterne {b.besuche[brauchbar].sum()}")

    zv = pd.DataFrame({"tag_von": kanten[:-1], "tag_bis": kanten[1:]})
    for sp in spalten:
        for j, name in enumerate(("besuche", "dunkel2", "hell2", "dunkel1", "hell1")):
            zv[f"{sp}_{name}"] = zeit[sp][:, j]
    zv.to_csv(ERG + "/zeitverlauf_besuche.csv", index=False)
    vor = ((zv.tag_von >= 1660) & (zv.tag_von < 1740)) | ((zv.tag_von >= 1880) & (zv.tag_von < 2000))
    print(f"Zeitverlauf: {zeit_sterne} Sterne, {zv.alle_besuche.sum()} Besuche; vor den ersten zwei Enteisungen "
          f"{zv.alle_besuche[vor].sum()} Besuche, je 10.000: {1e4 * zv.alle_dunkel2[vor].sum() / zv.alle_besuche[vor].sum():.1f} dunkel, "
          f"{1e4 * zv.alle_hell2[vor].sum() / zv.alle_besuche[vor].sum():.1f} hell; uebrige Zeit {zv.alle_besuche[~vor].sum()}: "
          f"{1e4 * zv.alle_dunkel2[~vor].sum() / zv.alle_besuche[~vor].sum():.1f} dunkel, {1e4 * zv.alle_hell2[~vor].sum() / zv.alle_besuche[~vor].sum():.1f} hell")

    # --- Besuche der 31 Sterne, die die Regel der Hauptsuche erfuellen
    platz = {int(x): k for k, x in enumerate(ids)}

    def besuche(sid):
        t, g, bp, rp, g0, bp0, rp0 = tq.stern(platz[int(sid)])
        return tq.besuchstabelle_schnell(t, *tq.bereinige_schnell(g, bp, rp, g0, bp0, rp0))

    kand = pd.read_csv(ERG + "/kandidaten_verdunkelungen.csv")
    aus = {}
    for sid in kand.source_id.unique():
        tab = besuche(sid)
        aus[int(sid)] = {"z": tab["z"], "g": tab["g"], "bp": tab["bp"], "rp": tab["rp"], "streu": tab["streu"]}
    pd.to_pickle(aus, "../daten/messreihen/kandidaten_besuche.pkl")
    print(len(aus), "Sterne in kandidaten_besuche.pkl")

    # --- Farbverhaeltnis je bestaetigtem dunklem Lauf des Sammeltests (Bedingung 2)
    l = pd.read_csv(ERG + "/zusatz2_laeufe.csv")
    l = l[(l.richtung == -1) & l.farbig & (l.nachbar != "gemeinsam")]
    zeilen = []
    for sid, teil in l.groupby("source_id"):
        tab = besuche(sid)
        for r in teil.itertuples():
            m = ((tab["z"] >= r.beginn - 0.01) & (tab["z"] <= r.ende + 0.01)
                 & np.isfinite(tab["bp"]) & np.isfinite(tab["rp"]))
            if m.any():
                zeilen.append({"source_id": sid, "mitte": (r.beginn + r.ende) / 2, "dauer": r.ende - r.beginn,
                               "besuche": int(m.sum()),
                               "g": -np.log(tab["g"][m]).mean(), "bp": -np.log(tab["bp"][m]).mean(),
                               "rp": -np.log(tab["rp"][m]).mean(),
                               "streu_bp": tab["streu"]["bp"], "streu_rp": tab["streu"]["rp"]})
    f = pd.DataFrame(zeilen).drop_duplicates(["source_id", "mitte"])
    f.to_csv(ERG + "/lauf_farbverhaeltnisse.csv", index=False)
    print(len(f), "Laeufe; Median BP/RP", round(float((f.bp / f.rp).median()), 3),
          "; Summe BP / Summe RP", round(float(f.bp.sum() / f.rp.sum()), 3))
