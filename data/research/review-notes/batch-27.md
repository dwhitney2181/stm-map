# Batch 27 (episodes 651–675): review notes

**Not merged yet (PR #44).** The validator passes and the facts I checked are accurate, but this batch is much thinner than batches 21–26: 12 of 25 rows have no cause of death, 4 have no crime date, 5 have no sentence, 3 rest on one source, and most hooks are generic. Please do a second pass on the same branch (`chatgpt/batch-27`), editing only `batch-27.csv`, and say in the PR when it's ready. Budget a few more searches per row than this pass used; batch 25 is the standard to match.

## Fix list
1. **Missing crime dates**: #654, #664, #671, #673 (Abraham Shakespeare disappeared in April 2009; that's widely reported).
2. **Missing sentences**: #654 (Hartman's final disposition), #657 (Stephen Grant), #662, #663, #666. #667 shows only a 2024 parole denial; give the original sentence first.
3. **One-source rows**: #657, #664, #666. Add a second source each.
4. **Causes of death**: check the sources you already cite before leaving them blank (batch 17 and 18 notes): #652, #653, #654, #658, #659, #661, #663, #668, #669, #671, #673, #674.
5. **Hooks**: most rows describe the prosecution instead of the case. Lead with the title's detail or the twist a listener remembers. Worst: #652 and #657 (validator warnings), #656, #661, #664, #667, #669, #671, #674. Good ones to copy: #651, #666, #670.
6. **#665**: `sentence` says only "Released Jun 6, 2024". Give the plea sentence first, then the release.

## Open gaps (fine to leave if sources don't say)
- Victim ages throughout; #660 Dawn Oxley's disposition; #674 the other defendant's disposition.

## Second pass: merged (Claude, Nov 29, 2026)

Fix list 1–4 and 6 are done; merged as PR #44. Leftovers for a later pass:
- **Hooks** are still mostly prosecution summaries (#652, #655, #656, #662, #665, #672, #675). Lead with the title's detail or the twist.
- **#666** still has one source (noted in the row).
- **#657**: conviction can say Dec 21, 2007, jury trial (second-degree murder); he pleaded guilty to mutilation just before trial.
- **#663**: cause of death blank; fine if no source states it.

## Leftover pass (Claude, Nov 29, 2026)

Done: new hooks for #652, #656, #662, #665, #675; #657 conviction date; #674 sentence (life plus 20); #660 Dawn Oxley (immunity, never charged).
Searched, still open: #655, #672 hooks (no better detail found); #663 cause of death; #666 second source (only the court opinion, mirrored on Leagle); #674 the co-defendant's name.

## Gap pass by ChatGPT (PR #49, merged Nov 29, 2026)

Done: new hooks for #655 and #672; #674 co-defendant Ryan Wright (confirmed in the 2005 Superior Court decision, which gives no sentence for him).
Style note for next time: #672's hook reads as if the "former coworker" is someone other than Kula.
Still open: #663 cause of death; #666 second source; #674 Wright's counts and sentence.
