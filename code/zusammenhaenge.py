"""NACHTRAEGLICHE Auswertung, NICHT Teil der festgeschriebenen Plaene.

Auftrag von Christian O. Menz am 19. Dezember 2026, NACH den eigentlichen
Laeufen: nach Zusammenhaengen suchen, die sich erst in der Auswertung zeigen.
Alles hier ist beschreibend (post hoc) und im Paper so auszuweisen. Es gibt
keine Schwellen und keine Entscheidung ueber "Befund" oder "Kandidat".

Betrachtet wird die Kennzahl des Sammeltests je Stern: in drei Farben
bestaetigte schwache Laeufe nach Bedingung 2, dunkel minus hell, jeweils minus
Zufallserwartung ("Ueberschuss"). Ausgegeben wird der Ueberschuss je 100 Sterne
in Gruppen nach Sterneigenschaften, das Farbverhaeltnis der dunklen Laeufe und
ihre Verteilung ueber die Zeit.

  python zusammenhaenge.py --laden   holt Eigenschaften aller Sterne aus
                                     gaiadr4.gaia_source (daten/dr4_eigenschaften.csv)
  python zusammenhaenge.py           rechnet (braucht ../ergebnisse/ und die Messreihen)
"""
import io
import sys
import time
import numpy as np
import pandas as pd
import requests

ERG = "../ergebnisse"
EIG = "../daten/dr4_eigenschaften.csv"
SPALTEN = ("source_id, ra, dec, l, b, ecl_lat, ruwe, phot_variable_flag, phot_variable_best_class, phot_variable_score, "
           "ipd_frac_multi_peak, ipd_gof_harmonic_amplitude, ipd_frac_odd_win, blended, astrometric_excess_noise, "
           "radial_velocity, radial_velocity_error, rv_nb_transits, rv_renormalised_gof, vbroad, teff, logg, mh, "
           "fraction_double_lined, fraction_emission_lines, unreliable_g_photometry, unreliable_astrometry, phot_g_n_obs, pm")


def laden(stapel=2000):
    s = pd.read_csv("../daten/stichprobe_dr4.csv").source_id.tolist()
    teile = []
    for k in range(0, len(s), stapel):
        q = f"SELECT TOP 5000 {SPALTEN} FROM gaiadr4.gaia_source WHERE source_id IN ({','.join(map(str, s[k:k + stapel]))})"
        for versuch in range(4):
            r = requests.post("https://gea.esac.esa.int/tap-server/tap/sync",
                              data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q}, timeout=300)
            if r.status_code == 200 and not r.text.lstrip().startswith("<"):
                break
            time.sleep(20)
        else:
            raise RuntimeError("Archiv antwortet nicht")
        teile.append(pd.read_csv(io.StringIO(r.text)))
    pd.concat(teile, ignore_index=True).to_csv(EIG, index=False)


def tabelle():
    s = pd.read_csv(ERG + "/zusatz2_sterne.csv")
    b = (s[s.brauchbar].merge(pd.read_csv(EIG), on="source_id")
         .merge(pd.read_csv("../daten/stichprobe_dr4.csv")[["source_id", "phot_g_mean_mag", "bp_rp", "M_G"]], on="source_id")
         .merge(pd.read_csv("../daten/rotation_dr4.csv"), on="source_id", how="left"))
    b["x"] = (b.dunkel_allein_farbig - b.dunkel_allein_farbig_zufall) - (b.hell_allein_farbig - b.hell_allein_farbig_zufall)
    b["gruppe"] = np.where(b.num_segments.notna(), "Flecken-Rotation gelistet",
                           np.where(b.phot_variable_best_class == "SOLARLIKE", "nur Klasse SOLARLIKE", "weder noch"))
    b["zyklus"] = np.where(b.cycle_period.notna(), "gelistet mit Zyklus",
                           np.where(b.num_segments.notna(), "gelistet ohne Zyklus", "nicht gelistet"))
    b["farbe"] = pd.cut(b.bp_rp, [0.5, 0.75, 0.95, 1.2, 1.5])
    return b


def rate(b, nach):
    r = b.groupby(nach, observed=True).x.agg(["size", "sum", "std"])
    r["je_100"] = 100 * r["sum"] / r["size"]
    r["fehler"] = 100 * r["std"] / np.sqrt(r["size"])
    return r[["size", "je_100", "fehler"]].rename(columns={"size": "sterne"}).round(2)


