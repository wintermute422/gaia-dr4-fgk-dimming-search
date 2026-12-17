"""Probelauf fuer die Nachbar-Kontrolle (Zusatz A) und die Infrarot-Einteilung
(Zusatz C) mit kuenstlichen Signalen. Der Probelauf fuer den Sammeltest
(Zusatz B) steht in test_sammel.py. Nur Sammelzahlen.

Aufruf im Ordner code:  python test_zusatz2.py

Teil A  Aus jedem Probestern wird ein kuenstlicher 'Nachbar' gebaut: ein
        ANDERER Probestern, dessen Messzeiten auf die des Sterns gelegt werden.
        Dann setzen wir (1) eine Verdunkelung nur in den Stern ein, (2) dieselbe
        Verdunkelung in beide (wie ein Messeffekt), (3) eine gemeinsame
        Stoerung in alle Messungen. Geprueft wird, ob die Kontrolle (1) als
        'allein' und (2) als 'gemeinsam' erkennt und (3) als Gleichlauf misst.
Teil C  In die echten Infrarot-Daten wird bei zufaelligen Sternen ein
        Ueberschuss bekannter Groesse eingesetzt. Wie viele findet die
        Einteilung wieder?
"""
import glob
import os
import numpy as np
import pandas as pd
import reinigung, zusatzsuche as zs, nachbarn as nb, infrarot as ir

def mit_ereignis(d, tiefe, dauer, mitte):
    """Graue, glockenfoermige Verdunkelung um den Zeitpunkt 'mitte'."""
    form = np.exp(-0.5 * ((d.g_obs_time.values - mitte) / (dauer / 2.355)) ** 2)
    e = d.copy()
    for k in zs.KANAELE:
        e[k + "_flux"] = d[k + "_flux"].values * (1 - tiefe * form)
    return e

rng = np.random.default_rng(5)

def lade(ordner="../daten/messreihen"):
    m = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(ordner + "/stapel_*.csv"))])
    return [d.sort_values("g_obs_time").reset_index(drop=True) for _, d in m.groupby("source_id")]

def zwilling(stern, anderer):
    """Legt die Messzeiten und Kennnummern von 'stern' auf 'anderer'."""
    n = min(len(stern), len(anderer))
    z = anderer.iloc[:n].copy()
    for k in ("g_obs_time", "bp_obs_time", "rp_obs_time", "transit_id"):
        z[k] = stern[k].values[:n]
    return z

