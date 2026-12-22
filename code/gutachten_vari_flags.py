"""NACHTRAEGLICH (post hoc): Hat die Veraenderlichen-Auswertung von Gaia die Ereignis-Durchgaenge der 13 Kandidaten benutzt?

Anlass: Gutachten vom 21. Dezember 2026, Befunde G-012 und G-036. Zusatzplan 2
(festgeschrieben am 17.12.2026), Abschnitt D Punkt 5, sagt fuer jeden
Kandidaten zu, die Kennzeichnungen des Gaia-Teams an den Messungen des
Ereignisses anzugeben (vari_epoch_flags). Diese Pruefung fehlte im ersten
Entwurf des Papers und wird hier nachgeholt. Sie aendert nichts an der Suche
und an der Kandidatenliste.

Eingabe: daten/messreihen/gutachten/vari_flags_<source_id>.csv, geholt von
gutachten_gaia_abruf.py (DataLink-Produkt EPOCH_FLAGS_VARI von Gaia DR4). Je
Durchgang steht dort, ob die Veraenderlichen-Auswertung (VariPipe) die Messung
in G (g_rfov_ccd_used: je CCD), BP (bp_used) und RP (rp_used) benutzt hat.
Laut DR4-Dokumentation, Abschnitt 15.2.3.2, verwirft sie Durchgaenge unter
anderem als Doppel-Detektionen, in bestimmten Zeitbereichen und als Ausreisser.

Was gerechnet wird:
  1. Ereignis-Durchgaenge = gueltige G-Eintraege (Regel fuer Einzelmessungen),
     die zu den Besuchen des Ereignisses gehoeren (Zugehoerigkeit zum Besuch,
     kein Zeitfenster). Wie viele davon hat VariPipe in G benutzt, und wie
     viele der nicht benutzten sind Doppel-Detektionen?
  2. Dasselbe fuer alle uebrigen gueltigen Durchgaenge derselben Sterne.
  3. Die Regel der Hauptsuche nur mit den Durchgaengen, die VariPipe in G
     benutzt hat (BP und RP wie festgeschrieben), und zusaetzlich nur mit den
     in der jeweiligen Farbe benutzten Durchgaengen.

Aufruf im Ordner code:  python gutachten_vari_flags.py > ../ergebnisse/gutachten/vari_flags.log
Ausgabe: ../ergebnisse/gutachten/vari_flags_kandidaten.csv, vari_flags_durchgaenge.csv
"""
import numpy as np
import pandas as pd
import trefferquote as tq
import gutachten_gemeinsam as gg

ORDNER = "../daten/messreihen/gutachten"


def wahr(text):
    return str(text).strip().lower() == "true"


def lies_flags(sid):
    f = pd.read_csv(f"{ORDNER}/vari_flags_{sid}.csv")
    g = f.g_rfov_ccd_used.astype(str).str.strip("()[] ").str.split(",").apply(lambda x: sum(wahr(v) for v in x))
    return pd.DataFrame({"g_ccd": g.values, "bp": f.bp_used.apply(wahr).values, "rp": f.rp_used.apply(wahr).values},
                        index=f.transit_id.values.astype(np.int64))


