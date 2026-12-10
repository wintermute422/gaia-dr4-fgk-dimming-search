# Literaturübersicht: Was andere schon wissen und wo unsere Lücke liegt

Stand: 10. Dezember 2026. Grundlage sind 56 Bewertungsbögen im Ordner `boegen/`.
Welche Arbeit wann und wie gelesen wurde, steht in `leseliste.md`.

Diese Übersicht fasst zusammen, was die Arbeiten zeigen, wie sie zusammenhängen und
was das für unsere Suche bedeutet. Einzelheiten und Fundstellen stehen in den Bögen.
Wo etwas meine eigene Einschätzung ist und nicht in einer Arbeit steht, sage ich es dazu.

## Das Wichtigste in Kürze

1. **Unsere Lücke gibt es.** Keine der gelesenen Arbeiten durchsucht eine vollständige
   Stichprobe naher sonnenähnlicher Sterne nach flachen Verdunkelungen (unter 5 Prozent),
   nach längeren Aufhellungen und nach langsamen Trends unter 1 Prozent pro Jahr, und
   keine gibt dafür eine Häufigkeit an.
2. **Die Lücke hat drei Ränder, die wir im Paper offen nennen müssen.** Unter
   rund 315.000 Sternen von Kepler und K2 fiel beim Ansehen der Lichtkurven kein zweiter
   Stern wie Tabbys Stern auf (tiefe Ereignisse sind also selten). Langsame Trends unserer Größe sind von gewöhnlichen Magnetzyklen kaum zu
   unterscheiden. Und zwei andere Projekte arbeiten bereits mit den DR4-Messreihen.
3. **Farbe allein beweist nichts.** Röter beim Dunklerwerden passt zu Staub, aber
   genauso zu Sternflecken. Gleich stark in allen Farben ("grau") passt zu einem festen
   Körper, aber auch zu grobem Staub.
4. **Die größte technische Baustelle ist die Reinigung der Messreihen.** Die maßgebliche
   Arbeit zur DR4-Photometrie erscheint erst 2027. Die Regel, welche Einzelmessungen wir
   verwerfen, müssen wir aus der Dokumentation und aus den Daten selbst begründen.
5. **Zwei Zahlen im Laborbuch waren ungenau** und sind berichtigt (siehe unten).

## 1. Tabbys Stern: Was als gesichert gilt

**Die Verdunkelungen.** Boyajian u. a. 2016 fanden im Kepler-Datensatz zehn Einbrüche
zwischen 0,2 und 21 Prozent, unregelmäßig, über Tage bis Wochen. Der Stern ist ein
gewöhnlicher F-Stern ohne zusätzliche Wärmestrahlung. Das ist die bestbelegte Arbeit der
ganzen Liste.

**Das langsame Verblassen.** Montet & Simon 2016 zeigten, dass der Stern in den vier
Kepler-Jahren zusätzlich um rund 3 Prozent dunkler wurde: zuerst 0,34 Prozent pro Jahr,
dann 2,5 Prozent in 200 Tagen. Von 548 Vergleichssternen verhielt sich keiner so. Simon
u. a. 2018 fanden später in Bodendaten 0,6 Prozent pro Jahr, aber auch Phasen, in denen
der Stern wieder heller wurde. Das Verblassen läuft also nicht stetig.

**Das Jahrhundert-Verblassen ist umstritten.** Schaefer 2016 las aus alten Fotoplatten
ein Verblassen über hundert Jahre. Hippke u. a. 2016 und Lund u. a. 2016 halten das für
einen Sprung in den Plattendaten. Castelaz u. a. 2018 stützen Schaefer mit anderen
Platten, aber schwach. Für uns folgt daraus nichts Festes.

**Die Farbe.** Die Einbrüche sind im blauen Licht tiefer als im roten (Boyajian u. a.
2018, Deeg u. a. 2018, Bodman u. a. 2018). Das spricht für feinen Staub und gegen einen
festen Körper. Das Verhältnis schwankt aber von Einbruch zu Einbruch zwischen etwa 1,7
und 3,1 und hängt stark davon ab, welche Grundhelligkeit man annimmt.

**Die heutige Deutung.** Staub auf einer gestreckten Bahn, etwa von zerfallenden Kometen
(Wyatt u. a. 2018). Dasselbe Modell erklärt Einbrüche und Verblassen gemeinsam. Ein
möglicher großer Begleiter ist nur schwach belegt (Madurga-Favieres u. a. 2026).

