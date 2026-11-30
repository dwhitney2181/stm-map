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
