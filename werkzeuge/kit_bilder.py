# Die 12 KIT-Monster (263–274), alle 32 x 32 Pixel. Aufruf: python3 kit_bilder.py
# Trägt sie in monsterbilder.js ein (ersetzt alte Versionen).
import json, re, math
_q = open("/Users/nio/dev/test/monsterspiel/werkzeuge/riesen2.py", encoding="utf-8").read()
exec(_q[:_q.index("R = {}")])  # nur die Bild-Klasse

def ring(b, cx, cy, rx, ry, dreh, c):  # Ellipsen-Linie (z. B. Atom-Bahnen)
    for i in range(160):
        w = i / 160 * 2 * math.pi
        x, y = rx * math.cos(w), ry * math.sin(w)
        b.px(round(cx + x * math.cos(dreh) - y * math.sin(dreh)), round(cy + x * math.sin(dreh) + y * math.cos(dreh)), c)

B = {}
# 263 Schaltkreisel: Kreisel aus einer grünen Platine mit Kupfer-Leiterbahnen
b = Bild()
b.rect(15, 2, 17, 7, "b")
b.ell(16, 14, 11, 7, "a"); b.drei((7, 17), (25, 17), (16, 29), "a")
for y in (10, 18): b.linie(7, y, 25, y, "c")
b.linie(9, 12, 9, 21, "c"); b.linie(23, 12, 23, 21, "c")
for x, y in ((9, 12), (23, 12), (9, 21), (23, 21), (16, 24)): b.px(x, y, "f")
b.rect(11, 11, 21, 17, "d"); b.auge(13, 13); b.auge(18, 13); b.linie(14, 16, 18, 16, "c")
b.px(16, 29, "b"); b.px(16, 30, "b")
B[263] = ("Schaltkreisel (a = Platine, c = Leiterbahnen, d = Chip)", {"a": "#2e7d32", "b": "#90a4ae", "c": "#ffb300", "d": "#263238", "f": "#ffe082"}, b)

# 264 Platinator: Roboter-Kämpfer aus Platinen mit Blitz auf der Brust
b = Bild()
b.linie(16, 0, 16, 3, "f"); b.px(15, 0, "f"); b.px(17, 0, "f")
b.rect(10, 3, 22, 10, "d"); b.rect(12, 5, 20, 8, "g"); b.px(14, 6, "w"); b.px(18, 6, "w")
b.linie(9, 13, 3, 21, "a", 3); b.linie(23, 13, 29, 21, "a", 3); b.rect(1, 21, 5, 23, "b"); b.rect(27, 21, 31, 23, "b")
b.rect(8, 11, 24, 25, "a")
for y in (13, 23): b.linie(9, y, 23, y, "c")
b.linie(10, 13, 10, 23, "c"); b.linie(22, 13, 22, 23, "c")
b.drei((17, 14), (13, 19), (16, 19), "f"); b.drei((16, 18), (19, 18), (14, 23), "f")
b.rect(10, 26, 14, 30, "b"); b.rect(18, 26, 22, 30, "b"); b.rect(9, 30, 14, 31, "d"); b.rect(18, 30, 23, 31, "d")
B[264] = ("Platinator (a = Platine, c = Kupfer, f = Blitz)", {"a": "#388e3c", "b": "#90a4ae", "c": "#ffb300", "d": "#263238", "f": "#ffee58", "g": "#00e5ff"}, b)

# 265 Laserling: schwebende Silberkugel mit einer roten Laser-Linse als Auge
b = Bild()
b.drei((6, 17), (2, 12), (3, 21), "b"); b.drei((26, 17), (30, 12), (29, 21), "b")
b.ell(16, 16, 9, 9, "a"); b.ell(16, 16, 5, 5, "d"); b.ell(16, 16, 3.5, 3.5, "c"); b.ell(16, 16, 1.6, 1.6, "e"); b.px(14, 14, "w"); b.px(15, 14, "w")
b.linie(12, 24, 20, 24, "b")
for x in (10, 22): b.px(x, 28, "g"); b.px(x, 29, "g")
b.px(16, 29, "g"); b.px(16, 30, "g")
B[265] = ("Laserling (a = Silber, c = Laser-Linse)", {"a": "#cfd8dc", "b": "#78909c", "c": "#ff1744", "d": "#455a64", "g": "#80deea"}, b)

