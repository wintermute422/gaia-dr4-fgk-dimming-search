"""Welche Sterne teilen sich mit einem Kandidaten die Messblende von TESS?

NACHTRAEGLICH (fuer das Paper, 19. Dezember 2026). Ein TESS-Bildpunkt ist
21 Bogensekunden gross, die Messblende mehrere Bildpunkte. Das Programm listet
je Kandidat alle Gaia-DR4-Sterne im Umkreis von 63 Bogensekunden (drei
Bildpunkte), die hoechstens 5 Groessenklassen schwaecher sind, mit Abstand,
Helligkeit, Parallaxe und Eigenbewegung. Fuer Gaia selbst sind diese Nachbarn
ohne Belang (Gaias Messfenster ist kleiner als 4 Bogensekunden; der Filter
des Analyseplans greift bei 5 Bogensekunden), fuer TESS nicht.

Aufruf im Ordner code:  python tess_nachbarn.py
Ausgabe: ../ergebnisse/tess_nachbarn.csv
"""
import time
import pandas as pd
import pruefpaket as pp

ERG = "../ergebnisse"
RADIUS = 63.0     # Bogensekunden
SCHWAECHER = 5.0  # Groessenklassen

if __name__ == "__main__":
    k = pd.read_csv(f"{ERG}/kandidaten_verdunkelungen.csv")
    k = k[k.bleibt_nach_1_bis_4].drop_duplicates("source_id").sort_values("ausschlag")
    teile = []
    for r in k.itertuples():
        for versuch in range(4):
            try:
                s = pp.stern(r.source_id)
                n = pp._tap(pp.GAIA_TAP, f"""SELECT source_id, phot_g_mean_mag, bp_rp, parallax, pmra, pmdec,
                    DISTANCE(POINT({s.ra}, {s.dec}), POINT(ra, dec)) * 3600 AS abstand
                    FROM gaiadr4.gaia_source
                    WHERE 1 = CONTAINS(POINT(ra, dec), CIRCLE({s.ra}, {s.dec}, {RADIUS / 3600}))
                    AND source_id <> {int(r.source_id)} AND phot_g_mean_mag < {float(s.phot_g_mean_mag) + SCHWAECHER}
                    ORDER BY abstand""")
                break
            except Exception as fehler:
                print(r.source_id, "Versuch", versuch + 1, "gescheitert:", str(fehler)[:100], flush=True)
                time.sleep(20)
        else:
            raise SystemExit(f"{r.source_id}: Gaia-Archiv nicht erreichbar")
        n = n.rename(columns={"source_id": "nachbar"})
        n.insert(0, "source_id", r.source_id)
        n["g_stern"] = s.phot_g_mean_mag
        n["parallaxe_stern"], n["pmra_stern"], n["pmdec_stern"] = s.parallax, s.pmra, s.pmdec
        n["anteil_am_licht"] = 10 ** (-0.4 * (n.phot_g_mean_mag - s.phot_g_mean_mag))
        print(r.source_id, "G", round(float(s.phot_g_mean_mag), 2), "Nachbarn:", len(n),
              "Summe Lichtanteil", round(float(n.anteil_am_licht.sum()), 3), flush=True)
        teile.append(n)
    t = pd.concat(teile, ignore_index=True)
    t.to_csv(f"{ERG}/tess_nachbarn.csv", index=False)
    pd.set_option("display.width", 250); pd.set_option("display.max_rows", 300)
    print(t.round(3).to_string(index=False))
