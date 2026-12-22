#!/usr/bin/env python3
"""NACHTRAEGLICH (post hoc), 23.12.2026: Einzeldurchgaenge, V statt G und Unsicherheiten fuer Gaia DR4 3224016964521247616.

Anlass ist die vierte Nachpruefung des Gutachters (Restpunkte E-1 bis E-5). Dieses Programm aendert keine Ausgabe
von unruhige_einordnung.py oder unruhige_rotationsphase.py und keine festgeschriebene Regel.

Teil 1 (E-1): Alle Durchgaenge der tiefen Besuche des Sterns, auch die von der Reinigung verworfenen: Rohwerte je
  Farbe gegen den Median der gueltigen Durchgaenge, Gesichtsfeld, Detektorreihe, Ergebnis der Passprobe G7; der
  Begleiter in denselben Durchgaengen. Dazu fuer alle elf Sterne der Tabelle: Wie viele Durchgaenge in tiefen
  Besuchen (G mehr als 10 % unter dem Median) hat die Reinigung verworfen, und woran?
Teil 2 (E-2, E-3, E-5): Gaia gegen die oertliche ASAS-SN-Welle fuer die Besuche vor Tag 1979, die ASAS-SN deckt,
  (a) wie bisher mit G, (b) mit G auf V umgerechnet; jeweils mit Unsicherheit. Erklaerter Anteil der Welle je Besuch.
Teil 3 (E-5): Phase der zwei gedeckten tiefen Durchgaenge in Wiederholungsstichproben, Periode fest und frei.

Festlegungen (alle nachtraeglich, in Kenntnis des Berichts des Gutachters gewaehlt); sonst wie unruhige_rotationsphase.py:
  - Umrechnung auf V: Delta V = k * Delta G in Groessenklassen, k = 1 - f'(BP-RP) * (s_BP - s_RP); f = Polynom G - V der
    Gaia-Dokumentation (wie unruhige_einordnung.v_aus_gaia); s_BP, s_RP = Steigungen der Besuchswerte in BP und RP gegen G
    (Gerade durch den Ursprung, Groessenklassen, alle Besuche des Sterns).
  - Unsicherheit der Welle am Ort der Durchgaenge: Reststreuung der Naechte mal Wurzel(x' (X'X)^-1 x).
  - Unsicherheit des Nullpunkts (Median der Unterschiede der Besuche nach Tag 1979): 1,2533 * Standardabweichung / Wurzel(n).
  - Mittel ueber die fruehen Besuche: gewichtet mit 1/Varianz der Welle; die Unsicherheit des Nullpunkts ist allen
    Besuchen gemeinsam und wird quadratisch dazugenommen.

Aufruf im Ordner code:  python unruhige_durchgaenge_3224.py
Ausgaben: ../ergebnisse/unruhige/durchgaenge_3224.log, durchgaenge_3224_zahlen.csv, durchgaenge_tiefe_besuche_elf.csv
Braucht: daten/messreihen (trefferquote.SPEICHER), daten/unruhige/asassn/.
"""
import numpy as np
import pandas as pd

import nachbarn
import reinigung as rg
import suche
import trefferquote as tq
import unruhige_einordnung as ue
import unruhige_rotationsphase as ur

UN = "../ergebnisse/unruhige"
STERN, BEGL = ur.STERN, ur.BEGL
N_BOOT = 1000
RNG = np.random.default_rng(20261224)
AUS, ZAHLEN = [], {}


def sag(text=""):
    print(text, flush=True)
    AUS.append(text)


