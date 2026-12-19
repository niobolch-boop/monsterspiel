# Item-Bilder 16 x 16 (alle Items). Aufruf: python3 werkzeuge/item_bilder.py  → ersetzt ITEM_BILDER in index.html
# Zeichen: "." leer, k = Umrandung (wird im Spiel automatisch ergänzt, darf aber auch gemalt werden), w = weiß (Glanz), sonst Farben aus f
import json, re, math
class B:
    def __init__(s): s.p = [["."] * 16 for _ in range(16)]
    def px(s, x, y, c):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < 16 and 0 <= y < 16: s.p[y][x] = c
    def rect(s, x0, y0, x1, y1, c):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1): s.px(x, y, c)
    def ell(s, cx, cy, rx, ry, c):
        for y in range(16):
            for x in range(16):
                if ((x + .5 - cx) / rx) ** 2 + ((y + .5 - cy) / ry) ** 2 <= 1: s.p[y][x] = c
    def poly(s, pts, c):  # gefülltes Vieleck
        for y in range(16):
            for x in range(16):
                px, py, inn = x + .5, y + .5, False
                for i in range(len(pts)):
                    (x1, y1), (x2, y2) = pts[i], pts[i - 1]
                    if (y1 > py) != (y2 > py) and px < (x2 - x1) * (py - y1) / (y2 - y1) + x1: inn = not inn
                if inn: s.p[y][x] = c
    def linie(s, x0, y0, x1, y1, c):
        n = max(abs(x1 - x0), abs(y1 - y0), 1)
        for i in range(n + 1): s.px(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, c)
    def zeilen(s): return ["".join(r) for r in s.p]

I = {}
def kristall(name, hell, mittel, dunkel, extra=None):
    b = B()
    b.poly([(4, 1), (12, 1), (15, 5), (8, 15), (1, 5)], "m")        # Edelstein-Form
    b.poly([(4, 1), (12, 1), (15, 5), (1, 5)], "l")                  # obere Fläche heller
    b.poly([(8, 15), (1, 5), (5, 5)], "l"); b.poly([(8, 15), (11, 5), (15, 5)], "d")  # Facetten
    b.linie(1, 5, 15, 5, "d"); b.linie(5, 5, 8, 14, "m"); b.linie(11, 5, 8, 14, "m")
    b.linie(5, 1, 3, 4, "w"); b.px(6, 2, "w"); b.px(12, 7, "w")
    f = {"l": hell, "m": mittel, "d": dunkel}
    if extra: extra(b, f)
    I[name] = (f, b)
kristall("kugeln", "#b2ebf2", "#26c6da", "#00838f")
kristall("superkugeln", "#c8e6c9", "#66bb6a", "#1b5e20", lambda b, f: (b.ell(8, 8, 2.2, 2.2, "r"), f.update(r="#fff176")))
kristall("meisterkugeln", "#fff59d", "#ffca28", "#e65100", lambda b, f: (b.poly([(5, 3), (6, 1), (8, 3), (10, 1), (11, 3), (11, 4), (5, 4)], "c"), f.update(c="#e53935")))
kristall("nachtkristall", "#9fa8da", "#3949ab", "#1a237e", lambda b, f: (b.ell(8, 8, 2.5, 2.5, "y"), b.ell(9, 7.5, 2, 2, "m"), b.px(11, 10, "y"), f.update(y="#fff59d")))
kristall("tauchkristall", "#e1f5fe", "#29b6f6", "#01579b", lambda b, f: ([b.px(x, 8 + round(math.sin(x / 1.6)), "w") for x in range(3, 13)], b.px(6, 11, "w"), b.px(9, 12, "w")))
kristall("heilkristall", "#fce4ec", "#f06292", "#ad1457", lambda b, f: (b.rect(7, 6, 8, 11, "w"), b.rect(5, 8, 10, 9, "w")))

