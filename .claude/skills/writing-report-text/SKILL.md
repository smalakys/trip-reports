---
name: writing-report-text
description: How to write and edit the Lithuanian text of a trip report in this repo, section by section - route description, technical sections, route condition, tactics, gear, nights, outside support, weather, diary days, recommendations - in the report author's voice, with the right perspective, tense, times and numbers. Use it whenever you draft, rewrite, shorten or restructure any text in a trip.yaml, together with the lithuanian-terminology skill.
---

# Writing the report text

A report is an official document that other climbers will plan from. The text is proper, natural
Lithuanian in the author's voice: informative and concrete, never stiff, never padded. Every climbing term
comes from `docs/terminology-lt.md` (the `lithuanian-terminology` skill); read it before you write.

## Voice and form

- **Perspective:** first-person plural for the team ("kopėme", "nakvojome"), first-person singular where the
  author speaks about themself ("man pasireiškė"). Keep one perspective in the whole report. An expedition
  diary may be one person's first-person notes: then say so in `diary_intro`, and keep the other sections
  in the team's "mes". Never "Jonas ir Rūta norėjo..." about the team itself.
- **Tense:** past tense throughout, the diary included, unless the author's own diary is in the present
  tense: then keep it uniform within the diary.
- **Names stay in the original language and spelling:** peaks, huts, cols, glaciers, routes (Col du Midi,
  Rifugio Torino, Hörnlihütte). Do not decline them by inventing Lithuanian forms. Peaks with a Lithuanian
  name take "viršūnė" after it, in the form Lithuanian climbers use ("Lenino viršūnė", "Ismailo Samani
  viršūnė"); local nicknames go in quotes („paduška“).
- **Times** 24 h (03:22; in the diary rounded to 5 minutes: "apie 06:15"), **dates** in prose as "liepos
  15 d.", in tables ISO (done by the build). **Durations** h:mm. Altitudes "4052 m". Dashes "–" with
  spaces, quotes „...“.
- **Facts appear once.** Coordinates, camp descriptions, the gear list, a hut's facilities: each in its own
  section, referred to elsewhere if needed, not repeated.
- **Hedge what you could not verify** ("manoma, kad") and tell the user.
- Leave out what reads badly in an official document: nationality or ethnic labels for people, gossip,
  other people's private matters, and people the user did not name.

## Section by section

| Field | What goes in | What does not |
|---|---|---|
| `route_description` | The route first, in as many paragraphs as needed: what it links, where it goes, the idea of the route, how we did it. History last: first ascents, the peak's standing, a fitting quotation in its original language with the author. A short report keeps the description and the general table on page 2. | Conditions, weather, hazards, best season: they belong in `route_conditions` or `recommendations`. History of only some peaks of a long traverse. |
| `routes` (sections table) | A row per technical section. The route's own row carries its grade pill with the rock grade or slope inside as the guidebook writes it ("AD-, III", "AD-, 55°"); ice grades in `ice_grade`. Length, times and other facts under "Pastabos"; every row should have a note. | Text beside the pill; invented pitch lengths. |
| `route_conditions` | Two paragraphs: the route's state when we climbed it (snow, ice, rime, dry rock, crevasses), then the gear found on it (abseil stations, bolts, fixed ropes, ladders, shelters). | Weather (that is `conditions`). |
| `acclimatisation` | Acclimatisation and training climbs with dates and altitudes; if there was none, say so plainly and how the trip started. | |
| `tactics` | Style (pairs, roped, alpine style), the plan and why (e.g. no lifts), start times, turn-around time, decisions made on the way. | A day-by-day account. |
| `team_gear`, `personal_gear` | Short items, shared gear (ropes, rack, tents, stoves) apart from personal. Name sizes and counts when they matter (60 m pusinė virvė, 3 vidutinio dydžio mechaniniai kaiščiai). | Obvious standard items spelled out ("slidės, kailiai" in a ski tour). |
| `accommodation`, `camps`, `accommodation_intro` | Every night with place, kind and altitude; camps described once; the intro for what a table cannot say. | |
| `support` | Staffed huts and meals, lifts and transport, guides or porters (or that there were none), depots, communication and who helped from outside. | |
| `conditions` | The weather: by day where it changed, temperatures, wind, visibility, "jutiminė temperatūra". | Route condition. |
| `days[]` | For each day: when we set off, the key places with times, what happened and how difficulties were solved, when we arrived. At most two paragraphs a day. Bold (`**...**`) the peaks and huts reached. Day figures through placeholders only where a sentence needs them: `{distance}`, `{ascent}`, `{descent}`, `{duration}`, `{hours}`, `{max_alt}`, `{min_alt}`. | A closing "Dienos duomenys: ..." line (the table has it); a full stop right after `{hours}` (it ends in "val."). |
| `recommendations` | Practical advice for the next party: timing, route-finding traps, hazards, logistics, what to bring, opinions about services. | |

## Editing someone's text

- Change only what you were asked to change; when you see other problems, list them and let the user
  decide (`reviewing-reports`).
- Keep the author's own words and style where they are fine; restructure, do not rewrite their voice.
- When asked to make a section fit a page, shorten the text, do not change the layout code.
- When the user corrects a word or term, fix it everywhere in the report and, for a climbing term, in
  `docs/terminology-lt.md`.
