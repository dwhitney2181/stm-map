# STMurder Map

A fan-made map of every *Small Town Murder* episode: each one is pinned to its town, and clicking a pin opens its case file (the show's summary, victims, perpetrators, sentences, last meals and birds).

Not affiliated with the show.

## Where the data comes from

Each case-file field is taken from the first of these that has it:

1. **My log**, the Google Sheet "Small Town Murder" (tab STM): my own entries always win, and Birds and Song only come from here.
2. **`data/research/`**: researched case details (victims, cause of death, criminals, charge, sentence, conviction, last meal, claim to fame) with a link to the full case and the sources used. How research is done, split into batches and reviewed is in [RESEARCH.md](RESEARCH.md).
3. **The fan-made STM spreadsheet**: fills gaps (crime date, victim count, perpetrators) for episodes not yet researched.

The show's podcast feed gives every episode's title, town, release date and "This week…" summary. Town facts come from Wikipedia (`data/towns.json`), and towns are placed with OpenStreetMap's Nominatim (`data/geocache.json`).

## How it updates

`.github/workflows/update.yml` runs every Friday morning, and can also be run by hand from the Actions tab. It:
1. downloads all three sources into `data/raw/` (a source that fails keeps its last copy),
2. runs `tools/build.py`, which merges them into `data/episodes.json` and places any new towns,
3. commits only if something changed.

**Logging a new episode:** add a row to the Google Sheet as usual (`365 - Judging Mother`, City, State…). It appears on the map after the next Friday run, or straight away if you click **Run workflow** in the Actions tab. The sheet has to stay shared as "Anyone with the link can view".

## Fixing a pin

If a town lands in the wrong place, or doesn't land at all, add it to `data/location_overrides.json`:

```json
{
  "by_episode": { "123": { "town": "Real Town", "region": "Ohio", "lat": 40.1, "lon": -82.9 } },
  "by_place":   { "Sarah|Mississippi": [34.5576, -90.2081] }
}
```

Saving that file starts a rebuild automatically.

## Files
- `index.html` – the page (Leaflet map with clustering, vendored in `vendor/`)
- `data/episodes.json` – the merged episode data the page reads
- `data/research/` – researched case details by batch, batch assignments, and the generated worklist (see [RESEARCH.md](RESEARCH.md))
- `data/raw/` – the downloaded sources
- `tools/fetch_sources.py`, `tools/build.py`, `tools/town_facts.py`, `tools/validate_research.py` – the update and checking scripts (Python standard library only)