**Wo sich die Arbeiten widersprechen.** Beim langsamen Verblassen ist die Farbe
umstritten: Meng u. a. 2017 und Davenport u. a. 2018 finden ungewöhnlich groben Staub,
Schaefer u. a. 2018 ganz normalen. Dass der Stern 2018 bis 2020 wieder heller wurde, wie
es unsere Gaia-Auswertung andeutet, habe ich in keiner Arbeit als Langzeitkurve gefunden.
Das wäre nachzusuchen, bevor wir es als neu bezeichnen.

## 2. Die Suchen nach ähnlichen Sternen

| Suche | Sterne | Was gesucht wurde | Gefunden | Häufigkeit angegeben? |
| --- | --- | --- | --- | --- |
| Tzanidakis u. a. 2025 (ZTF) | 63 Millionen | Einbrüche, praktisch erst ab 10 Prozent | 81 | nein |
| JoHantgen u. a. 2025 (ASAS-SN) | 5,1 Millionen | Einbrüche ab etwa 24 Prozent | 19 | nein |
| Petz & Kochanek 2025, Petz u. a. 2025 | 15 Millionen | Trends ab etwa 3 Prozent pro Jahr | 1.208 | nein |
| Schmidt 2019 und 2022 | 2,7 Millionen | Einbrüche nach Augenschein | 30 | nur roh |
| gaia-dr4-fading-stars (Projektseite) | 403 Millionen vorgewählt | Verdunkelung ab etwa 24 Prozent, lang | 76 | nein |
| gaia-dr4-boyajian-analogues (Projektseite) | 1,37 Millionen vorgewählt | Einbrüche ab 5 Prozent | 7 | Obergrenze |
| **Unsere Suche** | 40.805, vollständig bis 100 Parsec | ab 2 Prozent, dazu Aufhellungen und Trends ab 0,2 Prozent pro Jahr | offen | ja, mit Einsetz-Test |

Was diese Suchen gemeinsam haben: Sie nehmen sehr viele, meist weit entfernte Sterne und
suchen nach tiefen Ereignissen. Fast keine prüft mit eingesetzten künstlichen Ereignissen,
wie viel sie übersieht, und deshalb nennt fast keine eine Häufigkeit. Tzanidakis u. a.
schreiben selbst, ihre Auswahl sei dafür zu verwickelt. Rund 90 Prozent ihrer
Rohkandidaten waren Messfehler.

Petz & Kochanek schreiben wörtlich, langsamere Änderungen als ihre Grenze bräuchten
deutlich bessere Daten. Gaia liefert solche Daten. Sie halten ihre Hauptreihen-Funde
überwiegend für besonders starke Magnetzyklen kühler Sterne, nicht für Staub.

**Bekannte Einzelfälle** zeigen, was hinter einem Fund stecken kann: ein Begleiter mit
Staubscheibe (Gaia17bpp, Tzanidakis u. a. 2023), der Zusammenstoß zweier Planeten
(ASASSN-21qj, Kenworthy u. a. 2023), junge Sterne mit Scheibe (Ansdell u. a. 2016) und ein
Stern mit regellosen flachen Einbrüchen ohne Erklärung (Rappaport u. a. 2019). ASASSN-24fw
wurde fast farblos um den Faktor 40 dunkler, verursacht durch groben Staub
(Forés-Toribio u. a. 2025).

**Die zwei DR4-Projekte.** Beide stammen von einem KI-Agenten, sind nicht begutachtet und
ich kenne sie nur aus einer Zusammenfassung ihrer Projektseiten. Sie suchen tiefer als wir
(ab 5 beziehungsweise 24 Prozent), nicht entfernungsbegrenzt, und geben keine Häufigkeit
für eine vollständige Stichprobe an. Die Schlagzeile "erste Dipper-Suche in DR4" gehört
ihnen. Unsere Abgrenzung bleibt bestehen.

## 3. Der normale Hintergrund: Was Sterne von selbst tun