def teil_a(sterne):
    ruhig = [d for d in sterne if (lambda t: len(t["z"]) >= 30 and t["streu"]["g"] < 0.005)(zs.besuchstabelle(reinigung.bereinige(d)))]
    print(f"Teil A: {len(ruhig)} ruhige Probesterne, jeder mit einem kuenstlichen Nachbarn")
    print("Tiefe  Dauer   gefunden   nur Stern: allein / gemeinsam / nicht pruefbar    beide: allein / gemeinsam / nicht pruefbar")
    for tiefe, dauer in ((0.03, 100), (0.03, 300), (0.10, 100), (0.10, 300)):
        zahl = {"nur": {"allein": 0, "gemeinsam": 0, "nicht_pruefbar": 0}, "beide": {"allein": 0, "gemeinsam": 0, "nicht_pruefbar": 0}}
        gefunden = 0
        for i, d in enumerate(ruhig):
            mitte = rng.uniform(d.g_obs_time.min(), d.g_obs_time.max())
            a = mit_ereignis(d, tiefe, dauer, mitte)
            partner = zwilling(d, ruhig[(i + 7) % len(ruhig)])
            partner_mit = mit_ereignis(partner, tiefe, dauer, mitte)
            ab = reinigung.bereinige(a)
            tab = zs.besuchstabelle(ab)
            er = zs.finde_ereignisse(tab["z"], tab["g"], -1)[0]
            if not er:
                continue
            gefunden += 1
            e = er[0]
            zeiten = ab.g_obs_time[(ab.g_obs_time >= e["beginn"] - 0.5) & (ab.g_obs_time <= e["ende"] + 0.5) & ab.g_flux.notna()].values
            for name, p in (("nur", partner), ("beide", partner_mit)):
                m = nb.einzelmessungen(reinigung.bereinige(p), 1)
                zahl[name][nb.pruefe_ereignis(m, zeiten, -1, e["ausschlag"])["nachbar"]] += 1
        n, b = zahl["nur"], zahl["beide"]
        print(f"{100*tiefe:4.0f}%  {dauer:4d}   {gefunden:4d}       {n['allein']:4d} / {n['gemeinsam']:4d} / {n['nicht_pruefbar']:4d}"
              f"                         {b['allein']:4d} / {b['gemeinsam']:4d} / {b['nicht_pruefbar']:4d}")
    print("\nGleichlauf: gemeinsame Stoerung in allen Messungen von Stern und Nachbar")
    print("Stoerung (Anteil der ueblichen Schwankung)   gemessener Gleichlauf   hoechstens erwartet")
    for anteil in (0.0, 0.3, 0.5, 1.0):
        teile = []
        for i, d in enumerate(ruhig):
            p = zwilling(d, ruhig[(i + 7) % len(ruhig)])
            n = len(p)
            a = d.iloc[:n].copy()
            sa = 1.4826 * np.nanmedian(np.abs(a.g_flux / a.g_flux.median() - 1))
            sp = 1.4826 * np.nanmedian(np.abs(p.g_flux / p.g_flux.median() - 1))
            s = np.sqrt(sa * sp) * anteil * rng.standard_normal(n)   # Stoerung im Mass der eigenen Schwankung
            a["g_flux"], p["g_flux"] = a.g_flux * (1 + s), p.g_flux * (1 + s)
            ma, mp = nb.einzelmessungen(reinigung.bereinige(a), 2 * i), nb.einzelmessungen(reinigung.bereinige(p), 2 * i + 1)
            if ma is None or mp is None:
                continue
            g = nb.gleichzeitige(pd.concat([ma, mp]), pd.DataFrame({"a": [2 * i], "b": [2 * i + 1], "abstand": [100.0]}))
            teile.append(g)
        r = nb.gleichlauf(pd.concat(teile))
        print(f"   {anteil:4.1f}                                        {r['gleichlauf']:6.3f} +- {r['fehler']:.3f}        {anteil**2/(1+anteil**2):.2f}")

def teil_c():
    if not os.path.exists("../daten/infrarot_allwise.csv"):
        print("\nTeil C: Infrarot-Daten fehlen (erst lade_zusatzdaten.py ausfuehren)")
        return
    s = pd.read_csv("../daten/stichprobe_dr4.csv").merge(pd.read_csv("../daten/infrarot_allwise.csv"), on="source_id", how="left")
    t0, sch = ir.einteilen(s)
    print(f"\nTeil C: Schwellen 22 Mikrometer {sch['w4'][0]} Sigma ({sch['w4'][1]} Sterne darueber, {sch['w4'][2]} gespiegelt darunter), "
          f"12 Mikrometer {sch['w3'][0]} Sigma ({sch['w3'][1]} darueber, {sch['w3'][2]} darunter)")
    print("   Einteilung:", t0.infrarot.value_counts().to_dict())
    pruefbar = t0.index[t0.sigma_w4.notna() & (t0.infrarot == "kein")]
    print("   Eingesetzter Ueberschuss bei 22 Mikrometer (in Prozent der Sternhelligkeit) -> wiedergefunden")
    for anteil in (0.1, 0.2, 0.3, 0.5, 1.0):
        wahl = rng.choice(pruefbar, 2000, replace=False)
        x = s.copy()
        x.loc[wahl, "w4mpro"] -= 2.5 * np.log10(1 + anteil)
        t1, _ = ir.einteilen(x)
        print(f"      {100*anteil:4.0f} %   {100 * (t1.loc[wahl, 'infrarot'] == 'ueberschuss').mean():5.1f} %")

if __name__ == "__main__":
    teil_a(lade())
    teil_c()
