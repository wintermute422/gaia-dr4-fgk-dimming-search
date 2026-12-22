"""NACHTRAEGLICH (post hoc): Was war ueber die Sterne VOR Gaia DR4 bekannt, und was sagen Guetegroessen, die die Filter nicht benutzen?

Anlass: Gutachten vom 21. Dezember 2026, Befunde G-004, G-005 und G-025.

Der Analyseplan verlangt in Schritt 2, "bekannte veraenderliche Sterne und
Doppelsterne" zu entfernen. Der erste Entwurf des Papers bot dafuer drei
Lesarten an, die alle auf Kennzeichen aus DR4 beruhen. Das Gutachten nennt
eine vierte: "vor DR4 bekannt", also in Gaia DR3 (2022) als veraenderlich
gekennzeichnet. Dieses Programm holt die noetigen Angaben selbst aus dem
Gaia-Archiv der ESA und zaehlt.

Teile (einzeln aufrufbar):
  --dr3        Zu jedem der 40.805 Sterne die Kennung in DR3 (Tabelle
               gaiadr4.dr3_neighbourhood), dazu aus DR3 phot_variable_flag,
               die Klasse des Klassifikators und die Zugehoerigkeit zur Liste
               der Rotationsmodulation. Ergebnis: ../daten/dr3_kennzeichen.csv.
               Danach die Zaehlung der Lesart "in DR3 als veraenderlich
               gekennzeichnet".
  --hipparcos  Hipparcos-Eintraege der Kandidaten (Katalog von 1997 und neue
               Reduktion von 2007, beide im Gaia-Archiv): HD-Nummer,
               Doppelstern-Katalog CCDM, Kennzeichen fuer Veraenderlichkeit
               und Mehrfachsysteme, Streuung der Hipparcos-Helligkeit.
  --ruwe       Guetegroessen, die auf unaufgeloeste Begleiter hinweisen (RUWE,
               Anteil mehrgipfliger Bilder, Anteil doppelliniger Spektren), im
               wirksamen Nenner und bei den Kandidaten. Die Filter des Plans
               benutzen sie nicht.
  --nachbarn   Gegenprobe zu Schritt 1 mit DR4 statt DR3: weitere Quellen
               innerhalb von 5 Bogensekunden um jeden Stern des wirksamen
               Nenners in gaiadr4.gaia_source. Dauert rund eine halbe Stunde
               (viele kleine Abfragen); schreibt laufend
               ../daten/nachbarn_dr4.csv und setzt dort fort.

Aufruf im Ordner code, zum Beispiel:
  python gutachten_bekannt.py --dr3 --hipparcos --ruwe > ../ergebnisse/gutachten/bekannt.log
  python gutachten_bekannt.py --nachbarn > ../ergebnisse/gutachten/nachbarn_dr4.log
Zugangsdaten sind nicht noetig (oeffentliche Tabellen, anonyme Abfragen).
"""
import io
import os
import sys
import time
import numpy as np
import pandas as pd
import requests
import gutachten_gemeinsam as gg

TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
STAPEL = 2000
RADIUS = 5.0            # Bogensekunden, wie in Schritt 1
KEGEL_JE_ABFRAGE = 40


def abfrage(adql, versuche=4, timeout=110):
    """Anonyme synchrone ADQL-Abfrage am Gaia-Archiv der ESA; gibt eine Tabelle zurueck."""
    for v in range(versuche):
        try:
            r = requests.post(TAP, data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql}, timeout=timeout)
            if r.status_code == 200 and not r.text.lstrip().startswith("<"):
                return pd.read_csv(io.StringIO(r.text))
            grund = f"HTTP {r.status_code}: {r.text[:200]!r}"
        except requests.RequestException as e:
            grund = type(e).__name__
        print(f"    Abfrage gescheitert ({grund}), Versuch {v + 1} von {versuche}", file=sys.stderr, flush=True)
        time.sleep(5 * (v + 1))
    raise RuntimeError("Abfrage endgueltig gescheitert: " + adql[:200])


