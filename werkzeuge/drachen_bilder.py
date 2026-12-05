# Dragi (261) und Drachno (262) – goldene Drachen nach den Zeichnungen vom Spieler (32 x 32 Pixel)
# Aufruf: python3 drachen_bilder.py  (ersetzt die beiden Einträge in monsterbilder.js oder fügt sie hinzu)
import json, re
_q = open("/Users/nio/dev/test/monsterspiel/werkzeuge/riesen2.py", encoding="utf-8").read()
exec(_q[:_q.index("R = {}")])  # nur die Bild-Klasse

# a = Gold, b = dunkles Gold (Mähne, Streifen), c = helles Gold (Hals/Bauch), d = Horn-Kugeln, f = Hörner, g = Nasenloch/Mund
FARBEN = {"a": "#ffc107", "b": "#e69500", "c": "#fff176", "d": "#5d4037", "f": "#ffe082", "g": "#8d6e00", "h": "#ffd54f", "j": "#b26a00"}

# ===== Dragi: Kopf nach links (wie gezeichnet), Hörner mit Kugeln, großes Auge, Zackenmähne, gestreifter Hals
d = Bild()
d.linie(26, 25, 30, 19, "a", 2); d.px(30, 18, "b"); d.px(31, 18, "b")          # Schwanz
d.ell(20, 25, 7, 5, "a"); d.ell(19, 27, 4, 2.5, "c")                            # Körper mit hellem Bauch
d.rect(14, 28, 16, 30, "a"); d.rect(21, 28, 23, 30, "a")                        # Beine
d.rect(13, 30, 16, 31, "b"); d.rect(20, 30, 23, 31, "b")
d.drei((12, 14), (19, 14), (17, 24), "a"); d.drei((12, 14), (17, 24), (13, 24), "a")  # Hals
d.drei((17, 13), (21, 13), (19, 25), "a")                                       # Nacken (keine Lücke zur Mähne)
for y in (16, 18, 20, 22): d.rect(13, y, 16, y, "c")                            # Streifen am Hals (wie die Leiter auf dem Bild)
d.ell(13, 10, 7, 5.5, "a")                                                      # Kopf
d.ell(5, 12, 4, 3.5, "a")                                                       # Schnauze nach links
d.linie(2, 14, 9, 15, "g")                                                      # Maul
d.px(3, 11, "g")                                                                # Nasenloch
d.ell(12, 9, 2.6, 2.6, "w"); d.rect(12, 9, 13, 10, "e")                         # großes Auge
d.linie(14, 5, 15, 1, "f", 2); d.linie(17, 6, 19, 2, "f", 2)                    # zwei Hörner
d.ell(15.5, 1.5, 1.6, 1.6, "d"); d.ell(19.5, 2.5, 1.6, 1.6, "d")                # Kugeln oben drauf
for i, y in enumerate(range(6, 23, 3)):                                         # Zackenmähne hinten am Kopf und Hals
    x = 19 + (i if i < 3 else 2 - (i - 3) // 2)
    d.drei((x, y), (x, y + 3), (x + 4, y + 2), "b")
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
