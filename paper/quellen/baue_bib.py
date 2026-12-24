"""Baut refs.bib und die Pruefliste quellenpruefung.md fuer das Paper.

Jede Quelle steht hier mit dem, was am Original geprueft wurde (Zeitschrift,
Band, Seite, Jahr), und mit der Angabe, WO das geprueft wurde:
  crossref   Eintrag des Verlags bei Crossref (ueber die DOI), einzeln abgerufen
  bib        dieselbe Arbeit (gleiche DOI oder arXiv-Nummer) im Literaturverzeichnis
             einer anderen Arbeit, aus deren arXiv-Quelltext
  arxiv      nur arXiv-Eintrag (Vorabdruck); wird als Vorabdruck zitiert
  seite      Internetseite der Quelle selbst
Die Autorennamen kommen aus den arXiv-Eintraegen (arxiv_angaben.json), bei
Arbeiten ohne arXiv-Eintrag aus dem Crossref-Eintrag.

Aufruf im Ordner paper/quellen:  python baue_bib.py
"""
import json
import re

ARXIV = json.load(open("arxiv_angaben.json"))
# A&A (aa.bst): bis zu fuenf Autoren werden alle genannt, bei mehr die ersten drei und "et al."
ALLE_BIS, DANN = 5, 3
ERSATZ = {"é": "{\\'e}", "í": "{\\'\\i}", "á": "{\\'a}", "ø": "{\\o}", "ö": '{\\"o}', "ü": '{\\"u}', "ć": "{\\'c}",
          "č": "{\\v{c}}", "ó": "{\\'o}", "ú": "{\\'u}", "ñ": "{\\~n}", "è": "{\\`e}", "ä": '{\\"a}', "ł": "{\\l}", "ń": "{\\'n}"}
NAMEN = {"Apellániz, J. Maíz": "Ma{\\'\\i}z Apell{\\'a}niz, J.", "The Astropy Collaboration": "{Astropy Collaboration}",
         "Gaia Collaboration": "{Gaia Collaboration}", "González, M. Pantaleoni": "Pantaleoni Gonz{\\'a}lez, M.",
         "Davenport, James. R. A.": "Davenport, J. R. A.",
         "da Silva, J. Gomes": "Gomes da Silva, J.", "Mena, E. Delgado": "Delgado Mena, E.", "de Lis, S. Bertrán": "Bertr{\\'a}n de Lis, S.",
         "Truemper, J.": 'Tr{\\"u}mper, J.'}        # arXiv schreibt den Umlaut als "ue"


def name(a):
    if a in NAMEN:
        return NAMEN[a]
    if "," not in a:
        return "{" + a + "}"
    nach, vor = [x.strip() for x in a.split(",", 1)]
    teile = []
    for v in re.split(r"[\s]+", vor.replace(".", ". ").strip()):
        if not v:
            continue
        if "-" in v and len(v) > 2:
            teile.append("-".join(x[0] + "." for x in v.split("-") if x))
        else:
            teile.append(v[0] + ".")
    aus = f"{nach}, {' '.join(teile)}"
    for k, w in ERSATZ.items():
        aus = aus.replace(k, w)
    return aus


def autoren(liste):
    if len(liste) <= ALLE_BIS:
        return " and ".join(name(a) for a in liste)
    kurz = [name(a) for a in liste[:DANN]] + ["others"]
    return " and ".join(kurz)


