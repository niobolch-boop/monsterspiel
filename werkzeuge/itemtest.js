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
var speicher={ monsterspiel: JSON.stringify({ starter: 1, heimat: 0, team: [{art:1,lp:24,stufe:3,ep:0}], partner: 0, dex: [1], schritte: 50, tx: 150, ty: 400, zuhause: {tx:150,ty:400}, kartenVersion: 2 }) }; var localStorage={ getItem:function(k){return speicher[k]||null;}, setItem:function(k,v){speicher[k]=v;}, removeItem:function(k){delete speicher[k];} };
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
  (0,eval)(mb + '\n' + code + '\n; var it = []; stand.muenzen = 1000; zeigeLaden(); kaufe("bonbons", 5); kaufe("beleber", 1); kaufe("schreck", 1); kaufe("meisterkugeln", 1); it.push("gekauft, übrig " + stand.muenzen); zeigeTasche(); var t0 = stand.team[0]; var st0 = t0.stufe; itemFuer("bonbons", 0); itemFuer("bonbons", 0); itemFuer("bonbons", 0); it.push("Bonbons: Stufe " + st0 + " → " + t0.stufe + ", " + monsterMit(t0.art).name + ", Attacken " + t0.attacken.join("+")); stand.team[0].lp = 0; itemFuer("beleber", 0); it.push("Beleber: LP " + stand.team[0].lp + "/" + maxLeben(stand.team[0])); benutzeItem("schreck"); it.push("Schreck " + stand.schreck + ", Chance " + begegnungsChance()); Object.keys(ITEMS).forEach(function(k){ itemBild(k); ITEM_BILDER[k].bild.forEach(function(z){ if (z.length !== 8) it.push("Bild " + k + " falsch"); }); }); var tt = neuesMonster(1, 3); lerneAttacke(tt, "Glutwelle"); this.__lern = { items: it.join(" | "), glutfuchsLernt: lernliste(1).map(function(x){return x[0]+":"+x[1]}).join(", "), flammenwolfLernt: lernliste(11).map(function(x){return x[0]+":"+x[1]}).join(", "), st1: standardAttacken(1,1).join("+"), st5: standardAttacken(1,5).join("+"), st12: standardAttacken(1,12).join("+"), nachLernen: tt.attacken.join("+"), mitFeuer: MONSTER.filter(function(m){ return m.typ==="Feuer"; }).length, alleAttacken: Object.keys(ATTACKEN).length, teamAttacken: stand.team[0].attacken.join("+") }; this.__test={ kw: KW, kh: KH, stationen: STATIONEN.length, heil: HEILSTATIONEN.length, halte: HALTESTELLEN.map(function(h){return h.name+"("+h.region+")"}).join(", "), gleisKacheln: gleisRichtung.size, fahrt: (function(){ stand.muenzen=50; var vor=stand.muenzen; fahre(0, 1); return vor - stand.muenzen; })(), labore: LABORE.map(function(l){return l.region+":"+l.tx+","+l.ty}).join(" "), strassenMonster: strassenMonster.length, imKampf: !!kampf, npcs: NPCS.filter(function(n){return n.tx!=null}).length, alleNpcs: NPCS.length };');
  ergebnis = 'Spiel startet ohne Fehler ✔\n' + JSON.stringify(this.__lern, null, 1);
} catch(e) { ergebnis = 'FEHLER: ' + e + (e.line ? ' (Zeile ' + e.line + ')' : ''); }
ergebnis;