def roh(a, sid):
    """Alle Durchgaenge eines Sterns, gueltig oder nicht: Abweichung vom Median der gueltigen (Prozent), Urteil der Reinigung."""
    d = a[a.source_id == sid].sort_values("g_obs_time").reset_index(drop=True)
    gf, bf, rf = (d[k].values.astype(float) for k in ("g_flux", "bp_flux", "rp_flux"))
    g, bp, rp = tq.bereinige_schnell(gf, bf, rf, d.g0.values, d.bp0.values, d.rp0.values)
    with np.errstate(divide="ignore", invalid="ignore"):
        q = (bf + rf) / gf
    da = np.isfinite(q)
    rel = q / np.median(q[da]) - 1.0
    streu = 1.4826 * np.median(np.abs(rel[da]))
    schwelle = max(rg.PASS_MIN, rg.PASS_SIGMA * streu)
    t = pd.DataFrame({"zeit": d.g_obs_time.values.astype(float),
                      "g": 100 * (gf / np.nanmedian(g) - 1), "bp": 100 * (bf / np.nanmedian(bp) - 1), "rp": 100 * (rf / np.nanmedian(rp) - 1),
                      "gilt_g": np.isfinite(g), "gilt_bp": np.isfinite(bp), "gilt_rp": np.isfinite(rp),
                      "maske_g": np.asarray(d.g0.values, dtype=bool), "pass": 100 * rel,
                      "pass_schlecht": da & (np.abs(rel) > schwelle)})
    t["feld"], t["reihe"] = nachbarn.teleskop_und_reihe(d.transit_id.values)
    t["feld"] += 1
    t = t[np.isfinite(t.zeit)].reset_index(drop=True)
    t["gruppe"] = np.concatenate([[0], np.cumsum(np.diff(t.zeit.values) > suche.PAAR_STUNDEN / 24.0)])
    # Grundlinie wie bei den Besuchswerten des Papers (begleiter_kandidat13.besuche): Median der Besuche aus den gueltigen Durchgaengen
    e = t[t.gilt_g]
    gr = np.concatenate([[0], np.cumsum(np.diff(e.zeit.values) > suche.PAAR_STUNDEN / 24.0)])
    for k in ("g", "bp", "rp"):
        werte = e[k].where(e[f"gilt_{k}"]) if k != "g" else e[k]
        grund = float(np.nanmedian(1 + werte.groupby(gr).median() / 100.0))
        t[k] = 100 * ((1 + t[k] / 100.0) / grund - 1)
    return t, 100 * schwelle


