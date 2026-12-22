"""NACHTRAEGLICH (post hoc): Wie oft bewegt sich ein Stern der Stichprobe wie eine junge Bewegungsgruppe?

Auftrag vom 22. Dezember 2026 (Einzelpruefung der elf "zu unruhigen" Sterne).
unruhige_pruefung.py findet, dass mehrere der elf Sterne eine Raumbewegung wie
die Gruppen Columba oder AB Doradus haben. Hier der Vergleich: Fuer alle Sterne
des wirksamen Nenners mit Radialgeschwindigkeit wird dieselbe Groesse
gerechnet (Abstand der Raumgeschwindigkeit zur naechsten Gruppe aus Gagne et
al. 2018, Tabelle 9), und zwar fuer die Gruppen innerhalb von 150 pc, die als
verstreute Gruppen in der Sonnenumgebung gelten koennen (COL, ABDMG, THA, CAR,
betaPMG, CARN, TWA, OCT, UMA, HYA, PLE zum Vergleich getrennt).

Aufruf im Ordner code:  python unruhige_gruppen.py > ../ergebnisse/unruhige/gruppen.log
"""
import numpy as np
import pandas as pd
import gutachten_gemeinsam as gg
import unruhige_abruf as ua
import unruhige_pruefung as up

GRENZE = 3.0     # km/s
ORT = 4.0        # Streuungen der Gruppe im Ort

if __name__ == "__main__":
    print("NACHTRAEGLICH (post hoc), Auftrag vom 22.12.2026.")
    G = pd.read_csv(f"{ua.ZIEL}/banyan_gruppen.csv")
    S = gg.sterne()
    sp = pd.read_csv("../daten/stichprobe_dr4.csv").set_index("source_id")
    bew = pd.read_csv("../daten/stichprobe_dr4_bewegung.csv").set_index("source_id")
    pr = pd.read_csv("../ergebnisse/unruhige/pruefung.csv").set_index("source_id")

    def treffer(ids):
        aus = {}
        for sid in ids:
            rv = bew.radial_velocity.get(sid, np.nan)
            if not np.isfinite(rv):
                continue
            uvw = up.raumbewegung(sp.ra[sid], sp.dec[sid], sp.parallax[sid], bew.pmra[sid], bew.pmdec[sid], rv)
            a, d = np.radians(sp.ra[sid]), np.radians(sp.dec[sid])
            T = np.array([[-0.0548755604162154, -0.8734370902348850, -0.4838350155487132],
                          [0.4941094278755837, -0.4448296299600112, 0.7469822444972189],
                          [-0.8676661490190047, -0.1980763734312015, 0.4559837761750669]])
            xyz = T @ (1000 / sp.parallax[sid] * np.array([np.cos(a) * np.cos(d), np.sin(a) * np.cos(d), np.sin(d)]))
            dv = np.sqrt((G.U - uvw[0]) ** 2 + (G.V - uvw[1]) ** 2 + (G.W - uvw[2]) ** 2).values
            dx = np.sqrt(((G.X - xyz[0]) / G.sX) ** 2 + ((G.Y - xyz[1]) / G.sY) ** 2 + ((G.Z - xyz[2]) / G.sZ) ** 2).values
            ok = (dv < GRENZE) & (dx < ORT)
            aus[sid] = list(G.gruppe.values[ok])
        return aus

    N = treffer(S[S.neff].source_id.values)
    n_mit = sum(1 for v in N.values() if v)
    print(f"Wirksamer Nenner mit Radialgeschwindigkeit: {len(N)} Sterne; davon mit einer Gruppe innerhalb von {GRENZE:.0f} km/s und {ORT:.0f} Streuungen im Ort: "
          f"{n_mit} ({100 * n_mit / len(N):.2f} %)")
    je = pd.Series([g for v in N.values() for g in v]).value_counts()
    print("  je Gruppe:", {k: int(v) for k, v in je.items()})
    ruhig = [s for s in ua.ELF if np.isfinite(pr.rv_streu_zu_fehler.get(s, np.nan)) and pr.rv_streu_zu_fehler[s] < 2]
    E = treffer(ruhig)
    k = sum(1 for v in E.values() if v)
    print(f"Die elf Sterne: {len(ruhig)} mit Radialgeschwindigkeit und ohne auffaellige Streuung (Streuung unter dem Doppelten des Fehlers); davon mit einer Gruppe: {k}")
    for s, v in E.items():
        print("  ", s, v or "keine")
    from scipy.stats import binom
    p = n_mit / len(N)
    print(f"Wahrscheinlichkeit, bei {len(ruhig)} Sternen des Nenners zufaellig mindestens {k} solche zu ziehen: {binom.sf(k - 1, len(ruhig), p):.2g}")
    # dieselbe Frage fuer alle 'zu unruhigen' Sterne, die die Filter bestehen
    U = S[(~S.brauchbar) & S.filter_124 & (S.streu > 0.02)]
    if "besuche" in U:
        U = U[U.besuche >= 30]
    A = treffer(U.source_id.values)
    a = sum(1 for v in A.values() if v)
    print(f"'Zu unruhige' Sterne, die die Filter bestehen, mit Radialgeschwindigkeit: {len(A)}; davon mit einer Gruppe: {a} ({100 * a / max(len(A), 1):.1f} %)")
