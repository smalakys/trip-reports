---
name: changing-the-code
description: How to change the tripreports package itself - src/, tests/, the trip-file schema, locales, the design tokens or the build - in small steps that keep the code simple, documented, typed and tested, and the reports unchanged unless the change is meant to change them. Use it for any feature, bug fix, refactor or review of the code, not for editing a report's trip.yaml.
---

# Changing the code

The standards are in `AGENTS.md` ("Code standards", "Where to change things", "House style"); the
architecture is in `docs/development.md`. This is the order of work.

## 1. Understand first

- Read the code you will touch and its tests. Find the layer the change belongs to (schema → analysis →
  document → render; plots are pure helpers) and change only that layer and the ones that must follow.
- Look at how the output looks now: build an example of the right kind (`examples/`) or the sample, and look
  at the pages (`--png <dir> --ppi 60`, the Read tool shows images).
- A change to the house style (layout, order, wording, colours) needs the maintainer's yes first.

## 2. Make the smallest change that works

- Prefer extending what exists to adding a new mechanism. No new dependency, option or abstraction unless
  the task needs it now.
- A new trip-file field: `schema.py` (with a `description`), then `document.py`, then `make schema`, then
  the sample trip in `sample.py` or an example that uses it, and `docs/development.md`.
- New reader-facing words go into both `assets/locales/lt.toml` and `en.toml` (identical keys); Lithuanian
  terms come from `docs/terminology-lt.md`.
- Docstring on everything you add, type hints on every signature you add or change.

## 3. Test

- Write the test that shows the new behaviour or reproduces the bug, and see it fail before the fix when
  that is practical. Name it after the behaviour.
- Pure logic: a unit test with small hand-made inputs (`tests/test_units.py`, `tests/test_plots.py`).
  Something visible in the report: an end-to-end test on a copy of the sample trip (`trip_copy`,
  `edit_trip`) that checks the document model (`build_dir/data.json`) or the PDF text.
- Tests that describe behaviour you changed on purpose are updated or removed in the same change.

## 4. Check

```bash
make qa          # ruff, mypy, all tests: must pass
make coverage    # when you add code: see that it is exercised
```

When the change can affect output, rebuild the examples (`make examples`) and look at the pages it
touches. A refactor must not change output: render the pages before and after (the build is
deterministic, so page images and extracted text must match) and say so.

## 5. Report

Say what changed and why, which tests cover it, what you checked visually, and anything you noticed but
left alone. Commit only when asked; never commit anything from `reports/`.
