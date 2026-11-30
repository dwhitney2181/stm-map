# Batch 22 (episodes 526–550): review notes

Merged (PR #34). Validator clean, and Claude's pilot row #526 is unchanged. Good hooks on #532, #536, #540, #541, #545 and #548, and #537 follows the wrongful-conviction format correctly. Please open a fixes PR (`chatgpt/batch-22-fixes`, editing only `batch-22.csv`) for items 1–2.

## Fix list
1. **#532**: `victims` shows only "Bonge". She is Sheila Bonge, 59, shot while snowblowing on Dec 26, 2017 (AP via WGVU, https://www.wgvunews.org/news/2018-10-16/man-convicted-of-killing-neighbor-while-she-cleared-snow, and Patch, https://patch.com/michigan/grand-rapids/michigan-man-admits-he-killed-neighbor-over-snowblowing). Set `victims` to `Sheila Bonge (59)`, `crime_date` to `Dec 26, 2017`, and add those sources. Patch has the confession detail (shot in the back of the head) for `cause_of_death`.
2. **#549**: `criminals` reads "Taw Benderly (suspect)". He was never charged, and "(suspect)" is a caveat in a shown column. Leave `criminals` blank and say in `notes` who authorities suspected and that he died before any charge, with the source. The same applies to #548's second death if a source doesn't say authorities formally named Lewis; if one does, keep it.

## Minor, for batch 23 on
- **Flat hooks**: #528 "Murder Math" (plea history), #538 "Dead With No Head", #539 "Human Snakes", #542 "Biting Off More...", #543, #547 (the fake job ad on Craigslist is the hook), #550.
- **Duplicate sources**: #528, #530 and #537 each list two links to the same document. Count them as one and find a second source where you can.

## Open gaps
- Causes of death: #529, #535, #536, #542, #544, #546, #550 (several have no recovered body, so blank is expected).
- #544: Frey's final sentence. #534: accessories' sentences. #537: Bambi Bennett's disposition. #533: victim ages.
