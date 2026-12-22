"""Nachrechnungen zum Gutachten eines fremden Sprachmodells (22. Dezember 2026).

NACHTRAEGLICH (post hoc). Nicht Teil der festgeschriebenen Plaene; aendert
nichts an der festgeschriebenen Suche. Chris hat das Gutachten am 22.12.2026
eingeholt (27 Punkte R01 bis R27). Hier wird nachgerechnet, was sich aus den
vorhandenen Ergebnisdateien nachrechnen laesst, mit eigenen Programmen und
ohne das Skript des Gutachtens.

 A  R23: Aktivitaetsrang der 13 Kandidaten gegen Vergleichssterne gleicher
    Farbe, Helligkeit und Besuchszahl, einmal ohne und einmal mit gleicher
    Schwankung. Dazu eine eigene Fassung, in der fuer die Kandidaten die
    Schwankung OHNE ihre Episode gilt (die Episode erhoeht die Schwankung
    selbst).
 B  R04: Trefferquote eingesetzter tiefer Ereignisse nach Zahl der Besuche.
 C  R13: Trends, mit und ohne den Stern ohne Farbpruefung.
 D  R19: Nachbarkontrolle, pruefbare und nicht pruefbare Ereignisse.
 E  R11: Farbverhaeltnis der Kandidaten, alle zwoelf und ohne Kandidat 10.
 F  R12: die 17 ausgeschlossenen Sterne mit tiefen Folgen, nach beiden Regeln;
    dieselbe Frage im wirksamen Nenner.
 G  R05: Verhaeltnis der Staerken bei der staubartigen Einsetzvorlage.

Aufruf im Ordner code:  python fremdgutachten_pruefungen.py
Ausgabe: ../ergebnisse/fremdgutachten/pruefungen.log, pruefungen_zahlen.csv
"""
import os

import numpy as np
import pandas as pd
from scipy.stats import binomtest

import aktivitaet as ak
import gutachten_gemeinsam as gg

ERG, DAT = "../ergebnisse", "../daten"
ZIEL = f"{ERG}/fremdgutachten"
ZAHLEN, AUS = {}, []
BEDECKER = 6162611426413334400


def sag(text=""):
    print(text, flush=True)
    AUS.append(text)