**Magnetzyklen.** Montet u. a. 2017 untersuchten 3.845 sonnenähnliche Kepler-Sterne. 463
davon, also 12 Prozent, änderten ihre Helligkeit über Jahre im Promillebereich. Bei 68
Prozent davon überwiegen dunkle Flecken: Der Stern wird dunkler, wenn er aktiver wird.
Langsam drehende Sterne wie die Sonne werden dagegen heller, wenn sie aktiver werden. Die
Grenze liegt bei einer Drehung in etwa 24 Tagen.

Wichtig für uns: Montet u. a. haben geradlinige Trends absichtlich verworfen, weil ein
schwacher Nachbarstern sie vortäuschen kann. Ihre Arbeit sagt also nichts darüber, wie
häufig stetige Trends sind. Genau danach sucht unsere dritte Zusatzsuche.

**Der DR4-Katalog der Zyklen.** Distefano u. a. 2026 führen 3,1 Millionen
"Zyklus-Kandidaten". Gesucht wurde eine Welle mit 200 bis etwa 1.400 Tagen Länge in
Messreihen von 1.866 Tagen. Ein stetiger Trend sieht darin aus wie eine sehr lange Welle,
und die Autoren schließen das ausdrücklich nicht aus. Ihre Zykluslängen stimmen mit
Kepler, ZTF und ASAS-SN nicht besser überein als der Zufall. Belastbarkeit für Zyklen:
gering. Unsere Trendsuche ist damit nicht überholt, aber jeder Trendkandidat muss gegen
diesen Katalog geprüft werden. Das steht schon im Zusatzplan.

**Flares.** Kurze Ausbrüche sind blau und dauern Minuten bis Stunden. Distefano u. a. 2026
finden in Gaia DR3 3.217 Flares auf 2.818 Sternen. DR4 führt 89.355 Flare-Sterne in einer
eigenen Tabelle. Kurze Aufhellungen sind also abgedeckt. Für längere Aufhellungen ruhiger
sonnenähnlicher Sterne habe ich weiterhin keine systematische Suche gefunden.

**Keine Gaia-Tabelle für unsere Frage.** Unter den 36 Klassen veränderlicher Sterne in
DR4 (Chornay u. a. 2026) gibt es keine für Dipper, Trends oder lange Aufhellungen.
Chornay u. a. warnen außerdem: Bei hellen, ruhigen Sternen sehen einzelne zu dunkle
Fehlmessungen aus wie Verdunkelungen. Das trifft genau unsere Sterne.

## 4. Was die Farbe aussagt und was nicht

- **Die Zahl 1,66 stimmt.** So viel stärker schwächt gewöhnlicher Staub das blaue
  Gaia-Band gegenüber dem roten (Casagrande & VandenBerg 2018, nachgerechnet aus ihrer
  Tabelle 2). Wang & Chen 2019 messen 1,70. Im Paper schreiben wir "1,66 bis 1,70". Der
  Wert im festgeschriebenen Zusatzplan bleibt unverändert.
- **Tabbys Stern läge in den Gaia-Farben bei etwa 1,3 bis 2,2.** Das ist meine Umrechnung
  aus den gemessenen Farben, keine Zahl aus einer Arbeit.
- **Röter heißt nicht Staub.** Ein kühler Sternfleck macht den Stern ebenfalls dunkler
  und röter, in ähnlichem Verhältnis (Boyajian u. a. 2018; Distefano u. a. 2023).
- **Grau heißt nicht fester Körper.** Grober Staub schwächt alle Farben gleich. Und ein
  fester Körper ist nicht exakt grau, weil der Sternrand röter ist als die Mitte: Das
  Verhältnis läge bei etwa 1,06 statt 1.
- **Blau und Rot können gemeinsam täuschen.** Bei rund fünf Millionen Sternen schwanken
  das blaue und das rote Gaia-Band gemeinsam, weil ein Nachbarstern in 1 bis 2
  Bogensekunden Abstand je nach Blickrichtung des Satelliten mitgemessen wird (Maíz
  Apellániz u. a. 2023). Unsere Drei-Farben-Regel ist deshalb eine notwendige, aber keine
  hinreichende Probe.

Folge für das Paper: Die Farbe ordnet Kandidaten, sie entscheidet nichts. Das passt zu
unserer Regel, keine Deutung über das Gemessene hinaus zu geben.

## 5. Was wir über die DR4-Messreihen wissen

