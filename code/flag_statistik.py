"""Zaehlt die Warnhinweise an den Einzelmessungen aller geladenen Messreihen aus.

Gibt nur Sammelzahlen aus, keine einzelnen Sterne. Aufruf im Ordner code:
  python flag_statistik.py

Fuer jeden Hinweis: wie oft er vorkommt und wie oft eine Messung mit diesem
Hinweis ein Ausreisser ist (mehr als 5-mal die uebliche Schwankung des Sterns
und mehr als 2 Prozent vom Normalwert entfernt), getrennt nach dunkler/heller.
"""
import glob, sys, zipfile
import numpy as np
import pandas as pd

ORDNER = "../daten/messreihen"
STICHPROBE = "../daten/stichprobe_dr4.csv"

def lies():
    for f in sorted(glob.glob(ORDNER + "/stapel_*.csv")):
        yield pd.read_csv(f)
    for f in sorted(glob.glob(ORDNER + "/stapel_*.zip")):
        z = zipfile.ZipFile(f)
        for n in z.namelist():
            if n.endswith(".csv"):
                yield pd.read_csv(z.open(n))

def felder(s, n):
    a = s.str.strip("()[] ").str.split(",", expand=True)
    return a.iloc[:, :n].apply(pd.to_numeric, errors="coerce").fillna(0).astype(int).values

def tabelle():
    stich = set(pd.read_csv(STICHPROBE, usecols=["source_id"]).source_id)
    teile = []
    for d in lies():
        d = d[d.source_id.isin(stich)]
        if len(d) == 0:
            continue
        c = felder(d.phot_ccd_proc_flags.astype(str), 12)
        x = felder(d.xp_ccd_info_flags.astype(str), 2)
        t = pd.DataFrame({"sid": d.source_id.values, "zeit": d.g_obs_time.values,
                          "g": d.g_flux.values, "bp": d.bp_flux.values, "rp": d.rp_flux.values,
                          "nobs": d.g_n_obs.values, "acq": d.transit_acq_flags.values.astype(int),
                          "proc": d.transit_proc_flags.values.astype(int)})
        t["af_or"] = np.bitwise_or.reduce(c[:, 1:10], axis=1)
        t["ccd_bp"], t["ccd_rp"] = c[:, 10], c[:, 11]
        t["xp_bp"], t["xp_rp"] = x[:, 0], x[:, 1]
        teile.append(t)
    t = pd.concat(teile, ignore_index=True).drop_duplicates(["sid", "zeit"])
    for k in ["g", "bp", "rp"]:
        med = t.groupby("sid")[k].transform("median")
        rel = t[k] / med - 1.0
        streu = 1.4826 * rel.abs().groupby(t.sid).transform("median")
        t["rel_" + k], t["streu_" + k] = rel, streu
    q = (t.bp + t.rp) / t.g
    qrel = q / q.groupby(t.sid).transform("median") - 1.0
    t["rel_q"] = qrel
    t["streu_q"] = 1.4826 * qrel.abs().groupby(t.sid).transform("median")
    return t

def bit(a, b):
    return (a.values >> b) & 1 == 1

