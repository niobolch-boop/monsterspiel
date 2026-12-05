#!/bin/zsh
# Foto von der Karte in Firefox: ff_karte.sh <name> <tx> <ty> <uhrzeit-minuten>
cd /Users/nio/dev/test/monsterspiel
python3 - "$1" "$2" "$3" "$4" <<'PY'
import sys
name, tx, ty, uhr = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
s = open("Monsterspiel.html", encoding="utf-8").read()
vor = '<script>try { localStorage.setItem("monsterspiel", JSON.stringify({ starter: 1, heimat: 0, gebiete: [0,1,2,3,4,5,6], team: [{art: 1, stufe: 25, lp: 90, ep: 0}], partner: 0, dex: [1,247], kitStory: {start: true}, schritte: 30000, kartenVersion: 3, uhr: %d, muenzen: 50, tx: %d, ty: %d, zuhause: {tx: %d, ty: %d}, adresse: "x" })); } catch (e) {}</script>\n' % (uhr, tx, ty, tx, ty)
nach = '<script>try { schliesseFenster(); spieler.tx = %d; spieler.ty = %d; document.getElementById("meldung").hidden = true; document.body.insertAdjacentHTML("beforeend", "<div style=\"position:fixed;top:120px;left:10px;background:white;font:20px monospace;z-index:99999\">" + NPCS.filter(function(n){return n.id.indexOf("kitstory_")===0}).map(function(n){return n.id+" "+n.tx+"/"+n.ty}).join("<br>") + "</div>"); } catch (e) {}</script>\n' % (tx, ty)
i = s.index("<body>") + 6; j = s.rindex("</body>")
open("werkzeuge/hg/%s.html" % name, "w", encoding="utf-8").write(s[:i] + vor + s[i:j] + nach + s[j:])
PY
P=$(mktemp -d /private/tmp/claude-504/ffprofil.XXXX)
/Applications/Firefox.app/Contents/MacOS/firefox --headless --no-remote --profile "$P" --window-size 1200,860 --screenshot $PWD/werkzeuge/hg/$1.png "file://$PWD/werkzeuge/hg/$1.html" > /dev/null 2>&1 &
pid=$!; for i in $(seq 1 60); do sleep 1; kill -0 $pid 2>/dev/null || break; done; kill $pid 2>/dev/null
rm -rf "$P"; echo "Foto: werkzeuge/hg/$1.png"
