# Fassung für arXiv und das Open Journal of Astrophysics, Anhang zur Prüfung

23. Dezember 2026, 12:55 Uhr MEZ. Kein neuer Bau des Papers: `paper/main.pdf`
bleibt der Bau von 11:59 Uhr MEZ. Dieser Eintrag betrifft die Form, in der das
Paper eingereicht wird, und einen neuen Anhang, der noch Entwurf ist. Zahlen,
Regeln, Schwellen und Programme der Auswertung sind unverändert.

## Kurzfassung

- Chris hat am 23.12. entschieden, wohin das Paper geht: in eine Zeitschrift,
  die für Autoren kostenlos oder günstig ist, und vorher zu arXiv.
  Astronomy & Astrophysics scheidet damit aus, weil dort für dieses Paper
  Seitengebühren anfielen. Der vorgeschlagene Weg ist: erst arXiv, danach das
  Open Journal of Astrophysics (OJAp), eine kostenlose, begutachtete
  Zeitschrift, die Arbeiten von arXiv übernimmt. Welche Zeitschrift es wird,
  hat Chris noch nicht abschließend bestätigt. Eingereicht wird nacheinander,
  nie bei zwei Zeitschriften zugleich.
- Das Paper lässt sich jetzt per Programm aus der bisherigen Fassung in die
  Stildatei des OJAp umsetzen. Der Wortlaut und alle Zahlen bleiben dabei
  gleich, das ist nachgeprüft (Abschnitt 3).
- Das OJAp verlangt bei KI-Einsatz eine Beschreibung, wie die Ergebnisse
  geprüft wurden. Dafür gibt es einen Entwurf für einen neuen Anhang F. Er ist
  noch nicht im Paper (Abschnitt 4).
- Hochgeladen oder eingereicht ist nichts. Das kann nur Chris, und arXiv
  verlangt vorher eine Fürsprache.

## 1. Was die Zeitschrift und arXiv verlangen

Am 23.12.2026 gelesen:

- Autorenseite des OJAp (astro.theoj.org/for-authors): Die erste Einreichung
  darf jedes Format haben, das arXiv annimmt. Für die Endfassung bevorzugt die
  Zeitschrift ihre eigene Stildatei. Eine Längengrenze nennt sie nicht. Die
  Lizenz bei arXiv soll CC BY sein. Ein Lektorat gibt es nicht. Die Arbeit darf
  bei keiner anderen Zeitschrift in Prüfung sein.
- Regel des OJAp zu KI (Eintrag des geschäftsführenden Herausgebers vom
  18.05.2026, https://telescoper.blog/2026/05/18/on-the-use-of-generative-ai/,
  gleichlautend auf der Autorenseite): kein Verbot. Die Nutzung muss in der
  Danksagung stehen. Wenn KI für Rechnung, Auswertung oder Abbildungen genutzt
  wurde, verlangt die Zeitschrift "an account of what steps you have taken to
  test and validate these methods". Arbeiten mit erfundenen Quellen oder mit
  Anweisungen an ein Sprachmodell im Text werden nicht angenommen.
- arXiv veröffentlicht auch den Quelltext. Kommentare im Quelltext gehören
  deshalb nicht hinein. Die Kurzfassung im Formular darf höchstens 1.920
  Zeichen haben.
- Die Klasse von A&A (`aa.cls`) gehört dem Verlag ("all rights reserved") und
  setzt "© ESO" und "A&A proofs" aufs Blatt. Für ein Paper, das nicht zu A&A
  geht, passt beides nicht.

## 2. Die Stildatei des OJAp

Die Zeitschrift bietet ihre Stildatei über einen Speicherdienst an, der in
meiner Arbeitsumgebung nicht freigegeben ist. Sie liegt aber jeder veröffentlichten Arbeit des OJAp
im Quelltext bei arXiv bei. Ich habe sie aus dem Quelltext von arXiv:2612.31075
genommen: `openjournal.cls`, laut erster Zeile die Fassung vom 24. Oktober
2026. Sie steht unter der LaTeX Project Public License, darf also weitergegeben
werden, und liegt jetzt unter `paper/vorlage_ojap/`. Ich habe sie nicht
verändert.

