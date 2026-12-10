"""Schritt 1: Die Stichprobe laden und zaehlen.

Sonnenaehnliche Hauptreihensterne (F, G, K) innerhalb von 100 Parsec,
heller als Groessenklasse 14. So steht es im Analyseplan.
"""
import numpy as np
import gaia_zugriff as g

def laden(ziel="../daten/stichprobe.csv"):
    # Grobe Auswahl im Archiv:
    #   parallax >= 10 mas  bedeutet Entfernung <= 100 Parsec
    #   bp_rp 0.5 bis 1.5   bedeutet Farbe wie Spektraltyp F5 bis K5
    t = g.abfrage(f"""
        SELECT source_id, ra, dec, parallax, parallax_over_error,
               phot_g_mean_mag, bp_rp, ruwe, phot_variable_flag
        FROM {g.TABELLE[g.QUELLE]}
        WHERE parallax >= 10 AND parallax_over_error > 20
          AND phot_g_mean_mag < 14 AND bp_rp BETWEEN 0.5 AND 1.5""")
    grob = len(t)
    # Feine Auswahl hier im Programm: nur Sterne nahe der Hauptreihe.
    # M_G ist die "absolute Helligkeit": wie hell der Stern in 10 Parsec waere.
    t["M_G"] = t.phot_g_mean_mag + 5 * np.log10(t.parallax / 100.0)
    mitte = 2.2 * t.bp_rp + 3.0          # ungefaehre Lage der Hauptreihe
    t = t[(t.M_G > mitte - 1.5) & (t.M_G < mitte + 1.5)]
    t.to_csv(ziel, index=False)
    return grob, t

if __name__ == "__main__":
    grob, t = laden()
    print("grobe Auswahl:", grob)
    print("Stichprobe (Hauptreihe):", len(t))
    print("davon in DR3 schon als veraenderlich markiert:",
          int((t.phot_variable_flag.astype(str) == "VARIABLE").sum()))
    print("mittlere Helligkeit G:", round(t.phot_g_mean_mag.median(), 2))
