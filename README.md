<p align="center">
  <img src="abbildungen/sky_map.png" alt="All-sky map of the 40,805 Sun-like stars within 100 parsecs that make up the sample" width="100%">
</p>

# Gaia DR4 Quiet Star Anomalies

**How often does an ordinary, quiet, Sun-like star do something it has no obvious reason to do?**

Stars like the Sun are supposed to be boring. They shine steadily for billions of years, and their brightness barely changes by a fraction of a percent. Yet a handful of them have been caught dimming for weeks or months with no companion star, no dusty young disc and no instrument fault to blame. The best known is Tabby's Star, which lost up to a fifth of its light in irregular dips that are still being argued about.

How common such stars are among the Sun's quiet neighbours is still an open question. Many known cases were found by accident, and the systematic searches so far go after deeper or shorter events, or do not start from a complete sample. This project takes **every** Sun-like star in the solar neighbourhood, looks at all of them with the same fixed rules, down to dimmings of 2 percent, and counts.

> **Status, 19 December 2026: first complete draft of the paper, not yet submitted or reviewed.**
> The rules are fixed and tested. All 40,805 light curves have been downloaded and the searches were run on 19 December 2026 with the rules unchanged. Of 34,124 usable stars, 31 meet the dimming rule; 13 remain after the filters, all shallow (2.5 to 7 percent) and slow, and all on stars that Gaia itself flags as variable. Referred to the 21,187 stars in which a candidate could have been found at all, that is 0.061 percent (95 percent confidence: 0.033 to 0.105 percent). No star meets the brightening rule once close pairs are removed, and no dimming deeper than 7 percent survives the filters: dimmings of 10 to 40 percent lasting 100 to 300 days occurred in fewer than 0.018 percent of the stars. So far the evidence points to starspots on the more active stars. Nobody outside the project has checked the draft yet, so these numbers and their interpretation can still change. No star in the sample was looked at individually before the runs.

## The idea in four steps

1. **A complete sample.** All 40,805 stars within 100 parsecs (326 light-years) whose colour and brightness put them near the Sun on the main sequence, and brighter than magnitude 14. Stars with fewer than 30 Gaia visits, or with more than 2 percent of permanent flicker, are set aside and counted.
2. **Five and a half years of measurements each.** Gaia DR4, released on 2 December 2026, contains the individual brightness measurements from 2014 to 2020 for every one of these stars, in three colour bands.
3. **Rules written down before looking.** What counts as a dimming, what gets filtered out and what will be reported was fixed in writing before any candidate was seen.
4. **A number at the end, whatever it is.** Either a list of candidates worth following up with a telescope, or an upper limit on how rare such stars are. Both are results.

<p align="center">
  <img src="abbildungen/sample_colour_magnitude.png" alt="Colour-magnitude diagram of the sample, showing the stars concentrated along the main sequence around the position of the Sun" width="62%">
</p>

## Why Gaia, and what Gaia can't do

Gaia is extraordinarily precise. For the stars in this sample it measures brightness to a typical 0.18 percent per visit. But it only comes back to the same star about once a month.

Tabby's Star shows what that means. Its famous dips lasted days, so Gaia only grazed them: the deepest visit sits 1.65 percent below normal. The slow fading and recovery over several years, and the fact that blue light is dimmed more than red during the dips (the signature of fine dust), are both visible in the same data.

<p align="center">
  <img src="abbildungen/tabbys_star_dr4.png" alt="Gaia DR4 light curve of Tabby's Star from 2014 to 2020 in three colour bands, with dips in 2017 and 2018 that stay above the 2 percent search threshold" width="88%">
</p>

So this search is honest about its blind spot. It is built for **long** events, lasting months, not days. To know exactly what it can find, artificial dimmings of known depth and length were injected into 323 real light curves and searched for again:

<p align="center">
  <img src="abbildungen/recovery_rates.png" alt="Table of recovery rates: dimmings of 100 days or longer are found in 45 to 97 percent of cases, dimmings of 10 days or shorter almost never" width="72%">
</p>

Anything lasting 100 days or more is found most of the time. Anything shorter than a few weeks is almost always missed. These numbers are part of the result, because a count of what was found only means something next to a count of what could have been found. The final measurement, with signals injected into all usable stars, is in the paper draft and gives the same picture: 46 percent for a 3 percent dimming lasting 100 days, 97.5 percent for a 10 percent dimming lasting 300 days.

## The rule

A star is flagged when at least two visits in a row are more than 2 percent below its normal brightness and more than five times its own usual scatter, in all three colour bands. One low measurement alone never counts.

<p align="center">
  <img src="abbildungen/search_rule.png" alt="Illustration with invented data: a single low measurement is ignored, several low visits in a row count as a dimming event" width="88%">
</p>

In the test run, this rule fired on 2 of 323 real stars without any injected signal. Those are the raw flags that the following filters exist for.

