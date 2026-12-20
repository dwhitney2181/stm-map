# Batch 31 (episodes 751–756): status

All six episodes researched by Claude; QA by ChatGPT merged (PR #48).

## QA follow-up (Claude, Nov 29, 2026)

QA notes are addressed and deleted from the rows. Still open:

- **#751**: Backus's 48-year conspiracy term (QA cited a federal habeas order on docs.justia.com) and Coit's June 2026 clemency request (Steamboat Radio). Neither page would load for me, so neither is shown. Coit's term is corrected from 47 to 48 years per the 2002 Colorado Court of Appeals opinion.
- **#756**: cause of death is blank until a source establishes it.

## Leftover pass (Claude, Nov 29, 2026)

Searched, still open: #751 Coit clemency and Backus's term (no coverage found); #756 cause of death.

## QA gap pass by ChatGPT (PR #50, merged Nov 29, 2026)

Applied: #751 Backus life plus 48 years, May 23, 1995 (federal habeas order); that part of the QA note deleted.
QA note left in the row, source wouldn't load for Claude: #751 Coit's June 2026 clemency request (Steamboat Radio).
Still open: #756 cause of death.

## Source quotations by ChatGPT (PR #51, merged Nov 29, 2026)

Applied from the quoted Steamboat Radio line, QA note deleted: #751 Coit's June 2026 commutation request. Outcome still unreported.

## Weekly PR #74 (#757), merged Dec 5, 2026
- Spot-checked against AP/CBS/encyclopedia coverage: ages, sentences and pleas hold up.
- The PR had no `content-warnings.csv` row; Claude added #757 (`child sexual`). Weekly PRs must add a warnings row for each new episode (RESEARCH.md, "Content warnings").

## Weekly PR #75 (#758), merged Dec 5, 2026
- Checked against The Nugget, the Charley Project and coverage of the unsealed 2013 plea: dates, ages, the secret no-contest plea and the parole waiver hold up.
- Again no `content-warnings.csv` row; Claude added #758 (`child sexual`). The PR said ChatGPT's weekly task limits it to the batch CSV, which conflicts with RESEARCH.md; Desmond is updating that task.

## Weekly PR #87 (#759–760), merged Dec 13, 2026
- #759 checked against the Illinois appellate order (2025 IL App (5th) 230221-U), the Daily Herald/AP and KFVS: disappearance date, 40 + 5 consecutive (45) on top of the separate 20-year term, Dec 2019 jury trial, the accident claim and the cremation promise all hold up.
- #760 checked against both Delaware opinions (2011 Supreme Court, 2015 Superior Court): Aug 13 killing, pronounced Aug 14, blunt force trauma, the three convictions, Oct 30, 2009 verdict, the missed rehearsal and the `sexual` warning (cucumbers inserted in the corpse) all hold up.
- For next time: #760's victim age is in the 2015 opinion (Mumford was 44); fill it rather than noting it as unverified. The WMDT link for the 2017 resentencing now redirects to the homepage; swap in a working source when one turns up.
- The PR itself had no `scenes.csv` rows; 757–760 came in through the scenes pass (PR #90). Weekly PRs should still add one per new episode (RESEARCH.md, "Scenes").

## Weekly PR #98 (#761), not merged, Dec 20, 2026
Checked against the 3rd Circuit opinion (2022), Commonwealth v. Travaglia (Pa. 2011), the Post-Gazette (2011), WPXI (2020) and the Butler Eagle (2022). Names, the Miller-case charges (first-degree murder and conspiracy, Pa. 2011 opinion), the 1981 joint jury trial, Lesko's 1995 resentencing upheld in 2022, and Travaglia's 2005 resentencing and Sept 2017 death all hold up. Fix these on the same branch, then the PR can merge:

1. **Content warning:** tag `gore`. The 3rd Circuit opinion and WPXI both say Nicholls was tortured ("beat and tortured him", WPXI). A blank row is wrong here.
2. **`crime_date`:** the dates are in the sources: `Dec 27, 1979 – Jan 3, 1980` (Levato Dec 27; Newcomer Jan 1; Nicholls Jan 2; Miller Jan 3; 3rd Circuit opinion and WPXI).
3. **Levato's age:** the 3rd Circuit opinion (stronger source) says 52; the Post-Gazette, WPXI and Butler Eagle say 49. Per rule 4, use 52 and record the 49 in `notes`.
4. **`cause_of_death`:** published, so fill it. Levato, Newcomer, Miller: shot (3rd Circuit opinion; Miller: two .38 bullets, Pa. 2011). Nicholls: shot, beaten and left in a frozen lake; the 3rd Circuit notes the record doesn't settle whether he drowned, so say that in `notes` and keep the shown value to what's stated.
5. **`claim_to_fame`:** say the hook, not that it's "remembered for" one. E.g. two young drifters' week-long "kill for thrill" spree ends when they shoot a 21-year-old rookie Apollo officer during a traffic stop (WPXI, Post-Gazette).
6. **`criminals`:** add ages at the time as WPXI states them (both 21).
7. **`scenes.csv`:** add a row for #761 (the episode centers on Officer Miller: a traffic stop just over the line in Oklahoma, Westmoreland County, near the Apollo Stop-and-Go; WPXI, Pa. 2011). Check the `query` on OpenStreetMap, or use `unknown` if it won't place honestly.
8. **#762 is missing.** `worklist.csv` lists New Bloomfield, Missouri (released Dec 19) as unresearched. Add its row, warnings row and scenes row to this PR (and retitle it "episodes 761–762").

## Weekly PR #98 (#761–762), merged Dec 20, 2026 after the fix round
- All eight fixes above applied on the branch; validator clean; only the three allowed files changed (plus the #760 fixes requested on Dec 13).
- #762 checked against AP, Fox News, KOMO and the Missouri AG: Bonnies 25 and 28, Dec 23, 2006, March 2008 guilty plea, Aug 2008 death sentences, Apr 9, 2024 execution, last meal and the `sexual` warning all hold up.
- For next time:
  1. #762 `claim_to_fame` is a crime summary. The hook is the clemency bid backed by about 70 corrections officers who called him a model prisoner; lead with that.
  2. #762 `cause_of_death` is a full sentence; use the short form (`Shotgun wounds to the head`).
  3. Dorsey's age (34) isn't stated in the cited sources; give an age only when a source states it.
  4. #760 cites hallapproved.com, an aggregator; prefer the court's own copy of the 2018 order when one turns up.

## PR #99 (#760, #762 fixes), merged Dec 20, 2026
- All four "for next time" items above applied. #760 now cites the Delaware Supreme Court's own Jan 31, 2018 order on CourtListener (footnote 5 dates the Apr 28, 2017 resentencing). #762 leads with the corrections officers' clemency support (AP: 72 officers), uses the short cause of death, and drops Dorsey's unsourced age. Validator clean.
