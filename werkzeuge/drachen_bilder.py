# Dragi (261) und Drachno (262) – goldene Drachen nach den Zeichnungen vom Spieler (32 x 32 Pixel)
# Aufruf: python3 drachen_bilder.py  (ersetzt die beiden Einträge in monsterbilder.js oder fügt sie hinzu)
import json, re
_q = open("/Users/nio/dev/test/monsterspiel/werkzeuge/riesen2.py", encoding="utf-8").read()
exec(_q[:_q.index("R = {}")])  # nur die Bild-Klasse

# a = Gold, b = dunkles Gold (Mähne, Streifen), c = helles Gold (Hals/Bauch), d = Horn-Kugeln, f = Hörner, g = Nasenloch/Mund
FARBEN = {"a": "#ffc107", "b": "#e69500", "c": "#fff176", "d": "#5d4037", "f": "#ffe082", "g": "#8d6e00", "h": "#ffd54f", "j": "#b26a00"}

# ===== Dragi: ein richtiger kleiner Drache (Seitenansicht, Kopf nach links) – mit den Hörnern mit Kugeln,
#       dem großen Auge und der Zackenmähne von der Zeichnung, dazu 4 Beine, kleine Flügel und ein Schwanz mit Spitze
d = Bild()
# Schwanz: geschwungen nach rechts oben, mit Pfeilspitze
for (x, y, r) in ((24, 22, 2.2), (26, 23, 2), (28, 22, 1.8), (29, 20, 1.5), (30, 18, 1.3)): d.ell(x, y, r, r * 0.9, "a")
d.drei((28, 16), (31, 13), (31, 18), "b"); d.drei((28, 16), (31, 16), (27, 13), "b")
# hintere Beine (dahinter, etwas dunkler)
d.rect(12, 23, 13, 28, "j"); d.rect(21, 23, 22, 28, "j")
# Flügel auf dem Rücken (Fledermausflügel mit Knochen)
d.drei((15, 16), (21, 15), (22, 4), "h"); d.drei((21, 15), (22, 4), (28, 9), "h"); d.drei((21, 15), (28, 9), (26, 14), "h")
d.linie(15, 16, 22, 4, "b"); d.linie(22, 4, 28, 9, "b"); d.linie(22, 4, 24, 14, "b"); d.linie(22, 4, 26, 13, "b"); d.px(22, 3, "j"); d.px(29, 9, "j")
# Körper mit hellem Bauch
d.ell(18, 20, 8, 5, "a"); d.ell(17, 22.5, 6, 2.2, "c")
# vordere Beine mit Krallen
d.rect(13, 23, 15, 28, "a"); d.rect(22, 23, 24, 28, "a")
for x in (12, 14, 16): d.px(x, 29, "g")
for x in (21, 23, 25): d.px(x, 29, "g")
d.rect(12, 28, 16, 28, "a"); d.rect(21, 28, 25, 28, "a")
# Hals (gestreift wie auf der Zeichnung)
d.drei((6, 11), (12, 10), (14, 20), "a"); d.drei((6, 11), (14, 20), (10, 21), "a")
for y in (14, 16, 18): d.linie(8, y, 10, y + 1, "c")
# Kopf mit langer Schnauze
d.ell(8, 8, 4.5, 3.6, "a"); d.ell(3.2, 9.6, 3.2, 2.2, "a")
d.linie(1, 11, 7, 11, "g"); d.px(1, 8, "g")                                     # Maul und Nasenloch
d.px(3, 12, "w"); d.px(6, 12, "w")                                              # kleine Zähne
d.ell(8, 7, 2, 2, "w"); d.rect(8, 7, 9, 8, "e")                                 # großes Auge
d.linie(10, 5, 12, 1, "f"); d.linie(8, 5, 9, 1, "f")                            # zwei Hörner
d.ell(12.5, 1, 1.4, 1.4, "d"); d.ell(9, 0.8, 1.4, 1.4, "d")                     # Kugeln
# Zackenmähne hinten am Kopf und Hals, dann Stacheln über den Rücken
for (x, y) in ((12, 6), (13, 9), (13, 12), (14, 15)): d.drei((x, y), (x, y + 3), (x + 3, y + 2), "b")
for x in (17, 20, 23): d.drei((x, 15), (x + 2, 15), (x + 1, 13), "b")
dragi = d.zeilen()