def flasche(name, saft, saftHell, extra=None):
    b = B()
    b.rect(6, 0, 9, 2, "c"); b.rect(6, 0, 9, 0, "C")                 # Korken
    b.rect(6, 3, 9, 5, "g")                                           # Flaschenhals (Glas)
    b.ell(8, 10.5, 6, 5.5, "g")                                       # Bauch
    b.ell(8, 11.5, 5, 4, "s"); b.rect(3, 9, 13, 9, "S")               # Saft mit Oberfläche
    b.px(5, 12, "S"); b.px(10, 13, "S"); b.px(7, 14, "S")
    b.linie(4, 8, 4, 11, "w"); b.px(5, 7, "w"); b.px(7, 3, "w")
    f = {"c": "#8d6e63", "C": "#bcaaa4", "g": "#e3f2fd", "s": saft, "S": saftHell}
    if extra: extra(b, f)
    I[name] = (f, b)
flasche("traenke", "#ec407a", "#f8bbd0", lambda b, f: (b.rect(7, 10, 9, 12, "w"), b.rect(6, 11, 10, 11, "w")))
flasche("supertraenke", "#1e88e5", "#90caf9", lambda b, f: (b.rect(7, 10, 9, 12, "w"), b.rect(6, 11, 10, 11, "w"), b.px(12, 11, "w")))
flasche("vollheiler", "#ffb300", "#fff59d", lambda b, f: (b.poly([(8, 9), (9, 11), (11, 11), (9.5, 12.5), (10, 14.5), (8, 13.2), (6, 14.5), (6.5, 12.5), (5, 11), (7, 11)], "w")))
def saft(b, f):  # kleines Glas mit Beere statt Flasche
    b.p = [["."] * 16 for _ in range(16)]
    b.rect(3, 4, 12, 15, "g"); b.rect(4, 7, 11, 14, "s"); b.rect(4, 7, 11, 7, "S")
    b.rect(2, 3, 13, 4, "g"); b.linie(4, 5, 4, 13, "w")
    b.ell(10, 3, 2.2, 2.2, "b"); b.px(9, 2, "w"); b.px(11, 0, "B"); b.px(12, 0, "B")
    b.linie(9, 1, 13, 9, "r")
    f.update(b="#8e24aa", B="#43a047", r="#e53935")
flasche("beerensaft", "#7b1fa2", "#ce93d8", saft)
def gruppe(b, f):  # drei kleine Flaschen
    b.p = [["."] * 16 for _ in range(16)]
    for (x, s) in ((3, "s"), (8, "t"), (13, "u")):
        b.rect(x - 1, 2 + (x == 8) * -1, x, 4, "c"); b.ell(x - 0.5 + 0.5, 10, 3, 5, "g"); b.ell(x, 11, 2.3, 3.6, s); b.px(x - 1, 8, "w")
    f.update(t="#42a5f5", u="#ffca28")
flasche("gruppentrank", "#ec407a", "#f8bbd0", gruppe)

def feder(name, farben):
    b = B()
    b.linie(3, 14, 12, 2, "s")
    b.poly([(12, 1), (14, 3), (9, 11), (5, 13), (6, 9)], "a")
    b.poly([(12, 1), (13, 2), (9, 9), (7, 11), (8, 7)], "b")
    for i in range(4): b.linie(7 + i, 10 - i * 2, 9 + i, 11 - i * 2, "c")
    b.linie(3, 14, 12, 2, "s"); b.px(12, 3, "w")
    I[name] = ({"a": farben[0], "b": farben[1], "c": farben[2], "s": "#fff8e1"}, b)
feder("beleber", ("#fdd835", "#fff59d", "#f9a825"))
def regenbogenfeder():
    feder("superbeleber", ("#ec407a", "#fff59d", "#42a5f5"))
    f, b = I["superbeleber"]
    for (x, y, c) in ((10, 4, "d"), (9, 6, "e"), (8, 8, "g"), (7, 10, "d")): b.px(x, y, c); b.px(x + 1, y, c)
    f.update(d="#66bb6a", e="#ab47bc", g="#ffa726")
    for (x, y) in ((2, 3), (14, 9), (4, 9)): b.px(x, y, "w")
regenbogenfeder()