def main():
    t = tabelle()
    ok = np.isfinite(t.g.values)
    grenze = np.maximum(0.02, 5 * t.streu_g.values)
    dunkel = ok & (t.rel_g.values < -grenze)
    hell = ok & (t.rel_g.values > grenze)
    n = len(t)
    print(f"Sterne {t.sid.nunique()}, Durchgaenge {n}, ohne G-Wert {np.sum(~ok)}")
    print(f"Ausreisser gesamt: dunkel {dunkel.mean()*100:.3f} %, hell {hell.mean()*100:.3f} %")
    print(f"{'Hinweis':46s} {'Anteil %':>9s} {'dunkel %':>9s} {'hell %':>8s}")
    def zeile(name, m):
        m = np.asarray(m)
        if m.sum() == 0:
            print(f"{name:46s} {0:9.3f}"); return
        print(f"{name:46s} {m.mean()*100:9.3f} {dunkel[m].mean()*100:9.2f} {hell[m].mean()*100:8.2f}")
    zeile("kein Hinweis (Vergleich: alle)", np.ones(n, bool))
    for w in sorted(t.proc.value_counts().index[:6]):
        zeile(f"transit_proc_flags == {w}", t.proc.values == w)
    ipd = t.proc.values & 15
    for w in np.unique(ipd): zeile(f"proc Bildauswertung Art {w}", ipd == w)
    bg = (t.proc.values >> 4) & 7
    for w in np.unique(bg): zeile(f"proc Untergrund Art {w}", bg == w)
    for b in range(7, 16): zeile(f"proc Bit {b}", bit(t.proc, b))
    for b in [0, 1, 2, 3, 4, 5, 6, 12]: zeile(f"acq Bit {b}", bit(t.acq, b))
    for b in range(0, 9): zeile(f"ccd AF (eins von neun) Bit {b}", bit(t.af_or, b))
    for b in range(0, 15): zeile(f"ccd BP Bit {b}", bit(t.ccd_bp, b))
    for b in range(0, 15): zeile(f"ccd RP Bit {b}", bit(t.ccd_rp, b))
    zeile("xp_info BP ungleich 0", t.xp_bp.values != 0)
    zeile("xp_info RP ungleich 0", t.xp_rp.values != 0)
    for w in sorted(t.nobs.unique()): zeile(f"g_n_obs == {w}", t.nobs.values == w)
    zeile("BP fehlt", ~np.isfinite(t.bp.values)); zeile("RP fehlt", ~np.isfinite(t.rp.values))
    for s in [3, 5]:
        zeile(f"Passprobe (BP+RP)/G ab {s} Sigma und 1 %", np.abs(t.rel_q.values) > np.maximum(0.01, s * t.streu_q.values))
    print("Streuung (BP+RP)/G, Median ueber Sterne: %.4f" % t.groupby("sid").streu_q.first().median())
    return t

def regel(t, passprobe=True):
    """Vorschlag vom 10. Dezember 2026. Gibt drei Masken zurueck: G, BP, RP zaehlt."""
    p, a, af = t.proc.values, t.acq.values, t.af_or.values
    g = np.isfinite(t.g.values) & (t.nobs.values >= 8)
    g &= (p & 15) == 4                       # uebliche Bildauswertung
    g &= (p & (1 << 7 | 1 << 10)) == 0       # Sternfarbe bekannt und unverdaechtig
    g &= (p & (1 << 11 | 1 << 12 | 1 << 14 | 1 << 15)) == 0
    g &= (af & (1 << 1 | 1 << 4 | 1 << 5 | 1 << 8)) == 0
    g &= (a & (1 << 6)) != 0                 # uebliches Messfenster heller Sterne
    stoer = 1 << 1 | 1 << 3 | 1 << 4 | 1 << 5 | 1 << 8 | 1 << 13
    bp = np.isfinite(t.bp.values) & ((a & (1 << 1 | 1 << 3)) == 0) & ((t.ccd_bp.values & stoer) == 0) & (t.xp_bp.values == 0)
    rp = np.isfinite(t.rp.values) & ((a & (1 << 0 | 1 << 2)) == 0) & ((t.ccd_rp.values & stoer) == 0) & (t.xp_rp.values == 0)
    if passprobe:
        beide = np.isfinite(t.rel_q.values)
        schlecht = beide & (np.abs(t.rel_q.values) > np.maximum(0.01, 5 * t.streu_q.values))
        g &= ~schlecht; bp &= ~schlecht; rp &= ~schlecht
    return g, bp, rp

