# Ei-Monster (315–319): nur aus legendären und mythischen Eiern. 32 x 32 Pixel.
import json, re, math
_q = open("/Users/nio/dev/test/monsterspiel/werkzeuge/riesen2.py", encoding="utf-8").read()
exec(_q[:_q.index("R = {}")])

def auge(b, x, y, gross=False):
    if gross: b.rect(x, y, x + 2, y + 2, "e"); b.px(x, y, "w"); b.px(x + 1, y, "w"); b.px(x, y + 1, "w")
    else: b.auge(x, y)

B = {}
# 315 Glutgreif (Feuer, legendär): Adlerkopf, Löwenkörper, Flammenflügel
b = Bild()
b.ell(17, 20, 9, 6, "a"); b.ell(17, 18, 8, 3, "c")        # Löwenkörper
b.drei((14, 17), (19, 1), (27, 15), "h"); b.drei((16, 16), (21, 4), (26, 15), "f"); b.drei((18, 15), (22, 7), (25, 15), "g"); b.drei((20, 16), (29, 3), (28, 16), "h"); b.drei((22, 16), (28, 7), (27, 16), "g")  # Flammenflügel auf dem Rücken
b.rect(10, 24, 12, 29, "a"); b.rect(21, 24, 23, 29, "a"); b.rect(14, 25, 16, 29, "b"); b.rect(9, 29, 13, 30, "d"); b.rect(20, 29, 24, 30, "d")
b.linie(26, 20, 30, 14, "a", 2); b.drei((28, 10), (31, 15), (27, 15), "g")   # Schwanz mit Flamme
b.ell(10, 11, 5, 5, "i"); b.ell(10, 8, 4, 2, "j")          # Adlerkopf (weiß/gold)
b.drei((3, 11), (7, 9), (7, 14), "k"); b.drei((3, 11), (6, 12), (3, 13), "d")  # Schnabel
b.drei((10, 5), (14, 1), (14, 7), "g"); b.drei((7, 6), (9, 1), (11, 6), "h")    # Federkrone
auge(b, 9, 10, True); b.linie(12, 15, 15, 17, "c")
B[315] = ("Glutgreif – LEGENDÄR aus dem Ei: Greif mit Flammenflügeln", {"a": "#d84315", "b": "#8d2a0b", "c": "#ffab40", "d": "#3e2723", "f": "#ff6d00", "g": "#ffd600", "h": "#ff3d00", "i": "#fff8e1", "j": "#ffca28", "k": "#ffb300"}, b)

# 316 Flutleviathan (Wasser, legendär): Seeschlange in Wellen-Schlingen
b = Bild()
b.ell(16, 26, 14, 4, "f"); b.ell(16, 27, 12, 3, "g")                  # Welle unten
for (cx, cy, r) in ((24, 21, 5), (8, 22, 4.5)): b.ell(cx, cy, r, r, "a"); b.ell(cx, cy, r - 2, r - 2, "c"); b.ell(cx, cy + 2, r - 2, r - 2.5, "f")  # Körperschlingen
b.linie(12, 24, 20, 22, "a", 4)
b.linie(8, 19, 12, 8, "a", 5); b.linie(9, 20, 12, 9, "c", 1)          # Hals
b.ell(15, 7, 7, 5, "a"); b.ell(19, 9, 4, 3, "c")                       # Kopf
b.drei((8, 4), (4, 0), (12, 3), "b"); b.drei((11, 3), (10, -1), (15, 3), "b"); b.drei((14, 3), (17, 0), (17, 3), "b")  # Flossen-Kamm
for x in (24, 27): b.drei((x - 2, 17), (x + 2, 17), (x, 12), "b")      # Rückenflossen
b.rect(18, 11, 22, 11, "d"); b.px(21, 10, "w")                          # Maul + Zahn
auge(b, 15, 5, True)
B[316] = ("Flutleviathan – LEGENDÄR aus dem Ei: Seeschlange", {"a": "#1565c0", "b": "#00bfa5", "c": "#90caf9", "d": "#0d1b3e", "f": "#4fc3f7", "g": "#e1f5fe"}, b)

