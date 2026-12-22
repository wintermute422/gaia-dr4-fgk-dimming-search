"""NACHTRAEGLICH (post hoc): Zeigt die oeffentliche Einzelphotometrie von Gaia DR3 die Ereignisse der Kandidaten?

Anlass: Gutachten vom 21. Dezember 2026, Befunde G-006 und G-014. Gaia DR3
(Juni 2022) hat die Einzelphotometrie der Sterne veroeffentlicht, die es als
veraenderlich fuehrte, fuer die ersten 34 Monate der Mission (bis Mai 2017).
Fuer sechs der 13 Kandidaten gibt es sie (2, 3, 4, 6, 12, 13). Sie stammt aus
denselben Rohdaten wie DR4, aber aus einer aelteren, unabhaengigen
Verarbeitung (andere Eichung, andere Bildauswertung). Stimmen beide ueberein,
dann ist ein Ereignis kein Erzeugnis der DR4-Verarbeitung; ein Fehler des
Geraets selbst waere in beiden enthalten.

Eingabe: daten/messreihen/gutachten/dr3_<source_id>.csv (gutachten_gaia_abruf.py)
und die DR4-Messreihen des Projekts.

Was gerechnet wird:
  1. DR3-Besuche: Eintraege, die die DR3-Photometrie nicht verworfen hat
     (rejected_by_photometry = false), Besuche wie in der Suche (12 Stunden),
     Median je Besuch. Die Regel fuer Einzelmessungen des Projekts laesst sich
     auf DR3 nicht anwenden (andere Kennzeichen).
  2. Fuer jeden Ereignisbesuch von DR4: Tiefe in DR4 und in DR3, beide bezogen
     auf den Median der Besuche des jeweiligen Katalogs im gemeinsamen
     Zeitraum (bis zum letzten DR3-Besuch).
  3. Die Regel der Hauptsuche auf der DR3-Messreihe allein (max(2 %, 5 sigma),
     zwei Besuche in Folge, Farben), ohne die Mindestzahl von 30 Besuchen, die
     DR3 in 34 Monaten selten erreicht.
  4. Kandidat 13: Farbabhaengigkeit der Verdunkelung aus DR3, gerechnet wie in
     kandidat13_farben.py fuer DR4 (Bezug: Besuche ab Tag 2200; Gerade durch
     den Ursprung gegen die Senkung in G).

Aufruf im Ordner code:  python gutachten_dr3.py > ../ergebnisse/gutachten/dr3.log
Ausgabe: ../ergebnisse/gutachten/dr3_ereignisbesuche.csv, dr3_kandidaten.csv
"""
import os
import numpy as np
import pandas as pd
import suche
import zusatzsuche as zs
import gutachten_gemeinsam as gg

ORDNER = "../daten/messreihen/gutachten"
ERHOLT = 2200.0


def dr3_tabelle(sid):
    """Besuche aus der DR3-Einzelphotometrie, im selben Format wie gg.tabelle()."""
    d = pd.read_csv(f"{ORDNER}/dr3_{sid}.csv")
    verworfen = d.rejected_by_photometry.astype(str).str.lower() == "true"
    var = {k: (d[f"variability_flag_{k}_reject"].astype(str).str.lower() == "true") for k in ("g", "bp", "rp")}
    t = d.g_transit_time.values.astype(float)
    kan = {"g": d.g_transit_flux.values.astype(float), "bp": d.bp_flux.values.astype(float), "rp": d.rp_flux.values.astype(float)}
    da = np.isfinite(t) & np.isfinite(kan["g"]) & ~verworfen.values
    info = {"eintraege": len(d), "von_dr3_photometrie_verworfen": int(verworfen.sum()),
            "von_dr3_veraenderlichkeit_verworfen_g": int(var["g"].sum())}
    t = t[da]
    o = np.argsort(t, kind="stable")
    t = t[o]
    gruppe = np.concatenate([[0], np.cumsum(np.diff(t) > suche.PAAR_STUNDEN / 24.0)])
    n = gruppe[-1] + 1
    tab = {"z": np.array([t[gruppe == i].mean() for i in range(n)]), "streu": {}, "roh": {}}
    for k in zs.KANAELE:
        f = kan[k][da][o]
        med = np.array([np.nanmedian(f[gruppe == i]) if np.isfinite(f[gruppe == i]).any() else np.nan for i in range(n)])
        gut = np.isfinite(med)
        tab["roh"][k] = med
        tab[k] = med / np.median(med[gut])
        tab["streu"][k] = 1.4826 * np.median(np.abs(tab[k][gut] - 1.0)) if gut.sum() >= 5 else np.nan
    return tab, info


