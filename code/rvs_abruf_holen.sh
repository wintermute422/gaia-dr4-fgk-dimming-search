#!/bin/bash
# Eigener Abruf der RVS-Produkte je Durchgang (Gaia DR4, DataLink, anonym) fuer die 13 Kandidaten und den Begleiter von
# Kandidat 13: EPOCH_SPECTRUM_RVS und EPOCH_PARAMETERS_RVS_SINGLE. Nachtraeglich (post hoc), 23.12.2026, zwoelfte Runde.
# Der Datenserver des Archivs antwortete an diesem Tag nur zeitweise; deshalb: eine Anfrage nach der anderen, Pause nach
# jedem Fehlschlag, mehrere Durchlaeufe ueber das, was noch fehlt, und ein festes Ende.
# Aufruf im Ordner code/:  bash rvs_abruf_holen.sh [Minuten, Voreinstellung 40]
ziel="../daten/messreihen/rvs_epochen/eigener_abruf"; mkdir -p "$ziel"
ende=$(( $(date +%s) + 60 * ${1:-40} ))
sterne="5615710563195818880 4810233977042500864 5162104361086822912 3123914505352843648 4000122399630461696 5773607957721186560 4238621005872738944 2760001067366695808 3395780162751888640 4460288666059348224 966080462906745856 563311284727700480 5296896240321814144 5296896205962076416"
gut() { [ -s "$1" ] && ! head -c 200 "$1" | grep -q -i "<html\|error"; }
for lauf in 1 2 3 4 5 6 7 8; do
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
