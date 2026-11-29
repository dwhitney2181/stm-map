# Batch 09 (episodes 201–225): review notes

Merged, and fixes merged (all three items done). Validator clean. Spot-check: #203 (Hampton officer Robert McLaughlin Sr. killed neighbor Robert Cushing, June 1, 1988; pardon hearing denied 2024) matches news reports, except the accomplice (fix 1). #214 hook (Thompson v. Oklahoma) is good.

## Fixes (one PR, branch `chatgpt/batch-09-fixes`)
1. #203 `criminals`: "His wife, Cook (accomplice)" → `Susan McLaughlin (later Cook; wife, accomplice)`. She was convicted of accomplice to first-degree murder, conspiracy and two counts of witness tampering, and is serving life without parole (InDepthNH, https://indepthnh.org/?p=428081). Add her to `charge` and `sentence`; McLaughlin Sr.'s conviction was 1990, first-degree murder and conspiracy, life without parole.
2. Keep dispositions out of `criminals`: move "(original conviction vacated)" in #206 and "convictions vacated" in #216 to `sentence`/`notes`. Names and roles only in `criminals`.
3. Rewrite flat hooks using the episode title as the clue: #201, #204, #206, #210, #211, #213, #222, #223, #224, #225. This was flagged in batch 08 too. A hook should say what makes the case memorable, not "X was linked to Y after an investigation." Examples of the bar: #209, #214, #220.

## Open gaps
- Sentences or final outcomes missing: #202 (Yost), #204 (Stuffel; Arnold retrial), #205 (Hoffman resentencing), #206 (Whelchel retrial), #213 (Serrano), #214 (Mann, Jones), #221.
