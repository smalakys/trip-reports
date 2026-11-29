"""Synthetic but realistic GPX tracks: trail geometry from BRouter (OSM paths, SRTM elevation),
hand-placed lines for glaciers and ridges, timing by effort, GPS-like noise."""
import datetime as dt, json, math, os, time, urllib.request, hashlib
from zoneinfo import ZoneInfo
import numpy as np
import gpxpy.gpx

MAX_GAP_S = 15
CACHE = os.path.join(os.path.dirname(__file__), "brcache")
os.makedirs(CACHE, exist_ok=True)

def brouter(points, profile="hiking-mountain"):
    lonlats = "|".join(f"{lon:.6f},{lat:.6f}" for lat, lon in points)
    url = f"https://brouter.de/brouter?lonlats={lonlats}&profile={profile}&alternativeidx=0&format=geojson"
    key = hashlib.md5(url.encode()).hexdigest()
    f = os.path.join(CACHE, key + ".json")
    if not os.path.exists(f):
        req = urllib.request.Request(url, headers={"User-Agent": "trip-reports-example-builder"})
        data = urllib.request.urlopen(req, timeout=120).read()
        open(f, "wb").write(data); time.sleep(1)
    js = json.load(open(f))
    pts = [(c[1], c[0], c[2] if len(c) > 2 else None) for c in js["features"][0]["geometry"]["coordinates"]]
    z = np.array([np.nan if p[2] is None else float(p[2]) for p in pts])
    ok = ~np.isnan(z)
    z = np.interp(np.arange(len(z)), np.flatnonzero(ok), z[ok])     # fill gaps in the terrain model
    return [(la, lo, float(zz)) for (la, lo, _), zz in zip(pts, z)]

def hav(a, b):
    R = 6371000.0
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2-la1)/2)**2 + math.cos(la1)*math.cos(la2)*math.sin((lo2-lo1)/2)**2
    return 2*R*math.asin(math.sqrt(h))

