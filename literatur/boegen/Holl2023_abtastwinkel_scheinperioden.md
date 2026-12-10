# Holl u. a. 2023: Gaia Data Release 3: Gaia scan-angle dependent signals and spurious periods

- Quelle: arXiv:2212.11971, A&A 674, A25 (2023)
- Gelesen: 2026-12-10, Volltext (HTML); gelesen wurden Abstract, Abschnitte 6, 7, 8 und Anhang A
- Art: Methode

## Was die Arbeit zeigt
Gaia fährt bei jedem Besuch in einer anderen Richtung über den Stern (Abtastwinkel). Ist die Quelle kein einzelner Punkt (enges Sternpaar unter 0,5 Bogensekunden, Galaxie, heller Nachbar), hängt die gemessene Helligkeit von dieser Richtung ab. Weil sich die Richtungen nach festem Muster wiederholen, entstehen Scheinperioden. Die Arbeit liefert Kennzahlen zum Erkennen: r_ipd (Rangkorrelation der Helligkeit mit einem Modell der Bildform über den Abtastwinkel), r_exf (Rangkorrelation von G mit dem korrigierten Überschussfaktor, also dem Verhältnis BP+RP zu G) und die Anpassung eines einfachen Doppelstern-Modells mit Amplitude a_G und deren Signifikanz. Die Scheinsignale erreichen 0,05 bis 0,5 mag; bei Sternen heller als G = 13 sind sie schwächer, aber nicht weg.

## Wie belastbar
Urteil: hoch. Begutachtet, von den Erbauern der Auswertung geschrieben, mit Simulationen untermauert und in allen DR4-Arbeiten weiterverwendet. Einschränkung: Die Autoren geben ausdrücklich kein festes Rezept; die Schwellen hängen von Himmelsgegend und Zweck ab.

## Was das für uns bedeutet
Jedes unserer Ereignisse muss gegen den Abtastwinkel geprüft werden: Ein enger Begleiter kann wiederkehrende "Einbrüche" vortäuschen, auch in der Farbe, weil BP/RP und G verschieden betroffen sind. Wir übernehmen r_ipd und r_exf als Ausschlussgrößen und verlangen genug Messungen (mindestens 20). r_exf spricht zusätzlich auf Wechsel zwischen Fenster- und Gate-Einstellungen an, was bei unseren hellen Sternen zählt.

## Verknüpfungen
- wird verwendet von Gaia Collaboration 2026, Gavras u. a. 2026, Distefano u. a. 2026, Huijse u. a. 2026
- baut auf Distefano u. a. 2022/2023 (r_exf) und Riello u. a. 2021 (Überschussfaktor) auf

## Geprüfte Zahlen
- Ursache meist feste Paare mit Abstand unter 0,5 Bogensekunden und Kerne ferner Galaxien (Abstract, Abschnitt 8)
- r_exf typisch über 0,4 bei engen Paaren, bis 1,0 (Abschnitt 6.4)
- Beispielauswahl stark betroffener Quellen: r_ipd über 0,8 zusammen mit Chi-Quadrat unter 9 (Abschnitt 6.4)
- Signifikanz von a_G über 6: Signal eher vom Abtastwinkel (Abb. 33, Anhang A)
- unter 11 Messungen sind r_ipd und r_exf nicht aussagekräftig; manche Verzerrungen verschwinden erst über 20 bis 30 (Anhang A)
- Amplituden 0,2 bis 0,4 mag bei G über 16; intern 0,05 bis 0,5 mag bis hinab zu G etwa 13 (Abschnitt 7.3)
- ab G >= 13 nur eindimensionale Fenster, das verstärkt den Effekt (Abschnitt 7.1)
- Tabelle vari_spurious_signals für 11.754.237 Quellen (Anhang A)
- Messungen der ersten Phase (Polabtastung, Zeit unter 1693,14 Tagen nach der Gaia-Nullzeit) wurden ausgelassen (Abschnitt 6.1)
