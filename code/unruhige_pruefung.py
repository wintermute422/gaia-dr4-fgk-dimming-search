"""NACHTRAEGLICH (post hoc): Einzelpruefung der elf "zu unruhigen" Sterne mit tiefen Verdunkelungen.

Anlass: Auftrag vom 22. Dezember 2026. Die elf Sterne (Tabelle E.3 des Papers,
Befund G-048 des Gutachtens) wurden von der Suche nie erfasst und bisher nur
beschrieben. Hier bekommen sie die Pruefung, die die 13 Kandidaten bekommen
haben, soweit die Daten reichen. Nichts davon ist durch die festgeschriebenen
Plaene gedeckt; es entstehen keine Kandidaten der Suche.

Je Stern wird gerechnet (Daten von unruhige_abruf.py):

  1. Farbe der Schwankung: Steigung der Abweichungen in BP gegen die in RP
     ueber alle Besuche (Gerade durch den Ursprung der Mittelwerte, kleinste
     Quadrate in beiden Richtungen gemittelt = Hauptachse). Flecken: 1,2 bis
     1,5; Staub wie im interstellaren Raum: 1,66; undurchsichtiger Koerper: 1.
  2. Gaias eigene Auswahl (EPOCH_FLAGS_VARI): Anteil der Eintraege der Besuche
     unter -10 %, die Gaias Veraenderlichen-Auswertung in G benutzt hat.
  3. DR3: Fuer Sterne mit DR3-Einzelphotometrie die Uebereinstimmung der
     relativen Helligkeiten je Durchgang (gleiche transit_id) mit DR4.
  4. ASAS-SN (V, 2014 bis 2018, je Kamera auf ihren Median bezogen): zu jedem
     Gaia-Besuch der Median der ASAS-SN-Aufnahmen innerhalb von +-20 Tagen
     (mindestens 4); Korrelation und Steigung gegen Gaia G.
  5. NEOWISE (W1, W2; 2014 bis 2024): zu jedem NEOWISE-Besuch die zwischen den
     benachbarten Gaia-Besuchen (Luecke hoechstens 150 Tage) interpolierte
     Helligkeit in G; Steigung W1 und W2 gegen G. Flecken: etwa 0,3 bis 0,6;
     Staub: unter 0,1; undurchsichtiger Koerper: 1. Dazu der Verlauf nach dem
     Ende der Gaia-Reihe (Januar 2020).
  6. TESS: je Sektor Periode (Lomb-Scargle, 0,1 bis 13 Tage), Hub (5. bis 95.
     Perzentil von 2-Stunden-Mitteln) und eine GROBE Zahl der Flares
     (mindestens drei Punkte in Folge mehr als 4 Sigma ueber dem gleitenden
     Median). Die Flare-Zahl haengt stark vom Takt der Lichtkurve ab und
     zaehlt bei schnellen Rotatoren steile Flanken mit; sie wird im Paper
     nicht benutzt.
  8. Roentgen: Quelle im ROSAT-Katalog 2RXS und log(L_X/L_bol).
  7. Raumbewegung (U, V, W) aus Gaia DR4 und Radialgeschwindigkeit, verglichen
     mit den jungen Bewegungsgruppen aus Gagne et al. (2018): genannt werden
     Gruppen mit weniger als 5 km/s Abstand in der Geschwindigkeit, dazu der
     Abstand im Ort in Einheiten der Streuung der Gruppe. Das ist ein Anhaltspunkt und keine
     Mitgliedswahrscheinlichkeit. Dazu Streuung der Radialgeschwindigkeit
     und Nachbarn in 15 Bogensekunden.

Aufruf im Ordner code:  python unruhige_pruefung.py > ../ergebnisse/unruhige/pruefung.log
Ausgabe: ../ergebnisse/unruhige/pruefung.csv (eine Zeile je Stern), tess_sektoren.csv,
blatt_<source_id>.png und alle_elf.pdf
"""
import glob
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import gutachten_gemeinsam as gg
import unruhige_abruf as ua

DAT = ua.ZIEL
ERG = "../ergebnisse/unruhige"
TIEF = 0.10
BLAU, ORANGE, GRUEN, LILA = "#257de0", "#f47230", "#2a9d5c", "#8a4fbf"
MJD_2010 = 55197.0


def wahr(text):
    return str(text).strip().lower() == "true"


