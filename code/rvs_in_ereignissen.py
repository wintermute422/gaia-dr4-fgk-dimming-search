"""Hat Gaias eigener Spektrograph (RVS) die 13 Kandidaten waehrend ihrer Ereignisse aufgenommen?

NACHTRAEGLICH (post hoc), 23. Dezember 2026. Anlass: elfte Runde des internen
Gutachtens, Restpunkt X-1. Aendert nichts an der festgeschriebenen Suche.

Hintergrund: Anhang D des Papers sagte, keines der veroeffentlichten Spektren
der Kandidaten 6, 10 und 13 stamme aus einem Ereignis. Das gilt fuer die
Spektren vom Boden (HARPS, SOPHIE, Strassmeier et al.). Gaia nimmt helle Sterne
bei einem Teil der Durchgaenge aber auch mit dem Spektrographen RVS auf
(846 bis 870 nm). DR4 fuehrt jeden dieser Durchgaenge in der Tabelle
gaiadr4.rvs_transit_description (je Durchgang drei Detektoren mit den Angaben
"gueltig" und "in das mittlere Spektrum eingegangen").

Was hier gerechnet wird:
  1. Die Tabelle wird fuer die 13 Kandidaten ohne Anmeldung am Gaia-Archiv
     abgefragt (ADQL ueber TAP; uebermittelt werden nur die 13 Kennnummern).
  2. Jeder RVS-Durchgang wird einem Eintrag der Einzelphotometrie zugeordnet,
     und zwar ueber die Kennnummer des Durchgangs (transit_id), nicht ueber die
     Zeit. Die Tabelle nennt die Zeit nur als Bordzeit (Nanosekunden); fuer
     RVS-Durchgaenge ohne Eintrag in der Einzelphotometrie wird die Bordzeit
     mit einer Geraden umgerechnet, die an den zugeordneten Durchgaengen
     desselben Sterns bestimmt ist.
  3. Ein Durchgang gehoert zu einem Ereignis, wenn er zu einem der Besuche des
     Ereignisses gehoert (Besuche wie in der Suche; Zeitspanne vom ersten bis
     zum letzten gueltigen Durchgang des Besuchs, wie in ereignisbesuche.py).
  4. Gezaehlt wird je Kandidat und je Besuch des Ereignisses: RVS-Durchgaenge
     und davon gueltige. "Gueltig" heisst hier: mindestens einer der drei
     Detektoren ist als gueltig UND als in das mittlere Spektrum eingegangen
     gekennzeichnet. Die strengere Lesart (alle drei) wird mit ausgegeben.
  5. Aus gaiadr4.all_source_flags: Haelt DR4 fuer die Kandidaten
     Epochenspektren des RVS, Epochen-Radialgeschwindigkeiten und
     Epochenspektren in BP und RP bereit? Achtung: has_epoch_rvs ist dort
     keine Ja/Nein-Angabe, sondern eine Zahl von 0 bis 3 (0 = keine; die
     Bedeutung der Werte 1 bis 3 habe ich nicht nachgeschlagen). Gezaehlt wird
     "groesser als 0", der Wert selbst wird mit ausgegeben.
  6. Die Tabelle fuehrt manche Durchgaenge doppelt (zwei Kennnummern, Zeiten
     weniger als 5 Sekunden auseinander, wie bei der Einzelphotometrie).
     Ausgegeben wird deshalb auch die Zahl der Durchgaenge mit verschiedenen
     Zeiten. Fuer die gueltigen Aufnahmen macht das keinen Unterschied, das
     wird geprueft.

Die Epochenspektren selbst werden hier NICHT geholt und NICHT ausgewertet.

Eingaben:  ../daten/messreihen/ (Einzelphotometrie, nicht im Archiv),
           ../ergebnisse/kandidaten_verdunkelungen.csv
Abrufe:    ../daten/katalogabgleich/rvs/ (gespeicherte Antworten des Archivs)
Ausgaben:  ../ergebnisse/rvs_in_ereignissen.csv         (je Besuch eines Ereignisses)
           ../ergebnisse/rvs_in_ereignissen_zahlen.csv  (Kennzahlen fuer das Paper)

Aufruf im Ordner code:  python rvs_in_ereignissen.py
"""
import io
import os
import time

