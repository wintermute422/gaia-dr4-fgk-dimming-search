"""Nachtraegliche Angaben fuers Paper (NICHT Teil der festgeschriebenen Plaene).

Beim Gegenlesen des Paper-Entwurfs (19.12.2026, nach den eigentlichen Laeufen)
fehlten vier Angaben. Dieses Programm rechnet sie aus den vorhandenen Dateien
nach, damit jede Zahl im Paper aus einem Programm kommt. Es sucht nichts und
legt nichts fest.

  1. Farb-Kennzeichen (Regel G3). Die Regel fuer Einzelmessungen streicht
     Messungen, bei denen Gaia die Farbe des Sterns nicht kannte oder
     anzweifelte. Das Regelblatt hat zugesagt, diese Sterne als eigene Gruppe
     auszuweisen. Hier wird gezaehlt, wie viele Sterne das Kennzeichen tragen
     und warum Sterne nicht brauchbar sind.
  2. Gaias allgemeines Veraenderlichen-Kennzeichen (phot_variable_flag).
     Schritt 2 des Analyseplans heisst nur "bekannte Veraenderliche und
     Doppelsterne". Man kann das verschieden streng lesen. Hier steht, was
     bei jeder Lesart uebrig bliebe.
  3. Empfindlichkeit der Infrarot-Pruefung (Schritt 4): Wie viel zusaetzliches
     Licht bei 22 und 12 Mikrometern haette ein Stern mindestens haben muessen,
     damit infrarot.py ihn als "Ueberschuss" einteilt? (Schwelle mal Fehler,
     umgerechnet von Groessenklassen in Prozent des Sternlichts.)
  4. Anteil heisser Sterne: Kein Kandidat ist heisser als 5900 K. Wie viele
     Sterne der Vergleichsmenge sind es?

Aufruf im Ordner code:  python paper_nachtrag.py > ../ergebnisse/paper_nachtrag.log
"""
import numpy as np
import pandas as pd
import infrarot
import reinigung as rg

ERG, DAT = "../ergebnisse", "../daten"
BEDECKER = 6162611426413334400      # laut TESS ein Bedeckungsstern


def quantile(x, qs=(0.05, 0.5, 0.95)):
    return [float(np.nanquantile(x, q)) for q in qs]