def teil_a(S):
    sag("\nA  Aktivitaetsrang der Kandidaten gegen Vergleichssterne (R23)")
    akt = pd.read_csv(f"{DAT}/aktivitaet_dr4.csv")
    t = S[S.brauchbar][["source_id", "bp_rp", "phot_g_mean_mag", "besuche", "streu", "neff", "kandidat"]].merge(akt, on="source_id")
    t = t[t.activityindex.notna()].reset_index(drop=True)
    t["rang"], t["anzahl"] = ak.raenge(t)
    k = t[t.kandidat > 0].sort_values("kandidat")
    alt = pd.read_csv(f"{ERG}/aktivitaet_kandidaten.csv").set_index("source_id").rang
    assert len(k) == 13 and np.allclose(k.rang.values, alt.reindex(k.source_id.values).values, atol=1e-9)
    beob = float(k.rang.mean())
    pool = t[t.neff & t.rang.notna() & (t.kandidat == 0)].reset_index(drop=True)
    sag(f"  Raenge der 13 Kandidaten wie im Paper: Mittel {beob:.5f}, Spanne {k.rang.min():.3f} bis {k.rang.max():.3f}; "
        f"Vergleichsmenge: {len(pool)} Sterne des wirksamen Nenners mit Rang, ohne die Kandidaten")
    ZAHLEN.update(a_rang_mittel=beob, a_pool=len(pool))
    ohne = pd.read_csv(f"{ERG}/gutachten/streuung_ohne_episode.csv").set_index("source_id").ohne_episode / 100.0
    assert set(ohne.index) == set(k.source_id) and np.allclose(S.set_index("source_id").streu.reindex(k.source_id.values).values, k.streu.values)
    sag("  Schwankung der Kandidaten mit und ohne ihre Episode (Prozent): "
        + ", ".join(f"{int(n)}: {100 * a:.2f}/{100 * ohne[s]:.2f}" for n, s, a in zip(k.kandidat, k.source_id, k.streu)))
    achsen = {"farbe": pool.bp_rp.values / 0.1, "g": pool.phot_g_mean_mag.values / 1.0, "besuche": pool.besuche.values / 10.0,
              "streu": np.log10(pool.streu.values) / 0.15}
    rng = np.random.default_rng(20261222)
    sag("  Je Kandidat die naechsten Vergleichssterne; 100.000-mal je einen ziehen; Anteil der Ziehungen, deren mittlerer Rang den der Kandidaten erreicht:")
    for name, spalten, eigene in (("Farbe, Helligkeit, Besuche", ("farbe", "g", "besuche"), False),
                                  ("dazu gemessene Schwankung", ("farbe", "g", "besuche", "streu"), False),
                                  ("dazu Schwankung, fuer die Kandidaten ohne ihre Episode", ("farbe", "g", "besuche", "streu"), True)):
        for nn in (25, 100):
            gruppen, sm = [], []
            for r in k.itertuples():
                wert = {"farbe": r.bp_rp / 0.1, "g": r.phot_g_mean_mag / 1.0, "besuche": r.besuche / 10.0,
                        "streu": np.log10(ohne[r.source_id] if eigene else r.streu) / 0.15}
                d2 = sum((achsen[s] - wert[s]) ** 2 for s in spalten)
                naechste = np.argsort(d2, kind="stable")[:nn]
                gruppen.append(pool.rang.values[naechste])
                sm.append(np.median(pool.streu.values[naechste]))
            zuege = np.mean([rng.choice(g, size=100000) for g in gruppen], axis=0)
            anteil = float((zuege >= beob).mean())
            kurz = f"a_{'ohne' if eigene else 'mit'}{len(spalten)}_{nn}"
            sag(f"    {name}, {nn} Nachbarn: mittlerer Rang der Vergleichssterne {zuege.mean():.3f}, Anteil {anteil:.5f} "
                f"(mittlere Schwankung der Vergleichssterne {100 * np.mean(sm):.2f} %)")
            ZAHLEN[kurz + "_rang"], ZAHLEN[kurz + "_anteil"] = float(zuege.mean()), anteil
    # einfacher Blick: mittlerer Rang nach Zehnteln der Schwankung im wirksamen Nenner
    pool["zehntel"] = pd.qcut(pool.streu, 10, labels=False)
    z = pool.groupby("zehntel").agg(n=("rang", "size"), rang=("rang", "mean"), lo=("streu", "min"), hi=("streu", "max"))
    sag("  Mittlerer Rang nach Zehnteln der Schwankung (wirksamer Nenner mit Rang): "
        + "; ".join(f"{100 * r.lo:.2f}-{100 * r.hi:.2f} %: {r.rang:.2f}" for r in z.itertuples()))
    ZAHLEN.update(a_rang_zehntel1=float(z.rang.iloc[0]), a_rang_zehntel10=float(z.rang.iloc[-1]), a_zehntel10_ab=float(100 * z.lo.iloc[-1]))
    oben = pool[pool.streu >= k.streu.min()]
    sag(f"  Sterne der Vergleichsmenge mit Schwankung ab {100 * k.streu.min():.2f} % (kleinste eines Kandidaten): {len(oben)}, "
        f"mittlerer Rang {oben.rang.mean():.3f}, Anteil in der aktiveren Haelfte {100 * (oben.rang > 0.5).mean():.0f} %")
    ZAHLEN.update(a_oben_n=len(oben), a_oben_rang=float(oben.rang.mean()), a_oben_haelfte=float(100 * (oben.rang > 0.5).mean()),
                  a_streu_min=float(100 * k.streu.min()))
    oben2 = pool[pool.streu >= ohne.min()]
    sag(f"  ebenso ab {100 * ohne.min():.2f} % (kleinste Schwankung eines Kandidaten ohne Episode): {len(oben2)}, "
        f"mittlerer Rang {oben2.rang.mean():.3f}, Anteil in der aktiveren Haelfte {100 * (oben2.rang > 0.5).mean():.0f} %")
    ZAHLEN.update(a_oben2_n=len(oben2), a_oben2_rang=float(oben2.rang.mean()), a_oben2_haelfte=float(100 * (oben2.rang > 0.5).mean()),
                  a_streu_ohne_min=float(100 * ohne.min()))


