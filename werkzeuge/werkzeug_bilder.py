# Werkzeug-Monster (293–313) nach den Zeichnungen vom Spieler + Werkzeugtitan (314), 32 x 32 Pixel.
# Aufruf: python3 werkzeug_bilder.py   (ersetzt/fügt die Einträge in monsterbilder.js ein)
import json, re, math
_q = open("/Users/nio/dev/test/monsterspiel/werkzeuge/riesen2.py", encoding="utf-8").read()
exec(_q[:_q.index("R = {}")])  # nur die Bild-Klasse

# Farben: grau und weiß (wie auf dem Blatt). a = Metall, b = dunkles Metall, c = helles Metall/weiß, d = Griff (dunkelgrau)
GRAU = {"a": "#9e9e9e", "b": "#5f6368", "c": "#eceff1", "d": "#424242"}
def farben(**extra): return {**GRAU, **extra}

def auge(b, x, y, r=2.2):  # großes rundes Auge wie auf der Zeichnung: dunkler Ring, weiß, Pupille mit Glanzpunkt
    r = max(r, 2.6) + 0.4
    b.ell(x, y, r + 1, r + 1, "d"); b.ell(x, y, r, r, "w")
    px, py = int(x), int(y)
    b.rect(px - 1, py - 1, px, py, "e"); b.px(px - 1, py - 1, "w")

def schraeg(b, x0, y0, x1, y1, c, dicke):  # dicke schräge Stange
    b.linie(x0, y0, x1, y1, c, dicke)

def gabel(b, x, y, w, r, c="a"):  # Maulschlüssel-Kopf: Ring mit Öffnung in Richtung w (Grad)
    b.ell(x, y, r, r, c)
    dx, dy = math.cos(math.radians(w)), math.sin(math.radians(w))
    for i in range(0, int(r) + 2):
        b.ell(x + dx * i, y + dy * i, r * 0.42, r * 0.42, ".")

B = {}
# ===== 1) Schlüssel-Familie
b = Bild()  # 293 Gabelini: kleiner Gabelschlüssel, schräg
schraeg(b, 9, 24, 21, 10, "a", 4); gabel(b, 22, 9, -45, 5); b.linie(10, 23, 20, 11, "c")
auge(b, 13, 19); auge(b, 18, 14)
B[293] = ("Gabelini – kleiner Gabelschlüssel", farben(), b)
b = Bild()  # 294 Doppelschlüssler: Schlüssel mit Gabel an beiden Enden
schraeg(b, 7, 25, 25, 7, "a", 4); gabel(b, 26, 6, -45, 5.5); gabel(b, 6, 26, 135, 5.5); b.linie(8, 23, 23, 8, "c")
auge(b, 12, 20); auge(b, 16, 16); auge(b, 20, 12)
B[294] = ("Doppelschlüssler – Doppelschlüssel", farben(), b)
b = Bild()  # 295 Kreuzschlüssor: X mit vier Gabeln, Gesicht in der Mitte
schraeg(b, 6, 6, 26, 26, "a", 4); schraeg(b, 26, 6, 6, 26, "a", 4)
for (x, y, w) in ((5, 5, -135), (27, 5, -45), (5, 27, 135), (27, 27, 45)): gabel(b, x, y, w, 5)
b.ell(16, 16, 6, 6, "a"); b.ell(16, 16, 5, 5, "c"); auge(b, 13.5, 15); auge(b, 18.5, 15); b.rect(14, 19, 18, 19, "b")
B[295] = ("Kreuzschlüssor – Kreuzschlüssel mit 4 Armen", farben(), b)

# ===== 2) Mess-Familie
def striche(b, pkte, n, c="b"):
    (x0, y0), (x1, y1) = pkte
    for i in range(n + 1):
        b.px(round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n), c)
