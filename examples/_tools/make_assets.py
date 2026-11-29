"""Drawn photos and route schemes of the example reports: python make_assets.py <examples dir> <slug> ..."""
import sys
from pathlib import Path
import paint, topos
OUT = Path(sys.argv[1])
R, B, Y, G = (220, 70, 40), (40, 110, 190), (240, 180, 30), (60, 150, 80)
S = paint.scene
EX = {
 "matterhorn": [
  ("cover.jpg", dict(mood="dawn", seed=101, peak=0.5, sharp=2.2, sun=(0.82, 0.3, 0.025))),
  ("01-path-to-schwarzsee.jpg", dict(mood="green", seed=102, peak=0.62, sharp=2.0, ground="meadow", snowline=0.5, figures=[(0.35, 0.92, 1.1), (0.45, 0.93, 1.1)])),
  ("02-hornlihutte.jpg", dict(mood="day", seed=103, peak=0.4, sharp=2.2, ground="rock", hut=(0.7, 0.9, 0.9))),
  ("03-start-in-the-dark.jpg", dict(mood="night", seed=104, peak=0.5, sharp=2.0, stars=True, ground="rock", figures=[(0.45, 0.93, 1.0)])),
  ("04-rocks-below-solvay.jpg", dict(mood="dawn", seed=105, peak=0.7, sharp=1.6, ground="rock", figures=[(0.4, 0.95, 1.4)], sun=(0.15, 0.4, 0.02))),
  ("05-solvay.jpg", dict(mood="day", seed=106, peak=0.3, sharp=1.4, ground="rock", hut=(0.6, 0.88, 0.5))),
  ("06-fixed-ropes.jpg", dict(mood="day", seed=107, peak=0.55, sharp=1.2, ground="snow", figures=[(0.3, 0.9, 1.0), (0.42, 0.94, 1.0)], rope=True)),
  ("07-summit.jpg", dict(mood="day", seed=108, peak=0.8, sharp=1.0, ground="snow", figures=[(0.45, 0.93, 1.2), (0.55, 0.93, 1.2)], flag=(0.62, 0.93, 0.9))),
  ("08-descent.jpg", dict(mood="cloud", seed=109, peak=0.3, sharp=1.5, ground="rock", figures=[(0.55, 0.95, 1.3)])),
 ],
 "lenino-virsune": [
  ("cover.jpg", dict(mood="dawn", seed=201, peak=0.55, sharp=0.6, layers=4, sun=(0.2, 0.3, 0.025))),
  ("01-base-camp.jpg", dict(mood="green", seed=202, peak=0.5, sharp=0.6, ground="meadow", snowline=0.6, tents=[(0.3, 0.9, 0.8, (240, 240, 235)), (0.42, 0.91, 0.8, (240, 240, 235)), (0.7, 0.92, 1.0, (230, 120, 40))])),
  ("02-travellers-pass.jpg", dict(mood="day", seed=203, peak=0.6, sharp=0.6, ground="rock", figures=[(0.35, 0.94, 1.0), (0.45, 0.95, 1.0), (0.55, 0.95, 1.0)])),
  ("03-camp-1.jpg", dict(mood="day", seed=204, peak=0.45, sharp=0.7, ground="rock", tents=[(0.35, 0.92, 0.9, (240, 180, 30)), (0.5, 0.93, 0.9, (230, 120, 40)), (0.65, 0.92, 0.9, (40, 110, 190))])),
  ("04-yukhin-summit.jpg", dict(mood="day", seed=205, peak=0.7, sharp=0.6, ground="snow", figures=[(0.4, 0.93, 1.0), (0.5, 0.93, 1.0), (0.6, 0.93, 1.0)])),
  ("05-glacier-to-camp-2.jpg", dict(mood="day", seed=206, peak=0.5, sharp=0.5, ground="snow", figures=[(0.25, 0.9, 0.9), (0.37, 0.92, 0.9), (0.49, 0.94, 0.9)], rope=True)),
  ("06-camp-2.jpg", dict(mood="cloud", seed=207, peak=0.5, sharp=0.6, ground="snow", tents=[(0.4, 0.92, 0.9, (230, 120, 40)), (0.56, 0.93, 0.9, (240, 180, 30))])),
  ("07-camp-3-evening.jpg", dict(mood="dusk", seed=208, peak=0.6, sharp=0.6, ground="snow", tents=[(0.45, 0.92, 0.9, (230, 120, 40))], sun=(0.85, 0.5, 0.02))),
  ("08-summit-ridge.jpg", dict(mood="dawn", seed=209, peak=0.75, sharp=0.5, ground="snow", figures=[(0.4, 0.93, 1.0), (0.5, 0.94, 1.0)], sun=(0.15, 0.45, 0.02))),
  ("09-summit.jpg", dict(mood="day", seed=210, peak=0.2, sharp=0.5, ground="snow", figures=[(0.45, 0.93, 1.2), (0.55, 0.93, 1.2)], flag=(0.62, 0.93, 0.9))),
  ("10-descent-to-camp-1.jpg", dict(mood="day", seed=211, peak=0.5, sharp=0.6, ground="snow", figures=[(0.5, 0.94, 1.0)])),
 ],
 "piz-badile": [
  ("cover.jpg", dict(mood="day", seed=301, peak=0.5, sharp=1.1, snowline=0.12, ground="rock")),
  ("01-sasc-fura.jpg", dict(mood="green", seed=302, peak=0.45, sharp=1.1, snowline=0.1, ground="meadow", hut=(0.7, 0.9, 0.8))),
  ("02-approach-at-dawn.jpg", dict(mood="dawn", seed=303, peak=0.55, sharp=1.2, snowline=0.1, ground="rock", figures=[(0.4, 0.94, 1.1), (0.5, 0.95, 1.1)], sun=(0.85, 0.35, 0.02))),
  ("03-first-pitches.jpg", dict(mood="day", seed=304, peak=0.3, sharp=1.5, snowline=0.08, ground="rock", figures=[(0.55, 0.92, 1.4)])),
  ("04-slab.jpg", dict(mood="day", seed=305, peak=0.65, sharp=1.6, snowline=0.08, ground="rock", figures=[(0.4, 0.9, 1.2), (0.5, 0.95, 1.2)], rope=True)),
  ("05-ridge-crest.jpg", dict(mood="day", seed=306, peak=0.5, sharp=0.9, snowline=0.1, ground="rock", figures=[(0.6, 0.94, 1.1)])),
  ("06-summit.jpg", dict(mood="day", seed=307, peak=0.8, sharp=0.9, snowline=0.15, ground="rock", figures=[(0.45, 0.93, 1.2), (0.55, 0.93, 1.2)], flag=(0.62, 0.93, 0.9))),
  ("07-abseils.jpg", dict(mood="dusk", seed=308, peak=0.4, sharp=1.2, snowline=0.1, ground="rock", figures=[(0.5, 0.95, 1.3)], sun=(0.8, 0.45, 0.02))),
 ],
 "goulotte-chere": [
  ("cover.jpg", dict(mood="day", seed=401, peak=0.5, sharp=1.0, snowline=0.95, ground="snow")),
  ("01-aiguille-du-midi-arete.jpg", dict(mood="day", seed=402, peak=0.6, sharp=1.4, snowline=0.9, ground="snow", figures=[(0.35, 0.9, 1.0), (0.47, 0.93, 1.0)], rope=True)),
  ("02-cosmiques.jpg", dict(mood="dusk", seed=403, peak=0.4, sharp=1.3, snowline=0.9, ground="snow", hut=(0.65, 0.9, 0.8), sun=(0.15, 0.5, 0.02))),
  ("03-approach.jpg", dict(mood="dawn", seed=404, peak=0.5, sharp=1.0, snowline=0.95, ground="snow", figures=[(0.4, 0.93, 1.0), (0.52, 0.94, 1.0)], rope=True)),
  ("04-first-pitch.jpg", dict(mood="cloud", seed=405, peak=0.5, sharp=1.8, snowline=0.95, ground="snow", figures=[(0.5, 0.9, 1.4)])),
  ("05-narrows.jpg", dict(mood="day", seed=406, peak=0.45, sharp=2.2, snowline=0.95, ground="snow", figures=[(0.48, 0.88, 1.2), (0.52, 0.96, 1.2)], rope=True)),
  ("06-exit.jpg", dict(mood="day", seed=407, peak=0.7, sharp=1.0, snowline=0.95, ground="snow", figures=[(0.45, 0.93, 1.2), (0.55, 0.93, 1.2)])),
  ("07-back-to-the-midi.jpg", dict(mood="dusk", seed=408, peak=0.3, sharp=1.4, snowline=0.9, ground="snow", figures=[(0.5, 0.94, 1.0)], sun=(0.85, 0.4, 0.02))),
 ],
 "tour-du-mont-blanc": [
  ("cover.jpg", dict(mood="green", seed=501, peak=0.6, sharp=0.9, ground="meadow", snowline=0.55, figures=[(0.3, 0.94, 1.0), (0.38, 0.95, 1.0), (0.46, 0.95, 1.0), (0.54, 0.96, 1.0)])),
  ("01-col-de-voza.jpg", dict(mood="green", seed=502, peak=0.4, sharp=1.2, ground="meadow", snowline=0.5, figures=[(0.5, 0.94, 1.1)])),
  ("02-tete-nord-des-fours.jpg", dict(mood="day", seed=503, peak=0.7, sharp=0.9, ground="rock", snowline=0.4, figures=[(0.35, 0.93, 1.0), (0.45, 0.94, 1.0), (0.55, 0.93, 1.0), (0.65, 0.94, 1.0)])),
  ("03-col-de-la-seigne.jpg", dict(mood="green", seed=504, peak=0.55, sharp=1.0, ground="meadow", snowline=0.55, figures=[(0.4, 0.95, 1.0), (0.48, 0.95, 1.0)])),
  ("04-elisabetta.jpg", dict(mood="dusk", seed=505, peak=0.4, sharp=1.0, ground="meadow", snowline=0.55, hut=(0.6, 0.9, 0.8), sun=(0.85, 0.45, 0.02))),
  ("05-mont-favre-balcony.jpg", dict(mood="green", seed=506, peak=0.3, sharp=1.6, ground="meadow", snowline=0.6, figures=[(0.6, 0.95, 1.1)])),
  ("06-bonatti.jpg", dict(mood="dawn", seed=507, peak=0.5, sharp=1.8, ground="meadow", snowline=0.6, hut=(0.35, 0.9, 0.8), sun=(0.8, 0.4, 0.02))),
  ("07-grand-col-ferret.jpg", dict(mood="cloud", seed=508, peak=0.5, sharp=0.9, ground="meadow", snowline=0.5, figures=[(0.3, 0.94, 1.0), (0.4, 0.95, 1.0), (0.5, 0.94, 1.0), (0.6, 0.95, 1.0)])),
  ("08-fenetre-d-arpette.jpg", dict(mood="day", seed=509, peak=0.6, sharp=1.3, ground="rock", snowline=0.5, figures=[(0.45, 0.95, 1.2), (0.55, 0.95, 1.2)])),
  ("09-col-de-balme.jpg", dict(mood="green", seed=510, peak=0.5, sharp=1.1, ground="meadow", snowline=0.5, hut=(0.7, 0.92, 0.6))),
  ("10-lac-blanc.jpg", dict(mood="dusk", seed=511, peak=0.45, sharp=1.6, ground="rock", snowline=0.55, sun=(0.2, 0.45, 0.02))),
  ("11-brevent.jpg", dict(mood="day", seed=512, peak=0.55, sharp=1.0, ground="rock", snowline=0.55, figures=[(0.35, 0.93, 1.0), (0.45, 0.94, 1.0), (0.55, 0.93, 1.0), (0.65, 0.94, 1.0)], flag=(0.72, 0.93, 0.8))),
 ],
}
TOPOS = {"matterhorn": [("topo-hornli.png", topos.matterhorn)], "lenino-virsune": [("topo-camps.png", topos.lenin)],
         "piz-badile": [("topo-nordkante.png", topos.badile)], "goulotte-chere": [("topo-chere.png", topos.chere)]}
for name in sys.argv[2:]:
    d = OUT / name / "photos"; d.mkdir(parents=True, exist_ok=True)
    for fn, kw in EX[name]:
        S(str(d / fn), **kw)
    for fn, f in TOPOS.get(name, []):
        f(str(d / fn))
    print(name, len(EX[name]))
