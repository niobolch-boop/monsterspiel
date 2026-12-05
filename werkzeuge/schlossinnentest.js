ObjC.import('Foundation');
function lies(p){ return $.NSString.stringWithContentsOfFileEncodingError(p,$.NSUTF8StringEncoding,null).js; }
// --- Mini-Browser: nur so viel, dass das Spiel starten kann
var leer = function(){}; var verlauf = { addColorStop: function(){} };
function Ctx(w,h){ this.w=w; this.h=h; }
['clip','closePath','fillRect','beginPath','moveTo','lineTo','fill','stroke','strokeRect','setLineDash','drawImage','fillText','strokeText','save','restore','translate','rotate','ellipse','arc'].forEach(function(n){ Ctx.prototype[n]=leer; });
Ctx.prototype.getImageData=function(x,y,w,h){ var d=new Uint8ClampedArray(w*h*4); for(var i=0;i<d.length;i++) d[i]=(i%4===3)?255:128; return { data: d }; }; Ctx.prototype.createImageData=function(w,h){ return { data: new Uint8ClampedArray(w*h*4) }; }; Ctx.prototype.putImageData=leer; Ctx.prototype.rect=leer; Ctx.prototype.closePath=leer;
function El(){ this.style={setProperty:function(){}}; this.dataset={}; this.innerHTML=''; this.textContent=''; this.hidden=false;
  this.classList={add:leer,remove:leer,toggle:leer}; this.width=0; this.height=0; }
El.prototype.getContext=function(){ return new Ctx(this.width,this.height); };
El.prototype.toDataURL=function(){ return 'data:'; };
El.prototype.addEventListener=leer; El.prototype.appendChild=leer; El.prototype.remove=leer; El.prototype.focus=leer;
El.prototype.querySelector=function(){ return new El(); };
El.prototype.getAnimations=function(){ return []; };
El.prototype.animate=function(){ return { finished: Promise.resolve(), cancel: leer }; };
El.prototype.getBoundingClientRect=function(){ return {left:0,top:0,width:100,height:100}; };
var elemente={};
var document = { createElement: function(){ return new El(); },
  getElementById: function(id){ return elemente[id] || (elemente[id]=new El()); },
  querySelectorAll: function(){ return []; } };
