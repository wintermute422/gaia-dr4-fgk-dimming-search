"""NACHTRAEGLICH (post hoc): Was zeigen die 783 Sterne, die die Suche als "zu unruhig" ausschliesst?

Anlass: Gutachten vom 21. Dezember 2026, Befunde G-048 und G-023. Die Regel
der Hauptsuche schliesst Sterne aus, deren Besuche um mehr als 2 % schwanken
(suche.STREU_MAX). Das steht im Analyseplan und bleibt so. Der erste Entwurf
des Papers nannte von diesen Sternen nur die Zahl. Seine Aussagen ueber tiefe
Verdunkelungen und ueber Trends gelten deshalb nur fuer Sterne bis 2 %
Schwankung. Hier wird die ausgeschlossene Gruppe beschrieben. Sie wird damit
nicht nachtraeglich durchsucht: Kandidaten entstehen hier keine.

Was gerechnet wird (fuer die Sterne mit mindestens 30 Besuchen und mehr als
2 % Schwankung):
  1. Wie viele bestehen die Filterschritte 1, 2 (Lesart a) und 4, die auch den
     wirksamen Nenner des Papers bestimmen?
  2. Was faende die Regel der Hauptsuche, wenn es die Grenze von 2 % nicht
     gaebe (Schwelle dann 5 sigma, also ueber 10 %)?
  3. Sterne mit mindestens zwei aufeinanderfolgenden Besuchen, die mehr als
     10 % unter dem Normalwert liegen. Dazu zwei Angaben zur Farbe:
     (a) das Kriterium der Hauptsuche (zusatzsuche.farbe: BP und RP je
         mindestens 3 sigma der EIGENEN Schwankung des Sterns). Es ist fuer
         diese Sterne ungeeignet, weil ihre Schwankung in BP und RP selbst
         mehrere Prozent betraegt: eine Verdunkelung von 12 % in zwei Besuchen
         bleibt bei 8 % Schwankung unter 3 sigma, und umgekehrt genuegen bei
         sehr ruhigem RP schon 1 bis 2 %. Es wird nur der Vollstaendigkeit
         halber mitgefuehrt.
     (b) das Verhaeltnis der Tiefen: Ueber die Besuche der tiefen Folgen wird
         der Median der Verdunkelung in G, BP und RP gebildet. "In allen drei
         Farben" heisst: BP und RP sind je mindestens ANTEIL_FARBE (0,3) so
         tief wie G. "Nur in G" heisst: BP und RP bleiben darunter. Die
         Einteilung ist dieselbe, wenn man 0,5 verlangt (wird ausgegeben).
  4. Stetige Trends aus zusatz_sterne.csv: mindestens 1 % je Jahr, mindestens
     das Fuenffache des eigenen Fehlers, beide Haelften der Messzeit in
     derselben Richtung, BP und RP nicht widersprechend. Die uebrigen
     Bedingungen der Trendregel (Reststreuung hoechstens 0,5 %) koennen diese
     Sterne nicht erfuellen.
  5. Eigenschaften: Gaia-Klasse, Rang im chromosphaerischen Aktivitaetsindex
     (aktivitaet.py), Rotationsperiode, Lage zur Hauptreihe.

Aufruf im Ordner code:  python gutachten_unruhige.py > ../ergebnisse/gutachten/unruhige.log
Ausgabe: ../ergebnisse/gutachten/unruhige_sterne.csv (eine Zeile je Stern, der
die Filter besteht), unruhige_tiefe_laeufe.csv
"""
import numpy as np
import pandas as pd
import suche
import zusatzsuche as zs
import gutachten_gemeinsam as gg

TIEF = 0.10
ANTEIL_FARBE = 0.3      # BP und RP muessen mindestens diesen Anteil der Tiefe in G zeigen


def laeufe(drin, mindestens=2):
    aus, i, n = [], 0, len(drin)
    while i < n:
        if drin[i]:
            j = i
            while j + 1 < n and drin[j + 1]:
                j += 1
            if j - i + 1 >= mindestens:
                aus.append((i, j))
            i = j + 1
        else:
            i += 1
    return aus


