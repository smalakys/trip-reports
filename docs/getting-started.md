# Making a trip report with Claude Code

This guide is for climbers who are not programmers. You will not write code or learn commands: Claude Code
prepares the report, and you tell the story of the climb, answer questions and say what to change.

*Lietuviškai: [pradzia.md](pradzia.md).*

## What you get

- **A PDF report (A4)** structured to the Lithuanian Alpinism Association's requirements: title page,
  general information and team, route description and technical sections, preparation and logistics,
  progress (weather and diary), climb data (summit times, daily summary, map and elevation profile),
  remarks and recommendations, photos.
- **Two PDFs**: full quality to print and archive, and a light copy (`-web`) to email or put online.

The [examples](../README.md#examples) show one report per class: technical, high altitude, rock, ice and
mountain trekking.

## What you need

- A computer (macOS, Windows or Linux) with internet access.
- A Claude account on a paid plan that includes Claude Code (Pro or Max).
- About 15 minutes for the first setup. After that, every new report starts right away.

## 1. Install Claude

1. Download and install the [Claude desktop app](https://claude.ai/download).
2. Sign in with your Claude account.
3. Choose the **Code** tab at the top of the app. That is where you work on reports.

## 2. Download this repository

The simplest way:

1. Download the [ZIP archive](https://github.com/smalakys/trip-reports/archive/refs/heads/main.zip).
2. Unpack it where you will keep your reports, for example `Documents/trip-reports`.

If your computer has `git`, you can instead ask Claude: "Download https://github.com/smalakys/trip-reports
into my Documents folder". Updating is easier that way (see the questions below).

## 3. Set it up (once)

1. In Claude Code, choose the `trip-reports` folder you just unpacked.
2. Say: **"Set this repository up."**
3. Claude checks for Python (3.11 or newer) and Ghostscript, explains how to install them if they are
   missing, installs the report tool and builds a sample report to show that everything works.

**Permissions.** Claude asks before it runs a command on your computer. Read what it wants to do: the usual
commands here are `tripreport`, `make`, `pip` and copying files into the `reports/` folder. If you do not
understand a command, ask Claude: "What does this command do?"

## 4. What to gather before you start

You do not need everything: Claude asks for what is missing. The more you give, the better the report.

| Material | Where to get it | Notes |
|---|---|---|
| **GPS tracks (GPX)** | On the Garmin Connect and Strava websites: open the activity → menu → *Export GPX*. In other apps look for *Export* or *GPX*. | One file per day is fine: Claude merges them. Heart rate and other sensor data are removed. |
| **Photos** | Phone, camera | Put them in one folder. Say who took them (by default the report's author) and which one you want on the cover. |
| **Notes** | Diary, messages, a transcribed voice memo | Any form, any language. What matters most: times, places, conditions, difficulties, decisions. |
| **Team** | – | Names, notable earlier ascents, who prepared the report and their contact. |
| **Guidebook** | Book, website | Route name, grade, length. Photos of the pages are fine. |

You can leave the material in, say, your Downloads folder: Claude copies it where it belongs.

## 5. Your first report

Tell Claude, for example:

> I want to make a report of our Gran Paradiso climb. The GPX files and photos are in Downloads/Gran
> Paradiso. I climbed with Jonas on 3–5 July 2026 and we slept at Rifugio Vittorio Emanuele. My notes: ...

Claude then:

1. creates the report folder `reports/<name>/` and copies your files into it;
2. asks for what is missing (class, grade, team, weather, gear, nights, outside support);
3. writes the text in Lithuanian, following the alpinism glossary ([terminology-lt.md](terminology-lt.md)),
   and never invents facts: what it does not know, it asks;
4. builds the report, looks at every page and tells you where the PDF is.

The report lives in `reports/<name>/out/`:

- `report-lt.pdf`: full quality (print, archive, submit to the association);
- `report-lt-web.pdf`: light (email and web).

## 6. Changes

Read the PDF and say what to change in your own words:

- "On day two, say that we turned back at 10:30 because of the wind."
- "Put the first photo on the cover."
- "Add these photos from Downloads/New."
- "Check the whole text: are the terms right and do the numbers agree everywhere?"
- "Suggest a few titles and subtitles for the report."

Claude rebuilds the PDF each time. You can also edit yourself: all of the report's text is in
`reports/<name>/trip.yaml`.

## Privacy

- The `reports/` folder is never uploaded: your tracks, photos and reports stay on your computer.
- Heart rate, cadence and power data are removed from GPS files.
- Do not put other people's contact details in a report without their consent. The author's contact goes in
  a note under the general information table.

## Questions

**Claude answers in English.** Write to it in Lithuanian and it answers in Lithuanian. The report text is
written in Lithuanian (or English, if you ask).

**The distance or ascent is off.** The figures come from the GPS track, which always has errors. If you have
totals you trust more (a guidebook), tell Claude: every day's figures are scaled to match.

**I have no GPS track.** A report can be made without one, but it then has no map, elevation profile or
daily summary table. Sometimes another team member has a recording.

**How do I update the tool?** If you downloaded the ZIP: download a new ZIP, unpack it and move your
`reports/` folder into it. If you used `git`: ask Claude to "update the repository".

**Can I change how the report looks?** The content of your report, yes: ask Claude. The common look of all
reports (colours, type, section order) is kept by the repository's maintainer so that every report looks
alike; suggest changes on [GitHub](https://github.com/smalakys/trip-reports/issues).

**What does it cost?** The tool is free. Using Claude Code is part of your Claude plan.
