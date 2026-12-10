# Beendet das Ladeprogramm. Es startet beim naechsten Anmelden von selbst wieder.
$Laeuft = Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" | Where-Object { $_.CommandLine -like '*laden.ps1*' }
foreach ($P in $Laeuft) { Stop-Process -Id $P.ProcessId -Force }
Write-Host ("Beendet: {0} Prozess(e)." -f @($Laeuft).Count)