def aktivitaetsraenge(S, U):
    """Rang jedes Sterns aus U im chromosphaerischen Aktivitaetsindex, gemessen
    an den BRAUCHBAREN Sternen derselben Parameterquelle und aehnlicher Farbe
    (Fenster und Mindestzahl wie in aktivitaet.raenge). Die Sterne aus U sind
    selbst nicht brauchbar und stehen deshalb nicht in der Vergleichsmenge."""
    import aktivitaet as ak
    akt = pd.read_csv(gg.DAT + "/aktivitaet_dr4.csv")
    A = S[["source_id", "bp_rp", "brauchbar"]].merge(akt, on="source_id", how="left")
    A = A[A.activityindex.notna()]
    bezug = {q: (g.bp_rp.values, g.activityindex.values) for q, g in A[A.brauchbar].groupby("activityindex_input")}
    aus = {}
    for r in A[A.source_id.isin(U.source_id)].itertuples():
        if r.activityindex_input not in bezug:
            continue
        farbe, index = bezug[r.activityindex_input]
        nachbarn = index[np.abs(farbe - r.bp_rp) <= ak.FENSTER]
        if len(nachbarn) >= 20:
            aus[int(r.source_id)] = ((nachbarn < r.activityindex).sum() + 0.5 * (nachbarn == r.activityindex).sum()) / len(nachbarn)
    return pd.Series(aus, dtype=float)


