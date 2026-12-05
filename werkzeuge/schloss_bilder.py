import json, sys
sys.path.insert(0, "/Users/nio/dev/test/monsterspiel/werkzeuge")
B = {}
def basis(i, name, farben, bild): B[i] = ("basis", name, farben, bild)
def wie(i, name, von, farben, dazu): B[i] = ("wie", name, von, farben, dazu)
L = "................"

# ===== Das mythische Monster von Karl (nach der Zeichnung): Zipfelmütze mit Bommel, große Augen, Schnabel, Flügel
basis(247, "Glubschy – MYTHISCH (c/d = gelb-grüne Mütze, g = Bommel, f = Schnabel, h = Körper, b = Flügel)",
      {"a": "#fce4ec", "b": "#ec407a", "c": "#43a047", "d": "#ffeb3b", "f": "#ff9800", "g": "#fffde7", "h": "#f48fb1"}, [
 ".......gg.......",
 "......gggg......",
 "......cddc......",
 ".....ccddcc.....",
 "....ddccddcc....",
 "...ccccddccdd...",
 "....aaaaaaaa....",
 "...aawwaawwaa...",
 "...aawe..ewaa...".replace("..", "aa"),
 "...aaaafffaaa...",
 "....aaaafaaa....",
 "..bb.hhhhhh.bb..",
 ".bbbhhhhhhhhbbb.",
 "..bbhhhhhhhhbb..",
 ".....hhhhhh.....",
 ".....ff..ff....."])

# ===== Schloss-Monster
basis(249, "Rüstling (a = Stahl, c = Visier, d = Federbusch)", {"a": "#b0bec5", "b": "#546e7a", "c": "#263238", "d": "#e53935"}, [
 L,
 ".........dd.....",
 "........ddd.....",
 ".....aaaad......",
 "....aaaaaaa.....",
 "...aaaaaaaaa....",
 "...acccccccb....",
 "...acwcccwcb....",
 "...aaaaaaaab....",
 "...a.a.a.a.b....",
 "....aaaaaab.....",
 "...aaaaaaaab....",
 "..aa.aaaaa.ab...",
 "....aa...aa.....",
 "...bbb...bbb....",
 L])
wie(250, "Schlossritter (f = Schild, g = Schwert)", 249, {"a": "#90a4ae", "b": "#37474f", "c": "#1a1a24", "d": "#ffd600", "f": "#1565c0", "g": "#eceff1"},
 ["", "", "", "", "", "", ".............g..", ".............g..", "ff...........g..", "fdf..........g..", "fff.........ggg.", ".f............g."])
basis(251, "Kerzenwicht (a = Wachs, d = Flamme, c = Kerzenhalter)", {"a": "#fff8e1", "b": "#d7ccc8", "c": "#ffca28", "d": "#ff9800"}, [
 ".......d........",
 "......ddd.......",
 "......dwd.......",
 ".......d........",
 ".......b........",
 ".....aaaaa......",
 ".....awaaw......",
 ".....aeaae......",
 ".....aaaaa......",
 ".....aabaa......",
 ".....aaaaa......",
 ".....aaaab......",
 "...ccccccccc....",
 "....ccccccc.....",
 "......ccc.......",
 ".....ccccc......"])
basis(252, "Kronleuchter (c = Gold, a = Kerzen, d = Flammen, f = Kristalle)", {"a": "#fff8e1", "b": "#b8860b", "c": "#ffca28", "d": "#ff9800", "f": "#b3e5fc"}, [
 ".......cc.......",
 ".......cc.......",
 "..d....cc....d..",
 ".ddd..dccd..ddd.",
 "..a...ddd....a..",
 "..a....a.....a..",
 "..cc..ccc...cc..",
 "...cccwcwcccc...",
 "....cceccecc....",
 ".....cccccc.....",
 "......cbbc......",
 "...f..f..f..f...",
 "...f..f..f..f...",
 "......ffff......",
 L, L])
