"""Sucht zu jeder benoetigten Quelle (ueber DOI oder arXiv-Nummer) die Eintraege in den
Literaturverzeichnissen anderer Arbeiten (arXiv-Quelltexte), um Band, Seite und Jahr abzugleichen.
Gelesen werden die Literaturdateien (.bib) und die fertig gesetzten Verzeichnisse (.bbl); aus den .bbl-Dateien
nur Eintraege mit DOI. Die Dateien werden nur als Text gelesen.

Aufruf im Ordner paper/quellen:  python bib_abgleich.py <Ordner mit entpackten arXiv-Quelltexten> [...]
Schreibt bib_index.json (alle gelesenen Eintraege, nach DOI und nach arXiv-Nummer) und druckt je Arbeit aus
arxiv_angaben.json, mit welchen Angaben sie in den anderen Verzeichnissen steht. bib_belege.py macht daraus
die Belegliste bib_belege.csv.
"""
import glob, json, re, sys, collections
wurzeln = sys.argv[1:]
eintraege = []
def felder(text):
    aus = {}
    for m in re.finditer(r'(\w+)\s*=\s*', text):
        name = m.group(1).lower()
        i = m.end()
        if i >= len(text): continue
        c = text[i]
        if c == '{':
            tiefe, j = 0, i
            while j < len(text):
                if text[j] == '{': tiefe += 1
                elif text[j] == '}':
                    tiefe -= 1
                    if tiefe == 0: break
                j += 1
            wert = text[i+1:j]
        elif c == '"':
            j = text.find('"', i+1); wert = text[i+1:j]
        else:
            j = re.search(r'[,\n}]', text[i:]); wert = text[i:i+(j.start() if j else 0)]
        if name not in aus: aus[name] = re.sub(r'\s+', ' ', wert).strip()
    return aus
for w in wurzeln:
    for datei in glob.glob(w + '/**/*.bib', recursive=True):
        try: t = open(datei, encoding='utf-8', errors='replace').read()
        except Exception: continue
        for stueck in re.split(r'\n@', '\n' + t)[1:]:
            kopf = re.match(r'(\w+)\s*\{\s*([^,\s]+)\s*,', stueck)
            if not kopf: continue
            f = felder(stueck[kopf.end():])
            f['_typ'], f['_schluessel'], f['_datei'] = kopf.group(1).lower(), kopf.group(2), datei
            eintraege.append(f)
AAS = re.compile(r'((?:19|20)\d{2})(?:\{\\natexlab\{\w+\}\})?,\s*(.*?),\s*([^,]+?),\s*([^,]+?),\s*\\dodoi\{([^}]+)\}')
MNRAS = re.compile(r'((?:19|20)\d{2}),\s*\\mn@doi\s*\[([^\]]+)\]\s*\{([^}]+)\},\s*\\href\s*\{[^}]*\}\s*\{([^,}]+),\s*([^}]+)\}')
def bbl_eintraege(datei):
    """Fertig gesetztes Literaturverzeichnis: je \\bibitem ein Eintrag, wenn er eine DOI nennt. Zwei Schreibweisen
    kommen in den geladenen Quelltexten vor: AASTeX (Jahr, Zeitschrift, Band, Seite, \\dodoi{DOI}) und
    MNRAS (Jahr, \\mn@doi [Zeitschrift] {DOI}, \\href {...} {Band, Seite})."""
    t = open(datei, encoding='utf-8', errors='replace').read()
    aus, ohne = [], 0
    for stueck in re.split(r'\\bibitem', t)[1:]:
        kopf = re.match(r'\s*(?:\[.*?\}\]|\[[^\]]*\])?\s*\{([^{}]+)\}', stueck, re.S)
        if not kopf: ohne += 1; continue
        text = re.sub(r'\s+', ' ', stueck[kopf.end():])
        text = re.sub(r'\\bibinfo\{title\}\{\{.*?\},\}\s*', '', text)
        m = AAS.search(text)
        if m: jahr, zeitschrift, band, seite, doi = m.groups()
        else:
            m = MNRAS.search(text)
            if not m: ohne += 1; continue
            jahr, zeitschrift, doi, band, seite = m.groups()
        aus.append({'_typ': 'bbl', '_schluessel': kopf.group(1), '_datei': datei, 'year': jahr, 'journal': zeitschrift.strip(),
                    'volume': band.strip(), 'pages': seite.strip(), 'doi': doi.strip()})
    return aus, ohne
for w in wurzeln:
    for datei in sorted(glob.glob(w + '/**/*.bbl', recursive=True)):
        gefunden, ohne = bbl_eintraege(datei)
        print(f'{datei}: {len(gefunden)} Eintraege mit DOI gelesen, {ohne} ohne DOI oder in anderer Schreibweise uebergangen', file=sys.stderr)
        eintraege += gefunden
print(len(eintraege), 'Eintraege gelesen', file=sys.stderr)
nach_doi, nach_arxiv = collections.defaultdict(list), collections.defaultdict(list)
for f in eintraege:
    d = f.get('doi', '').lower().replace('https://doi.org/', '').strip()
    if d: nach_doi[d].append(f)
    e = f.get('eprint', '').lower().replace('arxiv:', '').strip()
    if e: nach_arxiv[e].append(f)
json.dump({'doi': nach_doi, 'arxiv': nach_arxiv}, open('bib_index.json', 'w'))
ang = json.load(open('arxiv_angaben.json'))
def kurz(f):
    return (f.get('journal', f.get('booktitle', '?')), f.get('volume', '?'), f.get('pages', f.get('eid', '?')), f.get('year', '?'))
for a, v in ang.items():
    doi = v.get('doi', '').lower().replace('https://doi.org/', '')
    funde = (nach_doi.get(doi, []) if doi else []) + nach_arxiv.get(a, [])
    werte = collections.Counter(kurz(f) for f in funde)
    erst = v['autoren'][0] if v['autoren'] else '?'
    print(f"{a} | {erst} ({len(v['autoren'])}) {v['datum'][:4]} | doi {doi or '-'} | " + ('; '.join(f"{k} x{n}" for k, n in werte.most_common(4)) or 'KEIN FUND'))
