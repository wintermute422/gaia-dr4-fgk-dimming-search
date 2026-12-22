"""NACHTRAEGLICH (post hoc): Wann sind einzelne Besuche zu dunkel? Mit den Definitionen des Papers.

Anlass: Gutachten vom 21. Dezember 2026, Befunde G-013, G-020 und G-028.

Der erste Entwurf des Papers stuetzte seine Aussage ueber die fruehen
Zeitraeume (vor der ersten und der zweiten Dekontamination der Spiegel) auf
code/zeit_pruefung.py. Das Programm benutzt eine eigene Abgrenzung: je Stern
und halbem Tag ein Besuch, Normalwert aus den Durchgaengen, Sterne mit
mindestens 30 Durchgaengen und einer Durchgangs-Streuung unter 1 %. Das Paper
definiert Besuche und brauchbare Sterne anders (Abschnitt 2.4). Dieses
Programm rechnet dieselben Fragen mit den Besuchen und den brauchbaren Sternen
des Papers, also mit der festgeschriebenen Kette (Regel fuer Einzelmessungen,
Besuche als Ketten von hoechstens 12 Stunden, mindestens 30 Besuche,
Schwankung der Besuche hoechstens 2 %).

Teile:
  1. Rate der Besuche, die mehr als 2 % unter (ueber) dem Normalwert ihres
     Sterns liegen, in den Abschnitten des Papers und in feineren Abschnitten.
  2. Randeffekt: dieselbe Rate nach der Nummer des Besuchs vom Anfang und vom
     Ende der Messreihe. Der Normalwert ist der Median aller Besuche; bei
     einem langsam veraenderlichen Stern liegen die Besuche an den Enden der
     Reihe deshalb haeufiger weit vom Normalwert.
  3. Doppel-Detektionen: dieselbe Rate getrennt fuer Besuche mit und ohne
     Paar-Eintraege (zwei Eintraege im Abstand unter 5 Sekunden).
  4. Zeitfenster der Kandidaten 9 und 10 (Tage 1714,5 bis 1718,5 und 1748,5
     bis 1753,0): wie viele brauchbare Sterne sind in beiden Fenstern zu
     dunkel, und wie viele waeren zu erwarten?
  5. Fuenf-Tage-Abschnitte um die Tage 1953 bis 1959, die ein fremdes Projekt
     vor den Hauptlaeufen als moeglicherweise gestoert genannt hatte
     (Laborbuch vom 17.12.2026).
  6. Zweiter Abschnitt (Tage 1880 bis 1979) vor und nach den weiteren
     Aenderungen an Bord, die die DR4-Dokumentation (Abschnitt 1.3.4) fuer
     das Fruehjahr 2015 nennt: neue Software der Video-Verarbeitungseinheiten
     (24. bis 28. April 2015, Tage 1939 bis 1943), AF1-Parameter (11. und
     20. Mai 2015, Tage 1956 und 1965). Ist die Rate schon davor erhoeht,
     koennen diese Aenderungen den Ueberschuss nicht ausgeloest haben.

Die Abschnitte und Fenster wurden gewaehlt, nachdem bekannt war, wo die
Kandidaten liegen. Alle Wahrscheinlichkeiten sind deshalb beschreibend.

Aufruf im Ordner code:  python gutachten_zeit.py > ../ergebnisse/gutachten/zeit.log
Ausgabe: ../ergebnisse/gutachten/zeit_abschnitte.csv, zeit_rand.csv, zeit_fenster.csv, zeit_bord.csv
"""
import numpy as np
import pandas as pd
from scipy.stats import poisson
import trefferquote as tq
import gutachten_gemeinsam as gg

GRENZE = 0.02
ABSCHNITTE_PAPER = [(1660.0, 1740.0), (1880.0, 2000.0)]
FENSTER = [(1714.5, 1718.5), (1748.5, 1753.0)]
ENTEISUNG_1, ENTEISUNG_2 = 1726.0, 1979.0
STUNDEN_NAH = 6.0


def rate(n, gesamt):
    """Rate je 10^4 und ihr Poisson-Fehler."""
    if gesamt == 0:
        return np.nan, np.nan
    return 1e4 * n / gesamt, 1e4 * np.sqrt(n) / gesamt