# 317 Donnerhirsch (Elektro, legendär): Hirsch mit Blitz-Geweih
b = Bild()
b.ell(17, 20, 9, 5, "a"); b.ell(17, 22, 7, 3, "c")                    # Körper
for x in (10, 14, 20, 24): b.rect(x, 23, x + 1, 30, "a"); b.rect(x, 30, x + 1, 31, "d")
b.linie(10, 18, 8, 11, "a", 4)                                          # Hals
b.ell(8, 10, 4, 3, "a"); b.ell(5, 11, 2.5, 2, "c"); b.px(3, 11, "d")    # Kopf + Schnauze
for s in (-1, 1):                                                       # Blitz-Geweih
    x = 8 + s * 1
    b.linie(x, 7, x + s * 3, 3, "f", 2); b.linie(x + s * 3, 3, x + s * 2, 1, "f"); b.linie(x + s * 3, 3, x + s * 6, 2, "f"); b.linie(x + s * 6, 2, x + s * 6, 0, "g")
b.linie(26, 17, 30, 14, "f", 2)                                         # Blitz-Schwanz
b.linie(15, 16, 18, 20, "g"); b.linie(18, 20, 16, 21, "g"); b.linie(16, 21, 19, 25, "g")  # Blitz-Muster
auge(b, 8, 9)
B[317] = ("Donnerhirsch – LEGENDÄR aus dem Ei: Hirsch mit Blitz-Geweih", {"a": "#5c6bc0", "c": "#c5cae9", "d": "#1a237e", "f": "#ffeb3b", "g": "#fff59d"}, b)

# 318 Ovumion (Psycho, mythisch): schwebendes Wesen, das noch halb in seiner Sternen-Eierschale steckt
b = Bild()
b.ell(16, 15, 11, 13, "a"); b.ell(16, 13, 9, 10, "c")                 # leuchtender Körper (Ei-Form)
b.ell(13, 9, 3, 4, "g")                                                 # Glanz
for i in range(7): x = 5 + i * 3.5; b.drei((x, 19), (x + 3.5, 19), (x + 1.75, 15 + (i % 2) * 2), "f")  # Zackenrand der Schale
b.ell(16, 24, 11, 6, "f"); b.ell(16, 26, 9, 3, "h")                    # untere Schale
for (x, y) in ((9, 23), (20, 25), (14, 27), (23, 22)): b.px(x, y, "s")  # Sterne auf der Schale
b.drei((6, 0), (10, 5), (5, 6), "f"); b.drei((26, 0), (22, 5), (27, 6), "f")  # Schalenstücke schweben oben
auge(b, 11, 11, True); auge(b, 18, 11, True)
b.rect(14, 15, 17, 15, "d")
b.ell(16, 4, 1.5, 1.5, "s")                                             # drittes Auge (Stern)
B[318] = ("Ovumion – MYTHISCH aus dem Ei: Wesen in einer Sternen-Eierschale", {"a": "#7b1fa2", "c": "#ce93d8", "d": "#4a148c", "f": "#fff3e0", "g": "#f3e5f5", "h": "#ffe0b2", "s": "#ffd600"}, b)

