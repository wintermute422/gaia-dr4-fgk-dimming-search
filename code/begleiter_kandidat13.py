"""Kandidat 13 und sein Begleitstern: Vergleich in denselben Durchgaengen.

NACHTRAEGLICH (nach den eigentlichen Laeufen, fuer das Paper, 19. Dezember
2026). Nicht Teil der festgeschriebenen Plaene.

Kandidat 13 (Gaia DR4 5296896240321814144, HIP 44814) hat in 10,6 Bogensekunden
Abstand einen etwas helleren Stern (5296896205962076416, HIP 44817) mit
gleicher Parallaxe, Eigenbewegung und Radialgeschwindigkeit: ein weites
Doppelsternpaar. Der Begleiter gehoert selbst zur Stichprobe und ist
brauchbar. Beide laufen 0,2 Sekunden nacheinander ueber dieselbe
Detektorreihe. Was das Instrument in einem Durchgang verfaelscht (Eis auf den
Spiegeln, Eichung, Lage des Satelliten), sollte beide treffen; was nur einer
zeigt, kommt von diesem Stern oder haengt an seinem eigenen Messfenster.

Der Filter des Analyseplans (Schritt 1) greift bei Nachbarn unter
5 Bogensekunden, das Pruefpaket (Zusatzplan 2, D) sah im Umkreis von
10 Bogensekunden nach; der Begleiter liegt knapp ausserhalb. Die Nachbar-
Kontrolle (Zusatz A, Paare ab 10 Bogensekunden) hat ihn dagegen erfasst: Sie
meldet fuer das Ereignis von Kandidat 13 'allein' mit 11 Vergleichsmessungen.
Dieses Programm zeigt, was dahintersteht.

Rechenweg: Einzelmessungen beider Sterne nach der Regel fuer Einzelmessungen
bereinigt (schneller Rechenweg aus trefferquote.py, mit den festgeschriebenen
Programmen verglichen), Besuche wie in der Suche (12 Stunden), Abweichung
jedes Besuchs vom Median der Besuche, je Farbe.

Aufruf im Ordner code:  python begleiter_kandidat13.py
Ausgabe: ../ergebnisse/begleiter_kandidat13.log und begleiter_kandidat13.csv
(eine Zeile je Besuch von Kandidat 13)
"""
import numpy as np
import pandas as pd
import nachbarn
import suche
import trefferquote as tq

KANDIDAT = 5296896240321814144
BEGLEITER = 5296896205962076416
ERG = "../ergebnisse"
ERHOLT = 2200.0       # Tag, ab dem Kandidat 13 wieder auf seinem Normalwert liegt (aus der Lichtkurve abgelesen)


def einzeln(a, sid):
    """Bereinigte Einzelmessungen eines Sterns mit Abweichung vom Median je Farbe (in Prozent)."""
    d = a[a.source_id == sid].sort_values("g_obs_time").reset_index(drop=True)
    g, bp, rp = tq.bereinige_schnell(*(d[k].values.astype(float) for k in ("g_flux", "bp_flux", "rp_flux")),
                                     d.g0.values, d.bp0.values, d.rp0.values)
    aus = pd.DataFrame({"zeit": d.g_obs_time.values.astype(float), "g": g, "bp": bp, "rp": rp})
    aus["teleskop"], aus["reihe"] = nachbarn.teleskop_und_reihe(d.transit_id.values)
    aus = aus[np.isfinite(aus.zeit)].reset_index(drop=True)
    for k in ("g", "bp", "rp"):
        aus[k] = 100.0 * (aus[k] / np.nanmedian(aus[k]) - 1.0)
    return aus


def besuche(e):
    """Besuche wie in der Suche: Median je Besuch, Abweichung vom Median der Besuche (Prozent)."""
    e = e[np.isfinite(e.g)]
    gruppe = np.concatenate([[0], np.cumsum(np.diff(e.zeit.values) > suche.PAAR_STUNDEN / 24.0)])
    t = e.assign(gruppe=gruppe).groupby("gruppe").agg(zeit=("zeit", "mean"), n=("g", "size"), g=("g", "median"),
                                                      bp=("bp", "median"), rp=("rp", "median")).reset_index(drop=True)
    for k in ("g", "bp", "rp"):
        t[k] = 100.0 * ((1 + t[k] / 100.0) / np.nanmedian(1 + t[k] / 100.0) - 1.0)
    return t


