"""NACHTRAEGLICH (post hoc), 23.12.2026: Gaias eigene Spektren (RVS) in den Durchgaengen der Ereignisse.

Eigene Nachrechnung des Schreib-Threads zum Befund des Gutachters aus der zwoelften Runde (Plan des Gutachters:
gutachten/nachpruefung/z4_plan_grvs.md, dort vor dem Blick in die Spektren festgelegt). Dieses Programm benutzt
keinen Programmtext des Gutachters. Gleich sind nur die Rohdaten (seine Abrufe vom Gaia-Archiv, unveraendert) und
die Messgroesse K aus seinem Plan; die Zuordnung der Durchgaenge zu den Ereignissen kommt hier aus den
festgeschriebenen Ergebnissen des Projekts (kandidaten_verdunkelungen.csv), nicht aus seinem Nachbau.

Daten (Gaia DR4, Datenserver des Archivs, anonym): EPOCH_SPECTRUM_RVS (je Durchgang 961 Werte, 846 bis 870 nm,
Schritt 0,025 nm, normiert, baryzentrisch) und EPOCH_PARAMETERS_RVS_SINGLE (je Durchgang Radialgeschwindigkeit,
Helligkeit im RVS-Band, Gueltigkeitskennzeichen), fuer die 13 Kandidaten und den Begleiter von Kandidat 13.

Messgroessen je Durchgang (S = Spektrum, V = Vorlage = Median der Spektren ausserhalb des Ereignisses):
  K   Plan des Gutachters: Mittel von S/V im Linienkern minus Mittel von S/V in der Umgebung, gemittelt ueber die
      drei Linien des Ca-II-Tripletts. K > 0: Linienkern aufgefuellt.
  A   wie K, aber mit S - V statt S/V: Auffuellung in Einheiten des Kontinuums.
  W   ueberschuessige Aequivalentbreite der drei Kerne zusammen (bis 0,1 nm von der Mitte), in Pikometern.
  f   Gegenprobe: Steigung von (1 - S) gegen (1 - V) fern der Ca-II-Linien (photosphaerische Linien; 1 = unveraendert).

Aufruf im Ordner code:  python3 rvs_spektren_ereignisse.py

Hauptfassung: Linienkern nach dem Wortlaut des Plans (hoechstens 0,05 nm von der Mitte), nur Durchgaenge mit gueltigem
G_RVS. Varianten: Kern aus den fuenf naechsten Werten, alle Durchgaenge, Vorlage ohne das Spektrum selbst, Fehler aus der
gewoehnlichen statt der robusten Streuung.
"""
import io
import zipfile

import numpy as np
import pandas as pd
from scipy import stats

import gutachten_gemeinsam as gg
import suche
import trefferquote as tq

ERG = "../ergebnisse"
ORDNER = "../daten/messreihen/rvs_epochen"
C_KMS = 299792.458
LINIEN = (850.036, 854.444, 866.452)          # Ca II, Vakuum, nm
WELLE = 846.0 + 0.025 * np.arange(961)
KERN_ABSTAND = 0.05                            # nm: Linienkern nach dem vorab abgelegten Plan (hoechstens 0,05 nm von der Mitte)
KERN_PIXEL = 5                                 # Variante: die fuenf Werte naechst der Linienmitte (hoechstens 0,0625 nm)
UMGEBUNG = (0.25, 1.0)                         # nm von der Linienmitte, beide Seiten
BREIT = 0.1                                    # nm, fuer die Aequivalentbreite
FERN = 1.2                                     # nm: weiter weg von allen drei Linien = "photosphaerisch"
TIEF = 0.04                                    # zweite Fassung von f: nur Werte, an denen die Vorlage so weit unter dem Kontinuum liegt
BEGLEITER13 = 5296896205962076416
ZUEGE = 200_000
ABSTAENDE = np.round(np.arange(-0.6, 0.6001, 0.025), 3)   # nm von der Linienmitte, fuer das gestapelte Differenzspektrum
STARTWERT = 20261223
AUS = []


def sag(text=""):
    print(text, flush=True)
    AUS.append(text)


def mad(x):
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    return 1.4826 * np.median(np.abs(x - np.median(x))) if len(x) else np.nan


# --- Lesen --------------------------------------------------------------------
def lies_parameter():
    z = zipfile.ZipFile(f"{ORDNER}/parameter_alle.zip")
    p = pd.concat([pd.read_csv(io.BytesIO(z.read(n))) for n in z.namelist()], ignore_index=True)
    for k in ("rv_validity_flag", "grvs_validity_flag", "emission_lines"):
        p[k] = p[k].astype(str).str.lower() == "true"
    return p


def lies_spektren(sid):
    z = zipfile.ZipFile(f"{ORDNER}/spektren_{sid}.zip")
    aus = {}
    for n in z.namelist():
        d = pd.read_csv(io.BytesIO(z.read(n)))
        assert len(d) == 961 and np.allclose(d.wavelength.values, WELLE) and (d.source_id == sid).all()
        assert d.transit_id.nunique() == 1
        aus[int(d.transit_id.iloc[0])] = (d.flux.values.astype(float), d.flux_error.values.astype(float))
    return aus


def g_reihe(a, zeilen):
    """Bereinigte Einzelmessungen in G (festgeschriebene Regel, schneller Rechenweg aus trefferquote.py)."""
    d = a.iloc[zeilen].sort_values("g_obs_time")
    g, _, _ = tq.bereinige_schnell(*(d[k].values.astype(float) for k in ("g_flux", "bp_flux", "rp_flux")),
                                   d.g0.values, d.bp0.values, d.rp0.values)
    return pd.DataFrame({"zeit": d.g_obs_time.values.astype(float), "g": g, "transit_id": d.transit_id.values.astype(np.int64)})


# --- Messgroessen -------------------------------------------------------------
def fenster(rv, kernart="plan"):
    """Pixelmasken je Linie (Kern, breiter Kern, Umgebung) und die Maske fern aller Linien, fuer die Radialgeschwindigkeit rv.

    kernart="plan": alle Werte bis KERN_ABSTAND von der Linienmitte (Wortlaut des vorab abgelegten Plans, Hauptfassung);
    kernart="pixel": die KERN_PIXEL Werte naechst der Linienmitte (Variante)."""
    mitten = [l * (1.0 + rv / C_KMS) for l in LINIEN]
    je = []
    for m in mitten:
        d = np.abs(WELLE - m)
        kern = np.zeros(len(WELLE), bool)
        if kernart == "pixel":
            kern[np.argsort(d)[:KERN_PIXEL]] = True
        else:
            kern = d <= KERN_ABSTAND + 1e-9
        je.append((kern, d <= BREIT + 1e-9, (d >= UMGEBUNG[0]) & (d <= UMGEBUNG[1])))
    fern = np.min([np.abs(WELLE - m) for m in mitten], axis=0) > FERN
    return mitten, je, fern


def messe(s, v, je, fern):
    """K, A, W, f und K je Linie fuer ein Spektrum s gegen die Vorlage v."""
    with np.errstate(invalid="ignore", divide="ignore"):
        r, d = s / v, s - v
    kk, aa, ww = [], [], 0.0
    for kern, breit, umg in je:
        if np.isfinite(r[kern]).sum() < 3 or np.isfinite(r[umg]).sum() < 20:
            kk.append(np.nan); aa.append(np.nan); ww = np.nan
            continue
        kk.append(np.nanmean(r[kern]) - np.nanmean(r[umg]))
        aa.append(np.nanmean(d[kern]) - np.nanmean(d[umg]))
        ww += np.nansum(d[breit] - np.nanmean(d[umg])) * 0.025 * 1000.0
    gut = fern & np.isfinite(s) & np.isfinite(v)
    f = np.polyfit(1.0 - v[gut], 1.0 - s[gut], 1)[0] if gut.sum() > 100 else np.nan
    tief = gut & (1.0 - np.where(np.isfinite(v), v, 1.0) >= TIEF)
    f4 = np.polyfit(1.0 - v[tief], 1.0 - s[tief], 1)[0] if tief.sum() > 20 else np.nan
    return {"K": float(np.nanmean(kk)) if np.isfinite(kk).any() else np.nan, "A": float(np.nanmean(aa)) if np.isfinite(aa).any() else np.nan,
            "W": float(ww), "f": float(f), "K1": kk[0], "K2": kk[1], "K3": kk[2], "f4": float(f4)}


