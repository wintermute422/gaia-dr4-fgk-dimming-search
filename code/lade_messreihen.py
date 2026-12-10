"""Schritt 3: Messreihen der Stichprobe in Stapeln vom ESA-Archiv laden.

Aufruf:  python lade_messreihen.py [Anzahl_Stapel]
Braucht die Umgebungsvariablen GAIA_USER und GAIA_PASS.

- Die Sterne werden einmal zufaellig gemischt (fester Startwert 2026), damit
  auch ein unvollstaendiger Abruf eine faire Zufallsauswahl ist.
- Je Stapel 20 Sterne. Groessere Stapel bricht der Server nach 5 Minuten ab.
- Fertige Stapel werden uebersprungen, man kann also jederzeit neu starten.
"""
import os, sys, time
import numpy as np
import pandas as pd
import gaia_zugriff as g

STAPEL = 20
ZIEL = "../daten/messreihen"

def main(max_stapel):
    os.makedirs(ZIEL, exist_ok=True)
    ids = pd.read_csv("../daten/stichprobe_dr4.csv").source_id.values
    ids = np.random.default_rng(2026).permutation(ids)
    g.anmelden()
    geladen = 0
    for nr in range(0, len(ids) // STAPEL + 1):
        if geladen >= max_stapel:
            break
        datei = f"{ZIEL}/stapel_{nr:04d}.csv"
        teil = ids[nr * STAPEL:(nr + 1) * STAPEL]
        if os.path.exists(datei) or len(teil) == 0:
            continue
        for versuch in (1, 2, 3):
            try:
                t0 = time.time()
                m = g.messreihen(teil, timeout=290)
                m.to_csv(datei, index=False)
                print(f"Stapel {nr}: {m.source_id.nunique()} Sterne, "
                      f"{len(m)} Zeilen, {time.time()-t0:.0f} s", flush=True)
                geladen += 1
                break
            except Exception as e:
                print(f"Stapel {nr}, Versuch {versuch}: {str(e)[:120]}", flush=True)
                time.sleep(30)
                try:
                    g.anmelden()
                except Exception:
                    pass

if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 10**9)
