"""Die Ereignisbesuche der 13 Kandidaten: beide Teleskope einzeln, und was die
Nachbarsterne in denselben Durchgaengen zeigen.

NACHTRAEGLICH (nach den eigentlichen Laeufen, fuer das Paper, 19. Dezember
2026). Nicht Teil der festgeschriebenen Plaene.

Zwei Fragen, beide zur Einordnung der Kandidaten:

1. Gaia hat zwei Teleskope; bei einem Besuch laeuft ein Stern meist durch
   beide, ueber verschiedene Detektoren. Hier wird fuer jeden Ereignisbesuch
   jedes Kandidaten ausgegeben, wie weit der Stern in jedem Teleskop fuer sich
   unter seinem Normalwert liegt. zeit_teleskope.py hat gezeigt, dass
   Uebereinstimmung der Teleskope einen Messfehler nicht ausschliesst; die
   Angabe ist trotzdem Teil der Beschreibung.

2. Die Nachbar-Kontrolle (Zusatz A, nachbarn.py) hat fuer jedes Ereignis
   festgehalten, um wie viel die Stichprobensterne, die im selben Durchgang
   gemessen wurden, im Mittel abweichen (Spalten nachbar_rel und nachbar_sigma
   in zusatz2_ereignisse.csv; positiv = in dieselbe Richtung wie das Ereignis).
   Keines der Ereignisse gilt nach der festgeschriebenen Regel als 'gemeinsam'.
   Hier wird zusaetzlich das Mittel ueber alle Ereignisse gebildet, weil ein
   kleiner gemeinsamer Anteil, der bei jedem einzelnen Ereignis unter der
   Schwelle bleibt, in der Summe sichtbar werden kann.

3. Gegenprobe zu Punkt 2: Fuer jeden Kandidaten mit Vergleichsmessungen
   werden dieselben Nachbarn in allen uebrigen Durchgaengen des Kandidaten
   (ausserhalb des Ereignisses) ausgewertet. Daraus ergibt sich, wie stark
   das Mittel der Nachbarn schwankt, wenn nichts Besonderes vorliegt. Aus
   diesen Messungen wird 100.000-mal eine Stichprobe von der Groesse der
   Ereignis-Messungen gezogen (je Kandidat so viele, wie sein Ereignis hat).

Rechenweg wie in begleiter_kandidat13.py: Einzelmessungen nach der Regel fuer
Einzelmessungen bereinigt, Besuche wie in der Suche (12 Stunden), Abweichung
vom Median der gueltigen Einzelmessungen des Sterns.

Ergaenzt am 21. Dezember 2026 (Gutachten, Befund G-036): Die Gegenprobe
(Punkt 3) waehlt die Durchgaenge eines Ereignisses mit demselben Zeitfenster
wie der festgeschriebene Lauf (zusatz2_lauf.py: ein halber Tag vor der
mittleren Zeit des ersten bis ein halber Tag nach der mittleren Zeit des
letzten Ereignisbesuchs). Das bleibt so, weil die Gegenprobe den
festgeschriebenen Lauf nachstellt und gegen ihn abgeglichen wird. Ein Besuch
kann aber laenger als einen Tag dauern; beim ersten Besuch von Kandidat 13
laesst das Fenster einen Durchgang aus. Wo die Auswahl nach der Zugehoerigkeit
zu den Besuchen (ereignisbesuche.py) andere Durchgaenge ergibt, wird das
Ergebnis mit dieser Auswahl zusaetzlich ausgegeben.

Aufruf im Ordner code:  python kandidaten_durchgaenge.py
Ausgabe: ../ergebnisse/kandidaten_durchgaenge.log und kandidaten_durchgaenge.csv
(eine Zeile je Ereignisbesuch), kandidaten_nachbarn.csv (Mittel der Nachbarn
je Gruppe von Ereignissen) und kandidaten_nachbarn_gegenprobe.csv
"""
import numpy as np
import pandas as pd
import nachbarn
import suche
import trefferquote as tq
from begleiter_kandidat13 import einzeln
import ereignisbesuche as eb

ERG = "../ergebnisse"


def gemeinsames_mittel(e):
    """Mittel der Nachbar-Abweichung ueber mehrere Ereignisse, gewichtet mit der
    Zahl der Vergleichsmessungen, und die zugehoerige Auffaelligkeit (Summe der
    einzelnen Abweichungen in Einheiten der ueblichen Schwankung, geteilt durch
    die Wurzel ihrer Anzahl)."""
    e = e[e.nachbar_n > 0]
    n = e.nachbar_n.sum()
    if n == 0:
        return 0, 0, np.nan, np.nan
    mittel = float((e.nachbar_n * e.nachbar_rel).sum() / n)
    z = float((e.nachbar_sigma * np.sqrt(e.nachbar_n)).sum() / np.sqrt(n))
    return len(e), int(n), mittel, z


