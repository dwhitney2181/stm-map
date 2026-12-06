# STMurder Map: notes for Claude

An interactive map of every Small Town Murder episode, served by GitHub Pages at https://dwhitney2181.github.io/stm-map/. Desmond owns it. Claude is the lead developer and research reviewer; ChatGPT researches through branches and pull requests. **Read `RESEARCH.md` before any research or review**; it has the roles, the schema and the rules for facts.

## How the pieces fit
- `tools/fetch_sources.py` downloads the show's RSS feed, the old fan spreadsheet and Desmond's Google Sheet (tab "STM", gid 0) into `data/raw/`. `tools/build.py` merges them with `data/research/batch-*.csv` into `data/episodes.json`, `data/research/worklist.csv` and `data/case_details.csv`. `index.html` is the whole site.
- Per field, the map uses Desmond's sheet first, then research, then the fan sheet. Never copy research into Desmond's sheet: his cells override the map, so a copy there would freeze old values. His sheet's "Case details (live)" tab reads `data/case_details.csv` on its own.
- The "Update the map" Action runs weekly and on pushes that touch `tools/`, research batch files or overrides. It fetches, geocodes, rebuilds and commits the generated files. "Check research" runs the validator on PRs and pushes.
- Content warnings: labels and auto-tagging live in `tools/content_warnings.py`; reviewed tags in `data/research/content-warnings.csv` (rules in RESEARCH.md). Review those PRs like research PRs: validator passes, only that file changes, spot-check a few tags.
- Scenes: `data/research/scenes.csv` moves a pin from the town center to a public crime scene or body-discovery site (`tools/scenes.py`, rules in RESEARCH.md). Homes are never pinned and no home address goes in the repo; reject any PR that adds one. Spot-check a few: is the place public, and does the label match the source? Home locations go only in the private repo dwhitney2181/stm-private (`homes.csv`); review its PRs too (every `home` scene has a row there, places come from a listed source, nothing from people-search or property sites). Never copy anything from it into this repo.
- The map shows no source labels and no references to Desmond or the fan sheet, and no killers' photos (he asked; the answer was no).

## Working in this environment
- From the shell only GitHub is reachable. Feed, Sheets, OpenStreetMap and Wikipedia fetches happen in the Action, not here.
- `gh` isn't authenticated. Read PRs, branches and Action runs with `curl -s https://api.github.com/repos/dwhitney2181/stm-map/...` (public repo).
- Push with `git -c push.negotiate=true push origin main`. If it's rejected, `git pull --rebase origin main` first.
- Commit only source files (research CSVs, `batches.csv`, review notes, code). The Action rebuilds and commits the generated files, so committing them yourself just risks conflicts.

## Reviewing a ChatGPT pull request
1. `git fetch origin "+refs/heads/BRANCH:refs/remotes/origin/BRANCH"`, then `git diff --stat main...origin/BRANCH`. It should change only its own `data/research/batch-NN.csv`.
2. Check out that file from the branch, run `python3 tools/validate_research.py`, and diff its rows against `main`. Pilot rows by Claude must be unchanged.
3. Spot-check a few rows against their sources (a couple of searches, not a re-research). Look for facts not in a listed source, calculated ages, caveats in shown columns, and `claim_to_fame` that's a summary or court history instead of the hook.
4. Restore `main`'s copy, then either merge (`git merge --no-ff origin/BRANCH`, push; GitHub marks the PR merged) or write `data/research/review-notes/batch-NN.md` with a numbered fix list. Minor style issues: merge and note them for the next batch rather than sending the batch back.
5. Update the batch's status and notes in `data/research/batches.csv`.

## Weekly review (scheduled, Sunday 6 am Utah)
ChatGPT researches each week's two new episodes at 4 am Sunday (`chatgpt/weekly-YYYY-MM-DD`, see RESEARCH.md). The scheduled review follows "Reviewing a ChatGPT pull request" above, with these differences:
- A weekly PR may add rows only for episodes above 756 that weren't researched before, in their own `batch-NN.csv`, plus those episodes' rows in `content-warnings.csv` and `scenes.csv`. Existing rows must be unchanged.
- Spot-check every new row (there are only two or so). Merge if the check passes and the spot-checks hold up; minor style issues go in review notes. Otherwise don't merge: write the fix list in `data/research/review-notes/batch-NN.md` and push it.
- When a batch reaches its 25th episode, add the next batch to `batches.csv` (`NN,X-Y,chatgpt,in-progress,weekly research by chatgpt`) and set the full one to `merged`.
- Nobody is watching the run. If there's no PR, or a step is refused, stop and report rather than working around it. Don't delete branches.

## Researching a Claude batch
- Start from `data/research/worklist.csv` (title, town, the show's summary, any old leads) and `data/research/review-notes/batch-NN.md` if there is one. Episodes after about #550 have no leads, so identify each case from the town plus the summary.
- Budget about three searches per episode. If one won't resolve, skip it and list it in the batch's review-notes file for later rather than burning searches.
- Write rows to `data/research/batch-NN.csv` with `researched_by` = `claude`, validate, commit and push one batch at a time.

## Filling gaps with Newspapers.com (Desmond's subscription, via his Chrome)
- Work from `data/research/review-notes/gap-list.md`, priority section first. Tick items as they're done.
- Only when Desmond's Chrome is connected (Claude in Chrome tools). Search: `https://www.newspapers.com/search/results/?keyword="Surname"+"Other name"+Town&date-start=YYYY&date-end=YYYY&sort=paper-date-asc`, then `get_page_text` for the hit list. Prefer the local paper; sentencing stories usually run 3–18 months after the crime.
- Pages are images: open `https://www.newspapers.com/image/ID/?terms=Surname`, wait ~5 s, screenshot at scale 0.6 and read the highlighted story (zoom if needed). `get_page_text` and `/newspage/` don't give the article text.
- Cite the page as `https://www.newspapers.com/image/ID/` in `sources`, name paper and date in `notes`, keep a public page as `case_link` when there is one. Same fact rules as any research.
- Budget ~6 browser calls per episode; skip and note anything that won't resolve. The Times Herald-Record (recordonline.com) is also subscribed and its articles read as text.

## Keeping usage down
Desmond's usage is limited. Keep replies short. Don't re-read big files (`episodes.json` is large), and don't spawn subagents. When a chat gets long, finish the current batch and suggest starting a fresh chat; everything needed is in this repo.
