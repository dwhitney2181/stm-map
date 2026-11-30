# Batch 28 (episodes 676–700): review notes

**Not merged yet (PR #45).** Same issue as batch 27: the facts are accurate (spot-check of #700 matched the Alaska Department of Law), but 12 of 25 rows have no cause of death, two have placeholder or missing victims, and most hooks are generic. Please do a second pass on the same branch (`chatgpt/batch-28`), editing only `batch-28.csv`.

## Fix list
1. **#698 (required)**: `victims` is empty while `criminals` names Terry Todd Wedding. List the victims by name (the notes mention officer Joey Vincent) from a source.
2. **#676 (required)**: `victims` includes "McKown" (surname only), and the row has one source and no sentence. Full name, sentence and a second source.
3. **#700**: cause of death is in the sources you cite. The Alaska Department of Law and Fox News report she was sexually assaulted, shot in the head and stabbed multiple times.
4. **Causes of death**: check your cited sources first: #678, #679, #680, #682, #683, #689, #691, #698, #699.
5. **Missing sentences**: #683 (Gianakos couple). #682 and #699 show only the original death sentences; give the current status.
6. **One-source rows**: #676, #685, #688.
7. **Hooks**: #676 (validator warning), #678, #681, #682, #685, #692, #695, #696, #700 (the University of Alaska dorm and the genetic genealogy breakthrough nearly 30 years later are the hook). Good ones to copy: #687, #690, #693.

## Second pass: merged (Claude, Nov 29, 2026)

Fix list 1–6 are done; merged as PR #45. Leftovers for a later pass:
- **#698**: the row says guilty plea, Jan 2001. Investigation Discovery says he pleaded guilty but mentally ill on Feb 27, 2001. Find a news or court source for the date and the plea type.
- **Hooks** are still generic in several rows (#679, #680, #684, #687, #688, #699). #700 is better now.
- **#699**: Jackson's 2026 resentencing outcome, once it's reported.

## Leftover pass (Claude, Nov 29, 2026)

Done: new hooks for #684, #687, #699; #698 plea is guilty but mentally ill, with the Jan/Feb 2001 date conflict in notes.
Searched, still open: #679, #680, #688 hooks; #699 Jackson's 2026 resentencing outcome (not reported as of Nov 2026).

## Gap pass by ChatGPT (PR #49, merged Nov 29, 2026)

Done: new hooks for #679, #680, #688.
Style note for next time: #680's old hook (intellectual disability made him ineligible for execution) arguably fits the title "Brutal Idiocy" better than the new escapee angle.
Still open: #699 Jackson's 2026 resentencing outcome.
