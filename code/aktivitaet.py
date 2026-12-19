"""Sitzen die Verdunkelungen bei den Sternen mit aktiver Chromosphaere?

NACHTRAEGLICH (fuer das Paper, 19. Dezember 2026). Nicht Teil der
festgeschriebenen Plaene.

Bisher stuetzte sich die Deutung "Sternflecken" auf Kennzeichen, die Gaia aus
denselben Helligkeitsmessungen ableitet, die hier durchsucht werden (Klasse
SOLARLIKE, Liste der Rotations-Modulation). Das ist ein Zirkel: Ein Stern mit
Verdunkelungen bekommt diese Kennzeichen eher. Der Aktivitaetsindex aus
gaiadr4.ap_emission (lade_aktivitaet.py) kommt dagegen aus den Spektren: Er
misst, wie stark die drei Kalziumlinien im nahen Infrarot aufgefuellt sind,
ein uebliches Mass fuer die magnetische Aktivitaet eines Sterns. Er haengt
nicht an den Helligkeitsmessungen.

Die Auswertung wurde festgelegt, BEVOR ihr Ergebnis bekannt war (nur die
Verteilung des Index in der Stichprobe und die Werte der Kandidaten waren
schon angesehen):

1. Rang. Der Index haengt von der Farbe des Sterns ab (kuehlere Sterne haben
   hoehere Werte) und davon, mit welchen Sternparametern Gaia ihn gerechnet
   hat (Spalte activityindex_input). Deshalb bekommt jeder brauchbare Stern
   einen Rang zwischen 0 und 1: den Anteil der brauchbaren Sterne mit
   derselben Parameterquelle und einer um hoechstens 0,05 Groessenklassen
   anderen Farbe (BP-RP), die einen kleineren Index haben. 0,5 ist ein Stern
   mit mittlerer Aktivitaet fuer seine Farbe, 0,95 gehoert zu den aktivsten
   5 Prozent.
2. Kandidaten. Mittlerer Rang der Kandidaten mit Index, einseitig gegen den
   Zufall geprueft (Raenge zufaelliger Sterne sind gleichverteilt; die
   Wahrscheinlichkeit kommt aus einer Million Zufallsziehungen). Dazu die Zahl
   der Kandidaten im obersten Viertel.
3. Sammeltest. Ueberschuss der in drei Farben bestaetigten dunklen ueber die
   hellen Laeufe (wie in zahlen.py: ohne die von Nachbarn geteilten Laeufe, je
   100 Sterne) in den vier Vierteln des Rangs; einmal fuer alle Sterne, einmal
   nur fuer die Sterne OHNE Gaia-Kennzeichen aus den Helligkeitsmessungen.

Aufruf im Ordner code:  python aktivitaet.py
Eingabe: ../daten/aktivitaet_dr4.csv, ../ergebnisse/sterne_filter.csv,
         ../ergebnisse/zusatz2_sterne.csv, ../ergebnisse/kandidaten_verdunkelungen.csv,
         ../daten/rotation_dr4.csv
Ausgabe: ../ergebnisse/aktivitaet.log, ../ergebnisse/aktivitaet_viertel.csv,
         ../ergebnisse/aktivitaet_kandidaten.csv
"""
import numpy as np
import pandas as pd
from scipy.stats import binom

ERG, DAT = "../ergebnisse", "../daten"
FENSTER = 0.05                       # halbe Breite des Farbfensters in Groessenklassen
BEGLEITER = 5296896205962076416      # Begleiter von Kandidat 13 (HIP 44817)
BEDECKER = 6162611426413334400       # laut TESS ein Bedeckungsstern, kein Kandidat


def raenge(t):
    """Rang jedes Sterns unter den Sternen gleicher Parameterquelle und aehnlicher Farbe."""
    rang = np.full(len(t), np.nan)
    anzahl = np.zeros(len(t), dtype=int)
    for quelle, gruppe in t.groupby("activityindex_input"):
        farbe, index, ort = gruppe.bp_rp.values, gruppe.activityindex.values, gruppe.index.values
        folge = np.argsort(farbe)
        farbe, index, ort = farbe[folge], index[folge], ort[folge]
        links = np.searchsorted(farbe, farbe - FENSTER, side="left")
        rechts = np.searchsorted(farbe, farbe + FENSTER, side="right")
        for i in range(len(farbe)):
            nachbarn = index[links[i]:rechts[i]]
            n = len(nachbarn) - 1                       # ohne den Stern selbst
            if n >= 20:
                rang[ort[i]] = ((nachbarn < index[i]).sum() + 0.5 * ((nachbarn == index[i]).sum() - 1)) / n
                anzahl[ort[i]] = n
    return rang, anzahl


