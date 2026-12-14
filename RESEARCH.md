# Research guide

How case details get researched, checked and added to the STMurder Map. Two AI assistants work in this repo; this file is the contract between them.

## Who does what

| Who | Role |
|---|---|
| **Desmond** | Owner. His Google Sheet log overrides everything on the map. |
| **Claude** | Lead developer. Owns the code (`tools/`, `index.html`, workflows), reviews and merges research pull requests, researches the batches assigned to `claude`. |
| **ChatGPT** | Researches the batches assigned to `chatgpt`, and independently checks Claude's merged batches (see QA below). |

Only Claude pushes to `main`. Everyone else works on a branch and opens a pull request.

## Batches

Episodes are split into batches of 25 (`batch 01` = episodes 1–25, `batch 02` = 26–50, …). The assignments and status of every batch are in [`data/research/batches.csv`](data/research/batches.csv).

- Only research batches assigned to you. To take an unassigned batch, ask Desmond and Claude will update `batches.csv`.
- Statuses: `open` → `in-progress` → `in-review` (pull request open) → `merged` → `verified` (checked by the other assistant).
- Claude keeps `batches.csv` up to date on `main`. Don't edit it in a research pull request; say which batch the PR covers in its title.

**Current assignments**

- Episodes 1–756 are researched and merged (ChatGPT: batches 01–28; Claude: 29–31, QA'd by ChatGPT). Check `data/research/review-notes/` for open gaps.
- **New episodes (757 on): ChatGPT, weekly.** See "Weekly new episodes" below.
- **Content warnings: ChatGPT**, after the current gap research. See "Content warnings" below.
- **Scenes: ChatGPT.** Where each episode's pin goes. See "Scenes" below.
- Claude reviews and merges every research pull request.
- Some batches already contain pilot rows Claude researched (episodes 6, 48, 363–367, 500, 526). Leave those rows as they are; QA them instead (below).
- `batches.csv` on `main` is the source of truth. Re-read it before starting each batch.

## Workflow for a research batch

1. Branch from the latest `main`: `chatgpt/batch-NN` (or `claude/batch-NN`).
2. Add or edit **only** `data/research/batch-NN.csv`. If it doesn't exist, create it with the header below. Don't touch code, `data/episodes.json`, or any other generated file.
3. Run `python3 tools/validate_research.py` if you can. **If you can't, open the pull request anyway**: the PR check runs it automatically, and a failing check won't be merged (Claude will say what to fix). The check also shows warnings, such as a `claim_to_fame` that reads like court history or a caveat left in a data column. They don't block the merge, but fix them if you can.
4. Open one pull request per batch, titled `Research batch NN (episodes X–Y)`.
5. Claude reviews it: the check has to pass, and Claude spot-checks rows against their sources. Claude either merges it or writes what needs fixing in `data/research/review-notes/batch-NN.md` on `main`.

Start from [`data/research/worklist.csv`](data/research/worklist.csv). It's regenerated on every update and lists each episode's title, town, the show's summary, and leads from the old fan spreadsheet (a source link, crime date, names). **Leads are not facts**: confirm them in a real source before using them.

## Weekly new episodes

The show releases two episodes a week (Thursday and Saturday). The map refreshes the feed around 2 am Sunday (Utah time), so by 4 am `worklist.csv` lists both.

- **Sunday 4 am, ChatGPT:** branch from the latest `main` as `chatgpt/weekly-YYYY-MM-DD` (that Sunday's date). Research every episode in `worklist.csv` with `researched` = `no` and an episode number above 756. Add the rows to the batch file the episode belongs in (`batch-NN.csv`, where NN = (episode − 1) ÷ 25 + 1, rounded down; 757–775 go in `batch-31.csv`). Change nothing else in that file. Open one pull request titled `Weekly research: episodes X–Y`. If there's nothing new, don't open a pull request.
- **Sunday 6 am, Claude:** reviews, merges or writes review notes, and adds the next batch to `batches.csv` when one fills up.
- Same rules as any batch: every fact in a listed source, no caveats in shown columns, a real hook in `claim_to_fame`. A brand-new episode may have little coverage yet; fill what you can and list the rest in `notes`.

## QA: checking the other assistant's work

Once a batch is `merged`, the assistant who didn't research it can verify it on a branch named `qa/batch-NN`:

- Set `checked_by` to yourself on each row you confirmed against its sources.
- If something disagrees, don't change the value. Add `QA: <what's wrong, with a source URL>` to that row's `notes`.
- Only `checked_by` and `notes` change in a QA pull request.

## Content warnings

The map flags content some listeners want to avoid, and lets them hide those episodes. Every episode is a murder, so only these labels are used:

| Key | Use when |
|---|---|
| `child` | A victim (killed or harmed) was under 18 |
| `sexual` | Rape, sexual assault or sexual abuse is part of the case, including alleged |
| `gore` | Torture, dismemberment, mutilation, decapitation or cannibalism |
| `suicide` | Anyone in the case died by suicide or attempted it, including a murder-suicide (not a murder staged to look like one) |
| `animal` | Animals were deliberately killed or hurt as part of the story |
| `hate` | A source says the killing was motivated by race, religion, sexuality or a similar trait |

The build already adds some tags on its own: `child` from victims' ages in the research, and `sexual`, `gore`, `suicide` and `hate` from wording in the shown case fields. Those episodes still show "full review pending" until someone reviews them.

**Reviewing** means adding one row per episode to `data/research/content-warnings.csv`:

```
episode,warnings,reviewed_by,notes,updated
526,gore,chatgpt,,2026-12-01
12,,chatgpt,,2026-12-01
88,-suicide,chatgpt,Staged to look like a suicide; no one died by suicide.,2026-12-01
```

- `warnings`: the keys that apply, separated by spaces. Leave it blank if none apply; a row with no warnings still marks the episode as reviewed. To remove a wrong automatic tag, write it with a minus (`-suicide`) and say why in `notes`.
- Tag from the row's research sources or the show's own summary in `worklist.csv`. When a case plainly involves one of these but the sources are thin, tag it anyway and say why in `notes`: a missing warning costs more than an extra one.
- Change only `content-warnings.csv`. Branch `chatgpt/content-warnings-X-Y`, at most 100 episodes per pull request, titled `Content warnings: episodes X–Y`. Start at episode 1 and work up.
- Weekly research should add a row here for each new episode too, in the same pull request.

## Scenes

Pins sit at the town center unless `data/research/scenes.csv` puts them somewhere better. **Every scene gets pinned where it actually happened when the sources say where, homes included** (Desmond's call, Dec 13, 2026).

| `kind` | Use when | Pin |
|---|---|---|
| `crime` | The killing happened at a public place: a road, trail, park, river, lake, field, business, parking lot, school, motel | That place |
| `body` | The killing was at a home or an unknown place, and the remains were found at a public place | Where the remains were found |
| `home` | The scene was private property where people live (house, apartment, trailer, farm, ranch, private cabin) and there's no public discovery site | The house (or its road), when a source says where; otherwise town center |
| `unknown` | The sources don't say | Town center |

```
episode,kind,label,query,lat,lon,reviewed_by,sources,notes,updated
758,body,Metolius River trail,"Metolius River Trail, Camp Sherman, Oregon",,,chatgpt,https://...,Remains found by searchers (The Nugget).,2026-12-07
757,home,,"1200 Example Road, Sisters, Oregon",,,chatgpt,https://...,Killed at the couple's condo (The Nugget gives the address).,2026-12-07
```

- `label`: the place name shown on the map ("Highway 20 east of Sisters", "the Elk Lodge parking lot"). Required for `crime` and `body`. Optional for `home` (blank shows "the home"; something like "the Beets family farmhouse" is fine). Don't put a street address in `label`; it goes in `query`.
- `query`: a search OpenStreetMap can find, usually `place, town or county, state`. For a public scene the build rejects a result that is a house or residential address; for a `home` it accepts the house or its street. Either way it rejects a whole town or county, and anything more than 80 km from the town. When a source gives coordinates for the spot (a Wikipedia article, a marker), put them in `lat`/`lon` instead and leave `query` blank.
- `home` rows: `query` is the full street address when a cited source states it (`123 Example Rd, Town, State`), otherwise the most specific road the sources give (`County Road 89, Chimayo, New Mexico`). Use only what a source states; never look addresses up in property records or people-search sites. If the sources only say "the family home", leave `query` blank and the pin stays at the town.
- `unknown` rows leave `label`, `query`, `lat` and `lon` blank.
- The private repo dwhitney2181/stm-private is retired: home locations go straight into this file now.
- If public sources don't say where it happened, Desmond's Newspapers.com subscription (through his browser) is fair game. Cite pages as `https://www.newspapers.com/image/ID/`.
- If both the killing and the discovery were in public places, use `crime`. With several victims or places, use the one the episode centers on.
- Vague is fine: "a ditch along Highway 20 east of town" can be `Highway 20 east of Sisters`. Don't guess a spot the sources don't support; use `unknown`.

**Making the pin land.** The build looks up `query` on OpenStreetMap and only accepts a result that *is* the named place (it shares a distinctive word with it and is the right kind: a road for a road, water for a river, lodging for a motel). So:
- Check every `query` on https://www.openstreetmap.org (search box) before committing. If the right place comes up, keep it.
- Use names OpenStreetMap knows: the place's current name, the business's street address (`Motel Name, 123 Main St, Town, State` is fine for a business), or the nearest named road or intersection (`Road A and Road B, Town, State`). Don't start `query` with a description ("Wooded area off…"); that goes in `label`.
- If the place is gone or isn't on the map, but the sources say where it was (an address, "the old motel on Route 1 at the town line", a mile marker), find that spot on openstreetmap.org and put its coordinates in `lat`/`lon` (right-click → "Show address", or the numbers in the page URL), with `query` blank and a note saying how you placed it.
- For a river, lake or long road, give the spot along it the sources describe (bridge, boat ramp, crossroad) as coordinates; the middle of a long feature can be miles off.
- Never use coordinates the sources don't support, and never put a public scene on a house. If you can't place it honestly, leave it unpinned: the town-center pin is fine.
- Open fixes for earlier batches are in `data/research/review-notes/scene-fixes.md`.
- A business that is also someone's home (a farm stand at the farmhouse, a motel the owner lives in) counts as `home`.
- A killing in the driveway, yard or on the road right outside the house counts as `home`, with the house's address as `query`. Use `crime` for a road only when it's a through road away from the victims' homes (a highway, a county road between towns).
- Change only `scenes.csv`. Branch `chatgpt/scenes-X-Y`, at most 120 episodes per pull request, titled `Scenes: episodes X–Y`. Start at episode 1. Weekly research adds a row for each new episode too.

## Schema

Every `data/research/batch-NN.csv` has exactly these columns, in this order:

```
episode,crime_date,victims,cause_of_death,criminals,charge,sentence,conviction,last_meal,claim_to_fame,case_link,sources,notes,researched_by,checked_by,updated
```

| Column | What goes in it | Example |
|---|---|---|
| `episode` | Episode number (matches the show / the map) | `500` |
| `crime_date` | Date(s) of the crime | `Aug 20, 2016` · `Mar 31 and Apr 2, 2007` · `May 1981` |
| `victims` | Full names, one per line, with age at the time; survivors marked | `Shannon Melissa Randall (35)` ↵ `Jacob Thompson, survived` |
| `cause_of_death` | How each victim died; prefix with the name when they differ. Write `Undetermined` only when a source says the examiner couldn't determine it, and `Undetermined; remains never recovered` when the body was never found. If the cause just isn't published, leave it blank | `Harrison: raped and strangled` · `Undetermined` |
| `criminals` | Full names, one per line, age at the time, role if several | `Leroy W. Wentzel (brother-in-law, triggerman)` |
| `charge` | What each was convicted of / pleaded to | `Wentzel: second-degree murder (guilty plea)` |
| `sentence` | Sentence and what happened after (released, died in prison, executed) | `Death. Executed by lethal injection Oct 17, 2024` |
| `conviction` | When and how | `July 1987, jury trial` |
| `last_meal` | Only if executed and documented | `A seafood platter from a local restaurant` |
| `claim_to_fame` | What the case is known for: the hook or twist a listener would remember, in one sentence of your own words (220 characters max). Not appeal history, unless a ruling is why the case is famous, and not a formula like "The murder of X led to…". The episode title is usually the clue. Shown on the map behind the spoiler blur | `Man hiding in the wrong house to ambush his ex-girlfriend kills the elderly couple who live there` · **not** `The California Supreme Court affirmed the judgment in 2000.` |
| `case_link` | The single best page on the case (court opinion, Murderpedia, major news). Must also be in `sources` | |
| `sources` | Every URL the row's facts came from, separated by spaces | |
| `notes` | Conflicts between sources, anything not found, QA notes | `Victim's age is 16 in 1978 reports, 17 in a 2018 AP story.` |
| `researched_by` | `claude`, `chatgpt` or `desmond` | |
| `checked_by` | Blank, or whoever verified the row (not the researcher) | |
| `updated` | Date of the last change, `YYYY-MM-DD` | |

Line breaks inside a cell are fine (standard CSV quoting).

## Rules for facts

1. **Every fact must appear in a listed source.** No guessing and no filling in from memory. If you can't find something, leave it blank and say so in `notes`.
2. **Source strength:** court records and opinions (Justia, CourtListener, FindLaw) > government (corrections departments, attorneys general, the National Registry of Exonerations) > established news outlets > Murderpedia and Wikipedia > true-crime blogs and TV recaps.
3. **When sources disagree**, use the stronger source and record the conflict in `notes`.
4. **Ages:** use the age at the time of the crime as a source states it. If a source only gives a later age, label it (`31 at trial`). Don't calculate ages. If sources give different ages, use the stronger source's and record the others in `notes`; if they're equally strong, leave the age off and note the conflict.
5. **Names:** full names as in court records; nicknames in quotes (`Patricia Gayle "Pat" Brown`).
6. **Wrongful convictions:** put the real perpetrator first (if known), then a line starting `Wrongly convicted:`.
7. **Unsolved cases:** leave `criminals` blank and write `Unsolved as of <year>` in `notes`, with a source.
8. **Summarize; don't paste paragraphs** from sources.
9. **Keep caveats out of the data columns.** Everything from `crime_date` to `claim_to_fame` is shown on the map as written, so `(secondary reporting)`, `not verified` and the like go in `notes`. If a fact is too shaky to show, leave the field blank and explain in `notes`.
10. **Write notes in your own name only.** Only Claude writes `QA (claude):` notes and only ChatGPT writes `QA (chatgpt):` notes. When you fix something a QA note asked for, delete that note; the reviewer confirms in the pull request.
11. Images aren't part of this schema.

## How the map uses this

For each field, the map shows the first of: Desmond's own log → this research → the old fan spreadsheet (only to fill gaps until an episode is researched). The weekly update (and any merge to `main` that touches `data/research/`) rebuilds the map.
