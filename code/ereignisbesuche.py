"""Welche Durchgaenge gehoeren zu den Besuchen eines Ereignisses?

NACHTRAEGLICH (21. Dezember 2026), Anlass: Gutachten, Befund G-036.

Ein Besuch ist in der Suche eine Kette gueltiger Durchgaenge mit weniger als
zwoelf Stunden Abstand und kann laenger als einen Tag dauern. Die
Nebenprogramme kandidaten_hinweise.py und kandidaten_durchgaenge.py hatten die
Durchgaenge eines Ereignisses bis zum 21.12. ueber ein Zeitfenster gewaehlt
(ein halber Tag vor der mittleren Zeit des ersten bis ein halber Tag nach der
mittleren Zeit des letzten Ereignisbesuchs). Beim ersten Besuch von Kandidat 13
(Tage 1693,93 bis 1695,01, Mittel 1694,57) fiel dadurch ein Durchgang heraus:
54 statt 55 Ereignis-Durchgaenge. Hier wird die Zugehoerigkeit ueber die
Besuche selbst bestimmt, mit denselben Bausteinen wie in der Suche.

  spannen(D, source_id, beginn, ende)  Zeitspannen (erster bis letzter
        gueltiger Durchgang) aller Besuche des Ereignisses. beginn und ende
        sind die mittleren Zeiten des ersten und des letzten Ereignisbesuchs,
        wie sie in kandidaten_verdunkelungen.csv stehen.
  dazu(zeiten, spannen)  True fuer jeden Durchgang, der in einer der Spannen
        liegt (auch ungueltige Durchgaenge innerhalb eines Besuchs).
"""
import numpy as np
import suche
import trefferquote as tq


def spannen(D, source_id, beginn, ende):
    platz = D.get("platz") or {int(x): k for k, x in enumerate(D["ids"])}
    t, g, bp, rp, g0, bp0, rp0 = tq.stern(platz[int(source_id)])
    gr, _, _ = tq.bereinige_schnell(g, bp, rp, g0, bp0, rp0)
    da = np.where(np.isfinite(t) & np.isfinite(gr))[0]
    o = da[np.argsort(t[da], kind="stable")]
    nr = np.concatenate([[0], np.cumsum(np.diff(t[o]) > suche.PAAR_STUNDEN / 24.0)])
    mitte = np.array([t[o][nr == v].mean() for v in range(nr.max() + 1)])
    i, j = int(np.argmin(np.abs(mitte - beginn))), int(np.argmin(np.abs(mitte - ende)))
    if abs(mitte[i] - beginn) > 1e-3 or abs(mitte[j] - ende) > 1e-3:
        raise ValueError(f"Besuche des Ereignisses nicht gefunden: {source_id} {beginn} {ende}")
    return [(t[o][nr == v].min(), t[o][nr == v].max()) for v in range(i, j + 1)]


def dazu(zeiten, sp, rand=1e-6):
    zeiten = np.asarray(zeiten, float)
    aus = np.zeros(len(zeiten), bool)
    for a, b in sp:
        aus |= (zeiten >= a - rand) & (zeiten <= b + rand)
    return aus
