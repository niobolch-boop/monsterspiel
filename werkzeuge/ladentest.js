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
  (0,eval)(mb + '\n' + code + '\n;this.__test={ kw: KW, kh: KH, stationen: STATIONEN.length, heil: HEILSTATIONEN.length, haeuser: (function(){ var out = []; out.push(HAUS_EINGAENGE.length + " von " + BEKANNTE_HAEUSER.length + " Eingängen");  stand.muenzen = 500;  var fragenArten = {}; for (var q = 0; q < 60; q++) { var f = quizFrage(HAUS_EINGAENGE[0]); if (f.antworten.length !== 4 || f.antworten.indexOf(f.richtig) < 0) out.push("KAPUTTE FRAGE: " + f.text); fragenArten[f.text.slice(0, 18)] = 1; }  out.push(Object.keys(fragenArten).length + " verschiedene Fragen ok");  HAUS_EINGAENGE.forEach(function(h){ var raum = h.art === "markt" ? "laden" : h.art === "fahrschule" ? "schule" : h.art; betrete(raum, 0, h); zeichneInnen(0); aktualisiereHud();    var p = drinnen.raum.plan, ny = p.findIndex(function(z){ return z.indexOf("N") >= 0; }), nx = p[ny].indexOf("N"), unter = p[ny + 1][nx];    spieler.tx = nx; spieler.ty = ny + (unter === "T" ? 2 : 1); spieler.richtung = "oben"; innenAktion();    var inhalt = document.getElementById("fensterInhalt").innerHTML;    if (h.art === "schule" || h.art === "fahrschule") { naechsteFrage(); var f = unterricht.frage; antworte(f.antworten.indexOf(f.richtig)); naechsteFrage(); antworte(unterricht.frage.antworten.indexOf(unterricht.frage.richtig)); naechsteFrage(); antworte(0); beendeUnterricht(); }    if (h.art === "hotel") schlafen(40, 7);    if (h.art === "kino") filmAnsehen(10);    schliesseFenster(); verlasse();    if (!inhalt) out.push("leer bei " + h.name); });  var sorte = {}; HAUS_EINGAENGE.filter(function(h){ return SORTIMENT[h.art] || h.art === "markt"; }).forEach(function(h){ betrete(h.art === "markt" ? "laden" : h.art, 0, h); hausAktion(h); sorte[h.name] = (document.getElementById("fensterInhalt").innerHTML.match(/class="item-zeile"/g) || []).length; kaufe((SORTIMENT[h.art] || ["kugeln"])[0], 1); schliesseFenster(); verlasse(); }); out.push("Läden (Anzahl Items): " + JSON.stringify(sorte)); out.push("Fahrrad-Führerschein: " + stand.fahrrad + ", Uhr nach Hotel: " + Math.floor(uhrzeit() / 60) + " Uhr, Münzen: " + stand.muenzen);  return out.join(" | "); })(),  zoo: (function(){ var hs = HEILSTATIONEN.filter(function(h){return h.region===2}).length, lb = LABORE.filter(function(l){return l.region===2}).length, np = NPCS.filter(function(n){return n.region===2 && n.tx!=null}).length, st = STATIONEN.filter(function(s){return regionBei(s.tx,s.ty)===2}).length, laden = STATIONEN.filter(function(s){return s.laden}).map(function(s){return s.name+"@"+regionBei(s.tx,s.ty)}).join("+"), hier = regionBei(spieler.tx, spieler.ty), sm = strassenMonster.map(function(m){return monsterMit(m.art).name}).join("+"), wald = artBei(700, 50); return "Heil " + hs + ", Labore " + lb + ", NPCs " + np + ", Fundstationen " + st + ", Läden " + laden + ", Spieler in Gebiet " + hier + ", Straßenmonster " + sm + ", Nordost=" + (wald === ART.RAND ? "Wald" : wald); })(), halte: HALTESTELLEN.map(function(h){return h.name+"("+h.region+")"}).join(", "), gleisKacheln: gleisRichtung.size, fahrt: (function(){ stand.muenzen=50; var vor=stand.muenzen; fahre(0, 1); return vor - stand.muenzen; })(), labore: LABORE.map(function(l){return l.region+":"+l.tx+","+l.ty}).join(" "), strassenMonster: strassenMonster.length, imKampf: !!kampf, npcs: NPCS.filter(function(n){return n.tx!=null}).length, alleNpcs: NPCS.length };');
  ergebnis = 'Spiel startet ohne Fehler ✔ ' + JSON.stringify(this.__test);
} catch(e) { ergebnis = 'FEHLER: ' + e + (e.line ? ' (Zeile ' + e.line + ')' : ''); }
ergebnis;
