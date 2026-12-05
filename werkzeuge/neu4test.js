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
  (0,eval)(mb + '\n' + code + '\n;this.__test=(function(){ var out=[];' +
   'out.push("Gebiete " + JSON.stringify(stand.gebiete) + ", nötig " + schritteFuerNeuesGebiet());' +
   'stand.schritte = 4000; out.push("Tram gesperrt bei 4000: " + fahrtGesperrt({region:2},{region:0}));' +
   'stand.schritte = 5000; out.push("frei bei 5000: " + !fahrtGesperrt({region:2},{region:0})); gebietBetreten(0); out.push("jetzt " + JSON.stringify(stand.gebiete) + ", nötig " + schritteFuerNeuesGebiet() + ", gesperrt Gebiet 1: " + fahrtGesperrt({region:2},{region:1}) + ", zurück in 0: " + !fahrtGesperrt({region:2},{region:0}));' +
   'aktualisiereHud(); out.push("HUD: " + document.getElementById("schritte").textContent);' +
   'stand.dex = [1,2,3]; lauerer.length = 0; naechsterLauerer = 0; for (var i=0;i<30;i++){ naechsterLauerer = 0; bandeTick(uhr + i); } out.push("Bande bei 3 Monstern: " + lauerer.length + ", Straßenkampf " + !!strassenKampf);' +
   'stand.dex = MONSTER.slice(0,25).map(function(m){return m.id}); for (var i=0;i<60 && !strassenKampf;i++){ naechsterLauerer = 0; bandeTick(uhr + i); } out.push("bei 25 Monstern: Lauerer " + lauerer.length + ", Straßenkampf " + (strassenKampf ? strassenKampf.gegner.name + " @" + strassenKampf.tx + "," + strassenKampf.ty + " Straße " + (artBei(strassenKampf.tx, strassenKampf.ty) === ART.STRASSE) : "keiner"));' +
   'if (strassenKampf) { zeichneStrassenKampf(strassenKampf.tx*48-300, strassenKampf.ty*48-300, 48, 1234, strassenKampf.tx, strassenKampf.ty); out.push("blockiert: " + strassenKampfBei(strassenKampf.sx, strassenKampf.sy)); spieler.tx = strassenKampf.tx; spieler.ty = strassenKampf.ty + 1; out.push("ruft: " + pruefeStrassenKampf()); strassenKampfFenster(); out.push("Fenster: " + (document.getElementById("fensterInhalt").innerHTML.indexOf("Straßenkampf") > 0)); stand.team=[neuesMonster(1,10)]; hilfImStrassenKampf(); out.push("Kampf läuft: " + !!kampf + ", weg: " + !strassenKampf); var v = stand.bande.siege; out.push("Sieg-Text: " + (bandeBesiegt(normalesBandenmitglied()) + strassenKampfDank()).replace(/<[^>]+>/g,"").slice(0,120)); }' +
   'stand.donut.mitglied = true; stand.donut.legendaer = true; stand.dex = MONSTER.slice(0,100).map(function(m){return m.id}); stand.team=[neuesMonster(1,10)]; donutGespraech("N"); out.push("Leg2: " + stand.donut.legendaer2 + " " + stand.team.map(function(t){return monsterMit(t.art).name+" St."+t.stufe+" "+t.attacken.join("/")}).join(", "));' +
   'out.push("Innenstadt wild: " + wildeMonster(3).length + ", Zoostadt wild: " + wildeMonster(2).length);' +
   'for (var id=158;id<=182;id++) monsterBildURL(id); out.push("Bilder ok");' +
   'return out.join(" | "); })();');
  ergebnis = 'OK ✔ ' + this.__test;
} catch(e) { ergebnis = 'FEHLER: ' + e + (e.line ? ' (Zeile ' + e.line + ')' : '') + (e.stack ? e.stack.slice(0,400) : ''); }
ergebnis;