```mermaid
flowchart LR
    A["40,805 Sun-like stars<br>within 100 parsecs"] --> B["Search rule<br>on every light curve"]
    B --> C["1. Measurement problems<br>flagged data, close neighbours"]
    C --> D["2. Known variables<br>and binary stars"]
    D --> E["3. Regularly<br>repeating dips"]
    E --> F["4. Young stars with<br>infrared excess"]
    F --> G["5. Cross-check in ZTF,<br>ASAS-SN and TESS"]
    G --> H["Candidates and<br>an occurrence rate"]
```

## Three more questions from the same data

The same light curves answer three further questions, each with its own rules fixed in advance:

| Question | What is searched for |
| --- | --- |
| **Brightenings** | The main rule mirrored: quiet stars that get more than 2 percent brighter for weeks to months. |
| **Colour** | Is an event stronger in blue than in red (fine dust), or equally strong in both (a solid body or coarse grains)? |
| **Slow fading** | Stars that steadily fade or brighten by at least 0.2 percent per year over the whole 5.5 years. |

## Ground rules

- **Thresholds are frozen.** They were set before any candidate was seen and may not be changed afterwards. One adjustment was allowed and used: the depth threshold went from 5 to 2 percent after the test with real data, with the reasons written down.
- **Nothing gets left out.** Every candidate is listed, including the ones that turn out to be mundane.
- **Everything gets reported, whatever the outcome.** Number of stars, number of candidates after each filter, recovery rates and an upper limit on how common such stars are.
- **No speculation.** Unexplained means unexplained. This project makes no claims about technology or aliens.

## Who is doing this

This is an independent research project by **Christian O. Menz**, working together with an AI assistant (Claude, by Anthropic). He is a computer scientist by training (Diplom, with a strong mathematics component, TU Darmstadt and UNSW Sydney) and leads digitalisation, data science and AI at a large technology company. Astronomy is not his field, so the project brings data-science practice to public astronomical data rather than the other way round.

The division of labour is simple. The AI writes the programs and explains every step in plain language, the human sets the direction, makes the decisions and has to be able to follow and check all of it. That is why the repository contains a lab notebook that records what was done, what went wrong and why each decision was taken.

## What's in this repository

| Folder | Contents |
| --- | --- |
| [`laborbuch/`](laborbuch/) | Lab notebook and the plans that were fixed in advance. German originals, with an English translation of every entry in [`laborbuch/en/`](laborbuch/en/) ([main search plan](laborbuch/en/analyseplan.md), [additional searches](laborbuch/en/zusatzplan.md), [additional checks](laborbuch/en/zusatzplan2.md)). |
| [`code/`](code/) | The Python programs: sample selection, search, tests with injected signals. |
| [`daten/`](daten/) | The sample list, the catalogue tables used by the filters, and the Gaia DR4 measurements of Tabby's Star. |
| [`ergebnisse/`](ergebnisse/) | Logs and result tables of all runs. |
| [`literatur/`](literatur/) | Literature review: [overview](literatur/uebersicht.md), reading list and one assessment sheet per paper. In German. |
| [`abbildungen/`](abbildungen/) | The figures on this page, drawn by [`code/readme_grafiken.py`](code/readme_grafiken.py). |
| [`paper/`](paper/) | The manuscript: first complete draft of 19 December 2026 ([PDF](paper/main.pdf)), with the programs that generate every number and figure in it from the result tables ([how to build](paper/README.md)). |

The working language of the project is German; [`LIESMICH.md`](LIESMICH.md) is the German overview. The light curves of the individual stars (about 1 GB) are not stored here. They can be downloaded again from the Gaia archive at any time with the programs in `code/`.

## Where things stand

| Step | State |
| --- | --- |
| Analysis plan fixed | Done, 26 November 2026 |
| Sample drawn from Gaia DR4 | Done, 40,805 stars |
| Search tested on artificial and real light curves | Done |
| Additional searches planned and tested | Done, 9 December 2026 |
| Literature review | Done, 56 works assessed, 10 December 2026 |
| Rule for discarding individual measurements | Done, fixed on 11 December 2026 ([rule](laborbuch/en/regel_einzelmessungen.md)) |
| Five additional checks planned and tested (neighbour control, ensemble test, infrared comparison, per-candidate checks, precision) | Done, fixed on 17 December 2026 ([plan](laborbuch/en/zusatzplan2.md)) |
| Light curves downloaded | Done: 40,805 of 40,805 stars on 18 December 2026 |
| Searches run with the fixed rules | Done, 19 December 2026 ([notebook](laborbuch/en/2026-12-19_eigentliche_laeufe.md)) |
| Search, filtering, candidate list | Done, 19 December 2026 |
| Cross-checks of the remaining candidates | Done as far as the available data allow (TESS, NEOWISE, ASAS-SN); a cross-match with the literature is still missing |
| Recovery rates and upper limits on the full sample | Done, 19 December 2026 |
| Follow-up observations with a rented telescope | Not started |
| Paper | First complete draft, 19 December 2026 ([notebook](laborbuch/en/2026-12-19_paper_erster_entwurf.md)); not yet submitted |

## Data and acknowledgements

This work uses data from the European Space Agency mission [Gaia](https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC). Tabby's Star (KIC 8462852) was first described by Boyajian et al. 2016, ["Where's the flux?"](https://arxiv.org/abs/1509.03622).
