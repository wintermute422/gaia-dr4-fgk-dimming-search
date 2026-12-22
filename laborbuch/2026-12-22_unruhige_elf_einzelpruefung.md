# 22. Dezember 2026: Die elf tiefen Verdunkelungen der „zu unruhigen“ Sterne, einzeln geprüft

Chris hat am 22. Dezember gefragt, ob das Paper nicht „wie Sie sehen, sehen Sie
nichts“ heißen müsste, und verlangt, die einzige verbliebene Chance auf einen
Fund ehrlich zu prüfen: die elf Sterne, die die Suche als „zu unruhig“
(Schwankung über 2 %) nie erfasst hat und die in allen drei Farben um mehr als
10 % dunkler wurden (Gutachten, Befund G-048; Paper, Abschnitt 4.7 und Tabelle
E.3). Dieser Eintrag hält fest, was geprüft wurde und was herauskam.

**Alles hier ist nachträglich (post hoc).** Kein Plan deckt diese Prüfung. Die
Größen, Schwellen und Vergleiche habe ich festgelegt, während ich die
Messreihen vor mir hatte. An den festgeschriebenen Regeln, an den 13 Kandidaten
und am Nenner ändert sich nichts. Es wurde nichts gekauft.

## Ergebnis in einem Satz

Unter den elf ist kein unerklärter Fall: Alle elf sind schnell rotierende,
magnetisch sehr aktive Sterne, deren Helligkeit sich mit der Fleckenbedeckung
über Monate bis Jahre ändert; mindestens vier sind nach ihrer Bewegung junge
Sterne (Gruppen Columba und AB Doradus), einer ist ein bedeckender
Doppelstern, zwei weitere sind wahrscheinlich enge Doppelsterne.

Ein „Fund“ im Sinn von Boyajians Stern ist das nicht. Was bleibt, ist eine
saubere Einordnung: Die tiefsten Verdunkelungen der ganzen Stichprobe haben
eine bekannte Ursache, und das lässt sich mit zwei unabhängigen Instrumenten
zeigen.

## Was geprüft wurde

| Prüfung | Daten | Ergebnis |
|---|---|---|
| Ist die Verdunkelung ein Fehler der Gaia-Auswertung? | Gaias eigene Auswahl der Durchgänge (EPOCH_FLAGS_VARI); Einzelphotometrie der älteren Fassung DR3 | Nein. Bei neun Sternen hat Gaia alle Einträge der tiefen Besuche selbst benutzt, sonst mindestens 67 %. Für die sieben Sterne mit DR3-Photometrie stimmen beide Fassungen je Durchgang überein (Korrelation 0,98 bis 1,00). |
| Sieht ein anderes Instrument im Sichtbaren dasselbe? | ASAS-SN, V-Band, 2014 bis 2018 (neun Sterne) | Ja, soweit die Genauigkeit reicht: Korrelation mit Gaia G im Median 0,72. ASAS-SN endet 2018, also vor dem tiefsten Stand der späten Verdunkelungen. |
| Welche Farbe hat die Schwankung? | Gaia BP gegen RP über alle Besuche | 1,26 bis 1,48 (Median 1,35). Flecken: 1,2 bis 1,5. Staub wie im interstellaren Raum: 1,66. Undurchsichtiger Körper: 1. |
| Was sieht das Infrarot? | NEOWISE, 4,6 µm, zweimal im Jahr, 2014 bis 2024 | Bei acht von elf folgt das Infrarot der Verdunkelung mit 0,16 bis 0,39 ihrer Tiefe (Median 0,31). Flecken lassen 0,31 bis 0,39 erwarten, Staub 0,03, ein undurchsichtiger Körper 1. Bei drei Sternen ist die Steigung nicht signifikant (einer ist mit seinem Begleiter vermischt, zwei schwanken schneller, als NEOWISE misst). |
| Wie schnell drehen sich die Sterne? | TESS, 2 bis 6 Sektoren je Stern | Perioden von 0,42 bis 6,6 Tagen. Gaias Periode von 31 Tagen für 5570338906629079936 ist falsch (TESS 4,2, VSX 4,1 Tage). |
| Sind es Röntgenquellen? | ROSAT, Katalog 2RXS | Zehn von elf, 6 bis 26 Bogensekunden neben dem Stern. log(L_X/L_bol) von −3,6 bis −2,9: der Bereich, in dem die Röntgenleuchtkraft junger oder schnell rotierender Sterne gesättigt ist (−3). |
| Sind sie schon als veränderlich bekannt? | VSX | Acht haben einen Eintrag innerhalb von 18 Bogensekunden: ROT, RS, TTS/ROT, E/RS, einmal nur „VAR“. Ein neunter Eintrag liegt 34 Bogensekunden neben seinem Stern. |
| Doppelsterne? | Streuung der Radialgeschwindigkeit in Gaia DR4; Nachbarn in 15 Bogensekunden | Drei Sterne streuen um 30 bis 46 km/s. Einer hat einen Begleiter in 8,6 Bogensekunden mit gleicher Entfernung und Bewegung. |
| Junge Sterne? | Raumbewegung gegen die Gruppen aus Gagné u. a. (2018) | Vier der sechs Sterne mit ruhiger Radialgeschwindigkeit liegen in Ort (4 Streuungen) und Geschwindigkeit (3 km/s) bei Columba (drei) oder AB Doradus (einer). Im Nenner des Papers tun das 141 von 21.098 Sternen (0,67 %), unter allen 212 „zu unruhigen“ Sternen mit Radialgeschwindigkeit 59 (28 %). |