def pruefe(t):
    import suche
    ok = np.isfinite(t.g.values)
    grenze = np.maximum(0.02, 5 * t.streu_g.values)
    dunkel = ok & (t.rel_g.values < -grenze); hell = ok & (t.rel_g.values > grenze)
    # Verteilung von proc Bit 7/10 ueber Sterne und Zeit
    b = pd.Series(bit(t.proc, 7) | bit(t.proc, 10))
    je = b.groupby(t.sid.values).mean()
    print("Farbhinweis (proc Bit 7/10): Anteil der Sterne mit mindestens einem %.1f %%, Median-Anteil je Stern %.1f %%, Sterne mit ueber 50 %%: %.1f %%"
          % ((je > 0).mean()*100, je.median()*100, (je > 0.5).mean()*100))
    jahr = 2010 + t.zeit.values / 365.25
    for j in range(2014, 2021):
        m = (jahr >= j) & (jahr < j + 1)
        if m.sum(): print("   %d: %.1f %%" % (j, b.values[m].mean()*100))
    for name, pp in [("ohne Passprobe", False), ("mit Passprobe", True)]:
        g, bp, rp = regel(t, pp)
        print("\nRegel", name)
        print("  G zaehlt: %.2f %% der Durchgaenge; BP %.2f %%; RP %.2f %% (vorher mit Wert: %.2f / %.2f / %.2f)"
              % (g.mean()*100, bp.mean()*100, rp.mean()*100, ok.mean()*100, np.isfinite(t.bp.values).mean()*100, np.isfinite(t.rp.values).mean()*100))
        print("  Ausreisser in verworfenen G-Messungen: dunkel %.2f %%, hell %.2f %%" % (dunkel[ok & ~g].mean()*100, hell[ok & ~g].mean()*100))
        print("  Ausreisser in behaltenen G-Messungen:  dunkel %.3f %%, hell %.3f %%" % (dunkel[g].mean()*100, hell[g].mean()*100))
        print("  Anteil aller Ausreisser, den die Regel entfernt: dunkel %.0f %%, hell %.0f %%" % ((dunkel & ~g).sum()/max(dunkel.sum(),1)*100, (hell & ~g).sum()/max(hell.sum(),1)*100))
        for titel, maske in [("vorher", ok), ("nachher", g)]:
            nb, nd, nh, bes, streu = 0, 0, 0, [], []
            for sid, d in t[maske].groupby("sid"):
                z, f = d.zeit.values, d.g.values
                if len(z) < 5: bes.append(0); continue
                fu, info = suche.finde_verdunkelungen(z, f)
                fh, _ = suche.finde_verdunkelungen(z, 2 * np.median(suche.besuche(z, f)[1]) - f)
                bes.append(info["besuche"]); streu.append(info["streu"])
                if info["besuche"] >= 30 and not info["zu_unruhig"]:
                    nb += 1; nd += len(fu) > 0; nh += len(fh) > 0
            print("  %s: Besuche je Stern (Median) %d, Streuung (Median) %.3f %%, brauchbare Sterne %d von %d, davon mit Verdunkelung %d, mit Aufhellung %d"
                  % (titel, np.median(bes), np.median(streu)*100, nb, t.sid.nunique(), nd, nh))

def treffer(t, grenze_sterne=400):
    """Einsetz-Test wie in test_echt.py, einmal ohne und einmal mit Regel."""
    import suche
    rng = np.random.default_rng(7)
    g, _, _ = regel(t, True)
    ok = np.isfinite(t.g.values)
    sids = t.sid.unique()[:grenze_sterne]
    for titel, maske in [("ohne Regel", ok), ("mit Regel", g)]:
        ruhig = []
        for sid, d in t[maske & t.sid.isin(sids).values].groupby("sid"):
            z, f = d.zeit.values, d.g.values
            if len(z) < 5: continue
            fu, info = suche.finde_verdunkelungen(z, f)
            if not fu and info["besuche"] >= 30 and not info["zu_unruhig"]:
                ruhig.append((z, f))
        print(titel, "ruhige Sterne:", len(ruhig), " Dauer 10 / 30 / 100 / 300 Tage")
        for tiefe in (0.03, 0.07, 0.10):
            zeile = []
            for dauer in (10, 30, 100, 300):
                tr = n = 0
                for _ in range(3):
                    for z, f in ruhig:
                        mitte = rng.uniform(z.min(), z.max())
                        f2 = f * (1 - tiefe * np.exp(-0.5 * ((z - mitte) / (dauer / 2.355)) ** 2))
                        tr += len(suche.finde_verdunkelungen(z, f2)[0]) > 0; n += 1
                zeile.append(100 * tr / n)
            print("  Tiefe %2.0f %%: " % (tiefe * 100) + "  ".join("%5.1f" % q for q in zeile))

if __name__ == "__main__":
    t = main()
    if "--regel" in sys.argv:
        pruefe(t)
    if "--treffer" in sys.argv:
        treffer(t)
