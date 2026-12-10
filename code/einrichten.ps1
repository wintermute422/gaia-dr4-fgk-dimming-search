# Einmal ausfuehren (Doppelklick auf einrichten.bat):
#  1. fragt Benutzername und Passwort des Gaia-Kontos ab und speichert sie
#     verschluesselt in code\zugang.xml (nur fuer diesen Windows-Benutzer
#     auf diesem Rechner lesbar),
#  2. traegt das Ladeprogramm in den Windows-Autostart ein,
#  3. startet das Ladeprogramm sofort im Hintergrund.
$ErrorActionPreference = 'Stop'
$Laden  = Join-Path $PSScriptRoot 'laden.ps1'
$Zugang = Join-Path $PSScriptRoot 'zugang.xml'

$Konto = Get-Credential -Message 'Gaia-Archiv: Benutzername und Passwort (Abbrechen = ohne Anmeldung laden)'
if ($Konto) { $Konto | Export-Clixml -Path $Zugang; Write-Host 'Zugang verschluesselt gespeichert.' }
else { Write-Host 'Kein Zugang gespeichert. Es wird ohne Anmeldung geladen (langsamer).' }

$Argumente = '-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File "' + $Laden + '"'
$Autostart = Join-Path ([Environment]::GetFolderPath('Startup')) 'Astropaper Gaia laden.lnk'
$Shell = New-Object -ComObject WScript.Shell
$Link = $Shell.CreateShortcut($Autostart)
$Link.TargetPath = 'powershell.exe'
$Link.Arguments = $Argumente
$Link.WorkingDirectory = $PSScriptRoot
$Link.WindowStyle = 7
$Link.Save()
Write-Host "Autostart eingetragen: $Autostart"

Start-Process -FilePath 'powershell.exe' -ArgumentList $Argumente -WindowStyle Hidden
Write-Host 'Ladeprogramm laeuft jetzt im Hintergrund. Stand ansehen: status.bat'