## Die elf Sterne einzeln

| Gaia DR4 | TESS-Periode (Tage) | BP/RP | W2 gegen G | log L_X/L_bol | VSX | Einordnung |
|---|---|---|---|---|---|---|
| 5570338906629079936 | 4,16 | 1,34 | 0,34 ± 0,05 | −3,5 | TTS/ROT | Fleckenzyklus eines jungen Sterns: stetige Verdunkelung 2016 bis 2020, im Infraroten mitgemacht, bis 2024 wieder erholt. Bewegung wie Columba. VSX: TTS/ROT, K0V. |
| 3183414542727824896 | 2,92 | 1,33 | 0,39 ± 0,03 | −3,6 | – | Wie der erste: Verdunkelung um 20 % von 2016 bis 2019, im Infraroten mitgemacht, danach Erholung. Geschwindigkeit wie AB Doradus, Ort am Rand (4,0 Streuungen). |
| 3402663135604113920 | 0,42 | 1,37 | 0,16 ± 0,02 | −3,1 | ROT | Sehr schneller Rotator (0,42 Tage, Linienbreite 99 km/s), Radialgeschwindigkeit streut um 46 km/s (enger Doppelstern oder Messfehler bei so breiten Linien). Die zwei tiefen Besuche liegen am dunklen Ende einer Aufhellung um 30 % über fünf Jahre. |
| 2580008196400260224 | 6,57 | 1,48 | 0,38 ± 0,09 | −3,5 | RS | Aktiver K-Stern (Gaia DR3: RS-CVn-Typ), langsame Verdunkelung, zwei tiefe Besuche am Ende der Reihe; im Infraroten bis 2024 rund 3 % dunkler geblieben. |
| 65119748682966912 | 6,11 | 1,43 | 0,04 ± 0,09 | – | ROT | Fleckenstern mit 6,1 Tagen Rotation und 5 bis 7 % Hub in TESS; die tiefen Besuche sind schnelle Wechsel, kein langes Ereignis (deshalb kein Signal in NEOWISE). Bewegung wie AB Doradus. Einziger ohne ROSAT-Quelle. |
| 4896343707641120384 | 1,37 | 1,31 | 0,36 ± 0,05 | −3,4 | VAR | HD 27679, G-Stern, 1,4 Tage Rotation. Stetige Verdunkelung seit 2016, im Infraroten bis 2022 fortgesetzt, danach Umkehr: ein Zyklus von mehr als zehn Jahren. Bewegung wie Columba. |
| 3224016964521247616 | 3,21 | 1,38 | 0,20 ± 0,06 | −2,9 | ROT (34″ entfernt) | Aktiver K-Stern, 3,2 Tage. Tiefe Besuche 2015, danach Erholung über zwei Jahre. Bewegung wie Columba. |
| 1972437209282328448 | 0,63 | 1,39 | 0,33 ± 0,16 | −2,9 | ROT | Sehr schneller Rotator (0,63 Tage) in einem Mehrfachsystem (Begleiter in 8,6 Bogensekunden mit gleicher Bewegung, RUWE 3,1). Verdunkelung 2016 bis 2018, danach Erholung. NEOWISE, TESS und ASAS-SN sehen beide Sterne zusammen. |
| 864798399559046144 | 3,22 | 1,35 | 0,29 ± 0,05 | −3,5 | – | Spektroskopischer Doppelstern (Radialgeschwindigkeit streut um 38 km/s), 3,2 Tage Rotation: RS-CVn-artig. Stufe nach unten 2018, im Infraroten mitgemacht. |
| 260856423570080384 | 0,47 | 1,26 | 0,25 ± 0,07 | −2,9 | ROT | Sehr schneller Rotator (0,47 Tage). Schwankung über Jahre um 19 %, im Infraroten mitgemacht. |
| 1246567017319487104 | 1,83 | 1,34 | −0,02 ± 0,11 | −3,0 | E/RS | HIP 68549, in VSX ein bedeckender RS-CVn-Stern mit 3,665 Tagen. TESS zeigt 12 bis 18 % Hub je Umlauf: Die tiefen Besuche sind Phasen dieser Lichtkurve, kein Ereignis. Hätte in Schritt 2 als Bedecker herausfallen sollen, steht aber nicht in Gaias Liste. |