def in_stapeln(spalten, tabelle, schluessel, ids):
    teile = []
    ids = list(dict.fromkeys(int(i) for i in ids))
    for a in range(0, len(ids), STAPEL):
        teil = ids[a:a + STAPEL]
        teile.append(abfrage(f"SELECT {spalten} FROM {tabelle} WHERE {schluessel} IN ({','.join(map(str, teil))})"))
        print(f"    {tabelle}: {min(a + STAPEL, len(ids))} von {len(ids)}", file=sys.stderr, flush=True)
    return pd.concat(teile, ignore_index=True)


def lade_dr3(S):
    ziel = gg.DAT + "/dr3_kennzeichen.csv"
    if os.path.exists(ziel):
        return pd.read_csv(ziel)
    nb = in_stapeln("source_id, dr3_source_id, angular_distance, magnitude_difference, probable_match", "gaiadr4.dr3_neighbourhood", "source_id", S.source_id)
    nb["wahrscheinlich"] = nb.probable_match.astype(str).str.lower().isin(["true", "1", "t"])
    zahl = nb.groupby("source_id").size().rename("dr3_zuordnungen")
    # je DR4-Quelle die wahrscheinlichste DR3-Quelle; bei Gleichstand die naechste
    nb = nb.sort_values(["source_id", "wahrscheinlich", "angular_distance"], ascending=[True, False, True]).drop_duplicates("source_id")
    nb = nb.merge(zahl, on="source_id")
    q = in_stapeln("source_id, phot_variable_flag", "gaiadr3.gaia_source", "source_id", nb.dr3_source_id)
    k = in_stapeln("source_id, classifier_name, best_class_name, best_class_score", "gaiadr3.vari_classifier_result", "source_id", nb.dr3_source_id)
    k = k.sort_values("best_class_score", ascending=False).drop_duplicates("source_id")
    r = in_stapeln("source_id", "gaiadr3.vari_rotation_modulation", "source_id", nb.dr3_source_id)
    t = S[["source_id"]].merge(nb[["source_id", "dr3_source_id", "dr3_zuordnungen", "angular_distance", "magnitude_difference", "wahrscheinlich"]], on="source_id", how="left")
    t = t.merge(q.rename(columns={"source_id": "dr3_source_id", "phot_variable_flag": "dr3_phot_variable_flag"}), on="dr3_source_id", how="left")
    t = t.merge(k.rename(columns={"source_id": "dr3_source_id", "best_class_name": "dr3_klasse", "best_class_score": "dr3_klasse_guete"})[
        ["dr3_source_id", "dr3_klasse", "dr3_klasse_guete"]], on="dr3_source_id", how="left")
    t["dr3_rotationsmodulation"] = t.dr3_source_id.isin(set(r.source_id))
    t["dr3_source_id"] = t.dr3_source_id.astype("Int64")
    t.to_csv(ziel, index=False)
    return t


