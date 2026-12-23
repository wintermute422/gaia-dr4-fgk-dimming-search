#!/usr/bin/env python3
"""Zeitgang der Kalziumkerne ausserhalb der Ereignisse (nachtraeglich, post hoc).

Frage: Aendert sich K, die Auffuellung der Kerne des Ca-II-Tripletts in Gaias
RVS-Spektren, bei den 13 Kandidaten mit der Missionszeit so, dass die Auffuellung
in den fruehen Ereignissen (Kandidaten 2 und 13, 2014 bis 2015) eine Eigenheit
des Instruments sein koennte? Die Vorlage jedes Sterns ist der Median seiner
Spektren aus fuenfeinhalb Jahren; eine Drift des Spektrographen wuerde K in
einem Zeitabschnitt bei allen Sternen gemeinsam verschieben.

Die Probe geht auf die interne Begutachtung zurueck (dort z13_zeitgang.py, vom
23.12.2026); dieses Programm ist ohne deren Programmtext geschrieben und liest
nur die Einzelwerte von rvs_spektren_ereignisse.py.

Eingabe:  ../daten/messreihen/rvs_epochen/rvs_spektren_durchgaenge.csv
Ausgabe:  ../ergebnisse/rvs_spektren_zeitgang.csv (Zeitabschnitte),
          ../ergebnisse/rvs_spektren_zeitgang_zahlen.csv, .log
Aufruf im Ordner code:  python3 rvs_spektren_zeitgang.py
"""
import numpy as np
import pandas as pd

ERG = "../ergebnisse"
EIN = "../daten/messreihen/rvs_epochen/rvs_spektren_durchgaenge.csv"
TAG_2015 = 1826.25                      # Tag 1826,25 seit 1.1.2010 = 2015,0 (wie im Paper)
GRENZEN = (2014.0, 2015.5, 2016.5, 2017.5, 2018.5, 2020.5)
FENSTER = 0.25                          # Jahre: "dieselben Monate" um einen fruehen Ereignis-Durchgang
FRUEH = (2, 13)                         # Kandidaten mit Ereignis-Spektren vor Mitte 2015 (wird unten geprueft)

zeilen = []


def sag(text=""):
    print(text)
    zeilen.append(text)


def mad(x):
    x = np.asarray(x, float)
    return 1.4826 * np.median(np.abs(x - np.median(x)))


def gewichtet(x, s):
    w = 1.0 / np.asarray(s, float) ** 2
    return float(np.sum(w * x) / w.sum()), float(w.sum() ** -0.5)