def teil_b(S):
    sag("\nB  Trefferquote tiefer eingesetzter Ereignisse nach Zahl der Besuche (R04)")
    tab = pd.read_csv(f"{ERG}/trefferquote_dunkel.csv")
    z = np.load(f"{ERG}/trefferquote_dunkel.npz", allow_pickle=False)
    ids, erg, tiefe = z["source_id"].astype(np.int64), z["ergebnis"], z["tiefe"]
    s = S.set_index("source_id").reindex(ids)
    innen = s.neff.values.astype(bool)
    tmax = float(pd.read_csv(f"{ERG}/kandidaten_verdunkelungen.csv").query("source_id != @BEDECKER and bleibt_nach_1_bis_4").ausschlag.max())
    sag(f"  Einsetzversuche: {len(ids)} brauchbare Sterne ohne eigenes Ereignis in G, davon {int(innen.sum())} im wirksamen Nenner "
        f"(von {int(S.neff.sum())}); tiefster Kandidat {100 * tmax:.4f} %")
    ZAHLEN.update(b_sterne=len(ids), b_innen=int(innen.sum()), b_neff=int(S.neff.sum()), b_tmax=100 * tmax)
    stufen = ((30, 34), (35, 44), (45, 9999))
    for farbe, st, da in (("staub", 0.10, 100), ("grau", 0.10, 100), ("staub", 0.10, 300), ("staub", 0.40, 100)):
        j = tab.index[(tab.farbe == farbe) & np.isclose(tab.staerke, st) & (tab.dauer == da)][0]
        tief = ((erg[j] == 2) | (erg[j] == 3)) & (tiefe[j] > tmax)
        teile = []
        for lo, hi in stufen:
            m = innen & (s.besuche.values >= lo) & (s.besuche.values <= hi)
            teile.append(f"{lo} bis {hi if hi < 9999 else 'mehr'} Besuche: {100 * tief[m].mean():.2f} % von {int(m.sum())}")
            ZAHLEN[f"b_{farbe}_{int(100 * st)}_{da}_{lo}"] = float(100 * tief[m].mean())
            ZAHLEN[f"b_n_{lo}"] = int(m.sum())
        sag(f"  {farbe}, {100 * st:.0f} %, {da} Tage: alle {100 * tief[innen].mean():.2f} %; " + "; ".join(teile))
        ZAHLEN[f"b_{farbe}_{int(100 * st)}_{da}_alle"] = float(100 * tief[innen].mean())
    # zehn Tage: Trefferquote klein, aber nicht null
    for st in (0.10, 0.40):
        j = tab.index[(tab.farbe == "grau") & np.isclose(tab.staerke, st) & (tab.dauer == 10)][0]
        q = 100 * ((erg[j] == 2) | (erg[j] == 3))[innen].mean()
        sag(f"  grau, {100 * st:.0f} %, 10 Tage: Trefferquote {q:.2f} %")
        ZAHLEN[f"b_zehn_tage_{int(100 * st)}"] = float(q)