def je100(x):
    return 100 * x.sum() / len(x), 100 * x.std() / np.sqrt(len(x))


if __name__ == "__main__":
    aus = []

    def sag(text=""):
        print(text, flush=True)
        aus.append(text)

    akt = pd.read_csv(f"{DAT}/aktivitaet_dr4.csv")
    sf = pd.read_csv(f"{ERG}/sterne_filter.csv")
    z2 = pd.read_csv(f"{ERG}/zusatz2_sterne.csv")
    rot = pd.read_csv(f"{DAT}/rotation_dr4.csv")
    d = sf.merge(akt, on="source_id", how="left")
    d["neff"] = d.brauchbar & ~d.s1 & ~d.s2 & ~d.s4
    d["gelistet"] = d.source_id.isin(rot.source_id)
    d["kennzeichen"] = d.gelistet | (d.phot_variable_best_class == "SOLARLIKE")

    sag("Nachtraegliche Pruefung, nicht Teil der festgeschriebenen Plaene.")
    sag("Aktivitaetsindex aus den Kalziumlinien (gaiadr4.ap_emission.activityindex, in Nanometern)")
    sag(f"Stichprobe {len(d)}: mit Index {int(d.activityindex.notna().sum())}; brauchbar {int(d.brauchbar.sum())}: mit Index "
        f"{int(d[d.brauchbar].activityindex.notna().sum())} ({100 * d[d.brauchbar].activityindex.notna().mean():.1f} %); "
        f"N_eff {int(d.neff.sum())}: mit Index {int(d[d.neff].activityindex.notna().sum())} ({100 * d[d.neff].activityindex.notna().mean():.1f} %)")
    b = d[d.brauchbar & d.activityindex.notna()].reset_index(drop=True)
    sag("Parameterquelle des Index (brauchbare Sterne): " + ", ".join(f"{k} {v}" for k, v in b.activityindex_input.value_counts().items()))
    sag(f"Index der brauchbaren Sterne: Median {b.activityindex.median():.4f}, 5. bis 95. Hundertstel {b.activityindex.quantile(.05):.4f} bis "
        f"{b.activityindex.quantile(.95):.4f}; mittlerer angegebener Fehler {b.activityindex_uncertainty.median():.4f}")
    b["rang"], b["vergleichssterne"] = raenge(b)
    mit = b[b.rang.notna()].copy()
    sag(f"Rang vergeben fuer {len(mit)} brauchbare Sterne (mindestens 20 Vergleichssterne; Median {int(mit.vergleichssterne.median())} Vergleichssterne)")
    mit["viertel"] = np.minimum((mit.rang * 4).astype(int), 3) + 1

    # ------------------------------------------------------------ Kandidaten
    kand = pd.read_csv(f"{ERG}/kandidaten_verdunkelungen.csv")
    regel = sorted(set(int(x) for x in kand.source_id))
    k13 = d[d.source_id.isin(regel) & d.neff & (d.source_id != BEDECKER)].source_id.tolist()
    assert len(k13) == 13, len(k13)
    sag()
    sag("Die 13 Kandidaten (Rang unter Sternen gleicher Farbe und Parameterquelle):")
    zeilen = []
    for sid in k13 + [BEGLEITER]:
        r = d[d.source_id == sid].iloc[0]
        rg = mit[mit.source_id == sid]
        zeilen.append({"source_id": sid, "bp_rp": r.bp_rp, "activityindex": r.activityindex, "fehler": r.activityindex_uncertainty,
                       "quelle": r.activityindex_input, "rang": rg.rang.iloc[0] if len(rg) else np.nan,
                       "begleiter_von_kandidat_13": sid == BEGLEITER})
    kt = pd.DataFrame(zeilen)
    for r in kt.itertuples():
        name = "Begleiter von Kandidat 13" if r.begleiter_von_kandidat_13 else "Kandidat"
        if np.isfinite(r.activityindex):
            sag(f"  {r.source_id:>20d}  BP-RP {r.bp_rp:.2f}  Index {r.activityindex:.4f} +- {r.fehler:.4f} ({r.quelle})  Rang {r.rang:.3f}  {name}")
        else:
            sag(f"  {r.source_id:>20d}  BP-RP {r.bp_rp:.2f}  kein Index  {name}")
    kt.round(5).to_csv(f"{ERG}/aktivitaet_kandidaten.csv", index=False)
    kr = kt[~kt.begleiter_von_kandidat_13 & kt.rang.notna()].rang.values
    n = len(kr)
    rng = np.random.default_rng(19)
    zufall = rng.random((1_000_000, n)).mean(axis=1)
    p_mittel = float((zufall >= kr.mean()).mean())
    oben = int((kr >= 0.75).sum())
    sag(f"Kandidaten mit Rang: {n} von 13. Mittlerer Rang {kr.mean():.3f}, Median {np.median(kr):.3f} (Zufall: 0,5 +- {np.sqrt(1 / 12 / n):.3f}); "
        f"Wahrscheinlichkeit fuer einen so hohen mittleren Rang bei zufaelligen Sternen: {p_mittel:.2g}")
    sag(f"Im obersten Viertel (Rang ab 0,75): {oben} von {n} (Zufall: {n / 4:.1f}; Wahrscheinlichkeit fuer so viele oder mehr: {binom.sf(oben - 1, n, 0.25):.2g}); "
        f"in der oberen Haelfte: {int((kr >= 0.5).sum())} von {n} (Wahrscheinlichkeit {binom.sf(int((kr >= 0.5).sum()) - 1, n, 0.5):.2g})")
    sag(f"Kleinster Rang eines Kandidaten: {kr.min():.3f}")

    # ------------------------------------------------------------ Sammeltest
    z2 = z2[z2.brauchbar == True].copy()
    z2["x"] = (z2.dunkel_allein_farbig - z2.dunkel_allein_farbig_zufall) - (z2.hell_allein_farbig - z2.hell_allein_farbig_zufall)
    z2["xd"] = z2.dunkel_allein_farbig - z2.dunkel_allein_farbig_zufall
    alle = z2.merge(d[["source_id", "kennzeichen", "neff", "bp_rp"]], on="source_id").merge(mit[["source_id", "rang", "viertel"]], on="source_id", how="left")
    sag()
    sag("Sammeltest: Ueberschuss bestaetigter dunkler ueber helle Laeufe je 100 Sterne (ohne geteilte Laeufe), nach Viertel des Rangs")
    w, f = je100(alle.x)
    sag(f"  alle brauchbaren Sterne ({len(alle)}): {w:.2f} +- {f:.2f}")
    ohne = alle[alle.rang.isna()]
    w, f = je100(ohne.x)
    sag(f"  Sterne ohne Rang ({len(ohne)}): {w:.2f} +- {f:.2f}")
    tab = []
    for name, t in (("alle mit Rang", alle[alle.rang.notna()]), ("ohne Kennzeichen", alle[alle.rang.notna() & ~alle.kennzeichen]),
                    ("mit Kennzeichen", alle[alle.rang.notna() & alle.kennzeichen])):
        sag(f"  {name} ({len(t)} Sterne):")
        for v in (1, 2, 3, 4):
            s = t[t.viertel == v]
            w, f = je100(s.x)
            sag(f"    Viertel {v} (Rang {0.25 * (v - 1):.2f} bis {0.25 * v:.2f}): {len(s):6d} Sterne, {w:6.2f} +- {f:.2f}")
            tab.append({"gruppe": name, "viertel": v, "sterne": len(s), "je_100": w, "fehler": f})
        s = t[t.rang >= 0.95]
        w, f = je100(s.x)
        sag(f"    oberste 5 Prozent (Rang ab 0,95): {len(s):6d} Sterne, {w:6.2f} +- {f:.2f}")
        tab.append({"gruppe": name, "viertel": 5, "sterne": len(s), "je_100": w, "fehler": f})
        r_ = np.corrcoef(t.rang, t.x)[0, 1]
        sag(f"    Zusammenhang zwischen Rang und Ueberschuss je Stern: r = {r_:+.3f} +- {1 / np.sqrt(len(t)):.3f}")
    pd.DataFrame(tab).round(4).to_csv(f"{ERG}/aktivitaet_viertel.csv", index=False)
    sag("Anteil der Sterne mit Gaia-Kennzeichen (SOLARLIKE oder Rotations-Liste) nach Viertel: " +
        ", ".join(f"{100 * alle[alle.viertel == v].kennzeichen.mean():.0f} %" for v in (1, 2, 3, 4)))
    ne = alle[alle.neff & alle.rang.notna()]
    sag("Kandidaten je Viertel (unter den N_eff-Sternen mit Rang): " +
        ", ".join(f"{int(((kr >= 0.25 * (v - 1)) & ((kr < 0.25 * v) | (v == 4))).sum())} von {int((ne.viertel == v).sum())}" for v in (1, 2, 3, 4)))
    open(f"{ERG}/aktivitaet.log", "w", encoding="utf-8").write("\n".join(aus) + "\n")
