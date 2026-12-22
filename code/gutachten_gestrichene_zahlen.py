"""Vergleich der Zahlenangaben des ersten Entwurfs mit der überarbeiteten Fassung.

Nachträglich (post hoc), zur Überarbeitung nach dem Gutachten vom 21.12.2026.

Das Paper enthält keine von Hand getippte Ergebniszahl: Jede Zahl im Text ist ein Makro aus
paper/numbers.tex, das paper/zahlen.py aus den Ergebnistabellen erzeugt. Deshalb lässt sich
vollständig angeben,

  1. welche Zahlenangaben des ersten Entwurfs im überarbeiteten Text nicht mehr vorkommen
     (mit Wert, Zeile, Abschnitt und Satz des ersten Entwurfs), und
  2. welche Zahlen zwischen den beiden Fassungen einen anderen Wert bekommen haben.

Eingaben (vier Dateien):
  alter Text     paper/main.tex des ersten Entwurfs vom 19.12.2026 (im Archiv der Eintrag
                 22221a3;
                 im Projektordner als paper/main_vor_gutachten.tex)
  alte Zahlen    paper/numbers.tex desselben Eintrags (im Projektordner als
                 paper/numbers_vor_gutachten.tex)
  neuer Text     paper/main.tex
  neue Zahlen    paper/numbers.tex

Ausgaben im Zielordner (Vorgabe ../ergebnisse/gutachten):
  gestrichene_zahlen.csv   je entfallener Angabe: Makro, Wert, Zeile, Abschnitt, Satz (alt)
  geaenderte_zahlen.csv    je Zahl mit geändertem Wert: Makro, alter und neuer Wert, wo benutzt
  gestrichene_zahlen.log   Zusammenfassung

Aufruf (aus code/):
  python3 gutachten_gestrichene_zahlen.py ../paper/main_vor_gutachten.tex \
      ../paper/numbers_vor_gutachten.tex ../paper/main.tex ../paper/numbers.tex \
      [../ergebnisse/gutachten]

Tabellen, die als fertige Dateien aus paper/tab/ eingesetzt sind, enthalten ihre Zahlen wörtlich
und werden von diesem Vergleich nicht erfasst. Er betrifft den laufenden Text, die
Bildunterschriften und die Tabellen, die im Quelltext mit Makros gesetzt sind.
"""
import csv
import os
import re
import sys

MAKRO_DEFINITION = re.compile(r"\\newcommand\{\\([A-Za-z]+)\}\{(.*)\}")
MAKRO_AUFRUF = re.compile(r"\\([A-Za-z]+)")
ABSCHNITT = re.compile(r"\\(?:section|subsection)\*?\{(.*?)\}")
MAX_SATZ = 400


def zahlen_lesen(pfad):
    """Makronamen und Werte einer numbers.tex."""
    with open(pfad, encoding="utf-8") as datei:
        return dict(MAKRO_DEFINITION.findall(datei.read()))


def text_lesen(pfad):
    """Quelltext ohne Kommentarzeilen (die Zeilenzählung bleibt erhalten)."""
    with open(pfad, encoding="utf-8") as datei:
        return re.sub(r"(?m)^%.*$", "", datei.read())


def abschnitt_von(stellen, position):
    """Überschrift des Abschnitts, in dem die Position liegt."""
    name = "(Kopf und Kurzfassung)"
    for anfang, ueberschrift in stellen:
        if anfang > position:
            break
        name = ueberschrift
    return re.sub(r"\\textit\{(.*?)\}", r"\1", name)


def satz_um(text, anfang, ende):
    """Der Satz, in dem die Stelle steht, auf eine Zeile gebracht."""
    links = max(text.rfind(". ", 0, anfang), text.rfind("\n", 0, anfang)) + 1
    rechts = text.find(". ", ende)
    rechts = len(text) if rechts < 0 else rechts + 1
    return " ".join(text[links:rechts].split())[:MAX_SATZ]


