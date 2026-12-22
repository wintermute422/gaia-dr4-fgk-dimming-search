"""Weite Begleiter der elf "zu unruhigen" Sterne und Vergleich in denselben Durchgaengen.

NACHTRAEGLICH (post hoc), 22. Dezember 2026, beim Einbau der Einzelpruefung der
elf Sterne ins Paper. Nicht Teil der festgeschriebenen Plaene.

Anlass: Die Einzelpruefung (unruhige_pruefung.py) sah nach Nachbarn nur im
Umkreis von 15 Bogensekunden. Der VSX-Eintrag bei 3224016964521247616 liegt
aber 34 Bogensekunden entfernt, und an seinem Ort steht ein zweiter, fast
gleich heller Stern mit gleicher Parallaxe und Eigenbewegung. Dieses Programm
sucht deshalb um alle elf Sterne bis 60 Bogensekunden nach Begleitern
gleicher Bewegung und vergleicht, wo der Begleiter selbst zur Stichprobe
gehoert, beide Sterne Besuch fuer Besuch, wie bei Kandidat 13
(begleiter_kandidat13.py): Was das Instrument in einem Durchgang verfaelscht,
sollte beide treffen; was nur einer zeigt, kommt von diesem Stern.

Schritte:
  1. (nur mit --abruf) Gaia DR3 (I/355/gaiadr3) am VizieR-Spiegel des CfA,
     anonym: alle Quellen heller als G = 17 bis 60 Bogensekunden um jeden der
     elf Sterne -> ../daten/unruhige/weite_begleiter_dr3.csv
  2. Begleiter: Parallaxe innerhalb von 1 mas, Eigenbewegung innerhalb von
     5 mas/Jahr (festgelegt vor dem Blick auf die Vergleiche).
  3. Fuer Begleiter mit Messreihe: Besuche wie in der Suche, Zuordnung der
     Besuche beider Sterne innerhalb von 0,25 Tagen, Abweichung des
     Begleiters in den Besuchen, in denen der Stern mehr als 10 % unter seinem
     Normalwert liegt. (Zuerst waren 0,02 Tage angesetzt. Damit fielen Besuche
     heraus, in denen ein Stern in einem, der andere in beiden Teleskopen
     gemessen ist: Die mittlere Zeit des Besuchs verschiebt sich dann um
     53 Minuten. Ein Besuch fasst die Durchgaenge von 12 Stunden zusammen;
     die Grenze wurde deshalb auf 6 Stunden gesetzt, nachdem das aufgefallen
     war.)
  4. Abstand der ROSAT-Quelle (Ort aus dem Namen in 2RXS) vom Stern und vom
     Begleiter: Bei einem Paar kann die Roentgenquelle zu beiden gehoeren.

Aufruf im Ordner code:  python unruhige_weite_begleiter.py [--abruf]
Ausgabe: ../ergebnisse/unruhige/weite_begleiter.csv (ein Begleiter je Zeile),
weite_begleiter_besuche.csv (ein gemeinsamer Besuch je Zeile), weite_begleiter.log
"""
import io
import os
import subprocess
import sys

import numpy as np
import pandas as pd

import begleiter_kandidat13 as bk
import trefferquote as tq

UN = "../ergebnisse/unruhige"
ROH = "../daten/unruhige/weite_begleiter_dr3.csv"
RADIUS, GMAX = 60.0, 17.0             # Bogensekunden, mag
DPLX, DPM = 1.0, 5.0                  # mas, mas/Jahr
TIEF = -10.0                          # Prozent unter dem Normalwert
ZEIT = 0.25                           # Tage: Besuche beider Sterne gelten als derselbe Besuch (siehe oben, Schritt 3)
SPALTEN = "Source,RA_ICRS,DE_ICRS,Gmag,BP-RP,Plx,e_Plx,pmRA,pmDE,RV,VarFlag"


def abruf(un):
    teile = []
    for r in un.itertuples():
        aus = subprocess.run(["curl", "-s", "-m", "80", "-G", "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv",
                              "--data-urlencode", "-source=I/355/gaiadr3", "--data-urlencode", f"-c={r.ra:.6f} {r.dec:+.6f}",
                              "--data-urlencode", f"-c.rs={RADIUS:.0f}", "--data-urlencode", f"-out={SPALTEN}",
                              "--data-urlencode", "-out.add=_r", "--data-urlencode", f"Gmag=<{GMAX:.0f}",
                              "--data-urlencode", "-out.max=500"], capture_output=True, text=True, check=True).stdout
        z = [l for l in aus.splitlines() if l and not l.startswith("#")]
        assert len(z) >= 4, f"keine Antwort fuer {r.source_id}"
        d = pd.read_csv(io.StringIO("\n".join([z[0]] + z[3:])), sep="\t", dtype={"Source": str})
        d.insert(0, "stern", r.source_id)
        teile.append(d)
    alle = pd.concat(teile, ignore_index=True)
    alle.columns = [c.strip() for c in alle.columns]
    for c in ("Source", "VarFlag"):
        alle[c] = alle[c].astype(str).str.strip()
    alle.to_csv(ROH, index=False)