def bonbon(name, a, b_, streifen=False, gross=False):
    b = B()
    r = 4.5 if gross else 3.6
    b.poly([(0, 4), (4, 7), (4, 9), (0, 12), (1, 8)], "p"); b.poly([(16, 4), (12, 7), (12, 9), (16, 12), (15, 8)], "p")
    b.ell(8, 8, r + 0.6, r, "c")
    if streifen:
        for x in range(3, 14, 3): b.linie(x, 4, x + 2, 12, "d")
        b.ell(8, 8, r + 0.6, r, ".") if False else None
    b.px(6, 6, "w"); b.px(7, 6, "w"); b.px(6, 7, "w")
    b.px(1, 6, "P"); b.px(14, 6, "P")
    f = {"p": a, "P": "#ffffff", "c": b_, "d": "#ffffff"}
    I[name] = (f, b)
bonbon("bonbons", "#ec407a", "#ffb74d")
bonbon("megabonbon", "#7e57c2", "#e53935", streifen=True, gross=True)
f, b = I["megabonbon"]
for y in range(16):
    for x in range(16):
        if b.p[y][x] == "d" and not (abs(x + .5 - 8) / 5.1) ** 2 + ((y + .5 - 8) / 4.5) ** 2 <= 1: b.p[y][x] = "."
def stern():
    b = B()
    b.rect(7, 9, 8, 15, "s")
    pts = [(8 + (6.5 if i % 2 == 0 else 2.8) * math.cos(math.radians(-90 + i * 36)), 6.5 + (6.5 if i % 2 == 0 else 2.8) * math.sin(math.radians(-90 + i * 36))) for i in range(10)]
    b.poly(pts, "a")
    pts2 = [(8 + (4 if i % 2 == 0 else 1.8) * math.cos(math.radians(-90 + i * 36)), 6.5 + (4 if i % 2 == 0 else 1.8) * math.sin(math.radians(-90 + i * 36))) for i in range(10)]
    b.poly(pts2, "b")
    b.px(6, 4, "w"); b.px(7, 3, "w"); b.px(13, 1, "w"); b.px(2, 11, "w")
    I["sternenbonbon"] = ({"a": "#ffb300", "b": "#fff176", "s": "#eceff1"}, b)
stern()

def riegel():
    b = B()
    b.poly([(1, 9), (11, 3), (15, 7), (5, 13)], "c")       # Schokolade
    for (x, y) in ((5, 8), (8, 6), (7, 10), (10, 8)): b.px(x, y, "d")
    b.poly([(5, 13), (9, 10.6), (13, 7.8), (15, 7), (16, 8), (6, 15)], "p")  # Papier (unten)
    b.poly([(6, 12), (12, 8.5), (13, 9.5), (7, 13)], "r")
    b.px(2, 9, "w"); b.px(4, 8, "w"); b.px(10, 4, "w")
    I["kraftriegel"] = ({"c": "#6d4c41", "d": "#4e342e", "p": "#e53935", "r": "#ffeb3b"}, b)
riegel()
def pulver():
    b = B()
    b.ell(8, 10, 6.5, 5.5, "s"); b.rect(5, 3, 11, 6, "s"); b.rect(4, 5, 12, 6, "b")
    b.ell(8, 3, 3.5, 1.6, "r"); b.px(7, 2, "R"); b.px(9, 1, "R")
    b.poly([(9, 7), (6, 11), (8, 11), (7, 14), (11, 9), (9, 9), (10, 7)], "y")
    b.px(4, 9, "w"); b.px(4, 10, "w")
    I["kraftpulver"] = ({"s": "#d7ccc8", "b": "#8d6e63", "r": "#e53935", "R": "#ff8a80", "y": "#ffca28"}, b)
pulver()

