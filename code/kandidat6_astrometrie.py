"""Kandidat 6 (HD 131218): Stuetzt die Astrometrie einen engen, unsichtbaren Begleiter?

NACHTRAEGLICH (post hoc), 23. Dezember 2026. Anlass: elfte Runde des internen
Gutachtens, Restpunkt X-3. Aendert nichts an der festgeschriebenen Suche.

Hintergrund: Anhang D des Papers nannte zwei Hinweise auf einen engen Begleiter
von Kandidat 6 neben dem Unterschied der HARPS-Geschwindigkeiten: die
Beschleunigungsloesung des Hipparcos-Katalogs und einen Vermerk im Washington
Double Star Catalog (WDS), der Hauptstern sei vielleicht ein astrometrischer
Doppelstern. Der Gutachter hat eingewandt, der Vermerk gehe auf dieselbe
Hipparcos-Loesung zurueck und sei kein zweiter Hinweis, und der Vergleich der
Eigenbewegungen von Hipparcos und Gaia zeige keine gesicherte Abweichung.

Was hier abgefragt wird (VizieR, ohne Anmeldung; nur die Hipparcos-Nummer wird
uebermittelt, sie stammt aus ergebnisse/katalogabgleich_kandidaten.csv):
  1. Tokovinin (2014, J/AJ/147/86), Tabelle 5 (Systeme): Art des Eintrags und
     Bemerkung. Der WDS-Vermerk nennt als Quelle "Tok2014d".
  2. Kervella et al. (2022, J/A+A/657/A7): Abweichung der Eigenbewegung zwischen
     Hipparcos und Gaia EDR3 in Einheiten ihres Fehlers, Kennzeichen
     "Doppelstern", Abweichung der Tangentialgeschwindigkeit.
  3. Brandt (2021, J/ApJS/254/42): Chi-Quadrat des Vergleichs der Eigenbewegungen
     (zwei Freiheitsgrade); daraus die Wahrscheinlichkeit bei konstanter Bewegung.

Abrufe:   ../daten/katalogabgleich/tok2014_sys_K06.tsv, kervella2022_K06.tsv,
          brandt2021_K06.tsv, wdsnotes_K06.tsv (nicht im Archiv)
Ausgabe:  ../ergebnisse/kandidat6_astrometrie_zahlen.csv

Aufruf im Ordner code:  python kandidat6_astrometrie.py
"""
import pandas as pd
from scipy.stats import chi2

import gutachten_gemeinsam as gg
import katalogabgleich as ka

if __name__ == "__main__":
    print("NACHTRAEGLICH (post hoc), Anlass: elfte Runde des Gutachtens (X-3). Aendert nichts an der festgeschriebenen Suche.")
    kand = pd.read_csv(gg.ERG + "/katalogabgleich_kandidaten.csv", dtype=str, keep_default_na=False)
    z6 = kand[kand.kandidat.astype(int) == 6].iloc[0]
    hip, ort = z6.hip, None
    assert int(z6.source_id) == gg.KANDIDATEN[5] and hip.isdigit()
    Z = {"hip": hip}

    # 1. Tokovinin (2014), Tabelle 5: ein Eintrag je System; der innere (Aa,Ab) ist der fragliche
    t5 = ka.eine(ka.vizier("tok2014_sys_K06", "J/AJ/147/86/table5", hoechstens=50, HIP0=hip), "table5")
    assert len(t5) == 2 and set(t5.HIP0) == {hip}
    innen = t5[t5.Comp.str.contains("Aa,Ab")].iloc[0]
    aussen = t5[~t5.Comp.str.contains("Aa,Ab")].iloc[0]
    Z.update(tok_n_systeme=len(t5), tok_innen_art=innen.Type, tok_innen_bemerkung=innen.Com, tok_aussen_art=aussen.Type,
             tok_aussen_abstand=ka.zahl(aussen.Sep), tok_aussen_bemerkung=aussen.Com)
    print(f"Tokovinin (2014): {len(t5)} Systeme; innen '{innen.Comp}': Art '{innen.Type}', Bemerkung '{innen.Com}'; "
          f"aussen '{aussen.Comp}': Art '{aussen.Type}', {aussen.Sep} Bogensekunden, Bemerkung '{aussen.Com}'")
    # der WDS-Vermerk und seine Quelle (gespeicherte Antwort des Katalogabgleichs)
    wn = ka.eine(ka.vizier("wdsnotes_K06", "B/wds/notes", WDS=z6.wds), "notes")
    astro = wn[wn.Text.str.contains("astrometric", case=False)]
    assert len(astro) == 1
    Z.update(wds_vermerk=astro.Text.iloc[0], wds_vermerk_quelle=astro.RefCode.iloc[0])
    print(f"WDS-Vermerk: '{astro.Text.iloc[0]}', Quelle '{astro.RefCode.iloc[0]}'")

    # 2. Kervella et al. (2022): Abweichung der Eigenbewegung Hipparcos-Gaia EDR3
    kv = ka.eine(ka.vizier("kervella2022_K06", "J/A+A/657/A7/tablea1", hoechstens=50, HIP=hip), "tablea1")
    assert len(kv) == 1 and int(kv.GaiaEDR3.iloc[0]) == int(z6.source_id)
    k = kv.iloc[0]
    Z.update(kervella_snr=ka.zahl(k.snrPMaH2EG3b), kervella_doppelstern=int(k.BinH2EG3b), kervella_dvt=ka.zahl(k.dVt), kervella_e_dvt=ka.zahl(k.e_dVt),
             kervella_snr_dr2=ka.zahl(k.snrPMaH2G2), kervella_doppelstern_dr2=int(k.BinH2G2))
    print(f"Kervella et al. (2022): Abweichung {k.snrPMaH2EG3b} Fehler (EDR3; DR2: {k.snrPMaH2G2}), Kennzeichen Doppelstern {k.BinH2EG3b}, "
          f"Tangentialgeschwindigkeit {k.dVt} +- {k.e_dVt} m/s")

    # 3. Brandt (2021): Chi-Quadrat mit zwei Freiheitsgraden
    br = ka.eine(ka.vizier("brandt2021_K06", "J/ApJS/254/42", hoechstens=50, c=f"{k.RAdeg} {k.DEdeg}", rs=30), "catalog")
    br = br[br.HIP == hip]
    assert len(br) == 1 and int(br.Gaia.iloc[0]) == int(z6.source_id)
    c2 = ka.zahl(br.chi2.iloc[0])
    Z.update(brandt_chi2=c2, brandt_p=round(float(chi2.sf(c2, 2)), 4))
    print(f"Brandt (2021): Chi-Quadrat {c2:.2f} bei zwei Freiheitsgraden, Wahrscheinlichkeit bei konstanter Bewegung {Z['brandt_p']}")
    pd.DataFrame({"groesse": list(Z), "wert": [str(v) for v in Z.values()]}).to_csv(gg.ERG + "/kandidat6_astrometrie_zahlen.csv", index=False)
