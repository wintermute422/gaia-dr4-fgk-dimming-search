"""Holt zu jeder arXiv-Nummer die Angaben der arXiv-Seite (Titel, Autoren, Datum,
Zeitschriftenangabe, DOI), um das Literaturverzeichnis am Original zu pruefen."""
import html, json, re, sys, time, os
import requests
ids = [x.strip() for x in open(sys.argv[1]) if x.strip() and not x.startswith("#")]
aus = json.load(open("arxiv_angaben.json")) if os.path.exists("arxiv_angaben.json") else {}
for i in ids:
    if i in aus and aus[i].get("titel"):
        continue
    for versuch in range(3):
        try:
            r = requests.get("https://arxiv.org/abs/" + i, timeout=60, headers={"User-Agent": "Mozilla/5.0 (reference check)"})
            if r.status_code == 200:
                break
        except requests.RequestException as f:
            r = None
        time.sleep(10)
    if r is None or r.status_code != 200:
        aus[i] = {"fehler": getattr(r, "status_code", "keine Antwort")}
        print(i, "FEHLER", aus[i]); continue
    t = r.text
    m = lambda name: [html.unescape(x) for x in re.findall(r'<meta name="%s" content="([^"]*)"' % name, t)]
    jref = re.search(r'<td class="tablecell jref">(.*?)</td>', t, re.S)
    doi = re.search(r'<td class="tablecell doi">.*?>([^<]+)</a>', t, re.S)
    kom = re.search(r'<td class="tablecell comments mathjax">(.*?)</td>', t, re.S)
    aus[i] = {"titel": (m("citation_title") or [""])[0], "autoren": m("citation_author"),
              "datum": (m("citation_date") or [""])[0], "online": (m("citation_online_date") or [""])[0],
              "jref": html.unescape(re.sub(r"<[^>]+>", "", jref.group(1)).strip()) if jref else "",
              "doi": doi.group(1).strip() if doi else "",
              "kommentar": html.unescape(re.sub(r"<[^>]+>", "", kom.group(1)).strip()) if kom else ""}
    print(i, "|", aus[i]["titel"][:70], "|", len(aus[i]["autoren"]), "Autoren |", aus[i]["jref"][:50], "|", aus[i]["doi"], flush=True)
    json.dump(aus, open("arxiv_angaben.json", "w"), indent=1, ensure_ascii=False)
    time.sleep(4)