def teil_c():
    sag("\nC  Trends mit und ohne den Stern ohne Farbpruefung (R13)")
    t = pd.read_csv(f"{ERG}/kandidaten_trends.csv")
    b = t[t.bleibt_nach_1_bis_4]
    f, h = int((b.g_steigung_korr < 0).sum()), int((b.g_steigung_korr > 0).sum())
    sag(f"  Regel erfuellt: {len(t)} ({t.drei_farben.value_counts().to_dict()}); nach den Schritten 1, 2, 4: {len(b)} "
        f"({b.drei_farben.value_counts().to_dict()}): {f} dunkler, {h} heller, zweiseitige Binomialwahrscheinlichkeit {binomtest(f, f + h).pvalue:.3f}")
    u = b[b.drei_farben != "ja"]
    for r in u.itertuples():
        sag(f"  ohne Farbpruefung: {r.source_id}, Messungen BP {int(r.bp_n)}, RP {int(r.rp_n)} (verlangt je 20), Steigung {100 * r.g_steigung_korr:+.2f} %/Jahr")
    s = b[b.drei_farben == "ja"]
    fs, hs = int((s.g_steigung_korr < 0).sum()), int((s.g_steigung_korr > 0).sum())
    sag(f"  nur mit Farbpruefung: {len(s)}: {fs} dunkler, {hs} heller")
    assert len(u) == 1
    ZAHLEN.update(c_alle=len(b), c_dunkler=f, c_heller=h, c_p=float(binomtest(f, f + h).pvalue), c_ohne=len(u), c_streng=len(s),
                  c_streng_dunkler=fs, c_streng_heller=hs, c_ohne_bp=int(u.bp_n.iloc[0]), c_ohne_rp=int(u.rp_n.iloc[0]),
                  c_ohne_steigung=float(100 * u.g_steigung_korr.iloc[0]), c_regel=len(t), c_regel_ohne=int((t.drei_farben != "ja").sum()),
                  c_steigung_max=float(100 * b.g_steigung_korr.abs().max()))
    q = pd.read_csv(f"{ERG}/trefferquote_trend.csv")
    for tr in (-0.0075, -0.01):
        r = q[(q.farbe == "grau") & np.isclose(q.trend_pro_jahr, tr)].iloc[0]
        sag(f"  Trefferquote Trend {100 * tr:+.2f} %/Jahr (grau, alle Sterne des Gitters): {100 * r.trefferquote:.1f} %, unbrauchbar geworden {100 * r.unbrauchbar / r.sterne:.1f} %")


def teil_d():
    sag("\nD  Nachbarkontrolle: pruefbare Ereignisse (R19)")
    k = pd.read_csv(f"{ERG}/kandidaten_verdunkelungen.csv")
    k13 = k[k.bleibt_nach_1_bis_4 & (k.source_id != BEDECKER)]
    assert len(k13) == 13
    z = k13.nachbar_kontrolle.value_counts().to_dict()
    sag(f"  die 13 Kandidaten: {z}")
    ZAHLEN.update(d_kand_allein=int(z.get("allein", 0)), d_kand_nicht_pruefbar=int(z.get("nicht_pruefbar", 0)), d_kand_gemeinsam=int(z.get("gemeinsam", 0)))


