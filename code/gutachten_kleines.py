"""NACHTRAEGLICH (post hoc): kleinere Nachrechnungen zum Gutachten vom 21. Dezember 2026.

Jeder Teil rechnet eine Angabe nach, die das Gutachten im ersten Entwurf des
Papers beanstandet oder vermisst hat. Nichts davon aendert die festgeschriebene
Suche; alle Zahlen sind im Paper als post hoc zu kennzeichnen.

  --asassn      G-022: Kandidat 3 in der V-Photometrie von ASAS-SN waehrend des
                Gaia-Ereignisses. Der Entwurf nannte "0.8 +- 0.3 %" ohne
                Programm; hier steht die Rechnung.
  --aktivitaet  G-024: Rang der Kandidaten im chromosphaerischen
                Aktivitaetsindex, gemessen an den Sternen des wirksamen Nenners
                (nicht an allen brauchbaren), je Viertel, mit der
                Wahrscheinlichkeit fuer den mittleren Rang.
  --begleiter   G-026: Kandidat 13 und sein Begleiter in denselben Durchgaengen,
                Besuch fuer Besuch bis Ende 2016.
  --dauer       G-030: Wie lang sind die Ereignisse? Untere Grenze (Abstand der
                Ereignisbesuche) und obere Grenze (Abstand der Besuche davor
                und danach) fuer jeden Kandidaten.
  --farbe       G-031: Verhaeltnis der Tiefen in BP und RP: Mittel, Streuung
                und formale Fehler.
  --neowise     G-033: NEOWISE bei den zwoelf uebrigen Kandidaten. Flecken
                sagen ein kleines Defizit im Infraroten voraus. Fuer jeden
                NEOWISE-Besuch wird die gleichzeitige Abweichung in G aus der
                Gaia-Messreihe abgelesen (lineare Verbindung der beiden
                naechsten Gaia-Besuche) und die Steigung Infrarot gegen G
                bestimmt.

Aufruf im Ordner code:
  python gutachten_kleines.py --asassn --aktivitaet --begleiter --dauer --farbe --neowise > ../ergebnisse/gutachten/kleines.log
"""
import sys
import numpy as np
import pandas as pd
import zusatzsuche as zs
import gutachten_gemeinsam as gg

JD_2010 = 2455197.5          # Gaia zaehlt Tage seit dem 1. Januar 2010 (TCB); der Unterschied zu HJD ist hier belanglos
SAAT = 20261221
ZIEHUNGEN = 1_000_000
ABSTAND_GAIA_MAX = 120.0     # NEOWISE-Besuche zaehlen nur, wenn die beiden naechsten Gaia-Besuche hoechstens so weit auseinander liegen
RAND_NEOWISE = 200.0         # wie im festgeschriebenen Test (Zusatzplan 2, D.3)


def mad_sigma(x):
    x = np.asarray(x, float)
    return 1.4826 * np.nanmedian(np.abs(x - np.nanmedian(x)))


def ereignis(tab):
    """Das Ereignis der Hauptsuche mit dem groessten Ausschlag (wie in Tabelle 2)."""
    funde, _ = gg.regel(tab)
    return max(funde, key=lambda e: e["ausschlag"])