# Schluessel: (arXiv-Nummer oder None, Jahr, Zeitschrift, Band, Seite, DOI, geprueft, Bemerkung, Autoren falls ohne arXiv)
Q = {
 "Boyajian2016": ("1509.03622", 2016, r"\mnras", "457", "3988", "10.1093/mnras/stw218", "crossref", "gedruckter Titel 'Planet Hunters IX' (arXiv: X)", None),
 "Montet2016": ("1608.01316", 2016, r"\apjl", "830", "L39", "10.3847/2041-8205/830/2/L39", "bib", "", None),
 "Simon2018": ("1708.07822", 2018, r"\apj", "853", "77", "10.3847/1538-4357/aaa0c1", "bib", "", None),
 "WrightSigurdsson2016": ("1609.03505", 2016, r"\apjl", "829", "L3", "10.3847/2041-8205/829/1/L3", "bib", "", None),
 "Wright2018": ("1809.00693", 2018, "Research Notes of the AAS", "2", "16", "10.3847/2515-5172/aaa83e", "crossref", "", None),
 "Wyatt2018": ("1710.05929", 2018, r"\mnras", "473", "5286", "10.1093/mnras/stx2713", "crossref", "", None),
 "Boyajian2018": ("1801.00732", 2018, r"\apjl", "853", "L8", "10.3847/2041-8213/aaa405", "crossref", "", None),
 "Deeg2018": ("1801.00720", 2018, r"\aap", "610", "L12", "10.1051/0004-6361/201732453", "crossref", "", None),
 "Bodman2018": ("1806.08842", 2018, "arXiv", "", "", "", "arxiv", "nur Vorabdruck", None),
 "Meng2017": ("1708.07556", 2017, r"\apj", "847", "131", "10.3847/1538-4357/aa899c", "crossref", "", None),
 "Schaefer2018": ("1806.09911", 2018, r"\mnras", "481", "2235", "10.1093/mnras/sty1644", "crossref", "", None),
 "Casagrande2018": ("1806.01953", 2018, r"\mnras", "479", "L102", "10.1093/mnrasl/sly104", "crossref", "", None),
 "WangChen2019": ("1904.04575", 2019, r"\apj", "877", "116", "10.3847/1538-4357/ab1c61", "crossref", "", None),
 "Distefano2023": ("2206.05500", 2023, r"\aap", "674", "A20", "10.1051/0004-6361/202244178", "crossref", "", None),
 "Lanzafame2023": ("2206.05766", 2023, r"\aap", "674", "A30", "10.1051/0004-6361/202244156", "bib", "", None),
 "Tzanidakis2025": ("2508.03964", 2025, r"\apj", "991", "118", "10.3847/1538-4357/adf5bb", "crossref", "", None),
 "JoHantgen2026": ("2507.19594", 2026, "The Open Journal of Astrophysics", "9", "156224", "10.33232/001c.156224", "crossref", "erschienen 4.2.2026", None),
 "PetzKochanek2025": ("2501.14058", 2025, r"\mnras", "539", "1065", "10.1093/mnras/staf587", "bib", "", None),
 "Petz2025": ("2507.07174", 2025, "The Open Journal of Astrophysics", "8", "146690", "10.33232/001c.146690", "crossref", "", None),
 "Schmidt2019": (None, 2019, r"\apjl", "880", "L7", "10.3847/2041-8213/ab2e77", "bib", "", ["Schmidt, E. G."]),
 "Schmidt2022": ("2111.01208", 2022, r"\aj", "163", "10", "10.3847/1538-3881/ac3416", "bib", "", None),
 "Tzanidakis2023": ("2306.12409", 2023, r"\apj", "955", "69", "10.3847/1538-4357/aceda7", "bib", "", None),
 "Rappaport2019": ("1906.11268", 2019, r"\mnras", "488", "2455", "10.1093/mnras/stz1772", "bib", "", None),
 "Kenworthy2023": ("2310.08360", 2023, r"\nat", "622", "251", "10.1038/s41586-023-06573-9", "bib", "", None),
 "Ansdell2016": ("1510.08853", 2016, r"\apj", "816", "69", "10.3847/0004-637X/816/2/69", "bib", "", None),
 "Marshall2023": ("2309.16969", 2023, r"\apj", "954", "140", "10.3847/1538-4357/ace629", "bib", "", None),
 "GaiaDR4": ("2612.06191", 2026, "arXiv", "", "", "", "arxiv", "laut arXiv von A&A angenommen", None),
 "Distefano2026": ("2612.02744", 2026, r"\aap", "", "in press", "10.1051/0004-6361/202663209", "crossref", "angenommen 10.11.2026, online 2.12.2026, noch ohne Band", None),
 "Gavras2026": ("2612.05842", 2026, "arXiv", "", "", "", "arxiv", "laut arXiv von A&A angenommen", None),
 "Chornay2026": ("2612.02893", 2026, "arXiv", "", "", "", "arxiv", "eingereicht", None),
 "Fabricius2026": ("2612.02792", 2026, "arXiv", "", "", "", "arxiv", "eingereicht", None),
 "Holl2023": ("2212.11971", 2023, r"\aap", "674", "A25", "10.1051/0004-6361/202245353", "bib", "", None),
 "Montet2017": ("1705.07928", 2017, r"\apj", "851", "116", "10.3847/1538-4357/aa9e00", "bib", "", None),
 "Riello2021": ("2012.01916", 2021, r"\aap", "649", "A3", "10.1051/0004-6361/202039587", "bib", "Aussagen zu den Kalibriereinheiten je Gate-Konfiguration am 24.12.2026 im arXiv-Volltext nachgelesen (Abschnitt 4; fuer Anhang E)", None),
 "MaizApellaniz2023": ("2304.14249", 2023, r"\aap", "677", "A137", "10.1051/0004-6361/202346759", "crossref", "", None),
 "Bell2026": ("2612.25147", 2026, "arXiv", "", "", "", "arxiv", "bei ApJL eingereicht", None),
 "WolkGuillochon2026": ("2612.21476", 2026, "arXiv", "", "", "", "arxiv", "die im arXiv-Eintrag genannte DOI liess sich bei Crossref nicht aufloesen", None),
 "Patel2014": ("1403.3435", 2014, r"\apjs", "212", "10", "10.1088/0067-0049/212/1/10", "crossref", "", None),
 "Mahlke2026": ("2612.11155", 2026, "arXiv", "", "", "", "arxiv", "", None),
 "GaiaMission2016": ("1609.04153", 2016, r"\aap", "595", "A1", "10.1051/0004-6361/201629272", "bib", "Aussagen zu den TDI-Gates (heller als G = 12) und den Messfenstern (heller als G = 13) am 24.12.2026 im arXiv-Volltext nachgelesen (fuer Anhang E)", ["{Gaia Collaboration}", "Prusti, T.", "de Bruijne, J. H. J.", "Brown, A. G. A.", "others"]),
 "GaiaDR3": ("2208.00211", 2023, r"\aap", "674", "A1", "10.1051/0004-6361/202243940", "bib", "", None),
 "Ricker2015": ("1406.0151", 2015, "Journal of Astronomical Telescopes, Instruments, and Systems", "1", "014003", "10.1117/1.JATIS.1.1.014003", "bib", "", None),
 "Wright2010": ("1008.0031", 2010, r"\aj", "140", "1868", "10.1088/0004-6256/140/6/1868", "bib", "", None),
 "Mainzer2014": ("1406.6025", 2014, r"\apj", "792", "30", "10.1088/0004-637X/792/1/30", "bib", "", None),
 "Shappee2014": ("1310.2241", 2014, r"\apj", "788", "48", "10.1088/0004-637X/788/1/48", "bib", "", None),
 "Kochanek2017": ("1706.07060", 2017, r"\pasp", "129", "104502", "10.1088/1538-3873/aa80d9", "bib", "", None),
 "Eyer2023": ("2206.06416", 2023, r"\aap", "674", "A13", "10.1051/0004-6361/202244242", "bib", "", None),
 "Rimoldini2023": ("2211.17238", 2023, r"\aap", "674", "A14", "10.1051/0004-6361/202245591", "bib", "", None),
 "Reinhold2019": ("1810.11250", 2019, r"\aap", "621", "A21", "10.1051/0004-6361/201833754", "crossref", "", None),
 "Shapiro2014": ("1406.2383", 2014, r"\aap", "569", "A38", "10.1051/0004-6361/201323086", "bib", "", None),
 "GCNS2021": ("2012.02061", 2021, r"\aap", "649", "A6", "10.1051/0004-6361/202039498", "bib", "", None),
 "Astropy2022": ("2206.14220", 2022, r"\apj", "935", "167", "10.3847/1538-4357/ac7c74", "bib", "", None),
 "Harris2020": ("2006.10256", 2020, r"\nat", "585", "357", "10.1038/s41586-020-2649-2", "bib", "", None),
 "Virtanen2020": ("1907.10121", 2020, "Nature Methods", "17", "261", "10.1038/s41592-019-0686-2", "bib", "", None),
 "Bellm2019": ("1902.01932", 2019, r"\pasp", "131", "018002", "10.1088/1538-3873/aaecbe", "bib", "", None),
 "Evans2018": ("1804.09368", 2018, r"\aap", "616", "A4", "10.1051/0004-6361/201832756", "bib", "", None),
 "Madurga2026": ("2607.20643", 2026, "arXiv", "", "", "", "arxiv", "laut arXiv von MNRAS angenommen", None),
 "SocasNavarro2026": ("2609.02726", 2026, "arXiv", "", "", "", "arxiv", "", None),
 "ZhuLiu2026": ("2610.34806", 2026, "arXiv", "", "", "", "arxiv", "", None),
 "Gehrels1986": (None, 1986, r"\apj", "303", "336", "10.1086/164079", "crossref", "", ["Gehrels, N."]),
 "Brady2004": (None, 2004, "Classical and Quantum Gravity", "21", "S1775", "10.1088/0264-9381/21/20/020", "seite",
               "arXiv-Eintrag gr-qc/0405044 (abgerufen 22.12.2026) nennt Zeitschrift, Band, Seite und DOI; beim Verlag nicht gesondert geprueft",
               ["Brady, P. R.", "Creighton, J. D. E.", "Wiseman, A. G."]),
 "Jenkins2016": (None, 2016, "Proc. SPIE", "9913", "99133E", "10.1117/12.2233418", "crossref", "", ["Jenkins, J. M.", "Twicken, J. D.", "McCauliff, S.", "others"]),
 "Huang2020a": (None, 2020, "Research Notes of the AAS", "4", "204", "10.3847/2515-5172/abca2e", "crossref", "", ["Huang, C. X.", "Vanderburg, A.", "P{\\'a}l, A.", "others"]),
 "Huang2020b": (None, 2020, "Research Notes of the AAS", "4", "206", "10.3847/2515-5172/abca2d", "crossref", "", ["Huang, C. X.", "Vanderburg, A.", "P{\\'a}l, A.", "others"]),
 "Caldwell2020": (None, 2020, "Research Notes of the AAS", "4", "201", "10.3847/2515-5172/abc9b3", "crossref", "", ["Caldwell, D. A.", "Tenenbaum, P.", "Twicken, J. D.", "others"]),
 "Hunter2007": (None, 2007, "Computing in Science \\& Engineering", "9", "90", "10.1109/MCSE.2007.55", "bib", "", ["Hunter, J. D."]),
 # --- nach dem Gutachten vom 21.12.2026 ergaenzt (Befunde G-019, G-042 und Frage F7); jede bei Crossref ueber die DOI geprueft ---
 "Lockwood2007": ("astro-ph/0703408", 2007, r"\apjs", "171", "260", "10.1086/516752", "crossref", "Volltext (arXiv) am 21.12.2026 gelesen", None),
 "Radick2018": (None, 2018, r"\apj", "855", "75", "10.3847/1538-4357/aaaae3", "crossref", "nur die Zusammenfassung gelesen (Crossref-Eintrag, 21.12.2026); traegt nur die Aussage, dass junge aktive Sterne dunkler werden, wenn ihre Kalzium-Emission steigt", ["Radick, R. R.", "Lockwood, G. W.", "Henry, G. W.", "Hall, J. C.", "Pevtsov, A. A."]),
 "McQuillan2014": ("1402.5694", 2014, r"\apjs", "211", "24", "10.1088/0067-0049/211/2/24", "crossref", "Zusammenfassung gelesen", None),
 "Evans2023": ("2206.05591", 2023, r"\aap", "674", "A4", "10.1051/0004-6361/202244204", "crossref", "Zusammenfassung gelesen", None),
 "Rappaport2018": ("1708.06069", 2018, r"\mnras", "474", "1453", "10.1093/mnras/stx2735", "crossref", "Zusammenfassung gelesen", None),
 "Ansdell2019": ("1811.12414", 2019, r"\mnras", "483", "3579", "10.1093/mnras/sty3289", "crossref", "Zusammenfassung gelesen", None),
 "Stassun2019": ("1905.10694", 2019, r"\aj", "158", "138", "10.3847/1538-3881/ab3467", "crossref", "Zusammenfassung gelesen", None),
 "Berdyugina2005": (None, 2005, "Living Reviews in Solar Physics", "2", "8", "10.12942/lrsp-2005-8", "crossref", "Volltext beim Verlag am 21.12.2026 gelesen; Crossref nennt keine Seite, die Artikelnummer 8 steht in der DOI", ["Berdyugina, S. V."]),
 "BurdgeHouseholder2026": ("2612.20959", 2026, "arXiv", "", "", "", "arxiv", "laut arXiv bei The Open Journal of Astrophysics eingereicht; Zusammenfassung gelesen", None),
 "Liu2026": ("2612.10405", 2026, "arXiv", "", "", "", "arxiv", "Vorabdruck vom 7.12.2026, noch nicht begutachtet; am 21.12.2026 bei der Literatursuche gefunden; Kurzfassung und Abschnitte 1, 2, 4.1, 4.4, 4.9, 5.1, 5.5, 6.3 gelesen (21. und 22.12.2026)", None),
 # --- fuer die Einzelpruefung der elf "zu unruhigen" Sterne ergaenzt (22.12.2026). Crossref war an diesem Tag aus der Arbeitsumgebung
 #     nicht erreichbar; DOI und Autoren stammen aus dem arXiv-Eintrag der Arbeit selbst, Band und Seite sind wie angegeben belegt ---
 "Gagne2018": ("1801.09051", 2018, r"\apj", "856", "23", "10.3847/1538-4357/aaae09", "bib", "DOI aus dem arXiv-Eintrag; die Tabelle der Gruppenparameter im arXiv-Quelltext gelesen (22.12.2026)", None),
 "Boller2016": ("1609.09244", 2016, r"\aap", "588", "A103", "10.1051/0004-6361/201525648", "seite", "Katalogeintrag J/A+A/588/A103 bei VizieR (Spiegel am CfA, 22.12.2026) nennt die Arbeit als 2016A&A...588A.103B; der arXiv-Eintrag nennt 'A&A 588, 103, 2016' und die DOI", None),
 "Freund2022": ("2205.12874", 2022, r"\aap", "664", "A105", "10.1051/0004-6361/202142573", "seite", "Katalogeintrag J/A+A/664/A105 bei VizieR (Spiegel am CfA, 22.12.2026) nennt die Arbeit als 2022A&A...664A.105F; der arXiv-Eintrag nennt 'A&A 664, A105 (2022)' und die DOI; Kurzfassung und die Stelle zur Saettigung im arXiv-Quelltext gelesen", None),
 "SchmittLiefke2004": ("astro-ph/0308510", 2004, r"\aap", "417", "651", "10.1051/0004-6361:20030495", "seite", "Katalogeintrag J/A+A/417/651 bei VizieR (Spiegel am CfA, 22.12.2026) nennt die Arbeit als 2004A&A...417..651S; der arXiv-Eintrag nennt 'Astron.Astrophys.417:651-665,2004' und die DOI; der Umrechnungsfaktor steht im arXiv-Quelltext", None),
 "Andrae2018": ("1804.09374", 2018, r"\aap", "616", "A8", "10.1051/0004-6361/201732516", "bib", "DOI aus dem arXiv-Eintrag; Gleichung und Koeffizienten der bolometrischen Korrektur im arXiv-Quelltext gelesen (22.12.2026)", None),
 "Lehtinen2016": ("1509.06606", 2016, r"\aap", "588", "A38", "10.1051/0004-6361/201527420", "bib", "DOI aus dem arXiv-Eintrag; Kurzfassung gelesen (22.12.2026)", None),
 "Distefano2017": ("1706.07938", 2017, r"\aap", "606", "A58", "10.1051/0004-6361/201730967", "bib", "DOI aus dem arXiv-Eintrag; Kurzfassung gelesen (22.12.2026)", None),
 # --- fuer den Abgleich mit SIMBAD und mit Katalogen bei VizieR ergaenzt (23.12.2026, zehnte Runde des Gutachters). Crossref ist aus der
 #     Arbeitsumgebung nicht erreichbar; Autoren aus dem arXiv-Eintrag der Arbeit selbst (bei Mason2001 aus dem fremden Literaturverzeichnis) ---
 "Wenger2000": ("astro-ph/0002110", 2000, r"\aaps", "143", "9", "10.1051/aas:2000332", "bib", "DOI aus dem arXiv-Eintrag; nur als Nachweis der Datenbank zitiert", None),
 "Ochsenbein2000": ("astro-ph/0002122", 2000, r"\aaps", "143", "23", "10.1051/aas:2000169", "bib", "DOI aus dem arXiv-Eintrag; nur als Nachweis des Katalogdienstes zitiert", None),
 "Mason2001": (None, 2001, r"\aj", "122", "3466", "10.1086/323920", "bib", "kein arXiv-Eintrag; Autoren, Band, Seite und DOI aus dem Literaturverzeichnis einer anderen Arbeit (arXiv-Quelltext); der Katalogeintrag B/wds bei VizieR (Spiegel am CfA, 23.12.2026) nennt die Arbeit als 2001AJ....122.3466M. Nur als Nachweis des Katalogs zitiert; die Angaben des Papers stammen aus dem Katalog (Fassung vom 19.10.2026)", ["Mason, B. D.", "Wycoff, G. L.", "Hartkopf, W. I.", "Douglass, G. G.", "Worley, C. E."]),
 "ElBadry2021": ("2101.05282", 2021, r"\mnras", "506", "2269", "10.1093/mnras/stab323", "bib", "DOI aus dem arXiv-Eintrag; der Katalogeintrag J/MNRAS/506/2269 bei VizieR (Spiegel am CfA, 23.12.2026) nennt die Arbeit als 2021MNRAS.506.2269E. Die Angaben des Papers (Paare, Zufallswahrscheinlichkeit) stammen aus dem Katalog; Kurzfassung gelesen", None),
 "Trifonov2020": ("2001.05942", 2020, r"\aap", "636", "A74", "10.1051/0004-6361/201936686", "seite", "Katalogeintrag J/A+A/636/A74 bei VizieR (Spiegel am CfA, 23.12.2026) nennt die Arbeit als 2020A&A...636A..74T; der arXiv-Eintrag nennt 'A&A 636, A74 (2020)' und die DOI. Die Geschwindigkeiten des Papers stammen aus dem Katalog; die Spaltenbeschreibung des Katalogs gelesen", None),
 "GomesdaSilva2021": ("2012.10199", 2021, r"\aap", "646", "A77", "10.1051/0004-6361/202039765", "seite", "Katalogeintrag J/A+A/646/A77 bei VizieR (Spiegel am CfA, 23.12.2026) nennt die Arbeit als 2021A&A...646A..77G; der arXiv-Eintrag nennt 'A&A 646, A77 (2021)' und die DOI. Die Angaben des Papers stammen aus dem Katalog", None),
 "DelgadoMena2015": ("1412.4618", 2015, r"\aap", "576", "A69", "10.1051/0004-6361/201425433", "seite", "Katalogeintrag J/A+A/576/A69 bei VizieR (Spiegel am CfA, 23.12.2026) nennt die Arbeit als 2015A&A...576A..69D; der arXiv-Eintrag nennt 'A&A 576, A69 (2015)' und die DOI. Die Angaben des Papers stammen aus der Katalogtabelle 'Li abundances for all stars used (tables 3--6)'", None),
 "Soubiran2018": ("1804.09370", 2018, r"\aap", "616", "A7", "10.1051/0004-6361/201832795", "bib", "DOI aus dem arXiv-Eintrag; der Katalogeintrag J/A+A/616/A7 bei VizieR (Spiegel am CfA, 23.12.2026) nennt die Arbeit als 2018A&A...616A...7S. Die Angaben des Papers stammen aus dem Katalog", None),
 "ZunigaFernandez2021": ("2010.08575", 2021, r"\aap", "645", "A30", "10.1051/0004-6361/202037830", "seite", "Katalogeintrag J/A+A/645/A30 bei VizieR (Spiegel am CfA, 23.12.2026) nennt die Arbeit als 2021A&A...645A..30Z; der arXiv-Eintrag nennt 'A&A 645, A30 (2021)' und die DOI. Die Angaben des Papers (Gruppen, Rotationsdauern) stammen aus der Katalogtabelle G4", None),
 "Strassmeier2000": (None, 2000, r"\aaps", "142", "275", "10.1051/aas:2000328", "seite", "kein arXiv-Eintrag; der Katalogeintrag J/A+AS/142/275 bei VizieR (Tabelle METAcat, Spiegel am CfA, eigene Abfrage am 23.12.2026, 16:21 MEZ) nennt die Arbeit als 2000A&AS..142..275S, die Autoren 'Strassmeier K. G., Washuettl A., Granzer T., Scheck M., Weber M.' und als DOI des Artikels 10.1051/aas:2000328 (Spalte artdoi). Der Titel des Artikels ist dort nicht genannt und bleibt ungeprueft (das Literaturverzeichnis zeigt keine Titel). Die Angabe des Papers stammt aus dem Katalog", ["Strassmeier, K. G.", "Washuettl, A.", "Granzer, T.", "Scheck, M.", "Weber, M."]),
 "Tokovinin2014": ("1401.6825", 2014, r"\aj", "147", "86", "10.1088/0004-6256/147/4/86", "seite", "der arXiv-Eintrag nennt '2014, AJ, 147, 86' und die DOI; der Katalogeintrag J/AJ/147/86 bei VizieR (Spiegel am CfA, 23.12.2026) nennt die Arbeit als 2014AJ....147...86T. Die Angabe des Papers stammt aus Tabelle 5 des Katalogs; im arXiv-Quelltext gelesen: der Abschnitt ueber astrometrische Doppelsterne (Art 'a'), der Satz zu den Fragezeichen (unsichere Faelle, bei Art 'a' verworfene Beschleunigungen) und die Tabelle der Quellenkuerzel (MK05 = Makarov & Kaplan 2005, N04)", None),
 "Kervella2022": ("2109.10912", 2022, r"\aap", "657", "A7", "10.1051/0004-6361/202142146", "seite", "der arXiv-Eintrag nennt 'A&A 657, A7 (2022)' und die DOI; der Katalogeintrag J/A+A/657/A7 bei VizieR (Spiegel am CfA, 23.12.2026) nennt die Arbeit als 2022A&A...657A...7K. Die Angabe des Papers stammt aus der Katalogtabelle; die Spaltenbeschreibung des Katalogs gelesen", None),
 "Brandt2021": ("2105.11662", 2021, r"\apjs", "254", "42", "10.3847/1538-4365/abf93c", "seite", "DOI aus dem arXiv-Eintrag (dort ohne Zeitschriftenangabe); Band und Seite aus dem Katalogeintrag J/ApJS/254/42 bei VizieR (Spiegel am CfA, 23.12.2026), der die Arbeit als 2021ApJS..254...42B nennt. Die Angabe des Papers stammt aus dem Katalog; die Spaltenbeschreibung des Katalogs gelesen", None),
}
TITEL_ERSATZ = {"Boyajian2016": "Planet Hunters IX. KIC 8462852 -- where's the flux?",
                "Radick2018": "Patterns of Variation for the Sun and Sun-like Stars",
                "Berdyugina2005": "Starspots: A Key to the Stellar Dynamo"}