def teil1(a, elf):
    sag("TEIL 1 (E-1): die Durchgaenge der tiefen Besuche, auch die verworfenen")
    t, schwelle = roh(a, STERN)
    tb, schwelle_b = roh(a, BEGL)
    b = ur.gaia(a, STERN)
    tief = b[b.g < ur.TIEF]
    assert len(tief) == 3 and (tief.n == 1).all()
    sag(f"Passprobe G7 fuer diesen Stern: verworfen wird, was in (BP+RP)/G um mehr als {schwelle:.2f} % vom Median abweicht "
        f"(Begleiter: {schwelle_b:.2f} %)")
    ZAHLEN["pass_schwelle"] = schwelle
    for i, z in enumerate(tief.zeit.values, start=1):
        gr = t.gruppe[(t.zeit - z).abs().idxmin()]
        alle = t[t.gruppe == gr]
        sag(f" Besuch {i} (gueltiger Durchgang Tag {z:.4f}, Besuchswert G {tief.g.values[i - 1]:+.2f} %): {len(alle)} Durchgaenge, davon {int(alle.gilt_g.sum())} gueltig")
        for r in alle.itertuples():
            nb = tb[(tb.zeit - r.zeit).abs() < 60.0 / 86400.0]
            nbt = (f"Begleiter G {nb.g.values[0]:+.2f} %" + ("" if nb.gilt_g.values[0] else " (verworfen)")) if len(nb) else "Begleiter nicht gemessen"
            grund = "gueltig" if r.gilt_g else ("Passprobe" if r.pass_schlecht and r.maske_g else ("Kennzeichen" if not r.maske_g else "?"))
            sag(f"   Tag {r.zeit:.4f}, Gesichtsfeld {r.feld}, Reihe {r.reihe}: G {r.g:+.2f}, BP {r.bp:+.2f}, RP {r.rp:+.2f} %; "
                f"(BP+RP)/G {r._9:+.2f} %; {grund}; {nbt}")
        ZAHLEN[f"besuch{i}_durchgaenge"], ZAHLEN[f"besuch{i}_gueltig"] = len(alle), int(alle.gilt_g.sum())
        if len(alle) > 1:
            v = alle[~alle.gilt_g]
            assert len(v) == 1 and bool(v.pass_schlecht.values[0]) and bool(v.maske_g.values[0])
            g_ = alle[alle.gilt_g]
            ZAHLEN.update({f"besuch{i}_verworfen_g": float(v.g.values[0]), f"besuch{i}_verworfen_bp": float(v.bp.values[0]),
                           f"besuch{i}_verworfen_rp": float(v.rp.values[0]), f"besuch{i}_verworfen_pass": float(v["pass"].values[0]),
                           f"besuch{i}_verworfen_feld": int(v.feld.values[0]), f"besuch{i}_gueltig_feld": int(g_.feld.values[0]),
                           f"besuch{i}_gueltig_g": float(g_.g.values[0]), f"besuch{i}_gueltig_bp": float(g_.bp.values[0]),
                           f"besuch{i}_gueltig_rp": float(g_.rp.values[0]), f"besuch{i}_abstand_stunden": float(24 * np.ptp(alle.zeit.values)),
                           f"besuch{i}_beide_g": float(alle.g.mean())})
            sag(f"   beide Durchgaenge zusammen: G {alle.g.mean():+.2f} %; Abstand {24 * np.ptp(alle.zeit.values):.2f} Stunden")
    # alle elf Sterne: verworfene Durchgaenge in tiefen Besuchen
    sag("\n Alle elf Sterne: Durchgaenge in tiefen Besuchen (G-Besuchswert unter -10 %), die die Reinigung verworfen hat")
    zeilen = []
    for sid in elf:
        t, _ = roh(a, sid)
        b = ur.gaia(a, sid)
        tief = b[b.g < ur.TIEF]
        n_alle = n_pass = n_kenn = 0
        for z in tief.zeit.values:
            alle = t[t.gruppe == t.gruppe[(t.zeit - z).abs().idxmin()]]
            n_alle += len(alle)
            n_pass += int((~alle.gilt_g & alle.pass_schlecht & alle.maske_g).sum())
            n_kenn += int((~alle.maske_g).sum())
        # Besuche ganz ohne gueltigen Durchgang, die roh tief waeren
        ohne = t.groupby("gruppe").agg(n=("g", "size"), gilt=("gilt_g", "sum"), g=("g", "median"), zeit=("zeit", "mean"))
        ohne = ohne[(ohne.gilt == 0) & (ohne.g < ur.TIEF)]
        zeilen.append({"source_id": sid, "tiefe_besuche": len(tief), "durchgaenge": n_alle, "verworfen_passprobe": n_pass,
                       "verworfen_kennzeichen": n_kenn, "besuche_ganz_verworfen_roh_tief": len(ohne)})
        sag(f"   {sid}: {len(tief)} tiefe Besuche mit {n_alle} Durchgaengen; verworfen durch die Passprobe {n_pass}, durch Kennzeichen {n_kenn}; "
            f"ganz verworfene Besuche, die roh tiefer als 10 % laegen: {len(ohne)}")
    z = pd.DataFrame(zeilen)
    z.to_csv(f"{UN}/durchgaenge_tiefe_besuche_elf.csv", index=False)
    andere = z[z.source_id != STERN]
    ZAHLEN.update(andere_verworfen_pass=int(andere.verworfen_passprobe.sum()), andere_verworfen_kenn=int(andere.verworfen_kennzeichen.sum()),
                  andere_ganz_verworfen=int(andere.besuche_ganz_verworfen_roh_tief.sum()),
                  stern_verworfen_pass=int(z[z.source_id == STERN].verworfen_passprobe.sum()))


def oertlich2(h, zeiten, p):
    """Wie unruhige_rotationsphase.oertlich, dazu die Unsicherheit der Welle am Ort der Durchgaenge."""
    zeiten = np.atleast_1d(np.asarray(zeiten, dtype=float))
    n = h[np.abs(h.t - float(np.mean(zeiten))) <= ur.FENSTER]
    if len(n) < ur.MIND:
        return None
    t, y = n.t.values, n.rel.values
    x = np.column_stack([np.ones(len(t)), np.sin(2 * np.pi * t / p), np.cos(2 * np.pi * t / p)])
    bf = np.linalg.lstsq(x, y, rcond=None)[0]
    rest = y - x @ bf
    s2 = float(np.sum(rest ** 2) / max(len(t) - 3, 1))
    x0 = np.column_stack([np.ones(len(zeiten)), np.sin(2 * np.pi * zeiten / p), np.cos(2 * np.pi * zeiten / p)]).mean(axis=0)
    # zweite Schaetzung ohne Annahme ueber die Reste: Wiederholungsstichproben der Naechte (mindestens 4 verschiedene)
    rng = np.random.default_rng([20261224, len(t), int(1000 * zeiten[0])])
    boot = []
    for _ in range(N_BOOT):
        i = rng.integers(0, len(t), len(t))
        if len(set(i)) < 4:
            continue
        boot.append(float(x0 @ np.linalg.lstsq(x[i], y[i], rcond=None)[0]))
    return {"wert": float(x0 @ bf), "fehler": float(np.sqrt(s2 * x0 @ np.linalg.inv(x.T @ x) @ x0)), "naechte": len(n),
            "erkl": 1 - float(np.sum(rest ** 2) / np.sum((y - y.mean()) ** 2)), "hub": ur.hub(bf),
            "boot": float(1.4826 * np.median(np.abs(np.array(boot) - np.median(boot)))), "boot_std": float(np.std(boot))}