def main():
    a = pd.read_pickle(tq.SPEICHER)
    k, b = einzeln(a, KANDIDAT), einzeln(a, BEGLEITER)
    stich = pd.read_csv("../daten/stichprobe_dr4.csv").set_index("source_id")
    bew = pd.read_csv("../daten/stichprobe_dr4_bewegung.csv").set_index("source_id")
    eig = pd.read_csv("../daten/dr4_eigenschaften.csv").set_index("source_id")
    aus = []

    def sag(text=""):
        print(text, flush=True)
        aus.append(text)

    sag("Nachtraegliche Pruefung, nicht Teil der festgeschriebenen Plaene.")
    sag("Kandidat 13 (HIP 44814) und sein Begleiter (HIP 44817)")
    sk, sb = stich.loc[KANDIDAT], stich.loc[BEGLEITER]
    abstand = 3600 * np.hypot((sk.ra - sb.ra) * np.cos(np.radians(sk.dec)), sk.dec - sb.dec)
    for name, sid, s in (("Kandidat ", KANDIDAT, sk), ("Begleiter", BEGLEITER, sb)):
        sag(f"  {name} {sid}: G {s.phot_g_mean_mag:.2f}, BP-RP {s.bp_rp:.2f}, Parallaxe {s.parallax:.3f} mas, "
            f"Eigenbewegung ({bew.loc[sid].pmra:+.2f}, {bew.loc[sid].pmdec:+.2f}) mas/Jahr, "
            f"Radialgeschwindigkeit {eig.loc[sid].radial_velocity:.2f} +- {eig.loc[sid].radial_velocity_error:.2f} km/s, "
            f"Teff {eig.loc[sid].teff:.0f} K, Veraenderlichkeit laut Gaia: {eig.loc[sid].phot_variable_flag}"
            f" ({eig.loc[sid].phot_variable_best_class})")
    par = 0.5 * (sk.parallax + sb.parallax)
    dpm = np.hypot(bew.loc[KANDIDAT].pmra - bew.loc[BEGLEITER].pmra, bew.loc[KANDIDAT].pmdec - bew.loc[BEGLEITER].pmdec)
    sag(f"  Abstand {abstand:.2f} Bogensekunden = {abstand / par * 1000:.0f} Astronomische Einheiten in der Projektion "
        f"(Entfernung {1000 / par:.1f} pc); Unterschied der Eigenbewegungen {dpm:.2f} mas/Jahr = "
        f"{4.74 * dpm / par:.2f} km/s; Unterschied der Parallaxen {abs(sk.parallax - sb.parallax):.3f} mas")

    # gemeinsame Durchgaenge
    tb = b.zeit.values
    i = np.array([np.argmin(np.abs(tb - t)) for t in k.zeit.values])
    dt = (tb[i] - k.zeit.values) * 86400.0
    gem = np.abs(dt) < nachbarn.GLEICHZEITIG
    k = k.assign(dt=np.where(gem, dt, np.nan), b_g=np.where(gem, b.g.values[i], np.nan),
                 b_bp=np.where(gem, b.bp.values[i], np.nan), b_rp=np.where(gem, b.rp.values[i], np.nan),
                 b_reihe=np.where(gem, b.reihe.values[i], -1), b_teleskop=np.where(gem, b.teleskop.values[i], -1))
    beide = gem & np.isfinite(k.g.values) & np.isfinite(k.b_g.values)
    sag()
    sag(f"Durchgaenge: Kandidat {len(k)} (gueltig in G: {int(np.isfinite(k.g).sum())}), Begleiter {len(b)} "
        f"(gueltig in G: {int(np.isfinite(b.g).sum())}); im selben Durchgang (unter 60 s): {int(gem.sum())}, "
        f"beide gueltig in G: {int(beide.sum())}")
    sag(f"  Zeitabstand im Betrag: Median {np.nanmedian(np.abs(k.dt)):.2f} s, groesster {np.nanmax(np.abs(k.dt)):.2f} s; "
        f"dieselbe Detektorreihe und dasselbe Teleskop in {int(((k.reihe == k.b_reihe) & (k.teleskop == k.b_teleskop))[gem].sum())} von {int(gem.sum())}")

    # erster Besuch (August 2014): Durchgang fuer Durchgang
    erster = (k.zeit < 1700) & beide
    sag()
    sag(f"Erster Besuch (Tage {k.zeit[erster].min():.2f} bis {k.zeit[erster].max():.2f}, 21. bis 22. August 2014): "
        f"{int(erster.sum())} Durchgaenge mit beiden Sternen")
    sag("  Tag       Teleskop Reihe   Kandidat G    BP     RP    Begleiter G    BP     RP")
    for r in k[erster].itertuples():
        sag(f"  {r.zeit:8.3f}     {r.teleskop}      {r.reihe}      {r.g:+6.2f} {r.bp:+6.2f} {r.rp:+6.2f}       {r.b_g:+6.2f} {r.b_bp:+6.2f} {r.b_rp:+6.2f}")
    # Manche Durchgaenge stehen in DR4 doppelt (gleiche Zeit, gleiche Detektorreihe, zwei Kennnummern);
    # fuer die Zusammenfassung zaehlt jeder Durchgang einmal (Mittel der beiden Eintraege).
    e1 = k[erster].assign(schluessel=k.zeit[erster].round(3)).groupby("schluessel").agg(
        g=("g", "mean"), b_g=("b_g", "mean"), teleskop=("teleskop", "first"), reihe=("reihe", "first"))
    sag(f"  Verschiedene Durchgaenge: {len(e1)} (Teleskop 0: {int((e1.teleskop == 0).sum())}, Teleskop 1: {int((e1.teleskop == 1).sum())}; "
        f"Detektorreihen {', '.join(str(x) for x in sorted(e1.reihe.unique()))})")
    sag(f"  Kandidat G: Median {np.median(e1.g):+.2f} %, Spanne {e1.g.min():+.2f} bis {e1.g.max():+.2f} %; "
        f"Begleiter G: Median {np.median(e1.b_g):+.2f} %, {int((np.abs(e1.b_g) < 0.5).sum())} von {len(e1)} "
        f"innerhalb von 0,5 %, groesste Abweichung {e1.b_g[np.abs(e1.b_g).idxmax()]:+.2f} %")

    # Besuche
    bk, bb = besuche(k), besuche(b)
    j = np.array([np.argmin(np.abs(bb.zeit.values - t)) for t in bk.zeit.values])
    nah = np.abs(bb.zeit.values[j] - bk.zeit.values) < 0.25
    for spalte in ("g", "bp", "rp", "n"):
        bk["b_" + spalte] = np.where(nah, bb[spalte].values[j], np.nan)
    bk["jahr"] = 2015.0 + (bk.zeit - 1826.25) / 365.25
    bk.round(4).to_csv(f"{ERG}/begleiter_kandidat13.csv", index=False)
    sag()
    sag(f"Besuche: Kandidat {len(bk)}, davon mit Begleiter im selben Besuch {int(nah.sum())}")
    sag("  Tag      Jahr      n   Kandidat G    BP     RP     n   Begleiter G    BP     RP")
    for r in bk.itertuples():
        sag(f"  {r.zeit:7.2f}  {r.jahr:7.2f}  {r.n:2d}     {r.g:+6.2f} {r.bp:+6.2f} {r.rp:+6.2f}    "
            + (f"{int(r.b_n):2d}      {r.b_g:+6.2f} {r.b_bp:+6.2f} {r.b_rp:+6.2f}" if np.isfinite(r.b_g) else " -"))
    ep = (bk.zeit < ERHOLT) & np.isfinite(bk.b_g)
    da = (bk.zeit >= ERHOLT) & np.isfinite(bk.b_g)
    sag()
    sag(f"Besuche bis Tag {ERHOLT:.0f} (Erholung des Kandidaten), {int(ep.sum())} mit beiden Sternen:")
    sag(f"  Kandidat G: Mittel {bk.g[ep].mean():+.2f} %, tiefster {bk.g[ep].min():+.2f} %; "
        f"Begleiter G: Mittel {bk.b_g[ep].mean():+.2f} %, Spanne {bk.b_g[ep].min():+.2f} bis {bk.b_g[ep].max():+.2f} %")
    sag(f"Besuche danach, {int(da.sum())} mit beiden Sternen:")
    sag(f"  Kandidat G: Mittel {bk.g[da].mean():+.2f} %, Streuung (1,4826 mal mittlere absolute Abweichung) "
        f"{1.4826 * np.median(np.abs(bk.g[da] - np.median(bk.g[da]))):.2f} %; Begleiter: Mittel {bk.b_g[da].mean():+.2f} %, "
        f"Streuung {1.4826 * np.median(np.abs(bk.b_g[da] - np.median(bk.b_g[da]))):.2f} %")
    r_da = np.corrcoef(bk.g[da], bk.b_g[da])[0, 1]
    sag(f"  Gleichlauf der beiden Sterne nach Tag {ERHOLT:.0f} (Korrelation der Besuche): {r_da:+.2f} "
        f"+- {(1 - r_da ** 2) / np.sqrt(da.sum() - 1):.2f}")
    # Ereignis der Hauptsuche
    erg = pd.read_csv(f"{ERG}/kandidaten_verdunkelungen.csv")
    e = erg[erg.source_id == KANDIDAT].sort_values("ausschlag").iloc[-1]
    # bk enthaelt Besuche (mittlere Zeit), keine Durchgaenge: das Fenster von einem halben Tag waehlt hier genau die
    # Besuche vom ersten bis zum letzten des Ereignisses (geprueft am 21.12.2026 zum Gutachten, Befund G-036)
    im = (bk.zeit >= e.beginn - 0.5) & (bk.zeit <= e.ende + 0.5) & (bk.g < -100 * max(suche.TIEFE_MIN, 0))
    sag()
    sag(f"Ereignis der Hauptsuche (Tage {e.beginn:.1f} bis {e.ende:.1f}, {int(e.punkte)} Besuche in Folge unter der Schwelle):")
    for r in bk[(bk.zeit >= e.beginn - 0.5) & (bk.zeit <= e.ende + 0.5)].itertuples():
        sag(f"  Tag {r.zeit:7.2f}: Kandidat {r.g:+.2f} %, Begleiter " + (f"{r.b_g:+.2f} %" if np.isfinite(r.b_g) else "nicht gemessen"))
    open(f"{ERG}/begleiter_kandidat13.log", "w", encoding="utf-8").write("\n".join(aus) + "\n")


if __name__ == "__main__":
    main()