def main():
    if len(sys.argv) not in (5, 6):
        sys.exit(__doc__)
    alter_text, alte_zahlen, neuer_text, neue_zahlen = sys.argv[1:5]
    ziel = sys.argv[5] if len(sys.argv) == 6 else "../ergebnisse/gutachten"
    os.makedirs(ziel, exist_ok=True)

    werte_alt = zahlen_lesen(alte_zahlen)
    werte_neu = zahlen_lesen(neue_zahlen)
    alt = text_lesen(alter_text)
    neu = text_lesen(neuer_text)
    benutzt_alt = set(MAKRO_AUFRUF.findall(alt)) & set(werte_alt)
    benutzt_neu = set(MAKRO_AUFRUF.findall(neu)) & set(werte_neu)

    # 1. Angaben des ersten Entwurfs, die im neuen Text nicht mehr vorkommen
    stellen = [(m.start(), m.group(1)) for m in ABSCHNITT.finditer(alt)]
    gestrichen = []
    for name in sorted(benutzt_alt - benutzt_neu):
        treffer = re.search(r"\\" + name + r"(?![A-Za-z])", alt)
        gestrichen.append({
            "makro": name,
            "wert": werte_alt[name],
            "zeile_alt": alt.count("\n", 0, treffer.start()) + 1,
            "abschnitt_alt": abschnitt_von(stellen, treffer.start()),
            "satz_alt": satz_um(alt, treffer.start(), treffer.end()),
        })
    gestrichen.sort(key=lambda zeile: (zeile["zeile_alt"], zeile["makro"]))
    with open(os.path.join(ziel, "gestrichene_zahlen.csv"), "w", newline="", encoding="utf-8") as datei:
        schreiber = csv.DictWriter(datei, fieldnames=list(gestrichen[0]))
        schreiber.writeheader()
        schreiber.writerows(gestrichen)

    # 2. Zahlen, deren Wert sich geändert hat
    geaendert = []
    for name in sorted(set(werte_alt) & set(werte_neu)):
        if werte_alt[name] != werte_neu[name]:
            geaendert.append({
                "makro": name,
                "wert_alt": werte_alt[name],
                "wert_neu": werte_neu[name],
                "im_alten_text": int(name in benutzt_alt),
                "im_neuen_text": int(name in benutzt_neu),
            })
    with open(os.path.join(ziel, "geaenderte_zahlen.csv"), "w", newline="", encoding="utf-8") as datei:
        felder = ["makro", "wert_alt", "wert_neu", "im_alten_text", "im_neuen_text"]
        schreiber = csv.DictWriter(datei, fieldnames=felder)
        schreiber.writeheader()
        schreiber.writerows(geaendert)

    # 3. Zusammenfassung
    je_abschnitt = {}
    for zeile in gestrichen:
        je_abschnitt[zeile["abschnitt_alt"]] = je_abschnitt.get(zeile["abschnitt_alt"], 0) + 1
    fehlend = sorted(set(werte_alt) - set(werte_neu))
    zeilen = [
        "Vergleich der Zahlenangaben: erster Entwurf gegen überarbeitete Fassung",
        f"  alter Text:  {alter_text}",
        f"  neuer Text:  {neuer_text}",
        "",
        f"Zahlen (Makros) definiert: alt {len(werte_alt)}, neu {len(werte_neu)}; "
        f"neu hinzugekommen {len(set(werte_neu) - set(werte_alt))}, "
        f"nicht mehr definiert {len(fehlend)}",
        f"Im Text benutzt: alt {len(benutzt_alt)}, neu {len(benutzt_neu)}; "
        f"in beiden {len(benutzt_alt & benutzt_neu)}; "
        f"nur neu {len(benutzt_neu - benutzt_alt)}",
        "",
        f"1. Angaben des ersten Entwurfs, die im neuen Text fehlen: {len(gestrichen)}",
    ]
    for name, anzahl in je_abschnitt.items():
        zeilen.append(f"   {anzahl:4d}  {name}")
    zeilen += ["", f"2. Zahlen mit geändertem Wert: {len(geaendert)}"]
    for zeile in geaendert:
        zeilen.append(
            f"   {zeile['makro']}: {zeile['wert_alt']} -> {zeile['wert_neu']} "
            f"(im alten Text: {'ja' if zeile['im_alten_text'] else 'nein'}, "
            f"im neuen Text: {'ja' if zeile['im_neuen_text'] else 'nein'})"
        )
    if fehlend:
        zeilen += ["", "Nicht mehr definiert: " + ", ".join(fehlend)]
    protokoll = "\n".join(zeilen) + "\n"
    with open(os.path.join(ziel, "gestrichene_zahlen.log"), "w", encoding="utf-8") as datei:
        datei.write(protokoll)
    print(protokoll, end="")


if __name__ == "__main__":
    main()