# ---------------------------------------------------------------------------------------------- ASAS-SN
def teil_asassn(D):
    print("\nTeil ASAS-SN (G-022): Kandidat 3 in ASAS-SN (V) waehrend des Gaia-Ereignisses")
    sid = gg.KANDIDATEN[2]
    tab = gg.tabelle(D["platz"][sid])
    e = ereignis(tab)
    z = tab["z"]
    beginn, ende = z[e["i"]], z[e["j"]]
    print(f"  Gaia: Ereignisbesuche an den Tagen {', '.join(f'{x:.2f}' for x in z[e['i']:e['j'] + 1])} mit "
          f"{', '.join(f'{100 * (x - 1):+.2f} %' for x in tab['g'][e['i']:e['j'] + 1])} in G")
    a = pd.read_csv(gg.DAT + f"/asassn/{sid}.csv")
    a = a[np.isfinite(a.mag) & (a.mag_err > 0) & (a.mag_err < 0.1)].copy()
    a["tag"] = a.hjd - JD_2010
    print(f"  ASAS-SN: {len(a)} Messungen der Kameras {', '.join(sorted(a.camera.unique()))}, Tage {a.tag.min():.0f} bis {a.tag.max():.0f}")
    for rand in (3.0, 10.0):
        teile = []
        for kam, k in a.groupby("camera"):
            drin = (k.tag >= beginn - rand) & (k.tag <= ende + rand)
            if drin.sum() == 0 or (~drin).sum() < 10:
                continue
            sonst = k.mag[~drin]
            streu = mad_sigma(sonst)
            diff = k.mag[drin].mean() - sonst.median()          # positiv = dunkler
            fehler = streu * np.sqrt(1 / drin.sum() + 1.57 / len(sonst))
            teile.append((kam, int(drin.sum()), len(sonst), diff, fehler, streu))
            print(f"    Fenster Ereignis +- {rand:.0f} Tage, Kamera {kam}: {int(drin.sum())} Messungen im Ereignis, {len(sonst)} sonst (Streuung {1000 * streu:.0f} mmag); "
                  f"im Ereignis {1000 * diff:+.1f} +- {1000 * fehler:.1f} mmag dunkler = {100 * (10 ** (0.4 * diff) - 1):+.1f} +- {100 * 0.921 * fehler:.1f} %")
        w = np.array([1 / t[4] ** 2 for t in teile])
        d = np.array([t[3] for t in teile])
        mittel, fehler = (w * d).sum() / w.sum(), 1 / np.sqrt(w.sum())
        print(f"    Fenster Ereignis +- {rand:.0f} Tage, gewichtet ueber die Kameras: {sum(t[1] for t in teile)} Messungen, "
              f"{100 * 0.921 * mittel:+.1f} +- {100 * 0.921 * fehler:.1f} % dunkler ({mittel / fehler:.1f} sigma); Gaia im Mittel der Ereignisbesuche "
              f"{100 * (1 - tab['g'][e['i']:e['j'] + 1].mean()):.1f} % in G")
    # Massstab 1: Naechte statt Einzelmessungen. ASAS-SN nimmt je Nacht mehrere Aufnahmen kurz nacheinander auf; sie sind nicht unabhaengig.
    a["ab"] = a.mag - a.groupby("camera").mag.transform("median")
    a["nacht"] = np.floor(a.tag + 0.5).astype(int)
    n = a.groupby(["camera", "nacht"]).agg(tag=("tag", "mean"), ab=("ab", "mean"), zahl=("ab", "size")).reset_index()
    drin = (n.tag >= beginn - 3) & (n.tag <= ende + 3)
    streu_n = mad_sigma(n.ab[~drin])
    diff_n = n.ab[drin].mean() - n.ab[~drin].median()
    fehler_n = streu_n * np.sqrt(1 / drin.sum() + 1.57 / (~drin).sum())
    print(f"  nach Naechten gemittelt: {len(n)} Naechte, davon {int(drin.sum())} im Ereignis (+- 3 Tage); Streuung der Nachtmittel {1000 * streu_n:.0f} mmag; "
          f"im Ereignis {100 * 0.921 * diff_n:+.1f} +- {100 * 0.921 * fehler_n:.1f} % dunkler ({diff_n / fehler_n:.1f} sigma)")
    # Massstab 2: dasselbe Fenster an anderen Stellen der Messreihe (alle 5 Tage verschoben, mindestens 8 Messungen in mindestens 3 Naechten)
    laenge = ende - beginn + 6.0
    ereignis_wert = a.ab[(a.tag >= beginn - 3) & (a.tag <= ende + 3)].mean()
    werte = []
    for start in np.arange(a.tag.min(), a.tag.max() - laenge, 5.0):
        if abs(start - (beginn - 3)) < laenge:              # ueberlappt das Ereignis
            continue
        m = (a.tag >= start) & (a.tag <= start + laenge)
        if m.sum() >= 8 and a.nacht[m].nunique() >= 3:
            werte.append(a.ab[m].mean())
    werte = np.array(werte)
    print(f"  Fenster gleicher Laenge ({laenge:.0f} Tage) an {len(werte)} anderen Stellen der Messreihe: Mittel von {1000 * werte.min():+.1f} bis {1000 * werte.max():+.1f} mmag, "
          f"Streuung {1000 * werte.std():.1f} mmag; das Ereignis-Fenster liegt bei {1000 * ereignis_wert:+.1f} mmag; mindestens so dunkel sind {int((werte >= ereignis_wert).sum())} "
          f"der {len(werte)} Fenster ({100 * (werte >= ereignis_wert).mean():.0f} %)")
    # Stabilitaet: Mittel ueber je 60 Tage je Kamera, gegen den Median der Kamera
    a["abschnitt"] = np.floor((a.tag - (beginn - 13)) / 60.0).astype(int)      # der Abschnitt 0 enthaelt das Ereignis
    g = a.groupby("abschnitt").ab.agg(["mean", "count"])
    g = g[g["count"] >= 5]
    print(f"  Mittel ueber je 60 Tage (mindestens 5 Messungen, {len(g)} Abschnitte): Abschnitt mit dem Ereignis {1000 * g.loc[0, 'mean']:+.1f} mmag ({int(g.loc[0, 'count'])} Messungen); "
          f"andere Abschnitte von {1000 * g.drop(0)['mean'].min():+.1f} bis {1000 * g.drop(0)['mean'].max():+.1f} mmag; "
          f"mindestens so dunkel wie der Ereignis-Abschnitt: {int((g.drop(0)['mean'] >= g.loc[0, 'mean']).sum())}, mindestens 7 mmag dunkler als der Median: {int((g.drop(0)['mean'] >= 0.007).sum())}")


