#!/usr/bin/env python3
"""Nachbarsterne in den Durchgaengen der Ereignisse (nachtraeglich, post hoc).

Frage: Zeigen andere Sterne, die Gaias Spektrograph in denselben Durchgaengen
aufgenommen hat wie die Kandidaten waehrend ihrer Ereignisse, dort ebenfalls
aufgefuellte Kalziumkerne? Dann laege die Ursache im Durchgang (Untergrund,
Abbildung, Eichung) und nicht im Stern.

Die Probe (dort "C4"), ihre Urteilsregel und die Auswahl der Nachbarn stammen
aus der internen Begutachtung (Plan gutachten/nachpruefung/z4_plan_grvs.md,
Nachtraege 3 und 4): helle Sterne (G < 11) mit Spektren je Durchgang im Umkreis
von 0,7 Grad, innerhalb von 3 Minuten aufgenommen, je Ereignis-Durchgang
hoechstens die drei naechsten mit gueltiger Radialgeschwindigkeit und gueltigem
G_RVS. Dieses Programm uebernimmt die Auswahlliste und die Abrufe der
Begutachtung, prueft an den Werten je Durchgang, dass die Auswahl die Regel
erfuellt, und rechnet alles Weitere selbst, ohne den Programmtext der
Begutachtung: Vorlage, K, Streuung, z, Mittel, Zufallsprobe.

Eingabe (nicht im Archiv, wie Messreihen behandelt):
  ../daten/messreihen/rvs_epochen/nachbarn/auswahl_gutachter.csv
  ../daten/messreihen/rvs_epochen/nachbarn/spektren_K*.bin, param_*.bin
  ../daten/messreihen/rvs_epochen/rvs_spektren_durchgaenge.csv   (von rvs_spektren_ereignisse.py)
  ../ergebnisse/rvs_spektren_kandidaten.csv
Ausgabe: ../ergebnisse/rvs_spektren_nachbarn.csv (je Aufnahme), _kandidaten.csv,
         _zahlen.csv, .log
Aufruf im Ordner code:  python3 rvs_spektren_nachbarn.py
"""
import glob
import io
import zipfile

import numpy as np
import pandas as pd
from scipy import stats

import gutachten_gemeinsam as gg
import rvs_spektren_ereignisse as rs

ERG = "../ergebnisse"
ORDNER = "../daten/messreihen/rvs_epochen/nachbarn"
MIN_VERGLEICH = 10          # Vergleichsspektren je Nachbar: so viele hat jeder der 13 Kandidaten mindestens
MIN_VARIANTE = 5            # Variante: die Grenze von rvs_spektren_ereignisse.py
MINUTEN = 3.0
ZUEGE = 200_000
STARTWERT = 20261223 + 4

zeilen = []


def sag(text=""):
    print(text)
    zeilen.append(text)


def lies_alles():
    """Spektren {source_id: {transit_id: flux}} und Werte je Durchgang aller Nachbarn aus den Abrufen der Begutachtung."""
    sp = {}
    for datei in sorted(glob.glob(f"{ORDNER}/spektren_K*.bin")):
        z = zipfile.ZipFile(datei)
        for n in z.namelist():
            d = pd.read_csv(io.BytesIO(z.read(n)))
            assert len(d) == 961 and np.allclose(d.wavelength.values, rs.WELLE) and d.transit_id.nunique() == 1 and d.source_id.nunique() == 1
            sid, tid = int(d.source_id.iloc[0]), int(d.transit_id.iloc[0])
            neu = d.flux.values.astype(float)
            if tid in sp.setdefault(sid, {}):
                assert np.array_equal(sp[sid][tid], neu, equal_nan=True), "zwei Abrufe desselben Spektrums weichen ab"
            sp[sid][tid] = neu
    teile = []
    for datei in sorted(glob.glob(f"{ORDNER}/param_*.bin")):
        z = zipfile.ZipFile(datei)
        teile += [pd.read_csv(io.BytesIO(z.read(n))) for n in z.namelist()]
    par = pd.concat(teile, ignore_index=True).drop_duplicates(["source_id", "transit_id"])
    for k in ("rv_validity_flag", "grvs_validity_flag"):
        par[k] = par[k].astype(str).str.lower() == "true"
    return sp, par