# 319 Sternwal (Licht, mythisch): Wal aus Sternenhimmel
b = Bild()
b.ell(15, 17, 13, 8, "a"); b.ell(14, 21, 11, 4, "c")                  # Körper + heller Bauch
b.drei((25, 14), (31, 8), (31, 16), "a"); b.drei((26, 17), (31, 22), (31, 15), "a")  # Schwanzflosse
b.drei((12, 22), (18, 22), (13, 28), "b")                               # Brustflosse
for (x, y) in ((8, 13), (14, 11), (19, 13), (22, 16), (11, 16), (17, 15), (25, 12)): b.px(x, y, "s")
for (x, y) in ((16, 12), (21, 11)): b.px(x - 1, y, "g"); b.px(x + 1, y, "g"); b.px(x, y - 1, "g"); b.px(x, y + 1, "g"); b.px(x, y, "s")
b.linie(4, 21, 12, 22, "d")                                             # Maul
b.linie(10, 9, 9, 4, "g", 1); b.linie(10, 9, 12, 3, "g"); b.linie(10, 9, 7, 5, "g"); b.px(9, 3, "s"); b.px(12, 2, "s"); b.px(6, 4, "s")  # Sternen-Fontäne
auge(b, 6, 16, True)
B[319] = ("Sternwal – MYTHISCH aus dem Ei: Wal aus Sternenhimmel", {"a": "#283593", "b": "#1a237e", "c": "#9fa8da", "d": "#0d1137", "g": "#fff59d", "s": "#ffffff"}, b)

# ======================= Weitere Ei-Monster (320–334) =======================
# 320 Frostlöwe (Eis, legendär): Löwe mit Eiszapfen-Mähne
b = Bild()
b.ell(19, 21, 9, 5, "a"); b.ell(19, 23, 7, 3, "b")
for x in (12, 16, 22, 26): b.rect(x, 24, x + 2, 30, "a"); b.rect(x, 30, x + 2, 31, "d")
b.linie(27, 19, 31, 13, "a", 2); b.drei((29, 9), (31, 14), (27, 13), "c"); b.px(30, 10, "f")
for i in range(10):
    w = math.radians(i * 36); b.drei((9 + 4 * math.cos(w - 0.4), 13 + 4 * math.sin(w - 0.4)), (9 + 4 * math.cos(w + 0.4), 13 + 4 * math.sin(w + 0.4)), (9 + 9 * math.cos(w), 13 + 8 * math.sin(w)), "c")
b.ell(9, 13, 5.5, 5.5, "a"); b.ell(8, 16, 3, 2, "b"); b.px(6, 15, "d"); b.px(7, 15, "d")
auge(b, 6, 11); auge(b, 10, 11); b.px(8, 18, "d")
B[320] = ("Frostlöwe – LEGENDÄR aus dem Ei: Löwe mit Eiszapfen-Mähne", {"a": "#b3e5fc", "b": "#e1f5fe", "c": "#29b6f6", "d": "#01579b", "f": "#ffffff"}, b)

# 321 Waldschildus (Pflanze, legendär): Riesenschildkröte mit Baum auf dem Panzer
b = Bild()
for x in (8, 14, 20, 25): b.rect(x, 24, x + 3, 29, "h"); b.rect(x, 29, x + 3, 30, "d")
b.ell(17, 21, 12, 7, "a"); b.ell(17, 22, 11, 5, "b")
for (x, y) in ((11, 19), (17, 18), (23, 19), (14, 23), (20, 23)): b.ell(x, y, 2.3, 1.8, "a"); b.px(x, y - 1, "g")
b.ell(4, 21, 4, 3.5, "h"); auge(b, 2, 20); b.px(1, 23, "d")
b.rect(16, 7, 18, 15, "t"); b.linie(17, 10, 13, 7, "t"); b.linie(17, 9, 21, 6, "t")
b.ell(17, 5, 9, 4.5, "g"); b.ell(14, 4, 4, 2.5, "l"); b.ell(21, 6, 3, 2, "l"); b.px(11, 6, "r"); b.px(22, 3, "r"); b.px(17, 7, "r")
B[321] = ("Waldschildus – LEGENDÄR aus dem Ei: Schildkröte mit Baum", {"a": "#2e7d32", "b": "#558b2f", "d": "#1b3a1b", "g": "#43a047", "h": "#8d6e63", "l": "#81c784", "r": "#e53935", "t": "#5d4037"}, b)