# ---------------------------------------------------------------------------------------------- Aktivitaet
def teil_aktivitaet(S):
    print("\nTeil Aktivitaet (G-024): Rang der Kandidaten im chromosphaerischen Index")
    import aktivitaet as ak
    akt = pd.read_csv(gg.DAT + "/aktivitaet_dr4.csv")
    d = S.merge(akt, on="source_id", how="left")
    b = d[d.brauchbar & d.activityindex.notna()].reset_index(drop=True)
    b["rang"], b["vergleichssterne"] = ak.raenge(b)             # Rang unter den brauchbaren Sternen aehnlicher Farbe, wie im Paper
    N = b[b.neff]
    mit = N[N.rang.notna()]
    K = mit[mit.kandidat > 0].sort_values("kandidat")
    print(f"  wirksamer Nenner {int(d.neff.sum())}: mit Rang {len(mit)}, ohne {int(d.neff.sum()) - len(mit)}; Kandidaten mit Rang: {len(K)}")
    oben = (mit.rang > 0.5).mean()
    print(f"  Sterne des Nenners in der aktiveren Haelfte (Rang > 0,5): {int((mit.rang > 0.5).sum())} = {100 * oben:.1f} %; im aktivsten Viertel (> 0,75): {100 * (mit.rang > 0.75).mean():.1f} %")
    print(f"  Raenge der Kandidaten: {' '.join(f'{x:.2f}' for x in K.rang)}; Mittel {K.rang.mean():.3f}; alle ueber 0,5: {bool((K.rang > 0.5).all())}")
    print(f"  Wahrscheinlichkeit, dass {len(K)} zufaellige Sterne des Nenners alle ueber 0,5 liegen: {oben ** len(K):.1e} (mit 0,5 statt {oben:.3f}: {0.5 ** len(K):.1e}); "
          "die Grenze 0,5 wurde nach Ansicht der Werte gezogen, die Zahl ist beschreibend")
    rng = np.random.default_rng(SAAT)
    r = mit.rang.values
    zuege = r[rng.integers(0, len(r), size=(ZIEHUNGEN, len(K)))].mean(axis=1)
    p = (zuege >= K.rang.mean()).mean()
    print(f"  Wahrscheinlichkeit fuer einen mittleren Rang von mindestens {K.rang.mean():.3f} bei {len(K)} zufaelligen Sternen des Nenners ({ZIEHUNGEN} Ziehungen): {p:.1e} "
          f"(mittlerer Rang im Nenner {r.mean():.3f})")
    viertel = np.minimum((mit.rang.values * 4).astype(int), 3)
    kv = np.minimum((K.rang.values * 4).astype(int), 3)
    print("  nach Vierteln des Rangs (0 bis 0,25 ... 0,75 bis 1): Sterne des Nenners " + ", ".join(str(int((viertel == q).sum())) for q in range(4))
          + "; Kandidaten " + ", ".join(str(int((kv == q).sum())) for q in range(4)))
    from scipy.stats import binom
    f4 = (viertel == 3).mean()
    print(f"  im aktivsten Viertel: {int((kv == 3).sum())} von {len(K)}, erwartet {len(K) * f4:.1f}; P(mindestens so viele) = {binom.sf((kv == 3).sum() - 1, len(K), f4):.2f}")