def farbverhaeltnis():
    """BP/RP-Verhaeltnis der bestaetigten dunklen Laeufe (Summe der Staerken in
    Blau geteilt durch Summe in Rot, Unsicherheit durch Ziehen mit Zuruecklegen).
    Grau waere 1,0; feiner Staub 1,66; Sternflecken grob 1,2 bis 1,4."""
    import zusatzsuche as zs
    import reinigung
    from zusatz_lauf import sterne
    l = pd.read_csv(ERG + "/zusatz2_laeufe.csv")
    l = l[(l.richtung == -1) & l.farbig & (l.nachbar != "gemeinsam")]
    ids = set(l.source_id)
    zeilen = []
    for d in sterne():
        sid = int(d.source_id.iloc[0])
        if sid not in ids:
            continue
        tab = zs.besuchstabelle(reinigung.bereinige(d))
        for r in l[l.source_id == sid].itertuples():
            m = (tab["z"] >= r.beginn - 0.01) & (tab["z"] <= r.ende + 0.01) & np.isfinite(tab["bp"]) & np.isfinite(tab["rp"])
            if m.any():
                zeilen.append({"source_id": sid, "mitte": (r.beginn + r.ende) / 2, "dauer": r.ende - r.beginn,
                               "g": -np.log(tab["g"][m]).mean(), "bp": -np.log(tab["bp"][m]).mean(), "rp": -np.log(tab["rp"][m]).mean()})
    return pd.DataFrame(zeilen).drop_duplicates(["source_id", "mitte"])


def _verh(f, rng):
    z = [f.bp.values[i].sum() / f.rp.values[i].sum() for i in (rng.integers(0, len(f), len(f)) for _ in range(2000))]
    return f.bp.sum() / f.rp.sum(), float(np.std(z))


if __name__ == "__main__":
    if "--laden" in sys.argv:
        laden()
        sys.exit(0)
    pd.set_option("display.width", 200)
    b = tabelle()
    print("NACHTRAEGLICH: Ueberschuss bestaetigter dunkler Laeufe je 100 Sterne")
    for name, nach in (("Gaia-Einstufung", "gruppe"), ("Aktivitaetszyklus laut Gaia", "zyklus"), ("Farbe BP-RP", "farbe"),
                       ("Einstufung und Farbe", ["gruppe", "farbe"]),
                       ("Helligkeit G", pd.cut(b.phot_g_mean_mag, [3, 8, 9, 10, 11, 14])),
                       ("Zahl der Besuche", pd.cut(b.besuche, [29, 35, 40, 50, 60, 300])),
                       ("uebliche Schwankung", pd.cut(b.streu, [0, 0.001, 0.0015, 0.002, 0.003, 0.005, 0.02])),
                       ("Abstand von der Hauptreihe (mag, negativ = heller)", pd.cut(b.M_G - (2.2 * b.bp_rp + 3.0), [-1.6, -0.8, -0.4, -0.15, 0.15, 0.4, 0.8, 1.6])),
                       ("Metallgehalt", pd.cut(b.mh, [-3, -0.5, -0.2, 0, 0.2, 1])),
                       ("galaktische Breite (Betrag)", pd.cut(b.b.abs(), [0, 10, 20, 40, 60, 90]))):
        print(f"\n{name}\n{rate(b, nach).to_string()}")
    f = farbverhaeltnis().merge(b[["source_id", "gruppe"]], on="source_id")
    rng = np.random.default_rng(5)
    print(f"\nFarbverhaeltnis BP/RP der {len(f)} bestaetigten dunklen Laeufe: Median der Einzelwerte {(f.bp / f.rp).median():.2f}")
    for name, teil in [("alle", f)] + list(f.groupby("gruppe")):
        v, e = _verh(teil, rng)
        print(f"   {name}: {v:.2f} +- {e:.2f} ({len(teil)} Laeufe)")
    print(f"   Dauer der Laeufe (Tage): Median {f.dauer.median():.0f}, mittlere 50 Prozent {f.dauer.quantile(.25):.0f} bis {f.dauer.quantile(.75):.0f}")
    print(f"   Staerke in G: Median {100 * f.g.median():.2f} Prozent")
    h = np.histogram(f.mitte, bins=np.arange(1650, 3800, 200))[0]
    print("   Laeufe je 200 Tage ab Tag 1650:", h.tolist())