def main():
    un = pd.read_csv(f"{UN}/pruefung.csv")
    if "--abruf" in sys.argv:
        abruf(un)
    roh = pd.read_csv(ROH, dtype={"Source": str})
    roh["Source"] = roh.Source.str.strip()
    zeilen_log = []

    def sag(text=""):
        print(text)
        zeilen_log.append(text)

    sag("NACHTRAEGLICH (post hoc), 22.12.2026: weite Begleiter der elf 'zu unruhigen' Sterne")
    sag(f"Gaia DR3 (I/355/gaiadr3, VizieR-Spiegel CfA), Quellen heller als G = {GMAX:.0f} bis {RADIUS:.0f} Bogensekunden: "
        f"{len(roh)} Zeilen fuer {roh.stern.nunique()} Sterne")
    assert roh.stern.nunique() == len(un)
    paare = []
    for sid, d in roh.groupby("stern"):
        ich = d[d.Source == str(sid)]
        assert len(ich) == 1, sid
        ich = ich.iloc[0]
        and_ = d[d.Source != str(sid)].copy()
        and_["dplx"] = and_.Plx - ich.Plx
        and_["dpm"] = np.hypot(and_.pmRA - ich.pmRA, and_.pmDE - ich.pmDE)
        for _, g in and_[(and_.dplx.abs() < DPLX) & (and_.dpm < DPM)].iterrows():
            paare.append(dict(stern=int(sid), begleiter=int(g.Source), abstand_bogensekunden=float(g["_r"]), g_stern=float(ich.Gmag),
                              g_begleiter=float(g.Gmag), bp_rp_begleiter=float(g["BP-RP"]), parallaxe_stern=float(ich.Plx),
                              parallaxe_begleiter=float(g.Plx), unterschied_eigenbewegung=float(g.dpm), rv_stern=float(ich.RV),
                              rv_begleiter=float(g.RV), abstand_au=float(g["_r"]) * 1000.0 / float(ich.Plx),
                              gaia_veraenderlich=str(g.VarFlag)))
    paare = pd.DataFrame(paare).sort_values("abstand_bogensekunden").reset_index(drop=True)
    sag(f"Begleiter mit gleicher Parallaxe (innerhalb {DPLX:.0f} mas) und Eigenbewegung (innerhalb {DPM:.0f} mas/Jahr): "
        f"{len(paare)} bei {paare.stern.nunique()} Sternen")

    # ROSAT-Quelle: Abstand vom Stern und vom Begleiter (Ort aus dem 2RXS-Namen, auf rund 1 Bogensekunde genau)
    kat = pd.read_csv(f"{UN}/kataloge_roentgen_vsx.csv").set_index("source_id")
    for i, p in paare.iterrows():
        name = kat.rosat_name.get(int(p.stern))
        d = roh[roh.stern == int(p.stern)].set_index("Source")
        if isinstance(name, str):
            x = name.split("J")[1]
            vz = "+" if "+" in x else "-"
            ra_, de_ = x.split(vz)
            ra = 15.0 * (int(ra_[0:2]) + int(ra_[2:4]) / 60.0 + float(ra_[4:]) / 3600.0)
            de = (int(de_[0:2]) + int(de_[2:4]) / 60.0 + float(de_[4:]) / 3600.0) * (1 if vz == "+" else -1)
            for wer, sid in (("stern", int(p.stern)), ("begleiter", int(p.begleiter))):
                q = d.loc[str(sid)]
                dx = (q.RA_ICRS - ra) * np.cos(np.radians(de)) * 3600.0
                dy = (q.DE_ICRS - de) * 3600.0
                paare.loc[i, f"rosat_abstand_{wer}_bogensekunden"] = float(np.hypot(dx, dy))
            paare.loc[i, "rosat_name"] = name
    a = pd.read_pickle(tq.SPEICHER)
    vorhanden = set(a.source_id.unique())
    bz = pd.read_csv("../ergebnisse/besuchszahlen.csv").set_index("source_id")
    besuche_aus = []
    for i, p in paare.iterrows():
        in_stichprobe = int(p.begleiter) in vorhanden
        paare.loc[i, "begleiter_in_stichprobe"] = in_stichprobe
        sag()
        sag(f"Stern {int(p.stern)} (G {p.g_stern:.2f}) und Begleiter {int(p.begleiter)} (G {p.g_begleiter:.2f}, BP-RP {p.bp_rp_begleiter:.2f}): "
            f"Abstand {p.abstand_bogensekunden:.1f} Bogensekunden = {p.abstand_au:.0f} au; Parallaxen {p.parallaxe_stern:.2f} und "
            f"{p.parallaxe_begleiter:.2f} mas; Eigenbewegung unterscheidet sich um {p.unterschied_eigenbewegung:.1f} mas/Jahr; "
            f"Radialgeschwindigkeit {p.rv_stern:.1f} und {p.rv_begleiter:.1f} km/s; Gaia-Kennzeichen des Begleiters: {p.gaia_veraenderlich}")
        if isinstance(p.get("rosat_name"), str):
            sag(f"   ROSAT-Quelle {p.rosat_name}: {paare.loc[i, 'rosat_abstand_stern_bogensekunden']:.0f} Bogensekunden vom Stern, "
                f"{paare.loc[i, 'rosat_abstand_begleiter_bogensekunden']:.0f} vom Begleiter")
        if not in_stichprobe:
            sag("   Begleiter nicht in der Stichprobe: kein Vergleich moeglich.")
            continue
        sag(f"   Begleiter in der Stichprobe: {int(bz.besuche[int(p.begleiter)])} Besuche, Streuung {100 * bz.streu[int(p.begleiter)]:.2f} %, "
            f"brauchbar: {bool(bz.brauchbar[int(p.begleiter)])}")
        es, eb = bk.einzeln(a, int(p.stern)), bk.einzeln(a, int(p.begleiter))
        s, b = bk.besuche(es), bk.besuche(eb)
        j = np.abs(b.zeit.values[None, :] - s.zeit.values[:, None])
        naechster = j.argmin(axis=1)
        gut = j[np.arange(len(s)), naechster] < ZEIT
        m = s[gut].reset_index(drop=True)
        bb = b.iloc[naechster[gut]].reset_index(drop=True)
        # Abstand der beiden Sterne in der Zeit, Teleskop und Detektorreihe je gemeinsamem Durchgang
        je = pd.merge_asof(es.sort_values("zeit"), eb.sort_values("zeit"), on="zeit", direction="nearest", tolerance=0.001, suffixes=("", "_b"))
        gem = je[je.teleskop_b.notna()]
        gleich = float(((gem.teleskop == gem.teleskop_b) & (gem.reihe == gem.reihe_b)).mean()) if len(gem) else float("nan")
        r_g = float(np.corrcoef(m.g, bb.g)[0, 1])
        tief = m.g < TIEF
        sag(f"   gemeinsame Besuche (innerhalb von {24 * ZEIT:.0f} Stunden): {len(m)} von {len(s)}; Einzeldurchgaenge beider Sterne innerhalb von 86 s: {len(gem)}, davon gleiches "
            f"Teleskop und gleiche Detektorreihe: {100 * gleich:.0f} %")
        sag(f"   Korrelation der Abweichungen in G ueber alle gemeinsamen Besuche: {r_g:+.2f}")
        sag(f"   Besuche, in denen der Stern mehr als {abs(TIEF):.0f} % unter seinem Normalwert liegt: {int(tief.sum())}")
        for k in np.where(tief)[0]:
            sag(f"      Tag {m.zeit[k]:7.1f}: Stern G {m.g[k]:+6.1f} %, BP {m.bp[k]:+6.1f} %, RP {m.rp[k]:+6.1f} %;  "
                f"Begleiter G {bb.g[k]:+6.2f} %, BP {bb.bp[k]:+6.2f} %, RP {bb.rp[k]:+6.2f} %")
        streu_b = 1.4826 * float(np.nanmedian(np.abs(b.g - np.nanmedian(b.g))))
        if tief.any():
            mittel, gr = float(bb.g[tief].mean()), float(np.abs(bb.g[tief]).max())
            sag(f"   Begleiter in diesen Besuchen: Mittel {mittel:+.2f} %, groesste Abweichung {gr:.2f} %; seine eigene Streuung von Besuch zu "
                f"Besuch (robust): {streu_b:.2f} %")
            paare.loc[i, "tiefe_besuche"] = int(tief.sum())
            paare.loc[i, "stern_mittel_tief_prozent"] = float(m.g[tief].mean())
            paare.loc[i, "begleiter_mittel_tief_prozent"] = mittel
            paare.loc[i, "begleiter_groesste_abweichung_tief_prozent"] = gr
            paare.loc[i, "begleiter_tiefster_besuch_prozent"] = float(bb.g[tief].min())
        paare.loc[i, "gemeinsame_besuche"] = len(m)
        paare.loc[i, "korrelation_g"] = r_g
        paare.loc[i, "begleiter_streuung_prozent"] = streu_b
        paare.loc[i, "begleiter_brauchbar"] = bool(bz.brauchbar[int(p.begleiter)])
        paare.loc[i, "gleiche_reihe_anteil"] = gleich
        for k in range(len(m)):
            besuche_aus.append(dict(stern=int(p.stern), begleiter=int(p.begleiter), zeit=float(m.zeit[k]), stern_g=float(m.g[k]),
                                    stern_bp=float(m.bp[k]), stern_rp=float(m.rp[k]), begleiter_g=float(bb.g[k]),
                                    begleiter_bp=float(bb.bp[k]), begleiter_rp=float(bb.rp[k]), tief=bool(tief[k])))
    paare.to_csv(f"{UN}/weite_begleiter.csv", index=False)
    pd.DataFrame(besuche_aus).to_csv(f"{UN}/weite_begleiter_besuche.csv", index=False)
    open(f"{UN}/weite_begleiter.log", "w", encoding="utf-8").write("\n".join(zeilen_log) + "\n")


if __name__ == "__main__":
    main()
