# Noch mehr KIT-Monster (275–292), 32 x 32 Pixel. Aufruf: python3 kit_bilder2.py
import json, re, math
_q = open("/Users/nio/dev/test/monsterspiel/werkzeuge/riesen2.py", encoding="utf-8").read()
exec(_q[:_q.index("R = {}")])  # nur die Bild-Klasse

def bogen(b, cx, cy, r, von, bis, c):  # Kreisbogen (Funkwellen)
    for i in range(60):
        w = math.radians(von + (bis - von) * i / 59)
        b.px(round(cx + r * math.cos(w)), round(cy + r * math.sin(w)), c)

B = {}
# 275 Fasänchen: kleiner Fasan mit grünem Kopf und rotem Gesicht
b = Bild()
b.drei((22, 20), (31, 13), (30, 17), "b"); b.drei((22, 21), (31, 18), (28, 21), "b")
b.ell(17, 21, 8, 6, "a"); b.ell(18, 20, 4, 3, "c")
for x in (14, 18, 22): b.linie(x, 18, x + 2, 23, "b")
b.ell(10, 13, 5, 4.5, "d"); b.ell(9, 13, 2.5, 2, "f"); b.auge(8, 12); b.drei((4, 13), (6, 12), (6, 15), "g")
b.rect(8, 17, 13, 17, "w")
b.rect(14, 27, 15, 30, "g"); b.rect(20, 27, 21, 30, "g")
B[275] = ("Fasänchen (a = Kupfer-Federn, d = grüner Kopf, f = rotes Gesicht)", {"a": "#bf6c2a", "b": "#6d3b16", "c": "#e0a060", "d": "#2e7d32", "f": "#e53935", "g": "#ffb300"}, b)

# 276 Fasanenfürst: großer Fasan mit langem, gestreiftem Schweif und Federkrone
b = Bild()
b.drei((19, 19), (32, 2), (32, 9), "b"); b.drei((19, 21), (32, 9), (31, 14), "c")
for i in range(5): b.linie(21 + i * 2, 17 - i * 3, 22 + i * 2, 19 - i * 3, "h")
b.ell(15, 21, 9, 7, "a"); b.ell(15, 22, 5, 4, "c")
for x in (10, 14, 18, 22): b.linie(x, 17, x + 2, 25, "b")
b.ell(9, 11, 5.5, 5, "d"); b.ell(8, 11, 3, 2.5, "f"); b.auge(7, 10); b.drei((2, 11), (5, 10), (5, 13), "g")
b.rect(5, 16, 13, 16, "w")
for x in (8, 10, 12): b.linie(x, 6, x - 1, 2, "d"); b.px(x - 1, 1, "g")
b.rect(12, 28, 13, 31, "g"); b.rect(18, 28, 19, 31, "g")
B[276] = ("Fasanenfürst (a = Kupfer, b/c/h = langer Schweif, d = Kopf, f = Gesicht)", {"a": "#c46a22", "b": "#7a4316", "c": "#e8a64e", "d": "#1b5e20", "f": "#d32f2f", "g": "#ffca28", "h": "#3e2723"}, b)

# 277 Drohnchen: kleine Drohne mit vier Rotoren und Kamera-Auge
b = Bild()
for x, y in ((5, 8), (27, 8), (5, 22), (27, 22)):
    b.linie(16, 15, x, y, "b", 2); b.ell(x, y - 1, 5, 1.5, "c"); b.rect(x, y - 1, x, y + 1, "d")
b.ell(16, 15, 7, 6, "a"); b.ell(16, 16, 3.5, 3.5, "d"); b.ell(16, 16, 2.2, 2.2, "f"); b.px(15, 15, "w")
b.px(11, 12, "g"); b.px(21, 12, "h")
b.linie(12, 22, 11, 27, "b"); b.linie(20, 22, 21, 27, "b"); b.linie(9, 27, 13, 27, "b"); b.linie(19, 27, 23, 27, "b")
B[277] = ("Drohnchen (a = Gehäuse, c = Rotoren, f = Kamera)", {"a": "#eceff1", "b": "#78909c", "c": "#b3e5fc", "d": "#263238", "f": "#29b6f6", "g": "#76ff03", "h": "#ff1744"}, b)

# 278 Quadrokopter: große Rennflug-Drohne mit Lichtern und Kufen
b = Bild()
for x, y in ((4, 6), (28, 6), (4, 20), (28, 20)):
    b.linie(16, 13, x, y, "a", 3); b.ell(x, y - 2, 5, 2, "c"); b.ell(x, y, 2, 2, "d")
