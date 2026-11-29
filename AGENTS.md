# Instructions for coding agents

This repository turns a trip folder (`trip.yaml`, GPS tracks, photos) into a typeset A4 PDF report that
follows the Lithuanian Alpinism Association's report requirements. It is shared with Lithuanian climbers,
**most of whom are not programmers**: they open it in Claude Code, give you their tracks, photos and notes,
and expect a finished report. Talk to them in their language (Lithuanian if they write Lithuanian), in plain
words, show results rather than commands, and do the file work yourself.

**No real trip data lives in this repository.** Real trips (tracks, photos, text, reports) go in
`reports/` (or `trips/`), which are git-ignored; never move them elsewhere or commit them. `examples/` holds
five fictional reports, one per class (invented people, drawn pictures, synthetic tracks), and the tests
generate a small sample trip (`src/tripreports/sample.py`).

## Two kinds of work

1. **Making or editing a report** (most sessions). Work only inside `reports/<trip>/`: `trip.yaml`, the
   tracks, the photos. Do not change the code, the design or the docs to suit one report. If a report needs
   something the tool cannot do, tell the user and suggest raising it on
   [GitHub](https://github.com/smalakys/trip-reports/issues) (or, if they are the maintainer, offer to change
   the tool as a separate piece of work).
2. **Changing the tool** (only when asked). Follow the `changing-the-code` skill: the code standards,
   "Where to change things" and `make qa` below apply; rebuild the examples (`make examples`) and look at
   their pages when output changes.

## Skills (in `.claude/skills/`, loaded by Claude Code)

| Skill | Use it when |
|---|---|
| `setting-up` | First run, "set this up", a missing `.venv`, Python or Ghostscript |
| `making-a-report` | Someone wants a new report: the interview, folder, writing, build, hand-over |
| `preparing-gpx` | Any GPX/track file: clean, merge, split per climb, timezone, summits, calibration |
| `adding-photos` | Pictures or route topos for a report: order, captions with author and date, cover |
| `writing-report-text` | Drafting or editing any Lithuanian report text, section by section |
| `lithuanian-terminology` | Before writing any Lithuanian climbing term (the glossary in `docs/terminology-lt.md`) |
| `building-reports` | Every build: both PDFs, page images, the examples |
| `reviewing-reports` | "Check", "proofread", "is it ready?": list findings, change nothing until the user chooses |
| `changing-the-code` | Any change to `src/`, `tests/`, the schema or the build: standards, tests, checks |

`docs/report-structure.md` maps the association's requirements to report sections and `trip.yaml` fields:
it is the checklist for interviewing a report's author.

## Setup and commands

```bash
make setup                      # once: .venv (Python 3.11+, found automatically) + install with map tiles
make check                      # what is installed and what is missing
.venv/bin/tripreport init reports/<name>
.venv/bin/tripreport validate <trip-dir>
.venv/bin/tripreport build <trip-dir> --lang lt --png <dir> --ppi 70
.venv/bin/tripreport clean-gpx in.gpx out.gpx --every 1                         # strip heart rate etc.
.venv/bin/tripreport merge-gpx d1.gpx d2.gpx out.gpx --keep <trip-dir>/gpx-days  # daily files: clean, keep, merge
# `build` also writes out/report-<lang>-web.pdf (Ghostscript): the copy to email and put on the web; the
# full-quality report-<lang>.pdf is the one to print and archive. Always deliver both (`building-reports`).
make qa                         # lint + typecheck + test: must pass before you finish a code change
make test                       # the tests alone (offline; builds every example)
make coverage                   # the tests with a line-by-line coverage report
make schema                     # after changing src/tripreports/schema.py
make examples                   # rebuild examples/*/report-lt.pdf after output changes
```