Blätter mit allen Messreihen: `ergebnisse/unruhige/alle_elf.pdf` (je Stern Gaia,
ASAS-SN und NEOWISE oben, TESS unten).

## Was das für das Paper heißt

1. Abschnitt 4.7 beschrieb die elf Sterne bisher ohne Prüfung und ließ offen, ob
   Flecken, junge Sterne mit Staub oder unerkannte Paare dahinterstecken. Das
   ist jetzt entschieden, soweit die Daten reichen: Flecken auf sehr aktiven
   Sternen. Staub und undurchsichtige Körper schließt das Infrarot bei acht
   Sternen aus.
2. Neu für die Gruppe als Ganzes: Die 783 ausgeschlossenen Sterne sind zu einem
   großen Teil junge Sterne (28 % mit der Bewegung einer jungen Gruppe gegen
   0,67 % im Nenner).
3. Eine Schwäche von Schritt 2 wird sichtbar: HIP 68549 ist ein bedeckender
   Doppelstern, den Gaia nicht als solchen führt. Schritt 2 entfernt nur, was
   Gaia kennt.
4. Die Textbausteine, Zahlen, die Abbildung und die Quellen liegen in
   `paper/umbau/unruhige/`. Eingebaut werden sie im Schreib-Thread, weil dort
   gerade dieselben Dateien geändert werden.

## Was nicht geprüft werden konnte

- **Literatur je Stern.** SIMBAD und VizieR sind seit einem Sicherheitsvorfall
  am Datenzentrum in Straßburg abgeschaltet; die Ausweichserver in Harvard und
  Südafrika antworteten am 22. Dezember nicht. Ob einzelne Sterne schon als
  Mitglieder junger Gruppen oder mit Lithium-Messungen veröffentlicht sind,
  weiß ich deshalb nicht. Die Volltextsuche von NASA ADS verlangt eine
  Mensch-Prüfung und wurde nicht benutzt.
- **Gruppenzugehörigkeit.** Der Vergleich der Raumbewegung ist ein
  Anhaltspunkt, keine Mitgliedswahrscheinlichkeit (dafür gibt es das Programm
  BANYAN Σ, das hier nicht gelaufen ist), und ohne Spektren (Lithium) kein
  Altersnachweis.