import numpy as np
import pandas as pd
import requests

import gutachten_gemeinsam as gg

TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
ABRUF = "../daten/katalogabgleich/rvs"
TAG_NULL_JAHR = 2010.0            # Zeiten der Einzelphotometrie: Tage seit 2010-01-01 (TCB)


def abfrage(adql, datei, versuche=4):
    """Anonyme synchrone ADQL-Abfrage am Gaia-Archiv; die Antwort wird gespeichert und beim naechsten Lauf wiederverwendet."""
    ziel = f"{ABRUF}/{datei}"
    if not (os.path.exists(ziel) and os.path.getsize(ziel) > 0):
        letzter = ""
        for v in range(versuche):
            try:
                r = requests.post(TAP, data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql}, timeout=110)
                if r.status_code == 200 and not r.text.lstrip().startswith("<"):
                    with open(ziel, "w", encoding="utf-8") as f:
                        f.write(r.text)
                    break
                letzter = f"HTTP {r.status_code}"
            except Exception as fehler:                                   # Netzfehler: noch einmal versuchen
                letzter = str(fehler)
            time.sleep(5 * (v + 1))
        else:
            raise RuntimeError(f"Abfrage fehlgeschlagen ({letzter}): {adql[:80]}")
    return pd.read_csv(ziel)


def feld(text, typ):
    """'(a, b, c)' aus der Antwort des Archivs als Liste."""
    teile = [x.strip() for x in str(text).strip("()[] ").split(",") if x.strip() != ""]
    if typ is bool:
        return [x.lower() == "true" for x in teile]
    return [typ(x) for x in teile]


def jahr(tag):
    return TAG_NULL_JAHR + tag / 365.25