Python 3.11+ from `.venv` (macOS's own `python3` is 3.9: `make setup` picks a newer one). A build takes
seconds; the first build with map tiles takes about a minute. ReportLab renders the PDF and matplotlib draws
the figures; fonts are bundled.

## Making a report: the rules that matter most

The workflow is in the `making-a-report` skill. Whatever the workflow, these hold:

- **Never invent facts.** Use what the user, their files or a cited source gives; ask for the rest; leave a
  field out rather than guess. Things you could not verify are hedged ("manoma, kad") and named in your reply.
- GPX through `clean-gpx`/`merge-gpx` first, full resolution, `timezone` of the recording; check each file's
  first timestamp (`preparing-gpx`).
- Do not override computed numbers with figures the user has not given (`calibration` only on request).
- Map: `map.basemap: tiles`; the tile cache (`basemap*.jpg/json`) stays in the trip folder. `map.detail`
  zooms in on the important part, `map.overview` draws all tracks of several files together.
- Every photo caption ends with "(Author, YYYY-MM-DD)", a topo's with its source; never guess the author.
- `validate`, then `build --png`, then **look at the pages** before you say it is done. Build warnings (a day
  with no points, a summit the track never reaches) usually mean a wrong date, timezone or coordinate.

## Where to change things

| Goal | Edit |
|---|---|
| New or changed field in the trip file | `schema.py`, then `document.py`, then `make schema`, the sample trip in `sample.py` and, where it fits, an example |
| What a section contains, table columns, wording logic | `document.py` |
| Fixed UI wording or a new language | `assets/locales/*.toml` (keep `lt` and `en` keys identical) |
| Lithuanian word for a climbing term | `docs/terminology-lt.md` (the glossary every Lithuanian text follows) |
| Colours, type, spacing, radii | `assets/design/tokens.json` (the LAA design system; read `docs/design-system/`) |
| Page margins, image resolution | `assets/theme/default.toml` |
| Page layout, type sizes, title page, tables, pills | `render.py` (renders the document model, contains no content) |
| Route map, elevation profile, optional chart | `plots.py` (plain arrays in, SVG out, returns height/width) |
| Map tiles and their cache | `basemap.py` |
| GPX statistics, rests, summit times | `gpxstats.py`, `analysis.py` (pure functions; keep them unit-tested) |
| User guides | `README.md`, `docs/pradzia.md` (LT) and `docs/getting-started.md` (EN): keep the two guides in step |
| Example reports and their generators | `examples/` (`examples/_tools/` makes tracks, drawings and schemes) |

## House style (do not change it without the maintainer)

- Layout follows a classic technical report: flat title page (photo above, one asphalt block below,
  nothing set over the photo, tricolour flag in its 3:5 proportions before the association name at the
  bottom, no header line under the photo), **no table of contents** (reports are short; `show_contents: true`
  adds one after the title page), **no summary section**, **no numbering anywhere** (sections, tables, figures),
  **no orange bars or rules above headings**, body text 10 pt justified with hyphenation, tables with a
  hairline under the header and a heavier rule at the bottom, no lines between rows, key-value tables
  without a header row. Major sections (Pasiruošimas ir logistika, Įkopimo eiga, Įkopimo duomenys, Pastabos
  ir rekomendacijos) start on a new page.
- Report order (the association's requirements, read as a story; see `docs/report-structure.md`): Maršruto
  informacija (Bendrieji duomenys: one table with route name (the report title), class, grade, region,
  peaks (what holds for any ascent of the route), then date and participants with their climbing lists
  (what this ascent was); the author's contact in a small footnote under the table, no author row; names,
  route, region, class, grade, dates and peak names bold, the climbing lists grey; sources at the bottom of
  the table, no separate sources section; then the description, technical sections with topos, route
  condition), Pasiruošimas ir logistika (acclimatisation, tactics, gear, nights, outside support), Įkopimo
  eiga (weather, then the days), Įkopimo duomenys (summit times, daily summary, GPS note, then the map and
  profile page: everything recorded on the climb comes after the story of it), Pastabos ir rekomendacijos,
  Nuotraukos. `conditions` is the weather; `route_conditions` is the route's state and equipment on it.
- Colour: LAA palette. Small orange text uses `accent-text` (the darker orange), never `brand`; `brand`
  is for plot series, the track and the first title-page number. Table row names and day dates are in
  `accent-text`. Everything else is asphalt ink and greys.
- Grade pills: the route's grade is orange; a section's grade is outlined; ski (Toponeige) and water-ice
  (WI) grades are the blue pill. On the title page all pills share the outlined style after the class pill.
- Title page: the headline numbers come from `cover_stats` (two to five; the first is accent-coloured).
  All reports use the same five (the default: highest point, ascent, distance, peaks, days); do not
  set `cover_stats` in a trip file unless the user asks for different ones. The pill under the subtitle is
  the report's category (`kind`, for example "Techninė klasė"); it is also the "Klasė" row of "Bendrieji
  duomenys". There is no outcome line.
- Figures: the finding is the title. The route map and the elevation profile sit on one page. The map is
  all orange (no colour per day) with day-start numbers, a green start and a chequered finish. The profile
  labels the nights with the hut names and named stops with `breaks`. No "source: GPS" lines and no captions;
  keep only the map-tile attribution. The climb-high-sleep-low chart is optional (`acclimatisation_chart:
  true`), off by default. The one GPS remark is the standard note under the daily summary (`gpx_note`, on by
  default): its figures come from the recorded track and carry GPS errors.
- High-altitude class ("Aukštuminė klasė") reports always set `base_camp` (altitude, arrival, departure).
  Then the daily table lists every day of the stay with a "Nakvynė" column (days without a track greyed
  out as rest days) followed by the whole-expedition altitude chart, and there is no separate table of
  nights. Give every night away from base camp an `accommodation` entry with its altitude, describe the camps
  once in `camps` (one table per mountain under "Nakvynės"), and add `high_point_m` to diary days that went
  high without a track.
- Rock class ("Uolinė klasė") reports carry a route scheme in UIAA symbols (`route_topos`, `size: full`) and
  pitches and leaders in the sections table; the map and profile stay as for other classes.
- Route description (`route_description`): the route first, in as many paragraphs as it needs, then the
  history last (first ascents, the peak's standing, a fitting quotation in its original language with the
  author). **No conditions in it**: they belong in `route_conditions` (two paragraphs: the conditions, then
  the gear found on the route). A short report keeps the description on page 2 with the table.
- Dates are ISO, times 24 h, durations `h:mm`, gains with a sign (`+6 119 m`), thousands separated by a
  non-breaking space in Lithuanian; a number never parts from its unit at a line break.
- Route sections table: a route's own row carries its grade pill, with the rock grade or slope inside the
  pill as the guidebook writes it (`AD-, III`, `AD-, 55°`); length, times and other facts go under
  "Pastabos", never beside the pill. Ridges are always "ketera" in the text.
- Keep the optional layout rules robust: a lone, unadorned route group has no heading row; short tables
  never split across pages or away from their heading.

## Writing report text (Lithuanian)

Details per section are in the `writing-report-text` skill; the essentials:

- Proper, natural Lithuanian in the author's voice: first-person plural for the team, "man" where the author
  speaks about themself. Informative and concrete, never stiff.
- **Never translate names.** Peaks, huts, passes, glaciers, places and routes stay in the original language
  (Mont Blanc, Rifugio Torino, Vallée Blanche); do not decline a name by inventing a Lithuanian form.
- **Look every climbing term up in [`docs/terminology-lt.md`](docs/terminology-lt.md) before writing it**,
  in any Lithuanian text (trip files, locale strings, the sample and example trips). Never translate a
  term from English yourself. Use its "Write" column; entries marked **?** are unsettled, so name the ones
  you used in your reply. A missing term: ask the user, then add it to the file in its group. When the user
  corrects a term, update the file in the same change. Fixed choices: katės, ledkirtis, virvė (also a
  pitch), mechaninis kaištis (cam), kaištis (nut), nusileidimas virve, ketera, perėja, trobelė, traversas
  (masculine), a compass side as an adjective ("šiaurinė siena").
- Reuse a participant's account only for what is common to the trip; where accounts disagree, use the more
  precise one and tell the user.

## Code standards

Simplicity and maintainability come first: the code is read and changed far more often than it is
written, mostly by agents. Prefer the plain solution.

- **Simple over clever.** Plain functions and dataclasses, standard library first, no new dependency without
  a clear need, no abstraction until a second use exists, no speculative options. Small, focused changes;
  do not refactor code you were not asked to touch. Delete dead code instead of commenting it out.
- **PEP 8**, checked by ruff (`make lint`, settings in `pyproject.toml`): lines up to 120 characters,
  sorted imports, PEP 8 names (snake_case functions and variables; a third-party hook name such as
  ReportLab's `afterFlowable` keeps its name with `# noqa: N802`).
- **Docstrings on every module, class and function**, private ones included (PEP 257, ruff `D` rules and
  `tests/test_code_quality.py`): a one-line summary of what it does or returns, then, if needed, a blank line
  and the details a caller needs (units, what None means, side effects). Comments explain *why*, not what.
- **Type hints** on every new or changed function signature; `make typecheck` (mypy, with the pydantic plugin)
  must pass. Narrow optionals with a check or a clearly named local variable; `# type: ignore[code]` only for
  a library's typing gap, with the reason on the same line.
- **Layers stay apart** (see `docs/development.md`): `schema.py` is the contract; `gpxstats.py`,
  `analysis.py` and `plots.py` are pure (arrays and values in, results out, no file-system or global state
  beyond their arguments: a server will call them); `document.py` decides content; `render.py` only draws
  the document model.
- All reader-facing text goes through `Locale` and `resolve()`: no hard-coded Lithuanian or English in
  `document.py` or `render.py`. Numbers and dates are formatted in Python, not in the renderer.
- User text reaches ReportLab only through `markup()` / `runs_markup()` (XML-escaped), so it cannot break
  the paragraph parser.
- **Tests** (`make test`, offline, about a minute): every change of behaviour comes with a test that fails
  without it; a bug fix with a test that reproduces the bug. Test names state the behaviour
  (`test_a_gps_jump_does_not_split_a_night`). Unit tests for pure functions in `test_units.py` and
  `test_plots.py`; end-to-end checks on the generated sample trip in `test_example.py` (edit a copy with
  `trip_copy` and `edit_trip`). When behaviour or house style changes, update or delete the tests that
  describe the old behaviour in the same change. Never weaken a test just to make it pass.
- `docs/design-system/` is a verbatim copy of the design system's documents; do not edit it.

## Privacy and housekeeping

- Never commit generated output (`out/`, `.build-*`, previews), anything from `reports/` or `trips/`, raw GPX
  files with sensor data, or real people's contact details. The examples are fictional and their pictures
  are drawn: keep them so (no real people, no copied guidebook text or topos).
- Do not name the brands that inspired the look in code, docs, commit messages or reports. The palette
  and layout are described on their own terms.
- Commit and push only when the user asks. Branch from `main` and open a pull request; never push to `main`.
