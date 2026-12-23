#!/usr/bin/env python3
"""Erzeugt aus main.tex (A&A-Format, aa.cls) die Fassung fuer arXiv und das
Open Journal of Astrophysics (openjournal.cls).

Aufruf, im Ordner paper/:   python3 arxiv_fassung.py [Zielordner]
Voreinstellung fuer den Zielordner: arxiv/

Der Wortlaut des Papers wird nicht angefasst. Umgesetzt wird nur, was an der
Klasse haengt: Vorspann, Titelblock, Kurzfassung (die fuenf Teile der
A&A-Gliederung werden ein Absatz, ohne die Stichworte "Context." usw., wie
beim Open Journal of Astrophysics ueblich), Danksagung, Anhang, Tabellenfussnoten und das
Literaturverzeichnis (der Inhalt von main.bbl wird eingesetzt). Alle Kommentare
werden entfernt, weil arXiv den Quelltext veroeffentlicht.

Geschrieben werden in den Zielordner (das ist das Paket fuer arXiv, sonst
nichts): ms.tex, numbers.tex, tab/*.tex und abb/* (nur was ms.tex einliest)
und openjournal.cls (aus vorlage_ojap/, LPPL). Daneben, im Ordner paper/:
arxiv_pruefung.txt (Vergleich der Woerter beider Fassungen) und
arxiv_kurzfassung.txt (die Kurzfassung als reiner Text fuer das Formular von
arXiv, Zahlen eingesetzt; arXiv erlaubt hoechstens 1920 Zeichen).
"""
import os
import re
import shutil
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
ZIEL = os.path.join(HIER, sys.argv[1] if len(sys.argv) > 1 else "arxiv")
KLASSE = os.path.join(HIER, "vorlage_ojap", "openjournal.cls")

VORSPANN = r"""\pdfoutput=1
\documentclass[twocolumn,numberedappendix,appendixfloats,twocolappendix]{openjournal}

\usepackage{graphicx}
\usepackage{amsmath}
\usepackage{txfonts}
\usepackage{xurl}
\usepackage{adjustbox}
\usepackage[hidelinks]{hyperref}
\hypersetup{pdftitle={How often do nearby FGK dwarfs dim? A search of Gaia DR4 epoch photometry within 100 pc with pre-specified detection rules}, pdfauthor={Christian O. Menz}}
\usepackage{orcidlink}

\input{numbers}

\newcommand{\gbp}{G_\mathrm{BP}}
\newcommand{\grp}{G_\mathrm{RP}}
\newcommand{\bprp}{\gbp-\grp}
\newcommand{\neff}{N_\mathrm{eff}}
\newcommand{\posthoc}{post hoc}
\newcommand{\pcunit}{pc}
\let\gtabus\_
\newcommand{\gtabusb}{\gtabus\allowbreak}
\newcommand{\gtab}[1]{{\ttfamily\let\_\gtabusb #1}}
\makeatletter
\newcommand{\tabinput}[1]{\@@input #1.tex }
\makeatother
\providecommand{\arcsec}{\hbox{$^{\prime\prime}$}}
\providecommand{\degr}{\hbox{$^\circ$}}
\providecommand{\ion}{}
\renewcommand{\ion}[2]{#1\,\textsc{#2}}
\newcommand{\tablefoot}[1]{\par\vspace{3pt}{\footnotesize\parbox{\linewidth}{\textbf{Notes.} #1}}}
\newcommand{\tablefootmark}[1]{\textsuperscript{(#1)}}
\newcommand{\tablefoottext}[2]{\textsuperscript{(#1)}\,#2}

\begin{document}
"""



def ohne_kommentare(text):
    """Entfernt TeX-Kommentare. Ein Prozentzeichen am Zeilenende bleibt stehen,
    wo es den Zeilenumbruch schluckt; reine Kommentarzeilen fallen weg."""
    aus = []
    for zeile in text.split("\n"):
        if zeile.lstrip().startswith("%"):
            continue
        m = re.search(r"(?<!\\)((?:\\\\)*)%", zeile)
        if m:
            zeile = zeile[: m.end()].rstrip()
            if zeile.endswith("%") and zeile[:-1].strip() == "":
                continue
        aus.append(zeile.rstrip())
    text = "\n".join(aus)
    return re.sub(r"\n{3,}", "\n\n", text)


def gruppe(text, i):
    """Inhalt der Klammergruppe, die bei text[i] == '{' beginnt, und die Stelle danach."""
    assert text[i] == "{", text[i : i + 20]
    tiefe = 0
    for j in range(i, len(text)):
        if text[j] == "{" and (j == 0 or text[j - 1] != "\\"):
            tiefe += 1
        elif text[j] == "}" and text[j - 1] != "\\":
            tiefe -= 1
            if tiefe == 0:
                return text[i + 1 : j], j + 1
    raise ValueError("Klammer nicht geschlossen")


