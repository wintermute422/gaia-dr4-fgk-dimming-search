"""NACHTRAEGLICH (post hoc), 22.12.2026, nach der zweiten Nachpruefung des Gutachters.

Wie genau laesst sich ein Gaia-Besuch eines Kandidaten mit ASAS-SN vergleichen?

Anlass: Bei dem ausgeschlossenen Stern 3224016964521247616 widerspricht ASAS-SN
drei fruehen tiefen Gaia-Besuchen (unruhige_einordnung.py, Teil 2). Fuer die
Kandidaten mit ASAS-SN-Messreihe (../daten/asassn/) rechnet dieses Programm
denselben Vergleich:

  - ASAS-SN: Bezugskamera ist die Kamera mit den meisten Aufnahmen; Abweichung
    jeder Aufnahme vom Median dieser Kamera.
  - Je Gaia-Besuch der Median der ASAS-SN-Aufnahmen innerhalb von +-20 Tagen
    (mindestens zwei), Unterschied = Gaia G minus ASAS-SN.
  - Nullpunkt: Median der Unterschiede nach der zweiten Enteisung (Tag 1979).
  - Streuung und groesster Betrag der Unterschiede danach: so genau ist der
    Vergleich bei diesem Stern.
  - Die Besuche der letzten vier Monate 2014 (Tag 1704 bis 1826) eigens: In
    diesen Monaten liegen die beiden frueheren Besuche jenes Sterns.

Aufruf aus code/:  python3 kandidaten_asassn_genauigkeit.py
Ausgaben in ../ergebnisse/gutachten/: kandidaten_asassn_genauigkeit.csv (je
Kandidat), kandidaten_asassn_genauigkeit_besuche.csv (je Besuch), .log
"""
import os

import numpy as np
import pandas as pd

import begleiter_kandidat13 as bk
import trefferquote as tq

ERG = "../ergebnisse"
ASAS = "../daten/asassn"
NAH = 20.0                      # Tage
FRUEH = 1979.0                  # zweite Enteisung
HERBST = (1704.0, 1826.0)       # 1. September bis 31. Dezember 2014
T0 = 2455197.5                  # Tag 0 = 1. Januar 2010
BEDECKER = 6162611426413334400  # im TESS-Schritt ausgeschieden (Bedeckungsveraenderlicher)


def main():
    log = []

    def sag(text=""):
        print(text, flush=True)
        log.append(text)

    k = pd.read_csv(f"{ERG}/kandidaten_verdunkelungen.csv")
    k = k[k.bleibt_nach_1_bis_4 & (k.source_id != BEDECKER)].sort_values("ausschlag")      # Nummern wie in Tabelle 2 des Papers
    nummern = {int(sid): n + 1 for n, sid in enumerate(k.source_id.drop_duplicates())}
    assert len(nummern) == 13 and nummern[5615710563195818880] == 1 and nummern[5296896240321814144] == 13
    a = pd.read_pickle(tq.SPEICHER)
    sag("NACHTRAEGLICH (post hoc), 22.12.2026: Gaia minus ASAS-SN je Besuch fuer die Kandidaten mit ASAS-SN-Messreihe")
    sag(f"Festlegungen: ASAS-SN-Aufnahmen der Bezugskamera innerhalb von +-{NAH:.0f} Tagen (mindestens zwei); Nullpunkt aus den Besuchen nach Tag {FRUEH:.0f}; "
        f"letzte vier Monate 2014 = Tag {HERBST[0]:.0f} bis {HERBST[1]:.0f}")
    je_stern, je_besuch = [], []
    for sid, nr in nummern.items():
        datei = f"{ASAS}/{sid}.csv"
        if not os.path.exists(datei):
            sag(f"Kandidat {nr:2d} ({sid}): kein Eintrag bei ASAS-SN")
            continue
        d = pd.read_csv(datei)
        if len(d) < 20:
            sag(f"Kandidat {nr:2d} ({sid}): Eintrag ohne Messwerte")
            continue
        d = d[np.isfinite(d.flux) & (d.flux > 0)].copy()
        d["t"] = d.hjd - T0
        haupt = d.camera.value_counts().idxmax()
        h = d[d.camera == haupt].copy()
        h["rel"] = 100 * (h.flux / h.flux.median() - 1)
        b = bk.besuche(bk.einzeln(a, sid))
        zeilen = []
        for z, g in zip(b.zeit, b.g):
            nah = h[np.abs(h.t - z) <= NAH]
            if len(nah) >= 2:
                zeilen.append({"nr": nr, "source_id": sid, "zeit": float(z), "gaia_g": float(g), "asassn": float(nah.rel.median()), "asassn_aufnahmen": len(nah)})
        t = pd.DataFrame(zeilen)
        t["unterschied"] = t.gaia_g - t.asassn
        t["unterschied"] -= t.unterschied[t.zeit >= FRUEH].median()
        spaet, herbst = t[t.zeit >= FRUEH], t[(t.zeit >= HERBST[0]) & (t.zeit < HERBST[1])]
        streuung_naechte = 1.4826 * float(np.median(np.abs(h.rel - h.rel.median())))
        zeile = {"nr": nr, "source_id": sid, "v_median": float(d.mag.median()), "messungen": len(d), "bezugskamera": haupt, "messungen_bezugskamera": len(h),
                 "streuung_naechte_prozent": streuung_naechte, "besuche": len(t), "besuche_spaet": len(spaet),
                 "unterschied_spaet_streuung": float(spaet.unterschied.std()), "unterschied_spaet_max": float(spaet.unterschied.abs().max()),
                 "herbst_besuche": len(herbst)}
        sag(f"Kandidat {nr:2d} ({sid}): V = {zeile['v_median']:.2f}, {len(d)} Aufnahmen, Bezugskamera {haupt} ({len(h)}), Streuung der Aufnahmen {streuung_naechte:.1f} %; "
            f"{len(t)} Besuche mit ASAS-SN, davon {len(spaet)} nach Tag {FRUEH:.0f}: Unterschied dort Streuung {zeile['unterschied_spaet_streuung']:.1f} %, "
            f"groesster Betrag {zeile['unterschied_spaet_max']:.1f} %")
        if len(herbst):
            zeile.update(herbst_gaia_min=float(herbst.gaia_g.min()), herbst_gaia_max=float(herbst.gaia_g.max()),
                         herbst_asassn_min=float(herbst.asassn.min()), herbst_asassn_max=float(herbst.asassn.max()),
                         herbst_unterschied_min=float(herbst.unterschied.min()), herbst_unterschied_max=float(herbst.unterschied.max()))
            sag("      letzte vier Monate 2014: " + "; ".join(
                f"Tag {q.zeit:.0f}: Gaia {q.gaia_g:+.1f} %, ASAS-SN {q.asassn:+.1f} % ({q.asassn_aufnahmen}), Unterschied {q.unterschied:+.1f}" for q in herbst.itertuples()))
        je_stern.append(zeile)
        je_besuch.append(t)
    os.makedirs(f"{ERG}/gutachten", exist_ok=True)
    pd.DataFrame(je_stern).to_csv(f"{ERG}/gutachten/kandidaten_asassn_genauigkeit.csv", index=False)
    pd.concat(je_besuch).to_csv(f"{ERG}/gutachten/kandidaten_asassn_genauigkeit_besuche.csv", index=False)
    with open(f"{ERG}/gutachten/kandidaten_asassn_genauigkeit.log", "w") as f:
        f.write("\n".join(log) + "\n")


if __name__ == "__main__":
    main()
