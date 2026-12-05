import json, re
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
    def drei(s, a, b, c_, farbe):  # gefülltes Dreieck
        def seite(p, q, r): return (r[0] - p[0]) * (q[1] - p[1]) - (r[1] - p[1]) * (q[0] - p[0])
        for y in range(32):
            for x in range(32):
                pt = (x + .5, y + .5); d1, d2, d3 = seite(a, b, pt), seite(b, c_, pt), seite(c_, a, pt)
                if not ((d1 < 0 or d2 < 0 or d3 < 0) and (d1 > 0 or d2 > 0 or d3 > 0)): s.px(x, y, farbe)
    def auge(s, x, y):
        s.px(x, y, "w"); s.px(x + 1, y, "e"); s.px(x, y + 1, "e"); s.px(x + 1, y + 1, "e")
    def zeilen(s): return ["".join(r) for r in s.p]

R = {}
# 239 Donnervogel (Flug): riesige Flügel, Blitze
b = Bild()
b.drei((14, 12), (0, 3), (3, 20), "f"); b.drei((18, 12), (32, 3), (29, 20), "f")
for i in range(3): b.linie(13, 13, 1 + i * 2, 5 + i * 5, "a", 1); b.linie(19, 13, 30 - i * 2, 5 + i * 5, "a", 1)
b.ell(16, 16, 6, 8, "a"); b.ell(16, 18, 3, 5, "c")
b.ell(16, 7, 4, 4, "a"); b.auge(14, 6); b.auge(17, 6)
b.drei((15, 9), (17, 9), (16, 13), "d")
b.linie(16, 2, 14, 0, "d", 1); b.linie(16, 2, 18, 0, "d", 1)
b.linie(14, 24, 12, 27, "d", 2); b.linie(12, 27, 15, 28, "d", 2); b.linie(15, 28, 13, 31, "d", 2)  # Blitz-Schwanz
b.linie(18, 24, 20, 27, "d", 2); b.linie(20, 27, 17, 28, "d", 2); b.linie(17, 28, 19, 31, "d", 2)
R[239] = (61, 35, 0, "Donnervogel", "🦅", "Flug", 74, ["Donnersturz", "Flug", 13, .9], ["Gewitterschrei", "Elektro", 13, .85],
          "(a = Gefieder, c = Brust, d = Blitze, f = Flügel)", {"a": "#3949ab", "b": "#1a237e", "c": "#c5cae9", "d": "#ffeb3b", "f": "#7986cb"}, b)
# 240 Schattentitan (Geist): riesige Kapuzengestalt mit Krone
b = Bild()
b.ell(16, 15, 11, 12, "a")
for x in range(5, 28, 4): b.drei((x, 24), (x + 4, 24), (x + 2, 31), "a")
b.ell(16, 12, 7, 7, "b")
b.ell(13, 12, 2, 1, "d"); b.ell(19, 12, 2, 1, "d")
b.rect(13, 16, 19, 16, "d")
for x in (9, 13, 16, 19, 23): b.drei((x - 2, 4), (x + 2, 4), (x, 0), "c")
b.rect(8, 3, 24, 4, "c")
b.linie(5, 15, 1, 20, "a", 3); b.linie(27, 15, 31, 20, "a", 3)
R[240] = (68, 35, 0, "Schattentitan", "👑", "Geist", 74, ["Titanenschatten", "Geist", 14, .85], ["Albtraumwelle", "Psycho", 12, .9],
          "(a = Schattenmantel, b = Kapuze, c = Krone, d = Leuchtaugen)", {"a": "#4527a0", "b": "#120a2e", "c": "#ffd54f", "d": "#e040fb"}, b)
# 241 Boxgigant (Kampf): stehender Riesenbär mit großen Handschuhen und Gürtel
b = Bild()
b.ell(16, 18, 9, 10, "a"); b.ell(16, 20, 5, 6, "c")
b.ell(16, 7, 6, 5, "a"); b.ell(11, 3, 2, 2, "a"); b.ell(21, 3, 2, 2, "a")
b.auge(13, 6); b.auge(18, 6); b.ell(16, 10, 2, 1, "c"); b.px(16, 9, "e")
b.ell(4, 13, 4, 4, "f"); b.ell(28, 13, 4, 4, "f"); b.linie(7, 15, 9, 18, "a", 3); b.linie(25, 15, 23, 18, "a", 3)
b.rect(7, 22, 25, 24, "d"); b.rect(14, 21, 18, 25, "c"); b.px(16, 23, "d")
b.rect(9, 26, 13, 31, "a"); b.rect(19, 26, 23, 31, "a")
R[241] = (80, 30, 0, "Boxgigant", "🥊", "Kampf", 76, ["Gigantenhaken", "Kampf", 14, .85], ["Meistergürtel", "Normal", 12, .9],
          "(a = Fell, c = Bauch/Schnalle, d = Gürtel, f = Boxhandschuhe)", {"a": "#8d6e63", "b": "#4e342e", "c": "#ffe082", "d": "#c62828", "f": "#e53935"}, b)