def befehl(text, name, n=1):
    """Sucht \\name{..}{..} (n Argumente); gibt Argumente, Anfang und Ende zurueck."""
    m = re.search(r"\\" + name + r"\s*(?=\{)", text)
    assert m, name
    args, i = [], m.end()
    for _ in range(n):
        while text[i].isspace():
            i += 1
        arg, i = gruppe(text, i)
        args.append(arg)
    return args, m.start(), i


def einmal(text, alt, neu):
    assert text.count(alt) == 1, (alt, text.count(alt))
    return text.replace(alt, neu)


def klartext(tex, makros):
    """TeX-Text der Kurzfassung als reiner Text; Formeln bleiben in $...$ stehen."""
    for _ in range(3):
        tex = re.sub(
            r"\\([A-Za-z]+)(\{\})?",
            lambda m: makros[m.group(1)] if m.group(1) in makros else m.group(0),
            tex,
        )
    tex = re.sub(r"\\textit\{([^{}]*)\}", r"\1", tex)
    tex = re.sub(r"\\ion\{([A-Za-z]+)\}\{([ivx]+)\}", lambda m: m.group(1) + " " + m.group(2).upper(), tex)   # \ion{Ca}{ii} -> Ca II
    tex = tex.replace("\\gbp", "G_{\\rm BP}").replace("\\grp", "G_{\\rm RP}")
    tex = tex.replace("\\,", " ").replace("\\%", "%").replace("--", "-").replace("{}", "")
    tex = re.sub(r"\s+", " ", tex).strip()
    ausser = re.sub(r"\$[^$]*\$", "", tex)
    assert "\\" not in ausser and "{" not in ausser, ausser
    for formel in re.findall(r"\$[^$]*\$", tex):
        assert set(re.findall(r"\\([A-Za-z]+)", formel)) <= {"sigma", "mu", "pm", "rm"}, formel
    return tex


def woerter(tex):
    """Grobe Wortliste des Fliesstexts, fuer den Vergleich beider Fassungen."""
    t = re.sub(r"\\(begin|end)\{[a-z*]+\}(\{[^}]*\})?(\[[^\]]*\])?", " ", tex)
    t = re.sub(r"\\[A-Za-z@]+\*?", " ", t)
    return re.findall(r"[A-Za-z0-9][A-Za-z0-9'.-]*", t)


