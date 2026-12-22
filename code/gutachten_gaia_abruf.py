"""NACHTRAEGLICH (post hoc): Abrufe aus dem Gaia-Archiv fuer die Nachrechnungen zum Gutachten.

Anlass: Gutachten vom 21. Dezember 2026, Befunde G-006, G-012 und G-014.
Fuer die 13 Kandidaten, den Bedeckungsveraenderlichen und den Begleiter von
Kandidat 13 wird ohne Anmeldung geholt:

  EPOCH_FLAGS_VARI (Gaia DR4)   je Durchgang: Hat die Veraenderlichen-
                                Auswertung von Gaia (VariPipe) die Messung in
                                G, BP und RP benutzt? Diese Pruefung sagt
                                Zusatzplan 2, Abschnitt D Punkt 5, zu.
  EPOCH_PHOTOMETRY (Gaia DR3)   die oeffentliche Einzelphotometrie von DR3
                                (bis Mai 2017), soweit das Archiv sie fuer den
                                Stern anbietet (nur fuer Sterne, die DR3 als
                                veraenderlich gefuehrt hat).

Geholt wird jedes Produkt direkt; antwortet das Archiv mit einer Fehlerseite,
bietet es das Produkt fuer diesen Stern nicht an (DR3-Einzelphotometrie gibt es
nur fuer Sterne, die DR3 als veraenderlich gefuehrt hat).

Die Dateien sind Messreihen und liegen deshalb unter daten/messreihen/gutachten/
(nicht im Archiv). Ausgewertet werden sie von gutachten_vari_flags.py und
gutachten_dr3.py. Benutzt die Abruf-Funktionen aus pruefpaket.py unveraendert.

Aufruf im Ordner code:  python gutachten_gaia_abruf.py
"""
import os
import time
import pruefpaket as pp
import gutachten_gemeinsam as gg

ORDNER = "../daten/messreihen/gutachten"
STERNE = gg.KANDIDATEN + [gg.BEDECKER, gg.BEGLEITER_13]


def hole(sid, art, release, name):
    """Holt ein Produkt direkt (ohne die Produktliste, deren Abruf am 21.12.2026 nicht antwortete).
    Rueckgabe: kurzer Text fuer das Protokoll."""
    ziel = f"{ORDNER}/{name}_{sid}.csv"
    if os.path.exists(ziel) and os.path.getsize(ziel) > 0:
        return "vorhanden"
    letzter = ""
    for versuch in range(3):
        try:
            inhalt = pp.gaia_abruf(sid, art, release, timeout=180)
            with open(ziel, "wb") as f:
                f.write(inhalt)
            return f"{len(inhalt)} Bytes, {inhalt.count(b'\n') - 1} Zeilen"
        except Exception as fehler:
            letzter = str(fehler)
            if "500" in letzter or "404" in letzter:      # das Archiv bietet das Produkt fuer diesen Stern nicht an
                break
            time.sleep(5 * (versuch + 1))
    return "nicht abrufbar (" + letzter + ")"


if __name__ == "__main__":
    os.makedirs(ORDNER, exist_ok=True)
    for sid in STERNE:
        nr = gg.NUMMER.get(sid, 0)
        print(f"Kandidat {nr:2d} {sid}: EPOCH_FLAGS_VARI (DR4): {hole(sid, 'EPOCH_FLAGS_VARI', 'Gaia DR4', 'vari_flags')}; "
              f"EPOCH_PHOTOMETRY (DR3): {hole(sid, 'EPOCH_PHOTOMETRY', 'Gaia DR3', 'dr3')}", flush=True)