def hauptachse(x, y):
    """Steigung y gegen x als geometrisches Mittel der beiden Regressionen, mit Bootstrap-Fehler."""
    ok = np.isfinite(x) & np.isfinite(y)
    x, y = x[ok] - np.mean(x[ok]), y[ok] - np.mean(y[ok])
    if len(x) < 6 or np.std(x) == 0:
        return np.nan, np.nan, np.nan, int(len(x))

    def st(a, b):
        return np.sign(np.sum(a * b)) * np.sqrt(np.sum(b * b) / np.sum(a * a))
    rng = np.random.default_rng(1)
    boot = [st(x[i], y[i]) for i in (rng.integers(0, len(x), len(x)) for _ in range(2000))]
    return float(st(x, y)), float(np.std(boot)), float(np.corrcoef(x, y)[0, 1]), int(len(x))


def gaia_flags(sid, D, tab):
    f = f"{DAT}/gaia/vari_flags_{sid}.csv"
    if not os.path.exists(f) or os.path.getsize(f) == 0:
        return np.nan, np.nan
    fl = pd.read_csv(f)
    benutzt = fl.g_rfov_ccd_used.astype(str).str.strip("()[] ").str.split(",").apply(lambda v: sum(wahr(w) for w in v)) > 0
    benutzt.index = fl.transit_id.values.astype(np.int64)
    k = D["platz"][sid]
    i, j = D["anfang"][k], D["ende"][k]
    nr, g, _, _ = gg.besuchsnummern(k)
    kennung = D["kennung"][i:j]
    tief = np.where((1 - tab["g"]) > TIEF)[0]
    drin = np.isin(nr, tief)
    b = benutzt.reindex(kennung[drin])
    return int(drin.sum()), float(b.fillna(False).mean()) if drin.any() else np.nan


def dr3(sid, D):
    f = f"{DAT}/gaia/dr3_{sid}.csv"
    if not os.path.exists(f) or os.path.getsize(f) == 0:
        return {"dr3_durchgaenge": 0}
    d = pd.read_csv(f)
    d = d[~d.rejected_by_photometry.apply(wahr) & np.isfinite(d.g_transit_flux)]
    k = D["platz"][sid]
    i, j = D["anfang"][k], D["ende"][k]
    vier = pd.Series(D["g"][i:j], index=D["kennung"][i:j])
    vier = vier[~vier.index.duplicated()]
    m = d.set_index(d.transit_id.astype(np.int64)).g_transit_flux.to_frame("drei").join(vier.rename("vier"), how="inner").dropna()
    if len(m) < 8:
        return {"dr3_durchgaenge": len(m)}
    a, b = m.drei / m.drei.median(), m.vier / m.vier.median()
    return {"dr3_durchgaenge": len(m), "dr3_korrelation": float(np.corrcoef(a, b)[0, 1]),
            "dr3_abweichung_streu_prozent": float(100 * 1.4826 * np.median(np.abs(a / b - np.median(a / b)))),
            "dr3_spanne_prozent": float(100 * (a.max() - a.min())), "dr4_spanne_gleiche_prozent": float(100 * (b.max() - b.min()))}


def asassn(sid, tab):
    f = f"{DAT}/asassn/{sid}.csv"
    if not os.path.exists(f):
        return None, {"asassn_aufnahmen": 0}
    d = pd.read_csv(f)
    if len(d) == 0:
        return None, {"asassn_aufnahmen": 0}
    d = d[(d.flux > 0) & (d.mag_err < 0.1)].copy()
    d["t"] = d.hjd - 2455197.5
    teile = [x.assign(rel=x.flux / x.flux.median()) for _, x in d.groupby("camera") if len(x) >= 15]
    if not teile:
        return None, {"asassn_aufnahmen": len(d)}
    d = pd.concat(teile)
    paare = []
    for z, g in zip(tab["z"], tab["g"]):
        nah = d[np.abs(d.t - z) <= 20]
        if len(nah) >= 4:
            paare.append((g, nah.rel.median(), 1.2533 * 1.4826 * np.median(np.abs(nah.rel - nah.rel.median())) / np.sqrt(len(nah))))
    aus = {"asassn_aufnahmen": len(d), "asassn_kameras": d.camera.nunique(), "asassn_paare": len(paare),
           "asassn_von": float(d.t.min()), "asassn_bis": float(d.t.max())}
    if len(paare) >= 6:
        p = np.array(paare)
        s, se, r, n = hauptachse(p[:, 0], p[:, 1])
        aus.update(asassn_steigung=s, asassn_steigung_fehler=se, asassn_korrelation=r, asassn_fehler_median_prozent=float(100 * np.median(p[:, 2])))
    return d, aus