# 322 Kristallon (Gestein, legendär): Golem aus Kristallen
b = Bild()
b.drei((6, 30), (12, 30), (9, 21), "a"); b.drei((20, 30), (26, 30), (23, 21), "a")
b.drei((7, 22), (25, 22), (16, 8), "b"); b.drei((10, 22), (22, 22), (16, 12), "a")
b.drei((1, 22), (7, 12), (9, 18), "c"); b.drei((31, 22), (25, 12), (23, 18), "c")
b.drei((11, 9), (21, 9), (16, 0), "c"); b.drei((13, 9), (19, 9), (16, 3), "f")
b.rect(11, 9, 21, 13, "b"); auge(b, 12, 10); auge(b, 18, 10)
b.linie(16, 14, 16, 20, "f"); b.linie(12, 18, 20, 18, "f")
B[322] = ("Kristallon – LEGENDÄR aus dem Ei: Golem aus Kristallen", {"a": "#7e57c2", "b": "#4527a0", "c": "#80deea", "f": "#e0f7fa"}, b)

# 323 Nachtmähne (Geist, legendär): Geisterpferd mit Flammenmähne
b = Bild()
b.ell(18, 18, 9, 5, "a"); b.ell(18, 20, 7, 3, "b")
for x in (11, 15, 21, 25): b.rect(x, 21, x + 1, 27, "a"); b.rect(x, 27, x + 1, 29, "g")
b.linie(11, 15, 7, 7, "a", 4); b.ell(5, 6, 4, 3, "a"); b.ell(2, 7, 2, 1.5, "b")
for (x, y) in ((8, 2), (10, 5), (12, 8), (13, 11)): b.drei((x - 2, y + 3), (x + 3, y + 3), (x + 2, y - 2), "m")
b.drei((26, 15), (31, 10), (30, 20), "m"); b.drei((27, 16), (31, 14), (29, 19), "g")
b.px(4, 2, "a"); b.px(4, 3, "a"); auge(b, 4, 5)
B[323] = ("Nachtmähne – LEGENDÄR aus dem Ei: Geisterpferd", {"a": "#37474f", "b": "#607d8b", "g": "#b388ff", "m": "#7c4dff"}, b)

# 324 Toxikobra (Gift, legendär): Kobra mit großem Schild
b = Bild()
b.ell(16, 27, 11, 4, "a"); b.ell(16, 27, 8, 2, "b")
b.linie(16, 24, 16, 13, "a", 5)
b.ell(16, 10, 8, 7, "a"); b.ell(16, 11, 5, 5, "c")
for (x, y) in ((11, 7), (21, 7), (16, 14)): b.ell(x, y, 1.5, 1.5, "g")
b.ell(16, 5, 4, 3.5, "a"); auge(b, 13, 4); auge(b, 18, 4); b.px(15, 8, "w"); b.px(17, 8, "w")
b.linie(16, 8, 16, 10, "r"); b.px(15, 11, "r"); b.px(17, 11, "r")
for y in (18, 21): b.rect(14, y, 18, y, "g")
B[324] = ("Toxikobra – LEGENDÄR aus dem Ei: Giftkobra", {"a": "#6a1b9a", "b": "#9c27b0", "c": "#ce93d8", "g": "#76ff03", "r": "#ff1744"}, b)

# 325 Chronofalter (Psycho, mythisch): Schmetterling mit Uhren-Flügeln
b = Bild()
for (x, y, rx, ry) in ((8, 10, 7, 7), (24, 10, 7, 7), (9, 22, 5.5, 5), (23, 22, 5.5, 5)): b.ell(x, y, rx, ry, "a"); b.ell(x, y, rx - 1.5, ry - 1.5, "c")
for (x, y) in ((8, 10), (24, 10)):
    b.ell(x, y, 3.5, 3.5, "f"); b.linie(x, y, x, y - 3, "d"); b.linie(x, y, x + 2, y, "d")
    for w in range(0, 360, 90): b.px(round(x + 3 * math.cos(math.radians(w))), round(y + 3 * math.sin(math.radians(w))), "d")