def zeile(name, maske, B, aus=None):
    n = int(maske.sum())
    d, h = int((B["dunkel"] & maske).sum()), int((B["hell"] & maske).sum())
    rd, fd = rate(d, n)
    rh, fh = rate(h, n)
    print(f"  {name:<46s} Besuche {n:8d}  dunkel {d:5d} = {rd:6.1f} +- {fd:4.1f}   hell {h:5d} = {rh:6.1f} +- {fh:4.1f}  je 10^4")
    if aus is not None:
        aus.append({"abschnitt": name, "besuche": n, "dunkel": d, "dunkel_je_1e4": rd, "dunkel_fehler": fd,
                    "hell": h, "hell_je_1e4": rh, "hell_fehler": fh})
    return n, d, h


if __name__ == "__main__":
    print("NACHTRAEGLICH (post hoc), Anlass: Gutachten vom 21.12.2026 (G-013, G-020, G-028). Aendert nichts an der festgeschriebenen Suche.")
    S = gg.sterne()
    D = gg.lade()
    brauchbar = S[S.brauchbar]
    stern, zeit, rel, vorn, hinten, zahl, nur_paare, mit_paar, streu = ([] for _ in range(9))
    for i, sid in enumerate(brauchbar.source_id.values):
        k = D["platz"][int(sid)]
        tab = gg.tabelle(k)
        z, g = tab["z"], tab["g"]
        n = len(z)
        nr, gr, _, _ = gg.besuchsnummern(k)
        assert nr.max() + 1 == n, (sid, nr.max() + 1, n)
        paar = gg.paar_eintraege(tq.stern(k)[0])
        drin = nr >= 0
        alle = np.bincount(nr[drin], minlength=n)
        paare = np.bincount(nr[drin & paar], minlength=n)
        stern.append(np.full(n, i))
        zeit.append(z)
        rel.append(g)
        vorn.append(np.arange(n))
        hinten.append(np.arange(n)[::-1])
        zahl.append(np.full(n, n))
        nur_paare.append(paare == alle)
        mit_paar.append(paare > 0)
        streu.append(np.full(n, tab["streu"]["g"]))
    B = {"stern": np.concatenate(stern), "z": np.concatenate(zeit), "rel": np.concatenate(rel), "vorn": np.concatenate(vorn),
         "hinten": np.concatenate(hinten), "zahl": np.concatenate(zahl), "nur_paare": np.concatenate(nur_paare),
         "mit_paar": np.concatenate(mit_paar), "streu": np.concatenate(streu)}
    B["dunkel"] = B["rel"] < 1 - GRENZE
    B["hell"] = B["rel"] > 1 + GRENZE
    z = B["z"]
    N = len(z)
    ids = brauchbar.source_id.values
    print(f"brauchbare Sterne {len(ids)}, Besuche {N}; mehr als 2 % zu dunkel {1e4 * B['dunkel'].mean():.1f} je 10^4, mehr als 2 % zu hell {1e4 * B['hell'].mean():.1f} je 10^4")

    # ------------------------------------------------------------------ 1. Abschnitte
    print("\n1. Abschnitte des Papers (Tage 1660 bis 1740 und 1880 bis 2000) gegen die uebrige Zeit")
    aus = []
    im = np.zeros(N, bool)
    for a, b in ABSCHNITTE_PAPER:
        im |= (z >= a) & (z < b)
    n1, d1, h1 = zeile("Abschnitte des Papers", im, B, aus)
    n0, d0, h0 = zeile("uebrige Zeit", ~im, B, aus)
    print(f"  Anteil der Besuche in den Abschnitten: {100 * n1 / N:.1f} %; Verhaeltnis der Raten zu dunkler Besuche {(d1 / n1) / (d0 / n0):.2f}; "
          f"zusaetzlich zu dunkel: {1e4 * (d1 / n1 - d0 / n0):.1f} je 10^4 (= {100 * (d1 / n1 - d0 / n0):.2f} % der Besuche dort); "
          f"zu hell: Verhaeltnis {(h1 / n1) / (h0 / n0):.2f}")
    print(f"  Zum Vergleich die engere Auswahl von zeit_pruefung.py (Entwurf vom 19.12.): 78,4 gegen 38,8 je 10^4, Verhaeltnis 2,02, zusaetzlich 39,6 je 10^4")
    print("  feinere Abschnitte:")
    grob = [(1660, 1726), (1726, 1740), (1740, 1880), (1880, 1979), (1979, 2000), (2000, 2010), (2010, 2040), (2040, 2100),
            (2100, 3400), (3400, 3550), (3550, 3700)]
    for a, b in grob:
        m = (z >= a) & (z < b)
        if m.sum() == 0:
            print(f"  Tage {a} bis {b}: keine Besuche")
            continue
        zeile(f"Tage {a} bis {b}", m, B, aus)
    spaet = (z >= 2100) & (z < 3400)
    nach1 = (z >= 1740) & (z < 1880)
    print(f"  Nach der ersten Dekontamination (Tage 1740 bis 1880) liegt die Rate beim {(B['dunkel'] & nach1).sum() / nach1.sum() / ((B['dunkel'] & spaet).sum() / spaet.sum()):.2f}-Fachen "
          f"der Rate der Tage 2100 bis 3400")
    m = (z >= ENTEISUNG_2) & (z < 2000)
    print(f"  Zwischen der zweiten Dekontamination (Tag 1979) und Tag 2000: erster Besuch am Tag {z[m].min():.1f}, {int(m.sum())} Besuche, "
          f"{int((B['dunkel'] & m).sum())} zu dunkel; erwartet nach der Rate der Tage 2100 bis 3400: {m.sum() * (B['dunkel'] & spaet).sum() / spaet.sum():.1f}")

    # ------------------------------------------------------------------ 2. Randeffekt
    print("\n2. Randeffekt des Medians: Rate nach der Nummer des Besuchs")
    rand = []
    for name, feld, bereiche in (("vom Anfang", "vorn", [(0, 0), (1, 1), (2, 3), (4, 7), (8, 14)]), ("vom Ende", "hinten", [(0, 0), (1, 1), (2, 3), (4, 7), (8, 14)])):
        for a, b in bereiche:
            zeile(f"Besuch {a + 1} bis {b + 1} {name}", (B[feld] >= a) & (B[feld] <= b), B, rand)
    innen = (B["vorn"] >= 15) & (B["hinten"] >= 15)
    ni, di, hi = zeile("innere Besuche (ab dem 16. von beiden Enden)", innen, B, rand)
    erst, letzt = B["vorn"] == 0, B["hinten"] == 0
    print(f"  erster Besuch gegen innere: zu dunkel {(B['dunkel'] & erst).sum() / erst.sum() / (di / ni):.2f}-fach, zu hell {(B['hell'] & erst).sum() / erst.sum() / (hi / ni):.2f}-fach; "
          f"letzter Besuch gegen innere: zu dunkel {(B['dunkel'] & letzt).sum() / letzt.sum() / (di / ni):.2f}-fach, zu hell {(B['hell'] & letzt).sum() / letzt.sum() / (hi / ni):.2f}-fach")
    zeile("erster Besuch vor Tag 1726", erst & (z < ENTEISUNG_1), B, rand)
    zeile("erster Besuch ab Tag 1740", erst & (z >= 1740), B, rand)
    frueh = z < ENTEISUNG_1
    print(f"  Besuche vor Tag 1726: {int(frueh.sum())}, davon unter den ersten drei ihres Sterns: {int((frueh & (B['vorn'] <= 2)).sum())} "
          f"(nicht: {int((frueh & (B['vorn'] > 2)).sum())})")
    zweiter = (z >= 1880) & (z < ENTEISUNG_2)
    zeile("Tage 1880 bis 1979, alle Besuche", zweiter, B, rand)
    n5, d5, _ = zeile("Tage 1880 bis 1979, ab dem 5. Besuch", zweiter & (B["vorn"] >= 4), B, rand)
    print(f"  Tage 1880 bis 1979 ab dem 5. Besuch gegen innere Besuche: {(d5 / n5) / (di / ni):.2f}-fach; "
          f"kleinste Nummer eines Besuchs in diesem Abschnitt: {int(B['vorn'][zweiter].min()) + 1}, Median {int(np.median(B['vorn'][zweiter])) + 1}")
    hf, hs = (B["hell"] & frueh).sum() / frueh.sum(), (B["hell"] & spaet).sum() / spaet.sum()
    print(f"  zu helle Besuche vor Tag 1726 gegen die Tage 2100 bis 3400: {1e4 * hf:.1f} gegen {1e4 * hs:.1f} je 10^4 ({hf / hs:.2f}-fach)")

    # ------------------------------------------------------------------ 3. Doppel-Detektionen
    print("\n3. Rate getrennt nach Besuchen mit und ohne Paar-Eintraege (Doppel-Detektionen)")
    for name, m in (("Abschnitte des Papers", im), ("uebrige Zeit", ~im)):
        zeile(f"{name}, Besuch ohne Paar-Eintrag", m & ~B["mit_paar"], B, aus)
        zeile(f"{name}, Besuch mit Paar-Eintrag", m & B["mit_paar"], B, aus)
        zeile(f"{name}, Besuch nur aus Paar-Eintraegen", m & B["nur_paare"], B, aus)
    for a, b in ((1880, 1979), (2000, 2010), (2010, 2040)):
        m = (z >= a) & (z < b)
        print(f"  Tage {a} bis {b}: Anteil der Besuche mit Paar-Eintrag {100 * (B['mit_paar'] & m).sum() / m.sum():.1f} %, zu dunkel {1e4 * (B['dunkel'] & m).sum() / m.sum():.1f} je 10^4")
    pd.DataFrame(aus).to_csv(gg.ZIEL + "/zeit_abschnitte.csv", index=False)
    pd.DataFrame(rand).to_csv(gg.ZIEL + "/zeit_rand.csv", index=False)

    # ------------------------------------------------------------------ 4. Zeitfenster der Kandidaten 9 und 10
    print("\n4. Die beiden Zeitfenster der Kandidaten 9 und 10 (Tage 1714,5 bis 1718,5 und 1748,5 bis 1753,0)")
    grenzen = np.concatenate([[0], np.cumsum(np.bincount(B["stern"], minlength=len(ids)))])
    in1 = (z >= FENSTER[0][0]) & (z < FENSTER[0][1])
    in2 = (z >= FENSTER[1][0]) & (z < FENSTER[1][1])
    fenster, erwartung, mehrere = [], 0.0, 0
    paare_spaeter = paare_spaeter_dunkel = 0
    for i in range(len(ids)):
        a, b = grenzen[i], grenzen[i + 1]
        w1, w2 = np.where(in1[a:b])[0], np.where(in2[a:b])[0]
        if len(w1) == 0 or len(w2) == 0:
            continue
        mehrere += (len(w1) > 1) or (len(w2) > 1)
        j1, j2 = w1[0], w2[0]
        r, t = B["rel"][a:b], z[a:b]
        dk = r < 1 - GRENZE
        rest = np.ones(b - a, bool)
        rest[[j1, j2]] = False
        f = dk[rest].mean()
        erwartung += f * f
        sp = np.arange(j2 + 1, b - a - 1)                 # spaetere aufeinanderfolgende Besuchspaare
        paare_spaeter += len(sp)
        paare_spaeter_dunkel += int((dk[sp] & dk[sp + 1]).sum())
        fenster.append({"source_id": int(ids[i]), "g_mag": brauchbar.phot_g_mean_mag.values[i], "erster_besuch_in_fenster_1": bool(j1 == 0),
                        "erste_beiden_besuche": bool(j1 == 0 and j2 == 1),
                        "tag_1": t[j1], "abweichung_1_prozent": 100 * (r[j1] - 1), "tag_2": t[j2], "abweichung_2_prozent": 100 * (r[j2] - 1),
                        "streu_prozent": 100 * B["streu"][a], "uebrige_besuche": int(rest.sum()), "uebrige_zu_dunkel": int(dk[rest].sum()),
                        "kandidat": gg.NUMMER.get(int(ids[i]), 0)})
    F = pd.DataFrame(fenster)
    F["beide_dunkel"] = (F.abweichung_1_prozent < -100 * GRENZE) & (F.abweichung_2_prozent < -100 * GRENZE)
    F.to_csv(gg.ZIEL + "/zeit_fenster.csv", index=False)
    beide = F[F.beide_dunkel]
    print(f"  brauchbare Sterne mit einem Besuch in beiden Fenstern: {len(F)} (mehr als ein Besuch in einem Fenster: {mehrere}); "
          f"der Besuch im ersten Fenster ist der erste der Messreihe bei {int(F.erster_besuch_in_fenster_1.sum())}")
    for nr, sp in ((1, "abweichung_1_prozent"), (2, "abweichung_2_prozent")):
        print(f"    Fenster {nr}: Median der Abweichung {F[sp].median():+.3f} %; mehr als 2 % zu dunkel {100 * (F[sp] < -2).mean():.1f} %, mehr als 2 % zu hell {100 * (F[sp] > 2).mean():.1f} %")
    print(f"  in beiden Fenstern mehr als 2 % zu dunkel: {len(beide)} Sterne")
    for r in beide.sort_values("abweichung_1_prozent").itertuples():
        print(f"     {r.source_id}  G {r.g_mag:5.2f}  Tag {r.tag_1:.2f}: {r.abweichung_1_prozent:+.2f} %   Tag {r.tag_2:.2f}: {r.abweichung_2_prozent:+.2f} %   "
              f"sigma_G {r.streu_prozent:.2f} %   uebrige Besuche zu dunkel: {r.uebrige_zu_dunkel} von {r.uebrige_besuche}"
              + (f"   <- Kandidat {r.kandidat}" if r.kandidat else ""))
    k = len(beide)
    print(f"  (1) erwartet, wenn die Besuche eines Sterns unabhaengig sind (Summe der f_i^2 aus den uebrigen Besuchen): {erwartung:.2f}; P(>= {k}) = {poisson.sf(k - 1, erwartung):.1e}")
    e2 = len(F) * paare_spaeter_dunkel / paare_spaeter
    print(f"  (2) dieselben Sterne, spaetere aufeinanderfolgende Besuchspaare: {paare_spaeter_dunkel} von {paare_spaeter} beide zu dunkel "
          f"= {1e4 * paare_spaeter_dunkel / paare_spaeter:.2f} je 10^4; erwartet fuer {len(F)} Paare: {e2:.2f}; P(>= {k}) = {poisson.sf(k - 1, e2):.1e}")
    # erstes, letztes und innere Besuchspaare aller brauchbaren Sterne
    dk = B["dunkel"]
    folge = B["stern"][:-1] == B["stern"][1:]
    paar_dunkel = dk[:-1] & dk[1:] & folge
    erstes = folge & (B["vorn"][:-1] == 0)
    letztes = folge & (B["hinten"][1:] == 0)
    inneres = folge & ~erstes & ~letztes
    print("  (3) alle brauchbaren Sterne: beide Besuche eines aufeinanderfolgenden Paars mehr als 2 % zu dunkel")
    for name, m in (("erstes Paar, erster Besuch vor Tag 1726", erstes & (z[:-1] < ENTEISUNG_1)), ("erstes Paar, erster Besuch ab Tag 1740", erstes & (z[:-1] >= 1740)),
                    ("erstes Paar, alle", erstes), ("letztes Paar", letztes), ("innere Paare", inneres)):
        n, d = int(m.sum()), int((paar_dunkel & m).sum())
        print(f"      {name:<42s} {d:5d} von {n:8d} = {1e4 * d / n:5.2f} +- {1e4 * np.sqrt(d) / n:4.2f} je 10^4")
    r_erst = (paar_dunkel & erstes).sum() / erstes.sum()
    e3 = len(F) * r_erst
    print(f"      erwartet fuer {len(F)} erste Paare nach der Rate aller ersten Paare: {e3:.2f}; P(>= {k}) = {poisson.sf(k - 1, e3):.2f}")
    print(f"      Hinweis: bei {int(F.erste_beiden_besuche.sum())} der {len(F)} Sterne sind die beiden Fensterbesuche der erste und der zweite Besuch der Messreihe "
          f"(bei den sechs Sternen: {int(F[F.beide_dunkel].erste_beiden_besuche.sum())})")
    # gemeinsamer Fehler: Sterne, die in beiden Fenstern innerhalb von sechs Stunden um den Kandidaten gemessen wurden
    for nummer in (9, 10):
        ich = F[F.kandidat == nummer].iloc[0]
        nah = F[(np.abs(F.tag_1 - ich.tag_1) * 24 <= STUNDEN_NAH) & (np.abs(F.tag_2 - ich.tag_2) * 24 <= STUNDEN_NAH) & (F.kandidat != nummer)]
        print(f"  Sterne, die in beiden Fenstern hoechstens {STUNDEN_NAH:.0f} Stunden vor oder nach Kandidat {nummer} gemessen wurden: {len(nah)}; "
              f"Median der Abweichung {nah.abweichung_1_prozent.median():+.3f} % und {nah.abweichung_2_prozent.median():+.3f} %; "
              f"mehr als 2 % zu dunkel: {int((nah.abweichung_1_prozent < -2).sum())} und {int((nah.abweichung_2_prozent < -2).sum())}; "
              f"Kandidat selbst {ich.abweichung_1_prozent:+.2f} % und {ich.abweichung_2_prozent:+.2f} %")

    # ------------------------------------------------------------------ 5. Fuenf-Tage-Abschnitte
    print("\n5. Fuenf-Tage-Abschnitte um die Tage 1953 bis 1959 (Hinweis eines fremden Projekts vor den Hauptlaeufen)")
    for a in range(1940, 1980, 5):
        m = (z >= a) & (z < a + 5)
        if m.sum():
            zeile(f"Tage {a} bis {a + 5}", m, B)
    m = (z >= 1953) & (z < 1959)
    n, d, _ = zeile("Tage 1953 bis 1959", m, B)
    um = ((z >= 1880) & (z < 1953)) | ((z >= 1959) & (z < ENTEISUNG_2))
    nu, du, _ = zeile("Tage 1880 bis 1979 ohne 1953 bis 1959", um, B)
    print(f"  im Fenster erwartet nach der Rate des uebrigen zweiten Abschnitts: {n * du / nu:.1f}, gezaehlt {d}; "
          f"P(>= {d}) = {poisson.sf(d - 1, n * du / nu):.2f}")

    # ------------------------------------------------------------------ 6. Weitere Aenderungen an Bord im zweiten Abschnitt
    print("\n6. Zweiter Abschnitt vor und nach den weiteren Aenderungen an Bord (DR4-Dokumentation, Abschnitt 1.3.4: neue Software der "
          "Video-Verarbeitungseinheiten 24. bis 28. April 2015 = Tage 1939 bis 1943; AF1-Parameter 11. und 20. Mai 2015 = Tage 1956 und 1965)")
    bord = []
    ab5 = B["vorn"] >= 4
    for name, a, b in [("Tage 1880 bis 1939 (vor der neuen Software)", 1880.0, 1939.0),
                       ("Tage 1943 bis 1979 (nach der neuen Software)", 1943.0, ENTEISUNG_2),
                       ("Tage 1965 bis 1979 (nach der zweiten AF1-Aenderung)", 1965.0, ENTEISUNG_2)]:
        m = (z >= a) & (z < b)
        zeile(name, m, B, bord)
        zeile(name + ", ab 5. Besuch", m & ab5, B, bord)
    nv, dv = bord[1]["besuche"], bord[1]["dunkel"]
    print(f"  vor der neuen Software, ab dem 5. Besuch, gegen innere Besuche ({1e4 * di / ni:.1f} je 10^4): {dv / nv / (di / ni):.2f}-fach; "
          f"Zahl bei der Rate der inneren Besuche: {nv * di / ni:.1f}, gezaehlt {dv}, P(>= {dv}) = {poisson.sf(dv - 1, nv * di / ni):.1e}")
    pd.DataFrame(bord).to_csv(gg.ZIEL + "/zeit_bord.csv", index=False)
