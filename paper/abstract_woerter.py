"""Zaehlt die Woerter der Kurzfassung (Makros durch ihre Werte ersetzt, LaTeX-Befehle entfernt)."""
import re, sys
tex = open(sys.argv[1]).read()
num = dict(re.findall(r"\\newcommand\{\\([A-Za-z]+)\}\{(.*)\}", open("numbers.tex").read()))
a = tex[tex.index("\\abstract"):tex.index("\\keywords")]
teile = re.findall(r"^\{(.*)\}$", a, flags=re.M)
gesamt = 0
for t in teile:
    for name, wert in sorted(num.items(), key=lambda x: -len(x[0])):
        t = t.replace("\\" + name, wert)
    t = re.sub(r"\\textit\{([^}]*)\}", r"\1", t)
    t = re.sub(r"\\[a-zA-Z]+", " ", t)
    t = re.sub(r"[{}$]", "", t)
    t = t.replace("\\,", "").replace("\\%", "%").replace("--", "-")
    w = [x for x in t.split() if re.search(r"[A-Za-z0-9]", x)]
    gesamt += len(w)
    print(len(w), " ".join(w)[:110])
print("gesamt", gesamt)