def profil(s, v, mitten):
    """S - V um die drei Linien, auf Abstaende von der Linienmitte gebracht (linear interpoliert), Umgebung abgezogen: (3, n)."""
    d = s - v
    gut = np.isfinite(d)
    aus = []
    for m in mitten:
        abstand = np.abs(WELLE - m)
        umg = (abstand >= UMGEBUNG[0]) & (abstand <= UMGEBUNG[1]) & gut
        aus.append(np.interp(m + ABSTAENDE, WELLE[gut], d[gut]) - d[umg].mean())
    return np.array(aus)


def stern(sid, par, beginn, ende, nur_gueltig=True, eigene_vorlage=False, ersatzzeit=None, kern="plan"):
    """Alle Durchgaenge eines Sterns mit Spektrum: Messgroessen gegen die Vorlage aus den Durchgaengen ausserhalb [beginn, ende].

    nur_gueltig: Vorlage und Wertung nur aus Durchgaengen mit gueltigem G_RVS (Hauptfassung).
    eigene_vorlage: fuer die Durchgaenge ausserhalb eine Vorlage ohne das Spektrum selbst.
    ersatzzeit: Zeit des Durchgangs in G je transit_id, falls obs_time_rv fehlt."""
    sp = lies_spektren(sid)
    p = par[par.source_id == sid].set_index("transit_id")
    assert set(sp) <= set(p.index), "Spektrum ohne Zeile in den Werten je Durchgang"
    rv = float(p.radial_velocity[p.rv_validity_flag].median())
    mitten, je, fern = fenster(rv, kern)
    z = []
    for tid, (s, _) in sp.items():
        q = p.loc[tid]
        t = float(q.obs_time_rv)
        if not np.isfinite(t) and ersatzzeit is not None:
            t = float(ersatzzeit.get(tid, np.nan))
        z.append({"source_id": sid, "transit_id": tid, "zeit": t, "grvs_gueltig": bool(q.grvs_validity_flag), "grvs_grund": int(q.grvs_invalid_reason),
                  "rv_gueltig": bool(q.rv_validity_flag), "emission_kennzeichen": bool(q.emission_lines), "rv": float(q.radial_velocity),
                  "grvs_flux": float(q.grvs_flux), "grvs_flux_error": float(q.grvs_flux_error),
                  "im_ereignis": bool(np.isfinite(t) and beginn - 0.5 <= t <= ende + 0.5), "anteil_pixel": float(np.isfinite(s).mean())})
    z = pd.DataFrame(z).sort_values("zeit").reset_index(drop=True)
    z["gewertet"] = z.grvs_gueltig if nur_gueltig else True
    aussen = z[z.gewertet & ~z.im_ereignis].transit_id.tolist()
    if len(aussen) < 5:
        return z.assign(K=np.nan, A=np.nan, W=np.nan, f=np.nan, K1=np.nan, K2=np.nan, K3=np.nan, f4=np.nan), None, rv, mitten, {}
    stapel = np.array([sp[t][0] for t in aussen])
    vorlage = np.nanmedian(stapel, axis=0)
    werte, profile = [], {}
    for tid in z.transit_id:
        v = vorlage
        if eigene_vorlage and tid in aussen:
            v = np.nanmedian(stapel[[i for i, t in enumerate(aussen) if t != tid]], axis=0)
        werte.append(messe(sp[tid][0], v, je, fern))
        profile[tid] = profil(sp[tid][0], v, mitten)
    return pd.concat([z, pd.DataFrame(werte)], axis=1), vorlage, rv, mitten, profile


def unterschied(z, spalte):
    """D = Mittel im Ereignis minus Median ausserhalb; Fehler aus der Streuung ausserhalb (wie im Plan des Gutachters)."""
    w = z[z.gewertet & np.isfinite(z[spalte])]
    drin, aus = w[w.im_ereignis][spalte].values, w[~w.im_ereignis][spalte].values
    if len(drin) == 0 or len(aus) < 5:
        return None
    return {"n_ereignis": len(drin), "n_aussen": len(aus), "D": float(drin.mean() - np.median(aus)), "fehler": float(mad(aus) / np.sqrt(len(drin))),
            "fehler_std": float(aus.std(ddof=1) / np.sqrt(len(drin))), "drin": drin, "aus": aus}


def zusammen(teile, rng=None, fehler="fehler"):
    """Gewichtetes Mittel der D ueber die Kandidaten; mit rng die Zufallsprobe (gleich viele Durchgaenge von ausserhalb, ohne Zuruecklegen)."""
    w = np.array([1.0 / t[fehler] ** 2 for t in teile])
    mittel = float(np.sum(w * np.array([t["D"] for t in teile])) / w.sum())
    aus = {"kandidaten": len(teile), "spektren": int(sum(t["n_ereignis"] for t in teile)), "mittel": mittel, "fehler": float(w.sum() ** -0.5),
           "positiv": int(sum(t["D"] > 0 for t in teile))}
    if rng is not None:
        summe = np.zeros(ZUEGE)
        for g, t in zip(w, teile):
            wahl = rng.random((ZUEGE, len(t["aus"]))).argsort(axis=1)[:, :t["n_ereignis"]]
            summe += g * (t["aus"][wahl].mean(axis=1) - np.median(t["aus"]))
        zufall = summe / w.sum()
        aus.update({"zufall_streuung": float(zufall.std()), "zufall_groesster": float(zufall.max()), "zufall_mindestens": int((zufall >= mittel).sum())})
    return aus


def vorhersage(vorlage, je, fern, ziel, art, groesse="f"):
    """f, wenn die Auffuellung K = ziel von Fremdlicht (art 'licht') oder einer verbreiterten Abbildung (art 'breit') kaeme."""
    def gestoert(x):
        if art == "licht":
            return (vorlage + x) / (1.0 + x)
        halb = int(np.ceil(4 * x)) + 1
        kern = np.exp(-0.5 * (np.arange(-halb, halb + 1) / x) ** 2)
        v = np.where(np.isfinite(vorlage), vorlage, 1.0)
        return np.where(np.isfinite(vorlage), np.convolve(v, kern / kern.sum(), mode="same"), np.nan)
    unten, oben = 1e-4, (1.0 if art == "licht" else 12.0)
    if messe(gestoert(oben), vorlage, je, fern)["K"] < ziel:
        return np.nan, np.nan
    for _ in range(50):
        mitte = 0.5 * (unten + oben)
        if messe(gestoert(mitte), vorlage, je, fern)["K"] < ziel:
            unten = mitte
        else:
            oben = mitte
    return messe(gestoert(oben), vorlage, je, fern)[groesse], oben


