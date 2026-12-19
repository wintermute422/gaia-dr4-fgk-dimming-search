"""Kandidat 13: Wie haengt die Verdunkelung von der Wellenlaenge ab?

NACHTRAEGLICH (fuer das Paper, 19. Dezember 2026). Nicht Teil der
festgeschriebenen Plaene.

Kandidat 13 (HIP 44814) ist der einzige Kandidat, dessen Verdunkelung ueber
viele Besuche laeuft UND im Infraroten mitgemessen wurde. Die Verdunkelung
laesst sich deshalb in fuenf Farben vergleichen: Gaia BP (blau, 0,51 Mikrometer),
G (0,64), RP (rot, 0,78) und NEOWISE W1 (3,4) und W2 (4,6 Mikrometer).
Wozu: Die Erklaerungen sagen Verschiedenes voraus.
  - Ein undurchsichtiger Koerper oder grober Staub schwaecht alle Farben
    gleich (Verhaeltnisse 1).
  - Feiner Staub wie zwischen den Sternen schwaecht Blau staerker als Rot
    (BP/RP = 1,66) und das Infrarote fast gar nicht (W2/G = 0,03).
  - Kuehle Flecken auf dem Stern sind im Infraroten weniger dunkel als im
    Sichtbaren, aber deutlich sichtbar (W2/G etwa 0,3 bis 0,4; siehe
    paper/fleckenfarbe.py).
Dieses Programm misst nur; die Vorhersagen stehen im Paper (zahlen.py).

Rechenweg
  Bezugswert je Farbe: Median der Besuche NACH der Erholung (Gaia: ab Tag
  2200; NEOWISE: Tag 2100 bis 5200, also ohne den letzten Besuch, in dem beide
  Sterne gemeinsam ausreissen). Fehler eines Besuchs: Streuung derselben
  Besuche (1,4826 x mittlere absolute Abweichung vom Median); sie enthaelt die
  Rotation des Sterns und die Messfehler.
  Senkung = Bezugswert minus Besuch, in Prozent des Lichts.
  Verhaeltnis zweier Farben: Ausgleichsgerade durch den Ursprung gegen die
  Senkung in G (jeder Besuch zaehlt mit dem Gewicht seiner Senkung in G).
  Daneben das einfache Verhaeltnis der Summen, wie es die Suche fuer ein
  Ereignis bildet.
  Fuer das Infrarote braucht man G zum Zeitpunkt des NEOWISE-Besuchs: gerade
  Verbindung zwischen den zwei Gaia-Besuchen davor und danach. Der NEOWISE-
  Besuch vom Juli 2014 liegt 50 Tage VOR dem ersten Gaia-Besuch; fuer ihn gibt
  es kein G. Er wird einmal weggelassen und einmal mit dem ersten Gaia-Besuch
  gerechnet (das unterstellt, dass der Stern in den 50 Tagen gleich hell blieb).

Aufruf im Ordner code:  python kandidat13_farben.py
Eingabe: ../ergebnisse/begleiter_kandidat13.csv, ../ergebnisse/neowise_begleiter13.csv
Ausgabe: ../ergebnisse/kandidat13_farben.log, ../ergebnisse/kandidat13_farben.csv
"""
import numpy as np
import pandas as pd

ERG = "../ergebnisse"
ERHOLT = 2200.0                    # wie in begleiter_kandidat13.py
NEO_BEZUG = (2100.0, 5200.0)       # wie in neowise_begleiter13.py


def streu(x):
    x = np.asarray(x, dtype=float)
    x = x[np.isfinite(x)]
    return 1.4826 * np.median(np.abs(x - np.median(x)))


def prozent(mmag):
    """Tausendstel Groessenklassen (positiv = dunkler) in Prozent weniger Licht."""
    return 100.0 * (1.0 - 10 ** (-0.4 * np.asarray(mmag, dtype=float) / 1000.0))