if __name__ == "__main__":
    print("NACHTRAEGLICH (post hoc), Anlass: Gutachten vom 21.12.2026 (G-048, G-023). Aendert nichts an der festgeschriebenen Suche.")
    S = gg.sterne()
    Z = pd.read_csv(gg.ERG + "/zusatz_sterne.csv")
    unruhig = (S.besuche >= 30) & S.zu_unruhig.fillna(False).astype(bool)
    U = S[unruhig].copy()
    print(f"Sterne mit mindestens 30 Besuchen und sigma_G > 2 %: {len(U)}; Median sigma_G {100 * U.streu.median():.1f} %, "
          f"90. Perzentil {100 * U.streu.quantile(0.9):.1f} %, groesster Wert {100 * U.streu.max():.1f} %")
    print(f"  davon Nachbar < 5 Bogensekunden (Schritt 1): {int(U.s1.sum())}; Schritt 2 (Lesart a): {int(U.s2.sum())} "
          f"(Doppelstern-Tabellen {int(U.doppel.sum())}, Veraenderliche anderer Klassen {int(U.ver.sum())}); Infrarot-Ueberschuss: {int(U.s4.sum())}")
    F = U[U.filter_124].copy()
    print(f"  bestehen die Schritte 1, 2 (a) und 4: {len(F)}  (Gaia-Klasse SOLARLIKE: {int(F.solar.sum())}, mit Rotationsmodulation verzeichnet: {int(F.rot.sum())})")
    N = S[S.neff]
    print(f"  zum Vergleich wirksamer Nenner: {len(N)} Sterne, SOLARLIKE {100 * N.solar.mean():.0f} %, mit Rotationsmodulation {100 * N.rot.mean():.0f} %")

    # Eigenschaften: Aktivitaetsrang wie im Paper (aktivitaet.py), Rotation, Lage zur Hauptreihe
    rang = aktivitaetsraenge(S, U)              # Reihe: source_id -> Rang gegen die brauchbaren Sterne
    rot = pd.read_csv(gg.DAT + "/rotation_dr4.csv").set_index("source_id")
    sp = pd.read_csv(gg.DAT + "/stichprobe_dr4.csv").set_index("source_id")

    # Bezug fuer die Lage im Farben-Helligkeits-Diagramm: Median der absoluten Helligkeit der
    # Sterne des wirksamen Nenners mit aehnlicher Farbe (|Unterschied in BP-RP| <= 0,05 mag)
    nf, nm = N.bp_rp.values, sp.M_G.reindex(N.source_id.values).values

    def reihe(farbe):
        nah = np.abs(nf - farbe) <= 0.05
        return np.nanmedian(nm[nah]) if nah.sum() >= 20 else np.nan

    D = gg.lade()
    zeilen, tiefe = [], []
    n_regel = 0
    for r in F.itertuples():
        tab = gg.tabelle(D["platz"][int(r.source_id)])
        z, rel = tab["z"], tab["g"]
        streu = tab["streu"]["g"]
        # Regel der Hauptsuche ohne die Grenze von 2 %
        grenze = max(suche.TIEFE_MIN, suche.SIGMA_MIN * streu)
        regel = any(zs.farbe(tab, {"i": i, "j": j, "richtung": -1})["drei_farben"] != "nein" for i, j in laeufe((1.0 - rel) > grenze))
        n_regel += regel
        z10 = laeufe((1.0 - rel) > TIEF)
        farben = [zs.farbe(tab, {"i": i, "j": j, "richtung": -1}) for i, j in z10]
        status = [f["drei_farben"] for f in farben]
        in_lauf = np.zeros(len(z), bool)
        for i, j in z10:
            in_lauf[i:j + 1] = True
        if in_lauf.any():
            with np.errstate(all="ignore"):
                tg, tb, tr = (1 - np.nanmedian(tab[k][in_lauf]) for k in ("g", "bp", "rp"))
            anteil = np.nanmin([tb / tg, tr / tg]) if np.isfinite(tb) and np.isfinite(tr) else np.nan
        else:
            tg = tb = tr = anteil = np.nan
        zeile = {"source_id": int(r.source_id), "g_mag": r.phot_g_mean_mag, "bp_rp": r.bp_rp, "besuche": len(z), "streu_prozent": 100 * streu,
                 "tiefe_g_median": 100 * tg, "tiefe_bp_median": 100 * tb, "tiefe_rp_median": 100 * tr, "kleinster_farbanteil": anteil,
                 "besuche_in_tiefen_folgen": int(in_lauf.sum()),
                 "abstand_hauptreihe_mag": sp.M_G.get(int(r.source_id), np.nan) - reihe(r.bp_rp),
                 "schwelle_5sigma_prozent": 100 * grenze, "regel_ohne_grenze": bool(regel), "tiefster_besuch_prozent": 100 * (1 - rel.min()),
                 "spannweite_prozent": 100 * (np.percentile(rel, 95) - np.percentile(rel, 5)),
                 "laeufe_ueber_10": len(z10), "in_drei_farben": int(sum(s == "ja" for s in status)),
                 "nur_g": int(sum(s == "nein" for s in status)), "nicht_pruefbar": int(sum(s == "nicht_pruefbar" for s in status)),
                 "solarlike": bool(r.solar), "rotation": bool(r.rot),
                 "rotationsperiode": rot.best_rotation_period.get(int(r.source_id), np.nan),
                 "M_G": sp.M_G.get(int(r.source_id), np.nan)}
        zeilen.append(zeile)
        for (i, j), f in zip(z10, farben):
            tiefe.append({"source_id": int(r.source_id), "beginn": z[i], "ende": z[j], "besuche": j - i + 1, "tiefe_prozent": 100 * (1 - rel[i:j + 1].min()),
                          "dauer_mindestens": z[j] - z[i], "drei_farben": f["drei_farben"], "bp_zu_rp": f.get("bp_zu_rp", np.nan),
                          "am_anfang": i == 0, "am_ende": j == len(z) - 1})
    T = pd.DataFrame(zeilen)
    L = pd.DataFrame(tiefe)
    print(f"\nRegel der Hauptsuche ohne die Grenze von 2 % (Schwelle 5 sigma): {n_regel} der {len(T)} Sterne erfuellen sie "
          f"(kleinste Schwelle in der Gruppe {T.schwelle_5sigma_prozent.min():.1f} %, Median {T.schwelle_5sigma_prozent.median():.1f} %)")
    T["alle_farben"] = (T.laeufe_ueber_10 > 0) & (T.kleinster_farbanteil >= ANTEIL_FARBE)
    mit = T[T.laeufe_ueber_10 > 0]
    drei = T[T.alle_farben]
    nurg = T[(T.laeufe_ueber_10 > 0) & (T.kleinster_farbanteil < ANTEIL_FARBE)]
    offen = T[(T.laeufe_ueber_10 > 0) & T.kleinster_farbanteil.isna()]
    print(f"Mindestens zwei Besuche in Folge mehr als 10 % unter dem Normalwert: {len(mit)} Sterne")
    print(f"  (b) nach dem Verhaeltnis der Tiefen: in allen drei Farben (BP und RP je mindestens {ANTEIL_FARBE:.1f} der Tiefe in G): {len(drei)}; "
          f"nur in G: {len(nurg)}; nicht pruefbar: {len(offen)}; mit der Forderung 0,5 statt {ANTEIL_FARBE:.1f}: "
          f"{int((mit.kleinster_farbanteil >= 0.5).sum())} und {int((mit.kleinster_farbanteil < 0.5).sum())}")
    print(f"      kleinster Farbanteil der Sterne 'alle drei Farben': {drei.kleinster_farbanteil.min():.2f} bis {drei.kleinster_farbanteil.max():.2f}; "
          f"der Sterne 'nur in G': {nurg.kleinster_farbanteil.min():.2f} bis {nurg.kleinster_farbanteil.max():.2f}")
    print(f"  (a) nach dem Kriterium der Hauptsuche (3 sigma der eigenen Schwankung in BP und RP, fuer diese Sterne ungeeignet): "
          f"{int((mit.in_drei_farben > 0).sum())} mit mindestens einer bestaetigten Folge, {int((mit.in_drei_farben == 0).sum())} ohne")
    for r in mit.sort_values("tiefster_besuch_prozent", ascending=False).itertuples():
        l = L[L.source_id == r.source_id]
        art = "alle drei Farben" if r.alle_farben else "nur G"
        print(f"   {r.source_id}  G {r.g_mag:5.2f}  BP-RP {r.bp_rp:.2f}  dM {r.abstand_hauptreihe_mag:+.2f}  sigma_G {r.streu_prozent:4.1f} %  tiefster Besuch {r.tiefster_besuch_prozent:4.1f} %  "
              f"Folgen {r.laeufe_ueber_10} (laengste {int(l.besuche.max())} Besuche ueber mindestens {l.dauer_mindestens.max():.0f} Tage)  "
              f"Median der tiefen Besuche G {r.tiefe_g_median:4.1f} BP {r.tiefe_bp_median:4.1f} RP {r.tiefe_rp_median:4.1f} %  {art}  "
              f"am Ende der Reihe: {'ja' if l.am_ende.any() else 'nein'}  SOLARLIKE {'ja' if r.solarlike else 'nein'}  P_rot {r.rotationsperiode:.1f} d")
    ld = L[L.source_id.isin(drei.source_id)]
    print(f"  Sterne 'alle drei Farben': tiefster Besuch {drei.tiefster_besuch_prozent.min():.1f} bis {drei.tiefster_besuch_prozent.max():.1f} %; "
          f"Spannweite (5. bis 95. Perzentil der Besuche) {drei.spannweite_prozent.min():.0f} bis {drei.spannweite_prozent.max():.0f} %; "
          f"laengste Folge {int(ld.besuche.max())} Besuche, {ld.dauer_mindestens.max():.0f} Tage; Folge am Ende der Reihe bei "
          f"{int(ld.groupby('source_id').am_ende.any().sum())} Sternen; SOLARLIKE {int(drei.solarlike.sum())}; "
          f"heller als die Hauptreihe des Nenners um mehr als 0,3 mag: {int((drei.abstand_hauptreihe_mag < -0.3).sum())}; "
          f"BP/RP der tiefen Besuche (Median der Sterne) {np.median(drei.tiefe_bp_median / drei.tiefe_rp_median):.2f}")
    print(f"  Sterne 'nur in G': Tiefe der tiefen Besuche in G {nurg.tiefe_g_median.min():.1f} bis {nurg.tiefe_g_median.max():.1f} %, "
          f"in BP {nurg.tiefe_bp_median.min():.1f} bis {nurg.tiefe_bp_median.max():.1f} %, in RP {nurg.tiefe_rp_median.min():.1f} bis {nurg.tiefe_rp_median.max():.1f} %; "
          f"Anteil der Besuche in tiefen Folgen oder tiefer als 10 %: siehe Messreihen")

    # stetige Trends aus der festgeschriebenen Auswertung (zusatz_sterne.csv)
    z = Z.set_index("source_id").reindex(U.source_id.values)
    trend = (z.g_steigung.abs() >= 0.01) & (z.g_steigung.abs() >= 5 * z.g_fehler) & z.stetig.fillna(False).astype(bool) & (z.drei_farben != "nein")
    u_trend = set(z.index[trend.values])
    f_trend = z.loc[[s for s in F.source_id if s in u_trend]]
    print(f"\nStetiger Trend von mindestens 1 %/Jahr (5-facher Fehler, beide Haelften gleichgerichtet, Farben nicht widersprechend): "
          f"{len(u_trend)} der {len(U)}; unter den {len(F)}, die die Filter bestehen: {len(f_trend)} "
          f"({int((f_trend.g_steigung < 0).sum())} dunkler, {int((f_trend.g_steigung > 0).sum())} heller); "
          f"Betrag {100 * f_trend.g_steigung.abs().min():.1f} bis {100 * f_trend.g_steigung.abs().max():.1f} %/Jahr")
    T["trend_prozent_je_jahr"] = [100 * z.g_steigung.get(s, np.nan) if s in u_trend else np.nan for s in T.source_id]
    beide = T[T.alle_farben & T.trend_prozent_je_jahr.notna()]
    print(f"  Sterne mit tiefer Folge in allen drei Farben UND stetigem Trend: {len(beide)}")
    if rang is not None:
        T["aktivitaetsrang"] = T.source_id.map(rang)
        for name, t in (("alle, die die Filter bestehen", T), ("mit tiefen Folgen in allen drei Farben", T[T.alle_farben]),
                        ("mit stetigem Trend", T[T.trend_prozent_je_jahr.notna()])):
            w = t.aktivitaetsrang.dropna()
            print(f"  Aktivitaetsrang, {name}: {len(w)} von {len(t)} mit Index; Median {w.median():.2f}; in der aktiveren Haelfte {int((w > 0.5).sum())}, "
                  f"im aktivsten Viertel {int((w > 0.75).sum())}")
    p = T.rotationsperiode.dropna()
    print(f"  Rotationsperiode (Gaia) bekannt fuer {len(p)} von {len(T)}: Median {p.median():.1f} Tage, unter 5 Tagen: {int((p < 5).sum())}; "
          f"zum Vergleich Nenner: Median {rot.best_rotation_period.reindex(N.source_id.values).median():.1f} Tage")
    T.to_csv(gg.ZIEL + "/unruhige_sterne.csv", index=False)
    L.to_csv(gg.ZIEL + "/unruhige_tiefe_laeufe.csv", index=False)
    # Bezugsgroessen fuer das Paper
    print(f"\nFuer das Paper: durchsuchte Sterne des Nenners {len(N)}; nicht durchsuchte, die dieselben Filter bestehen, {len(T)} "
          f"({100 * len(T) / (len(N) + len(T)):.1f} % der Summe); mit tiefen Folgen ueber 10 % in allen drei Farben: {len(drei)} "
          f"= {100 * len(drei) / len(T):.1f} % dieser Gruppe und {100 * len(drei) / (len(N) + len(T)):.3f} % der Summe")
