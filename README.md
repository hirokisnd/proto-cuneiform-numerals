# Proto-cuneiform numerals: 10 or 6?

Estimated quantities for 1,117 undecided numerals on Uruk IV-III tablets (c. 3350-3000 BC).
**This is not a decipherment.** It settles, with stated error rates, which number system a numeral uses.

In proto-cuneiform the sign N14 is worth 10 x N01 when things are counted (sexagesimal S, bisexagesimal B) and 6 x N01 in
the grain capacity system (SE). Many notations are valid in both, so the quantity is undecided from the numeral alone.
`data/readings.csv` (and `.jsonl`) assigns a system and a value to 1,117 of 2,765 such numerals. The other 1,648 are left undecided.

## How far to trust it

The pass mark fixed before scoring was 99%. **It was not reached in either trial.** The data are released as estimates.

| Measured on | read as capacity: correct | read as count: correct | agreement with tablet totals |
|---|---|---|---|
| Trial 1, sealed half of the tablets | 186/188 (98.9%) | 118/118 | 42/42 |
| Trial 2, labels not used before (the released model) | 79/80 (98.8%) | 62/64 (96.9%) | 28/28 |

- `confidence = confirmed_by_total` (138 rows): a number on the reverse equals a sum of obverse entries under one reading only.
  About 1% of such matches are expected by chance.
- `confidence = estimated` (979 rows): inferred from the other signs and lines. Expect roughly 1 to 3 wrong in 100, and possibly
  more: the test labels are numerals whose notation gives the answer away, which may be easier than the undecided ones.
- The known errors are listed in `evaluation/trial*_result.json`. Trial 2 shares some tablets with trial 1 (different lines);
  on tablets not used before it scored 45/46.
- No specialist has checked the readings, and no photographs were consulted.
- Area texts (GAN2, N22, N50), where N14 is 18 x N01, and derived signs (N02, N04, N19, ...) are out of scope.

## Notes on single tablets

- [`notes/ms-2437-total.md`](notes/ms-2437-total.md): the unexplained total "62 SAG" on MS 2437 (P006054) equals the number of entries on the tablet, not the number of people.
- [`notes/failed-attempts/`](notes/failed-attempts/README.md): seven attempts to learn more from these accounts that did not reach the pass mark, with results, mistakes and code.

## Columns

`cdli_id`, `period`, `surface`, `column`, `line` locate the case. `numeral_damaged` is true if the edition marks the numeral with #.
`system` is `count` or `grain_capacity`; `n14_value` is 10 or 6. `value_in_n01` is the quantity in units of N01. `basis` is `total`, `context` or `total+context`. `capacity_score` is the model score (1 = capacity); rows were
decided at 0.85 and above or 0.05 and below.

## Method and reproduction

`./reproduce.sh` fetches the transliterations at a pinned commit, repeats both trials and rebuilds the data (about one minute).
Labels come from notation that is valid in one system only. Predictions never use the digits of the numeral they are about.
The model (extremely randomized trees) sees the signs of the case, neighbouring cases, and how the same signs are counted on other
tablets. The rules were written down before each scoring: `evaluation/trial1_preregistration_ja.md`, `trial2_preregistration_ja.md`
(in Japanese).

## Sources

- Transliterations: Cuneiform Digital Library Initiative, https://cdli.earth, through Nino-cunei/uruk 1.0
  (D. Roorda and J. C. Johnson, doi:10.5281/zenodo.1482791).
- Number systems: P. Damerow, R. K. Englund and H. J. Nissen, *Archaic Bookkeeping* (1993).
- The idea of solving numeral ambiguity by machine, for proto-Elamite: L. Born, K. Kelley, A. Sarkar et al. (2023), https://aclanthology.org/2023.cawl-1.9.

The analysis and code were produced with an AI model (Claude, Anthropic). Code: MIT. Annotations: CC BY 4.0.

## 日本語

約5千年前のウルクの粘土板で、記号 N14 が「10」(物の個数)か「6」(穀物の量)かを推定した表です。文字の解読ではありません。
先に決めた合格線 99% には届かなかったため、正解率を明記した「推定」として公開します。専門家の確認は受けていません。