def gerade(y, x, fehler_y):
    """Steigung einer Geraden durch den Ursprung, y = k x, mit gleichem Fehler fuer alle y."""
    gut = np.isfinite(x) & np.isfinite(y)
    x, y = x[gut], y[gut]
    return float((x * y).sum() / (x * x).sum()), float(fehler_y / np.sqrt((x * x).sum())), int(gut.sum())


if __name__ == "__main__":
    aus = []

    def sag(text=""):
        print(text, flush=True)
        aus.append(text)

    sag("Nachtraegliche Pruefung, nicht Teil der festgeschriebenen Plaene.")
    sag("Kandidat 13 (HIP 44814): Verdunkelung nach Wellenlaenge")

    # ---------------------------------------------------------------- Gaia
    b = pd.read_csv(f"{ERG}/begleiter_kandidat13.csv")
    spaet, frueh = b[b.zeit >= ERHOLT], b[b.zeit < ERHOLT].copy()
    bezug = {k: float(np.nanmedian(spaet[k])) for k in ("g", "bp", "rp")}
    fehler = {k: streu(spaet[k]) for k in ("g", "bp", "rp")}
    sag()
    sag(f"Gaia: {len(frueh)} Besuche bis Tag {ERHOLT:.0f}, {len(spaet)} danach. Bezugswert (Median danach, gegen den Median aller "
        f"Besuche): G {bezug['g']:+.2f} %, BP {bezug['bp']:+.2f} %, RP {bezug['rp']:+.2f} %; "
        f"Streuung der Besuche danach: G {fehler['g']:.2f} %, BP {fehler['bp']:.2f} %, RP {fehler['rp']:.2f} %")
    for k in ("g", "bp", "rp"):
        frueh["s_" + k] = bezug[k] - frueh[k]
    sag("  Tag      Jahr     Senkung G     BP     RP  (Prozent)")
    for r in frueh.itertuples():
        sag(f"  {r.zeit:7.2f}  {r.jahr:7.2f}   {r.s_g:6.2f} {r.s_bp:6.2f} {r.s_rp:6.2f}")
    g = frueh.s_g.values
    kb, eb, nb = gerade(frueh.s_bp.values, g, fehler["bp"])
    kr, er, nr_ = gerade(frueh.s_rp.values, g, fehler["rp"])
    r_gerade = kb / kr
    r_fehler = r_gerade * np.hypot(eb / kb, er / kr)
    sag(f"Ausgleichsgerade gegen G: BP/G = {kb:.3f} +- {eb:.3f} ({nb} Besuche), RP/G = {kr:.3f} +- {er:.3f} ({nr_} Besuche); "
        f"BP/RP = {r_gerade:.2f} +- {r_fehler:.2f}")
    beide = np.isfinite(frueh.s_bp) & np.isfinite(frueh.s_rp)
    sb, sr = frueh.s_bp[beide].sum(), frueh.s_rp[beide].sum()
    r_summe = sb / sr
    r_summe_fehler = r_summe * np.hypot(fehler["bp"] * np.sqrt(beide.sum()) / sb, fehler["rp"] * np.sqrt(beide.sum()) / sr)
    sag(f"Verhaeltnis der Summen ({int(beide.sum())} Besuche mit beiden Farben): BP/RP = {r_summe:.2f} +- {r_summe_fehler:.2f}")
    # Stichprobenfehler als Gegenprobe: Besuche mit Zuruecklegen neu ziehen
    rng = np.random.default_rng(13)
    zieh = rng.integers(0, len(frueh), (4000, len(frueh)))
    bp_, rp_ = frueh.s_bp.values, frueh.s_rp.values
    rg = []
    for z in zieh:
        ok_b, ok_r = np.isfinite(bp_[z]), np.isfinite(rp_[z])
        a_ = (g[z][ok_b] * bp_[z][ok_b]).sum() / (g[z][ok_b] ** 2).sum()
        b_ = (g[z][ok_r] * rp_[z][ok_r]).sum() / (g[z][ok_r] ** 2).sum()
        rg.append(a_ / b_)
    sag(f"  Gegenprobe (Besuche 4000-mal neu gezogen): BP/RP der Geraden 16. bis 84. Hundertstel {np.percentile(rg, 16):.2f} bis {np.percentile(rg, 84):.2f}")
    erster = frueh.iloc[0]
    sag(f"Erster Besuch allein (Tag {erster.zeit:.2f}, {int(erster.n)} Eintraege): G {erster.s_g:.2f} %, BP {erster.s_bp:.2f} %, RP {erster.s_rp:.2f} %; "
        f"BP/RP = {erster.s_bp / erster.s_rp:.2f}")

    # ------------------------------------------------------------- NEOWISE
    n = pd.read_csv(f"{ERG}/neowise_begleiter13.csv")
    ref = (n.zeit >= NEO_BEZUG[0]) & (n.zeit < NEO_BEZUG[1])
    zeit_g, senk_g = b.zeit.values, bezug["g"] - b.g.values
    n["s_g"] = np.where((n.zeit >= zeit_g.min()) & (n.zeit <= zeit_g.max()), np.interp(n.zeit, zeit_g, senk_g), np.nan)
    zeilen = []
    sag()
    sag(f"NEOWISE: Bezug sind die {int(ref.sum())} Besuche von Tag {NEO_BEZUG[0]:.0f} bis {NEO_BEZUG[1]:.0f}.")
    werte = {}
    for name, spalte in (("Kandidat allein", "k_"), ("Kandidat minus Begleiter", "d_")):
        for kanal in ("w1", "w2"):
            x = n[spalte + kanal]
            n[f"s_{spalte}{kanal}"] = prozent(x - np.median(x[ref]))
            werte[spalte + kanal] = prozent(streu(x[ref]))
    sag(f"  Streuung eines Besuchs im Bezugszeitraum (Prozent): Kandidat W1 {werte['k_w1']:.2f}, W2 {werte['k_w2']:.2f}; "
        f"Kandidat minus Begleiter W1 {werte['d_w1']:.2f}, W2 {werte['d_w2']:.2f}")
    sag("  Tag    Jahr     G (Gaia, gerade verbunden)   Kandidat W1    W2     Kandidat minus Begleiter W1    W2   (Senkung in Prozent)")
    for r in n[n.zeit < ERHOLT + 400].itertuples():
        gtext = f"{r.s_g:6.2f}" if np.isfinite(r.s_g) else "   -- "
        sag(f"  {r.zeit:6.0f} {r.jahr:7.2f}        {gtext}                 {r.s_k_w1:6.2f} {r.s_k_w2:6.2f}                    {r.s_d_w1:6.2f} {r.s_d_w2:6.2f}")
    drei = n.zeit < 1900
    for spalte, name in (("k_", "Kandidat allein"), ("d_", "Kandidat minus Begleiter")):
        for kanal in ("w1", "w2"):
            mittel = n[f"s_{spalte}{kanal}"][drei].mean()
            f_ = werte[spalte + kanal] * np.sqrt(1 / drei.sum() + 1.57 / ref.sum())
            sag(f"{name}, {kanal.upper()}: Mittel der ersten drei Besuche (Januar 2014 bis Januar 2015) {mittel:.2f} +- {f_:.2f} % "
                f"dunkler als im Bezugszeitraum ({mittel / f_:.1f}-facher Fehler)")
            zeilen.append({"groesse": f"senkung_erste_drei_{spalte}{kanal}", "wert": mittel, "fehler": f_, "besuche": int(drei.sum())})
    bgl = prozent(n.b_w2 - np.median(n.b_w2[ref]))
    f_b = prozent(streu(n.b_w2[ref])) * np.sqrt(1 / drei.sum() + 1.57 / ref.sum())
    sag(f"Begleiter allein, W2: Mittel der ersten drei Besuche {bgl[drei].mean():+.2f} +- {f_b:.2f} % (positiv = dunkler)")
    zeilen.append({"groesse": "senkung_erste_drei_begleiter_w2", "wert": bgl[drei].mean(), "fehler": f_b, "besuche": int(drei.sum())})
    for r in n[n.zeit < 1500].itertuples():
        sag(f"Besuch vom Januar 2014 (Tag {r.zeit:.0f}, {zeit_g.min() - r.zeit:.0f} Tage vor dem ersten Gaia-Besuch): Kandidat W1 {r.s_k_w1:.2f} % "
            f"({r.s_k_w1 / werte['k_w1']:.1f}-fache Streuung), W2 {r.s_k_w2:.2f} % ({r.s_k_w2 / werte['k_w2']:.1f}-fache Streuung)")
        zeilen.append({"groesse": "senkung_januar_2014_k_w1", "wert": r.s_k_w1, "fehler": werte["k_w1"], "besuche": 1})
        zeilen.append({"groesse": "senkung_januar_2014_k_w2", "wert": r.s_k_w2, "fehler": werte["k_w2"], "besuche": 1})
    r_ = np.corrcoef(n.k_w1[ref], n.k_w2[ref])[0, 1]
    sag(f"Gleichlauf von W1 und W2 des Kandidaten im Bezugszeitraum: {r_:+.2f}")

    # Verhaeltnis Infrarot zu G
    sag()
    sag("Verhaeltnis der Senkung im Infraroten zur Senkung in G (Gerade durch den Ursprung):")
    innen = n[(n.zeit < ERHOLT) & np.isfinite(n.s_g)]
    juli = n[(n.zeit > 1600) & (n.zeit < zeit_g.min())]
    assert len(juli) == 1
    mit = pd.concat([juli.assign(s_g=senk_g[0]), innen])
    sag(f"  NEOWISE-Besuche innerhalb der Gaia-Messzeit bis Tag {ERHOLT:.0f}: Tage {', '.join(f'{t:.0f}' for t in innen.zeit)}; "
        f"G dort {', '.join(f'{x:.2f}' for x in innen.s_g)} %")
    sag(f"  dazu der Besuch vom Juli 2014 (Tag {juli.zeit.iloc[0]:.0f}), gerechnet mit dem ersten Gaia-Besuch {zeit_g.min() - juli.zeit.iloc[0]:.0f} Tage spaeter (G {senk_g[0]:.2f} %)")
    for spalte, name in (("k_", "Kandidat allein"), ("d_", "Kandidat minus Begleiter")):
        for kanal in ("w1", "w2"):
            for auswahl, t in (("ohne Juli 2014", innen), ("mit Juli 2014", mit)):
                k_, e_, n_ = gerade(t[f"s_{spalte}{kanal}"].values, t.s_g.values, werte[spalte + kanal])
                sag(f"  {name}, {kanal.upper()}/G, {auswahl} ({n_} Besuche): {k_:.2f} +- {e_:.2f}")
                zeilen.append({"groesse": f"verhaeltnis_{spalte}{kanal}_{'mit' if auswahl.startswith('mit') else 'ohne'}_juli", "wert": k_, "fehler": e_, "besuche": n_})
    zeilen += [{"groesse": "bp_zu_g", "wert": kb, "fehler": eb, "besuche": nb}, {"groesse": "rp_zu_g", "wert": kr, "fehler": er, "besuche": nr_},
               {"groesse": "bp_zu_rp_gerade", "wert": r_gerade, "fehler": r_fehler, "besuche": int(beide.sum())},
               {"groesse": "bp_zu_rp_summen", "wert": r_summe, "fehler": r_summe_fehler, "besuche": int(beide.sum())},
               {"groesse": "senkung_g_erster_besuch", "wert": senk_g[0], "fehler": fehler["g"], "besuche": 1},
               {"groesse": "streuung_g_nach_erholung", "wert": fehler["g"], "fehler": np.nan, "besuche": len(spaet)}]
    pd.DataFrame(zeilen).round(4).to_csv(f"{ERG}/kandidat13_farben.csv", index=False)
    open(f"{ERG}/kandidat13_farben.log", "w", encoding="utf-8").write("\n".join(aus) + "\n")