def dose(name, farbe, hell, symbol, gross=False):
    b = B()
    x0, x1 = (3, 12) if gross else (4, 11)
    b.rect(x0, 4, x1, 15, "s"); b.rect(x0, 4, x0 + 1, 15, "S")      # Dose mit Glanzkante
    b.rect(x0 + 1, 2, x1 - 1, 3, "n"); b.rect(6, 0, 9, 1, "N"); b.px(10, 0, "N"); b.px(12, 0, "w") if gross else None
    b.rect(x0, 7, x1, 11, "e")                                        # Etikett
    if symbol == "schild":
        b.rect(6, 8, 10, 9, "z"); b.rect(7, 10, 9, 10, "z"); b.px(8, 11, "z"); b.px(7, 8, "e"); b.px(7, 9, "e")  # Schild mit Glanz
    else:
        for (x, y) in ((6, 8), (7, 8), (9, 8), (10, 8)): b.px(x, y, "z")
        b.rect(6, 9, 10, 9, "z"); b.rect(7, 10, 9, 10, "z"); b.px(8, 11, "z")  # Herz
    if gross: b.px(14, 2, "w"); b.px(13, 1, "w"); b.px(15, 1, "w"); b.px(14, 0, "w")
    I[name] = ({"s": farbe, "S": hell, "n": "#9e9e9e", "N": "#616161", "e": "#fafafa", "z": farbe}, b)
dose("schreck", "#43a047", "#a5d6a7", "schild")
dose("locke", "#ec407a", "#f8bbd0", "herz")
dose("superschreck", "#1b5e20", "#66bb6a", "schild", True)
dose("superlocke", "#ad1457", "#f06292", "herz", True)

def schild():
    b = B()
    b.poly([(2, 1), (14, 1), (14, 8), (8, 15), (2, 8)], "r")
    b.poly([(3.5, 2.5), (12.5, 2.5), (12.5, 8), (8, 13.5), (3.5, 8)], "a")
    b.poly([(8, 2.5), (12.5, 2.5), (12.5, 8), (8, 13.5)], "b")
    b.rect(7, 4, 8, 11, "r"); b.rect(5, 6, 10, 7, "r")
    b.px(4, 3, "w"); b.px(4, 4, "w")
    I["schutzschild"] = ({"r": "#cfd8dc", "a": "#1e88e5", "b": "#1565c0"}, b)
schild()
def brille():
    b = B()
    b.rect(0, 6, 15, 7, "b")                                          # Band
    for cx in (4.5, 11.5): b.ell(cx, 8, 3.8, 3.3, "r"); b.ell(cx, 8, 2.7, 2.2, "g")
    b.rect(7, 7, 8, 8, "r")
    b.px(3, 7, "w"); b.px(10, 7, "w"); b.px(4, 6, "w")
    b.ell(11.5, 8.5, 0.9, 0.9, "x"); b.linie(11, 9, 12, 9, "x")
    I["zielbrille"] = ({"b": "#6d4c41", "r": "#ff7043", "g": "#80deea", "x": "#e53935"}, b)
brille()
def bombe():
    b = B()
    b.ell(7, 10, 5.5, 5.5, "a"); b.ell(6, 9, 3, 3, "b")
    b.rect(9, 3, 11, 5, "c"); b.linie(11, 3, 13, 1, "s")
    b.px(14, 0, "y"); b.px(13, 0, "o"); b.px(15, 1, "o"); b.px(14, 1, "y")
    b.px(4, 7, "w"); b.px(5, 6, "w")
    I["rauchbombe"] = ({"a": "#37474f", "b": "#546e7a", "c": "#90a4ae", "s": "#8d6e63", "y": "#ffeb3b", "o": "#ff7043"}, b)
bombe()

p = "/Users/nio/dev/test/monsterspiel/index.html"
t = open(p, encoding="utf-8").read()
a = t.index("// Pixel-Bilder der Items"); e = t.index("const _itemSpeicher = {};")
js = "// Pixel-Bilder der Items (16 x 16, erzeugt von werkzeuge/item_bilder.py): w = weiß, die anderen Buchstaben stehen in \"f\".\n// Die dunkle Umrandung (k) malt das Spiel automatisch um jedes Bild herum.\nconst ITEM_BILDER = {\n"
for k, (f, b) in I.items():
    js += "  %s: { f: %s, bild: %s },\n" % (k, json.dumps(f), json.dumps(b.zeilen()))
js += "};\n"
t = t[:a] + js + t[e:]
open(p, "w", encoding="utf-8").write(t)
print("ok", len(I))