if __name__ == "__main__":
    print("Nachtraegliche Angaben fuers Paper, nicht Teil der festgeschriebenen Plaene.")
    sf = pd.read_csv(f"{ERG}/sterne_filter.csv")
    bz = pd.read_csv(f"{ERG}/besuchszahlen.csv").set_index("source_id").reindex(sf.source_id).reset_index()
    eig = pd.read_csv(f"{DAT}/dr4_eigenschaften.csv").set_index("source_id").reindex(sf.source_id).reset_index()
    brauchbar = sf.brauchbar.astype(bool).values
    neff = brauchbar & ~sf.s1.astype(bool).values & ~sf.s2.astype(bool).values & ~sf.s4.astype(bool).values
    k = pd.read_csv(f"{ERG}/kandidaten_verdunkelungen.csv")
    regel = set(k.source_id)
    kand = set(k[k.bleibt_nach_1_bis_4 & (k.source_id != BEDECKER)].source_id)
    assert len(regel) == 31 and len(kand) == 13

    # ------------------------------------------------------------ 1. Farb-Kennzeichen
    m = pd.read_pickle(f"{DAT}/messreihen/alle_messreihen.pkl")[["source_id", "transit_proc_flags"]]
    m["g3"] = (m.transit_proc_flags.values.astype(int) & rg.PROC_FARBE) != 0
    je = m.groupby("source_id").g3.agg(["sum", "size"]).reindex(sf.source_id)
    anteil = (je["sum"] / je["size"]).values
    alle_g3, kein_g3 = anteil == 1.0, anteil == 0.0
    teils = ~alle_g3 & ~kein_g3
    roh_br = sf.roh_brauchbar.astype(bool).values
    roh30, sauber30 = bz.roh_besuche.values >= 30, bz.besuche.values >= 30
    print(f"\n1. Farb-Kennzeichen (G3): {int(m.g3.sum())} von {len(m)} Durchgaengen ({100 * m.g3.mean():.2f} Prozent)")
    print(f"   Sterne mit dem Kennzeichen an allen Durchgaengen: {int(alle_g3.sum())} ({100 * alle_g3.mean():.2f} Prozent); "
          f"an keinem: {int(kein_g3.sum())}; an einem Teil: {int(teils.sum())}")
    print(f"   davon (alle Durchgaenge) brauchbar: {int((alle_g3 & brauchbar).sum())}; "
          f"ohne Reinigung brauchbar: {int((alle_g3 & roh_br).sum())}; "
          f"mit mindestens 30 Besuchen ohne Reinigung: {int((alle_g3 & roh30).sum())}")
    nb = ~brauchbar
    print(f"   nicht brauchbar: {int(nb.sum())} Sterne; davon schon ohne Reinigung unter 30 Besuche: {int((nb & ~roh30).sum())}; "
          f"erst durch die Reinigung unter 30 Besuche: {int((nb & roh30 & ~sauber30).sum())} "
          f"(Farb-Kennzeichen an allen Durchgaengen: {int((nb & roh30 & ~sauber30 & alle_g3).sum())}, "
          f"andere: {int((nb & roh30 & ~sauber30 & ~alle_g3).sum())}); zu unruhig: {int((sauber30 & nb).sum())}")
    assert (nb & ~roh30).sum() + (nb & roh30 & ~sauber30).sum() + (sauber30 & nb).sum() == nb.sum()
    # Kreuztabelle: Zustand ohne Reinigung gegen Zustand mit Reinigung (die Reinigung kann einen Besuch
    # auch teilen, wenn sie eine mittlere Messung streicht; deshalb gibt es einzelne Sterne, die erst
    # mit Reinigung 30 Besuche erreichen)
    roh = np.where(~roh30, "zu wenige", np.where(roh_br, "brauchbar", "zu unruhig"))
    mit = np.where(~sauber30, "zu wenige", np.where(brauchbar, "brauchbar", "zu unruhig"))
    print("   Kreuztabelle ohne Reinigung (Zeilen) gegen mit Reinigung (Spalten):")
    print("   " + pd.crosstab(pd.Series(roh, name="ohne"), pd.Series(mit, name="mit")).to_string().replace("\n", "\n   "))
    print(f"   ohne Reinigung brauchbar: {int(roh_br.sum())}; davon mit Reinigung nicht mehr: {int((roh_br & nb).sum())} "
          f"(Farb-Kennzeichen: {int((roh_br & nb & alle_g3).sum())}); erst mit Reinigung brauchbar: {int((~roh_br & brauchbar).sum())}")
    print(f"   Sterne mit Farb-Kennzeichen: in einer der Doppelstern-Tabellen {100 * sf.doppel.values[alle_g3].mean():.0f} Prozent "
          f"(uebrige Sterne {100 * sf.doppel.values[~alle_g3].mean():.0f}), Nachbar innerhalb 5 Bogensekunden "
          f"{100 * sf.s1.values[alle_g3].mean():.0f} Prozent (uebrige {100 * sf.s1.values[~alle_g3].mean():.0f}), "
          f"RUWE ueber 1,4: {100 * (eig.ruwe.values[alle_g3] > 1.4).mean():.0f} Prozent (uebrige {100 * (eig.ruwe.values[~alle_g3] > 1.4).mean():.0f})")
    del m

    # --------------------------------------------- 2. Veraenderlichen-Kennzeichen
    flag = eig.phot_variable_flag.fillna("fehlt").values
    klasse = sf.phot_variable_best_class.fillna("ohne Klasse").values
    var = flag == "VARIABLE"
    print("\n2. Gaias Veraenderlichen-Kennzeichen (phot_variable_flag), ganze Stichprobe:",
          {w: int((flag == w).sum()) for w in sorted(set(flag))})
    print(f"   VARIABLE: {int(var.sum())} Sterne ({100 * var.mean():.1f} Prozent); nach bester Klasse:",
          pd.Series(klasse[var]).value_counts().to_dict())
    print(f"   SOLARLIKE oder in der Tabelle der Flecken-Rotation: {int((sf.solar | sf.rot).sum())} Sterne "
          f"({100 * (sf.solar | sf.rot).mean():.1f} Prozent); in der Flecken-Tabelle ohne Klasse SOLARLIKE: "
          f"{int((sf.rot & ~sf.solar).sum())}, davon in der Vergleichsmenge: {int((neff & sf.rot & ~sf.solar).sum())}")
    print(f"   Vergleichsmenge (brauchbar, Schritte 1, 2, 4 bestanden): {int(neff.sum())} Sterne, davon VARIABLE {int((neff & var).sum())} "
          f"(Klasse SOLARLIKE {int((neff & var & sf.solar.values).sum())}, ohne Klasse {int((neff & var & (klasse == 'ohne Klasse')).sum())})")
    ist_regel, ist_kand = sf.source_id.isin(regel).values, sf.source_id.isin(kand).values
    print(f"   von den 31 Sternen, die die Regel erfuellen, tragen VARIABLE: {int((ist_regel & var).sum())}; "
          f"von den 13 Kandidaten: {int((ist_kand & var).sum())}; der Bedeckungsstern aus TESS: "
          f"{flag[sf.source_id.values == BEDECKER][0]}")
    print("   Lesarten von Schritt 2 (bekannte Veraenderliche):")
    for name, maske in (("(a) wie umgesetzt", neff),
                        ("(b) zusaetzlich ohne Klasse SOLARLIKE und ohne Flecken-Tabelle", neff & ~sf.solar.values & ~sf.rot.values),
                        ("(c) ohne jeden Stern mit VARIABLE", neff & ~var)):
        print(f"      {name}: {int(maske.sum())} Sterne, {int((maske & ist_kand).sum())} Kandidaten")
    nur_klasse = brauchbar & ~sf.s1.values & ~sf.doppel.values & sf.ver.values & ~sf.s4.values
    a_ids = set(pd.read_csv(f"{ERG}/kandidaten_aufhellungen.csv").source_id) | set(pd.read_csv(f"{ERG}/kandidaten_trends.csv").source_id) | regel
    print(f"   allein wegen einer Klasse (nicht SOLARLIKE) oder der Bedeckungsstern-Tabelle in Schritt 2 aussortiert, sonst unauffaellig: "
          f"{int(nur_klasse.sum())} brauchbare Sterne {pd.Series(klasse[nur_klasse]).value_counts().to_dict()}; "
          f"davon erfuellen eine der drei Suchregeln: {int(sf.source_id[nur_klasse].isin(a_ids).sum())}")
    ohne_klasse = sf[ist_kand & (klasse == "ohne Klasse")].source_id.tolist()
    print(f"   Kandidaten ohne Klasse: {ohne_klasse}; ihr Kennzeichen: {[flag[sf.source_id.values == s][0] for s in ohne_klasse]}")

    # ------------------------------------- 3. Empfindlichkeit der Infrarot-Pruefung
    stich = pd.read_csv(f"{DAT}/stichprobe_dr4.csv")
    t, schwellen = infrarot.einteilen(stich.merge(pd.read_csv(f"{DAT}/infrarot_allwise.csv"), on="source_id", how="left"))
    t = t.set_index("source_id").reindex(sf.source_id).reset_index()
    assert (t.infrarot.values == sf.infrarot.values).all()          # dieselbe Einteilung wie im Lauf
    print(f"\n3. Infrarot-Pruefung, Schwellen wie im Lauf: 22 Mikrometer {schwellen['w4'][0]} Sigma, 12 Mikrometer {schwellen['w3'][0]} Sigma")
    for kanal, name in (("w4", "22 Mikrometer"), ("w3", "12 Mikrometer")):
        # Fehler der Farbe = Ueberschuss / (Ueberschuss in Vielfachen des Fehlers); kleinster nachweisbarer
        # Ueberschuss = Schwelle mal Fehler (in Groessenklassen), umgerechnet in Anteil am Licht des Sterns.
        fehler = (t["ex_" + kanal] / t["sigma_" + kanal]).abs().values
        grenze = 10 ** (0.4 * schwellen[kanal][0] * fehler) - 1
        pruefbar = np.isfinite(grenze)
        q = quantile(100 * grenze[pruefbar & brauchbar])
        qk = 100 * grenze[pruefbar & ist_kand]
        print(f"   {name}: pruefbar {int((pruefbar & brauchbar).sum())} brauchbare Sterne; kleinster nachweisbarer Ueberschuss "
              f"Median {q[1]:.0f} Prozent des Sternlichts (5 bis 95 Prozent der Sterne: {q[0]:.0f} bis {q[2]:.0f}); "
              f"Kandidaten: {int((pruefbar & ist_kand).sum())} pruefbar, {qk.min():.0f} bis {qk.max():.0f} Prozent (Median {np.median(qk):.0f})")
    print("   Infrarot-Einteilung der 13 Kandidaten:", pd.Series(t.infrarot.values[ist_kand]).value_counts().to_dict())

    # ---------------------------------------------------- 4. Anteil heisser Sterne
    teff = eig.teff.values
    hat = np.isfinite(teff)
    print(f"\n4. Temperatur: {int((neff & hat).sum())} der {int(neff.sum())} Sterne der Vergleichsmenge haben eine Angabe; "
          f"heisser als 5900 K: {int((neff & hat & (teff > 5900)).sum())} ({100 * (teff[neff & hat] > 5900).mean():.1f} Prozent)")
    p = (teff[neff & hat] > 5900).mean()
    print(f"   Wahrscheinlichkeit, dass keiner von 13 zufaellig gezogenen Sternen heisser ist: {(1 - p) ** 13:.3f}")
    sol = neff & hat & sf.solar.values
    print(f"   unter den Sternen der Klasse SOLARLIKE: {int((sol & (teff > 5900)).sum())} von {int(sol.sum())} "
          f"({100 * (teff[sol] > 5900).mean():.1f} Prozent); heissester Kandidat: {np.nanmax(teff[ist_kand]):.0f} K")
