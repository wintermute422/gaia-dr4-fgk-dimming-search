#!/bin/bash
# Eigener Abruf der RVS-Produkte je Durchgang (Gaia DR4, DataLink, anonym) fuer die Nachbarsterne der Gegenprobe C4
# (rvs_spektren_nachbarn.py): EPOCH_SPECTRUM_RVS und EPOCH_PARAMETERS_RVS_SINGLE fuer jeden Stern der Auswahlliste des
# Gutachters (daten/messreihen/rvs_epochen/nachbarn/auswahl_gutachter.csv). Nachtraeglich (post hoc), 24.12.2026.
# Zweck: Die Dateien, mit denen rvs_spektren_nachbarn.py rechnet, hat der Gutachter abgerufen; hier werden sie
# unabhaengig noch einmal geholt, rvs_abruf_nachbarn_vergleich.py vergleicht den Inhalt Tabelle fuer Tabelle.
# Eine Anfrage nach der anderen, Pause nach jedem Fehlschlag, mehrere Durchlaeufe, festes Ende.
# Aufruf im Ordner code/:  bash rvs_abruf_nachbarn_holen.sh [Minuten, Voreinstellung 40]
ordner="../daten/messreihen/rvs_epochen"; ziel="$ordner/eigener_abruf/nachbarn"; mkdir -p "$ziel"
ende=$(( $(date +%s) + 60 * ${1:-40} ))
sterne=$(tail -n +2 "$ordner/nachbarn/auswahl_gutachter.csv" | cut -d, -f3 | sort -u)
gut() { [ -s "$1" ] && ! head -c 200 "$1" | grep -q -i "<html\|error"; }
for lauf in 1 2 3 4 5 6; do
  fehlt=0
  for id in $sterne; do
    for art in EPOCH_SPECTRUM_RVS EPOCH_PARAMETERS_RVS_SINGLE; do
      f="$ziel/${art}_$id.bin"
      gut "$f" && continue
      [ $(date +%s) -gt $ende ] && { echo "Zeit um"; date -u "+%T UTC"; exit 0; }
      curl -sS -m 420 -A "Mozilla/5.0 (compatible; research-client)" "https://gea.esac.esa.int/data-server/data" \
        --data-urlencode "ID=Gaia DR4 $id" --data-urlencode "RETRIEVAL_TYPE=$art" \
        --data-urlencode "DATA_STRUCTURE=DATAMODEL_STANDARD" --data-urlencode "FORMAT=csv" \
        -o "$f.teil" -w "Lauf $lauf $id $art: HTTP %{http_code} %{size_download} Bytes %{time_total} s\n" 2>/dev/null
      if gut "$f.teil"; then mv "$f.teil" "$f"; sleep 5; else rm -f "$f.teil"; fehlt=$((fehlt+1)); sleep 45; fi
    done
  done
  echo "Lauf $lauf beendet, es fehlen $fehlt"; date -u "+%T UTC"
  [ $fehlt = 0 ] && exit 0
  sleep 60
done