- Zeitraum 25. Juli 2014 bis 20. Januar 2020, im Mittel 60 Durchgänge je Stern, davon
  typisch 41 mit blauer und 37 mit roter Messung (Gaia Collaboration 2026; Fabricius
  u. a. 2026). Das passt zu unseren 37 Besuchen.
- **Die Messreihen im Archiv sind nicht vorgereinigt.** Das Gaia-Team stellt aber eine
  eigene Liste bereit, welche Einzelmessungen es selbst benutzt hat (`vari_epoch_flags`).
- **Die angegebenen Messfehler haben einen bekannten Mangel.** Den Wortlaut konnte ich
  nicht lesen. Wir tun gut daran, die Streuung wie bisher aus den Daten selbst zu
  bestimmen.
- **Unsere Sterne liegen im schwierigsten Helligkeitsbereich.** Bei hellen Sternen
  verkürzt Gaia die Belichtung in mehreren Stufen, und jede Stufe wird getrennt geeicht.
- **Scheinsignale durch Nachbarsterne und Blickrichtung** erreichen 5 bis 40 Prozent,
  bei hellen Sternen weniger, aber nicht null (Holl u. a. 2023). Die Arbeiten nennen
  dafür Prüfgrößen, aber keine einheitliche Schwelle: 0,42, 0,7 und 0,5 bis 0,8 für
  dieselbe Größe. Alle sind für wiederkehrende Signale gebaut, nicht für einzelne
  Einbrüche.
- **Die Arbeit zur DR4-Photometrie (Evans u. a.) erscheint erst 2027.** Eine Tabelle der
  Messgenauigkeit je Durchgang gibt es bis dahin nicht.

### Bausteine für die Regel "welche Einzelmessungen zählen"

Diese Regel ist Schritt 1 des Analyseplans und noch offen. Die Literatur liefert kein
fertiges Rezept, aber vier Bausteine. Das ist ein Vorschlag, noch keine Festlegung:

1. Die Liste des Gaia-Teams übernehmen: nur Messungen, die es selbst benutzt hat.
2. Durchgänge mit eindeutigen Störungshinweisen verwerfen (tote Pixelspalten, verfehlte
   Position, gescheiterte Eichung, Lageproblem des Satelliten). Die Bedeutung der
   Hinweise kenne ich bisher nur aus einer Zusammenfassung der Dokumentation. Sie muss
   vor dem Festschreiben am Wortlaut geprüft werden.
3. Je Durchgang prüfen, ob Blau plus Rot zum Gesamtlicht passt. Bei der Flare-Suche
   verwarf diese Probe 1.955 von 5.172 Kandidaten.
4. Die Belichtungsstufe als Begleitspalte führen und Ereignisse prüfen, die mit einem
   Wechsel zusammenfallen.

Die beiden häufigen Hinweiswerte 8756 und 9908 unterscheiden sich nach meiner Zerlegung
nur darin, welche Sternfarbe bei der Auswertung angenommen wurde. Für helle Sterne ist das
laut Riello u. a. 2021 unkritisch. Ein Bestandteil ("auffällig hohe Werte") ist in beiden
gesetzt und noch ungeklärt.

## 6. Unsere Lücke, ehrlich gezeichnet

**Was neu wäre:**
- eine vollständige, entfernungsbegrenzte Stichprobe statt Millionen ferner Sterne,
- Verdunkelungen ab 2 Prozent statt ab 5 bis 24 Prozent,
- eine Häufigkeit oder Obergrenze, gestützt auf den Einsetz-Test,
- längere Aufhellungen als eigenes Ereignis,
- stetige Trends zwischen 0,2 und 3 Prozent pro Jahr, mit Farbe.

**Die Vorbehalte:**
- **Kepler war früher da, hat aber anders gesucht.** Tabbys Stern fiel unter rund
  150.000 Kepler-Sternen beim Ansehen der Lichtkurven auf. LaCourse 2016 berichtet, dass
  die Durchsicht von rund 165.000 weiteren Sternen der Folgemission K2 kein Gegenstück
  ergab, auch nicht bis Ende 2017. Das war eine Durchsicht von Hand nach Sternen mit
  tiefen, auffälligen Einbrüchen, ohne Einsetz-Test und ohne Angabe, ab welcher Tiefe
  etwas aufgefallen wäre. Belegt ist damit: Tiefe Ereignisse sind selten, grob einer
  unter einigen hunderttausend Sternen. Nicht belegt ist, dass flache oder lange
  Ereignisse dort ausgeschlossen wurden. K2 beobachtete jedes Feld nur rund 80 Tage und
  kann Ereignisse von 100 Tagen und mehr kaum zeigen (meine Anmerkung). Der Vorbehalt
  ist also schwächer, als ich ihn zuerst gezeichnet hatte: Kepler begrenzt die tiefen
  Ereignisse, nicht unseren Bereich. Unser Beitrag ist die bezifferte Trefferquote, die
  Nähe der Sterne und der lange Zeitraum.