eintraege, pruefliste = [], []
for key, (aid, jahr, zeitschrift, band, seite, doi, wie, bem, aut) in Q.items():
    info = ARXIV.get(aid, {}) if aid else {}
    a = " and ".join(aut) if aut else autoren(info["autoren"])
    titel = TITEL_ERSATZ.get(key, re.sub(r"\s+", " ", info.get("titel", "")))
    felder = [f"  author = {{{a}}}", f"  year = {jahr}"]
    if titel:
        felder.append("  title = {{" + titel.replace("&", "\\&").replace("$\\rho$", "$\\rho$") + "}}")
    if zeitschrift == "arXiv":
        felder += ["  journal = {arXiv e-prints}", f"  pages = {{arXiv:{aid}}}"]
    else:
        felder.append(f"  journal = {{{zeitschrift}}}")
        if band:
            felder.append(f"  volume = {{{band}}}")
        felder.append(f"  pages = {{{seite}}}")
    if doi:
        felder.append(f"  doi = {{{doi}}}")
    if aid and zeitschrift != "arXiv":
        felder.append(f"  arxivid = {{{aid}}}")        # wird nicht gedruckt (erschienene Arbeiten brauchen die Nummer nicht)
    eintraege.append(f"@ARTICLE{{{key},\n" + ",\n".join(felder) + "\n}\n")
    ort = "arXiv e-print" if zeitschrift == "arXiv" else f"{zeitschrift.replace(chr(92), '')} {band}, {seite}".replace("  ", " ")
    ua = " u. a." if " and " in a else ""             # "u. a." nur bei mehr als einem Autor
    pruefliste.append(f"| {key} | {a.split(' and ')[0].replace('{', '').replace('}', '')}{ua} {jahr} | {ort} | "
                      f"{('arXiv:' + aid) if aid else '-'} | {doi or '-'} | {wie} | {bem} |")