# 266 Photonix: Lichtvogel mit Regenbogen-Prisma-Flügeln
b = Bild()
for i, f in enumerate("cdfg"):
    b.drei((13, 14 + i), (0, 4 + i * 3), (2, 16 + i * 3), f); b.drei((19, 14 + i), (32, 4 + i * 3), (30, 16 + i * 3), f)
b.drei((13, 24), (19, 24), (16, 31), "h"); b.drei((11, 25), (16, 24), (9, 31), "h"); b.drei((21, 25), (16, 24), (23, 31), "h")
b.ell(16, 18, 5, 7, "a"); b.ell(16, 20, 3, 4, "w")
b.ell(16, 9, 4.5, 4, "a"); b.auge(13, 8); b.auge(17, 8); b.drei((15, 11), (17, 11), (16, 14), "j")
b.linie(16, 5, 14, 0, "h"); b.linie(17, 5, 19, 1, "h")
B[266] = ("Photonix (a = Licht, c/d/f/g = Regenbogen-Flügel)", {"a": "#fff59d", "c": "#ef5350", "d": "#ffca28", "f": "#66bb6a", "g": "#42a5f5", "h": "#ffe082", "j": "#ff9800"}, b)

# 267 Formelfuchs: Fuchs mit Brille und Pi-Zeichen auf der Brust
b = Bild()
b.ell(27, 17, 4, 7, "a"); b.ell(28, 11.5, 2.5, 2.5, "c")                       # buschiger Schwanz mit weißer Spitze
b.ell(19, 22, 8, 6, "a"); b.ell(18, 24, 4.5, 3, "c")
b.rect(13, 26, 15, 30, "a"); b.rect(21, 26, 23, 30, "a"); b.rect(13, 30, 15, 31, "e"); b.rect(21, 30, 23, 31, "e")
b.drei((8, 9), (9, 1), (13, 7), "a"); b.drei((15, 7), (18, 1), (19, 10), "a"); b.px(10, 4, "c"); b.px(17, 4, "c")
b.ell(13, 12, 6.5, 5, "a"); b.drei((7, 11), (1, 14), (9, 17), "a"); b.ell(10, 15, 4, 2, "c"); b.px(1, 14, "e"); b.px(2, 14, "e")
b.auge(10, 10); b.auge(15, 10)
for x0 in (9, 14): b.rect(x0 - 1, 9, x0 + 2, 9, "d"); b.rect(x0 - 1, 12, x0 + 2, 12, "d"); b.px(x0 - 1, 10, "d"); b.px(x0 - 1, 11, "d"); b.px(x0 + 2, 10, "d"); b.px(x0 + 2, 11, "d")
b.px(12, 10, "d")
b.rect(16, 21, 21, 21, "d"); b.rect(17, 22, 17, 25, "d"); b.rect(20, 22, 20, 25, "d")   # π
B[267] = ("Formelfuchs (a = Fell, c = weiß, d = Brille und Pi)", {"a": "#fb8c00", "c": "#fff3e0", "d": "#3e2723"}, b)

# 268 Rechenmeister: Professoren-Eule mit Doktorhut und großer Brille
b = Bild()
b.drei((7, 13), (2, 24), (9, 25), "b"); b.drei((25, 13), (30, 24), (23, 25), "b")
b.ell(16, 19, 9.5, 10, "a"); b.ell(16, 22, 5.5, 6, "c")
for y in (20, 23, 26): b.linie(14, y, 18, y, "b")
b.ell(11.5, 13, 3.5, 3.5, "d"); b.ell(20.5, 13, 3.5, 3.5, "d"); b.ell(11.5, 13, 2.5, 2.5, "w"); b.ell(20.5, 13, 2.5, 2.5, "w")
b.rect(11, 12, 12, 13, "e"); b.rect(20, 12, 21, 13, "e"); b.linie(15, 13, 17, 13, "d")
b.drei((15, 15), (17, 15), (16, 18), "f")
b.rect(6, 4, 26, 5, "e"); b.rect(10, 6, 22, 8, "e"); b.linie(25, 5, 27, 10, "g"); b.rect(27, 10, 27, 11, "g")
b.rect(12, 29, 14, 30, "f"); b.rect(18, 29, 20, 30, "f")
B[268] = ("Rechenmeister (a = Federn, c = Bauch mit Gleichheitszeichen, e = Doktorhut)", {"a": "#8d6e63", "b": "#5d4037", "c": "#d7ccc8", "d": "#ffd54f", "e": "#212121", "f": "#ff9800", "g": "#ffd600"}, b)