# 242 Uhrwerkkoloss (Stahl): runder Körper mit Zifferblatt, Zahnräder
b = Bild()
for cx, cy, r in ((6, 6, 5), (26, 6, 5), (27, 24, 4)):
    b.ell(cx, cy, r, r, "b")
    for dx, dy in ((r, 0), (-r, 0), (0, r), (0, -r)): b.px(cx + dx, cy + dy, "a")
    b.ell(cx, cy, 2, 2, "a")
b.ell(16, 16, 11, 11, "a"); b.ell(16, 16, 8, 8, "c")
for dx, dy in ((0, -7), (7, 0), (0, 7), (-7, 0)): b.px(16 + dx, 16 + dy, "b")
b.linie(16, 16, 16, 10, "b", 1); b.linie(16, 16, 20, 17, "d", 1)
b.auge(12, 13); b.auge(19, 13)
b.rect(9, 26, 13, 31, "a"); b.rect(19, 26, 23, 31, "a")
R[242] = (82, 30, 1, "Uhrwerkkoloss", "⚙️", "Stahl", 74, ["Zahnradwalze", "Stahl", 14, .85], ["Zeitsprung", "Psycho", 12, .9],
          "(a = Stahl, b = Zahnräder, c = Zifferblatt, d = Zeiger)", {"a": "#b0bec5", "b": "#546e7a", "c": "#fffde7", "d": "#e53935"}, b)
