# STMurder Map

A fan-made map of every *Small Town Murder* episode: each one is pinned to its town, and clicking a pin opens its case file (the show's summary, victims, perpetrators, sentences, last meals and birds).

Not affiliated with the show.

## Where the data comes from

| Source | What it gives | Priority |
|---|---|---|
| My log, the Google Sheet "Small Town Murder" (tab STM) | My own notes: victims, cause of death, criminals, charge, sentence, last meal, birds, song, claim to fame | Highest. Gold pins |
| [Fan-made STM spreadsheet](https://docs.google.com/spreadsheets/d/1DQdMrm0Wgy9sMMbGjcbYOv3decc6yBPtDBXb2XSA3lg) | Town, victims, perpetrators, outcomes and fun flags (Jr., meth, Hava Nagila) for episodes 1–700 | Red pins |
| The show's podcast feed | Every episode's title, town, release date and "This week…" summary, including new ones | Gray pins when nothing else has the episode |

Towns are placed with OpenStreetMap's Nominatim geocoder. Results are cached in `data/geocache.json`, so each town is only looked up once.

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
- `data/raw/` – the downloaded sources
- `tools/fetch_sources.py`, `tools/build.py` – the update scripts (Python standard library only)