Die Klasse setzt von sich aus zwei Dinge, die nicht von mir stammen: oben auf
die erste Seite "Version" mit dem Datum der Übersetzung, und ans Ende den
Absatz "This paper was built using the Open Journal of Astrophysics LaTeX
template ...". Der Titel wird in Großbuchstaben gesetzt; das Einheitenzeichen
"pc" bleibt klein.

## 3. Umsetzung und Prüfung

`paper/arxiv_fassung.py` liest `main.tex` (die Fassung im Format von A&A) und
schreibt daraus den Ordner `paper/arxiv/`. Umgesetzt wird nur, was an der
Klasse hängt:

- Vorspann und Titelblock (Titel und Untertitel werden ein Titel);
- die Kurzfassung: aus den fünf Teilen der A&A-Gliederung wird ein Absatz, ohne
  die Stichworte "Context", "Aims" und so weiter, wie beim OJAp üblich;
- die Danksagung, der Beginn des Anhangs und die Fußnoten der Tabellen;
- das Literaturverzeichnis: der Inhalt von `main.bbl` wird eingesetzt;
- alle Kommentare werden entfernt;
- Tabellen, die breiter als die Spalte sind, werden auf deren Breite
  verkleinert.

`paper/baue_arxiv.sh` übersetzt das Ergebnis in einem leeren Ordner, der nur
die Dateien des Pakets enthält, und schreibt `main_arxiv.pdf` und
`arxiv_pruefung.txt`.

Geprüft am Stand des Baus von 11:59 Uhr MEZ:

| Prüfung | Ergebnis |
|---|---|
| Übersetzung im leeren Ordner | 0 Fehler, 0 undefinierte Verweise |
| Seiten | 29 (im Format von A&A ebenfalls 29) |
| zu breite Zeilen | 0 |
| Tabellen und Abbildungen | 15 und 7, wie bisher |
| Wörter des Quelltexts | 27.941 und 27.938 |
| Dezimalzahlen im Text der beiden PDFs | je 1.930, dieselben |

Der Unterschied bei den Wörtern besteht aus genau fünf: In der neuen Fassung
fehlen "Received" und "accepted" (die Datumszeile von A&A), die "1" am
Autorennamen und das "pc" des Titels (es kommt dort jetzt aus einem Makro),
hinzu kommt die Überschrift "Acknowledgements". Die Stichworte
der Kurzfassung stehen bei A&A nicht im Quelltext, sondern kommen aus der
Klasse; sie fallen im Vergleich deshalb nicht auf.

Das ganze PDF habe ich Seite für Seite in der Übersicht angesehen, die Seiten
1, 5, 6 und 29 vergrößert.

Was unterwegs schiefging und wie es gelöst ist:

- Mit der Standardschrift der Klasse (Computer Modern) waren sieben Tabellen
  um 6 bis 43 pt breiter als die Spalte, weil sie für die schmalere Schrift von
  A&A gesetzt sind, und das Paper hatte 32 Seiten. Die neue Fassung lädt
  deshalb dieselbe Schrift wie die bisherige (`txfonts`). Danach waren noch
  fünf Tabellen um 1 bis 12 pt zu breit (Spalte 245,3 pt, ganze Breite
  513,1 pt); sie werden um höchstens 5 % verkleinert.
- `amsmath` muss vor `txfonts` geladen werden und `hyperref` vor `orcidlink`,
  sonst bricht die Übersetzung ab.
- Der Befehl `\ion` der Klasse erwartet eine Zahl, das Paper schreibt wie bei
  A&A `\ion{Ca}{ii}`. Die neue Fassung definiert ihn wie bisher.
- Die Klasse meldet für eine große Abbildung im Anhang "A float is stuck". Sie
  wird trotzdem gesetzt, alle 22 Tabellen und Abbildungen sind im PDF.

Die Kurzfassung als reiner Text für das Formular von arXiv schreibt dasselbe
Programm nach `paper/arxiv_kurzfassung.txt`: Zahlen eingesetzt, Formeln in
`$...$`, 1.842 Zeichen.

## 4. Anhang F: wie die Ergebnisse geprüft wurden (Entwurf)

Der Entwurf heißt "Use of generative AI and validation of the results" und
nennt, was in diesem Projekt tatsächlich geprüft wurde:

