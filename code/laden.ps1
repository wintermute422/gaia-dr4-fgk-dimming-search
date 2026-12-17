# Laedt die Gaia-DR4-Messreihen der Stichprobe in Stapeln von je 20 Sternen.
#
# - Liest daten\stapel_liste.csv (2041 Stapel in fester Zufallsreihenfolge).
# - Ueberspringt jeden Stapel, der schon als .zip oder .csv vorliegt.
#   Darum kann der Rechner jederzeit ausgeschaltet oder neu gestartet werden.
# - Ein Stapel wird erst als .teil geladen, geprueft und dann umbenannt.
#   Ein abgebrochener Download hinterlaesst also nie eine kaputte Datei.
# - Meldet sich mit dem Gaia-Konto an, wenn code\zugang.xml existiert
#   (verschluesselt, nur fuer diesen Windows-Benutzer auf diesem Rechner lesbar).
#   Ohne Anmeldung laeuft es auch, aber langsamer.
#
# - Bis zu drei Spuren (zwei seit 11., drei seit 17. Dezember 2026): Ohne -Spur
#   gestartet, startet das Programm zwei weitere Kopien (Spur 1 und 2) und
#   arbeitet selbst als Spur 0. In code\spuren.txt steht 1, 2 oder 3 (n).
#   Spur k laedt die Stapel mit Stapelnummer mod n = k; Spuren mit k >= n warten.
#   Die Datei wird laufend neu gelesen, ein Neustart ist dafuer nicht noetig.
# - Nach einem Fehler: Verbindung neu aufbauen, Pause 30 s bis hoechstens 5 min.
#
# Aufruf zum Testen:  powershell -ExecutionPolicy Bypass -File laden.ps1 -MaxStapel 1
param([int]$MaxStapel = 0, [int]$Spur = -1)

$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
Add-Type -AssemblyName System.IO.Compression.FileSystem

$Projekt   = Split-Path -Parent $PSScriptRoot
$Ziel      = Join-Path $Projekt 'daten\messreihen'
$Liste     = Join-Path $Projekt 'daten\stapel_liste.csv'
$Zugang    = Join-Path $PSScriptRoot 'zugang.xml'
$Protokoll = Join-Path $Ziel 'ladeprotokoll.txt'
$SpurenDatei = Join-Path $PSScriptRoot 'spuren.txt'
$MaxSpuren = 3
$LoginUrl  = 'https://gea.esac.esa.int/tap-server/login'
$DatenUrl  = 'https://gea.esac.esa.int/data-server/data'

New-Item -ItemType Directory -Force -Path $Ziel | Out-Null

# Ohne -Spur gestartet (Autostart, Neustart): die weiteren Spuren dazustarten.
if ($Spur -lt 0) {
    $Spur = 0
    if ($MaxStapel -eq 0) {
        for ($k = 1; $k -lt $MaxSpuren; $k++) {
            $Arg = '-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File "' + $PSCommandPath + '" -Spur ' + $k
            Start-Process -FilePath 'powershell.exe' -ArgumentList $Arg -WindowStyle Hidden
        }
    }
}

function Schreibe([string]$Text) {
    $Zeile = '{0}  [Spur {1}] {2}' -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'), $Spur, $Text
    # Alle Spuren schreiben in dieselbe Datei; bei Zusammenstoss kurz warten.
    for ($i = 0; $i -lt 5; $i++) {
        try { Add-Content -Path $Protokoll -Value $Zeile -Encoding UTF8; break }
        catch { Start-Sleep -Milliseconds 300 }
    }
    Write-Host $Zeile
}

function Spuren {
    # Wie viele Spuren sollen laden? Steht in code\spuren.txt (1 bis 3).
    try { $n = [int]((Get-Content $SpurenDatei -TotalCount 1).Trim()) } catch { $n = 1 }
    return [Math]::Max(1, [Math]::Min($MaxSpuren, $n))
}

function Meiner([string]$Nr) {
    # Gehoert dieser Stapel zu meiner Spur?
    $n = (Spuren)
    if ($Spur -ge $n) { return $false }
    return (([int]$Nr % $n) -eq $Spur)
}

# Je Spur darf nur eine Kopie des Programms laufen.
$Sperre = New-Object System.Threading.Mutex($false, "AstropaperGaiaLaden$Spur")
if (-not $Sperre.WaitOne(0)) { Write-Host 'Laeuft bereits.'; exit 0 }