def teil_e():
    sag("\nE  Farbverhaeltnis BP/RP der Kandidaten (R11)")
    k = pd.read_csv(f"{ERG}/kandidaten_verdunkelungen.csv")
    k = k[k.bleibt_nach_1_bis_4 & (k.source_id != BEDECKER)].sort_values("ausschlag").reset_index(drop=True)
    k["nr"] = np.arange(1, 14)
    r = k.bp_zu_rp.dropna()
    ohne10 = k[k.nr != 10].bp_zu_rp.dropna()
    for name, x, kurz in (("alle mit Verhaeltnis", r, "alle"), ("ohne Kandidat 10", ohne10, "ohne10")):
        sag(f"  {name}: n = {len(x)}, Mittel {x.mean():.5f}, Fehler des Mittels aus der Streuung {x.sem():.5f}, "
            f"Abstand zu 1,66: {(1.66 - x.mean()) / x.sem():.2f}-facher Fehler")
        ZAHLEN.update({f"e_{kurz}_n": len(x), f"e_{kurz}_mittel": float(x.mean()), f"e_{kurz}_fehler": float(x.sem()),
                       f"e_{kurz}_abstand": float((1.66 - x.mean()) / x.sem())})
    sag("  gemeinsame Farbbesuche je Kandidat: " + ", ".join(f"{int(n)}: {int(c)}" for n, c in zip(k.nr, k.farb_n)))
    ZAHLEN.update(e_farb_n_9=int(k.farb_n[k.nr == 9].iloc[0]), e_farb_n_3=int(k.farb_n[k.nr == 3].iloc[0]))


def teil_f(S):
    sag("\nF  Ausgeschlossene Sterne mit tiefen Folgen nach beiden Regeln (R12)")
    u = pd.read_csv(f"{ERG}/gutachten/unruhige_sterne.csv")
    f = u[u.laeufe_ueber_10 > 0]
    c = f[f.alle_farben]
    rest = f[~f.alle_farben]
    sag(f"  ausgeschlossen und durch die Schritte 1, 2, 4: {len(u)}; mit mindestens zwei aufeinanderfolgenden Besuchen ueber 10 % in G: {len(f)}; "
        f"davon mit BP und RP im Median mindestens 0,30 der Tiefe in G: {len(c)}; mit mindestens einer Folge, die die Farbpruefung der Hauptsuche besteht: "
        f"{int((f.in_drei_farben > 0).sum())}, davon unter den {len(c)}: {int((c.in_drei_farben > 0).sum())}")
    sag(f"  die {len(c)}: Median der Tiefe in den tiefen Besuchen G {c.tiefe_g_median.min():.2f} bis {c.tiefe_g_median.max():.2f} %, "
        f"BP {c.tiefe_bp_median.min():.2f} bis {c.tiefe_bp_median.max():.2f} %, RP {c.tiefe_rp_median.min():.2f} bis {c.tiefe_rp_median.max():.2f} %; "
        f"RP unter 10 %: {int((c.tiefe_rp_median < 10).sum())}, BP unter 10 %: {int((c.tiefe_bp_median < 10).sum())}, "
        f"alle drei ab 10 %: {int(((c.tiefe_rp_median >= 10) & (c.tiefe_bp_median >= 10) & (c.tiefe_g_median >= 10)).sum())}; "
        f"kleinster Anteil BP oder RP an G {c.kleinster_farbanteil.min():.2f} bis {c.kleinster_farbanteil.max():.2f}")
    sag(f"  die uebrigen {len(rest)}: G {rest.tiefe_g_median.min():.1f} bis {rest.tiefe_g_median.max():.1f} %, BP {rest.tiefe_bp_median.min():.1f} bis "
        f"{rest.tiefe_bp_median.max():.1f} %, RP {rest.tiefe_rp_median.min():.1f} bis {rest.tiefe_rp_median.max():.1f} %; groesster Anteil {rest.kleinster_farbanteil.max():.2f}")
    ZAHLEN.update(f_pass=len(u), f_tief=len(f), f_farbe=len(c), f_regel=int((f.in_drei_farben > 0).sum()), f_regel_und_farbe=int((c.in_drei_farben > 0).sum()),
                  f_rp_unter10=int((c.tiefe_rp_median < 10).sum()), f_bp_unter10=int((c.tiefe_bp_median < 10).sum()),
                  f_alle_ab10=int(((c.tiefe_rp_median >= 10) & (c.tiefe_bp_median >= 10)).sum()),
                  f_g_lo=float(c.tiefe_g_median.min()), f_g_hi=float(c.tiefe_g_median.max()), f_bp_lo=float(c.tiefe_bp_median.min()),
                  f_bp_hi=float(c.tiefe_bp_median.max()), f_rp_lo=float(c.tiefe_rp_median.min()), f_rp_hi=float(c.tiefe_rp_median.max()),
                  f_anteil_lo=float(c.kleinster_farbanteil.min()), f_rest=len(rest), f_rest_anteil_max=float(rest.kleinster_farbanteil.max()),
                  f_rest_bp_max=float(rest.tiefe_bp_median.max()), f_rest_rp_max=float(rest.tiefe_rp_median.max()),
                  f_rest_g_lo=float(rest.tiefe_g_median.min()), f_rest_g_hi=float(rest.tiefe_g_median.max()))
    # dieselbe Frage im wirksamen Nenner: zwei aufeinanderfolgende Besuche ueber 10 % setzen ein Ereignis der Hauptsuche voraus
    e = pd.read_csv(f"{ERG}/zusatz_ereignisse.csv")
    eff = set(S.source_id[S.neff])
    d = e[(e.richtung == -1) & e.source_id.isin(eff)]
    tief = d[d.ausschlag > 0.10]
    sag(f"  wirksamer Nenner ({len(eff)} Sterne): Ereignisse in G {len(d)}, davon mit tiefstem Besuch ueber 10 %: {len(tief)} "
        f"({', '.join(str(x) for x in tief.source_id)}); Schwelle der Hauptsuche dort hoechstens 10 %, jede tiefe Folge waere also ein Ereignis")
    assert len(tief) == 1 and int(tief.source_id.iloc[0]) == BEDECKER
    D = gg.lade()
    tab = gg.tabelle(D["platz"][BEDECKER])
    i = np.argsort(tab["g"])[:2]
    t2 = 100 * (1 - np.sort(tab["g"])[:2])
    sag(f"  der Bedeckungsstern: tiefste zwei Besuche {t2[0]:.2f} und {t2[1]:.2f} %, aufeinanderfolgend: {abs(int(i[0]) - int(i[1])) == 1}")
    ZAHLEN.update(f_eff_tief=len(tief), f_eb_tief1=float(t2[0]), f_eb_tief2=float(t2[1]), f_eff_ereignisse=len(d))