# Quellen ohne Zeitschriftenartikel
eintraege.append("""@INPROCEEDINGS{McKinney2010,
  author = {McKinney, W.},
  year = 2010,
  title = {{Data Structures for Statistical Computing in Python}},
  booktitle = {Proceedings of the 9th Python in Science Conference},
  editor = {{van der Walt}, S. and Millman, J.},
  pages = {56},
  doi = {10.25080/Majora-92bf1922-00a}
}
""")
pruefliste.append("| McKinney2010 | McKinney 2010 | Proc. 9th Python in Science Conf., 56 | - | 10.25080/Majora-92bf1922-00a | crossref | |")
eintraege.append("""@MISC{Cutri2013,
  author = {Cutri, R. M. and Wright, E. L. and Conrow, T. and others},
  year = 2013,
  title = {{Explanatory Supplement to the AllWISE Data Release Products}},
  howpublished = {IPAC/Caltech}
}
""")
pruefliste.append("| Cutri2013 | Cutri u. a. 2013 | Explanatory Supplement to the AllWISE Data Release Products | - | - | seite | "
                  "Autoren und Stand ('Last update: 6 January 2014') auf der IRSA-Seite des Supplements gelesen; Jahr 2013 = Jahr der "
                  "Datenfreigabe, nicht gesondert nachgeprueft |")