def neowise(sid, tab):
    f = f"{DAT}/neowise/besuche_{sid}.csv"
    if not os.path.exists(f):
        return None, {}
    b = pd.read_csv(f)
    z, g = tab["z"], tab["g"]
    gi = np.full(len(b), np.nan)
    for n, t in enumerate(b.zeit.values):
        davor, danach = np.where(z <= t)[0], np.where(z > t)[0]
        if len(davor) and len(danach) and z[danach[0]] - z[davor[-1]] <= 150:
            i, j = davor[-1], danach[0]
            gi[n] = g[i] + (g[j] - g[i]) * (t - z[i]) / (z[j] - z[i])
    b["gaia_g"] = gi
    aus = {"neowise_besuche": len(b), "neowise_mit_gaia": int(np.isfinite(gi).sum()), "w1_median": float(b.w1.median()), "w2_median": float(b.w2.median())}
    for k in ("w1", "w2"):
        b[k + "_rel"] = 10 ** (-0.4 * (b[k] - b[k].median()))
        s, se, r, n = hauptachse(gi, b[k + "_rel"].values)
        ok = np.isfinite(gi) & np.isfinite(b[k + "_rel"].values)
        # kleinste Quadrate (W gegen G): bei kleinem Signal die ehrlichere Angabe, die Hauptachse ueberschaetzt dann
        if ok.sum() >= 6:
            x, y = gi[ok] - gi[ok].mean(), b[k + "_rel"].values[ok] - b[k + "_rel"].values[ok].mean()
            kq = float(np.sum(x * y) / np.sum(x * x))
            rest = y - kq * x
            kq_f = float(np.sqrt(np.sum(rest ** 2) / (len(x) - 2) / np.sum(x * x)))
        else:
            kq = kq_f = np.nan
        aus.update({k + "_steigung": kq, k + "_steigung_fehler": kq_f, k + "_korrelation": r,
                    k + "_streu_prozent": float(100 * 1.4826 * np.nanmedian(np.abs(b[k + "_rel"] - 1)))})
        vor, nach = b[(b.zeit > 3300) & (b.zeit <= 3700)][k + "_rel"], b[b.zeit > 4400][k + "_rel"]
        aus[k + "_2023_gegen_2019_prozent"] = float(100 * (nach.median() - vor.median())) if len(vor) and len(nach) else np.nan
    return b, aus