- **Der Verlauf nach 2020 im Sichtbaren.** ASAS-SN endet in der benutzten
  Datenbank 2018. Für die Zeit danach gibt es hier nur NEOWISE.
- **Flares.** Die Zählung aus TESS ist zu grob (hängt vom Takt ab, zählt bei
  schnellen Rotatoren steile Flanken mit) und wird nicht benutzt.

## Dateien

| Datei | Inhalt |
|---|---|
| `code/unruhige_abruf.py` | holt ASAS-SN, TESS, NEOWISE, DR3-Photometrie, Gaias Auswahl der Durchgänge, Nachbarn |
| `code/unruhige_pruefung.py` | rechnet alle Größen je Stern und zeichnet die Blätter |
| `code/unruhige_gruppen.py` | Vergleich der Raumbewegung mit dem Nenner und mit allen „zu unruhigen“ Sternen |
| `ergebnisse/unruhige/pruefung.csv`, `pruefung.log` | eine Zeile je Stern, alle Größen |
| `ergebnisse/unruhige/gruppen.log` | Zahlen zu den Bewegungsgruppen |
| `ergebnisse/unruhige/kataloge_roentgen_vsx.csv`, `kataloge_abfrage_2026-12-22.md` | VSX und ROSAT je Stern, mit Mitschrift der Abfragen |
| `ergebnisse/unruhige/tess_sektoren.csv` | Periode und Hub je TESS-Sektor |
| `ergebnisse/unruhige/blatt_*.png`, `alle_elf.pdf` | Blätter |
| `daten/unruhige/` | geladene fremde Messreihen (nicht im Archiv); `banyan_gruppen.csv` aus der Tabelle der Gruppen in Gagné u. a. (2018) |

## Nachtrag vom 22.12.2026, 16:25 Uhr MEZ

Diesen Nachtrag schreibe ich aus dem Thread, der das Paper schreibt. Beim Einbau ins
Paper habe ich die Bausteine nachgeprüft und dabei einige Angaben dieses Eintrags
berichtigt oder ergänzt. Die Einzelheiten stehen in
[`2026-12-22_nachpruefung_und_einbau_der_elf.md`](2026-12-22_nachpruefung_und_einbau_der_elf.md),
Abschnitte 3 bis 5; wo sich beide Einträge widersprechen, gilt jener. Alles ist
nachträglich (post hoc).

- **Begleiter.** Die Suche nach Nachbarn reichte hier bis 15 Bogensekunden. Bis 60
  Bogensekunden haben drei der elf Sterne einen Begleiter mit gleicher Entfernung und
  Bewegung: 1972437209282328448 (8,6 Bogensekunden, schon oben genannt),
  1246567017319487104 (20,8 Bogensekunden) und 3224016964521247616 (33,8
  Bogensekunden). Zwei der Begleiter sind selbst Sterne der Stichprobe; in den fünf
  tiefen Besuchen ihres Nachbarn verdunkeln sie nicht mit.
- **Zuordnung bei 3224016964521247616.** Der VSX-Eintrag in 34 Bogensekunden (ROT,
  3,15 Tage) gehört zum Begleiter 3224017823514705920, nicht zum Stern. TESS trennt die
  beiden nicht (die Sektoren geben 0,57 bis 11,5 Tage); für den Stern selbst nennt Gaia
  2,88 Tage. Die ROSAT-Quelle liegt näher am Begleiter (14 gegen 22 Bogensekunden).
- **Zuordnung bei 1972437209282328448.** Die Periode von 0,63 Tagen gehört zum
  unaufgelösten Paar, und die ROSAT-Quelle liegt näher am Begleiter (3 gegen 10
  Bogensekunden). Im Paper steht deshalb "zehn rotieren schnell" und nicht "alle elf".
