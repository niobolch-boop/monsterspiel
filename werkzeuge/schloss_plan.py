# Erzeugt den Grundriss vom Inneren des Karlsruher Schlosses (von oben gesehen, Norden oben).
# Wie das echte Schloss: Hauptgebäude mit Turm in der Mitte, zwei schräge Flügel wie ein Fächer.
import json
W, H = 67, 31
C = 33 # Mitte
boden = [[False] * W for _ in range(H)]
def flaeche(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): boden[y][x] = True
# Turmzimmer (rund) ganz oben in der Mitte
for y in range(H):
    for x in range(W):
        if ((x - C) / 4.6) ** 2 + ((y - 3.6) / 2.9) ** 2 <= 1: boden[y][x] = True
flaeche(C - 1, 6, C + 1, 8)      # Treppe zum Turm
flaeche(C - 12, 9, C + 12, 15)   # Thronsaal
flaeche(C - 2, 16, C + 2, 16)    # Durchgang
flaeche(C - 15, 9, C - 12, 12); flaeche(C + 12, 9, C + 15, 12)  # breite Durchgänge zu den Flügeln
flaeche(C - 8, 17, C + 8, 23)    # Eingangshalle
# die zwei schrägen Flügel (Gemäldegalerie links, Spiegelsaal mit Bibliothek rechts)
def wing(y): return round((y - 9) * 0.6)
for y in range(9, 29):
    k = wing(y)
    flaeche(C - 13 - k - 5, y, C - 13 - k, y)          # links
    flaeche(C + 13 + k, y, C + 13 + k + 5, y)          # rechts
plan = [[" "] * W for _ in range(H)]
for y in range(H):
    for x in range(W):
        if boden[y][x]: plan[y][x] = "."
        elif any(0 <= y + dy < H and 0 <= x + dx < W and boden[y + dy][x + dx] for dy in (-1, 0, 1) for dx in (-1, 0, 1)):
            plan[y][x] = "#"
def setze(x, y, ch): plan[y][x] = ch
setze(C, 24, "D")                                   # Eingang (unten in der Mitte)
for x in range(C - 1, C + 2): setze(x, 7, "x")              # Absperrung vor der Turmtreppe
setze(C, 3, "y")                                    # Kissen im Turm – hier schläft Karls Monster
setze(C, 10, "t"); setze(C, 11, "4")               # Thron und der Baron davor
for x in (C - 9, C - 5, C + 5, C + 9): setze(x, 10, "r")          # Ritterrüstungen
for (x, y) in ((C - 7, 18), (C + 7, 18), (C - 7, 22), (C + 7, 22)): setze(x, y, "s")  # Säulen
for y in range(17, 24): setze(C, y, "c")             # roter Teppich zum Thronsaal
setze(C, 16, "c")
for y in range(12, 16): setze(C, y, "c")
setze(C - 4, 19, "N"); setze(C + 4, 19, "5")               # Schlossführerin und Oin
setze(C - 11, 14, "3")                                   # Tagebuchseite 3 im Thronsaal
setze(C + 11, 14, "P"); setze(C + 11, 9, "P"); setze(C - 11, 9, "P")
# Galerie links: Teppich in der Mitte (dort leben Monster), Bilder an den Wänden, Seite 1 am Ende
for y in range(10, 28):
    k = wing(y); setze(C - 13 - k - 2, y, "~"); setze(C - 13 - k - 3, y, "~")
setze(C - 13 - wing(28) - 4, 28, "1")
# Spiegelsaal rechts: Teppich, Bücherregale, Seite 2 am Ende
for y in range(10, 28):
    k = wing(y); setze(C + 13 + k + 2, y, "~"); setze(C + 13 + k + 3, y, "~")
    if y % 3 == 0: setze(C + 13 + k + 5, y, "R")
setze(C + 13 + wing(28) + 4, 28, "2")
# Bilder (b) und Spiegel (m) in die Wände, die zum Raum zeigen
for y in range(H):
    for x in range(W):
        if plan[y][x] == "#" and y + 1 < H and plan[y + 1][x] not in ("#", " ") and (x * 7 + y) % 4 == 0:
            plan[y][x] = "b" if x < C else "m"
zeilen = ["".join(z) for z in plan]
print("\n".join(zeilen))
open("/Users/nio/dev/test/monsterspiel/werkzeuge/schloss_plan.json", "w").write(json.dumps(zeilen))
