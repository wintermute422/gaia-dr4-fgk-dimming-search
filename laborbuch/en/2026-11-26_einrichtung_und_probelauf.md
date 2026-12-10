> English translation of [`../2026-11-26_einrichtung_und_probelauf.md`](../2026-11-26_einrichtung_und_probelauf.md). The German version is the original.

# Lab notebook, 26 November 2026: Setup and first test run

## What happened today

1. **Analysis plan fixed.** It is in `analyseplan.md` in this folder.
2. **Access to the archives checked.**
   - ESA's Gaia archive is switched off until 2 December. All it says is:
     "temporarily unavailable due to preparations for DR4".
   - A copy of the previous catalogue (Gaia DR3) is hosted at IRSA in
     California and works. I used that for today's trials.
   - Light curves of individual stars only become available on 2 December. I
     could not test this part with real data today.
3. **Sample counted.** Sun-like stars out to 100 parsecs, brighter than
   magnitude 14: **42,847 stars**. That is fewer than the "few hundred
   thousand" I had estimated. 5,864 of them are already marked as variable in
   DR3. The list is in `daten/stichprobe.csv`.
4. **Search program written and checked on invented data.**

## The test run, explained simply

I invented 2,000 light curves that look like Gaia's: about 45 visits in five
and a half years, a little noise, now and then a bad measurement. Then two
questions:

**Does the search raise an alarm although nothing is there?** In 18 of 2,000
cases (0.9 percent). Cause: two random bad measurements directly after one
another. With 42,847 stars that would be about 400 false candidates. The rule
"must be visible in all three colour bands" is not built in yet and will
lower this considerably.

**Do we find a real dimming again?** That depends almost entirely on how long
it lasts:

| Depth | 3 days | 10 days | 30 days | 100 days | 300 days |
| --- | --- | --- | --- | --- | --- |
| 7 % | 2 % | 3 % | 6 % | 50 % | 95 % |
| 10 % | 1 % | 5 % | 17 % | 67 % | 100 % |
| 20 % | 2 % | 5 % | 28 % | 82 % | 100 % |
| 40 % | 1 % | 7 % | 36 % | 91 % | 98 % |

The picture for this: [`probelauf_kuenstlich.png`](../probelauf_kuenstlich.png).

## What this means

- On average Gaia looks at a star only every few weeks. Dimmings that last
  only days almost always slip through the gaps.
- **We would probably not find Tabby's Star itself this way.** Its famous dips
  lasted only a few days.
- Dimmings from about 100 days upwards are well visible. That is a different
  but equally interesting kind: long occultations by dust clouds, discs or
  large companions.
- So our paper can honestly speak only about long-lasting dimmings. The table
  above will become part of the paper, recalculated with real Gaia timings.

## Open for 2 December

- Enter the names of the DR4 tables and of the warning flags (`gaia_zugriff.py`).
- Check how fast 42,847 light curves can be retrieved.
- Build in the three-colour rule as soon as it is clear what the data look like.
- Decide whether we extend the sample to 200 parsecs (about eight times as
  many stars).
