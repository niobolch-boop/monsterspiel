# Hängt die Wege/Gebäude vom KIT-Campus (daten/osm_kit.json) hinten an karte.js an.
# Was schon in den alten Downloads war, wird übersprungen – die alte Karte bleibt genau gleich.
import json
D = "/Users/nio/dev/test/monsterspiel/daten/"
alt = set()
for f in ["osm2.json", "osm_zoo.json", "osm_mitte.json", "osm_schloss.json"]:
    for e in json.load(open(D + f))["elements"]:
        if e["type"] == "way": alt.add(e["id"])
neu = []
for e in json.load(open(D + "osm_kit.json"))["elements"]:
    if e["type"] != "way" or not e.get("geometry") or e["id"] in alt: continue
    alt.add(e["id"])
    t = e.get("tags", {})
    if "indoor" in t or t.get("highway") in ("corridor", "elevator"): continue           # Räume und Flure innen
    if "building" not in t and t.get("level") not in (None, "0"): continue                 # Wege in anderen Stockwerken
    if t.get("layer", "0").startswith("-") or t.get("tunnel"): continue                  # unter der Erde
    k = next((x for x in ['highway', 'building', 'zoo', 'waterway', 'leisure', 'landuse', 'natural'] if x in t), None)
    if not k: continue
    o = {"k": k, "v": "y" if k == "building" else t[k]}
    if t.get("name"): o["n"] = t["name"]
    if k == "building" and t.get("addr:street") and t.get("addr:housenumber"): o["a"] = t["addr:street"] + " " + t["addr:housenumber"]
    o["g"] = [[round(p["lat"], 6), round(p["lon"], 6)] for p in e["geometry"]]
    neu.append(o)
q = "/Users/nio/dev/test/monsterspiel/karte.js"
s = open(q, encoding="utf-8").read()
assert s.startswith("window.KARTE=[") and s.rstrip().endswith("];")
import os
liste = json.loads(s[len("window.KARTE="):].rstrip()[:-1])
zahl = "/Users/nio/dev/test/monsterspiel/werkzeuge/karte_ohne_kit.txt"  # so viele Einträge hatte die Karte vor dem KIT
if not os.path.exists(zahl): open(zahl, "w").write(str(len(liste)))
liste = liste[:int(open(zahl).read())] + neu   # (wenn schon mal angehängt: alte KIT-Teile vorher weg)
s = "window.KARTE=" + json.dumps(liste, ensure_ascii=False, separators=(",", ":")) + ";"
open(q, "w", encoding="utf-8").write(s)
print("angehängt:", len(neu))