def tess(sid):
    from astropy.io import fits
    from astropy.timeseries import LombScargle
    liste = f"{DAT}/tess_sektoren_liste.csv"
    if not os.path.exists(liste):
        return [], {}
    L = pd.read_csv(liste)
    L = L[L.source_id == sid]
    if not len(L):
        return [], {"tess_sektoren": 0}
    tic = str(int(L.tic.iloc[0]))
    zeilen, kurven = [], []
    for datei in sorted(glob.glob(f"{DAT}/tess/*{tic.zfill(16)}*")):
        try:
            hdu = fits.open(datei)
            d, kopf = hdu[1].data, hdu[0].header
        except Exception:
            continue
        spalte = next(k for k in ("PDCSAP_FLUX", "KSPSAP_FLUX", "DET_FLUX", "SAP_FLUX") if k in d.names)
        f = d[spalte].astype(float)
        gut = (d["QUALITY"] == 0) & np.isfinite(d["TIME"]) & np.isfinite(f)
        t, f = d["TIME"][gut].astype(float), f[gut] / np.nanmedian(f[gut])
        if len(t) < 200 or t.max() - t.min() < 10:      # Bruchstuecke von wenigen Tagen zaehlen nicht
            continue
        nr = np.floor(t / (2 / 24.0)).astype(np.int64)
        b = pd.DataFrame({"nr": nr, "t": t, "f": f}).groupby("nr").agg(t=("t", "mean"), f=("f", "median"), n=("f", "size"))
        b = b[b.n >= 2]
        frequenz, staerke = LombScargle(b.t.values, b.f.values).autopower(minimum_frequency=1 / 13.0, maximum_frequency=10.0, samples_per_peak=10)
        periode = 1 / frequenz[np.argmax(staerke)]
        # Flares: gleitender Median ueber etwa 6 Stunden, mindestens drei Punkte in Folge > 4 Sigma
        schritt = np.median(np.diff(t))
        fenster = max(5, int(round(0.25 / schritt)) | 1)
        glatt = pd.Series(f).rolling(fenster, center=True, min_periods=3).median().values
        rest = f - glatt
        sig = 1.4826 * np.nanmedian(np.abs(rest - np.nanmedian(rest)))
        hoch = rest > 4 * sig
        flares = sum(1 for i, j in zip(*laeufe(hoch)) if j - i + 1 >= 3)
        sektor = kopf.get("SECTOR", np.nan)
        zeilen.append({"source_id": sid, "tic": tic, "sektor": sektor, "datei": os.path.basename(datei), "spalte": spalte,
                       "takt_minuten": float(1440 * schritt), "tage": float(t.max() - t.min()), "periode": float(periode),
                       "ls_staerke": float(staerke.max()), "hub_prozent": float(100 * (np.percentile(b.f, 95) - np.percentile(b.f, 5))),
                       "flares": int(flares), "flares_je_tag": float(flares / (len(t) * schritt))})
        kurven.append((sektor, b.t.values, b.f.values))
    S = pd.DataFrame(zeilen)
    if not len(S):
        return [], {"tess_sektoren": 0, "tic": tic}
    return kurven, {"tic": tic, "tess_sektoren": len(S), "tess_periode_median": float(S.periode.median()),
                    "tess_periode_min": float(S.periode.min()), "tess_periode_max": float(S.periode.max()),
                    "tess_hub_min": float(S.hub_prozent.min()), "tess_hub_max": float(S.hub_prozent.max()),
                    "tess_flares": int(S.flares.sum()), "tess_flares_je_tag": float(S.flares.sum() / (S.flares / S.flares_je_tag.replace(0, np.nan)).fillna(S.tage).sum()),
                    "_tabelle": S}


def roentgen(sid, entfernung_pc, m_g, teff):
    """ROSAT (2RXS; ergebnisse/unruhige/kataloge_roentgen_vsx.csv): Fluss aus der Zaehlrate mit dem
    festen Faktor 6e-12 erg/cm^2 je Zaehlung (0,1 bis 2,4 keV), den Schmitt & Liefke (2004, A&A 417,
    651, Abschnitt 2) fuer Koronen naher Sterne benutzen. Leuchtkraft des Sterns aus M_G und der
    bolometrischen Korrektur nach Andrae et al. (2018, A&A 616, A8, Gl. 7 und Tabelle 4)."""
    k = pd.read_csv(f"{ERG}/kataloge_roentgen_vsx.csv").set_index("source_id")
    aus = {"vsx_typ": k.vsx_typ.get(sid), "vsx_periode": k.vsx_periode_tage.get(sid)}
    r = k.rosat_zaehlrate.get(sid, np.nan)
    if not np.isfinite(r):
        return {**aus, "rosat": False}
    fluss = r * 6.0e-12
    lx = 4 * np.pi * (entfernung_pc * 3.0857e18) ** 2 * fluss
    x = teff - 5772.0
    bc = 6.000e-02 + 6.731e-05 * x - 6.647e-08 * x ** 2 + 2.859e-11 * x ** 3 - 7.197e-15 * x ** 4
    lbol = 3.828e33 * 10 ** (-0.4 * (m_g + bc - 4.74))
    return {**aus, "rosat": True, "rosat_abstand_bogensekunden": 60 * k.rosat_abstand_bogenminuten[sid],
            "log_lx": float(np.log10(lx)), "log_lx_lbol": float(np.log10(lx / lbol))}


def laeufe(maske):
    m = np.concatenate([[False], maske, [False]])
    d = np.diff(m.astype(int))
    return np.where(d == 1)[0], np.where(d == -1)[0] - 1


