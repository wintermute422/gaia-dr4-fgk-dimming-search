# Gegenprobe der Literatur im arXiv-Verzeichnis (22. Dezember 2026)

Anlass: Am 21.12.2026 fand eine Internetsuche die Arbeit Liu 2026 (arXiv:2612.10405, eingestellt am
7.12.2026), die weder der Entwurf vom 19.12. noch das Gutachten vom 21.12. kannte. Die früheren
Literatursuchen (10., 17. und 19.12.) hatten sie also übersehen. Deshalb hier eine systematische
Abfrage des arXiv-Verzeichnisses selbst, damit der Satz der Einleitung ("I know of none that
addresses a volume-limited sample, events below 5%, or an occurrence rate") auf einer
nachvollziehbaren Suche ruht.

Wie gesucht wurde: Schnittstelle des arXiv (`https://export.arxiv.org/api/query`), ohne Anmeldung,
sortiert nach Einreichungsdatum (neueste zuerst), je Abfrage die neuesten 60 bis 100 Einträge.
Zeit: 22.12.2026, 11:00 bis 11:05 MEZ. Die neuesten gelieferten Einträge stammen vom 20.12.2026.

| Nr. | Abfrage (Felder: abs = Kurzfassung, all = alle Felder) | durchgesehen ab | Treffer zum Thema |
|---|---|---|---|
| 1 | abs:"dipper" OR abs:"dippers" OR abs:"dimming event" OR abs:"dimming events" OR abs:"Boyajian" | 1.6.2026 | Liu 2026 (2612.10405); Zhu & Liu 2026 (2610.34806); Socas-Navarro 2026 (2609.02726); sonst junge Sterne in Orion, Riesen, Sonnenphysik |
| 2 | abs:"occurrence rate" AND (abs:dimming OR abs:dips OR abs:dippers OR abs:occultations) | 1.6.2026 | keiner (ein Eintrag zu Kollisionen von Planeten, 2606.26026, ohne Suche) |
| 3 | abs:"epoch photometry" AND abs:Gaia | 20.11.2026 | Burdge & Householder 2026 (2612.20959, periodische Signale); sonst Gaia-Begleitarbeiten zu DR4 |
| 4 | all:"Gaia DR4" AND (abs:dimming OR abs:dipper OR abs:dippers OR abs:occultation OR abs:fading) | 25.11.2026 | Wolk & Guillochon 2026 (2612.21476, ein M-Zwerg); sonst Transitplaneten |
| 5 | (abs:"Gaia DR4" OR abs:"Gaia Data Release 4") AND (abs:"light curves" OR abs:"time series" OR abs:variability OR abs:photometric) | 5.12.2026 | keiner zu Verdunkelungen von Hauptreihensternen (24 Einträge durchgesehen: Doppelsterne, Schwarze Löcher, Pulsatoren, Planeten) |
| 6 | abs:"main-sequence" AND (abs:dimming OR abs:dimmings OR abs:dips) AND (abs:survey OR abs:search) | 25.11.2026 | keiner |

Ergebnis: Außer Liu 2026 fehlt dem Paper nach dieser Suche keine Arbeit, die eine Häufigkeit von
Verdunkelungen sonnenähnlicher Sterne misst oder die Einzelphotometrie von DR4 danach durchsucht.
Liu 2026 ist seit dem 22.12.2026 in Einleitung und Abschnitt 5.2 eingearbeitet (Bogen:
`boegen/Liu2026_yz_cep_harvard_platten.md`).

Grenzen: Die Suche findet nur, was die genannten Wörter in der Kurzfassung trägt. Projektseiten
außerhalb des arXiv (GitHub, alphaXiv) erfasst sie nicht; eine Internetsuche nach den im Laborbuch
vom 17.12. genannten Projektseiten fand am 21. und 22.12. keine von ihnen. Vor der Einreichung
wiederholen.
