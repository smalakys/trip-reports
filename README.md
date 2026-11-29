# trip-reports

Typeset mountaineering and trekking reports (A4 PDF) from a trip file, GPS tracks and photos. The reports
follow the report requirements of the Lithuanian Alpinism Association (*Lietuvos alpinizmo asociacija*):
route and team, technical sections, preparation and logistics, the climb day by day, recorded data
(summit times, daily statistics, a route map on real topographic tiles, the elevation profile), remarks
and photos. Text is written in Lithuanian or English.

![Covers and inner pages of the five example reports](docs/img/examples.png)

## Examples

One fictional report per class. The routes are real and well known; the teams, diaries, times and pictures
are invented (drawn pictures, synthetic GPS tracks along OpenStreetMap paths).

| Class | Report | Shows |
|---|---|---|
| Technical | [Matterhorn, Hörnli ridge](examples/matterhorn/report-lt.pdf) | A single summit, hut nights, a drawn route scheme |
| High altitude | [Lenin Peak](examples/lenino-virsune/report-lt.pdf) | Base camp, acclimatisation rotations, camp tables, the whole-stay altitude chart, a summit not everyone reached |
| Rock | [Piz Badile, north ridge](examples/piz-badile/report-lt.pdf) | A UIAA-symbol topo, pitches and leaders per section, UIAA grades |
| Ice | [Goulotte Chéré](examples/goulotte-chere/report-lt.pdf) | Water-ice (WI) grades per section, abseil descent |
| Mountain trekking | [Tour du Mont Blanc](examples/tour-du-mont-blanc/report-lt.pdf) | An 11-day trek, a nights table, a long route on the map |

Each folder in [`examples/`](examples/) holds the `trip.yaml` the report is built from.

## Two ways to make a report

### 1. With the library and CLI

Write `trip.yaml` yourself (it is validated against [`schema/trip.schema.json`](schema/trip.schema.json);
the examples cover nearly every field) and build:

```bash
make setup                                            # .venv with Python 3.11+, map tiles and dev tools
.venv/bin/tripreport init reports/my-climb            # starter trip.yaml in a git-ignored folder
.venv/bin/tripreport merge-gpx day1.gpx day2.gpx reports/my-climb/track.gpx --keep reports/my-climb/gpx-days
                                                      # strips heart rate etc., joins daily files
.venv/bin/tripreport validate reports/my-climb
.venv/bin/tripreport build reports/my-climb --lang lt --png reports/my-climb/out/pages
```

`build` writes `out/report-lt.pdf` (full quality) and `out/report-lt-web.pdf` (a light copy for email and
the web; needs Ghostscript). The build is a pure function of the trip folder, so `build_report()` can also
be called from Python. See [docs/development.md](docs/development.md) for the trip file, the architecture
and how to change the look.

### 2. With Claude Code or another coding agent

The repository ships a full agent harness, so an agent can take a trip from raw material to a finished
report: it interviews the author for what is missing, cleans and merges the tracks, orders and captions
the photos, writes the text in proper Lithuanian climbing terminology, builds the PDF and checks every page.

- [AGENTS.md](AGENTS.md): the house style, the rules (never invent facts, privacy, where things live) and
  the two kinds of work: making a report (touch only `reports/<trip>/`) or changing the tool. Claude Code
  reads it through `CLAUDE.md`; other agents that follow the AGENTS.md convention read it directly.
- [`.claude/skills/`](.claude/skills/): step-by-step workflows, plain Markdown, loaded automatically by
  Claude Code and readable by any agent:

  | Skill | Covers |
  |---|---|
  | `setting-up` | Python, Ghostscript and the tool on macOS, Windows and Linux |
  | `making-a-report` | The interview, folder, writing, build and hand-over |
  | `preparing-gpx` | Cleaning, merging, one file per climb, timezone, summits, calibration |
  | `adding-photos` | Order, captions with author and date, cover, route topos |
  | `writing-report-text` | Lithuanian text section by section: voice, tense, times, what goes where |
  | `lithuanian-terminology` | Looking every climbing term up in the glossary |
  | `building-reports` | Both PDFs, page images, the examples |
  | `reviewing-reports` | Proofreading and consistency checks, reported before anything changes |
  | `changing-the-code` | Changing the package: standards, tests, checks |

- [docs/report-structure.md](docs/report-structure.md): the association's requirements mapped to report
  sections and `trip.yaml` fields, used as the interview checklist.
- [docs/terminology-lt.md](docs/terminology-lt.md): the English–Lithuanian alpinism glossary every
  Lithuanian text follows.

With Claude Code, open the repository and say "set this repository up", then "I want to make a trip
report" and point it to your tracks, photos and notes. Step-by-step guides for people who have never used
a terminal: [docs/getting-started.md](docs/getting-started.md) (English) and
[docs/pradzia.md](docs/pradzia.md) (Lithuanian).

## Privacy

Real trips live in `reports/` (or `trips/`), which are git-ignored: tracks, photos and reports never reach
the repository. `clean-gpx` and `merge-gpx` remove heart rate, cadence and power from GPS files.

## Development

```bash
make check      # what is installed and what is missing
make qa         # ruff (PEP 8, docstrings), mypy and the tests: what every change must pass (CI runs it too)
make test       # unit tests, end-to-end builds of a generated sample and of every example (offline)
make schema     # after changing src/tripreports/schema.py
make examples   # rebuild the example PDFs
```

ReportLab renders the PDF, matplotlib draws the figures, OpenTopoMap tiles are cached in each trip folder.
Fonts: Barlow (SIL Open Font License). Map data: © OpenStreetMap contributors, SRTM, OpenTopoMap (CC-BY-SA),
credited in every report.