def messungen(D, k):
    """Bereinigte Einzelmessungen des Sterns mit der laufenden Nummer k: Zeit,
    Abweichung vom Median (rel) und dieselbe in Einheiten der ueblichen
    Schwankung (z), wie nachbarn.einzelmessungen()."""
    t, gf, bf, rf, g0, bp0, rp0 = tq.stern(k)
    g, _, _ = tq.bereinige_schnell(gf, bf, rf, g0, bp0, rp0)
    da = np.isfinite(g) & np.isfinite(t)
    if da.sum() < 10:
        return None
    rel = g[da] / np.median(g[da]) - 1.0
    streu = 1.4826 * np.median(np.abs(rel))
    if not streu > 0:
        return None
    return pd.DataFrame({"zeit": t[da], "rel": rel, "z": rel / streu})


def gegenprobe(haupt, kand, sag, zuege=100_000):
    """Punkt 3: dieselben Nachbarn in den Durchgaengen ausserhalb des Ereignisses."""
    D = tq.lade()
    ids = np.asarray(D["ids"])
    brauchbar = D["sterne"].brauchbar.fillna(False).astype(bool).values
    nummer_von = {int(s): i for i, s in enumerate(ids)}
    stich = pd.read_csv("../daten/stichprobe_dr4.csv")
    p = nachbarn.paare(stich)
    partner = pd.concat([p.rename(columns={"a": "x", "b": "y"}), p.rename(columns={"b": "x", "a": "y"})])
    rng = np.random.default_rng(20261219)
    drin_z, drin_rel, sonst_z, sonst_rel = [], [], [], []
    sag("   Nr.  Nachbarn  im Ereignis: n  Mittel   Auffaelligkeit   ausserhalb: n   Mittel   Streuung von z")
    for nr, e in enumerate(haupt.itertuples(), start=1):
        r = kand[kand.source_id == e.source_id].iloc[0]
        if r.nachbar_n == 0:
            continue
        ich = messungen(D, nummer_von[int(e.source_id)])
        im_ereignis = ich.zeit[(ich.zeit >= e.beginn - 0.5) & (ich.zeit <= e.ende + 0.5)].values
        ausserhalb = ich.zeit[(ich.zeit < e.beginn - 0.5) | (ich.zeit > e.ende + 0.5)].values
        nach_besuch = ich.zeit[eb.dazu(ich.zeit.values, eb.spannen(D, e.source_id, e.beginn, e.ende))].values
        teile = []
        for y in partner.y[partner.x == e.source_id]:
            k = nummer_von.get(int(y))
            if k is None or not brauchbar[k]:
                continue
            m = messungen(D, k)
            if m is not None:
                teile.append(m)
        m = pd.concat(teile, ignore_index=True)

        def nah(zeiten):
            j = np.clip(np.searchsorted(zeiten, m.zeit.values), 1, max(len(zeiten) - 1, 1))
            zeiten = np.r_[zeiten, np.inf] if len(zeiten) == 1 else zeiten
            d = np.minimum(np.abs(m.zeit.values - zeiten[j - 1]), np.abs(m.zeit.values - zeiten[j]))
            return d * 86400 < nachbarn.GLEICHZEITIG

        a, b = m[nah(np.sort(im_ereignis))], m[nah(np.sort(ausserhalb))]
        # Abgleich mit dem eigentlichen Lauf (zusatz2_ereignisse.csv)
        assert len(a) == r.nachbar_n, (nr, len(a), r.nachbar_n)
        assert abs(-a.rel.mean() - r.nachbar_rel) < 1e-6 and abs(-a.z.sum() / np.sqrt(len(a)) - r.nachbar_sigma) < 1e-4
        sag(f"   {nr:>2}  {len(teile):>8}  {len(a):>14}  {-100 * a.rel.mean():+6.2f}   {-a.z.sum() / np.sqrt(len(a)):+8.1f}"
            f"   {len(b):>14}   {-100 * b.rel.mean():+6.3f}   {b.z.std():6.2f}")
        if len(nach_besuch) != len(im_ereignis):
            a2 = m[nah(np.sort(nach_besuch))]
            sag(f"       mit den Durchgaengen nach Besuchszugehoerigkeit ({len(nach_besuch)} statt {len(im_ereignis)} des Kandidaten): "
                f"{len(a2)} Vergleichsmessungen, Mittel {-100 * a2.rel.mean():+.2f} %, Auffaelligkeit {-a2.z.sum() / np.sqrt(len(a2)):+.1f}")
        drin_z.append(-a.z.values); drin_rel.append(-a.rel.values)
        sonst_z.append(-b.z.values); sonst_rel.append(-b.rel.values)
    n = sum(len(x) for x in drin_z)
    beob_z = sum(x.sum() for x in drin_z) / np.sqrt(n)
    beob_rel = sum(x.sum() for x in drin_rel) / n
    zz, rr = np.zeros(zuege), np.zeros(zuege)
    for dz, sz, sr in zip(drin_z, sonst_z, sonst_rel):
        wahl = rng.integers(0, len(sz), size=(zuege, len(dz)))
        zz += sz[wahl].sum(axis=1)
        rr += sr[wahl].sum(axis=1)
    zz, rr = zz / np.sqrt(n), rr / n
    alle_z = np.concatenate(sonst_z)
    sag(f"   Ausserhalb der Ereignisse: {len(alle_z)} Vergleichsmessungen; Mittel von z {alle_z.mean():+.3f}, "
        f"Streuung {alle_z.std():.2f}, Anteil ueber 3: {100 * (np.abs(alle_z) > 3).mean():.1f} Prozent")
    sag(f"   Beobachtet in den Ereignissen: {n} Vergleichsmessungen, Auffaelligkeit {beob_z:+.2f}, Mittel {100 * beob_rel:+.3f} Prozent")
    sag(f"   Gezogene Stichproben gleicher Groesse: Auffaelligkeit Mittel {zz.mean():+.2f}, Streuung {zz.std():.2f}; "
        f"Anteil mit mindestens der beobachteten Auffaelligkeit: {(zz >= beob_z).mean():.5f}; "
        f"Mittel der Nachbarn {100 * rr.mean():+.3f} +- {100 * rr.std():.3f} Prozent; "
        f"Anteil mit mindestens dem beobachteten Mittel: {(rr >= beob_rel).mean():.5f}")
    return {"messungen": n, "auffaelligkeit": beob_z, "mittel_prozent": 100 * beob_rel,
            "zufall_streuung": float(zz.std()), "p_auffaelligkeit": float((zz >= beob_z).mean()),
            "zufall_mittel_fehler": 100 * float(rr.std()), "p_mittel": float((rr >= beob_rel).mean()),
            "vorzeichen_positiv": int(sum((x.mean() > 0) for x in drin_rel)), "kandidaten": len(drin_rel)}