- **Die Erwartung ist klein.** Nach dem Modell von Wyatt u. a. 2018 wäre in 40.805
  Sternen etwa ein Stern mit 1 Prozent Verdunkelung zu erwarten. Das ist eine grobe
  Umrechnung von mir. Ein Ergebnis "nichts gefunden, Obergrenze so und so" ist also
  wahrscheinlich und wäre trotzdem ein brauchbares Ergebnis.
- **Trends um 0,2 Prozent pro Jahr liegen in der Größe gewöhnlicher Magnetzyklen.** Wir
  können die Abgrenzung nur über Stetigkeit, Farbe und den DR4-Zykluskatalog versuchen.
- **Gaia sieht kurze Ereignisse fast nie.** Unser eigener Probelauf zeigt das: unter
  etwa 100 Tagen Dauer finden wir wenig.
- **Die zwei DR4-Projekte** können jederzeit nachlegen.

## 7. Was daraus für unsere Arbeit folgt

Nichts davon ändert die festgeschriebenen Pläne. Es betrifft die offenen Schritte
(Reinigung, Aussortieren, Text des Papers).

1. Regel für Einzelmessungen aus den vier Bausteinen oben in Zahlen fassen und Chris zur
   Entscheidung vorlegen.
2. Beim Aussortieren zusätzlich prüfen: Nachbarsterne innerhalb weniger Bogensekunden,
   Blickrichtung des Satelliten, und die Eigenbewegung. Nahe Sterne wandern schnell über
   den Himmel und können dabei an einem Hintergrundstern vorbeiziehen. Petz & Kochanek
   schließen deshalb Sterne über 0,1 Bogensekunden pro Jahr aus. Bei uns betrifft das
   viele Sterne, also prüfen wir statt auszuschließen.
3. Trendkandidaten gegen den DR4-Zykluskatalog und dessen Farbangabe halten.
4. Im Paper "1,66 bis 1,70" schreiben, die Farbe nur als Ordnungsmerkmal verwenden und
   die fehlende Photometrie-Arbeit als Einschränkung nennen.
5. Die Suchen in Abschnitt 2 als Vergleichstabelle ins Paper übernehmen.

## 8. Geprüfte und berichtigte Zahlen

| Aussage | Befund am Original |
| --- | --- |
| Montet u. a. 2017: "rund 4.000 Sterne, etwa 10 Prozent" | Genau: 3.845 Sterne, 463 mit Langzeitänderung, also 12 Prozent. Im Laborbuch berichtigt. |
| Distefano u. a. 2026: "364 Flares auf G-Sternen" | Die 364 sind nur die besonders starken Flares (Superflares) auf G-Sternen. Stand so in meiner Nachricht vom 9. Dezember, nicht im Laborbuch. |
| Distefano u. a. 2026: 3.217 Flares auf 2.818 Sternen | stimmt (DR3-Daten) |
| Staubverhältnis 1,66 | stimmt (3,374 geteilt durch 2,035 = 1,658) |
| Montet & Simon 2016: rund 3 Prozent in vier Jahren | stimmt |
| Simon u. a. 2018: 0,6 Prozent pro Jahr | stimmt (6,3 Tausendstel Größenklassen pro Jahr, 2015 bis 2017) |
| Bodman u. a. 2018: Blau zu Nahinfrarot 1,7 bis 3,1 | stimmt, gilt nach Abzug des langsamen Verblassens |
| Deeg u. a. 2018: "1,5- bis 2-mal tiefer im Blauen" | stimmt wörtlich |
| Petz u. a.: 15 Millionen Sterne, 1.208 Kandidaten, ab 3 Prozent pro Jahr | stimmt. Die dort genannten "240 Hauptreihensterne" ergeben nachgerechnet 230. |
| DR4: 3,1 Millionen Zyklus-Kandidaten, 89.355 Flare-Sterne | stimmt |
| Tzanidakis u. a. schreiben Schmidt "etwa 1 je Million" zu | Schmidt selbst nennt 4,9 und 11,2 je Million. Nicht übernehmen. |

