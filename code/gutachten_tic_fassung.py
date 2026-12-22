"""Fassungskennzeichen (Spalte version) der TIC-Eintraege aller 13 Kandidaten und des Bedeckungssterns, ein gefilterter Abruf bei MAST (anonym).
Beleg fuer die Fussnote von Tabelle D.2 (Gutachten G-042). Aufruf: python3 tic_fassung_alle.py <kandidaten_tic.csv> <Zielordner>"""
import csv, json, sys, time, urllib.parse
import requests
MAST = "https://mast.stsci.edu/api/v0/invoke"
quelle, ziel = sys.argv[1], sys.argv[2]
ids = [int(float(z["ID"])) for z in csv.DictReader(open(quelle))]
assert len(ids) == 14 and len(set(ids)) == 14, ids   # 13 Kandidaten und der Bedeckungsstern (vor Schritt 3 noch Kandidat)
anfrage = {"service": "Mast.Catalogs.Filtered.Tic", "format": "json", "pagesize": 2000, "page": 1,
           "params": {"columns": "ID,version,Vmag,e_Vmag,GAIA,HIP,disposition,duplicate_id",
                      "filters": [{"paramName": "ID", "values": ids}]}}
for versuch in range(3):
    try:
        t0 = time.time()
        r = requests.post(MAST, data="request=" + urllib.parse.quote(json.dumps(anfrage)),
                          headers={"Content-type": "application/x-www-form-urlencoded", "Accept": "text/plain"}, timeout=280)
        d = r.json()
        daten = d["data"]
        break
    except Exception as f:
        print("Versuch", versuch + 1, "gescheitert:", str(f)[:200], flush=True)
        time.sleep(5)
else:
    sys.exit(1)
json.dump(d, open(f"{ziel}/tic_alle_14.json", "w"), indent=1)
open(f"{ziel}/abrufzeit_alle_14.txt", "w").write(
    "Abruf der TIC-Eintraege der 13 Kandidaten und des Bedeckungssterns (MAST, Mast.Catalogs.Filtered.Tic, Filter ID): "
    + time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()) + ", anonym\n")
print("Dauer", round(time.time() - t0, 1), "s; Zeilen", len(daten))
for x in sorted(daten, key=lambda x: x["ID"]):
    print(x)
