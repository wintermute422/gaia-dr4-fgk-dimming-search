"""NACHTRAEGLICH (post hoc): Die Kandidaten in der DR4-Tabelle der Scheinsignale.

Anlass: Gutachten vom 21. Dezember 2026, Befund G-027 (Punkt 1).

Zusatzplan 2, Abschnitt D, sagt zu, bei jedem Kandidaten die Eintraege in den
DR4-Tabellen zu Scheinsignalen nachzusehen. Der erste Entwurf des Papers hat
die Eintraege abgerufen, aber nicht berichtet. Dieses Programm holt die
Tabelle gaiadr4.spurious_signal fuer alle 40.805 Sterne der Stichprobe und
vergleicht die 13 Kandidaten mit den Sternen des wirksamen Nenners.

Groessen (DR4-Dokumentation, Abschnitt 15.19.1 und Datenmodell 25.1.2, am
21.12.2026 am Original gelesen): Die Dokumentation nennt fuer die Photometrie
drei Groessen als "probably the most powerful to identify potential
scan-angle related signals":
  phot_g_corr_exf        Rangkorrelation von G mit dem Farbueberschuss-Faktor
                         (Werte nahe 1 auffaellig)
  phot_g_corr_ipd        Rangkorrelation von G mit dem Modell der Bildform
                         ueber dem Abtastwinkel (Werte nahe -1 auffaellig,
                         nahe +1 "with care"; als Filter der Betrag)
  phot_g_scanangle_sig24 Signifikanz eines vom Abtastwinkel abhaengigen Signals
Schwellen: Abschnitt 15.19.5 berichtet, dass DR4-Arbeiten |r_ipd| und r_exf
unter 0,6 bis 0,8 verlangen, und Tabelle 15.11 kennzeichnet veraenderliche
Quellen bis G = 15 mag als gestoert, wenn sig24 > 7,984 ist oder
5,469 < sig24 <= 7,984 und astro_scanangle_sig35 > 3,715. Die Dokumentation
nennt ihre Empfehlungen "preliminary" und raet, die Verteilung in der eigenen
Stichprobe anzusehen. Beides geschieht hier.

Aufruf im Ordner code:
  python gutachten_scheinsignale.py > ../ergebnisse/gutachten/scheinsignale.log
Zwischenspeicher: ../daten/scheinsignale_dr4.csv (wird nur beim ersten Lauf geholt).
"""
import os
import numpy as np
import pandas as pd
from scipy import stats
import gutachten_gemeinsam as gg
from gutachten_bekannt import in_stapeln

DATEI = "../daten/scheinsignale_dr4.csv"
SPALTEN = ("source_id, phot_g_n_obs, phot_g_n_obs_common_xp, phot_g_corr_exf, phot_g_n_obs_excl_epsl, "
           "phot_g_corr_ipd, phot_g_scanangle_ampl24, phot_g_scanangle_sig24, phot_g_freq, phot_g_freq_fap, "
           "astro_n_obs, astro_scanangle_sig35")
MIN_PUNKTE = 11          # "correlations computed on at least 11 points could be useful" (Datenmodell)
SIG24_HOCH = 7.984       # Tabelle 15.11, G <= 15 mag
SIG24_MITTEL = 5.469
SIG35 = 3.715
KORR_GRENZE = 0.6        # untere der in 15.19.5 genannten Grenzen (0,6 bis 0,8)


def lade(S):
    if os.path.exists(DATEI):
        return pd.read_csv(DATEI)
    t = in_stapeln(SPALTEN, "gaiadr4.spurious_signal", "source_id", S.source_id)
    t.to_csv(DATEI, index=False)
    return t


def rang(werte, x):
    """Anteil der Vergleichswerte, die kleiner sind als x (0 = kleinster, 1 = groesster)."""
    werte = np.asarray(werte, dtype=float)
    werte = werte[np.isfinite(werte)]
    return float(np.mean(werte < x)) if np.isfinite(x) and len(werte) else np.nan