function Anmelden {
    $script:Sitzung = New-Object Microsoft.PowerShell.Commands.WebRequestSession
    if (-not (Test-Path $Zugang)) { return $false }
    try {
        $Konto = Import-Clixml -Path $Zugang
        $Netz  = $Konto.GetNetworkCredential()
        Invoke-WebRequest -Uri $LoginUrl -Method Post -UseBasicParsing -TimeoutSec 60 -DisableKeepAlive `
            -Body @{ username = $Netz.UserName; password = $Netz.Password } `
            -WebSession $script:Sitzung | Out-Null
        return $true
    } catch {
        Schreibe ('Anmeldung fehlgeschlagen: ' + $_.Exception.Message)
        return $false
    }
}

function Vorhanden([string]$Nr) {
    return (Test-Path (Join-Path $Ziel "stapel_$Nr.zip")) -or (Test-Path (Join-Path $Ziel "stapel_$Nr.csv"))
}

function LadeStapel([string]$Nr, [string]$Ids) {
    $Teil   = Join-Path $Ziel "stapel_$Nr.spur$Spur.teil"
    $Fertig = Join-Path $Ziel "stapel_$Nr.zip"
    if (Test-Path $Teil) { Remove-Item $Teil -Force }
    $IdText = (($Ids -split ' ') | ForEach-Object { "Gaia DR4 $_" }) -join ','
    $Start = Get-Date
    Invoke-WebRequest -Uri $DatenUrl -Method Post -UseBasicParsing -TimeoutSec 900 -DisableKeepAlive `
        -WebSession $script:Sitzung -OutFile $Teil `
        -Body @{ ID = $IdText; RETRIEVAL_TYPE = 'EPOCH_PHOTOMETRY';
                 DATA_STRUCTURE = 'DATAMODEL_STANDARD'; FORMAT = 'csv' }
    # Pruefen: ist es ein lesbares ZIP mit mindestens einer Tabelle?
    $Zip = [System.IO.Compression.ZipFile]::OpenRead($Teil)
    try { $Anzahl = $Zip.Entries.Count } finally { $Zip.Dispose() }
    if ($Anzahl -lt 1) { throw 'ZIP ist leer' }
    Move-Item -Path $Teil -Destination $Fertig -Force
    $Sek = [int]((Get-Date) - $Start).TotalSeconds
    Schreibe "Stapel $Nr fertig: $Anzahl Sterne in $Sek s"
}

$Stapel = Import-Csv -Path $Liste
$Angemeldet = Anmelden
Schreibe ("Start. Angemeldet: $Angemeldet. Schon vorhanden: " +
          @($Stapel | Where-Object { Vorhanden $_.stapel }).Count + " von $($Stapel.Count)")

$Geladen = 0
$FehlerInFolge = 0
while ($true) {
    $Offen = @($Stapel | Where-Object { -not (Vorhanden $_.stapel) })
    if ($Offen.Count -eq 0) { Schreibe 'Alle Stapel geladen. Fertig.'; break }
    $Meine = @($Offen | Where-Object { Meiner $_.stapel })
    if ($Meine.Count -eq 0) { Start-Sleep -Seconds 300; continue }   # diese Spur ruht gerade
    $Weiter = (Spuren)
    foreach ($S in $Meine) {
        if ($MaxStapel -gt 0 -and $Geladen -ge $MaxStapel) { break }
        if ((Spuren) -ne $Weiter) { break }                # Spurenzahl geaendert: neu einteilen
        if (Vorhanden $S.stapel) { continue }
        try {
            LadeStapel $S.stapel $S.source_ids
            $Geladen++
            $FehlerInFolge = 0
        } catch {
            $FehlerInFolge++
            $Teil = Join-Path $Ziel "stapel_$($S.stapel).spur$Spur.teil"
            if (Test-Path $Teil) { Remove-Item $Teil -Force -ErrorAction SilentlyContinue }
            # Pause 30 s, 60 s, 120 s, dann hoechstens 5 Minuten.
            $Pause = [Math]::Min(300, 30 * [Math]::Pow(2, [Math]::Min($FehlerInFolge, 5) - 1))
            Schreibe "Stapel $($S.stapel) fehlgeschlagen: $($_.Exception.Message) - Pause $Pause s"
            Start-Sleep -Seconds $Pause
            $Angemeldet = Anmelden
        }
    }
    if ($MaxStapel -gt 0 -and $Geladen -ge $MaxStapel) { Schreibe 'Testlauf beendet.'; break }
}
$Sperre.ReleaseMutex()
