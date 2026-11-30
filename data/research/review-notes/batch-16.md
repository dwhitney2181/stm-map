# Batch 16 (episodes 376–400): review notes

Merged (PR #25). Fixes merged (PR #27): items 1–5 and the #400 caveat are done. #398 had nothing confirmable, so Claude removed its empty row; it's back to unresearched (see Open gaps). Validator passes with one warning (#377). No Claude pilot rows in this batch. Good sourcing overall, and #380, #385, #390, #392 and #394 are solid. A few shown cells break rule 9 (caveats in data columns), so please open a fixes PR (`chatgpt/batch-16-fixes`, editing only `batch-16.csv`) for items 1–5.

## Fix list
1. **#398**: `claim_to_fame` is a caveat ("independent confirmation… remains outstanding"), and it shows on the map. Victim, date and cause come only from a fan episode guide, which isn't a source for facts. Either confirm them in a news or court source (the show's summary describes a mother and her grown daughter; the worklist lead names Jessica Melchick) and write a real hook, or blank `victims`, `cause_of_death` and `claim_to_fame` and explain in `notes`. Drop "(reported)" from `cause_of_death` either way.
2. **#391**: `cause_of_death` says "strangulation reported". Drop "reported", or blank Rebecca and James if the autopsy story doesn't state it.
3. **#395**: `cause_of_death` is blank, and a survivor is missing. Human Rights Watch says Sabetta shot and killed the three teens and that the Shermans' cousin Darryl Drake was shot and survived: https://www.hrw.org/reports98/police/uspo124.htm. Add `Darryl Drake, survived` and `Gunshot wounds`. Better hook: the teen who had filed a brutality complaint against the officer (a flashlight blow that knocked out two teeth) was shot dead by him, along with his brother and a friend.
4. **#381**: CP24 gives the ages (Ian 57, Nancy 49) and the sentence (life with no parole for 25 years): https://www.cp24.com/news/2025/06/23/house-hermit-david-snow-charged-in-1991-death-of-missing-woman/. Add them, and consider adding the Vancouver kidnapping spree to the hook.
5. **#377**: the hook is generic (validator warning). Lead with the memorable detail: a dancer engaged to several men at once. Your Daily Herald source is about the "Last Seduction" angle, so check whether that belongs in the hook.

## Minor, for batch 17 on
- **#400**: "precise fatal mechanism not determined" is a caveat in `cause_of_death`; move it to `notes`.
- **Flat hooks**: #376, #386, #388, #389, #393, #399. Titles point to the hook ("Titanic Insanity", "The Legend Of Curly's Cheese"). For #384, the title points to what happened to the grandmother.

## Open gaps
- #398: unresolved. The case wasn't confirmed in any independent source (the Times Herald-Record article in the old lead is blocked from here). Show summary: a mother and her grown daughter; old lead names Jessica Melchick.
- #382: Grant's sentence and the exact charges. #384: the sons' sentences. #389: sentence. #393: ruling after the Jan 2026 arguments. #397: Perry's cause of death. #399: later discharge status.

## #398 researched (Claude, Nov 30, 2026)

Identified from the Times Herald-Record article Desmond opened in Chrome: Amelia Vogel, killed by her daughter Jessica Melchick, Feb 16, 2003. Updated from three more Record stories Desmond found: second-degree murder charge, found unfit Sept 2003, insanity plea June 10, 2004. Final ruling (June 14, 2004 Record news brief): not responsible by reason of mental disease or defect; committed to Mid-Hudson Psychiatric Center. Nothing open.
