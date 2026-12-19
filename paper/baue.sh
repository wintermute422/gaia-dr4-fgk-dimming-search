#!/bin/bash
# Baut das Paper: pdflatex, bibtex, zweimal pdflatex. Aufruf im Ordner paper: bash baue.sh [name]
n=${1:-main}
pdflatex -interaction=nonstopmode -halt-on-error $n.tex > build1.log 2>&1 || { echo "Fehler im ersten Lauf"; grep -n "^!" -A6 build1.log | head -20; exit 1; }
bibtex $n > bibtex.log 2>&1 || { echo "bibtex-Fehler"; tail -5 bibtex.log; }
pdflatex -interaction=nonstopmode -halt-on-error $n.tex > build2.log 2>&1
pdflatex -interaction=nonstopmode -halt-on-error $n.tex > build3.log 2>&1 || { echo "Fehler im dritten Lauf"; grep -n "^!" -A6 build3.log | head -20; exit 1; }
grep -E "Warning|Overfull|undefined|multiply" build3.log | sort | uniq -c
grep -E "Output written" build3.log