b.rect(9, 9, 23, 19, "a"); b.rect(10, 10, 22, 12, "f"); b.rect(12, 14, 20, 18, "d"); b.ell(16, 16, 2.5, 2.5, "g"); b.px(15, 15, "w")
b.px(9, 9, "h"); b.px(23, 9, "j")
b.linie(11, 20, 9, 27, "b", 2); b.linie(21, 20, 23, 27, "b", 2); b.rect(4, 27, 13, 28, "b"); b.rect(19, 27, 28, 28, "b")
B[278] = ("Quadrokopter (a = Rahmen, c = Rotoren, g = Kamera)", {"a": "#455a64", "b": "#263238", "c": "#b3e5fc", "d": "#212121", "f": "#ff6d00", "g": "#00e5ff", "h": "#76ff03", "j": "#ff1744"}, b)

# 279 Seitenwurm: Wurm aus Buchseiten mit Lesezeichen
b = Bild()
for i, (x, y) in enumerate(((27, 25), (23, 24), (19, 23), (15, 21), (12, 18))):
    b.ell(x, y, 4, 4, "a"); b.linie(x - 2, y - 1, x + 2, y - 1, "c"); b.linie(x - 2, y + 1, x + 2, y + 1, "c")
b.ell(9, 13, 6, 5.5, "d"); b.auge(6, 12); b.auge(10, 12); b.linie(7, 16, 10, 16, "e")
b.drei((11, 8), (14, 8), (13, 2), "f")                                           # rotes Lesezeichen
b.rect(25, 28, 26, 30, "f")
B[279] = ("Seitenwurm (a = Papier, c = Zeilen, d = Kopf, f = Lesezeichen)", {"a": "#fff8e1", "c": "#90a4ae", "d": "#9ccc65", "f": "#e53935"}, b)

# 280 Lexikonwurm: kluger Wurm, der aus einem großen offenen Buch kommt
b = Bild()
b.drei((1, 22), (16, 25), (1, 30), "g"); b.drei((16, 25), (1, 30), (16, 31), "g"); b.drei((31, 22), (16, 25), (31, 30), "g"); b.drei((16, 25), (31, 30), (16, 31), "g")
b.drei((2, 21), (16, 24), (2, 28), "a"); b.drei((16, 24), (2, 28), (16, 29), "a"); b.drei((30, 21), (16, 24), (30, 28), "a"); b.drei((16, 24), (30, 28), (16, 29), "a")
for y in (24, 26): b.linie(4, y, 13, y + 1, "c"); b.linie(19, y + 1, 28, y, "c")
b.linie(16, 24, 16, 30, "b")
for x, y in ((16, 21), (17, 17), (16, 13)): b.ell(x, y, 4, 3.5, "d")
b.ell(15, 8, 6, 5.5, "d"); b.ell(12.5, 8, 2.4, 2.4, "w"); b.ell(18, 8, 2.4, 2.4, "w"); b.px(12, 8, "e"); b.px(13, 8, "e"); b.px(18, 8, "e"); b.px(17, 8, "e")
b.ell(12.5, 8, 2.6, 2.6, "f") if False else None
b.linie(10, 7, 20, 7, "b"); b.px(15, 8, "b")                                     # Brillengestell
b.linie(13, 11, 17, 11, "e")
b.rect(8, 1, 22, 2, "e"); b.rect(12, 3, 18, 4, "e"); b.linie(21, 2, 23, 6, "h")    # Doktorhut
B[280] = ("Lexikonwurm (a = Buchseiten, g = Einband, d = Wurm)", {"a": "#fffde7", "b": "#5d4037", "c": "#90a4ae", "d": "#8bc34a", "e": "#212121", "g": "#6d4c41", "h": "#ffd600"}, b)

# 281 Spätzlino: ein Haufen Spätzle mit Gesicht auf einem Teller
b = Bild()
b.ell(16, 27, 13, 3, "c"); b.ell(16, 26.5, 10, 2, "w")
b.ell(16, 19, 10, 8, "a")
for x, y in ((9, 15), (13, 12), (19, 13), (22, 17), (11, 21), (20, 22), (16, 24)): b.linie(x, y, x + 3, y + 1, "b")
b.auge(12, 17); b.auge(18, 17); b.drei((14, 21), (18, 21), (16, 23), "e")
b.ell(25, 11, 2.5, 2.5, "f"); b.px(24, 10, "w")                                    # Soßen-Tropfen
B[281] = ("Spätzlino (a = Spätzle, c = Teller, f = Soße)", {"a": "#ffe082", "b": "#ffb300", "c": "#b0bec5", "f": "#8d6e63"}, b)