def faktor_v(b, farbe):
    """k = Delta V / Delta G fuer die Schwankung dieses Sterns."""
    mg, mb, mr = (-2.5 * np.log10(1 + b[k].values / 100.0) for k in ("g", "bp", "rp"))
    da = np.isfinite(mg) & np.isfinite(mb) & np.isfinite(mr)
    s_bp = float(np.sum(mb[da] * mg[da]) / np.sum(mg[da] ** 2))
    s_rp = float(np.sum(mr[da] * mg[da]) / np.sum(mg[da] ** 2))
    fs = 0.01424 - 2 * 0.2156 * farbe + 3 * 0.01426 * farbe ** 2      # Ableitung des Polynoms G - V nach BP - RP
    assert abs((ue.v_aus_gaia(0.0, farbe + 1e-4) - ue.v_aus_gaia(0.0, farbe - 1e-4)) / 2e-4 + fs) < 1e-6
    return 1 - fs * (s_bp - s_rp), s_bp, s_rp


def vergleich2(b, h, p, k, name, kennung):
    zeilen = []
    for q in b.itertuples():
        o = oertlich2(h, q.zeiten, p)
        if o is None:
            continue
        alt = ur.oertlich(h, q.zeiten, p)
        assert abs(alt["wert"] - o["wert"]) < 1e-9
        gv = 100 * ((1 + q.g / 100.0) ** k - 1)
        zeilen.append({"zeit": q.zeit, "g": q.g, "gv": gv, "welle": o["wert"], "fehler": o["fehler"], "naechte": o["naechte"], "erkl": o["erkl"],
                       "hub": o["hub"], "d": gv - o["wert"], "boot": o["boot"], "boot_std": o["boot_std"]})
    t = pd.DataFrame(zeilen)
    sp = t[t.zeit >= ur.FRUEH]
    null, null_f = float(sp.d.median()), float(1.2533 * sp.d.std() / np.sqrt(len(sp)))
    t["d"] -= null
    fr = t[t.zeit < ur.FRUEH].reset_index(drop=True)
    w = 1 / fr.fehler ** 2
    mittel, f_welle = float((w * fr.d).sum() / w.sum()), float(1 / np.sqrt(w.sum()))
    f_ges = float(np.hypot(f_welle, null_f))
    sag(f" {name}: Nullpunkt aus {len(sp)} spaeteren Besuchen, Unsicherheit {null_f:.2f} %; fruehe Besuche: "
        + "; ".join(f"Tag {r.zeit:.1f}: {r.d:+.1f} +- {r.fehler:.1f} ({r.naechte} Naechte, Welle erklaert {100 * r.erkl:.0f} %)" for r in fr.itertuples())
        + f"; gewichtetes Mittel {mittel:+.1f} +- {f_ges:.1f} (ohne Nullpunkt +- {f_welle:.1f}); einfaches Mittel {fr.d.mean():+.1f} +- "
        f"{np.hypot(np.sqrt((fr.fehler ** 2).sum()) / len(fr), null_f):.1f}")
    # vorsichtigere Unsicherheit: je Besuch die groessere aus Anpassung und Wiederholungsstichproben (Standardabweichung)
    vors = np.maximum(fr.fehler.values, fr.boot_std.values)
    einfach_v = float(np.hypot(np.sqrt((vors ** 2).sum()) / len(fr), null_f))
    wv = 1 / vors ** 2
    mittel_v, f_v = float((wv * fr.d).sum() / wv.sum()), float(np.hypot(1 / np.sqrt(wv.sum()), null_f))
    sag("      Unsicherheit je Besuch aus Wiederholungsstichproben der Naechte (Standardabweichung; in Klammern robust): "
        + ", ".join(f"{a:.1f} ({b_:.1f})" for a, b_ in zip(fr.boot_std, fr.boot)) + f"; mit der jeweils groesseren Unsicherheit: einfaches Mittel "
        f"{fr.d.mean():+.1f} +- {einfach_v:.1f}, gewichtetes Mittel {mittel_v:+.1f} +- {f_v:.1f}")
    # Unsicherheit eines Unterschieds: dazu kommt, wie gut der Vergleich an den spaeteren Besuchen wiederkehrt
    # (Standardabweichung ihrer Unterschiede). Das zaehlt den ueblichen Fehler der Welle zum Teil doppelt und ist
    # deshalb die vorsichtige Angabe; der Nullpunkt (Median derselben Besuche) ist allen fruehen Besuchen gemeinsam.
    streu = float(sp.d.std())
    ges = np.hypot(vors, streu)
    wg = 1 / ges ** 2
    mittel_g, f_g_ohne = float((wg * fr.d).sum() / wg.sum()), float(1 / np.sqrt(wg.sum()))
    f_g = float(np.hypot(f_g_ohne, null_f))
    einfach_g = float(np.hypot(np.sqrt((ges ** 2).sum()) / len(fr), null_f))
    sag(f"      spaetere Besuche: Streuung der Unterschiede {streu:.2f} %, groesster {float((sp.d - null).abs().max()):.1f} %; "
        "Unsicherheit je Unterschied mit dieser Streuung: " + ", ".join(f"{x:.1f}" for x in ges)
        + f"; gewichtetes Mittel {mittel_g:+.1f} +- {f_g:.1f} (ohne Nullpunkt +- {f_g_ohne:.1f}), einfaches Mittel {fr.d.mean():+.1f} +- {einfach_g:.1f}")
    for i in range(len(fr)):
        ZAHLEN[f"{kennung}_fg{i + 1}"] = float(ges[i])
    ZAHLEN.update({f"{kennung}_streu": streu, f"{kennung}_mittel_g": mittel_g, f"{kennung}_mittel_fg": f_g,
                   f"{kennung}_mittel_fg_ohne_null": f_g_ohne, f"{kennung}_einfach_fg": einfach_g})
    for i, r in enumerate(fr.itertuples(), start=1):
        ZAHLEN.update({f"{kennung}_d{i}": r.d, f"{kennung}_f{i}": r.fehler, f"{kennung}_erkl{i}": 100 * r.erkl, f"{kennung}_naechte{i}": r.naechte,
                       f"{kennung}_tag{i}": r.zeit, f"{kennung}_fv{i}": float(vors[i - 1])})
    ZAHLEN.update({f"{kennung}_einfach_fv": einfach_v, f"{kennung}_mittel_v": mittel_v, f"{kennung}_mittel_fv": f_v})
    ZAHLEN.update({f"{kennung}_n": len(fr), f"{kennung}_mittel": mittel, f"{kennung}_mittel_f": f_ges, f"{kennung}_mittel_f_welle": f_welle,
                   f"{kennung}_null_f": null_f, f"{kennung}_einfach": float(fr.d.mean()),
                   f"{kennung}_einfach_f": float(np.hypot(np.sqrt((fr.fehler ** 2).sum()) / len(fr), null_f)),
                   f"{kennung}_min": float(fr.d.abs().min()), f"{kennung}_max": float(fr.d.abs().max())})
    return fr


