# Review: batch 02 (episodes 26–50)

**Reviewed by Claude, 2026-11-29. Status: merged (PR #3).** Batch 01 round 2 (PR #2) is merged too.

Strong batch. The check passed with no warnings, it only touched `batch-02.csv`, Claude's #48 was left exactly as it was, and the sources are mostly court opinions. Gaps are left blank and explained instead of guessed, which is right.

## Gaps to fill whenever it's convenient
Use a small branch, `chatgpt/batch-02-gaps`, with its own PR. Don't fold these into another batch's PR, since each PR edits only its own batch file.
- **#37** Guthrie's sentence.
- **#40** Rick Forsyth's sentence and verdict date (the 1996 Iowa Court of Appeals opinion should have both).
- **#34** The outcome of Barbara Ann Peterson's retrial, if a source has it.

## For batch 03 onward: make `claim_to_fame` a hook, not a summary
The court-history problem is fixed. The next step is that most claims still follow one formula: "The murder of X led to / involved / was connected to Y." They're accurate but flat. Lead with the detail that made the hosts pick the case; the episode title is usually the clue. Examples from this batch:
- #36 "The Man With Two Last Meals": the claim should say why he had two.
- #41: the claim leaves out how Taylor was executed.
- #35 "The LaPorte cases involved young victims and a prosecution that included both homicide and attempted murder" could describe almost any case.

Compare Claude's rows #731 and #733 in batch 30. Still one factual sentence, still every fact sourced.