basis(253, "Bildgeist (c = Goldrahmen, a = Geist, d = Bild-Hintergrund)", {"a": "#ede7f6", "b": "#b39ddb", "c": "#ffca28", "d": "#3e2723"}, [
 L,
 ".cccccccccccccc.",
 ".cdddddddddddd c".replace(" ", "c")[:16],
 ".cddddaaaadddc..".replace("c..", "dcc")[:16],
 ".cdddaaaaaadddc.",
 ".cdddawaawadddc.",
 ".cdddaeaaeadddc.",
 ".cdddaaaaaadddc.",
 ".cdddaabbaadddc.",
 ".cdddaaaaaadddc.",
 ".cddaaaaaaaaddc.",
 ".cddaadaadaaddc.",
 ".cddddddddddddc.",
 ".cccccccccccccc.",
 L, L])
wie(254, "Ahnengeist (f = Krone, g = Bart)", 253, {"a": "#f3e5f5", "b": "#9575cd", "c": "#ffb300", "d": "#1a237e", "f": "#ffd600", "g": "#bdbdbd"},
 ["", "", "", ".....f.f.f......", ".....fffff......", "", "", "", ".....gggggg.....", "......gggg......", ".......gg......."])
basis(255, "Teppichmotte (a = Flügel mit Teppich-Muster, c = Gold, b = Körper)", {"a": "#c62828", "b": "#4e342e", "c": "#ffd54f", "d": "#1565c0"}, [
 L, L,
 "...b........b...",
 "....b......b....",
 ".aaa..bbbb..aaa.",
 "acdca.bwwb.acdca",
 "adcda.bebb.adcda",
 "acdcaabbbbaacdca",
 ".aaaaabbbbaaaaa.",
 "..acaabbbbaaca..",
 "..aaa..bb..aaa..",
 "...a...bb...a...",
 L, L, L, L])
basis(256, "Teppichflieger (a = Teppich, c = Gold-Fransen, d = Muster)", {"a": "#b71c1c", "b": "#7f0000", "c": "#ffd54f", "d": "#1565c0"}, [
 L, L, L, L,
 "c.c.c.c.c.c.c.c.",
 "aaaaaaaaaaaaaaaa",
 "aadaadawwadaadaa",
 "adddaddaeddadddb",
 "aadaadaaaadaadab",
 "aaaaaaaaaaaaaabb",
 ".bbbbbbbbbbbbbb.",
 "c.c.c.c.c.c.c.c.",
 L, L, L, L])
basis(257, "Spiegelling (c = Silberrahmen, a = Spiegelglas, d = Griff)", {"a": "#b3e5fc", "b": "#4fc3f7", "c": "#cfd8dc", "d": "#8d6e63"}, [
 L,
 ".....cccccc.....",
 "....caaaaaac....",
 "...cawaaaaaac...",
 "...caawaaawac...",
 "...caaeaaaeac...",
 "...caaaaaaaac...",
 "...caaabbaaac...",
 "....caaaaaac....",
 ".....cccccc.....",
 ".......dd.......",
 ".......dd.......",
 ".......dd.......",
 "......dddd......",
 L, L])
wie(258, "Spiegelfürst (f = Krone, g = Juwelen)", 257, {"a": "#e1f5fe", "b": "#7e57c2", "c": "#ffd54f", "d": "#5d4037", "f": "#ffd600", "g": "#e91e63"},
 ["....f.f.f.f.....", "....fffffff.....", "", "", "", "", "", "", "", "", "", "......gddg......"])
basis(259, "Kronenmaus (a = Fell, c = Bauch, f = Krone)", {"a": "#bdbdbd", "b": "#757575", "c": "#f5f5f5", "d": "#f48fb1", "f": "#ffd600"}, [
 L, L, L,
 "......f.f.f.....",
 "......fffff.....",
 "...dd.......dd..",
 "..dbb.aaaaa.bbd.",
 "..dbbaaaaaaabbd.",
 "....awaaaawa....",
 "....aeaaaaea....",
 "....aaaddaaa....",
 ".....accccaaaa..",
 "....aacccca...a.",
 "....aaaaaaa..a..",
 ".....bb..bb.....",
 L])