# ---------------------------------------------------------------------------------------------- Begleiter
def teil_begleiter(D):
    print("\nTeil Begleiter (G-026): Kandidat 13 und sein Begleiter in denselben Durchgaengen")
    k = gg.tabelle(D["platz"][gg.KANDIDATEN[12]])
    b = gg.tabelle(D["platz"][gg.BEGLEITER_13])
    zeilen = []
    for i, t in enumerate(k["z"]):
        j = int(np.argmin(np.abs(b["z"] - t)))
        if abs(b["z"][j] - t) < 0.25:
            zeilen.append({"tag": t, "kandidat_g": 100 * (k["g"][i] - 1), "begleiter_g": 100 * (b["g"][j] - 1),
                           "begleiter_bp": 100 * (b["bp"][j] - 1), "begleiter_rp": 100 * (b["rp"][j] - 1)})
    T = pd.DataFrame(zeilen)
    T["datum"] = (pd.Timestamp("2010-01-01") + pd.to_timedelta(T.tag, unit="D")).dt.strftime("%Y-%m-%d")
    T.to_csv(gg.ZIEL + "/begleiter13_besuche.csv", index=False)
    print(f"  gemeinsame Besuche: {len(T)} (Kandidat {len(k['z'])}, Begleiter {len(b['z'])} Besuche)")
    fr = T[T.tag < 2200]
    print(f"  bis Tag 2200: {len(fr)} gemeinsame Besuche, letzter am Tag {fr.tag.max():.1f} ({fr.datum.iloc[-1]}); Kandidat im Mittel {fr.kandidat_g.mean():+.2f} % "
          f"(von {fr.kandidat_g.min():+.2f} bis {fr.kandidat_g.max():+.2f} %), Begleiter im Mittel {fr.begleiter_g.mean():+.2f} %, groesste Abweichung {fr.begleiter_g.abs().max():.2f} %")
    sp = T[(T.tag >= 2200) & (T.tag < 2570)]
    print(f"  Jahr 2016 (Tage 2200 bis 2570): {len(sp)} gemeinsame Besuche")
    for r in sp.itertuples():
        marke = "  <- Begleiter mehr als 1,4 % zu hell" if r.begleiter_g > 1.4 else ""
        print(f"     Tag {r.tag:7.1f} ({r.datum}): Kandidat {r.kandidat_g:+5.2f} %, Begleiter G {r.begleiter_g:+5.2f} %, BP {r.begleiter_bp:+5.2f} %, RP {r.begleiter_rp:+5.2f} %{marke}")
    ab = T[T.tag >= 2200]
    print(f"  ab Tag 2200 ({len(ab)} Besuche): Begleiter robuste Streuung {mad_sigma(ab.begleiter_g):.2f} %, Standardabweichung {ab.begleiter_g.std():.2f} %, "
          f"mehr als 1,4 % zu hell: {int((ab.begleiter_g > 1.4).sum())}, mehr als 1,4 % zu dunkel: {int((ab.begleiter_g < -1.4).sum())}; "
          f"Kandidat robuste Streuung {mad_sigma(ab.kandidat_g):.2f} %, Standardabweichung {ab.kandidat_g.std():.2f} %; "
          f"Korrelation der beiden {np.corrcoef(ab.kandidat_g, ab.begleiter_g)[0, 1]:+.2f}")
    hell = ab[ab.begleiter_g > 1.4]
    if len(hell):
        print(f"  bei den {len(hell)} hellen Besuchen des Begleiters liegt der Kandidat zwischen {hell.kandidat_g.min():+.2f} und {hell.kandidat_g.max():+.2f} %")


