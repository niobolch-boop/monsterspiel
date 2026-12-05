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
  (0,eval)(mb + '\n' + code + '\n;this.__test={ kw: KW, kh: KH, stationen: STATIONEN.length, heil: HEILSTATIONEN.length, bande: (function(){ var out = [];  var tuer = HAUS_EINGAENGE.filter(function(h){ return h.region === 2; })[0];  var l = setzeLauerer(tuer, 0); out.push("Lauerer gesetzt: " + !!l);  spieler.tx = l.tx + 1; spieler.ty = l.ty; out.push("springt hervor: " + pruefeBande());  bandenHerausforderung(l); out.push("Kapitel nach erstem Treffen: " + stand.bande.kapitel);  var stufen = [];  for (var i = 0; i < 12; i++) { var g = naechsterGegner(); stufen.push((g.boss ? g.id.toUpperCase() : g.team.length) + "@" + bandenStufe(g.plus)); bandeBesiegt(g); }  out.push("Gegner nacheinander: " + stufen.join(" "));  out.push("Kapitel am Ende: " + stand.bande.kapitel + ", Bosse: " + Object.keys(stand.bande.bosse).join("+"));  bandeAktuell = setzeLauerer(tuer, 0); kaempfeGegenBande(); out.push("Kampf gestartet: " + !!kampf + ", Gegner-Stufe " + wild.stufe + " " + monsterMit(wild.art).name);  zeigeGeschichte(); out.push("Geschichte zeigt " + (document.getElementById("fensterInhalt").innerHTML.match(/<h3>/g) || []).length + " Kapitel");  return out.join(" | "); })(),  zoo: (function(){ var hs = HEILSTATIONEN.filter(function(h){return h.region===2}).length, lb = LABORE.filter(function(l){return l.region===2}).length, np = NPCS.filter(function(n){return n.region===2 && n.tx!=null}).length, st = STATIONEN.filter(function(s){return regionBei(s.tx,s.ty)===2}).length, laden = STATIONEN.filter(function(s){return s.laden}).map(function(s){return s.name+"@"+regionBei(s.tx,s.ty)}).join("+"), hier = regionBei(spieler.tx, spieler.ty), sm = strassenMonster.map(function(m){return monsterMit(m.art).name}).join("+"), wald = artBei(700, 50); return "Heil " + hs + ", Labore " + lb + ", NPCs " + np + ", Fundstationen " + st + ", Läden " + laden + ", Spieler in Gebiet " + hier + ", Straßenmonster " + sm + ", Nordost=" + (wald === ART.RAND ? "Wald" : wald); })(), halte: HALTESTELLEN.map(function(h){return h.name+"("+h.region+")"}).join(", "), gleisKacheln: gleisRichtung.size, fahrt: (function(){ stand.muenzen=50; var vor=stand.muenzen; fahre(0, 1); return vor - stand.muenzen; })(), labore: LABORE.map(function(l){return l.region+":"+l.tx+","+l.ty}).join(" "), strassenMonster: strassenMonster.length, imKampf: !!kampf, npcs: NPCS.filter(function(n){return n.tx!=null}).length, alleNpcs: NPCS.length };');
  ergebnis = 'Spiel startet ohne Fehler ✔ ' + JSON.stringify(this.__test);
} catch(e) { ergebnis = 'FEHLER: ' + e + (e.line ? ' (Zeile ' + e.line + ')' : ''); }
ergebnis;