def teil_g():
    sag("\nG  Staubartige Einsetzvorlage: Verhaeltnis der Staerken (R05)")
    import trefferquote as tq
    bp, rp = tq.FARBEN["staub"]["bp"], tq.FARBEN["staub"]["rp"]
    sag(f"  Vorlage laut trefferquote.py: Tiefe in BP = {bp:.4f} x G, in RP = {rp:.4f} x G (Verhaeltnis der Bruchteile {bp / rp:.3f})")
    for d in (0.02, 0.10, 0.20, 0.40):
        v = np.log(1 - bp * d) / np.log(1 - rp * d)
        sag(f"    Tiefe {100 * d:.0f} % in G: Verhaeltnis der Staerken (-ln f) im Maximum {v:.3f}")
        ZAHLEN[f"g_verh_{int(100 * d)}"] = float(v)
    ZAHLEN.update(g_bp=float(bp), g_rp=float(rp))


if __name__ == "__main__":
    sag("NACHTRAEGLICH (post hoc). Nachrechnungen zum Gutachten eines fremden Sprachmodells vom 22.12.2026.")
    os.makedirs(ZIEL, exist_ok=True)
    S = gg.sterne()
    teil_a(S)
    teil_b(S)
    teil_c()
    teil_d()
    teil_e()
    teil_f(S)
    teil_g()
    pd.DataFrame({"groesse": list(ZAHLEN.keys()), "wert": [float(x) for x in ZAHLEN.values()]}).to_csv(f"{ZIEL}/pruefungen_zahlen.csv", index=False)
    open(f"{ZIEL}/pruefungen.log", "w", encoding="utf-8").write("\n".join(AUS) + "\n")