- **Bewegungsgruppen.** Vier von sechs ist gegenüber den ausgeschlossenen Sternen
  selbst (59 von 212, 28 %) nicht signifikant (Wahrscheinlichkeit 0,05). Die Aussage,
  die ausgeschlossenen Sterne seien überwiegend jung, ist damit nicht belegt; im Paper
  steht sie nicht.
- **Infrarotfarben.** K − W3 der zehn von WISE getrennten Sterne liegt beim 74. bis 97.
  Perzentil vergleichbarer Sterne: ein kleiner, aber durchgehender Unterschied, dessen
  Ursache offen bleibt.

Am Ergebnis dieses Eintrags ändert das nichts: Keiner der elf Sterne braucht eine
andere Erklärung als Flecken.

## Nachtrag vom 22.12.2026, 19:14 Uhr MEZ

Auch diesen Nachtrag schreibe ich aus dem Thread, der das Paper schreibt. Die zweite
Nachprüfung des Gutachters hat das Ergebnis dieses Eintrags ("kein unerklärter Fall,
alle elf sind sehr aktive Fleckensterne") in mehreren Punkten überholt. Maßgeblich ist
der Eintrag `2026-12-22_zweite_nachpruefung_einordnung_der_elf.md`:

- Die elf Fälle sind nicht eine Art von Ereignis. Vier Sterne waren über Monate
  dunkler, fünf erreichen 10 % nur in den Minima ihrer Rotation, einer ist offen.
- Die tiefen Besuche von 3224016964521247616 sind von ASAS-SN und NEOWISE nicht
  bestätigt und vermutlich ein Messfehler der frühen Gaia-Photometrie. Für die anderen
  zehn bleibt es bei Sternflecken.
- Bei 3402663135604113920 ist die Infrarot-Steigung mit 0,16 ± 0,02 halb so groß wie
  für Flecken erwartet; das Infrarot bestätigt oder widerlegt Flecken dort nicht.
- HIP 68549 zeigt in TESS keine Bedeckungen (unter 1 %); "bedeckend" steht nur im VSX.
- "Zehn Röntgenquellen" war zu fest: sechs liegen innerhalb von 10 Bogensekunden, zwei
  weitere in 16 und 26, bei zwei Paaren liegt die Quelle näher am Begleiter. Nach
  chromosphärischem Index oder Röntgenquelle sehr aktiv sind neun der zehn.

## Nachtrag vom 22.12.2026, 21:51 Uhr MEZ

Der Nachtrag von 19:14 Uhr nennt einen der elf Sterne (3224016964521247616)
"nicht bestätigt" und seine tiefen Besuche vermutlich einen Messfehler der
frühen Gaia-Photometrie. Das ist zurückgenommen: Der Vergleich mit ASAS-SN
und NEOWISE hatte die Rotationsphase des Sterns nicht eingerechnet. Der Stern
gilt jetzt als offen; die Zählung ist vier monatelang dunklere Sterne, fünf
Rotationsminima und zwei offene Fälle. Nach chromosphärischem Index oder
Röntgenquelle sehr aktiv sind zehn der elf. Maßgeblich ist der Eintrag
`2026-12-22_dritte_nachpruefung_rotationsphase.md`.

## Nachtrag vom 22.12.2026, 23:10 Uhr MEZ

Auch diesen Nachtrag schreibe ich aus dem Thread, der das Paper schreibt. Die
elf Sterne liegen in G um mehr als 10 % unter ihrer Grundlinie, nicht "in allen
drei Farben": Das Auswahlkriterium verlangte in BP und RP nur mindestens 0,30
der Tiefe in G. Im Median sind sie in G 10 bis 16 % tief, in BP 10 bis 18 %, in
RP 9 bis 13 %, und bei sieben liegt RP unter 10 %. Die Steigungen im Infraroten
sind nicht um die dokumentierten Nullpunktfehler von NEOWISE berichtigt (bis
1,4 %).

Maßgeblich ist der Eintrag
`2026-12-22_fremdes_gutachten_und_vierte_nachpruefung.md`.
