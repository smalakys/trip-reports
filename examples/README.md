# Pavyzdinės ataskaitos · Example reports

Po vieną ataskaitą kiekvienai klasei. Maršrutai tikri ir žinomi, tačiau **komandos, dienoraščiai, laikai ir
paveikslėliai išgalvoti**: nuotraukos ir schemos nupieštos, o GPS įrašai sukurti dirbtinai pagal
OpenStreetMap takus. Maršrutų faktai pateikti taip, kaip jie dažniausiai aprašomi: prieš remdamiesi jais
kopdami, pasitikrinkite naujausiame maršrutų vadove.

*One report per class. The routes are real and well known; the teams, diaries, times and pictures are
invented (drawn pictures, synthetic GPS tracks along OpenStreetMap paths). Check a current guidebook before
relying on any route fact.*

| Aplankas | Klasė | PDF |
|---|---|---|
| [matterhorn](matterhorn/trip.yaml) | Techninė | [report-lt.pdf](matterhorn/report-lt.pdf) |
| [lenino-virsune](lenino-virsune/trip.yaml) | Aukštuminė | [report-lt.pdf](lenino-virsune/report-lt.pdf) |
| [piz-badile](piz-badile/trip.yaml) | Uolinė | [report-lt.pdf](piz-badile/report-lt.pdf) |
| [goulotte-chere](goulotte-chere/trip.yaml) | Ledo | [report-lt.pdf](goulotte-chere/report-lt.pdf) |
| [tour-du-mont-blanc](tour-du-mont-blanc/trip.yaml) | Kalnų žygių | [report-lt.pdf](tour-du-mont-blanc/report-lt.pdf) |

The committed PDFs are the light web copies. `make examples` rebuilds them; `make test` builds every example
offline from its cached map tiles (`basemap.jpg`, `basemap.json`).

## How they were made

`_tools/` holds the generators (they need network access and are not needed to make reports):

- `trackgen.py`, `make_tracks.py`: synthetic tracks. Trail parts are routed along OSM paths with
  [BRouter](https://brouter.de) (its SRTM elevations), glacier, ridge and face parts are hand-placed points;
  timing follows effort, points come every few seconds like a watch's, with GPS-like noise.
- `paint.py`, `make_assets.py`: the drawn "photos" (sky, layered ridges, climbers, tents, huts).
- `topos.py`: the route schemes (a UIAA-symbol topo, drawn faces with the route marked, a camp profile).
- `osm.py`: looks up huts, cols and summits in OpenStreetMap (used for coordinates).

```bash
cd examples/_tools
../../.venv/bin/python make_tracks.py .. matterhorn piz-badile
../../.venv/bin/python make_assets.py .. matterhorn
```