def bezogen(tab, bis):
    """Relative Helligkeit je Besuch, bezogen auf den Median der Besuche bis zum Tag 'bis'; dazu die Schwankung dort."""
    m = tab["z"] <= bis + 0.5
    aus = {"z": tab["z"][m], "streu": {}}
    for k in zs.KANAELE:
        w = tab[k][m]
        gut = np.isfinite(w)
        aus[k] = w / np.median(w[gut])
        aus["streu"][k] = 1.4826 * np.median(np.abs(aus[k][gut] - 1.0)) if gut.sum() >= 5 else np.nan
    return aus


def steigung(y, x, fehler_y):
    gut = np.isfinite(x) & np.isfinite(y)
    x, y = x[gut], y[gut]
    return float((x * y).sum() / (x * x).sum()), float(fehler_y / np.sqrt((x * x).sum())), int(gut.sum())


def farben_13(tab, name):
    """Farbabhaengigkeit wie in kandidat13_farben.py: Bezug = Median der Besuche ab Tag ERHOLT."""
    z = tab["z"]
    spaet, frueh = z >= ERHOLT, z < ERHOLT
    s, f = {}, {}
    for k in zs.KANAELE:
        w = 100 * tab[k]
        bezug = np.nanmedian(w[spaet])
        f[k] = 1.4826 * np.nanmedian(np.abs(w[spaet] - bezug))
        s[k] = bezug - w[frueh]
    kb, eb, nb = steigung(s["bp"], s["g"], f["bp"])
    kr, er, nr = steigung(s["rp"], s["g"], f["rp"])
    r = kb / kr
    rf = r * np.hypot(eb / kb, er / kr)
    beide = np.isfinite(s["bp"]) & np.isfinite(s["rp"])
    rs = s["bp"][beide].sum() / s["rp"][beide].sum()
    rsf = rs * np.hypot(f["bp"] * np.sqrt(beide.sum()) / s["bp"][beide].sum(), f["rp"] * np.sqrt(beide.sum()) / s["rp"][beide].sum())
    print(f"  {name}: {int(frueh.sum())} Besuche bis Tag {ERHOLT:.0f}, {int(spaet.sum())} danach (Schwankung danach: G {f['g']:.2f} %, BP {f['bp']:.2f} %, "
          f"RP {f['rp']:.2f} %); erster Besuch: G {s['g'][0]:.2f} %, BP {s['bp'][0]:.2f} %, RP {s['rp'][0]:.2f} %")
    print(f"     Geraden gegen G: BP/G = {kb:.3f} +- {eb:.3f} ({nb}), RP/G = {kr:.3f} +- {er:.3f} ({nr}); BP/RP = {r:.2f} +- {rf:.2f}; "
          f"Verhaeltnis der Summen {rs:.2f} +- {rsf:.2f} ({int(beide.sum())} Besuche)")
    return {"quelle": name, "besuche_frueh": int(frueh.sum()), "besuche_spaet": int(spaet.sum()), "bp_zu_g": kb, "bp_zu_g_fehler": eb,
            "rp_zu_g": kr, "rp_zu_g_fehler": er, "bp_zu_rp": r, "bp_zu_rp_fehler": rf, "bp_zu_rp_summen": rs, "bp_zu_rp_summen_fehler": rsf,
            "erster_g": s["g"][0], "streu_g": f["g"], "streu_bp": f["bp"], "streu_rp": f["rp"]}