def raumbewegung(ra, dec, parallaxe, pmra, pmdec, rv):
    """U (zum galaktischen Zentrum), V (in Drehrichtung), W (zum Nordpol), km/s, heliozentrisch."""
    a, d = np.radians(ra), np.radians(dec)
    T = np.array([[-0.0548755604162154, -0.8734370902348850, -0.4838350155487132],
                  [0.4941094278755837, -0.4448296299600112, 0.7469822444972189],
                  [-0.8676661490190047, -0.1980763734312015, 0.4559837761750669]])
    A = np.array([[np.cos(a) * np.cos(d), -np.sin(a), -np.cos(a) * np.sin(d)],
                  [np.sin(a) * np.cos(d), np.cos(a), -np.sin(a) * np.sin(d)],
                  [np.sin(d), 0, np.cos(d)]])
    k = 4.740470
    return T @ A @ np.array([rv, k * pmra / parallaxe, k * pmdec / parallaxe])


def naechste_gruppe(ra, dec, parallaxe, uvw):
    """Vergleich mit den jungen Bewegungsgruppen aus Gagne et al. (2018, ApJ 856, 23, Tabelle 9;
    daten/unruhige/banyan_gruppen.csv). Nur ein Anhaltspunkt, KEINE Mitgliedswahrscheinlichkeit:
    Abstand in der Geschwindigkeit (km/s) und im Ort (pc), jeweils auch in Einheiten der
    angegebenen Streuungen der Gruppe (ohne deren Korrelationen)."""
    G = pd.read_csv(f"{DAT}/banyan_gruppen.csv")
    a, d = np.radians(ra), np.radians(dec)
    T = np.array([[-0.0548755604162154, -0.8734370902348850, -0.4838350155487132],
                  [0.4941094278755837, -0.4448296299600112, 0.7469822444972189],
                  [-0.8676661490190047, -0.1980763734312015, 0.4559837761750669]])
    xyz = T @ (1000 / parallaxe * np.array([np.cos(a) * np.cos(d), np.sin(a) * np.cos(d), np.sin(d)]))
    dv = np.sqrt((G.U - uvw[0]) ** 2 + (G.V - uvw[1]) ** 2 + (G.W - uvw[2]) ** 2)
    dvs = np.sqrt(((G.U - uvw[0]) / G.sU) ** 2 + ((G.V - uvw[1]) / G.sV) ** 2 + ((G.W - uvw[2]) / G.sW) ** 2)
    dx = np.sqrt((G.X - xyz[0]) ** 2 + (G.Y - xyz[1]) ** 2 + (G.Z - xyz[2]) ** 2)
    dxs = np.sqrt(((G.X - xyz[0]) / G.sX) ** 2 + ((G.Y - xyz[1]) / G.sY) ** 2 + ((G.Z - xyz[2]) / G.sZ) ** 2)
    G = G.assign(dv=dv, dvs=dvs, dx=dx, dxs=dxs)
    nah = G[G.dv < 5.0].sort_values("dv")
    text = "; ".join(f"{r.gruppe} (dv {r.dv:.1f} km/s, Ort {r.dxs:.1f} Streuungen)" for r in nah.itertuples()) or "keine"
    return {"X": xyz[0], "Y": xyz[1], "Z": xyz[2], "gruppen_nah": text}


