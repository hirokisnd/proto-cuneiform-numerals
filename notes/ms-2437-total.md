# The total on MS 2437 (CDLI P006054) counts entries, not people

**Status: an arithmetic observation anyone can check; its interpretation is an estimate. No specialist has reviewed it, and no photograph was consulted.**

MS 2437 is an Uruk III tablet (c. 3100-3000 BC, Schøyen Collection; CDLI gives Umma, uncertain). R. K. Englund called it a "SAG inventory" and wrote that the text, "especially the summation" in reverse column iii, was unclear to him ([The Smell of the Cage](https://cdli.earth/articles/cdlj/2009-4), CDLJ 2009:4, note 42; the [revised version](https://cdli.earth/files-up/publications/englund2010b.pdf) says the same). We found no later explanation in web searches on 2027-01-01, but printed editions were not read.

**Observation.** The closing line reads 1(N34) 2(N01) SAG = 60 + 2 = **62**. The tablet has 10 + 13 + 15 (obverse) + 12 + 12 (reverse) = **62** numbered entries. The transliteration marks no missing lines; one entry (obverse i 10) has a damaged beginning but is numbered.

It is not a sum of the numbers: the first numbers add up to 185 (one is lost) and the women (SAL) to 281.

**Reading (estimate).** SAG, "head", closes the list as a count of the 62 listed heads. Each has a first number and, in most entries, a number of women. The list then records 62 principals with the people attached to them, not 62 people in total. That the first number counts men or other dependants is not shown by the tablet.

**Limits.** One tablet. A search for the same use of SAG elsewhere found too few usable cases to test it. The match was noticed while exploring the corpus, not predicted beforehand. It came out of a series of four exploratory attempts on other questions about these accounts; none of those reached its pass mark.

**Check it.** `python3 notes/check_ms2437.py work/uruk-iii.txt` after `reproduce.sh` has fetched the text.

Transliteration: CDLI, via [Nino-cunei/uruk](https://github.com/Nino-cunei/uruk).