if __name__ == "__main__":
    print("NACHTRAEGLICH (post hoc), Anlass: elfte Runde des Gutachtens (X-1). Aendert nichts an der festgeschriebenen Suche.")
    os.makedirs(ABRUF, exist_ok=True)
    liste = ",".join(str(s) for s in gg.KANDIDATEN)
    R = abfrage(f"SELECT source_id, transit_id, is_ccd_valid, ccd_invalid_reason, ccd_used_in_combine, ccd_obs_times "
                f"FROM gaiadr4.rvs_transit_description WHERE source_id IN ({liste})", "rvs_transit_description_13.csv")
    F = abfrage(f"SELECT source_id, has_epoch_rvs, has_epoch_rv, has_epoch_xp, has_rvs, has_epoch_photometry "
                f"FROM gaiadr4.all_source_flags WHERE source_id IN ({liste})", "all_source_flags_13.csv")
    Q = abfrage(f"SELECT source_id, rv_nb_transits, radial_velocity, radial_velocity_error "
                f"FROM gaiadr4.gaia_source WHERE source_id IN ({liste})", "gaia_source_rv_13.csv")
    assert set(R.source_id) <= set(gg.KANDIDATEN) and len(F) == 13 and len(Q) == 13
    R["gueltig_ccd"] = R.is_ccd_valid.apply(lambda x: feld(x, bool))
    R["benutzt_ccd"] = R.ccd_used_in_combine.apply(lambda x: feld(x, bool))
    assert (R.gueltig_ccd.apply(len) == 3).all() and (R.benutzt_ccd.apply(len) == 3).all()
    R["gueltig"] = [any(a and b for a, b in zip(g, u)) for g, u in zip(R.gueltig_ccd, R.benutzt_ccd)]          # mindestens ein Detektor
    R["gueltig_alle"] = [all(a and b for a, b in zip(g, u)) for g, u in zip(R.gueltig_ccd, R.benutzt_ccd)]     # alle drei Detektoren
    R["nur_gueltig"] = R.gueltig_ccd.apply(any)                                                                # gueltig, gleich ob benutzt
    R["bordzeit"] = R.ccd_obs_times.apply(lambda x: float(np.mean(feld(x, int))))                              # Nanosekunden
    assert not R.duplicated(["source_id", "transit_id"]).any()

    D = gg.lade(mit_kennung=True)
    ev = pd.read_csv(gg.ERG + "/kandidaten_verdunkelungen.csv").set_index("source_id")
    zeilen, je_kandidat = [], []
    ohne_eintrag_gesamt, abw_max = 0, 0.0
    for sid in gg.KANDIDATEN:
        nr_k = gg.NUMMER[sid]
        k = D["platz"][sid]
        i, j = D["anfang"][k], D["ende"][k]
        t, kennung = D["t"][i:j], D["kennung"][i:j]
        nr, gr, _, _ = gg.besuchsnummern(k)
        tab = gg.tabelle(k)
        funde, _ = gg.regel(tab)
        assert len(funde) == 1, (nr_k, len(funde))                         # jeder Kandidat hat genau ein Ereignis
        e = funde[0]
        assert abs(tab["z"][e["i"]] - ev.beginn[sid]) < 1e-3 and abs(tab["z"][e["j"]] - ev.ende[sid]) < 1e-3
        normal = np.median([np.median(gr[nr == v]) for v in range(nr.max() + 1)])
        besuche = list(range(e["i"], e["j"] + 1))
        spanne = {v: (t[nr == v].min(), t[nr == v].max()) for v in besuche}
        r = R[R.source_id == sid].copy()
        platz = {int(x): n for n, x in enumerate(kennung)}
        r["eintrag"] = r.transit_id.map(platz)                             # Platz des Durchgangs in der Einzelphotometrie
        hat = r.eintrag.notna()
        # Bordzeit -> Tage: Gerade an den Durchgaengen mit Eintrag und Zeit
        ix = r.eintrag[hat].astype(int).values
        gut = np.isfinite(t[ix])
        a, b = np.polyfit(r.bordzeit[hat].values[gut], t[ix][gut], 1)
        r["tag"] = a * r.bordzeit + b
        # doppelt gefuehrte Durchgaenge: weniger als 5 Sekunden nach dem vorigen (nach der Zeit sortiert)
        o = np.argsort(r.tag.values, kind="stable")
        dopp = np.zeros(len(r), bool)
        dopp[o[1:]] = np.diff(r.tag.values[o]) * 86400.0 < gg.PAAR_SEKUNDEN
        r["doppelt"] = dopp
        # gueltige Aufnahmen, deren Vorgaenger (weniger als 5 Sekunden frueher) ebenfalls gueltig ist: dieselbe Aufnahme zweimal gezaehlt?
        vor_gueltig = np.zeros(len(r), bool)
        vor_gueltig[o[1:]] = r.gueltig.values[o[:-1]]
        r["gueltig_doppelt"] = r.doppelt & r.gueltig & vor_gueltig
        abw = np.abs(r.tag[hat].values[gut] - t[ix][gut]) * 1440.0         # Minuten
        abw_max = max(abw_max, float(abw.max()))
        ohne_eintrag_gesamt += int((~hat).sum())
        # Zugehoerigkeit zu einem Besuch des Ereignisses: ueber den Eintrag (Besuchsnummer), sonst ueber die Zeitspanne
        r["besuch"] = -1
        for n, z in r.iterrows():
            v = -1
            if pd.notna(z.eintrag) and nr[int(z.eintrag)] in besuche:
                v = int(nr[int(z.eintrag)])
            else:
                zeit = t[int(z.eintrag)] if pd.notna(z.eintrag) and np.isfinite(t[int(z.eintrag)]) else z.tag
                for w, (x0, x1) in spanne.items():
                    if x0 - 5 / 1440 <= zeit <= x1 + 5 / 1440:
                        v = w
            r.loc[n, "besuch"] = v
        im_ev = r.besuch >= 0
        for v in besuche:
            rv = r[r.besuch == v]
            zeilen.append({"kandidat": nr_k, "source_id": sid, "tag": float(tab["z"][v]), "jahr": round(jahr(float(tab["z"][v])), 3),
                           "g_prozent": round(100 * (np.median(gr[nr == v]) / normal - 1), 2), "durchgaenge_g": int((nr == v).sum()),
                           "rvs_durchgaenge": len(rv), "rvs_gueltig": int(rv.gueltig.sum()), "rvs_gueltig_alle_drei": int(rv.gueltig_alle.sum())})
        f = F[F.source_id == sid].iloc[0]
        q = Q[Q.source_id == sid].iloc[0]
        je_kandidat.append({"kandidat": nr_k, "source_id": sid, "rvs_durchgaenge": len(r), "rvs_gueltig": int(r.gueltig.sum()),
                            "rvs_gueltig_alle_drei": int(r.gueltig_alle.sum()), "rvs_nur_gueltig": int(r.nur_gueltig.sum()),
                            "ohne_eintrag_photometrie": int((~hat).sum()), "verschiedene_zeiten": int((~r.doppelt).sum()),
                            "im_ereignis": int(im_ev.sum()), "im_ereignis_verschiedene_zeiten": int((im_ev & ~r.doppelt).sum()),
                            "gueltig_doppelt": int(r.gueltig_doppelt.sum()), "gueltig_doppelt_im_ereignis": int((im_ev & r.gueltig_doppelt).sum()),
                            "im_ereignis_gueltig": int((im_ev & r.gueltig).sum()),
                            "rv_nb_transits": (int(q.rv_nb_transits) if pd.notna(q.rv_nb_transits) else -1),
                            "has_epoch_rvs": int(f.has_epoch_rvs), "has_epoch_rv": str(f.has_epoch_rv).lower() == "true",
                            "has_epoch_xp": str(f.has_epoch_xp).lower() == "true"})
        z = je_kandidat[-1]
        print(f"Kandidat {nr_k:2d}: {z['rvs_durchgaenge']} RVS-Durchgaenge, gueltig {z['rvs_gueltig']} (alle drei Detektoren {z['rvs_gueltig_alle_drei']}; "
              f"rv_nb_transits {z['rv_nb_transits']}); ohne Eintrag in der Einzelphotometrie {z['ohne_eintrag_photometrie']}; "
              f"im Ereignis {z['im_ereignis']}, davon gueltig {z['im_ereignis_gueltig']}; "
              + "; ".join(f"{x['jahr']:.3f} ({x['g_prozent']:+.1f} %): {x['rvs_gueltig']} von {x['rvs_durchgaenge']}" for x in zeilen if x["kandidat"] == nr_k)
              + f"; has_epoch_rvs {z['has_epoch_rvs']}, Epochen-RV {z['has_epoch_rv']}, Epochen-XP {z['has_epoch_xp']}", flush=True)
    B = pd.DataFrame(zeilen)
    K = pd.DataFrame(je_kandidat)
    B.to_csv(gg.ERG + "/rvs_in_ereignissen.csv", index=False)
    tief13 = B[B.kandidat == 13].sort_values("g_prozent").iloc[0]
    mit = K[K.im_ereignis_gueltig > 0]
    ohne = K[K.im_ereignis_gueltig == 0]
    Z = {"n_kandidaten": len(K), "rvs_durchgaenge": int(K.rvs_durchgaenge.sum()), "rvs_gueltig": int(K.rvs_gueltig.sum()),
         "rvs_gueltig_alle_drei": int(K.rvs_gueltig_alle_drei.sum()), "rvs_verschiedene_zeiten": int(K.verschiedene_zeiten.sum()),
         "im_ereignis_verschiedene_zeiten": int(K.im_ereignis_verschiedene_zeiten.sum()), "gueltig_doppelt": int(K.gueltig_doppelt.sum()),
         "gueltig_doppelt_im_ereignis": int(K.gueltig_doppelt_im_ereignis.sum()), "ereignis_besuche": len(B),
         "im_ereignis": int(K.im_ereignis.sum()), "im_ereignis_gueltig": int(K.im_ereignis_gueltig.sum()),
         "im_ereignis_gueltig_alle_drei": int(B.rvs_gueltig_alle_drei.sum()),
         "kandidaten_mit_gueltig_im_ereignis": len(mit), "kandidaten_ohne": " ".join(str(x) for x in ohne.kandidat),
         "k13_gueltig": int(K.rvs_gueltig[K.kandidat == 13].iloc[0]), "k13_im_ereignis_gueltig": int(K.im_ereignis_gueltig[K.kandidat == 13].iloc[0]),
         "k13_tiefster_besuch_gueltig": int(tief13.rvs_gueltig), "k13_tiefster_besuch_prozent": float(tief13.g_prozent),
         "k13_rv_nb_transits": int(K.rv_nb_transits[K.kandidat == 13].iloc[0]),
         "gueltig_gleich_rv_nb_transits": int((K.rvs_gueltig == K.rv_nb_transits).sum()),
         "n_has_epoch_rvs": int((K.has_epoch_rvs > 0).sum()), "has_epoch_rvs_werte": " ".join(str(x) for x in sorted(set(K.has_epoch_rvs))), "n_has_epoch_rv": int(K.has_epoch_rv.sum()), "n_has_epoch_xp": int(K.has_epoch_xp.sum()),
         "ohne_eintrag_photometrie": ohne_eintrag_gesamt, "bordzeit_abweichung_max_minuten": round(abw_max, 2),
         "sonst_gueltig_min": int((mit.rvs_gueltig - mit.im_ereignis_gueltig).min()), "sonst_gueltig_max": int((mit.rvs_gueltig - mit.im_ereignis_gueltig).max()),
         "abruf": time.strftime("%Y-%m-%d", time.gmtime(os.path.getmtime(f"{ABRUF}/rvs_transit_description_13.csv")))}
    pd.DataFrame({"groesse": list(Z), "wert": [str(v) for v in Z.values()]}).to_csv(gg.ERG + "/rvs_in_ereignissen_zahlen.csv", index=False)
    print(f"\nAlle 13: {Z['rvs_durchgaenge']} RVS-Durchgaenge ({Z['rvs_verschiedene_zeiten']} mit verschiedenen Zeiten; im Ereignis {Z['im_ereignis_verschiedene_zeiten']}).")
    print(f"Gueltige Aufnahmen, deren Vorgaenger weniger als 5 Sekunden frueher ebenfalls gueltig ist: {Z['gueltig_doppelt']} (im Ereignis: {Z['gueltig_doppelt_im_ereignis']}).")
    print(f"Alle 13: {Z['rvs_durchgaenge']} RVS-Durchgaenge, {Z['rvs_gueltig']} gueltig (alle drei Detektoren: {Z['rvs_gueltig_alle_drei']}). "
          f"In den {Z['ereignis_besuche']} Besuchen der Ereignisse: {Z['im_ereignis']} RVS-Durchgaenge, davon gueltig {Z['im_ereignis_gueltig']} "
          f"(alle drei Detektoren: {Z['im_ereignis_gueltig_alle_drei']}), bei {Z['kandidaten_mit_gueltig_im_ereignis']} Kandidaten; "
          f"ohne gueltige Aufnahme im Ereignis: Kandidaten {Z['kandidaten_ohne']}.")
    print(f"Kandidat 13: {Z['k13_gueltig']} gueltige Durchgaenge (rv_nb_transits {Z['k13_rv_nb_transits']}), davon {Z['k13_im_ereignis_gueltig']} im Ereignis, "
          f"{Z['k13_tiefster_besuch_gueltig']} im tiefsten Besuch ({Z['k13_tiefster_besuch_prozent']:+.1f} %).")
    print(f"Gueltige Durchgaenge gleich rv_nb_transits des Sternkatalogs bei {Z['gueltig_gleich_rv_nb_transits']} von 13 Kandidaten.")
    print(f"RVS-Durchgaenge ohne Eintrag in der Einzelphotometrie: {Z['ohne_eintrag_photometrie']}; groesste Abweichung der umgerechneten Bordzeit "
          f"an den zugeordneten Durchgaengen: {Z['bordzeit_abweichung_max_minuten']} Minuten.")
    print(f"DR4 haelt bereit: Epochenspektren des RVS bei {Z['n_has_epoch_rvs']} (has_epoch_rvs = {Z['has_epoch_rvs_werte']}), Epochen-Radialgeschwindigkeiten bei {Z['n_has_epoch_rv']}, "
          f"Epochenspektren in BP/RP bei {Z['n_has_epoch_xp']} der 13 Kandidaten. Nicht abgerufen, nicht ausgewertet.")