# 282 Mensamampf: großer Mensa-Teller-Topf mit Spätzle, Soße und Löffel
b = Bild()
b.rect(3, 13, 29, 15, "c"); b.drei((4, 16), (28, 16), (16, 30), "c"); b.rect(5, 16, 27, 24, "c"); b.ell(16, 24, 11, 6, "c")
b.ell(16, 13, 13, 4, "a")
for x, y in ((6, 12), (10, 10), (15, 11), (20, 10), (24, 12), (12, 14)): b.linie(x, y, x + 3, y + 1, "b")
b.ell(19, 12, 4, 2, "f")
b.auge(11, 18); b.auge(19, 18); b.ell(16, 23, 3.5, 2, "e"); b.rect(14, 22, 18, 22, "w")
b.linie(27, 2, 22, 11, "g", 2); b.ell(28, 2, 2.5, 2, "g")
b.linie(3, 17, 0, 21, "c", 2); b.linie(29, 17, 32, 21, "c", 2)
B[282] = ("Mensamampf (c = Schüssel, a/b = Spätzle, f = Soße, g = Löffel)", {"a": "#ffe082", "b": "#ffb300", "c": "#ef6c00", "f": "#8d6e63", "g": "#cfd8dc"}, b)

# 283 Teetropf: ein Tropfen grüner Tee mit Dampf-Löckchen
b = Bild()
b.drei((16, 3), (8, 18), (24, 18), "a"); b.ell(16, 21, 9, 8, "a"); b.ell(13, 18, 2, 3, "c")
b.auge(12, 20); b.auge(18, 20); b.linie(14, 25, 17, 25, "e"); b.px(13, 24, "e"); b.px(18, 24, "e")
b.ell(16, 29, 6, 1.5, "b")
for x in (5, 26): b.linie(x, 10, x + 1, 7, "g"); b.linie(x + 1, 7, x, 4, "g")
B[283] = ("Teetropf (a = grüner Tee, c = Glanz, g = Dampf)", {"a": "#7cb342", "b": "#558b2f", "c": "#dcedc8", "g": "#eceff1"}, b)

# 284 Teekanno: chinesische Teekanne mit Gesicht, Tülle, Henkel und Dampf
b = Bild()
b.linie(7, 18, 1, 11, "a", 3); b.px(0, 10, "a"); b.px(1, 10, "a")                  # Tülle
b.ell(27, 18, 4, 5, "a"); b.ell(27, 18, 2, 3, ".") if False else None
for y in range(14, 23):
    for x in range(26, 29): b.px(x, y, ".")
b.ell(16, 19, 11, 9, "a"); b.rect(6, 17, 26, 17, "c"); b.rect(6, 22, 26, 22, "c")
for x in range(8, 26, 4): b.px(x, 19, "c"); b.px(x + 1, 20, "c")
b.ell(16, 9, 6, 2, "b"); b.ell(16, 7, 2, 2, "c")
b.auge(12, 13); b.auge(18, 13); b.linie(14, 15, 17, 15, "e")
b.rect(10, 28, 22, 29, "b")
for x in (11, 21): b.linie(x, 5, x - 1, 2, "g"); b.linie(x - 1, 2, x, 0, "g")
B[284] = ("Teekanno (a = Porzellan, c = Muster, b = Deckel)", {"a": "#4db6ac", "b": "#00695c", "c": "#ffd54f", "g": "#eceff1"}, b)

# 285 Hertzling: kleine Satellitenschüssel mit Gesicht, sendet Funkwellen
b = Bild()
for r in (6, 10): bogen(b, 21, 9, r, -75, -5, "f")
b.ell(13, 15, 9, 8, "a"); b.ell(13, 15, 6, 5, "c"); b.linie(13, 15, 20, 9, "b", 2); b.ell(21, 8, 1.5, 1.5, "f")
b.auge(10, 14); b.auge(14, 14); b.linie(11, 18, 14, 18, "e")
b.rect(11, 23, 15, 27, "b"); b.rect(7, 28, 19, 29, "d")
B[285] = ("Hertzling (a = Schüssel, f = Funkwellen)", {"a": "#cfd8dc", "b": "#607d8b", "c": "#eceff1", "d": "#37474f", "f": "#ffd54f"}, b)

