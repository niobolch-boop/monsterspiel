import json, subprocess, sys, struct, re
S = "/Users/nio/dev/test/monsterspiel/werkzeuge"
ids = [int(x) for x in sys.argv[1].split(",")]
name = sys.argv[2]
js = open(S + "/vorschau.js", encoding="utf-8").read().replace("IDS", json.dumps(ids))
open(S + "/vorschau_lauf.js", "w", encoding="utf-8").write(js)
raus = subprocess.run(["osascript", "-l", "JavaScript", S + "/vorschau_lauf.js"], capture_output=True, text=True, cwd="/Users/nio/dev/test/monsterspiel")
daten = json.loads(raus.stdout)

def farbe(f):
    if f.startswith("#"): n = int(f[1:], 16); return (n >> 16, (n >> 8) & 255, n & 255)
    return tuple(int(v) for v in re.findall(r"\d+", f)[:3])

Z = 4; ZELLE = 36 * Z + 6; SP = 8; NUR_NEU = len(sys.argv) > 3
B = SP * (1 if NUR_NEU else 2) * ZELLE; H = ((len(ids) + SP - 1) // SP) * ZELLE
bild = [[(235, 240, 230)] * B for _ in range(H)]
def male(ox, oy, raster):
    for y, zeile in enumerate(raster):
        for x, p in enumerate(zeile):
            if not p: continue
            c, a = farbe(p[0]), p[1]
            for dy in range(Z):
                for dx in range(Z):
                    yy, xx = oy + y * Z + dy, ox + x * Z + dx
                    alt = bild[yy][xx]
                    bild[yy][xx] = tuple(round(c[i] * a + alt[i] * (1 - a)) for i in range(3))
for n, id in enumerate(ids):
    d = daten[str(id)]
    ox = (n % SP) * (1 if NUR_NEU else 2) * ZELLE + 3; oy = (n // SP) * ZELLE + 3
    if NUR_NEU: male(ox, oy, d["neu"]); continue
    # alt: 16x16 flach, doppelt so groß gemalt (wie früher)
    farben = {"e": "#1a1a24", "w": "#ffffff", **d["alt"]["farben"]}
    alt = [[None] * 36 for _ in range(36)]
    for y, z in enumerate(d["alt"]["bild"][:32]):
        gross = len(d["alt"]["bild"]) >= 32
        for x, ch in enumerate(z):
            if ch == ".": continue
            f = [farben.get(ch, "#ff00ff"), 1]
            if gross: alt[y + 2][x + 2] = f
            else:
                for dy in range(2):
                    for dx in range(2): alt[y * 2 + dy + 2][x * 2 + dx + 2] = f
    male(ox, oy, alt)
    male(ox + ZELLE, oy, d["neu"])
# BMP schreiben
zeile = (B * 3 + 3) & ~3
roh = b"".join(bytes(sum(((p[2], p[1], p[0]) for p in r), ())) + b"\0" * (zeile - B * 3) for r in reversed(bild))
kopf = b"BM" + struct.pack("<IHHI", 54 + len(roh), 0, 0, 54) + struct.pack("<IiiHHIIiiII", 40, B, H, 1, 24, 0, len(roh), 2835, 2835, 0, 0)
open(S + "/" + name + ".bmp", "wb").write(kopf + roh)
subprocess.run(["sips", "-s", "format", "png", S + "/" + name + ".bmp", "--out", S + "/" + name + ".png"], capture_output=True)
print("ok", S + "/" + name + ".png")