def blatt(sid, zeile, tab, a_d, n_b, kurven, pdf):
    fig = plt.figure(figsize=(11, 7.5))
    ax = fig.add_axes([0.07, 0.56, 0.9, 0.33])
    z = tab["z"]
    if a_d is not None:
        a_d = a_d.assign(bin=np.floor(a_d.t / 30))
        bb = a_d.groupby("bin").agg(t=("t", "mean"), rel=("rel", "median"), n=("rel", "size"))
        bb = bb[bb.n >= 4]
        ax.plot(bb.t, 100 * (bb.rel - 1), "s", color=GRUEN, ms=5, alpha=0.8, label="ASAS-SN V (Monatsmittel)")
    if n_b is not None:
        for k, farbe in (("w1", LILA), ("w2", "#c0392b")):
            ax.plot(n_b.zeit, 100 * (n_b[k + "_rel"] - 1), "D", color=farbe, ms=4, alpha=0.8, label="NEOWISE " + k.upper())
    ax.plot(z, 100 * (tab["bp"] - 1), "^", color=BLAU, ms=4, label="Gaia BP")
    ax.plot(z, 100 * (tab["rp"] - 1), "s", color=ORANGE, ms=4, label="Gaia RP")
    ax.plot(z, 100 * (tab["g"] - 1), "o", color="#191919", ms=5, label="Gaia G")
    ax.axhline(0, color="#888888", lw=0.8)
    ax.axhline(-10, color="#888888", lw=0.8, ls="--")
    ax.set_xlabel("Tage seit dem 1. Januar 2010")
    ax.set_ylabel("Helligkeit gegen den Median (%)")
    ax.legend(fontsize=7, ncol=6, loc="upper right", frameon=False)
    ax.grid(color="#dddddd", lw=0.5)
    fig.text(0.07, 0.95, f"Gaia DR4 {sid}", fontsize=13, weight="bold")
    fig.text(0.07, 0.915, zeile.get("kurztext", ""), fontsize=8, color="#444444")
    n = min(len(kurven), 4)
    for i, (sektor, t, f) in enumerate(kurven[:n]):
        bx = fig.add_axes([0.07 + i * 0.9 / n, 0.08, 0.9 / n - 0.035, 0.36])
        bx.plot(t - t.min(), 100 * (f - 1), ".", color="#191919", ms=2)
        bx.set_title(f"TESS Sektor {sektor}", fontsize=8)
        bx.set_xlabel("Tage", fontsize=8)
        bx.tick_params(labelsize=7)
        bx.grid(color="#dddddd", lw=0.5)
        if i == 0:
            bx.set_ylabel("Helligkeit im Sektor (%)", fontsize=8)
    fig.savefig(f"{ERG}/blatt_{sid}.png", dpi=110)
    pdf.savefig(fig)
    plt.close(fig)