def main():
    aus = []

    def sag(text=""):
        print(text, flush=True)
        aus.append(text)

    sag("Nachtraegliche Pruefung, nicht Teil der festgeschriebenen Plaene.")
    k = pd.read_csv(f"{ERG}/kandidaten_verdunkelungen.csv")
    k = k[k.bleibt_nach_1_bis_4].sort_values("ausschlag")
    bedecker = 6162611426413334400            # laut TESS ein Bedeckungsstern, kein Kandidat
    k = k[k.source_id != bedecker]
    haupt = k.groupby("source_id", sort=False).tail(1).reset_index(drop=True)   # tiefstes Ereignis je Stern
    assert len(haupt) == 13
    a = pd.read_pickle(tq.SPEICHER)

    sag("\n1. Ereignisbesuche der 13 Kandidaten nach Teleskop (Abweichung in G vom Normalwert, Prozent; Median der Durchgaenge)")
    sag("   Nr.  Tag       Teleskop 0: n  Median    Teleskop 1: n  Median    Unterschied")
    zeilen = []
    for nr, e in enumerate(haupt.itertuples(), start=1):
        m = einzeln(a, e.source_id)
        m = m[np.isfinite(m.g)].reset_index(drop=True)
        gruppe = np.concatenate([[0], np.cumsum(np.diff(m.zeit.values) > suche.PAAR_STUNDEN / 24.0)])
        for _, b in m.assign(gruppe=gruppe).groupby("gruppe"):
            if not (e.beginn - 0.01 <= b.zeit.mean() <= e.ende + 0.01):
                continue
            z = {"nr": nr, "source_id": e.source_id, "zeit": float(b.zeit.mean()), "g": float(b.g.median())}
            for t in (0, 1):
                x = b[b.teleskop == t]
                z[f"n{t}"] = len(x)
                z[f"g{t}"] = float(x.g.median()) if len(x) else np.nan
            z["unterschied"] = abs(z["g0"] - z["g1"]) if z["n0"] and z["n1"] else np.nan
            zeilen.append(z)
            sag(f"   {nr:>2}  {z['zeit']:8.2f}   {z['n0']:>10}  {z['g0']:+6.2f}   {z['n1']:>10}  {z['g1']:+6.2f}   {z['unterschied']:8.2f}")
    t = pd.DataFrame(zeilen)
    t.to_csv(f"{ERG}/kandidaten_durchgaenge.csv", index=False)
    beide = t[t.unterschied.notna()]
    sag(f"   Ereignisbesuche: {len(t)}; mit gueltigen Messungen aus beiden Teleskopen: {len(beide)} "
        f"(bei {beide.nr.nunique()} der 13 Kandidaten); Unterschied der Teleskope: Median {beide.unterschied.median():.2f}, "
        f"groesster {beide.unterschied.max():.2f} Prozentpunkte (Kandidat {int(beide.nr[beide.unterschied.idxmax()])})")
    for nr in (9, 10):
        x = beide[beide.nr == nr]
        sag(f"   Kandidat {nr}: " + "; ".join(f"Tag {r.zeit:.1f}: {r.g0:+.2f} und {r.g1:+.2f}" for r in x.itertuples())
            + f"; groesster Unterschied {x.unterschied.max():.2f}")

    sag("\n2. Nachbarsterne in den Durchgaengen der Ereignisse (positiv = Nachbarn weichen in dieselbe Richtung ab)")
    ev = pd.read_csv(f"{ERG}/zusatz2_ereignisse.csv")
    gruppen = []
    kand = ev[ev.source_id.isin(haupt.source_id) & (ev.richtung == -1)]
    kand = kand.merge(haupt[["source_id", "beginn"]], on=["source_id", "beginn"])
    assert len(kand) == 13
    frueh = lambda x: ((x.beginn >= 1660) & (x.beginn < 1740)) | ((x.beginn >= 1880) & (x.beginn < 2000))
    dunkel, hell = ev[ev.richtung == -1], ev[ev.richtung == 1]
    for name, e in (("die 13 Kandidaten", kand),
                    ("alle Verdunkelungen in G", dunkel),
                    ("Verdunkelungen in G, Beginn vor den ersten zwei Enteisungen", dunkel[frueh(dunkel)]),
                    ("Verdunkelungen in G, uebrige Zeit", dunkel[~frueh(dunkel)]),
                    ("Verdunkelungen, in drei Farben bestaetigt", dunkel[dunkel.drei_farben == "ja"]),
                    ("Verdunkelungen, nicht bestaetigt", dunkel[dunkel.drei_farben == "nein"]),
                    ("alle Aufhellungen in G", hell)):
        ne, n, mittel, z = gemeinsames_mittel(e)
        staerke = float(e[e.nachbar_n > 0].ausschlag.median()) if ne else np.nan
        sag(f"   {name}: {len(e)} Ereignisse, davon pruefbar {ne} mit {n} Vergleichsmessungen; "
            f"Nachbarn im Mittel {100 * mittel:+.2f} Prozent ({z:+.1f}-fache uebliche Schwankung); "
            f"mittlere Tiefe der pruefbaren Ereignisse {100 * staerke:.1f} Prozent")
        gruppen.append({"gruppe": name, "ereignisse": len(e), "pruefbar": ne, "messungen": n,
                        "nachbarn_prozent": 100 * mittel, "sigma": z, "tiefe_prozent": 100 * staerke})
    pd.DataFrame(gruppen).to_csv(f"{ERG}/kandidaten_nachbarn.csv", index=False)
    sag("   Einzeln (Kandidaten in der Reihenfolge der Tiefe):")
    for nr, e in enumerate(haupt.itertuples(), start=1):
        r = kand[kand.source_id == e.source_id].iloc[0]
        if r.nachbar_n > 0:
            sag(f"   Kandidat {nr:>2}: {int(r.nachbar_n):>2} Vergleichsmessungen, Nachbarn {100 * r.nachbar_rel:+.2f} Prozent "
                f"({r.nachbar_sigma:+.1f}), Tiefe des Ereignisses {100 * r.ausschlag:.1f} Prozent")
        else:
            sag(f"   Kandidat {nr:>2}: nicht pruefbar")
    sag("\n3. Gegenprobe: dieselben Nachbarn in den uebrigen Durchgaengen der Kandidaten (Vorzeichen wie oben)")
    g = gegenprobe(haupt, kand, sag)
    sag(f"   Kandidaten, deren Nachbarn im Ereignis im Mittel zu dunkel sind: {g['vorzeichen_positiv']} von {g['kandidaten']}")
    pd.DataFrame([g]).to_csv(f"{ERG}/kandidaten_nachbarn_gegenprobe.csv", index=False)
    with open(f"{ERG}/kandidaten_durchgaenge.log", "w") as f:
        f.write("\n".join(aus) + "\n")


if __name__ == "__main__":
    main()
