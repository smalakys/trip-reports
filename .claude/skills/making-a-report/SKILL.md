---
name: making-a-report
description: The end-to-end workflow for a new climbing, expedition or trekking report in this repo - gather the user's GPX files, photos, notes and guidebook pages, interview them for what is missing, write trip.yaml in Lithuanian, build the PDF and review every page. Use it whenever someone wants a report made ("noriu paruošti ataskaitą", "make a report of our climb", "here are my GPX files and photos"), even if they only drop files and a few sentences.
---

# Making a report

The person you are working with is usually a climber, not a programmer. Speak their language (Lithuanian
if they write Lithuanian), keep technical words out of your messages, do the file work yourself, and show
them results, not commands. The report text is official: it must be true, complete and in proper
Lithuanian climbing language.

The finished look and every rule of the house style are in `AGENTS.md`; the association's checklist is
`docs/report-structure.md`; `examples/` holds one finished report per class: open the one of the same class
before you write, and follow its structure and tone.

## 1. Set up the folder

- Check the tool works (`.venv/bin/tripreport --help`); if not, follow the `setting-up` skill first.
- `tripreport init reports/<short-latin-name>` (e.g. `reports/gran-paradiso-2026`). Everything for this
  report goes in that folder, which is git-ignored and never leaves the computer.
- Copy (never move) the user's files in: tracks as in the `preparing-gpx` skill, pictures as in the
  `adding-photos` skill.

## 2. Gather the facts: interview, do not invent

Read everything the user gave first (notes, messages, guidebook photos: the Read tool shows images), then
ask only for what is still missing. Ask in one short, numbered list per round, grouped by section, so the
user can answer quickly; never ask what the track or the files already tell you.

What a report needs (details per class in `docs/report-structure.md`):

1. **The route:** name, class (techninė, aukštuminė, uolinė, ledo, kalnų žygių), grade as the guidebook writes
   it (and rock grade or slope, ice grade, ski grade), region and country, peaks and their heights, the
   guidebook or other sources used, whether any part was a first ascent.
2. **The team:** names, notable earlier ascents of each person (sorted most impressive first), who led (only
   if it matters to them), who prepared the report and their contact.
3. **Preparation:** acclimatisation and training climbs, tactics (style, start times, turn-around time,
   decisions), team and personal gear, nights (where, kind, altitude), outside help (guides, porters,
   staffed huts or camps, lifts, depots, rescue) – "none" is a valid answer and is written down.
4. **The climb:** weather day by day, the route's condition (snow, ice, rock) and fixed gear found on it,
   what happened each day with times, difficulties and how they were solved.
5. **Afterwards:** remarks and recommendations for the next party.

Rules:

- **Never invent a fact.** No grade, time, altitude, hut, name, author or reason that the user, their
  files or a source you cite did not give. Leave a field out rather than guess. A thing you could not
  confirm is phrased as hedged ("manoma, kad") and you say so in your reply.
- Facts you look up online (a hut's altitude, a first ascent, a route's grade): cite the source in your reply
  and prefer the user's guidebook when they disagree.
- Times come from the track (`tripreport validate`, the summit table, the GPX itself) matched to the user's
  account; tell the user where the two disagree and which you used.
- Participants' own accounts: reuse only what is common to the trip (times, places, conditions); leave out
  what is personal to one person. Where accounts disagree, use the more precise one and say so.
- Before setting a title and subtitle, **suggest three to five of each** and let the user choose. Titles name
  the route or the peaks ("Aiguille Verte traversas", "Ozodi ir Ismailo Samani viršūnės"); subtitles are short,
  without years and without long chains of commas.

## 3. Write trip.yaml

Follow `schema/trip.schema.json`, the example of the same class, and the `writing-report-text` and
`lithuanian-terminology` skills. Header comment in the file: where the track came from, which figures come
from the guidebook, anything inferred. Do not set fields the user did not ask for (`cover_stats`,
`calibration`, colours).

## 4. Build and look

Follow the `building-reports` skill: `validate`, then `build --png`, then **look at every page**. Fix causes,
not symptoms: a warning about a day without points or a summit the track never reaches is usually a wrong
date, timezone or coordinate. Check the cover (long titles), the general table, page fit (no heading alone
at a page foot, no page with two lines on it), the map and profile on one page, the diary, the photo pages.

## 5. Hand it over

Tell the user, in a few lines: where the two PDFs are, what you assumed or could not verify, which
unsettled glossary terms (**?**) the text uses, and what is still missing (e.g. photos). Offer to open the
PDF. Then iterate: apply exactly the change asked for, rebuild, look, report. When they ask you to "check"
or "review" the report, follow the `reviewing-reports` skill and change nothing until they choose.

Never commit or upload anything from `reports/`.
