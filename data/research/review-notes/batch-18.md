# Batch 18 (episodes 426–450): review notes

Merged (PR #28). Validator clean, no Claude pilot rows, and no caveats in shown columns. Good hooks on #426, #429, #436, #439 and #446. Please open a fixes PR (`chatgpt/batch-18-fixes`, editing only `batch-18.csv`) for items 1–2.

## Fix list
1. **#433**: news coverage of the two sentencings (Fox News, NPR, NBC Connecticut, and the Division of Criminal Justice releases of Apr 19 and Apr 20, 2023) gives the missing details. DeMers was killed and Franco wounded with a samurai-style sword; Eisele was shot; and there were two separate 55-year sentences. Fill `cause_of_death` (`DeMers: sword wounds` / `Eisele: gunshot wound`), list both sentences in `sentence`, and put the sword in the hook (the title is "A Ghost With A Samurai Sword"). Sources: https://www.foxnews.com/us/uconn-student-gets-additional-55-years-killing-man-sword and https://portal.ct.gov/DCJ/Press-Room/Press-Releases/04192023Manfredonia. Reports differ on whether the total is 55 or 110 years; record that in `notes`.
2. **Blank causes of death, again** (batch 17 notes, minor item 1): #428, #440, #443, #446, #448, #449, #450. Before leaving one blank, check the court opinion or sentencing coverage you already cite; most describe the injuries. If a source really doesn't say, keep the field blank and say so in `notes`, as #441 does.

## Minor, for batch 19 on
- **Flat hooks**: #428, #431, #438, #442, #443, #449, #450. Lead with the title's detail, e.g. #431 "My Daddybrother Did It" or #449 "Deadly Golden Girls".

## Open gaps
- #426 and #431: sentences. #432: Linda Fields after the reversal. #437: Marshall's later sentence. #438: Gray's later sentence and Bushart's disposition. #440: the revised parole order. #449: resentencing.
