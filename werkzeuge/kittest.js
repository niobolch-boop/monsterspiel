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
  (0,eval)(mb + '\n' + code + '\n;this.__test=(function(){ var out=[]; try {' + 'var K=REGION_KASTEN[6]; out.push("Gebiet 7: " + REGIONEN[6].name + " Kasten " + JSON.stringify(K) + " KW " + KW);' +
 'pausiert=false; drinnen=null; stand.fliegt=false; stand.gebiete=[0,1,2,3,4,5]; stand.schritte=99999; stand.heimat=0; stand.zuhause={tx:500,ty:600};' +
 'var y=150, x=K.x0-1; while (!(begehbar(x,y)&&begehbar(x+1,y)) && y<290) y++; spieler.tx=x; spieler.ty=y; spieler.ziel=null; out.push("Grenze bei " + x + "/" + y + " Gebiet links " + regionBei(x,y) + " rechts " + regionBei(x+1,y));' +
 'stand.dex=[1]; gedrueckteRichtung=function(){return "rechts"}; zeigeMeldung=function(m){out.push("   Meldung: " + m)}; bewege(0.01); out.push("ohne Glubschy: ziel " + JSON.stringify(spieler.ziel));' +
 'var h1=HALTESTELLEN[0]; out.push("Tram gesperrt (KIT): " + fahrtGesperrt(h1,{region:6}) + " | Teleport erlaubt: " + darfInGebiet(6));' +
 'stand.dex=[1,247]; bewege(0.01); out.push("mit Glubschy: ziel " + JSON.stringify(spieler.ziel)); bewege(1); out.push("jetzt Gebiet " + regionBei(spieler.tx,spieler.ty) + ", frei " + gebietFrei(6) + ", Teleport " + darfInGebiet(6));' +
 'var pool=MONSTER.filter(function(m){return m.region===6 && m.selten>0}).map(function(m){return m.name}); out.push("wild im KIT: " + pool.join(", "));' +
 'out.push("Ketten: " + [263,265,267,269,271,272].map(function(i){var m=monsterMit(i); return m.name+"→"+monsterMit(m.wird.id).name+" ("+m.wird.stufe+")"}).join(", "));' +
 'out.push("Animationen: " + MONSTER.filter(function(m){return m.id>=263}).map(function(m){return m.attacken.map(function(a){return a.name+":"+attackenArt(a)}).join(" ")}).join(" | "));' +
 'var mensa=HAUS_EINGAENGE.filter(function(h){return h.art==="mensa"})[0]; stand.team=[neuesMonster(1,30)]; stand.team[0].lp=1; stand.muenzen=50; betrete("mensa",0,mensa); zeigeMensa(mensa); esseInMensa("Pizza"); out.push("Mensa: LP " + stand.team[0].lp + "/" + maxLeben(stand.team[0]) + ", Münzen " + stand.muenzen);' +
 'out.push("drinnen: " + drinnen.art); verlasse();' +
 'var kitNpc=NPCS.filter(function(n){return n.region===6}); out.push("KIT-NPCs: " + kitNpc.length + ", ohne Platz: " + kitNpc.filter(function(n){return n.tx==null}).length);' +
 'var ids={}; NPCS.forEach(function(n){ids[n.id]=(ids[n.id]||0)+1}); out.push("doppelte NPC-ids: " + Object.keys(ids).filter(function(k){return ids[k]>1}).join(",") );' +
 'out.push("Raster: " + [263,268,273,274].map(function(i){return monsterRaster(i).length}).join(","));' +
   '} catch(e) { out.push("FEHLER: " + e + " " + (e.line||"") + " " + (e.stack||"").split("\\n").slice(0,4).join(" < ")); } return out.join("\\n"); })();');
  ergebnis = 'OK ✔ ' + this.__test;
} catch(e) { ergebnis = 'FEHLER: ' + e + (e.line ? ' (Zeile ' + e.line + ')' : ''); }
ergebnis;