1. Regeln, Schwellen und Prüfschritte standen in datierten Dokumenten, bevor
   eine einzelne Messreihe der Stichprobe angesehen wurde. Jede Abweichung und
   jede nachträgliche Auswertung steht in Anhang A.
2. Proben mit bekannter Antwort: eingesetzte künstliche Verdunkelungen, auf
   denen die Obergrenzen beruhen; vier bekannte Bedeckungssterne unter den
   Sternen, die die Regel erfüllen; und Boyajians Stern, bei dem die Kette kein
   Ereignis findet, was so berichtet wird.
3. Die gemessenen Zahlen in Text und Tabellen sind bis auf wenige gerundete
   Angaben nicht von Hand getippt. `zahlen.py` rechnet sie aus den
   Ergebnisdateien und schreibt sie als Makros (zurzeit 2.281). Es enthält
   zurzeit 454 Prüfbedingungen und bricht ab, wenn eine nicht gilt. Im Anhang
   steht "more than 2000" und "more than 400".
4. Unabhängige Nachrechnung: Eine getrennte Sitzung desselben KI-Systems hat
   den ersten Entwurf wie ein Gutachter geprüft, die Hauptsuche nur nach dem
   Wortlaut der Pläne neu gebaut, ohne die Programme des Projekts zu lesen, und
   deren Zahlen getroffen. Ihr Bericht hatte 49 Punkte. In zehn weiteren Runden
   bis zum 23.12. hat sie die überarbeiteten Fassungen nachgeprüft und den
   Katalogabgleich gemacht. Ein zweites, anderes KI-System hat den Entwurf vom
   22.12. auf Chris' Wunsch begutachtet. Zahlen aus diesen Gutachten kamen erst
   ins Paper, nachdem die Programme des Projekts sie nachgerechnet hatten.
5. Jede Quelle wurde vor dem Zitieren einzeln geprüft (`quellenpruefung.md`).
6. Pläne, Programme, Ergebnisdateien und dieses Laborbuch sind öffentlich.

Der letzte Absatz sagt, was diese Schritte nicht ersetzen: Alle Prüfungen
stammen von Programmen und von KI-Systemen. Die zwei Sitzungen desselben
Systems teilen dessen Training, und das zweite System ist ebenfalls ein
Sprachmodell. Ein Irrtum, den solche Systeme gemeinsam haben, wäre also nicht
aufgefallen. Wo das Paper auf einem Urteil beruht und nicht auf einer festen
Regel, ist es das Urteil des KI-Systems.

Bevor ich den Satz über die Zahlen schrieb, habe ich die Teile des Papers nach
wörtlich getippten Dezimalzahlen und Prozentwerten durchsucht. Es sind 245.
Fast alle sind Vorgaben (Schwellen wie 2 %, das Raster der eingesetzten
Ereignisse, 4,6 µm, 95 %) oder Werte aus zitierten Arbeiten. Einige wenige sind
gerundete Angaben zu Ergebnissen. Deshalb sagt der Anhang nicht "keine Zahl ist
getippt", sondern "bis auf wenige gerundete Angaben".

Zwei Sätze kann nur Chris bestätigen: was er selbst geprüft hat, und ob vor der
Einreichung ein Astronom das Paper gelesen hat. Der Entwurf enthält dazu bisher
nur "No astronomer examined the analysis before submission." und keinen Satz
über Chris' eigene Prüfung. Die Frage liegt ihm vor.

Der Entwurf liegt unter `paper/umbau/arxiv_entwurf/`, zusammen mit einer
Probefassung des ganzen Papers im neuen Format (30 Seiten). Den internen
Gutachter habe ich gebeten, ihn mitzulesen, vor allem die Sätze über seine
eigene Arbeit.

## 5. Offen

- Die Gegenlesung des Baus von 11:59 Uhr MEZ durch den Gutachter. Danach kommt
  ein einziger neuer Bau mit Anhang F, dem Verweis in der Danksagung und dem
  Paket für arXiv.
- Chris: die Frage zu Anhang F, das Lesen des ganzen Papers, die Fürsprache
  für arXiv.
- Sobald der Weg feststeht, sollte auch das öffentliche Archiv die Fassung im
  neuen Format als Haupt-PDF zeigen. Die jetzige `main.pdf` trägt noch "© ESO"
  und "A&A proofs" aus der Klasse von A&A.
