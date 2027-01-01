# What did not work: seven attempts on proto-cuneiform accounts

Seven attempts, made on 2027-01-01 with an AI assistant (Claude), to learn what was managed in accounts of about 3350–3000 BC, and how. **None reached the pass mark.** They are recorded so that others need not repeat them, and so that the published findings can be read against the number of tries. No specialist has reviewed this.

Pass mark, fixed before attempt 1: at least 80% right, at least 20 cases, better than a simple baseline with p < 0.001, each test scored once. Same facts for machines: [`attempts.jsonl`](attempts.jsonl).

| # | Idea | Outcome | Result |
|---|---|---|---|
| 1 | Links between accounts of people, fields and animals | exploratory, not a test | led to the [note on MS 2437](../ms-2437-total.md) |
| 2 | SAG counts entries on other tablets too | inconclusive | fewer than 20 usable cases |
| 3 | Shared rare words mean the same findspot | **failed** | 11 of 19 (58%); random pairs 3.6% |
| 4 | Holders of fields and animals recur in livestock accounts | **failed** | 19/528 against 39/2,096, not significant |
| 5 | Restore a hidden number from the totals | **failed** | 27 of 37 (73%); baseline 30%; 65 of 102 abstained |
| 6 | Find calculation rules automatically, tablet by tablet | inconclusive | none found, but the method would miss most |
| 7 | Find calculation rules automatically, sign by sign over all tablets | **negative** | none for 193 signs; planted rules found 93% of the time |

## What can be concluded
- **Attempt 7 is the informative one.** Among 193 signs (8 or more tablets each in the searched half), probably none marks an amount that is an exact, constant fraction of the line directly above on 80% or more of its tablets. It does not exclude rounded rates, rules that hold only in some contexts, or rules linking distant lines. TAR and ratio 1 were left out on purpose. The other half of the tablets was not scored.
- **Attempt 5** confirms known practice (the reverse total is the sum of the main obverse lines) and shows its limit as an automatic repair tool: 11 of the 37 hidden numbers were simply 1; on the other 26 it was right 16 times (62%). Leaving out every tablet named anywhere in our earlier work, a broad filter, gives 14 of 21 (67%).
- **Attempt 6 shows nothing about the tablets.** With rules planted on the same 11 tablets the search found 22% of them (13% with 15% noise, 2% if 45% of the lines follow the rule).
- **Attempt 3**: shared words were mostly titles and goods, so they do not identify an office.

## Mistakes we made
- Attempts 2 and 4: the question was chosen before counting usable cases.
- Attempt 6: success on artificial accounts was first read as "the method works". The artificial accounts were larger and more regular than the real ones.
- Attempt 5: we first noted that correcting the scorer would give 81%. That was decided after seeing the answers, so it is withdrawn.
- Nine tablets whose totals are off by exactly 1 looked like scribal errors. Differences of 2 and 3 are nearly as common, so this is not evidence of errors.

An AI agent that had not done the work checked attempts 1–3 and 5–6 and found most of these.

## Not tried
Joint inference over all tablets (adds no new evidence) and simulating an office to separate tax from pasture (both produce the same rates, so the answer would be the assumption).

## What would help
Tablets of the same type outside the 6,398 used here, photographs to check damaged numbers, and the commentaries in the printed editions, which we could not read.

## Reproduce
`../../reproduce.sh`, then `./run.sh`, repeats attempts 5–7. Attempts 1–4 were one-off explorations; their code is not included. `rules_ja/` holds the rules as frozen before scoring (Japanese). `code/` is unchanged from the scoring runs, so file hashes in the rules can be checked; `near.py` and `power6.py` were written afterwards. Transliterations: [CDLI](https://cdli.earth) via [Nino-cunei/uruk](https://github.com/Nino-cunei/uruk).