eintraege.append("""@MISC{Cutri2015,
  author = {Cutri, R. M. and Mainzer, A. and Conrow, T. and others},
  year = 2015,
  title = {{Explanatory Supplement to the NEOWISE Data Release Products}},
  howpublished = {IPAC/Caltech}
}
""")
pruefliste.append("| Cutri2015 | Cutri u. a. 2015 | Explanatory Supplement to the NEOWISE Data Release Products | - | - | seite | "
                  "Autoren und Stand ('Last update: 12 November 2024') auf der IRSA-Seite gelesen; Abschnitt IV.2.d.ii und Tabelle 2 am 22.12.2026 abgerufen; "
                  "Jahr 2015 = Jahr der ersten Datenfreigabe, nicht gesondert nachgeprueft |")
eintraege.append("""@MISC{LaCourse2016,
  author = {LaCourse, D. M.},
  year = 2016,
  title = {{The NASA K2 Mission has yet to observe an analog of Tabby's Star}},
  howpublished = {Journal of Brief Ideas, Zenodo record 59494 (not refereed)}
}
""")
pruefliste.append("| LaCourse2016 | LaCourse 2016 | Journal of Brief Ideas, Zenodo-Eintrag 59494 | - | - | seite | nicht begutachtet; "
                  "Volltext am 10.12.2026 ganz gelesen (von Chris aus dem Original kopiert) |")