def main():
    a = pd.read_csv(EIN)
    a = a[a.gewertet & np.isfinite(a.K)].copy()
    a["jahr"] = 2015.0 + (a.zeit - TAG_2015) / 365.25
    aus = a[~a.im_ereignis].copy()
    # je Stern: Median und robuste Streuung von K ausserhalb der Ereignisse
    med = aus.groupby("nr").K.median()
    streu = aus.groupby("nr").K.apply(mad)
    for t in (a, aus):
        t["Kc"] = t.K - t.nr.map(med)
        t["s"] = t.nr.map(streu)
    zahlen = {"sterne": int(aus.nr.nunique()), "durchgaenge_aussen": len(aus)}
    sag(f"{len(aus)} Durchgaenge ausserhalb der Ereignisse mit gueltigem G_RVS, {aus.nr.nunique()} Sterne; "
        f"{int(a.im_ereignis.sum())} in Ereignissen")

    # (a) Zeitabschnitte
    sag()
    sag("(a) K minus Median des Sterns, ausserhalb der Ereignisse, nach Zeitabschnitten (gewichtet mit der Streuung des Sterns):")
    tab = []
    for lo, hi in zip(GRENZEN[:-1], GRENZEN[1:]):
        d = aus[(aus.jahr >= lo) & (aus.jahr < hi)]
        m, f = gewichtet(d.Kc.values, d.s.values)
        tab.append({"von": lo, "bis": hi, "n": len(d), "sterne": int(d.nr.nunique()), "K_mittel": m, "K_fehler": f,
                    "K_median": float(d.Kc.median())})
        sag(f"    {lo:.1f} bis {hi:.1f}: n = {len(d):>3} ({d.nr.nunique():>2} Sterne), Mittel {m:+.4f} +- {f:.4f}, Median {d.Kc.median():+.4f}")
    tab = pd.DataFrame(tab)
    assert tab.n.sum() == len(aus)
    tab.to_csv(f"{ERG}/rvs_spektren_zeitgang.csv", index=False)
    zahlen.update({"frueh_n": int(tab.n[0]), "frueh_K": float(tab.K_mittel[0]), "frueh_K_fehler": float(tab.K_fehler[0]),
                   "abschnitt_groesster": float(tab.K_mittel.max()), "abschnitt_kleinster": float(tab.K_mittel.min())})

    # (b) gemeinsame Anpassung an Helligkeit und Zeit (je Stern zentriert, gewichtet)
    d = aus[np.isfinite(aus.g_rel)].copy()
    d["g"] = d.g_rel - d.nr.map(d.groupby("nr").g_rel.median())
    d["t"] = d.jahr - d.jahr.mean()
    w = 1.0 / d.s.values ** 2
    def anpassung(spalten):
        X = np.column_stack([d[c].values for c in spalten])
        A = X.T @ (w[:, None] * X)
        b = np.linalg.solve(A, X.T @ (w * d.Kc.values))
        rest = d.Kc.values - X @ b
        chi = float(np.sum(w * rest ** 2) / (len(d) - len(spalten)))
        return b, np.sqrt(np.diag(np.linalg.inv(A)) * chi)
    b2, f2 = anpassung(["g", "t"]); bt, ft = anpassung(["t"]); bg, fg = anpassung(["g"])
    sag()
    sag(f"(b) Anpassung K = b * Helligkeit + c * Jahr (n = {len(d)}): b = {b2[0]:+.3f} +- {f2[0]:.3f}, c = {b2[1]:+.5f} +- {f2[1]:.5f} je Jahr")
    sag(f"    nur Zeit: c = {bt[0]:+.5f} +- {ft[0]:.5f} je Jahr; nur Helligkeit: b = {bg[0]:+.3f} +- {fg[0]:.3f}")
    zahlen.update({"anpassung_n": len(d), "gang_je_jahr": float(b2[1]), "gang_fehler": float(f2[1]), "gang_nur_zeit": float(bt[0]),
                   "gang_nur_zeit_fehler": float(ft[0]), "steigung_mit_zeit": float(b2[0]), "steigung_mit_zeit_fehler": float(f2[0])})

    # (c) die fruehen Ereignis-Spektren gegen die anderen Sterne in denselben Monaten
    sag()
    sag(f"(c) Ereignis-Spektren vor Mitte 2015 gegen die Spektren der ANDEREN Sterne innerhalb von {FENSTER} Jahren (ausserhalb von deren Ereignissen):")
    ev = a[a.im_ereignis & (a.jahr < 2015.6)]
    assert sorted(ev.nr.unique()) == list(FRUEH), sorted(ev.nr.unique())
    andere_alle = []
    for z in ev.itertuples():
        n = aus[(aus.nr != z.nr) & (np.abs(aus.jahr - z.jahr) <= FENSTER)]
        m, f = gewichtet(n.Kc.values, n.s.values)
        andere_alle.append(n)
        sag(f"    Kandidat {z.nr:>2}, {z.jahr:.2f}: K minus Median {z.Kc:+.4f}; andere Sterne: n = {len(n)} ({n.nr.nunique()} Sterne), "
            f"Mittel {m:+.4f} +- {f:.4f}, groesster {n.Kc.max():+.4f}")
    n = pd.concat(andere_alle).drop_duplicates(["nr", "transit_id"])
    m, f = gewichtet(n.Kc.values, n.s.values)
    sag(f"    zusammen: {len(ev)} Ereignis-Spektren, Mittel {ev.Kc.mean():+.4f}; andere Sterne in denselben Monaten: n = {len(n)}, Mittel {m:+.4f} +- {f:.4f}")
    zahlen.update({"frueh_ereignis_spektren": len(ev), "frueh_ereignis_K": float(ev.Kc.mean()), "frueh_ereignis_K_kleinster": float(ev.Kc.min()),
                   "frueh_andere_n": len(n), "frueh_andere_K": m, "frueh_andere_K_fehler": f})

    pd.DataFrame({"groesse": list(zahlen), "wert": list(zahlen.values())}).to_csv(f"{ERG}/rvs_spektren_zeitgang_zahlen.csv", index=False)
    open(f"{ERG}/rvs_spektren_zeitgang.log", "w", encoding="utf-8").write("\n".join(zeilen) + "\n")


if __name__ == "__main__":
    main()