# 286 Funkwellenfürst: Funkturm mit Gesicht, Blitzen und großen Wellen
b = Bild()
for r in (5, 9, 13): bogen(b, 16, 5, r, 200, 340, "f")
b.drei((16, 3), (6, 31), (26, 31), "a"); b.drei((16, 9), (10, 31), (22, 31), ".")
for y in range(12, 31, 5): b.linie(16 - (y - 3) // 3, y, 16 + (y - 3) // 3, y, "a")
b.linie(16, 3, 9, 30, "b"); b.linie(16, 3, 23, 30, "b")
b.ell(16, 4, 3.5, 3.5, "g"); b.px(15, 3, "w")
b.rect(11, 14, 21, 20, "c"); b.auge(13, 16); b.auge(18, 16); b.linie(14, 19, 17, 19, "e")
B[286] = ("Funkwellenfürst (a/b = Turm, f = Wellen, g = Lampe)", {"a": "#e53935", "b": "#b71c1c", "c": "#eceff1", "f": "#ffd54f", "g": "#ffeb3b"}, b)

# 287 Kryoling: Eiswürfel mit Gesicht und Kältenebel
b = Bild()
b.drei((8, 10), (16, 5), (24, 10), "c"); b.drei((8, 10), (24, 10), (16, 14), "c")
b.rect(8, 10, 16, 25, "a"); b.drei((16, 14), (24, 10), (24, 21), "b"); b.drei((16, 14), (24, 21), (16, 25), "b")
b.linie(16, 14, 16, 25, "w"); b.px(10, 12, "w"); b.px(10, 13, "w")
b.auge(9, 16); b.auge(13, 16); b.linie(10, 20, 13, 20, "e")
for x, y in ((3, 26), (6, 28), (26, 27), (29, 25), (14, 29), (20, 29)): b.ell(x, y, 2, 1.3, "f")
B[287] = ("Kryoling (a/b/c = Eis, f = Nebel)", {"a": "#b3e5fc", "b": "#4fc3f7", "c": "#e1f5fe", "f": "#eceff1"}, b)

# 288 Kryotitan: großer Eis-Golem aus Eisblöcken mit Eiszapfen
b = Bild()
b.rect(9, 3, 23, 11, "a"); b.rect(10, 6, 22, 8, "c"); b.rect(12, 6, 14, 8, "f"); b.rect(18, 6, 20, 8, "f")
b.rect(6, 12, 26, 24, "a"); b.rect(7, 13, 16, 18, "c"); b.drei((10, 24), (13, 24), (11, 29), "c"); b.drei((19, 24), (22, 24), (21, 28), "c")
b.rect(0, 13, 5, 22, "b"); b.rect(27, 13, 32, 22, "b"); b.rect(0, 22, 5, 25, "c"); b.rect(27, 22, 32, 25, "c")
b.rect(8, 25, 13, 31, "b"); b.rect(19, 25, 24, 31, "b")
for x in (9, 13, 17, 21): b.drei((x, 3), (x + 2, 3), (x + 1, 0), "c")
B[288] = ("Kryotitan (a/b = Eisblöcke, c = Frost, f = Augen)", {"a": "#81d4fa", "b": "#29b6f6", "c": "#e1f5fe", "f": "#01579b"}, b)

# 289 Bunsenflämmchen: kleine blaue Bunsenbrenner-Flamme auf dem Brenner
b = Bild()
b.ell(16, 13, 6, 8, "a"); b.drei((10, 12), (22, 12), (16, 1), "a"); b.ell(16, 15, 3.5, 5, "c")
b.auge(13, 12); b.auge(17, 12); b.linie(15, 16, 17, 16, "e")
b.rect(14, 21, 18, 26, "b"); b.rect(15, 22, 15, 25, "w")
b.rect(9, 27, 23, 29, "d"); b.linie(19, 24, 27, 26, "f", 2)
B[289] = ("Bunsenflämmchen (a/c = blaue Flamme, b = Brenner-Rohr, f = Schlauch)", {"a": "#29b6f6", "b": "#90a4ae", "c": "#b3e5fc", "d": "#455a64", "f": "#ff7043"}, b)

# 290 Brennerdrache: Drache aus blauem und orangem Feuer
b = Bild()
b.drei((15, 13), (26, 2), (29, 14), "c"); b.drei((15, 15), (29, 14), (24, 20), "c")   # Flügel
b.linie(22, 25, 30, 21, "a", 3); b.drei((29, 19), (32, 17), (31, 24), "g")             # Schwanz mit Flamme
b.ell(17, 22, 8, 6, "a"); b.ell(16, 24, 5, 3, "g")
b.rect(11, 27, 13, 31, "b"); b.rect(20, 27, 22, 31, "b")
b.drei((7, 9), (13, 6), (14, 19), "a"); b.drei((7, 9), (14, 19), (9, 19), "a")
b.ell(8, 8, 5, 4, "a"); b.ell(3, 9, 3, 2, "a"); b.linie(1, 11, 6, 11, "e")
b.auge(7, 6); b.drei((6, 4), (8, 4), (9, 0), "g"); b.drei((10, 5), (12, 5), (13, 1), "g")
for y in (12, 15, 18): b.drei((12, y), (12, y + 3), (15, y + 1), "g")
b.drei((0, 12), (-4, 14), (2, 13), "f")
B[290] = ("Brennerdrache (a = blaue Flamme, c = Flügel, g = orange Flamme)", {"a": "#1e88e5", "b": "#0d47a1", "c": "#90caf9", "f": "#ffeb3b", "g": "#ff9800"}, b)

# 291 Magnetix: Hufeisenmagnet mit Gesicht und kleinen Funken
b = Bild()
b.ell(16, 13, 11, 10, "a"); b.ell(16, 13, 5, 4.5, ".")
for y in range(13, 27):
    for x in range(12, 21): b.px(x, y, ".")
b.rect(5, 13, 11, 22, "a"); b.rect(21, 13, 27, 22, "a"); b.rect(5, 23, 11, 28, "c"); b.rect(21, 23, 27, 28, "c")
b.auge(9, 6); b.auge(21, 6); b.linie(13, 9, 19, 9, "e")
for x, y in ((14, 25), (18, 27), (16, 29)): b.px(x, y, "f"); b.px(x + 1, y - 1, "f")
B[291] = ("Magnetix (a = roter Magnet, c = Silber-Pole, f = Funken)", {"a": "#e53935", "c": "#cfd8dc", "f": "#ffeb3b"}, b)

# 292 Bitgeist: Pixel-Geist aus dem Rechenzentrum mit grünen Nullen und Einsen
b = Bild()
b.ell(16, 13, 10, 10, "a"); b.rect(6, 13, 26, 26, "a")
for i, x in enumerate(range(6, 26, 4)): b.drei((x, 26), (x + 4, 26), (x + 2, 30 if i % 2 else 28), "a")
b.rect(10, 10, 14, 15, "d"); b.rect(18, 10, 22, 15, "d"); b.rect(11, 11, 12, 12, "f"); b.rect(19, 11, 20, 12, "f")
b.rect(13, 19, 19, 20, "d")
for x, y in ((8, 22), (12, 23), (20, 22), (23, 18), (9, 17)): b.px(x, y, "f")
b.rect(25, 4, 26, 7, "f"); b.rect(29, 5, 29, 8, "f"); b.rect(2, 9, 2, 12, "f"); b.rect(4, 10, 5, 13, "f")
B[292] = ("Bitgeist (a = Geist, d = Bildschirm-Augen, f = grüne Bits)", {"a": "#b388ff", "d": "#1a1a24", "f": "#00e676"}, b)

q = "/Users/nio/dev/test/monsterspiel/monsterbilder.js"
t = open(q, encoding="utf-8").read()
t = re.sub(r"  2(7[5-9]|8[0-9]|9[0-2]): \{ // .*?\n  \},\n", "", t, flags=re.S)
out = ""
for i in sorted(B):
    text, farben, bild = B[i]
    z = bild.zeilen()
    assert len(z) == 32 and all(len(r) == 32 for r in z)
    out += "  %d: { // %s\n    farben: %s,\n    bild: [\n%s    ],\n  },\n" % (i, text, json.dumps(farben, ensure_ascii=False), "".join('      "%s",\n' % r for r in z))
i0 = t.index("  274: {"); j = t.index("\n};\n", i0)
t = t[:j + 1] + out + t[j + 1:]
open(q, "w", encoding="utf-8").write(t)
print("ok", len(B))