eintraege.append("""@MISC{GaiaDR4doc,
  author = {{ESA} and {DPAC}},
  year = 2026,
  title = {{Gaia Data Release 4 Documentation, release 1.0}},
  howpublished = {European Space Agency and Gaia Data Processing and Analysis Consortium, \\url{https://gea.esac.esa.int/archive/documentation/GDR4/}}
}
""")
pruefliste.append("| GaiaDR4doc | ESA & DPAC 2026 | Gaia Data Release 4 Documentation, release 1.0 | - | - | seite | Titelseite gelesen "
                  "(Herausgeber 'European Space Agency (ESA) and Gaia Data Processing and Analysis Consortium (DPAC)', Stand 30.11.2026); "
                  "Abschnitte 1.3.1, 1.3.2 und 1.3.4 am 19.12.2026 abgerufen und gelesen. Die Seite 'Credit and citation instructions' nennt "
                  "keine eigene Zitierweise fuer die Dokumentation |")

eintraege.append("""@INPROCEEDINGS{Watson2006,
  author = {Watson, C. L. and Henden, A. A. and Price, A.},
  year = 2006,
  title = {{The International Variable Star Index (VSX)}},
  booktitle = {Society for Astronomical Sciences Annual Symposium},
  volume = {25},
  pages = {47}
}
""")
pruefliste.append("| Watson2006 | Watson u. a. 2006 | Society for Astronomical Sciences Annual Symposium 25, 47 | - | - | seite | "
                  "Zitierweise fuer das VSX, wie sie die AAVSO selbst verlangt (Dokument 'Data Usage' vom 1.10.2025, Abschnitt "
                  "'Recommended Acknowledgements', am 21.12.2026 gelesen); der Katalogeintrag des HEASARC zum VSX nennt dieselbe Arbeit "
                  "(Kennung 2006SASS...25...47W). Die Arbeit selbst wurde nicht gelesen; sie wird nur als Nachweis des Verzeichnisses "
                  "zitiert, kein Satz des Papers ruht auf ihrem Inhalt |")