# 269 Reagenzling: lebendes Reagenzglas mit grüner, blubbernder Flüssigkeit
b = Bild()
b.rect(11, 3, 21, 4, "b")
b.rect(12, 5, 20, 25, "c"); b.ell(16, 25, 4.5, 4, "c")
b.rect(13, 13, 19, 25, "a"); b.ell(16, 25, 3.5, 3, "a"); b.linie(13, 13, 19, 13, "g")
b.px(14, 8, "w"); b.px(14, 9, "w"); b.px(14, 10, "w")
for x, y in ((16, 9), (18, 6), (15, 11)): b.px(x, y, "g")
b.auge(14, 17); b.auge(17, 17); b.linie(15, 21, 17, 21, "e")
b.linie(12, 16, 7, 20, "c", 2); b.linie(20, 16, 25, 20, "c", 2)
b.rect(12, 29, 14, 30, "b"); b.rect(18, 29, 20, 30, "b")
B[269] = ("Reagenzling (c = Glas, a = grüne Flüssigkeit, g = Blasen)", {"a": "#76ff03", "b": "#78909c", "c": "#e1f5fe", "g": "#ccff90"}, b)

# 270 Laborschleim: großer Schleim mit einem Erlenmeyerkolben auf dem Kopf
b = Bild()
b.ell(16, 23, 14, 8, "a"); b.ell(16, 16, 9, 8, "a")
for x, h in ((5, 4), (10, 3), (22, 4), (27, 3)): b.rect(x, 28, x + 1, 28 + h, "b")
b.ell(12, 16, 2.6, 3, "w"); b.ell(20, 16, 2.6, 3, "w"); b.rect(12, 16, 13, 17, "e"); b.rect(20, 16, 21, 17, "e")
b.ell(16, 22, 4, 2, "d"); b.linie(13, 22, 19, 22, "e")
b.drei((16, 1), (10, 9), (22, 9), "c"); b.rect(15, 0, 17, 3, "c"); b.drei((16, 4), (11, 9), (21, 9), "f"); b.px(14, 7, "w")
for x, y in ((7, 21), (24, 20), (19, 26)): b.px(x, y, "g")
B[270] = ("Laborschleim (a = Schleim, c = Glaskolben, f = pinke Flüssigkeit)", {"a": "#7cb342", "b": "#558b2f", "c": "#e1f5fe", "d": "#33691e", "f": "#ec407a", "g": "#c5e1a5"}, b)

# 271 Robobolt: kleiner Roboter mit Antenne und Blitz auf dem Bauch
b = Bild()
b.linie(16, 1, 16, 5, "b"); b.ell(16, 1.5, 1.8, 1.8, "f")
b.rect(9, 6, 23, 15, "b"); b.rect(11, 8, 21, 12, "d"); b.rect(12, 9, 14, 11, "g"); b.rect(18, 9, 20, 11, "g")
b.rect(7, 9, 8, 12, "c"); b.rect(24, 9, 25, 12, "c")
b.rect(11, 16, 21, 25, "a"); b.drei((17, 17), (13, 21), (16, 21), "f"); b.drei((16, 20), (19, 20), (15, 24), "f")
b.linie(10, 17, 6, 23, "b", 2); b.linie(22, 17, 26, 23, "b", 2); b.ell(6, 24, 1.8, 1.8, "c"); b.ell(26, 24, 1.8, 1.8, "c")
b.rect(12, 26, 14, 28, "c"); b.rect(18, 26, 20, 28, "c"); b.ell(13, 29.5, 2.5, 1.8, "d"); b.ell(19, 29.5, 2.5, 1.8, "d")
B[271] = ("Robobolt (b = Metall, a = blauer Körper, g = Leuchtaugen)", {"a": "#1e88e5", "b": "#b0bec5", "c": "#607d8b", "d": "#263238", "f": "#ffeb3b", "g": "#00e5ff"}, b)