b = Bild()  # 296 Geodreiecki: kleines Geodreieck
b.drei((5, 26), (27, 26), (16, 13), "c"); b.drei((10, 25), (22, 25), (16, 18), "a")
b.linie(5, 26, 27, 26, "b"); striche(b, ((7, 25), (25, 25)), 9)
auge(b, 13, 22, 1.8); auge(b, 19, 22, 1.8)
B[296] = ("Geodreiecki – kleines Geodreieck", farben(), b)
b = Bild()  # 297 Linealix: langes schräges Lineal
schraeg(b, 4, 24, 28, 10, "c", 6); schraeg(b, 4, 27, 28, 13, "b", 1)
for i in range(13): x = 5 + i * 2; y = round(23 - i * 14 / 12); b.px(x, y - 2, "b")
auge(b, 12, 20); auge(b, 20, 15)
B[297] = ("Linealix – Lineal", farben(), b)
b = Bild()  # 298 Wasserwaagon: Wasserwaage mit Luftblase
b.rect(2, 12, 29, 20, "a"); b.rect(2, 12, 29, 13, "c"); b.rect(2, 20, 29, 20, "b")
b.rect(13, 13, 18, 17, "f"); b.ell(15.5, 15, 1.8, 1.2, "g"); b.px(12, 14, "b"); b.px(19, 14, "b")
auge(b, 7, 16); auge(b, 24, 16)
b.rect(5, 21, 6, 25, "b"); b.rect(25, 21, 26, 25, "b")
B[298] = ("Wasserwaagon – Wasserwaage (f = grünes Wasser, g = Luftblase)", farben(f="#9ccc65", g="#f1f8e9"), b)

# ===== 3) Schrauben-Familie
b = Bild()  # 299 Nägelchen: kleiner Nagel (liegend) mit Augen oben und unten
b.rect(6, 15, 24, 17, "a"); b.rect(6, 15, 24, 15, "c"); b.drei((24, 14), (24, 18), (28, 16), "a")
b.rect(4, 11, 6, 21, "b"); b.rect(4, 11, 4, 21, "a")
auge(b, 12, 10); auge(b, 12, 22)
B[299] = ("Nägelchen – kleiner Nagel", farben(), b)
b = Bild()  # 300 Schraubolino: Schraube mit Gewinde
b.rect(6, 13, 23, 19, "a"); b.drei((23, 13), (23, 19), (29, 16), "a")
for x in range(7, 26, 3): b.linie(x, 13, x + 2, 19, "b")
b.rect(2, 9, 6, 23, "d"); b.rect(3, 15, 5, 17, "a")
auge(b, 13, 7); auge(b, 13, 25)
B[300] = ("Schraubolino – Schraube mit Gewinde", farben(), b)
b = Bild()  # 301 Propellor: dunkles Propeller-Kreuz mit Augen
b.ell(16, 16, 14, 14, "c"); b.ell(16, 16, 13, 13, ".")
for w in (45, 135, 225, 315):
    dx, dy = math.cos(math.radians(w)), math.sin(math.radians(w))
    for i in range(3, 13): b.ell(16 + dx * i, 16 + dy * i, 2.6 - i * 0.1, 2.6 - i * 0.1, "d")
b.ell(16, 16, 4, 4, "a"); b.ell(16, 16, 2, 2, "b")
auge(b, 9, 9); auge(b, 23, 23)
B[301] = ("Propellor – Propeller-Kreuz", farben(), b)

# ===== 4) Hammer-Familie
b = Bild()  # 302 Hämmerchen: Hammer mit Auge am Kopf
schraeg(b, 11, 27, 18, 13, "f", 3); b.linie(12, 26, 17, 15, "g")
b.rect(9, 7, 25, 13, "a"); b.rect(9, 7, 25, 8, "c"); b.rect(9, 13, 25, 13, "b"); b.rect(23, 6, 26, 14, "b")
auge(b, 14, 10)
B[302] = ("Hämmerchen – kleiner Hammer (f = Holzstiel)", farben(f="#8d6e63", g="#bcaaa4"), b)
b = Bild()  # 303 Dreherich: Schraubenzieher, schräg
schraeg(b, 18, 14, 28, 4, "a", 2); b.px(28, 3, "b"); b.px(29, 3, "b")
schraeg(b, 5, 27, 18, 14, "d", 6); schraeg(b, 6, 26, 17, 15, "f", 2)
auge(b, 11, 20)
B[303] = ("Dreherich – Schraubenzieher (f = Griff-Streifen)", farben(f="#757575"), b)
b = Bild()  # 304 Bohrmax: Bohrmaschine mit Bohrer
b.rect(6, 8, 23, 16, "a"); b.rect(6, 8, 23, 9, "c"); b.rect(6, 16, 23, 16, "b")
b.rect(23, 10, 26, 14, "b"); b.linie(26, 12, 31, 12, "c"); b.px(28, 11, "b"); b.px(30, 13, "b")
b.rect(9, 16, 15, 27, "d"); b.rect(8, 26, 16, 29, "b"); b.rect(15, 18, 16, 20, "a")
auge(b, 13, 12); auge(b, 19, 12)
B[304] = ("Bohrmax – Bohrmaschine", farben(), b)