# ---------------------------------------------------------------------------------------------- Dauer
def teil_dauer(D):
    print("\nTeil Dauer (G-030): untere und obere Grenze der Dauer jedes Ereignisses")
    zeilen = []
    for sid in gg.KANDIDATEN:
        tab = gg.tabelle(D["platz"][sid])
        e = ereignis(tab)
        z, g = tab["z"], tab["g"]
        i, j = e["i"], e["j"]
        zeile = {"kandidat": gg.NUMMER[sid], "source_id": sid, "ereignisbesuche": j - i + 1, "beginn": z[i], "ende": z[j], "dauer_mindestens": z[j] - z[i],
                 "tag_davor": z[i - 1] if i > 0 else np.nan, "abweichung_davor": 100 * (g[i - 1] - 1) if i > 0 else np.nan,
                 "tag_danach": z[j + 1] if j + 1 < len(z) else np.nan, "abweichung_danach": 100 * (g[j + 1] - 1) if j + 1 < len(z) else np.nan,
                 "tiefen": " ".join(f"{100 * (x - 1):+.1f}" for x in g[i:j + 1]), "streu": 100 * tab["streu"]["g"]}
        zeile["dauer_hoechstens"] = zeile["tag_danach"] - zeile["tag_davor"]
        # wie lange liegt der Stern um das Ereignis mehr als 1 % unter dem Normalwert (zusammenhaengende Folge von Besuchen)?
        a, b = i, j
        while a > 0 and g[a - 1] < 0.99:
            a -= 1
        while b + 1 < len(z) and g[b + 1] < 0.99:
            b += 1
        zeile.update(folge_unter_1_prozent=b - a + 1, folge_tage=z[b] - z[a], folge_am_anfang=a == 0, folge_am_ende=b == len(z) - 1)
        # gibt es ausserhalb dieser Folge noch weitere Folgen von mindestens zwei Besuchen mehr als 1 % unter dem Normalwert, und wie viele einzelne Besuche?
        weitere, einzelne, k = [], [], 0
        while k < len(z):
            if g[k] < 0.99:
                e_ = k
                while e_ + 1 < len(z) and g[e_ + 1] < 0.99:
                    e_ += 1
                if not (k >= a and e_ <= b):
                    (weitere if e_ > k else einzelne).append((k, e_))
                k = e_ + 1
            else:
                k += 1
        zeile.update(weitere_folgen=len(weitere), weitere_folgen_besuche=max([y - x + 1 for x, y in weitere], default=0),
                     weitere_folgen_text="; ".join(f"Tage {z[x]:.0f} bis {z[y]:.0f} (" + " ".join(f"{100 * (v - 1):+.1f}" for v in g[x:y + 1]) + " %)" for x, y in weitere),
                     einzelne_besuche_unter_1_prozent=len(einzelne), einzelne_besuche_tage=" ".join(f"{z[x]:.0f}" for x, _ in einzelne))
        zeilen.append(zeile)
        print(f"  Kandidat {zeile['kandidat']:2d}: davor " + (f"Tag {zeile['tag_davor']:.0f} {zeile['abweichung_davor']:+.1f} %" if i > 0 else "kein Besuch (Beginn der Reihe)")
              + f"; Ereignis Tage {z[i]:.0f} bis {z[j]:.0f} ({zeile['tiefen']} %); danach "
              + (f"Tag {zeile['tag_danach']:.0f} {zeile['abweichung_danach']:+.1f} %" if j + 1 < len(z) else "kein Besuch (Ende der Reihe)")
              + f"; Dauer mindestens {zeile['dauer_mindestens']:.0f}, hoechstens " + (f"{zeile['dauer_hoechstens']:.0f}" if np.isfinite(zeile["dauer_hoechstens"]) else "offen")
              + f" Tage; mehr als 1 % zu dunkel in {zeile['folge_unter_1_prozent']} Besuchen in Folge ueber {zeile['folge_tage']:.0f} Tage")
    T = pd.DataFrame(zeilen)
    T.to_csv(gg.ZIEL + "/dauer_kandidaten.csv", index=False)
    mit = T[T.tag_davor.notna() & T.tag_danach.notna()]
    ohne13 = T[T.kandidat != 13]
    print(f"  untere Grenze: {ohne13.dauer_mindestens.min():.0f} bis {ohne13.dauer_mindestens.max():.0f} Tage (ohne Kandidat 13; dieser {T[T.kandidat == 13].dauer_mindestens.iloc[0]:.0f}); "
          f"zwei Ereignisbesuche bei {int((T.ereignisbesuche == 2).sum())} der 13")
    print(f"  obere Grenze (nur die {len(mit)} Ereignisse mit Besuch davor und danach): {mit.dauer_hoechstens.min():.0f} bis {mit.dauer_hoechstens.max():.0f} Tage; "
          f"ohne Besuch davor: Kandidaten {', '.join(str(x) for x in T[T.tag_davor.isna()].kandidat)}")
    print(f"  Besuch davor: {mit.abweichung_davor.max():+.1f} bis {mit.abweichung_davor.min():+.1f} %; mehr als 0,5 % zu dunkel bei {int((mit.abweichung_davor < -0.5).sum())} von {len(mit)}; "
          f"Besuch danach (alle 13): {T.abweichung_danach.max():+.1f} bis {T.abweichung_danach.min():+.1f} %, mehr als 0,5 % zu dunkel bei {int((T.abweichung_danach < -0.5).sum())} von {int(T.abweichung_danach.notna().sum())}")
    print(f"  Folge von Besuchen mehr als 1 % unter dem Normalwert um das Ereignis: {T.folge_unter_1_prozent.min()} bis {T.folge_unter_1_prozent.max()} Besuche, "
          f"{T.folge_tage.min():.0f} bis {T.folge_tage.max():.0f} Tage (Median {T.folge_tage.median():.0f})")
    for r in T[T.weitere_folgen > 0].itertuples():
        print(f"  weitere Folge von mindestens zwei Besuchen mehr als 1 % unter dem Normalwert: Kandidat {r.kandidat}: {r.weitere_folgen_text}")
    print(f"  weitere Folgen haben {int((T.weitere_folgen > 0).sum())} der 13 (Kandidaten {', '.join(str(x) for x in T[T.weitere_folgen > 0].kandidat)}); "
          f"nur einzelne weitere Besuche mehr als 1 % unter dem Normalwert: Kandidaten {', '.join(str(x) for x in T[(T.weitere_folgen == 0) & (T.einzelne_besuche_unter_1_prozent > 0)].kandidat)}; "
          f"keinen weiteren solchen Besuch: Kandidaten {', '.join(str(x) for x in T[(T.weitere_folgen == 0) & (T.einzelne_besuche_unter_1_prozent == 0)].kandidat)}")


