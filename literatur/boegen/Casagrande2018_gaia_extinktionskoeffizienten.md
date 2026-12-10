# Casagrande & VandenBerg 2018: On the use of Gaia magnitudes and new tables of bolometric corrections

- Quelle: arXiv:1806.01953, MNRAS Letters (DOI 10.1093/mnrasl/sly104)
- Gelesen: 2026-12-10, Volltext (HTML)
- Art: Methode

## Was die Arbeit zeigt
Die Arbeit berechnet aus Sternmodellen (MARCS-Gitter), wie hell Sterne in den drei Gaia-Kanälen G, BP und RP erscheinen, und prüft das an genau vermessenen Vergleichssternen. Nebenbei liefert sie Extinktionskoeffizienten: Zahlen, die sagen, wie stark gewöhnlicher Staub zwischen den Sternen das Licht in jedem Kanal schwächt. Die Mittelwerte sind R_G = 2,740, R_BP = 3,374 und R_RP = 2,035. Daraus folgt BP zu RP = 1,658. Zusätzlich gibt es eine Formel mit Abhängigkeit von der Sterntemperatur, gültig von 5250 bis 7000 Kelvin. Außerdem findet die Arbeit eine kleine helligkeitsabhängige Abweichung der G-Helligkeiten in Gaia DR2 (30 Tausendstel über 10 Größenklassen).

## Wie belastbar
Urteil: hoch (für unseren Zweck). Die Koeffizienten sind gerechnet, nicht gemessen: Sie setzen das Staubgesetz von Cardelli u. a. 1989 voraus und gelten für die Filterkurven von Gaia DR2. Die Arbeit ist begutachtet und sehr oft verwendet. Wang & Chen 2019 messen an echten Sternen 1,700 ± 0,007, also 2,5 % mehr.

## Was das für uns bedeutet
Unser Wert 1,66 im Code stimmt mit dieser Quelle überein (3,374 / 2,035 = 1,658). Mit der Temperaturformel erhalte ich (eigene Rechnung bei [Fe/H] = 0) 1,62 bei 5250 K, 1,64 bei Sonnentemperatur und 1,67 bei 7000 K. Wir sollten "1,66 (Mittelwert, Casagrande & VandenBerg 2018, Tabelle 2)" schreiben und dazusagen, dass dies für interstellaren Staub gilt, für kleine Abschwächungen und für die DR2-Filterkurven. Für G zu RP folgt 1,35.

## Verknüpfungen
- baut auf Casagrande & VandenBerg 2014 und 2018 (dort "Paper I und II") auf
- verwendet das Staubgesetz von Cardelli u. a. 1989 und die Gaia-Filterkurven von Evans u. a. 2018
- Vergleichsmessung: Wang & Chen 2019

## Geprüfte Zahlen
- Mittelwerte R_G = 2,740; R_BP = 3,374; R_RP = 2,035: Tabelle 2 (auch im arXiv-Kommentar)
- Formel R = a0 + T4 (a1 + a2 T4) + a3 [Fe/H], mit T4 = Temperatur / 10.000: Tabelle 2
- G: 1,4013; 3,1406; -1,5626; -0,0101: Tabelle 2
- BP: 1,7895; 4,2355; -2,7071; -0,0253: Tabelle 2
- RP: 1,8593; 0,3985; -0,1771; +0,0026: Tabelle 2
- Gültig 5250 bis 7000 K, Schwerebeschleunigung log g = 4,1: Tabelle 2
- Abschwächung = R mal E(B-V): Tabelle 2, Fußnote
- Korrektur G = 0,0505 + 0,9966 G für G von 6 bis 16,5: Gleichung 3
- Sonnenfarben BP-G = 0,33; G-RP = 0,49; BP-RP = 0,82: arXiv-Kommentar