def teil_dr3(S):
    print("\nTeil DR3: Kennzeichen aus Gaia DR3 (2022) fuer die Sterne der Stichprobe")
    t = lade_dr3(S)
    d = S.merge(t, on="source_id", how="left")
    ohne = d.dr3_source_id.isna()
    print(f"  Stichprobe {len(d)}: mit DR3-Quelle {int((~ohne).sum())}, ohne {int(ohne.sum())}; mehr als eine DR3-Zuordnung bei {int((d.dr3_zuordnungen > 1).sum())}; "
          f"DR3-Kennung gleich der DR4-Kennung bei {int((d.dr3_source_id == d.source_id).sum())}; Zuordnung nicht als wahrscheinlich markiert: {int((d.wahrscheinlich == False).sum())}")
    print("  phot_variable_flag in DR3: " + ", ".join(f"{k} {v}" for k, v in d.dr3_phot_variable_flag.fillna("(keine DR3-Quelle)").value_counts().items()))
    d["dr3_var"] = d.dr3_phot_variable_flag == "VARIABLE"
    N = d[d.neff]
    print(f"  wirksamer Nenner (Lesart a): {len(N)} Sterne; davon in DR3 als veraenderlich gekennzeichnet: {int(N.dr3_var.sum())} ({100 * N.dr3_var.mean():.1f} %); "
          f"ohne DR3-Quelle: {int(N.dr3_source_id.isna().sum())}")
    print("    DR3-Klassen dieser Sterne: " + ", ".join(f"{k} {v}" for k, v in N[N.dr3_var].dr3_klasse.fillna("(keine)").value_counts().head(8).items()))
    print(f"    in DR3 in der Liste der Rotationsmodulation: {int(N.dr3_rotationsmodulation.sum())}")
    K = d[d.kandidat > 0].sort_values("kandidat")
    print("  die 13 Kandidaten:")
    for r in K.itertuples():
        print(f"    Kandidat {r.kandidat:2d}  DR3 {r.dr3_source_id}  phot_variable_flag {r.dr3_phot_variable_flag}  Klasse {r.dr3_klasse if isinstance(r.dr3_klasse, str) else '-'}"
              + (f" ({r.dr3_klasse_guete:.2f})" if np.isfinite(r.dr3_klasse_guete) else "") + f"  Rotationsmodulation {'ja' if r.dr3_rotationsmodulation else 'nein'}")
    bleibt = K[~K.dr3_var]
    nenner = int((N.neff & ~N.dr3_var).sum())
    u, o = gg.garwood(len(bleibt))
    print(f"  Lesart 'in DR3 als veraenderlich gekennzeichnet' zusaetzlich entfernt: Nenner {nenner}, Kandidaten {len(bleibt)} "
          f"(Nr. {', '.join(str(x) for x in bleibt.kandidat)}); Anteil {100 * len(bleibt) / nenner:.3f} % (95 %: {100 * u / nenner:.3f} bis {100 * o / nenner:.3f} %)")
    weg = K[K.dr3_var]
    print(f"    in DR3 schon als veraenderlich gekennzeichnet: Nr. {', '.join(str(x) for x in weg.kandidat)}")
    b = d[d.source_id == gg.BEDECKER].iloc[0]
    print(f"    der Bedeckungsstern {gg.BEDECKER}: DR3 phot_variable_flag {b.dr3_phot_variable_flag}")
    # Zusammenhang mit der Schwankung: wie viele der in DR3 gekennzeichneten liegen ueber dem Median von sigma_G?
    med = N.streu.median()
    print(f"    von den in DR3 gekennzeichneten Sternen des Nenners liegen {100 * (N[N.dr3_var].streu > med).mean():.0f} % ueber dem Median der Schwankung; "
          f"Median sigma_G gekennzeichnet {100 * N[N.dr3_var].streu.median():.3f} %, nicht gekennzeichnet {100 * N[~N.dr3_var].streu.median():.3f} %")
    # Spannweiten aus der DR3-Statistik fuer die gekennzeichneten Kandidaten
    if len(weg):
        v = abfrage("SELECT source_id, num_selected_g_fov, min_mag_g_fov, max_mag_g_fov, range_mag_g_fov, time_duration_g_fov, in_vari_classification_result, "
                    "in_vari_rotation_modulation FROM gaiadr3.vari_summary WHERE source_id IN (" + ",".join(str(int(x)) for x in weg.dr3_source_id) + ")")
        v = v.merge(weg[["dr3_source_id", "kandidat"]].astype("int64"), left_on="source_id", right_on="dr3_source_id").sort_values("kandidat")
        for r in v.itertuples():
            print(f"    Kandidat {r.kandidat:2d} in gaiadr3.vari_summary: {r.num_selected_g_fov} Messungen ueber {r.time_duration_g_fov:.0f} Tage, G von {r.min_mag_g_fov:.3f} bis {r.max_mag_g_fov:.3f} mag "
                  f"(Spanne {r.range_mag_g_fov:.3f} mag = {100 * (10 ** (0.4 * r.range_mag_g_fov) - 1):.1f} %)")
    return d


