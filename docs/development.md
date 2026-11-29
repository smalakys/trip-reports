# Development

How the report is built, what the trip file holds, and how to change the look. For the people who write
reports with Claude Code, see [getting-started.md](getting-started.md) ([pradzia.md](pradzia.md)).

```
reports/my-climb/
  trip.yaml     <- the report's content (validated against schema/trip.schema.json)
  track.gpx     <- recorded track: map, elevation profile, day statistics, summit times
  photos/       <- cover, report photos and route topos
```

## Commands

```bash
make setup                                          # .venv + editable install with map tiles and dev tools
make check                                          # what is installed and what is missing
tripreport init reports/my-climb                    # new trip folder with a starter trip.yaml
tripreport sample reports/sample                    # a small fictional trip to try the tool on
tripreport clean-gpx in.gpx reports/my-climb/track.gpx --every 1   # keep position, altitude, time only
tripreport merge-gpx day1.gpx day2.gpx reports/my-climb/track.gpx --keep reports/my-climb/gpx-days
tripreport validate reports/my-climb                # check the file, referenced files and the track
tripreport build reports/my-climb --lang lt         # PDF + report-lt-web.pdf (needs Ghostscript) in out/
tripreport build reports/my-climb --png /tmp/pages  # also render every page to PNG
tripreport compress in.pdf [out.pdf]                # a smaller copy of any PDF
tripreport schema                                   # JSON Schema of trip.yaml
make qa                                             # ruff + mypy + tests: what every change must pass
make test                                           # unit tests, end-to-end builds, all examples (offline)
make coverage                                       # tests with a coverage report
make schema                                         # after changing src/tripreports/schema.py
make examples                                       # rebuild examples/*/report-lt.pdf
```

Real trips live in `reports/` (or `trips/`), both git-ignored. The committed examples in `examples/` are
fictional (see [examples/README.md](../examples/README.md)); the tests also build a generated sample trip
(`src/tripreports/sample.py`).

## How it works

```
trip.yaml ──┐
track.gpx ──┼─> analysis.py ──> document.py ──> document model ──> render.py (ReportLab) ──> report.pdf
photos/ ────┘    (stats, summits)  (sections, tables,                                        report-web.pdf
                  plots.py          wording, numbers                                          (Ghostscript)
                  (SVG figures)     per language)
```

| Layer | File | Purpose |
|---|---|---|
| Schema | `src/tripreports/schema.py` | The contract. Pydantic models; the JSON Schema is generated from them. |
| Analysis | `gpxstats.py`, `analysis.py` | Distance, ascent/descent (noise-filtered), per-day stats, rests, summit times. |
| Figures | `plots.py` | Route map, elevation profile, expedition chart as SVG (matplotlib). Plain inputs, no global state. |
| Map tiles | `basemap.py` | OpenTopoMap tiles, cached in the trip folder. |
| Document model | `document.py` | Decides what appears: sections, tables, wording, number and date formats per language. |
| Layout | `render.py` | ReportLab: page grid, headings, tables, figures, title page, bookmarks. Renders the model only. |
| Look | `assets/design/tokens.json`, `assets/theme/default.toml` | The LAA design tokens (see `docs/design-system/`), page geometry, image resolution. |
| Wording | `assets/locales/*.toml` | UI strings, months, number formats (`lt` and `en`, identical keys). |

The output is a pure function of the trip folder, so the same `build_report()` can sit behind the CLI, an
agent, or a future web or mobile front end (the JSON Schema can drive its forms).

## The trip file

`schema/trip.schema.json` documents every field; the examples in `examples/` use nearly all of them.
Points worth knowing:

- **Localised text** is a plain string or `{lt: "...", en: "..."}`; `languages:` lists the languages, the
  first is the default for `build`. Markup: blank line = paragraph, `**bold**`, `*italic*`.
- **Summits:** give `lat`/`lon` and the summit date and time are found in the track (or give `date`/`time`).
  `climbers` names who reached a summit when not the whole team did.
- **Days:** diary entries (`days:`) define the rows of the daily table. `day_cutoff_hour: 3` makes a day run
  03:00 to 03:00. Day texts can quote that day's figures: `{distance}`, `{ascent}`, `{descent}`,
  `{duration}`, `{hours}`, `{max_alt}`, `{min_alt}`.
