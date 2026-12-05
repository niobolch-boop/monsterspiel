(function(){ try { var st = document.createElement("style"); st.textContent = "*{animation:none!important;transition:none!important}"; document.head.appendChild(st); Element.prototype.animate = function(){ return { finished: Promise.resolve(), cancel: function(){}, play: function(){}, pause: function(){} }; };
  stand.starter = 1; stand.heimat = 0; stand.gebiete = [0,1,2,3,4,5]; stand.uhr = 22*60;
  stand.team = [neuesMonster(13, 18)]; stand.partner = 0; stand.dex = [1];
  var ziel = null;
  for (var ty = 320; ty < 560 && !ziel; ty++) for (var tx = 380; tx < 780; tx++) if (artBei(tx, ty) === ART.STRASSE && regionBei(tx, ty) === 3) { ziel = {tx: tx, ty: ty}; break; }
  spieler.tx = ziel.tx; spieler.ty = ziel.ty;
  starteKampf([neuesMonster(176, 12)], null, "Eine wilde <b>Orchidelle</b> springt aus dem Gras!");
  return JSON.stringify(kampfUmgebung());
} catch (e) { return "FEHLER " + e; } })()