def teil2(a, b, bb, h, hb):
    sag("\nTEIL 2 (E-2, E-3, E-5): Gaia gegen die oertliche ASAS-SN-Welle, mit G und mit V, mit Unsicherheiten (Prozent, negativ = Gaia dunkler)")
    st = pd.read_csv("../daten/stichprobe_dr4.csv").set_index("source_id")
    k, s_bp, s_rp = faktor_v(b, float(st.bp_rp[STERN]))
    kb, sb_bp, sb_rp = faktor_v(bb, float(st.bp_rp[BEGL]))
    sag(f" Stern: BP-RP {st.bp_rp[STERN]:.3f}, Steigungen BP {s_bp:.2f}, RP {s_rp:.2f}; V schwankt {k:.3f}-mal so stark wie G")
    sag(f" Begleiter: BP-RP {st.bp_rp[BEGL]:.3f}, Steigungen BP {sb_bp:.2f}, RP {sb_rp:.2f}; V schwankt {kb:.3f}-mal so stark wie G")
    ZAHLEN.update(k_v=k, k_v_begleiter=kb, s_bp=s_bp, s_rp=s_rp)
    fr = vergleich2(b, h, ur.P_STERN, 1.0, "Stern, G wie bisher", "g")
    alt = pd.read_csv(f"{UN}/rotationsphase_zahlen.csv").set_index("groesse").wert
    tief = fr[fr.g < ur.TIEF]
    assert len(fr) == 4 and len(tief) == 2 and abs(tief.d.values[0] - alt["tief1_mit"]) < 1e-6 and abs(tief.d.values[1] - alt["tief2_mit"]) < 1e-6
    vergleich2(b, h, ur.P_STERN, k, "Stern, G auf V umgerechnet", "v")
    vergleich2(bb, hb, ur.P_BEGL, 1.0, "Begleiter, G wie bisher", "bg")
    vergleich2(bb, hb, ur.P_BEGL, kb, "Begleiter, G auf V umgerechnet", "bv")
    for dp in (-ur.DP, ur.DP):
        vergleich2(b, h, ur.P_STERN + dp, k, f"Stern, V, Periode {ur.P_STERN + dp:.3f} d", f"v_p{'m' if dp < 0 else 'p'}")


