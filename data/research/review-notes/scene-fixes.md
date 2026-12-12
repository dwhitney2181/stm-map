# Scene fixes (episodes 1–210)

Found after the scenes for 1–210 were merged (Dec 12, 2026). Fix these in a PR titled `Scenes: fixes for 1–210` that changes only `data/research/scenes.csv`, then tick them here. Rules are in RESEARCH.md, "Scenes" ("Making the pin land").

**PR #82 sent back (Dec 12, 2026).** It placed 7 of these and moved #125 to `home`, which is good and is ticked below. It turned the other 40 into `unknown`, 30 of them with the same line ("The sources reviewed do not establish a verified map point"), and left 9 of the 11 river/road pins unchanged. Desmond asked for accuracy over speed, so the goal is to place each one, not to fall back. A tick means **fixed**, not "reviewed", so these are unticked again.

How to fix the rest (on the same branch, `chatgpt/scenes-fixes-1-210`):
1. When a lookup returns the road instead of the place, that is the case for coordinates. Open the address or crossroads on openstreetmap.org, read the coordinates off the spot, put them in `lat`/`lon`, keep the row `crime`/`body` with its `label`, and say how you placed it in `notes`. This covers at least #46 (Corner High crossroads), #159 (40 S Pinal Parkway), #204 (1017 Sunset Avenue), #205 (Combs Hollow Road at the old Mendham Water Works), #71, #137, #145 and #150.
2. For each row that now says only "The sources reviewed do not establish a verified map point", go back to the sources and say concretely what they give (a road, a crossroad, a distance from town). If that's enough to place the pin, place it. If it truly isn't, keep `unknown` and replace the stock line with one that says what the sources do say and why it can't be placed.
3. River/road pins: for each, give the spot the sources describe. If they don't describe one, add a note saying so, then tick it. #167 ("near Baseline Road") and #93 ("off Stagecoach Road") name a crossroad or a nearby road, so check those first.
4. Push to the same branch. Don't tick items on `main`; tick them in this file on the PR branch.

## Not pinned yet (46)
These stay at the town center until their `query` finds the place, or `lat`/`lon` are filled in.