if __name__ == "__main__":
    print("NACHTRAEGLICH (post hoc), Anlass: Gutachten vom 21.12.2026 (G-012, G-036). Aendert nichts an der festgeschriebenen Suche.")
    D = gg.lade(mit_kennung=True)
    ev = pd.read_csv(gg.ERG + "/kandidaten_verdunkelungen.csv")
    zeilen, durchgaenge = [], []
    bleibt_g, bleibt_alle = [], []
    for sid in gg.KANDIDATEN:
        nr_k = gg.NUMMER[sid]
        k = D["platz"][sid]
        i, j = D["anfang"][k], D["ende"][k]
        t = D["t"][i:j]
        kennung = D["kennung"][i:j]
        F = lies_flags(sid).reindex(kennung)
        ohne_zeile = F.g_ccd.isna().values
        ben_g = (F.g_ccd.fillna(0).values > 0)
        ben_bp, ben_rp = F.bp.fillna(False).values.astype(bool), F.rp.fillna(False).values.astype(bool)
        nr, gr, br, rr = gg.besuchsnummern(k)
        gueltig = nr >= 0
        paar = gg.paar_eintraege(t)
        tab = gg.tabelle(k)
        funde, info = gg.regel(tab)
        im_ev = np.zeros(j - i, bool)
        for e in funde:
            im_ev |= (nr >= e["i"]) & (nr <= e["j"])
        normal = np.median([np.median(gr[nr == v]) for v in range(nr.max() + 1)])
        sonst = gueltig & ~im_ev
        z = {"kandidat": nr_k, "source_id": sid, "eintraege": int(j - i), "zeilen_in_flags": int((~ohne_zeile).sum()),
             "gueltig": int(gueltig.sum()), "ereignis_durchgaenge": int(im_ev.sum()), "davon_benutzt": int((im_ev & ben_g).sum()),
             "nicht_benutzt_paar": int((im_ev & ~ben_g & paar).sum()), "nicht_benutzt_einzeln": int((im_ev & ~ben_g & ~paar).sum()),
             "uebrige_gueltige": int(sonst.sum()), "uebrige_benutzt": int((sonst & ben_g).sum())}
        for x in np.flatnonzero(im_ev):
            durchgaenge.append({"kandidat": nr_k, "tag": t[x], "g_prozent": 100 * (gr[x] / normal - 1), "g_benutzt": bool(ben_g[x]),
                                "ccd_benutzt": int(F.g_ccd.fillna(0).values[x]), "bp_benutzt": bool(ben_bp[x]), "rp_benutzt": bool(ben_rp[x]),
                                "paar_eintrag": bool(paar[x])})
        # Regel nur mit den von VariPipe benutzten Durchgaengen
        tab_g = gg.tabelle(k, ben_g)
        f_g, i_g = gg.regel(tab_g)
        # zusaetzlich BP und RP nur dort, wo VariPipe sie benutzt hat
        tq_t, g, bp, rp, g0, bp0, rp0 = tq.stern(k)
        tab_a = tq.besuchstabelle_schnell(tq_t[ben_g], *tq.bereinige_schnell(g[ben_g], np.where(ben_bp, bp, np.nan)[ben_g],
                                                                           np.where(ben_rp, rp, np.nan)[ben_g], g0[ben_g],
                                                                           (bp0 & ben_bp)[ben_g], (rp0 & ben_rp)[ben_g]))
        f_a, i_a = gg.regel(tab_a)
        z.update(besuche=len(tab["z"]), besuche_nur_benutzte=len(tab_g["z"]), streu_nur_benutzte=100 * i_g["streu"],
                 regel_nur_g_benutzte=bool(f_g), regel_alle_farben_benutzte=bool(f_a))
        bleibt_g.append(bool(f_g)); bleibt_alle.append(bool(f_a))
        zeilen.append(z)
        print(f"Kandidat {nr_k:2d}: {z['eintraege']} Eintraege, {z['zeilen_in_flags']} Zeilen in EPOCH_FLAGS_VARI; gueltig {z['gueltig']}; "
              f"Ereignis-Durchgaenge {z['ereignis_durchgaenge']}, davon in G benutzt {z['davon_benutzt']} "
              f"(nicht benutzt: {z['nicht_benutzt_paar']} Paar-Eintraege, {z['nicht_benutzt_einzeln']} einzelne); "
              f"uebrige gueltige {z['uebrige_gueltige']}, benutzt {z['uebrige_benutzt']}; nur mit benutzten: {z['besuche_nur_benutzte']} Besuche "
              f"(statt {z['besuche']}), Regel erfuellt: {'ja' if f_g else 'nein'} (auch BP/RP nur benutzte: {'ja' if f_a else 'nein'})")
    T = pd.DataFrame(zeilen)
    T.to_csv(gg.ZIEL + "/vari_flags_kandidaten.csv", index=False)
    Dg = pd.DataFrame(durchgaenge)
    Dg.to_csv(gg.ZIEL + "/vari_flags_durchgaenge.csv", index=False)
    print(f"\nAlle 13: Ereignis-Durchgaenge {T.ereignis_durchgaenge.sum()}, davon von VariPipe in G benutzt {T.davon_benutzt.sum()} "
          f"({100 * T.davon_benutzt.sum() / T.ereignis_durchgaenge.sum():.0f} %), nicht benutzt {T.ereignis_durchgaenge.sum() - T.davon_benutzt.sum()} "
          f"(davon Paar-Eintraege {T.nicht_benutzt_paar.sum()}, einzelne {T.nicht_benutzt_einzeln.sum()})")
    print(f"Uebrige gueltige Durchgaenge derselben Sterne: {T.uebrige_gueltige.sum()}, davon benutzt {T.uebrige_benutzt.sum()} "
          f"({100 * T.uebrige_benutzt.sum() / T.uebrige_gueltige.sum():.0f} %)")
    print("Einzelne (nicht in einem Paar stehende) Ereignis-Durchgaenge, die VariPipe nicht benutzt hat:")
    for r in Dg[~Dg.g_benutzt & ~Dg.paar_eintrag].itertuples():
        print(f"   Kandidat {r.kandidat:2d}, Tag {r.tag:.4f}: G {r.g_prozent:+.2f} %")
    print(f"Regel nur mit den in G benutzten Durchgaengen: {sum(bleibt_g)} der 13 erfuellen sie weiter "
          f"(nicht mehr: {', '.join(str(n + 1) for n, b in enumerate(bleibt_g) if not b)})")
    print(f"Regel, wenn auch BP und RP nur aus benutzten Durchgaengen stammen: {sum(bleibt_alle)} der 13 "
          f"(nicht mehr: {', '.join(str(n + 1) for n, b in enumerate(bleibt_alle) if not b)})")
