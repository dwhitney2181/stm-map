# Scene fixes (episodes 1–210)

Found after the scenes for 1–210 were merged (Dec 12, 2026). Fix these in a PR titled `Scenes: fixes for 1–210` that changes only `data/research/scenes.csv`, then tick them here. Rules are in RESEARCH.md, "Scenes" ("Making the pin land").

**Done (merged in PR #82, Dec 12, 2026).** 23 of the 46 are now pinned and #125 is a home. The other 22 stay at the town center as `unknown`; each note says what the sources give and why that isn't enough to place a pin. All 11 river and road rows were checked: 6 now have a specific spot, and the other 5 have notes saying the sources give none.

## Not pinned yet (46)
These stay at the town center until their `query` finds the place, or `lat`/`lon` are filled in.

- [x] #6 Barnwell Mountain Recreation Area — query `Barnwell Mountain Recreation Area, Gilmer, Texas` found nothing usable
- [x] #10 Interstate 10 rest area — query `Interstate 10 rest area, Jefferson County, Florida` found nothing usable
- [x] #27 Rocky Neck connector — query `Rocky Neck Connector, East Lyme, Connecticut` found nothing usable
- [x] #33 Collegeville Shopping Center — query `Collegeville Shopping Center, Collegeville, Pennsylvania` found nothing usable
- [x] #46 Former Rogers' Grocery — query `Rogers Grocery, Eure, Gates County, North Carolina` found nothing usable
- [x] #56 Nuaʻailua Bay — query `Nuaʻailua Bay, Maui, Hawaiʻi` found nothing usable
- [x] #65 Parked vehicle in Sunbury — query `Parked vehicle in Sunbury, Sunbury, Pennsylvania` found nothing usable
- [x] #71 Coachman Motor Inn — query `Coachman Motor Inn, Kittery, Maine` found nothing usable
- [x] #82 Oilfield access road north of US 550 — query `Oilfield access road north of US 550, Flora Vista, New Mexico` found nothing usable
- [x] #83 Veronica’s Tavern parking lot — query `Veronica’s Tavern parking lot, Essex, Vermont` found nothing usable
- [x] #101 Dolphin Fitness Club rear parking lot — query `Dolphin Fitness Club rear parking lot, Amityville, New York` found nothing usable
- [x] #102 Wooded area in Red Springs — query `Wooded area in Red Springs, Red Springs, North Carolina` found nothing usable
- [x] #105 Excavation near Route 59 and North Avenue — query `Illinois Route 59 and North Avenue, DuPage County, Illinois` found nothing usable
- [x] #123 Trail to maple syrup camp — query `Trail to maple syrup camp, White Earth, Minnesota` found nothing usable
- [x] #124 Secluded kudzu field — query `Secluded kudzu field, Townville, South Carolina` found nothing usable
- [x] #125 Black Bear Inn — query `Black Bear Inn, Newry, Maine` found nothing usable
- [x] #131 Desert outside Winnemucca — query `Desert outside Winnemucca, Winnemucca, Nevada` found nothing usable
- [x] #134 Field near Byers — query `Field near Byers, Byers, Colorado` found nothing usable
- [x] #137 Harbourtowne Resort — query `Harbourtowne Resort, St. Michaels, Maryland` found nothing usable
- [x] #138 Woods near the Hopper barn — query `Woods near the Hopper barn, Walnut, Mississippi` found nothing usable
- [x] #141 Wooded area near a water filtration plant — query `Wooded area near a water filtration plant, Springfield, Oregon` found nothing usable
- [x] #142 Logging road on the Houston–Dickson county line — query `Logging road on the Houston–Dickson county line, Dickson, Tennessee` found nothing usable
- [x] #145 Scribner Cemetery — query `Scribner Cemetery, Raymond, New Hampshire` found nothing usable
- [x] #147 Burned vehicle recovered in Long Branch — query `Long Branch, New Jersey` found nothing usable
- [x] #149 Recovery site in Stillwater — query `Recovery site in Stillwater, Stillwater, New York` found nothing usable
- [x] #150 Frito-Lay distribution center — query `Frito-Lay distribution center, Rome, Georgia` found nothing usable
- [x] #153 Wooded recovery site in Butler County — query `Butler County, Pennsylvania` found nothing usable
- [x] #155 Woodland near a pond in Hoke County — query `Hoke County, North Carolina` found nothing usable
- [x] #158 Well on Ostle Loop — query `Ostle Loop, Livingston County, Kentucky` found nothing usable
- [x] #159 Blue Mist Motel — query `Blue Mist Motel, Florence, Arizona` found nothing usable
- [x] #161 Roadside ditch outside Nashville — query `Roadside ditch outside Nashville, Nashville, Michigan` found nothing usable
- [x] #165 Augustine Beach marsh — query `Augustine Beach marsh, Port Penn, Delaware` found nothing usable
- [x] #168 Allotment in Mexborough — query `Allotment in Mexborough, Mexborough, South Yorkshire, England` found nothing usable
- [x] #170 East bank campsite on the Mississippi River — query `East bank campsite on the Mississippi River, St. Cloud, Minnesota` found nothing usable
- [x] #173 Rural road near Marmaduke — query `Rural road near Marmaduke, Marmaduke, Arkansas` found nothing usable
- [x] #176 Rural road in Union County — query `Union County, South Carolina` found nothing usable
- [x] #178 Big Red gas station — query `Big Red gas station, Middle River, Maryland` found nothing usable
- [x] #184 Recovery site near Wadsworth — query `Wadsworth, Lake County, Illinois` found nothing usable
- [x] #191 Recovery site near a church in Brookville — query `Brookville, Indiana` found nothing usable
- [x] #192 Logging road off Wisconsin Highway 173 — query `Wisconsin Highway 173, Juneau County, Wisconsin` found nothing usable
- [x] #196 Ditch off Palmer Road — query `Palmer Road, Sarasota County, Florida` found nothing usable
- [x] #202 Redbone cornfield — query `Redbone cornfield, Barnesville, Georgia` found nothing usable
- [x] #204 Immanuel Baptist Church parking lot — query `Immanuel Baptist Church parking lot, Clinton, North Carolina` found nothing usable
- [x] #205 Water-retention tank in Randolph Township — query `Randolph Township, New Jersey` found nothing usable
- [x] #206 Burial site by Moses Lake — query `Burial site by Moses Lake, Moses Lake, Washington` found nothing usable
- [x] #210 Logging-road recovery site — query `Somerset County, Maine` found nothing usable

## Pinned at the middle of a river or road (11)
OpenStreetMap puts these at the middle of a long feature, which can be miles off. If the sources say where along it (a bridge, a mile marker, a crossroad, a boat ramp), give that spot; if they don't, leave the row as it is and tick it.

- [x] #4 River Road in Doyle Township — pinned at the middle of *River Road* (highway/tertiary); give the spot the sources describe
- [x] #21 Coosa River near Ohatchee — pinned at the middle of *Coosa River* (waterway/river); give the spot the sources describe
- [x] #60 Clear Boggy River in Choctaw County — pinned at the middle of *Clear Boggy Creek* (waterway/river); give the spot the sources describe
- [x] #92 Dirt road near Camp Wood Road — pinned at the middle of *West Camp Wood Road* (highway/tertiary); give the spot the sources describe
- [x] #93 Wooded area off Stagecoach Road — pinned at the middle of *Stagecoach Road* (highway/tertiary); give the spot the sources describe
- [x] #112 Plantation Road near Fraziers Bottom — pinned at the middle of *Fraziers Bottom* (place/hamlet); give the spot the sources describe
- [x] #127 Connecticut River at the Vermont–New Hampshire border — pinned at the middle of *Connecticut River Reservoir* (water/reservoir); give the spot the sources describe
- [x] #167 Old Walerga Road near Baseline Road — pinned at the middle of *Baseline Road* (highway/primary); give the spot the sources describe
- [x] #169 Wiggins Bridge — pinned at the middle of *Willowwood-Wiggins Bridge* (highway/unclassified); give the spot the sources describe
- [x] #181 Lamoille River — pinned at the middle of *Lamoille River* (waterway/river); give the spot the sources describe
- [x] #209 Ravine by Murphy Hollow Road — pinned at the middle of *Murphy Hollow Road* (highway/unclassified); give the spot the sources describe

## From episodes 211–250 (merged in PRs #83 and #84)
- [x] #215 Rocky Creek Inn — the tourism guide gives the motel's address. Place it from that address on openstreetmap.org (`lat`/`lon`) and make the row `crime`.

## From episodes 491–760 (merged in PRs #88, #89 and #90, Dec 13, 2026)
- [x] **Don't leave `crime`/`body` rows with no `query` or `lat`/`lon`.** #88 and #90 did this for 38 rows and failed the check. Claude converted them to `unknown` at merge, with the place moved into `notes` ("Public scene: …" / "Public recovery site: …"): 491 508 510 511 513 516 519 522 530 544 545 547 551 555 559 562 564 567 568 573 574 578 580 583 584 587 588 591 592 599 600 603 731 744 746 750 756 758. Any of them can be pinned later if a source places it closely enough. Next time, use `unknown` from the start, as #89 did.
- [x] #526 Oshawa (fixed Dec 13: pinned at Oshawa Harbour for Hache): the pin is at Britannia Ave and Bridle Rd for Kandis Fitzpatrick's remains. Reporting puts them in the greenspace behind Secreto Drive near Britannia Ave East (insauga, CBC). The episode also centers on Rori Hache, whose torso was found in Oshawa Harbour. Check which one the episode centers on, and move the pin to that place.
- [x] #576 Longmont (Desmond, Dec 13: keep it on the residential street): the pin is at a residential junction on the mail carrier's route. It's public and isn't the victim's home, so it stays for now. Desmond may want it reconsidered under the residential-lane rule.


## Home pins the lookup couldn't place (Dec 13, 2026)

**Done (merged in PR #91, Dec 13, 2026).** 13 placed by hand (39 53 67 286 323 398 406 468 504 579 673 696 738). 459 and 581 stay at the episode town (scene over 80 km away). 247 388 605 720 730 stay at the town; each note says why the sources can't place them. #696 moved to Watson Heights Road per Fayette's town road list.

These `home` rows have a street from the sources, but OpenStreetMap search didn't return a match within 80 km of the episode's town. For each: find the address (or the block/road) on openstreetmap.org, put its coordinates in `lat`/`lon` in `scenes.csv`, leave `query` as is, and add "placed by hand on OSM" to `notes`. If the scene really is in a different town from the episode's town (459, 581), say so in `notes` and leave it.

- [x] 39: 70 Red Oak Hill Lane, Epping, New Hampshire
- [x] 53: Oak Street, Wheatland, Wyoming
- [x] 67: Glenn Aspen Drive, Bellevue, Idaho
- [x] 247: Easter Road, Dimmitt, Texas
- [x] 286: 908 South Gulfport Street, Hattiesburg, Mississippi
- [x] 323: 1240 Fairgreen Road, Shawnee Township, Ohio
- [x] 388: Cameron Trailer Court, St. Joseph, Missouri
- [x] 398: Willie Avenue, Liberty, New York
- [x] 406: Northeast Street, Flagstaff, Arizona
- [x] 459: 4410 East Pikes Peak Avenue, Colorado Springs, Colorado
- [x] 468: 15470 Takeoff Place, Wellington, Florida
- [x] 504: 43700 West Sage Brush Trail, Maricopa, Arizona
- [x] 579: Park Circle Drive, Fresno, California
- [x] 581: 6112 Shaftsbury Road, Oklahoma City, Oklahoma
- [x] 605: Dry Run Road, Wood County, West Virginia
- [x] 673: 5802 State Road 60 East, Plant City, Florida
- [x] 696: Watson Hill Road, Fayette, Maine
- [x] 720: Ohio Match Road, Post Falls, Idaho
- [x] 730: Willis Branch Road, Victor, West Virginia
- [x] 738: South Street, Winchester, Indiana


## Public scenes left unpinned in 491–760 (Dec 13, 2026)

These 35 rows were turned into `unknown` at merge because they had no `query` or `lat`/`lon`. Each one's place is in its `notes` ("Public scene: …" / "Public recovery site: …"). Fix them in one PR titled `Scenes: fixes for 491–760` that changes only `data/research/scenes.csv`, then tick them here.

Done in PR #92 (merged Dec 13, 2026): 12 pinned, 23 left `unknown` with the reason in `notes`. Minor, for future scene PRs: #508 pins the whole Turner Reservoir (fine since no shore is given, but prefer a point when a source gives one); #731's "muddy drive" was likely the Sipple farm lane, so the junction pin is an approach point, as its note says. Rules are in RESEARCH.md, "Scenes" ("Making the pin land").

For each row:
1. Go back to the row's `sources` (add a source if needed) and find the spot: a named place, a road and a cross street or mile marker, or a business address.
2. If OpenStreetMap search can find it, put it in `query`. If it can't, find the spot on openstreetmap.org and put its coordinates in `lat`/`lon`, with a note saying how you placed it.
3. Set `kind` back to `crime` (scene) or `body` (recovery site), as shown below, and fill in `label`.
4. If the sources only give a general area ("secluded area in Hudson", "roadside in the Kalamazoo area"), leave the row `unknown` and add a note saying what the sources give and why that isn't enough to place a pin. Accurate matters more than fast here.
5. Never leave a `crime` or `body` row without a `query` or `lat`/`lon`, because it fails the check. Run `python3 tools/validate_research.py` before opening the PR.

- [x] #491 (crime) Roadside in the Kalamazoo area
- [x] #508 (body) East Providence reservoir
- [x] #510 (body) Cornfield along County Road 7 near Delta
- [x] #511 (body) Burning rental car in Rutledge
- [x] #513 (body) Woods off Suffield Street
- [x] #516 (body) Cornfield between Northfield and Faribault
- [x] #519 (body) Pasture outside Ord
- [x] #522 (body) Woods near Dysart’s in Old Town
- [x] #530 (body) Frozen swamp near Tomah
- [x] #544 (crime) Road on the way to work in Lancaster County
- [x] #545 (body) Drainage ditch off Fielding Drive and Holly Springs Road
- [x] #547 (body) Wooded graves in Noble County
- [x] #551 (body) Little River beneath a bridge in Menominee County
- [x] #555 (crime) Appalachian Trail near the original Wapiti Shelter
- [x] #559 (body) Railroad tracks near Alexandria, Missouri
- [x] #562 (crime) Slide Mountain Access Road
- [x] #564 (crime) Creek near Hilltop Lakes RV Park
- [x] #567 (crime) Beside a parked vehicle in Lebanon
- [x] #568 (crime) Cornfield in Kosciusko County
- [x] #573 (body) Wooded ravine near Route 29 in Silver Spring
- [x] #574 (body) Remote desert near Lucin
- [x] #578 (body) End of Wagon Wheel Road
- [x] #580 (crime) Satterfield’s salon off Highway 221 in Roebuck
- [x] #583 (body) Parking lot behind the former Black Angus in Bellevue
- [x] #584 (crime) Secluded area north of Powell
- [x] #587 (body) Culvert in York County
- [x] #588 (crime) Woods near Little Hope Cemetery
- [x] #591 (crime) Secluded area in Hudson
- [x] #592 (crime) US 191 at mile marker 165
- [x] #599 (crime) Convenience store parking lot in Trion
- [x] #600 (crime) South Canadian River
- [x] #603 (crime) Route 100 in New Castle
- [x] #731 (crime) Remote road in Spring Brook
- [x] #744 (crime) Wooded trail near Ontonagon
- [x] #746 (crime) Short Stop Texaco in Perry

## Home pins that landed on the wrong kind of place (Dec 13, 2026)

The build now refuses a home pin that lands on a park, field, river, natural feature or land-use area, or on some other house on the road when no house number is given (`scenes.home_kind_ok`). Farmville (#602) had landed on First Avenue Field. The rows below now fall back to the street or the town. Fix their `query` if a source gives something better:
- [x] #282 `Johns Creek, Pike County, Kentucky` matched the creek itself. Give the road or address the source states. Done (PR #93): no road in sources, town pin.
- [x] #660 `Johnson Lane area, Nevada` matched an OHV park. Give the street the source states, or blank `query` (town pin). Done (PR #93): 2800 Wildhorse, per the Record-Courier.
- [x] #755 `Apartment 4, Nebraska` isn't a searchable place. Give the complex's street address from the source, or blank `query`. Done (PR #93): 212 North Sixth Street.