# 243 Gletscherbär (Eis): großer Eisbär auf vier Beinen mit Eiszacken auf dem Rücken
b = Bild()
b.ell(17, 17, 13, 8, "a")
for x in range(8, 27, 4): b.drei((x, 12), (x + 6, 12), (x + 3, 5 + (x % 8) // 2), "d")
b.ell(6, 16, 6, 5, "a"); b.ell(4, 11, 2, 2, "a"); b.auge(4, 14); b.px(1, 17, "e"); b.px(0, 17, "e")
for x in (7, 12, 21, 26): b.rect(x, 22, x + 3, 29, "a"); b.rect(x, 29, x + 3, 30, "c")
b.ell(17, 20, 9, 3, "c")
R[243] = (109, 30, 2, "Gletscherbär", "🐻‍❄️", "Eis", 78, ["Gletscherpranke", "Eis", 14, .85], ["Lawinenstoß", "Gestein", 12, .9],
          "(a = Fell, c = Schnee, d = Eiszacken)", {"a": "#eceff1", "b": "#90a4ae", "c": "#ffffff", "d": "#4fc3f7"}, b)
# 244 Urzeitnashorn (Gestein): riesiges Nashorn mit großem Horn und Steinplatten
b = Bild()
b.ell(19, 16, 12, 8, "a")
for x in range(11, 29, 5): b.drei((x, 10), (x + 4, 10), (x + 2, 5), "d")
b.ell(7, 16, 6, 5, "a")
b.drei((1, 15), (5, 15), (2, 3), "c"); b.drei((5, 12), (8, 12), (7, 7), "c")
b.auge(8, 14); b.px(3, 18, "b")
for x in (9, 14, 22, 27): b.rect(x, 22, x + 3, 30, "a"); b.rect(x, 30, x + 3, 30, "b")
b.linie(13, 18, 27, 18, "b", 1)
R[244] = (160, 32, 2, "Urzeitnashorn", "🦏", "Gestein", 80, ["Urzeithorn", "Gestein", 14, .85], ["Erdbebenrennen", "Kampf", 12, .9],
          "(a = Haut, c = Horn, d = Steinplatten)", {"a": "#78909c", "b": "#37474f", "c": "#fff8e1", "d": "#8d6e63"}, b)
# 245 Erdbebendrache (Drache): Drache, der mit Bohrhorn aus dem Boden kommt
b = Bild()
b.rect(0, 26, 31, 31, "d")
for x in (2, 8, 25, 29): b.ell(x, 25, 2, 2, "d")
b.linie(20, 27, 16, 15, "a", 7)
b.ell(14, 10, 8, 7, "a"); b.ell(13, 14, 5, 3, "c")
b.drei((10, 5), (16, 5), (12, -4), "f")
b.auge(10, 8); b.auge(16, 8)
b.rect(9, 14, 17, 14, "e")
b.drei((20, 8), (28, 3), (22, 13), "b"); b.drei((22, 16), (30, 13), (22, 21), "b")
for y in range(17, 26, 3): b.rect(16, y, 21, y, "c")
R[245] = (149, 32, 3, "Erdbebendrache", "🐉", "Drache", 76, ["Erdbebenbiss", "Gestein", 13, .9], ["Bohrdrachenwirbel", "Drache", 14, .85],
          "(a = Schuppen, b = Flügelzacken, c = Bauch, d = Erde, f = Bohrhorn)", {"a": "#6d4c41", "b": "#3e2723", "c": "#ffcc80", "d": "#8d6e63", "f": "#b0bec5"}, b)
# 246 Seekönigin (Wasser): Nixe mit Krone, großem Fischschwanz und Welle
b = Bild()
b.rect(0, 28, 31, 31, "f")
for x in range(0, 32, 6): b.ell(x + 3, 28, 3, 2, "f")
b.ell(16, 22, 6, 6, "a"); b.linie(16, 26, 24, 29, "a", 4); b.drei((22, 26), (31, 22), (30, 31), "a")
b.ell(16, 14, 5, 6, "c")
b.ell(16, 7, 5, 5, "c"); b.ell(16, 5, 6, 3, "d"); b.rect(10, 6, 12, 16, "d"); b.rect(20, 6, 22, 16, "d")
b.ell(16, 8, 3, 3, "c"); b.auge(14, 7); b.auge(17, 7); b.px(16, 10, "b")
for x in (12, 16, 20): b.drei((x - 2, 2), (x + 2, 2), (x, -2), "g")
b.rect(11, 2, 21, 2, "g")
b.linie(11, 14, 6, 19, "c", 2); b.linie(21, 14, 26, 9, "c", 2); b.linie(26, 9, 26, 1, "g", 1)  # Dreizack
b.px(25, 1, "g"); b.px(27, 1, "g")
for y in (19, 22, 25): b.rect(13, y, 19, y, "b")
R[246] = (199, 32, 5, "Seekönigin", "🧜", "Wasser", 76, ["Königinnenflut", "Wasser", 14, .85], ["Dreizackstrahl", "Licht", 12, .9],
          "(a = Fischschwanz, c = Haut, d = Haare, f = Welle, g = Gold)", {"a": "#26a69a", "b": "#00695c", "c": "#ffe0b2", "d": "#4fc3f7", "f": "#81d4fa", "g": "#ffd54f"}, b)

# ---- Bilder einbauen
out = ""
for i in sorted(R):
    vor, st, reg, name, emoji, typ, leben, a1, a2, info, f, bild = R[i]
    z = bild.zeilen(); assert len(z) == 32 and all(len(x) == 32 for x in z)
    out += "  %d: { // %s %s – RIESE (32 x 32 Pixel)\n    farben: %s,\n    bild: [\n%s    ],\n  },\n" % (i, name, info, json.dumps(f), "".join('      "%s",\n' % x for x in z))
q = "/Users/nio/dev/test/monsterspiel/monsterbilder.js"
t = open(q, encoding="utf-8").read(); assert "  239:" not in t
i0 = t.index("  238: {"); j = t.index("\n};\n", i0); t = t[:j + 1] + out + t[j + 1:]
open(q, "w", encoding="utf-8").write(t)
# ---- Monster-Daten einbauen
p = "/Users/nio/dev/test/monsterspiel/index.html"
s = open(p, encoding="utf-8").read()
neu = "  // --- noch mehr RIESEN: neue letzte Entwicklungen für schon vorhandene Monster\n"
for i in sorted(R):
    vor, st, reg, name, emoji, typ, leben, a1, a2, info, f, bild = R[i]
    m = re.search(r'\n(  \{ id: %d, name: [^\n]*)\n' % vor, s); zeile = m.group(1)
    assert "wird:" not in zeile and zeile.rstrip().endswith(","), zeile
    s = s.replace(zeile, zeile.rstrip() + " wird: { id: %d, stufe: %d }," % (i, st), 1)
    A = lambda a: 'A("%s", "%s", %d, %s)' % (a[0], a[1], a[2], a[3])
    neu += '  { id: %d, name: "%s", emoji: "%s", typ: "%s", leben: %d, selten: 0, region: %d, riesig: true,\n    attacken: [%s, %s] },\n' % (i, name, emoji, typ, leben, reg, A(a1), A(a2))
anker = "];\nfor (const m of MONSTER) m.region ??= 0;"
assert s.count(anker) == 1
s = s.replace(anker, neu + anker)
open(p, "w", encoding="utf-8").write(s)
for i in sorted(R): print(i, R[i][3]); print("\n".join(R[i][-1].zeilen()))