# ---------------------------------------------------------------------------------------------- Farbe
def teil_farbe(D):
    print("\nTeil Farbe (G-031): Verhaeltnis R der Tiefen in BP und RP")
    zeilen = []
    for sid in gg.KANDIDATEN:
        tab = gg.tabelle(D["platz"][sid])
        e = ereignis(tab)
        i, j = e["i"], e["j"]
        w = {k: tab[k][i:j + 1] for k in ("bp", "rp")}
        beide = np.isfinite(w["bp"]) & np.isfinite(w["rp"]) & (w["bp"] > 0) & (w["rp"] > 0)
        nb = int(beide.sum())
        if nb == 0:
            zeilen.append({"kandidat": gg.NUMMER[sid], "R": np.nan})
            continue
        a = {k: -np.log(w[k][beide]).mean() for k in ("bp", "rp")}
        f = {k: tab["streu"][k] / np.sqrt(nb) for k in ("bp", "rp")}
        R = a["bp"] / a["rp"]
        zeilen.append({"kandidat": gg.NUMMER[sid], "R": R, "R_fehler_formal": R * np.hypot(f["bp"] / a["bp"], f["rp"] / a["rp"]), "besuche_beide": nb,
                       "bp": 100 * a["bp"], "rp": 100 * a["rp"], "bp_fehler": 100 * f["bp"], "rp_fehler": 100 * f["rp"], "R_tabelle": e["bp_zu_rp"]})
    T = pd.DataFrame(zeilen)
    T.to_csv(gg.ZIEL + "/farbverhaeltnis_kandidaten.csv", index=False)
    m = T[T.R.notna()]
    print("  R je Kandidat (formaler Fehler aus der Schwankung des Sterns in BP und RP): " + "; ".join(f"{r.kandidat}: {r.R:.2f} +- {r.R_fehler_formal:.2f}" for r in m.itertuples()))
    print(f"  ohne gemeinsame Messung in BP und RP: Kandidat {', '.join(str(x) for x in T[T.R.isna()].kandidat)}")

    def bericht(name, x):
        print(f"  {name}: {len(x)} Werte, Mittel {x.R.mean():.3f} +- {x.R.std() / np.sqrt(len(x)):.3f}, Median {x.R.median():.2f}, Streuung {x.R.std():.3f}, "
              f"formale Fehler {x.R_fehler_formal.min():.2f} bis {x.R_fehler_formal.max():.2f}")
        return x.R.mean(), x.R.std(), len(x)

    bericht("alle mit Farbe", m)
    mw, s, n = bericht("ohne Kandidat 10", m[m.kandidat != 10])
    o = m[m.kandidat != 10]
    chi2 = (((o.R - o.R.mean()) / o.R_fehler_formal) ** 2).sum()
    from scipy.stats import chi2 as c2
    print(f"    chi^2 der {n} Werte um ihr Mittel mit den formalen Fehlern: {chi2:.2f} bei {n - 1} Freiheitsgraden; so klein oder kleiner mit Wahrscheinlichkeit {c2.cdf(chi2, n - 1):.1e}; "
          f"formale Fehler im Median {np.median(o.R_fehler_formal) / s:.1f}-mal so gross wie die Streuung")
    print(f"    Abstand des Mittels vom Wert fuer interstellaren Staub (1,66): {(zs.STAUB_VERHAELTNIS - mw) / (s / np.sqrt(n)):.1f} Standardfehler; von 1 (grau): {(mw - 1) / (s / np.sqrt(n)):.1f}; "
          f"Einzelwerte unter 1,66 um {((zs.STAUB_VERHAELTNIS - o.R) / s).min():.1f} bis {((zs.STAUB_VERHAELTNIS - o.R) / s).max():.1f} Streuungen")
    z10 = m[m.kandidat == 10].R.iloc[0]
    print(f"    Kandidat 10: R = {z10:.2f}, {(mw - z10) / (s * np.sqrt(1 + 1 / n)):.1f} Streuungen unter den uebrigen (mit dem formalen Fehler von Kandidat 10: {(mw - z10) / m[m.kandidat == 10].R_fehler_formal.iloc[0]:.1f} sigma)")


# ---------------------------------------------------------------------------------------------- NEOWISE
def steigung(z, g, n, band):
    """Gewichtete Gerade Infrarot gegen die gleichzeitige Abweichung in G. Gibt (Steigung, Fehler, Zahl, chi^2, Spanne in G) zurueck."""
    x, y, f = [], [], []
    for r in n.itertuples():
        m, mf = getattr(r, band), getattr(r, band + "_fehler")
        if not np.isfinite(m) or not np.isfinite(mf) or mf <= 0:
            continue
        j = np.searchsorted(z, r.zeit)
        if j == 0 or j == len(z) or z[j] - z[j - 1] > ABSTAND_GAIA_MAX:
            continue
        x.append(g[j - 1] + (g[j] - g[j - 1]) * (r.zeit - z[j - 1]) / (z[j] - z[j - 1]))
        y.append(m)
        f.append(mf)
    x, y, f = np.array(x), np.array(y), np.array(f)
    if len(x) < 5 or np.ptp(x) < 0.01:
        return np.nan, np.nan, len(x), np.nan, np.nan
    w = 1 / f ** 2
    xm, ym = (w * x).sum() / w.sum(), (w * y).sum() / w.sum()
    sxx = (w * (x - xm) ** 2).sum()
    s = (w * (x - xm) * (y - ym)).sum() / sxx
    chi = (w * (y - ym - s * (x - xm)) ** 2).sum() / (len(x) - 2)
    return s, np.sqrt(max(chi, 1.0) / sxx), len(x), chi, 1000 * np.ptp(x)


def stapel(werte):
    """Gewichtetes Mittel von (Steigung, Fehler)-Paaren; der Fehler wird mit der Streuung der Werte skaliert, wenn chi^2 je Freiheitsgrad ueber 1 liegt."""
    s = np.array([w[0] for w in werte])
    f = np.array([w[1] for w in werte])
    gut = np.isfinite(s) & np.isfinite(f)
    s, f = s[gut], f[gut]
    w = 1 / f ** 2
    mittel = (w * s).sum() / w.sum()
    chi = (w * (s - mittel) ** 2).sum() / max(len(s) - 1, 1)
    return mittel, np.sqrt(max(chi, 1.0) / w.sum()), len(s), chi


