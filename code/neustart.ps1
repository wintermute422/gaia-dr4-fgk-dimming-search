# Beendet das Ladeprogramm und startet es neu, ohne nach dem Passwort zu fragen.
# Noetig, wenn laden.ps1 geaendert wurde. Schon geladene Stapel bleiben erhalten.
$Laden = Join-Path $PSScriptRoot 'laden.ps1'
$Laeuft = Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" | Where-Object { $_.CommandLine -like '*laden.ps1*' }
foreach ($P in $Laeuft) { Stop-Process -Id $P.ProcessId -Force }
Write-Host ("Beendet: {0} Prozess(e)." -f @($Laeuft).Count)
Start-Sleep -Seconds 2
$Argumente = '-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File "' + $Laden + '"'
Start-Process -FilePath 'powershell.exe' -ArgumentList $Argumente -WindowStyle Hidden
Start-Sleep -Seconds 5
$Neu = Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" | Where-Object { $_.CommandLine -like '*laden.ps1*' }
Write-Host ("Neu gestartet: {0} Prozess(e) (erwartet: 3). Stand ansehen: status.bat" -f @($Neu).Count)