def main():
    quelle = open(os.path.join(HIER, "main.tex"), encoding="utf-8").read()
    bbl = open(os.path.join(HIER, "main.bbl"), encoding="utf-8").read()
    text = ohne_kommentare(quelle)
    kopf, koerper = text.split("\\begin{document}")
    assert "\\documentclass{aa}" in kopf

    # Titelblock
    (titel,), a, e = befehl(koerper, "title")
    koerper = koerper[:a] + koerper[e:]
    (unter,), a, e = befehl(koerper, "subtitle")
    koerper = koerper[:a] + koerper[e:]
    (autor,), a, e = befehl(koerper, "author")
    koerper = koerper[:a] + koerper[e:]
    (institut,), a, e = befehl(koerper, "institute")
    koerper = koerper[:a] + koerper[e:]
    (_,), a, e = befehl(koerper, "date")
    koerper = koerper[:a] + koerper[e:]
    teile5, a, e = befehl(koerper, "abstract", 5)
    koerper = koerper[:a] + koerper[e:]
    (stichw,), a, e = befehl(koerper, "keywords")
    koerper = koerper[:a] + koerper[e:]
    koerper = einmal(koerper, "\\maketitle", "")

    m = re.match(r"\s*(.*?)\\inst\{1\}\\,\\orcidlink\{([0-9X-]+)\}\s*$", autor, re.S)
    assert m, autor
    name, orcid = m.group(1).strip(), m.group(2)
    m = re.match(r"\s*(.*?)\\\\\s*\\email\{([^}]*)\}\s*$", institut, re.S)
    assert m, institut
    ort, mail = m.group(1).strip(), m.group(2)

    kurz = " ".join(t.strip() for t in teile5)
    # Die Klasse setzt den Titel mit \uppercase in Grossbuchstaben; das Einheitenzeichen
    # pc bleibt klein, wenn es aus einem Makro kommt.
    unter = einmal(unter, "100\\,pc", "100\\,\\pcunit{}")
    titelblock = (
        "\\title{%s\\\\ %s}\n\n" % (titel.strip(), unter.strip())
        + "\\author{%s$^{\\orcidlink{%s}}$}\n" % (name, orcid)
        + "\\affiliation{%s}\n" % ort
        + "\\email{%s}\n\n" % mail
        + "\\begin{abstract}\n%s\n\\end{abstract}\n\n" % kurz
        + "\\keywords{%s}\n\n\\maketitle\n" % stichw.strip()
    )

    # Danksagung, Anhang, Breiten
    koerper = einmal(koerper, "\\begin{acknowledgements}", "\\section*{Acknowledgements}\n")
    koerper = einmal(koerper, "\\end{acknowledgements}", "")
    koerper = einmal(koerper, "\\begin{appendix}", "\\appendix")
    koerper = einmal(koerper, "\\end{appendix}", "")
    koerper = koerper.replace("\\hsize", "\\linewidth")
    # Tabellen, die in der neuen Spaltenbreite zu breit waeren, werden auf die Breite verkleinert
    n_tab = koerper.count("\\begin{tabular}")
    koerper = koerper.replace("\\begin{tabular}", "\\begin{adjustbox}{max width=\\linewidth}\n\\begin{tabular}")
    koerper = koerper.replace("\\end{tabular}", "\\end{tabular}\n\\end{adjustbox}")
    assert koerper.count("\\end{adjustbox}") == n_tab

    # Literaturverzeichnis: Inhalt von main.bbl einsetzen
    m = re.search(r"\\bibliographystyle\{aa\}\s*\\bibliography\{refs\}", koerper)
    assert m
    koerper = koerper[: m.start()] + ohne_kommentare(bbl).strip() + "\n" + koerper[m.end() :]

    ms = VORSPANN + "\n" + titelblock + koerper.lstrip("\n")
    ms = re.sub(r"\n{3,}", "\n\n", ms)
    assert not re.search(r"(?<!\\)%[^\n]", ms), "Kommentar uebrig"
    assert "aa.cls" not in ms and "VORLAEUFIG" not in ms

    # Zielordner fuellen
    if os.path.isdir(ZIEL):
        shutil.rmtree(ZIEL)
    os.makedirs(os.path.join(ZIEL, "tab"))
    os.makedirs(os.path.join(ZIEL, "abb"))
    open(os.path.join(ZIEL, "ms.tex"), "w", encoding="utf-8").write(ms)
    zahlen = ohne_kommentare(open(os.path.join(HIER, "numbers.tex"), encoding="utf-8").read())
    open(os.path.join(ZIEL, "numbers.tex"), "w", encoding="utf-8").write(zahlen.strip() + "\n")
    tabellen = re.findall(r"\\tabinput\{tab/([A-Za-z0-9_]+)\}", ms)
    for t in tabellen:
        inhalt = ohne_kommentare(open(os.path.join(HIER, "tab", t + ".tex"), encoding="utf-8").read())
        open(os.path.join(ZIEL, "tab", t + ".tex"), "w", encoding="utf-8").write(inhalt.strip() + "\n")
    bilder = re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{abb/([^}]+)\}", ms)
    for b in bilder:
        datei = b if os.path.splitext(b)[1] else b + ".pdf"
        shutil.copy(os.path.join(HIER, "abb", datei), os.path.join(ZIEL, "abb", datei))
    shutil.copy(KLASSE, os.path.join(ZIEL, "openjournal.cls"))

    # Vergleich des Wortlauts: Koerper der A&A-Fassung gegen Koerper der neuen Fassung
    # (ganzer Text samt Anhaengen; das Literaturverzeichnis bleibt aussen vor)
    alt_tex = re.sub(r"\\bibliographystyle\{aa\}\s*\\bibliography\{refs\}", " ", text.split("\\begin{document}")[1])
    neu_tex = re.sub(r"\\begin\{thebibliography\}.*?\\end\{thebibliography\}", " ", ms.split("\\begin{document}")[1], flags=re.S)
    assert "bibitem" not in neu_tex and "\\appendix" in neu_tex
    alt, neu = woerter(alt_tex), woerter(neu_tex)
    from collections import Counter

    ca, cn = Counter(alt), Counter(neu)
    nur_alt, nur_neu = ca - cn, cn - ca
    bericht = [
        "Vergleich des Wortlauts main.tex (A&A) gegen ms.tex (openjournal)",
        "Woerter A&A-Fassung: %d, neue Fassung: %d" % (len(alt), len(neu)),
        "nur in der A&A-Fassung: %s" % dict(nur_alt),
        "nur in der neuen Fassung: %s" % dict(nur_neu),
        "Tabellen eingelesen: %d, Abbildungen: %d" % (len(tabellen), len(bilder)),
        "Makros in numbers.tex: %d" % zahlen.count("\\newcommand"),
        "Zeichen der Kurzfassung als TeX-Text: %d" % len(kurz),
    ]
    makros = dict(re.findall(r"\\newcommand\{\\([A-Za-z]+)\}\{(.*)\}\s*$", zahlen, re.M))
    form = " ".join(klartext(t.strip(), makros) for t in teile5)
    assert len(form) <= 1920, len(form)
    open(os.path.join(HIER, "arxiv_kurzfassung.txt"), "w", encoding="utf-8").write(form + "\n")
    bericht.append("Kurzfassung fuer das Formular: %d Zeichen (hoechstens 1920), %d Woerter" % (len(form), len(form.split())))
    open(os.path.join(HIER, "arxiv_pruefung.txt"), "w", encoding="utf-8").write("\n".join(bericht) + "\n")
    print("\n".join(bericht))


if __name__ == "__main__":
    main()
