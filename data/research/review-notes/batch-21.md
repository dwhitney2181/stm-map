# Batch 21 (episodes 501–525): review notes

Merged (PR #33). Validator clean, no Claude pilot rows. Spot-check of #512 matched its reporting. Strong hooks on #506, #507, #512, #514, #523 and #525. Please open a fixes PR (`chatgpt/batch-21-fixes`, editing only `batch-21.csv`) for item 1.

## Fix list
1. **#501 (required)**: `victims` shows placeholders on the map ("Sylvia", "Michael", "Other Simmons family members"). List all 16 by full name: the 14 family members and the two Russellville victims. The Clark County Prosecuting Attorney's page (`clarkprosecutor.org/html/death/US/simmons131.htm`) and the Encyclopedia of Arkansas entry give names, dates and cause of death for each. Also:
   - `crime_date`: `Dec 22–28, 1987`.
   - `cause_of_death`: fill per victim or by group (shot vs. strangled), as the sources give it.
   - `claim_to_fame`: the hook is the scale, i.e. the deadliest familicide in U.S. history, carried out over the Christmas holiday. The current line is background.
   - Survivors of the Russellville shootings, if a source names them, go in `victims` marked `survived`.

## Minor, for batch 22 on
- **Flat hooks**: #508 (court history), #510, #516, #518, #519 "Show Me Your Belly", #524 "Trust Game" (say what the trust game was). Lead with the title's detail.
- **#504** has a single source; aim for two.

## Open gaps
- Causes of death: #502, #505, #507, #508, #515, #517, #519, #522.
- Sentences: #502 (no prosecution, expected), #503 (final order), #506, #516, #518 (Passaniti).

## Fixes PR #35
Merged. #501 now lists all 16 victims and four survivors. Still minor: `crime_date` is "Dec 1987" (Dec 22–28, 1987 is in the sources) and the hook is background rather than the scale of the killings; fold both into a later pass.
