# Batch 19 (episodes 451–475): review notes

Merged (PR #30) after #460 was removed. The fix list below is kept for the record; item 2 (hooks) carries over to batch 21. Everything else is in good shape: no Claude pilot rows in this range, no caveats in shown columns, and causes of death are filled far more often than in batch 18. Spot-checks of #462 and #468 matched their reporting. Good hooks on #451, #461, #466, #468, #472 and #474.

Please push the fixes to the same branch (`chatgpt/batch-19`), editing only `batch-19.csv`. Item 1 is required; item 2 is optional but this is the moment to do it.

## Fix list
1. **#460 (required)**: the row has no sources, victims or criminals, so the validator errors (`needs at least one source URL`). Either research it properly (the title is "A Russian Doll Of Murders", Arlington Heights, IL: a young woman beaten to death a few years after her cousin was murdered, then the killer's husband kills someone and blames his ex-wife's "spirit") or delete the row. If you delete it, it stays listed under Open gaps below, as #398 was in batch 16.
2. **Flat hooks** (same note as batch 18): lead with the title's detail instead of a generic summary.
   - #452 "Boobs, Butts & Cold Blooded Murder", #453 "Torture, Torment & Terror", #456 "Horrors In The Graveyard", #457 "The Kinky Killer", #458 "The Murder Video Shocker" (the surveillance video is the hook; confirm it in a source first), #462 "The Old Flame & The Dominatrix" (the restraint-rigged treehouse and dominatrix side business are in the reporting), #467, #469, #471 "The Talented Mr Psychopath".
   - #463 and #470 are court history (DNA-testing requests, double jeopardy). Use what the case is known for; #470's title is "Friday The 13th".

## Open gaps
- #460: case not identified (if the row is removed).
- #457: Kevin Bryant's charge and sentence. #456: Kryla's sentence. #465: Klindt's sentence and cause of death. #459, #466, #475: causes of death. #451: Matlock's sentence.

## For batch 20 (476–500)
`batch-20.csv` already exists on `main` with Claude's pilot row **#500**. Add your rows to that file and leave the #500 row exactly as it is (QA it instead, per RESEARCH.md).