## 9. Zur Arbeit von Kovačević u. a. 2026 und einem möglichen zweiten Paper

Die Arbeit schlägt vor, ungewöhnliche Lichtkurven daran zu erkennen, dass ihre
Änderungen in mehreren Farben auffällig gleichlaufen. Sie ist eine reine Simulation: 500
künstliche Lichtkurven in drei Klassen, die schon durch ihre Bauart trennbar sind. Eine
Fehlalarmrate an echten Sternen fehlt, und die Herleitungen stehen in einer noch
unveröffentlichten Arbeit. Belastbarkeit: gering.

Meine Einschätzung: Ein zweites Paper könnte genau diese Lücke füllen, also die
Kennzahlen an echten Gaia-Messreihen bekannter Sternklassen eichen. Die Risiken sind,
dass 37 Messpunkte dafür zu wenig sind und dass die Autoren selbst schneller sind. Der
Befund von Maíz Apellániz u. a. (Blau und Rot schwanken gemeinsam durch Nachbarsterne)
wäre dort die wichtigste Fehlalarmquelle. Beschlossen ist nichts. Ich schlage vor,
darüber erst zu entscheiden, wenn das erste Paper steht.

## 10. Nachgelesen am 10. Dezember: sechs weitere Arbeiten

Ein Kernbefund verschiebt sich: Der Kepler-Vorbehalt ist nach LaCourse 2016 schwächer
(Abschnitt 6). Sonst ändert sich nichts. Was dazukommt:

- **LaCourse 2016** im Original: eine Durchsicht von Hand, rund 165.000 K2-Sterne, kein
  Gegenstück zu Tabbys Stern. Einordnung in Abschnitt 6.

- **Wright 2018** hält nach den Farbmessungen alle Erklärungen mit rein undurchsichtigen
  Körpern für ausgeschlossen. Gegen Kometen spricht, dass während eines Einbruchs kein
  zusätzliches Gas zu sehen ist. Das ist die knappste zitierbare Übersicht.
- **Marshall u. a. 2023** deuten ASASSN-21qj als zerbrochenen Kometen statt als
  Planetenzusammenstoß (Kenworthy u. a. 2023). Derselbe Stern, zwei Deutungen. Sie prägen
  den Namen "mature dippers" für alte Sterne mit solchen Einbrüchen. Das ist der passende
  Begriff für unser Paper. Zusätzliche Wärmestrahlung im Infraroten ist die beste
  unabhängige Gegenprobe.
- **Socas-Navarro 2026** findet, dass die Gruppen von Einbrüchen bei Tabbys Stern zu einer
  Wiederkehr alle rund 780 Tage passen. Belastbarkeit gering bis mittel (fünf Gruppen,
  eine einzige Gegenhypothese). Die zweite Wiederkehr um Mitte 2015 blieb vom Boden aus
  unbeobachtet. Gaia hat dort gemessen: 13 Besuche zwischen Dezember 2014 und Januar 2016,
  keiner unter dem Mittel. Das ist ein kleiner eigener Befund, der weder für noch gegen
  das Modell entscheidet, sich aber im Paper als Randnotiz eignet.
- **Zhu & Liu 2026** erklären den möglichen Begleiter von Tabbys Stern mit einem Planeten
  samt Ring. Ein einziger Durchgang, statistisch kaum vom einfachen Modell zu trennen.
- **Lucas u. a. 2024** suchen im Infraroten nach Änderungen um mehr als den Faktor 40 bei
  jungen Sternen und Riesen. Für uns kaum einschlägig.

## 11. Weiterhin nicht gelesen

- Distefano & Lanzafame 2020: nicht frei zugänglich, inhaltlich durch die beiden
  Nachfolgearbeiten abgedeckt.
- Evans u. a. und Eyer u. a. zu DR4: erst 2027.
- Die Projektseite gaia-dr4-boyajian-analogues im Wortlaut und der Wortlaut der
  DR4-Dokumentation zu den Hinweisen an Einzelmessungen.
- De u. a. 2023 und Schmidt 2019 kenne ich nur aus Kurzfassungen.