# ===== Drachno: RIESE – lange, eckige Flügel nach beiden Seiten, Kopf oben in der Mitte, S-Schwanz nach unten
n = Bild()
def fluegel(pkte, felder):  # Flügel: helles Gold, dunkler Rand, eckige Felder wie auf der Zeichnung
    for i in range(1, len(pkte) - 1): n.drei(pkte[0], pkte[i], pkte[i + 1], "h")
    for i in range(len(pkte)): n.linie(*pkte[i], *pkte[(i + 1) % len(pkte)], "b")
    for x0, y0, x1, y1 in felder:
        n.rect(x0, y0, x1, y1, "b"); n.rect(x0 + 1, y0 + 1, x1 - 1, y1 - 1, "a")
fluegel([(13, 12), (13, 19), (6, 20), (0, 21), (2, 18), (7, 15)], [(7, 16, 11, 19), (2, 18, 5, 20)])     # links, Spitze nach unten links
fluegel([(17, 12), (17, 20), (24, 17), (29, 12), (31, 4), (26, 10), (21, 12)], [(18, 13, 22, 18), (23, 11, 27, 15)])  # rechts, Spitze nach oben
n.px(31, 3, "j"); n.px(30, 3, "j"); n.px(24, 9, "j"); n.px(25, 8, "j")          # Krallen
# Schwanz: S-Kurve nach unten
for (x, y) in ((16, 21), (17, 23), (16, 25), (14, 26), (12, 27), (12, 28), (13, 29), (15, 30), (18, 30)):
    n.ell(x, y, 2, 1.6, "a")
n.drei((18, 29), (23, 30), (18, 31), "b")                                       # Schwanzspitze
n.ell(15, 16, 4, 5, "a"); n.ell(15, 17, 2.2, 3.2, "c")                          # Körper
n.drei((12, 13), (17, 13), (13, 7), "a")                                        # Hals
n.ell(12, 6, 4, 3.2, "a")                                                       # Kopf
n.ell(6.5, 7.5, 3.5, 2, "a"); n.linie(4, 9, 10, 9, "g"); n.px(4, 7, "g")        # Schnauze nach links, Maul, Nasenloch
n.ell(11.5, 5.5, 1.8, 1.8, "w"); n.rect(11, 5, 12, 6, "e")                      # Auge
n.linie(13, 3, 14, 1, "f"); n.linie(15, 4, 17, 2, "f")                          # Hörner
n.ell(14.5, 0.8, 1.2, 1.2, "d"); n.ell(17.5, 1.5, 1.2, 1.2, "d")
for y in (4, 7, 10): n.drei((15, y), (15, y + 3), (18, y + 2), "b")            # Zackenmähne
drachno = n.zeilen()

def eintrag(i, text, z):
    assert len(z) == 32 and all(len(r) == 32 for r in z)
    return "  %d: { // %s\n    farben: %s,\n    bild: [\n%s    ],\n  },\n" % (i, text, json.dumps(FARBEN), "".join('      "%s",\n' % r for r in z))
neu = eintrag(261, "Dragi – LEGENDÄR, Golddrache (gezeichnet vom Spieler)", dragi) + eintrag(262, "Drachno – LEGENDÄR, RIESE, Golddrache (gezeichnet vom Spieler)", drachno)
q = "/Users/nio/dev/test/monsterspiel/monsterbilder.js"
t = open(q, encoding="utf-8").read()
t = re.sub(r"  26[12]: \{ // Dra.*?\n  \},\n", "", t, flags=re.S)  # alte Version weg
i0 = t.index("  248: {"); j = t.index("\n};\n", i0)
t = t[:j + 1] + neu + t[j + 1:]
open(q, "w", encoding="utf-8").write(t)
print("\n".join(dragi)); print(); print("\n".join(drachno))