def teil_hipparcos(S):
    print("\nTeil Hipparcos: Eintraege der Kandidaten im Hipparcos-Katalog (1997) und in der neuen Reduktion (2007)")
    t = lade_dr3(S).set_index("source_id")
    sterne = {s: f"Kandidat {gg.NUMMER[s]}" for s in gg.KANDIDATEN}
    sterne[gg.BEGLEITER_13] = "Begleiter von Kandidat 13"
    dr3 = {int(t.dr3_source_id[s]): s for s in sterne}
    h = abfrage("SELECT source_id, original_ext_source_id, angular_distance, number_of_neighbours FROM gaiadr3.hipparcos2_best_neighbour WHERE source_id IN ("
                + ",".join(map(str, dr3)) + ")")
    print(f"  Sterne mit Hipparcos-Nummer: {len(h)} von {len(sterne)} (die uebrigen sind keine Hipparcos-Sterne)")
    if len(h) == 0:
        return
    hip = [int(x) for x in h.original_ext_source_id]
    k97 = abfrage("SELECT hip, hd, vmag, b_v, hpmag, e_hpmag, hpscat, o_hpmag, hpmax, hpmin, period, varflag, hvartype, ccdm, n_ccdm, nsys, ncomp, multflag, "
                  "source, qual, rho, theta, dhp, sptype, plx, e_plx, pmra, e_pmra, pmde, e_pmde FROM public.hipparcos WHERE hip IN (" + ",".join(map(str, hip)) + ")")
    k07 = abfrage("SELECT * FROM public.hipparcos_newreduction WHERE hip IN (" + ",".join(map(str, hip)) + ")")
    g = abfrage("SELECT source_id, parallax, pmra, pmra_error, pmdec, pmdec_error, ruwe FROM gaiadr4.gaia_source WHERE source_id IN (" + ",".join(str(dr3[int(x)]) for x in h.source_id) + ")")
    k97.to_csv(gg.ZIEL + "/hipparcos_1997.csv", index=False)
    k07.to_csv(gg.ZIEL + "/hipparcos_2007.csv", index=False)
    for r in h.sort_values("original_ext_source_id").itertuples():
        s = dr3[int(r.source_id)]
        a = k97[k97.hip == r.original_ext_source_id].iloc[0]
        b = k07[k07.hip == r.original_ext_source_id]
        gz = g[g.source_id == s].iloc[0]

        def txt(x):
            return "-" if (not isinstance(x, str) and not np.isfinite(x)) or (isinstance(x, str) and not x.strip()) else str(x).strip()
        print(f"  HIP {int(a.hip)} = HD {txt(a.hd)} ({sterne[s]}; Abstand der Zuordnung {r.angular_distance:.2f} Bogensekunden)")
        print(f"     V {a.vmag:.2f}, B-V {a.b_v:.3f}, Spektraltyp {txt(a.sptype)}; Hp {a.hpmag:.4f} +- {a.e_hpmag:.4f}, Streuung {txt(a.hpscat)} mag bei {txt(a.o_hpmag)} Beobachtungen, "
              f"Hp von {txt(a.hpmax)} bis {txt(a.hpmin)}")
        print(f"     Veraenderlichkeit: Feld H6 (grob) {txt(a.varflag)}, Typ H52 {txt(a.hvartype)} (D = durch Duplizitaet bedingt), Periode {txt(a.period)}")
        print(f"     Mehrfachsystem: CCDM {txt(a.ccdm)} (Herkunft {txt(a.n_ccdm)}), Systeme {txt(a.nsys)}, Komponenten {txt(a.ncomp)}, Kennzeichen H59 {txt(a.multflag)} "
              f"(C = Komponentenloesung, G = Beschleunigungsloesung), Abstand {txt(a.rho)} Bogensekunden, Positionswinkel {txt(a.theta)} Grad, Unterschied in Hp {txt(a.dhp)} mag")
        dra, dde = a.pmra - gz.pmra, a.pmde - gz.pmdec
        print(f"     Eigenbewegung 1997 ({a.pmra:.2f} +- {a.e_pmra:.2f}, {a.pmde:.2f} +- {a.e_pmde:.2f}) mas/Jahr; Gaia DR4 ({gz.pmra:.2f}, {gz.pmdec:.2f}); "
              f"Unterschied ({dra / a.e_pmra:+.1f}, {dde / a.e_pmde:+.1f}) sigma; Parallaxe 1997 {a.plx:.2f} +- {a.e_plx:.2f}, Gaia DR4 {gz.parallax:.2f} mas; RUWE {gz.ruwe:.2f}")
        if len(b):
            b = b.iloc[0]
            felder = {c.lower(): c for c in k07.columns}
            sn = b[felder["sn"]] if "sn" in felder else np.nan
            print(f"     neue Reduktion 2007: Loesungstyp Sn = {sn} (5 = Standardloesung mit fuenf Parametern, 95 = Loesung fuer Komponenten eines Doppelsterns); "
                  f"Spalten der Tabelle: {', '.join(list(k07.columns)[:14])} ...")