def teil3(b, h):
    sag("\nTEIL 3 (E-5): Phase der zwei gedeckten tiefen Durchgaenge in Wiederholungsstichproben der 45-Tage-Naechte, Periode fest und frei")
    tief = b[b.g < ur.TIEF]
    z = tief.zeit.values[:2]
    n = h[np.abs(h.t - z[0]) <= ur.FENSTER]
    t, y = n.t.values, n.rel.values
    gitter = ur.P_STERN * (1 + np.linspace(-0.05, 0.05, 41))
    fest, frei, per = [], [], []
    for _ in range(N_BOOT):
        i = RNG.integers(0, len(n), len(n))
        if len(set(i)) < 5:
            continue
        fest.append(np.abs(ur.phase(ur.sinus(t[i], y[i], ur.P_STERN)[0], ur.P_STERN, z)))
        erkl = [ur.sinus(t[i], y[i], p)[1] for p in gitter]
        p = float(gitter[int(np.argmax(erkl))])
        per.append(p)
        frei.append(np.abs(ur.phase(ur.sinus(t[i], y[i], p)[0], p, z)))
    fest, frei, per = np.array(fest), np.array(frei), np.array(per)
    for name, x in (("fest", fest), ("frei", frei)):
        je, beide = (x <= 0.1).mean(axis=0), (x <= 0.1).all(axis=1).mean()
        sag(f" Periode {name}: innerhalb von 0,1 Umlaeufen am Minimum: erster Durchgang {100 * je[0]:.0f} %, zweiter {100 * je[1]:.0f} %, beide {100 * beide:.0f} % "
            f"der {len(x)} Stichproben; innerhalb von 0,2: beide {100 * (x <= 0.2).all(axis=1).mean():.0f} %")
        ZAHLEN.update({f"boot_{name}_1": 100 * je[0], f"boot_{name}_2": 100 * je[1], f"boot_{name}_beide": 100 * beide,
                       f"boot_{name}_beide_02": 100 * (x <= 0.2).all(axis=1).mean()})
    sag(f" freie Periode in den Stichproben: Median {np.median(per):.3f} d, 16. bis 84. Perzentil {np.percentile(per, 16):.3f} bis {np.percentile(per, 84):.3f} d")
    ZAHLEN.update(boot_periode_median=float(np.median(per)), boot_periode_lo=float(np.percentile(per, 16)), boot_periode_hi=float(np.percentile(per, 84)))


def main():
    a = pd.read_pickle(tq.SPEICHER)
    elf = [int(x) for x in pd.read_csv(f"{UN}/einordnung.csv").source_id]
    assert len(elf) == 11 and STERN in elf
    teil1(a, elf)
    b, bb = ur.gaia(a, STERN), ur.gaia(a, BEGL)
    del a
    h, _ = ur.naechte(STERN)
    hb, _ = ur.naechte(BEGL)
    teil2(None, b, bb, h, hb)
    teil3(b, h)
    pd.DataFrame({"groesse": list(ZAHLEN.keys()), "wert": [float(x) for x in ZAHLEN.values()]}).to_csv(f"{UN}/durchgaenge_3224_zahlen.csv", index=False)
    open(f"{UN}/durchgaenge_3224.log", "w", encoding="utf-8").write("\n".join(AUS) + "\n")


if __name__ == "__main__":
    main()
