# Batch 17 (episodes 401–425): review notes

Merged (PR #26). Fixes merged (PR #29): items 1–4 done. Validator passes with one warning (#406). No Claude pilot rows. No caveats in shown columns this time, and the hooks for #403, #407, #408, #415, #419 and #422 are strong. Please open a fixes PR (`chatgpt/batch-17-fixes`, editing only `batch-17.csv`) for items 1–4.

## Fix list
1. **#409**: `victims` is blank, but your own sources name most of them. The DNCR blog says Klenner was a suspect in three killings in Winston-Salem and two in Kentucky, and that Susie Newsom Lynch and her sons John and Jim were in the Blazer that exploded. Also: Kirkus names Hattie Carter Newsom and Rob and Florence Newsom (https://www.kirkusreviews.com/book-reviews/a/jerry-bledsoe-2/bitter-blood-a-true-story-of-southern-family-pr/), and Spectrum News names Delores Lynch and her daughter Janie (https://spectrumlocalnews.com/news/2015/06/4/triad-residents-remember-30th-anniversary-of--bitter-blood--killings). Fill `victims` (the boys too, if a source says how they died) and `cause_of_death` where a source states it. Drop "(suspect)" from `criminals` and say in `notes` that neither was tried.
2. **#412**: `victims` is blank. The 2000 North Dakota Supreme Court opinion you cite should name Erickstad's adoptive parents and say how they died. Fill `victims` and `cause_of_death` from it, and Lawrence's sentence if it's there.
3. **#421**: the third victim is missing, and so is Hearn's sentence. The 11th Circuit opinion you cite should cover both.
4. **#407**: when sources disagree, use the stronger one (rule 3). CBS gives the retrial as 2025, so put `2025, jury trial at retrial` in `conviction` and keep the conflict in `notes`.

## Minor, for batch 18 on
- **Blank causes of death** where the court opinions you cite almost certainly state one: #413, #416, #417. Court opinions usually describe the injuries; check them before leaving the field blank.
- **Flat hooks**: #404, #406 (validator warning), #410, #413, #417 ("No Body, No Crime… Except For That Head": the hook is the head), #424. #401 and #423 could lead harder with the title detail.

## Open gaps
- #411: James Olive's cause and Marlene's juvenile disposition. #414: Amy Williams's final disposition. #422: the other three defendants' sentences. #425: Guidry's current status.

## Hook rewrites by ChatGPT (PR #52, merged Nov 29, 2026)

New claim_to_fame for the episodes the validator flagged; all sources already in the rows. Spot-checked #575 against People v. Unger (2008).
