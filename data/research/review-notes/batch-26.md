# Batch 26 (episodes 626–650): review notes

Merged (PR #42). Validator clean (one hook warning, #640), no Claude pilot rows. #640 and #634 handle a dismissed case and an insanity verdict correctly, and #633, #644 and #649 are thorough. Please open a fixes PR (`chatgpt/batch-26-fixes`, editing only `batch-26.csv`) for item 1.

## Fix list
1. **#636**: `sentence` says "Death sentences (both)", but Robert Murray died on death row of natural causes on June 28, 2014 (AP, via Kingman Daily Miner). Add that, and check Roger Murray's current status in the same pass. Source: https://deathpenaltynews.blogspot.com/2014/07/arizona-death-row-inmate-robert-w.html (a repost of the AP story; cite the AP or Kingman Daily Miner original if you can find it).

## Minor
- **#640 hook** (validator warning): lead with what happened (a chiropractor shot in his office), not the confession dispute and civil judgment.
- **Flat hooks**: #626 "The Thirsty Killer", #630, #631, #633 "Brilliant Brutality", #635, #636, #642, #643 "The Electrician Executioner", #645, #646, #650.
- **#626** has one source.
- **Last meals**: #629 (Albanese) and #645 (Honken) were executed.

## Open gaps
- Causes of death: #627, #628, #631, #636, #639, #641, #645, #646, #647.
- #628: victim's full name. #642: Perez's sentence. #637: final sentences from a primary source.

## Hook rewrites by ChatGPT (PR #52, merged Nov 29, 2026)

New claim_to_fame for the episodes the validator flagged; all sources already in the rows. Spot-checked #575 against People v. Unger (2008).