if __name__ == "__main__":
    os.makedirs(ERG, exist_ok=True)
    print("NACHTRAEGLICH (post hoc), Auftrag vom 22.12.2026: Einzelpruefung der elf 'zu unruhigen' Sterne mit tiefen Verdunkelungen. Aendert nichts an der festgeschriebenen Suche.")
    D = gg.lade(mit_kennung=True)
    eig = pd.read_csv("../daten/dr4_eigenschaften.csv").set_index("source_id")
    sp = pd.read_csv("../daten/stichprobe_dr4.csv").set_index("source_id")
    bew = pd.read_csv("../daten/stichprobe_dr4_bewegung.csv").set_index("source_id")
    rvs = pd.read_csv(f"{DAT}/gaia_vari_rad_vel_statistics.csv").set_index("source_id")
    rot = pd.read_csv("../daten/rotation_dr4.csv").set_index("source_id")
    umg = pd.read_csv(f"{DAT}/umgebung_dr4.csv")
    zeilen, sektoren, gb, nb = [], [], [], []
    with PdfPages(f"{ERG}/alle_elf.pdf") as pdf:
        for sid in ua.ELF:
            tab = gg.tabelle(D["platz"][sid])
            z = {"source_id": sid, "ra": sp.ra[sid], "dec": sp.dec[sid], "entfernung_pc": 1000 / sp.parallax[sid], "g_mag": sp.phot_g_mean_mag[sid],
                 "bp_rp": sp.bp_rp[sid], "besuche": len(tab["z"]), "tiefster_prozent": 100 * (1 - tab["g"].min()),
                 "spanne_prozent": 100 * (tab["g"].max() - tab["g"].min())}
            s, se, r, n = hauptachse(tab["rp"] - 1, tab["bp"] - 1)
            z.update(bp_zu_rp=s, bp_zu_rp_fehler=se, bp_rp_korrelation=r)
            s, se, r, n = hauptachse(tab["g"] - 1, tab["bp"] - 1)
            z.update(bp_zu_g=s, bp_zu_g_fehler=se)
            s, se, r, n = hauptachse(tab["g"] - 1, tab["rp"] - 1)
            z.update(rp_zu_g=s, rp_zu_g_fehler=se)
            z["eintraege_tief"], z["tief_von_gaia_benutzt"] = gaia_flags(sid, D, tab)
            z.update(dr3(sid, D))
            a_d, a = asassn(sid, tab)
            z.update(a)
            n_b, nw = neowise(sid, tab)
            z.update(nw)
            gb.append(pd.DataFrame({"source_id": sid, "zeit": tab["z"], "g": tab["g"], "bp": tab["bp"], "rp": tab["rp"]}))
            if n_b is not None:
                nb.append(n_b.assign(source_id=sid))
            kurven, te = tess(sid)
            if "_tabelle" in te:
                sektoren.append(te.pop("_tabelle"))
            z.update(te)
            rv = bew.radial_velocity.get(sid, np.nan)
            if np.isfinite(rv):
                u, v, w = raumbewegung(sp.ra[sid], sp.dec[sid], sp.parallax[sid], bew.pmra[sid], bew.pmdec[sid], rv)
                z.update(U=u, V=v, W=w)
                z.update(naechste_gruppe(sp.ra[sid], sp.dec[sid], sp.parallax[sid], (u, v, w)))
            z.update(rv=rv, rv_messungen=rvs.num_selected_rv.get(sid, np.nan), rv_streu=rvs.std_dev_rv.get(sid, np.nan),
                     rv_spanne=rvs.range_rv.get(sid, np.nan), rv_streu_zu_fehler=rvs.std_dev_over_rms_err_rv.get(sid, np.nan),
                     vbroad=eig.vbroad[sid], ruwe=eig.ruwe[sid], teff=eig.teff[sid], gaia_periode=rot.best_rotation_period.get(sid, np.nan))
            z.update(roentgen(sid, z["entfernung_pc"], sp.M_G[sid], eig.teff[sid]))
            z["tess_hub_zu_spanne"] = z.get("tess_hub_max", np.nan) / z["spanne_prozent"]
            u_ = umg[(umg.stern == sid) & (umg.source_id != sid)]
            z["nachbarn_15"] = len(u_)
            z["nachbar_licht_15"] = float(np.sum(10 ** (-0.4 * (u_.phot_g_mean_mag - sp.phot_g_mean_mag[sid])))) if len(u_) else 0.0
            z["nachbar_naechster"] = float(u_.abstand.min()) if len(u_) else np.nan
            z["kurztext"] = (f"G {z['g_mag']:.2f}, BP-RP {z['bp_rp']:.2f}, {z['entfernung_pc']:.0f} pc; BP/RP {z['bp_zu_rp']:.2f}; "
                             f"TESS-Periode {z.get('tess_periode_median', np.nan):.2f} d, Hub {z.get('tess_hub_min', np.nan):.1f} bis {z.get('tess_hub_max', np.nan):.1f} %; "
                             f"W2/G {z.get('w2_steigung', np.nan):.2f}; ASAS-SN/G {z.get('asassn_steigung', np.nan):.2f}")
            zeilen.append(z)
            blatt(sid, z, tab, a_d, n_b, kurven, pdf)
            print(f"\n{sid}")
            for k, v in z.items():
                if k not in ("source_id", "kurztext"):
                    print(f"   {k:32s} {v:.4g}" if isinstance(v, (float, np.floating)) else f"   {k:32s} {v}")
    T = pd.DataFrame(zeilen).drop(columns="kurztext")
    T.to_csv(f"{ERG}/pruefung.csv", index=False)
    # Besuche fuer die Abbildung des Papers: Messreihen, deshalb unter daten/ (nicht im Archiv)
    pd.concat(gb).to_csv(f"{DAT}/besuche_gaia_elf.csv", index=False)
    pd.concat(nb).to_csv(f"{DAT}/besuche_neowise_elf.csv", index=False)
    if sektoren:
        pd.concat(sektoren).to_csv(f"{ERG}/tess_sektoren.csv", index=False)
    print("\nZusammenfassung")
    print(f"  BP/RP ueber alle Besuche: {T.bp_zu_rp.min():.2f} bis {T.bp_zu_rp.max():.2f}, Median {T.bp_zu_rp.median():.2f}")
    for k in ("w1", "w2"):
        if k + "_steigung" in T:
            print(f"  {k.upper()} gegen G: Median {T[k + '_steigung'].median():.2f}, Bereich {T[k + '_steigung'].min():.2f} bis {T[k + '_steigung'].max():.2f}")
    if "asassn_steigung" in T:
        print(f"  ASAS-SN V gegen G: {int(T.asassn_steigung.notna().sum())} Sterne, Median {T.asassn_steigung.median():.2f}, Korrelation Median {T.asassn_korrelation.median():.2f}")
    if "tess_periode_median" in T:
        print(f"  TESS: {int(T.tess_sektoren.fillna(0).gt(0).sum())} Sterne mit Lichtkurven, Periode {T.tess_periode_median.min():.2f} bis {T.tess_periode_median.max():.2f} Tage")
