"""Infrarot im Zeitverlauf (NEOWISE) fuer die Sterne, die die Filter 1 bis 4
ueberstanden haben.

Loest Punkt 3 des Pruefpakets ein (Zusatzplan 2, D; die Rechenvorschrift
stammt von dort und aus pruefpaket.py und ist unveraendert): NEOWISE-
Einzelaufnahmen 2014 bis 2024, je Besuch gemittelt; Vergleich der Besuche
waehrend des Ereignisses (200 Tage Rand) mit allen uebrigen. Eine Aufhellung
ab dem 3-fachen Fehler wird vermerkt. Ausgefuehrt NACH den eigentlichen
Laeufen, am 19. Dezember 2026.

Aufruf im Ordner code:  python neowise_kandidaten.py
Ausgabe: ../ergebnisse/kandidaten_neowise.csv, Besuche je Stern in
../ergebnisse/neowise/besuche_<source_id>.csv
"""
import os
import time
import pandas as pd
import pruefpaket as pp

ERG = "../ergebnisse"

if __name__ == "__main__":
    k = pd.read_csv(f"{ERG}/kandidaten_verdunkelungen.csv")
    k = k[k.bleibt_nach_1_bis_4].sort_values("ausschlag")
    os.makedirs(f"{ERG}/neowise", exist_ok=True)
    zeilen = []
    for sid, ereignisse in k.groupby("source_id", sort=False):
        e = ereignisse.sort_values("ausschlag").iloc[-1]
        zeile = {"source_id": sid, "beginn": e.beginn, "ende": e.ende}
        for versuch in range(3):
            try:
                besuche, hinweis = pp.neowise(sid)
                besuche.to_csv(f"{ERG}/neowise/besuche_{sid}.csv", index=False)
                zeile.update(besuche_gesamt=len(besuche), hinweis="; ".join(hinweis),
                             w1_median=besuche.w1.median(), w2_median=besuche.w2.median(),
                             **pp.infrarot_im_ereignis(besuche, e.beginn, e.ende))
                break
            except Exception as fehler:
                zeile["fehler"] = str(fehler)[:120]
                time.sleep(20)
        print(zeile, flush=True)
        zeilen.append(zeile)
    pd.DataFrame(zeilen).to_csv(f"{ERG}/kandidaten_neowise.csv", index=False)