for (x, y) in ((9, 22), (23, 22)): b.ell(x, y, 2, 2, "g")
b.rect(15, 6, 17, 27, "d"); b.ell(16, 6, 2.5, 2.5, "d"); auge(b, 15, 5)
b.linie(15, 3, 12, 0, "d"); b.linie(17, 3, 20, 0, "d"); b.px(12, 0, "g"); b.px(20, 0, "g")
B[325] = ("Chronofalter – MYTHISCH aus dem Ei: Schmetterling mit Uhren-Flügeln", {"a": "#4a148c", "c": "#9575cd", "d": "#1a1033", "f": "#fff8e1", "g": "#ffd740"}, b)

# 326 Lunarion (Licht, mythisch): Mondhase in einer Mondsichel
b = Bild()
b.ell(16, 17, 14, 14, "m"); b.ell(20, 13, 12, 12, ".")
b.ell(10, 24, 1.5, 1.5, "k"); b.ell(6, 15, 1, 1, "k")
b.ell(18, 22, 6, 5, "a"); b.ell(18, 15, 4.5, 4, "a")
b.rect(15, 4, 16, 12, "a"); b.rect(20, 4, 21, 12, "a"); b.rect(15, 6, 15, 10, "p"); b.rect(20, 6, 20, 10, "p")
auge(b, 16, 14); auge(b, 19, 14); b.px(18, 17, "p")
for (x, y) in ((27, 5), (29, 12), (25, 26), (5, 4)): b.px(x, y, "s"); b.px(x - 1, y, "s"); b.px(x + 1, y, "s"); b.px(x, y - 1, "s"); b.px(x, y + 1, "s")
B[326] = ("Lunarion – MYTHISCH aus dem Ei: Mondhase in der Mondsichel", {"a": "#fafafa", "k": "#fbc02d", "m": "#ffee58", "p": "#f48fb1", "s": "#fff59d"}, b)

# 327 Urdrache (Drache, mythisch): uralter Drache mit Gold
b = Bild()
b.drei((10, 14), (2, 2), (16, 10), "f"); b.drei((22, 14), (31, 2), (16, 10), "f"); b.drei((10, 14), (4, 5), (14, 11), "c"); b.drei((22, 14), (28, 5), (18, 11), "c")
b.ell(16, 21, 8, 7, "a"); b.ell(16, 23, 5, 5, "g")
for y in (20, 23, 26): b.rect(13, y, 19, y, "k")
b.rect(10, 26, 13, 30, "a"); b.rect(19, 26, 22, 30, "a"); b.rect(9, 30, 13, 31, "d"); b.rect(19, 30, 23, 31, "d")
b.ell(16, 10, 6, 5, "a"); b.ell(16, 13, 4, 2.5, "g")
b.drei((11, 7), (8, 0), (13, 6), "k"); b.drei((21, 7), (24, 0), (19, 6), "k")
auge(b, 12, 8, True); auge(b, 18, 8, True); b.px(15, 13, "d"); b.px(17, 13, "d")
b.linie(24, 24, 30, 28, "a", 2); b.drei((29, 25), (31, 31), (27, 30), "k")
B[327] = ("Urdrache – MYTHISCH aus dem Ei: uralter Drache", {"a": "#00695c", "c": "#26a69a", "d": "#00251a", "f": "#004d40", "g": "#a5d6a7", "k": "#ffca28"}, b)