def teil_ruwe(S):
    print("\nTeil RUWE: Hinweise auf unaufgeloeste Begleiter, die die Filter des Plans nicht benutzen")
    e = pd.read_csv(gg.DAT + "/dr4_eigenschaften.csv")[["source_id", "ruwe", "ipd_frac_multi_peak", "fraction_double_lined", "blended",
                                                        "radial_velocity_error", "rv_nb_transits"]]
    d = S.merge(e, on="source_id", how="left")
    d["hinweis"] = (d.ruwe > 1.4) | (d.ipd_frac_multi_peak > 10) | (d.fraction_double_lined > 0.1)
    unruhig = (d.besuche >= 30) & d.zu_unruhig.fillna(False).astype(bool) & d.filter_124
    for name, x in (("wirksamer Nenner", d[d.neff]), ("alle brauchbaren Sterne", d[d.brauchbar]), ("Sterne ueber 2 % Schwankung, die die Filter bestehen", d[unruhig])):
        print(f"  {name}: {len(x)} Sterne; RUWE > 1,4: {int((x.ruwe > 1.4).sum())} ({100 * (x.ruwe > 1.4).mean():.1f} %), > 5: {int((x.ruwe > 5).sum())}, fehlt: {int(x.ruwe.isna().sum())}; "
              f"mehrgipflige Bilder > 10 %: {int((x.ipd_frac_multi_peak > 10).sum())}; doppellinig > 0,1: {int((x.fraction_double_lined > 0.1).sum())}; "
              f"eines davon: {int(x.hinweis.sum())} ({100 * x.hinweis.mean():.1f} %)")
    K = d[d.kandidat > 0]
    print(f"  die 13 Kandidaten: RUWE {K.ruwe.min():.2f} bis {K.ruwe.max():.2f}; mehrgipflige Bilder hoechstens {K.ipd_frac_multi_peak.max():.0f} %; "
          f"doppellinig hoechstens {K.fraction_double_lined.max():.2f}; mit Hinweis: {int(K.hinweis.sum())}")
    n = int((d.neff & ~d.hinweis).sum())
    u, o = gg.garwood(13)
    print(f"  Nenner ohne die Sterne mit Hinweis: {n}; 13 Kandidaten = {100 * 13 / n:.3f} % (95 %: {100 * u / n:.3f} bis {100 * o / n:.3f} %)")