open("../refs.bib", "w").write("% Erzeugt von quellen/baue_bib.py. Nicht von Hand aendern.\n\n" + "\n".join(eintraege))
kopf = """# Pruefliste der Quellen des Papers

Erzeugt von `quellen/baue_bib.py` (Stand 23. Dezember 2026; nach dem Gutachten um elf Quellen, fuer die Einzelpruefung der
elf ausgeschlossenen Sterne um sieben, fuer den Katalogabgleich vom 23.12.2026 um zehn und nach der elften Runde des
Gutachters um drei weitere ergaenzt). Jede Zeile ist eine Quelle
aus `refs.bib`. Spalte "geprueft":

- **crossref**: Eintrag des Verlags bei Crossref ueber die DOI einzeln abgerufen und Zeitschrift, Band, Seite und Jahr verglichen.
- **bib**: dieselbe Arbeit (gleiche DOI oder gleiche arXiv-Nummer) steht mit diesen Angaben im Literaturverzeichnis mindestens
  einer anderen Arbeit, deren Quelltext von arXiv geladen wurde.
- **arxiv**: es gibt nur den arXiv-Eintrag; die Arbeit wird als Vorabdruck zitiert.
- **seite**: auf der Internetseite der Quelle selbst gelesen; bei Katalogarbeiten (Boller u. a. 2016, Freund u. a. 2022,
  Schmitt & Liefke 2004 und, seit dem Katalogabgleich vom 23.12.2026, Trifonov u. a. 2020, Gomes da Silva u. a. 2021,
  Delgado Mena u. a. 2015, Zuniga-Fernandez u. a. 2021, Strassmeier u. a. 2000, Tokovinin 2014, Kervella u. a. 2022,
  Brandt 2021) am Eintrag des zugehoerigen Katalogs bei
  VizieR, der Zeitschrift, Band und Seite nennt. Aus diesen Arbeiten uebernimmt das Paper nur Werte der Katalogtabellen.
  Zu Strassmeier u. a. 2000 gibt es keinen arXiv-Eintrag; Autoren, Zeitschrift, Band, Seite und die DOI des Artikels sind
  am Katalogeintrag bei VizieR belegt (Tabelle METAcat, eigene Abfrage am 23.12.2026), der Titel des Artikels nicht.

Nicht zitiert, weil nicht am Original pruefbar: De u. a. 2023, Schaefer 2016, Hippke u. a. 2016, Lund u. a. 2016,
Radick u. a. 1998, Hall u. a. 2009 und Strassmeier 2009 (bei den letzten drei ist der Crossref-Eintrag bestaetigt, der Text
war aber nicht zugaenglich) sowie Projektseiten ohne Begutachtung.

Vor der Einreichung noch einmal pruefen: alle Vorabdrucke (inzwischen erschienen?), Band und Seite von Distefano u. a. 2026
(Gaia-DR4-Aktivitaet), der Vorabdruck der Gaia-DR4-Uebersicht.

| Schluessel | Arbeit | Fundstelle | arXiv | DOI | geprueft | Bemerkung |
|---|---|---|---|---|---|---|
"""
# Welche Eintraege das Paper zurzeit zitiert, steht in main.tex. Fehlt die Datei (erster Bau), entfaellt der Absatz;
# nach dem Zusammenbau von main.tex dieses Programm deshalb noch einmal laufen lassen.
import os
alle = [re.match(r"@\w+\{([^,]+),", e).group(1) for e in eintraege]
zitiert_absatz = ""
if os.path.exists("../main.tex"):
    tex = re.sub(r"(?<!\\)%.*", "", open("../main.tex", encoding="utf-8").read())
    zitiert = set()
    # Vorausschau, damit auch ein Zitat im optionalen Argument eines anderen Zitats gefunden wird
    for m in re.finditer(r"(?=\\(?:citep|citet|citealt|citealp|cite|citeauthor|citeyear)\*?(?:\[[^\]]*\])*\{([^}]*)\})", tex):
        zitiert.update(k.strip() for k in m.group(1).split(","))
    fehlt = sorted(zitiert - set(alle))
    assert not fehlt, f"im Paper zitiert, aber nicht in refs.bib: {fehlt}"
    offen = [k for k in alle if k not in zitiert]
    vorab = [k for k in alle if k in zitiert and Q.get(k, (None,) * 3)[2] == "arXiv"]
    zitiert_absatz = (f"\nVon den {len(alle)} Eintraegen in `refs.bib` zitiert das Paper zurzeit {len(alle) - len(offen)} "
                      f"(aus `main.tex` gelesen), darunter {len(vorab)} Vorabdrucke: {', '.join(vorab)}.\n"
                      f"In `refs.bib`, aber zurzeit nicht zitiert: {', '.join(offen) if offen else 'keiner'}.\n")
kopf = kopf.replace("\n| Schluessel |", zitiert_absatz + "\n| Schluessel |")
open("../quellenpruefung.md", "w").write(kopf + "\n".join(pruefliste) + "\n")
print(len(eintraege), "Eintraege geschrieben")