def stapel_gegenprobe(D, kn):
    """Gegenprobe: NEOWISE-Besuche jedes Sterns gegen die Gaia-Messreihe eines ANDEREN Kandidaten. Erwartet: keine Steigung."""
    reihen, wise = {}, {}
    for sid in gg.KANDIDATEN[:12]:
        tab = gg.tabelle(D["platz"][sid])
        reihen[sid] = (tab["z"], -2.5 * np.log10(tab["g"]))
        wise[sid] = pd.read_csv(gg.ERG + f"/neowise/besuche_{sid}.csv")
    for band in ("w1", "w2"):
        satt = {sid: isinstance(kn.loc[sid].hinweis, str) and (band.upper() + " ueberbelichtet") in kn.loc[sid].hinweis for sid in reihen}
        ids = [sid for sid in reihen if not satt[sid]]
        echt = stapel([steigung(*reihen[sid], wise[sid], band)[:2] for sid in ids])
        falsch = []
        for versatz in range(1, len(ids)):
            falsch.append(stapel([steigung(*reihen[ids[(i + versatz) % len(ids)]], wise[sid], band)[:2] for i, sid in enumerate(ids)])[0])
        falsch = np.array(falsch)
        print(f"  {band.upper()}, nicht ueberbelichtete Sterne ({len(ids)}): gestapelte Steigung {echt[0]:+.3f} +- {echt[1]:.3f} (chi^2 je Freiheitsgrad {echt[3]:.1f}); "
              f"Gegenprobe mit der Gaia-Reihe eines anderen Kandidaten ({len(falsch)} Vertauschungen): Mittel {falsch.mean():+.3f}, Streuung {falsch.std():.3f}, "
              f"groesster Wert {falsch.max():+.3f}; mindestens so gross wie der echte Wert: {int((falsch >= echt[0]).sum())}")