def teil_nachbarn(S):
    print("\nTeil Nachbarn: Gegenprobe zu Schritt 1 mit Gaia DR4 (weitere Quellen innerhalb von 5 Bogensekunden)")
    ziel = gg.DAT + "/nachbarn_dr4.csv"
    sp = pd.read_csv(gg.DAT + "/stichprobe_dr4.csv")[["source_id", "ra", "dec", "phot_g_mean_mag"]]
    N = S[S.neff][["source_id"]].merge(sp, on="source_id")
    fertig = pd.read_csv(ziel) if os.path.exists(ziel) else pd.DataFrame(columns=["stern", "nachbar", "abstand", "nachbar_g", "stapel"])
    erledigt = set(fertig.stapel.unique())
    for nr, a in enumerate(range(0, len(N), KEGEL_JE_ABFRAGE)):
        if nr in erledigt:
            continue
        teil = N.iloc[a:a + KEGEL_JE_ABFRAGE]
        bed = " OR ".join(f"1=CONTAINS(POINT(ra,dec),CIRCLE({r.ra:.8f},{r.dec:.8f},{RADIUS / 3600:.8f}))" for r in teil.itertuples())
        q = abfrage(f"SELECT source_id, ra, dec, phot_g_mean_mag FROM gaiadr4.gaia_source WHERE {bed}")
        zeilen = []
        for r in teil.itertuples():
            dx = (q.ra.values - r.ra) * np.cos(np.radians(r.dec)) * 3600
            dy = (q.dec.values - r.dec) * 3600
            ab = np.hypot(dx, dy)
            for j in np.where((ab <= RADIUS) & (q.source_id.values != r.source_id))[0]:
                zeilen.append({"stern": int(r.source_id), "nachbar": int(q.source_id.values[j]), "abstand": ab[j], "nachbar_g": q.phot_g_mean_mag.values[j], "stapel": nr})
            if not (q.source_id.values == r.source_id).any():
                zeilen.append({"stern": int(r.source_id), "nachbar": -1, "abstand": np.nan, "nachbar_g": np.nan, "stapel": nr})   # der Stern selbst fehlt in der Antwort
        if not zeilen:
            zeilen.append({"stern": 0, "nachbar": 0, "abstand": np.nan, "nachbar_g": np.nan, "stapel": nr})                      # Merker: Stapel ohne Nachbarn erledigt
        fertig = pd.concat([fertig, pd.DataFrame(zeilen)], ignore_index=True)
        fertig.to_csv(ziel, index=False)
        if nr % 25 == 0:
            print(f"    Stapel {nr + 1} von {int(np.ceil(len(N) / KEGEL_JE_ABFRAGE))}", file=sys.stderr, flush=True)
    f = fertig[fertig.stern > 0]
    fehlt = f[f.nachbar == -1]
    f = f[f.nachbar > 0].merge(sp.rename(columns={"source_id": "stern", "phot_g_mean_mag": "stern_g"})[["stern", "stern_g"]], on="stern")
    f["anteil"] = 10 ** (-0.4 * (f.nachbar_g - f.stern_g))
    alt = pd.read_csv(gg.DAT + "/nachbarn_gaia.csv")
    print(f"  Sterne des wirksamen Nenners: {len(N)}; Stern selbst nicht in der Antwort gefunden: {len(fehlt)}")
    print(f"  mit mindestens einer weiteren DR4-Quelle innerhalb von {RADIUS:.0f} Bogensekunden: {f.stern.nunique()} ({100 * f.stern.nunique() / len(N):.2f} %); "
          f"Nachbarn insgesamt {len(f)}")
    print(f"    (zum Vergleich: Schritt 1 hat mit den DR3-Nachbarn {int(S.s1.sum())} Sterne der Stichprobe entfernt; die Nachbar-Tabelle des Projekts hat {len(alt)} Zeilen)")
    if len(f):
        hell = f[f.anteil >= 0.01]
        print(f"    Abstand: Median {f.abstand.median():.2f} Bogensekunden; unter 1 Bogensekunde: {int((f.abstand < 1).sum())}; Nachbar ohne G-Helligkeit: {int(f.nachbar_g.isna().sum())}")
        print(f"    Nachbarn mit mindestens 1 % des Lichts des Sterns: {len(hell)} bei {hell.stern.nunique()} Sternen; mit mindestens 10 %: {int((f.anteil >= 0.1).sum())} bei {f[f.anteil >= 0.1].stern.nunique()} Sternen; "
              f"Median des Lichtanteils {100 * f.anteil.median():.3f} %")
    kand = f[f.stern.isin(gg.KANDIDATEN)]
    print(f"  Kandidaten mit einer weiteren DR4-Quelle innerhalb von {RADIUS:.0f} Bogensekunden: {kand.stern.nunique()}")
    for r in kand.itertuples():
        print(f"     Kandidat {gg.NUMMER[r.stern]}: Quelle {r.nachbar} in {r.abstand:.2f} Bogensekunden, G {r.nachbar_g:.2f} ({100 * r.anteil:.3f} % des Lichts)")
    n = len(N) - f.stern.nunique()
    k = 13 - kand.stern.nunique()
    u, o = gg.garwood(k)
    print(f"  Nenner ohne diese Sterne: {n}; Kandidaten {k} = {100 * k / n:.3f} % (95 %: {100 * u / n:.3f} bis {100 * o / n:.3f} %)")


if __name__ == "__main__":
    print("NACHTRAEGLICH (post hoc), Anlass: Gutachten vom 21.12.2026 (G-004, G-005, G-025). Aendert nichts an der festgeschriebenen Suche.")
    print(f"Abfragen am Gaia-Archiv der ESA am {time.strftime('%d.%m.%Y')}")
    S = gg.sterne()
    if "--dr3" in sys.argv:
        teil_dr3(S)
    if "--hipparcos" in sys.argv:
        teil_hipparcos(S)
    if "--ruwe" in sys.argv:
        teil_ruwe(S)
    if "--nachbarn" in sys.argv:
        teil_nachbarn(S)