# 272 Mechatron: großer Roboter mit Greifarmen
b = Bild()
b.rect(11, 2, 21, 10, "b"); b.rect(12, 4, 20, 7, "d"); b.rect(13, 5, 19, 6, "g")
b.ell(7, 13, 3.5, 3, "c"); b.ell(25, 13, 3.5, 3, "c")
b.linie(6, 15, 3, 24, "b", 3); b.linie(26, 15, 29, 24, "b", 3)
b.drei((3, 24), (0, 30), (3, 28), "c"); b.drei((3, 24), (6, 30), (3, 28), "c"); b.drei((29, 24), (26, 30), (29, 28), "c"); b.drei((29, 24), (32, 30), (29, 28), "c")
b.rect(8, 11, 24, 24, "a"); b.ell(16, 17, 3.5, 3.5, "g"); b.ell(16, 17, 1.8, 1.8, "w")
b.rect(10, 25, 14, 29, "c"); b.rect(18, 25, 22, 29, "c"); b.rect(9, 29, 15, 31, "d"); b.rect(17, 29, 23, 31, "d")
B[272] = ("Mechatron (a = Panzer, c = Gelenke, g = Energiekern)", {"a": "#1565c0", "b": "#b0bec5", "c": "#607d8b", "d": "#263238", "g": "#00e5ff"}, b)

# 273 Supercomputron (RIESE): Großrechner-Roboter mit Bildschirm-Gesicht und blinkenden Lämpchen
b = Bild()
b.linie(16, 0, 16, 3, "b"); b.ell(16, 0.5, 3, 1.2, "c")                      # Antennen-Schüssel
b.linie(6, 10, 1, 20, "j", 3); b.linie(26, 10, 31, 20, "j", 3)               # Kabel-Arme
b.ell(1, 22, 2, 2.5, "b"); b.ell(31, 22, 2, 2.5, "b")
b.rect(5, 3, 27, 27, "d"); b.rect(6, 4, 26, 26, "a")
b.rect(8, 6, 24, 14, "e"); b.rect(9, 7, 23, 13, "f")
b.rect(11, 8, 13, 10, "e"); b.rect(19, 8, 21, 10, "e"); b.linie(12, 12, 20, 12, "e")
for y in range(17, 26, 2):
    for x in range(8, 25, 2): b.px(x, y, "g" if (x * 3 + y) % 5 else "h")
b.linie(6, 15, 26, 15, "d")
b.rect(8, 28, 13, 31, "d"); b.rect(19, 28, 24, 31, "d")
B[273] = ("Supercomputron – RIESE (a = Gehäuse, f = Bildschirm, g/h = Lämpchen, j = Kabel)", {"a": "#455a64", "b": "#b0bec5", "c": "#cfd8dc", "d": "#263238", "e": "#004d40", "f": "#00e676", "g": "#69f0ae", "h": "#ff5252", "j": "#ffb300"}, b)

# 274 Atomino: Atom mit Gesicht, drei Elektronenbahnen
b = Bild()
for d in (0, math.pi / 3, -math.pi / 3): ring(b, 16, 16, 14, 5, d, "c")
b.ell(16, 16, 7.5, 7.5, "a")
for x, y in ((11, 12), (20, 11), (10, 18), (21, 19), (16, 22)): b.rect(x, y, x + 1, y + 1, "d")   # Protonen (rot) und Neutronen (blau)
b.ell(13.5, 15, 2, 2.2, "w"); b.ell(18.5, 15, 2, 2.2, "w"); b.rect(13, 15, 14, 16, "e"); b.rect(18, 15, 19, 16, "e"); b.linie(15, 19, 17, 19, "e"); b.px(14, 18, "e"); b.px(18, 18, "e")
for x, y in ((30, 16), (9, 4), (23, 28)): b.ell(x, y, 1.6, 1.6, "f")
B[274] = ("Atomino (a/d = Atomkern, c = Bahnen, f = Elektronen)", {"a": "#e53935", "c": "#fdd835", "d": "#1e88e5", "f": "#00e5ff"}, b)

q = "/Users/nio/dev/test/monsterspiel/monsterbilder.js"
t = open(q, encoding="utf-8").read()
t = re.sub(r"  2(6[3-9]|7[0-4]): \{ // .*?\n  \},\n", "", t, flags=re.S)
out = ""
for i in sorted(B):
    text, farben, bild = B[i]
    z = bild.zeilen()
    assert len(z) == 32 and all(len(r) == 32 for r in z)
    out += "  %d: { // %s\n    farben: %s,\n    bild: [\n%s    ],\n  },\n" % (i, text, json.dumps(farben, ensure_ascii=False), "".join('      "%s",\n' % r for r in z))
i0 = t.index("  262: {"); j = t.index("\n};\n", i0)
t = t[:j + 1] + out + t[j + 1:]
open(q, "w", encoding="utf-8").write(t)
print("ok", len(B))