def main():
    rng = np.random.default_rng(STARTWERT)
    sag("NACHTRAEGLICH (post hoc), 23.12.2026: Gaias RVS-Spektren in den Ereignissen, eigene Nachrechnung des Schreib-Threads.")
    erg = pd.read_csv(f"{ERG}/kandidaten_verdunkelungen.csv")
    erg = erg[erg.source_id.isin(gg.KANDIDATEN)].assign(nr=lambda d: d.source_id.map(gg.NUMMER)).sort_values("nr").reset_index(drop=True)
    assert len(erg) == 13
    par = lies_parameter()
    a = pd.read_pickle(tq.SPEICHER)
    zeilen = a.groupby("source_id").indices

    # --- Durchgaenge, Messgroessen ----------------------------------------------
    alle, teile = [], {s: [] for s in ("K", "A", "W", "f", "K1", "K2", "K3", "f4")}
    neben, eigen, plan, neben_alle, vorlagen, g_von, profile_von, ohne_zeit = [], [], [], [], {}, {}, {}, 0
    eigen_f, eigen_f4, eigen_z = [], [], {}        # f mit Vorlagen ohne das Spektrum selbst (fuer die Gegenprobe je Kandidat)
    sag()
    sag("Teil 1: Durchgaenge mit Spektrum je Kandidat (Hauptfassung: nur Durchgaenge mit gueltigem G_RVS)")
    sag("  Nr.  Spektren  gueltig  im Ereignis: alle / gueltig   RV km/s   Kerntiefe der Vorlage   Lage der Linienminima gegen die Erwartung (nm)")
    for e in erg.itertuples():
        sid = int(e.source_id)
        g = g_reihe(a, zeilen[sid])
        g["g_rel"] = g.g / np.nanmedian(g.g.values) - 1.0
        g_von[e.nr] = g
        ersatz = dict(zip(g.transit_id.tolist(), g.zeit.tolist()))
        z, vorlage, rv, mitten, profile = stern(sid, par, e.beginn, e.ende, ersatzzeit=ersatz)
        profile_von[e.nr] = profile
        ohne_zeit += int(par[(par.source_id == sid) & par.transit_id.isin(z.transit_id)].obs_time_rv.isna().sum())
        z = z.merge(g[["transit_id", "g_rel", "zeit"]].rename(columns={"zeit": "zeit_g"}), on="transit_id", how="left")
        z.insert(0, "nr", e.nr)
        kern_tiefe, lage = [], []
        if vorlage is not None:
            vorlagen[e.nr] = (vorlage, rv)
            _, je, fern = fenster(rv)
            for m, (kern, _, umg) in zip(mitten, je):
                kern_tiefe.append(np.nanmean(vorlage[kern]) / np.nanmean(vorlage[umg]))
                nah = np.abs(WELLE - m) <= 0.15
                i = np.flatnonzero(nah)[np.nanargmin(vorlage[nah])]
                c = np.polyfit(WELLE[i - 2:i + 3] - WELLE[i], vorlage[i - 2:i + 3], 2)
                lage.append(WELLE[i] - c[1] / (2 * c[0]) - m)
        alle.append(z)
        sag(f"  {e.nr:>3}  {len(z):>8}  {int(z.grvs_gueltig.sum()):>7}  {int(z.im_ereignis.sum()):>12} / {int((z.im_ereignis & z.grvs_gueltig).sum()):<7}"
            f"  {rv:+8.1f}   " + (" ".join(f"{x:.2f}" for x in kern_tiefe) if kern_tiefe else "-") + "          "
            + (" ".join(f"{x:+.3f}" for x in lage) if lage else "-")
            + f"   zugeordnet zu G ueber transit_id: {int(z.zeit_g.notna().sum())} von {len(z)}")
        for spalte in teile:
            u = unterschied(z, spalte)
            if u is not None:
                teile[spalte].append({"nr": e.nr, **u})
        zn = stern(sid, par, e.beginn, e.ende, nur_gueltig=False, ersatzzeit=ersatz)[0]
        u = unterschied(zn, "K")
        if u is not None:
            neben.append({"nr": e.nr, **u})
        neben_alle.append(zn.assign(nr=e.nr).merge(g[["transit_id", "g_rel"]], on="transit_id", how="left"))
        zp = stern(sid, par, e.beginn, e.ende, ersatzzeit=ersatz, kern="pixel")[0]
        u = unterschied(zp, "K")
        if u is not None:
            plan.append({"nr": e.nr, **u})
        ze = stern(sid, par, e.beginn, e.ende, eigene_vorlage=True, ersatzzeit=ersatz)[0]
        eigen_z[e.nr] = ze
        u = unterschied(ze, "K")
        if u is not None:
            eigen.append({"nr": e.nr, **u})
        u = unterschied(ze, "f")
        if u is not None:
            eigen_f.append({"nr": e.nr, **u})
        u = unterschied(ze, "f4")
        if u is not None:
            eigen_f4.append({"nr": e.nr, **u})
    alle = pd.concat(alle, ignore_index=True)
    del a
    anzahl = alle.groupby("nr").agg(spektren=("K", "size"), gueltig=("grvs_gueltig", "sum"), im_ereignis=("im_ereignis", "sum")).reset_index()
    anzahl["im_ereignis_gueltig"] = (alle[alle.im_ereignis & alle.grvs_gueltig].groupby("nr").size().reindex(anzahl.nr).fillna(0).astype(int).values)
    anzahl.astype(int).to_csv(f"{ERG}/rvs_spektren_anzahl.csv", index=False)     # Zahl der Spektren je Kandidat (fuer das Paper)
    dt = (alle.zeit - alle.zeit_g).dropna() * 86400.0
    sag(f"  Spektren ohne obs_time_rv (Zeit dann aus G): {ohne_zeit}; Zeit des Spektrums minus Zeit in G bei gleicher transit_id: "
        f"Median {dt.median():+.0f} s, Spanne {dt.min():+.0f} bis {dt.max():+.0f} s ({len(dt)} Durchgaenge)")

    # --- Teil 2: Auffuellung im Ereignis ----------------------------------------
    sag()
    sag("Teil 2: Kerne des Ca-II-Tripletts in den Durchgaengen der Ereignisse gegen die uebrigen desselben Sterns")
    sag("  Nr.  n im Ereignis  n aussen   D(K)      Fehler    D/Fehler   D(A) Kontinuum   D(W) pm    einzelne K im Ereignis (minus Median aussen)")
    for t in teile["K"]:
        ta = next(x for x in teile["A"] if x["nr"] == t["nr"]); tw = next(x for x in teile["W"] if x["nr"] == t["nr"])
        sag(f"  {t['nr']:>3}  {t['n_ereignis']:>13}  {t['n_aussen']:>8}  {t['D']:+.4f}   {t['fehler']:.4f}   {t['D'] / t['fehler']:+7.1f}    {ta['D']:+.4f}         {tw['D']:+6.2f}    "
            + " ".join(f"{x - np.median(t['aus']):+.3f}" for x in t["drin"]))
    zahlen = {}
    for spalte, einheit in (("K", "Verhaeltnis"), ("A", "Kontinuum"), ("W", "pm"), ("K1", "850 nm"), ("K2", "854 nm"), ("K3", "866 nm")):
        r = zusammen(teile[spalte], rng)
        sag(f"  alle zusammen, {spalte} ({einheit}): {r['mittel']:+.4f} +- {r['fehler']:.4f} ({r['mittel'] / r['fehler']:.1f} Fehler), positiv bei {r['positiv']} von {r['kandidaten']} Kandidaten, "
            f"{r['spektren']} Spektren; Zufall: Streuung {r['zufall_streuung']:.4f}, groesster Wert {r['zufall_groesster']:+.4f}, mindestens so gross: {r['zufall_mindestens']} von {ZUEGE}")
        zahlen.update({f"{spalte}_{k}": v for k, v in r.items()})
    for name, liste in (("Nebenfassung (alle Durchgaenge mit Spektrum)", neben), ("ausserhalb mit eigener Vorlage ohne das Spektrum selbst", eigen)):
        r = zusammen(liste, rng)
        sag(f"  {name}: K {r['mittel']:+.4f} +- {r['fehler']:.4f}, positiv bei {r['positiv']} von {r['kandidaten']}, {r['spektren']} Spektren; "
            f"Zufall mindestens so gross: {r['zufall_mindestens']} von {ZUEGE}   [Kandidaten {', '.join(str(t['nr']) for t in liste)}]")
        zahlen.update({f"{'neben' if liste is neben else 'eigen'}_{k}": v for k, v in r.items()})
    for t in neben:
        sag(f"     Nebenfassung Kandidat {t['nr']:>2}: n = {t['n_ereignis']}, D = {t['D']:+.4f} +- {t['fehler']:.4f}")
    r = zusammen(plan, rng)
    sag(f"  Variante, Kern aus den fuenf Werten naechst der Linienmitte: K {r['mittel']:+.4f} +- {r['fehler']:.4f}, positiv bei {r['positiv']} von {r['kandidaten']}; "
        f"Zufall mindestens so gross: {r['zufall_mindestens']} von {ZUEGE}")
    sag("     je Kandidat (Nr.: D +- Fehler): " + "; ".join(f"{t['nr']}: {t['D']:+.4f} +- {t['fehler']:.4f}" for t in plan))
    zahlen.update({f"pixel_{k}": v for k, v in r.items()})
    r = zusammen([t for t in plan if t["nr"] != 13], rng)
    sag(f"     ohne Kandidat 13: {r['mittel']:+.4f} +- {r['fehler']:.4f}")
    r = zusammen(teile["K"], rng, fehler="fehler_std")
    sag(f"  Variante, Fehler und Gewichte aus der gewoehnlichen Streuung ausserhalb statt der robusten: K {r['mittel']:+.4f} +- {r['fehler']:.4f} "
        f"({r['mittel'] / r['fehler']:.1f} Fehler); Zufall mindestens so gross: {r['zufall_mindestens']} von {ZUEGE}")
    sag("     je Kandidat (Nr.: D / Fehler robust, gewoehnlich): " + "; ".join(f"{t['nr']}: {t['D'] / t['fehler']:.1f}, {t['D'] / t['fehler_std']:.1f}" for t in teile["K"]))
    zahlen.update({f"std_{k}": v for k, v in r.items()})
    zahlen.update({"einzeln_ab3_robust": int(sum(t["D"] / t["fehler"] >= 3 for t in teile["K"])), "einzeln_ab3_std": int(sum(t["D"] / t["fehler_std"] >= 3 for t in teile["K"]))})
    na = pd.concat(neben_alle, ignore_index=True)
    sag("  Alle Durchgaenge in den Ereignissen, auch die mit ungueltigem G_RVS (gegen die Vorlage der Hauptfassung; jeweils minus Median der gueltigen ausserhalb):")
    sag("     Nr.  Tag       G_RVS gueltig  Grund   K        f        RV km/s   G in diesem Durchgang %")
    zeilen_t = []
    for nr, d in alle.groupby("nr"):
        aus = d[~d.im_ereignis & d.grvs_gueltig]
        ao = eigen_z[nr]; ao = ao[~ao.im_ereignis & ao.grvs_gueltig]          # dieselben Vergleichsspektren, je gegen eine Vorlage ohne sich selbst
        for t in d[d.im_ereignis].itertuples():
            zeilen_t.append({"nr": nr, "tag": round(t.zeit, 2), "grvs_gueltig": bool(t.grvs_gueltig), "grund": int(t.grvs_grund),
                             "K_mehr": float(t.K - np.nanmedian(aus.K)), "f_mehr": float(t.f - np.nanmedian(aus.f)),
                             "K_mehr_ohne": float(t.K - np.nanmedian(ao.K)), "f_mehr_ohne": float(t.f - np.nanmedian(ao.f)),
                             "f4_mehr_ohne": float(t.f4 - np.nanmedian(ao.f4)),
                             "rv_mehr": float(t.rv - np.nanmedian(aus.rv[aus.rv_gueltig])),
                             "g_mehr_prozent": float(100 * (t.g_rel - np.nanmedian(aus.g_rel))) if np.isfinite(t.g_rel) else np.nan})
            z_ = zeilen_t[-1]
            sag(f"     {nr:>3}  {t.zeit:8.2f}  {'ja' if t.grvs_gueltig else 'nein':<13}  {t.grvs_grund:>5}   {z_['K_mehr']:+.3f}   {z_['f_mehr']:+.3f}   "
                f"{z_['rv_mehr']:+6.1f}    " + ("-" if not np.isfinite(t.g_rel) else f"{z_['g_mehr_prozent']:+.2f}"))
    tab = pd.DataFrame(zeilen_t)
    ung = tab[~tab.grvs_gueltig]
    sag(f"  ungueltige Durchgaenge in Ereignissen: {len(ung)} bei Kandidaten {sorted(set(ung.nr))}; K {ung.K_mehr.min():+.3f} bis {ung.K_mehr.max():+.3f}, "
        f"f {ung.f_mehr.min():+.3f} bis {ung.f_mehr.max():+.3f}; Kandidat 13 allein: f {ung[ung.nr == 13].f_mehr.min():+.3f} bis {ung[ung.nr == 13].f_mehr.max():+.3f}")
    zahlen.update({"ereignis_durchgaenge": len(tab), "ereignis_durchgaenge_gueltig": int(tab.grvs_gueltig.sum()), "ereignis_kandidaten_alle": int(tab.nr.nunique()),
                   "ereignis_kandidaten_gueltig": int(tab[tab.grvs_gueltig].nr.nunique())})
    ev = na[na.im_ereignis & na.grvs_gueltig]
    med = na[~na.im_ereignis & na.rv_gueltig].groupby("nr").rv.median()
    drv = ev.rv.values - med.reindex(ev.nr).values
    sag(f"  Radialgeschwindigkeit in den {len(ev)} gewerteten Ereignis-Durchgaengen minus Median ausserhalb: Mittel {np.nanmean(drv):+.2f} km/s, groesster Betrag {np.nanmax(np.abs(drv)):.2f} km/s")
    zahlen.update({"rv_ereignis_mittel": float(np.nanmean(drv)), "rv_ereignis_groesster_betrag": float(np.nanmax(np.abs(drv)))})
    sag("  Helligkeit in G ausserhalb der Ereignisse, getrennt nach dem Kennzeichen von G_RVS (Median in Prozent, Anzahl):")
    for nr, d in na[~na.im_ereignis & np.isfinite(na.g_rel)].groupby("nr"):
        j, n = d[d.grvs_gueltig].g_rel, d[~d.grvs_gueltig].g_rel
        if len(n) >= 2:
            sag(f"     Kandidat {nr:>2}: gueltig {100 * j.median():+.2f} ({len(j)}), ungueltig {100 * n.median():+.2f} ({len(n)}); K ungueltig minus gueltig: "
                f"{np.nanmedian(d[~d.grvs_gueltig].K) - np.nanmedian(d[d.grvs_gueltig].K):+.3f}")
    ohne13 = [t for t in teile["K"] if t["nr"] != 13]
    r = zusammen(ohne13, rng)
    sag(f"  ohne Kandidat 13: K {r['mittel']:+.4f} +- {r['fehler']:.4f}, Zufall mindestens so gross: {r['zufall_mindestens']} von {ZUEGE}")
    zahlen.update({f"ohne13_{k}": v for k, v in r.items()})
    w = alle[alle.gewertet & np.isfinite(alle.K)]
    rang = [float((w[(w.nr == n) & ~w.im_ereignis].K.values < k).mean()) for n, k in zip(w[w.im_ereignis].nr, w[w.im_ereignis].K)]
    sag(f"  Rang der {len(rang)} Ereignis-Spektren unter den uebrigen desselben Sterns (Anteil darunter): " + " ".join(f"{x:.2f}" for x in rang))
    zahlen.update({"spektren_ueber_allen_uebrigen": int(sum(x == 1.0 for x in rang)), "spektren_ueber_median": int(sum(x > 0.5 for x in rang)),
                   "rang_kleinster": float(min(rang))})
    pw = [(np.sum(w[(w.nr == n) & ~w.im_ereignis].K.values >= k) + 1.0) / ((w.nr == n) & ~w.im_ereignis).sum().__add__(1.0)
          for n, k in zip(w[w.im_ereignis].nr, w[w.im_ereignis].K)]
    fisher = float(stats.chi2.sf(-2.0 * np.log(pw).sum(), 2 * len(pw)))
    sag(f"  Verteilungsfrei (Rang je Stern, nach Fisher zusammengefasst; behandelt die {len(pw)} Spektren als unabhaengig): P = {fisher:.1e}")
    zahlen["rang_fisher_p"] = fisher

    # --- gestapeltes Differenzspektrum (fuer die Abbildung) ----------------------
    gew = alle[alle.gewertet & np.isfinite(alle.K)]
    innen = [(nr, t) for nr, t in zip(gew[gew.im_ereignis].nr, gew[gew.im_ereignis].transit_id)]
    aussen = {nr: d.transit_id.tolist() for nr, d in gew[~gew.im_ereignis].groupby("nr")}
    stapel = np.array([profile_von[nr][t] for nr, t in innen])                     # (11, 3, n)
    anzahl = pd.Series([nr for nr, _ in innen]).value_counts()
    zufall = np.zeros((5000, len(ABSTAENDE)))
    for i in range(len(zufall)):
        teil = [profile_von[nr][t].mean(axis=0) for nr, n in anzahl.items() for t in rng.choice(aussen[nr], size=n, replace=False)]
        zufall[i] = np.mean(teil, axis=0)
    pz = np.percentile(zufall, [2.5, 16, 84, 97.5], axis=0)
    pd.DataFrame({"abstand_nm": ABSTAENDE, "ereignis": stapel.mean(axis=(0, 1)), "ereignis_850": stapel[:, 0].mean(axis=0),
                  "ereignis_854": stapel[:, 1].mean(axis=0), "ereignis_866": stapel[:, 2].mean(axis=0),
                  "zufall_2.5": pz[0], "zufall_16": pz[1], "zufall_84": pz[2], "zufall_97.5": pz[3]}).to_csv(f"{ERG}/rvs_spektren_stapel.csv", index=False)
    mitte = np.abs(ABSTAENDE) < 0.06
    sag()
    sag(f"  Gestapeltes Differenzspektrum der {len(innen)} Ereignis-Spektren (ungewichtet, drei Linien gemittelt): Mittel innerhalb 0,05 nm "
        f"{stapel.mean(axis=(0, 1))[mitte].mean():+.4f} des Kontinuums; 5000 Zufallsstapel dort: {zufall[:, mitte].mean(axis=1).std():.4f} Streuung, groesster {zufall[:, mitte].mean(axis=1).max():+.4f}")
    halb = stapel.mean(axis=(0, 1)); spitze = halb[mitte].max()
    breite = ABSTAENDE[halb >= 0.5 * spitze]
    sag(f"  Hoechster Wert {spitze:+.4f}; ueber der halben Hoehe zwischen {breite.min():+.3f} und {breite.max():+.3f} nm")
    zahlen.update({"stapel_mitte": float(stapel.mean(axis=(0, 1))[mitte].mean()), "stapel_spitze": float(spitze),
                   "stapel_halb_links": float(breite.min()), "stapel_halb_rechts": float(breite.max())})

    # --- Teil 3: dieselbe Beziehung ausserhalb der Ereignisse --------------------
    sag()
    sag("Teil 3: K gegen die Helligkeit in G im selben Durchgang, nur Durchgaenge ausserhalb der Ereignisse")
    x_alle, y_alle, je_stern = [], [], []
    for nr, d in w[~w.im_ereignis & np.isfinite(w.g_rel)].groupby("nr"):
        if len(d) < 6:
            continue
        x, y = d.g_rel.values - np.median(d.g_rel.values), d.K.values - np.median(d.K.values)
        x_alle.append(x); y_alle.append(y)
        je_stern.append((nr, len(d), np.polyfit(x, y, 1)[0], 100 * mad(d.g_rel.values)))
    x, y = np.concatenate(x_alle), np.concatenate(y_alle)
    steigung = float((x * y).sum() / (x * x).sum())
    rest = y - steigung * x
    fehler = float(np.sqrt((rest ** 2).sum() / (len(x) - len(je_stern) - 1) / (x * x).sum()))
    zieh = rng.integers(0, len(x), size=(20000, len(x)))
    boot = (x[zieh] * y[zieh]).sum(axis=1) / (x[zieh] ** 2).sum(axis=1)
    sag(f"  alle Kandidaten zusammen (je Stern um den Median verschoben): {len(x)} Durchgaenge, Steigung {steigung:+.2f} +- {fehler:.2f} "
        f"(Ziehen mit Zuruecklegen: +- {boot.std():.2f}); negativ bei {sum(s[2] < 0 for s in je_stern)} von {len(je_stern)} Sternen")
    sag("  je Stern (Nr.: n, Steigung, Schwankung in G in Prozent): " + "; ".join(f"{n}: {k}, {s:+.1f}, {m:.1f}" for n, k, s, m in je_stern))
    ev = w[w.im_ereignis & np.isfinite(w.g_rel)].copy()
    med = w[~w.im_ereignis].groupby("nr")[["K", "g_rel"]].median()
    ev["K_mehr"] = ev.K.values - med.K.reindex(ev.nr).values
    ev["g_mehr"] = ev.g_rel.values - med.g_rel.reindex(ev.nr).values
    ev["erwartet"] = steigung * ev.g_mehr
    sag(f"  Ereignis-Durchgaenge mit gueltigem G im selben Durchgang: {len(ev)}; K ueber dem Median aussen im Mittel {ev.K_mehr.mean():+.4f}, "
        f"nach der Beziehung erwartet {ev.erwartet.mean():+.4f}; Rest {(ev.K_mehr - ev.erwartet).mean():+.4f} +- {(ev.K_mehr - ev.erwartet).std(ddof=1) / np.sqrt(len(ev)):.4f}")
    zi = rng.integers(0, len(ev), size=(20000, len(ev)))
    verh = ev.K_mehr.values[zi].mean(axis=1) / (boot * ev.g_mehr.values[zi].mean(axis=1))
    sag(f"  beobachtete Auffuellung durch die nach der Beziehung erwartete: {ev.K_mehr.mean() / ev.erwartet.mean():.2f} +- {verh.std():.2f} "
        f"(Ziehen mit Zuruecklegen ueber die Durchgaenge innen und aussen; 2,5- und 97,5-%-Wert {np.percentile(verh, 2.5):.2f} und {np.percentile(verh, 97.5):.2f})")
    zahlen.update({"verhaeltnis_beob_erw": float(ev.K_mehr.mean() / ev.erwartet.mean()), "verhaeltnis_fehler": float(verh.std()),
                   "verhaeltnis_u": float(np.percentile(verh, 2.5)), "verhaeltnis_o": float(np.percentile(verh, 97.5))})
    # Fassungen der Steigung (Hinweis des Gutachters vom 23.12.2026, 16:03 MEZ: ihre Groesse haengt an der Gewichtung).
    # Hier vier Rechenwege an denselben Durchgaengen; im Paper wird nur das Vorzeichen fest genannt, die Groesse als Spanne.
    aus3 = w[~w.im_ereignis & np.isfinite(w.g_rel)]
    aus3 = aus3[aus3.groupby("nr").K.transform("size") >= 6]
    assert len(aus3) == len(x)
    fass = {"Median je Stern abgezogen, ungewichtet (Hauptfassung)": steigung}
    gx = aus3.g_rel.values - aus3.groupby("nr").g_rel.transform("median").values
    gy = aus3.K.values - aus3.groupby("nr").K.transform("median").values
    gw = 1.0 / aus3.groupby("nr").K.transform(lambda v: (1.4826 * mad(v.values)) ** 2).values
    fass["Median je Stern abgezogen, gewichtet mit 1/Streuung von K je Stern zum Quadrat"] = float((gw * gx * gy).sum() / (gw * gx * gx).sum())
    mx = aus3.g_rel.values - aus3.groupby("nr").g_rel.transform("mean").values
    my = aus3.K.values - aus3.groupby("nr").K.transform("mean").values
    fass["Mittel je Stern abgezogen, ungewichtet"] = float((mx * my).sum() / (mx * mx).sum())
    fass["nichts abgezogen, eine Gerade mit Achsenabschnitt ueber alle Durchgaenge"] = float(np.polyfit(aus3.g_rel.values, aus3.K.values, 1)[0])
    sag("  Fassungen der Steigung und das Verhaeltnis beobachtet/erwartet in den Ereignissen dazu:")
    for name, wert in fass.items():
        sag(f"    {name}: {wert:+.2f}; Verhaeltnis {ev.K_mehr.mean() / (wert * ev.g_mehr.mean()):.2f}")
    werte = np.array(list(fass.values()))
    zahlen.update({"steigung_gewichtet": fass["Median je Stern abgezogen, gewichtet mit 1/Streuung von K je Stern zum Quadrat"],
                   "steigung_mittel_abgezogen": fass["Mittel je Stern abgezogen, ungewichtet"],
                   "steigung_ohne_abzug": fass["nichts abgezogen, eine Gerade mit Achsenabschnitt ueber alle Durchgaenge"],
                   "steigung_flachste": float(werte.max()), "steigung_steilste": float(werte.min()),
                   "verhaeltnis_kleinstes": float(ev.K_mehr.mean() / (werte.min() * ev.g_mehr.mean())),
                   "verhaeltnis_groesstes": float(ev.K_mehr.mean() / (werte.max() * ev.g_mehr.mean())),
                   "ereignis_kandidaten_ueber_gerade": int((ev.assign(r=ev.K_mehr - ev.erwartet).groupby("nr").r.mean() > 0).sum()),
                   "ereignis_kandidaten_mit_g": int(ev.nr.nunique())})
    zahlen.update({"steigung": steigung, "steigung_fehler": fehler, "steigung_fehler_ziehen": float(boot.std()), "steigung_n": len(x),
                   "steigung_negativ": int(sum(s[2] < 0 for s in je_stern)), "steigung_sterne": len(je_stern),
                   "ereignis_mit_g": len(ev), "ereignis_K_mehr": float(ev.K_mehr.mean()), "ereignis_K_erwartet": float(ev.erwartet.mean())})

    # Dieselben vier Rechenwege mit der Helligkeit je Besuch statt je Durchgang (dreizehnte Runde der Begutachtung, Punkt AA-6):
    # Median der gueltigen G-Durchgaenge innerhalb eines Vierteltags um den RVS-Durchgang, wie in Teil 5. Nachtraeglich.
    def g_besuch(nr, zeit):
        g = g_von[nr]
        v = g.g_rel[(g.zeit >= zeit - 0.25) & (g.zeit <= zeit + 0.25)].values
        return float(np.nanmedian(v)) if np.isfinite(v).any() else np.nan
    wb = w.copy()
    wb["g_bes"] = [g_besuch(n, t) for n, t in zip(wb.nr, wb.zeit)]
    ausb = wb[~wb.im_ereignis & np.isfinite(wb.g_bes)]
    ausb = ausb[ausb.groupby("nr").K.transform("size") >= 6]
    bx = ausb.g_bes.values - ausb.groupby("nr").g_bes.transform("median").values
    by = ausb.K.values - ausb.groupby("nr").K.transform("median").values
    bw = 1.0 / ausb.groupby("nr").K.transform(lambda v: (1.4826 * mad(v.values)) ** 2).values
    bmx = ausb.g_bes.values - ausb.groupby("nr").g_bes.transform("mean").values
    bmy = ausb.K.values - ausb.groupby("nr").K.transform("mean").values
    fassb = {"Median je Stern abgezogen, ungewichtet": float((bx * by).sum() / (bx * bx).sum()),
             "Median je Stern abgezogen, gewichtet": float((bw * bx * by).sum() / (bw * bx * bx).sum()),
             "Mittel je Stern abgezogen, ungewichtet": float((bmx * bmy).sum() / (bmx * bmx).sum()),
             "nichts abgezogen": float(np.polyfit(ausb.g_bes.values, ausb.K.values, 1)[0])}
    evb = wb[wb.im_ereignis & np.isfinite(wb.g_bes)].copy()
    medb = wb[~wb.im_ereignis & np.isfinite(wb.g_bes)].groupby("nr")[["K", "g_bes"]].median()
    evb["K_mehr"] = evb.K.values - medb.K.reindex(evb.nr).values
    evb["g_mehr"] = evb.g_bes.values - medb.g_bes.reindex(evb.nr).values
    negb = sum(np.polyfit(d.g_bes.values, d.K.values, 1)[0] < 0 for _, d in ausb.groupby("nr"))
    sag(f"  Dasselbe mit der Helligkeit je Besuch: {len(ausb)} Durchgaenge von {ausb.nr.nunique()} Sternen, Steigung negativ bei {negb}; "
        f"Ereignis-Durchgaenge {len(evb)}")
    for name, wert in fassb.items():
        sag(f"    {name}: {wert:+.2f}; Verhaeltnis {evb.K_mehr.mean() / (wert * evb.g_mehr.mean()):.2f}")
    werteb = np.array(list(fassb.values()))
    zahlen.update({"steigung_besuch_flachste": float(werteb.max()), "steigung_besuch_steilste": float(werteb.min()),
                   "steigung_besuch_n": int(len(ausb)), "steigung_besuch_sterne": int(ausb.nr.nunique()), "steigung_besuch_negativ": int(negb),
                   "verhaeltnis_besuch_kleinstes": float(evb.K_mehr.mean() / (werteb.min() * evb.g_mehr.mean())),
                   "verhaeltnis_besuch_groesstes": float(evb.K_mehr.mean() / (werteb.max() * evb.g_mehr.mean())),
                   "ereignis_besuch_n": int(len(evb))})

    # --- Teil 4: Gegenprobe mit den photosphaerischen Linien ---------------------
    sag()
    sag("Teil 4: photosphaerische Linien (f = 1: unveraendert). Vorhersage, wenn K von Fremdlicht oder verbreiterter Abbildung kaeme")
    r = zusammen(teile["f"], rng)
    vl, vb, gew, anteil, licht4 = [], [], [], {}, {}
    for t in teile["f"]:
        vorlage, rv = vorlagen[t["nr"]]
        _, je, fern = fenster(rv)
        ziel = next(x for x in teile["K"] if x["nr"] == t["nr"])["D"]
        fl, c = vorhersage(vorlage, je, fern, ziel, "licht")
        fb, s = vorhersage(vorlage, je, fern, ziel, "breit")
        vl.append(fl - 1.0); vb.append(fb - 1.0); gew.append(1.0 / t["fehler"] ** 2)
        anteil[t["nr"]] = c
        licht4[t["nr"]] = vorhersage(vorlage, je, fern, ziel, "licht", "f4")[0] - 1.0
        sag(f"  Kandidat {t['nr']:>2}: D(f) = {t['D']:+.3f} +- {t['fehler']:.3f}; Fremdlicht {100 * c:.1f} % des Kontinuums gaebe {fl - 1:+.3f}; "
            f"Verbreiterung um {s * 0.025:.3f} nm (Sigma) gaebe {fb - 1:+.3f}")
    gew = np.array(gew)
    sag(f"  alle zusammen: D(f) = {r['mittel']:+.3f} +- {r['fehler']:.3f}; Vorhersage Fremdlicht {np.nansum(gew * np.array(vl)) / gew[np.isfinite(vl)].sum():+.3f}, "
        f"Verbreiterung {np.nansum(gew * np.array(vb)) / gew[np.isfinite(vb)].sum():+.3f}")
    zahlen.update({"f_mittel": r["mittel"], "f_fehler": r["fehler"], "f_fremdlicht": float(np.nansum(gew * np.array(vl)) / gew[np.isfinite(vl)].sum()),
                   "f_verbreiterung": float(np.nansum(gew * np.array(vb)) / gew[np.isfinite(vb)].sum())})

    # Dieselbe Gegenprobe je Kandidat (nachtraeglich ergaenzt): trennt sie Fremdlicht von einer echten Auffuellung auch einzeln?
    # Eigener Zufallsgenerator, damit die uebrigen Zufallsproben dieses Programms unveraendert bleiben.
    einzel = pd.DataFrame({"nr": [t["nr"] for t in teile["f"]], "f": [t["D"] for t in teile["f"]], "fehler": [t["fehler"] for t in teile["f"]],
                           "f_fremdlicht": vl, "f_verbreiterung": vb})
    einzel["K"] = [next(x for x in teile["K"] if x["nr"] == n)["D"] for n in einzel.nr]
    einzel["K_fehler"] = [next(x for x in teile["K"] if x["nr"] == n)["fehler"] for n in einzel.nr]
    einzel["abstand_null"] = einzel.f / einzel.fehler                                   # Abstand von "Linien unveraendert" in Fehlern
    einzel["abstand_fremdlicht"] = (einzel.f - einzel.f_fremdlicht) / einzel.fehler      # Abstand von der Vorhersage fuer Fremdlicht
    # Dasselbe mit Vorlagen, die das jeweilige Vergleichsspektrum nicht enthalten. Grund: Ein Vergleichsspektrum, das in seiner
    # eigenen Vorlage steckt, teilt deren Rauschen und bekommt ein zu grosses f; das Ereignis-Spektrum steckt nie in der Vorlage.
    # Die Nachbarsterne (rvs_spektren_nachbarn.py) zeigen diese Verschiebung, und sie verschwindet mit solchen Vorlagen.
    eo = {t["nr"]: t for t in eigen_f}
    einzel["f_ohne"] = [eo[n]["D"] for n in einzel.nr]
    einzel["fehler_ohne"] = [eo[n]["fehler"] for n in einzel.nr]
    einzel["abstand_null_ohne"] = einzel.f_ohne / einzel.fehler_ohne
    einzel["abstand_fremdlicht_ohne"] = (einzel.f_ohne - einzel.f_fremdlicht) / einzel.fehler_ohne
    ro = zusammen([eo[n] for n in einzel.nr])
    go = 1.0 / einzel.fehler_ohne.values ** 2
    vo = float(np.sum(go * einzel.f_fremdlicht.values) / go.sum()); vbo = float(np.nansum(go * einzel.f_verbreiterung.values) / go[np.isfinite(einzel.f_verbreiterung.values)].sum())
    sag(f"  mit Vorlagen ohne das jeweilige Vergleichsspektrum: D(f) = {ro['mittel']:+.4f} +- {ro['fehler']:.4f}; Vorhersage Fremdlicht {vo:+.4f}, Verbreiterung {vbo:+.4f}")
    zahlen.update({"f_ohne_mittel": ro["mittel"], "f_ohne_fehler": ro["fehler"], "f_ohne_fremdlicht": vo, "f_ohne_verbreiterung": vbo})
    for weg in (3, 5, 12):
        m = (einzel.nr != weg).values
        r1 = zusammen([eo[n] for n in einzel.nr[m]])
        zahlen.update({f"ohne{weg}_f_ohne": r1["mittel"], f"ohne{weg}_f_ohne_fehler": r1["fehler"],
                       f"ohne{weg}_f_ohne_fremdlicht": float(np.sum(go[m] * einzel.f_fremdlicht.values[m]) / go[m].sum())})
        sag(f"     ohne Kandidat {weg:>2}: D(f) = {r1['mittel']:+.4f} +- {r1['fehler']:.4f}, Vorhersage Fremdlicht {zahlen[f'ohne{weg}_f_ohne_fremdlicht']:+.4f}")
    sag("  je Kandidat mit solchen Vorlagen: D(f), Abstand von 'unveraendert', Abstand von der Vorhersage fuer Fremdlicht (in Fehlern):")
    for z in einzel.itertuples():
        sag(f"     Kandidat {z.nr:>2}: {z.f_ohne:+.3f} +- {z.fehler_ohne:.3f}; {z.abstand_null_ohne:+.1f}; {z.abstand_fremdlicht_ohne:+.1f}")
    # Zweite Messgroesse (nur Werte, an denen die Vorlage mindestens 4 % unter dem Kontinuum liegt; so im Plan der Begutachtung),
    # mit beiden Arten von Vorlagen. Zusammen vier Fassungen der Gegenprobe je Kandidat.
    t4 = {t["nr"]: t for t in teile["f4"]}; e4 = {t["nr"]: t for t in eigen_f4}
    einzel["f4"] = [t4[n]["D"] for n in einzel.nr]; einzel["fehler4"] = [t4[n]["fehler"] for n in einzel.nr]
    einzel["f4_ohne"] = [e4[n]["D"] for n in einzel.nr]; einzel["fehler4_ohne"] = [e4[n]["fehler"] for n in einzel.nr]
    einzel["f4_fremdlicht"] = [licht4[n] for n in einzel.nr]
    einzel["abstand_fremdlicht_4"] = (einzel.f4 - einzel.f4_fremdlicht) / einzel.fehler4
    einzel["abstand_fremdlicht_4_ohne"] = (einzel.f4_ohne - einzel.f4_fremdlicht) / einzel.fehler4_ohne
    einzel["abstand_null_4_ohne"] = einzel.f4_ohne / einzel.fehler4_ohne
    for name, liste, fe in (("f4", [t4[n] for n in einzel.nr], einzel.fehler4.values), ("f4_ohne", [e4[n] for n in einzel.nr], einzel.fehler4_ohne.values)):
        r4 = zusammen(liste); g4 = 1.0 / fe ** 2
        v4 = float(np.sum(g4 * einzel.f4_fremdlicht.values) / g4.sum())
        zahlen.update({f"{name}_mittel": r4["mittel"], f"{name}_fehler": r4["fehler"], f"{name}_fremdlicht": v4})
        sag(f"  zweite Messgroesse (Vorlage mindestens {100 * TIEF:.0f} % unter dem Kontinuum){', Vorlagen ohne das Spektrum selbst' if name.endswith('ohne') else ''}: "
            f"D(f) = {r4['mittel']:+.4f} +- {r4['fehler']:.4f}; Vorhersage Fremdlicht {v4:+.4f}")
    sag("  Abstand von der Vorhersage fuer Fremdlicht je Kandidat in den vier Fassungen (f, f ohne, f4, f4 ohne):")
    for z in einzel.itertuples():
        sag(f"     Kandidat {z.nr:>2}: {z.abstand_fremdlicht:+.1f}  {z.abstand_fremdlicht_ohne:+.1f}  {z.abstand_fremdlicht_4:+.1f}  {z.abstand_fremdlicht_4_ohne:+.1f}")
    einzel.to_csv(f"{ERG}/rvs_spektren_linienprobe.csv", index=False)
    sag("  je Kandidat, Abstand in Fehlern von 'unveraendert' und von der Vorhersage fuer Fremdlicht:")
    for z in einzel.itertuples():
        sag(f"     Kandidat {z.nr:>2}: {z.abstand_null:+.1f} und {z.abstand_fremdlicht:+.1f}")
    # Form des Ueberschusses, den Fremdlicht der noetigen Groesse in denselben elf Spektren gaebe: so breit wie die Linien selbst
    licht = []
    for nr, _ in innen:
        vorlage, rv = vorlagen[nr]
        licht.append(profil((vorlage + anteil[nr]) / (1.0 + anteil[nr]), vorlage, fenster(rv)[0]))
    lp = np.array(licht).mean(axis=(0, 1))
    lb = ABSTAENDE[lp >= 0.5 * lp[mitte].max()]
    halb_breit = np.interp(0.3, ABSTAENDE, halb) / spitze, np.interp(-0.3, ABSTAENDE, halb) / spitze
    sag(f"  Form: Fremdlicht gaebe im selben Stapel hoechstens {lp[mitte].max():+.4f} des Kontinuums und laege zwischen {lb.min():+.3f} und {lb.max():+.3f} nm ueber der "
        f"halben Hoehe (gemessen: {breite.min():+.3f} bis {breite.max():+.3f} nm)")
    zahlen.update({"fremdlicht_stapel_spitze": float(lp[mitte].max()), "fremdlicht_halb_links": float(lb.min()), "fremdlicht_halb_rechts": float(lb.max())})
    rng2 = np.random.default_rng(STARTWERT + 12)
    for weg in (3, 5, 12):
        rk = zusammen([t for t in teile["K"] if t["nr"] != weg], rng2)
        rf = zusammen([t for t in teile["f"] if t["nr"] != weg])
        m = (einzel.nr != weg).values
        vor = float(np.sum(gew[m] * einzel.f_fremdlicht.values[m]) / gew[m].sum())
        sag(f"  ohne Kandidat {weg:>2}: K {rk['mittel']:+.4f} +- {rk['fehler']:.4f} (Zufall mindestens so gross: {rk['zufall_mindestens']} von {ZUEGE}); "
            f"D(f) {rf['mittel']:+.4f} +- {rf['fehler']:.4f}, Vorhersage Fremdlicht {vor:+.4f}")
        zahlen.update({f"ohne{weg}_K": rk["mittel"], f"ohne{weg}_K_fehler": rk["fehler"], f"ohne{weg}_zufall_mindestens": rk["zufall_mindestens"],
                       f"ohne{weg}_f": rf["mittel"], f"ohne{weg}_f_fehler": rf["fehler"], f"ohne{weg}_f_fremdlicht": vor})

    # --- Teil 5: Helligkeit im RVS-Band -----------------------------------------
    sag()
    sag("Teil 5: Helligkeit im RVS-Band (G_RVS) in den Besuchen der Ereignisse gegen die Tiefe in G in denselben Durchgaengen")
    zeilen_b = []
    for nr, d in alle[alle.grvs_gueltig].groupby("nr"):
        aus = d[~d.im_ereignis]
        if len(aus) < 5 or not d.im_ereignis.any():
            continue
        normal, streu = np.median(aus.grvs_flux.values), mad(aus.grvs_flux.values / np.median(aus.grvs_flux.values))
        e = erg[erg.nr == nr].iloc[0]
        g = g_von[nr]
        g_aus = np.nanmedian(g.g_rel[(g.zeit < e.beginn - 0.5) | (g.zeit > e.ende + 0.5)].values)
        ev = d[d.im_ereignis].sort_values("zeit")
        for _, b in ev.groupby(np.concatenate([[0], np.cumsum(np.diff(ev.zeit.values) > suche.PAAR_STUNDEN / 24.0)])):
            im_besuch = g.g_rel[(g.zeit >= b.zeit.min() - 0.25) & (g.zeit <= b.zeit.max() + 0.25)].values   # alle gueltigen G-Durchgaenge des Besuchs
            if not np.isfinite(im_besuch).any():
                continue
            zeilen_b.append({"nr": nr, "zeit": float(b.zeit.mean()), "n": len(b), "d_rvs": float(1.0 - b.grvs_flux.mean() / normal), "fehler": float(streu / np.sqrt(len(b))),
                             "d_g": float(-(np.nanmedian(im_besuch) - g_aus)), "n_g": int(np.isfinite(im_besuch).sum()),
                             "d_g_gleiche": float(-(np.nanmean(b.g_rel.values) - g_aus)) if np.isfinite(b.g_rel).any() else np.nan})
    bes = pd.DataFrame(zeilen_b)
    for b in bes.itertuples():
        sag(f"  Kandidat {b.nr:>2}, Tag {b.zeit:7.1f}: {b.n} Durchgaenge, G_RVS {100 * b.d_rvs:+.2f} +- {100 * b.fehler:.2f} % dunkler, G {100 * b.d_g:+.2f} % dunkler")
    def verhaeltnis(b):
        g = 1.0 / b.fehler.values ** 2
        return float((g * b.d_rvs * b.d_g).sum() / (g * b.d_g ** 2).sum()), float((g * b.d_g ** 2).sum() ** -0.5)
    for name, b in (("alle", bes), ("ohne Kandidat 13", bes[bes.nr != 13]), ("nur Kandidat 13", bes[bes.nr == 13])):
        if len(b):
            q, dq = verhaeltnis(b)
            sag(f"  Verhaeltnis der Tiefen G_RVS zu G, {name}: {q:.2f} +- {dq:.2f} ({len(b)} Besuche, {int(b.n.sum())} Durchgaenge)")
            zahlen.update({f"q_{name.replace(' ', '_')}": q, f"q_{name.replace(' ', '_')}_fehler": dq, f"q_{name.replace(' ', '_')}_besuche": len(b)})

    # --- Teil 6: Begleiter von Kandidat 13 in denselben Zeitfenstern --------------
    sag()
    sag("Teil 6: Kontrolle am Begleiter von Kandidat 13 in den Zeitfenstern von Kandidat 13")
    e13 = erg[erg.nr == 13].iloc[0]
    sid13 = int(erg.source_id[erg.nr == 13].iloc[0])
    for gueltig in (True, False):
        zb = stern(BEGLEITER13, par, float(e13.beginn), float(e13.ende), nur_gueltig=gueltig)[0]
        u = unterschied(zb, "K")
        sag(f"  {'nur gueltiges G_RVS' if gueltig else 'alle Durchgaenge'}: {len(zb)} Spektren, im Ereignis {int(zb.im_ereignis.sum())}"
            + ("" if u is None else f"; gewertet {u['n_ereignis']}, D(K) = {u['D']:+.4f} +- {u['fehler']:.4f}"))
        if u is not None:
            zahlen.update({f"begleiter13_{'gueltig' if gueltig else 'alle'}_D": u["D"], f"begleiter13_{'gueltig' if gueltig else 'alle'}_fehler": u["fehler"],
                           f"begleiter13_{'gueltig' if gueltig else 'alle'}_n": u["n_ereignis"]})
    z13 = stern(sid13, par, float(e13.beginn), float(e13.ende), nur_gueltig=False)[0]
    sag("  Kandidat 13, alle Durchgaenge im Ereignis (Tag, gueltiges G_RVS, Grund, K minus Median aussen): "
        + "; ".join(f"{t.zeit:.2f} {'ja' if t.grvs_gueltig else 'nein'} {t.grvs_grund} {t.K - np.nanmedian(z13[~z13.im_ereignis].K):+.3f}" for t in z13[z13.im_ereignis].itertuples()))

    # --- Verschiebung von f durch die eigene Vorlage, gepaart je Vergleichsspektrum (dreizehnte Runde, Punkt AA-4) --------
    # Fuer jedes Vergleichsspektrum der Kandidaten mit gewertetem Ereignis: f mit der gewoehnlichen Vorlage minus f mit einer
    # Vorlage, die dieses Spektrum auslaesst; fuer beide Messgroessen (alle Wellenlaengen fern der Kalziumlinien; nur Werte,
    # an denen die Vorlage mindestens 4 % unter dem Kontinuum liegt). Nachtraeglich.
    sag()
    sag("Verschiebung von f durch die eigene Vorlage, gepaart je Vergleichsspektrum (gewoehnliche Vorlage minus Vorlage ohne das Spektrum selbst)")
    paare = []
    for nr in einzel.nr:
        zs = alle[(alle.nr == nr) & ~alle.im_ereignis & alle.grvs_gueltig][["transit_id", "f", "f4"]]
        zo = eigen_z[nr]
        zo = zo[~zo.im_ereignis & zo.grvs_gueltig][["transit_id", "f", "f4"]].rename(columns={"f": "f_ohne", "f4": "f4_ohne"})
        paare.append(zs.merge(zo, on="transit_id").assign(nr=nr))
    paare = pd.concat(paare, ignore_index=True)
    for name, sa, sb in (("f", "f", "f_ohne"), ("f4", "f4", "f4_ohne")):
        d = (paare[sa] - paare[sb])
        gut = np.isfinite(d.values)
        je = d[gut].groupby(paare.nr[gut]).mean()
        zahlen.update({f"verschiebung_{name}": float(d[gut].mean()), f"verschiebung_{name}_fehler": float(d[gut].std(ddof=1) / np.sqrt(gut.sum())),
                       f"verschiebung_{name}_n": int(gut.sum()), f"verschiebung_{name}_sterne_positiv": int((je > 0).sum()),
                       f"verschiebung_{name}_sterne": int(len(je))})
        sag(f"  {name}: {d[gut].mean():+.4f} +- {d[gut].std(ddof=1) / np.sqrt(gut.sum()):.4f} ueber {int(gut.sum())} Vergleichsspektren; "
            f"im Mittel je Stern positiv bei {int((je > 0).sum())} von {len(je)}")

    alle.to_csv(f"{ORDNER}/rvs_spektren_durchgaenge.csv", index=False)       # Werte je Durchgang: wie Messreihen behandelt, nicht ins Archiv
    tab.to_csv(f"{ERG}/rvs_spektren_ereignis_durchgaenge.csv", index=False)
    pd.DataFrame([{k: v for k, v in t.items() if k not in ("drin", "aus")} | {"groesse": s} for s, liste in teile.items() for t in liste]).to_csv(
        f"{ERG}/rvs_spektren_kandidaten.csv", index=False)
    bes.to_csv(f"{ERG}/rvs_spektren_grvs_besuche.csv", index=False)
    pd.DataFrame({"groesse": list(zahlen), "wert": list(zahlen.values())}).to_csv(f"{ERG}/rvs_spektren_zahlen.csv", index=False)
    open(f"{ERG}/rvs_spektren_ereignisse.log", "w", encoding="utf-8").write("\n".join(AUS) + "\n")


if __name__ == "__main__":
    main()
