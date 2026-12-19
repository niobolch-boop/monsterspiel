# Item-Bilder 32 x 32 mit Licht und Schatten (Licht kommt von oben links).
# Aufruf: python3 werkzeuge/item_bilder.py  → ersetzt ITEM_BILDER in index.html
import json, math
ZEICHEN = "abcdefghijlmnopqrstuvxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!#$%&*+-=?@^~"
def hexrgb(h): h = h.lstrip("#"); return [int(h[i:i + 2], 16) for i in (0, 2, 4)]
def rgbhex(c): return "#%02x%02x%02x" % tuple(max(0, min(255, round(v))) for v in c)
def mische(a, b, t): A, B_ = hexrgb(a), hexrgb(b); return rgbhex([A[i] * (1 - t) + B_[i] * t for i in range(3)])
def hell(h, t=0.35): return mische(h, "#ffffff", t)
def dunkel(h, t=0.35): return mische(h, "#10101c", t)

class Bild:
    N = 32
    def __init__(s): s.p = [["."] * s.N for _ in range(s.N)]; s.f = {}; s.cache = {}
    def farbe(s, hexf):  # ein Zeichen für eine Farbe
        if hexf in s.cache: return s.cache[hexf]
        ch = ZEICHEN[len(s.f)]; s.f[ch] = hexf; s.cache[hexf] = ch; return ch
    def px(s, x, y, hexf):
        x, y = int(math.floor(x)), int(math.floor(y))
        if 0 <= x < s.N and 0 <= y < s.N: s.p[y][x] = s.farbe(hexf) if hexf != "." else "."
    def form(s, drin, hexf, licht=True, staerke=1.0):
        # füllt alle Pixel, für die drin(x+.5, y+.5) stimmt – mit 4 Tönen: Glanz, hell, Grundfarbe, Schatten
        pkte = [(x, y) for y in range(s.N) for x in range(s.N) if drin(x + .5, y + .5)]
        if not pkte: return
        x0 = min(p[0] for p in pkte); x1 = max(p[0] for p in pkte); y0 = min(p[1] for p in pkte); y1 = max(p[1] for p in pkte)
        for (x, y) in pkte:
            if not licht: s.px(x, y, hexf); continue
            nx = (x - x0) / max(1, x1 - x0); ny = (y - y0) / max(1, y1 - y0); v = (nx + ny) / 2  # 0 = oben links, 1 = unten rechts
            # Rand-Schatten: Pixel am unteren/rechten Rand der Form dunkler
            rand = not drin(x + 1.5, y + .5) or not drin(x + .5, y + 1.5)
            if rand and v > 0.35: c = dunkel(hexf, 0.45 * staerke)
            elif v < 0.22: c = hell(hexf, 0.45 * staerke)
            elif v < 0.42: c = hell(hexf, 0.2 * staerke)
            elif v > 0.72: c = dunkel(hexf, 0.25 * staerke)
            else: c = hexf
            s.px(x, y, c)
    def ell(s, cx, cy, rx, ry, hexf, **k): s.form(lambda x, y: ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1, hexf, **k)
    def rect(s, x0, y0, x1, y1, hexf, **k): s.form(lambda x, y: x0 <= x <= x1 + 1 and y0 <= y <= y1 + 1, hexf, **k)
    def poly(s, pts, hexf, **k):
        def drin(px, py):
            inn = False
            for i in range(len(pts)):
                (x1, y1), (x2, y2) = pts[i], pts[i - 1]
                if (y1 > py) != (y2 > py) and px < (x2 - x1) * (py - y1) / (y2 - y1) + x1: inn = not inn
            return inn
        s.form(drin, hexf, **k)
    def linie(s, x0, y0, x1, y1, hexf, dicke=1):
        n = int(max(abs(x1 - x0), abs(y1 - y0), 1) * 2)
        for i in range(n + 1):
            x = x0 + (x1 - x0) * i / n; y = y0 + (y1 - y0) * i / n
            for dx in range(dicke):
                for dy in range(dicke): s.px(x + dx - dicke // 2, y + dy - dicke // 2, hexf)
    def glanz(s, x, y, gross=False):  # ein weißes Funkeln
        s.px(x, y, "#ffffff")
        if gross:
            for d in (1, 2): s.px(x - d, y, "#ffffff"); s.px(x + d, y, "#ffffff"); s.px(x, y - d, "#ffffff"); s.px(x, y + d, "#ffffff")
    def zeilen(s): return ["".join(r) for r in s.p]

I = {}
def stern(b, cx, cy, r1, r2, farbe, zacken=5, **k):
    pts = [(cx + (r1 if i % 2 == 0 else r2) * math.cos(math.radians(-90 + i * 180 / zacken)), cy + (r1 if i % 2 == 0 else r2) * math.sin(math.radians(-90 + i * 180 / zacken))) for i in range(zacken * 2)]
    b.poly(pts, farbe, **k)

# ===== KRISTALLE: geschliffener Edelstein mit Facetten
def kristall(name, farbe, extra=None):
    b = Bild()
    b.poly([(9, 4), (23, 4), (29, 11), (16, 29), (3, 11)], dunkel(farbe, 0.15))        # Grundform
    b.poly([(9, 4), (23, 4), (29, 11), (3, 11)], hell(farbe, 0.25))                   # Krone (oben)
    b.poly([(9, 4), (13, 11), (3, 11)], hell(farbe, 0.55), licht=False)                # Facetten oben
    b.poly([(13, 4), (19, 4), (16, 11)], hell(farbe, 0.4), licht=False)
    b.poly([(13, 11), (16, 4), (19, 11)], hell(farbe, 0.15), licht=False)
    b.poly([(23, 4), (29, 11), (19, 11)], farbe, licht=False)
    b.poly([(3, 11), (13, 11), (16, 29)], hell(farbe, 0.1), licht=False)               # Pavillon (unten)
    b.poly([(13, 11), (19, 11), (16, 29)], farbe, licht=False)
    b.poly([(19, 11), (29, 11), (16, 29)], dunkel(farbe, 0.3), licht=False)
    b.linie(3, 11, 29, 11, hell(farbe, 0.65))
    b.linie(9, 5, 5, 10, "#ffffff"); b.px(10, 5, "#ffffff"); b.px(11, 5, "#ffffff")
    b.glanz(25, 3, True); b.glanz(7, 17)
    if extra: extra(b)
    I[name] = b
kristall("kugeln", "#26c6da")
kristall("superkugeln", "#43a047", lambda b: (b.ell(16, 16, 3.5, 3.5, "#fff176"), b.ell(16, 16, 1.6, 1.6, "#ffffff", licht=False)))
kristall("meisterkugeln", "#ffb300", lambda b: (b.poly([(10, 4), (11, 0), (13.5, 3), (16, -1), (18.5, 3), (21, 0), (22, 4)], "#e53935"), b.px(16, 1, "#ffffff"), [b.px(x, 3, "#fff59d") for x in (11, 16, 21)]))
kristall("nachtkristall", "#3949ab", lambda b: (b.ell(16, 16, 4.5, 4.5, "#fff59d", licht=False), b.ell(18, 15, 3.8, 3.8, "#3949ab", licht=False), b.glanz(21, 20), b.glanz(12, 21)))
kristall("tauchkristall", "#0288d1", lambda b: ([b.px(x, 17 + round(1.5 * math.sin(x / 2.2)), "#e1f5fe") for x in range(7, 26)], [b.px(x, 18 + round(1.5 * math.sin(x / 2.2)), "#4fc3f7") for x in range(7, 26)], b.ell(13, 22, 1.3, 1.3, "#e1f5fe", licht=False), b.ell(17, 25, 1, 1, "#e1f5fe", licht=False)))
kristall("heilkristall", "#ec407a", lambda b: (b.rect(14, 12, 17, 22, "#ffffff", licht=False), b.rect(11, 15, 20, 18, "#ffffff", licht=False)))

# ===== TRÄNKE: runde Glasflasche mit Korken, Saft, Blasen
def flasche(name, saft, extra=None, b=None):
    b = b or Bild()
    glas = "#e3f2fd"
    b.ell(16, 20, 11, 10.5, glas)                         # Glasbauch
    b.rect(12, 5, 19, 11, glas)                           # Hals
    b.rect(11, 9, 20, 10, hell(glas, 0.5), licht=False)   # Rand vom Hals
    b.form(lambda x, y: ((x - 16) / 9.5) ** 2 + ((y - 20.5) / 9) ** 2 <= 1 and y > 15, saft, staerke=1.3)   # Saft
    b.linie(7, 15.5, 25, 15.5, hell(saft, 0.5))           # Oberfläche
    b.rect(12, 1, 19, 5, "#8d6e63"); b.rect(12, 1, 19, 1, "#bcaaa4", licht=False); b.linie(13, 3, 18, 3, "#6d4c41")  # Korken
    b.ell(11, 22, 1.3, 1.3, hell(saft, 0.6), licht=False); b.ell(19, 26, 1, 1, hell(saft, 0.6), licht=False); b.px(21, 19, hell(saft, 0.6))  # Blasen
    b.linie(8, 16, 8, 23, "#ffffff"); b.linie(9, 13, 10, 12, "#ffffff"); b.px(13, 7, "#ffffff"); b.px(13, 8, "#ffffff")  # Glanz auf dem Glas
    if extra: extra(b)
    I[name] = b
herz = lambda b, x, y, c: (b.ell(x - 2, y, 2.6, 2.4, c, licht=False), b.ell(x + 2, y, 2.6, 2.4, c, licht=False), b.poly([(x - 4.6, y + 0.5), (x + 4.6, y + 0.5), (x, y + 5.5)], c, licht=False))
flasche("traenke", "#e91e63", lambda b: herz(b, 16, 20, "#ffffff"))
flasche("supertraenke", "#1e88e5", lambda b: (herz(b, 16, 20, "#ffffff"), b.glanz(23, 21, True)))
flasche("vollheiler", "#ffb300", lambda b: (stern(b, 16, 21.5, 5.5, 2.4, "#ffffff", licht=False), b.glanz(8, 4, True), b.glanz(25, 7, True)))
def beerensaft():
    b = Bild(); glas = "#e3f2fd"
    b.rect(6, 8, 23, 29, glas); b.rect(5, 7, 24, 8, hell(glas, 0.4), licht=False)
    b.rect(7, 13, 22, 28, "#7b1fa2", staerke=1.3); b.linie(7, 13, 22, 13, "#ce93d8")
    b.linie(8, 10, 8, 27, "#ffffff")
    b.linie(17, 2, 25, 20, "#e53935", 2)                   # Strohhalm
    b.ell(23, 5, 4, 4, "#8e24aa"); b.ell(20, 3, 2.5, 2.5, "#8e24aa"); b.px(21, 3, "#ffffff"); b.px(22, 4, "#e1bee7")
    b.poly([(24, 1), (28, 0), (27, 3)], "#43a047")
    I["beerensaft"] = b
beerensaft()
def gruppentrank():
    b = Bild()
    for (x, saft, h) in ((7, "#e91e63", 0), (16, "#1e88e5", -3), (25, "#ffb300", 0)):
        b.ell(x, 22, 5, 7.5, "#e3f2fd"); b.rect(x - 2, 9 + h, x + 1, 15, "#e3f2fd")
        b.form(lambda px, py, x=x: ((px - x) / 4) ** 2 + ((py - 23) / 6.3) ** 2 <= 1 and py > 19, saft, staerke=1.3)
        b.rect(x - 2, 6 + h, x + 1, 9 + h, "#8d6e63"); b.linie(x - 3, 19, x - 3, 25, "#ffffff")
    b.glanz(16, 1, True)
    I["gruppentrank"] = b
gruppentrank()

# ===== FEDERN (Beleber)
def feder(name, farben):
    b = Bild()
    pts = [(25, 2), (29, 6), (22, 16), (13, 24), (8, 25), (10, 19), (17, 10)]
    b.poly(pts, farben[0])
    b.poly([(25, 2), (27, 4), (21, 13), (14, 20), (16, 13)], farben[1], licht=False)
    for i in range(6): b.linie(13 + i * 2.2, 22 - i * 3, 17 + i * 2.4, 22 - i * 3.2, farben[2])  # Federäste
    b.linie(4, 29, 26, 4, "#fff8e1", 1); b.linie(4, 29, 9, 23, "#bcaaa4")
    b.glanz(24, 5); b.glanz(6, 10, True)
    I[name] = b
feder("beleber", ("#fdd835", "#fff59d", "#f9a825"))
feder("superbeleber", ("#ec407a", "#fff59d", "#7e57c2"))
for (x, y, c) in ((21, 9, "#66bb6a"), (19, 12, "#42a5f5"), (17, 15, "#ffa726"), (15, 18, "#ab47bc")):
    I["superbeleber"].linie(x, y, x + 4, y - 1, c, 2)
I["superbeleber"].glanz(28, 14, True)

# ===== SÜSSES
def bonbon(name, farbe, papier, streifen=False):
    b = Bild()
    b.poly([(0, 8), (8, 13), (8, 19), (0, 24), (2, 16)], papier); b.poly([(32, 8), (24, 13), (24, 19), (32, 24), (30, 16)], papier)
    for y in (11, 16, 21): b.linie(1, y, 6, 16, dunkel(papier, 0.25)); b.linie(30, y, 25, 16, dunkel(papier, 0.25))
    b.ell(16, 16, 10, 8.5, farbe)
    if streifen:
        for x0 in range(4, 30, 5): b.form(lambda x, y, x0=x0: ((x - 16) / 9.5) ** 2 + ((y - 16) / 8) ** 2 <= 1 and x0 <= x - (y - 8) * 0.5 <= x0 + 2, "#ffffff", licht=False)
    b.ell(12, 12, 3, 2, hell(farbe, 0.6), licht=False); b.px(11, 11, "#ffffff"); b.px(12, 11, "#ffffff")
    I[name] = b
bonbon("bonbons", "#ffa726", "#ec407a")
bonbon("megabonbon", "#e53935", "#7e57c2", streifen=True)
I["megabonbon"].glanz(28, 4, True); I["megabonbon"].glanz(4, 28)
def sternenbonbon():
    b = Bild()
    b.rect(15, 18, 17, 31, "#eceff1")
    stern(b, 16, 13, 13, 5.5, "#ffb300")
    stern(b, 16, 13, 8, 3.5, "#fff176", licht=False)
    b.ell(13, 10, 1.5, 1.5, "#ffffff", licht=False)
    b.glanz(28, 3, True); b.glanz(4, 24, True)
    I["sternenbonbon"] = b
sternenbonbon()
def kraftriegel():
    b = Bild()
    b.poly([(2, 18), (21, 6), (30, 14), (11, 26)], "#6d4c41")
    for (x, y) in ((9, 17), (14, 14), (19, 11), (13, 21), (18, 18), (23, 15)): b.rect(x, y, x + 2, y + 1, "#4e342e", licht=False); b.px(x, y, "#8d6e63")
    b.poly([(11, 26), (18, 21.5), (25, 17), (30, 14), (32, 16), (13, 30)], "#e53935")
    b.poly([(13, 25), (27, 16.5), (28.5, 18), (14.5, 27)], "#ffeb3b")
    b.linie(4, 18, 20, 8, "#a1887f"); b.glanz(5, 10, True)
    I["kraftriegel"] = b
kraftriegel()
def kraftpulver():
    b = Bild()
    b.ell(16, 20, 12, 10, "#d7ccc8")                       # Sack
    b.rect(10, 5, 21, 12, "#d7ccc8"); b.rect(8, 10, 23, 12, "#8d6e63")   # Hals + Band
    b.ell(16, 5, 6, 3, "#e53935"); b.px(14, 3, "#ff8a80"); b.px(17, 2, "#ff8a80"); b.px(19, 4, "#ff8a80")  # rotes Pulver oben
    b.poly([(18, 13), (11, 21), (15, 21), (13, 28), (21, 18), (17, 18), (19, 13)], "#ffca28")  # Blitz
    b.linie(7, 16, 7, 24, "#ffffff"); b.glanz(27, 6, True)
    I["kraftpulver"] = b
kraftpulver()

# ===== SPRAYDOSEN
def dose(name, farbe, symbol, gross=False):
    b = Bild()
    x0, x1 = (7, 24) if gross else (9, 22)
    b.form(lambda x, y: x0 <= x <= x1 + 1 and 8 <= y <= 31, farbe, staerke=1.2)
    for x in range(x0, x1 + 1):  # Zylinder: links hell, rechts dunkel
        t = (x - x0) / (x1 - x0)
        if t < 0.2: [b.px(x, y, hell(farbe, 0.35)) for y in range(8, 31)]
        elif t > 0.8: [b.px(x, y, dunkel(farbe, 0.3)) for y in range(8, 31)]
    b.rect(x0 + 1, 4, x1 - 1, 7, "#9e9e9e"); b.rect(13, 0, 18, 3, "#616161"); b.px(19, 1, "#424242"); b.px(20, 1, "#424242")
    b.rect(x0, 13, x1, 22, "#fafafa", licht=False); b.linie(x0, 13, x1, 13, "#e0e0e0"); b.linie(x0, 22, x1, 22, "#bdbdbd")
    if symbol == "schild": b.poly([(11, 14.5), (21, 14.5), (21, 18), (16, 22), (11, 18)], farbe)
    else: herz(b, 16, 16.5, farbe)
    b.linie(x0 + 1, 9, x0 + 1, 29, "#ffffff")
    if gross: b.glanz(28, 3, True); b.glanz(3, 26, True)
    I[name] = b
dose("schreck", "#43a047", "schild"); dose("locke", "#ec407a", "herz")
dose("superschreck", "#1b5e20", "schild", True); dose("superlocke", "#ad1457", "herz", True)

# ===== KAMPF-SACHEN
def schutzschild():
    b = Bild()
    b.poly([(3, 2), (29, 2), (29, 15), (16, 30), (3, 15)], "#cfd8dc")
    b.poly([(6, 5), (26, 5), (26, 15), (16, 26.5), (6, 15)], "#1e88e5")
    b.poly([(16, 5), (26, 5), (26, 15), (16, 26.5)], "#1565c0", licht=False)
    b.rect(14, 8, 17, 21, "#eceff1"); b.rect(10, 11, 21, 14, "#eceff1")
    b.linie(5, 4, 5, 13, "#ffffff"); b.glanz(27, 1, True)
    I["schutzschild"] = b
schutzschild()
def zielbrille():
    b = Bild()
    b.rect(0, 13, 31, 16, "#6d4c41")
    for cx in (9, 23):
        b.ell(cx, 17, 7.5, 6.5, "#ff7043"); b.ell(cx, 17, 5.5, 4.5, "#80deea")
        b.linie(cx - 3, 15, cx - 1, 14, "#ffffff"); b.px(cx - 4, 17, "#e0f7fa")
    b.rect(14, 15, 17, 18, "#ff7043")
    b.ell(23, 18, 2, 2, "#e53935", licht=False); b.ell(23, 18, 0.9, 0.9, "#ffffff", licht=False)  # Zielpunkt
    I["zielbrille"] = b
zielbrille()
def rauchbombe():
    b = Bild()
    b.ell(14, 19, 11, 11, "#37474f", staerke=1.3)
    b.ell(10, 15, 3.5, 3, "#78909c", licht=False); b.px(9, 14, "#ffffff"); b.px(10, 14, "#ffffff")
    b.rect(17, 6, 22, 9, "#90a4ae"); b.linie(22, 6, 26, 2, "#8d6e63", 2)
    stern(b, 28, 2, 3.5, 1.4, "#ffeb3b", licht=False); b.px(28, 2, "#ff7043")
    for (x, y, r) in ((4, 4, 2.5), (8, 2, 1.8)): b.ell(x, y, r, r, "#cfd8dc")  # Rauch
    I["rauchbombe"] = b
rauchbombe()

p = "/Users/nio/dev/test/monsterspiel/index.html"
t = open(p, encoding="utf-8").read()
a = t.index("// Pixel-Bilder der Items"); e = t.index("const _itemSpeicher = {};")
js = "// Pixel-Bilder der Items (32 x 32 mit Licht und Schatten, erzeugt von werkzeuge/item_bilder.py).\n// Die dunkle Umrandung malt das Spiel automatisch um jedes Bild herum.\nconst ITEM_BILDER = {\n"
reihenfolge = ["kugeln", "superkugeln", "meisterkugeln", "traenke", "supertraenke", "vollheiler", "beleber", "bonbons", "kraftriegel", "schreck", "locke",
  "nachtkristall", "tauchkristall", "heilkristall", "beerensaft", "gruppentrank", "superbeleber", "schutzschild", "zielbrille", "rauchbombe", "megabonbon", "sternenbonbon", "kraftpulver", "superschreck", "superlocke"]
for k in reihenfolge:
    b = I[k]; assert len(b.f) <= len(ZEICHEN), k
    js += "  %s: { f: %s, bild: %s },\n" % (k, json.dumps(b.f), json.dumps(b.zeilen()))
js += "};\n"
t = t[:a] + js + t[e:]
open(p, "w", encoding="utf-8").write(t)
print("ok", len(I), "max Farben", max(len(b.f) for b in I.values()))
