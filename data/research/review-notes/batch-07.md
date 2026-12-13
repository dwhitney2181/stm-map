# Batch 07 (episodes 151–175): review notes

Merged (PR #11). Validator clean. Spot-check: #162 (urologist found not guilty by insanity of smothering her parents, 92 and 86) matches news reports. Good use of court opinions throughout; #174 follows the wrongful-conviction format.

## Open gaps
- Reversed convictions with no retrial outcome found, so `criminals` is blank: #152 (Gary Cameron), #158 (Robert Earl Gaines).
- #161: sentences, Tony Hill's disposition and Peggy Stevens's outcome; #164 and #170 cause of death.

## Minor, for batch 08 on
- #167 `sentence` reads "25 years to life without possibility of parole", which is contradictory. Check the county release wording and fix in a later fixes PR.
- Flat hooks: #155, #173, #175. Use the title as the clue.

## PR #94 review (Dec 13, 2026)

- #158: `conviction` now names Robert Earl Gaines but `criminals` is still blank. Next pass on this episode: add him to `criminals` (the vacated 2005 verdict is sourced), or drop the name from `conviction`.