var speicher={ monsterspiel: JSON.stringify({ starter: 1, heimat: 2, team: [{art:89,lp:24,stufe:3,ep:0}], partner: 0, dex: [1], schritte: 50, tx: 550, ty: 400, zuhause: {tx:550,ty:400}, kartenVersion: 2 }) }; var localStorage={ getItem:function(k){return speicher[k]||null;}, setItem:function(k,v){speicher[k]=v;}, removeItem:function(k){delete speicher[k];} };
var window = this; var innerWidth=1200, innerHeight=800;
function addEventListener(){}
var bilder=0; function requestAnimationFrame(f){ if(bilder++<400){ uhr+=50; f(uhr); } }
var uhr=0; var performance={ now:function(){ return uhr; } };
function setTimeout(f){ } function clearTimeout(){}
function confirm(){ return false; } function Image(){ this.complete=false; } Ctx.prototype.scale=leer; Ctx.prototype.clearRect=leer; Ctx.prototype.createRadialGradient=function(){ return verlauf; }; Ctx.prototype.createLinearGradient=function(){ return verlauf; };
var location={ reload: leer };
var ergebnis='';
try {
  var KARTE; eval(lies("karte.js").replace("window.KARTE","KARTE"));
  var ORTE; eval(lies("orte.js").replace("window.ORTE","ORTE")); var BAHN; eval(lies("bahn.js").replace("window.BAHN","BAHN"));
  var h=lies('index.html'); var skripte=h.split('<script>'); var code=skripte[skripte.length-1].split('</script>')[0];
  var mb=lies('monsterbilder.js');
  (0,eval)(mb + '\n' + code + '\n;this.__test=(function(){ var out=[]; var plan = RAEUME.schloss.plan;' +
   'out.push("Plan " + plan[0].length + "x" + plan.length + ", alle Zeilen gleich lang: " + plan.every(function(z){return z.length===plan[0].length}) + ", Tür draußen: " + JSON.stringify(SCHLOSS_TUER));' +
   'betrete("schloss", 0); out.push("drinnen: " + drinnen.art + " Start " + spieler.tx + "," + spieler.ty);' +
   'function erreichbar() { var start = spieler.tx + "," + spieler.ty, gesehen = {}; gesehen[start] = 1; var q = [[spieler.tx, spieler.ty]];' +
   '  while (q.length) { var p = q.shift(); [[1,0],[-1,0],[0,1],[0,-1]].forEach(function(d){ var x=p[0]+d[0], y=p[1]+d[1], k=x+","+y; if (!gesehen[k] && begehbarInnen(x,y)) { gesehen[k]=1; q.push([x,y]); } }); }' +
   '  var ziele = {}; plan.forEach(function(z, y){ z.split("").forEach(function(ch, x){ if ("123456Nyx4".indexOf(ch) >= 0) { var nah = [[1,0],[-1,0],[0,1],[0,-1]].some(function(d){ return gesehen[(x+d[0])+","+(y+d[1])]; }); ziele[ch] = (ziele[ch] || nah) || nah; } }); }); return ziele; }' +
   'out.push("erreichbar vorher: " + JSON.stringify(erreichbar()));' +
   'schlossAktion("1"); out.push("Seite vor Führerin: " + stand.schloss.seiten.length);' +
   'schlossAktion("N"); out.push("Legende gehört: " + stand.schloss.gehoert);' +
   'schlossAktion("4"); out.push("Baron ohne Seiten: " + /warte/.test(document.getElementById("fensterInhalt").innerHTML));' +
   '["1","2","3"].forEach(function(c){ schlossAktion(c); }); out.push("Seiten: " + stand.schloss.seiten.join(","));' +
   'schlossAktion("4"); out.push("Baron mit Seiten zeigt Kampf-Knopf: " + /kaempfeGegenSchlossBaron/.test(document.getElementById("fensterInhalt").innerHTML));' +
   'stand.team = [neuesMonster(13, 30)]; stand.partner = 0; kaempfeGegenSchlossBaron(); out.push("Baron-Kampf: " + kampf.trainer.name + " mit " + kampf.gegner.length + " Monstern");' +
   'stand.besiegt["schloss-baron"] = true; kampf = null; out.push("erreichbar nachher: " + JSON.stringify(erreichbar()));' +
   'schlossAktion("y"); out.push("Kissen-Fenster: " + /Traum vorlesen/.test(document.getElementById("fensterInhalt").innerHTML));' +
   'weckeKarlsMonster(); out.push("Wildes Monster: " + monsterMit(wild.art).name + " St." + wild.stufe + " Attacken " + wild.attacken.join("/"));' +
   'stand.team.push(wild); schlossAktion("N"); out.push("Geschichte fertig: " + stand.schloss.fertig + ", Münzen " + stand.muenzen);' +
   'out.push("Lernliste 247: " + JSON.stringify(lernliste(247)) + " | 248: " + JSON.stringify(lernliste(248)));' +
   'var t = neuesMonster(247, 29); t.ep = 0; out.push("Heiler: " + JSON.stringify(ATTACKEN["Heiler"]) + " Ultra: " + JSON.stringify(ATTACKEN["Ultra-Lichtstrahl"]));' +
   'zeichneInnen(1234); stand.uhr = 22*60; out.push("Kampf-Hintergrund Schloss: " + JSON.stringify(kampfUmgebung())); kampfHintergrund(true); kampfHintergrund(false);' +
   'out.push("Schloss-Monster: " + MONSTER.filter(function(m){return m.gehege==="schloss" && m.selten>0}).map(function(m){return m.name}).join("+"));' +
   'zeigeNebengeschichten(); out.push("Buch: " + /Karls Traum/.test(document.getElementById("fensterInhalt").innerHTML));' +
   'for (var id=247;id<=260;id++) monsterBildURL(id); out.push("Bilder ok, Monster " + MONSTER.length);' +
   'return out.join("\\n"); })();');
  ergebnis = 'OK ✔ ' + this.__test;
} catch(e) { ergebnis = 'FEHLER: ' + e + (e.line ? ' (Zeile ' + e.line + ')' : '') + (e.stack ? e.stack.slice(0,300) : ''); }
ergebnis;
