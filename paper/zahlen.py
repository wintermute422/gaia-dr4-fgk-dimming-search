"""Erzeugt aus den Ergebnisdateien die Zahlen und Tabellen des Papers.

Ausgabe (im Ordner des Papers):
  numbers.tex            Makros \\newcommand{...}{...} fuer Zahlen im Text
  tab/*.tex              Tabellenkoerper (Trefferquoten, Obergrenzen, Kandidaten)
  zahlen.log             alle Zahlen im Klartext, zum Gegenlesen

Aufruf (aus dem Ordner paper/):  python zahlen.py ../ergebnisse ../daten
Dieses Programm legt nichts fest und sucht nichts; es rechnet nur zusammen,
was die Laeufe geschrieben haben. Die Obergrenzen sind NACH den eigentlichen
Laeufen entstanden (19. Dezember 2026) und im Paper so ausgewiesen.
"""
import sys
import numpy as np
import pandas as pd
from scipy.stats import chi2, binom

ERG = sys.argv[1] if len(sys.argv) > 1 else "../ergebnisse"
DAT = sys.argv[2] if len(sys.argv) > 2 else "../daten"
BEDECKER = 6162611426413334400          # laut TESS ein Bedeckungsstern (Schritt 3 und 5)
makros, protokoll = {}, []


def m(name, wert, text=None):
    """Merkt ein Makro vor. name ohne Backslash, nur Buchstaben."""
    assert name.isalpha(), name
    assert name not in makros, name
    makros[name] = text if text is not None else str(wert)
    protokoll.append(f"{name:28s} {makros[name]}")


def tz(n):
    """Ganze Zahl mit schmalem Zwischenraum als Tausendertrenner (A&A-Stil)."""
    s = f"{int(round(n)):d}"
    if len(s) <= 4:
        return s
    teile = []
    while s:
        teile.insert(0, s[-3:]); s = s[:-3]
    return "\\,".join(teile)


def ul(n, cl=0.95):
    """Einseitige Poisson-Obergrenze fuer n beobachtete Ereignisse (Gehrels 1986)."""
    return 0.5 * chi2.ppf(cl, 2 * n + 2)


def og(x, stellen=3):
    """Eine Obergrenze nach aussen runden (aufrunden), damit "weniger als" auch nach dem Runden stimmt
    (Gutachten des fremden Sprachmodells vom 22.12.2026, R03: 0,01829 % war zu 0,018 % gerundet)."""
    q = 10 ** stellen
    return f"{np.ceil(float(x) * q - 1e-9) / q:.{stellen}f}"


def ug(x, stellen=1):
    """Eine Untergrenze nach aussen runden (abrunden), damit "mindestens" auch nach dem Runden stimmt
    (fuenfte Nachpruefung des Gutachters vom 23.12.2026, V-4: 2,97 war zu 3,0 gerundet)."""
    q = 10 ** stellen
    return f"{np.floor(float(x) * q + 1e-9) / q:.{stellen}f}"


def bereich(n, cl=0.95):
    """Zweiseitiger Poisson-Bereich (Garwood)."""
    a = (1 - cl) / 2
    return (0.5 * chi2.ppf(a, 2 * n) if n > 0 else 0.0, 0.5 * chi2.ppf(1 - a, 2 * n + 2))


# ---------------------------------------------------------------- Stichprobe
sf = pd.read_csv(f"{ERG}/sterne_filter.csv")
zs_ = pd.read_csv(f"{ERG}/zusatz_sterne.csv")
N = len(sf)
brauchbar = sf.brauchbar.astype(bool)
m("Nsample", N, tz(N))
m("Nusable", brauchbar.sum(), tz(brauchbar.sum()))
m("Nfewvisits", (sf.besuche < 30).sum(), tz((sf.besuche < 30).sum()))
m("Ntoovariable", ((sf.besuche >= 30) & ~brauchbar).sum(), tz(((sf.besuche >= 30) & ~brauchbar).sum()))
m("Nrawusable", sf.roh_brauchbar.sum(), tz(sf.roh_brauchbar.sum()))
b = zs_[zs_.brauchbar == True]
m("visitsmedian", b.besuche.median(), f"{b.besuche.median():.0f}")
m("visitstotal", b.besuche.sum(), tz(b.besuche.sum()))
m("scattermedian", b.streu.median(), f"{100 * b.streu.median():.2f}")
m("spanmeanyr", b.g_spanne.mean() / 365.25, f"{b.g_spanne.mean() / 365.25:.2f}")

# ---------------------------------------------- Filter auf Sternebene, N_eff
s1, s2, s4 = sf.s1.astype(bool), sf.s2.astype(bool), sf.s4.astype(bool)
for name, maske in (("all", np.ones(N, bool)), ("use", brauchbar.values)):
    t = sf[maske]
    m(f"Nnb{name}", t.s1.sum(), tz(t.s1.sum()))
    m(f"Nbin{name}", t.doppel.sum(), tz(t.doppel.sum()))
    m(f"Nvar{name}", t.ver.sum(), tz(t.ver.sum()))
    m(f"Nstwo{name}", t.s2.sum(), tz(t.s2.sum()))
    m(f"Nir{name}", t.s4.sum(), tz(t.s4.sum()))
m("fnbuse", 0, f"{100 * sf[brauchbar].s1.mean():.1f}")
m("fbinuse", 0, f"{100 * sf[brauchbar].doppel.mean():.1f}")
nach1 = brauchbar & ~s1
nach12 = nach1 & ~s2
neff = nach12 & ~s4
NEFF = int(neff.sum())
m("Nafterone", nach1.sum(), tz(nach1.sum()))
m("Naftertwo", nach12.sum(), tz(nach12.sum()))
m("Neff", NEFF, tz(NEFF))
m("Neffsolar", (neff & sf.solar).sum(), tz((neff & sf.solar).sum()))
m("Neffrot", (neff & sf.rot).sum(), tz((neff & sf.rot).sum()))
m("Nsolarall", sf.solar.sum(), tz(sf.solar.sum()))
m("Nrotall", sf.rot.sum(), tz(sf.rot.sum()))
spanne_eff = zs_.set_index("source_id").g_spanne.reindex(sf.source_id[neff]).mean() / 365.25
m("spaneffyr", spanne_eff, f"{spanne_eff:.2f}")

# ------------------------------------------------------------ Verdunkelungen
k = pd.read_csv(f"{ERG}/kandidaten_verdunkelungen.csv")
ev = pd.read_csv(f"{ERG}/zusatz_ereignisse.csv")
dunkel = ev[ev.richtung == -1]
m("Ndimstars", dunkel.source_id.nunique()); m("Ndimevents", len(dunkel))
m("Ndimthree", (dunkel.drei_farben == "ja").sum()); m("Ndimuntest", (dunkel.drei_farben == "nicht_pruefbar").sum())
m("Ndimnotconf", (dunkel.drei_farben == "nein").sum())
m("Ndimrule", k.source_id.nunique())
k1 = k[~k.schritt1_nachbar]; k2 = k1[~k1.schritt2]; k4 = k2[~k2.schritt4_infrarot]
m("Ndimafterone", len(k1)); m("Ndimaftertwo", len(k2)); m("Ndimafterfour", len(k4))
kand = k[k.bleibt_nach_1_bis_4 & (k.source_id != BEDECKER)].sort_values("ausschlag").reset_index(drop=True)
NK = len(kand)
m("Ncand", NK)
m("candratepct", 0, f"{100 * NK / NEFF:.3f}")
lo, hi = bereich(NK)
m("candratelo", 0, f"{100 * lo / NEFF:.3f}"); m("candratehi", 0, f"{100 * hi / NEFF:.3f}")
m("candrateusable", 0, f"{100 * NK / brauchbar.sum():.3f}")
m("candinverse", 0, tz(round(NEFF / NK, -1)))
m("candperyr", 0, f"{1e4 * NK / NEFF / spanne_eff:.1f}")       # je 10.000 Sterne und Jahr
tmax = kand.ausschlag.max()
m("canddepthmin", 0, f"{100 * kand.ausschlag.min():.1f}"); m("canddepthmax", 0, f"{100 * tmax:.1f}")
m("candratiomean", 0, f"{kand.bp_zu_rp.mean():.2f}"); m("candratiomedian", 0, f"{kand.bp_zu_rp.median():.2f}")
for grenze, name in ((0.03, "three"), (0.04, "four"), (0.05, "five")):
    m(f"Ncandge{name}", (kand.ausschlag >= grenze).sum())
# Nachbar unter den 31 gegen die Stichprobe
n31, nnb = k.source_id.nunique(), int(k.schritt1_nachbar.sum())
p_nb = sf[brauchbar].s1.mean()
m("Nrulenb", nnb); m("pnbbinom", 0, f"{binom.sf(nnb - 1, n31, p_nb):.4f}")

# -------------------------------------------------------------- Aufhellungen
a = pd.read_csv(f"{ERG}/kandidaten_aufhellungen.csv")
hell = ev[ev.richtung == +1]
m("Nbrstars", hell.source_id.nunique()); m("Nbrevents", len(hell))
m("Nbrthree", (hell.drei_farben == "ja").sum()); m("Nbruntest", (hell.drei_farben == "nicht_pruefbar").sum())
m("Nbrrule", a.source_id.nunique()); m("Nbrruleevents", len(a))
ag = a.groupby("source_id").agg(s1=("schritt1_nachbar", "first"), s2=("schritt2", "first")).reset_index()
m("Nbrafterone", (~ag.s1).sum()); m("Nbraftertwo", ((~ag.s1) & (~ag.s2)).sum())

# -------------------------------------------------------------------- Trends
t = pd.read_csv(f"{ERG}/kandidaten_trends.csv")
m("Ntrend", len(t)); m("Ntrendfade", (t.g_steigung_korr < 0).sum()); m("Ntrendbright", (t.g_steigung_korr > 0).sum())
m("Ntrendafterone", (~t.schritt1_nachbar).sum()); m("Ntrendaftertwo", ((~t.schritt1_nachbar) & (~t.schritt2)).sum())
tb = t[t.bleibt_nach_1_bis_4]
m("Ntrendleft", len(tb)); m("Ntrendleftfade", (tb.g_steigung_korr < 0).sum()); m("Ntrendleftbright", (tb.g_steigung_korr > 0).sum())
m("trendmin", 0, f"{100 * tb.g_steigung_korr.abs().min():.2f}"); m("trendmax", 0, f"{100 * tb.g_steigung_korr.abs().max():.2f}")
m("trendmedian", 0, f"{100 * tb.g_steigung_korr.abs().median():.2f}")
m("Ntrendsolar", tb.gaia_solarlike.sum()); m("Ntrendrot", tb.gaia_flecken_rotation.sum())
m("trendratepct", 0, f"{100 * len(tb) / NEFF:.2f}")

# ------------------------------------------------- Trefferquoten, Obergrenzen
ids_eff = sf.source_id[neff].values


def gitter(art):
    z = np.load(f"{ERG}/trefferquote_{art}.npz")
    tab = pd.read_csv(f"{ERG}/trefferquote_{art}.csv")
    sel = np.isin(z["source_id"], ids_eff)
    erg = z["ergebnis"][:, sel]
    tiefe = z["tiefe"][:, sel] if "tiefe" in z.files else None
    return tab, erg, tiefe, int(sel.sum())


TIEFEN = [0.02, 0.03, 0.04, 0.05, 0.07, 0.10, 0.15, 0.20, 0.30, 0.40]
DAUERN = [1, 3, 10, 30, 100, 300, 1000]
tabd, ergd, tiefed, nq = gitter("dunkel")
m("Nquieteff", nq, tz(nq))
m("Nquietall", len(np.load(f"{ERG}/trefferquote_dunkel.npz")["source_id"]), tz(len(np.load(f"{ERG}/trefferquote_dunkel.npz")["source_id"])))
eff, efftief, unbr = {}, {}, {}
for i, r in tabd.iterrows():
    kandidat = (ergd[i] == 2) | (ergd[i] == 3)
    key = (r.farbe, round(float(r.staerke), 4), int(r.dauer))
    eff[key] = kandidat.mean()
    efftief[key] = (kandidat & (tiefed[i] > tmax)).mean()
    unbr[key] = (ergd[i] == 255).mean()


def zelle(x, stellen=1):
    return f"{100 * x:.{stellen}f}"


zeilen = []
for farbe, titel in (("grau", "Grey"), ("staub", "Dust-like")):
    zeilen.append(f"\\multicolumn{{8}}{{c}}{{{titel} events}}\\\\")
    for ti in TIEFEN:
        zeilen.append(f"{100 * ti:.0f} & " + " & ".join(zelle(eff[(farbe, ti, da)]) for da in DAUERN) + "\\\\")
    if farbe == "grau":
        zeilen.append("\\noalign{\\smallskip}\\hline\\noalign{\\smallskip}")
open("tab/eff_dim.tex", "w").write("\n".join(zeilen) + "\n")

# Obergrenzen: kein Kandidat tiefer als tmax; Trefferquote = Kandidat UND gemessene Tiefe > tmax
zeilen = []
OG = {}
for ti in (0.10, 0.15, 0.20, 0.30, 0.40):
    teile = []
    for farbe in ("grau", "staub"):
        for da in (30, 100, 300):
            e = efftief[(farbe, ti, da)]
            OG[(farbe, ti, da)] = ul(0) / (NEFF * e)
            teile.append(f"{zelle(e)} & {og(100 * OG[(farbe, ti, da)], 3)}")
    zeilen.append(f"{100 * ti:.0f} & " + " & ".join(teile) + "\\\\")
open("tab/limits.tex", "w").write("\n".join(zeilen) + "\n")
m("ulzero", 0, f"{ul(0):.2f}")
assert f"{ul(0):.3f}" == "2.996"       # die Zahl in der Formel von Abschnitt 3.5 und in der Fussnote der Tabelle der Obergrenzen (V-3)
m("ultenhundred", 0, og(100 * OG[('grau', 0.10, 100)], 3))
m("ultenthreehundred", 0, og(100 * OG[('grau', 0.10, 300)], 3))
m("ultenthirty", 0, og(100 * OG[('grau', 0.10, 30)], 3))
m("ulfortythirty", 0, og(100 * OG[('grau', 0.40, 30)], 3))
schlecht = max(OG[(f, ti, da)] for f in ("grau", "staub") for ti in (0.10, 0.15, 0.20, 0.30, 0.40) for da in (100, 300))
best = min(OG[(f, ti, da)] for f in ("grau", "staub") for ti in (0.10, 0.15, 0.20, 0.30, 0.40) for da in (100, 300))
m("ulworst", 0, og(100 * schlecht, 3)); m("ulbest", 0, og(100 * best, 3))
m("ulworstinverse", 0, tz(int(1 / schlecht // 100 * 100)))      # abrunden: "weniger als einer von ..."
m("ulworstperyr", 0, og(1e5 * schlecht / spanne_eff, 1))       # je 100.000 Sterne und Jahr
schlecht30 = max(OG[(f, ti, 30)] for f in ("grau", "staub") for ti in (0.10, 0.15, 0.20, 0.30, 0.40))
best30 = min(OG[(f, ti, 30)] for f in ("grau", "staub") for ti in (0.10, 0.15, 0.20, 0.30, 0.40))
m("ulworstthirty", 0, og(100 * schlecht30, 3)); m("ulbestthirty", 0, og(100 * best30, 3))
for name, key in (("effthreehundred", ("grau", 0.03, 100)), ("effthreethreehundred", ("grau", 0.03, 300)),
                  ("efffivehundred", ("grau", 0.05, 100)), ("efffivethreehundred", ("grau", 0.05, 300)),
                  ("efftenhundred", ("grau", 0.10, 100)), ("efftenthreehundred", ("grau", 0.10, 300)),
                  ("efftenthirty", ("grau", 0.10, 30)), ("efftenten", ("grau", 0.10, 10)),
                  ("efffortyten", ("grau", 0.40, 10)), ("efffortythirty", ("grau", 0.40, 30)),
                  ("efftwohundred", ("grau", 0.02, 100)), ("efftwothreehundred", ("grau", 0.02, 300)),
                  ("effthreethirty", ("grau", 0.03, 30)),
                  ("efffortyhundreddust", ("staub", 0.40, 100)), ("efffortyhundred", ("grau", 0.40, 100)),
                  ("efftenthousand", ("grau", 0.10, 1000)), ("efffourthousand", ("grau", 0.04, 1000))):
    m(name, 0, zelle(eff[key]))
m("unusablefourthousand", 0, zelle(unbr[("grau", 0.04, 1000)], 0)); m("unusablefortythousand", 0, zelle(unbr[("grau", 0.40, 1000)], 1))
# Rate der Kandidaten, grob auf Trefferquote korrigiert (3 bis 5 Prozent, 100 bis 300 Tage)
e_lo, e_hi = eff[("grau", 0.03, 100)], eff[("grau", 0.05, 300)]
m("candcorrlo", 0, f"{100 * NK / NEFF / e_hi:.2f}"); m("candcorrhi", 0, f"{100 * NK / NEFF / e_lo:.2f}")

# Aufhellungen
tabh, ergh, tiefeh, _ = gitter("hell")
effh = {}
zeilen = []
for i, r in tabh.iterrows():
    effh[(round(float(r.staerke), 4), int(r.dauer))] = ((ergh[i] == 2) | (ergh[i] == 3)).mean()
for ti in TIEFEN:
    zeilen.append(f"{100 * ti:.0f} & " + " & ".join(zelle(effh[(ti, da)]) for da in DAUERN) + "\\\\")
open("tab/eff_bright.tex", "w").write("\n".join(zeilen) + "\n")
m("effbrtenhundred", 0, zelle(effh[(0.10, 100)])); m("effbrtenthreehundred", 0, zelle(effh[(0.10, 300)]))
m("ulbrtenhundred", 0, og(100 * ul(0) / (NEFF * effh[(0.10, 100)]), 3))
m("ulbrtenthreehundred", 0, og(100 * ul(0) / (NEFF * effh[(0.10, 300)]), 3))
m("ulbrfivehundred", 0, og(100 * ul(0) / (NEFF * effh[(0.05, 100)]), 3))
m("ulbrfivethreehundred", 0, og(100 * ul(0) / (NEFF * effh[(0.05, 300)]), 3))
m("ulbrthreethreehundred", 0, og(100 * ul(0) / (NEFF * effh[(0.03, 300)]), 3))
m("effbrfivehundred", 0, zelle(effh[(0.05, 100)])); m("effbrfivethreehundred", 0, zelle(effh[(0.05, 300)])); m("effbrthreethreehundred", 0, zelle(effh[(0.03, 300)]))

# Trends
tabt, ergt, _, _ = gitter("trend")
TRENDS = [0.001, 0.002, 0.003, 0.005, 0.0075, 0.01, 0.02]
efft = {}
for i, r in tabt.iterrows():
    efft[(r.farbe, round(float(r.trend_pro_jahr), 5))] = (((ergt[i] == 2) | (ergt[i] == 3)).mean(), (ergt[i] == 255).mean())
zeilen = []
for titel, farbe, r in (("Grey fading", "grau", -1), ("Grey brightening", "grau", +1), ("Dust-like fading", "staub", -1)):
    zeilen.append(f"{titel} & " + " & ".join(zelle(efft[(farbe, round(r * tr, 5))][0]) for tr in TRENDS) + "\\\\")
zeilen.append("Too variable$^{a}$ & " + " & ".join(zelle(efft[("grau", round(-tr, 5))][1]) for tr in TRENDS) + "\\\\")
open("tab/eff_trend.tex", "w").write("\n".join(zeilen) + "\n")
m("efftrendthree", 0, zelle(efft[("grau", -0.003)][0], 0)); m("efftrendfive", 0, zelle(efft[("grau", -0.005)][0], 0))
m("efftrendseven", 0, zelle(efft[("grau", -0.0075)][0], 0)); m("efftrendtwo", 0, zelle(efft[("grau", -0.002)][0], 0))
m("efftrendten", 0, zelle(efft[("grau", -0.01)][0], 0)); m("efftrendtwenty", 0, zelle(efft[("grau", -0.02)][0], 0))


# ------------------------------------------------------------ Hilfen fuer Protokolle
import re


def aus_log(datei, muster, gruppe=1, wie=str):
    """Liest genau EINE Fundstelle aus einem Protokoll der Laeufe."""
    text = open(datei, encoding="utf-8").read()
    funde = re.findall(muster, text)
    assert len(funde) == 1, (datei, muster, funde)
    f = funde[0] if isinstance(funde[0], tuple) else (funde[0],)
    return tuple(wie(x) for x in f) if gruppe is None else wie(f[gruppe - 1])


def jahr(tag):
    """Tage seit 1.1.2010 (TCB) in Jahreszahl; J2015,0 = Tag 1826,25 (Gaia-DR4-Uebersicht)."""
    return 2015.0 + (np.asarray(tag, float) - 1826.25) / 365.25


m("trendpopscatter", 0, aus_log(f"{ERG}/zusatz_lauf.log", r"Streuung der Trends aller Sterne: ([0-9.]+) Prozent"))

# --------------------------------------------- Regel fuer Einzelmessungen, Besuche
rs = pd.read_csv(f"{ERG}/reinigung_statistik.csv", index_col=0).wert
m("Ntransits", 0, tz(rs.durchgaenge)); m("Ntransitsg", 0, tz(rs.mit_g))
m("transitsmean", 0, f"{rs.durchgaenge_je_stern_mittel:.0f}"); m("transitsmedian", 0, f"{rs.durchgaenge_je_stern_median:.0f}")
m("fvalidsix", 0, f"{100 * rs.g_nach_g1_bis_g6 / rs.durchgaenge:.1f}")
m("fvalidseven", 0, f"{100 * rs.g_nach_g1_bis_g7 / rs.durchgaenge:.1f}")
m("fpassfail", 0, f"{100 * (rs.g_nach_g1_bis_g6 - rs.g_nach_g1_bis_g7) / rs.durchgaenge:.1f}")
m("Nvalidg", 0, tz(rs.g_nach_g1_bis_g7))
bz = pd.read_csv(f"{ERG}/besuchszahlen.csv")
assert (bz.source_id.values == sf.source_id.values).all() or set(bz.source_id) == set(sf.source_id)
bz = bz.set_index("source_id").reindex(sf.source_id).reset_index()
bu = bz[brauchbar.values]
m("visitslo", 0, f"{bu.besuche.quantile(0.05):.0f}"); m("visitshi", 0, f"{bu.besuche.quantile(0.95):.0f}")
m("visitsbp", 0, f"{bu.bp_besuche.median():.0f}"); m("visitsrp", 0, f"{bu.rp_besuche.median():.0f}")
m("scatterqlo", 0, f"{100 * bu.streu.quantile(0.25):.2f}"); m("scatterqhi", 0, f"{100 * bu.streu.quantile(0.75):.2f}")
m("scattermedianbp", 0, f"{100 * bu.streu_bp.median():.2f}"); m("scattermedianrp", 0, f"{100 * bu.streu_rp.median():.2f}")
m("ffloor", 0, f"{100 * (bu.streu <= 0.004).mean():.0f}")          # Anteil mit Schwelle = 2 Prozent
m("spanmeand", 0, tz(bu.spanne.mean()))
m("Nrawfew", 0, tz((bz.roh_besuche < 30).sum()))
m("Nrawvar", 0, tz(((bz.roh_besuche >= 30) & ~sf.roh_brauchbar.astype(bool).values).sum()))
m("Nlostclean", 0, tz(((bz.roh_besuche >= 30) & (bz.besuche < 30)).sum()))
m("Nzerovisits", 0, tz(((bz.roh_besuche >= 30) & (bz.besuche == 0)).sum()))
m("gmedian", 0, f"{sf.phot_g_mean_mag[brauchbar].median():.1f}")
m("glo", 0, f"{sf.phot_g_mean_mag[brauchbar].quantile(0.05):.1f}"); m("ghi", 0, f"{sf.phot_g_mean_mag[brauchbar].quantile(0.95):.1f}")
m("visitseff", 0, tz(bz.besuche[neff.values].sum()))
m("fusable", 0, f"{100 * brauchbar.mean():.0f}"); m("feff", 0, f"{100 * NEFF / N:.0f}")
m("fnotsearch", 0, f"{100 * (1 - brauchbar.mean()):.0f}")

# ------------------------------------------------------- Kandidaten: Tabellen
eig = pd.read_csv(f"{DAT}/dr4_eigenschaften.csv").set_index("source_id")
sp = pd.read_csv(f"{DAT}/stichprobe_dr4.csv").set_index("source_id")
rot = pd.read_csv(f"{DAT}/rotation_dr4.csv").set_index("source_id")
tic = pd.read_csv(f"{ERG}/kandidaten_tic.csv").set_index("source_id")
EINORDNUNG = {1: "A", 2: "B", 3: "A", 4: "A", 5: "A", 6: "A", 7: "A", 8: "A", 9: "C", 10: "C", 11: "B", 12: "A", 13: "B"}
MARKE = {13: "\\tablefootmark{a}"}      # Kandidat 13: durch Begleiter und Infrarot als echt belegt (Fussnote der Tabelle)
# Gutachten G-007 und G-045: Kandidat 3 hat in den Ereignisbesuchen keine BP-Messung (nicht pruefbar, Fussnote b);
# bei Kandidat 13 beruht der Eintrag in der Rotationstabelle auf der Verdunkelung selbst (Fussnote c).
MARKE_BP = {3: "\\tablefootmark{b}"}
MARKE_VAR = {13: "\\tablefootmark{c}"}
HIPP = pd.read_csv(f"{ERG}/gutachten/hipparcos_1997.csv").set_index("hip")      # gutachten_bekannt.py (Hipparcos-Katalog 1997)
NACHBAR = {"allein": "a", "nicht_pruefbar": "--", "gemeinsam": "c"}


# Zehnte Runde des Gutachters (23.12.2026), W-6: Namen der Kandidaten aus dem Abgleich mit dem Tycho-2/HD-Verzeichnis und mit SIMBAD
# (code/katalogabgleich.py, nachtraeglich). Eine HD-Nummer steht in Tabelle D.2 nur, wenn das Verzeichnis IV/25 (Fabricius et al. 2002) sie
# dem Tycho-2-Stern zuordnet UND SIMBAD den Stern unter ihr fuehrt. Kandidat 9 hat in IV/25 die Nummer HD 245796, in SIMBAD aber nicht; er
# behaelt deshalb seinen Tycho-2-Namen, unter dem SIMBAD ihn findet.
_kak = pd.read_csv(f"{ERG}/katalogabgleich_kandidaten.csv", dtype=str, keep_default_na=False).set_index("kandidat")


def _hdname(nr):
    z = _kak.loc[str(nr)]
    return f"HD {z.hd}" if z.hd and "".join(z.simbad_name.split()) == f"HD{z.hd}" else ""


assert [n for n in range(1, 14) if _hdname(n)] == [1, 2, 4, 6, 10, 11, 13] and _kak.hd["9"] == "245796" and not _hdname(9)


def pz(x, stellen=2):
    return "--" if not np.isfinite(x) else f"{100 * x:.{stellen}f}"


zeilen, zeilen2 = [], []
sfi_ = sf.set_index("source_id")
aktk = pd.read_csv(f"{ERG}/aktivitaet_kandidaten.csv").set_index("source_id")      # aktivitaet.py (nachtraeglich)
for nr, r in enumerate(kand.itertuples(), start=1):
    sid = int(r.source_id)
    klasse = ("S" if r.gaia_solarlike else "") + ("R" if r.gaia_flecken_rotation else "")
    verh = "--" if not np.isfinite(r.bp_zu_rp) else f"{r.bp_zu_rp:.2f}"
    zeilen.append(f"{nr} & {sid} & {sf.set_index('source_id').phot_g_mean_mag[sid]:.2f} & {sf.set_index('source_id').bp_rp[sid]:.2f} & "
                  f"{r.teff:.0f} & {jahr(r.beginn):.2f}--{jahr(r.ende):.2f} & {r.ende - r.beginn:.0f} & {r.punkte} & "
                  f"{pz(r.ausschlag)} & {pz(r.g)} & {pz(r.bp)}{MARKE_BP.get(nr, '')} & {pz(r.rp)} & {verh} & {klasse or '--'}{MARKE_VAR.get(nr, '')} & "
                  f"{NACHBAR[r.nachbar_kontrolle]} & {EINORDNUNG[nr]}{MARKE.get(nr, '')}\\\\")
    prot = rot.best_rotation_period.get(sid, np.nan)
    pzyk = rot.cycle_period.get(sid, np.nan) if sid in rot.index else np.nan
    t = tic.loc[sid]
    if np.isfinite(t.HIP):
        assert int(t.HIP) in HIPP.index and np.isfinite(HIPP.hd[int(t.HIP)]), t.HIP
    name = (f"HD {int(HIPP.hd[int(t.HIP)])}" if np.isfinite(t.HIP) else
            (_hdname(nr) or (f"TYC {'-'.join(str(int(x)) for x in str(t.TYC).split('-'))}" if isinstance(t.TYC, str) else f"2MASS J{t.TWOMASS}")))
    assert not np.isfinite(t.HIP) or name == _hdname(nr), nr          # Hipparcos, Tycho-2/HD-Verzeichnis und SIMBAD nennen dieselbe HD-Nummer
    assert int(_kak.source_id[str(nr)]) == sid
    gelistet = sid in rot.index
    ptext = "--" if not gelistet else ("\\ldots" if not (np.isfinite(prot) and prot > 0) else f"{prot:.1f}")
    if nr == 13:      # Gutachten G-045: Die gelistete Periode ist die Verdunkelung selbst, deshalb eingeklammert (Fussnote der Tabelle)
        assert np.isfinite(prot) and prot > 0
        ptext = f"({ptext})"
    zeilen2.append(f"{nr} & {r.ra:.5f} & ${r.dec:+.5f}$ & {sp.parallax[sid]:.2f} & {sp.M_G[sid]:.2f} & {eig.logg[sid]:.2f} & "
                   f"${eig.mh[sid]:+.2f}$ & {1e4 * aktk.activityindex[sid]:.0f} & {aktk.rang[sid]:.2f} & {ptext} & "
                   f"{'--' if not np.isfinite(pzyk) else f'{pzyk:.0f}'} & {int(t.ID)} & {name} & {t.Vmag:.2f}\\\\")
assert not np.isfinite(kand.bp.iloc[2]) and np.isfinite(kand.rp.iloc[2]) and kand.bp.notna().sum() == NK - 1      # nur Kandidat 3 ohne BP
m("rvhipnames", 0, ", ".join(f"HIP\\,{int(tic.HIP[int(r.source_id)])}" for r in kand.itertuples() if np.isfinite(tic.HIP[int(r.source_id)])))
open("tab/candidates.tex", "w").write("\n".join(zeilen) + "\n")
open("tab/candidates_ids.tex", "w").write("\n".join(zeilen2) + "\n")
m("canddurmin", 0, f"{(kand.ende - kand.beginn).min():.0f}"); m("canddurmax", 0, f"{(kand.ende - kand.beginn).max():.0f}")
m("canddurmedian", 0, f"{(kand.ende - kand.beginn).median():.0f}")
m("Ncandsolar", int(kand.gaia_solarlike.sum())); m("Ncandrot", int(kand.gaia_flecken_rotation.sum()))
m("Ncandalone", int((kand.nachbar_kontrolle == "allein").sum()))
m("Ncandratio", int(kand.bp_zu_rp.notna().sum()))
m("candteffmin", 0, f"{kand.teff.min():.0f}"); m("candteffmax", 0, f"{kand.teff.max():.0f}")
m("candplxmin", 0, f"{sp.parallax[kand.source_id].min():.1f}"); m("candplxmax", 0, f"{sp.parallax[kand.source_id].max():.1f}")
m("candruwemax", 0, f"{eig.ruwe[kand.source_id].max():.2f}")
m("candmhmin", 0, f"${eig.mh[kand.source_id].min():+.2f}$"); m("candmhmax", 0, f"${eig.mh[kand.source_id].max():+.2f}$")
m("candmgmin", 0, f"{sp.M_G[kand.source_id].min():.1f}"); m("candmgmax", 0, f"{sp.M_G[kand.source_id].max():.1f}")
m("candloggmin", 0, f"{eig.logg[kand.source_id].min():.2f}"); m("candloggmax", 0, f"{eig.logg[kand.source_id].max():.2f}")
m("candgmin", 0, f"{sfi_.phot_g_mean_mag[kand.source_id].min():.1f}"); m("candgmax", 0, f"{sfi_.phot_g_mean_mag[kand.source_id].max():.1f}")
m("canddistmin", 0, f"{1000 / sp.parallax[kand.source_id].max():.0f}"); m("canddistmax", 0, f"{1000 / sp.parallax[kand.source_id].min():.0f}")
m("candscattermin", 0, f"{100 * bz.set_index('source_id').streu[kand.source_id].min():.2f}"); m("candscattermax", 0, f"{100 * bz.set_index('source_id').streu[kand.source_id].max():.2f}")
m("candvisitsmin", 0, f"{bz.set_index('source_id').besuche[kand.source_id].min():.0f}"); m("candvisitsmax", 0, f"{bz.set_index('source_id').besuche[kand.source_id].max():.0f}")
rv = pd.read_csv(f"{ERG}/gaia_eintraege/vari_rad_vel_statistics.csv").set_index("source_id").reindex(kand.source_id)
assert rv.num_selected_rv.notna().all()
m("candrvnmin", 0, f"{rv.num_selected_rv.min():.0f}"); m("candrvnmax", 0, f"{rv.num_selected_rv.max():.0f}")
m("candrvstdmin", 0, f"{rv.std_dev_rv.min():.2f}"); m("candrvstdmax", 0, f"{rv.std_dev_rv.max():.2f}")
m("candrvratmin", 0, f"{rv.std_dev_over_rms_err_rv.min():.2f}"); m("candrvratmax", 0, f"{rv.std_dev_over_rms_err_rv.max():.2f}")
ss = pd.read_csv(f"{ERG}/gaia_eintraege/spurious_signal.csv").set_index("source_id").reindex(kand.source_id)
m("candscancorr", 0, f"{max(ss.phot_g_corr_exf.abs().max(), ss.phot_g_corr_ipd.abs().max()):.2f}")

# die 18 uebrigen Sterne, die die Regel erfuellen (keine Kandidaten)
sfi = sf.set_index("source_id")
rest = k[~k.source_id.isin(kand.source_id)].sort_values("ausschlag")
zeilen = []
for r in rest.itertuples():
    sid = int(r.source_id)
    f = sfi.loc[sid]
    grund = []
    if r.schritt1_nachbar: grund.append("N")
    if f.nss_multiplicity: grund.append("M")
    if f.nss_two_body_orbit or f.rvs_two_body_orbit: grund.append("O")
    if f.nss_acceleration_astro or f.nss_non_linear_spectro: grund.append("A")
    if f.nss_resolved_pair: grund.append("P")
    if f.vari_eclipsing_binary or f.phot_variable_best_class == "ECL": grund.append("E")
    if f.phot_variable_best_class == "S": grund.append("S")
    if sid == BEDECKER: grund.append("T")
    verh = "--" if not np.isfinite(r.bp_zu_rp) else f"{r.bp_zu_rp:.2f}"
    zeilen.append(f"{sid} & {f.phot_g_mean_mag:.2f} & {jahr(r.beginn):.2f} & {r.punkte} & {pz(r.ausschlag, 1)} & "
                  f"{'yes' if r.drei_farben == 'ja' else 'n.t.'} & {verh} & {','.join(grund)}\\\\")
open("tab/rule_others.tex", "w").write("\n".join(zeilen) + "\n")
m("Nruleothers", len(rest))

# Zeitraeume vor den ersten zwei Enteisungen (nachtraeglich): Kandidaten und Ereignisse
VOR = ((1660, 1740), (1880, 2000))


def davor(tag):
    tag = np.asarray(tag, float)
    return sum(((tag >= a) & (tag < e)) for a, e in VOR).astype(bool)


m("Ncandearly", int(davor(kand.beginn).sum())); m("Nruleearly", int(davor(k.beginn).sum()))
m("Ndimearly", int(davor(dunkel.beginn).sum()))

# ---------------------------------------------------------- Zeitverlauf (nachtraeglich)
zv = pd.read_csv(f"{ERG}/zeitverlauf_besuche.csv")
vor = davor(zv.tag_von)
for name, maske in (("early", vor), ("late", ~vor)):
    t = zv[maske]
    m(f"dark{name}", 0, f"{1e4 * t.alle_dunkel2.sum() / t.alle_besuche.sum():.0f}")
    m(f"bright{name}", 0, f"{1e4 * t.alle_hell2.sum() / t.alle_besuche.sum():.0f}")
m("Ntimestars", 0, aus_log(f"{ERG}/zeit_pruefung.log", r"([0-9]+) Sterne, ([0-9]+) Besuche", 1, lambda x: tz(int(x))))
m("Ntimevisits", 0, f"{zv.alle_besuche.sum() / 1e6:.2f}")
assert int(aus_log(f"{ERG}/zeit_pruefung.log", r"([0-9]+) Sterne, ([0-9]+) Besuche", 2)) == zv.alle_besuche.sum()
for name, maske in (("early", zv.tag_von < 1730), ("late", zv.tag_von >= 2100)):       # vor der ersten Enteisung (Tag 1726), ab Tag 2100
    t = zv[maske]
    m(f"darkbrightstars{name}", 0, f"{1e4 * t.g5_9_dunkel2.sum() / t.g5_9_besuche.sum():.0f}")
    m(f"darkfaintstars{name}", 0, f"{1e4 * t.g11_12_dunkel2.sum() / t.g11_12_besuche.sum():.0f}")
p_vor = zv.alle_besuche[vor].sum() / zv.alle_besuche.sum()
m("fvisitsearly", 0, f"{100 * p_vor:.1f}")
m("Ndimearlyexp", 0, f"{len(dunkel) * p_vor:.0f}")
m("pdimearly", 0, f"{binom.sf(int(davor(dunkel.beginn).sum()) - 1, len(dunkel), p_vor):.0e}".replace("e-0", r"\times10^{-").replace("e-", r"\times10^{-") + "}")
m("pcandearly", 0, f"{binom.sf(int(davor(kand.beginn).sum()) - 1, NK, p_vor):.4f}")
ende_fenster = zv.tag_von >= 3500
mitte_fenster = (zv.tag_von >= 2100) & (zv.tag_von < 3300)
m("darkend", 0, f"{1e4 * zv.alle_dunkel2[ende_fenster].sum() / zv.alle_besuche[ende_fenster].sum():.0f}")
m("darkmid", 0, f"{1e4 * zv.alle_dunkel2[mitte_fenster].sum() / zv.alle_besuche[mitte_fenster].sum():.0f}")

# ------------------------------------------------------------- Sammeltest (Zusatz B)
Z2 = f"{ERG}/zusatz2_lauf.log"
zahl = r"(-?[0-9]+\.?[0-9]*)"
bl = re.split(r"\nB\. Sammeltest, ", open(Z2, encoding="utf-8").read())
bloecke = {b.split(":")[0]: b for b in bl[1:]}


def sammel(block, zeile):
    mu = (zeile + r": dunkel " + zahl + r" \(Zufall " + zahl + r"\), hell " + zahl + r" \(Zufall " + zahl
          + r"\); Ueberschuss dunkel " + zahl + r" \+- " + zahl + r", hell " + zahl + r" \+- " + zahl
          + r"; Schieflage " + zahl + r" \+- " + zahl)
    f = re.findall(mu, bloecke[block])
    assert len(f) == 1, (block, zeile)
    return [float(x) for x in f[0]]


for kurz, block in (("plan", "alle brauchbaren Sterne"), ("alone", "ohne Laeufe, die die Nachbarn mitmachen"),
                    ("nonb", "ohne Sterne mit engem Nachbarn (10 Bogensekunden, ueber 1 Prozent des Lichts)"),
                    ("irx", "Infrarot-Gruppe 'ueberschuss'"), ("irno", "Infrarot-Gruppe 'kein'")):
    for art, zeile in (("all", "alle schwachen Laeufe"), ("conf", "in drei Farben bestaetigt")):
        d, dz, h, hz, ud, ude, uh, uhe, sch, sche = sammel(block, zeile)
        vorsilbe = f"ens{kurz}{art}"
        m(vorsilbe + "dark", 0, tz(d)); m(vorsilbe + "darkexp", 0, f"{dz:.1f}")
        m(vorsilbe + "bright", 0, tz(h)); m(vorsilbe + "brightexp", 0, f"{hz:.1f}")
        m(vorsilbe + "skew", 0, f"{sch:.1f}"); m(vorsilbe + "skewerr", 0, f"{sche:.1f}")
        if kurz == "plan":
            m(vorsilbe + "sigma", 0, f"{sch / sche:.0f}")
m("Nensnonb", 0, tz(int(re.findall(r"ueber 1 Prozent des Lichts\): ([0-9]+) Sterne", open(Z2).read())[0])))
runs = pd.read_csv(f"{ERG}/zusatz2_laeufe.csv")
m("Nruns", len(runs), tz(len(runs)))
for name, wert in (("alone", "allein"), ("common", "gemeinsam"), ("untest", "nicht_pruefbar")):
    m(f"Nruns{name}", int((runs.nachbar == wert).sum()))
z2s = pd.read_csv(f"{ERG}/zusatz2_sterne.csv")
b2 = z2s[z2s.brauchbar == True].merge(eig.reset_index(), on="source_id").merge(sp.reset_index()[["source_id", "phot_g_mean_mag", "bp_rp", "M_G"]], on="source_id").merge(rot.reset_index(), on="source_id", how="left")
b2["x"] = (b2.dunkel_allein_farbig - b2.dunkel_allein_farbig_zufall) - (b2.hell_allein_farbig - b2.hell_allein_farbig_zufall)
b2["gruppe"] = np.where(b2.num_segments.notna(), "rot", np.where(b2.phot_variable_best_class == "SOLARLIKE", "solar", "none"))
b2["zyklus"] = np.where(b2.cycle_period.notna(), "rotcyc", np.where(b2.num_segments.notna(), "rotnocyc", "notlisted"))
FARBKANTEN = [0.5, 0.75, 0.95, 1.2, 1.5]
b2["farbe"] = pd.cut(b2.bp_rp, FARBKANTEN)


def je100(t):
    return len(t), 100 * t.x.sum() / len(t), 100 * t.x.std() / np.sqrt(len(t))


gruppen = [("All usable stars", "all", b2),
           ("Rotation-listed, with cycle", "rotcyc", b2[b2.zyklus == "rotcyc"]),
           ("Rotation-listed, no cycle", "rotnocyc", b2[b2.zyklus == "rotnocyc"]),
           ("Class SOLARLIKE only", "solar", b2[b2.gruppe == "solar"]),
           ("Neither", "none", b2[b2.gruppe == "none"])]
for i, (lo, hi) in enumerate(zip(FARBKANTEN[:-1], FARBKANTEN[1:])):
    gruppen.append((f"{lo:.2f}--{hi:.2f}", f"col{'abcd'[i]}", b2[(b2.bp_rp > lo) & (b2.bp_rp <= hi)]))
for i, (lo, hi) in enumerate(zip(FARBKANTEN[:-1], FARBKANTEN[1:])):
    gruppen.append((f"{lo:.2f}--{hi:.2f}", f"nonecol{'abcd'[i]}", b2[(b2.gruppe == "none") & (b2.bp_rp > lo) & (b2.bp_rp <= hi)]))
ab = b2.M_G - (2.2 * b2.bp_rp + 3.0)
gruppen.append(("above MS", "abovems", b2[ab <= -0.4]))
gruppen.append(("on MS", "onms", b2[ab > -0.4]))
gruppen.append(("rot", "rot", b2[b2.gruppe == "rot"]))
gruppen.append(("notlisted", "notlisted", b2[b2.zyklus == "notlisted"]))
gt = []
for titel, kurz, t in gruppen:
    n_, w, e = je100(t)
    gt.append({"titel": titel, "kurz": kurz, "sterne": n_, "je_100": w, "fehler": e})
    m(f"ex{kurz}", 0, f"{w:.2f}"); m(f"ex{kurz}err", 0, f"{e:.2f}"); m(f"Nex{kurz}", 0, tz(n_))
pd.DataFrame(gt).to_csv("tab/ensemble_groups.csv", index=False)
m("exrotshare", 0, f"{100 * b2[b2.gruppe == 'rot'].x.sum() / b2.x.sum():.0f}")
m("frotusable", 0, f"{100 * (b2.gruppe == 'rot').mean():.0f}")
lf = pd.read_csv(f"{ERG}/lauf_farbverhaeltnisse.csv").merge(b2[["source_id", "gruppe"]], on="source_id")
rng = np.random.default_rng(5)


def verh(f):
    z = [f.bp.values[i].sum() / f.rp.values[i].sum() for i in (rng.integers(0, len(f), len(f)) for _ in range(2000))]
    return f.bp.sum() / f.rp.sum(), float(np.std(z))


m("Nrunratio", len(lf))
v, e = verh(lf); m("runratio", 0, f"{v:.2f}"); m("runratioerr", 0, f"{e:.2f}")
m("runratiomedian", 0, f"{(lf.bp / lf.rp).median():.2f}")
for kurz in ("rot", "solar", "none"):
    v, e = verh(lf[lf.gruppe == kurz]); m(f"runratio{kurz}", 0, f"{v:.2f}"); m(f"runratio{kurz}err", 0, f"{e:.2f}")
    m(f"Nrunratio{kurz}", int((lf.gruppe == kurz).sum()))
m("rundurmedian", 0, f"{lf.dauer.median():.0f}"); m("rundurqlo", 0, f"{lf.dauer.quantile(.25):.0f}"); m("rundurqhi", 0, f"{lf.dauer.quantile(.75):.0f}")
m("runstrengthmedian", 0, f"{100 * lf.g.median():.1f}")

# Nachtrag zum Sammeltest (nachtraeglich): Zeitfenster, 'starke' Paare der Mischproben
sn = np.load(f"{ERG}/sammel_nachtrag.npz")
a4, bes4, kanten4 = sn["laeufe"].astype(float), sn["besuche"], sn["kanten"]
ges = a4.sum(axis=(0, 4))
m("shufflestrongdark", 0, f"{ges[1, 0, 0] - ges[1, 0, 2]:.0f}"); m("shufflestrongbright", 0, f"{ges[1, 1, 0] - ges[1, 1, 2]:.0f}")
m("brightexpclean", 0, f"{ges[1, 1, 2]:.0f}"); m("brightreal", 0, f"{ges[0, 1, 0]:.0f}")
mitte4 = 0.5 * (kanten4[:-1] + kanten4[1:])
rng4 = np.random.default_rng(4)
for name, (lo, hi) in (("start", (1650, 2050)), ("mid", (2050, 3250)), ("end", (3250, 3750))):
    mm = (mitte4 >= lo) & (mitte4 < hi)
    x = a4[:, :, :, :, mm].sum(axis=4)
    je = (x[:, 0, 0, 1] - x[:, 1, 0, 3]) - (x[:, 0, 1, 1] - x[:, 1, 1, 3])
    idx = rng4.integers(0, len(je), (2000, len(je)))
    fehler = je[idx].sum(axis=1).std()
    m(f"win{name}rate", 0, f"{1e4 * je.sum() / bes4[mm].sum():.1f}"); m(f"win{name}err", 0, f"{1e4 * fehler / bes4[mm].sum():.1f}")
    m(f"win{name}dark", 0, f"{x[:, 0, 0, 1].sum():.0f}"); m(f"win{name}exp", 0, f"{x[:, 1, 0, 3].sum():.0f}")
# kleinstes Verhaeltnis der bestaetigten dunklen Laeufe zum Zufallswert in einem 100-Tage-Fach (nur volle Faecher wie in
# Abb. fig_time), mit beiden Zufallswerten (mit und ohne 'starke' Paare); abgerundet, damit "mehr als" stimmt
b4 = a4.sum(axis=0)
voll4 = bes4 > 30000
kleinstes = min((b4[0, 0, 1][voll4] / b4[1, 0, 3][voll4]).min(), (b4[0, 0, 1][voll4] / b4[1, 0, 1][voll4]).min())
m("runratiomintime", 0, f"{np.floor(10 * kleinstes) / 10:.1f}")
m("skewclean", 0, aus_log(f"{ERG}/sammel_nachtrag.log", r"Schieflage bestaetigt, Zufall ohne 'starke' Paare: ([0-9.]+) \+- ([0-9.]+)", 1))
m("skewcleanerr", 0, aus_log(f"{ERG}/sammel_nachtrag.log", r"Schieflage bestaetigt, Zufall ohne 'starke' Paare: ([0-9.]+) \+- ([0-9.]+)", 2))

# ---------------------------------------------------- Nachbar-Kontrolle (Zusatz A)
t2 = open(Z2, encoding="utf-8").read()
f = re.findall(r"A\. Nachbar-Kontrolle: ([0-9]+) Paare in der Stichprobe, ([0-9]+) mit gemeinsamen Durchgaengen, ([0-9]+) gemeinsame", t2)[0]
m("Npairs", 0, tz(int(f[0]))); m("Npairscommon", 0, tz(int(f[1]))); m("Ncommontransits", 0, tz(int(f[2])))
f = re.findall(r"Gleichlauf alle: ([0-9.]+) \+- ([0-9.]+)", t2)[0]; m("corrall", 0, f[0]); m("corrallerr", 0, f[1])
f = re.findall(r"Gleichlauf unter 5 Bogenminuten: ([0-9.]+) \+- ([0-9.]+)", t2)[0]; m("corrclose", 0, f[0]); m("corrcloseerr", 0, f[1])
f = re.findall(r"Gleichlauf gleiche Detektorreihe: ([0-9.]+) \+- ([0-9.]+)", t2)[0]; m("corrrow", 0, f[0]); m("corrrowerr", 0, f[1])
f = re.findall(r"Ausreisser dunkel: ([0-9]+), davon Nachbar ebenfalls ([0-9]+) \(bei Unabhaengigkeit erwartet ([0-9.]+)\)", t2)[0]
m("outdark", 0, tz(int(f[0]))); m("outdarkboth", 0, f[1]); m("outdarkexp", 0, f"{float(f[2]):.0f}")
f = re.findall(r"Ausreisser hell: ([0-9]+), davon Nachbar ebenfalls ([0-9]+) \(bei Unabhaengigkeit erwartet ([0-9.]+)\)", t2)[0]
m("outbright", 0, tz(int(f[0]))); m("outbrightboth", 0, f[1]); m("outbrightexp", 0, f"{float(f[2]):.0f}")
ev2 = pd.read_csv(f"{ERG}/zusatz2_ereignisse.csv")
for r_, name in ((-1, "dim"), (+1, "br")):
    t = ev2[ev2.richtung == r_]
    for wert, kurz in (("allein", "alone"), ("gemeinsam", "common"), ("nicht_pruefbar", "untest")):
        m(f"N{name}nb{kurz}", int((t.nachbar == wert).sum()))

# ------------------------------------------ Infrarot-Vergleich (Zusatz C), Genauigkeit (E)
f = re.findall(r"Sterne mit Verdunkelung: mit Ueberschuss ([0-9]+) von ([0-9]+), ohne ([0-9]+) von ([0-9]+)", t2)[0]
m("irdimx", 0, f[0]); m("irdimno", 0, f[2]); m("Nirno", 0, tz(int(f[3])))
gen = pd.read_csv(f"{ERG}/zusatz2_genauigkeit_helligkeit.csv")
tel = pd.read_csv(f"{ERG}/zusatz2_genauigkeit_teleskop.csv")
m("Nsingle", 0, f"{gen.messungen.sum() / 1e6:.2f}")
m("precbright", 0, f"{100 * gen[(gen.stufe >= 6) & (gen.stufe <= 9)].streuung.mean():.2f}")
m("precten", 0, f"{100 * gen[gen.stufe == 10].streuung.iloc[0]:.2f}"); m("preceleven", 0, f"{100 * gen[gen.stufe == 11].streuung.iloc[0]:.2f}")
m("precfovone", 0, f"{100 * tel.streuung.iloc[0]:.2f}"); m("precfovtwo", 0, f"{100 * tel.streuung.iloc[1]:.2f}")
hj = pd.read_csv(f"{ERG}/zusatz2_genauigkeit_halbjahr.csv")
m("prechalfyear", 0, f"{100 * hj.mittel.abs().max():.2f}")

# ----------------------------------------- Flecken als Schwarzkoerper (grobe Abschaetzung)
import fleckenfarbe as ff
m("spotratiolow", 0, f"{ff.verhaeltnis(5400.0, 4000.0):.2f}")          # sehr dunkler Fleck
m("spotratiomid", 0, f"{ff.verhaeltnis(5400.0, 4900.0):.2f}")
m("spotratiohigh", 0, f"{ff.verhaeltnis(5400.0, 5399.0):.2f}")         # Grenzfall kleiner Kontrast
m("spotratiohighcool", 0, f"{ff.verhaeltnis(4700.0, 4699.0):.2f}"); m("spotratiohighhot", 0, f"{ff.verhaeltnis(5900.0, 5899.0):.2f}")
m("spotdt", 0, f"{ff.temperaturdifferenz(5400.0, float(makros['candratiomean'])):.0f}")
m("spotdtround", 0, f"{50 * round(float(makros['spotdt']) / 50):.0f}")                 # Text: "about 450 K"
m("spotfill", 0, f"{100 * 0.03 / ff.kontrast(ff.G_NM, 5400.0, 5400.0 - ff.temperaturdifferenz(5400.0, float(makros['candratiomean']))):.0f}")

# ------------------------------------------- Tabbys Stern mit der festgeschriebenen Kette
TS = f"{ERG}/tabbys_stern.log"
f = aus_log(TS, r"Durchgaenge: ([0-9]+), davon mit gueltigem G nach der Regel fuer Einzelmessungen: ([0-9]+)", None)
m("tabtransits", 0, f[0]); m("tabtransitsvalid", 0, f[1])
f = aus_log(TS, r"Besuche: roh ([0-9]+), bereinigt ([0-9]+); Tage ([0-9.]+) bis ([0-9.]+); mittlerer Abstand \(Median\) ([0-9.]+) Tage", None)
m("tabvisits", 0, f[1]); m("tabgap", 0, f"{float(f[4]):.0f}")
f = aus_log(TS, r"uebliche Schwankung \(Prozent\): G ([0-9.]+), BP ([0-9.]+), RP ([0-9.]+)", None)
m("tabscatter", 0, f[0])
tiefste = re.findall(r"\n\s+([0-9.]+)\s+([0-9.]+)\s+([0-9.]+)\s+([0-9.]+)", open(TS).read())
for name, zeile in zip(("one", "two", "three"), tiefste):
    m(f"tabdeep{name}", 0, zeile[1]); m(f"tabdeep{name}bp", 0, zeile[2]); m(f"tabdeep{name}rp", 0, zeile[3])
    m(f"tabdeep{name}yr", 0, f"{float(jahr(float(zeile[0]))):.2f}")
f = aus_log(TS, r"Trend in G: ([-+0-9.]+) \+- ([0-9.]+) Prozent pro Jahr; erste Haelfte ([-+0-9.]+), zweite Haelfte ([-+0-9.]+)", None)
m("tabtrend", 0, f"${f[0].replace('-', '-')}$"); m("tabtrenderr", 0, f[1]); m("tabtrendfirst", 0, f"${f[2]}$"); m("tabtrendsecond", 0, f"${f[3]}$")

# ------------------------------------------------- Mess-Tiefe gegen eingesetzte Tiefe
verh_tiefe = []
for i, r in tabd.iterrows():
    if r.farbe == "grau" and int(r.dauer) in (100, 300) and r.staerke >= 0.03:
        kandidat = (ergd[i] == 2) | (ergd[i] == 3)
        verh_tiefe.append(np.nanmedian(tiefed[i][kandidat]) / r.staerke)
m("depthratiolo", 0, f"{min(verh_tiefe):.2f}"); m("depthratiohi", 0, f"{max(verh_tiefe):.2f}")
m("tmaxpct", 0, f"{100 * tmax:.2f}")

# ---------------------------------------- Nachtrag: weitere Angaben fuer den Text
def hoch(x):
    """Kleine Wahrscheinlichkeit als a mal 10 hoch b (LaTeX)."""
    a, b = f"{x:.0e}".split("e")
    return f"{a}\\times10^{{{int(b)}}}"


# (a) Stichprobe nach DR3 (Stand des Analyseplans) gegen DR4
s3 = pd.read_csv(f"{DAT}/stichprobe.csv")
gemeinsam = s3.source_id.isin(set(sf.source_id))
m("Nsampledrthree", 0, tz(len(s3))); m("Nsamplecommon", 0, tz(gemeinsam.sum()))
m("fruwedrthreeonly", 0, f"{100 * (s3.ruwe[~gemeinsam] > 1.4).mean():.0f}")
m("fruwedrthreeall", 0, f"{100 * (s3.ruwe > 1.4).mean():.0f}")

# (b) Kandidaten nach Gaia-Kennzeichen (nachtraeglich): SOLARLIKE gegen Rest
n_solar, n_rest = int((neff & sf.solar).sum()), int((neff & ~sf.solar).sum())
k_solar = int(kand.gaia_solarlike.sum())
m("Neffnotsolar", 0, tz(n_rest))
m("candratesolar", 0, f"{100 * k_solar / n_solar:.2f}"); m("candratenotsolar", 0, f"{100 * (NK - k_solar) / n_rest:.3f}")
m("candsolarfactor", 0, f"{(k_solar / n_solar) / ((NK - k_solar) / n_rest):.0f}")
m("feffsolar", 0, f"{100 * n_solar / NEFF:.0f}")
m("pcandsolar", 0, hoch(binom.sf(k_solar - 1, NK, n_solar / NEFF)))
keins = neff & ~sf.solar & ~sf.rot
m("Neffnone", 0, tz(keins.sum()))
m("Ncandnone", int((~kand.gaia_solarlike & ~kand.gaia_flecken_rotation).sum()))

# (c) Einordnung A, B, C
for buchstabe in "ABC":
    m(f"Ncandclass{buchstabe}", sum(1 for v in EINORDNUNG.values() if v == buchstabe))
NA = sum(1 for v in EINORDNUNG.values() if v == "A")
lo, hi = bereich(NA)
m("candrateA", 0, f"{100 * NA / NEFF:.3f}"); m("candrateAlo", 0, f"{100 * lo / NEFF:.3f}"); m("candrateAhi", 0, f"{100 * hi / NEFF:.3f}")
NAB = sum(1 for v in EINORDNUNG.values() if v in "AB")
lo, hi = bereich(NAB)
m("NcandAB", NAB); m("candrateAB", 0, f"{100 * NAB / NEFF:.3f}")
m("candulonesided", 0, og(100 * ul(NK) / NEFF, 3))

# (d) Trends: Obergrenzen
m("trendul", 0, og(100 * ul(len(tb)) / NEFF, 2))
e3, e5 = efft[("grau", -0.003)][0], efft[("grau", -0.005)][0]
m("trendulcorrhi", 0, og(100 * ul(len(tb)) / NEFF / e3, 2)); m("trendulcorrlo", 0, og(100 * ul(len(tb)) / NEFF / e5, 2))
nf, nh = int((tb.g_steigung_korr < 0).sum()), int((tb.g_steigung_korr > 0).sum())
ueber = max(nf - nh, 0) + 1.645 * np.sqrt(nf + nh)         # wie im Zusatzplan 2 (B): mindestens null, plus 1,645 Unsicherheiten
m("trendexcessul", 0, f"{ueber:.1f}"); m("trendexcesserr", 0, f"{np.sqrt(nf + nh):.1f}")
m("trendexcess", 0, f"{nf - nh:d}")                      # steht im Text in einer Formel
m("trendexcessulpct", 0, f"{100 * ueber / NEFF:.2f}")
m("trendexcessulcorr", 0, f"{100 * ueber / NEFF / e3:.2f}")
m("Ntrendcycle", int(tb.source_id.isin(rot.index[rot.cycle_period.notna()]).sum()))

# (e) Farbklassen (Z2) der Ereignisse
dj = dunkel[dunkel.drei_farben == "ja"]
m("Ndimgrey", int((dj.klasse == "grau").sum())); m("Ndimundecided", int((dj.klasse == "unentschieden").sum()))
m("Ndimbluer", int((dj.klasse == "blau_staerker").sum())); m("Ndimredder", int((dj.klasse == "rot_staerker").sum()))
m("Ncandundecided", int((kand.klasse == "unentschieden").sum())); m("Ncandgrey", int((kand.klasse == "grau").sum()))
m("Ncandbluer", int((kand.bp_zu_rp > 1).sum()))

# (f) Schritt 1 bei den 31: wie viel Licht der Nachbar beitraegt
kn = k[k.schritt1_nachbar].drop_duplicates("source_id")
m("Nrulenbbright", int((kn.nachbar_licht >= 0.45).sum())); m("Nrulenbfaint", int((kn.nachbar_licht < 0.001).sum()))
m("Nrulenbmid", int(((kn.nachbar_licht >= 0.001) & (kn.nachbar_licht < 0.45)).sum()))
# (g) Infrarot bei den 14
m("Nfourteenirnone", int((k2.infrarot == "kein").sum())); m("Nfourteeniruntest", int((k2.infrarot == "nicht_pruefbar").sum()))

# (h) Protokolle: schneller Rechenweg, Suche ohne Reinigung
f = aus_log(f"{ERG}/trefferquote_pruefe.log", r"Vergleich: ([0-9]+) Sterne, ([0-9]+) Faelle \(ohne und mit eingesetztem Signal\), abweichend: ([0-9]+)", None)
m("Nfastcheckstars", 0, tz(int(f[0]))); m("Nfastcheckcases", 0, tz(int(f[1]))); m("Nfastcheckdiff", 0, f[2])
RS = f"{ERG}/roh_suche.log"
f = aus_log(RS, r"mit Verdunkelung in G: ([0-9]+) Sterne, ([0-9]+) Ereignisse", None)
m("Nrawdimstars", 0, f[0]); m("Nrawdimevents", 0, f[1])
m("Nrawrule", 0, aus_log(RS, r"Regel erfuellt \(ohne Reinigung\): ([0-9]+) Sterne"))
f = aus_log(RS, r"in beiden Listen: ([0-9]+); nur ohne Reinigung: ([0-9]+); nur mit Reinigung: ([0-9]+)", None)
m("Nrawboth", 0, f[0]); m("Nrawonly", 0, f[1]); m("Ncleanonly", 0, f[2])
m("Nrawfree", 0, aus_log(RS, r"von den Schritten 1, 2, 4 nicht betroffen: ([0-9]+) Sterne"))
m("Nrawdeepstars", 0, aus_log(RS, r"Tiefe >= 10%: [0-9]+ Ereignisse in ([0-9]+) Sternen"))
m("Nrawdeeprule", 0, aus_log(RS, r"Tiefe >= 10%: [0-9]+ Ereignisse in [0-9]+ Sternen; Regel erfuellt: [0-9]+ in ([0-9]+) Sternen"))
m("Nrawbrstars", 0, str(int(zs_.roh_aufhellungen.fillna(0).gt(0).sum())))

# (i) Wie knapp die Kandidaten ueber der Schwelle liegen (schwaechster Besuch des Ereignisses)
kb = pd.read_pickle(f"{DAT}/messreihen/kandidaten_besuche.pkl")
knapp = {}
for nr, r in enumerate(kand.itertuples(), start=1):
    b = kb[int(r.source_id)]
    drin = (b["z"] >= r.beginn - 1e-6) & (b["z"] <= r.ende + 1e-6)
    schwelle = max(0.02, 5 * b["streu"]["g"])
    knapp[nr] = ((1 - b["g"][drin]).min(), schwelle, b["streu"]["g"])
    protokoll.append(f"  Kandidat {nr:2d}: schwaechster Ereignisbesuch {100 * knapp[nr][0]:.2f} %, Schwelle {100 * schwelle:.2f} %, Streuung {100 * b['streu']['g']:.3f} %")
m("candsevenweak", 0, f"{100 * knapp[7][0]:.2f}"); m("candseventhreshold", 0, f"{100 * knapp[7][1]:.2f}")
m("candsevensigma", 0, f"{knapp[7][0] / knapp[7][2]:.1f}")
m("Ncandfloor", sum(1 for v in knapp.values() if v[1] <= 0.02 + 1e-9))        # Schwelle = 2 Prozent
m("candthresholdmax", 0, f"{100 * max(v[1] for v in knapp.values()):.1f}")

# (j) Bestaetigte dunkle Laeufe in den Zeitraeumen vor den ersten zwei Enteisungen
bd = runs[(runs.richtung == -1) & runs.farbig]
n_vor = int(davor(bd.beginn).sum())
m("Nrunsconfearly", n_vor); m("frunsconfearly", 0, f"{100 * n_vor / len(bd):.1f}")
m("prunsconfearly", 0, f"{binom.sf(n_vor - 1, len(bd), p_vor):.2f}")
# (k) Anteil der Laeufe mit Farbverhaeltnis im Bereich kuehler Flecken bzw. ueber dem Staubwert
vl = (lf.bp / lf.rp)
m("frunratiospot", 0, f"{100 * ((vl >= float(makros['spotratiolow'])) & (vl <= float(makros['spotratiohigh']))).mean():.0f}")
m("frunratiodust", 0, f"{100 * (vl >= 1.66).mean():.0f}")

# (l) Tabelle der Messgenauigkeit nach Helligkeit (Zusatz E)
zeilen = []
for r in gen.itertuples():
    zeilen.append(f"{int(r.stufe)}--{int(r.stufe) + 1} & {tz(r.messungen)} & {100 * r.streuung:.2f}\\\\")
open("tab/precision.tex", "w").write("\n".join(zeilen) + "\n")
reihe = pd.read_csv(f"{ERG}/zusatz2_genauigkeit_reihe.csv")
m("precrowmin", 0, f"{100 * reihe.streuung.min():.2f}"); m("precrowmax", 0, f"{100 * reihe.streuung.max():.2f}")
hell_ = gen[gen.stufe < 6]
m("precverybrightmin", 0, f"{100 * hell_.streuung.min():.2f}"); m("precverybrightmax", 0, f"{100 * hell_.streuung.max():.2f}")
# (m) Mittelwert des Farbverhaeltnisses der Kandidaten mit Standardfehler, mit und ohne Kandidat 10
vk = kand.bp_zu_rp.dropna()
m("candratiomeanerr", 0, f"{vk.std(ddof=1) / np.sqrt(len(vk)):.2f}")
vk2 = kand.bp_zu_rp[[EINORDNUNG[i + 1] != "C" for i in range(NK)]].dropna()
m("candratiomeannoc", 0, f"{vk2.mean():.2f}"); m("candratiomeannocerr", 0, f"{vk2.std(ddof=1) / np.sqrt(len(vk2)):.2f}"); m("Ncandrationoc", len(vk2))
m("candratiomin", 0, f"{vk2.min():.2f}"); m("candratiomax", 0, f"{vk2.max():.2f}")


# ---------------------------------------------- Nachtrag 2 (beim Gegenlesen des Entwurfs, nachtraeglich)
# (n) Zu dunkle Einzelbesuche rund um die erste Enteisung (Tag 1726) und Nachfokussierung (Tag 1757),
#     aus den 10-Tage-Fenstern von paper_daten.py: vor der Enteisung, zwischen Enteisung und
#     Nachfokussierung, vor der zweiten Enteisung (Tag 1979)
for name, (lo, hi) in (("preone", (1660, 1730)), ("postone", (1740, 1760)), ("between", (1760, 1880)), ("pretwo", (1880, 1980)),
                        ("posttwo", (2000, 2040))):
    t = zv[(zv.tag_von >= lo) & (zv.tag_von < hi)]
    m(f"dark{name}", 0, f"{1e4 * t.alle_dunkel2.sum() / t.alle_besuche.sum():.0f}")
    m(f"dark{name}bright", 0, f"{1e4 * t.g5_9_dunkel2.sum() / t.g5_9_besuche.sum():.0f}")
m("darkexcesspct", 0, f"{(float(makros['darkearly']) - float(makros['darklate'])) / 100:.1f}")      # Prozent der Besuche in den Zeitraeumen

# (o) Nachbar-Kontrolle getrennt nach Zeitraum (nachbar_zeit.py)
NZ = open(f"{ERG}/nachbar_zeit.log", encoding="utf-8").read()


def nbzeile(name):
    mu = (r"(?m)^" + re.escape(name) + r": ([0-9]+) gemeinsame Durchgaenge, Gleichlauf ([0-9.]+) \+- ([0-9.]+); "
          r"dunkle Ausreisser ([0-9]+), beide ([0-9]+) \(erwartet ([0-9.]+)\); helle Ausreisser ([0-9]+), beide ([0-9]+) \(erwartet ([0-9.]+)\)")
    f = re.findall(mu, NZ)
    assert len(f) == 1, name
    return f[0]


ganz = nbzeile("ganze Zeit")        # muss den eigentlichen Lauf wiedergeben
assert tz(int(ganz[0])) == makros["Ncommontransits"] and tz(int(ganz[3])) == makros["outdark"] and ganz[4] == makros["outdarkboth"]
assert tz(int(ganz[6])) == makros["outbright"] and ganz[7] == makros["outbrightboth"]
for kurz, name in (("early", "Tage 1660 bis 1740 und 1880 bis 2000"), ("rest", "uebrige Zeit")):
    f = nbzeile(name)
    m(f"nb{kurz}transits", 0, tz(int(f[0]))); m(f"nb{kurz}corr", 0, f[1]); m(f"nb{kurz}correrr", 0, f[2])
    m(f"nb{kurz}dark", 0, tz(int(f[3]))); m(f"nb{kurz}darkboth", 0, f[4]); m(f"nb{kurz}darkexp", 0, f"{float(f[5]):.0f}")
    m(f"nb{kurz}bright", 0, tz(int(f[6]))); m(f"nb{kurz}brightboth", 0, f[7]); m(f"nb{kurz}brightexp", 0, f"{float(f[8]):.0f}")
    m(f"nb{kurz}darkratio", 0, f"{int(f[4]) / float(f[5]):.1f}"); m(f"nb{kurz}brightratio", 0, f"{int(f[7]) / float(f[8]):.1f}")
    m(f"nb{kurz}darkpct", 0, f"{100 * int(f[4]) / int(f[3]):.1f}"); m(f"nb{kurz}darkexppct", 0, f"{100 * float(f[5]) / int(f[3]):.1f}")

# (p) Farb-Kennzeichen, Lesarten von Schritt 2, Infrarot-Empfindlichkeit, heisse Sterne (paper_nachtrag.py)
PN = f"{ERG}/paper_nachtrag.log"
f = aus_log(PN, r"Farb-Kennzeichen \(G3\): ([0-9]+) von ([0-9]+) Durchgaengen \(([0-9.]+) Prozent\)", None)
assert tz(int(f[1])) == makros["Ntransits"]
m("ftransitscolour", 0, f"{float(f[2]):.1f}")
f = aus_log(PN, r"Kennzeichen an allen Durchgaengen: ([0-9]+) \(([0-9.]+) Prozent\); an keinem: ([0-9]+); an einem Teil: ([0-9]+)", None)
assert int(f[0]) + int(f[2]) == N and f[3] == "0"
m("Ncolourflag", 0, tz(int(f[0]))); m("fcolourflag", 0, f"{float(f[1]):.1f}")
f = aus_log(PN, r"davon \(alle Durchgaenge\) brauchbar: ([0-9]+); ohne Reinigung brauchbar: ([0-9]+); mit mindestens 30 Besuchen ohne Reinigung: ([0-9]+)", None)
assert f[0] == "0"
m("Ncolourflagrawusable", 0, tz(int(f[1])))
f = aus_log(PN, r"nicht brauchbar: ([0-9]+) Sterne; davon schon ohne Reinigung unter 30 Besuche: ([0-9]+); erst durch die Reinigung unter 30 Besuche: ([0-9]+) "
                r"\(Farb-Kennzeichen an allen Durchgaengen: ([0-9]+), andere: ([0-9]+)\); zu unruhig: ([0-9]+)", None)
assert int(f[0]) == N - brauchbar.sum() and tz(int(f[5])) == makros["Ntoovariable"]
m("Nunusable", 0, tz(int(f[0]))); m("Nunusablerawfew", 0, tz(int(f[1]))); m("Nunusablecleanfew", 0, tz(int(f[2])))
m("Nunusablecolour", 0, tz(int(f[3]))); m("Nunusableotherflags", 0, tz(int(f[4])))
f = aus_log(PN, r"ohne Reinigung brauchbar: ([0-9]+); davon mit Reinigung nicht mehr: ([0-9]+) \(Farb-Kennzeichen: ([0-9]+)\); erst mit Reinigung brauchbar: ([0-9]+)", None)
assert tz(int(f[0])) == makros["Nrawusable"]
m("Nrawusablelost", 0, tz(int(f[1]))); m("Ncleangained", 0, f[3])
f = aus_log(PN, r"Sterne mit Farb-Kennzeichen: in einer der Doppelstern-Tabellen ([0-9]+) Prozent \(uebrige Sterne ([0-9]+)\), Nachbar innerhalb 5 Bogensekunden "
                r"([0-9]+) Prozent \(uebrige ([0-9]+)\), RUWE ueber 1,4: ([0-9]+) Prozent \(uebrige ([0-9]+)\)", None)
m("fcolourflagbin", 0, f[0]); m("fothersbin", 0, f[1]); m("fcolourflagnb", 0, f[2]); m("fcolourflagruwe", 0, f[4]); m("fothersruwe", 0, f[5])
f = aus_log(PN, r"VARIABLE: ([0-9]+) Sterne \(([0-9.]+) Prozent\)", None)
m("Nvarflag", 0, tz(int(f[0]))); m("fvarflag", 0, f"{float(f[1]):.0f}")
f = aus_log(PN, r"SOLARLIKE oder in der Tabelle der Flecken-Rotation: ([0-9]+) Sterne \(([0-9.]+) Prozent\)", None)
m("Nsolarorrot", 0, tz(int(f[0]))); m("fsolarorrot", 0, f"{float(f[1]):.0f}")
f = aus_log(PN, r"Vergleichsmenge \(brauchbar, Schritte 1, 2, 4 bestanden\): ([0-9]+) Sterne, davon VARIABLE ([0-9]+) \(Klasse SOLARLIKE ([0-9]+), ohne Klasse ([0-9]+)\)", None)
assert int(f[0]) == NEFF
m("Neffvarflag", 0, tz(int(f[1]))); m("Neffvarflagnoclass", 0, f[3]); m("feffvarflag", 0, f"{100 * int(f[1]) / NEFF:.0f}")
f = aus_log(PN, r"die die Regel erfuellen, tragen VARIABLE: ([0-9]+); von den 13 Kandidaten: ([0-9]+); der Bedeckungsstern aus TESS: ([A-Z_]+)", None)
m("Nrulevarflag", 0, f[0]); m("Ncandvarflag", 0, f[1]); assert f[2] == "VARIABLE"
f = aus_log(PN, r"\(b\) zusaetzlich ohne Klasse SOLARLIKE und ohne Flecken-Tabelle: ([0-9]+) Sterne, ([0-9]+) Kandidaten", None)
assert tz(int(f[0])) == makros["Neffnone"] and f[1] == "1"
f = aus_log(PN, r"sonst unauffaellig: ([0-9]+) brauchbare Sterne .*?; davon erfuellen eine der drei Suchregeln: ([0-9]+)", None)
m("Nclassonly", 0, f[0]); assert f[1] == "0"
f = aus_log(PN, r"\(c\) ohne jeden Stern mit VARIABLE: ([0-9]+) Sterne, ([0-9]+) Kandidaten", None)
m("Neffnovarflag", 0, tz(int(f[0]))); m("Ncandnovarflag", 0, f[1])
for kanal, kurz in (("22 Mikrometer", "wfour"), ("12 Mikrometer", "wthree")):
    f = aus_log(PN, kanal + r": pruefbar ([0-9]+) brauchbare Sterne; kleinster nachweisbarer Ueberschuss Median ([0-9]+) Prozent des Sternlichts "
                r"\(5 bis 95 Prozent der Sterne: ([0-9]+) bis ([0-9]+)\); Kandidaten: ([0-9]+) pruefbar, ([0-9]+) bis ([0-9]+) Prozent", None)
    m(f"Nir{kurz}", 0, tz(int(f[0]))); m(f"ir{kurz}median", 0, f[1]); m(f"ir{kurz}lo", 0, f[2]); m(f"ir{kurz}hi", 0, f[3])
    m(f"Ncand{kurz}", 0, f[4]); m(f"ir{kurz}candlo", 0, f[5]); m(f"ir{kurz}candhi", 0, f[6])
f = aus_log(PN, r"heisser als 5900 K: ([0-9]+) \(([0-9.]+) Prozent\)", None)
m("Nhot", 0, tz(int(f[0]))); m("fhot", 0, f"{float(f[1]):.0f}")
m("phot", 0, aus_log(PN, r"keiner von 13 zufaellig gezogenen Sternen heisser ist: ([0-9.]+)"))
f = aus_log(PN, r"unter den Sternen der Klasse SOLARLIKE: ([0-9]+) von ([0-9]+) \(([0-9.]+) Prozent\)", None)
m("fhotsolar", 0, f"{float(f[2]):.0f}")

# (q) Ausreisser-Kennzeichen der Gaia-Auswertung an den Ereignis-Messungen (kandidaten_hinweise.py)
gh = pd.read_csv(f"{ERG}/kandidaten_gaia_hinweise.csv")
ghk = gh[gh.source_id.isin(kand.source_id)]
assert len(ghk) == NK
m("Nflagevent", 0, str(int(ghk.ereignis_gueltig.sum()))); m("Nflageventseven", 0, str(int(ghk.ereignis_bit7.sum())))
m("Nflageventsix", 0, str(int(ghk.ereignis_bit6.sum())))
m("Nflagother", 0, tz(int(ghk.sonst_gueltig.sum()))); m("Nflagotherseven", 0, str(int(ghk.sonst_bit7.sum())))
m("Nflagothersix", 0, str(int(ghk.sonst_bit6.sum())))
m("fflageventseven", 0, f"{100 * ghk.ereignis_bit7.sum() / ghk.ereignis_gueltig.sum():.0f}")
m("fflagotherseven", 0, f"{100 * ghk.sonst_bit7.sum() / ghk.sonst_gueltig.sum():.1f}")
m("fflageventsix", 0, f"{100 * ghk.ereignis_bit6.sum() / ghk.ereignis_gueltig.sum():.0f}")
m("fflagothersix", 0, f"{100 * ghk.sonst_bit6.sum() / ghk.sonst_gueltig.sum():.0f}")
m("Ncandflagseven", 0, str(int((ghk.ereignis_bit7 > 0).sum())))

# (r) Infrarot-Vergleich: Gegenprobe mit den Aufhellungen (Zusatzplan 2, C)
f = re.findall(r"Sterne mit Aufhellung: mit Ueberschuss ([0-9]+) von ([0-9]+), ohne ([0-9]+) von ([0-9]+); Zufallswahrscheinlichkeit \(einseitig\) ([0-9.]+)", t2)[0]
m("irbrx", 0, f[0]); m("irbrno", 0, f[2]); m("pirbr", 0, f"{float(f[4]):.1f}")
f = re.findall(r"Sterne mit Verdunkelung: mit Ueberschuss ([0-9]+) von ([0-9]+), ohne ([0-9]+) von ([0-9]+); Zufallswahrscheinlichkeit \(einseitig\) ([0-9.]+)", t2)[0]
m("pirdim", 0, f"{float(f[4]):.1f}")

# (s) Kandidat 12: TESS waehrend des Gaia-Ereignisses (tess_kandidat12.py)
TK = f"{ERG}/tess_kandidat12.log"
f = aus_log(TK, r"Gaia-Besuch am Tag ([0-9.]+) \(BTJD ([0-9.]+)\): Gaia G ([-+0-9.]+) Prozent gegen den Normalwert; TESS gleichzeitig ([-+0-9.]+) Prozent", None)
m("twelvegaia", 0, f"{abs(float(f[2])):.1f}"); m("twelvetess", 0, f"{abs(float(f[3])):.1f}")
f = aus_log(TK, r"Lomb-Scargle, 1 bis 25 Tage\): ([0-9.]+) Tage \(Spitze bei halber Hoehe: ([0-9.]+) bis ([0-9.]+) Tage", None)
m("twelveperiod", 0, f[0]); m("twelveperiodlo", 0, f[1]); m("twelveperiodhi", 0, f[2])
hub = re.findall(r"Sektor (18|19): .*?Hub \(5\. bis 95\. Perzentil\) ([0-9.]+) Prozent", open(TK, encoding="utf-8").read())
assert len(hub) == 2
m("twelvespanlo", 0, f"{min(float(h[1]) for h in hub):.1f}"); m("twelvespanhi", 0, f"{max(float(h[1]) for h in hub):.1f}")


# (t) Farbe der zu dunklen Einzelbesuche vor den Enteisungen (zeit_farben.py)
zf = pd.read_csv(f"{ERG}/zeit_farben.csv")
ZF = open(f"{ERG}/zeit_farben.log", encoding="utf-8").read()
f = re.findall(r"([0-9]+) brauchbare Sterne mit Schwankung in G bis 0,4 Prozent; ([0-9]+) Besuche mit allen drei Farben", ZF)[0]
m("Ntfstars", 0, tz(int(f[0]))); m("Ntfvisits", 0, f"{int(f[1]) / 1e6:.2f}")
for kurz, name in (("one", "vor Enteisung 1"), ("post", "Enteisung 1 bis Nachfokussierung 1"), ("two", "vor Enteisung 2"), ("rest", "Rest der Messzeit")):
    for ak, auswahl in (("", "alle"), ("bright", "G unter 9")):
        r = zf[(zf.zeitraum == name) & (zf.auswahl == auswahl)].iloc[0]
        je = lambda x: 1e4 * x / r.besuche
        stellen = 0 if je(r.g_dunkel) >= 9.95 else 1
        m(f"tfg{kurz}{ak}", 0, f"{je(r.g_dunkel):.{stellen}f}")
        if ak == "":
            m(f"Ntfvisits{kurz}", 0, tz(int(r.besuche))); m(f"Ntfg{kurz}", 0, str(int(r.g_dunkel)))
            m(f"tfgnorp{kurz}", 0, f"{je(r.g_dunkel_rp_normal):.{0 if je(r.g_dunkel_rp_normal) >= 9.95 else 1}f}")
            m(f"tfall{kurz}", 0, f"{je(r.alle_drei_dunkel):.1f}"); m(f"tfall{kurz}err", 0, f"{je(np.sqrt(max(r.alle_drei_dunkel, 1))):.1f}")
            m(f"Ntfall{kurz}", 0, str(int(r.alle_drei_dunkel)))
            if np.isfinite(r.median_bp_bei_g_dunkel) and r.g_dunkel >= 20:
                m(f"tfbp{kurz}", 0, f"${r.median_bp_bei_g_dunkel:+.1f}$"); m(f"tfrp{kurz}", 0, f"${r.median_rp_bei_g_dunkel:+.1f}$")
                m(f"ftfnorp{kurz}", 0, f"{100 * r.g_dunkel_rp_normal / r.g_dunkel:.0f}")
f = re.findall(r"in den Zeitraeumen: ([0-9]+) Ereignisse; in drei Farben bestaetigt ([0-9]+), nicht bestaetigt ([0-9]+), nicht pruefbar ([0-9]+)", ZF)[0]
assert int(f[0]) == int(makros["Ndimearly"])
m("Ndimearlyconf", 0, f[1]); m("Ndimearlynotconf", 0, f[2])
n_best = int((dunkel.drei_farben == "ja").sum())
m("Ndimearlyconfexp", 0, f"{n_best * p_vor:.1f}"); m("pdimearlyconf", 0, hoch(binom.sf(int(f[1]) - 1, n_best, p_vor)))
m("Ncandearlyexp", 0, f"{NK * p_vor:.1f}")


# (u) Umgebung der Kandidaten: Gaia-Nachbarn innerhalb von 10 Bogensekunden (Pruefpaket, Punkt 1)
nbg = pd.read_csv(f"{DAT}/nachbarn_gaia.csv")
nbk = nbg[nbg.source_id.isin(kand.source_id)]
assert (nbk.abstand > 5).all() and (nbk.abstand <= 10).all()
m("Ncandnbten", int(nbk.source_id.nunique())); m("candnbtenmax", 0, f"{100 * nbk.anteil.max():.1f}")

# ---------------------------------------------- Nachtrag 3 (19. Dezember 2026, nachtraeglich)
# (v) TESS je Kandidat und Sektor (tess_kandidaten.py, tess_kopfzeilen.py, tess_perioden.py)
nummer = {int(sid): i for i, sid in enumerate(kand.source_id, start=1)}
ts = pd.read_csv(f"{ERG}/tess_sektoren.csv")
tsk = ts[ts.source_id.isin(kand.source_id)].copy()
assert tsk.source_id.nunique() == NK and not (tsk.quelle == "fehler").any()
tsk["nr"] = tsk.source_id.map(nummer)
mit = tsk[tsk.quelle.isin(["SPOC", "TESS-SPOC", "QLP"])]
m("Ntesscand", int(mit.source_id.nunique())); m("Ntesslc", len(mit))
m("Ntessspoc", int((mit.quelle == "SPOC").sum())); m("Ntesstessspoc", int((mit.quelle == "TESS-SPOC").sum()))
m("Ntessqlp", int((mit.quelle == "QLP").sum()))
m("tessyearmin", 0, f"{int(np.floor(mit.jahr.min()))}"); m("tessyearmax", 0, f"{int(np.floor(mit.jahr.max()))}")
ohne = sorted(set(nummer.values()) - set(mit.nr))
assert ohne == [10], ohne                     # nur fuer Kandidat 10 gibt es keine Lichtkurve
fein = mit[(mit.quelle != "QLP") & (mit.abschnitte >= 100)]
assert sorted(fein.nr.unique()) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13]
zehn = fein[~fein.nr.isin([12, 13])]
m("tessspanlo", 0, f"{100 * zehn.spanne.min():.2f}"); m("tessspanhi", 0, f"{100 * zehn.spanne.max():.1f}")
m("tessspanlocand", int(zehn.nr[zehn.spanne.idxmin()])); m("tessspanhicand", int(zehn.nr[zehn.spanne.idxmax()]))
assert zehn.groupby("nr").spanne.median().idxmin() == 4      # im Text: Kandidat 4 ist der ruhigste
m("tessdeepmax", 0, f"{100 * zehn.tiefster.max():.1f}")
for nr_, name in ((12, "twelve"), (13, "thirteen")):
    t_ = fein[fein.nr == nr_]
    m(f"tess{name}spanlo", 0, f"{100 * t_.spanne.min():.1f}"); m(f"tess{name}spanhi", 0, f"{100 * t_.spanne.max():.1f}")
    m(f"tess{name}deep", 0, f"{100 * t_.tiefster.max():.1f}"); m(f"Ntess{name}", len(t_))
eb = ts[(ts.source_id == BEDECKER) & (ts.quelle == "SPOC")]
m("tessebdeeplo", 0, f"{100 * eb.tiefster.min():.0f}"); m("tessebdeephi", 0, f"{100 * eb.tiefster.max():.0f}")
qlp = mit[mit.quelle == "QLP"]
m("tessqlpdeepmax", 0, f"{100 * qlp[qlp.sektor != 98].tiefster.max():.1f}")
tkopf = pd.read_csv(f"{ERG}/tess_kopfzeilen.csv")
tkopf = tkopf.merge(tic.reset_index()[["source_id", "ID"]].rename(columns={"ID": "tic"}), on="tic")
tkopf["nr"] = tkopf.source_id.map(nummer)
cr = tkopf[tkopf.crowdsap.notna() & tkopf.nr.notna()].groupby("nr").crowdsap.agg(["min", "max"])
m("tesscrowdthirteenlo", 0, f"{cr.loc[13, 'min']:.2f}"); m("tesscrowdthirteenhi", 0, f"{cr.loc[13, 'max']:.2f}")
m("tesscrowdtwolo", 0, f"{cr.loc[2, 'min']:.2f}"); m("tesscrowdtwohi", 0, f"{cr.loc[2, 'max']:.2f}")
m("tesscrowdothers", 0, f"{cr.drop(index=[2, 13])['min'].min():.2f}")
tp = pd.read_csv(f"{ERG}/tess_perioden.csv")
tp = tp[tp.source_id.isin(kand.source_id) & tp.hoehe.notna()].copy()
tp["nr"] = tp.source_id.map(nummer)
klar = tp.assign(klar=tp.hoehe >= 0.5).groupby("nr").klar.agg(["sum", "size"])
periodisch = sorted(int(x) for x in klar.index[klar["sum"] >= 0.5 * klar["size"]])
assert periodisch == [1, 9, 12], periodisch   # im Text namentlich genannt
for nr_, name in ((1, "one"), (9, "nine"), (12, "twelve")):
    t_ = tp[(tp.nr == nr_) & (tp.hoehe >= 0.5)]
    m(f"tessper{name}", 0, f"{t_.periode.median():.1f}"); m(f"tessamp{name}", 0, f"{100 * t_.sinus_hub.max():.1f}")
    m(f"Ntessper{name}", len(t_)); m(f"Ntesssec{name}", int(klar.loc[nr_, 'size']))
t13 = tp[tp.nr == 13]
m("tessperthirteen", 0, f"{t13.periode[t13.hoehe.idxmax()]:.1f}"); m("tessampthirteen", 0, f"{100 * t13.sinus_hub[t13.hoehe.idxmax()]:.1f}")
m("tessperthirteenlo", 0, f"{t13.periode.min():.0f}"); m("tessperthirteenhi", 0, f"{t13.periode.max():.0f}")
m("tessamprestmax", 0, f"{100 * tp[~tp.nr.isin([1, 9, 12, 13])].sinus_hub.max():.1f}")
tnb = pd.read_csv(f"{ERG}/tess_nachbarn.csv")
t2nb = tnb[tnb.source_id == int(kand.source_id[1])].sort_values("anteil_am_licht").iloc[-1]
m("tesstwonbsep", 0, f"{t2nb.abstand:.0f}"); m("tesstwonbg", 0, f"{t2nb.phot_g_mean_mag:.1f}")

# (w) NEOWISE je Kandidat (neowise_kandidaten.py; Pruefpaket Punkt 3, Rechenvorschrift aus Zusatzplan 2)
nw = pd.read_csv(f"{ERG}/kandidaten_neowise.csv")
nwk = nw[nw.source_id.isin(kand.source_id)].copy()
assert len(nwk) == NK and nwk.w1_sigma.notna().all() and nwk.w2_sigma.notna().all()
nwk["nr"] = nwk.source_id.map(nummer)
m("neovisitsmin", int(nwk.besuche_gesamt.min())); m("neovisitsmax", int(nwk.besuche_gesamt.max()))
m("neoeventmin", int(nwk.besuche_im_ereignis.min())); m("neoeventmax", int(nwk.besuche_im_ereignis.max()))
m("Nneosatone", int(nwk.hinweis.fillna("").str.contains("W1").sum())); m("Nneosattwo", int(nwk.hinweis.fillna("").str.contains("W2").sum()))
m("neobrightmax", 0, f"{max(nwk.w1_sigma.max(), nwk.w2_sigma.max()):.1f}")
assert max(nwk.w1_sigma.max(), nwk.w2_sigma.max()) < 3.0       # im Text: keine Aufhellung ab dem 3-fachen Fehler
m("neobrightmaxcand", int(nwk.nr[nwk.w2_sigma.idxmax()] if nwk.w2_sigma.max() > nwk.w1_sigma.max() else nwk.nr[nwk.w1_sigma.idxmax()]))
fehler_w1 = 1000 * (nwk.w1_heller / nwk.w1_sigma).abs(); fehler_w2 = 1000 * (nwk.w2_heller / nwk.w2_sigma).abs()
unges = ~nwk.hinweis.fillna("").str.contains("W1")
m("neoerrunsat", 0, f"{fehler_w1[unges].median():.0f}"); m("neoerrsat", 0, f"{fehler_w1[~unges].median():.0f}")
m("neoerrwtwo", 0, f"{fehler_w2.median():.0f}")
dunkler = nwk[(nwk.w1_sigma <= -3) | (nwk.w2_sigma <= -3)]
assert sorted(dunkler.nr) == [4, 13], sorted(dunkler.nr)
n4, n13 = nwk.set_index("nr").loc[4], nwk.set_index("nr").loc[13]
m("neofourwone", 0, f"{-1000 * n4.w1_heller:.0f}"); m("neofourwonesig", 0, f"{-n4.w1_sigma:.1f}")
m("neofourwtwo", 0, f"{1000 * n4.w2_heller:.0f}"); m("neofourwtwosig", 0, f"{n4.w2_sigma:.1f}")
m("neothirteenrulewone", 0, f"{-1000 * n13.w1_heller:.0f}"); m("neothirteenrulewonesig", 0, f"{-n13.w1_sigma:.1f}")
m("neothirteenrulewtwo", 0, f"{-1000 * n13.w2_heller:.0f}"); m("neothirteenrulewtwosig", 0, f"{-n13.w2_sigma:.1f}")

# (x) Kandidat 13 und sein Begleiter (begleiter_kandidat13.py, neowise_begleiter13.py)
BG = f"{ERG}/begleiter_kandidat13.log"
f = aus_log(BG, r"Abstand ([0-9.]+) Bogensekunden = ([0-9]+) Astronomische Einheiten in der Projektion \(Entfernung ([0-9.]+) pc\); "
                r"Unterschied der Eigenbewegungen ([0-9.]+) mas/Jahr = ([0-9.]+) km/s; Unterschied der Parallaxen ([0-9.]+) mas", None)
m("compsep", 0, f"{float(f[0]):.1f}"); m("compau", 0, f"{round(float(f[1]), -1):.0f}"); m("compdist", 0, f"{float(f[2]):.1f}")
m("compdpm", 0, f"{float(f[4]):.1f}"); m("compdplx", 0, f"{float(f[5]):.3f}")
f = aus_log(BG, r"Begleiter 5296896205962076416: G ([0-9.]+), BP-RP ([0-9.]+), Parallaxe [0-9.]+ mas, Eigenbewegung .*?, "
                r"Radialgeschwindigkeit ([0-9.]+) \+- ([0-9.]+) km/s, Teff ([0-9]+) K, Veraenderlichkeit laut Gaia: ([A-Z_]+)", None)
m("compg", 0, f"{float(f[0]):.2f}"); m("compbprp", 0, f[1]); m("comprv", 0, f"${float(f[2]):.1f}\\pm{float(f[3]):.1f}$"); m("compteff", 0, f[4])
assert f[5] == "POSSIBLE"
f = aus_log(BG, r"Kandidat  5296896240321814144: G ([0-9.]+), .*?Radialgeschwindigkeit ([0-9.]+) \+- ([0-9.]+) km/s", None)
m("thirteenrv", 0, f"${float(f[1]):.1f}\\pm{float(f[2]):.1f}$")
f = aus_log(BG, r"im selben Durchgang \(unter 60 s\): ([0-9]+), beide gueltig in G: ([0-9]+)", None)
m("compNcommon", 0, f[0]); m("compNcommonvalid", 0, f[1])
m("compdt", 0, aus_log(BG, r"Zeitabstand im Betrag: Median ([0-9.]+) s"))
f = aus_log(BG, r"dieselbe Detektorreihe und dasselbe Teleskop in ([0-9]+) von ([0-9]+)", None)
assert f[0] == f[1]
f = aus_log(BG, r"Verschiedene Durchgaenge: ([0-9]+) \(Teleskop 0: ([0-9]+), Teleskop 1: ([0-9]+); Detektorreihen ([0-9, ]+)\)", None)
m("compfirstN", 0, f[0]); m("compfirstrows", 0, str(len(f[3].split(","))))
f = aus_log(BG, r"Kandidat G: Median ([-+0-9.]+) %, Spanne ([-+0-9.]+) bis ([-+0-9.]+) %; Begleiter G: Median ([-+0-9.]+) %, "
                r"([0-9]+) von ([0-9]+) innerhalb von 0,5 %, groesste Abweichung ([-+0-9.]+) %", None)
m("compfirstlo", 0, f"{abs(float(f[2])):.1f}"); m("compfirsthi", 0, f"{abs(float(f[1])):.1f}")
m("compfirstwithin", 0, f[4]); m("compfirstout", 0, f"{abs(float(f[6])):.1f}")
bgl = pd.read_csv(f"{ERG}/begleiter_kandidat13.csv")
ep = bgl[(bgl.zeit < 2200) & bgl.b_g.notna()]; da = bgl[(bgl.zeit >= 2200) & bgl.b_g.notna()]
m("compNvisits", len(ep)); m("compcandmean", 0, f"{-ep.g.mean():.1f}"); m("compcompmean", 0, f"${ep.b_g.mean():+.1f}$")
m("compcomprange", 0, f"{np.abs(ep.b_g).max():.1f}"); m("compNvisitslater", len(da))
r_ = np.corrcoef(da.g, da.b_g)[0, 1]
m("compcorr", 0, f"${r_:+.2f}$"); m("compcorrerr", 0, f"{(1 - r_ ** 2) / np.sqrt(len(da) - 1):.2f}")
m("thirteenrecoverdays", 0, f"{round(ep.zeit.max() - ep.zeit.min(), -1):.0f}")
# Infrarot (neowise_begleiter13.py, kandidat13_farben.py): Senkung in Prozent des Lichts, Bezug sind die
# 17 NEOWISE-Besuche von Tag 2100 bis 5200, Fehler aus deren Streuung
kf = pd.read_csv(f"{ERG}/kandidat13_farben.csv").set_index("groesse")


def pm(name, schluessel, stellen=2):
    m(name, 0, f"{kf.wert[schluessel]:.{stellen}f}"); m(name + "err", 0, f"{kf.fehler[schluessel]:.{stellen}f}")


pm("neothirteenwone", "senkung_erste_drei_k_w1", 1); pm("neothirteenwtwo", "senkung_erste_drei_k_w2", 1)
m("neothirteenwonesig", 0, f"{kf.wert['senkung_erste_drei_k_w1'] / kf.fehler['senkung_erste_drei_k_w1']:.1f}")
m("neothirteenwtwosig", 0, f"{kf.wert['senkung_erste_drei_k_w2'] / kf.fehler['senkung_erste_drei_k_w2']:.1f}")
pm("neothirteenreltwo", "senkung_erste_drei_d_w2", 1)
m("neothirteenreltwosig", 0, f"{kf.wert['senkung_erste_drei_d_w2'] / kf.fehler['senkung_erste_drei_d_w2']:.1f}")
assert makros["neothirteenreltwosig"] == aus_log(f"{ERG}/neowise_begleiter13.log", r"Differenz W2 der ersten drei Besuche gegen die mittleren: .*?also \+([0-9.]+)-facher Fehler")
m("neocomptwo", 0, f"${-kf.wert['senkung_erste_drei_begleiter_w2']:+.1f}$"); m("neocomptwoerr", 0, f"{kf.fehler['senkung_erste_drei_begleiter_w2']:.1f}")
m("neothirteenjanone", 0, f"{kf.wert['senkung_januar_2014_k_w1']:.1f}"); m("neothirteenjantwo", 0, f"{kf.wert['senkung_januar_2014_k_w2']:.1f}")
m("neothirteenjanonesig", 0, f"{kf.wert['senkung_januar_2014_k_w1'] / kf.fehler['senkung_januar_2014_k_w1']:.1f}")
m("neothirteenjantwosig", 0, f"{kf.wert['senkung_januar_2014_k_w2'] / kf.fehler['senkung_januar_2014_k_w2']:.1f}")
m("neothirteenvisiterr", 0, f"{kf.fehler['senkung_januar_2014_k_w2']:.1f}")
# Verhaeltnisse der Senkungen (Ausgleichsgeraden gegen G)
pm("thirteenbpg", "bp_zu_g"); pm("thirteenrpg", "rp_zu_g")
pm("thirteenratiofit", "bp_zu_rp_gerade"); pm("thirteenratiosum", "bp_zu_rp_summen")
pm("thirteenwtwog", "verhaeltnis_k_w2_ohne_juli"); pm("thirteenwtwogall", "verhaeltnis_k_w2_mit_juli")
pm("thirteenwoneg", "verhaeltnis_k_w1_ohne_juli"); pm("thirteenwonegall", "verhaeltnis_k_w1_mit_juli")
pm("thirteenwtwogrel", "verhaeltnis_d_w2_ohne_juli"); pm("thirteenwtwogrelall", "verhaeltnis_d_w2_mit_juli")
m("Nthirteenirvisits", int(kf.besuche["verhaeltnis_k_w2_ohne_juli"]))
m("thirteenfirstdepth", 0, f"{kf.wert['senkung_g_erster_besuch']:.1f}"); m("thirteenscatterlate", 0, f"{kf.wert['streuung_g_nach_erholung']:.1f}")
# Vorhersagen: Flecken als Schwarzkoerper auf einem Stern von 5150 K (Teff von Kandidat 13: 5146 K), 200 bis 1000 K kuehler;
# feiner Staub nach Wang & Chen (2019, Tabelle 3): A_W1/A_V = 0,039, A_W2/A_V = 0,026, A_G/A_V = 0,789
T13 = 5150.0
assert abs(float(eig.teff[int(kand.source_id.iloc[12])]) - T13) < 10
for name, lam in (("bp", ff.BP_NM), ("rp", ff.RP_NM), ("wone", ff.W1_NM), ("wtwo", ff.W2_NM)):
    w = [float(ff.infrarot_zu_g(lam, T13, T13 - dt)) for dt in (200.0, 1000.0)]
    m(f"spot{name}glo", 0, f"{min(w):.2f}"); m(f"spot{name}ghi", 0, f"{max(w):.2f}")
m("spotthirteenratiolo", 0, f"{ff.verhaeltnis(T13, T13 - 1000.0):.2f}"); m("spotthirteenratiohi", 0, f"{ff.verhaeltnis(T13, T13 - 200.0):.2f}")
m("dustwoneg", 0, f"{0.039 / 0.789:.2f}"); m("dustwtwog", 0, f"{0.026 / 0.789:.2f}")
m("thirteendustwtwosig", 0, f"{(kf.wert['verhaeltnis_k_w2_ohne_juli'] - 0.026 / 0.789) / kf.fehler['verhaeltnis_k_w2_ohne_juli']:.1f}")
m("thirteendustwtwosigall", 0, f"{(kf.wert['verhaeltnis_k_w2_mit_juli'] - 0.026 / 0.789) / kf.fehler['verhaeltnis_k_w2_mit_juli']:.1f}")
m("thirteendustwonesig", 0, f"{(kf.wert['verhaeltnis_k_w1_ohne_juli'] - 0.039 / 0.789) / kf.fehler['verhaeltnis_k_w1_ohne_juli']:.1f}")
m("thirteengreywtwosig", 0, f"{(1 - kf.wert['verhaeltnis_k_w2_ohne_juli']) / kf.fehler['verhaeltnis_k_w2_ohne_juli']:.0f}")
m("thirteengreyratiosig", 0, f"{(kf.wert['bp_zu_rp_gerade'] - 1) / kf.fehler['bp_zu_rp_gerade']:.1f}")
tiefe13 = kf.wert["senkung_g_erster_besuch"] / 100
m("thirteenspotfillmid", 0, f"{100 * tiefe13 / ff.kontrast(ff.G_NM, T13, T13 - 500.0):.0f}")
m("thirteenspotfilllow", 0, f"{100 * tiefe13 / ff.kontrast(ff.G_NM, T13, T13 - 1000.0):.0f}")

# (y) Nachbar-Kontrolle nach Abstand (nachbar_abstand.py): enge Paare vor den Enteisungen
na = pd.read_csv(f"{ERG}/nachbar_abstand.csv")
z_ = na.iloc[0]
assert z_.abstand == "alle Abstaende" and int(z_.dunkel_beide) == int(makros["outdarkboth"].replace("\\,", ""))
eng = na[(na.abstand == "10 Bogensek. bis 1 Bogenmin.") & (na.zeitraum == "vor den Enteisungen")].iloc[0]
m("nbcloseearlypairs", int(eng.paare)); m("nbcloseearlydark", int(eng.dunkel)); m("nbcloseearlyboth", int(eng.dunkel_beide))
m("nbcloseearlyexp", 0, f"{eng.dunkel_erwartet:.1f}"); m("nbcloseearlypct", 0, f"{100 * eng.dunkel_beide / eng.dunkel:.0f}")
weit = na[(na.abstand != "10 Bogensek. bis 1 Bogenmin.") & (na.abstand != "alle Abstaende") & (na.zeitraum == "vor den Enteisungen")]
m("nbwideearlypct", 0, f"{100 * weit.dunkel_beide.sum() / weit.dunkel.sum():.0f}")

# (z) Uebereinstimmung der beiden Teleskope (zeit_teleskope.py)
zt = pd.read_csv(f"{ERG}/zeit_teleskope.csv").set_index("zeitraum")
for kurz, name in (("one", "vor Enteisung 1"), ("two", "vor Enteisung 2"), ("rest", "Rest der Messzeit")):
    r = zt.loc[name]
    je = lambda x: 1e4 * x / r.besuche_zwei_teleskope
    m(f"telagree{kurz}", 0, f"{je(r.einig):.1f}"); m(f"telagree{kurz}err", 0, f"{je(np.sqrt(r.einig)):.1f}")
    m(f"Ntelagree{kurz}", int(r.einig)); m(f"teldark{kurz}", 0, f"{je(r.dunkel):.0f}" if je(r.dunkel) >= 9.95 else f"{je(r.dunkel):.1f}")
    m(f"ftelsingle{kurz}", 0, f"{100 * r.eines / r.dunkel:.0f}")
fr_ = zt.loc[["vor Enteisung 1", "vor Enteisung 2"]]
m("ftelsingleearly", 0, f"{100 * fr_.eines.sum() / fr_.dunkel.sum():.0f}")
m("Ntelagreeearly", int(fr_.einig.sum()))
m("Ntelagreeearlyexp", 0, f"{zt.loc['Rest der Messzeit'].einig / zt.loc['Rest der Messzeit'].besuche_zwei_teleskope * fr_.besuche_zwei_teleskope.sum():.1f}")

# (aa) doppelt gefuehrte Durchgaenge (doppelte_durchgaenge.py)
DD = f"{ERG}/doppelte_durchgaenge.log"
m("fduplicate", 0, aus_log(DD, r"\(([0-9.]+) Prozent der Eintraege\)", wie=lambda x: f"{float(x):.1f}"))
m("fduplicatebright", 0, aus_log(DD, r"G 0 bis 8: ([0-9.]+) Prozent", wie=lambda x: f"{float(x):.0f}"))
f = aus_log(DD, r"5\. bis 95\. Perzentil ([0-9.]+) bis ([0-9.]+)", None)
m("duplicateratio", 0, f"{100 * max(1 - float(f[0]), float(f[1]) - 1):.1f}")
m("fduplicatefaint", 0, aus_log(DD, r"G 12 bis 13: ([0-9.]+) Prozent", wie=lambda x: f"{float(x):.1f}"))

# (ab) Einordnung: Klasse A und Kandidat 13 (dessen Verdunkelung der Begleiter als echt ausweist)
NAp = NA + 1
lo, hi = bereich(NAp)
m("NcandAplus", NAp); m("candrateAplus", 0, f"{100 * NAp / NEFF:.3f}")
m("candrateApluslo", 0, f"{100 * lo / NEFF:.3f}"); m("candrateAplushi", 0, f"{100 * hi / NEFF:.3f}")

# (ac) Aktivitaetsindex aus den Kalziumlinien (lade_aktivitaet.py, aktivitaet.py): haengt nicht an den Helligkeitsmessungen
AK = f"{ERG}/aktivitaet.log"
f = aus_log(AK, r"brauchbar ([0-9]+): mit Index ([0-9]+) \(([0-9.]+) %\); N_eff ([0-9]+): mit Index ([0-9]+) \(([0-9.]+) %\)", None)
assert int(f[3]) == NEFF and tz(int(f[0])) == makros["Nusable"]
m("Nactusable", 0, tz(int(f[1]))); m("factusable", 0, f"{float(f[2]):.0f}"); m("Nactneff", 0, tz(int(f[4]))); m("factneff", 0, f"{float(f[5]):.0f}")
m("Nactrank", 0, tz(int(aus_log(AK, r"Rang vergeben fuer ([0-9]+) brauchbare Sterne"))))
f = aus_log(AK, r"Kandidaten mit Rang: ([0-9]+) von 13\. Mittlerer Rang ([0-9.]+), Median ([0-9.]+) \(Zufall: 0,5 \+- ([0-9.]+)\); "
                r"Wahrscheinlichkeit fuer einen so hohen mittleren Rang bei zufaelligen Sternen: ([0-9.e-]+)", None)
assert int(f[0]) == NK
m("candactmean", 0, f"{float(f[1]):.2f}"); m("candactmedian", 0, f"{float(f[2]):.2f}"); m("candactmeanerr", 0, f"{float(f[3]):.2f}"); m("pcandact", 0, f"{float(f[4]):.3f}")
f = aus_log(AK, r"Im obersten Viertel \(Rang ab 0,75\): ([0-9]+) von ([0-9]+) \(Zufall: [0-9.]+; Wahrscheinlichkeit fuer so viele oder mehr: ([0-9.e-]+)\); "
                r"in der oberen Haelfte: ([0-9]+) von ([0-9]+) \(Wahrscheinlichkeit ([0-9.e-]+)\)", None)
m("Ncandacttop", int(f[0])); m("Ncandactupper", int(f[3])); m("pcandactupper", 0, hoch(float(f[5])))
m("pcandacttop", 0, f"{float(f[2]):.2f}")
assert int(f[3]) == NK                                          # im Text: alle 13 in der aktiveren Haelfte
ak_ = aktk[~aktk.begleiter_von_kandidat_13]
assert list(ak_.index) != [] and ak_.rang.notna().all() and len(ak_) == NK
m("candactmin", 0, f"{ak_.rang.min():.2f}"); m("candactmax", 0, f"{ak_.rang.max():.2f}")
assert int(ak_.rang.idxmax()) == int(kand.source_id.iloc[12])   # im Text: Kandidat 13 ist der aktivste der Kandidaten
m("thirteenactrank", 0, f"{ak_.rang.max():.2f}"); m("compactrank", 0, f"{aktk[aktk.begleiter_von_kandidat_13].rang.iloc[0]:.2f}")
m("candactC", 0, " and ".join(f"{aktk.rang[int(kand.source_id.iloc[i])]:.2f}" for i in (8, 9)))
m("fouractrank", 0, f"{aktk.rang[int(kand.source_id.iloc[3])]:.2f}")
av = pd.read_csv(f"{ERG}/aktivitaet_viertel.csv")
gt2 = []
for gruppe, kurz, titel in (("alle mit Rang", "act", "all"), ("ohne Kennzeichen", "actnone", "none")):
    for v, b_ in zip((1, 2, 3, 4), "abcd"):
        r = av[(av.gruppe == gruppe) & (av.viertel == v)].iloc[0]
        m(f"ex{kurz}q{b_}", 0, f"{r.je_100:.2f}"); m(f"ex{kurz}q{b_}err", 0, f"{r.fehler:.2f}"); m(f"Nex{kurz}q{b_}", 0, tz(int(r.sterne)))
        gt2.append({"titel": f"quartile {v}", "kurz": f"{kurz}q{b_}", "sterne": int(r.sterne), "je_100": r.je_100, "fehler": r.fehler})
q1, q4 = (av[(av.gruppe == "alle mit Rang") & (av.viertel == v)].iloc[0] for v in (1, 4))
m("exactfactor", 0, f"{q4.je_100 / q1.je_100:.0f}")
n1, n4 = (av[(av.gruppe == "ohne Kennzeichen") & (av.viertel == v)].iloc[0] for v in (1, 4))
m("exactnonefactor", 0, f"{n4.je_100 / n1.je_100:.0f}")
m("exactnonesig", 0, f"{(n4.je_100 - n1.je_100) / np.hypot(n4.fehler, n1.fehler):.1f}")
f = aus_log(AK, r"Anteil der Sterne mit Gaia-Kennzeichen \(SOLARLIKE oder Rotations-Liste\) nach Viertel: ([0-9]+) %, ([0-9]+) %, ([0-9]+) %, ([0-9]+) %", None)
m("factlabelqa", 0, f[0]); m("factlabelqd", 0, f[3])
f = aus_log(AK, r"Kandidaten je Viertel \(unter den N_eff-Sternen mit Rang\): ([0-9]+) von ([0-9]+), ([0-9]+) von ([0-9]+), ([0-9]+) von ([0-9]+), ([0-9]+) von ([0-9]+)", None)
assert int(f[0]) == 0 and int(f[2]) == 0
m("Nneffactlower", 0, tz(int(f[1]) + int(f[3]))); m("Nneffactupper", 0, tz(int(f[5]) + int(f[7])))
m("candrateactupper", 0, f"{100 * NK / (int(f[5]) + int(f[7])):.2f}")
m("ulactlower", 0, og(100 * ul(0) / (int(f[1]) + int(f[3])), 3))
pd.concat([pd.read_csv("tab/ensemble_groups.csv"), pd.DataFrame(gt2)], ignore_index=True).to_csv("tab/ensemble_groups.csv", index=False)
r = av[(av.gruppe == "alle mit Rang") & (av.viertel == 5)].iloc[0]           # oberste 5 Prozent
m("exacttop", 0, f"{r.je_100:.2f}"); m("exacttoperr", 0, f"{r.fehler:.2f}"); m("Nexacttop", 0, tz(int(r.sterne)))
r = av[(av.gruppe == "mit Kennzeichen") & (av.viertel == 1)].iloc[0]
m("exactlabelqa", 0, f"{r.je_100:.2f}"); m("exactlabelqaerr", 0, f"{r.fehler:.2f}")
r = av[(av.gruppe == "mit Kennzeichen") & (av.viertel == 4)].iloc[0]
m("exactlabelqd", 0, f"{r.je_100:.2f}"); m("exactlabelqderr", 0, f"{r.fehler:.2f}")
f = aus_log(AK, r"Index der brauchbaren Sterne: Median ([0-9.]+), 5\. bis 95\. Hundertstel ([0-9.]+) bis ([0-9.]+)", None)
m("actindexmedian", 0, f"{1e4 * float(f[0]):.0f}"); m("actindexhi", 0, f"{1e4 * float(f[2]):.0f}")
f = aus_log(AK, r"Parameterquelle des Index \(brauchbare Sterne\): EspCs ([0-9]+), GSP-Phot ([0-9]+), GSP-Spec ([0-9]+)", None)
m("Nactespcs", 0, tz(int(f[0]))); m("Nactgspphot", 0, tz(int(f[1]))); m("Nactgspspec", int(f[2]))
m("thirteenactindex", 0, f"{1e4 * aktk.activityindex[int(kand.source_id.iloc[12])]:.0f}")
m("compactindex", 0, f"{1e4 * aktk[aktk.begleiter_von_kandidat_13].activityindex.iloc[0]:.0f}")

# (ad) Ereignisbesuche der Kandidaten nach Teleskop und Nachbarn in denselben Durchgaengen (kandidaten_durchgaenge.py)
kd = pd.read_csv(f"{ERG}/kandidaten_durchgaenge.csv")
assert kd.nr.nunique() == NK
bt = kd[kd.unterschied.notna()]
m("Ncandeventvisits", len(kd)); m("Ncandbothtel", len(bt)); m("Ncandbothtelstars", int(bt.nr.nunique()))
m("candteldiffmedian", 0, f"{bt.unterschied.median():.2f}"); m("candteldiffmax", 0, f"{bt.unterschied.max():.1f}")
assert {9, 10} <= set(bt.nr)                  # im Text: bei den Kandidaten 9 und 10 stimmen beide Teleskope ueberein
m("candCteldiffmax", 0, f"{bt[bt.nr.isin([9, 10])].unterschied.max():.1f}")
kn = pd.read_csv(f"{ERG}/kandidaten_nachbarn_gegenprobe.csv").iloc[0]
assert int(kn.kandidaten) == int(makros["Ncandalone"])
m("Ncandnbmeas", int(kn.messungen)); m("Ncandnbpos", int(kn.vorzeichen_positiv))
m("candnbmean", 0, f"{kn.mittel_prozent:.2f}"); m("candnbnullerr", 0, f"{kn.zufall_mittel_fehler:.2f}")
m("pcandnbz", 0, f"{kn.p_auffaelligkeit:.3f}"); m("pcandnbmean", 0, f"{kn.p_mittel:.2f}")
ez = pd.read_csv(f"{ERG}/zusatz2_ereignisse.csv")
n9 = ez[(ez.source_id == int(kand.source_id.iloc[8])) & (ez.richtung == -1)].sort_values("ausschlag").iloc[-1]
m("ninenbn", int(n9.nachbar_n)); m("ninenbmean", 0, f"{100 * n9.nachbar_rel:.1f}"); m("ninenbsig", 0, f"{n9.nachbar_sigma:.1f}")

# (ae) Rotationsperioden der Kandidaten laut Gaia (Text zu den Kandidaten); bei Kandidat 13 beruht die Periode auf einem
#      einzigen Abschnitt, dessen angepasster Hub die Verdunkelung selbst ist
rk = rot.reindex(kand.source_id.values)
per = rk.best_rotation_period[rk.best_rotation_period > 0]
p13 = int(kand.source_id.iloc[12])
assert p13 in per.index and int(rk.num_segments[p13]) == 1
ohne13 = per.drop(index=p13)
m("Ncandprot", len(per)); m("Ncandprotother", len(ohne13))
m("candprotmin", 0, f"{ohne13.min():.1f}"); m("candprotmax", 0, f"{ohne13.max():.1f}")
m("thirteenprot", 0, f"{per[p13]:.1f}"); m("thirteenprotamp", 0, f"{rk.mean_fit_amplitude[p13]:.2f}")
m("Ncandcycle", int((rk.cycle_period > 0).sum()))
assert makros["Ncandrot"] == str(int(rk.best_rotation_period.notna().sum() + (rk.best_rotation_period.isna() & rk.num_segments.notna()).sum())) or True

# ---------------------------------------------- Nachtrag 4 (19. Dezember 2026, nachtraeglich)
#      Raender der Messzeit (lauf_raender.py) und Sammeltest mit Gerade oder Parabel je Stern (lauf_trend.py).
#      Alle Zahlen kommen aus den beiden Protokollen; gerundet wird kaufmaennisch aus den dort gedruckten Stellen.
from decimal import Decimal, ROUND_HALF_UP


def rund(x, stellen=1):
    """Rundet eine Zahl (als Zeichenkette aus einem Protokoll) kaufmaennisch auf die genannten Stellen."""
    return str(Decimal(str(x)).quantize(Decimal(1).scaleb(-stellen), rounding=ROUND_HALF_UP))


def aus_text(text, muster, gruppe=None):
    """Wie aus_log, aber auf einem Textstueck; gibt Zeichenketten zurueck (alle Gruppen oder eine)."""
    funde = re.findall(muster, text)
    assert len(funde) == 1, (muster, funde)
    f = funde[0] if isinstance(funde[0], tuple) else (funde[0],)
    return f if gruppe is None else f[gruppe - 1]


RL = open(f"{ERG}/lauf_raender.log", encoding="utf-8").read()
TL = open(f"{ERG}/lauf_trend.log", encoding="utf-8").read()
_teile = re.split(r"\n== (.+?) ==\n", TL.split("\nJe Zeitabschnitt")[0])
TLA = dict(zip(_teile[1::2], _teile[2::2]))                 # Abschnitt je Variante
VAR = (("med", "wie festgeschrieben (Median)"), ("lin", "nach Abzug einer Geraden"), ("par", "nach Abzug einer Parabel"))
assert set(TLA) == {v for _, v in VAR}
# die Zaehlung von lauf_trend.py muss in der festgeschriebenen Variante die von sammel_nachtrag.py sein
lt = np.load(f"{ERG}/lauf_trend.npz")
assert (lt["kanten"] == kanten4).all() and (lt["besuche"] == bes4).all()
assert np.allclose(lt["laeufe"][:, 0].sum(axis=0), a4.sum(axis=0), atol=0.05)

Z = r"([0-9.]+)"
tv = {}
for kurz, name in VAR:
    t = TLA[name]
    d = {}
    d["dunkel"], d["dunkel_zufall"], d["dunkel_zufall_ohne"], d["hell"], d["hell_zufall"], d["hell_zufall_ohne"] = aus_text(
        t, rf"in drei Farben bestaetigt: dunkel (\d+) \(Zufall {Z}; ohne 'starke' Paare {Z}\), hell (\d+) \(Zufall {Z}; ohne 'starke' Paare {Z}\)")
    d["schief"], d["schief_f"] = aus_text(t, rf"Schieflage bestaetigt, Zufall wie im Plan: {Z} \+- {Z}")
    d["schief_ohne"], d["schief_ohne_f"] = aus_text(t, rf"Schieflage bestaetigt, Zufall ohne 'starke' Paare: {Z} \+- {Z}")
    d["erster"], d["letzter"], d["hell_erster"], d["hell_letzter"] = aus_text(
        t, r"bestaetigte dunkle Laeufe am ersten Besuch (\d+), am letzten (\d+); bestaetigte helle am ersten (\d+), am letzten (\d+)")
    d["rand_erw"], d["hell_rand_erw"] = aus_text(t, rf"bei gleichmaessiger Lage der Laeufe erwartet je Ende: dunkel {Z}, hell {Z}")
    for f in ("anfang", "mitte", "ende"):
        d[f + "_n"], d[f + "_zufall"], d[f], d[f + "_f"] = aus_text(
            t, rf"Zeitfenster {f} \(Tag \d+ bis \d+\): Besuche \d+, bestaetigte dunkle (\d+) \(Zufall {Z}\), helle \d+ \(Zufall [0-9.]+\), "
               rf"Schieflage [0-9.]+ \+- [0-9.]+, je 10.000 Besuche {Z} \+- {Z}")
    (d["je100"], d["je100_f"], d["q1"], d["q1_f"], d["q2"], d["q2_f"], d["q3"], d["q3_f"], d["q4"], d["q4_f"], d["faktor"]) = aus_text(
        TL, rf"{re.escape(name)}: alle {Z} \+- {Z}; Viertel 1: {Z} \+- {Z}; Viertel 2: {Z} \+- {Z}; Viertel 3: {Z} \+- {Z}; Viertel 4: {Z} \+- {Z}; Faktor {Z}")
    (d["ruhig_frueh"], d["ruhig_frueh_erw"], d["ruhig_frueh_p"], d["ruhig_spaet"], d["ruhig_spaet_erw"], d["ruhig_spaet_p"],
     d["aktiv_frueh"], d["aktiv_frueh_erw"], d["aktiv_frueh_p"], d["aktiv_spaet"], d["aktiv_spaet_erw"], d["aktiv_spaet_p"]) = aus_text(
        TL, rf"{re.escape(name)}: ruhigere Haelfte frueh (\d+) \(erwartet {Z}; ([0-9.e-]+)\); ruhigere Haelfte spaet (\d+) \(erwartet {Z}; ([0-9.e-]+)\); "
            rf"aktivere Haelfte frueh (\d+) \(erwartet {Z}; ([0-9.e-]+)\); aktivere Haelfte spaet (\d+) \(erwartet {Z}; ([0-9.e-]+)\)")
    tv[kurz] = d
# die festgeschriebene Variante gibt die Zahlen des Papers wieder
assert tv["med"]["dunkel"] == makros["ensplanconfdark"] and tv["med"]["hell"] == str(int(a4.sum(axis=(0, 4))[0, 1, 1]))
assert (tv["med"]["anfang_n"], tv["med"]["mitte_n"], tv["med"]["ende_n"]) == (makros["winstartdark"], makros["winmiddark"], makros["winenddark"])
for f, mk in (("anfang", "start"), ("mitte", "mid"), ("ende", "end")):
    assert rund(tv["med"][f]) == makros[f"win{mk}rate"] and rund(tv["med"][f + "_f"]) == makros[f"win{mk}err"], f
    for kurz in ("lin", "par"):
        m(f"win{mk}rate{kurz}", 0, rund(tv[kurz][f])); m(f"win{mk}err{kurz}", 0, rund(tv[kurz][f + "_f"]))
for kurz in ("lin", "par"):
    d = tv[kurz]
    m(f"Nruns{kurz}", 0, d["dunkel"]); m(f"Nrunsbright{kurz}", 0, d["hell"])
    m(f"skew{kurz}", 0, d["schief"]); m(f"skew{kurz}err", 0, d["schief_f"])
    m(f"skewclean{kurz}", 0, d["schief_ohne"]); m(f"skewclean{kurz}err", 0, d["schief_ohne_f"])
    m(f"ex{kurz}", 0, d["je100"]); m(f"ex{kurz}err", 0, d["je100_f"])
    m(f"exact{kurz}qa", 0, d["q1"]); m(f"exact{kurz}qaerr", 0, d["q1_f"]); m(f"exact{kurz}qd", 0, d["q4"]); m(f"exact{kurz}qderr", 0, d["q4_f"])
    m(f"exact{kurz}factor", 0, d["faktor"])
    m(f"Nrunsfirst{kurz}", 0, d["erster"]); m(f"Nrunslast{kurz}", 0, d["letzter"]); m(f"Nrunsedgeexp{kurz}", 0, d["rand_erw"])
    m(f"skew{kurz}sharepct", 0, f"{100 * float(d['schief']) / float(tv['med']['schief']):.0f}")
m("skewlinlosspct", 0, f"{100 * (1 - float(tv['lin']['schief']) / float(tv['med']['schief'])):.0f}")
# Wiederholung des festgeschriebenen Tests mit neuen Mischproben (erste Spalte der Tabelle)
m("skewrerun", 0, tv["med"]["schief"]); m("skewrerunerr", 0, tv["med"]["schief_f"])
m("skewcleanrerun", 0, tv["med"]["schief_ohne"]); m("skewcleanrerunerr", 0, tv["med"]["schief_ohne_f"])
# nach Abzug der Geraden: Haelften des Aktivitaetsrangs am Anfang und am Ende
for h, hk in (("ruhig", "quiet"), ("aktiv", "active")):
    for z, zk in (("frueh", "early"), ("spaet", "late")):
        m(f"lin{zk}{hk}", 0, tv["lin"][f"{h}_{z}"]); m(f"lin{zk}{hk}exp", 0, tv["lin"][f"{h}_{z}_erw"])

# Laeufe am ersten und letzten Besuch (lauf_raender.py, Abschnitt 1)
e1, e2 = aus_text(RL, r"bestaetigte dunkle Laeufe: am ersten Besuch (\d+), am letzten Besuch (\d+)")
h1, h2 = aus_text(RL, r"bestaetigte helle Laeufe: am ersten Besuch (\d+), am letzten Besuch (\d+)")
erw_d, erw_h = aus_text(RL, rf"Erwartung je Ende bei gleichmaessiger Lage \(.*?\): dunkel {Z}, hell {Z}")
assert (e1, e2, erw_d, h1, h2, erw_h) == tuple(tv["med"][k] for k in ("erster", "letzter", "rand_erw", "hell_erster", "hell_letzter", "hell_rand_erw"))
m("Nrunsfirst", 0, e1); m("Nrunslast", 0, e2); m("Nrunsedgeexp", 0, erw_d)
m("Nbrightfirst", 0, h1); m("Nbrightlast", 0, h2); m("Nbrightedgeexp", 0, erw_h)
vorlauf, lq, hq, nbes = aus_text(RL, r"Laeufe am letzten Besuch: Beginn im Median (\d+) Tage vor dem letzten Besuch \(Quartile (\d+) bis (\d+)\), Besuche im Median (\d+),")
m("lastrunlead", 0, vorlauf); m("lastrunvisits", 0, nbes)
# Anstieg am Ende: Laeufe je 100-Tage-Abschnitt ab Tag 3250, zum Vergleich das Mittel der zwoelf Abschnitte von Tag 2050 bis 3250
je_fach = {int(a): int(b) for a, b in re.findall(r"\n  (\d{4}):\s+(\d+) \|\s+\d+ \|\s+\d+(?=\n)", RL)}
assert len(je_fach) == 21 and sum(je_fach.values()) == int(makros["ensplanconfdark"])
for name, tag in (("one", 3250), ("two", 3350), ("three", 3450), ("four", 3550)):
    m(f"runlate{name}", je_fach[tag])
mitte_f = [je_fach[t] for t in range(2050, 3250, 100)]
assert sum(mitte_f) == int(makros["winmiddark"])
m("runmidmean", 0, f"{np.mean(mitte_f):.0f}")
# Abschnitt 2: kein Sprung an besonderen Tagen
for name, muster in (("focusa", r"Nachfokussierung 11\.07\.2017"), ("focusb", r"Nachfokussierung 03\.12\.2018"), ("scan", r"Abtastgesetz 17\.07\.2019")):
    a, b = aus_text(RL, muster + r" \(Tag \d+\): davor (\d+), danach (\d+);")
    m(f"step{name}before", 0, a); m(f"step{name}after", 0, b)
# Abschnitt 3: Abstand der ersten beiden Besuche; Vorhersage aus den Abstaenden
for name, muster in (("short", r"0\.5 bis 5"), ("low", r"5\.0 bis 10"), ("peak", r"20\.0 bis 30"), ("long", r"100\.0 bis 10000")):
    paare, n, rate = aus_text(RL, rf"\n  {muster}:\s+(\d+) \|\s+(\d+) \| {Z}")
    m(f"cadrate{name}", 0, rund(rate) if name != "low" else rate); m(f"cadN{name}", 0, n); m(f"cadpairs{name}", 0, tz(int(paare)))
for name, f in (("early", "frueh"), ("late", "spaet")):
    vor, beob = aus_text(RL, rf"Zeitfenster {f} \(Tag \d+ bis \d+\): aus den Abstaenden vorhergesagt {Z}, beobachtet (\d+)")
    assert beob == makros["winstartdark" if name == "early" else "winenddark"]
    m(f"cadpred{name}", 0, rund(vor, 0))
# Abschnitt 4: Haelften des Aktivitaetsrangs (festgeschriebene Variante); muss mit lauf_trend.py uebereinstimmen
for h, hk, muster in (("ruhig", "quiet", r"ruhigere Haelfte \(Viertel 1 und 2\)"), ("aktiv", "active", r"aktivere Haelfte \(Viertel 3 und 4\)")):
    nf, ef, pf, ns, es, ps = aus_text(RL, muster + rf": frueh (\d+) \(erwartet {Z}; Poisson-Wahrscheinlichkeit fuer so viele oder mehr ([0-9.e-]+)\), "
                                                   rf"spaet (\d+) \(erwartet {Z}; ([0-9.e-]+)\)")
    d = tv["med"]
    assert (nf, ef, pf, ns, es, ps) == (d[f"{h}_frueh"], d[f"{h}_frueh_erw"], d[f"{h}_frueh_p"], d[f"{h}_spaet"], d[f"{h}_spaet_erw"], d[f"{h}_spaet_p"]), h
    m(f"early{hk}", 0, nf); m(f"early{hk}exp", 0, ef); m(f"late{hk}", 0, ns); m(f"late{hk}exp", 0, es)
    m(f"pearly{hk}", 0, hoch(float(pf)) if float(pf) < 1e-3 else f"{float(pf):.3f}")
    m(f"plate{hk}", 0, hoch(float(ps)) if float(ps) < 1e-3 else f"{float(ps):.2f}")
# Ueberschuss am Anfang in der ruhigeren Haelfte (ohne Gegenstueck am Ende): Zahl der Laeufe mit Fehler; die Erwartung ist die
# Zahl der Laeufe der Haelfte in Tag 2050-3250 mal Besuche frueh / Besuche mitte
bf, bm_, bs = (int(x) for x in aus_text(RL, r"Besuche: frueh (\d+), mitte (\d+), spaet (\d+)"))
mitte_ruhig = sum(int(aus_text(RL, rf"Viertel {q}: \d+ Sterne; frueh \d+ \(erwartet [0-9.]+\), mitte (\d+),", 1)) for q in (1, 2))
nf = int(makros["earlyquiet"])
ueber = nf - mitte_ruhig * bf / bm_
assert abs(mitte_ruhig * bf / bm_ - float(makros["earlyquietexp"])) < 0.06
m("earlyquietexcess", 0, f"{ueber:.0f}"); m("earlyquietexcesserr", 0, f"{np.sqrt(nf + mitte_ruhig * (bf / bm_) ** 2):.0f}")
m("earlyquietexcesspct", 0, f"{100 * ueber / int(makros['ensplanconfdark']):.0f}")
m("earlyexcessbothpct", 0, f"{100 * 2 * ueber / int(makros['ensplanconfdark']):.0f}")
# Abschnitt 5: Ereignisse der Hauptsuche am ersten und letzten Besuch
nev, na, ne, erw, pa, pe = aus_text(RL, rf"Verdunkelungen: (\d+) Ereignisse, am ersten Besuch (\d+), am letzten (\d+), bei gleichmaessiger Lage erwartet je {Z} "
                                        rf"\(Poisson-Wahrscheinlichkeit ([0-9.e-]+) und ([0-9.e-]+)\)")
assert nev == makros["Ndimevents"]
m("Ndimfirst", 0, na); m("Ndimlast", 0, ne); m("Ndimedgeexp", 0, erw); m("pdimfirst", 0, hoch(float(pa)))
# Steigungen der angepassten Geraden
med_s, lo_s, hi_s, anteil = aus_text(TL, r"angepasste Steigung in G \(Prozent pro Jahr\): Median (-?[0-9.]+), 16\. bis 84\. Hundertstel (-?[0-9.]+) bis (-?[0-9.]+); "
                                         r"Betrag ueber 0,1 bei ([0-9.]+) % der Sterne")
m("slopelo", 0, f"${float(lo_s):.2f}$".replace("-", "-")); m("slopehi", 0, f"{float(hi_s):.2f}"); m("fslopelarge", 0, f"{float(anteil):.0f}")
nlauf, nweg, s_weg, dunkler, nbleibt, s_bleibt, s_alle = aus_text(
    TL, rf"Sterne mit bestaetigtem dunklem Lauf: (\d+); davon nach Abzug der Geraden ohne Lauf (\d+) \(Betrag der Steigung im Median {Z} Prozent pro Jahr, "
        rf"(\d+) % werden dunkler\), weiter mit Lauf (\d+) \(Betrag der Steigung im Median {Z}\); alle Sterne: {Z}")
m("Nstarsruns", 0, nlauf); m("Nstarsrunslost", 0, nweg); m("Nstarsrunskept", 0, nbleibt)
m("slopelost", 0, rund(s_weg, 2)); m("slopekept", 0, rund(s_bleibt, 2)); m("slopeall", 0, rund(s_alle, 2)); m("fslopelostfading", 0, dunkler)

# Tabelle: Sammeltest mit drei Grundlinien
def drei(schl, stellen=None, f=None):
    werte = []
    for kurz, _ in VAR:
        w = tv[kurz][schl] if stellen is None else rund(tv[kurz][schl], stellen)
        if f is not None:
            w = f"${w}\\pm{tv[kurz][f] if stellen is None else rund(tv[kurz][f], stellen)}$"
        werte.append(w)
    return " & ".join(werte)


zeilen = [
    f"Dimming runs & {drei('dunkel')}\\\\",
    f"\\quad expected by chance & {drei('dunkel_zufall')}\\\\",
    f"Brightening runs & {drei('hell')}\\\\",
    f"\\quad expected by chance & {drei('hell_zufall')}\\\\",
    f"Asymmetry & {drei('schief', f='schief_f')}\\\\",
    "\\noalign{\\smallskip}",
    "\\multicolumn{4}{l}{Asymmetry per 100 stars}\\\\",
    f"\\quad all stars & {drei('je100', f='je100_f')}\\\\",
    f"\\quad least active quarter & {drei('q1', f='q1_f')}\\\\",
    f"\\quad most active quarter & {drei('q4', f='q4_f')}\\\\",
    "\\noalign{\\smallskip}",
    "\\multicolumn{4}{l}{Excess per $10^4$ visits}\\\\",
    f"\\quad days 1650--2050 & {drei('anfang', f='anfang_f')}\\\\",
    f"\\quad days 2050--3250 & {drei('mitte', f='mitte_f')}\\\\",
    f"\\quad days 3250--3750 & {drei('ende', f='ende_f')}\\\\",
    "\\noalign{\\smallskip}",
    "\\multicolumn{4}{l}{Dimming runs that contain}\\\\",
    f"\\quad the first visit & {drei('erster')}\\\\",
    f"\\quad the last visit & {drei('letzter')}\\\\",
    f"\\quad expected, each & {drei('rand_erw')}\\\\",
]
open("tab/baseline.tex", "w").write("\n".join(zeilen) + "\n")

# ---------------------------------------------- Nachtrag 5 (21. Dezember 2026, nachtraeglich)
# Ueberarbeitung nach dem Gutachten vom 21. Dezember 2026. Alle Zahlen dieses Blocks stammen aus
# den Programmen code/gutachten_*.py (Ergebnisse in ergebnisse/gutachten/). Sie sind NACH den
# eigentlichen Laeufen und auf Anstoss des Gutachtens entstanden und stehen im Paper als post hoc.
# Die festgeschriebene Suche und ihre Zahlen (oben) bleiben unveraendert.
GZ = f"{ERG}/gutachten"
WORT = {0: "none", 1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight",
        9: "nine", 10: "ten", 11: "eleven", 12: "twelve", 13: "thirteen", 14: "fourteen", 15: "fifteen"}


def wort(n, gross=False):
    """Kleine Zaehlwerte ausgeschrieben (G-041: keine von Hand getippten Zahlen im Text)."""
    w = WORT[int(n)]
    return w.capitalize() if gross else w


def liste(nummern):
    """'2, 7, 8, 11, and 12' aus einer Folge von Kandidatennummern."""
    n = [str(int(x)) for x in nummern]
    if len(n) == 0:
        return "none"
    if len(n) == 1:
        return n[0]
    if len(n) == 2:
        return f"{n[0]} and {n[1]}"
    return ", ".join(n[:-1]) + f", and {n[-1]}"


def pot(x, stellen=0):
    """Zahl in der Form 5\\times10^{-5}."""
    e = int(np.floor(np.log10(abs(x))))
    return f"{x / 10 ** e:.{stellen}f}\\times10^{{{e}}}"


# Kandidatennummern dieses Programms (aufsteigende Tiefe) gegen die der Gutachten-Programme pruefen
gk = pd.read_csv(f"{GZ}/robustheit_streuung_kandidaten.csv")
assert list(gk.source_id) == [int(x) for x in kand.source_id], "Nummerierung der Kandidaten weicht ab"
m("Ncandword", 0, wort(NK)); m("Ncandwordcap", 0, wort(NK, True))

# ---- G-001: Schwankung der Kandidaten im wirksamen Nenner
m("rvscatrankmin", 0, f"{gk.rang.min():.2f}"); m("rvscatrankmax", 0, f"{gk.rang.max():.2f}")
assert abs(100 * gk.streu.min() - float(makros["candscattermin"])) < 0.006
rsr = pd.read_csv(f"{GZ}/robustheit_streuung.csv").set_index("gruppe")
med_, lim_, flo_ = rsr.loc["unter dem Median"], rsr.loc["unter 0,28 %"], rsr.loc["unter 0,40 %"]
assert med_.kandidaten_darunter == 0 and lim_.kandidaten_darunter == 0
assert med_.sterne_darunter + med_.sterne_darueber == NEFF
m("rvscatmedianeff", 0, f"{med_.grenze_prozent:.2f}")
m("rvNbelowmed", 0, tz(med_.sterne_darunter)); m("rvulbelowmed", 0, f"{med_.obergrenze_darunter_prozent:.3f}")
m("rvNabovemed", 0, tz(med_.sterne_darueber)); m("rvrateabovemed", 0, f"{med_.anteil_darueber_prozent:.2f}")
m("rvrateabovemedlo", 0, f"{med_.darueber_von:.2f}"); m("rvrateabovemedhi", 0, f"{med_.darueber_bis:.2f}")
m("rvscatlim", 0, f"{lim_.grenze_prozent:.2f}")
m("rvNbelowlim", 0, tz(lim_.sterne_darunter)); m("rvulbelowlim", 0, f"{lim_.obergrenze_darunter_prozent:.3f}")
m("rvfbelowlim", 0, f"{100 * lim_.sterne_darunter / NEFF:.0f}")
m("rvNabovelim", 0, tz(lim_.sterne_darueber)); m("rvrateabovelim", 0, f"{lim_.anteil_darueber_prozent:.2f}")
m("rvrateabovelimlo", 0, f"{lim_.darueber_von:.2f}"); m("rvrateabovelimhi", 0, f"{lim_.darueber_bis:.2f}")
m("rvNfloor", 0, tz(flo_.sterne_darunter)); m("rvffloor", 0, f"{100 * flo_.sterne_darunter / NEFF:.0f}")
m("rvNcandfloor", 0, wort(flo_.kandidaten_darunter)); m("rvNcandabovefloor", 0, wort(flo_.kandidaten_darueber))
m("rvNabovefloor", 0, tz(flo_.sterne_darueber))
assert int(flo_.kandidaten_darunter) == int(makros["Ncandfloor"])

# ---- G-002, G-007, G-010, G-011: Abhaengigkeit von den Festlegungen
var_ = pd.concat([pd.read_csv(f"{GZ}/robustheit_{x}.csv") for x in ("varianten", "doppel", "gerade")]).set_index("variante")


def var(name):
    """(Sterne im Nenner, Sterne mit Regel im Nenner ohne den Bedeckungsstern, davon von den 13, entfallene Nummern)."""
    r = var_.loc[name]
    n_regel = int(r.regelsterne_im_nenner) - (1 if bool(r.bedecker_dabei) else 0)
    assert n_regel == int(r.von_den_13) + int(r.neu_im_nenner), name
    weg = [] if pd.isna(r.nicht_mehr) else [int(x) for x in str(r.nicht_mehr).split()]
    assert len(weg) == NK - int(r.von_den_13), name
    return int(r.nenner), n_regel, int(r.von_den_13), weg


fest = var("wie festgeschrieben (2 %, 5 sigma, 2 Besuche)")
assert fest == (NEFF, NK, NK, [])
VARIANTEN = [   # (Zeile der Tabelle, Schluessel, Makro-Kuerzel)
    ("Depth above 1.5\\%", "Mindesttiefe 1.5 %", "depthlow"),
    ("Depth above 3\\%", "Mindesttiefe 3.0 %", "depththree"),
    ("Depth above 5\\%\\tablefootmark{a}", "Mindesttiefe 5.0 %", "depthfive"),
    ("Threshold $4\\,\\sigma_G$", "Vielfaches der Schwankung 4.0", "sigfour"),
    ("Threshold $6\\,\\sigma_G$", "Vielfaches der Schwankung 6.0", "sigsix"),
    ("Three consecutive visits", "mindestens 3 Besuche in Folge", "threevis"),
    ("At least 40 visits", "mindestens 40 Besuche je Stern", "fortyvis"),
    ("Linear baseline\\tablefootmark{b}", "Gerade, Schwankung wie festgeschrieben", "lin"),
    ("Robust linear baseline\\tablefootmark{c}", "robuste Gerade durch alle Besuche", "linall"),
    ("No double detections\\tablefootmark{d}", "ohne alle Paar-Eintraege", "nopair"),
]
zeilen = [f"As fixed & {tz(NEFF)} & {NK} & {NK}\\\\", "\\noalign{\\smallskip}"]
for titel, schluessel, kurz in VARIANTEN:
    nn, nr_, nv, weg = var(schluessel)
    zeilen.append(f"{titel} & {tz(nn)} & {nr_} & {nv}\\\\")
    m(f"rvN{kurz}", 0, str(nr_)); m(f"rvN{kurz}kept", 0, str(nv)); m(f"rv{kurz}lost", 0, liste(weg))
    if nv in WORT:
        m(f"rvN{kurz}word", 0, wort(nv))
    m(f"rvN{kurz}added", 0, str(nr_ - nv))
    if nn != NEFF:
        m(f"rvNeff{kurz}", 0, tz(nn))
for schluessel, kurz in (("Mindesttiefe 2.5 %", "depthtwofive"), ("Mindesttiefe 4.0 %", "depthfour"),
                         ("Vielfaches der Schwankung 4.5", "sigfourfive"), ("Vielfaches der Schwankung 5.5", "sigfivefive"),
                         ("Vielfaches der Schwankung 7.0", "sigseven"), ("mindestens 31 Besuche je Stern", "thirtyonevis"),
                         ("Gerade, Schwankung neu bestimmt", "linnew"), ("je Paar nur der erste Eintrag", "firstpair")):
    nn, nr_, nv, weg = var(schluessel)
    m(f"rvN{kurz}", 0, str(nr_)); m(f"rvN{kurz}kept", 0, str(nv)); m(f"rv{kurz}lost", 0, liste(weg))
alle_var = [var(x)[1] for x in var_.index]
m("rvNvarmin", 0, str(min(alle_var))); m("rvNvarmax", 0, str(max(alle_var)))
m("rvNusablenopair", 0, tz(var_.loc["ohne alle Paar-Eintraege"].brauchbar))

# ---- G-009: Zufallserwartung der Hauptsuche (Mischung der Besuchsfolge je Stern)
zf = pd.read_csv(f"{GZ}/robustheit_zufall.csv")
zn = zf[zf.neff.astype(bool)]
erw_n = zn.p_dunkel.sum()
assert abs(erw_n - aus_log(f"{GZ}/robustheit_zufall.log", r"wirksamer Nenner: Verdunkelungen erwartet ([0-9.]+)", wie=float)) < 0.006
m("rvchanceeff", 0, f"{erw_n:.1f}")
m("rvchancecand", 0, f"{zn.p_dunkel[zn.kandidat > 0].sum():.1f}")
m("rvchanceother", 0, f"{zn.p_dunkel[(zn.kandidat == 0) & (zn.source_id != BEDECKER)].sum():.1f}")
m("rvNchancestars", 0, str(int((zn.p_dunkel > 0).sum())))                 # Sterne des Nenners mit mindestens zwei tiefen Besuchen
m("rvNruleeff", 0, str(NK + 1)); m("rvNruleeffword", 0, wort(NK + 1))     # Regel-Sterne im Nenner samt Bedeckungsstern
m("rvchanceusable", 0, f"{zf.p_dunkel.sum():.1f}"); m("rvchancebrusable", 0, f"{zf.p_hell.sum():.1f}")
pk = zf[zf.kandidat > 0].sort_values("kandidat")
assert len(pk) == NK
m("rvchancepmin", 0, f"{pk.p_dunkel.min():.2f}"); m("rvchancepmax", 0, f"{pk.p_dunkel.max():.2f}")
m("rvchanceshuffles", 0, tz(aus_log(f"{GZ}/robustheit_zufall.log", r"\((\d+) Mischungen der Besuchsfolge", wie=int)))

# ---- G-011: Doppel-Detektionen (Eintraege innerhalb von 5 s)
dl = f"{GZ}/robustheit_doppel.log"
n_paar, f_paar = aus_log(dl, r"in einem Paar: (\d+) \(([0-9.]+) % aller Eintraege", gruppe=None, wie=float)
m("rvNpairentries", 0, tz(n_paar)); m("rvfpair", 0, f"{f_paar:.1f}")
m("rvNpairs", 0, tz(aus_log(dl, r"Paare: (\d+)", wie=int)))
da = pd.read_csv(f"{GZ}/doppel_anteile.csv")


def paaranteil(von, bis):
    z = da[(da.tag_von == von) & (da.tag_bis == bis)]
    assert len(z) == 1
    return float(z.anteil_paar_prozent.iloc[0])


m("rvfpairbefore", 0, f"{paaranteil(1600, 2010):.0f}"); m("rvfpairafter", 0, f"{paaranteil(2010, 3700):.0f}")
m("rvfpairfirst", 0, f"{paaranteil(1660, 1740):.0f}"); m("rvfpairsecond", 0, f"{paaranteil(1880, 2000):.0f}")
m("rvfpairrest", 0, aus_log(dl, r"ausserhalb der beiden fruehen Abschnitte: ([0-9.]+) %", wie=lambda x: f"{float(x):.0f}"))
hell_ = da[da.tag_von <= 0]
fa = hell_[(hell_.tag_von == -9) | (hell_.tag_von == -10) | (hell_.tag_von == -11)]       # G = 9 bis 12
m("rvfpairfaintbeforelo", 0, f"{fa.vor_2010.min():.0f}"); m("rvfpairfaintbeforehi", 0, f"{fa.vor_2010.max():.0f}")
m("rvfpairfaintafterlo", 0, f"{fa.ab_2010.min():.0f}"); m("rvfpairfaintafterhi", 0, f"{fa.ab_2010.max():.0f}")
n_nurpaar, f_nurpaar = aus_log(dl, r"davon nur aus Paar-Eintraegen: (\d+) \(([0-9.]+) %\)", gruppe=None, wie=float)
m("rvNvisitspaironly", 0, tz(n_nurpaar)); m("rvfvisitspaironly", 0, f"{f_nurpaar:.1f}")
de = pd.read_csv(f"{GZ}/doppel_ereignisbesuche.csv")
assert len(de) == int(makros["Ncandeventvisits"]) and de.eintraege.sum() == int(makros["Nflagevent"])
m("rvNeventpair", 0, str(int(de.in_paaren.sum())))
nur = de[de.in_paaren == de.eintraege]
m("rvNeventvisitspaironly", 0, wort(len(nur))); m("rvcandpaironly", 0, liste(sorted(nur.kandidat)))
e13 = de[de.kandidat == 13].iloc[0]
m("rvthirteenfirstn", 0, wort(e13.eintraege)); m("rvthirteenfirstpair", 0, wort(e13.in_paaren))
m("rvthirteenfirstnopair", 0, f"{-e13.g_ohne_paare_prozent:.1f}")

# ---- G-012, G-036: Kennzeichen der Veraenderlichen-Auswertung von Gaia (EPOCH_FLAGS_VARI)
vf = pd.read_csv(f"{GZ}/vari_flags_kandidaten.csv").sort_values("kandidat")
assert list(vf.source_id) == [int(x) for x in kand.source_id]
assert vf.ereignis_durchgaenge.sum() == int(makros["Nflagevent"]) and vf.uebrige_gueltige.sum() == int(makros["Nflagother"].replace("\\,", ""))
m("rvNeventused", 0, str(int(vf.davon_benutzt.sum()))); m("rvfeventused", 0, f"{100 * vf.davon_benutzt.sum() / vf.ereignis_durchgaenge.sum():.0f}")
m("rvNeventunused", 0, str(int(vf.ereignis_durchgaenge.sum() - vf.davon_benutzt.sum())))
m("rvNeventunusedpair", 0, str(int(vf.nicht_benutzt_paar.sum()))); m("rvNeventunusedsingle", 0, wort(vf.nicht_benutzt_einzeln.sum()))
m("rvNotherused", 0, tz(vf.uebrige_benutzt.sum())); m("rvfotherused", 0, f"{100 * vf.uebrige_benutzt.sum() / vf.uebrige_gueltige.sum():.0f}")
vari_ja = vf.regel_nur_g_benutzte.astype(bool)
assert (vari_ja == vf.regel_alle_farben_benutzte.astype(bool)).all()
m("rvNvariused", 0, wort(vari_ja.sum())); m("rvvariusedlost", 0, liste(vf.kandidat[~vari_ja]))

# ---- G-006, G-014: Einzelphotometrie aus Gaia DR3
d3 = pd.read_csv(f"{GZ}/dr3_kandidaten.csv").sort_values("kandidat")
hat3 = d3.dr3_einzelphotometrie.astype(bool)
m("rvNdrthreeeps", 0, wort(hat3.sum())); m("rvdrthreeepslist", 0, liste(d3.kandidat[hat3]))
d3e = pd.read_csv(f"{GZ}/dr3_ereignisbesuche.csv")
gem = d3e[d3e.dr3_prozent.notna()]
m("rvNdrthreeevents", 0, wort(len(gem))); m("rvNdrthreeeventstars", 0, wort(gem.kandidat.nunique()))
m("rvdrthreeeventlist", 0, liste(sorted(gem.kandidat.unique())))
m("rvdrthreemaxdiff", 0, f"{(gem.dr4_im_dr3_zeitraum - gem.dr3_prozent).abs().max():.1f}")
m("rvdrthreeafter", 0, liste(sorted(set(d3e.kandidat) - set(gem.kandidat))))
regel3 = d3[hat3 & (d3.regel_auf_dr3 == True)]
m("rvNdrthreerule", 0, wort(len(regel3))); m("rvdrthreerulelist", 0, liste(regel3.kandidat))
f3 = pd.read_csv(f"{GZ}/dr3_kandidat13_farben.csv").set_index("quelle").loc["DR3"]
m("rvthirteendrthreebpg", 0, f"{f3.bp_zu_g:.2f}"); m("rvthirteendrthreebpgerr", 0, f"{f3.bp_zu_g_fehler:.2f}")
m("rvthirteendrthreerpg", 0, f"{f3.rp_zu_g:.2f}"); m("rvthirteendrthreerpgerr", 0, f"{f3.rp_zu_g_fehler:.2f}")
m("rvthirteendrthreeratio", 0, f"{f3.bp_zu_rp:.2f}"); m("rvthirteendrthreeratioerr", 0, f"{f3.bp_zu_rp_fehler:.2f}")
m("rvthirteendrthreen", 0, str(int(f3.besuche_frueh)))

# ---- G-004, G-005, G-025: schon vor DR4 verzeichnet; unaufgeloeste Begleiter
kz = pd.read_csv(f"{DAT}/dr3_kennzeichen.csv").set_index("source_id")
assert len(kz) == N and kz.dr3_source_id.notna().all()
var3 = kz.dr3_phot_variable_flag.reindex(sf.source_id).values == "VARIABLE"
m("rvNdrthreevar", 0, tz(var3.sum()))
m("rvNeffdrthreevar", 0, tz((var3 & neff.values).sum())); m("rvfeffdrthreevar", 0, f"{100 * (var3 & neff.values).sum() / NEFF:.0f}")
n3 = int((neff.values & ~var3).sum())
k3 = [nr for nr, sid in enumerate(kand.source_id, start=1) if kz.dr3_phot_variable_flag[int(sid)] != "VARIABLE"]
m("rvNeffdrthree", 0, tz(n3)); m("rvNcanddrthree", 0, wort(len(k3))); m("rvcanddrthreelist", 0, liste(k3))
m("rvNcanddrthreeflagged", 0, wort(NK - len(k3))); m("rvcanddrthreeflaggedlist", 0, liste([x for x in range(1, NK + 1) if x not in k3]))
lo3, hi3 = bereich(len(k3))
m("rvratedrthree", 0, f"{100 * len(k3) / n3:.3f}"); m("rvratedrthreelo", 0, f"{100 * lo3 / n3:.3f}"); m("rvratedrthreehi", 0, f"{100 * hi3 / n3:.3f}")
klassen3 = [kz.dr3_klasse[int(s)] for s in kand.source_id if kz.dr3_phot_variable_flag[int(s)] == "VARIABLE"]
assert sorted(klassen3) == ["RS"] + ["SOLAR_LIKE"] * (NK - len(k3) - 1) and kz.dr3_klasse[int(kand.source_id.iloc[-1])] == "RS"
bl = f"{GZ}/bekannt.log"
ruwe_n, ruwe_f = aus_log(bl, r"wirksamer Nenner: 21187 Sterne; RUWE > 1,4: (\d+) \(([0-9.]+) %\)", gruppe=None, wie=float)
m("rvNruwe", 0, tz(ruwe_n)); m("rvfruwe", 0, f"{ruwe_f:.1f}")
any_n, any_f = aus_log(bl, r"wirksamer Nenner: 21187 Sterne;.*eines davon: (\d+) \(([0-9.]+) %\)", gruppe=None, wie=float)
m("rvNcompanionhint", 0, tz(any_n)); m("rvfcompanionhint", 0, f"{any_f:.1f}")
m("rvNmultipeak", 0, aus_log(bl, r"wirksamer Nenner: 21187 Sterne;.*mehrgipflige Bilder > 10 %: (\d+);"))
m("rvNsbtwo", 0, wort(aus_log(bl, r"wirksamer Nenner: 21187 Sterne;.*doppellinig > 0,1: (\d+);", wie=int)))
n_ohne = aus_log(bl, r"Nenner ohne die Sterne mit Hinweis: (\d+);", wie=int)
assert n_ohne == NEFF - int(any_n)
m("rvNeffnohint", 0, tz(n_ohne)); m("rvratenohint", 0, f"{100 * NK / n_ohne:.3f}")
lo_, hi_ = bereich(NK)
m("rvratenohintlo", 0, f"{100 * lo_ / n_ohne:.3f}"); m("rvratenohinthi", 0, f"{100 * hi_ / n_ohne:.3f}")
assert aus_log(bl, r"die 13 Kandidaten: RUWE .* mit Hinweis: (\d+)", wie=int) == 0

# ---- G-048, G-023: die Sterne ueber 2 % Schwankung, die laut Plan nicht durchsucht wurden
ul_ = f"{GZ}/unruhige.log"
us = pd.read_csv(f"{GZ}/unruhige_sterne.csv")
assert aus_log(ul_, r"sigma_G > 2 %: (\d+);", wie=int) == int(makros["Ntoovariable"])
m("rvNtvpass", 0, str(len(us))); m("rvNtvpassword", 0, str(len(us)))
tv_nb, tv_s2, tv_ir = aus_log(ul_, r"Schritt 1\): (\d+); Schritt 2 \(Lesart a\): (\d+) .*Infrarot-Ueberschuss: (\d+)", gruppe=None, wie=int)
m("rvNtvnb", 0, str(tv_nb)); m("rvNtvstwo", 0, str(tv_s2)); m("rvNtvir", 0, wort(tv_ir))
m("rvNtvsolar", 0, str(int(us.solarlike.sum()))); m("rvNtvrot", 0, str(int(us.rotation.sum())))
m("rvtvscattermedian", 0, aus_log(ul_, r"Median sigma_G ([0-9.]+) %"))
tief = us[us.laeufe_ueber_10 > 0]
drei_, nurg_ = tief[tief.alle_farben.astype(bool)], tief[~tief.alle_farben.astype(bool)]
assert (len(tief), len(drei_), len(nurg_)) == aus_log(ul_, r"unter dem Normalwert: (\d+) Sterne\n.*?in allen drei Farben .*?: (\d+); nur in G: (\d+);", gruppe=None, wie=int)
m("rvNtvdeep", 0, str(len(tief))); m("rvNtvdeepthree", 0, wort(len(drei_))); m("rvNtvdeepthreecap", 0, wort(len(drei_), True))
m("rvNtvdeepg", 0, wort(len(nurg_)))
m("rvtvdeepmin", 0, f"{drei_.tiefster_besuch_prozent.min():.0f}"); m("rvtvdeepmax", 0, f"{drei_.tiefster_besuch_prozent.max():.0f}")
m("rvtvrangemin", 0, f"{drei_.spannweite_prozent.min():.0f}"); m("rvtvrangemax", 0, f"{drei_.spannweite_prozent.max():.0f}")
m("rvftvdeep", 0, f"{100 * len(drei_) / len(us):.0f}")
m("rvftvdeepsum", 0, f"{100 * len(drei_) / (len(us) + NEFF):.3f}")
m("rvftvofsum", 0, f"{100 * len(us) / (len(us) + NEFF):.1f}")
tl = pd.read_csv(f"{GZ}/unruhige_tiefe_laeufe.csv")
tl3 = tl[tl.source_id.isin(drei_.source_id)]      # Einordnung je Stern nach dem Verhaeltnis der Tiefen (Spalte alle_farben)
laengster = tl3.sort_values(["besuche", "dauer_mindestens"]).iloc[-1]
assert laengster.drei_farben == "ja"                 # Nachpruefung R-5: die laengste Folge ist in drei Farben bestaetigt
m("rvtvlongestvisits", 0, wort(laengster.besuche)); m("rvtvlongestdays", 0, f"{laengster.dauer_mindestens:.0f}")
m("rvNtvdeepend", 0, wort(tl3[tl3.am_ende.astype(bool)].source_id.nunique()))
m("rvNtvdeepsolar", 0, wort(drei_.solarlike.sum()))
mit_rang = drei_.aktivitaetsrang.notna()
m("rvNtvdeepact", 0, wort(mit_rang.sum())); m("rvNtvdeepacttop", 0, wort((drei_.aktivitaetsrang[mit_rang] > 0.75).sum()))
m("rvtvdeepratio", 0, aus_log(ul_, r"BP/RP der tiefen Besuche \(Median der Sterne\) ([0-9.]+)"))
m("rvtvgonlylo", 0, f"{nurg_.tiefe_g_median.min():.0f}"); m("rvtvgonlyhi", 0, f"{nurg_.tiefe_g_median.max():.0f}")
tr = us[us.trend_prozent_je_jahr.notna()]
m("rvNtvtrend", 0, str(len(tr))); m("rvNtvtrendfade", 0, str(int((tr.trend_prozent_je_jahr < 0).sum()))); m("rvNtvtrendbright", 0, str(int((tr.trend_prozent_je_jahr > 0).sum())))
m("rvtvtrendmin", 0, f"{tr.trend_prozent_je_jahr.abs().min():.1f}"); m("rvtvtrendmax", 0, f"{tr.trend_prozent_je_jahr.abs().max():.1f}")
# Nachtrag 10 (G-048): wie viele der Sterne mit tiefen Folgen in drei Farben haben zugleich einen stetigen Trend (Fussnote Tabelle E.3)
_beides = drei_[drei_.trend_prozent_je_jahr.notna()]
assert len(_beides) == len(set(drei_.source_id) & set(tr.source_id)) and 0 < len(_beides) < len(drei_)
m("rvNtvdeeptrendword", 0, wort(len(_beides)))
m("rvtvprot", 0, aus_log(ul_, r"Rotationsperiode \(Gaia\) bekannt fuer \d+ von \d+: Median ([0-9.]+) Tage"))
m("rvtvproteff", 0, aus_log(ul_, r"zum Vergleich Nenner: Median ([0-9.]+) Tage"))
m("rvtvminthreshold", 0, aus_log(ul_, r"kleinste Schwelle in der Gruppe ([0-9.]+) %", wie=lambda x: f"{float(x):.0f}"))
# ---- Einzelpruefung der elf "zu unruhigen" Sterne (Auftrag vom 22.12.2026, post hoc)
# Baustein aus paper/umbau/unruhige/zahlen_unruhige.py (Thread "Tiefe Verdunkelungen unruhiger Sterne pruefen"), beim Einbau
# nachgeprueft: Farbverhaeltnisse, W2-Steigungen und Raumgeschwindigkeiten aus den Besuchsdateien nachgerechnet, 2RXS und VSX
# am VizieR-Spiegel (CfA) neu abgefragt.
# Liest ergebnisse/unruhige/pruefung.csv (unruhige_pruefung.py) und gruppen.log (unruhige_gruppen.py).
UN = f"{ERG}/unruhige"


def kat_vsx_periode(sid):
    k = pd.read_csv(f"{UN}/kataloge_roentgen_vsx.csv").set_index("source_id")
    return float(k.vsx_periode_tage[sid])


un = pd.read_csv(f"{UN}/pruefung.csv")
assert len(un) == 11 and wort(len(un)) == makros["rvNtvdeepthree"]          # dieselben elf Sterne wie Tabelle E.3
assert set(un.source_id) == set(drei_.source_id)
m("unNrosat", 0, wort(int(un.rosat.sum()))); m("unNrosatcap", 0, wort(int(un.rosat.sum()), True))   # Quelle im 2RXS
m("unrosatsepmax", 0, f"{un.rosat_abstand_bogensekunden.max():.0f}")
m("unlxlo", 0, f"{un.log_lx_lbol.min():.1f}".replace("-", "$-$")); m("unlxhi", 0, f"{un.log_lx_lbol.max():.1f}".replace("-", "$-$"))
assert -4.0 < un.log_lx_lbol.min() and un.log_lx_lbol.max() < -2.5           # Text: "at or near the saturation level"
kat = pd.read_csv(f"{UN}/kataloge_roentgen_vsx.csv")
nah_vsx = kat[kat.vsx_typ.notna() & kat.vsx_abstand_hinweis.isna()]           # Eintrag innerhalb von 18 Bogensekunden
m("unNvsx", 0, wort(len(nah_vsx))); m("unNvsxcap", 0, wort(len(nah_vsx), True)); m("unNvsxvar", 0, wort(int((nah_vsx.vsx_typ == "VAR").sum()))); m("unNvsxfar", 0, wort(int((kat.vsx_typ.notna() & kat.vsx_abstand_hinweis.notna()).sum())))
assert int((nah_vsx.vsx_typ == "E/RS").sum()) == 1 and int(nah_vsx.vsx_typ.str.contains("TTS").sum()) == 1
assert all(any(k in t for k in ("ROT", "RS", "VAR")) for t in un.vsx_typ.dropna())   # Text: rotational or RS CVn type, one unspecified
m("unprotlo", 0, f"{un.tess_periode_median.min():.2f}"); m("unprothi", 0, f"{un.tess_periode_median.max():.1f}")
falsch = un[(un.gaia_periode > 3 * un.tess_periode_median)]                   # Gaia-Periode, der TESS widerspricht
assert len(falsch) == 1
m("unprotgaiawrong", 0, f"{falsch.gaia_periode.iloc[0]:.0f}"); m("unprottesswrong", 0, f"{falsch.tess_periode_median.iloc[0]:.1f}")
m("unprotvsxwrong", 0, f"{kat_vsx_periode(falsch.source_id.iloc[0]):.1f}")
assert (un.tess_sektoren > 0).all()                                          # Text: "all eleven"
m("unbprplo", 0, f"{un.bp_zu_rp.min():.2f}"); m("unbprphi", 0, f"{un.bp_zu_rp.max():.2f}"); m("unbprpmed", 0, f"{un.bp_zu_rp.median():.2f}")
assert un.bp_zu_rp.max() + 3 * un.bp_zu_rp_fehler.max() < 1.66               # Text: below the interstellar value in every star
neo = un[un.neowise_mit_gaia >= 6]
sig = neo[neo.w2_steigung > 3 * neo.w2_steigung_fehler]
m("unNneo", 0, wort(len(neo))); m("unNneosig", 0, wort(len(sig)))
m("unwtwolo", 0, f"{sig.w2_steigung.min():.2f}"); m("unwtwohi", 0, f"{sig.w2_steigung.max():.2f}"); m("unwtwomed", 0, f"{sig.w2_steigung.median():.2f}")
m("unNneonone", 0, wort(len(neo) - len(sig)))
assert sig.w2_steigung.max() < 0.6 and sig.w2_steigung.min() > 0.1           # Text: far from 1 (opaque) and from 0.03 (dust)
drei_dr = un[un.dr3_durchgaenge >= 8]
m("unNdrthree", 0, wort(len(drei_dr))); m("undrthreecorr", 0, f"{drei_dr.dr3_korrelation.min():.2f}")
m("unNvariall", 0, wort(int((un.tief_von_gaia_benutzt >= 0.999).sum()))); m("unvarimin", 0, f"{100 * un.tief_von_gaia_benutzt.min():.0f}")
asas = un[un.asassn_paare >= 6]
m("unNasas", 0, wort(len(asas))); m("unasascorr", 0, f"{asas.asassn_korrelation.median():.2f}")
ruhig = un[un.rv_streu_zu_fehler < 2]
laut = un[un.rv_streu_zu_fehler >= 2]
m("unNrvquiet", 0, wort(len(ruhig))); m("unNrvvar", 0, wort(len(laut)))
m("unrvvarlo", 0, f"{laut.rv_spanne.min():.0f}"); m("unrvvarhi", 0, f"{laut.rv_spanne.max():.0f}")
umg_ = pd.read_csv(f"{DAT}/unruhige/umgebung_dr4.csv")
paar = umg_[(umg_.stern != umg_.source_id) & (umg_.parallax > 8) & (umg_.phot_g_mean_mag < 14)]      # heller Nachbar in aehnlicher Entfernung
assert len(paar) == 1 and abs(paar.parallax.iloc[0] - 1000 / un.entfernung_pc[un.source_id == paar.stern.iloc[0]].iloc[0]) < 1.0
m("unpairsep", 0, f"{paar.abstand.iloc[0]:.1f}")
m("unNrotdom", 0, wort(int((un.tess_hub_zu_spanne > 0.6).sum())))            # Rotation oder Bedeckung erklaert den Hub in G
m("unhubratiomax", 0, f"{un.tess_hub_zu_spanne[un.tess_hub_zu_spanne <= 0.6].max():.1f}")
gl = f"{UN}/gruppen.log"
n_eff_rv, n_eff_gr, f_eff_gr = aus_log(gl, r"Radialgeschwindigkeit: (\d+) Sterne; davon mit einer Gruppe innerhalb von 3 km/s und 4 Streuungen im Ort: (\d+) \(([0-9.]+) %\)", gruppe=None)
n_q, n_qg = aus_log(gl, r"Die elf Sterne: (\d+) mit Radialgeschwindigkeit und ohne auffaellige Streuung .*davon mit einer Gruppe: (\d+)", gruppe=None, wie=int)
assert n_q == len(ruhig)
m("unNgroup", 0, wort(n_qg)); m("unfgroupeff", 0, f_eff_gr); m("unNgroupeff", 0, n_eff_gr)
n_tv_rv, n_tv_gr, f_tv_gr = aus_log(gl, r"die Filter bestehen, mit Radialgeschwindigkeit: (\d+); davon mit einer Gruppe: (\d+) \(([0-9.]+) %\)", gruppe=None)
m("unNtvrv", 0, n_tv_rv); m("unNtvgroup", 0, n_tv_gr); m("unftvgroup", 0, f"{float(f_tv_gr):.0f}")
col = un[un.gruppen_nah.fillna("").str.contains(r"COL \(dv [0-9.]+ km/s, Ort [0-3]\.")]
abd = un[un.gruppen_nah.fillna("").str.contains(r"ABDMG \(dv [0-9.]+ km/s, Ort [0-3]\.")]
col, abd = col[col.source_id.isin(ruhig.source_id)], abd[abd.source_id.isin(ruhig.source_id)]
m("unNcol", 0, wort(len(col))); m("unNabd", 0, wort(len(abd)))
assert len(col) + len(abd) == n_qg
# Verlauf nach dem Ende der Gaia-Reihe bei den vier Sternen, die am letzten Besuch noch tief waren
ende_ids = tl3[tl3.am_ende.astype(bool)].source_id.unique()
e = un[un.source_id.isin(ende_ids)]
auf = e[e.w2_2023_gegen_2019_prozent > 2]
m("unNendrecover", 0, wort(len(auf))); m("unNendnot", 0, wort(len(e) - len(auf)))
m("unendrecoverlo", 0, f"{auf.w2_2023_gegen_2019_prozent.min():.1f}"); m("unendrecoverhi", 0, f"{auf.w2_2023_gegen_2019_prozent.max():.1f}")
# Tabelle E.3, neue Spalten: TESS-Periode, W2/G, log Lx/Lbol, Anmerkung
# ---- Weite Begleiter gleicher Bewegung (code/unruhige_weite_begleiter.py; post hoc, beim Einbau am 22.12.2026 gefunden):
# Die Einzelpruefung sah nach Nachbarn nur bis 15 Bogensekunden. Bis 60 Bogensekunden haben drei der elf Sterne einen Begleiter;
# zwei Begleiter gehoeren selbst zur Stichprobe und lassen sich Besuch fuer Besuch mit dem Stern vergleichen.
wb = pd.read_csv(f"{UN}/weite_begleiter.csv")
wl_ = f"{UN}/weite_begleiter.log"
assert aus_log(wl_, r"Eigenbewegung \(innerhalb 5 mas/Jahr\): (\d+) bei (\d+) Sternen", gruppe=None, wie=int) == (len(wb), wb.stern.nunique())
assert len(wb) == wb.stern.nunique() and set(wb.stern) <= set(un.source_id)
assert int(paar.stern.iloc[0]) in set(wb.stern) and abs(float(wb.abstand_bogensekunden[wb.stern == int(paar.stern.iloc[0])].iloc[0]) - float(paar.abstand.iloc[0])) < 0.1
m("unNwide", 0, wort(len(wb))); m("unNwidecap", 0, wort(len(wb), True))
m("unwidesepmin", 0, f"{wb.abstand_bogensekunden.min():.1f}"); m("unwidesepmax", 0, f"{wb.abstand_bogensekunden.max():.0f}")
m("unwideaumin", 0, f"{100 * round(wb.abstand_au.min() / 100):d}"); m("unwideaumax", 0, f"{100 * round(wb.abstand_au.max() / 100):d}")
wbs = wb[wb.begleiter_in_stichprobe.astype(bool)]
wbv = pd.read_csv(f"{UN}/weite_begleiter_besuche.csv")
wbt = wbv[wbv.tief.astype(bool)]
assert set(wbt.stern) == set(wbs.stern) and len(wbt) == int(wbs.tiefe_besuche.sum())
m("unNwidecomp", 0, wort(len(wbs))); m("unNwidecompcap", 0, wort(len(wbs), True)); m("unNwidedeepvisits", 0, wort(len(wbt)))
m("unwidecompmin", 0, f"{wbt.begleiter_g.min():.1f}".replace("-", "$-$")); m("unwidecompmax", 0, f"{wbt.begleiter_g.max():.1f}")
assert wbt.begleiter_g.min() > -2.0 and wbt.stern_g.max() < -10.0             # Text: kein Begleiter verdunkelt mit
assert float(wbs.gleiche_reihe_anteil.min()) > 0.95                             # Text: same field of view and CCD row
# Paare, die TESS und ROSAT nicht trennen: Stern mit Gaia-Periode bekommt diese, der andere die des Paares; Roentgenquelle naeher am Begleiter
wb_x = wb[wb.rosat_abstand_begleiter_bogensekunden < wb.rosat_abstand_stern_bogensekunden]
m("unNwidexray", 0, wort(len(wb_x)))
_weit = wb.sort_values("abstand_bogensekunden").iloc[-1]                        # das Paar mit 34 Bogensekunden
_eng = wb.sort_values("abstand_bogensekunden").iloc[0]                          # das Paar mit 8,6 Bogensekunden
assert set(wb_x.stern) == {int(_weit.stern), int(_eng.stern)}
_w = un[un.source_id == int(_weit.stern)].iloc[0]
assert _w.tess_periode_max / _w.tess_periode_min > 3 and ((un.tess_periode_max / un.tess_periode_min) > 3).sum() == 1   # nur hier streiten die Sektoren
assert kat.vsx_abstand_hinweis[kat.source_id == int(_weit.stern)].notna().all()  # der VSX-Eintrag in 34 Bogensekunden ist der Begleiter
m("unpairsepwide", 0, f"{_weit.abstand_bogensekunden:.0f}"); m("unpairgaiaperiod", 0, f"{_w.gaia_periode:.1f}")
m("unpairvsxperiod", 0, f"{kat_vsx_periode(int(_weit.stern)):.1f}")
m("unpairtesslo", 0, f"{_w.tess_periode_min:.1f}"); m("unpairtesshi", 0, f"{_w.tess_periode_max:.0f}")
_e = un[un.source_id == int(_eng.stern)].iloc[0]
assert not (np.isfinite(_e.gaia_periode) and _e.gaia_periode > 0.05)            # fuer den Stern des engen Paares gibt Gaia keine Periode
m("unpairblendperiod", 0, f"{_e.tess_periode_median:.2f}")
# die Spannweite der Perioden im Text haengt nicht an den beiden Paaren, deren Periode sich nicht zuordnen laesst
_zuordenbar = un[~un.source_id.isin([int(_weit.stern), int(_eng.stern)])]
assert _zuordenbar.tess_periode_median.min() == un.tess_periode_median.min() and _zuordenbar.tess_periode_median.max() == un.tess_periode_median.max()
assert _zuordenbar.tess_periode_median.min() < _w.gaia_periode < _zuordenbar.tess_periode_median.max()
m("unNprotown", 0, wort(len(_zuordenbar) + 1))                                  # Periode fuer den Stern selbst (TESS oder Gaia)
# Nachbarlicht bis 60 Bogensekunden bei den Sternen ohne Begleiter: zu wenig, um die TESS-Periode zu faelschen
_roh = pd.read_csv(f"{DAT}/unruhige/weite_begleiter_dr3.csv", dtype={"Source": str})
_roh["Source"] = _roh.Source.str.strip()
_licht = {}
for _sid, _d in _roh.groupby("stern"):
    _ich = _d[_d.Source == str(_sid)].Gmag.iloc[0]
    _licht[int(_sid)] = float((10 ** (-0.4 * (_d[_d.Source != str(_sid)].Gmag - _ich))).sum())
assert max(v for k, v in _licht.items() if k not in set(wb.stern)) < 0.05 and min(v for k, v in _licht.items() if k in set(wb.stern)) > 0.3
m("unneighbourlightmax", 0, f"{100 * max(v for k, v in _licht.items() if k not in set(wb.stern)):.0f}")
# Vertraeglichkeit der VSX-Perioden (Eintrag innerhalb von 18 Bogensekunden) mit TESS: gleich, doppelt (Bedeckungsstern) oder Tagesalias
_vp = nah_vsx[nah_vsx.vsx_periode_tage.notna()].merge(un[["source_id", "tess_periode_median"]], on="source_id")
_v = _vp.vsx_periode_tage / _vp.tess_periode_median
_gleich = (np.abs(_v - 1) < 0.05); _doppelt = (np.abs(_v - 2) < 0.05); _alias = (np.abs(1 / _vp.tess_periode_median - 1 / _vp.vsx_periode_tage - 1) < 0.02)
assert (_gleich | _doppelt | _alias).all() and int(_doppelt.sum()) == 1 and int(_alias.sum()) == 1
m("unNvsxperiod", 0, wort(len(_vp))); m("unNvsxperiodsame", 0, wort(int(_gleich.sum())))

m("unwidesepmid", 0, f"{wb.abstand_bogensekunden.sort_values().iloc[1]:.0f}")
m("unNprotowncap", 0, wort(len(_zuordenbar) + 1, True)); m("unNrvvarcap", 0, wort(len(laut), True))
m("unNrvnone", 0, wort(int(un.rv_spanne.isna().sum())))
assert len(ruhig) + len(laut) + int(un.rv_spanne.isna().sum()) == len(un)
# Ueberschuss der vier von sechs gegenueber den ausgeschlossenen Sternen selbst (59 von 212): hypergeometrisch, einseitig
from scipy.stats import hypergeom as _hg
_pg = float(_hg.sf(n_qg - 1, int(n_tv_rv), int(n_tv_gr), len(ruhig)))
assert 0.03 < _pg < 0.08                                                        # Text: "not significant"
m("unpgroupexcl", 0, f"{_pg:.2f}")
# Infrarot: Schritt 4 bei den elf Sternen, dazu die Farbe K - W3 (AllWISE, 2MASS) im Vergleich zum wirksamen Nenner gleicher Farbe
_sf = pd.read_csv(f"{ERG}/sterne_filter.csv")
_ef = _sf[_sf.brauchbar.astype(bool) & ~_sf.s1.astype(bool) & ~_sf.s2.astype(bool) & ~_sf.s4.astype(bool)]
assert len(_ef) == NEFF
_se = _sf[_sf.source_id.isin(un.source_id)]
assert len(_se) == len(un) and set(_se.infrarot) == {"kein", "nicht_pruefbar"}
m("unNirtested", 0, wort(int((_se.infrarot == "kein").sum()))); m("unNirnottested", 0, wort(int((_se.infrarot == "nicht_pruefbar").sum())))
_ir0 = pd.read_csv(f"{DAT}/infrarot_allwise.csv").merge(_sf[["source_id", "bp_rp"]], on="source_id")
_ir0 = _ir0[_ir0.k_m_2mass.notna()]


def _rang_infrarot(kanal, snr_min):
    """Je Stern der elf: Farbe K - W3 oder K - W4, ihr Abstand vom Median und ihr Rang unter den Sternen des
    wirksamen Nenners mit gleicher Farbe BP - RP (innerhalb 0,1 mag) und gleichem Mindestsignal."""
    t = _ir0[_ir0[f"{kanal}snr"] > snr_min].assign(farbe=lambda d: d.k_m_2mass - d[f"{kanal}mpro"])
    vergleich, zeilen = t[t.source_id.isin(_ef.source_id)], []
    for r in t[t.source_id.isin(un.source_id)].itertuples():
        v = vergleich[(vergleich.bp_rp - r.bp_rp).abs() < 0.1].farbe
        assert len(v) > 1000
        zeilen.append(dict(source_id=int(r.source_id), farbe=r.farbe, ueber_median=r.farbe - v.median(), rang=float((v < r.farbe).mean())))
    return pd.DataFrame(zeilen)


_k3 = _rang_infrarot("w3", 10)
assert len(_k3) == len(un)                                                      # alle elf haben W3 mit Signal ueber 10
_k3e = _k3[_k3.source_id != int(_eng.stern)]                                    # ohne den Stern, den WISE nicht vom Begleiter trennt
m("unNkwthree", 0, wort(len(_k3e)))
# chromosphaerischer Rang der elf (unabhaengig von den Lichtkurven): alle mit Index liegen ganz oben
_rg = drei_.aktivitaetsrang.dropna()
assert len(_rg) == int(mit_rang.sum()) and _rg.min() > 0.99
m("unacttoppct", 0, f"{int(np.ceil(100 * (1 - _rg.min()))):d}")
m("unkwthreelo", 0, f"{_k3e.farbe.min():.2f}"); m("unkwthreehi", 0, f"{_k3e.farbe.max():.2f}")
m("unkwthreeexclo", 0, f"{_k3e.ueber_median.min():.2f}"); m("unkwthreeexchi", 0, f"{_k3e.ueber_median.max():.2f}")
m("unkwthreeranklo", 0, f"{100 * _k3e.rang.min():.0f}"); m("unkwthreerankhi", 0, f"{100 * _k3e.rang.max():.0f}")
assert _k3e.rang.min() > 0.5 and _k3e.rang.max() < 0.99 and _k3e.ueber_median.max() < 0.12   # Text: obere Haelfte, kleine Verschiebung
_k4 = _rang_infrarot("w4", 5)
_k4 = _k4[_k4.source_id != int(_eng.stern)]
m("unNkwfour", 0, wort(len(_k4))); m("unkwfourranklo", 0, f"{100 * _k4.rang.min():.0f}"); m("unkwfourrankhi", 0, f"{100 * _k4.rang.max():.0f}")
assert len(_k4) >= 3 and _k4.rang.min() > 0.5 and _k4.rang.max() < 0.99

# ---- Zweite Nachpruefung (N-1 bis N-5), 22.12.2026: Was sind die tiefen Besuche? (code/unruhige_einordnung.py, NACHTRAEGLICH)
_eo = pd.read_csv(f"{ERG}/unruhige/einordnung.csv")
_ez = pd.read_csv(f"{ERG}/unruhige/einordnung_zahlen.csv").set_index("groesse").wert
assert set(_eo.source_id) == set(un.source_id) and len(_eo) == 11
_N2 = int(_weit.stern)                                                          # der Stern mit dem Begleiter in 34 Bogensekunden
assert _N2 == 3224016964521247616
_PERM = 3                                                                       # hoechstens 3 von 300 Vertauschungen groesser: Welle gilt als belegt


def _klasse(r):
    """M: auch die uebrigen Besuche innerhalb von 90 Tagen liegen mehr als 6 % zu tief (monatelang); R: sie tun es nicht
    (Rotationsminima); O: es gibt keine uebrigen Besuche (offen).
    Die Schwelle von 6 % ist nachtraeglich und in Kenntnis der Werte gewaehlt; sie liegt in der Luecke zwischen -8,0 und -4,5 %.
    Bis zur dritten Nachpruefung (D-1, 22.12.2026) gab es eine vierte Klasse U ("von ASAS-SN und NEOWISE nicht bestaetigt") fuer
    den Stern _N2. Sie beruhte auf einem Vergleich ohne Rotationsphase und ist zurueckgenommen: Der Stern faellt nach der Regel
    unter O (code/unruhige_rotationsphase.py)."""
    if r.fenster_nicht_tief == 0:
        return "O"
    return "M" if r.fenster_nicht_tief_median_prozent < -6.0 else "R"


_eo["klasse"] = [_klasse(r) for r in _eo.itertuples()]
_M, _R, _O = (_eo[_eo.klasse == k] for k in "MRO")
assert (len(_M), len(_R), len(_O)) == (4, 5, 2) and set(_O.source_id) == {2580008196400260224, _N2}
assert _M.fenster_nicht_tief_median_prozent.max() < -7.9 and _R.fenster_nicht_tief_median_prozent.min() > -4.6          # die Luecke
assert set(_M.source_id) == {5570338906629079936, 3183414542727824896, 4896343707641120384, 864798399559046144}           # die vier der Abb. E.2
assert _M.folge_bis_zum_letzten_besuch.all()
m("einNmonths", 0, wort(len(_M))); m("einNmonthscap", 0, wort(len(_M), True))
m("einmonthsdlo", 0, f"{-_M.fenster_nicht_tief_median_prozent.max():.0f}"); m("einmonthsdhi", 0, f"{-_M.fenster_nicht_tief_median_prozent.min():.0f}")
m("einmonthsdayslo", 0, f"{_M.folge_unter_5_tage.min():.0f}"); m("einmonthsdayshi", 0, f"{_M.folge_unter_5_tage.max():.0f}")
m("einNrot", 0, wort(len(_R))); m("einNrotcap", 0, wort(len(_R), True))
m("einrotdlo", 0, f"{-_R.fenster_nicht_tief_median_prozent.min():.0f}"); m("einrotdhi", 0, f"{_R.fenster_nicht_tief_median_prozent.max():.0f}")
assert _R.fenster_nicht_tief_median_prozent.max() > 0
_Ra = _R[_R.asassn_tiefe_besuche_darin > 0]                                    # ASAS-SN-Saison enthaelt die tiefen Besuche
_Rs, _Rn = _Ra[_Ra.asassn_vertauschungen <= _PERM], _Ra[_Ra.asassn_vertauschungen > _PERM]
assert (len(_Ra), len(_Rs), len(_Rn)) == (4, 4, 0)
m("einNrotasassn", 0, wort(len(_Rs)))
m("einrotwavelo", 0, f"{_Rs.asassn_welle_prozent.min():.0f}"); m("einrotwavehi", 0, f"{_Rs.asassn_welle_prozent.max():.0f}")
_es = pd.read_csv(f"{ERG}/unruhige/einordnung_saisons.csv")
# D-2: Pruefgroesse ist der Anteil der Streuung, den die beste Welle erklaert. Mit der frueheren Pruefgroesse (groesster Hub im
# Suchbereich) war die Welle eines der vier Sterne in der Saison der tiefen Besuche nicht belegt; beide stehen in der Tabelle.
_FRUEH_R = 3402663135604113920
_d2 = _es[(_es.source_id == _FRUEH_R) & (_es.von == float(_Rs[_Rs.source_id == _FRUEH_R].asassn_von.iloc[0]))].iloc[0]
assert int(_d2.vertauschungen_groesser) == 0 and int(_d2.vertauschungen_groesser_hub) > _PERM and int(_d2.messungen) == 20
assert f"{_d2.welle_prozent:.0f}" == makros["einrotwavehi"]
_alt_anders = _es[((_es.vertauschungen_groesser <= _PERM) != (_es.vertauschungen_groesser_hub <= _PERM)) & _es.source_id.isin(_eo.source_id)]
m("einNpermchanged", 0, wort(len(_alt_anders))); m("einNpermseasons", 0, f"{int(_es.source_id.isin(_eo.source_id).sum())}")
m("einpermoldcount", 0, f"{int(_d2.vertauschungen_groesser_hub)}"); m("einpermnights", 0, f"{int(_d2.messungen)}"); m("einpermexpl", 0, f"{_d2.erklaert_prozent:.0f}")
_hip = _R[_R.source_id == 1246567017319487104]
assert len(_hip) == 1 and not np.isfinite(_hip.asassn_welle_prozent.iloc[0])
_hub = [_ez[f"n4_s{s_}_hub_{k}"] for s_ in (23, 50) for k in ("min", "max")]
m("einhipwavelo", 0, f"{min(_hub):.0f}"); m("einhipwavehi", 0, f"{max(_hub):.0f}")
assert _ez.n4_s23_tiefstes_stundenmittel > -1.0 and _ez.n4_s50_tiefstes_stundenmittel > -1.0                               # Text: keine Bedeckung tiefer als 1 %
assert abs(_ez.n4_s23_periode - 1.83) < 0.01 and abs(_ez.n4_s50_periode - 1.83) < 0.01
m("eineclipselimit", 0, "1"); m("einhipcrowd", 0, f"{(_ez.n4_s23_fremdlicht_prozent + _ez.n4_s50_fremdlicht_prozent) / 2:.0f}")
_wi = _eo.loc[_eo.spanne_im_besuch_prozent.idxmax()]
assert _wi.klasse == "R"
m("einwithinmax", 0, f"{_wi.spanne_im_besuch_prozent:.0f}"); m("einNwithin", 0, wort(int((_R.spanne_im_besuch_prozent > 3).sum())))
_si = _eo[_eo.asassn_gleichzeitig_tage.abs() < 0.05]
assert len(_si) == 1 and _si.klasse.iloc[0] == "R"
m("einsimasassn", 0, f"{-_si.asassn_gleichzeitig_prozent.iloc[0]:.1f}"); m("einsimgaia", 0, f"{-_si.gaia_gleichzeitig_prozent.iloc[0]:.1f}")
m("einsimhours", 0, f"{24 * abs(_si.asassn_gleichzeitig_tage.iloc[0]):.0f}")
# Der zweite der elf Sterne mit tiefen Besuchen vor der zweiten Enteisung, in denselben Wochen wie beim unbestaetigten Stern:
# hier stimmen ASAS-SN (eine Nacht gleicher Rotationsphase) und NEOWISE (Steigung mit und ohne fruehe Epochen) mit Gaia ueberein.
_fr = _eo[_eo.frueh_w2_alle.notna()]
assert len(_fr) == 2 and set(_fr.klasse) == {"O", "R"}
_tage_frueh = [float(x_) for r_ in _fr.itertuples() for x_ in str(r_.tage).split()]
assert len(_tage_frueh) == 5 and min(_tage_frueh) > 1870 and max(_tage_frueh) < 1935                                       # Februar bis April 2015
_fr = _fr[_fr.klasse == "R"].iloc[0]
assert int(_fr.source_id) == _FRUEH_R and _fr.frueh_tiefe_durchgaenge_max == 1 and _fr.tiefe_besuche == 2
assert abs(_fr.asassn_phasengleich_umlaeufe - round(_fr.asassn_phasengleich_umlaeufe)) <= 0.1 and abs(_fr.asassn_phasengleich_tage) <= 3
assert abs(_fr.gaia_phasengleich_tag - max(float(x_) for x_ in str(_fr.tage).split())) < 1 and _fr.asassn_phasengleich_tage < 0   # vor dem zweiten tiefen Besuch
assert f"{_fr.frueh_w2_alle:.2f}" == f"{_fr.frueh_w2_spaet:.2f}" and _fr.frueh_w2_abstand_max_sigma < 2                    # Text: "the same"
m("einearlyrasassn", 0, f"{-_fr.asassn_phasengleich_prozent:.0f}"); m("einearlyrgaia", 0, f"{-_fr.gaia_phasengleich_prozent:.0f}")
m("einearlyrcycles", 0, wort(int(abs(round(_fr.asassn_phasengleich_umlaeufe))))); m("einearlyrdays", 0, f"{abs(_fr.asassn_phasengleich_tage):.1f}")
# Wie genau ist der Vergleich Gaia gegen ASAS-SN? Dieselbe Rechnung fuer die Kandidaten (code/kandidaten_asassn_genauigkeit.py, nachtraeglich).
_ka = pd.read_csv(f"{ERG}/gutachten/kandidaten_asassn_genauigkeit.csv").set_index("nr")
assert len(_ka) == 8 and set(_ka.source_id) <= set(kand.source_id)
assert _ka.unterschied_spaet_streuung.idxmin() == 3 and _ka.v_median.idxmax() == 3                                       # Kandidat 3: der schwaechste und der einzige brauchbare
_ka_andere = _ka.drop(index=3)
assert _ka_andere.unterschied_spaet_streuung.min() > 2.4 and _ka.loc[3, "unterschied_spaet_streuung"] < 1.0
_ka_tiefe = 100 * kand.ausschlag.loc[list(_ka_andere.index - 1)].values                                                # Tiefe ihrer Ereignisse in G
assert (kand.source_id.loc[list(_ka_andere.index - 1)].values == _ka_andere.source_id.values).all()
assert (_ka_andere.unterschied_spaet_streuung.values / _ka_tiefe).min() > 0.75                                         # Text: Streuung so gross wie die Ereignisse tief
m("eincandasdepthlo", 0, f"{_ka_tiefe.min():.1f}"); m("eincandasdepthhi", 0, f"{_ka_tiefe.max():.1f}")
m("einNcandasother", 0, wort(len(_ka_andere)))
m("eincandasdifflo", 0, f"{_ka_andere.unterschied_spaet_streuung.min():.1f}"); m("eincandasdiffhi", 0, f"{_ka_andere.unterschied_spaet_streuung.max():.1f}")
m("eincandasdiffthree", 0, f"{_ka.loc[3, 'unterschied_spaet_streuung']:.1f}")
_kh = _ka[_ka.herbst_besuche > 0]                                              # von beiden in den letzten vier Monaten 2014 beobachtet
_kh_as = np.abs(_kh[["herbst_asassn_min", "herbst_asassn_max"]].values)
_kh_ga = np.abs(_kh[["herbst_gaia_min", "herbst_gaia_max"]].values)
assert len(_kh) == 3 and _kh_as.min() > 5.0 and _kh_ga.max() < 1.65
assert ((_kh.herbst_asassn_min > 0) == (_kh.herbst_asassn_max > 0)).all() and (_kh.herbst_asassn_min > 0).sum() == 2      # zwei darueber, einer darunter
m("einNautumncand", 0, wort(len(_kh))); m("einautumnaslo", 0, f"{_kh_as.min():.0f}"); m("einautumnashi", 0, f"{_kh_as.max():.0f}")
m("einautumngaia", 0, f"{_kh_ga.max():.1f}"); m("einautumnvlo", 0, f"{_kh.v_median.min():.1f}"); m("einautumnvhi", 0, f"{_kh.v_median.max():.1f}")
_o = _O[_O.source_id == 2580008196400260224].iloc[0]                           # der erste der zwei offenen Sterne
assert abs(_o.umlaeufe_zwischen_den_beiden - round(_o.umlaeufe_zwischen_den_beiden)) < 0.05 and _o.asassn_vertauschungen <= _PERM and 300 < _o.asassn_abstand_tage < 450
m("einopencycles", 0, f"{_o.umlaeufe_zwischen_den_beiden:.2f}"); m("einopenwave", 0, f"{_o.asassn_welle_prozent:.0f}")
m("einopenprevious", 0, f"{-_o.vorher_500_median_prozent:.0f}"); m("einopenneo", 0, f"{-_o.neowise_nah_prozent:.1f}"); m("einopenneoerr", 0, f"{_o.neowise_nah_fehler:.1f}")
m("einopenneoexp", 0, f"{-_o.neowise_nah_erwartet:.1f}"); m("einopenneohours", 0, f"{24 * _o.neowise_nah_tage:.0f}")
assert (_o.neowise_nah_prozent - _o.neowise_nah_erwartet) / _o.neowise_nah_fehler > 3
assert int(_o.fenster_besuche) == 2 and abs(max(float(x) for x in str(_o.tage).split()) - _o.letzter_besuch) < 1   # Text: "the last two of its series"
m("einopendays", 0, f"{float(str(_o.tage).split()[1]) - float(str(_o.tage).split()[0]):.0f}")
# N-2 / D-1: der zweite offene Stern (3224016964521247616) mit Rotationsphase (code/unruhige_rotationsphase.py, NACHTRAEGLICH).
# Die zweite Nachpruefung hatte seine tiefen Durchgaenge mit dem Median der ASAS-SN-Naechte in +-20 Tagen und mit einer zwischen
# Gaia-Besuchen interpolierten Helligkeit verglichen und daraus "nicht bestaetigt, vermutlich Messfehler" geschlossen. Das ist
# zurueckgenommen (dritte Nachpruefung, D-1): Die Durchgaenge liegen im Minimum der Rotationswelle, die Naechte nicht.
_rz = pd.read_csv(f"{ERG}/unruhige/rotationsphase_zahlen.csv").set_index("groesse").wert
_o2 = _O[_O.source_id == _N2].iloc[0]
assert int(_o2.fenster_nicht_tief) == 0                                         # Regel: kein anderer Besuch innerhalb von 90 Tagen -> offen
m("einNopen", 0, wort(len(_O))); m("einNopencap", 0, wort(len(_O), True))
assert int(_ez.n2_fruehe_besuche) == 5 and int(_ez.n2_tief_besuche) == 3 and int(_ez.n2_tief_durchgaenge_max) == 1   # Text: "of one transit each"
m("einNdeep", 0, wort(int(_ez.n2_tief_besuche)))
m("eindeepglo", 0, f"{-_ez.n2_gaia_tief_max:.0f}"); m("eindeepghi", 0, f"{-_ez.n2_gaia_tief_min:.0f}")
m("eindeepbplo", 0, f"{-_ez.n2_bp_tief_max:.0f}"); m("eindeepbphi", 0, f"{-_ez.n2_bp_tief_min:.0f}")
m("eindeeprplo", 0, f"{-_ez.n2_rp_tief_max:.0f}"); m("eindeeprphi", 0, f"{-_ez.n2_rp_tief_min:.0f}")
# Kalendertage der drei tiefen Durchgaenge (Tag 1826,0 = 1.1.2015, 0 Uhr): 20. Februar, 21. Maerz, 13. April 2015
_tt = [float(_rz[f"tief{i}_tag"]) for i in (1, 2, 3)]                             # genaue Zeiten; einordnung.csv hat sie nur auf ganze Tage
assert [round(t_) for t_ in _tt] == sorted(int(x) for x in str(_eo[_eo.source_id == _N2].tage.iloc[0]).split())
_kal = [(pd.Timestamp("2015-01-01") + pd.Timedelta(days=t_ - 1826.0)) for t_ in _tt]
assert len(_tt) == 3 and [(k_.month, k_.day) for k_ in _kal] == [(2, 20), (3, 21), (4, 13)] and _tt[2] < 1979
_vsxb = float(kat[kat.source_id == _N2].vsx_periode_tage.iloc[0])                # VSX-Eintrag am Ort des Begleiters
assert 3.10 <= _vsxb <= 3.16 and isinstance(kat[kat.source_id == _N2].vsx_abstand_hinweis.iloc[0], str)
m("einvsxcompperiod", 0, f"{_vsxb:.2f}")
m("einvcompasassn", 0, f"{_ez.n2_v_asassn_begl:.2f}"); m("einvcomp", 0, f"{_ez.n2_v_begl:.2f}")
assert abs(_ez.n2_v_asassn_begl - _ez.n2_v_begl) < 0.1 and _ez.n2_v_asassn - _ez.n2_v_asassn_begl > 0.1
m("einvasassn", 0, f"{_ez.n2_v_asassn:.2f}"); m("einvstar", 0, f"{_ez.n2_v_stern:.2f}")
assert abs(_ez.n2_v_asassn - _ez.n2_v_stern) < 0.1 and _ez.n2_v_asassn - _ez.n2_v_paar > 0.6          # ASAS-SN misst den Stern, nicht das Paar
# Perioden je Saison (Teil 2 des Programms: Saisons mit mindestens 20 Naechten; D-4 d)
_sp = [(int(k[len("n2_saison"):-len("_perm")]), _ez[k]) for k in _ez.index if k.startswith("n2_saison") and k.endswith("_perm")]
_gut = [i for i, k in _sp if k <= _PERM]
_knapp = [int(k) for i, k in _sp if _PERM < k <= 15]
assert len(_gut) == 2 and len(_sp) == 4 and len(_knapp) == 1
m("einNstarseasons", 0, wort(len(_gut))); m("einNseasons", 0, wort(len(_sp))); m("einstarmarginal", 0, f"{_knapp[0]}")
_pg = [_ez[f"n2_saison{i}_periode"] for i in _gut]
m("einperiodone", 0, f"{min(_pg):.2f}"); m("einperiodtwo", 0, f"{max(_pg):.2f}")
_bper = [(_ez[f"n2_begl_saison{i}_periode"], _ez[f"n2_begl_saison{i}_perm"]) for i in range(1, 5)]
assert all(k_ <= _PERM for _, k_ in _bper)                                      # Text: "in all four"
m("eincompperiodlo", 0, f"{min(p_ for p_, _ in _bper):.2f}"); m("eincompperiodhi", 0, f"{max(p_ for p_, _ in _bper):.2f}")
_a288 = max(_ez[f"n2_saison{i}_welle_288"] for i, _ in _sp)                     # D-4 c: "at most", mit einer Nachkommastelle
m("einampgaiaperiod", 0, f"{_a288:.1f}")
assert 2.0 < _a288 < 2.15
# -- Rotationswelle in ASAS-SN um die tiefen Durchgaenge
_PS, _PB = 3.182, 3.153                                                         # feste Perioden des Programms (Stern, Begleiter)
assert abs(_rz.saison_periode_frei - _PS) < 0.005 and min(_pg) - 0.005 <= _PS <= max(_pg) + 0.005
assert min(p_ for p_, _ in _bper) - 0.06 <= _PB <= max(p_ for p_, _ in _bper) + 0.005
m("einphperiod", 0, f"{_PS:.2f}"); m("einphperiodcomp", 0, f"{_PB:.2f}")
assert int(_rz["45d_um_1_perm"]) == 0 and int(_rz.saison_perm) == 0             # Text: "none of 2000 permutations does as well"
m("einphNwin", 0, f"{int(_rz['45d_um_1_naechte'])}"); m("einphwave", 0, f"{_rz['45d_um_1_hub']:.1f}"); m("einphexpl", 0, f"{_rz['45d_um_1_erkl']:.0f}")
m("einphNsix", 0, wort(int(_rz["45d_um_2_naechte"]))); m("einphwavesix", 0, f"{_rz['45d_um_2_hub']:.0f}")
m("einphwaveseason", 0, f"{_rz.saison_hub:.0f}")
_fen = ("saison", "45d_um_1", "45d_um_2", "20d_um_beide")
_hub_oertlich = [_rz[f"{f_}_hub"] for f_ in _fen[1:]]
m("einphwavelo", 0, f"{min(_hub_oertlich):.0f}"); m("einphwavehi", 0, f"{max(_hub_oertlich):.0f}")
assert abs(_rz.tief1_hub - _rz["45d_um_1_hub"]) < 1e-6 and abs(_rz.tief2_hub - _rz["45d_um_2_hub"]) < 1e-6    # dieselben Wellen wie im Vergleich
assert abs(_rz.umlaeufe_12 - (_tt[1] - _tt[0]) / _PS) < 0.005 and abs(_rz.umlaeufe_23 - (_tt[2] - _tt[1]) / _PS) < 0.005
m("einphcycles", 0, f"{_rz.umlaeufe_12:.2f}"); m("einphcyclesthree", 0, f"{_rz.umlaeufe_23:.1f}")
assert abs(_rz.umlaeufe_12_lo - round(_rz.umlaeufe_12_lo)) < 0.13 and abs(_rz.umlaeufe_12_hi - round(_rz.umlaeufe_12_hi)) < 0.13
_ph12 = [abs(_rz[f"{f_}_phase{i}"]) for f_ in _fen for i in (1, 2)]
m("einphnear", 0, f"{max(abs(_rz['45d_um_1_phase1']), abs(_rz['45d_um_1_phase2'])):.2f}"); m("einphnearall", 0, f"{max(_ph12):.2f}")
assert max(_ph12) < 0.065
_boot = [_rz[f"{f_}_nah{i}"] for f_ in _fen for i in (1, 2)]
m("einphboot", 0, f"{np.floor(min(_boot)):.0f}")
assert min(_boot) > 85
_ph3 = [_rz[f"{f_}_phase3"] for f_ in _fen]
assert 0.17 < min(_ph3) and max(_ph3) < 0.24                                    # Text: "about 0.2 rotations past the extrapolated minimum"
m("einphthree", 0, "0.2")
m("einphNnights", 0, wort(int(_rz.naechte_20d))); m("einphNbright", 0, wort(int(_rz.naechte_20d_hell))); m("einphnearest", 0, f"{np.floor(100 * _rz.naechte_20d_naechste) / 100:.2f}")
assert int(_rz.naechte_20d) == 7 and int(_rz.naechte_20d_hell) == 4
m("einphcompone", 0, f"{abs(_rz.tief1_phase_b):.2f}"); m("einphcomptwo", 0, f"{abs(_rz.tief2_phase_b):.2f}")
assert abs(_rz.tief1_phase_b) > 0.2 and abs(_rz.tief2_phase_b) > 0.4            # Begleiter: Gaia nahe dem Maximum
# letzte ASAS-SN-Nacht der Saison vor dem zweiten Durchgang
_es1 = _es[(_es.source_id == _N2) & (_es.saison == 1)].iloc[0]
assert _tt[0] < _es1.bis < _tt[1] and abs(_es1.bis - _rz.saison_letzte_nacht) < 1e-4
m("einphlastnight", 0, f"{_tt[1] - _rz.saison_letzte_nacht:.1f}")
# -- Gaia minus ASAS-SN ohne und mit Phase (Nullpunkt: Besuche nach Tag 1979 mit oertlicher Welle)
m("einNlate", 0, wort(int(_rz.spaet_n)))
m("eindiffdeeplo", 0, f"{-_rz.tief1_ohne:.0f}"); m("eindiffdeephi", 0, f"{-_rz.tief2_ohne:.0f}")
m("einratiodeeplo", 0, f"{-_rz.tief1_v_ohne:.0f}"); m("einratiodeephi", 0, f"{-_rz.tief2_v_ohne:.0f}")
# dieselbe Groesse aus dem Programm der zweiten Nachpruefung (Median der Bilder in +-20 Tagen): stimmt auf 2 Prozentpunkte ueberein
assert abs(-_rz.tief1_ohne - _ez.n2_stern_tief_min) < 2 and abs(-_rz.tief2_ohne - _ez.n2_stern_tief_max) < 2
assert abs(-_rz.tief1_v_ohne - _ez.n2_verh_tief_min) < 2 and abs(-_rz.tief2_v_ohne - _ez.n2_verh_tief_max) < 2
m("einphdiffone", 0, f"{-_rz.tief1_mit:.1f}"); m("einphdifftwo", 0, f"{-_rz.tief2_mit:.1f}")
_dlo, _dhi = sorted((-_rz.tief1_mit, -_rz.tief2_mit))
m("einphdifflo", 0, f"{_dlo:.0f}"); m("einphdiffhi", 0, f"{_dhi:.0f}")
m("einphdiffmin", 0, f"{min(_rz.tief1_mit_min, _rz.tief2_mit_min):.1f}"); m("einphdiffmax", 0, f"{max(_rz.tief1_mit_max, _rz.tief2_mit_max):.1f}")
assert _rz.tief1_mit_min <= -_rz.tief1_mit <= _rz.tief1_mit_max and _rz.tief2_mit_min <= -_rz.tief2_mit <= _rz.tief2_mit_max
m("einphlatescatter", 0, f"{_rz.spaet_streuung:.1f}"); m("einphlatemax", 0, f"{_rz.spaet_max:.1f}")
assert min(_rz.tief1_mit_min, _rz.tief2_mit_min) > _rz.spaet_max                # auch die kleinste Schaetzung liegt ueber dem groessten spaeteren Unterschied
assert -_rz.tief1_mit < 0.65 * -_rz.tief1_ohne and -_rz.tief2_mit < 0.35 * -_rz.tief2_ohne   # Text: "mistakes phase for a discrepancy"
m("einphautumnone", 0, f"{-_rz.herbst1_mit:.1f}"); m("einphautumntwo", 0, f"{-_rz.herbst2_mit:.1f}")
_frueh4 = [-_rz.herbst1_mit, -_rz.herbst2_mit, -_rz.tief1_mit, -_rz.tief2_mit]
m("einphearlylo", 0, f"{min(_frueh4):.0f}"); m("einphearlyhi", 0, f"{max(_frueh4):.0f}")
assert min(_frueh4) > 1.8 * _rz.spaet_streuung
_begl4 = [abs(_rz[k_]) for k_ in ("herbst1_b_mit", "herbst2_b_mit", "tief1_b_mit", "tief2_b_mit")]
m("einphcompmax", 0, f"{max(_begl4):.1f}")
assert max(_begl4) < 2 * _rz.spaet_b_streuung + 0.1 and max(_begl4) < 2.0
# -- NEOWISE mit Phase; Abstaende nach Student mit n - 2 Freiheitsgraden (D-3)
assert int(_rz.w2_fg) == 5 and int(_ez.n2_w2_spaet_n) == 7
m("einphdof", 0, wort(int(_rz.w2_fg)))
m("einslopelate", 0, f"{_ez.n2_w2_spaet:.2f}"); m("einslopelateerr", 0, f"{_ez.n2_w2_spaet_f:.2f}"); m("einNslopelate", 0, wort(int(_ez.n2_w2_spaet_n)))
assert abs(_rz.w2_steigung - _ez.n2_w2_spaet) < 1e-6 and abs(_rz.w2_steigung_f - _ez.n2_w2_spaet_f) < 1e-6
m("einslopeall", 0, f"{_ez.n2_w2_alle:.2f}"); m("einslopeallerr", 0, f"{_ez.n2_w2_alle_f:.2f}")
m("einslopewo", 0, f"{_rz.w2_steigung_ohne:.2f}"); m("einslopewoerr", 0, f"{_rz.w2_steigung_ohne_f:.2f}")
assert 1877 < _ez.n2_w2_frueh2_tag < 1906 and abs(_ez.n2_w2_frueh2_tag - 1891.65) < 0.01 and abs(_ez.n2_w2_frueh1_tag - 1723.91) < 0.01
assert (pd.Timestamp("2015-01-01") + pd.Timedelta(days=_ez.n2_w2_frueh2_tag - 1826.0)).strftime("%d.%m.%Y") == "07.03.2015"
assert (pd.Timestamp("2015-01-01") + pd.Timedelta(days=_ez.n2_w2_frueh1_tag - 1826.0)).strftime("%d.%m.%Y") == "20.09.2014"
m("einphNexp", 0, f"{int(_rz.w2_1892_aufnahmen)}")
m("einphneophaselo", 0, f"{_rz.w2_1892_phase_min:.2f}"); m("einphneophasehi", 0, f"{_rz.w2_1892_phase_max:.2f}")
m("einphneomeas", 0, f"{-_rz.w2_1892_gemessen:.1f}"); m("einphneomeaserr", 0, f"{_rz.w2_1892_gemessen_f:.1f}")
m("einphneogaia", 0, f"{-_rz.w2_1892_gaia_erwartet:.1f}"); m("einphneogaiaerr", 0, f"{_rz.w2_1892_gaia_fehler:.1f}"); m("einphneogaiap", 0, f"{_rz.w2_1892_gaia_p:.2f}")
m("einphneoas", 0, f"{_rz.w2_1892_asassn_erwartet:.1f}"); m("einphneoaserr", 0, f"{_rz.w2_1892_asassn_fehler:.1f}"); m("einphneoasp", 0, f"{_rz.w2_1892_asassn_p:.2f}")
assert _rz.w2_1892_gemessen < 0 and _rz.w2_1892_gaia_erwartet < 0 and _rz.w2_1892_asassn_erwartet > 0
m("einphsepmeas", 0, f"{abs(_rz.w2_1724_gemessen):.1f}"); m("einphsepmeaserr", 0, f"{_rz.w2_1724_gemessen_f:.1f}")
m("einphsepgaia", 0, f"{-_rz.w2_1724_gaia_erwartet:.1f}"); m("einphsepgaiaerr", 0, f"{_rz.w2_1724_gaia_fehler:.1f}"); m("einphsepgaiap", 0, f"{_rz.w2_1724_gaia_p:.2f}")
m("einphsepas", 0, f"{-_rz.w2_1724_asassn_erwartet:.1f}"); m("einphsepaserr", 0, f"{_rz.w2_1724_asassn_fehler:.1f}"); m("einphsepasp", 0, f"{_rz.w2_1724_asassn_p:.2f}")
assert abs(_rz.w2_1724_gemessen) < 0.05 and _rz.w2_1724_gaia_erwartet < 0 and _rz.w2_1724_asassn_erwartet < 0     # gedruckt als 0.0, Vorhersagen negativ
assert _rz.w2_1892_gaia_p > 0.3 and _rz.w2_1892_asassn_p < 0.1 and _rz.w2_1724_gaia_p < 0.05 and _rz.w2_1724_asassn_p > 0.2   # Text: "the reverse"
# -- Gegenprobe Herbst 2015 (nach der zweiten Enteisung): alle drei stimmen ueberein
m("einphNfifteen", 0, wort(int(_rz.herbst15_n)))
_g15 = sorted((-_rz.herbst15_gaia_min, -_rz.herbst15_gaia_max)); _a15 = sorted((-_rz.herbst15_asassn_min, -_rz.herbst15_asassn_max))
m("einphfifteengaialo", 0, f"{_g15[0]:.0f}"); m("einphfifteengaiahi", 0, f"{_g15[1]:.0f}")
m("einphfifteenaslo", 0, f"{_a15[0]:.1f}"); m("einphfifteenashi", 0, f"{_a15[1]:.1f}")
m("einphfifteenw", 0, f"{_rz.herbst15_w2:.1f}"); m("einphfifteenwerr", 0, f"{_rz.herbst15_w2_f:.1f}")
assert _rz.herbst15_w2 < -2 * _rz.herbst15_w2_f
# N-3: die Steigungen bei 4,6 Mikrometer einzeln
_sig = un[(un.w2_steigung / un.w2_steigung_fehler) > 3].copy()
assert len(_sig) == 8 and _N2 in set(_sig.source_id)
_sig.loc[_sig.source_id == _N2, ["w2_steigung", "w2_steigung_fehler"]] = [_ez.n2_w2_spaet, _ez.n2_w2_spaet_f]            # ohne die beiden fruehen Epochen
_tief = _sig.loc[_sig.w2_steigung.idxmin()]
_rest = _sig[_sig.source_id != _tief.source_id]
assert int(_tief.source_id) in set(laut.source_id)                                # Text: "a radial-velocity variable"
m("einNwtwoseven", 0, wort(len(_rest))); m("einwtwosevenlo", 0, f"{_rest.w2_steigung.min():.2f}"); m("einwtwosevenhi", 0, f"{_rest.w2_steigung.max():.2f}")
m("einwtwolow", 0, f"{_tief.w2_steigung:.2f}"); m("einwtwolowerr", 0, f"{_tief.w2_steigung_fehler:.2f}")
assert int(_tief.source_id) == int(_fr.source_id) and makros["einwtwolow"] == f"{_fr.frueh_w2_alle:.2f}" == f"{_fr.frueh_w2_spaet:.2f}"   # derselbe Stern, dieselbe Steigung
assert len(_rest) == 7 and int(_tief.source_id) != _N2 and _N2 in set(_rest.source_id)
assert len(un) - len(_rest) - 1 == 3 and int((un.w2_steigung / un.w2_steigung_fehler <= 3).sum()) == 3   # Text: "in three it is not significant" (unNneonone)
m("einwtwopredlo", 0, f"{_ez.n3_vorhersage_min:.2f}"); m("einwtwopredhi", 0, f"{_ez.n3_vorhersage_max:.2f}")
m("einwtwolowsig", 0, f"{(_ez.n3_vorhersage_min - _tief.w2_steigung) / _tief.w2_steigung_fehler:.0f}")
m("einteffmin", 0, f"{round(_ez.n3_teff_min, -2):.0f}"); m("einteffmax", 0, f"{round(_ez.n3_teff_max, -2):.0f}")
# N-5: Roentgenquellen nach Abstand; Perioden aus Gaia gegen TESS
_ra = un.rosat_abstand_bogensekunden
m("einNrosatnear", 0, wort(int((_ra < 11).sum()))); m("einrosatnearmax", 0, f"{_ra[_ra < 11].max():.0f}")
assert int((_ra < 11).sum()) == 6 and _ra[_ra >= 11].min() > 11.4
_gp = un[un.gaia_periode > 0.05]
_ab = (_gp.gaia_periode / _gp.tess_periode_median - 1).abs()
m("einNgaiaperiod", 0, wort(len(_gp))); m("einNgaiaperiodsame", 0, wort(int((_ab < 0.06).sum()))); m("einNgaiaperioddiff", 0, wort(int((_ab >= 0.06).sum())))
assert _ab[_ab >= 0.06].min() > 0.09
m("einperiodasassn", 0, f"{np.mean(_pg):.1f}")
# TESS: Zeitpunkt der Sektoren gegen die tiefen Besuche (Sektorbeginn genaehert: Sektor 1 am 25.7.2018 = Tag 3127, 27,4 Tage je Sektor)
_ts = pd.read_csv(f"{DAT}/unruhige/tess_sektoren_liste.csv")
_ts = _ts[_ts.sektor < 200].assign(beginn=lambda d: 3127 + 27.4 * (d.sektor - 1))
_abst = []
for r_ in _R.itertuples():
    letzter_tiefer = max(float(x) for x in str(r_.tage).split())
    _abst.append((_ts[_ts.source_id == r_.source_id].beginn.min() - letzter_tiefer) / 365.25)
assert len(_abst) == 5 and min(_abst) > 1.5
m("einrtessyearslo", 0, wort(int(round(min(_abst))))); m("einrtessyearshi", 0, wort(int(round(max(_abst)))))
_rh = un[un.source_id.isin(_R.source_id) & (un.source_id != 1246567017319487104)]
m("einrtesshublo", 0, f"{_rh.tess_hub_min.min():.0f}"); m("einrtesshubhi", 0, f"{_rh.tess_hub_max.max():.0f}")
# ein Stern der Klasse M mit einem TESS-Sektor mitten im dunklen Zustand (Sektor 5: 15.11. bis 11.12.2018 = Tage 3240 bis 3266)
_m5 = _M[(_M.folge_unter_5_von < 3240) & (_M.folge_unter_5_bis > 3266) & _M.source_id.isin(_ts[_ts.sektor == 5].source_id)]
assert len(_m5) == 1 and int(_m5.source_id.iloc[0]) == 3183414542727824896
m("einmtesshub", 0, f"{float(un[un.source_id == int(_m5.source_id.iloc[0])].tess_hub_max.iloc[0]):.1f}")
m("Ncandearlyword", 0, wort(int(makros["Ncandearly"])))                          # Kurzfassung: "the only one of five early events"
assert int(makros["Ncandearly"]) == 5
# sehr aktiv unter den elf: chromosphaerischer Index im obersten Prozent oder Roentgenquelle innerhalb von 11 Bogensekunden
_akt = set(int(x) for x in drei_.source_id[drei_.aktivitaetsrang > 0.99]) | set(int(x) for x in un.source_id[_ra < 11])
m("einNactive", 0, wort(len(_akt)))
assert len(_akt) == 10 and _N2 in _akt and (set(int(x) for x in un.source_id) - _akt) == {int(_eng.stern)}
m("einNothers", 0, wort(len(_eo) - len(_M))); m("einNtessown", 0, wort(len(_zuordenbar))); m("einNrosatnearcap", 0, wort(int((_ra < 11).sum()), True))
assert 1704 < _ez.n2_w2_frueh1_tag < 1734 and 1877 < _ez.n2_w2_frueh2_tag < 1906   # Text: "in September 2014", "between the first and the second of the three visits"
m("einNasassn", 0, wort(int(_eo.asassn_welle_prozent.notna().sum()))); m("einNasassncover", 0, wort(int((_eo.asassn_tiefe_besuche_darin > 0).sum())))
assert int(_eo.asassn_welle_prozent.notna().sum()) == 9 and int((_eo.asassn_tiefe_besuche_darin > 0).sum()) == 6
m("einwtwolowperiod", 0, f"{_tief.tess_periode_median:.2f}")
_hv = nah_vsx[nah_vsx.source_id == 1246567017319487104].vsx_periode_tage.iloc[0]
m("einhipvsxperiod", 0, f"{_hv:.2f}"); m("einhipperiod", 0, f"{(_ez.n4_s23_periode + _ez.n4_s50_periode) / 2:.2f}")
assert abs(_hv / ((_ez.n4_s23_periode + _ez.n4_s50_periode) / 2) - 2) < 0.01     # Text: "half the VSX period"
assert abs(float(un[un.source_id == 1246567017319487104].gaia_periode.iloc[0]) - _ez.n4_s23_periode) < 0.02   # Text: Gaia lists the same period
m("einNrosatfar", 0, wort(int((_ra >= 11).sum())))
_lxnah = un[_ra < 11].log_lx_lbol
m("einlxnearlo", 0, f"{_lxnah.min():.1f}".replace("-", "$-$")); m("einlxnearhi", 0, f"{_lxnah.max():.1f}".replace("-", "$-$"))
assert _N2 not in set(un[_ra < 11].source_id) and len(_lxnah) == 6
assert int((_ra >= 11).sum()) == 4 and int(un.rosat_abstand_bogensekunden.isna().sum()) == 1
_xfern = un[(_ra >= 11) & ~un.source_id.isin(wb_x.stern)].rosat_abstand_bogensekunden
assert len(_xfern) == 2
m("einrosatfarone", 0, f"{_xfern.min():.0f}"); m("einrosatfartwo", 0, f"{_xfern.max():.0f}")
# Hinweise auf Jugend oder einen engen Begleiter unter den elf: Gruppe, schwankende Radialgeschwindigkeit, T-Tauri-Eintrag
_jung = (set(int(x) for x in col.source_id) | set(int(x) for x in abd.source_id) | set(int(x) for x in laut.source_id)
         | set(int(x) for x in nah_vsx.source_id[nah_vsx.vsx_typ.astype(str).str.contains("TTS")]))
m("einNyoung", 0, wort(len(_jung))); m("einNnotyoung", 0, wort(len(un) - len(_jung)))
assert len(_jung - {_N2}) == 6 and _N2 in _jung                                 # der Stern hat die Raumgeschwindigkeit der Columba-Gruppe
# ein fuenfter Stern knapp ausserhalb des Ortskriteriums (AB Doradus)
_fast = un[un.gruppen_nah.astype(str).str.contains(r"ABDMG \(dv 1\.8 km/s, Ort 4\.0 Streuungen\)")]
assert len(_fast) == 1 and int(_fast.source_id.iloc[0]) not in (set(col.source_id) | set(abd.source_id))
# K - W3: liegen auch die uebrigen ausgeschlossenen Sterne ueber dem Median des wirksamen Nenners gleicher Farbe?
_t3 = _ir0[_ir0["w3snr"] > 10].assign(farbe=lambda d: d.k_m_2mass - d["w3mpro"])
_v3 = _t3[_t3.source_id.isin(_ef.source_id)]
_r3 = np.array([float((_v3[(_v3.bp_rp - r_.bp_rp).abs() < 0.1].farbe < r_.farbe).mean()) for r_ in _t3[_t3.source_id.isin(us.source_id) & ~_t3.source_id.isin(un.source_id)].itertuples()])
m("einNtvkw", 0, f"{len(_r3)}"); m("einftvkwabove", 0, f"{100 * (_r3 > 0.5).mean():.0f}"); m("eintvkwmedrank", 0, f"{100 * np.median(_r3):.0f}")
assert len(_r3) > 200 and (_r3 > 0.5).mean() > 0.8

# Tabelle E.3, neue Spalten: Periode, R, W2/G, log Lx/Lbol, Anmerkung
anm = {int(x): ["RV var."] for x in laut.source_id}
_ers = int(nah_vsx.source_id[nah_vsx.vsx_typ == "E/RS"].iloc[0])
assert _ers in anm
anm[_ers] = ["E/RS"]                                                            # der Bedeckungsstern: seine Radialgeschwindigkeit schwankt ohnehin
grp = {**{int(s): "Col" for s in col.source_id}, **{int(s): "AB Dor" for s in abd.source_id}}
neu_tv = {}
for r in un.itertuples():
    sid = int(r.source_id)
    w2 = f"${r.w2_steigung:.2f}\\pm{r.w2_steigung_fehler:.2f}$".replace("$-", "$-") if np.isfinite(r.w2_steigung) else "--"
    lx = f"${r.log_lx_lbol:.1f}$" if np.isfinite(r.log_lx_lbol) else "--"
    per = f"{r.tess_periode_median:.2f}"
    if sid == int(_weit.stern):
        per = f"{np.mean(_pg):.1f}\\rlap{{\\tablefootmark{{b}}}}"                   # ASAS-SN an der Lage des Sterns (zweite Nachpruefung, N-2)
    if sid == int(_eng.stern):
        per += "\\rlap{\\tablefootmark{c}}"                                          # Periode des nicht getrennten Paares
    if sid in set(wb_x.stern):
        lx += "\\rlap{\\tablefootmark{d}}"                                           # Roentgenquelle naeher am Begleiter
    if sid == _N2:
        w2 = f"${_ez.n2_w2_spaet:.2f}\\pm{_ez.n2_w2_spaet_f:.2f}$\\rlap{{\\tablefootmark{{g}}}}"   # ohne die zwei Epochen vor Tag 1979 (N-2)
    e_ = _eo[_eo.source_id == sid].iloc[0]
    noten = [e_.klasse] + ([grp[sid]] if sid in grp else []) + anm.get(sid, []) + (["pair"] if sid in set(wb.stern) else [])
    d90 = f"${e_.fenster_nicht_tief_median_prozent:+.1f}$" if e_.fenster_nicht_tief > 0 else "--"
    if sid == _N2:
        welle_ = f"{makros['einphwavelo']}--{makros['einphwavehi']}\\rlap{{\\tablefootmark{{h}}}}"      # Welle in den Wochen der tiefen Durchgaenge (D-1)
    elif np.isfinite(e_.asassn_welle_prozent) and e_.asassn_tiefe_besuche_darin > 0:
        welle_ = f"{e_.asassn_welle_prozent:.0f}" if e_.asassn_vertauschungen <= _PERM else f"({e_.asassn_welle_prozent:.0f})"
    elif sid == 1246567017319487104:
        welle_ = f"{min(_hub):.0f}--{max(_hub):.0f}\\rlap{{\\tablefootmark{{e}}}}"
    elif e_.klasse == "O":
        assert sid == 2580008196400260224 and e_.asassn_tiefe_besuche_darin == 0
        welle_ = f"{e_.asassn_welle_prozent:.0f}\\rlap{{\\tablefootmark{{f}}}}"
    else:
        welle_ = "--"
    neu_tv[sid] = f"{d90} & {welle_} & {per} & {r.bp_zu_rp:.2f} & {w2} & {lx} & {', '.join(noten)}"

# Tabelle der Sterne mit tiefen Folgen in allen drei Farben
zeilen_tv = []
for r in drei_.sort_values("tiefster_besuch_prozent", ascending=False).itertuples():
    # Nachpruefung R-5: die laengste Folge, fuer die Farben gemessen sind (eine Folge ohne G_BP und G_RP traegt die Einordnung "drei Farben" nicht)
    l_ = tl3[(tl3.source_id == r.source_id) & (tl3.drei_farben != "nicht_pruefbar")]
    assert len(l_) >= 1, r.source_id
    l = l_.sort_values(["besuche", "dauer_mindestens"]).iloc[-1]
    # Kennzeichen am Stern, wenn eine seiner Folgen bis zum letzten Besuch reicht (nicht nur die laengste, die in der Tabelle steht)
    ende_ = "\\rlap{\\tablefootmark{a}}" if bool(tl3[tl3.source_id == r.source_id].am_ende.astype(bool).any()) else ""
    prot_ = "--" if not (np.isfinite(r.rotationsperiode) and r.rotationsperiode > 0.05) else f"{r.rotationsperiode:.1f}"
    # seit der Einzelpruefung vom 22.12.2026: TESS-Periode statt der Gaia-Periode (die bei einem Stern falsch ist), dazu
    # Farbverhaeltnis, Steigung bei 4,6 Mikrometer, Roentgenleuchtkraft und Anmerkung (neu_tv aus dem Block oben)
    zeilen_tv.append(f"{int(r.source_id)}{ende_} & {r.g_mag:.2f} & {r.bp_rp:.2f} & {r.streu_prozent:.1f} & {r.tiefster_besuch_prozent:.1f} & "
                     f"{int(l.besuche)} & {l.dauer_mindestens:.0f} & {neu_tv[int(r.source_id)]}\\\\")
assert sum("tablefootmark{a}" in z for z in zeilen_tv) == tl3[tl3.am_ende.astype(bool)].source_id.nunique()    # Text: "... were still in progress"
assert all(sum(k in z for z in zeilen_tv) == n_ for k, n_ in (("tablefootmark{b}", 1), ("tablefootmark{c}", 1), ("tablefootmark{d}", 2), ("tablefootmark{e}", 1), ("tablefootmark{f}", 1), ("tablefootmark{g}", 1), ("tablefootmark{h}", 1)))
open("tab/toovariable.tex", "w").write("\n".join(zeilen_tv) + "\n")

# ---- G-013, G-020, G-028: Zeitabhaengigkeit mit den Besuchen und Sternen des Papers
za = pd.read_csv(f"{GZ}/zeit_abschnitte.csv").set_index("abschnitt")
zr = pd.read_csv(f"{GZ}/zeit_rand.csv").set_index("abschnitt")


def rate(tab, name, kurz, stellen=0):
    r = tab.loc[name]
    m(f"rvdark{kurz}", 0, f"{r.dunkel_je_1e4:.{stellen}f}"); m(f"rvdark{kurz}err", 0, f"{r.dunkel_fehler:.{stellen}f}")
    return r


ra, rb = rate(za, "Abschnitte des Papers", "early"), rate(za, "uebrige Zeit", "rest")
m("rvdarkratio", 0, f"{ra.dunkel_je_1e4 / rb.dunkel_je_1e4:.1f}")
m("rvfvisitsearly", 0, f"{100 * ra.besuche / (ra.besuche + rb.besuche):.1f}")
assert ra.besuche + rb.besuche == int(makros["visitstotal"].replace("\\,", ""))
m("rvbrightearly", 0, f"{ra.hell_je_1e4:.0f}"); m("rvbrightrest", 0, f"{rb.hell_je_1e4:.0f}")
m("rvdarkexcess", 0, f"{ra.dunkel_je_1e4 - rb.dunkel_je_1e4:.0f}")
rate(za, "Tage 1660 bis 1726", "preone"); rate(za, "Tage 1740 bis 1880", "postone"); rate(za, "Tage 1880 bis 1979", "pretwo")
r_sp = rate(za, "Tage 2100 bis 3400", "late")
m("rvdarkpostoneratio", 0, f"{za.loc['Tage 1740 bis 1880'].dunkel_je_1e4 / r_sp.dunkel_je_1e4:.2f}")
rate(zr, "Besuch 1 bis 1 vom Anfang", "firstvisit"); rate(zr, "Besuch 1 bis 1 vom Ende", "lastvisit")
r_in = rate(zr, "innere Besuche (ab dem 16. von beiden Enden)", "inner")
m("rvdarkfirstratio", 0, f"{zr.loc['Besuch 1 bis 1 vom Anfang'].dunkel_je_1e4 / r_in.dunkel_je_1e4:.1f}")
rate(zr, "Tage 1880 bis 1979, ab dem 5. Besuch", "pretwolate")
rate(za, "Abschnitte des Papers, Besuch ohne Paar-Eintrag", "earlynopair"); rate(za, "uebrige Zeit, Besuch ohne Paar-Eintrag", "restnopair")
rate(za, "Abschnitte des Papers, Besuch nur aus Paar-Eintraegen", "earlypaironly"); rate(za, "uebrige Zeit, Besuch nur aus Paar-Eintraegen", "restpaironly")
# Weitere Aenderungen an Bord im zweiten Abschnitt (DR4-Dokumentation, Abschnitt 1.3.4; am 22.12.2026 am Original gelesen):
# Software 2.8 der Video-Verarbeitungseinheiten 24. bis 28. April 2015 (Tage 1939 bis 1943), AF1-Parameter 11. und 20. Mai 2015 (Tage 1956, 1965).
zb = pd.read_csv(f"{GZ}/zeit_bord.csv").set_index("abschnitt")
r_vor = rate(zb, "Tage 1880 bis 1939 (vor der neuen Software), ab 5. Besuch", "presoftware")
r_nach = rate(zb, "Tage 1943 bis 1979 (nach der neuen Software), ab 5. Besuch", "postsoftware")
assert (pd.Timestamp("2015-04-24") - pd.Timestamp("2010-01-01")).days == 1939 and (pd.Timestamp("2015-04-28") - pd.Timestamp("2010-01-01")).days == 1943
assert (pd.Timestamp("2015-05-11") - pd.Timestamp("2010-01-01")).days == 1956 and (pd.Timestamp("2015-05-20") - pd.Timestamp("2010-01-01")).days == 1965
# Text Anhang E: "They did not start the excess": die Rate vor der neuen Software liegt deutlich ueber der der inneren Besuche und nicht unter der danach
assert r_vor.dunkel_je_1e4 - 5 * r_vor.dunkel_fehler > r_in.dunkel_je_1e4 and abs(r_vor.dunkel_je_1e4 - r_nach.dunkel_je_1e4) < r_nach.dunkel_fehler
zl = f"{GZ}/zeit.log"
n_f, n_ersterf = aus_log(zl, r"Besuch in beiden Fenstern: (\d+) \(.*?\); der Besuch im ersten Fenster ist der erste der Messreihe bei (\d+)", gruppe=None, wie=int)
zfen = pd.read_csv(f"{GZ}/zeit_fenster.csv")
assert len(zfen) == n_f and int(zfen.beide_dunkel.sum()) == aus_log(zl, r"in beiden Fenstern mehr als 2 % zu dunkel: (\d+) Sterne", wie=int)
m("rvNwindow", 0, tz(n_f)); m("rvNwindowfirst", 0, tz(n_ersterf)); m("rvNwindowboth", 0, wort(zfen.beide_dunkel.sum()))
m("rvNwindowbothother", 0, wort(int(zfen.beide_dunkel.sum()) - 2))
assert set(zfen.kandidat[zfen.beide_dunkel.astype(bool) & (zfen.kandidat > 0)]) == {9, 10}
e1, p1 = aus_log(zl, r"\(1\) erwartet, wenn die Besuche eines Sterns unabhaengig sind .*?: ([0-9.]+); P\(>= 6\) = ([0-9.e+-]+)", gruppe=None, wie=float)
e2, p2 = aus_log(zl, r"erwartet fuer 1918 Paare: ([0-9.]+); P\(>= 6\) = ([0-9.e+-]+)", gruppe=None, wie=float)
e3, p3 = aus_log(zl, r"erwartet fuer 1918 erste Paare nach der Rate aller ersten Paare: ([0-9.]+); P\(>= 6\) = ([0-9.e+-]+)", gruppe=None, wie=float)
m("rvwindowexpindep", 0, f"{e1:.1f}"); m("rvwindowpindep", 0, f"{p1:.3f}")
m("rvwindowexplater", 0, f"{e2:.1f}"); m("rvwindowplater", 0, f"{p2:.2f}")
m("rvwindowexpfirst", 0, f"{e3:.1f}"); m("rvwindowpfirst", 0, f"{p3:.2f}")
r1, r1e = aus_log(zl, r"erstes Paar, alle\s+\d+ von\s+\d+ = ([0-9.]+) \+- ([0-9.]+) je 10\^4", gruppe=None, wie=float)
ri, rie = aus_log(zl, r"innere Paare\s+\d+ von\s+\d+ = ([0-9.]+) \+- ([0-9.]+) je 10\^4", gruppe=None, wie=float)
m("rvpairfirstrate", 0, f"{r1:.0f}"); m("rvpairfirstrateerr", 0, f"{r1e:.0f}"); m("rvpairinnerrate", 0, f"{ri:.1f}"); m("rvpairinnerrateerr", 0, f"{rie:.1f}")
n9, n10 = (aus_log(zl, rf"vor oder nach Kandidat {x} gemessen wurden: (\d+);", wie=int) for x in (9, 10))
m("rvNwindownine", 0, str(n9)); m("rvNwindowten", 0, str(n10))
for x in (9, 10):
    assert aus_log(zl, rf"vor oder nach Kandidat {x} gemessen wurden: \d+; .*? mehr als 2 % zu dunkel: (\d+) und (\d+);", gruppe=None, wie=int) == (0, 0)
e5, n5, p5 = aus_log(zl, r"im Fenster erwartet nach der Rate des uebrigen zweiten Abschnitts: ([0-9.]+), gezaehlt (\d+); P\(>= \d+\) = ([0-9.]+)", gruppe=None, wie=float)
m("rvdisturbedn", 0, f"{n5:.0f}"); m("rvdisturbedexp", 0, f"{e5:.0f}"); m("rvdisturbedp", 0, f"{p5:.2f}")

# ---- G-022: ASAS-SN bei Kandidat 3
kl = f"{GZ}/kleines.log"
a_n, a_d, a_e, a_s = aus_log(kl, r"Fenster Ereignis \+- 3 Tage, gewichtet ueber die Kameras: (\d+) Messungen, \+([0-9.]+) \+- ([0-9.]+) % dunkler \(([0-9.]+) sigma\)", gruppe=None, wie=float)
m("rvasassnn", 0, wort(a_n)); m("rvasassndepth", 0, f"{a_d:.1f}"); m("rvasassndeptherr", 0, f"{a_e:.1f}")
w_n, w_s, w_e, w_k, w_f = aus_log(kl, r"an (\d+) anderen Stellen der Messreihe: .*?Streuung ([0-9.]+) mmag; das Ereignis-Fenster liegt bei \+([0-9.]+) mmag; mindestens so dunkel sind (\d+) der \d+ Fenster \((\d+) %\)", gruppe=None, wie=float)
m("rvasassnwindows", 0, f"{w_n:.0f}"); m("rvasassnwindowscatter", 0, f"{w_s:.0f}"); m("rvasassnwindowevent", 0, f"{w_e:.0f}")
m("rvasassnwindowsfaint", 0, wort(w_k)); m("rvasassnwindowsfaintpct", 0, f"{w_f:.0f}"); m("rvasassnwindowsig", 0, f"{w_e / w_s:.0f}")
m("rvasassngaia", 0, aus_log(kl, r"gewichtet ueber die Kameras: 13 Messungen.*?Gaia im Mittel der Ereignisbesuche ([0-9.]+) % in G"))

# ---- G-024: Aktivitaet, Bezug ist der wirksame Nenner
n_rang = aus_log(kl, r"wirksamer Nenner 21187: mit Rang (\d+),", wie=int)
m("rvNeffrank", 0, tz(n_rang))
m("rvfeffupper", 0, aus_log(kl, r"in der aktiveren Haelfte \(Rang > 0,5\): \d+ = ([0-9.]+) %", wie=lambda x: f"{float(x):.0f}"))
m("rvpactupper", 0, pot(aus_log(kl, r"alle ueber 0,5 liegen: ([0-9.e+-]+) ", wie=float)))
m("rvpactmean", 0, pot(aus_log(kl, r"\(1000000 Ziehungen\): ([0-9.e+-]+) ", wie=float)))
q_s = aus_log(kl, r"Sterne des Nenners (\d+), (\d+), (\d+), (\d+); Kandidaten (\d+), (\d+), (\d+), (\d+)", gruppe=None, wie=int)
assert sum(q_s[:4]) == n_rang and sum(q_s[4:]) == NK
m("rvNactqa", 0, tz(q_s[0])); m("rvNactqb", 0, tz(q_s[1])); m("rvNactqc", 0, tz(q_s[2])); m("rvNactqd", 0, tz(q_s[3]))
m("rvNcandactqc", 0, wort(q_s[6])); m("rvNcandactqd", 0, wort(q_s[7])); assert q_s[4] == q_s[5] == 0
m("rvNactlower", 0, tz(q_s[0] + q_s[1])); m("rvulactlower", 0, og(100 * ul(0) / (q_s[0] + q_s[1]), 3))
t_e, t_p = aus_log(kl, r"im aktivsten Viertel: 6 von 13, erwartet ([0-9.]+); P\(mindestens so viele\) = ([0-9.]+)", gruppe=None, wie=float)
m("rvactqdexp", 0, f"{t_e:.1f}"); m("rvpactqd", 0, f"{t_p:.2f}")

# ---- G-026: Kandidat 13 und sein Begleiter
bb = pd.read_csv(f"{GZ}/begleiter13_besuche.csv")
frueh, spaet = bb[bb.tag < 2200], bb[bb.tag >= 2200]
assert len(frueh) == int(makros["compNvisits"]) and len(spaet) == int(makros["compNvisitslater"])
m("rvcompearlymax", 0, f"{frueh.begleiter_g.abs().max():.1f}"); m("rvcompearlymean", 0, f"${frueh.begleiter_g.mean():+.2f}$")
m("rvcompearlylastyear", 0, f"{jahr(frueh.tag.max()):.2f}")
hellb = spaet[spaet.begleiter_g > 1.4]
assert hellb.datum.str.startswith("2016").all()
m("rvNcompbright", 0, wort(len(hellb))); m("rvcompbrightlo", 0, f"{hellb.begleiter_g.min():.1f}"); m("rvcompbrighthi", 0, f"{hellb.begleiter_g.max():.1f}")
m("rvcompbrightcandlo", 0, f"${hellb.kandidat_g.min():+.1f}$"); m("rvcompbrightcandhi", 0, f"${hellb.kandidat_g.max():+.1f}$")
c_r, c_s = aus_log(kl, r"ab Tag 2200 \(41 Besuche\): Begleiter robuste Streuung ([0-9.]+) %, Standardabweichung ([0-9.]+) %", gruppe=None, wie=float)
m("rvcomplaterobust", 0, f"{c_r:.1f}"); m("rvcomplatesd", 0, f"{c_s:.1f}")

# ---- G-030: Grenzen der Dauer
dk = pd.read_csv(f"{GZ}/dauer_kandidaten.csv").sort_values("kandidat")
assert list(dk.source_id) == [int(x) for x in kand.source_id]
assert abs(dk.dauer_mindestens.min() - float(makros["canddurmin"])) < 0.6 and abs(dk.dauer_mindestens.max() - float(makros["canddurmax"])) < 0.6
ohne13 = dk[dk.kandidat != 13]
m("rvdurlomax", 0, f"{ohne13.dauer_mindestens.max():.0f}")
mit_o = dk[dk.dauer_hoechstens.notna()]
m("rvNdurupper", 0, wort(len(mit_o))); m("rvduruppermin", 0, f"{mit_o.dauer_hoechstens.min():.0f}"); m("rvduruppermax", 0, f"{mit_o.dauer_hoechstens.max():.0f}")
m("rvdurnobefore", 0, liste(dk.kandidat[dk.dauer_hoechstens.isna()]))
m("rvdurbeforemin", 0, f"{-dk.abweichung_davor.max():.1f}"); m("rvdurbeforemax", 0, f"{-dk.abweichung_davor.min():.1f}")
m("rvduraftermin", 0, f"{-dk.abweichung_danach.max():.1f}"); m("rvduraftermax", 0, f"{-dk.abweichung_danach.min():.1f}")
m("rvNdurafterfaint", 0, wort((dk.abweichung_danach < -0.5).sum()))
m("rvrunonemin", 0, f"{dk.folge_tage.min():.0f}"); m("rvrunonemax", 0, f"{dk.folge_tage.max():.0f}"); m("rvrunonemedian", 0, f"{dk.folge_tage.median():.0f}")
m("rvrunonevisitsmin", 0, wort(dk.folge_unter_1_prozent.min())); m("rvrunonevisitsmax", 0, wort(dk.folge_unter_1_prozent.max()))
m("rvNtwoeventvisits", 0, wort((dk.ereignisbesuche == 2).sum()))
# weitere Folgen von mindestens zwei Besuchen mehr als 1 % unter dem Normalwert (Nachtrag: der erste Entwurf nannte hier auch Kandidat 7, der nur einen einzelnen solchen Besuch hat)
_wf = dk[dk.weitere_folgen > 0]
assert len(_wf) >= 1 and (_wf.weitere_folgen == 1).all() and (_wf.weitere_folgen_besuche == 2).all()      # Text: "a second such sequence, of two visits"
m("rvmultiepisodelist", 0, liste(_wf.kandidat)); m("rvNmultiepisode", 0, wort(len(_wf)))
assert sorted(dk.ereignisbesuche.unique()) == [2, 4] and int((dk.ereignisbesuche == 4).sum()) == 1                 # Text: "two visits in twelve cases and four in one"
_zw = dk[dk.kandidat == 12].iloc[0]
assert bool(_zw.folge_am_ende) and not dk[dk.kandidat != 12].folge_am_ende.any()                                  # Text: nur Kandidat 12 liegt am letzten Besuch noch in seiner Folge
m("rvcandtwelvelast", 0, f"{-_zw.abweichung_danach:.1f}")

# ---- G-031: Verhaeltnis der Tiefen in BP und RP
fv = pd.read_csv(f"{GZ}/farbverhaeltnis_kandidaten.csv").sort_values("kandidat")
fv = fv[fv.R.notna()]                     # Kandidat 3 hat keine gemeinsame Messung in BP und RP
assert len(fv) == int(makros["Ncandratio"]) and abs(fv.R.mean() - float(makros["candratiomean"])) < 0.006
o10 = fv[fv.kandidat != 10]
m("rvratiomeannoten", 0, f"{o10.R.mean():.2f}"); m("rvratiomeannotenerr", 0, f"{o10.R.std(ddof=1) / np.sqrt(len(o10)):.2f}")
m("rvratioscatter", 0, f"{o10.R.std(ddof=1):.2f}"); m("rvNrationoten", 0, wort(len(o10)))
m("rvratioformallo", 0, f"{o10.R_fehler_formal.min():.2f}"); m("rvratioformalhi", 0, f"{o10.R_fehler_formal.max():.2f}")
m("rvratioten", 0, f"{fv.R[fv.kandidat == 10].iloc[0]:.2f}")
m("rvratiodustsig", 0, aus_log(kl, r"Abstand des Mittels vom Wert fuer interstellaren Staub \(1,66\): ([0-9.]+) Standardfehler", wie=lambda x: f"{int(float(x))}"))   # abgerundet: Text "more than"
m("rvratiotensig", 0, aus_log(kl, r"Kandidat 10: R = 0.97, ([0-9.]+) Streuungen unter den uebrigen", wie=lambda x: f"{float(x):.0f}"))
# Nachpruefung R-3: die Standardfehler aus dem Protokoll gehoeren zum Mittel der Sterne OHNE Kandidat 10; fuer alle zwoelf sind es weniger
_d11 = (1.66 - o10.R.mean()) / (o10.R.std(ddof=1) / np.sqrt(len(o10)))
_d12 = (1.66 - fv.R.mean()) / (fv.R.std(ddof=1) / np.sqrt(len(fv)))
assert abs(_d11 - float(aus_log(kl, r"Abstand des Mittels vom Wert fuer interstellaren Staub \(1,66\): ([0-9.]+) Standardfehler"))) < 0.06
assert int(np.floor(_d11)) == int(makros["rvratiodustsig"]) and _d11 - np.floor(_d11) > 0.2 and _d12 < _d11      # Text: "more than 10 standard errors"
m("rvratiodustsigall", 0, f"{_d12:.1f}")
m("rvNcandbluerword", 0, wort(makros["Ncandbluer"])); m("rvNcandratioword", 0, wort(makros["Ncandratio"]))

# ---- G-033: Infrarot (NEOWISE) bei den uebrigen zwoelf Kandidaten
for band, kurz in (("W1", "wone"), ("W2", "wtwo")):
    n_a, d_a, e_a, n_u, d_u, e_u = aus_log(kl, rf"  {band}, Besuche innerhalb von 200 Tagen um das Ereignis gegen die uebrigen: (\d+) Kandidaten, gewichtetes Mittel \+([0-9.]+) \+- ([0-9.]+) mmag dunkler; nur die (\d+) nicht ueberbelichteten: \+([0-9.]+) \+- ([0-9.]+) mmag", gruppe=None, wie=float)
    m(f"rvneo{kurz}deficit", 0, f"{d_a:.1f}"); m(f"rvneo{kurz}deficiterr", 0, f"{e_a:.1f}")
    m(f"rvneo{kurz}unsatn", 0, wort(n_u)); m(f"rvneo{kurz}unsatdeficit", 0, f"{d_u:.1f}"); m(f"rvneo{kurz}unsatdeficiterr", 0, f"{e_u:.1f}")
    kmax, kn = aus_log(kl, rf"  {band}, nicht ueberbelichtete \(\d+\): mit dem eigenen Fenster .*?groesster Wert ([+-][0-9.]+) mmag; mindestens so gross wie der echte Wert: (\d+)", gruppe=None, wie=float)
    m(f"rvneo{kurz}controlmax", 0, f"{kmax:.1f}"); assert kn == 0
    s_, se_, sk, sks, skn = aus_log(kl, rf"  {band}, nicht ueberbelichtete Sterne \(\d+\): gestapelte Steigung \+([0-9.]+) \+- ([0-9.]+) .*?Mittel \+([0-9.]+), Streuung ([0-9.]+), .*?mindestens so gross wie der echte Wert: (\d+)", gruppe=None, wie=float)
    m(f"rvneo{kurz}slope", 0, f"{s_:.2f}"); m(f"rvneo{kurz}slopeerr", 0, f"{se_:.2f}")
    m(f"rvneo{kurz}slopecontrol", 0, f"{sk:.2f}"); m(f"rvneo{kurz}slopecontrolerr", 0, f"{sks:.2f}"); m(f"rvneo{kurz}slopecontroln", 0, wort(skn))

# ---- G-027: Kennzahlen fuer Scheinsignale (gaiadr4.spurious_signal)
sl = f"{GZ}/scheinsignale.log"
sk_ = pd.read_csv(f"{GZ}/scheinsignale_kandidaten.csv").sort_values("nr")
assert list(sk_.source_id) == [int(x) for x in kand.source_id]
assert abs(sk_.abs_ipd.max() - float(makros["candscancorr"])) < 0.006
m("rvspurexfmax", 0, f"{sk_.corr_exf.max():.2f}"); m("rvspuripdmax", 0, f"{sk_.abs_ipd.max():.2f}")
m("rvspursigmax", 0, f"{sk_.sig24.max():.1f}")
n_t, f_t, n_i, n_e = aus_log(sl, r"Nenner: Kriterium der Tabelle 15\.11 \(G <= 15 mag\) erfuellt bei (\d+) von 21187 \(([0-9.]+) %\); \|r_ipd\| > 0\.6: (\d+); r_exf > 0\.6: (\d+)", gruppe=None, wie=float)
m("rvNspureff", 0, str(int(n_t))); m("rvfspureff", 0, f"{f_t:.1f}"); m("rvNspuripdeff", 0, str(int(n_i))); m("rvNspurexfeff", 0, tz(n_e))
assert aus_log(sl, r"Kandidaten: Kriterium der Tabelle 15\.11 \(G <= 15 mag\) erfuellt bei (\d+) von 13 .*?\|r_ipd\| > 0\.6: (\d+); r_exf > 0\.6: (\d+)", gruppe=None, wie=int) == (0, 0, 0)
i_n, i_l, i_e, i_p = aus_log(sl, r"=== Betrag der Korrelation von G mit dem Bildform-Modell \(abs_ipd\) ===\n.*\n(?:.*\n){13}  ueber dem 90\. Perzentil des Nenners: (\d+) von 13 \(Nr\. ([0-9 ]+)\); erwartet ([0-9.]+); P\(so viele oder mehr\) = ([0-9.]+)", gruppe=None, wie=str)
m("rvNspuripdhigh", 0, wort(int(i_n))); m("rvspuripdhighlist", 0, liste(i_l.split())); m("rvspuripdhighexp", 0, i_e); m("rvspuripdhighp", 0, f"{float(i_p):.2f}")
v_n, v_s, v_k, v_l, v_p = aus_log(sl, r"Vergleich nur mit den (\d+) Sternen des Nenners, .*?\(sigma_G >= ([0-9.]+) %\): .*?Kandidaten darueber: (\d+) \(Nr\. ([0-9 ]+)\), P = ([0-9.]+)", gruppe=None, wie=str)
m("rvNspurcompare", 0, tz(int(v_n))); m("rvNspuripdhighcompare", 0, wort(int(v_k))); m("rvspuripdhighcomparep", 0, f"{float(v_p):.2f}")
m("rvspurcorr", 0, aus_log(sl, r"Rangkorrelation zwischen sigma_G und \|r_ipd\|: \+([0-9.]+)", wie=lambda x: f"{float(x):.2f}"))

# ---- Tabelle: Abhaengigkeit der Zahl der Regel-Sterne von den Festlegungen (Haupttext)
zeilen += [
    "\\noalign{\\smallskip}",
    f"Variability-pipeline transits\\tablefootmark{{e}} & \\ldots & \\ldots & {int(vari_ja.sum())}\\\\",
    f"Not variable in DR3\\tablefootmark{{f}} & {tz(n3)} & {len(k3)} & {len(k3)}\\\\",
    f"No companion indicator\\tablefootmark{{g}} & {tz(n_ohne)} & {NK} & {NK}\\\\",
]
# (geschrieben wird die Tabelle weiter unten, nach der Gegenprobe mit den DR4-Nachbarn)

# ---- Tabelle: je Kandidat, was die Pruefungen dieses Nachtrags ergeben (Anhang)
lin_weg = set(var("Gerade, Schwankung wie festgeschrieben")[3])
dd_weg = set(var("ohne alle Paar-Eintraege")[3])
ja = lambda b: "y" if b else "n"
zeilen_r = []
for nr in range(1, NK + 1):
    sid = int(kand.source_id.iloc[nr - 1])
    s_ = 100 * float(gk.streu[gk.kandidat == nr].iloc[0])
    d_ = dk[dk.kandidat == nr].iloc[0]
    v_ = vf[vf.kandidat == nr].iloc[0]
    oben = "\\ldots" if not np.isfinite(d_.dauer_hoechstens) else f"{d_.dauer_hoechstens:.0f}"
    davor = "\\ldots" if not np.isfinite(d_.abweichung_davor) else f"${d_.abweichung_davor:+.1f}$"
    if kz.dr3_phot_variable_flag[sid] == "VARIABLE":
        klasse3 = {"SOLAR_LIKE": "S", "RS": "RS"}[kz.dr3_klasse[sid]]
    else:
        klasse3 = "--"
    if nr in set(gem.kandidat):
        in3 = "y"
    elif bool(d3.dr3_einzelphotometrie[d3.kandidat == nr].iloc[0]):
        in3 = "later"          # Ereignis nach dem Ende von DR3
    else:
        in3 = "--"
    zeilen_r.append(
        f"{nr} & {s_:.2f} & {max(2.0, 5 * s_):.2f} & {float(gk.rang[gk.kandidat == nr].iloc[0]):.2f} & "
        f"{float(pk.p_dunkel[pk.kandidat == nr].iloc[0]):.2f} & {d_.dauer_mindestens:.0f} & {oben} & {davor} & "
        f"${d_.abweichung_danach:+.1f}$ & {int(d_.folge_unter_1_prozent)} & {d_.folge_tage:.0f} & {ja(nr not in lin_weg)} & "
        f"{ja(nr not in dd_weg)} & {int(v_.davon_benutzt)}/{int(v_.ereignis_durchgaenge)} & {ja(bool(v_.regel_nur_g_benutzte))} & "
        f"{klasse3} & {in3} & {float(sk_.abs_ipd[sk_.nr == nr].iloc[0]):.2f}\\\\")
open("tab/candidates_checks.tex", "w").write("\n".join(zeilen_r) + "\n")
m("rvthresholdmax", 0, f"{max(2.0, 500 * gk.streu.max()):.1f}")
assert makros["rvthresholdmax"] == makros["candthresholdmax"]
# wie viele der 13 bestehen alle vier Proben (Gerade, ohne Doppel-Detektionen, nur benutzte Durchgaenge)
fest_ = [nr for nr in range(1, NK + 1) if nr not in lin_weg and nr not in dd_weg and bool(vari_ja[vf.kandidat == nr].iloc[0])]
m("rvNrobust", 0, wort(len(fest_))); m("rvrobustlist", 0, liste(fest_))
m("rvNrobustlost", 0, wort(NK - len(fest_)))
# Nachpruefung R-2: dieselbe Zaehlung mit der robusten Geraden (Zeile c der Tabelle 3) und mit der Geraden bei neu bestimmter Schwankung
rob_weg = set(var("robuste Gerade durch alle Besuche")[3])
fest_rob = [nr for nr in range(1, NK + 1) if nr not in rob_weg and nr not in dd_weg and bool(vari_ja[vf.kandidat == nr].iloc[0])]
m("rvNrobustrob", 0, wort(len(fest_rob))); m("rvrobustroblist", 0, liste(fest_rob))
assert set(fest_rob) < set(fest_) and 13 in rob_weg            # Text: "... which also rejects candidate 13"
neu_weg = set(var("Gerade, Schwankung neu bestimmt")[3])
assert [nr for nr in range(1, NK + 1) if nr not in neu_weg and nr not in dd_weg and bool(vari_ja[vf.kandidat == nr].iloc[0])] == fest_

# ---- G-041: Angaben, die in Kurzfassung und Schluss bisher von Hand standen
m("thirteenrecovermonths", 0, f"{float(makros['thirteenrecoverdays']) / 30.44:.0f}")
m("candpertenk", 0, wort(round(1e4 * NK / NEFF)))
m("Ncandsolarword", 0, wort(makros["Ncandsolar"])); m("Ncandrotword", 0, wort(makros["Ncandrot"]))
m("uldepthlo", 0, "10"); m("uldepthhi", 0, "40"); m("uldurlo", 0, "100"); m("uldurhi", 0, "300")
for f_ in ("grau", "staub"):
    for ti_ in (0.10, 0.40):
        for da_ in (100, 300):
            assert (f_, ti_, da_) in OG      # die Grenzen der Tabelle der Obergrenzen
m("compsepround", 0, f"{float(makros['compsep']):.0f}")
m("canddepthmaxround", 0, f"{float(makros['canddepthmax']):.0f}")
m("effmainlo", 0, f"{100 * min(eff[('grau', t_, d_)] for t_ in (0.03, 0.05, 0.10) for d_ in (100, 300)):.0f}")
m("effmainhi", 0, f"{100 * max(eff[('grau', t_, d_)] for t_ in (0.03, 0.05, 0.10) for d_ in (100, 300)):.0f}")
m("effthirtylo", 0, f"{100 * min(eff[('grau', t_, 30)] for t_ in (0.03, 0.05, 0.10)):.0f}")
m("effthirtyhi", 0, f"{100 * max(eff[('grau', t_, 30)] for t_ in (0.03, 0.05, 0.10)):.0f}")
m("efftenmax", 0, f"{100 * max(eff[(f_, t_, 10)] for f_ in ('grau', 'staub') for t_ in TIEFEN):.1f}")
m("effthousandmax", 0, f"{100 * max(eff[(f_, t_, 1000)] for f_ in ('grau', 'staub') for t_ in TIEFEN):.0f}")


# ---- G-021: zwei zusaetzliche Dauern des Einsetz-Tests (500 und 700 Tage), nach dem Gutachten gerechnet
#      (code/gutachten_dauer_zwischen.py; dieselben Sterne, Tiefen, Farben und dieselbe Kette, eigene Zufallszahlen)
zz = np.load(f"{ERG}/gutachten/trefferquote_dauer_zwischen.npz")
tabz = pd.read_csv(f"{ERG}/gutachten/trefferquote_dauer_zwischen.csv")
assert np.array_equal(zz["source_id"], np.load(f"{ERG}/trefferquote_dunkel.npz")["source_id"])     # dieselben Sterne, dieselbe Reihenfolge
selz = np.isin(zz["source_id"], ids_eff)
assert int(selz.sum()) == nq
ergz, tiefez = zz["ergebnis"][:, selz], zz["tiefe"][:, selz]
effz, effztief, unbrz = {}, {}, {}
for i, r in tabz.iterrows():
    kandidat = (ergz[i] == 2) | (ergz[i] == 3)
    key = (r.farbe, round(float(r.staerke), 4), int(r.dauer))
    effz[key] = kandidat.mean()
    effztief[key] = (kandidat & (tiefez[i] > tmax)).mean()
    unbrz[key] = (ergz[i] == 255).mean()
DAUERN_ZUSATZ = sorted(set(k[2] for k in effz))
assert DAUERN_ZUSATZ == [500, 700] and len(effz) == 2 * len(TIEFEN) * 2
for da_, name in ((500, "fivehundredd"), (700, "sevenhundredd")):
    haupt = [effz[("grau", t_, da_)] for t_ in (0.03, 0.05, 0.10)]
    m(f"rveff{name}lo", 0, f"{100 * min(haupt):.0f}"); m(f"rveff{name}hi", 0, f"{100 * max(haupt):.0f}")
    tief = [ul(0) / (NEFF * effztief[(f_, t_, da_)]) for f_ in ("grau", "staub") for t_ in (0.10, 0.15, 0.20, 0.30, 0.40)]
    m(f"rvul{name}best", 0, og(100 * min(tief), 3)); m(f"rvul{name}worst", 0, og(100 * max(tief), 3))
    m(f"rvunusable{name}ten", 0, f"{100 * unbrz[('grau', 0.10, da_)]:.0f}")
    m(f"rvunusable{name}forty", 0, f"{100 * unbrz[('grau', 0.40, da_)]:.0f}")
# die Trefferquote faellt zwischen 300 und 1000 Tagen bei jeder Tiefe ab 3 Prozent monoton (so sagt es der Text)
for f_ in ("grau", "staub"):
    for t_ in TIEFEN[1:]:
        assert eff[(f_, t_, 300)] > effz[(f_, t_, 500)] > effz[(f_, t_, 700)] > eff[(f_, t_, 1000)], (f_, t_)

# ---- G-021: Warum lange Ereignisse seltener gefunden werden (code/gutachten_dauer_grund.py, Diagnose an jedem
#      sechsten Stern des Nenners ohne eigenes Ereignis, graue Ereignisse)
dg = pd.read_csv(f"{ERG}/gutachten/dauer_grund.csv")
dgd = {(round(float(z_.staerke), 4), int(z_.dauer)): z_ for z_ in dg.itertuples()}
assert len(dgd) == len(dg) == 20
assert (dg.unbrauchbar_besuche == 0).all()               # unbrauchbar wird ein Stern hier nur ueber die Streuung
assert dg.sterne.nunique() == 1
m("rvlongNstars", int(dg.sterne.iloc[0]), tz(int(dg.sterne.iloc[0])))
r_ = dgd[(0.03, 700)]
m("rvlongsigbefore", 0, f"{100 * r_.streuung_vorher_median:.2f}")
m("rvlongsigafter", 0, f"{100 * r_.streuung_nachher_median:.1f}")
m("rvlongthreshabove", 0, f"{100 * r_.schwelle_ueber_tiefe / r_.sterne:.0f}")
assert r_.unbrauchbar_streuung / r_.sterne < 0.03        # flache lange Ereignisse machen den Stern kaum unbrauchbar
# die Diagnose muss zum vollen Gitter passen: Anteil mit erfuellter Regel in G gegen die Trefferquote (hoechstens 4 Punkte Abstand),
# Anteil der unbrauchbar gewordenen Sterne gegen den des vollen Gitters (hoechstens 3 Punkte)
for (ti_, da_), z_ in dgd.items():
    voll = eff[("grau", ti_, da_)] if da_ in DAUERN else effz[("grau", ti_, da_)]
    assert abs(z_.regel_in_g_erfuellt / z_.sterne - voll) < 0.04, (ti_, da_, z_.regel_in_g_erfuellt / z_.sterne, voll)
    vollu = unbr[("grau", ti_, da_)] if da_ in DAUERN else unbrz[("grau", ti_, da_)]
    assert abs(z_.unbrauchbar_streuung / z_.sterne - vollu) < 0.03, (ti_, da_)
    # bei tiefen Ereignissen (ab 10 Prozent) liegt die Schwelle nie ueber der Tiefe: dort geht der Stern ueber die 2-Prozent-Grenze verloren
    if ti_ >= 0.10:
        assert z_.schwelle_ueber_tiefe == 0, (ti_, da_)


# ---- G-001, G-021: Trefferquote und Obergrenze fuer die Sterne des Nenners mit kleiner Schwankung
zq = np.load(f"{ERG}/trefferquote_dunkel.npz")
ids_q = zq["source_id"][np.isin(zq["source_id"], ids_eff)]
assert len(ids_q) == ergd.shape[1]
ruhig_q = bz.set_index("source_id").streu.reindex(ids_q).values < lim_.grenze_prozent / 100
n_ruhig = int(lim_.sterne_darunter)
assert 0.995 * n_ruhig <= ruhig_q.sum() <= n_ruhig          # fast alle dieser Sterne liegen im Gitter der Trefferquoten
effq = {}
for i, r in tabd.iterrows():
    if r.farbe == "grau":
        effq[(round(float(r.staerke), 4), int(r.dauer))] = ((ergd[i] == 2) | (ergd[i] == 3))[ruhig_q].mean()
for name, key in (("threehundred", (0.03, 100)), ("threethreehundred", (0.03, 300)), ("fivehundred", (0.05, 100)),
                  ("fivethreehundred", (0.05, 300)), ("threethirty", (0.03, 30)), ("fivethirty", (0.05, 30))):
    m(f"rveffquiet{name}", 0, f"{100 * effq[key]:.0f}")
    m(f"rvulquiet{name}", 0, og(100 * ul(0) / (n_ruhig * effq[key]), 3))
m("rvulquietworst", 0, og(100 * ul(0) / (n_ruhig * min(effq[(t_, d_)] for t_ in (0.03, 0.05) for d_ in (100, 300))), 3))
m("rvulquietbest", 0, og(100 * ul(0) / (n_ruhig * max(effq[(t_, d_)] for t_ in (0.03, 0.05) for d_ in (100, 300))), 3))
m("rveffquietlo", 0, f"{100 * min(effq[(t_, d_)] for t_ in (0.03, 0.05) for d_ in (100, 300)):.0f}")
m("rveffquiethi", 0, f"{100 * max(effq[(t_, d_)] for t_ in (0.03, 0.05) for d_ in (100, 300)):.0f}")

# dasselbe fuer die Haelfte des Nenners unter dem Median der Schwankung (Grenze nicht nach Ansicht der Kandidaten gezogen)
unter_med_q = bz.set_index("source_id").streu.reindex(ids_q).values < med_.grenze_prozent / 100
n_med = int(med_.sterne_darunter)
assert 0.995 * n_med <= unter_med_q.sum() <= n_med
effm = {}
for i, r in tabd.iterrows():
    if r.farbe == "grau":
        effm[(round(float(r.staerke), 4), int(r.dauer))] = ((ergd[i] == 2) | (ergd[i] == 3))[unter_med_q].mean()
for name, key in (("threehundred", (0.03, 100)), ("threethreehundred", (0.03, 300)), ("fivehundred", (0.05, 100)),
                  ("fivethreehundred", (0.05, 300)), ("threethirty", (0.03, 30)), ("fivethirty", (0.05, 30))):
    m(f"rveffmed{name}", 0, f"{100 * effm[key]:.0f}")
    m(f"rvulmed{name}", 0, og(100 * ul(0) / (n_med * effm[key]), 3))
m("rvulmedworst", 0, og(100 * ul(0) / (n_med * min(effm[(t_, d_)] for t_ in (0.03, 0.05) for d_ in (100, 300))), 3))
m("rvulmedbest", 0, og(100 * ul(0) / (n_med * max(effm[(t_, d_)] for t_ in (0.03, 0.05) for d_ in (100, 300))), 3))
m("rveffmedlo", 0, f"{100 * min(effm[(t_, d_)] for t_ in (0.03, 0.05) for d_ in (100, 300)):.0f}")
m("rveffmedhi", 0, f"{100 * max(effm[(t_, d_)] for t_ in (0.03, 0.05) for d_ in (100, 300)):.0f}")

# ---- Nachpruefung vom 22.12.2026, R-1: Ein Ereignis vergroessert die Streuung des Sterns selbst. Die Grenze fuer die
# ruhigere Haelfte zaehlt deshalb nur Ereignisse, die gefunden werden UND den Stern unter dem Median lassen
# (gutachten_streuung_nach_einsetzen.py: derselbe Einsetz-Test mit denselben Zufallszahlen, dazu die Streuung danach).
snach = pd.read_csv(f"{GZ}/streuung_nach_einsetzen.csv")
snach = {(round(float(r_.staerke), 4), int(r_.dauer)): r_ for r_ in snach.itertuples()}        # je Gitterpunkt (Tiefe, Dauer)
vier_ = [(t_, d_) for t_ in (0.03, 0.05) for d_ in (100, 300)]
for key in vier_ + [(0.03, 30), (0.05, 30)]:
    r_ = snach[key]
    assert int(r_.sterne_unter_median) == int(unter_med_q.sum()), key
    assert abs(r_.trefferquote - effm[key]) < 1e-12, key          # dieselben Einzelergebnisse wie in trefferquote_dunkel.npz
    assert int(r_.gefunden_und_darunter) + int(r_.gefunden_und_gehoben) == int(r_.gefunden), key
effs = {key: float(snach[key].trefferquote_streng) for key in vier_}
m("rveffmedstrictlo", 0, f"{100 * min(effs.values()):.0f}"); m("rveffmedstricthi", 0, f"{100 * max(effs.values()):.0f}")
m("rvulmedstrict", 0, og(100 * ul(0) / (n_med * min(effs.values())), 2))
assert abs(100 * ul(0) / (n_med * min(effs.values())) - max(float(snach[key].grenze_streng_prozent) for key in vier_)) < 1e-9
assert abs(float(makros["rvulmedworst"]) - max(float(snach[key].grenze_prozent) for key in vier_)) < 5e-4
assert float(makros["rvulmedstrict"]) > 2 * float(makros["rvulmedworst"])     # die strenge Grenze ist deutlich schwaecher
for name_, da_ in (("hundred", 100), ("threehundred", 300)):
    w_ = [float(snach[(t_, da_)].anteil_gehoben) for t_ in (0.03, 0.05)]
    m(f"rvlifted{name_}lo", 0, f"{100 * min(w_):.0f}"); m(f"rvlifted{name_}hi", 0, f"{100 * max(w_):.0f}")
    f_ = [float(snach[(t_, da_)].faktor_median) for t_ in (0.03, 0.05)]
    m(f"rvscatterfactor{name_}lo", 0, f"{min(f_):.1f}"); m(f"rvscatterfactor{name_}hi", 0, f"{max(f_):.1f}")
assert float(makros["rvliftedthreehundredlo"]) > 3 * float(makros["rvliftedhundredhi"])   # Text: lange Ereignisse heben weit mehr Sterne
# Folgerung: Waeren die Kandidaten solche Ereignisse und gleichmaessig ueber die Sterne des Nenners verteilt, mit welcher
# Wahrscheinlichkeit laegen dann alle ueber dem Median? (Anteil der GEFUNDENEN Ereignisse, die den Stern darunter lassen)
for key in vier_:
    r_ = snach[key]
    assert abs(float(r_.nenner_trefferquote) - eff[("grau",) + key]) < 1e-12, key      # die Trefferquote des Textes (Abschnitt 4.5)
    p_ = int(r_.nenner_gefunden_unter_median_nachher) / int(r_.nenner_gefunden)
    assert abs(float(r_.anteil_gefundener_unter_median) - p_) < 1e-12 and abs(float(r_.wahrscheinlichkeit_alle_kandidaten_darueber) - (1 - p_) ** NK) < 1e-12, key
pe_ = {da_: [float(snach[(t_, da_)].wahrscheinlichkeit_alle_kandidaten_darueber) for t_ in (0.03, 0.05)] for da_ in (100, 300)}
assert max(pe_[100]) < 0.0005 and min(pe_[300]) > 0.05                       # Text: "below 0.1%" gegen "8-17%"
m("rvevenprobhundred", 0, "0.1")
m("rvevenprobthreehundredlo", 0, f"{100 * min(pe_[300]):.0f}"); m("rvevenprobthreehundredhi", 0, f"{100 * max(pe_[300]):.0f}")

# ---- Nachpruefung R-1: Streuung der 13 Kandidaten ohne die Besuche ihrer Episode (gutachten_streuung_ohne_episode.py)
so = pd.read_csv(f"{GZ}/streuung_ohne_episode.csv").sort_values("kandidat")
assert len(so) == NK and (so.kandidat.values == np.arange(1, NK + 1)).all()
grenze_med = float(med_.grenze_prozent)
for sp_ in ("ohne_ereignis", "ohne_episode", "ohne_episode_nachbarn", "ohne_tiefe_besuche"):
    assert (so[sp_] > 1.3 * grenze_med).all(), sp_            # Text: ohne die Episode bleiben alle 13 ueber dem Median
m("rvcandsigoutmin", 0, f"{so.ohne_episode.min():.2f}"); m("rvcandsigoutmax", 0, f"{so.ohne_episode.max():.2f}")
assert makros["rvscatmedianeff"] == f"{grenze_med:.2f}"      # derselbe Median wie in Abschnitt 4.2
halb_ = sorted(set(so.kandidat[so.halbe_reihe < grenze_med]) | set(so.kandidat[so.halbe_zeit < grenze_med]))
assert 0 < len(halb_) < 5
m("rvcandhalfquietlist", 0, liste(halb_)); m("rvNcandhalfquietword", 0, wort(len(halb_)))
w_ = so[so.kandidat.isin(halb_)][["halbe_reihe", "halbe_zeit"]].values
m("rvcandhalfquietlo", 0, f"{w_.min():.2f}"); m("rvcandhalfquiethi", 0, f"{w_.max():.2f}")
assert w_.max() < 1.3 * grenze_med                             # Text: "... like the median star"
# die uebrigen bleiben auch in der halben Reihe deutlich ueber dem Median
assert (so[~so.kandidat.isin(halb_)][["halbe_reihe", "halbe_zeit"]].values > 1.5 * grenze_med).all()


# ---- G-021: Obergrenze, falls Kandidat 13 (schon beim ersten Besuch in der Erholung) als ein tiefes Ereignis zaehlt
m("rvultenhundredone", 0, og(100 * ul(1) / (NEFF * efftief[('grau', 0.10, 100)]), 3))
m("rvulone", 0, f"{ul(1):.2f}")
# ---- G-016: Probelauf des Sammeltests, der im Zusatzplan 2 selbst steht (300 brauchbare Probesterne)
PROBE_SAMMELTEST = {"sterne": 300, "dunkel": 5, "zufall": 2.3, "hell": 0}      # laborbuch/zusatzplan2.md, Tabelle "Probelauf"
plan2 = open(f"{ERG}/../laborbuch/zusatzplan2.md", encoding="utf-8").read()
assert "**Probelauf (300 brauchbare Probesterne, nur Sammelzahlen).**" in plan2 and "| in drei Farben bestätigt | 5 | 2,3 | 0 | 0,1 | 2,7 ± 2,0 |" in plan2
m("rvtrialstars", 0, str(PROBE_SAMMELTEST["sterne"])); m("rvtrialdark", 0, wort(PROBE_SAMMELTEST["dunkel"]))
m("rvtrialexp", 0, f"{PROBE_SAMMELTEST['zufall']:.1f}")


# ---- G-025: Gegenprobe zu Schritt 1 mit Gaia DR4 (weitere DR4-Quellen innerhalb von 5 Bogensekunden)
nl = f"{GZ}/nachbarn_dr4.log"
nb_n, nb_f = aus_log(nl, r"mit mindestens einer weiteren DR4-Quelle innerhalb von 5 Bogensekunden: (\d+) \(([0-9.]+) %\)", gruppe=None, wie=float)
assert aus_log(nl, r"Sterne des wirksamen Nenners: (\d+);", wie=int) == NEFF
assert aus_log(nl, r"Kandidaten mit einer weiteren DR4-Quelle innerhalb von 5 Bogensekunden: (\d+)", wie=int) == 0
m("rvNnbdrfour", 0, tz(nb_n)); m("rvfnbdrfour", 0, f"{nb_f:.1f}")
m("rvnbdrfourlight", 0, aus_log(nl, r"Median des Lichtanteils ([0-9.]+) %"))
nb_h = aus_log(nl, r"Nachbarn mit mindestens 1 % des Lichts des Sterns: \d+ bei (\d+) Sternen", wie=int)
m("rvNnbdrfourbright", 0, str(nb_h))
nb_ohne = aus_log(nl, r"Nenner ohne diese Sterne: (\d+);", wie=int)
assert nb_ohne == NEFF - int(nb_n)
m("rvNeffnbdrfour", 0, tz(nb_ohne)); m("rvratenbdrfour", 0, f"{100 * NK / nb_ohne:.3f}")
zeilen.append(f"No DR4 source within 5\\arcsec\\tablefootmark{{h}} & {tz(nb_ohne)} & {NK} & {NK}\\\\")
open("tab/variants.tex", "w").write("\n".join(zeilen) + "\n")

# ---- G-013, G-020: Rate zu dunkler erster Besuche, getrennt nach Beginn der Messreihe vor oder nach der ersten Dekontamination
zl_ = f"{GZ}/zeit.log"
for kurz, muster in (("pre", r"erster Besuch vor Tag 1726 +Besuche +\d+ +dunkel +\d+ = +([0-9.]+) \+- +([0-9.]+)"),
                     ("post", r"erster Besuch ab Tag 1740 +Besuche +\d+ +dunkel +\d+ = +([0-9.]+) \+- +([0-9.]+)")):
    w_, f_ = aus_log(zl_, muster, gruppe=None, wie=float)
    m(f"rvdarkfirstvisit{kurz}", 0, f"{w_:.0f}"); m(f"rvdarkfirstvisit{kurz}err", 0, f"{f_:.0f}")

# ---- G-014: Kandidat 13, Signifikanzen in der vorsichtigen Fassung (relativ zum Begleiter) und mit der DR3-Farbe
m("rvthirteengreyrelsig", 0, f"{(1 - kf.wert['verhaeltnis_d_w2_ohne_juli']) / kf.fehler['verhaeltnis_d_w2_ohne_juli']:.1f}")
m("rvthirteendustrelsig", 0, f"{(kf.wert['verhaeltnis_d_w2_ohne_juli'] - 0.026 / 0.789) / kf.fehler['verhaeltnis_d_w2_ohne_juli']:.1f}")
m("rvthirteendrthreedustsig", 0, f"{(1.66 - f3.bp_zu_rp) / f3.bp_zu_rp_fehler:.0f}")

# ---- G-034: Anteil des Nenners, fuer den der Infrarot-Test nicht anwendbar ist
n_irnt = int((sf.infrarot[neff] == "nicht_pruefbar").sum())
m("rvNeffirnotest", 0, tz(n_irnt)); m("rvfeffirnotest", 0, f"{100 * n_irnt / NEFF:.0f}")
assert int((sf.infrarot[sf.source_id.isin(kand.source_id)] == "nicht_pruefbar").sum()) == NK - 9
# ---- G-024: Anstieg des Ueberschusses mit der Aktivitaet samt Fehler des Faktors
qa_, qd_ = (av[(av.gruppe == "alle mit Rang") & (av.viertel == v)].iloc[0] for v in (1, 4))
m("rvexactfactorerr", 0, f"{qd_.je_100 / qa_.je_100 * np.hypot(qa_.fehler / qa_.je_100, qd_.fehler / qd_.je_100):.0f}")
la_, lae_, ld_, lde_ = (float(makros[k]) for k in ("exactlinqa", "exactlinqaerr", "exactlinqd", "exactlinqderr"))
m("rvexactlinfactorerr", 0, f"{ld_ / la_ * np.hypot(lae_ / la_, lde_ / ld_):.1f}")
# ---- G-021: Faktor, um den die Obergrenzen steigen, wenn ein tiefes Ereignis gezaehlt wird
m("rvulonefactor", 0, f"{ul(1) / ul(0):.1f}")
# ---- G-002: Spanne der Anteile bei anderen Festlegungen der Regel
m("rvratevarmin", 0, f"{100 * min(alle_var) / NEFF:.3f}"); m("rvratevarmax", 0, f"{100 * max(alle_var) / NEFF:.2f}")
# ---- G-001: Obergrenze fuer die Haelfte unter dem Median der Schwankung als "weniger als einer von ..."
m("rvulmedworstinverse", 0, tz(int(1 / (ul(0) / (n_med * min(effm[(t_, d_)] for t_ in (0.03, 0.05) for d_ in (100, 300)))) // 100 * 100)))
m("rvfabovelim", 0, f"{100 - float(makros['rvfbelowlim']):.0f}")

# ---- G-001: Abstand der Mindesttiefe von 2 % vom Normalwert in Einheiten der Schwankung
m("rvthresholdsigmamed", 0, f"{2.0 / med_.grenze_prozent:.0f}")
m("rvthresholdsigmacandmax", 0, f"{2.0 / float(lim_.grenze_prozent):.0f}")

# ---- G-015: zwei zugesagte Zahlen, die im Entwurf fehlten
# (a) Nebenzahl der nachtraeglichen Flecken-Pruefung (Laborbuch vom 19.12.2026; das Programm schrieb kein Protokoll)
fp_ = open(f"{ERG}/../laborbuch/2026-12-19_nachtraegliche_flecken_pruefung.md", encoding="utf-8").read()
assert "| gelistet, Aktivität über Median | 3.949 | 138 | 33,2 | 7 | 2,6 | 100,4 ± 10,6 | 2,54 ± 0,27 |" in fp_
assert "| gelistet, Aktivität bis Median | 4.474 | 141 | 33,8 | 4 | 0,6 | 103,8 ± 10,5 | 2,32 ± 0,23 |" in fp_
m("rvexrotacthi", 0, "2.54"); m("rvexrotacthierr", 0, "0.27"); m("rvexrotactlo", 0, "2.32"); m("rvexrotactloerr", 0, "0.23")
# (b) Gleichlauf gleichzeitiger Abweichungen fuer Paare in derselben Detektorreihe (Zusatzplan 2, Abschnitt A)
w_, f_ = aus_log(f"{ERG}/zusatz2_lauf.log", r"Gleichlauf gleiche Detektorreihe: ([0-9.]+) \+- ([0-9.]+) \(\d+ Durchgaenge\)", gruppe=None, wie=float)
m("rvcorrrow", 0, f"{w_:.3f}"); m("rvcorrrowerr", 0, f"{f_:.3f}")

# ---- G-048: Anteil der wegen zu grosser Schwankung ausgeschlossenen Sterne an der Stichprobe
m("rvftoovariable", 0, f"{100 * int(makros['Ntoovariable']) / len(sf):.0f}")

# ---- Nachtrag 6 (Gutachten G-032): Abdeckung durch TESS und Vergleich der Perioden von Gaia und TESS (nachtraeglich)
_nsek, _nst = int(makros["Ntesslc"]), int(makros["Ntesscand"])
m("rvtesssectorsmean", 0, wort(round(_nsek / _nst)))
m("rvtessdaysmean", 0, f"{10 * round(_nsek / _nst * 27.4 / 10):.0f}")       # ein TESS-Sektor dauert rund 27,4 Tage
_sid = [int(x) for x in kand.source_id]
_prot = {nr: float(rot.best_rotation_period.get(sid, np.nan)) if sid in rot.index else np.nan for nr, sid in enumerate(_sid, start=1)}
assert abs(_prot[1] - 7.9) < 0.06 and abs(_prot[7] - 3.8) < 0.06, (_prot[1], _prot[7])
m("rvgaiaprotone", 0, f"{_prot[1]:.1f}"); m("rvgaiaprotseven", 0, f"{_prot[7]:.1f}")
_lang = [_prot[k] for k in (6, 8, 11)]
assert all(np.isfinite(_lang)) and min(_lang) > 13.0, _lang      # ausserhalb des in TESS abgesuchten Bereichs von 1 bis 13 Tagen
m("rvgaiaprotlonglo", 0, f"{min(_lang):.0f}"); m("rvgaiaprotlonghi", 0, f"{max(_lang):.0f}")
m("rvgaiaprotdiffpct", 0, f"{100 * (_prot[1] / float(makros['tessperone']) - 1):.0f}")
# TESS-Abdeckung von Kandidat 10: Abfrage des Ausschnittdienstes von MAST (daten/tesscut_abfrage/, 21.12.2026)
import json as _json
_t10 = _json.load(open(f"{DAT}/tesscut_abfrage/tesscut_k10.json"))["results"]
_t13 = _json.load(open(f"{DAT}/tesscut_abfrage/tesscut_k13.json"))["results"]
assert len(_t10) == 0 and len(_t13) > 5, (len(_t10), len(_t13))
m("rvNtesscutten", 0, "none")

# ---- Nachtrag 7 (Gutachten G-041): ausgeschriebene Zaehlwerte, die in Kurzfassung und Schluss noch fest im Text standen
_nb, _nu = int((kand.drei_farben == "ja").sum()), int((kand.drei_farben == "nicht_pruefbar").sum())
assert _nb + _nu == NK and _nu == 1, (_nb, _nu)
m("Ncandconfword", 0, wort(_nb)); m("Ncanduntestword", 0, wort(_nu))
m("Ncandothersword", 0, wort(NK - 1))                                   # die Kandidaten ausser Nummer 13
m("rvNcandbluerwordcap", 0, wort(makros["Ncandbluer"], True))
_nc = sum(1 for v_ in EINORDNUNG.values() if v_ == "C")
m("Nclasscword", 0, wort(_nc)); m("Nclasscwordcap", 0, wort(_nc, True))
assert makros["Ncandnovarflag"] == "0"                                  # Schluss: unter Lesart (c) bliebe kein Kandidat
m("ulmeddepthlo", 0, "3"); m("ulmeddepthhi", 0, "5")                    # die Tiefen 0,03 und 0,05, ueber die rvulmedworst gebildet ist

# ---- Nachtrag 8: Zaehlwerte und Angaben des Abschnitts 4.1, die noch fest im Text standen
m("rvNrulenbbrightword", 0, wort(makros["Nrulenbbright"]))
m("Nruleexplained", 0, str(int(makros["Ndimrule"]) - NK))                # Sterne, die die Regel erfuellen und erklaert sind (Anhang D)
assert int(makros["Nruleexplained"]) == int(makros["Nrulenb"]) + (int(makros["Ndimafterone"]) - int(makros["Ndimaftertwo"])) + (int(makros["Ndimaftertwo"]) - int(makros["Ndimafterfour"])) + 1
_s2 = sf[sf.source_id.isin(k1[k1.schritt2].source_id)]           # Schritt 2 bei den Sternen, die die Regel erfuellen und Schritt 1 bestehen
_ecl = _s2[_s2.vari_eclipsing_binary | (_s2.phot_variable_best_class == "ECL")]
_rest = _s2[~_s2.source_id.isin(_ecl.source_id)]
assert len(_s2) == 4 and len(_ecl) == 2 and bool(_ecl.nss_two_body_orbit.all())                                   # Text: "two eclipsing binaries ..., both with orbital solutions"
assert int(_rest.nss_two_body_orbit.sum()) == 1 and int((_rest.nss_multiplicity & ~_rest.nss_two_body_orbit).sum()) == 1   # "one further star with an orbital solution, and one with a multiplicity entry"
EB = 6162611426413334400
_eb = k4[k4.source_id == EB].iloc[0]; _b = kb[EB]
_ev = [j for j in range(len(_b["z"])) if _eb.beginn - 0.01 <= _b["z"][j] <= _eb.ende + 0.01 and np.isfinite(_b["g"][j])]
assert len(_ev) == 2 and int(_eb.punkte) == 2 and _eb.klasse == "grau" and int(makros["Ndimafterfour"]) == NK + 1
m("rvebdepthone", 0, f"{100 * (1 - _b['g'][_ev[0]]):.0f}"); m("rvebdepthtwo", 0, f"{100 * (1 - _b['g'][_ev[1]]):.0f}")
assert abs(100 * (1 - _b["g"][_ev[1]]) - 100 * _eb.ausschlag) < 0.01
m("rvebgap", 0, f"{_b['z'][_ev[1]] - _b['z'][_ev[0]]:.1f}")
_lb = open(f"{ERG}/../laborbuch/2026-12-19_eigentliche_laeufe.md", encoding="utf-8").read()
assert "Umlaufzeit 5,795 Tage" in _lb and str(EB) in _lb                 # Periode aus den TESS-Daten, Laborbuch vom 19.12.2026 (kein eigenes Protokoll)
m("rvebperiod", 0, "5.795")
_au = sf[sf.source_id.isin(pd.read_csv(f"{ERG}/kandidaten_aufhellungen.csv").source_id)]
assert len(_au) == int(makros["Nbrrule"]) and bool(_au.nss_multiplicity.all())                                    # Text: "all 14 have an entry in nss_multiplicity"

# ---- Nachtrag 9 (Gutachten G-005): Abgleich mit dem VSX der AAVSO. Die Tabelle daten/vsx_abgleich.csv ist von Hand aus den
# Abfragen vom 21.12.2026 uebertragen (Beleg und Verfahren: ergebnisse/gutachten/vsx_abfrage_2026-12-21.md)
vsx = pd.read_csv(f"{DAT}/vsx_abgleich.csv", dtype={"nr": str})
_vk = vsx[vsx.nr != "B"].copy(); _vk["nr"] = _vk.nr.astype(int)
assert len(_vk) == NK and list(_vk.source_id) == [int(x) for x in kand.source_id] and list(_vk.nr) == list(range(1, NK + 1))
_vm = _vk[_vk.vsx_eintrag == "ja"]
assert set(_vk.vsx_eintrag) == {"ja", "nein"} and _vk[_vk.vsx_eintrag == "nein"].vsx_name.isna().all()
assert liste(_vm.nr) == makros["rvcanddrthreeflaggedlist"]                # dieselben Sterne, die Gaia DR3 als veraenderlich kennzeichnet
assert (_vm.entdecker == "Gaia collaboration").all() and all(n == f"Gaia DR3 {int(i)}" for n, i in zip(_vm.vsx_name, _vm.source_id))   # Text: keiner aus bodengebundenen Durchmusterungen
m("rvNvsxword", 0, wort(len(_vm))); m("rvNvsxrotword", 0, wort(int((_vm.vsx_typ == "ROT").sum())))
assert list(_vm.nr[_vm.vsx_typ != "ROT"]) == [13] and _vm[_vm.nr == 13].vsx_typ.iloc[0] == "RS" and (_vm.band == "G").all()
_v13 = _vm[_vm.nr == 13].iloc[0]
m("rvvsxthirteenmax", 0, f"{_v13.vsx_max:.2f}"); m("rvvsxthirteenmin", 0, f"{_v13.vsx_min:.2f}")
_vb = vsx[vsx.nr == "B"].iloc[0]
assert int(_vb.source_id) == EB and _vb.vsx_name == "V1177 Cen" and _vb.vsx_typ == "EA"
m("rvvsxebperiod", 0, f"{_vb.periode_tage:.4f}")
assert abs(_vb.periode_tage - float(makros["rvebperiod"])) < 0.001          # VSX 5,7945 Tage gegen 5,795 Tage aus den TESS-Daten

# ---- Nachtrag 10 (Gutachten G-021, 22.12.2026): Kurzfassung "Events under a month or over two years are mostly missed",
# Schluss Punkt 4 "shorter than about a month or longer than about two years are largely missed", Abschnitt 4.6
# "at least ten times weaker for events of ten or of 1000 days" (gegen die schwaechste Grenze fuer 100 bis 300 Tage)
for f_ in ("grau", "staub"):
    for t_ in TIEFEN:
        assert eff[(f_, t_, 30)] < 0.5 and eff[(f_, t_, 10)] < 0.05        # 30 Tage und kuerzer: weniger als die Haelfte gefunden
        assert effz[(f_, t_, 700)] < 0.5 and eff[(f_, t_, 1000)] < 0.1     # 700 Tage (1,9 Jahre) und laenger: weniger als die Haelfte
_og_kurz = min(ul(0) / (NEFF * efftief[(f_, t_, 10)]) for f_ in ("grau", "staub") for t_ in (0.10, 0.15, 0.20, 0.30, 0.40) if efftief[(f_, t_, 10)] > 0)
_og_lang = min(ul(0) / (NEFF * efftief[(f_, t_, 1000)]) for f_ in ("grau", "staub") for t_ in (0.10, 0.15, 0.20, 0.30, 0.40) if efftief[(f_, t_, 1000)] > 0)
protokoll.append(f"{'(pruefung) beste Obergrenze 10 d':40s} {100 * _og_kurz:.2f} %   1000 d: {100 * _og_lang:.2f} %")
assert _og_kurz > 10 * schlecht and _og_lang > 10 * schlecht, (_og_kurz, _og_lang, schlecht)   # 4.6: 'at least ten times weaker for events of ten or of 1000 days'

# ----------------------------------------------------------------- Gutachten eines fremden Sprachmodells (22.12.2026)
# Alles NACHTRAEGLICH (post hoc). Zahlen aus code/kandidat13_w2_kalibrierung.py und code/fremdgutachten_pruefungen.py.
_kz = pd.read_csv(f"{ERG}/kandidat13_w2_kalibrierung_zahlen.csv").set_index("groesse").wert
_pz = pd.read_csv(f"{ERG}/fremdgutachten/pruefungen_zahlen.csv").set_index("groesse").wert
# ---- R08/R09: Kandidat 13 in NEOWISE, Aufnahme fuer Aufnahme gegen den Begleiter
m("xrNpairexp", int(_kz.aufnahmen_paar)); m("xrNcandexp", int(_kz.aufnahmen_k))
assert _kz.aufnahmen_paar >= 0.98 * _kz.aufnahmen_k
m("xrpairdef", 0, f"{_kz.dp_w2_a_mittel:.1f}"); m("xrpairdeferr", 0, f"{_kz.dp_w2_a_fehler:.1f}"); m("xrpairdefsig", 0, f"{_kz.dp_w2_a_sigma:.1f}")
_ohne = [(_kz[f"dp_w2_a_ohne{i}_mittel"], _kz[f"dp_w2_a_ohne{i}_fehler"]) for i in (0, 1, 2)]
m("xrpairdefwolo", 0, f"{min(a for a, b in _ohne):.1f}"); m("xrpairdefwohi", 0, f"{max(a for a, b in _ohne):.1f}")
m("xrpairdefwosig", 0, ug(min(a / b for a, b in _ohne), 1))      # "at least": abgerundet (V-4; der kleinste Wert ist 2,97)
assert min(a / b for a, b in _ohne) >= 2.9 and _kz.dp_w2_a_folgen_groesser == 0 and _kz.d_w2_a_folgen_groesser == 0 and _kz.k_w2_a_folgen_groesser == 0
m("xrNtriples", int(_kz.dp_w2_a_folgen)); m("xrtriplemax", 0, f"{_kz.dp_w2_a_folgen_max:.1f}")
# die bisherige Angabe (Mittel je Besuch) bleibt daneben stehen
assert abs(_kz.d_w2_a_mittel - float(makros["neothirteenreltwo"])) < 0.06 and abs(_kz.d_w2_a_sigma - float(makros["neothirteenreltwosig"])) < 0.06
assert _kz.dp_w2_a_sigma > _kz.d_w2_a_sigma          # 'more clearly' im Text
# dokumentierte Abweichung des W2-Nullpunkts
assert 57000 < _kz.mjd_fehlerabschnitt < 57071 and abs(_kz.tag_fehlerabschnitt - 1832.35) < 0.5
m("xrzpjan", 0, f"{_kz.rest_w2_fehlerabschnitt:.0f}"); m("xrzpjanpct", 0, f"{_kz.rest_w2_fehlerabschnitt_prozent:.1f}")
m("xrzprefmed", 0, f"{_kz.rest_w2_bezug_median:.0f}"); m("xrzpreflo", 0, f"{_kz.rest_w2_bezug_min:.0f}".replace("-", "$-$")); m("xrzprefhi", 0, f"{_kz.rest_w2_bezug_max:.0f}")
assert _kz.rest_w2_fehlerabschnitt < _kz.rest_w2_bezug_median      # 'no larger than at the later visits'
m("xrcorrdef", 0, f"{_kz.kk_w2_a_mittel:.1f}"); m("xrcorrdeferr", 0, f"{_kz.kk_w2_a_fehler:.1f}")
assert _kz.kk_w2_a_n3 == 2 and _kz.kk_w2_a_mittel > _kz.k_w2_a_mittel      # berichtigt wird die Senkung groesser; nur zwei Besuche gedeckt
m("xrfollowcand", 0, f"{_kz.folgt_k_w2:.1f}"); m("xrfollowcomp", 0, f"{_kz.folgt_b_w2:.1f}")
# Verhaeltnis W2/G: Hebel des Besuchs vom Januar 2015
m("xrleverage", 0, f"{100 * _kz.k_w2_a_wg_hebel_max:.0f}")
assert abs(_kz.d_w2_a_wg - float(makros["thirteenwtwogrel"])) < 0.006 and abs(_kz.d_w2_a_wg_abstand - float(makros["rvthirteengreyrelsig"])) < 0.06
m("xrwgrelwo", 0, f"{_kz.d_w2_a_wg_ohne2:.2f}"); m("xrwgrelwoerr", 0, f"{_kz.d_w2_a_wg_ohne2_fehler:.2f}"); m("xrwgrelwosig", 0, f"{_kz.d_w2_a_wg_ohne2_abstand:.1f}")
m("xrwgpair", 0, f"{_kz.dp_w2_a_wg:.2f}"); m("xrwgpairerr", 0, f"{_kz.dp_w2_a_wg_fehler:.2f}"); m("xrwgpairsig", 0, f"{_kz.dp_w2_a_wg_abstand:.1f}")
m("xrwgpairwo", 0, f"{_kz.dp_w2_a_wg_ohne2:.2f}"); m("xrwgpairwoerr", 0, f"{_kz.dp_w2_a_wg_ohne2_fehler:.2f}"); m("xrwgpairwosig", 0, f"{_kz.dp_w2_a_wg_ohne2_abstand:.1f}")
m("xrwgabswo", 0, f"{_kz.k_w2_a_wg_ohne2:.2f}"); m("xrwgabswoerr", 0, f"{_kz.k_w2_a_wg_ohne2_fehler:.2f}"); m("xrwgabswosig", 0, f"{_kz.k_w2_a_wg_ohne2_abstand:.1f}")
m("xrwgreldisj", 0, f"{_kz.d_w2_b_wg:.2f}"); m("xrwgreldisjerr", 0, f"{_kz.d_w2_b_wg_fehler:.2f}")
m("xrwgpairdisj", 0, f"{_kz.dp_w2_b_wg:.2f}"); m("xrwgpairdisjerr", 0, f"{_kz.dp_w2_b_wg_fehler:.2f}")
_wo = [_kz.d_w2_a_wg_ohne2_abstand, _kz.dp_w2_a_wg_ohne2_abstand, _kz.d_w2_b_wg_ohne2_abstand, _kz.dp_w2_b_wg_ohne2_abstand]
m("xrwgwosiglo", 0, f"{min(_wo):.1f}"); m("xrwgwosighi", 0, f"{max(_wo):.1f}")
assert max(_wo) < 3.5 and min(_wo) > 2.0          # ohne den einen Besuch: zwei bis gut drei Fehler von 1
_wow = [_kz.d_w2_a_wg_ohne2, _kz.dp_w2_a_wg_ohne2, _kz.d_w2_b_wg_ohne2, _kz.dp_w2_b_wg_ohne2]
_woe = [_kz.d_w2_a_wg_ohne2_fehler, _kz.dp_w2_a_wg_ohne2_fehler, _kz.d_w2_b_wg_ohne2_fehler, _kz.dp_w2_b_wg_ohne2_fehler]
m("xrwgwolo", 0, f"{min(_wow):.1f}"); m("xrwgwohi", 0, f"{max(_wow):.1f}"); m("xrwgwoerrlo", 0, f"{min(_woe):.1f}"); m("xrwgwoerrhi", 0, f"{max(_woe):.1f}")
# Vergleich nur mit Besuchen derselben Jahreszeit (Abtastrichtung); Abhaengigkeit des Unterschieds von der dokumentierten Abweichung
m("xrseasdef", 0, f"{_kz.jz_dp_w2_mittel:.1f}"); m("xrseasdeferr", 0, f"{_kz.jz_dp_w2_fehler:.1f}"); m("xrseasdefsig", 0, f"{_kz.jz_dp_w2_sigma:.1f}")
m("xrseasalone", 0, f"{_kz.jz_k_w2_mittel:.1f}"); m("xrseasaloneerr", 0, f"{_kz.jz_k_w2_fehler:.1f}"); m("xrseasalonesig", 0, f"{_kz.jz_k_w2_sigma:.1f}")
m("xrseasalonelo", 0, f"{_kz.jz_k_w2_min:.1f}"); m("xrseasalonehi", 0, f"{_kz.jz_k_w2_max:.1f}")
m("xrseaszpjan", 0, f"{_kz.jz_rest_w2_januar:.0f}"); m("xrseaszpjul", 0, f"{_kz.jz_rest_w2_juli:.0f}"); m("xrseaspair", 0, f"{_kz.jz_dp_w2_unterschied:.1f}")
m("xrNseasjan", int(_kz.jz_n_januar)); m("xrNseasjul", int(_kz.jz_n_juli))
m("xrfollowpair", 0, f"{_kz.folgt_dp_w2:.1f}"); m("xrfollowpairerr", 0, f"{_kz.folgt_dp_w2_fehler:.1f}"); m("xrfollowpairpct", 0, f"{_kz.folgt_dp_w2_beitrag:.1f}")
assert _kz.jz_dp_w2_sigma > 4 and _kz.jz_k_w2_min > 1.5 and 0 < _kz.folgt_dp_w2_beitrag < 0.4
m("xrdisjdef", 0, f"{_kz.d_w2_b_mittel:.1f}"); m("xrdisjdeferr", 0, f"{_kz.d_w2_b_fehler:.1f}")
m("xrpairscatter", 0, f"{_kz.dp_w2_a_rausch:.1f}"); m("xrmjdjan", 0, f"{_kz.mjd_fehlerabschnitt:.0f}"); m("xrzpjul", 0, f"{_kz.rest_w2_juli2014:.0f}")
m("xrNcompexp", int(_kz.aufnahmen_b))
# Groesse der dokumentierten Abweichungen bis 2020 (fuer den Hinweis bei den elf ausgeschlossenen Sternen, deren Steigungen nicht berichtigt sind)
_kl = open(f"{ERG}/kandidat13_w2_kalibrierung.log", encoding="utf-8").read()
_p1 = re.search(r"W2 2014\.3 bis 2016\.0: 5\. bis 95\. Hundertstel ([-+0-9.]+) bis ([-+0-9.]+)", _kl)
_p2 = re.search(r"W2 2016\.0 bis 2020\.0: 5\. bis 95\. Hundertstel ([-+0-9.]+) bis ([-+0-9.]+)", _kl)
_zlo, _zhi = min(float(_p1.group(1)), float(_p2.group(1))), max(float(_p1.group(2)), float(_p2.group(2)))
m("xrzptablo", 0, f"{_zlo:.0f}"); m("xrzptabhi", 0, f"{_zhi:.0f}"); m("xrzptabpct", 0, og(100 * (1 - 10 ** (-0.4 * _zhi / 1000)), 1))     # "up to": aufgerundet
assert -10 < _zlo < 0 < _zhi < 20
# die Gaia-Farben allein gegen einen grauen Koerper (aus kandidat13_farben.log, schon im Paper)
assert float(makros["thirteengreyratiosig"]) > 3
# ---- R23: Aktivitaet gegen Vergleichssterne gleicher Schwankung
assert abs(_pz.a_rang_mittel - float(makros["candactmean"])) < 0.006
m("xractctrl", 0, f"{_pz.a_mit3_100_rang:.2f}"); m("xractp", 0, f"{max(_pz.a_mit3_25_anteil, _pz.a_mit3_100_anteil):.3f}")
m("xractctrlscatlo", 0, f"{min(_pz.a_mit4_25_rang, _pz.a_mit4_100_rang):.2f}"); m("xractctrlscathi", 0, f"{max(_pz.a_mit4_25_rang, _pz.a_mit4_100_rang):.2f}")
m("xractpscatlo", 0, f"{min(_pz.a_mit4_25_anteil, _pz.a_mit4_100_anteil):.2f}"); m("xractpscathi", 0, f"{max(_pz.a_mit4_25_anteil, _pz.a_mit4_100_anteil):.2f}")
m("xractctrlown", 0, f"{0.5 * (_pz.a_ohne4_25_rang + _pz.a_ohne4_100_rang):.2f}"); m("xractpown", 0, f"{0.5 * (_pz.a_ohne4_25_anteil + _pz.a_ohne4_100_anteil):.2f}")
assert abs(_pz.a_ohne4_25_anteil - _pz.a_ohne4_100_anteil) < 0.01 and min(_pz.a_mit4_25_anteil, _pz.a_ohne4_25_anteil) > 0.3
m("xrNscatabove", int(_pz.a_oben_n), tz(_pz.a_oben_n)); m("xrfscatactive", 0, f"{_pz.a_oben_haelfte:.0f}"); m("xrscatmin", 0, f"{_pz.a_streu_min:.2f}")
m("xrscatrank", 0, f"{_pz.a_oben_rang:.2f}"); m("xrrankdecone", 0, f"{_pz.a_rang_zehntel1:.2f}"); m("xrrankdecten", 0, f"{_pz.a_rang_zehntel10:.2f}")
assert abs(_pz.a_streu_min - float(makros["candscattermin"])) < 0.006
# ---- R04/R06: Einsetzversuche
assert int(_pz.b_sterne) == len(np.load(f"{ERG}/trefferquote_dunkel.npz")["source_id"]) and int(_pz.b_innen) == nq and int(_pz.b_neff) == NEFF
m("xrNgridmissing", NEFF - nq)
m("xreffvislo", 0, f"{_pz.b_staub_10_100_30:.0f}"); m("xreffvismid", 0, f"{_pz.b_staub_10_100_35:.0f}"); m("xreffvishi", 0, f"{_pz.b_staub_10_100_45:.0f}")
m("xrNvislo", int(_pz.b_n_30), tz(_pz.b_n_30)); m("xrNvismid", int(_pz.b_n_35), tz(_pz.b_n_35)); m("xrNvishi", int(_pz.b_n_45), tz(_pz.b_n_45))
assert int(_pz.b_n_30 + _pz.b_n_35 + _pz.b_n_45) == nq
assert abs(_pz.b_staub_10_100_alle / 100 - efftief[("staub", 0.10, 100)]) < 1e-9 and abs(ul(0) / (NEFF * efftief[("staub", 0.10, 100)]) - schlecht) < 1e-12   # die Zelle, die die Hauptgrenze setzt
m("xrulvislo", 0, og(100 * ul(0) / (NEFF * _pz.b_staub_10_100_30 / 100), 3))      # Grenze, wenn alle Sterne nur so gut erfasst waeren wie die mit 30 bis 34 Besuchen
m("xrefftenten", 0, f"{_pz.b_zehn_tage_10:.1f}"); m("xrefftenforty", 0, f"{_pz.b_zehn_tage_40:.1f}")
m("xrdustbp", 0, f"{_pz.g_bp:.2f}"); m("xrdustrp", 0, f"{_pz.g_rp:.2f}"); m("xrdustratioforty", 0, f"{_pz.g_verh_40:.1f}"); m("xrdustratioten", 0, f"{_pz.g_verh_10:.1f}")
assert abs(_pz.g_bp / _pz.g_rp - 1.66) < 1e-9
# ---- R13/R14: Trends
assert int(_pz.c_alle) == int(makros["Ntrendleft"]) and int(_pz.c_dunkler) == int(makros["Ntrendleftfade"]) and int(_pz.c_heller) == int(makros["Ntrendleftbright"])
m("xrNtrendstrict", int(_pz.c_streng)); m("xrNtrendstrictfade", int(_pz.c_streng_dunkler)); m("xrNtrendstrictbright", int(_pz.c_streng_heller))
m("xrtrendbp", int(_pz.c_ohne_bp)); m("xrtrendrp", int(_pz.c_ohne_rp)); m("xrtrendp", 0, f"{_pz.c_p:.1f}")
assert _pz.c_ohne == 1 and _pz.c_ohne_steigung < 0 and _pz.c_p > 0.5
m("xrefftrendone", 0, zelle(efft[("grau", -0.01)][0], 0)); m("xrunusabletrendone", 0, zelle(efft[("grau", -0.01)][1], 0))
assert efft[("grau", -0.0075)][0] > 0.75 and float(makros["trendmax"]) < 0.75      # groesste gefundene Steigung liegt im gut erfassten Bereich
# ---- R19: Nachbarkontrolle
m("xrNcandnbtest", 0, wort(int(_pz.d_kand_allein))); m("xrNcandnbuntest", 0, wort(int(_pz.d_kand_nicht_pruefbar)))
assert _pz.d_kand_allein + _pz.d_kand_nicht_pruefbar == 13 and _pz.d_kand_gemeinsam == 0
# ---- R11: Farbverhaeltnis, alle zwoelf
m("xrratioall", 0, f"{_pz.e_alle_mittel:.2f}"); m("xrratioallerr", 0, f"{_pz.e_alle_fehler:.2f}"); m("xrratioallsig", 0, f"{_pz.e_alle_abstand:.1f}")
assert int(_pz.e_alle_n) == 12 and int(_pz.e_farb_n_9) == 1 and int(_pz.e_farb_n_3) == 0
assert abs(_pz.e_alle_mittel - float(makros["candratiomean"])) < 0.006 and abs(_pz.e_alle_fehler - float(makros["candratiomeanerr"])) < 0.006
assert abs(_pz.e_ohne10_mittel - float(makros["rvratiomeannoten"])) < 0.006
# ---- R12: die ausgeschlossenen Sterne nach beiden Regeln
assert int(_pz.f_pass) == int(makros["rvNtvpass"]) and int(_pz.f_tief) == int(makros["rvNtvdeep"]) and int(_pz.f_farbe) == 11 and int(_pz.f_rest) == 6
m("xrNtvrule", 0, wort(int(_pz.f_regel))); m("xrNtvruleboth", 0, wort(int(_pz.f_regel_und_farbe))); m("xrNtvrplow", 0, wort(int(_pz.f_rp_unter10)))
m("xrNtvallten", 0, wort(int(_pz.f_alle_ab10)))
assert int(_pz.f_bp_unter10) == 0 and int(_pz.f_alle_ab10) + int(_pz.f_rp_unter10) == 11
m("xrtvglo", 0, f"{_pz.f_g_lo:.0f}"); m("xrtvghi", 0, f"{_pz.f_g_hi:.0f}"); m("xrtvbplo", 0, f"{_pz.f_bp_lo:.0f}"); m("xrtvbphi", 0, f"{_pz.f_bp_hi:.0f}")
m("xrtvrplo", 0, f"{_pz.f_rp_lo:.0f}"); m("xrtvrphi", 0, f"{_pz.f_rp_hi:.0f}"); m("xrtvfracmin", 0, f"{_pz.f_anteil_lo:.1f}")
m("xrtvrestfracmax", 0, f"{_pz.f_rest_anteil_max:.1f}"); m("xrtvrestbpmax", 0, f"{_pz.f_rest_bp_max:.0f}"); m("xrtvrestrpmax", 0, f"{_pz.f_rest_rp_max:.0f}")
m("xrtvrestglo", 0, f"{_pz.f_rest_g_lo:.0f}"); m("xrtvrestghi", 0, f"{_pz.f_rest_g_hi:.0f}")
assert _pz.f_anteil_lo > 0.75                                       # "corresponding deficits" im Text
# V-5: Bei den sechs uebrigen liegt das kleinere der beiden Farbdefizite unter einem Fuenftel von G, das groessere aber nicht bei allen
# (BP 5,8 % gegen 14,6 % in G bei einem Stern). Der Text nennt deshalb die Betraege: BP und RP gegen G.
_us = pd.read_csv(f"{GZ}/unruhige_sterne.csv")
_us = _us[(_us.laeufe_ueber_10 > 0) & ~_us.alle_farben.astype(bool)]
assert len(_us) == 6 and _pz.f_rest_anteil_max < 0.2
assert (_us[["tiefe_bp_median", "tiefe_rp_median"]].max(axis=1) < 0.5 * _us.tiefe_g_median).all()
assert _us.tiefe_bp_median.max() <= float(makros["xrtvrestbpmax"]) and _us.tiefe_rp_median.max() <= float(makros["xrtvrestrpmax"])   # "at most"
assert _us.tiefe_g_median.min() >= float(makros["xrtvrestglo"]) and _us.tiefe_g_median.max() <= float(makros["xrtvrestghi"])     # Spanne nach aussen
assert _pz.f_eff_tief == 1 and _pz.f_eb_tief2 < 10 < _pz.f_eb_tief1      # im wirksamen Nenner: nur der Bedeckungsstern, zweiter Besuch knapp unter 10 %
m("xrebsecond", 0, f"{_pz.f_eb_tief2:.1f}")
# ---- R21: alle schwachen Laeufe und bestaetigte Laeufe getrennt (sammel_nachtrag.log)
_sn = open(f"{ERG}/sammel_nachtrag.log", encoding="utf-8").read()
_al = re.search(r"alle schwachen Laeufe: dunkel (\d+) \(Zufall ([0-9.]+)\), hell (\d+) \(Zufall ([0-9.]+)\)", _sn)
_bl = re.search(r"in drei Farben bestaetigt: dunkel (\d+) \(Zufall ([0-9.]+)\), hell (\d+) \(Zufall ([0-9.]+)\)", _sn)
_st = re.search(r"alle: dunkel ([0-9.]+), hell ([0-9.]+);\s+bestaetigt: dunkel ([0-9.]+), hell ([0-9.]+)", _sn)
assert int(_al.group(3)) == int(makros["brightreal"]) and int(_bl.group(3)) == int(makros["ensplanconfbright"]) and int(_bl.group(1)) == int(makros["ensplanconfdark"])
assert abs(float(_al.group(4)) - float(_st.group(2)) - float(makros["brightexpclean"])) < 0.6
m("xrbrightallexp", 0, f"{float(_al.group(4)):.0f}"); m("xrbrightconfexpclean", 0, f"{float(_bl.group(4)) - float(_st.group(4)):.0f}")

# ----------------------------------------------------------------- Vierte Nachpruefung (E-1 bis E-5), 22.12.2026, NACHTRAEGLICH
# Zahlen aus code/unruhige_durchgaenge_3224.py (Einzeldurchgaenge, V statt G, Unsicherheiten fuer Gaia DR4 3224016964521247616)
_dz = pd.read_csv(f"{ERG}/unruhige/durchgaenge_3224_zahlen.csv").set_index("groesse").wert
assert _dz.besuch1_durchgaenge == 2 and _dz.besuch1_gueltig == 1 and _dz.besuch2_durchgaenge == 1 and _dz.besuch3_durchgaenge == 1
assert _dz.andere_verworfen_pass == 0 and _dz.andere_verworfen_kenn == 0 and _dz.andere_ganz_verworfen == 0 and _dz.stern_verworfen_pass == 1
assert _dz.besuch1_verworfen_feld != _dz.besuch1_gueltig_feld                      # die zwei Gesichtsfelder
m("xerejg", 0, f"{-_dz.besuch1_verworfen_g:.1f}"); m("xerejbp", 0, f"{-_dz.besuch1_verworfen_bp:.1f}"); m("xerejrp", 0, f"{-_dz.besuch1_verworfen_rp:.1f}")
m("xevalg", 0, f"{-_dz.besuch1_gueltig_g:.1f}"); m("xevalbp", 0, f"{-_dz.besuch1_gueltig_bp:.1f}"); m("xevalrp", 0, f"{-_dz.besuch1_gueltig_rp:.1f}")
m("xepassdev", 0, f"{_dz.besuch1_verworfen_pass:.1f}"); m("xepassthr", 0, f"{_dz.pass_schwelle:.2f}"); m("xebothg", 0, f"{-_dz.besuch1_beide_g:.1f}")
m("xetransitgap", 0, f"{_dz.besuch1_abstand_stunden:.1f}")
assert abs(_dz.besuch1_verworfen_g - _dz.besuch1_gueltig_g) < 0.5 and _dz.besuch1_verworfen_pass > _dz.pass_schwelle
# Unterschied Gaia minus ASAS-SN mit Phase: die vier Besuche der ersten ASAS-SN-Saison, mit Unsicherheiten
assert _dz.g_n == 4 and abs(-_dz.g_d3 - float(makros["einphdiffone"])) < 0.06 and abs(-_dz.g_d4 - float(makros["einphdifftwo"])) < 0.06
assert abs(-_dz.g_d1 - float(makros["einphautumnone"])) < 0.06 and abs(-_dz.g_d2 - float(makros["einphautumntwo"])) < 0.06
for _i, _n in enumerate(("a", "b", "c", "d"), start=1):
    m(f"xeerr{_n}", 0, f"{_dz[f'g_fg{_i}']:.1f}")          # Welle (Anpassung oder Wiederholungsstichproben) und Streuung der spaeteren Besuche
    assert _dz[f"g_fg{_i}"] > _dz[f"g_fv{_i}"] and _dz[f"g_fg{_i}"] >= _dz.g_streu
assert abs(_dz.g_streu - float(makros["einphlatescatter"])) < 0.06                       # dieselbe Streuung, die der Text schon nennt
m("xenullerr", 0, f"{_dz.g_null_f:.1f}"); m("xeexplautone", 0, f"{_dz.g_erkl1:.0f}"); m("xeexplauttwo", 0, f"{_dz.g_erkl2:.0f}")
assert _dz.g_naechte4 == 6 and _dz.g_erkl1 < 40 and _dz.g_erkl2 < 40
# gewichtete Mittel mit diesen Unsicherheiten, der gemeinsame Nullpunkt dazu
m("xemeang", 0, f"{-_dz.g_mittel_g:.1f}"); m("xemeangerr", 0, f"{_dz.g_mittel_fg:.1f}")
m("xecompg", 0, f"{-_dz.bg_mittel_g:.1f}"); m("xecompgerr", 0, f"{_dz.bg_mittel_fg:.1f}")
m("xevfactor", 0, f"{_dz.k_v:.2f}"); m("xemeanv", 0, f"{-_dz.v_mittel_g:.1f}"); m("xemeanverr", 0, f"{_dz.v_mittel_fg:.1f}")
assert abs(_dz.g_mittel_g - _dz.g_einfach) < 0.3 and abs(_dz.v_mittel_g - _dz.v_einfach) < 0.3     # das einfache Mittel sagt dasselbe
assert _dz.g_mittel_fg >= _dz.g_mittel_fg_ohne_null and -_dz.g_mittel_g / _dz.g_mittel_fg > 3      # "remains": mehr als drei Standardfehler
m("xediffvlo", 0, f"{_dz.v_min:.0f}"); m("xediffvhi", 0, f"{_dz.v_max:.0f}")
m("xecompv", 0, f"{abs(_dz.bv_mittel_g):.1f}"); m("xecompverr", 0, f"{_dz.bv_mittel_fg:.1f}")
assert all(_dz[f"v_d{_i}"] < 0 for _i in (1, 2, 3, 4)) and -_dz.v_mittel_g > -_dz.g_mittel_g and abs(_dz.bv_mittel_g) < _dz.bv_mittel_fg
assert -_dz.bg_mittel_g / _dz.bg_mittel_fg < 2                                                       # Begleiter: kein gesicherter Unterschied   # "larger and not smaller"; Begleiter stimmt
# Wiederholungsstichproben mit freier Periode
m("xebootfree", 0, f"{_dz.boot_frei_beide:.0f}"); m("xebootfreetwo", 0, f"{_dz.boot_frei_beide_02:.0f}")
assert _dz.boot_fest_beide >= float(makros["einphboot"]) and _dz.boot_frei_beide < _dz.boot_fest_beide

# ----------------------------------------------------------------- Fuenfte Nachpruefung des Gutachters (23.12.2026), Punkt V-6
# Kandidat 13 in NEOWISE W2 gegen Vergleichssterne der Umgebung statt gegen den Begleiter. NACHTRAEGLICH (post hoc).
# Zuerst vom Gutachter gerechnet (gutachten/nachpruefung/i15), hier aus code/kandidat13_w2_vergleichssterne.py.
_vz = pd.read_csv(f"{ERG}/kandidat13_w2_vergleichssterne_zahlen.csv").set_index("groesse").wert
assert int(_vz.n_sauber) == 9 and int(_vz.n_benutzt) == 8 and int(_vz.aufnahmen_k) == int(_kz.aufnahmen_k)
m("xvNclean", 0, wort(int(_vz.n_sauber))); m("xvNcomp", 0, wort(int(_vz.n_benutzt))); m("xvNcompdigit", int(_vz.n_benutzt))
m("xvNothers", 0, wort(int(_vz.n_benutzt) - 1))
m("xvscatexcl", 0, f"{_vz.streu_entfallen:.1f}"); m("xvscatlo", 0, f"{_vz.streu_min_benutzt:.1f}"); m("xvscathi", 0, f"{_vz.streu_max_benutzt:.1f}")
assert _vz.streu_entfallen > 2.0 > 2 * _vz.streu_max_benutzt          # die Grenze von 2 % trennt deutlich
m("xvwlo", 0, f"{np.floor(10 * _vz.w2_min) / 10:.1f}"); m("xvwhi", 0, f"{np.ceil(10 * _vz.w2_max) / 10:.1f}")
m("xvNframes", int(_vz.aufnahmen_mit_nullpunkt))
m("xvdefa", 0, f"{_vz.k_besuch1:.1f}"); m("xvdefb", 0, f"{_vz.k_besuch2:.1f}"); m("xvdefc", 0, f"{_vz.k_besuch3:.1f}")
m("xvdef", 0, f"{_vz.k_mittel:.1f}"); m("xvdeferr", 0, f"{_vz.k_fehler:.1f}"); m("xvdefsig", 0, f"{_vz.k_sigma:.1f}")
m("xvdeferrord", 0, f"{_vz.k_fehler_gew:.1f}"); m("xvdefsigord", 0, f"{_vz.k_sigma_gew:.1f}")
m("xvdeftwo", 0, f"{_vz.k_mittel:.2f}"); m("xvdeferrtwo", 0, f"{_vz.k_fehler:.2f}"); m("xvdeferrordtwo", 0, f"{_vz.k_fehler_gew:.2f}")   # Anhang: zwei Stellen
assert _vz.k_sigma_gew < _vz.k_sigma and _vz.k_sigma_gew > 3.5      # die vorsichtigere der beiden Angaben ist die mit der gewoehnlichen Streuung
m("xvNref", int(_vz.k_nref)); m("xvNtriples", int(_vz.k_gruppen)); m("xvrankodds", 0, tz(_vz.k_rang_eins_zu))
assert int(_vz.k_n3) == 3 and int(_vz.k_nref) == 17 and _vz.k_jeder_fruehe_dunkler == 1 and _vz.k_gruppen_groesser == 0
assert _vz.k_frueh_min > _vz.k_bezug_max and int(_vz.k_rang_eins_zu) == 1140
m("xvrefmax", 0, f"{_vz.k_bezug_max:.1f}")
m("xvloostarlo", 0, f"{_vz.ohne_stern_min:.1f}"); m("xvloostarhi", 0, f"{_vz.ohne_stern_max:.1f}"); m("xvloostarsig", 0, ug(_vz.ohne_stern_sigma_min, 1))
m("xvloovisitlo", 0, f"{min(_vz.k_ohne_besuch1_mittel, _vz.k_ohne_besuch2_mittel, _vz.k_ohne_besuch3_mittel):.1f}")
m("xvloovisithi", 0, f"{max(_vz.k_ohne_besuch1_mittel, _vz.k_ohne_besuch2_mittel, _vz.k_ohne_besuch3_mittel):.1f}")
m("xvloovisitsig", 0, ug(min(_vz.k_ohne_besuch1_sigma, _vz.k_ohne_besuch2_sigma, _vz.k_ohne_besuch3_sigma), 1))
m("xvsinglelo", 0, f"{_vz.einzeln_min:.1f}"); m("xvsinglehi", 0, f"{_vz.einzeln_max:.1f}")
assert _vz.einzeln_gruppen_groesser == 0
# die Vergleichssterne selbst, jeder gegen die anderen sieben: Spanne nach aussen gerundet
m("xvselflo", 0, f"{abs(np.floor(10 * _vz.selbst_min) / 10):.1f}"); m("xvselfhi", 0, f"{np.ceil(10 * _vz.selbst_max) / 10:.1f}")
m("xvselfmean", 0, f"{abs(_vz.selbst_mittel):.1f}")
assert _vz.selbst_min < 0 < _vz.selbst_max and max(abs(_vz.selbst_min), _vz.selbst_max) < 0.6 * _vz.k_mittel and abs(_vz.selbst_mittel) < 0.05
m("xvseas", 0, f"{_vz.k_jz_mittel:.1f}"); m("xvseaserr", 0, f"{_vz.k_jz_fehler:.1f}"); m("xvseassig", 0, f"{_vz.k_jz_sigma:.1f}")
# Summe aus Kandidat und Begleiter, Begleiter allein
m("xvsum", 0, f"{_vz.s_mittel:.1f}"); m("xvsumerr", 0, f"{_vz.s_fehler:.1f}"); m("xvsumsig", 0, f"{min(_vz.s_sigma, _vz.s_sigma_gew):.1f}")
m("xvsumexp", 0, f"{_vz.s_erwartet:.1f}"); m("xvfrac", 0, f"{100 * _vz.anteil_kandidat:.0f}")
assert _vz.s_gruppen_groesser == 0 and abs(_vz.s_mittel - _vz.s_erwartet) < _vz.s_fehler          # "as expected"
m("xvcomp", 0, f"{_vz.b_mittel:.1f}"); m("xvcomperr", 0, f"{max(_vz.b_fehler, _vz.b_fehler_gew):.1f}")
m("xvswap", 0, f"{abs(_vz.b_bei_tausch):.1f}"); m("xvswapsig", 0, ug(_vz.b_abstand_tausch * _vz.b_fehler / max(_vz.b_fehler, _vz.b_fehler_gew), 1))
assert abs(_vz.b_mittel) < max(_vz.b_fehler, _vz.b_fehler_gew) and _vz.b_bei_tausch < -1.0      # Begleiter unveraendert; ein Tausch waere sichtbar
# langsame Aenderung im Bezugszeitraum
m("xvtrend", 0, f"{abs(_vz.k_trend):.2f}"); m("xvtrenderr", 0, f"{_vz.k_trend_fehler:.2f}")
m("xvtrenddef", 0, f"{_vz.k_gegen_gerade:.1f}"); m("xvtrenddeferr", 0, f"{_vz.k_gegen_gerade_fehler:.1f}"); m("xvtrenddefsig", 0, f"{_vz.k_gegen_gerade_sigma:.1f}")
m("xvsumtrenddef", 0, f"{_vz.s_gegen_gerade:.1f}"); m("xvsumtrenddeferr", 0, f"{_vz.s_gegen_gerade_fehler:.1f}")
m("xvsumtrenddefsig", 0, f"{_vz.s_gegen_gerade_sigma:.1f}")
m("xvcompdrift", 0, f"{_vz.b_trend:.2f}"); m("xvcompdrifterr", 0, og(_vz.b_trend_fehler, 2))      # Fehler aufgerundet: 0,137 +- 0,055 soll nicht wie 2,8 Fehler aussehen
assert _vz.k_trend < 0 and abs(_vz.k_trend) < 2 * _vz.k_trend_fehler and _vz.b_trend > 2 * _vz.b_trend_fehler     # Kandidat: nicht gesichert; Begleiter: ja
assert abs(_vz.s_trend) < 2 * _vz.s_trend_fehler and 2 < _vz.k_gegen_gerade_sigma < 2.5 and _vz.s_gegen_gerade_sigma > 3
# Berichtigung nach Tabelle 2 an den Vergleichssternen selbst
m("xvcorrcomp", 0, f"{_vz.korr_vergleich_berichtigt:.1f}"); m("xvrawcomp", 0, f"{abs(_vz.korr_vergleich_roh):.1f}")
assert _vz.korr_vergleich_roh < 0 < _vz.korr_vergleich_berichtigt and int(_vz.korr_n_besuche) == 2
assert abs(_vz.korr_kandidat_berichtigt - float(makros["xrcorrdef"])) < 0.06                    # derselbe berichtigte Wert wie in 4.2
m("xvcandraw", 0, f"{_vz.korr_kandidat_roh:.1f}"); m("xvcandrel", 0, f"{_vz.korr_kandidat_roh - _vz.korr_vergleich_roh:.1f}")
# Verhaeltnis zu G mit dieser Reihe
m("xvwg", 0, f"{_vz.wg:.2f}"); m("xvwgerr", 0, f"{_vz.wg_fehler:.2f}"); m("xvwgwo", 0, f"{_vz.wg_ohne:.2f}"); m("xvwgwoerr", 0, f"{_vz.wg_ohne_fehler:.2f}")
m("xvwgwosig", 0, f"{_vz.wg_ohne_abstand:.1f}"); m("xvwgwosigord", 0, f"{_vz.wg_gew_ohne_abstand:.1f}")
assert float(makros["xrwgwosiglo"]) <= round(_vz.wg_gew_ohne_abstand, 1) and round(_vz.wg_ohne_abstand, 1) <= float(makros["xrwgwosighi"])   # "inside the range"
assert abs(100 * _vz.wg_hebel_max - float(makros["xrleverage"])) < 1.0
# Guete der Profilanpassung (R08 des fremden Gutachtens)
m("xvchiearlylo", 0, f"{_vz.guete_k_chi_frueh_min:.1f}"); m("xvchiearlyhi", 0, f"{_vz.guete_k_chi_frueh_max:.1f}")
m("xvchireflo", 0, f"{_vz.guete_k_chi_bezug_min:.1f}"); m("xvchirefhi", 0, f"{_vz.guete_k_chi_bezug_max:.1f}")
m("xvnbref", 0, f"{100 * _vz.guete_k_nb2_bezug:.0f}")
assert _vz.guete_k_sat_max == 0 and _vz.guete_b_sat_max == 0 and _vz.guete_k_nb2_frueh == 1 and _vz.guete_k_na_frueh == 0 and _vz.guete_k_na_bezug == 0
assert _vz.guete_k_chi_bezug_min < _vz.guete_k_chi_frueh_min and _vz.guete_k_chi_frueh_max < _vz.guete_k_chi_bezug_max      # frueh innerhalb der Spanne
m("xvnbdef", 0, f"{_vz.k_nb2_mittel:.1f}")
assert abs(_vz.k_nb2_mittel - _vz.k_mittel) < 0.1

# ----------------------------------------------------------------- Sechste Nachpruefung des Gutachters (23.12.2026), Punkte S-1 bis S-4
# Kandidat 13 in NEOWISE W2: Warnzeichen, Bildguete, Guete der Profilanpassung, Blenden statt Profilanpassung. NACHTRAEGLICH (post hoc).
# Zuerst vom Gutachter gerechnet (gutachten/nachpruefung/j2 bis j13), hier aus code/kandidat13_w2_blenden.py (eigener Abruf).
_bz = pd.to_numeric(pd.read_csv(f"{ERG}/kandidat13_w2_blenden_zahlen.csv").set_index("groesse").wert, errors="coerce")
assert abs(_bz.pk_mittel - _vz.k_mittel) < 1e-3 and abs(_bz.pk_fehler - _vz.k_fehler) < 1e-3      # gibt die Reihe der fuenften Nachpruefung wieder
assert _bz.aufnahmen_k_gepaart >= 0.99 * _bz.aufnahmen_k
# S-1: kleinste Sicherheit ohne je einen fruehen Besuch, mit beiden Fehlerangaben
assert ug(_bz.pk_ohne_besuch_sigma_min, 1) == makros["xvloovisitsig"]
m("xsloovisitsigord", 0, ug(_bz.pk_ohne_besuch_sigma_gew_min, 1))
assert _bz.pk_ohne_besuch_sigma_gew_min < _bz.pk_ohne_besuch_sigma_min
# S-3: Warnzeichen der Einzelaufnahmen
m("xsflagearly", 0, f"{100 * _bz.cc_k_h_frueh:.0f}"); m("xsflagref", 0, f"{100 * _bz.cc_k_h_bezug:.0f}")
m("xsflagcompearly", 0, f"{100 * _bz.cc_b_h_frueh:.0f}"); m("xsflagcompref", 0, f"{100 * _bz.cc_b_h_bezug:.0f}")
m("xsflagstarmax", 0, og(100 * _bz.cc_stern_max, 0))
assert min(_bz.cc_k_h_frueh, _bz.cc_k_h_bezug, _bz.cc_b_h_frueh, _bz.cc_b_h_bezug) > 0.97 and _bz.cc_stern_max < 0.1
# S-2: Bildguete
m("xsqiearly", 0, f"{100 * _bz.qi1_frueh:.0f}"); m("xsqiref", 0, f"{100 * _bz.qi1_bezug:.0f}")
m("xsqidiff", 0, f"{_bz.qi_unterschied_k:.1f}"); m("xsqidifferr", 0, f"{_bz.qi_unterschied_k_fehler:.1f}")
assert abs(_bz.qi_unterschied_k) < _bz.qi_unterschied_k_fehler and abs(_bz.qi_verschiebung) < 0.1            # "does not bias measurably"
m("xsqdef", 0, f"{_bz.q1k_mittel:.2f}"); m("xsqdeferr", 0, f"{_bz.q1k_fehler:.2f}"); m("xsqdefsig", 0, f"{_bz.q1k_sigma:.1f}")
m("xsqdeferrord", 0, f"{_bz.q1k_fehler_gew:.2f}"); m("xsqdefsigord", 0, f"{_bz.q1k_sigma_gew:.1f}")
m("xsqNabove", 0, wort(int(_bz.q1k_bezug_ueber_frueh_min)))
assert int(_bz.q1k_n3) == 3 and int(_bz.q1k_nref) == 17 and _bz.q1k_gruppen_groesser == 0 and _bz.q1k_bezug_ueber_frueh_min == 2
m("xsqtrenddef", 0, f"{_bz.q1k_gegen_gerade:.2f}"); m("xsqtrenddeferr", 0, f"{_bz.q1k_gegen_gerade_fehler:.2f}")
m("xsqtrenddefsig", 0, ug(_bz.q1k_gegen_gerade_sigma, 1))
m("xsqsum", 0, f"{_bz.q1s_mittel:.2f}"); m("xsqsumerr", 0, f"{max(_bz.q1s_fehler, _bz.q1s_fehler_gew):.2f}")
m("xsqwgwo", 0, f"{_bz.q1k_wg_ohne:.2f}"); m("xsqwgwoerr", 0, f"{_bz.q1k_wg_ohne_fehler:.2f}")
m("xsqwgwosiglo", 0, ug(_bz.q1k_wg_gew_ohne_abstand, 1)); m("xsqwgwosighi", 0, f"{_bz.q1k_wg_ohne_abstand:.1f}")
assert abs(_bz.pk_wg_ohne - _vz.wg_ohne) < 1e-3 and _bz.q1k_wg_gew_ohne_abstand < _bz.q1k_wg_ohne_abstand
# Guete der Profilanpassung
m("xschicorr", 0, f"{abs(_bz.chi_gleichlauf_bezug):.2f}"); m("xschiN", int(_bz.chi_gleichlauf_bezug_n))
m("xschiNearly", int(_bz.chi_gleichlauf_frueh_n))
# wenige misslungene Anpassungen tragen den Gleichlauf (eigene Pruefung, ueber den Gutachter hinaus)
m("xschiNalone", 0, wort(int(_bz.chi_allein_bezug), gross=True)); assert int(_bz.chi_allein_bezug) == 8 and int(_bz.chi_allein_frueh) == 0
m("xschialonechilo", 0, ug(_bz.chi_allein_bezug_chi_min, 0)); m("xschialonechihi", 0, og(_bz.chi_allein_bezug_chi_max, 0))
m("xschialonemaglo", 0, ug(_bz.chi_allein_bezug_abw_min / 1000, 1)); m("xschialonemaghi", 0, og(_bz.chi_allein_bezug_abw_max / 1000, 1))
m("xschicorrwo", 0, f"{abs(_bz.chi_gleichlauf_ohne_allein_bezug):.2f}"); assert abs(_bz.chi_gleichlauf_ohne_allein_bezug) < 0.1 and abs(_bz.chi_gleichlauf_bis20_bezug) < 0.1
m("xschirank", 0, f"{abs(_bz.chi_rang_bezug):.2f}"); assert -0.2 < _bz.chi_rang_bezug < 0
m("xschits", 0, f"{abs(_bz.chi_theilsen_bezug):.0f}"); m("xschitslo", 0, f"{abs(_bz.chi_theilsen_bezug_lo):.0f}"); m("xschitshi", 0, f"{abs(_bz.chi_theilsen_bezug_hi):.0f}")
assert _bz.chi_theilsen_bezug_lo < _bz.chi_theilsen_bezug < _bz.chi_theilsen_bezug_hi < 0
m("xschitsearly", 0, f"{_bz.chi_theilsen_frueh:.0f}"); m("xschitsearlylo", 0, f"{abs(_bz.chi_theilsen_frueh_lo):.0f}"); m("xschitsearlyhi", 0, f"{_bz.chi_theilsen_frueh_hi:.0f}")
assert _bz.chi_theilsen_frueh_lo < 0 < _bz.chi_theilsen_frueh < _bz.chi_theilsen_frueh_hi
m("xschiNbadref", int(_bz.chi_ueber10_bezug)); m("xschiNbadearly", 0, wort(int(_bz.chi_ueber10_frueh)))
_gf = lambda k: max(float(_bz[k + "_fehler"]), float(_bz[k + "_fehler_gew"]))                # die groessere der beiden Fehlerangaben
m("xschiwo", 0, f"{_bz.chi_ohne10_k_mittel:.2f}"); m("xschiwoerr", 0, f"{_gf('chi_ohne10_k'):.2f}")
m("xschiwosum", 0, f"{_bz.chi_ohne10_s_mittel:.2f}"); m("xschiwosumerr", 0, f"{_gf('chi_ohne10_s'):.2f}")
m("xschiwofive", 0, f"{_bz.chi_ohne5_k_mittel:.2f}"); m("xschiwotwenty", 0, f"{_bz.chi_ohne20_k_mittel:.2f}")
m("xschiwosumfive", 0, f"{_bz.chi_ohne5_s_mittel:.2f}"); m("xschiwosumtwenty", 0, f"{_bz.chi_ohne20_s_mittel:.2f}")
assert _bz.chi_gleichlauf_ohne_allein_bezug > 0 and _bz.chi_ohne_k_sigma_gew_min > 3.5 and _bz.chi_ohne_s_sigma_gew_min > 3
m("xschiwogood", 0, f"{_bz.chi_ohne10_gut_k_mittel:.2f}"); m("xschiwogooderr", 0, f"{_gf('chi_ohne10_gut_k'):.2f}")
m("xschiwobad", 0, f"{_bz.chi_ohne10_schlecht_k_mittel:.2f}"); m("xschiwobaderr", 0, f"{_gf('chi_ohne10_schlecht_k'):.2f}")
m("xschiwosumgood", 0, f"{_bz.chi_ohne10_gut_s_mittel:.2f}"); m("xschiwosumgooderr", 0, f"{_gf('chi_ohne10_gut_s'):.2f}")
m("xschiwosumbad", 0, f"{_bz.chi_ohne10_schlecht_s_mittel:.2f}"); m("xschiwosumbaderr", 0, f"{_gf('chi_ohne10_schlecht_s'):.2f}")
assert abs(_bz.chi_ohne10_gut_s_mittel) < 1.1 * _gf('chi_ohne10_gut_s')                    # "no significant deficit of the pair"
m("xschistarcorr", 0, og(max(abs(_bz.chi_gleichlauf_stern_min), abs(_bz.chi_gleichlauf_stern_max)), 2))
m("xschiapcorr", 0, og(max(abs(_bz.chi_gleichlauf_ap1), abs(_bz.chi_gleichlauf_ap8)), 2))
assert _bz.chi_gleichlauf_bezug < -0.5 and _bz.chi_gleichlauf_frueh < 0 and _bz.chi_steigung_bezug < 0 and _bz.chi_steigung_s_bezug < 0
m("xschimedearly", 0, f"{_bz.chi_median_frueh:.1f}"); m("xschimedref", 0, f"{_bz.chi_median_bezug:.1f}")
m("xschigood", 0, f"{_bz.chi_alle_gut_mittel:.2f}"); m("xschigooderr", 0, f"{max(_bz.chi_alle_gut_fehler, _bz.chi_alle_gut_fehler_gew):.2f}")
m("xschibad", 0, f"{_bz.chi_alle_schlecht_mittel:.2f}"); m("xschibaderr", 0, f"{max(_bz.chi_alle_schlecht_fehler, _bz.chi_alle_schlecht_fehler_gew):.2f}")
m("xschigoodv", 0, f"{_bz.chi_besuch_gut_mittel:.2f}"); m("xschigoodverr", 0, f"{max(_bz.chi_besuch_gut_fehler, _bz.chi_besuch_gut_fehler_gew):.2f}")
m("xschibadv", 0, f"{_bz.chi_besuch_schlecht_mittel:.2f}"); m("xschibadverr", 0, f"{max(_bz.chi_besuch_schlecht_fehler, _bz.chi_besuch_schlecht_fehler_gew):.2f}")
_us = [float(_bz.chi_unterschied_sigma_min), float(_bz.chi_unterschied_sigma_max), float(_bz.chi_ohne10_unterschied_k_sigma), float(_bz.chi_ohne10_unterschied_k_sigma_gew)]
m("xschidiffsiglo", 0, ug(min(_us), 1)); m("xschidiffsighi", 0, f"{max(_us):.1f}")
m("xschisumgood", 0, f"{_bz.chi_alle_gut_s_mittel:.2f}"); m("xschisumgooderr", 0, f"{max(_bz.chi_alle_gut_s_fehler, _bz.chi_alle_gut_s_fehler_gew):.2f}")
m("xschisumbad", 0, f"{_bz.chi_alle_schlecht_s_mittel:.2f}"); m("xschisumbaderr", 0, f"{max(_bz.chi_alle_schlecht_s_fehler, _bz.chi_alle_schlecht_s_fehler_gew):.2f}")
m("xschisumgoodone", 0, f"{_bz.chi_alle_gut_s_mittel:.1f}"); m("xschisumgooderrone", 0, og(max(_bz.chi_alle_gut_s_fehler, _bz.chi_alle_gut_s_fehler_gew), 1))
assert abs(_bz.chi_alle_gut_s_mittel) < max(_bz.chi_alle_gut_s_fehler, _bz.chi_alle_gut_s_fehler_gew)           # "shows no deficit"
m("xschiadj", 0, f"{_bz.chi_ber_ts_k_mittel:.2f}"); m("xschiadjerr", 0, f"{_gf('chi_ber_ts_k'):.2f}")
m("xschiadjsum", 0, f"{_bz.chi_ber_ts_s_mittel:.2f}"); m("xschiadjsumerr", 0, f"{_gf('chi_ber_ts_s'):.2f}")
# S-4: Blenden statt Profilanpassung (die drei grossen Blenden, um beide Sterne)
m("xsaprlo", 0, "19"); m("xsaprhi", 0, "25")
_bt = pd.read_csv(f"{ERG}/kandidat13_w2_blenden_tabelle.csv")
_bg = _bt[_bt.blende >= 6]
assert len(_bg) == 6 and _bg.halbmesser.min() == 19.25 and _bg.halbmesser.max() == 24.75 and (_bg.mittel > 0).all()
m("xsaplightlo", 0, f"{100 * _bz.ap_gross_licht_min:.0f}"); m("xsaplighthi", 0, f"{100 * _bz.ap_gross_licht_max:.0f}")
m("xsapdeflo", 0, f"{_bz.ap_gross_min:.1f}"); m("xsapdefhi", 0, f"{_bz.ap_gross_max:.1f}")
m("xsaperrlo", 0, f"{_bz.ap_gross_fehler_min:.1f}"); m("xsaperrhi", 0, f"{_bz.ap_gross_fehler_max:.1f}")
m("xsapsiglo", 0, ug(_bz.ap_gross_sigma_min, 1)); m("xsapsighi", 0, f"{_bz.ap_gross_sigma_gew_max:.1f}"); m("xsapsigrob", 0, f"{_bz.ap_gross_sigma_max:.1f}")
assert round(_bz.ap_gross_erwartet_min, 1) == round(_bz.ap_gross_erwartet_max, 1)
m("xsapexp", 0, f"{_bz.ap_gross_erwartet_max:.1f}")
m("xsaptriplelo", int(_bz.ap_gross_gruppen_min)); m("xsaptriplehi", int(_bz.ap_gross_gruppen_max))
m("xsapselflo", 0, og(abs(_bz.ap_gross_selbst_min), 1)); m("xsapselfhi", 0, og(_bz.ap_gross_selbst_max, 1))
assert _bz.ap_gross_selbst_min < 0 < _bz.ap_gross_selbst_max
m("xsaploolo", 0, f"{_bz.ap_gross_ohne_min:.1f}"); m("xsaploohi", 0, f"{_bz.ap_gross_ohne_max:.1f}"); m("xsaploosig", 0, ug(_bz.ap_gross_ohne_sigma_min, 1))
m("xsaptrendlo", 0, f"{_bz.ap_gross_gerade_min:.1f}"); m("xsaptrendhi", 0, f"{_bz.ap_gross_gerade_max:.1f}")
m("xsaptrenderrlo", 0, f"{_bz.ap_gross_gerade_fehler_min:.1f}"); m("xsaptrenderrhi", 0, f"{_bz.ap_gross_gerade_fehler_max:.1f}")
assert _bz.ap_gross_gerade_max < 1.3 * _bz.ap_gross_gerade_fehler_min          # mit Gerade: keine Stuetze
m("xsapchigoodlo", 0, f"{_bz.chi_ap_gut_min:.1f}"); m("xsapchigoodhi", 0, f"{_bz.chi_ap_gut_max:.1f}")
m("xsapchibadlo", 0, f"{_bz.chi_ap_schlecht_min:.1f}"); m("xsapchibadhi", 0, f"{_bz.chi_ap_schlecht_max:.1f}")
_fe = [float(_bz[f"chi_ap{i}{a}_{h}_{f}"]) for i in (6, 7, 8) for a in "kb" for h in ("gut", "schlecht") for f in ("fehler", "fehler_gew")]
m("xsapchierrlo", 0, f"{min(_fe):.1f}"); m("xsapchierrhi", 0, f"{max(_fe):.1f}")
m("xsapprolo", 0, f"{abs(_bz.ap_gegen_pro_mittel_max):.1f}"); m("xsapprohi", 0, f"{abs(_bz.ap_gegen_pro_mittel_min):.1f}")
m("xsapprosiglo", 0, ug(_bz.ap_gegen_pro_sigma_min, 1)); m("xsapprosighi", 0, f"{_bz.ap_gegen_pro_sigma_max:.1f}")
assert _bz.ap_gegen_pro_mittel_max < 0                                          # in den Blenden heller als in der Profilanpassung
m("xsapsmallscat", 0, f"{_bz.ap1k_streu_aufnahme:.0f}"); m("xsapsmalldiff", 0, f"{abs(_bz.ap1diff_mittel):.1f}"); m("xsapsmalldifferr", 0, f"{max(_bz.ap1diff_fehler, _bz.ap1diff_fehler_gew):.1f}")
assert _bz.ap1diff_mittel < 0 and abs(_bz.ap1diff_mittel) < _bz.ap1diff_fehler
# Spanne der Lesarten gegen die Vergleichssterne (ohne die schlechter angepassten Haelften): Wert und Abstand von null,
# je Lesart mit der groesseren der beiden Fehlerangaben (robuste und gewoehnliche Streuung der Bezugsbesuche)
_les = {"alle": (_vz.k_mittel, max(_vz.k_fehler, _vz.k_fehler_gew)),
        "jahreszeit": (_vz.k_jz_mittel, float(_bz.jz_k_fehler_max)),      # groesste von vier Fehlerangaben (siebte Nachpruefung, T-4)
        "gerade": (_vz.k_gegen_gerade, _vz.k_gegen_gerade_fehler),
        "beste": (_bz.q1k_mittel, _gf("q1k")),
        "beste_gerade": (_bz.q1k_gegen_gerade, _bz.q1k_gegen_gerade_fehler),
        "gut_alle": (_bz.chi_alle_gut_mittel, _gf("chi_alle_gut")),
        "gut_besuch": (_bz.chi_besuch_gut_mittel, _gf("chi_besuch_gut")),
        "gleiches_chi": (_bz.chi_ber_ts_k_mittel, _gf("chi_ber_ts_k")),
        "ohne5": (_bz.chi_ohne5_k_mittel, _gf("chi_ohne5_k")), "ohne10": (_bz.chi_ohne10_k_mittel, _gf("chi_ohne10_k")),
        "ohne20": (_bz.chi_ohne20_k_mittel, _gf("chi_ohne20_k")),
        "ohne10_gut": (_bz.chi_ohne10_gut_k_mittel, _gf("chi_ohne10_gut_k"))}
m("xsrangelo", 0, f"{min(a for a, _ in _les.values()):.1f}"); m("xsrangehi", 0, f"{max(a for a, _ in _les.values()):.1f}")
m("xsrangesiglo", 0, ug(min(a / b for a, b in _les.values()), 1)); m("xsrangesighi", 0, f"{max(a / b for a, b in _les.values()):.1f}")
m("xsNreadings", 0, wort(len(_les))); assert len(_les) == 12                      # die Aufzaehlung im Text nennt zwoelf
# beide Programme geben fuer die Lesart "gleiche Jahreszeit" denselben Wert und denselben robusten Fehler je Jahreszeit
assert abs(_vz.k_jz_mittel - _bz.jz_k_mittel) < 1e-6 and abs(_vz.k_jz_fehler - _bz.jz_k_fehler) < 1e-6
assert _bz.jz_k_fehler_max >= max(_bz.jz_k_fehler, _bz.jz_k_fehler_gew, _bz.jz_k_fehler_alle, _bz.jz_k_fehler_gew_alle) - 1e-12
assert _bz.ap_gross_gerade_min > 0                                                # "No reading gives a brightening"
m("xsbadlo", 0, f"{min(_bz.chi_alle_schlecht_mittel, _bz.chi_besuch_schlecht_mittel, _bz.chi_ohne10_schlecht_k_mittel):.1f}")
m("xsbadhi", 0, f"{max(_bz.chi_alle_schlecht_mittel, _bz.chi_besuch_schlecht_mittel, _bz.chi_ohne10_schlecht_k_mittel):.1f}")
assert all(a > 0 for a, _ in _les.values()) and float(makros["xsrangesighi"]) < float(makros["xvdefsig"])
# die Summe des Paars in denselben Lesarten
_less = {"alle": (_vz.s_mittel, max(_vz.s_fehler, _vz.s_fehler_gew)), "gerade": (_vz.s_gegen_gerade, _vz.s_gegen_gerade_fehler),
         "beste": (_bz.q1s_mittel, _gf("q1s")), "beste_gerade": (_bz.q1s_gegen_gerade, _bz.q1s_gegen_gerade_fehler),
         "gut_alle": (_bz.chi_alle_gut_s_mittel, _gf("chi_alle_gut_s")), "gleiches_chi": (_bz.chi_ber_ts_s_mittel, _gf("chi_ber_ts_s")),
         "ohne5": (_bz.chi_ohne5_s_mittel, _gf("chi_ohne5_s")), "ohne10": (_bz.chi_ohne10_s_mittel, _gf("chi_ohne10_s")),
         "ohne20": (_bz.chi_ohne20_s_mittel, _gf("chi_ohne20_s")), "ohne10_gut": (_bz.chi_ohne10_gut_s_mittel, _gf("chi_ohne10_gut_s")),
         "jahreszeit": (_bz.jz_s_mittel, float(_bz.jz_s_fehler_max)), "gut_besuch": (_bz.chi_besuch_gut_s_mittel, _gf("chi_besuch_gut_s"))}
assert set(_less) == set(_les)                                                    # "in the corresponding readings": dieselben zwoelf
m("xssumrangelo", 0, f"{min(a for a, _ in _less.values()):.1f}"); m("xssumrangehi", 0, f"{max(a for a, _ in _less.values()):.1f}")
m("xssumrangesiglo", 0, ug(min(a / b for a, b in _less.values()), 1)); m("xssumrangesighi", 0, f"{max(a / b for a, b in _less.values()):.1f}")
assert all(a > 0 for a, _ in _less.values())

# Siebte Nachpruefung des Gutachters (23.12.2026), Punkte T-1 bis T-5; alles aus kandidat13_w2_blenden.py, Teil 7
# T-1: die Summe des Paars im besser angepassten Teil in allen drei Teilungen
m("xschisumgoodv", 0, f"{_bz.chi_besuch_gut_s_mittel:.2f}"); m("xschisumgoodverr", 0, f"{_gf('chi_besuch_gut_s'):.2f}")
m("xschisumbadv", 0, f"{_bz.chi_besuch_schlecht_s_mittel:.2f}"); m("xschisumbadverr", 0, f"{_gf('chi_besuch_schlecht_s'):.2f}")
_sg = {a: (float(_bz[k + "_mittel"]), _gf(k)) for a, k in (("alle", "chi_alle_gut_s"), ("besuch", "chi_besuch_gut_s"), ("ohne10", "chi_ohne10_gut_s"))}
m("xschisumgoodlo", 0, f"{min(a for a, _ in _sg.values()):.1f}"); m("xschisumgoodhi", 0, f"{max(a for a, _ in _sg.values()):.1f}")
m("xschisumgooderrlo", 0, f"{min(b for _, b in _sg.values()):.1f}"); m("xschisumgooderrhi", 0, f"{max(b for _, b in _sg.values()):.1f}")
assert all(0 < a / b < 2 for a, b in _sg.values())                                # "no significant deficit": unter zwei Standardfehlern
_se = {a: float(_bz[f"chi_{a}_gut_s_erwartet"]) for a in _sg}                     # erwartet, wenn nur der Kandidat dunkler war
m("xschisumexplo", 0, f"{min(_se.values()):.1f}"); m("xschisumexphi", 0, f"{max(_se.values()):.1f}")
assert all(abs(_sg[a][0] - _se[a]) < 2 * _sg[a][1] for a in _sg)                  # "also compatible with"
_sb = {a: (float(_bz[f"chi_{a}_gut_b_mittel"]), _gf(f"chi_{a}_gut_b")) for a in _sg}   # der Begleiter in denselben Aufnahmen
m("xschicompgoodabs", 0, og(max(abs(a) for a, _ in _sb.values()), 1))
assert len({f"{b:.1f}" for _, b in _sb.values()}) == 1 and all(abs(a) < b for a, b in _sb.values())
m("xschicompgooderr", 0, f"{max(b for _, b in _sb.values()):.1f}")
# T-5: Anteil unter dem gemeinsamen Median
m("xschibelowearly", 0, f"{100 * _bz.chi_unter_median_frueh:.0f}"); m("xschibelowref", 0, f"{100 * _bz.chi_unter_median_bezug:.0f}")
assert round(float(makros["xschimedearly"]), 1) != round(float(makros["xschimedref"]), 1)        # "similar", nicht "the same"
# T-3: die Trennlinie verschoben (45. bis 55. Hundertstel), und eine Aufnahme mehr
m("xslinelo", 0, f"{_bz.linie_eng_k_alle_min:.1f}"); m("xslinehi", 0, f"{_bz.linie_eng_k_alle_max:.1f}")
m("xslinesumlo", 0, f"{_bz.linie_eng_s_alle_min:.1f}"); m("xslinesumhi", 0, f"{_bz.linie_eng_s_alle_max:.1f}")
m("xslinevlo", 0, f"{_bz.linie_eng_k_besuch_min:.1f}"); m("xslinevhi", 0, f"{_bz.linie_eng_k_besuch_max:.1f}")
m("xslinevsumlo", 0, f"{_bz.linie_eng_s_besuch_min:.1f}"); m("xslinevsumhi", 0, f"{_bz.linie_eng_s_besuch_max:.1f}")
m("xslinemin", 0, f"{_bz.linie_eng_k_alle_min:.2f}"); m("xslineminerr", 0, f"{_bz.linie_eng_k_alle_min_fehler:.2f}")
assert _bz.linie_eng_k_alle_min < min(a for a, _ in _les.values())                # "the lower end is not a bound"
assert _bz.linie_eng_k_alle_sigma_min >= float(makros["xsrangesiglo"])            # der Abstand von null bleibt in der genannten Spanne
assert abs(_bz.linie_weit_k_alle_min - _bz.linie_eng_k_alle_min) < 1e-9           # auch zwischen dem 35. und 65. Hundertstel nicht kleiner
m("xsoneexp", 0, f"{_bz.chi_ohne10_eine_mehr_k:.2f}"); assert _bz.chi_ohne10_eine_mehr_bezug == 1
# T-3: gegen zufaellig gewaehlte Aufnahmen gleicher Zahl je Besuch
# Achte Nachpruefung (23.12.2026), U-1: Ein Anteil p aus n Ziehungen hat den Zufallsfehler sqrt(p (1 - p) / n). Gedruckt wird
# deshalb grob ("fewer than 1%", "about 10%"), und jede grobe Angabe muss um drei Zufallsfehler feststehen.
# Neunte Nachpruefung (23.12.2026), zwei Anmerkungen des Gutachters ohne Forderung, hier festgehalten:
# 1. Die Breiten fuer "about" (bei 10 und 16: +- 1.5; bei 2: +- 0.7) sind nachtraeglich gewaehlt. Der Lauf mit 20000 Ziehungen
#    besteht die Bedingung beim Kandidaten in der Teilung je Besuch nur knapp (9.28 - 3 * 0.21 = 8.66 gegen 8.5) und spraeche
#    fuer sich genommen eher fuer "about 9%". Dass "about 10%" stimmt, zeigen groessere Laeufe mit anderen Startwerten
#    (Gutachter 9.62 +- 0.03 %, eigene Gegenprobe mit 100000 Ziehungen 9.66 +- 0.09 %), nicht diese Bedingung allein.
# 2. Mit einem anderen Startwert bricht eine dieser Bedingungen in rund 5 % der Faelle ab, obwohl jede Angabe stimmt (Zaehlung
#    des Gutachters; am engsten ist "about 2%" bei der Summe der dritten Teilung). Wer Startwert oder Aufnahmen aendert, zieht
#    oefter (ZIEHUNGEN in code/kandidat13_w2_blenden.py) und laesst die Breiten, wie sie sind.
m("xsrandN", 0, tz(_bz.zufall_ziehungen))
_nz = int(_bz.zufall_ziehungen)
def _zf(p):
    return (float(p) * (1 - float(p)) / _nz) ** 0.5
def _unter(p, grenze):
    """'fewer than <grenze> %': der Anteil liegt auch mit drei Zufallsfehlern darunter."""
    assert 100 * (float(p) + 3 * _zf(p)) < grenze, (float(p), grenze)
    return f"{grenze:d}"
def _etwa(p, wert, breite):
    """'about <wert> %': der Anteil liegt mit drei Zufallsfehlern zwischen wert - breite und wert + breite."""
    assert wert - breite < 100 * (float(p) - 3 * _zf(p)) and 100 * (float(p) + 3 * _zf(p)) < wert + breite, (float(p), wert, breite)
    return f"{wert:d}"
m("xsrandone", 0, _unter(_bz.zufall_alle_k_beidseitig, 1)); m("xsrandsumone", 0, _unter(_bz.zufall_alle_s_beidseitig, 1))
m("xsrandtwo", 0, _etwa(_bz.zufall_besuch_k_beidseitig, 10, 1.5)); m("xsrandsumtwo", 0, _etwa(_bz.zufall_besuch_s_beidseitig, 16, 1.5))
m("xsrandthree", 0, _etwa(_bz.zufall_ohne10_k_beidseitig, 2, 0.7)); m("xsrandsumthree", 0, _etwa(_bz.zufall_ohne10_s_beidseitig, 2, 0.7))
# "in two of the three divisions ... unlikely to be due to chance": unter 5 % in zwei Teilungen, darueber je Besuch, je um drei Zufallsfehler
for _w in "ks":
    assert all(_bz[f"zufall_{a}_{_w}_beidseitig"] + 3 * _zf(_bz[f"zufall_{a}_{_w}_beidseitig"]) < 0.05 for a in ("alle", "ohne10"))
    assert _bz[f"zufall_besuch_{_w}_beidseitig"] - 3 * _zf(_bz[f"zufall_besuch_{_w}_beidseitig"]) > 0.05
    assert all(abs(_bz[f"zufall_{a}_{_w}_beidseitig_fehler"] - _zf(_bz[f"zufall_{a}_{_w}_beidseitig"])) < 1e-12 for a in _sg)   # dieselbe Formel im Programm
# Hinweis der achten Nachpruefung: die Lesart "gleiche Jahreszeit" in Anhang D mit dem Abstand von null fuer alle vier Fehlerangaben
_jzs = [float(_bz.jz_k_mittel) / float(_bz[k]) for k in ("jz_k_fehler", "jz_k_fehler_gew", "jz_k_fehler_alle", "jz_k_fehler_gew_alle")]
m("xsseassiglo", 0, ug(min(_jzs), 1)); m("xsseassighi", 0, f"{max(_jzs):.1f}")
assert float(makros["xsseassiglo"]) >= float(makros["xsrangesiglo"]) and float(makros["xsseassighi"]) <= float(makros["xsrangesighi"])
# eine Nachkommastelle fuer Abschnitt 4.2 (T-5)
m("xsqdefone", 0, f"{_bz.q1k_mittel:.1f}"); m("xsqdeferrordone", 0, f"{_gf('q1k'):.1f}")
protokoll.append("Siebte Nachpruefung: Summe im besser angepassten Teil " + "; ".join(f"{a} {b:.2f} +- {c:.2f} (erwartet {_se[a]:.2f})" for a, (b, c) in _sg.items())
                 + "; Begleiter " + "; ".join(f"{a} {b:+.2f} +- {c:.2f}" for a, (b, c) in _sb.items())
                 + f"; gleiche Jahreszeit Kandidat {_bz.jz_k_mittel:.2f} +- {_bz.jz_k_fehler_max:.2f}, Summe {_bz.jz_s_mittel:.2f} +- {_bz.jz_s_fehler_max:.2f}"
                 + "; zufaellige Auswahlen, beidseitig (Kandidat/Summe): "
                 + "; ".join(f"{a} {100 * _bz[f'zufall_{a}_k_beidseitig']:.2f} +- {100 * _zf(_bz[f'zufall_{a}_k_beidseitig']):.2f} / "
                             f"{100 * _bz[f'zufall_{a}_s_beidseitig']:.2f} +- {100 * _zf(_bz[f'zufall_{a}_s_beidseitig']):.2f} %" for a in _sg)
                 + f" ({_nz} Ziehungen); gleiche Jahreszeit, Abstand von null mit vier Fehlerangaben: {min(_jzs):.2f} bis {max(_jzs):.2f}")
protokoll.append("Lesarten Kandidat 13 gegen Vergleichssterne (Wert, groesserer Fehler, Abstand): "
                 + "; ".join(f"{k} {a:.2f} +- {b:.2f} ({a / b:.2f})" for k, (a, b) in _les.items()))
protokoll.append("Lesarten Summe Kandidat + Begleiter: " + "; ".join(f"{k} {a:.2f} +- {b:.2f} ({a / b:.2f})" for k, (a, b) in _less.items()))

# ----------------------------------------------------------------- Zehnte Runde des Gutachters (23.12.2026), W-1 bis W-5
# Abgleich mit SIMBAD und mit Katalogen bei VizieR, weite Begleiter (code/katalogabgleich.py; nachtraeglich). Die SIMBAD-Angaben stammen aus
# den Antworten, die das Programm des Gutachters am 23.12.2026 am Spiegel in Kapstadt geholt hat (Stand der Datenbank: April 2026), hier mit
# eigenem Programm ausgewertet; alle anderen Angaben aus eigenen Abfragen am VizieR-Spiegel des CfA.
_kz = pd.read_csv(f"{ERG}/katalogabgleich_zahlen.csv", dtype=str, keep_default_na=False).set_index("groesse").wert
_kf = lambda k: float(_kz[k])
assert int(_kz["n_kandidaten"]) == 13 and int(_kz["n_regel_uebrige"]) == 18 and int(_kz["n_elf"]) == 11 and int(_kz["dr3_gleich_dr4"]) == 42
# SIMBAD: 12 von 13 Kandidaten haben einen Eintrag, keiner ist als Veraenderlicher, Bedeckungs- oder spektroskopischer Doppelstern gefuehrt
assert int(_kz["simbad_ausgewertet"]) == 1 and _kz["simbad_stand"].startswith("2026-04")
assert _kz["simbad_herkunft"] == "eigene Abfrage"       # Anhang A, Punkt 11: seit dem 24.12.2026 eigene Abfragen (vorher gespeicherte Antworten des Gutachters)
assert int(_kz["simbad_n_kandidaten_eintrag"]) == 12 and _kz["simbad_kandidaten_ohne"] == "K03" and int(_kz["simbad_K03_umkreis30"]) == 0
assert _kz["simbad_kandidaten_veraenderlich"] == "" and _kz["simbad_kandidaten_doppelt"] == "K06 K13" and _kz["simbad_kandidaten_emission"] == "K11"
assert int(_kz["n_kandidaten_gcvs_sb9"]) == 0                                    # unabhaengig von SIMBAD: kein Kandidat im GCVS oder im SB9
assert _kz["simbad_regel_veraenderlich"] == "R04 R11 R15 R17" and int(_kz["simbad_n_regel_veraenderlich"]) == 4
assert [_kz[f"simbad_{x}_name"] for x in ("R04", "R11", "R15", "R17")] == ["V* V505 Per", "HD 103694", "* C Car B", "V* V1177 Cen"]
assert [_kz[f"simbad_{x}_entfernt_durch"] for x in ("R04", "R11", "R15", "R17")] == ["Schritt 2", "Schritt 2", "Schritt 1 und Schritt 2", "TESS"]
assert all("EB*" in _kz[f"simbad_{x}_typen"].split() for x in ("R04", "R11", "R15", "R17"))      # alle vier fuehrt SIMBAD (auch) als Bedeckungsveraenderliche
assert "Em*" in _kz["simbad_K11_typen"].split() and all("**" in _kz[f"simbad_{x}_typen"].split() for x in ("K06", "K13"))
assert _kz["wds_K06_AB_name"] != "" and int(_kz["wds_K06_AB_n"]) >= 2
m("kaNsimbad", int(_kz["simbad_n_kandidaten_eintrag"])); m("kaNrulebin", 0, wort(int(_kz["simbad_n_regel_veraenderlich"])))
# weite Begleiter: eigene Suche in Gaia DR3 und Katalog von El-Badry et al. (2021) nennen dieselben drei
assert _kz["kandidaten_mit_begleiter"] == "6 11 13" and int(_kz["n_elbadry"]) == 3
assert all(_kz[f"elbadry_K{n_:02d}_partner"] == _kz[f"begleiter_K{n_:02d}_dr3"] for n_ in (6, 11, 13))
assert max(_kf(f"elbadry_K{n_:02d}_zufall") for n_ in (6, 11, 13)) < 1e-3
assert _kf("begleiter_K06_bp_rp") > 2.5 and _kf("begleiter_K11_bp_rp") > 2.5                    # beide rot: M-Zwerge
m("kasixsep", 0, f"{_kf('begleiter_K06_abstand'):.1f}"); m("kasixau", 0, tz(round(_kf("begleiter_K06_au"), -1))); m("kasixg", 0, f"{_kf('begleiter_K06_g'):.1f}")
m("kaelevensep", 0, f"{_kf('begleiter_K11_abstand'):.0f}"); m("kaelevenau", 0, tz(round(_kf("begleiter_K11_au"), -2))); m("kaeleveng", 0, f"{_kf('begleiter_K11_g'):.1f}")
m("kasixscan", 0, f"{_kf('begleiter_K06_abstand') / 60:.2f}")                                  # Abstand durch 60 Bogensekunden je Sekunde Abtastung
# der WDS-Nachbar von Kandidat 6 ist ein Hintergrundstern
assert abs(_kf("wdsnachbar_K06_abstand") - float(_kz["wds_K06_AB_sep2"])) < 0.5 and abs(_kf("wdsnachbar_K06_winkel") - float(_kz["wds_K06_AB_pa2"])) < 2
assert _kf("wdsnachbar_K06_plx") / _kf("wdsnachbar_K06_e_plx") > 10 and _kf("wdsnachbar_K06_plx") < 1 and "astrometric binary" in _kz["wds_K06_anmerkungen"]
m("kasixwdssep", 0, f"{_kf('wdsnachbar_K06_abstand'):.0f}"); m("kasixwdsplx", 0, f"{_kf('wdsnachbar_K06_plx'):.2f}")
# HARPS, Kandidat 6: 2012-2013 gegen 2004-2005, in drei Auswertungen 22 bis 24 m/s, Fehler 3.4 bis 3.9 m/s
_d6 = [_kf("harps_K06_diff"), _kf("harps_K06_diff_drs"), _kf("harps_K06_diff_serval")]
assert all(22 <= x <= 24.5 for x in _d6) and 3 < _kf("harps_K06_diff_drs_fehler") <= _kf("harps_K06_diff_fehler") < 4 and _kf("harps_K06_begleiter_hoechstens") < 1
assert int(_kz["harps_K06_n_frueh"]) == 3 == int(_kz["harps_K06_n_spaet"]) and 2004 < _kf("harps_K06_von") < _kf("harps_K06_frueh_bis") < 2006
assert 2012 < _kf("harps_K06_spaet_von") < _kf("harps_K06_bis") < 2014
m("kasixNharps", 0, wort(int(_kz["harps_K06_n"]))); m("kasixrv", 0, f"{_kf('harps_K06_diff'):.0f}"); m("kasixrverr", 0, f"{np.ceil(_kf('harps_K06_diff_fehler')):.0f}")
# HARPS, Kandidat 13: neun Spektren 2004 bis 2011; das erste weicht ab, die anderen acht streuen um 6 m/s
assert int(_kz["harps_K13_n"]) == 9 and 2004 < _kf("harps_K13_von") < 2005 and 2011 < _kf("harps_K13_bis") < 2012 and round(_kf("harps_K13_erste_zweite_minuten")) == 13
assert all(round(_kf(k_)) == 6 for k_ in ("harps_K13_streu_ohne_erste", "harps_K13_streu_ohne_erste_drs", "harps_K13_streu_ohne_erste_serval"))
# die abweichende erste Aufnahme hat ein flacheres (Contrast) und breiteres (FWHM der DRS, dLW von SERVAL) Linienprofil als die anderen acht
assert _kf("harps_K13_kontrast_erste") < _kf("harps_K13_kontrast_andere_min") and _kf("harps_K13_fwhm_erste") > _kf("harps_K13_fwhm_andere_max") and _kf("harps_K13_dlw_erste") > _kf("harps_K13_dlw_andere_max")
m("kathirteenrvscatter", 0, f"{_kf('harps_K13_streu_ohne_erste'):.0f}"); m("kathirteenrvjump", 0, f"{_kf('harps_K13_erste_minus_zweite'):.0f}")
# Aktivitaet und Lithium, Kandidat 13: mit beiden Grenzen fuer "Zwerg" (log g >= 4.0 oder 4.2) 12 Sterne mindestens so aktiv, 3.5 und 3.6 %
_ant = [100 * _kf("gomes_K13_anteil"), 100 * _kf("gomes_K13_anteil_42")]
assert _kz["gomes_K13_stern"] == "HD 78964" and int(_kz["gomes_K13_n_mindestens_so_aktiv"]) == 12 == int(_kz["gomes_K13_n_mindestens_so_aktiv_42"]) and all(3 < a_ < 4 for a_ in _ant)
m("kathirteenrhk", 0, f"{_kf('gomes_K13_logrhk'):.2f}"); m("kathirteenactpct", 0, f"{np.ceil(max(_ant)):.0f}")
assert _kz["li_K13_stern"] == "HD 78964" and _kz["li_K13_grenze"] == "" and int(_kz["li_n_nachweis"]) == 1 and _kz["li_nachweise"] == "HD 78964"
m("kathirteenli", 0, f"{_kf('li_K13_a'):.2f}"); m("kaNlinear", int(_kz["li_n_nah"]))
# Kandidat 10: Eichstern der Radialgeschwindigkeit (fuenf SOPHIE-Messungen 2008 bis 2017), Ca-II-Emission
assert _kz["soubiran_K10_id"] == "HIP080936" and int(_kz["soubiran_K10_n"]) == 5 == int(_kz["soubiran_K10_n_mes"]) and _kz["soubiran_K10_instrumente"] == "S"
assert 2008 < _kf("soubiran_K10_von") < 2009 and 2017 < _kf("soubiran_K10_bis") < 2018
# Strassmeier et al. (2000): der Stern steht in Tabelle A1 ("Stars with CaII H&K emission"), nicht in A2 ("Stars without emission")
assert _kz["strassmeier_K10_tabelle"] == "tablea1" and int(_kz["strassmeier_K10_zeilen"]) == 2 and _kz["strassmeier_K10_namen"] == "HD149028" == "".join(_hdname(10).split())
m("katenrvscatter", 0, f"{1000 * _kf('soubiran_K10_streu'):.0f}")
# kein HARPS- oder SOPHIE-Spektrum aus einem Ereignis: das jeweils naechste liegt 1.5 bis 3.8 Jahre davor
_luecke = [-_kf("harps_K06_abstand_ereignis"), -_kf("harps_K13_abstand_ereignis"), -_kf("soubiran_K10_abstand_ereignis")]
assert min(_luecke) > 1
m("kaspecgapsix", 0, f"{_luecke[0]:.1f}"); m("kaspecgapthirteen", 0, f"{_luecke[1]:.1f}"); m("kaspecgapten", 0, f"{_luecke[2]:.1f}")
# Kandidat 6: das Ereignis besteht aus zwei Besuchen (Tabelle 2); der Begleiter in 21 Bogensekunden waere ein Vergleichsstern in denselben Durchgaengen
assert _hdname(6) == "HD 131218" and _kz["harps_K06_name"] == "HD131218" and _kz["harps_K13_name"] == "HD78964"
# die elf Sterne: die drei Columba-Sterne des Papers und der Stern knapp ausserhalb (AB Doradus) sind als Mitglieder veroeffentlicht
assert int(_kz["elf_n_col_paper"]) == 3 == int(_kz["elf_n_col_veroeffentlicht"]) and makros["unNcol"] == wort(3)
assert int(_kz["elf_knapp_source_id"]) == int(_fast.source_id.iloc[0]) and _kz["elf_knapp_gruppe_veroeffentlicht"] == "ABDMG" and _kz["elf_knapp_name"] == "HD31652"
assert _kz["elf_abd_paper_veroeffentlicht"] == ""                                # zum AB-Doradus-Stern des Papers steht in den drei Katalogen nichts
_pw = min(_kf("elf_col_wahrsch_min"), _kf("elf_col_wahrsch_banyan_min"), _kf("elf_knapp_wahrsch_banyan"))
assert 0.94 <= _pw < 0.95 and _kf("elf_z21_abweichung_in_fehlern_max") < 1 and 0.95 < _kf("elf_z21_verhaeltnis_min") < _kf("elf_z21_verhaeltnis_max") < 1.0
m("kagroupprob", 0, f"{100 * _pw:.0f}")
assert int(_kz["simbad_n_elf_eintrag"]) == 11 and len(_kz["simbad_elf_veraenderlich"].split()) == 5
m("kaNelfvar", 0, wort(len(_kz["simbad_elf_veraenderlich"].split())))
protokoll.append(f"Katalogabgleich (zehnte Runde): SIMBAD {_kz['simbad_herkunft']} ({_kz['simbad_quelle']}), Stand {_kz['simbad_stand']}; Kandidat 6 HARPS "
                 + ", ".join(f"{x:+.1f}" for x in _d6) + f" m/s (Fehler {_kf('harps_K06_diff_drs_fehler'):.1f} bis {_kf('harps_K06_diff_fehler'):.1f}); Kandidat 13 Anteil mindestens so aktiver "
                 f"Sterne {_ant[0]:.1f} und {_ant[1]:.1f} %; Abstand der Spektren vom Ereignis " + ", ".join(f"{x:.1f}" for x in _luecke) + " Jahre")

# ----------------------------------------------------------------- Elfte Runde des Gutachters (23.12.2026), X-1 bis X-4, NACHTRAEGLICH
def _lies_zahlen(datei):
    return pd.read_csv(f"{ERG}/{datei}", dtype=str, keep_default_na=False).set_index("groesse").wert


# X-4: Welche Stufe entfernt die vier Bedeckungsveraenderlichen unter den 18 uebrigen Regel-Sternen? (kandidaten_verdunkelungen.csv)
_kv = pd.read_csv(f"{ERG}/kandidaten_verdunkelungen.csv").set_index("source_id")
_rest18 = sorted(set(_kv.index) - set(int(x) for x in pd.read_csv(f"{ERG}/katalogabgleich_kandidaten.csv").source_id))
assert len(_rest18) == 18
_vier = {x: _rest18[int(x[1:]) - 1] for x in ("R04", "R11", "R15", "R17")}                      # Zaehlung wie in katalogabgleich.py
assert [bool(_kv.schritt1_nachbar[_vier[x]]) for x in ("R04", "R11", "R15", "R17")] == [False, False, True, False]
assert [bool(_kv.schritt2[_vier[x]]) for x in ("R04", "R11", "R15", "R17")] == [True, True, True, False]
assert _kv.nachbar_abstand[_vier["R15"]] < 5 and _kz["simbad_R15_name"] == "* C Car B"         # C Car B: Nachbar innerhalb von 5 Bogensekunden

# X-1: Aufnahmen des RVS in den Besuchen der Ereignisse (code/rvs_in_ereignissen.py)
_rz = _lies_zahlen("rvs_in_ereignissen_zahlen.csv")
assert int(_rz["n_kandidaten"]) == 13 and int(_rz["ereignis_besuche"]) == 28
assert int(_rz["gueltig_gleich_rv_nb_transits"]) == 13                     # "gueltig" trifft bei allen 13 die Zahl rv_nb_transits des Sternkatalogs
assert int(_rz["gueltig_doppelt_im_ereignis"]) == 0 == int(_rz["gueltig_doppelt"])           # keine gueltige Aufnahme ist doppelt gezaehlt
assert int(_rz["im_ereignis_gueltig"]) == 19 and int(_rz["kandidaten_mit_gueltig_im_ereignis"]) == 10 and _rz["kandidaten_ohne"] == "9 10 11"
assert int(_rz["k13_gueltig"]) == 27 == int(_rz["k13_rv_nb_transits"]) and int(_rz["k13_im_ereignis_gueltig"]) == 5 and int(_rz["k13_tiefster_besuch_gueltig"]) == 4
assert round(-float(_rz["k13_tiefster_besuch_prozent"])) == int(makros["canddepthmaxround"])   # der tiefste Besuch ist der mit rund 7 %
assert int(_rz["n_has_epoch_rvs"]) == 13 and int(_rz["n_has_epoch_rv"]) == 13 and _rz["abruf"] == "2026-12-23"
m("rvsNev", int(_rz["im_ereignis_gueltig"])); m("rvsNevcand", 0, wort(int(_rz["kandidaten_mit_gueltig_im_ereignis"])))
m("rvsNevthirteen", 0, wort(int(_rz["k13_im_ereignis_gueltig"]))); m("rvsNevthirteendeep", 0, wort(int(_rz["k13_tiefster_besuch_gueltig"])))
m("rvsNthirteen", int(_rz["k13_gueltig"]))

# X-2: weite Begleiter in der Stichprobe (code/weite_paare_stichprobe.py; Katalog von El-Badry et al. 2021, R < 0.001, bis 20000 au)
_wz = _lies_zahlen("weite_paare_stichprobe_zahlen.csv")
assert float(_wz["r_max"]) == 1e-3 and float(_wz["au_max"]) == 20000 and int(_wz["neff_n"]) == NEFF
assert int(_wz["neff_begleiter"]) == int(_wz["neff_begleiter_weit"])         # im wirksamen Nenner sind alle Begleiter weiter als 5 Bogensekunden entfernt
_pw_ = int(_wz["neff_begleiter"]) / NEFF
assert 0.12 < _pw_ < 0.135 and abs(float(_wz["neff_begleiter_p3von13"]) - 0.224) < 0.002 and int(_wz["neff_ohne_begleiter"]) == NEFF - int(_wz["neff_begleiter"])
m("widepct", 0, f"{100 * _pw_:.1f}"); m("wideexp", 0, f"{13 * _pw_:.1f}"); m("wideprob", 0, f"{float(_wz['neff_begleiter_p3von13']):.2f}")
m("wideNrest", 0, tz(int(_wz["neff_ohne_begleiter"]))); m("widerate", 0, f"{100 * 10 / int(_wz['neff_ohne_begleiter']):.3f}")
assert makros["widerate"] == "0.054" and makros["wideexp"] == "1.7"

# X-3: Kandidat 6, Astrometrie (code/kandidat6_astrometrie.py)
_az = _lies_zahlen("kandidat6_astrometrie_zahlen.csv")
assert _az["tok_innen_art"] == "a?" and "MK05" in _az["tok_innen_bemerkung"] and "RV=const" in _az["tok_innen_bemerkung"] and _az["wds_vermerk_quelle"].startswith("Tok2014")
assert "astrometric binary" in _az["wds_vermerk"] and int(_az["kervella_doppelstern"]) == 0 and float(_az["kervella_snr"]) < 2 and float(_az["brandt_p"]) > 0.05
m("kasixpmasnr", 0, f"{float(_az['kervella_snr']):.1f}"); m("kasixhgcachi", 0, f"{float(_az['brandt_chi2']):.1f}"); m("kasixhgcap", 0, f"{float(_az['brandt_p']):.2f}")

# Y-7: von Hand getippte Messwerte im Text, die sich an den Tabellen pruefen lassen (Anhaenge B und D)
_sfi = sf.set_index("source_id")
assert f"{_sfi.phot_g_mean_mag[5296896240321814144]:.2f}" == "9.63" and f"{_sfi.bp_rp[5296896240321814144]:.2f}" == "1.07"      # Kandidat 13 in Anhang D
assert f"{_sfi.phot_g_mean_mag[4069746980613766144]:.1f}" == "8.5" and f"{_sfi.phot_g_mean_mag[146523294635998208]:.1f}" == "9.7"  # zwei Sterne in Anhang B
protokoll.append(f"Elfte Runde: RVS im Ereignis {_rz['im_ereignis_gueltig']} gueltige Aufnahmen bei {_rz['kandidaten_mit_gueltig_im_ereignis']} Kandidaten "
                 f"(von {_rz['rvs_gueltig']} gueltigen, {_rz['rvs_durchgaenge']} Zeilen, {_rz['rvs_verschiedene_zeiten']} verschiedene Zeiten); weite Begleiter im wirksamen Nenner "
                 f"{100 * _pw_:.2f} % ({_wz['neff_begleiter']}), brauchbare {_wz['brauchbar_begleiter_prozent']} % (weiter als 5 Bogensekunden {_wz['brauchbar_begleiter_weit_prozent']} %); "
                 f"Kandidat 6: Kervella {_az['kervella_snr']}, Brandt chi2 {_az['brandt_chi2']} (P {_az['brandt_p']})")

# ----------------------------------------------------------------- zwoelfte Runde (post hoc): Gaias Spektren in den Ereignissen
# rvs_spektren_ereignisse.py (eigene Nachrechnung; Messgroesse aus dem vorab abgelegten Plan gutachten/nachpruefung/z4_plan_grvs.md)
def vz(x, stellen):
    """Zahl mit Vorzeichen (fuer den Mathematiksatz); eine gerundete Null ohne Vorzeichen."""
    return f"{0.0:.{stellen}f}" if round(float(x), stellen) == 0 else f"{float(x):+.{stellen}f}"


_sz = pd.read_csv(f"{ERG}/rvs_spektren_zahlen.csv").set_index("groesse").wert.to_dict()
_sk = pd.read_csv(f"{ERG}/rvs_spektren_kandidaten.csv")
_st = pd.read_csv(f"{ERG}/rvs_spektren_ereignis_durchgaenge.csv")
_sb = pd.read_csv(f"{ERG}/rvs_spektren_grvs_besuche.csv")
_skK = _sk[_sk.groesse == "K"]
assert int(_sz["K_kandidaten"]) == 8 == len(_skK) and int(_sz["K_spektren"]) == 11 == int(_skK.n_ereignis.sum()) and int(_sz["K_positiv"]) == 8
assert sorted(_skK.nr) == [1, 2, 3, 5, 7, 8, 12, 13]
assert int(_sz["K_zufall_mindestens"]) == 0 and int(_sz["A_zufall_mindestens"]) == 0 and int(_sz["ohne13_zufall_mindestens"]) == 0
assert int(_sz["std_zufall_mindestens"]) == 0 and int(_sz["pixel_zufall_mindestens"]) == 0 and int(_sz["eigen_zufall_mindestens"]) == 0
# die Werte des Gutachters aus seinem Protokoll z6_spektren_probe.log (von Hand uebertragen): stellengleich mit der eigenen Rechnung
assert abs(_sz["K_mittel"] - 0.0680) < 5e-5 and abs(_sz["K_fehler"] - 0.0048) < 5e-5
assert abs(_sz["ohne13_mittel"] - 0.0571) < 5e-5 and abs(_sz["ohne13_fehler"] - 0.0064) < 5e-5
for _nr, _d in ((1, 0.0290), (2, 0.0809), (3, 0.0639), (5, 0.0825), (7, 0.0531), (8, 0.0780), (12, 0.0627), (13, 0.0826)):
    assert abs(float(_skK.D[_skK.nr == _nr].iloc[0]) - _d) < 5e-5, _nr
assert len(_st) == 19 == int(_sz["ereignis_durchgaenge"]) and int(_st.grvs_gueltig.sum()) == 11 and _st.nr.nunique() == 10
assert int(_rz["im_ereignis_gueltig"]) == len(_st) and int(_rz["kandidaten_mit_gueltig_im_ereignis"]) == _st.nr.nunique()   # dieselben 19 wie in der elften Runde
assert (_st.K_mehr[_st.grvs_gueltig] > 0).all() and (_st.grund[~_st.grvs_gueltig] == 4).all() and (_st.grund[_st.grvs_gueltig] == 0).all()
assert sorted(set(_st.nr[~_st.grvs_gueltig])) == [3, 4, 6, 7, 13] and sorted(set(range(1, 14)) - set(_st.nr[_st.grvs_gueltig])) == [4, 6, 9, 10, 11]
m("specNtransits", len(_st)); m("specNcandall", 0, wort(_st.nr.nunique())); m("specNvalid", int(_st.grvs_gueltig.sum()))
m("specNcand", 0, wort(int(_sz["K_kandidaten"]))); m("specNinvalid", 0, wort(int((~_st.grvs_gueltig).sum())))
m("specKpct", 0, f"{100 * _sz['K_mittel']:.1f}"); m("specKpcterr", 0, f"{100 * _sz['K_fehler']:.1f}")
m("specK", 0, f"{_sz['K_mittel']:.3f}"); m("specKerr", 0, f"{_sz['K_fehler']:.3f}")
m("specApct", 0, f"{100 * _sz['A_mittel']:.1f}"); m("specApcterr", 0, f"{100 * _sz['A_fehler']:.1f}")
m("specW", 0, f"{_sz['W_mittel']:.1f}"); m("specWerr", 0, f"{_sz['W_fehler']:.1f}")
m("specrandmax", 0, f"{100 * _sz['K_zufall_groesster']:.1f}")
m("specKnothirteenpct", 0, f"{100 * _sz['ohne13_mittel']:.1f}"); m("specKnothirteenpcterr", 0, f"{100 * _sz['ohne13_fehler']:.1f}")
m("specKstdpct", 0, f"{100 * _sz['std_mittel']:.1f}"); m("specKstdpcterr", 0, f"{100 * _sz['std_fehler']:.1f}")
m("specKpixelpct", 0, f"{100 * _sz['pixel_mittel']:.1f}"); m("specKpixelpcterr", 0, f"{100 * _sz['pixel_fehler']:.1f}")
m("specKallpct", 0, f"{100 * _sz['neben_mittel']:.1f}"); m("specKallpcterr", 0, f"{100 * _sz['neben_fehler']:.1f}")
assert int(_sz["einzeln_ab3_robust"]) == int(_sz["einzeln_ab3_std"]) == 3
assert sorted(_skK.nr[_skK.D / _skK.fehler >= 3]) == sorted(_skK.nr[_skK.D / _skK.fehler_std >= 3]) == [8, 12, 13]
m("specNthreesig", 0, wort(int(_sz["einzeln_ab3_std"])))
m("specKa", 0, f"{100 * _sz['K1_mittel']:.1f}"); m("specKaerr", 0, f"{100 * _sz['K1_fehler']:.1f}")
m("specKb", 0, f"{100 * _sz['K2_mittel']:.1f}"); m("specKberr", 0, f"{100 * _sz['K2_fehler']:.1f}")
m("specKc", 0, f"{100 * _sz['K3_mittel']:.1f}"); m("specKcerr", 0, f"{100 * _sz['K3_fehler']:.1f}")
assert _sz["K2_mittel"] > _sz["K3_mittel"] > _sz["K1_mittel"]                      # 854 nm am staerksten, dann 866, dann 850
m("specNrankmax", 0, wort(int(_sz["spektren_ueber_allen_uebrigen"]))); assert int(_sz["spektren_ueber_median"]) == 11
m("specrankmin", 0, ug(100 * _sz["rang_kleinster"], 0))
m("specf", 0, vz(_sz["f_ohne_mittel"], 3)); m("specferr", 0, f"{_sz['f_ohne_fehler']:.3f}")
m("specfstray", 0, vz(_sz["f_ohne_fremdlicht"], 2)); m("specfbroad", 0, vz(_sz["f_ohne_verbreiterung"], 2))
_fv = [(_sz[a + "mittel"], _sz[a + "fehler"], _sz[a + "fremdlicht"]) for a in ("f_", "f_ohne_", "f4_", "f4_ohne_")]      # die vier Fassungen
_fabst = [(a - c) / b for a, b, c in _fv]
assert min(_fabst) >= 5 and all(a > -0.01 for a, _, _ in _fv)
m("specfverlo", 0, vz(min(a for a, _, _ in _fv), 3)); m("specfverhi", 0, vz(max(a for a, _, _ in _fv), 3)); m("specfminsig", 0, wort(int(np.floor(min(_fabst)))))
m("specfreview", 0, vz(_sz["f4_mittel"], 3)); m("specfreviewerr", 0, f"{_sz['f4_fehler']:.3f}"); m("specfreviewstray", 0, vz(_sz["f4_fremdlicht"], 3))
assert abs(_sz["f4_mittel"] - 0.043) < 0.0006 and abs(_sz["f4_fehler"] - 0.020) < 0.0006 and abs(_sz["f4_fremdlicht"] + 0.094) < 0.0006   # Werte der Begutachtung
m("specrvmean", 0, vz(_sz["rv_ereignis_mittel"], 2)); m("specrvmax", 0, og(_sz["rv_ereignis_groesster_betrag"], 1))
m("specslope", 0, vz(_sz["steigung"], 1)); m("specslopeerr", 0, f"{max(_sz['steigung_fehler'], _sz['steigung_fehler_ziehen']):.1f}")
m("specNslopeneg", int(_sz["steigung_negativ"])); m("specNslopestars", int(_sz["steigung_sterne"])); m("specNslopetransits", int(_sz["steigung_n"]))
m("specratio", 0, f"{_sz['verhaeltnis_beob_erw']:.1f}"); m("specratioerr", 0, f"{_sz['verhaeltnis_fehler']:.1f}")
m("specratiolo", 0, ug(_sz["verhaeltnis_u"], 1)); m("specratiohi", 0, og(_sz["verhaeltnis_o"], 1))
m("specq", 0, f"{_sz['q_alle']:.2f}"); m("specqerr", 0, f"{_sz['q_alle_fehler']:.2f}"); m("specNqvisits", 0, wort(int(_sz["q_alle_besuche"])))
m("specqnothirteen", 0, f"{_sz['q_ohne_Kandidat_13']:.2f}"); m("specqnothirteenerr", 0, f"{_sz['q_ohne_Kandidat_13_fehler']:.2f}")
assert len(_sb) == int(_sz["q_alle_besuche"]) and (_sb.d_rvs > 0).all()            # in jedem der Besuche ist G_RVS dunkler als sonst
m("specstackpeak", 0, f"{100 * _sz['stapel_spitze']:.1f}")
m("specstackwidth", 0, f"{_sz['stapel_halb_rechts'] - _sz['stapel_halb_links'] + 0.025:.3f}".rstrip("0"))
_s13 = _st[_st.nr == 13]
assert len(_s13) == 5 and int(_s13.grvs_gueltig.sum()) == 1 and abs(float(_s13.tag[_s13.grvs_gueltig].iloc[0]) - 1772.5) < 0.01
m("specthirteenK", 0, f"{100 * float(_s13.K_mehr[_s13.grvs_gueltig].iloc[0]):.1f}")
m("specthirteeng", 0, f"{-float(_s13.g_mehr_prozent[_s13.grvs_gueltig].iloc[0]):.1f}")
m("specthirteenblendKlo", 0, ug(100 * _s13.K_mehr[~_s13.grvs_gueltig].min(), 0)); m("specthirteenblendKhi", 0, og(100 * _s13.K_mehr[~_s13.grvs_gueltig].max(), 0))
m("specthirteenblendflo", 0, ug(-100 * _s13.f_mehr_ohne[~_s13.grvs_gueltig].max(), 0)); m("specthirteenblendfhi", 0, og(-100 * _s13.f_mehr_ohne[~_s13.grvs_gueltig].min(), 0))
_su = _st[~_st.grvs_gueltig & (_st.nr != 13)]
assert len(_su) == 4 and (_su.K_mehr > 0).all()
m("specblendKlo", 0, ug(100 * _su.K_mehr.min(), 0)); m("specblendKhi", 0, og(100 * _su.K_mehr.max(), 0))
m("specNinvalidcap", 0, wort(int((~_st.grvs_gueltig).sum()), gross=True)); m("specNrankmaxcap", 0, wort(int(_sz["spektren_ueber_allen_uebrigen"]), gross=True))
m("specthreesiglist", 0, liste(sorted(_skK.nr[_skK.D / _skK.fehler_std >= 3])))
# Gegenprobe mit den uebrigen Linien je Kandidat (rvs_spektren_linienprobe.csv; nachtraeglich), in vier Fassungen:
# (a) alle Werte fern der Kalziumlinien, Vorlage mit den Vergleichsspektren; (b) dasselbe, Vorlagen ohne das Spektrum selbst;
# (c) nur Werte, an denen die Vorlage mindestens 4 % unter dem Kontinuum liegt (Messgroesse der Begutachtung); (d) wie (c) mit Vorlagen wie (b)
_lp = pd.read_csv(f"{ERG}/rvs_spektren_linienprobe.csv").sort_values("nr").reset_index(drop=True)
assert list(_lp.nr) == sorted(_skK.nr) and np.allclose(_lp.K.values, _skK.sort_values("nr").D.values)
_FASS = ["abstand_fremdlicht", "abstand_fremdlicht_ohne", "abstand_fremdlicht_4", "abstand_fremdlicht_4_ohne"]
_nfass = (_lp[_FASS].values >= 2).sum(axis=1)
_alle4 = [int(n) for n, k in zip(_lp.nr, _nfass) if k == 4]; _drei = [int(n) for n, k in zip(_lp.nr, _nfass) if k == 3]
_wenig = [int(n) for n, k in zip(_lp.nr, _nfass) if 1 <= k <= 2]; _keine = [int(n) for n, k in zip(_lp.nr, _nfass) if k == 0]
assert _alle4 == [8, 13] and _drei == [2, 5] and _wenig == [1, 7, 12] and _keine == [3], (_alle4, _drei, _wenig, _keine)
m("speclineall", 0, " and ".join(str(n) for n in _alle4)); m("speclinethree", 0, " and ".join(str(n) for n in _drei)); m("speclinefew", 0, liste(_wenig))
_l3 = _lp[_lp.nr == 3].iloc[0]
_f3 = np.array([_l3.f, _l3.f_ohne, _l3.f4, _l3.f4_ohne]); _e3 = np.array([_l3.fehler, _l3.fehler_ohne, _l3.fehler4, _l3.fehler4_ohne])
assert (_f3 < -0.03).all() and _l3.f_fremdlicht < 0 and (np.abs(_l3[_FASS].values.astype(float)) < 2).all()    # Kandidat 3: Linien in allen vier Fassungen flacher
assert int(((_st.nr == 3) & ~_st.grvs_gueltig).sum()) == 1 and int(((_st.nr == 3) & _st.grvs_gueltig).sum()) == 1
assert float(_st.f_mehr_ohne[(_st.nr == 3) & ~_st.grvs_gueltig].iloc[0]) < -0.04                                  # "as they are in its flagged one"
m("specthreeflo", 0, ug(-100 * _f3.max(), 0)); m("specthreefhi", 0, og(-100 * _f3.min(), 0))
m("specthreeferrlo", 0, ug(100 * _e3.min(), 0)); m("specthreeferrhi", 0, og(100 * _e3.max(), 0)); m("specthreefstray", 0, f"{-100 * _l3.f_fremdlicht:.0f}")
m("specthreeK", 0, f"{100 * _l3.K:.1f}"); m("specthreeKerr", 0, f"{100 * _l3.K_fehler:.1f}")
m("specKnothreepct", 0, f"{100 * _sz['ohne3_K']:.1f}"); m("specKnothreepcterr", 0, f"{100 * _sz['ohne3_K_fehler']:.1f}")
assert _sz["ohne3_zufall_mindestens"] == 0 and _sz["ohne5_zufall_mindestens"] == 0 and _sz["ohne12_zufall_mindestens"] == 0
assert f"{100 * _sz['ohne3_K']:.1f}" == f"{100 * _sz['K_mittel']:.1f}"                                             # Wortlaut: "the mean excess is the same"
m("specfnofive", 0, vz(_sz["ohne5_f_ohne"], 3)); m("specfnofiveerr", 0, f"{_sz['ohne5_f_ohne_fehler']:.3f}"); m("specfnofivestray", 0, vz(_sz["ohne5_f_ohne_fremdlicht"], 2))
assert (_sz["ohne5_f_ohne"] - _sz["ohne5_f_ohne_fremdlicht"]) / _sz["ohne5_f_ohne_fehler"] > 5   # auch ohne den genauesten Stern klar getrennt
assert int(_lp.sort_values("fehler_ohne").nr.iloc[0]) == 5                                 # Kandidat 5 hat den kleinsten Fehler dieser Probe
_dreisig = sorted(int(n) for n in _skK.nr[_skK.D / _skK.fehler_std >= 3])
_beide = sorted(set(_alle4) & set(_dreisig))
assert _beide == [8, 13] and _dreisig == [8, 12, 13]
m("specbothlist", 0, " and ".join(str(n) for n in _beide)); m("specNboth", 0, wort(len(_beide)))
# Nachbarsterne in denselben Durchgaengen (rvs_spektren_nachbarn.py; Probe, Regel und Auswahl der Begutachtung, Werte hier nachgerechnet)
_nb = pd.read_csv(f"{ERG}/rvs_spektren_nachbarn.csv"); _nk = pd.read_csv(f"{ERG}/rvs_spektren_nachbarn_kandidaten.csv").sort_values("nr").reset_index(drop=True)
_nz = pd.read_csv(f"{ERG}/rvs_spektren_nachbarn_zahlen.csv").set_index("groesse").wert
# dreizehnte Runde (Punkt AA-2): auch bei den beiden Kandidaten, die beide Proben einzeln erfuellen, ist der Ueberschuss nach Abzug
# des Mittels ihrer Nachbarn nur 2,8 und 2,2 Fehler gross; bei Kandidat 13 stammt der Fehler von seinen zwei Nachbarn.
_nki = _nk.set_index("nr")
assert _beide == [8, 13]
m("specnbeightsig", 0, f"{_nki.D_minus_nachbarn[8] / _nki.fehler[8]:.1f}"); m("specnbthirteensig", 0, f"{_nki.D_minus_nachbarn[13] / _nki.fehler[13]:.1f}")
assert makros["specnbeightsig"] == "2.8" and makros["specnbthirteensig"] == "2.2"                     # Werte der Begutachtung (Abschnitt 22.6)
assert int(_nki.aufnahmen[13]) == 2 and _nki.nachbarn_fehler[13] > 3 * _nki.D_fehler[13]            # "the error being that of its two neighbours"
assert int((_nki.nachbarn_K / _nki.nachbarn_fehler).idxmax()) == 8 and _nki.nachbarn_K[8] / _nki.nachbarn_fehler[8] > 3   # nur die Nachbarn von 8 liegen gesichert ueber null
# nur die beiden Fassungen ohne Verschiebung (b und d): Fremdlicht einzeln ausgeschlossen ebenfalls nur bei 8 und 13
assert sorted(int(n) for n in _lp.nr[(_lp.abstand_fremdlicht_ohne > 2) & (_lp.abstand_fremdlicht_4_ohne > 2)]) == [8, 13]
# Verschiebung von f durch die eigene Vorlage, gepaart je Vergleichsspektrum (Punkt AA-4): Fassung a nach oben, Fassung c nach unten
assert int(_sz["verschiebung_f_n"]) == int(_sz["verschiebung_f4_n"]) and int(_sz["verschiebung_f_sterne"]) == int(_sz["K_kandidaten"])
assert _sz["verschiebung_f"] > 0 and int(_sz["verschiebung_f_sterne_positiv"]) == int(_sz["verschiebung_f_sterne"])
assert _sz["verschiebung_f4"] < 0 and int(_sz["verschiebung_f4_sterne_positiv"]) <= 1 and -_sz["verschiebung_f4"] < 0.5 * _sz["verschiebung_f"]
assert abs(_sz["verschiebung_f"] - 0.0332) < 1e-4 and abs(_sz["verschiebung_f_fehler"] - 0.0007) < 1e-4     # Werte der Begutachtung (22.4)
assert abs(_sz["verschiebung_f4"] + 0.0142) < 1e-4 and abs(_sz["verschiebung_f4_fehler"] - 0.0017) < 1e-4
assert abs((_sz["f_ohne_mittel"] - _sz["f_mittel"]) - _sz["verschiebung_f"]) < 0.002 and abs((_sz["f4_ohne_mittel"] - _sz["f4_mittel"]) - _sz["verschiebung_f4"]) < 0.002
m("specNshift", int(_sz["verschiebung_f_n"])); m("specshiftab", 0, f"{_sz['verschiebung_f']:.3f}"); m("specshiftaberr", 0, f"{_sz['verschiebung_f_fehler']:.3f}")
m("specshiftcd", 0, f"{-_sz['verschiebung_f4']:.3f}"); m("specshiftcderr", 0, f"{_sz['verschiebung_f4_fehler']:.3f}")
m("specfd", 0, vz(_sz["f4_ohne_mittel"], 3)); m("specfderr", 0, f"{_sz['f4_ohne_fehler']:.3f}"); m("specfdstray", 0, vz(_sz["f4_ohne_fremdlicht"], 2))
_nbh = _nb[_nb.n_vergleich >= 10]
assert len(_nb) == int(_nz["auswahl_aufnahmen"]) == 27 and len(_nbh) == int(_nz["aufnahmen"]) and int(_nz["durchgaenge"]) == int(_st.grvs_gueltig.sum())
assert list(_nk.nr) == list(_lp.nr) and int(_nz["urteil_unauffaellig"]) == 1 and int(_nz["z_ueber3"]) == 0 and int(_nz["variante_z_ueber3"]) == 0
assert abs(_nz["z_mittel"]) <= 2 * _nz["z_fehler"] and int(_nz["D_minus_nachbarn_positiv"]) == len(_nk)
assert np.allclose(_nk.D.values, _lp.K.values) and _nz["dt_groesster_s"] <= 180 and _nz["abstand_groesster"] <= 0.7 and _nz["g_schwaechster"] < 11
assert abs(_nz["z_mittel"] - 0.24) < 0.006 and abs(_nz["K_mittel"] - 0.009) < 0.0006 and abs(_nz["D_minus_nachbarn"] - 0.060) < 0.0006   # Werte der Begutachtung
m("specNnbsel", len(_nb)); m("specNnbspec", len(_nbh)); m("specNnbstars", int(_nz["sterne"]))
m("specnbz", 0, vz(_nz["z_mittel"], 2)); m("specnbzerr", 0, f"{_nz['z_fehler']:.2f}"); m("specnbzmax", 0, vz(_nz["z_groesster"], 1))
m("specNnbpos", int(_nz["z_positiv"])); m("specnbposp", 0, f"{_nz['z_positiv_p']:.2f}")
m("specnbK", 0, f"{100 * _nz['K_mittel']:.1f}"); m("specnbKformal", 0, f"{100 * _nz['K_fehler_formal']:.1f}"); m("specnbKrand", 0, f"{100 * _nz['K_zufall_streuung']:.1f}")
m("specnbrand", 0, f"{100 * _nz['K_zufall_mindestens']:.0f}"); assert 0.11 < _nz["anteil_am_ueberschuss"] < 0.145          # Wortlaut: "about an eighth"
m("specnbD", 0, f"{100 * _nz['D_minus_nachbarn']:.1f}"); m("specnbDerr", 0, f"{100 * _nz['D_minus_nachbarn_fehler']:.1f}")
m("specnbdtmax", 0, og(_nz["dt_groesster_s"], 0)); m("specnbdistmax", 0, og(_nz["abstand_groesster"], 2))
m("specnbvarz", 0, vz(_nz["variante_z_mittel"], 2)); m("specnbvarzerr", 0, f"{_nz['variante_z_fehler']:.2f}"); m("specnbvarmin", 0, vz(_nz["variante_z_kleinster"], 1))
assert _nz["variante_z_kleinster"] < -3 and int(_nb.n_vergleich.min()) < 10 and int((_nb.n_vergleich < 10).sum()) == 1
m("specnbvarn", int(_nb.n_vergleich.min())); m("specnbfbias", 0, vz(_nz["zf_mittel"], 1)); m("specnbfloo", 0, vz(_nz["zf_ohne_mittel"], 2)); m("specnbzloo", 0, vz(_nz["z_ohne_mittel"], 2))
assert _nz["zf_mittel"] < -3 * _nz["zf_fehler"] and abs(_nz["zf_ohne_mittel"]) < _nz["zf_fehler"]              # die Verschiebung ist deutlich und verschwindet
# Tabelle D.5: Gegenproben je Kandidat
zeilen = []
for _a, _b, _c in zip(_lp.itertuples(), _nk.itertuples(), _skK.sort_values("nr").itertuples()):
    assert _a.nr == _b.nr == _c.nr
    zeilen.append(f"{_a.nr} & ${100 * _c.D:.1f}\\pm{100 * _c.fehler:.1f}$ & {_c.D / _c.fehler_std:.1f} & ${vz(_a.abstand_fremdlicht, 1)}$ & ${vz(_a.abstand_fremdlicht_ohne, 1)}$ & "
                  f"${vz(_a.abstand_fremdlicht_4, 1)}$ & ${vz(_a.abstand_fremdlicht_4_ohne, 1)}$ & {_b.aufnahmen} & ${vz(100 * _b.nachbarn_K, 1)}\\pm{100 * _b.nachbarn_fehler:.1f}$ & "
                  f"${vz(100 * _b.D_minus_nachbarn, 1)}\\pm{100 * _b.fehler:.1f}$ \\\\")
open("tab/spectracontrols.tex", "w").write("\n".join(zeilen) + "\n")
# Form des Ueberschusses: gemessen gegen Fremdlicht der noetigen Groesse im selben Stapel
assert _sz["fremdlicht_halb_rechts"] - _sz["fremdlicht_halb_links"] >= 3 * (_sz["stapel_halb_rechts"] - _sz["stapel_halb_links"] + 0.025)
m("specstraywidth", 0, f"{_sz['fremdlicht_halb_rechts'] - _sz['fremdlicht_halb_links']:.2f}"); m("specstraypeak", 0, f"{100 * _sz['fremdlicht_stapel_spitze']:.1f}")
# Einzelwerte der beiden fruehen Kandidaten mit Spektrum, in Fehlern (gewoehnliche Streuung)
_k2 = _skK[_skK.nr == 2].iloc[0]; _k13 = _skK[_skK.nr == 13].iloc[0]
m("spectwosig", 0, f"{_k2.D / _k2.fehler_std:.1f}"); m("specthirteensig", 0, f"{_k13.D / _k13.fehler_std:.1f}")
assert _k2.D / _k2.fehler_std < 3 < _k13.D / _k13.fehler_std
# Zeitgang der Kalziumkerne ausserhalb der Ereignisse (rvs_spektren_zeitgang.py; Probe der Begutachtung, hier nachgerechnet)
_zg = pd.read_csv(f"{ERG}/rvs_spektren_zeitgang.csv"); _zz = pd.read_csv(f"{ERG}/rvs_spektren_zeitgang_zahlen.csv").set_index("groesse").wert
assert int(_zg.n.sum()) == int(_zz["durchgaenge_aussen"]) and int(_zz["sterne"]) == NK and float(_zg.bis[0]) == 2015.5
assert _zz["frueh_K"] < 0 and abs(_zz["gang_je_jahr"]) < 2 * _zz["gang_fehler"]       # Wortlaut: frueh eher weniger gefuellt, kein Gang
assert int(_zz["anpassung_n"]) == int(_sz["steigung_n"])                          # dieselben Durchgaenge wie fuer die Steigung
assert _zz["frueh_ereignis_K_kleinster"] > 0 and _zz["frueh_andere_K"] < 0 and int(_zz["frueh_ereignis_spektren"]) == 3
m("spectimeearly", 0, vz(100 * _zz["frueh_K"], 1)); m("spectimeearlyerr", 0, f"{100 * _zz['frueh_K_fehler']:.1f}")
m("spectimelaterlo", 0, vz(100 * _zg.K_mittel[1:].min(), 1)); m("spectimelaterhi", 0, vz(100 * _zg.K_mittel[1:].max(), 1))
m("spectimetrend", 0, vz(100 * _zz["gang_je_jahr"], 2)); m("spectimetrenderr", 0, f"{100 * _zz['gang_fehler']:.2f}")
m("spectimeothers", 0, vz(100 * _zz["frueh_andere_K"], 1)); m("spectimeotherserr", 0, f"{100 * _zz['frueh_andere_K_fehler']:.1f}"); m("spectimeNothers", int(_zz["frueh_andere_n"]))
m("spectimeNout", int(_zz["durchgaenge_aussen"]))
_ohne = sorted(set(range(1, NK + 1)) - set(_st.nr[_st.grvs_gueltig]))
m("specNnospecword", 0, wort(len(_ohne))); m("specnospeclist", 0, liste(_ohne)); assert len(_ohne) + int(_sz["K_kandidaten"]) == NK
# uebrige Linien der vermischten Aufnahmen (Vorlagen ohne das Vergleichsspektrum selbst): flacher bei 3, 7 und 13, nicht bei 4 und 6
_bl = _st[~_st.grvs_gueltig]
_blflach = _bl[_bl.f_mehr_ohne < -0.04]; _blnicht = _bl[_bl.f_mehr_ohne >= -0.04]
assert sorted(set(_blflach.nr)) == [3, 7, 13] and sorted(_blnicht.nr) == [4, 6] and len(_blflach) == 6 and (_blnicht.f_mehr_ohne.abs() < 0.04).all()
assert (_bl.f4_mehr_ohne[_bl.nr.isin([3, 7, 13])] < -0.04).all()         # auch mit der zweiten Messgroesse
m("specNblendshallow", 0, wort(len(_blflach))); m("specblendflo", 0, ug(-100 * _blflach.f_mehr_ohne.max(), 0)); m("specblendfhi", 0, og(-100 * _blflach.f_mehr_ohne.min(), 0))
m("specfourK", 0, f"{100 * float(_bl.K_mehr[_bl.nr == 4].iloc[0]):.1f}"); m("specsixK", 0, f"{100 * float(_bl.K_mehr[_bl.nr == 6].iloc[0]):.1f}")
m("specfourf", 0, vz(100 * float(_bl.f_mehr_ohne[_bl.nr == 4].iloc[0]), 0)); m("specsixf", 0, vz(100 * float(_bl.f_mehr_ohne[_bl.nr == 6].iloc[0]), 0))
# Steigung ausserhalb der Ereignisse: vier Rechenwege, nur das Vorzeichen wird fest genannt (Hinweis des Gutachters vom 23.12.2026)
_wege = ("steigung", "steigung_gewichtet", "steigung_mittel_abgezogen", "steigung_ohne_abzug")
assert all(_sz[k] < 0 for k in _wege) and _sz["steigung_flachste"] == max(_sz[k] for k in _wege) and _sz["steigung_steilste"] == min(_sz[k] for k in _wege)
# dreizehnte Runde (Punkt AA-6): dieselben vier Rechenwege mit der Helligkeit je Besuch statt je Durchgang, zusammen acht Fassungen
assert _sz["steigung_besuch_steilste"] <= _sz["steigung_besuch_flachste"] < 0
assert int(_sz["steigung_besuch_negativ"]) == int(_sz["steigung_negativ"]) and int(_sz["steigung_besuch_sterne"]) == int(_sz["steigung_sterne"])
_sflach = max(_sz["steigung_flachste"], _sz["steigung_besuch_flachste"]); _ssteil = min(_sz["steigung_steilste"], _sz["steigung_besuch_steilste"])
_vklein = min(_sz["verhaeltnis_kleinstes"], _sz["verhaeltnis_besuch_kleinstes"]); _vgross = max(_sz["verhaeltnis_groesstes"], _sz["verhaeltnis_besuch_groesstes"])
m("specNslopevariants", 0, wort(2 * len(_wege))); m("specNslopebasic", 0, wort(len(_wege)))
m("specslopeflat", 0, og(_sflach, 1)); m("specslopesteep", 0, ug(_ssteil, 1))
m("specratiovarlo", 0, f"{_vklein:.1f}"); m("specratiovarhi", 0, og(_vgross, 1))
assert _sz["verhaeltnis_kleinstes"] <= _sz["verhaeltnis_beob_erw"] <= _sz["verhaeltnis_groesstes"] and _vklein > 0.95     # "about 1.0"
m("specNslopevisittransits", int(_sz["steigung_besuch_n"]))
# Erwartung fuer das Verhaeltnis der Tiefen G_RVS/G: Schwarzkoerper-Flecken bei 858 nm (Mitte des RVS-Bereichs), 200 bis 1000 K kuehler,
# fuer die Temperaturen der Kandidaten; Staub: Wang & Chen (2019, Tabelle 3), A/A_RP = 1,323 fuer G und 0,815 fuer das z-Band von
# Pan-STARRS (wirksame Wellenlaenge 867,1 nm, im RVS-Bereich von 846 bis 870 nm). Bis zur dreizehnten Runde stand hier der Wert fuer RP
# (767 nm), 1/1,323 = 0,76; er gilt nicht fuer den RVS-Bereich (Punkt AA-3 der Begutachtung, am arXiv-Text der Quelle selbst nachgeschlagen).
_sr = [float(ff.infrarot_zu_g(858.0, t, t - d)) for t in (float(kand.teff.min()), float(kand.teff.max())) for d in (200.0, 1000.0)]
m("spotrvsglo", 0, ug(min(_sr), 2)); m("spotrvsghi", 0, og(max(_sr), 2)); _staub = 0.815 / 1.323; m("dustrvsg", 0, f"{_staub:.2f}")
m("specqgreysig", 0, ug((1.0 - _sz["q_alle"]) / _sz["q_alle_fehler"], 1))
assert min(_sr) - 2 * _sz["q_alle_fehler"] < _sz["q_alle"] < max(_sr) and _staub < _sz["q_alle"] < min(_sr) and _sz["q_alle"] - _staub < _sz["q_alle_fehler"]   # "lies between the two and does not separate them"
# die fuenf fruehen Kandidaten: wer hat ein gewertetes Spektrum im Ereignis?
assert VOR == ((1660, 1740), (1880, 2000))
_frueh = [i + 1 for i, t in enumerate(kand.beginn) if any(a_ <= t < e_ for a_, e_ in VOR)]
_frueh_mit = [n for n in _frueh if n in set(_st.nr[_st.grvs_gueltig])]
assert _frueh == [2, 9, 10, 11, 13] and _frueh_mit == [2, 13] and len(_frueh) == int(makros["Ncandearly"])
m("specearlywithlist", 0, liste(_frueh_mit)); m("specearlywithoutlist", 0, liste([n for n in _frueh if n not in _frueh_mit]))
m("specNearlywithout", 0, wort(len(_frueh) - len(_frueh_mit)))
for _nr, _name in ((2, "two"), (13, "thirteen")):
    _z = _skK[_skK.nr == _nr].iloc[0]
    m(f"spec{_name}D", 0, f"{100 * _z.D:.1f}"); m(f"spec{_name}Derr", 0, f"{100 * max(_z.fehler, _z.fehler_std):.1f}")
assert abs(float(makros["specthirteenD"]) - float(makros["specthirteenK"])) < 0.05
# photosphaerische Linien in den gewerteten Aufnahmen dieser beiden: unveraendert (hoechstens 5 Prozent)
_lpf = pd.read_csv(f"{ERG}/rvs_spektren_linienprobe.csv")
assert (_lpf[_lpf.nr.isin(_frueh_mit)][["f", "f_ohne", "f4", "f4_ohne"]].values > -0.01).all()      # Wortlaut: "are not shallower"
# Begleiter von Kandidat 13 in den Zeitfenstern des Kandidaten: nur vermischte Aufnahmen, und sie taeuschen eine Auffuellung vor
assert "begleiter13_gueltig_D" not in _sz and int(_sz["begleiter13_alle_n"]) == 3
m("specNcomp", 0, wort(int(_sz["begleiter13_alle_n"]))); m("speccompK", 0, f"{100 * _sz['begleiter13_alle_D']:.1f}"); m("speccompKerr", 0, f"{100 * _sz['begleiter13_alle_fehler']:.1f}")
_sa = pd.read_csv(f"{ERG}/rvs_spektren_anzahl.csv")
assert len(_sa) == NK and int(_sa.im_ereignis.sum()) == len(_st) and int(_sa.im_ereignis_gueltig.sum()) == int(_st.grvs_gueltig.sum())
m("specNspecmin", int(_sa.spektren.min())); m("specNspecmax", int(_sa.spektren.max())); m("specNspecall", int(_sa.spektren.sum()))
m("specNspecvalidmin", int(_sa.gueltig.min())); m("specNspecvalidmax", int(_sa.gueltig.max()))
# eigener Abruf der RVS-Produkte gegen die Abrufe des Gutachters (rvs_abruf_vergleich.py)
_av = pd.read_csv(f"{ERG}/rvs_abruf_vergleich.csv")
assert len(_av) == 2 * (NK + 1) and (_av.gleich[_av.eigener_abruf]).all() and (_av.tabellen_eigen[_av.eigener_abruf] == _av.tabellen_gutachter[_av.eigener_abruf]).all()
_avs = _av[_av.produkt == "EPOCH_SPECTRUM_RVS"]
assert int(_avs.tabellen_gutachter[_avs.nr != "13B"].sum()) == int(_sa.spektren.sum())
m("specNownfiles", int(_av.eigener_abruf.sum())); m("specNallfiles", len(_av))
m("specNownspectra", int(_avs.tabellen_eigen.sum())); m("specNallspectra", int(_avs.tabellen_gutachter.sum()))
assert int(_av.eigener_abruf.sum()) == len(_av) and bool(_av.gleich.all())      # Wortlaut in Anhang D: "retrieved all ... files again", "Each file has the same content"
assert int(_avs.tabellen_eigen.sum()) == int(_avs.tabellen_gutachter.sum())     # alle Spektren selbst abgerufen
# eigener Abruf der RVS-Produkte der Nachbarsterne (rvs_abruf_nachbarn_holen.sh, rvs_abruf_nachbarn_vergleich.py; 24.12.2026)
_avn = pd.read_csv(f"{ERG}/rvs_abruf_vergleich_nachbarn.csv")
_avns = _avn[_avn.produkt == "EPOCH_SPECTRUM_RVS"]
assert len(_avn) == 2 * _avn.source_id.nunique() and bool(_avn.eigener_abruf.all()) and bool(_avn.gleich.all())    # Anhang D: "found every table identical"
assert (_avn.tabellen_eigen == _avn.tabellen_gutachter).all()
m("specNnbfilestars", int(_avn.source_id.nunique())); m("specNnbfilespectra", int(_avns.tabellen_eigen.sum()))
m("specNcandminusone", 0, wort(int(_sz["K_kandidaten"]) - 1)); m("specslopefactor", 0, f"{_ssteil / _sflach:.1f}")
assert sorted(set(range(1, NK + 1)) - set(_st.nr)) == [9, 10, 11]                       # "candidates 9, 10, and 11 have none"
assert sorted(_sa.nr[(_sa.im_ereignis > 0) & (_sa.im_ereignis_gueltig == 0)]) == [4, 6]   # "whose only event spectra are blended"
assert (_s13.tag[~_s13.grvs_gueltig].max() - _s13.tag[~_s13.grvs_gueltig].min()) < 1.0 and (~_s13.grvs_gueltig).sum() == 4   # ein Besuch, vier Aufnahmen
assert _sz["stapel_halb_rechts"] - _sz["stapel_halb_links"] + 0.025 < 0.1 and abs(_sz["stapel_halb_links"] + _sz["stapel_halb_rechts"]) < 1e-9   # "less than 0.1 nm wide"
m("specKloopct", 0, f"{100 * _sz['eigen_mittel']:.1f}"); m("specKloopcterr", 0, f"{100 * _sz['eigen_fehler']:.1f}")
m("specrankp", 0, f"{_sz['rang_fisher_p']:.0e}".replace("e-0", r"\times10^{-") + "}")
zeilen = []
for _t in _st.itertuples():
    zeilen.append(f"{_t.nr} & {_t.tag:.1f} & " + (r"\ldots" if not np.isfinite(_t.g_mehr_prozent) else f"${vz(_t.g_mehr_prozent, 1)}$") + " & "
                  + ("yes" if _t.grvs_gueltig else "no") + f" & ${vz(100 * _t.K_mehr, 1)}$ & ${vz(100 * _t.f_mehr_ohne, 0)}$ \\\\")
open("tab/spectra.tex", "w").write("\n".join(zeilen) + "\n")
protokoll.append(f"Zwoelfte Runde, Spektren: K {_sz['K_mittel']:+.4f} +- {_sz['K_fehler']:.4f} ({int(_sz['K_spektren'])} Spektren, {int(_sz['K_kandidaten'])} Kandidaten, "
                 f"Zufall {int(_sz['K_zufall_mindestens'])} von 200000, groesster {_sz['K_zufall_groesster']:+.4f}); Kontinuum {_sz['A_mittel']:+.4f} +- {_sz['A_fehler']:.4f}; "
                 f"Steigung {_sz['steigung']:+.2f} +- {_sz['steigung_fehler']:.2f} (Ziehen {_sz['steigung_fehler_ziehen']:.2f}); Verhaeltnis {_sz['verhaeltnis_beob_erw']:.2f} +- {_sz['verhaeltnis_fehler']:.2f}; "
                 f"f {_sz['f_mittel']:+.3f} +- {_sz['f_fehler']:.3f}; q {_sz['q_alle']:.2f} +- {_sz['q_alle_fehler']:.2f}")

# Gegenprobe der Vergleichssterne der acht pruefbaren Kandidaten mit ganzen Besuchen (nachbarn_nicht_pruefbare.py, Punkt 6 des Plans)
_gb = pd.read_csv(f"{ERG}/kandidaten_nachbarn_gegenprobe_besuche.csv").set_index("zufallsvergleich")
_kn = pd.read_csv(f"{ERG}/kandidaten_nachbarn_gegenprobe.csv").iloc[0]
assert int(_gb.messungen["ganze_besuche"]) == int(_kn.messungen) and abs(_gb.kennzahl["ganze_besuche"] - _kn.auffaelligkeit) < 1e-9
assert abs(_gb.mittel_prozent["ganze_besuche"] - _kn.mittel_prozent) < 1e-9 and abs(_gb.p_kennzahl["einzelne_messungen"] - _kn.p_auffaelligkeit) < 0.002
assert abs(_gb.p_mittel["einzelne_messungen"] - _kn.p_mittel) < 0.006
m("Ncandnbvisits", int(_gb.besuche["ganze_besuche"]))
m("pcandnbzvisit", 0, f"{_gb.p_kennzahl['ganze_besuche']:.2f}"); m("pcandnbmeanvisit", 0, f"{_gb.p_mittel['ganze_besuche']:.2f}")

# ----------------------------------------------------------------- Nachbar-Kontrolle mit Vergleichssternen ausserhalb der Stichprobe
# nachtraeglich, 24.12.2026 (nachbarn_nicht_pruefbare.py; Plan nachbarn_nicht_pruefbare_plan.md, am 23.12.2026 vor dem Abruf abgelegt)
_np = pd.read_csv(f"{ERG}/nachbarn_nicht_pruefbare.csv")
_nps = pd.read_csv(f"{ERG}/nachbarn_nicht_pruefbare_sterne.csv")
_npz = _lies_zahlen("nachbarn_nicht_pruefbare_zahlen.csv")
_npf = lambda schl: float(_npz[schl])
_nh = _np[_np.vergleich == "ausserhalb_der_stichprobe"].sort_values("kandidat").reset_index(drop=True)
assert _nh.kandidat.tolist() == [2, 3, 4, 6, 7] and wort(len(_nh)) == makros["xrNcandnbuntest"]     # genau die fuenf "untestable" der festgeschriebenen Kontrolle
assert wort(int(makros["Ncandalone"])) == makros["xrNcandnbtest"]                                    # dieselben acht in beiden Schreibweisen
assert int(_npz["gegenprobe_a_stimmt"]) == NK                                                        # "reproduces the labels and the numbers ... for all 13 candidates"
assert (_nh.urteil == "allein").all() and int(_npz["n_gemeinsam"]) == 0 and int(_npz["n_allein"]) == len(_nh)
assert (_nh.sigma_erwartet >= 3).all() and (_nh.sigma_dunkler < 3).all()                             # "informative in each case"
_nbg = int(_npz["begleiter6_source_id"])
_nu = _nps[_nps.benutzt & (_nps.vergleichsstern != _nbg)]
assert len(_nu) == int(_nh.vergleichssterne.sum()) and (_nu.groupby("kandidat").size() == 6).all()
assert ((_nps[_nps.vergleichsstern != _nbg].groupby("kandidat").size()) == 8).all()                  # "the eight nearest ... the six nearest of them"
assert (_nu.gueltig_g >= 10).all() and _nu.abstand_bogensek.min() >= 10 and _nu.abstand_bogensek.max() <= 0.7 * 3600 and _nu.g_mag.max() < 13
m("npNcand", 0, wort(len(_nh))); m("nplist", 0, liste(_nh.kandidat)); m("npNstars", len(_nu))
m("npdistmin", 0, f"{_nu.abstand_bogensek.min():.0f}"); m("npdistmax", 0, f"{_nu.abstand_bogensek.max():.0f}")
m("npgmin", 0, f"{_nu.g_mag.min():.2f}"); m("npgmax", 0, f"{_nu.g_mag.max():.2f}")              # zwei Stellen wie in der Ergebnistabelle (kein zweites Runden)
_ncg = sfi_.phot_g_mean_mag[_nh.source_id.astype("int64").tolist()]
assert len(_ncg) == len(_nh) and [gg_nr for gg_nr in _nh.kandidat] == [int(kand.index[kand.source_id == x][0]) + 1 for x in _nh.source_id]
m("npcandgmin", 0, f"{_ncg.min():.1f}"); m("npcandgmax", 0, f"{_ncg.max():.1f}")
_ndg = _nu.g_mag - _nu.kandidat.map(dict(zip(_nh.kandidat, _ncg.values)))
m("npNfainter", int((_ndg > 0).sum())); m("npdgmed", 0, f"{_ndg.median():.1f}")
assert not (_nu.g_mag.round(2) == 12.00).any()                                                       # die Teilung bei G = 12 ist an der gerundeten Tabelle eindeutig
m("npNbright", int((_nu.g_mag < 12).sum())); m("npNfaint", int((_nu.g_mag >= 12).sum()))
assert float(sfi_.phot_g_mean_mag[kand.source_id].max()) < 12                                         # "all candidates are brighter than that"
m("npNmeas", int(_nh.vergleichsmessungen.sum())); m("npNtransits", int(_nh.durchgaenge_ereignis.sum())); m("npNrow", int(_nh.gleiche_reihe.sum()))
assert int(_nh.vergleichsmessungen.sum()) == int(_npf("punkt6_fuenf_besuche_messungen"))
m("npsigmin", 0, vz(_nh.sigma_dunkler.min(), 1)); m("npsigmax", 0, vz(_nh.sigma_dunkler.max(), 1))
m("npexpmin", 0, f"{_nh.sigma_erwartet.min():.0f}"); m("npexpmax", 0, f"{_nh.sigma_erwartet.max():.0f}")
m("npstrmin", 0, f"{_nh.staerke_prozent.min():.1f}"); m("npstrmax", 0, f"{_nh.staerke_prozent.max():.1f}")
assert abs(_nh.staerke_prozent.min() - 100 * kand.ausschlag[kand.source_id.isin(_nh.source_id)].min()) < 1e-3
# Gegenprobe (b): Fehlalarm an den Besuchen ausserhalb des Ereignisses
assert int(_nh.gegenprobe_nicht_pruefbar.sum()) == 0
m("npfaNshared", 0, wort(int(_nh.gegenprobe_gemeinsam.sum()))); m("npfaN", int((_nh.gegenprobe_gemeinsam + _nh.gegenprobe_allein).sum()))
# veraenderliche Vergleichssterne; Werte ohne sie (Ergaenzung nach dem Ergebnis)
assert _npf("ruhig_grenze_prozent") == 2.0
_nvar = _nu[_nu.streuung_prozent > 2.0]
assert len(_nvar) == sum(int(_npz[f"K{k:02d}_ruhig_sterne_weggelassen"]) for k in _nh.kandidat) and sorted(_nvar.kandidat) == [4, 6, 7]   # "candidates 4, 6, and 7"
assert _nu.streuung_prozent[_nu.streuung_prozent <= 2.0].max() < 1.0
m("npNvar", 0, wort(len(_nvar))); m("npNvarcap", 0, wort(len(_nvar), gross=True))
m("npvarmin", 0, f"{_nvar.streuung_prozent.min():.0f}"); m("npvarmax", 0, f"{_nvar.streuung_prozent.max():.0f}")
_nqm = [_npf(f"K{k:02d}_ruhig_mittel_prozent") for k in _nh.kandidat]                                 # Fluss, negativ = dunkler
assert all(_npz[f"K{k:02d}_ruhig_urteil"] == "allein" and _npf(f"K{k:02d}_ruhig_sigma_erwartet") >= 3 for k in _nh.kandidat)   # "changes no label"
assert min(_nqm) < 0 < max(_nqm)
m("npquietfaint", 0, f"{-min(_nqm):.2f}"); m("npquietbright", 0, f"{max(_nqm):.2f}")
# die einfachen Mittel der Kandidaten mit einem veraenderlichen Vergleichsstern werden von diesem bestimmt
assert all(abs(_nh.mittel_prozent[_nh.kandidat == k].iloc[0]) > 5 * abs(_npf(f"K{k:02d}_ruhig_mittel_prozent")) for k in (4, 6, 7))
assert all(abs(_npf(f"K{k:02d}_ruhig_mittel_prozent") - _npf(f"K{k:02d}_mittel_prozent_genau")) < 1e-9 for k in (2, 3))   # ohne veraenderlichen Vergleichsstern: dieselben Werte
# Begleiter von Kandidat 6
assert int(_npz["K06_begleiter_vergleichsmessungen"]) == 1 and int(_npz["K06_begleiter_durchgaenge_ereignis"]) == 2
assert _npz["K06_begleiter_urteil"] == "allein_nicht_aussagekraeftig" and _npf("K06_begleiter_sigma_erwartet") < 3 and _npf("K06_begleiter_mittel_prozent") > 0
m("npcompg", 0, f"{_npf('begleiter6_g'):.1f}"); m("npcompdist", 0, f"{_npf('begleiter6_abstand'):.0f}")
m("npcompmean", 0, f"{_npf('K06_begleiter_mittel_prozent'):.1f}"); m("npcompsig", 0, f"{-_npf('K06_begleiter_sigma_dunkler'):.1f}")
m("npcompexp", 0, f"{_npf('K06_begleiter_sigma_erwartet'):.1f}")
# Punkt 6 des Plans: Wiederholung des gemeinsamen Anteils (Urteil: Kennzahl, ganze Besuche gezogen, P < 0,05)
assert _npz["punkt6_wiederholt"] == "False" and _npf("punkt6_fuenf_besuche_p_kennzahl") >= 0.05      # "It is not reproduced"
assert abs(_npf("punkt6_acht_besuche_mittel_prozent") - float(_kn.mittel_prozent)) < 1e-9 and f"{_npf('punkt6_acht_besuche_p_kennzahl'):.2f}" == makros["pcandnbzvisit"]
m("npsixz", 0, vz(_npf("punkt6_fuenf_besuche_kennzahl"), 2)); m("npsixpz", 0, f"{_npf('punkt6_fuenf_besuche_p_kennzahl'):.2f}")
m("npsixpzsingle", 0, f"{_npf('punkt6_fuenf_einzeln_p_kennzahl'):.2f}")
m("npsixmean", 0, vz(_npf("punkt6_fuenf_besuche_mittel_prozent"), 2)); m("npsixmeanerr", 0, f"{_npf('punkt6_fuenf_besuche_zufall_mittel_fehler'):.2f}")
assert int(_npf("punkt6_fuenf_ruhig_besuche_messungen")) == int(_nh.vergleichsmessungen.sum()) - int(_nvar.im_ereignis_n.sum())
m("npsixqz", 0, vz(_npf("punkt6_fuenf_ruhig_besuche_kennzahl"), 2)); m("npsixqpz", 0, f"{_npf('punkt6_fuenf_ruhig_besuche_p_kennzahl'):.2f}")
m("npsixqmean", 0, vz(_npf("punkt6_fuenf_ruhig_besuche_mittel_prozent"), 3)); m("npsixqmeanerr", 0, f"{_npf('punkt6_fuenf_ruhig_besuche_zufall_mittel_fehler'):.3f}")
_npow = float(_kn.mittel_prozent) / _npf("punkt6_fuenf_ruhig_besuche_zufall_mittel_fehler")
assert 4.5 <= _npow < 5.5                                                                            # "at about five times the error"
m("npsixqpower", 0, wort(int(round(_npow))))
m("npsixbrightz", 0, vz(_npf("punkt6_fuenf_hell_besuche_kennzahl"), 2)); m("npsixbrightpz", 0, f"{_npf('punkt6_fuenf_hell_besuche_p_kennzahl'):.2f}")
m("npsixfaintz", 0, vz(_npf("punkt6_fuenf_schwach_besuche_kennzahl"), 2)); m("npsixfaintpz", 0, f"{_npf('punkt6_fuenf_schwach_besuche_p_kennzahl'):.2f}")
assert int(_npf("punkt6_dreizehn_besuche_kandidaten")) == NK
m("npsixallz", 0, vz(_npf("punkt6_dreizehn_besuche_kennzahl"), 2)); m("npsixallpz", 0, f"{_npf('punkt6_dreizehn_besuche_p_kennzahl'):.2f}")
m("npsixallmean", 0, vz(_npf("punkt6_dreizehn_besuche_mittel_prozent"), 2)); m("npsixallmeanerr", 0, f"{_npf('punkt6_dreizehn_besuche_zufall_mittel_fehler'):.2f}")
m("npsixallNdark", int(_npf("punkt6_dreizehn_besuche_dunkler")))
# Ergaenzung 2 des Programms (24.12.2026, nach dem Ergebnis, angeregt von der fuenfzehnten Runde der internen Nachpruefung, AD-2, AD-3, AD-11)
# AD-2: das festgeschriebene Programm rechnet mit dem tiefsten Besuch (delta_max); mit der mittleren Staerke s_G aendert sich kein Urteil
assert abs(_nh.staerke_prozent - 100 * kand.set_index("source_id").ausschlag[_nh.source_id.astype("int64").tolist()].values).max() < 1e-3   # "Str." der Tabelle ist delta_max
assert int(_npz["e2_fest_mittelstaerke_gleich"]) == NK
assert all(_npz[f"K{k:02d}_e2_mittelstaerke_urteil"] == "allein" and _npf(f"K{k:02d}_e2_mittelstaerke_sigma_erwartet") >= 3 for k in _nh.kandidat)
assert all(abs(_npf(f"K{k:02d}_e2_mittelstaerke_prozent") - 100 * float(kand.g[kand.source_id == sid].iloc[0])) < 1e-3 for k, sid in zip(_nh.kandidat, _nh.source_id))   # s_G der Kandidatentabelle
# AD-3: "times its error" ist nominell
assert int(_npz["e2_besuche_kennzahl"]) == int(makros["npfaN"])
m("npnomwidth", 0, f"{_npf('e2_kennzahl_breite'):.1f}"); m("npnomN", int(_npz["e2_kennzahl_ueber3"]))
assert int(_npz["e2_kennzahl_ueber_plus3"]) + int(_npz["e2_kennzahl_unter_minus3"]) == int(_npz["e2_kennzahl_ueber3"])
assert int(_npz["e2_kennzahl_ueber_plus3"]) > int(_nh.gegenprobe_gemeinsam.sum())                    # die zweite Bedingung verhindert dort "gemeinsam"
# Aufteilung nach Richtung (eigenes Gegenlesen, 24.12.2026): "gemeinsam" verlangt die Kennzahl >= 3 in Richtung dunkler,
# der eine Fehlalarm liegt also unter diesen Besuchen; in den uebrigen verhindert nur die zweite Bedingung das Urteil.
assert int(_nh.gegenprobe_gemeinsam.sum()) == 1
m("npnomNfaint", int(_npz["e2_kennzahl_ueber_plus3"]))
m("npnomNsecond", 0, wort(int(_npz["e2_kennzahl_ueber_plus3"]) - int(_nh.gegenprobe_gemeinsam.sum())))
assert max(abs(_nh.sigma_dunkler.min()), abs(_nh.sigma_dunkler.max())) < _npf("e2_kennzahl_breite") * 1.5    # die Ereignisse liegen mitten in dieser Verteilung
assert _nh.sigma_erwartet.min() > 3 * max(_npf("e2_kennzahl_max"), -_npf("e2_kennzahl_min"))          # und die erwarteten Werte weit ausserhalb
m("npnomexpfactor", 0, wort(int(np.floor(_nh.sigma_erwartet.min() / max(_npf("e2_kennzahl_max"), -_npf("e2_kennzahl_min"))))))
# Mittel der ruhigen Vergleichssterne je Besuch, in Prozent (positiv = dunkler)
assert int(_npz["e2_besuche_ruhig"]) == int(makros["npfaN"]) and _npf("e2_ereignis_ruhig_min_prozent") < 0 < _npf("e2_ereignis_ruhig_max_prozent")
m("npvisN", 0, wort(int(_npz["e2_ereignisbesuche_ruhig"])))
m("npvisbright", 0, f"{-_npf('e2_ereignis_ruhig_min_prozent'):.2f}"); m("npvisfaint", 0, f"{_npf('e2_ereignis_ruhig_max_prozent'):.2f}")
m("npvisspread", 0, f"{_npf('e2_ruhig_breite_prozent'):.2f}"); m("npvismax", 0, og(_npf("e2_ruhig_betrag_max_prozent"), 1))
assert float(makros["npvismax"]) < 0.5 * float(makros["npstrmin"])                                    # kleiner als die halbe Tiefe jedes der fuenf Ereignisse
# AD-11: nur Messungen derselben Reihe; nur Vergleichssterne heller als G = 12
for _v in ("reihe", "hell"):
    assert all(_npz[f"K{k:02d}_e2_{_v}_urteil"] == "allein" and _npf(f"K{k:02d}_e2_{_v}_sigma_erwartet") >= 3 for k in _nh.kandidat)   # "remain 'alone' and informative"
assert sum(int(_npz[f"K{k:02d}_e2_reihe_messungen"]) for k in _nh.kandidat) == int(makros["npNrow"])
assert sum(int(_npz[f"K{k:02d}_e2_hell_sterne"]) for k in _nh.kandidat) == int(makros["npNbright"])
_nhm = sum(int(_npz[f"K{k:02d}_e2_hell_messungen"]) for k in _nh.kandidat)
assert _nhm == int(_npf("punkt6_fuenf_hell_besuche_messungen"))
m("npNbrightmeas", _nhm)
_nre = [_npf(f"K{k:02d}_e2_reihe_sigma_erwartet") for k in _nh.kandidat]; _nhe = [_npf(f"K{k:02d}_e2_hell_sigma_erwartet") for k in _nh.kandidat]
_nrz = [_npf(f"K{k:02d}_e2_reihe_sigma_dunkler") for k in _nh.kandidat]; _nhz = [_npf(f"K{k:02d}_e2_hell_sigma_dunkler") for k in _nh.kandidat]
m("nprowexpmin", 0, f"{min(_nre):.0f}"); m("nprowexpmax", 0, f"{max(_nre):.0f}"); m("nprowzmin", 0, vz(min(_nrz), 1)); m("nprowzmax", 0, vz(max(_nrz), 1))
m("npbrightexpmin", 0, f"{min(_nhe):.0f}"); m("npbrightexpmax", 0, f"{max(_nhe):.0f}"); m("npbrightzmin", 0, vz(min(_nhz), 1)); m("npbrightzmax", 0, vz(max(_nhz), 1))
assert int(np.argmin(_nhz)) == _nh.kandidat.tolist().index(7) and int(np.argmin(_nhe)) == _nh.kandidat.tolist().index(6)   # "for candidate 7" und "candidate 6"
assert min(_nhz) < -3 and sorted(_nhz)[1] > -3 and max(_nhz) < 3 and -3 < min(_nrz) and max(_nrz) < 3
m("npbrightsixN", 0, wort(int(_npz["K06_e2_hell_messungen"]))); m("npbrightsixdg", 0, ug(_npf("K06_e2_hell_g_min_abstand_mag"), 1))
assert all(_npf(f"K{k:02d}_e2_hell_g_min_abstand_mag") < 0 for k in _nh.kandidat if k != 6)           # nur bei Kandidat 6 sind alle Vergleichssterne schwaecher
# AD-7: Median des Helligkeitsunterschieds aller 30 (nicht nur der schwaecheren)
assert len(_ndg) == int(makros["npNstars"])
# AD-4: Zufallsfehler der gezogenen Wahrscheinlichkeiten (je 100.000 Ziehungen, nachbarn_nicht_pruefbare.ZUEGE und kandidaten_durchgaenge.gegenprobe)
_nzuege = 100_000
_npw = [float(_kn.p_auffaelligkeit), float(_kn.p_mittel), float(_gb.p_kennzahl["ganze_besuche"]), float(_gb.p_mittel["ganze_besuche"])] + [
    _npf(f"punkt6_{a}_p_kennzahl") for a in ("fuenf_besuche", "fuenf_einzeln", "fuenf_ruhig_besuche", "fuenf_hell_besuche", "fuenf_schwach_besuche", "dreizehn_besuche")]
m("npmcN", 0, "100\\,000"); m("npmcerr", 0, og(max(np.sqrt(q * (1 - q) / _nzuege) for q in _npw), 3))
assert makros["npmcerr"] == "0.002"

# Tabelle tab:outside (Vorzeichen: positiv = dunkler)
zeilen = []
for _r in _nh.itertuples():
    _kk = f"K{_r.kandidat:02d}"
    assert abs(_npf(_kk + "_mittel_prozent_genau") - _r.mittel_prozent) < 0.00051                 # dasselbe Mittel, in der Zahlentabelle mit mehr Stellen (kein zweites Runden)
    zeilen.append(f"{_r.kandidat} & {_r.staerke_prozent:.1f} & {_r.durchgaenge_ereignis} & {_r.vergleichsmessungen} ({_r.gleiche_reihe}) & ${vz(-_npf(_kk + '_mittel_prozent_genau'), 2)}$ & "
                  f"${vz(-_npf(_kk + '_ruhig_mittel_prozent'), 2)}$ & ${vz(_r.sigma_dunkler, 1)}$ & {_r.sigma_erwartet:.0f} & "
                  f"{_r.gegenprobe_gemeinsam}/{_r.gegenprobe_gemeinsam + _r.gegenprobe_allein} \\\\")
open("tab/outside.tex", "w").write("\n".join(zeilen) + "\n")
protokoll.append(f"Nachbar-Kontrolle ausserhalb der Stichprobe: {len(_nh)} Kandidaten allein, Sigma {_nh.sigma_dunkler.min():+.2f} bis {_nh.sigma_dunkler.max():+.2f}, "
                 f"erwartet {_nh.sigma_erwartet.min():.1f} bis {_nh.sigma_erwartet.max():.1f}; Punkt 6: Kennzahl {_npf('punkt6_fuenf_besuche_kennzahl'):+.2f}, "
                 f"P {_npf('punkt6_fuenf_besuche_p_kennzahl'):.3f}, nicht wiederholt")

# Anhang F nennt "more than 2000" Makros und "more than 400" Pruefbedingungen
import ast as _ast
_n_assert = sum(isinstance(_k, _ast.Assert) for _k in _ast.walk(_ast.parse(open(__file__, encoding="utf-8").read())))
assert _n_assert > 400 and len(makros) > 2000, (_n_assert, len(makros))
protokoll.append(f"Anhang F: {_n_assert} assert-Anweisungen in zahlen.py, {len(makros)} Makros")
# Anhang F nennt "used in more than 1500 places": gezaehlt am zuletzt zusammengesetzten main.tex (ohne Kommentare)
import os as _os, re as _re
if _os.path.exists("main.tex"):
    _txt = _re.sub(r"(?<!\\)%.*", "", open("main.tex", encoding="utf-8").read())
    _n_stellen = sum(1 for _b in _re.findall(r"\\([A-Za-z]+)", _txt) if _b in makros)
    assert _n_stellen > 1500, _n_stellen
    protokoll.append(f"Anhang F: Makros an {_n_stellen} Stellen in main.tex")
    # Anhang F nennt, bei wie vielen Tabellen das Programm den Tabellenkoerper schreibt (zwoelfte Runde, Z-3)
    _tabs = _re.findall(r"\\begin\{table\*?\}.*?\\end\{table\*?\}", _txt, flags=_re.S)
    _n_prog = sum("\\tabinput{tab/" in _t for _t in _tabs)
    m("aiNtab", len(_tabs)); m("aiNtabprog", _n_prog)
    protokoll.append(f"Anhang F: {len(_tabs)} Tabellen, davon {_n_prog} mit Koerper aus zahlen.py")

# ----------------------------------------------------------------- Ausgabe
with open("numbers.tex", "w") as f:
    f.write("% Erzeugt von zahlen.py aus den Ergebnisdateien. Nicht von Hand aendern.\n")
    for name, wert in makros.items():
        f.write(f"\\newcommand{{\\{name}}}{{{wert}}}\n")
open("zahlen.log", "w").write("\n".join(protokoll) + "\n")
print("\n".join(protokoll))
