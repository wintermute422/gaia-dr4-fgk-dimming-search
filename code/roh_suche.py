"""Hauptsuche OHNE die Regel fuer Einzelmessungen (Bericht fuers Paper).

Das Regelblatt vom 11. Dezember 2026 sagt zu: "Zusaetzlich berichten wir, wie
viele Sterne ohne Reinigung ausgeloest haetten." Dieses Programm zaehlt das
und haelt fuer jedes Ereignis der ungereinigten Suche fest, was die Reinigung
daraus macht. Die Suchregel selbst ist die festgeschriebene
(zusatzsuche.finde_ereignisse, zusatzsuche.farbe), nur die Reinigung fehlt.

Entstanden NACH den eigentlichen Laeufen (19. Dezember 2026). Voraussetzung:
messreihen_speicher.py und sterne_filter.py sind gelaufen.

Aufruf im Ordner code:  python roh_suche.py
Ausgabe: ../ergebnisse/roh_verdunkelungen.csv (eine Zeile je Ereignis der
ungereinigten Suche) und der Bericht auf dem Bildschirm
(../ergebnisse/roh_suche.log).
"""
import numpy as np
import pandas as pd
import trefferquote as tq
import zusatzsuche as zs

ERG = "../ergebnisse"

if __name__ == "__main__":
    D = tq.lade()
    f = pd.read_csv(f"{ERG}/sterne_filter.csv").set_index("source_id")
    zeilen, nroh = [], 0
    for k, sid in enumerate(D["ids"]):
        t, g, bp, rp, g0, bp0, rp0 = tq.stern(k)
        tab = tq.besuchstabelle_schnell(t, g, bp, rp)          # ohne Bereinigung
        funde, info = zs.finde_ereignisse(tab["z"], tab["g"], -1)
        if len(tab["z"]) < 30 or info["zu_unruhig"]:
            continue
        nroh += 1
        if not funde:
            continue
        gb = tq.bereinige_schnell(g, bp, rp, g0, bp0, rp0)       # bereinigt zum Vergleich
        tabb = tq.besuchstabelle_schnell(t, *gb)
        fb, infob = zs.finde_ereignisse(tabb["z"], tabb["g"], -1)
        for e in funde:
            fa = zs.farbe(tab, e)
            drin = (t >= e["beginn"] - 0.5) & (t <= e["ende"] + 0.5) & np.isfinite(g)
            zeilen.append({"source_id": sid, "beginn": e["beginn"], "ende": e["ende"], "punkte": e["punkte"],
                           "tiefe": e["ausschlag"], "drei_farben": fa["drei_farben"], "bp_zu_rp": fa["bp_zu_rp"],
                           "mess_roh": int(drin.sum()), "mess_g1_6": int((drin & g0).sum()),
                           "mess_bereinigt": int((drin & np.isfinite(gb[0])).sum()),
                           "bereinigt_brauchbar": bool(len(tabb["z"]) >= 30 and not infob["zu_unruhig"]),
                           "bereinigt_ereignisse": len(fb),
                           "bereinigt_tiefe_max": max([x["ausschlag"] for x in fb], default=np.nan)})
    r = pd.DataFrame(zeilen)
    r = r.join(f[["s1", "s2", "s4", "doppel", "ver", "phot_variable_best_class", "phot_g_mean_mag"]], on="source_id")
    r.to_csv(f"{ERG}/roh_verdunkelungen.csv", index=False)
    print("NACHTRAEGLICH zusammengestellt; die Suchregel ist die festgeschriebene, nur ohne Reinigung.")
    print(f"ohne Reinigung brauchbar: {nroh} Sterne; mit Verdunkelung in G: {r.source_id.nunique()} Sterne, {len(r)} Ereignisse")
    print("Drei-Farben-Pruefung der Ereignisse:", r.drei_farben.value_counts().to_dict())
    ok = r[r.drei_farben != "nein"]
    print(f"Regel erfuellt (ohne Reinigung): {ok.source_id.nunique()} Sterne, {len(ok)} Ereignisse")
    k31 = set(pd.read_csv(f"{ERG}/kandidaten_verdunkelungen.csv").source_id)
    print(f"Regel erfuellt mit Reinigung: {len(k31)} Sterne; in beiden Listen: {len(k31 & set(ok.source_id))}; "
          f"nur ohne Reinigung: {len(set(ok.source_id) - k31)}; nur mit Reinigung: {len(k31 - set(ok.source_id))}")
    for grenze in (0.05, 0.07, 0.10, 0.20):
        x, y = r[r.tiefe >= grenze], ok[ok.tiefe >= grenze]
        print(f"Tiefe >= {grenze:.0%}: {len(x)} Ereignisse in {x.source_id.nunique()} Sternen; "
              f"Regel erfuellt: {len(y)} in {y.source_id.nunique()} Sternen")
    frei = ok[~(ok.s1 | ok.s2 | ok.s4)]
    print(f"Regel erfuellt und von den Schritten 1, 2, 4 nicht betroffen: {frei.source_id.nunique()} Sterne")
    pd.set_option("display.width", 250); pd.set_option("display.max_rows", 300)
    print(frei.sort_values("tiefe")[["source_id", "beginn", "ende", "punkte", "tiefe", "drei_farben", "bp_zu_rp", "mess_roh",
                                     "mess_bereinigt", "bereinigt_brauchbar", "bereinigt_ereignisse",
                                     "phot_g_mean_mag"]].round(4).to_string(index=False))
    # Die Sterne, die NUR ohne Reinigung uebrig bleiben, Durchgang fuer Durchgang
    for sid in sorted(set(frei.source_id) - k31):
        k = int(np.where(D["ids"] == sid)[0][0])
        t, g, bp, rp, g0, bp0, rp0 = tq.stern(k)
        gb = tq.bereinige_schnell(g, bp, rp, g0, bp0, rp0)[0]
        o = np.argsort(t, kind="stable")
        rel = g[o] / np.nanmedian(g)
        tief = rel < 0.95
        d = pd.DataFrame({"tag": t[o], "g": rel, "bp": bp[o] / np.nanmedian(bp), "rp": rp[o] / np.nanmedian(rp),
                          "zaehlt_nach_regel": np.isfinite(gb[o])})
        print(f"\nStern {sid}: {len(d)} Durchgaenge, davon {int(tief.sum())} mit G unter 0,95 des Medians "
              f"(Median dieser G-Werte {np.nanmedian(rel[tief]):.3f}; BP {np.nanmedian(d.bp[tief]):.3f}, RP {np.nanmedian(d.rp[tief]):.3f}); "
              f"davon zaehlen nach der Regel noch {int((tief & d.zaehlt_nach_regel.values).sum())}")
        print(d[tief].round(4).to_string(index=False))