if __name__ == "__main__":
    print("NACHTRAEGLICH (post hoc), Anlass: Gutachten vom 21.12.2026 (G-006, G-014). Aendert nichts an der festgeschriebenen Suche.")
    D = gg.lade()
    ev = pd.read_csv(gg.ERG + "/kandidaten_verdunkelungen.csv")
    zeilen, sterne, farbe13 = [], [], []
    for sid in gg.KANDIDATEN:
        nr = gg.NUMMER[sid]
        datei = f"{ORDNER}/dr3_{sid}.csv"
        if not os.path.exists(datei) or os.path.getsize(datei) == 0:
            print(f"Kandidat {nr:2d}: keine DR3-Einzelphotometrie (DR3 fuehrte den Stern nicht als veraenderlich)")
            sterne.append({"kandidat": nr, "source_id": sid, "dr3_einzelphotometrie": False})
            continue
        t3, info = dr3_tabelle(sid)
        t4 = gg.tabelle(D["platz"][sid])
        ende3 = t3["z"].max()
        a3, a4 = bezogen(t3, ende3), bezogen(t4, ende3)
        funde4, _ = gg.regel(t4)
        # Regel auf DR3 allein, ohne die Mindestzahl der Besuche
        rel = t3["g"]
        streu = t3["streu"]["g"]
        grenze = max(suche.TIEFE_MIN, suche.SIGMA_MIN * streu)
        drin = (1.0 - rel) > grenze
        regel3, i = False, 0
        while i < len(drin):
            if drin[i]:
                j = i
                while j + 1 < len(drin) and drin[j + 1]:
                    j += 1
                if j - i + 1 >= suche.PUNKTE_MIN and zs.farbe(t3, {"i": i, "j": j, "richtung": -1})["drei_farben"] != "nein":
                    regel3 = True
                i = j + 1
            else:
                i += 1
        print(f"Kandidat {nr:2d}: DR3 {info['eintraege']} Eintraege ({info['von_dr3_photometrie_verworfen']} von der DR3-Photometrie verworfen, "
              f"{info['von_dr3_veraenderlichkeit_verworfen_g']} von der DR3-Veraenderlichen-Auswertung), {len(t3['z'])} Besuche bis Tag {ende3:.0f}; "
              f"sigma_G in DR3 {100 * streu:.3f} % (DR4, ganze Reihe: {100 * t4['streu']['g']:.3f} %; DR4 im selben Zeitraum: {100 * a4['streu']['g']:.3f} %); "
              f"Schwelle in DR3 {100 * grenze:.2f} %; Regel auf DR3 allein erfuellt: {'ja' if regel3 else 'nein'}")
        tiefen = []
        for e in funde4:
            for v in range(e["i"], e["j"] + 1):
                z = t4["z"][v]
                if z > ende3 + 0.5:
                    print(f"     Ereignisbesuch Tag {z:.2f}: nach dem Ende von DR3")
                    zeilen.append({"kandidat": nr, "tag": z, "dr4_prozent": 100 * (t4["g"][v] - 1), "dr4_im_dr3_zeitraum": np.nan, "dr3_prozent": np.nan})
                    continue
                m4 = int(np.argmin(np.abs(a4["z"] - z)))
                m3 = int(np.argmin(np.abs(a3["z"] - z)))
                if abs(a3["z"][m3] - z) > 0.5:
                    print(f"     Ereignisbesuch Tag {z:.2f}: kein DR3-Besuch innerhalb eines halben Tages")
                    zeilen.append({"kandidat": nr, "tag": z, "dr4_prozent": 100 * (t4["g"][v] - 1), "dr4_im_dr3_zeitraum": 100 * (a4["g"][m4] - 1), "dr3_prozent": np.nan})
                    continue
                d4, d3 = 100 * (a4["g"][m4] - 1), 100 * (a3["g"][m3] - 1)
                tiefen.append((d4, d3))
                print(f"     Ereignisbesuch Tag {z:.2f}: DR4 {100 * (t4['g'][v] - 1):+.2f} % (gegen den Median im DR3-Zeitraum {d4:+.2f} %), DR3 {d3:+.2f} %; "
                      f"BP DR4 {100 * (a4['bp'][m4] - 1):+.2f} / DR3 {100 * (a3['bp'][m3] - 1):+.2f} %, RP DR4 {100 * (a4['rp'][m4] - 1):+.2f} / DR3 {100 * (a3['rp'][m3] - 1):+.2f} %")
                zeilen.append({"kandidat": nr, "tag": z, "dr4_prozent": 100 * (t4["g"][v] - 1), "dr4_im_dr3_zeitraum": d4, "dr3_prozent": d3,
                               "dr4_bp": 100 * (a4["bp"][m4] - 1), "dr3_bp": 100 * (a3["bp"][m3] - 1), "dr4_rp": 100 * (a4["rp"][m4] - 1),
                               "dr3_rp": 100 * (a3["rp"][m3] - 1)})
        # alle gemeinsamen Besuche: wie gut stimmen DR3 und DR4 ueberein?
        gem = [(a4["g"][int(np.argmin(np.abs(a4["z"] - z)))], g3) for z, g3 in zip(a3["z"], a3["g"]) if np.min(np.abs(a4["z"] - z)) < 0.5]
        diff = 100 * np.array([x - y for x, y in gem])
        print(f"     gemeinsame Besuche {len(gem)}: DR4 minus DR3 im Median {np.median(diff):+.2f} %, Streuung (1,48 MAD) {1.4826 * np.median(np.abs(diff - np.median(diff))):.2f} %")
        sterne.append({"kandidat": nr, "source_id": sid, "dr3_einzelphotometrie": True, "dr3_besuche": len(t3["z"]), "dr3_ende": ende3,
                       "dr3_streu": 100 * streu, "dr4_streu": 100 * t4["streu"]["g"], "dr4_streu_im_dr3_zeitraum": 100 * a4["streu"]["g"],
                       "dr3_schwelle": 100 * grenze, "regel_auf_dr3": regel3, "ereignisbesuche_in_dr3": len(tiefen),
                       "groesste_abweichung_der_tiefe": max((abs(a - b) for a, b in tiefen), default=np.nan),
                       "gemeinsame_besuche": len(gem), "streu_dr4_minus_dr3": 1.4826 * np.median(np.abs(diff - np.median(diff)))})
        if nr == 13:
            print("  Kandidat 13, Farbabhaengigkeit der Verdunkelung (nur Besuche bis zum Ende von DR3):")
            farbe13.append(farben_13(a3, "DR3"))
            farbe13.append(farben_13(a4, "DR4 im DR3-Zeitraum"))
            farbe13.append(farben_13(t4, "DR4, ganze Reihe"))
    pd.DataFrame(zeilen).to_csv(gg.ZIEL + "/dr3_ereignisbesuche.csv", index=False)
    pd.DataFrame(sterne).to_csv(gg.ZIEL + "/dr3_kandidaten.csv", index=False)
    pd.DataFrame(farbe13).to_csv(gg.ZIEL + "/dr3_kandidat13_farben.csv", index=False)
    E = pd.DataFrame(zeilen)
    beide = E.dropna(subset=["dr3_prozent"])
    print(f"\nEreignisbesuche mit DR3-Besuch: {len(beide)} (Kandidaten {sorted(beide.kandidat.unique().tolist())}); "
          f"groesste Abweichung der Tiefe DR4 gegen DR3: {np.abs(beide.dr4_im_dr3_zeitraum - beide.dr3_prozent).max():.2f} Prozentpunkte")