# ===== 5) Säge-Familie
b = Bild()  # 305 Kettensägling: ovaler Körper mit Sägeschwert
b.rect(16, 12, 31, 17, "c");
for x in range(16, 31, 2): b.px(x, 11, "b"); b.px(x + 1, 18, "b")
b.ell(11, 15, 9, 7, "d"); b.ell(10, 13, 6, 3, "a")
b.ell(6, 7, 3, 2.5, "b"); b.ell(6, 7, 1.6, 1.2, "."); b.linie(6, 9, 9, 10, "b")
auge(b, 12, 15, 2.6)
B[305] = ("Kettensägling – Kettensäge", farben(), b)
b = Bild()  # 306 Akkusurr: Akkuschrauber
b.ell(15, 11, 9, 5, "d"); b.ell(13, 9, 5, 2, "a"); b.linie(24, 11, 30, 11, "c"); b.px(30, 10, "b")
b.rect(10, 15, 15, 25, "d"); b.rect(7, 25, 18, 29, "f"); b.rect(7, 25, 18, 25, "g"); b.rect(16, 16, 17, 18, "a")
auge(b, 15, 11, 2.4)
for (x, y) in ((4, 6), (3, 10), (5, 14)): b.px(x, y, "c")
B[306] = ("Akkusurr – Akkuschrauber (f = Akku)", farben(f="#757575", g="#bdbdbd"), b)
b = Bild()  # 307 Kreissägor: großes rundes Sägeblatt mit Körper
for i in range(24):
    w = math.radians(i * 15); b.drei((16 + 10 * math.cos(w - 0.13), 14 + 10 * math.sin(w - 0.13)), (16 + 10 * math.cos(w + 0.13), 14 + 10 * math.sin(w + 0.13)), (16 + 13 * math.cos(w), 14 + 13 * math.sin(w)), "b")
b.ell(16, 14, 11, 11, "c"); b.ell(16, 14, 9, 9, "a"); b.ell(16, 14, 3, 3, "b")
b.rect(6, 22, 26, 29, "d"); b.rect(6, 22, 26, 23, "a"); b.ell(4, 25, 3, 3, "d"); b.ell(28, 25, 3, 3, "d")
auge(b, 11, 26, 2); auge(b, 21, 26, 2)
B[307] = ("Kreissägor – Kreissäge", farben(), b)

# ===== 6) Ring-Familie
b = Bild()  # 308 Kügelchen: kleine weiße Kugel mit Auge
b.ell(16, 18, 10, 10, "c"); b.ell(12, 13, 3, 2.5, "w"); b.ell(19, 24, 6, 3, "a")
auge(b, 16, 18, 3.4)
B[308] = ("Kügelchen – kleine Kugel", farben(), b)
b = Bild()  # 309 Federling: gewundene Spiralfeder mit Auge
for i in range(6):
    y = 6 + i * 4
    b.ell(16, y + 2, 9, 2.4, "a"); b.ell(16, y + 2, 7.4, 1.2, ".")
    b.linie(8, y + 2, 24, y + 4, "b")
b.ell(16, 4, 4, 3, "c"); auge(b, 16, 4, 2.2)
B[309] = ("Federling – Spiralfeder", farben(), b)
b = Bild()  # 310 Ringolos: großer dunkler Ring (Reifen) mit Auge
b.ell(16, 16, 14, 14, "d"); b.ell(16, 16, 12, 12, "b"); b.ell(16, 16, 6, 6, "c"); b.ell(16, 16, 4.5, 4.5, ".")
for w in range(0, 360, 30): b.px(round(16 + 13 * math.cos(math.radians(w))), round(16 + 13 * math.sin(math.radians(w))), "a")
auge(b, 16, 16, 3.2)
B[310] = ("Ringolos – großer Ring", farben(), b)