def nachbar(sid, sp, par, gemeinsam):
    """K aller Spektren eines Nachbarn mit gueltigem G_RVS; Vorlage ohne die gemeinsamen Durchgaenge."""
    p = par[par.source_id == sid].set_index("transit_id")
    rv = float(p.radial_velocity[p.rv_validity_flag].median())
    _, je, fern = rs.fenster(rv)
    gueltig = [t for t in sp[sid] if t in p.index and bool(p.grvs_validity_flag[t])]
    aussen = [t for t in gueltig if t not in gemeinsam]
    if len(aussen) < MIN_VARIANTE:
        return None
    vorlage = np.nanmedian(np.array([sp[sid][t] for t in aussen]), axis=0)
    werte = {t: rs.messe(sp[sid][t], vorlage, je, fern) for t in gueltig}
    ka = np.array([werte[t]["K"] for t in aussen]); fa = np.array([werte[t]["f"] for t in aussen])
    kern = float(np.nanmean([np.nanmean(vorlage[k[0]]) for k in je]))
    # Variante: jedes Vergleichsspektrum gegen eine Vorlage, die es selbst nicht enthaelt (wie das Spektrum des gemeinsamen Durchgangs)
    stapel = np.array([sp[sid][t] for t in aussen])
    ohne = [rs.messe(stapel[i], np.nanmedian(np.delete(stapel, i, axis=0), axis=0), je, fern) for i in range(len(aussen))]
    ko = np.array([x["K"] for x in ohne]); fo = np.array([x["f"] for x in ohne])
    return {"n": int(np.isfinite(ka).sum()), "median": float(np.nanmedian(ka)), "s": float(rs.mad(ka)), "aussen": ka[np.isfinite(ka)] - np.nanmedian(ka),
            "werte": werte, "f_median": float(np.nanmedian(fa)), "f_s": float(rs.mad(fa)), "kernfluss": kern,
            "median_ohne": float(np.nanmedian(ko)), "s_ohne": float(rs.mad(ko)), "f_median_ohne": float(np.nanmedian(fo)), "f_s_ohne": float(rs.mad(fo))}


def gewichtet(x, s):
    w = 1.0 / np.asarray(s, float) ** 2
    return float(np.sum(w * np.asarray(x, float)) / w.sum()), float(w.sum() ** -0.5)


def auswerten(tab, name, rng, D):
    """Kennzahlen fuer eine Liste von Nachbar-Aufnahmen."""
    z = tab.z.values
    m, f = gewichtet(tab.K_minus_median.values, tab.s.values)
    w = 1.0 / tab.s.values ** 2
    zufall = np.zeros(ZUEGE)
    for g, a in zip(w, tab.aussen):
        zufall += g * a[rng.integers(0, len(a), ZUEGE)]
    zufall /= w.sum()
    aus = {"aufnahmen": len(tab), "sterne": int(tab.nachbar.nunique()), "durchgaenge": int(tab.kand_transit.nunique()), "kandidaten": int(tab.kandidat.nunique()),
           "z_mittel": float(z.mean()), "z_fehler": float(len(z) ** -0.5), "z_fehler_streuung": float(z.std(ddof=1) / np.sqrt(len(z))),
           "z_groesster": float(z.max()), "z_kleinster": float(z.min()), "z_ueber3": int((z > 3).sum()), "z_positiv": int((z > 0).sum()),
           "z_positiv_p": float(stats.binom.sf((z > 0).sum() - 1, len(z), 0.5)), "K_mittel": m, "K_fehler_formal": f, "K_zufall_streuung": float(zufall.std()),
           "K_zufall_mindestens": float((zufall >= m).mean()), "K_zufall_betrag": float((np.abs(zufall) >= abs(m)).mean()),
           "zf_mittel": float(tab.z_f.mean()), "zf_fehler": float(len(tab) ** -0.5), "z_ohne_mittel": float(tab.z_ohne.mean()),
           "z_ohne_groesster": float(tab.z_ohne.max()), "zf_ohne_mittel": float(tab.z_f_ohne.mean())}
    sag(f"{name}: {len(tab)} Aufnahmen von {aus['sterne']} Sternen zu {aus['durchgaenge']} Durchgaengen von {aus['kandidaten']} Kandidaten")
    sag(f"   z: Mittel {aus['z_mittel']:+.2f} +- {aus['z_fehler']:.2f} (aus der Streuung: {aus['z_fehler_streuung']:.2f}), groesster {aus['z_groesster']:+.2f}, "
        f"kleinster {aus['z_kleinster']:+.2f}, ueber 3: {aus['z_ueber3']}, positiv {aus['z_positiv']} (P = {aus['z_positiv_p']:.2f})")
    sag(f"   K minus Median, gewichtet: {m:+.4f} +- {f:.4f} (formal); Zufallsauswahlen aus anderen Durchgaengen derselben Sterne: Streuung "
        f"{aus['K_zufall_streuung']:.4f}, mindestens so gross {100 * aus['K_zufall_mindestens']:.1f} %, dem Betrag nach {100 * aus['K_zufall_betrag']:.1f} %")
    sag(f"   uebrige Linien der Nachbarn: Mittel von z_f {aus['zf_mittel']:+.2f} +- {aus['zf_fehler']:.2f}")
    sag(f"   mit Vorlagen ohne das jeweilige Vergleichsspektrum: Mittel von z {aus['z_ohne_mittel']:+.2f}, groesster {aus['z_ohne_groesster']:+.2f}; "
        f"uebrige Linien: Mittel von z_f {aus['zf_ohne_mittel']:+.2f}")
    # je Kandidat: Mittel der Nachbarn und D minus Nachbarn
    je = []
    for nr, d in tab.groupby("kandidat"):
        mn, fn = gewichtet(d.K_minus_median.values, d.s.values)
        dk = D[D.nr == nr].iloc[0]
        je.append({"nr": int(nr), "aufnahmen": len(d), "nachbarn_K": mn, "nachbarn_fehler": fn, "D": float(dk.D), "D_fehler": float(dk.fehler),
                   "D_minus_nachbarn": float(dk.D - mn), "fehler": float(np.hypot(dk.fehler, fn)), "z": "; ".join(f"{x:+.1f}" for x in d.z)})
    je = pd.DataFrame(je)
    mm, ff = gewichtet(je.D_minus_nachbarn.values, je.fehler.values)
    aus.update({"D_minus_nachbarn": mm, "D_minus_nachbarn_fehler": ff, "D_minus_nachbarn_positiv": int((je.D_minus_nachbarn > 0).sum()),
                "anteil_am_ueberschuss": float(m / gewichtet(D.D.values, D.fehler.values)[0])})
    sag(f"   D minus Nachbarn je Kandidat, gewichtet: {mm:+.4f} +- {ff:.4f}; positiv bei {aus['D_minus_nachbarn_positiv']} von {len(je)}; "
        f"Mittel der Nachbarn = {100 * aus['anteil_am_ueberschuss']:.0f} % des Ueberschusses der Kandidaten")
    return aus, je


