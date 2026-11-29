import json, sys, urllib.request, urllib.parse, time
def q(bbox, regex, extra=""):
    s,w,n,e = bbox
    data = f'[out:json][timeout:90];(node["name"~"{regex}",i]({s},{w},{n},{e});way["name"~"{regex}",i]["tourism"]({s},{w},{n},{e}););out center;'
    req = urllib.request.Request("https://overpass-api.de/api/interpreter",
        data=urllib.parse.urlencode({"data": data}).encode(), headers={"User-Agent": "trip-reports-example-builder"})
    js = json.load(urllib.request.urlopen(req, timeout=120))
    for el in js["elements"]:
        t = el["tags"]; lat = el.get("lat") or el["center"]["lat"]; lon = el.get("lon") or el["center"]["lon"]
        kind = t.get("natural") or t.get("tourism") or t.get("place") or t.get("mountain_pass") and "pass" or t.get("aerialway") or t.get("railway") or ""
        if kind in ("", "information", "viewpoint", "artwork") and not t.get("mountain_pass"): continue
        print(f'{t.get("name")!r:45} {kind:14} ele={t.get("ele")} {lat:.5f},{lon:.5f}')
areas = {
 "matterhorn": ((45.95,7.6,46.03,7.76), "Hörnli|Solvay|^Matterhorn$|^Zermatt$|Schwarzsee|Schulter"),
 "lenin": ((39.25,72.6,39.6,73.1), "Lenin|Ленин|Razdel|Раздель|Путешеств|Travel|Achik|Ачик|Ibn|Camp|лагерь|Sarymogul|Саримогол|Skovorodka|Сковород|Unknown|Yukhin|Юхин"),
 "badile": ((46.24,9.48,46.38,9.65), "Badile|Sasc Fur|^Bondo$|Laret|Gianetti|Cengalo|Trubinasca"),
 "chere": ((45.83,6.85,45.9,6.92), "Midi|Cosmiques|Tacul|Triangle|Chéré|Abri Simond|Col du Midi"),
}
for k in sys.argv[1:]:
    print("==", k); q(*areas[k]); time.sleep(2)