- [x] #6 Barnwell Mountain Recreation Area — query `Barnwell Mountain Recreation Area, Gilmer, Texas` found nothing usable
- [ ] #10 Interstate 10 rest area — query `Interstate 10 rest area, Jefferson County, Florida` found nothing usable
- [ ] #27 Rocky Neck connector — query `Rocky Neck Connector, East Lyme, Connecticut` found nothing usable
- [x] #33 Collegeville Shopping Center — query `Collegeville Shopping Center, Collegeville, Pennsylvania` found nothing usable
- [ ] #46 Former Rogers' Grocery — query `Rogers Grocery, Eure, Gates County, North Carolina` found nothing usable
- [x] #56 Nuaʻailua Bay — query `Nuaʻailua Bay, Maui, Hawaiʻi` found nothing usable
- [ ] #65 Parked vehicle in Sunbury — query `Parked vehicle in Sunbury, Sunbury, Pennsylvania` found nothing usable
- [ ] #71 Coachman Motor Inn — query `Coachman Motor Inn, Kittery, Maine` found nothing usable
- [ ] #82 Oilfield access road north of US 550 — query `Oilfield access road north of US 550, Flora Vista, New Mexico` found nothing usable
- [x] #83 Veronica’s Tavern parking lot — query `Veronica’s Tavern parking lot, Essex, Vermont` found nothing usable
- [ ] #101 Dolphin Fitness Club rear parking lot — query `Dolphin Fitness Club rear parking lot, Amityville, New York` found nothing usable
- [ ] #102 Wooded area in Red Springs — query `Wooded area in Red Springs, Red Springs, North Carolina` found nothing usable
- [x] #105 Excavation near Route 59 and North Avenue — query `Illinois Route 59 and North Avenue, DuPage County, Illinois` found nothing usable
- [ ] #123 Trail to maple syrup camp — query `Trail to maple syrup camp, White Earth, Minnesota` found nothing usable
- [ ] #124 Secluded kudzu field — query `Secluded kudzu field, Townville, South Carolina` found nothing usable
- [x] #125 Black Bear Inn — query `Black Bear Inn, Newry, Maine` found nothing usable
- [ ] #131 Desert outside Winnemucca — query `Desert outside Winnemucca, Winnemucca, Nevada` found nothing usable
- [ ] #134 Field near Byers — query `Field near Byers, Byers, Colorado` found nothing usable
- [ ] #137 Harbourtowne Resort — query `Harbourtowne Resort, St. Michaels, Maryland` found nothing usable
- [ ] #138 Woods near the Hopper barn — query `Woods near the Hopper barn, Walnut, Mississippi` found nothing usable
- [ ] #141 Wooded area near a water filtration plant — query `Wooded area near a water filtration plant, Springfield, Oregon` found nothing usable
- [ ] #142 Logging road on the Houston–Dickson county line — query `Logging road on the Houston–Dickson county line, Dickson, Tennessee` found nothing usable
- [ ] #145 Scribner Cemetery — query `Scribner Cemetery, Raymond, New Hampshire` found nothing usable
- [ ] #147 Burned vehicle recovered in Long Branch — query `Long Branch, New Jersey` found nothing usable
- [ ] #149 Recovery site in Stillwater — query `Recovery site in Stillwater, Stillwater, New York` found nothing usable
- [ ] #150 Frito-Lay distribution center — query `Frito-Lay distribution center, Rome, Georgia` found nothing usable
- [ ] #153 Wooded recovery site in Butler County — query `Butler County, Pennsylvania` found nothing usable
- [ ] #155 Woodland near a pond in Hoke County — query `Hoke County, North Carolina` found nothing usable
- [ ] #158 Well on Ostle Loop — query `Ostle Loop, Livingston County, Kentucky` found nothing usable
- [ ] #159 Blue Mist Motel — query `Blue Mist Motel, Florence, Arizona` found nothing usable
- [ ] #161 Roadside ditch outside Nashville — query `Roadside ditch outside Nashville, Nashville, Michigan` found nothing usable
- [ ] #165 Augustine Beach marsh — query `Augustine Beach marsh, Port Penn, Delaware` found nothing usable
- [ ] #168 Allotment in Mexborough — query `Allotment in Mexborough, Mexborough, South Yorkshire, England` found nothing usable
- [ ] #170 East bank campsite on the Mississippi River — query `East bank campsite on the Mississippi River, St. Cloud, Minnesota` found nothing usable
- [ ] #173 Rural road near Marmaduke — query `Rural road near Marmaduke, Marmaduke, Arkansas` found nothing usable
- [ ] #176 Rural road in Union County — query `Union County, South Carolina` found nothing usable
- [ ] #178 Big Red gas station — query `Big Red gas station, Middle River, Maryland` found nothing usable
- [ ] #184 Recovery site near Wadsworth — query `Wadsworth, Lake County, Illinois` found nothing usable
- [ ] #191 Recovery site near a church in Brookville — query `Brookville, Indiana` found nothing usable
- [ ] #192 Logging road off Wisconsin Highway 173 — query `Wisconsin Highway 173, Juneau County, Wisconsin` found nothing usable
- [ ] #196 Ditch off Palmer Road — query `Palmer Road, Sarasota County, Florida` found nothing usable
- [ ] #202 Redbone cornfield — query `Redbone cornfield, Barnesville, Georgia` found nothing usable
- [ ] #204 Immanuel Baptist Church parking lot — query `Immanuel Baptist Church parking lot, Clinton, North Carolina` found nothing usable
- [ ] #205 Water-retention tank in Randolph Township — query `Randolph Township, New Jersey` found nothing usable
- [ ] #206 Burial site by Moses Lake — query `Burial site by Moses Lake, Moses Lake, Washington` found nothing usable
- [ ] #210 Logging-road recovery site — query `Somerset County, Maine` found nothing usable

## Pinned at the middle of a river or road (11)
OpenStreetMap puts these at the middle of a long feature, which can be miles off. If the sources say where along it (a bridge, a mile marker, a crossroad, a boat ramp), give that spot; if they don't, leave the row as it is and tick it.

- [ ] #4 River Road in Doyle Township — pinned at the middle of *River Road* (highway/tertiary); give the spot the sources describe
- [ ] #21 Coosa River near Ohatchee — pinned at the middle of *Coosa River* (waterway/river); give the spot the sources describe
- [ ] #60 Clear Boggy River in Choctaw County — pinned at the middle of *Clear Boggy Creek* (waterway/river); give the spot the sources describe
- [ ] #92 Dirt road near Camp Wood Road — pinned at the middle of *West Camp Wood Road* (highway/tertiary); give the spot the sources describe
- [ ] #93 Wooded area off Stagecoach Road — pinned at the middle of *Stagecoach Road* (highway/tertiary); give the spot the sources describe
- [ ] #112 Plantation Road near Fraziers Bottom — pinned at the middle of *Fraziers Bottom* (place/hamlet); give the spot the sources describe
- [ ] #127 Connecticut River at the Vermont–New Hampshire border — pinned at the middle of *Connecticut River Reservoir* (water/reservoir); give the spot the sources describe
- [ ] #167 Old Walerga Road near Baseline Road — pinned at the middle of *Baseline Road* (highway/primary); give the spot the sources describe
- [x] #169 Wiggins Bridge — pinned at the middle of *Willowwood-Wiggins Bridge* (highway/unclassified); give the spot the sources describe
- [ ] #181 Lamoille River — pinned at the middle of *Lamoille River* (waterway/river); give the spot the sources describe
- [x] #209 Ravine by Murphy Hollow Road — pinned at the middle of *Murphy Hollow Road* (highway/unclassified); give the spot the sources describe

## From episodes 211–250 (merged in PRs #83 and #84)
- [ ] #215 Rocky Creek Inn — the tourism guide gives the motel's address. Place it from that address on openstreetmap.org (`lat`/`lon`) and make the row `crime`.
