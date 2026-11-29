# Batch 10 (episodes 226–250): review notes

Merged, and fixes merged (all four items done). Validator clean. Spot-check: #229 (Tea police chief Edward McDowell, jury conviction for first-degree murder of his wife Barbara, life) matches the South Dakota Supreme Court opinions. #231 follows the wrongful-conviction format; #243 and #249 hooks are good.

## Fixes (one PR, branch `chatgpt/batch-10-fixes`)
1. Full names in `criminals`, not surnames: #229 "Plucker (accomplice)" needs her full name from the opinion or news (same problem as #203 in batch 09). If it can't be found, leave her out of `criminals` and explain in `notes`.
2. Caveats out of shown columns: #241 `victims` "(identified by prosecution)" goes to `notes`. #241 also lists a Goshea sentence with `criminals` blank; add Goshea to `criminals` (the original conviction was real) and keep the reversal in `sentence`.
3. #248 hook contradicts the row: it says "a separate defendant was convicted," but the row lists Bushey as the convicted killer of Jacqueline Nance. Rewrite it so it agrees with the other columns.
4. Rewrite flat hooks: #227, #228, #230, #232, #236, #238, #240, #246, #250. #230 especially: say what made the case infamous. The batch 09 fixes PR hit the right level (#206 rock-paper-scissors, #222 "murder shoes"); do that on the first pass.

## Open gaps
- Sentences or outcomes missing: #226 (other participants), #228 (Payne, Lee), #232, #233 (Woodmansee), #235, #236 (retrials, Hughley), #237, #242 (Taylor), #246, #248, #250.