- **Rests:** stops of 2.5 h or more that do not climb more than 60 m are detected from the track and shaded
  on the profile; the daily duration excludes them. A single GPS jump inside a stop (two stops of 30 min or
  more, at most 10 min and 50 m apart) does not split it. `accommodation` names the nights, `breaks` long daytime
  stops.
- **Grades:** `grade` + `grade_system` (Alpine, UIAA, SAC, ...) give the grade pill (orange for a route,
  outlined for a section); `ski_grade` (Toponeige) and `ice_grade` (water ice, e.g. `WI4`) the blue pill. They exist on the trip
  (title page and general table), on peaks, on route groups and (ice) on route sections.
- **Route sections:** `pitches` and `leader` add the "Virvės" and "Dalyviai" columns (rock and ice routes).
  `route_topos` puts drawn or photographed route diagrams under the table (`size: full` for a tall one).
- **Class:** `kind` is the title-page pill and the "Klasė" row; `kind_note` adds a remark to the row only.
- **High-altitude expeditions:** `base_camp: {altitude_m, arrival, departure}` turns the daily table into
  one row per day of the stay with a "Nakvynė" column and adds the expedition altitude chart; `camps`
  describes the camps once, one table per mountain; `high_point_m` marks a day without a track.
- **Several tracks:** `gpx: [{file, name, figures}]`, one file per climb: each gets its own map and
  profile; `figures: false` keeps a file in the tables only. `map.overview` adds a map of all of them,
  `map.detail` a zoomed second map.
- **Calibration:** `calibration: {distance_km, ascent_m}` scales every day's figures to totals you trust.
- **Title page:** `cover_stats` picks the numbers (default: highest point, ascent, distance, peaks, days).
- **Photos:** `size: full` puts a photo on a page of its own; `half` places two per page.
- **Map:** `map.basemap: tiles` (needs the `[tiles]` extra) downloads OpenTopoMap tiles once and caches them
  as `basemap.jpg` + `basemap.json` in the trip folder; later builds are offline.

## Code standards

Simplicity and maintainability first; PEP 8 (ruff, 120 columns), a docstring on every module, class and
function, type hints checked by mypy, and a test for every change of behaviour. The rules are in
[AGENTS.md](../AGENTS.md#code-standards), the workflow in `.claude/skills/changing-the-code`; CI
(`.github/workflows/ci.yml`) runs `make lint typecheck test` on every pull request.

## Changing the look

The look is the LAA design system: Barlow type, one orange, asphalt and chalk neutrals, flat and sharp.
[`docs/design-system/`](design-system/README.md) maps each part of the system to the code (a verbatim copy:
do not edit it).

- Colours, type, spacing, radii: `src/tripreports/assets/design/tokens.json`.
- Page margins, image resolution, colour overrides for one trip: copy `assets/theme/default.toml`, edit it,
  pass `--theme my-theme.toml`. Dark variant: `--mode dark`.
- Fonts are bundled (SIL OFL); system fonts are ignored so output is identical on every machine.
- New language: add `assets/locales/<code>.toml` (copy `en.toml`).

The house style (no numbering, no contents page, section order, where figures go) is described in
[AGENTS.md](../AGENTS.md); it was settled with the association's report requirements in mind
([report-structure.md](report-structure.md)).

## Repository layout

```
src/tripreports/      the package (see the table above)
schema/               generated JSON Schema (keep current with `make schema`)
examples/             fictional example reports, one per class, with their built PDFs
reports/, trips/      your trips and their PDFs (git-ignored, never committed)
tests/                unit tests, end-to-end builds of a generated sample trip and of every example
docs/                 user guides, this file, the glossary, the design system
.claude/skills/       workflows Claude Code follows (making a report, photos, GPX, text, review, setup)
AGENTS.md             instructions for coding agents
```

## Roadmap

A web form or app for people who do not use Claude Code (enter details, upload photos, export a PDF) may
follow. It would send a trip folder to a small server that calls `build_report()`; no rendering logic would
live outside this package.