basis(260, "Porzelline (a = Porzellan, c = Kleid, d = Wangen, f = Haare)", {"a": "#fafafa", "b": "#bdbdbd", "c": "#81d4fa", "d": "#f8bbd0", "f": "#ffe082"}, [
 L,
 ".....ffffff.....",
 "....ffaaaaff....",
 "....faaaaaaf....",
 "....fawaawaf....",
 "....faeaaeaf....",
 "....fdaaaadf....",
 ".....aabbaa.....",
 "......aaaa......",
 ".....cccccc.....",
 "....aaccccaa....",
 "....acccccca....",
 "...cccccccccc...",
 "..cccccccccccc..",
 "....aa....aa....",
 L])

# ===== Der Riese: Karlsruh – die Entwicklung (32 x 32), mit großer Mütze, ausgebreiteten Flügeln und Lichtkranz
_quelle = open("/Users/nio/dev/test/monsterspiel/werkzeuge/riesen2.py", encoding="utf-8").read()
exec(_quelle[:_quelle.index("R = {}")])  # nur das Mal-Programm (Bild-Klasse) übernehmen, nicht das Eintragen
b = Bild()
for i in range(10):  # Lichtstrahlen hinten
    import math
    w = i / 10 * math.pi * 2
    b.linie(16, 16, round(16 + math.cos(w) * 15), round(16 + math.sin(w) * 15), "g", 1)
b.drei((10, 17), (0, 9), (3, 25), "b"); b.drei((22, 17), (32, 9), (29, 25), "b")      # Flügel
for i in range(3): b.linie(10, 18, 1 + i * 2, 11 + i * 5, "j", 1); b.linie(22, 18, 31 - i * 2, 11 + i * 5, "j", 1)
b.ell(16, 21, 8, 9, "h"); b.ell(16, 23, 5, 6, "a")                                       # Körper
b.ell(16, 12, 7, 6, "a")                                                                  # Kopf
b.auge(12, 11); b.auge(18, 11); b.px(12, 11, "w"); b.px(18, 11, "w")
b.drei((14, 14), (18, 14), (16, 17), "f")                                                 # Schnabel
for y, x0, x1 in ((7, 8, 24), (6, 9, 23), (5, 10, 22), (4, 11, 21), (3, 12, 20), (2, 13, 18), (1, 14, 17)):  # Zipfelmütze
    for x in range(x0, x1 + 1): b.px(x, y, "c" if (x + y) // 2 % 2 else "d")
b.ell(16, 0.5, 2, 1.5, "g")                                                               # Bommel
b.rect(7, 8, 25, 8, "c")
b.rect(11, 29, 13, 30, "f"); b.rect(19, 29, 21, 30, "f")                                  # Füße
riese = b.zeilen()
riese = [z.replace("\0", ".") for z in riese]

out = ""
for i in sorted(B):
    e = B[i]
    if e[0] == "basis":
        _, name, f, bild = e
        assert len(bild) == 16, (i, len(bild))
        for z in bild: assert len(z) == 16, (i, z, len(z))
        out += "  %d: { // %s\n    farben: %s,\n    bild: [\n%s    ],\n  },\n" % (i, name, json.dumps(f), "".join('      "%s",\n' % z for z in bild))
    else:
        _, name, von, f, dazu = e
        for z in dazu: assert len(z) <= 16, (i, z)
        out += "  %d: { wie: %d, farben: %s, // %s\n    dazu: %s },\n" % (i, von, json.dumps(f), name, json.dumps(dazu))
assert len(riese) == 32 and all(len(z) == 32 for z in riese)
out += "  248: { // Karlsruh – MYTHISCH, RIESE (32 x 32 Pixel)\n    farben: %s,\n    bild: [\n%s    ],\n  },\n" % (
    json.dumps({"a": "#fce4ec", "b": "#f48fb1", "c": "#43a047", "d": "#ffeb3b", "f": "#ff9800", "g": "#fff59d", "h": "#ec407a", "j": "#c2185b"}),
    "".join('      "%s",\n' % z for z in riese))
q = "/Users/nio/dev/test/monsterspiel/monsterbilder.js"
t = open(q, encoding="utf-8").read()
assert "  247:" not in t
i0 = t.index("  246: {"); j = t.index("\n};\n", i0)
t = t[:j + 1] + out + t[j + 1:]
open(q, "w", encoding="utf-8").write(t)
print("ok", len(B) + 1); print("\n".join(riese))
