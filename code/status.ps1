# Zeigt, wie weit der Download ist.
$Projekt = Split-Path -Parent $PSScriptRoot
$Ziel = Join-Path $Projekt 'daten\messreihen'
$Gesamt = @(Import-Csv (Join-Path $Projekt 'daten\stapel_liste.csv')).Count
$Da = @(Get-ChildItem $Ziel -Include 'stapel_*.zip','stapel_*.csv' -Recurse -ErrorAction SilentlyContinue).Count
Write-Host ("Geladen: {0} von {1} Stapeln ({2:P1}), also rund {3} von 40805 Sternen" -f $Da, $Gesamt, ($Da / $Gesamt), ($Da * 20))
$Laeuft = Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" | Where-Object { $_.CommandLine -like '*laden.ps1*' }
if ($Laeuft) { Write-Host 'Das Ladeprogramm laeuft gerade.' } else { Write-Host 'Das Ladeprogramm laeuft gerade NICHT.' }
Write-Host ''
Write-Host 'Letzte Zeilen des Protokolls:'
$P = Join-Path $Ziel 'ladeprotokoll.txt'
if (Test-Path $P) { Get-Content $P -Tail 8 }