# 328 Iridia (Flug, mythisch): Regenbogen-Schlange mit Federflügeln
b = Bild()
farbs = "roygbv"
for i in range(26):
    x = 4 + i; y = 18 + 7 * math.sin(i / 4.2); b.ell(x, y, 2.6, 2.6, farbs[(i // 4) % 6])
b.drei((12, 14), (6, 2), (17, 12), "w"); b.drei((14, 14), (12, 3), (19, 12), "c"); b.drei((18, 12), (24, 1), (21, 13), "w"); b.drei((19, 12), (28, 4), (22, 14), "c")
b.ell(4, 17, 4, 3.5, "r"); b.drei((1, 14), (3, 10), (5, 14), "y"); auge(b, 3, 16); b.px(0, 18, "d")
B[328] = ("Iridia – MYTHISCH aus dem Ei: Regenbogen-Schlange mit Flügeln", {"r": "#ef5350", "o": "#ffa726", "y": "#ffee58", "g": "#66bb6a", "b": "#42a5f5", "v": "#ab47bc", "c": "#e1f5fe", "d": "#1a1a24"}, b)

# 329 Schlüpfi (Normal, episch): Küken, das noch in der Eierschale steckt
b = Bild()
b.ell(16, 13, 7, 6, "y"); b.ell(16, 11, 5, 3, "l")
b.drei((14, 14), (18, 14), (16, 17), "o"); auge(b, 12, 11); auge(b, 18, 11)
b.ell(16, 23, 10, 8, "s"); b.ell(16, 24, 8, 6, "t")
for i in range(7): x = 6 + i * 3.3; b.drei((x, 18), (x + 3.3, 18), (x + 1.6, 14.5 + (i % 2) * 1.5), "s")
b.drei((11, 4), (21, 4), (16, 0), "s"); b.rect(11, 4, 21, 5, "s")
b.px(10, 26, "p"); b.px(21, 23, "p"); b.px(15, 28, "p")
B[329] = ("Schlüpfi – EPISCH aus dem Ei: Küken in der Eierschale", {"y": "#ffeb3b", "l": "#fff59d", "o": "#ff9800", "s": "#fff8e1", "t": "#ffecb3", "p": "#ffb74d"}, b)

# 330 Schalenritter (Normal): Küken-Ritter mit Eierschalen-Helm und Schild
b = Bild()
b.ell(15, 19, 8, 8, "y"); b.ell(15, 21, 5, 5, "l")
b.rect(10, 26, 12, 30, "o"); b.rect(18, 26, 20, 30, "o")
b.ell(15, 9, 7, 6, "y"); b.drei((13, 11), (17, 11), (15, 14), "o")
b.ell(15, 6, 8, 4.5, "s"); b.rect(7, 6, 23, 7, "s")
for i in range(6): x = 7 + i * 2.8; b.drei((x, 7), (x + 2.8, 7), (x + 1.4, 9.5), "s")
b.drei((14, 2), (18, 2), (16, -2), "r")
auge(b, 11, 9); auge(b, 17, 9)
b.ell(5, 20, 4.5, 6, "s"); b.ell(5, 20, 3, 4.5, "p"); b.rect(4, 17, 5, 23, "s")
b.rect(25, 8, 26, 22, "m"); b.rect(23, 21, 28, 22, "o"); b.rect(25, 23, 26, 25, "o")
B[330] = ("Schalenritter – EPISCH: Küken-Ritter mit Eierschalen-Rüstung", {"y": "#ffeb3b", "l": "#fff59d", "o": "#ff9800", "s": "#fff8e1", "p": "#ffb74d", "r": "#e53935", "m": "#cfd8dc"}, b)

# 331 Frostküken (Eis, episch): flauschiges Eis-Küken mit Schneeflocke
b = Bild()
b.ell(16, 19, 10, 9, "a"); b.ell(16, 21, 7, 6, "b")
for (x, y) in ((6, 15), (26, 15), (9, 26), (23, 26), (16, 11)): b.ell(x, y, 2, 2, "a")
b.drei((14, 19), (18, 19), (16, 22), "o"); auge(b, 11, 16); auge(b, 19, 16)
b.rect(12, 27, 13, 30, "o"); b.rect(19, 27, 20, 30, "o")
for (x0, y0, x1, y1) in ((16, 3, 16, 10), (12, 6, 20, 6), (13, 4, 19, 9), (19, 4, 13, 9)): b.linie(x0, y0, x1, y1, "c")
B[331] = ("Frostküken – EPISCH aus dem Ei: flauschiges Eis-Küken", {"a": "#b3e5fc", "b": "#e1f5fe", "c": "#0288d1", "o": "#ffb300"}, b)

# 332 Schneefalke (Eis): weißer Falke mit Eisflügeln
b = Bild()
b.drei((14, 14), (0, 4), (4, 20), "c"); b.drei((18, 14), (31, 4), (28, 20), "c"); b.drei((13, 15), (3, 8), (6, 19), "a"); b.drei((19, 15), (29, 8), (26, 19), "a")
b.ell(16, 17, 5, 7, "a"); b.ell(16, 19, 3.5, 5, "b")
b.drei((13, 23), (19, 23), (16, 30), "c")
b.ell(16, 8, 4.5, 4, "a"); b.drei((15, 10), (17, 10), (16, 13), "o"); auge(b, 13, 7); auge(b, 18, 7)
b.rect(13, 24, 14, 26, "o"); b.rect(18, 24, 19, 26, "o")
B[332] = ("Schneefalke – EPISCH: weißer Falke mit Eisflügeln", {"a": "#eceff1", "b": "#ffffff", "c": "#4fc3f7", "o": "#ffb300"}, b)

# 333 Kristallküken (Psycho, episch): lila Küken mit Kristall auf der Stirn
b = Bild()
b.ell(16, 20, 9, 8, "a"); b.ell(16, 22, 6, 5, "b")
b.drei((14, 20), (18, 20), (16, 23), "o"); auge(b, 11, 16); auge(b, 19, 16)
b.drei((13, 12), (19, 12), (16, 5), "c"); b.drei((14, 12), (16, 12), (16, 7), "f")
b.rect(12, 27, 13, 30, "o"); b.rect(19, 27, 20, 30, "o")
b.drei((6, 18), (8, 24), (3, 23), "a"); b.drei((26, 18), (24, 24), (29, 23), "a")
B[333] = ("Kristallküken – EPISCH aus dem Ei: Küken mit Kristall", {"a": "#ba68c8", "b": "#e1bee7", "c": "#00e5ff", "f": "#e0f7fa", "o": "#ffb300"}, b)

# 334 Orakeleule (Psycho): Eule mit drittem Auge und Sternenflügeln
b = Bild()
b.ell(16, 18, 11, 12, "a"); b.ell(16, 20, 7, 8, "b")
b.drei((7, 8), (9, 1), (12, 7), "a"); b.drei((25, 8), (23, 1), (20, 7), "a")
b.ell(11, 13, 4, 4, "w"); b.ell(21, 13, 4, 4, "w"); b.ell(11, 13, 2, 2, "e"); b.ell(21, 13, 2, 2, "e"); b.px(10, 12, "w"); b.px(20, 12, "w")
b.drei((15, 9), (17, 9), (16, 6), "c"); b.ell(16, 8, 1.2, 1.2, "c")
b.drei((15, 16), (17, 16), (16, 19), "o")
for (x, y) in ((6, 20), (8, 25), (25, 21), (24, 26), (16, 26)): b.px(x, y, "s")
b.rect(12, 29, 14, 30, "o"); b.rect(18, 29, 20, 30, "o")
B[334] = ("Orakeleule – EPISCH: Eule mit drittem Auge", {"a": "#5e35b1", "b": "#9575cd", "c": "#00e5ff", "o": "#ffb300", "s": "#fff59d"}, b)

q = "/Users/nio/dev/test/monsterspiel/monsterbilder.js"
t = open(q, encoding="utf-8").read()
t = re.sub(r"  (31[5-9]|32[0-9]|33[0-4]): \{ // .*?\n  \},\n", "", t, flags=re.S)
out = ""
for i in sorted(B):
    text, f, bild = B[i]
    z = bild.zeilen(); assert len(z) == 32 and all(len(r) == 32 for r in z)
    out += "  %d: { // %s\n    farben: %s,\n    bild: [\n%s    ],\n  },\n" % (i, text, json.dumps(f, ensure_ascii=False), "".join('      "%s",\n' % r for r in z))
i0 = t.index("  314: {"); j = t.index("\n  },\n", i0) + 5
t = t[:j] + out + t[j:]
open(q, "w", encoding="utf-8").write(t)
print("ok", len(B))
