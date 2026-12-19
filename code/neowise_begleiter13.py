"""NEOWISE-Zeitreihen von Kandidat 13 und seinem Begleiter im Vergleich.

NACHTRAEGLICH (fuer das Paper, 19. Dezember 2026). Nicht Teil der
festgeschriebenen Plaene.

neowise_kandidaten.py zeigt Kandidat 13 (HIP 44814) in den ersten NEOWISE-
Besuchen 2014 um 0,02 bis 0,03 Groessenklassen dunkler als spaeter, in beiden
Kanaelen. Der Stern ist fuer WISE etwas zu hell (W1 = 7,7; ab 8,0 beginnt die
Ueberbelichtung), und in 10,6 Bogensekunden steht sein etwas hellerer
Begleiter (HIP 44817); das Bild von WISE ist 6 Bogensekunden breit. Beides
kann die Messung verfaelschen. Gegenprobe: dieselbe Auswertung (pruefpaket.py,
unveraendert) fuer den Begleiter. Zeigt er dasselbe, ist es ein Messeffekt;
zeigt er das Gegenteil, verschiebt die Bildzerlegung Licht zwischen beiden;
zeigt er nichts, spricht das fuer eine echte Aenderung des Kandidaten.

Aufruf im Ordner code:  python neowise_begleiter13.py
Ausgabe: ../ergebnisse/neowise_begleiter13.log,
../ergebnisse/neowise/besuche_<source_id des Begleiters>.csv
"""
import numpy as np
import pandas as pd
import pruefpaket as pp

ERG = "../ergebnisse"
KANDIDAT = 5296896240321814144
BEGLEITER = 5296896205962076416

if __name__ == "__main__":
    k = pd.read_csv(f"{ERG}/neowise/besuche_{KANDIDAT}.csv")
    b, hinweis = pp.neowise(BEGLEITER)
    b.to_csv(f"{ERG}/neowise/besuche_{BEGLEITER}.csv", index=False)
    aus = ["Nachtraegliche Pruefung, nicht Teil der festgeschriebenen Plaene.",
           f"Kandidat 13: {len(k)} Besuche, W1 Median {k.w1.median():.3f}, W2 Median {k.w2.median():.3f}",
           f"Begleiter:   {len(b)} Besuche, W1 Median {b.w1.median():.3f}, W2 Median {b.w2.median():.3f}; Hinweise: {'; '.join(hinweis)}",
           "Abweichung vom Median in Tausendstel Groessenklassen (positiv = dunkler), mit Fehler des Besuchs:",
           "  Tag     Jahr      Kandidat W1        W2            Begleiter W1        W2         Differenz W1   W2"]
    j = np.array([np.argmin(np.abs(b.zeit.values - t)) for t in k.zeit.values])
    nah = np.abs(b.zeit.values[j] - k.zeit.values) < 15
    zeilen = []
    for n, r in enumerate(k.itertuples()):
        x = b.iloc[j[n]] if nah[n] else None
        z = {"zeit": r.zeit, "jahr": 2015.0 + (r.zeit - 1826.25) / 365.25,
             "k_w1": 1000 * (r.w1 - k.w1.median()), "k_w1_fehler": 1000 * r.w1_fehler,
             "k_w2": 1000 * (r.w2 - k.w2.median()), "k_w2_fehler": 1000 * r.w2_fehler}
        if x is not None:
            z.update(b_w1=1000 * (x.w1 - b.w1.median()), b_w1_fehler=1000 * x.w1_fehler,
                     b_w2=1000 * (x.w2 - b.w2.median()), b_w2_fehler=1000 * x.w2_fehler)
        zeilen.append(z)
    t = pd.DataFrame(zeilen)
    t["d_w1"], t["d_w2"] = t.k_w1 - t.b_w1, t.k_w2 - t.b_w2
    for r in t.itertuples():
        aus.append(f"  {r.zeit:6.0f}  {r.jahr:7.2f}   {r.k_w1:+5.0f} +- {r.k_w1_fehler:3.0f}   {r.k_w2:+5.0f} +- {r.k_w2_fehler:3.0f}      "
                   f"{r.b_w1:+5.0f} +- {r.b_w1_fehler:3.0f}   {r.b_w2:+5.0f} +- {r.b_w2_fehler:3.0f}       {r.d_w1:+5.0f}  {r.d_w2:+5.0f}")
    frueh = t.zeit < 1900          # die ersten drei Besuche: Januar 2014, Juli 2014, Januar 2015
    mitte = (t.zeit >= 2100) & (t.zeit < 5200)
    for name, m in (("erste drei Besuche (Januar 2014 bis Januar 2015)", frueh), ("Besuche von Tag 2100 bis 5200", mitte)):
        aus.append(f"{name}: Kandidat W1 {t.k_w1[m].mean():+.1f}, W2 {t.k_w2[m].mean():+.1f}; "
                   f"Begleiter W1 {t.b_w1[m].mean():+.1f}, W2 {t.b_w2[m].mean():+.1f}; "
                   f"Differenz W1 {t.d_w1[m].mean():+.1f} (Streuung der Einzelwerte {t.d_w1[m].std():.1f}), "
                   f"W2 {t.d_w2[m].mean():+.1f} ({t.d_w2[m].std():.1f})")
    for kanal in ("w1", "w2"):
        d = t["d_" + kanal]
        s = 1.4826 * np.median(np.abs(d[mitte] - np.median(d[mitte])))
        aus.append(f"Differenz {kanal.upper()} der ersten drei Besuche gegen die mittleren: "
                   f"{d[frueh].mean() - np.median(d[mitte]):+.1f} Tausendstel, uebliche Schwankung der Differenz {s:.1f}, "
                   f"also {(d[frueh].mean() - np.median(d[mitte])) / (s * np.sqrt(1 / frueh.sum() + 1.57 / mitte.sum())):+.1f}-facher Fehler")
        r = np.corrcoef(t["k_" + kanal][mitte], t["b_" + kanal][mitte])[0, 1]
        aus.append(f"Gleichlauf beider Sterne in {kanal.upper()} (Besuche von Tag 2100 bis 5200): {r:+.2f}")
    t.round(2).to_csv(f"{ERG}/neowise_begleiter13.csv", index=False)
    print("\n".join(aus))
    open(f"{ERG}/neowise_begleiter13.log", "w", encoding="utf-8").write("\n".join(aus) + "\n")