def densify(pts, step=12.0):
    out = [pts[0]]
    for a, b in zip(pts, pts[1:]):
        d = hav(a, b); n = max(1, int(d // step))
        for k in range(1, n+1):
            f = k/n
            out.append((a[0]+(b[0]-a[0])*f, a[1]+(b[1]-a[1])*f, a[2]+(b[2]-a[2])*f))
    return out

class Track:
    def __init__(self, tz, seed=1):
        self.tz = ZoneInfo(tz); self.rng = np.random.default_rng(seed)
        self.pts = []   # (time, lat, lon, ele)
        self.cur = None  # (lat, lon, ele)
        self.t = None
        self.segments = []
    def T(self, s):
        return dt.datetime.strptime(s, "%Y-%m-%d %H:%M").replace(tzinfo=self.tz)
    def start(self, when, lat, lon, ele):
        self.t = self.T(when); self.cur = (lat, lon, ele)
        self.pts.append((self.t, lat, lon, ele))
    def _walk(self, path, arrive):
        t1 = self.T(arrive)
        path = densify(path)
        cost = [0.0]
        for a, b in zip(path, path[1:]):
            d = hav(a, b); dz = b[2]-a[2]
            cost.append(cost[-1] + d + (8*dz if dz > 0 else -2.5*dz))
        total = cost[-1] or 1
        # uneven pace: a smooth random factor
        wob = np.cumsum(self.rng.normal(0, 1, len(path))); wob = (wob - wob.min()) / (np.ptp(wob) or 1)
        span = (t1 - self.t).total_seconds()
        frac = np.array(cost)/total
        frac = np.clip(frac + 0.03*(wob - wob.mean())*np.sin(np.pi*frac), 0, 1)
        frac = np.maximum.accumulate(frac)
        last_t, last_p = self.t, path[0]
        for p, f in zip(path[1:], frac[1:]):
            tt = self.t + dt.timedelta(seconds=span*f)
            gap = (tt - last_t).total_seconds()
            if gap < 4 and p is not path[-1]:
                continue
            # a watch records every few seconds: fill slow stretches so they are not "standing still"
            n = int(gap // MAX_GAP_S)
            for k in range(1, n + 1):
                fk = k / (n + 1)
                self.pts.append((last_t + dt.timedelta(seconds=gap*fk),
                                 *(last_p[i] + (p[i]-last_p[i])*fk for i in range(3))))
            self.pts.append((tt, *p)); last_t, last_p = tt, p
        self.t = t1; self.cur = path[-1]
    def route(self, arrive, vias, profile="hiking-mountain", end_ele=None):
        """Follow OSM paths from the current position through vias (lat, lon)."""
        geo = brouter([self.cur[:2]] + list(vias), profile)
        if self.cur[2] is None:     # start altitude unknown: take the terrain's
            self.cur = (self.cur[0], self.cur[1], geo[0][2])
            t0, la, lo, _ = self.pts[-1]; self.pts[-1] = (t0, la, lo, geo[0][2])
        # BRouter's SRTM elevation: shift so the start matches the current altitude, then blend
        off0 = self.cur[2] - geo[0][2]          # join the previous leg, then settle on the terrain model
        off1 = (end_ele - geo[-1][2]) if end_ele is not None else 0.0
        n = len(geo)
        geo = [(la, lo, z + off0 + (off1-off0)*i/(n-1 or 1)) for i, (la, lo, z) in enumerate(geo)]
        self._walk([self.cur] + geo, arrive)
    def line(self, arrive, waypoints, wiggle=6.0):
        """Straight-ish legs through (lat, lon, ele) waypoints: glaciers, ridges, faces."""
        pts = [self.cur] + list(waypoints)
        dense = densify(pts, 10.0)
        # a little lateral wiggle so it does not look ruled
        w = np.cumsum(self.rng.normal(0, 1, len(dense))); w = (w - np.linspace(w[0], w[-1], len(w)))
        w = w / (np.abs(w).max() or 1) * wiggle / 111320.0
        dense = [(la + dw, lo + dw*0.7, z) for (la, lo, z), dw in zip(dense, w)]
        dense[-1] = pts[-1]
        self._walk(dense, arrive)
    def stay(self, until, radius=3.0):
        """Stand still: the position drifts slowly around the spot, as a resting receiver's does
        (independent jumps of several metres between points would read as walking)."""
        t1 = self.T(until); la, lo, z = self.cur
        step = 300 if (t1 - self.t).total_seconds() > 3600 else 60
        t = self.t + dt.timedelta(seconds=step)
        dx = dy = 0.0
        while t < t1:
            dx = 0.8 * dx + self.rng.normal(0, radius * 0.4)
            dy = 0.8 * dy + self.rng.normal(0, radius * 0.4)
            self.pts.append((t, la + dy/111320.0, lo + dx/111320.0, z + self.rng.normal(0, 1.5)))
            t += dt.timedelta(seconds=step)
        self.t = t1
    def cut(self):
        """End a GPX segment (e.g. the watch was switched off overnight or a lift ride)."""
        self.segments.append(self.pts); self.pts = []
    def jump(self, when, lat, lon, ele):
        """Move without recording (lift, car): new segment."""
        self.cut(); self.start(when, lat, lon, ele)
    def write(self, path, name):
        segs = self.segments + ([self.pts] if self.pts else [])
        g = gpxpy.gpx.GPX(); trk = gpxpy.gpx.GPXTrack(name=name); g.tracks.append(trk)
        for pts in segs:
            if len(pts) < 2: continue
            seg = gpxpy.gpx.GPXTrackSegment(); trk.segments.append(seg)
            # correlated GPS noise
            n = len(pts)
            ex = np.convolve(self.rng.normal(0, 1.6, n), np.ones(2)/2, "same")
            ey = np.convolve(self.rng.normal(0, 1.6, n), np.ones(2)/2, "same")
            ez = np.convolve(self.rng.normal(0, 3.0, n), np.ones(9)/9, "same")
            for (t, la, lo, z), a, b, c in zip(pts, ex, ey, ez):
                seg.points.append(gpxpy.gpx.GPXTrackPoint(
                    round(la + a/111320.0, 6), round(lo + b/(111320.0*math.cos(math.radians(la))), 6),
                    elevation=round(z + c, 1), time=t.astimezone(dt.timezone.utc)))
        open(path, "w").write(g.to_xml())
        return sum(len(s) for s in segs)
