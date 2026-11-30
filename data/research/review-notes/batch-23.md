# Batch 23 (episodes 551–575): review notes

Merged (PR #37). Validator clean (two hook warnings, below), no Claude pilot rows. Spot-check of #574 matched KSL and Gephardt Daily (1–15 years for second-degree felony murder under the plea). Good hooks on #553, #558, #559, #561, #568 and #571; #569 and #566 handle unsolved and uncharged cases correctly. Please open a fixes PR (`chatgpt/batch-23-fixes`, editing only `batch-23.csv`) for items 1–2.

## Fix list
1. **#555**: `victims` has a placeholder line, "Two surviving fishermen". Name them from a source and mark each `survived`, or drop the line and describe the 2008 shooting in `notes`.
2. **#557**: `criminals` is blank but `sentence` gives a sentence, so the map shows a sentence with no one attached. The jury did convict James Krauseneck, and the hook already says so. Put him in `criminals`, and state the outcome as a fact in `sentence`, e.g. `25 years to life; died in prison in 2023 while his appeal was pending`. If a source says the conviction was abated, say that in `sentence` too; the missing dismissal order goes in `notes`.

## Minor, for batch 24 on
- **Hooks flagged by the validator**: #557 and #575 "Lady In The Water". Lead with what happened, not the forensic or appeal history.
- **Flat hooks**: #551 "The Hammer Hands Killer", #552 "Too Many Dead Neighbors" (the earlier dead neighbor is the hook), #556, #562, #563, #564 "First Family Of Murder & Pecans", #567, #573, #574 "Murder Selfies".
- **#564** relies on a blog for two sentences; confirm in news or court records.

## Open gaps
- Causes of death: #551, #555, #562 (coroner undetermined, expected), #563, #564, #566, #573, #575.
- Sentences: #560, #565 (Guthrie after appeal; Naomi Cloud and Corprew). #570: Milledge's disposition.

## Hook rewrites by ChatGPT (PR #52, merged Nov 29, 2026)

New claim_to_fame for the episodes the validator flagged; all sources already in the rows. Spot-checked #575 against People v. Unger (2008).
