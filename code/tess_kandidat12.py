"""Kandidat 12 (Gaia DR4 563311284727700480): TESS hat waehrend des Gaia-Ereignisses gemessen.

NACHTRAEGLICH (nach den eigentlichen Laeufen, fuer das Paper). Nicht Teil der
festgeschriebenen Plaene.

Das Ereignis von Kandidat 12 liegt am Ende der Gaia-Messzeit (Besuche an den
Tagen 3584,3 und 3626,9, also Oktober und Dezember 2019). TESS hat den Stern
in den Sektoren 18 und 19 (November und Dezember 2019) im 2-Minuten-Takt
gemessen. Der zweite Ereignisbesuch von Gaia faellt in Sektor 19. Das ist die
einzige Stelle, an der es zu einem Ereignisbesuch gleichzeitige, unabhaengige
Messungen gibt.

Gerechnet wird mit den SPOC-Lichtkurven (PDCSAP_FLUX, nur QUALITY = 0), geteilt
durch den Median des Sektors und in Abschnitte von 2 Stunden zusammengefasst,
wie in tess_kandidaten.py:
  1. Rotationsperiode: hoechste Spitze des Lomb-Scargle-Periodogramms der
     Sektoren 18 und 19 zusammen (Perioden 1 bis 25 Tage).
  2. Hub der Schwankung je Sektor (5. bis 95. Perzentil der Abschnitte).
  3. Stand der TESS-Lichtkurve zu den Zeiten der Gaia-Besuche, die in einen
     der beiden Sektoren fallen (Median der Punkte innerhalb von +-1 Stunde).

Zeiten: Gaia zaehlt Tage seit 1.1.2010 (baryzentrisch, TCB), TESS zaehlt
BJD - 2457000 (TDB). Tag + 2455197,5 - 2457000 = BTJD; der Unterschied der
beiden Zeitskalen (etwa 20 Sekunden) spielt hier keine Rolle.

TESS teilt jeden Sektor durch seinen eigenen Mittelwert. Wie hell der Stern
im Vergleich zu anderen Jahren war, kann TESS deshalb NICHT sagen; nur die
schnelle Schwankung innerhalb des Sektors ist messbar.

Aufruf im Ordner code:  python tess_kandidat12.py > ../ergebnisse/tess_kandidat12.log
"""
import glob
import numpy as np
import pandas as pd
from astropy.io import fits
from astropy.timeseries import LombScargle

SID, TIC = 563311284727700480, 275458463
ORDNER = "../daten/tess"
ABSCHNITT = 2.0 / 24.0


def lies(sektor):
    datei = glob.glob(f"{ORDNER}/tess*-s{sektor:04d}-{TIC:016d}-*_lc.fits")
    assert len(datei) == 1, (sektor, datei)
    with fits.open(datei[0]) as h:
        d = h[1].data
        t, f, q = np.array(d["TIME"], float), np.array(d["PDCSAP_FLUX"], float), np.array(d["QUALITY"])
    gut = (q == 0) & np.isfinite(t) & np.isfinite(f)
    return t[gut], f[gut] / np.median(f[gut]) - 1.0


def abschnitte(t, rel):
    nr = np.floor(t / ABSCHNITT).astype(np.int64)
    d = pd.DataFrame({"nr": nr, "t": t, "rel": rel}).groupby("nr").agg(t=("t", "mean"), rel=("rel", "median"), n=("rel", "size"))
    d = d[d.n >= 2]
    return d.t.values, d.rel.values


if __name__ == "__main__":
    print("Nachtraegliche Pruefung, nicht Teil der festgeschriebenen Plaene.")
    print(f"Kandidat 12, Gaia DR4 {SID}, TIC {TIC}")
    kb = pd.read_pickle("../daten/messreihen/kandidaten_besuche.pkl")[SID]
    btjd = kb["z"] + 2455197.5 - 2457000.0
    alle_t, alle_r = [], []
    for sektor in (18, 19):
        t, rel = lies(sektor)
        ta, ra = abschnitte(t, rel)
        alle_t.append(ta); alle_r.append(ra)
        print(f"Sektor {sektor}: BTJD {t.min():.2f} bis {t.max():.2f}, {len(ta)} Abschnitte von 2 Stunden, "
              f"Hub (5. bis 95. Perzentil) {100 * (np.percentile(ra, 95) - np.percentile(ra, 5)):.2f} Prozent, "
              f"tiefster Abschnitt {100 * ra.min():+.2f} Prozent, hoechster {100 * ra.max():+.2f} Prozent")
        for i in np.where((btjd >= t.min()) & (btjd <= t.max()))[0]:
            nah = np.abs(t - btjd[i]) < 1.0 / 24.0
            print(f"   Gaia-Besuch am Tag {kb['z'][i]:.2f} (BTJD {btjd[i]:.2f}): Gaia G {100 * (kb['g'][i] - 1):+.2f} Prozent "
                  f"gegen den Normalwert; TESS gleichzeitig {100 * np.median(rel[nah]):+.2f} Prozent gegen den Median des Sektors "
                  f"({int(nah.sum())} Punkte in +-1 Stunde)")
    t, r = np.concatenate(alle_t), np.concatenate(alle_r)
    freq = np.linspace(1 / 25.0, 1.0, 5000)
    ls = LombScargle(t, r)
    staerke = ls.power(freq)
    p = 1.0 / freq[np.argmax(staerke)]
    # Unsicherheit grob aus der halben Breite der Spitze bei halber Hoehe
    oben = np.where(staerke >= 0.5 * staerke.max())[0]
    um = oben[(oben >= np.argmax(staerke) - 2000) & (oben <= np.argmax(staerke) + 2000)]
    zusammen = [np.argmax(staerke)]
    while zusammen[-1] + 1 in um:
        zusammen.append(zusammen[-1] + 1)
    while zusammen[0] - 1 in um:
        zusammen.insert(0, zusammen[0] - 1)
    p_lo, p_hi = 1.0 / freq[zusammen[-1]], 1.0 / freq[zusammen[0]]
    print(f"Rotationsperiode aus den Sektoren 18 und 19 zusammen (Lomb-Scargle, 1 bis 25 Tage): {p:.1f} Tage "
          f"(Spitze bei halber Hoehe: {p_lo:.1f} bis {p_hi:.1f} Tage; Staerke {staerke.max():.2f})")
    modell = ls.model(t, freq[np.argmax(staerke)])
    print(f"Hub der angepassten Sinuskurve: {100 * (modell.max() - modell.min()):.2f} Prozent")
