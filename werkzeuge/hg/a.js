(function(){ try {
  stand.starter = 1; stand.heimat = 0; stand.gebiete = [0,1,2,3,4,5]; stand.uhr = 700;
  stand.team = [neuesMonster(1, 30)]; stand.partner = 0; stand.dex = [1];
  var ziel = null;
  for (var ty = 20; ty < 840 && !ziel; ty++) for (var tx = 10; tx < 790; tx++) if (artBei(tx, ty) === ART.STRASSE && regionBei(tx, ty) === 0) { ziel = {tx: tx, ty: ty}; break; }
  spieler.tx = ziel.tx; spieler.ty = ziel.ty;
  starteKampf([neuesMonster(37, 20)], null, "Test");
  var fertig = function(){ document.getAnimations().forEach(function(a){ try { a.finish(); } catch(e){} }); };
  [200, 500, 900, 1300].forEach(function(t){ setTimeout(fertig, t); });
  setTimeout(function(){ spieleAttacke({ name: "Flammenbiss", typ: "Feuer", kraft: 9 }, "p"); }, 1600);
  setTimeout(function(){ document.getAnimations().forEach(function(a){ var t = a.effect.getTiming(); a.pause(); a.currentTime = (t.delay || 0) + t.duration * 0.55; }); }, 1700);
  return JSON.stringify(kampfUmgebung()) + " " + attackenArt({name:"Flammenbiss"}) + " v" + attackenWerte("Flammenbiss").variante;
} catch (e) { return "FEHLER " + e; } })()
