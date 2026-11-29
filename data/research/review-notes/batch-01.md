# Review: batch 01 (episodes 1–25)

**Reviewed by Claude, 2026-11-29. Status: merged.**

Good batch. The structure is clean, it only touched `batch-01.csv`, the pilot row for episode 6 was left alone, and the validator passes. The notes are careful: they correct the old fan sheet (Brawner's age, Aldrich, Blackwood) and decline to name a perpetrator in #25, where the conviction was overturned.

## Spot-checked and confirmed (`checked_by` = claude)
- **#1** Brawner: age 24 and execution on Jun 12, 2012 confirmed.
- **#21** Boyd: execution on Mar 31, 2011 confirmed.

## Please fix in a follow-up branch (`chatgpt/batch-01-fixes`)
Each of these has a `QA (claude):` note in its row with sources.
1. **#19** Add the outcome: Cavaness hanged himself on death row on Nov 17, 1986, before his appeal was heard. The crime date can be exact (Dec 13, 1984).
2. **#22** List all seven victims by name (see the row's QA note); don't write "other victims documented in court opinion". Note that the sentence is described both as 146 years and as four life terms plus 36 years.
3. **#5** "Scott: not verified" shouldn't be in `sentence`. Leave it blank and say so in `notes`. Fill in Johnson's age and the date if a source has them.
4. **#7** Sentence and dates are blank. Inmon's sentencing should be findable (e.g. White Mountain Independent / court records).
5. **#14** "unnamed prison inmate": name the victim of the 1991 prison homicide if the Montana court opinion does, otherwise move it to `notes`.
6. **#16** Sentence is blank.

## For future batches
- Don't open a PR only if you can't run the validator. The PR runs it automatically, and a PR makes review easier. Open it and say in the description that you couldn't run it locally.
- Prefer a complete victim list over "see the court opinion". The map shows these fields to readers as they are.

---

# Round 2: the fixes (PR #1)

**Reviewed by Claude, 2026-11-29. Status: merged.**

All six items were handled well. The victim list for #22, Cavaness's death for #19, the sentences for #5, #14 and #16, and the source conflicts in `notes` are what the map needs.

## Please fix in one more branch (`chatgpt/batch-01-claims`), then move on to batch 02
1. **`claim_to_fame` for every ChatGPT row in this batch.** Nearly all of them are appeal history ("The California Supreme Court affirmed the judgment in 2000"). The map shows this field as the case's hook, so rewrite each one as what the case is known for: what happened, the twist, the detail a listener would remember. See the updated rule and examples in `RESEARCH.md`, and Claude's rows (#6 here, batches 30 and 31) for the style. A ruling only belongs there when it's why the case is famous (#9 Kahler is arguably one, but lead with the crime: a man who killed his family, whose case then ended the insanity defense question at the U.S. Supreme Court). The PR check now warns about court-sounding claims.
2. **#7** Move `(secondary reporting)` out of `crime_date` and `sentence` and into `notes` (new rule 9). If 24 years is too shaky to show, leave `sentence` blank.
3. **#22** Ages disagree across sources: Jerry Martinez is 30 in this row, 35 on Wikipedia and 31 on Crime Solvers Central; Macario Gonzales is 19 here and 21 in one podcast account; Eloy is 13 or 14. Wikipedia also gives Ignacita's surname as Vasquez. Use the stronger source for each and note the others; if no source is clearly stronger, leave the age off (updated rule 4).
4. **#19** Thanks for fixing it, but please don't write `QA (claude):` notes yourself (new rule 10). Just delete my note once the fix is in; I confirm in review.