def main():
    print("NACHTRAEGLICH (post hoc), Anlass: Gutachten vom 21.12.2026 (G-027). Aendert nichts an der festgeschriebenen Suche.")
    S = gg.sterne()
    T = lade(S)
    print(f"Abruf gaiadr4.spurious_signal am Gaia-Archiv der ESA: {len(T)} Zeilen fuer {T.source_id.nunique()} der {len(S)} Sterne")
    M = S.merge(T, on="source_id", how="left")
    M["abs_ipd"] = M.phot_g_corr_ipd.abs()
    N = M[M.neff].copy()
    K = M[M.source_id.isin(gg.KANDIDATEN)].copy()
    K["nr"] = K.source_id.map(gg.NUMMER)
    K = K.sort_values("nr")
    print(f"wirksamer Nenner: {len(N)} Sterne, mit Eintrag {int(N.phot_g_n_obs.notna().sum())}")

    def gueltig(tab, spalte, zahl):
        return tab[spalte].where(tab[zahl] >= MIN_PUNKTE)

    groessen = [
        ("corr_exf", "phot_g_corr_exf", "phot_g_n_obs_common_xp", "Korrelation von G mit dem Farbueberschuss-Faktor"),
        ("abs_ipd", "abs_ipd", "phot_g_n_obs_excl_epsl", "Betrag der Korrelation von G mit dem Bildform-Modell"),
        ("sig24", "phot_g_scanangle_sig24", "phot_g_n_obs_excl_epsl", "Signifikanz des Abtastwinkel-Signals"),
        ("ampl24", "phot_g_scanangle_ampl24", "phot_g_n_obs_excl_epsl", "Amplitude des Abtastwinkel-Modells (mag)"),
    ]
    zeilen = {int(r.nr): {"nr": int(r.nr), "source_id": int(r.source_id)} for r in K.itertuples()}
    for kurz, spalte, zahl, text in groessen:
        vn = gueltig(N, spalte, zahl)
        vk = gueltig(K, spalte, zahl)
        q = np.nanpercentile(vn, [50, 90, 95, 99])
        print(f"\n=== {text} ({spalte}) ===")
        print(f"  Nenner: {int(vn.notna().sum())} Werte (mindestens {MIN_PUNKTE} Messungen); Median {q[0]:.3f}, 90 % unter {q[1]:.3f}, "
              f"95 % unter {q[2]:.3f}, 99 % unter {q[3]:.3f}")
        raenge = []
        for r, x in zip(K.itertuples(), vk):
            rg = rang(vn, x)
            raenge.append(rg)
            zeilen[int(r.nr)][kurz] = x
            zeilen[int(r.nr)]["rang_" + kurz] = rg
            print(f"    Kandidat {int(r.nr):2d}: {x:8.3f}   Rang im Nenner {rg:.2f}")
        raenge = np.array(raenge, dtype=float)
        n = int(np.isfinite(raenge).sum())
        for grenze in (0.90, 0.95):
            ueber = [int(k) for k, rg in zip(K.nr, raenge) if np.isfinite(rg) and rg >= grenze]
            p = stats.binom.sf(len(ueber) - 1, n, 1 - grenze) if ueber else 1.0
            print(f"  ueber dem {int(grenze * 100)}. Perzentil des Nenners: {len(ueber)} von {n} (Nr. {' '.join(map(str, ueber)) or '-'}); "
                  f"erwartet {n * (1 - grenze):.1f}; P(so viele oder mehr) = {p:.3f}")
        print(f"  mittlerer Rang {np.nanmean(raenge):.2f} (Spanne {np.nanmin(raenge):.2f} bis {np.nanmax(raenge):.2f})")

    print("\n=== Schwellen der DR4-Dokumentation (Abschnitt 15.19.5) ===")
    def gestoert(tab):
        s24 = tab.phot_g_scanangle_sig24
        return (s24 > SIG24_HOCH) | ((s24 > SIG24_MITTEL) & (s24 <= SIG24_HOCH) & (tab.astro_scanangle_sig35 > SIG35))
    for name, tab in (("Nenner", N), ("Kandidaten", K)):
        g = gestoert(tab)
        print(f"  {name}: Kriterium der Tabelle 15.11 (G <= 15 mag) erfuellt bei {int(g.sum())} von {len(tab)} ({100 * g.mean():.2f} %); "
              f"|r_ipd| > {KORR_GRENZE}: {int((gueltig(tab, 'abs_ipd', 'phot_g_n_obs_excl_epsl') > KORR_GRENZE).sum())}; "
              f"r_exf > {KORR_GRENZE}: {int((gueltig(tab, 'phot_g_corr_exf', 'phot_g_n_obs_common_xp') > KORR_GRENZE).sum())}")
    print(f"  groesste Werte der Kandidaten: |r_ipd| {K.abs_ipd.max():.2f} (Nr. {int(K.loc[K.abs_ipd.idxmax(), 'nr'])}), "
          f"r_exf {K.phot_g_corr_exf.max():.2f} (Nr. {int(K.loc[K.phot_g_corr_exf.idxmax(), 'nr'])}), "
          f"sig24 {K.phot_g_scanangle_sig24.max():.2f} (Nr. {int(K.loc[K.phot_g_scanangle_sig24.idxmax(), 'nr'])}), "
          f"astro_scanangle_sig35 {K.astro_scanangle_sig35.max():.2f}")
    ohne = [int(r.nr) for r in K.itertuples() if not np.isfinite(r.phot_g_scanangle_sig24)]
    print(f"  ohne Wert fuer sig24: Kandidat {' '.join(map(str, ohne)) or '-'} (das Archiv gibt die Groessen des Abtastwinkel-Modells nur an, "
          f"wenn sig24 mindestens 1 ist; ein fehlender Wert heisst also: kein Signal); im Nenner fehlt der Wert bei "
          f"{int(N.phot_g_scanangle_sig24.isna().sum())} von {len(N)} Sternen")
    print("  Vorzeichen von r_ipd der Kandidaten: " + " ".join(f"{int(r.nr)}:{r.phot_g_corr_ipd:+.2f}" for r in K.itertuples()))
    print("  Zahl der Messungen (ohne Anfangsphase) der Kandidaten: " + " ".join(f"{int(r.nr)}:{int(r.phot_g_n_obs_excl_epsl)}" for r in K.itertuples()))

    # Haengt |r_ipd| im Nenner von der Schwankung des Sterns ab? (Die Kandidaten sind die unruhigeren Sterne.)
    print("\n=== |r_ipd| und Schwankung im Nenner ===")
    v = gueltig(N, "abs_ipd", "phot_g_n_obs_excl_epsl")
    ok = v.notna() & N.streu.notna()
    rho = stats.spearmanr(N.streu[ok], v[ok])
    print(f"  Rangkorrelation zwischen sigma_G und |r_ipd|: {rho.statistic:+.3f} (n = {int(ok.sum())})")
    ks = K.streu.min()
    aehnlich = N[ok & (N.streu >= ks)]
    va = gueltig(aehnlich, "abs_ipd", "phot_g_n_obs_excl_epsl")
    q90 = np.nanpercentile(va, 90)
    ueber = [int(r.nr) for r in K.itertuples() if r.abs_ipd >= q90]
    p = stats.binom.sf(len(ueber) - 1, len(K), 0.10) if ueber else 1.0
    print(f"  Vergleich nur mit den {len(aehnlich)} Sternen des Nenners, die mindestens so stark schwanken wie der ruhigste Kandidat "
          f"(sigma_G >= {100 * ks:.3f} %): 90 % unter {q90:.3f}; Kandidaten darueber: {len(ueber)} (Nr. {' '.join(map(str, ueber)) or '-'}), "
          f"P = {p:.3f}; mittlerer Rang {np.mean([rang(va, x) for x in K.abs_ipd]):.2f}")

    aus = pd.DataFrame([zeilen[k] for k in sorted(zeilen)])
    os.makedirs(gg.ZIEL, exist_ok=True)
    aus.to_csv(os.path.join(gg.ZIEL, "scheinsignale_kandidaten.csv"), index=False)


if __name__ == "__main__":
    main()