def teil_neowise(D):
    print("\nTeil NEOWISE (G-033): Infrarot bei den zwoelf uebrigen Kandidaten (Flecken sagen ein Defizit voraus)")
    kn = pd.read_csv(gg.ERG + "/kandidaten_neowise.csv").set_index("source_id")
    # (1) der festgeschriebene Vergleich (Besuche innerhalb von 200 Tagen um das Ereignis gegen die uebrigen), gestapelt
    for band in ("w1", "w2"):
        d, f, namen = [], [], []
        for sid in gg.KANDIDATEN[:12]:
            r = kn.loc[sid]
            if not np.isfinite(r[band + "_heller"]) or not np.isfinite(r[band + "_sigma"]) or r[band + "_sigma"] == 0:
                continue
            satt = isinstance(r.hinweis, str) and (band.upper() + " ueberbelichtet") in r.hinweis
            d.append(-1000 * r[band + "_heller"])                 # positiv = im Ereignis dunkler, mmag
            f.append(abs(1000 * r[band + "_heller"] / r[band + "_sigma"]))
            namen.append((gg.NUMMER[sid], satt))
        d, f = np.array(d), np.array(f)
        w = 1 / f ** 2
        gut = np.array([not s for _, s in namen])
        print(f"  {band.upper()}, Besuche innerhalb von {RAND_NEOWISE:.0f} Tagen um das Ereignis gegen die uebrigen: {len(d)} Kandidaten, gewichtetes Mittel "
              f"{(w * d).sum() / w.sum():+.1f} +- {1 / np.sqrt(w.sum()):.1f} mmag dunkler; nur die {int(gut.sum())} nicht ueberbelichteten: "
              f"{(w[gut] * d[gut]).sum() / w[gut].sum():+.1f} +- {1 / np.sqrt(w[gut].sum()):.1f} mmag")
    # Gegenprobe zu (1): dieselbe Rechnung mit dem Ereignis-Fenster eines ANDEREN Kandidaten (alle Vertauschungen der zwoelf)
    import pruefpaket as pp
    fenster = {sid: (kn.loc[sid].beginn, kn.loc[sid].ende) for sid in gg.KANDIDATEN[:12]}
    wise = {sid: pd.read_csv(gg.ERG + f"/neowise/besuche_{sid}.csv") for sid in gg.KANDIDATEN[:12]}
    for band in ("w1", "w2"):
        ids = [sid for sid in gg.KANDIDATEN[:12] if not (isinstance(kn.loc[sid].hinweis, str) and (band.upper() + " ueberbelichtet") in kn.loc[sid].hinweis)]

        def gestapelt(zuordnung):
            d, f = [], []
            for sid, von in zuordnung:
                r = pp.infrarot_im_ereignis(wise[sid], *fenster[von])
                if np.isfinite(r[band + "_heller"]) and np.isfinite(r[band + "_sigma"]) and r[band + "_sigma"] != 0:
                    d.append(-1000 * r[band + "_heller"])
                    f.append(abs(1000 * r[band + "_heller"] / r[band + "_sigma"]))
            d, f = np.array(d), np.array(f)
            w = 1 / f ** 2
            return (w * d).sum() / w.sum()

        echt = gestapelt([(sid, sid) for sid in ids])
        falsch = np.array([gestapelt([(sid, ids[(i + v) % len(ids)]) for i, sid in enumerate(ids)]) for v in range(1, len(ids))])
        print(f"  {band.upper()}, nicht ueberbelichtete ({len(ids)}): mit dem eigenen Fenster {echt:+.1f} mmag; mit dem Fenster eines anderen Kandidaten ({len(falsch)} Vertauschungen): "
              f"Mittel {falsch.mean():+.1f}, Streuung {falsch.std():.1f}, groesster Wert {falsch.max():+.1f} mmag; mindestens so gross wie der echte Wert: {int((falsch >= echt).sum())}")
    # (2) Steigung Infrarot gegen G je Stern
    zeilen = []
    for sid in gg.KANDIDATEN:
        tab = gg.tabelle(D["platz"][sid])
        z, g = tab["z"], -2.5 * np.log10(tab["g"])                # Abweichung in G in Groessenklassen, positiv = dunkler
        n = pd.read_csv(gg.ERG + f"/neowise/besuche_{sid}.csv")
        hinweis = kn.loc[sid].hinweis if isinstance(kn.loc[sid].hinweis, str) else ""
        zeile = {"kandidat": gg.NUMMER[sid], "source_id": sid}
        for band in ("w1", "w2"):
            st, fe, zahl, chi, spanne = steigung(z, g, n, band)
            zeile.update({band + "_besuche": zahl, band + "_ueberbelichtet": (band.upper() + " ueberbelichtet") in hinweis,
                          band + "_steigung": st, band + "_fehler": fe, band + "_chi2": chi, band + "_spanne_g_mmag": spanne})
        zeilen.append(zeile)
    T = pd.DataFrame(zeilen)
    T.to_csv(gg.ZIEL + "/neowise_steigungen.csv", index=False)
    stapel_gegenprobe(D, kn)
    print(f"  Steigung Infrarot gegen G (Groessenklassen je Groessenklasse; Flecken wie bei Kandidat 13: 0,2 bis 0,3; Staub nahe am Stern: null oder negativ). "
          f"NEOWISE-Besuche zaehlen, wenn die beiden naechsten Gaia-Besuche hoechstens {ABSTAND_GAIA_MAX:.0f} Tage auseinander liegen.")
    for r in T.itertuples():
        print(f"    Kandidat {r.kandidat:2d}: W1 {r.w1_steigung:+.2f} +- {r.w1_fehler:.2f} ({r.w1_besuche} Besuche{', ueberbelichtet' if r.w1_ueberbelichtet else ''}); "
              f"W2 {r.w2_steigung:+.2f} +- {r.w2_fehler:.2f} ({r.w2_besuche} Besuche{', ueberbelichtet' if r.w2_ueberbelichtet else ''})")
    for band in ("w1", "w2"):
        for name, x in (("die zwoelf ohne Kandidat 13", T[T.kandidat != 13]), ("davon nicht ueberbelichtet", T[(T.kandidat != 13) & ~T[band + "_ueberbelichtet"]])):
            x = x[np.isfinite(x[band + "_steigung"])]
            mittel, fehler, zahl, chi = stapel(list(zip(x[band + "_steigung"], x[band + "_fehler"])))
            print(f"  {band.upper()}, {name}: {zahl} Sterne, gewichtetes Mittel der Steigung {mittel:+.3f} +- {fehler:.3f} (Fehler mit der Streuung skaliert; chi^2 je Freiheitsgrad {chi:.1f}); "
                  f"ungewichtet {x[band + '_steigung'].mean():+.3f} +- {x[band + '_steigung'].std() / np.sqrt(len(x)):.3f}; positiv bei {int((x[band + '_steigung'] > 0).sum())} von {zahl}")
    r13 = T[T.kandidat == 13].iloc[0]
    print(f"  zum Vergleich Kandidat 13 mit demselben Verfahren (ohne den Begleiter als Bezug): W1 {r13.w1_steigung:+.2f} +- {r13.w1_fehler:.2f}, W2 {r13.w2_steigung:+.2f} +- {r13.w2_fehler:.2f}")


if __name__ == "__main__":
    print("NACHTRAEGLICH (post hoc), Anlass: Gutachten vom 21.12.2026 (G-022, G-024, G-026, G-030, G-031, G-033). Aendert nichts an der festgeschriebenen Suche.")
    S = gg.sterne()
    D = gg.lade()
    if "--asassn" in sys.argv:
        teil_asassn(D)
    if "--aktivitaet" in sys.argv:
        teil_aktivitaet(S)
    if "--begleiter" in sys.argv:
        teil_begleiter(D)
    if "--dauer" in sys.argv:
        teil_dauer(D)
    if "--farbe" in sys.argv:
        teil_farbe(D)
    if "--neowise" in sys.argv:
        teil_neowise(D)
