---
name: preparing-gpx
description: Bring a trip's GPS tracks into a report folder in this repo - strip heart rate and other sensor data, merge one-file-per-day recordings, split an expedition into one file per climb, set the timezone, check dates and summit coordinates, and decide on calibration. Use it whenever the user gives GPX (or FIT/TCX) files, a Strava/Garmin export, or the build warns about days without points or summits the track never reaches.
---

# Preparing GPS tracks

The track drives the map, the elevation profile, the daily table and the summit times. It is also private
data: heart rate, cadence and power must never reach the repository or the report folder uncleaned.

## 1. Look before you copy

For each file print the first and last timestamp (UTC and local), the point count and the altitude range:

```python
import gpxpy, sys
for f in sys.argv[1:]:
    g = gpxpy.parse(open(f, encoding="utf-8"))
    pts = [p for t in g.tracks for s in t.segments for p in s.points]
    print(f, len(pts), pts[0].time, pts[-1].time, min(p.elevation or 0 for p in pts), max(p.elevation or 0 for p in pts))
```

- File names often carry the wrong date (a watch names a file after midnight, an export after the upload).
  Trust the timestamps.
- A file without times or elevations cannot be used for statistics; say so.
- FIT or TCX files: ask the user to export GPX (Garmin Connect, Strava: activity → menu → *Export GPX*).

## 2. Clean and merge

- One file: `tripreport clean-gpx in.gpx reports/<trip>/track.gpx --every 1`.
- One file per day (or a day split in two): `tripreport merge-gpx d1.gpx d2.gpx ... reports/<trip>/track.gpx
  --keep reports/<trip>/gpx-days` (cleans each, keeps the cleaned daily files, joins them in time order).
- Always keep full resolution (`--every 1`): thinning shortens distance and ascent.
- An expedition with several climbs: one merged file per climb, listed as
  `gpx: [{file: a.gpx, name: Peak A}, {file: b.gpx, name: Peak B}]`. Acclimatisation walks that should count
  in the tables but need no map: `{file: acclimatisation.gpx, name: Aklimatizacija, figures: false}`.
- Approach and walk-out days of a single climb can be separate files with `figures: false`, and
  `map.overview` then draws all of them together.

## 3. Settings in trip.yaml

- `timezone`: the zone the track was recorded in (`Europe/Zurich`, `Europe/Paris`, `Asia/Bishkek`...), not
  the user's home zone.
- `day_cutoff_hour: 3` when a day starts before 03:00 (alpine starts), so the night does not split a climb.
- Peaks: copy `lat`/`lon` from the track's local maximum near the summit (or OpenStreetMap), so the summit
  time is found. If a col next to the summit reads higher on GPS, give the summit `time` by hand and say why
  in a comment.
- `accommodation` for every night, `breaks` for long daytime stops (a hut, a shelter): they label the
  shaded bands on the profile.

## 4. Figures you can trust

GPS altitude is noisy. Leave the computed figures as they are unless the user trusts other totals (a
guidebook, a service with elevation correction): then `calibration: {distance_km, ascent_m}` scales every
day to match. Never calibrate to figures the user did not give. The standard GPS note under the daily
table (`gpx_note`, on by default) explains the errors.

## 5. Check

`tripreport validate reports/<trip>`. Warnings mean something is off: a day with no points (wrong date or
timezone), a summit the track never comes near (wrong coordinates, or the summit was not reached: ask), a
rest that swallows a climbing day. Then build and look at the map and profile.