# ===== 7) Scheren-Familie
b = Bild()  # 311 Pinzetti: Pinzette (A-Form) mit Auge
b.linie(8, 26, 15, 6, "a", 3); b.linie(24, 26, 17, 6, "a", 3); b.rect(14, 4, 18, 7, "b")
b.linie(9, 25, 15, 8, "c")
auge(b, 16, 13)
B[311] = ("Pinzetti – Pinzette", farben(), b)
b = Bild()  # 312 Scherix: Schere mit einem Auge im Griff
b.linie(5, 5, 22, 20, "c", 3); b.linie(5, 13, 18, 16, "c", 3); b.ell(16.5, 17, 1.5, 1.5, "b")
b.ell(24, 23, 5, 5, "d"); b.ell(24, 23, 3, 3, "c"); b.ell(15, 24, 4, 4, "d"); b.ell(15, 24, 2.3, 2.3, "c")
auge(b, 24, 23, 2.2)
B[312] = ("Scherix – Schere", farben(), b)
b = Bild()  # 313 Scherenkönig: große Schere mit Augen in beiden Griffen
b.linie(2, 3, 20, 19, "c", 4); b.linie(2, 15, 18, 18, "c", 4); b.linie(3, 4, 19, 18, "a"); b.ell(17, 18, 2, 2, "b")
b.ell(25, 24, 6.5, 6.5, "d"); b.ell(25, 24, 4.4, 4.4, "c"); b.ell(13, 26, 5.5, 5.5, "d"); b.ell(13, 26, 3.6, 3.6, "c")
auge(b, 25, 24, 2.6); auge(b, 13, 26, 2.2)
b.drei((19, 13), (24, 8), (22, 14), "b")
B[313] = ("Scherenkönig – große Schere", farben(), b)

# ===== 314 Werkzeugtitan (RIESE, LEGENDÄR): Roboter aus allen 7 Werkzeugen
b = Bild()
for i in range(16):  # Kreissäge als Heiligenschein hinter dem Kopf
    w = math.radians(i * 22.5); b.drei((16 + 7 * math.cos(w - 0.2), 6 + 7 * math.sin(w - 0.2)), (16 + 7 * math.cos(w + 0.2), 6 + 7 * math.sin(w + 0.2)), (16 + 9 * math.cos(w), 6 + 9 * math.sin(w)), "b")
b.ell(16, 6, 7, 6, "c")
b.rect(11, 3, 21, 10, "a"); b.rect(11, 3, 21, 4, "c"); b.rect(12, 6, 15, 8, "f"); b.rect(17, 6, 20, 8, "f"); b.px(13, 6, "w"); b.px(18, 6, "w")
b.rect(14, 10, 17, 11, "b")
b.rect(9, 12, 23, 22, "g"); b.rect(9, 12, 23, 13, "h"); b.rect(9, 22, 23, 22, "d")  # Werkzeugkasten als Brust
b.rect(14, 11, 18, 12, "d")
schraeg(b, 11, 15, 21, 21, "c", 2); schraeg(b, 21, 15, 11, 21, "c", 2); b.ell(16, 18, 2, 2, "f")  # Kreuzschlüssel auf der Brust
b.rect(3, 12, 8, 15, "a"); b.rect(1, 15, 4, 25, "a"); b.rect(0, 24, 6, 28, "b"); b.rect(0, 24, 6, 24, "c")  # linker Arm: Hammer
b.rect(24, 12, 28, 15, "a"); b.linie(28, 15, 31, 22, "c", 2); b.linie(28, 15, 25, 23, "c", 2); b.ell(30, 24, 2, 2, "d"); b.ell(25, 25, 2, 2, "d")  # rechter Arm: Schere
b.rect(10, 23, 14, 28, "a"); b.rect(18, 23, 22, 28, "a")  # Beine: Schrauben
for y in (24, 26): b.linie(10, y, 14, y + 1, "b"); b.linie(18, y, 22, y + 1, "b")
b.rect(8, 28, 15, 31, "d"); b.rect(17, 28, 24, 31, "d"); b.rect(8, 28, 15, 28, "a"); b.rect(17, 28, 24, 28, "a")
B[314] = ("Werkzeugtitan – LEGENDÄR, RIESE, aus allen 7 Werkzeug-Monstern (f = leuchtende Augen, g = roter Werkzeugkasten)", farben(f="#40c4ff", g="#d32f2f", h="#ef5350"), b)

q = "/Users/nio/dev/test/monsterspiel/monsterbilder.js"
t = open(q, encoding="utf-8").read()
t = re.sub(r"  (29[3-9]|30[0-9]|31[0-4]): \{ // .*?\n  \},\n", "", t, flags=re.S)  # alte Version weg
out = ""
for i in sorted(B):
    text, f, bild = B[i]
    z = bild.zeilen()
    assert len(z) == 32 and all(len(r) == 32 for r in z)
    out += "  %d: { // %s\n    farben: %s,\n    bild: [\n%s    ],\n  },\n" % (i, text, json.dumps(f, ensure_ascii=False), "".join('      "%s",\n' % r for r in z))
i0 = t.index("  292: {"); j = t.index("\n};\n", i0)
t = t[:j + 1] + out + t[j + 1:]
open(q, "w", encoding="utf-8").write(t)
print("ok", len(B))
