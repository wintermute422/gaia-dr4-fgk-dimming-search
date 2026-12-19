"""Schreibt bib_belege.csv: die Belege fuer alle Quellen, die in quellenpruefung.md mit "bib" geprueft sind.

"bib" heisst: dieselbe Arbeit (gleiche DOI oder gleiche arXiv-Nummer) steht im Literaturverzeichnis
mindestens einer anderen Arbeit, deren Quelltext von arXiv geladen wurde, und zwar mit demselben Band,
derselben Seite und demselben Jahr wie in refs.bib. Diese Datei nennt je Quelle jeden solchen Eintrag
(in welcher Arbeit, in welcher Datei, unter welchem Schluessel) und ob er zu refs.bib passt.

Braucht bib_index.json (geschrieben von bib_abgleich.py). Der Index enthaelt die vollstaendigen
Literaturverzeichnisse der anderen Arbeiten und liegt deshalb nicht im Archiv.

Aufruf im Ordner paper/quellen:  python bib_belege.py
"""
import csv
import json
import re
import sys

INDEX = json.load(open("bib_index.json"))
# Ordner, in den der Quelltext einer Arbeit entpackt wurde -> arXiv-Nummer dieser Arbeit
ORDNER = {"dr4sum": "2612.06191"}


def lies_refs(pfad):
    """refs.bib: ein Feld je Zeile, wie baue_bib.py es schreibt."""
    aus = {}
    for stueck in re.split(r"\n@", "\n" + open(pfad, encoding="utf-8").read())[1:]:
        kopf = re.match(r"(\w+)\{([^,\s]+),", stueck)
        if not kopf:
            continue
        felder = {}
        for zeile in stueck.splitlines()[1:]:
            m = re.match(r"\s*(\w+)\s*=\s*(.*?),?\s*$", zeile)
            if m:
                felder[m.group(1).lower()] = m.group(2).strip().strip("{}")
        aus[kopf.group(2)] = felder
    return aus


def lies_pruefliste(pfad):
    """quellenpruefung.md: Schluessel -> Art der Pruefung (sechste Spalte der Tabelle)."""
    aus = {}
    for zeile in open(pfad, encoding="utf-8"):
        spalten = [s.strip() for s in zeile.strip().strip("|").split("|")]
        if zeile.startswith("| ") and len(spalten) == 7 and spalten[0] not in ("Schluessel", "---"):
            aus[spalten[0]] = spalten[5]
    return aus


def erste_seite(text):
    """'1868-1881' -> '1868'; 'L39' bleibt; Klammern und Leerzeichen fallen weg."""
    text = text.replace("{", "").replace("}", "").strip()
    return re.split(r"\s*-+\s*|\s*\u2013\s*", text)[0].strip()


def arbeit(datei):
    """Pfad der Literaturdatei -> arXiv-Nummer der Arbeit, zu der sie gehoert."""
    ordner = datei.replace("\\", "/").split("/")[-2]
    if ordner in ORDNER:
        return ORDNER[ordner]
    m = re.match(r"x_(\d{4}\.\d{4,5})$", ordner)
    return m.group(1) if m else ordner


refs = lies_refs("../refs.bib")
pruefung = lies_pruefliste("../quellenpruefung.md")
zeilen, ohne_beleg = [], []
for key, wie in pruefung.items():
    if wie != "bib":
        continue
    r = refs[key]
    doi, aid = r.get("doi", "").lower(), r.get("arxivid", "")
    funde, gesehen = [], set()
    for f in INDEX["doi"].get(doi, []) + (INDEX["arxiv"].get(aid, []) if aid else []):
        marke = (f["_datei"], f["_schluessel"])
        if marke not in gesehen:
            gesehen.add(marke)
            funde.append(f)
    passend = 0
    for f in funde:
        band = f.get("volume", "").strip()
        seite = erste_seite(f.get("pages", "") or f.get("eid", ""))
        jahr = f.get("year", "").strip()
        abweichung = [n for n, a, b in (("Band", band, r.get("volume", "")), ("Seite", seite, erste_seite(r.get("pages", ""))),
                                        ("Jahr", jahr, r.get("year", ""))) if a != b]
        passend += not abweichung
        zeilen.append({"schluessel": key, "doi": r.get("doi", ""), "arxiv": aid, "belegt_in_arxiv": arbeit(f["_datei"]),
                       "datei": f["_datei"].replace("\\", "/").split("/")[-1], "eintrag": f["_schluessel"],
                       "zeitschrift": f.get("journal", f.get("booktitle", "")), "band": band, "seite": seite, "jahr": jahr,
                       "stimmt_mit_refs_bib": "ja" if not abweichung else "nein: " + ", ".join(abweichung)})
    print(f"{key:22s} {len(funde):2d} Eintraege, davon {passend:2d} mit gleichem Band, gleicher Seite und gleichem Jahr")
    if not passend:
        ohne_beleg.append(key)

with open("bib_belege.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(zeilen[0].keys()))
    w.writeheader()
    w.writerows(zeilen)
print(f"{len(zeilen)} Zeilen nach bib_belege.csv; {sum(1 for w in pruefung.values() if w == 'bib')} Quellen mit Pruefart 'bib'")
if ohne_beleg:
    print("OHNE PASSENDEN BELEG:", ", ".join(ohne_beleg))
    sys.exit(1)
