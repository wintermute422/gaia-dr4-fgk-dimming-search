#!/bin/bash
# Baut aus main.tex (A&A-Format) die Fassung fuer arXiv und das Open Journal of
# Astrophysics (Klasse openjournal.cls). Aufruf im Ordner paper/, nach baue.sh:
#     bash baue_arxiv.sh
# Ergebnis: arxiv/ (das Paket fuer arXiv, sonst nichts darin), main_arxiv.pdf,
# arxiv_pruefung.txt und arxiv_kurzfassung.txt. Uebersetzt wird in einem leeren
# Ordner, der nur die Dateien des Pakets enthaelt.
set -e
cd "$(dirname "$0")"
python3 arxiv_fassung.py arxiv > /dev/null
B=$(mktemp -d)
cp -r arxiv/. "$B"/
(
  cd "$B"
  for i in 1 2 3; do
    pdflatex -interaction=nonstopmode -halt-on-error ms.tex > lauf$i.log 2>&1 \
      || { grep -n "^!" -A6 lauf$i.log | head -20; exit 1; }
  done
)
cp "$B/ms.pdf" main_arxiv.pdf
python3 - "$B" <<'PY' | tee -a arxiv_pruefung.txt
import collections, os, re, subprocess, sys

b = sys.argv[1]
log = open(os.path.join(b, "lauf3.log"), encoding="latin-1").read()


def text(pdf):
    t = subprocess.run(["pdftotext", pdf, "-"], capture_output=True, text=True).stdout
    return re.sub(r"-\n(?=[a-z])", "", t)


neu, alt = text("main_arxiv.pdf"), text("main.pdf")
dez = lambda t: collections.Counter(re.findall(r"(?<![\w.])\d+\.\d+(?![\w.]*\d)", t))
da, dn = dez(alt), dez(neu)
print("Dateien im Paket: " + " ".join(sorted(x for x in os.listdir(b) if x == "ms.tex" or not x.startswith(("lauf", "ms")))))
print("Seiten: %s" % re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", "main_arxiv.pdf"], capture_output=True, text=True).stdout).group(1))
print("Fehler: %d, zu breite Zeilen: %d, undefinierte Verweise: %d, '??' im Text: %d"
      % (len(re.findall(r"^!", log, re.M)), log.count("Overfull \\hbox"), log.count("undefined"), neu.count("??")))
print("Beschriftungen: %d Tabellen, %d Abbildungen"
      % (len(set(re.findall(r"TABLE ([A-E]?\d+)", neu))), len(set(re.findall(r"Fig\. ([A-E]?\d+)\.\u2014", neu)))))
print("Dezimalzahlen im Text: A&A-Fassung %d, neue Fassung %d; nur dort: %s; nur hier: %s"
      % (sum(da.values()), sum(dn.values()), dict(da - dn), dict(dn - da)))
print("Warnungen: " + "; ".join("%dx %s" % (n, w) for w, n in collections.Counter(
    re.sub(r" on input line \d+", "", w)[:70] for w in re.findall(r"^.*Warning: .*$", log, re.M)).items()))
PY
rm -rf "$B"