def main():
    rng = np.random.default_rng(STARTWERT)
    sp, par = lies_alles()
    wahl = pd.read_csv(f"{ORDNER}/auswahl_gutachter.csv", dtype={"nachbar": np.int64, "kand_transit": np.int64, "nachbar_transit": np.int64})
    kand = pd.read_csv("../daten/messreihen/rvs_epochen/rvs_spektren_durchgaenge.csv")
    ev = kand[kand.im_ereignis & kand.gewertet & np.isfinite(kand.K)]
    D = pd.read_csv(f"{ERG}/rvs_spektren_kandidaten.csv")
    D = D[D.groesse == "K"].reset_index(drop=True)
    sag(f"Auswahl der Begutachtung: {len(wahl)} Aufnahmen von {wahl.nachbar.nunique()} Sternen; Abrufe: {len(sp)} Sterne mit Spektren, "
        f"{sum(len(v) for v in sp.values())} Spektren, Werte je Durchgang fuer {par.source_id.nunique()} Sterne")

    # --- Pruefung der Auswahl an den Werten je Durchgang -------------------------
    assert set(wahl.kand_transit) == set(ev.transit_id.astype(np.int64)), "die Auswahl deckt nicht genau die Ereignis-Durchgaenge der Hauptfassung"
    assert set(wahl.kandidat) == set(ev.nr) and (wahl.groupby("kand_transit").size() <= 3).all()
    zeit_k = dict(zip(ev.transit_id.astype(np.int64), ev.zeit)); nr_k = dict(zip(ev.transit_id.astype(np.int64), ev.nr))
    pi = par.set_index(["source_id", "transit_id"])
    dt = []
    for w in wahl.itertuples():
        q = pi.loc[(w.nachbar, w.nachbar_transit)]
        assert nr_k[w.kand_transit] == w.kandidat and bool(q.grvs_validity_flag) and bool(q.rv_validity_flag) and int(q.grvs_invalid_reason) == 0
        assert w.nachbar not in gg.NUMMER and w.g_mag < 11 and w.abstand_grad <= 0.7
        dt.append((float(q.obs_time_rv) - zeit_k[w.kand_transit]) * 1440.0)
    wahl["dt_min"] = dt
    assert (wahl.dt_min.abs() <= MINUTEN).all(), wahl.dt_min.abs().max()
    sag(f"Auswahl geprueft: alle {len(wahl)} Aufnahmen mit gueltiger Radialgeschwindigkeit und gueltigem G_RVS, G < 11, hoechstens "
        f"{wahl.abstand_grad.max():.2f} Grad und {60 * wahl.dt_min.abs().max():.0f} s vom Kandidaten (eigene Zeiten aus obs_time_rv)")

    # --- K je Nachbar -------------------------------------------------------------
    tab = []
    for sid, d in wahl.groupby("nachbar"):
        r = nachbar(int(sid), sp, par, set(d.nachbar_transit)) if int(sid) in sp else None
        for w in d.itertuples():
            if r is None or w.nachbar_transit not in r["werte"]:
                sag(f"   ohne Wert: Nachbar {sid} von Kandidat {w.kandidat} ({'kein Spektrum' if int(sid) not in sp else 'zu wenige Vergleichsspektren'})")
                continue
            x = r["werte"][w.nachbar_transit]
            tab.append({"kandidat": w.kandidat, "kand_transit": w.kand_transit, "nachbar": int(sid), "nachbar_transit": w.nachbar_transit, "g_mag": w.g_mag,
                        "abstand_grad": w.abstand_grad, "dt_s": 60 * w.dt_min, "n_vergleich": r["n"], "kernfluss_vorlage": r["kernfluss"], "s": r["s"],
                        "K_minus_median": x["K"] - r["median"], "z": (x["K"] - r["median"]) / r["s"], "f_minus_median": x["f"] - r["f_median"],
                        "z_f": (x["f"] - r["f_median"]) / r["f_s"], "z_ohne": (x["K"] - r["median_ohne"]) / r["s_ohne"],
                        "z_f_ohne": (x["f"] - r["f_median_ohne"]) / r["f_s_ohne"], "aussen": r["aussen"]})
    tab = pd.DataFrame(tab).sort_values(["kandidat", "kand_transit", "abstand_grad"]).reset_index(drop=True)
    sag()
    haupt = tab[tab.n_vergleich >= MIN_VERGLEICH].reset_index(drop=True)
    a, je = auswerten(haupt, f"Hauptfassung (mindestens {MIN_VERGLEICH} Vergleichsspektren)", rng, D)
    sag()
    for z in je.itertuples():
        sag(f"   Kandidat {z.nr:>2}: z = {z.z}; Nachbarn {z.nachbarn_K:+.4f} +- {z.nachbarn_fehler:.4f}; D {z.D:+.4f} +- {z.D_fehler:.4f}; "
            f"D minus Nachbarn {z.D_minus_nachbarn:+.4f} +- {z.fehler:.4f}")
    sag()
    b, _ = auswerten(tab, f"Variante (mindestens {MIN_VARIANTE} Vergleichsspektren)", rng, D)
    urteil = abs(a["z_mittel"]) <= 2 * a["z_fehler"] and a["z_ueber3"] == 0
    sag()
    sag(f"Urteil nach der Regel der Begutachtung (Mittel von z innerhalb von 2 Fehlern bei null, kein Nachbar ueber 3): "
        f"{'Nachbarn unauffaellig' if urteil else 'Regel NICHT erfuellt'}")
    zahlen = dict(a) | {f"variante_{k}": v for k, v in b.items()} | {"urteil_unauffaellig": int(urteil), "auswahl_aufnahmen": len(wahl),
                                                                    "auswahl_sterne": int(wahl.nachbar.nunique()), "abstand_groesster": float(wahl.abstand_grad.max()),
                                                                    "dt_groesster_s": float(60 * wahl.dt_min.abs().max()), "g_hellster": float(wahl.g_mag.min()),
                                                                    "g_schwaechster": float(wahl.g_mag.max()), "n_vergleich_kleinstes": int(haupt.n_vergleich.min())}
    tab.drop(columns="aussen").to_csv(f"{ERG}/rvs_spektren_nachbarn.csv", index=False)
    je.to_csv(f"{ERG}/rvs_spektren_nachbarn_kandidaten.csv", index=False)
    pd.DataFrame({"groesse": list(zahlen), "wert": list(zahlen.values())}).to_csv(f"{ERG}/rvs_spektren_nachbarn_zahlen.csv", index=False)
    open(f"{ERG}/rvs_spektren_nachbarn.log", "w", encoding="utf-8").write("\n".join(zeilen) + "\n")


if __name__ == "__main__":
    main()
