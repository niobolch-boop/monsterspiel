import json
# Kleines Mal-Programm für 32x32-Bilder aus Buchstaben
class Bild:
    def __init__(s): s.p = [["."] * 32 for _ in range(32)]
    def px(s, x, y, c):
        if 0 <= x < 32 and 0 <= y < 32: s.p[y][x] = c
    def rect(s, x0, y0, x1, y1, c):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1): s.px(x, y, c)
    def ell(s, cx, cy, rx, ry, c):
        for y in range(32):
            for x in range(32):
                if ((x + .5 - cx) / rx) ** 2 + ((y + .5 - cy) / ry) ** 2 <= 1: s.px(x, y, c)
    def linie(s, x0, y0, x1, y1, c, dicke=1):
        n = max(abs(x1 - x0), abs(y1 - y0), 1)
        for i in range(n + 1):
            x = round(x0 + (x1 - x0) * i / n); y = round(y0 + (y1 - y0) * i / n)
            s.rect(x - dicke // 2, y - dicke // 2, x - dicke // 2 + dicke - 1, y - dicke // 2 + dicke - 1, c)
    def auge(s, x, y):  # 2x2 Auge mit Glanz
        s.px(x, y, "w"); s.px(x + 1, y, "e"); s.px(x, y + 1, "e"); s.px(x + 1, y + 1, "e")
    def zeilen(s): return ["".join(r) for r in s.p]

R = {}
# 233 Riesenhummer (Gestein): großer Panzer, riesige Scheren
b = Bild()
for i in range(4):  # Beine
    b.linie(9 + i * 4, 22, 6 + i * 4, 29, "b", 2); b.linie(22 - i * 4 + 4, 22, 25 - i * 4 + 4, 29, "b", 2)
b.ell(16, 19, 11, 7, "a"); b.ell(16, 17, 9, 4, "c")
for x in range(8, 25, 4): b.rect(x, 21, x, 25, "b")
b.linie(11, 13, 9, 7, "b", 1); b.linie(21, 13, 23, 7, "b", 1)          # Augenstiele
b.ell(9, 6, 2, 2, "w"); b.px(9, 6, "e"); b.ell(23, 6, 2, 2, "w"); b.px(23, 6, "e")
b.ell(5, 12, 5, 4, "a"); b.ell(27, 12, 5, 4, "a")                       # Scheren
b.rect(2, 7, 4, 10, "a"); b.rect(28, 7, 30, 10, "a"); b.rect(5, 8, 6, 9, "."); b.rect(26, 8, 27, 9, ".")
b.linie(8, 15, 11, 18, "a", 2); b.linie(24, 15, 21, 18, "a", 2)
b.ell(5, 13, 2, 1, "d"); b.ell(27, 13, 2, 1, "d")
b.rect(13, 19, 19, 19, "e"); b.px(14, 20, "w"); b.px(18, 20, "w")
R[233] = ("Riesenhummer (a = Panzer, c = Glanz, d = Kristalle)", {"a": "#8d6e63", "b": "#4e342e", "c": "#bcaaa4", "d": "#80deea"}, b.zeilen())

# 234 Himmelsdrache (Drache): riesige Flügel, Hörner, langer Schwanz
b = Bild()
for s in (-1, 1):  # große Flügel: gefüllte Dreiecke mit Knochen-Linien
    for y in range(2, 18):
        for x in range(32):
            dx = (x + .5 - 16) * s
            if 4 <= dx <= min(15, 7 + (y - 2) * 1.3) and y >= 3 and y <= 17 - max(0, dx - 9): b.px(x, y, "f")
    b.linie(16 + s * 5, 12, 16 + s * 13, 7, "b", 1)
    b.linie(16 + s * 5, 12, 16 + s * 11, 15, "b", 1)
b.linie(22, 24, 29, 29, "a", 3); b.rect(29, 27, 31, 28, "d")             # Schwanz
b.ell(16, 20, 7, 8, "a"); b.ell(16, 22, 4, 6, "c")                       # Körper und Bauch
for y in range(17, 28, 3): b.rect(13, y, 19, y, "b")
b.ell(16, 9, 5, 5, "a"); b.ell(16, 12, 3, 2, "c")                        # Kopf
b.linie(12, 6, 10, 1, "d", 1); b.linie(20, 6, 22, 1, "d", 1)             # Hörner
b.auge(13, 8); b.auge(18, 8); b.px(15, 12, "e"); b.px(17, 12, "e")
b.rect(10, 26, 12, 29, "b"); b.rect(20, 26, 22, 29, "b")                  # Beine
b.rect(9, 29, 13, 29, "d"); b.rect(19, 29, 23, 29, "d")
R[234] = ("Himmelsdrache (a = Schuppen, c = Bauch, d = Gold, f = Flügelhaut)", {"a": "#5c6bc0", "b": "#283593", "c": "#e8eaf6", "d": "#ffd54f", "f": "#9fa8da"}, b.zeilen())

# 235 Mammutkoloss: riesiger Körper mit Fell, Stoßzähne, Rüssel
b = Bild()
b.ell(18, 15, 12, 10, "a")                                               # Körper
b.ell(9, 12, 7, 7, "a")                                                  # Kopf
b.ell(8, 4, 5, 3, "b")                                                   # Fell-Haarschopf
for x in range(9, 30, 3): b.linie(x, 6, x - 1, 10, "b", 1)               # Fellsträhnen
b.ell(14, 11, 4, 6, "b")                                                 # Ohr
b.auge(6, 10)
b.linie(4, 15, 3, 25, "a", 3); b.rect(2, 25, 4, 27, "a")                 # Rüssel
b.linie(7, 17, 1, 22, "w", 2); b.px(1, 21, "w"); b.px(0, 20, "w")         # Stoßzahn
b.linie(10, 17, 6, 23, "w", 2)
for x in (8, 13, 21, 26): b.rect(x, 22, x + 3, 29, "a"); b.rect(x, 29, x + 3, 30, "d")  # Beine
b.rect(17, 24, 24, 25, "b")
R[235] = ("Mammutkoloss (a = Fell, b = dunkles Fell, d = Zehen)", {"a": "#8d6e63", "b": "#5d4037", "c": "#d7ccc8", "d": "#efebe9"}, b.zeilen())

# 236 Kanalleviathan (Gift): riesiger Kopf, viele Tentakel
b = Bild()
for i, x in enumerate(range(3, 30, 4)):                                   # Tentakel
    b.linie(16, 18, x, 29 - (i % 2) * 3, "a", 3)
    b.px(x, 29 - (i % 2) * 3, "c"); b.px(x, 27 - (i % 2) * 3, "c")
b.ell(16, 11, 12, 10, "a")                                               # Kopf
b.ell(12, 5, 3, 2, "c"); b.ell(21, 4, 2, 1, "c")                         # Giftblasen
b.ell(11, 12, 3, 3, "d"); b.ell(21, 12, 3, 3, "d")                       # leuchtende Augen
b.px(11, 12, "e"); b.px(12, 12, "e"); b.px(21, 12, "e"); b.px(22, 12, "e")
b.rect(13, 17, 19, 18, "b"); b.px(14, 19, "w"); b.px(18, 19, "w")
R[236] = ("Kanalleviathan (a = Haut, c = Giftblasen, d = Leuchtaugen)", {"a": "#6a1b9a", "b": "#38006b", "c": "#b2ff59", "d": "#eeff41"}, b.zeilen())

# 237 Justizkoloss (Stahl): großer Roboter mit Waage auf dem Kopf und Hammer
b = Bild()
b.linie(16, 0, 16, 5, "c", 1); b.rect(9, 1, 23, 1, "c")                    # Waage
b.ell(9, 3, 2, 1, "c"); b.ell(23, 3, 2, 1, "c")
b.rect(11, 5, 21, 12, "a"); b.rect(12, 7, 20, 9, "b")                     # Kopf mit Visier
b.rect(13, 8, 14, 8, "d"); b.rect(18, 8, 19, 8, "d")
b.rect(8, 13, 24, 23, "a"); b.rect(13, 15, 19, 20, "c")                   # Körper mit Wappen
b.rect(15, 16, 17, 19, "b")
b.rect(3, 13, 7, 22, "a"); b.rect(25, 13, 29, 22, "a")                    # Arme
b.rect(28, 4, 31, 9, "f"); b.rect(29, 9, 30, 15, "f")                     # Hammer
b.rect(10, 24, 14, 30, "a"); b.rect(18, 24, 22, 30, "a")                  # Beine
b.rect(9, 30, 15, 31, "b"); b.rect(17, 30, 23, 31, "b")
for x in (9, 23): b.px(x, 15, "b"); b.px(x, 21, "b")
R[237] = ("Justizkoloss (a = Stahl, c = Gold, d = Augenlicht, f = Holzhammer)", {"a": "#90a4ae", "b": "#37474f", "c": "#ffca28", "d": "#40c4ff", "f": "#795548"}, b.zeilen())

# 238 Kaktusgigant (Pflanze): riesiger Säulenkaktus mit Armen, Blüten und Gesicht
b = Bild()
b.ell(16, 16, 6, 15, "a")                                                # Stamm
b.rect(3, 9, 7, 19, "a"); b.rect(3, 18, 10, 21, "a")                      # linker Arm
b.rect(25, 5, 29, 15, "a"); b.rect(22, 14, 29, 17, "a")                   # rechter Arm
for y in range(3, 30, 3): b.px(13, y, "c"); b.px(19, y + 1, "c")          # Stacheln
for y in range(10, 20, 3): b.px(2, y, "c"); b.px(30, y - 4, "c")
b.ell(16, 1, 3, 2, "d"); b.ell(5, 8, 2, 2, "d"); b.ell(27, 4, 2, 2, "d")  # Blüten
b.px(16, 1, "f"); b.px(5, 8, "f"); b.px(27, 4, "f")
b.auge(13, 10); b.auge(18, 10); b.rect(14, 14, 18, 14, "e")
b.rect(8, 29, 24, 31, "b")                                               # Sandhügel
R[238] = ("Kaktusgigant (a = Kaktus, c = Stacheln, d = Blüten, b = Sand)", {"a": "#43a047", "b": "#d7b46a", "c": "#fff9c4", "d": "#ec407a", "f": "#ffd600"}, b.zeilen())

out = ""
for i in sorted(R):
    name, f, z = R[i]
    assert len(z) == 32 and all(len(x) == 32 for x in z)
    out += "  %d: { // %s – RIESE (32 x 32 Pixel)\n    farben: %s,\n    bild: [\n%s    ],\n  },\n" % (i, name, json.dumps(f), "".join('      "%s",\n' % x for x in z))
q = "/Users/nio/dev/test/monsterspiel/monsterbilder.js"
t = open(q, encoding="utf-8").read()
assert "  233:" not in t
i = t.index("  232: {"); j = t.index("\n};\n", i)
t = t[:j + 1] + out + t[j + 1:]
open(q, "w", encoding="utf-8").write(t)
for i in sorted(R):
    print(i); print("\n".join(R[i][2]))
