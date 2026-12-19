"""Holt fuer ALLE Sterne der Stichprobe den Aktivitaetsindex aus Gaia DR4.

NACHTRAEGLICH (nach den eigentlichen Laeufen, fuer das Paper), nicht Teil der
festgeschriebenen Plaene.

Wozu: Die Kennzeichen, nach denen der Ueberschuss schwacher Verdunkelungen
bisher aufgeteilt wurde (Klasse SOLARLIKE, Liste der Rotations-Modulation),
stammen aus denselben Helligkeitsmessungen, die auch durchsucht werden. Ein
Stern mit Verdunkelungen traegt sie deshalb eher. Der Aktivitaetsindex in der
Tabelle gaiadr4.ap_emission haengt nicht an den Helligkeitsmessungen: Er wird
aus den Spektren des Spektrografen an Bord (RVS) gemessen, an den drei Linien
des ionisierten Kalziums bei 850, 854 und 866 nm, und gibt an, wie stark diese
Linien gegenueber einem ruhigen Stern gleicher Art aufgefuellt sind (in
Nanometern). Aufgefuellte Kalziumlinien sind ein Zeichen fuer eine aktive
Chromosphaere, also fuer magnetische Aktivitaet.

Abfrage in Stapeln von 2.000 Sternen (source_id IN (...)), ohne Anmeldung.
Ausgabe: ../daten/aktivitaet_dr4.csv mit einer Zeile je Stern, der in der
Tabelle steht (Sterne ohne Eintrag fehlen).

Aufruf im Ordner code:  python lade_aktivitaet.py
"""
import pandas as pd
from lade_doppelsterne import _tap

STAPEL = 2000
ZIEL = "../daten/aktivitaet_dr4.csv"
SPALTEN = "source_id, activityindex, activityindex_uncertainty, activityindex_input, activityflux, activityflux_uncertainty"


if __name__ == "__main__":
    ids = sorted(pd.read_csv("../daten/stichprobe_dr4.csv").source_id)
    teile = []
    for i in range(0, len(ids), STAPEL):
        liste = ",".join(str(x) for x in ids[i:i + STAPEL])
        # TOP gross setzen: das Archiv kuerzt sonst grosse Antworten stillschweigend
        x = _tap(f"SELECT TOP 100000 {SPALTEN} FROM gaiadr4.ap_emission WHERE source_id IN ({liste})")
        teile.append(x)
        print(f"Stapel {i // STAPEL + 1}: {len(x)} Zeilen", flush=True)
    aus = pd.concat(teile, ignore_index=True).drop_duplicates("source_id")
    aus.to_csv(ZIEL, index=False)
    print("geschrieben:", ZIEL, len(aus), "Sterne mit Eintrag,", int(aus.activityindex.notna().sum()), "mit Aktivitaetsindex")
