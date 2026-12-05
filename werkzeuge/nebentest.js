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
  (0,eval)(mb + '\n' + code + '\n;this.__test=(function(){ var out=[]; try {' + 'pausiert=false; drinnen=null; stand.fliegt=false; var team0=neuesMonster(1,20); stand.team=[team0]; stand.lager=[]; stand.dex=[1]; stand.muenzen=0; stand.neben={}; stand.nebenFunde=[];' +
 'var fenster=function(){return document.getElementById("fensterInhalt").innerHTML.replace(/<[^>]*>/g," ").replace(/\\s+/g," ").slice(0,140)};' +
 'out.push("Fundstellen: " + JSON.stringify(NEBEN_PLATZ));' +
 'var sprich=function(id){var n=NPCS.find(function(x){return x.id===id}); nebenGespraech(n); return fenster();};' +
 'var geh=function(f){var p=NEBEN_PLATZ[f]; spieler.tx=p.tx; spieler.ty=p.ty; var r=pruefeNebenFund(); return r;};' +
 'zeigeMeldung=function(m){out.push("   Meldung: " + m)};' +
 'out.push("KATZE 1: " + sprich("neben_gerda")); out.push("  sichtbar " + nebenSichtbar("mauzi")); geh("mauzi"); out.push("  Schritt " + stand.neben.katze); out.push("KATZE 2: " + sprich("neben_gerda")); out.push("  Team " + stand.team.map(function(t){return art(t).name}).join(","));' +
 'out.push("PAKETE 1: " + sprich("neben_pia")); geh("paket1"); geh("paket2"); out.push("  halb: " + sprich("neben_pia")); geh("paket3"); out.push("PAKETE 2: " + sprich("neben_pia"));' +
 'out.push("FUTTER 1: " + sprich("neben_ronja")); stand.tasche.traenke=1; out.push("  zu wenig: " + sprich("neben_ronja")); stand.tasche.traenke=3; out.push("FUTTER 2: " + sprich("neben_ronja") + " | Tränke übrig " + stand.tasche.traenke);' +
 'out.push("PYRAMIDE 1: " + sprich("neben_bernd")); nebenQuiz("pyramide",0,0); out.push("  " + fenster()); nebenQuizAntwort("pyramide",0,0,0); nebenQuizAntwort("pyramide",1,0,1); nebenQuizAntwort("pyramide",2,2,1); out.push("  falsch: " + fenster() + " Schritt " + stand.neben.pyramide);' +
 'nebenQuizAntwort("pyramide",0,0,0); nebenQuizAntwort("pyramide",1,1,1); nebenQuizAntwort("pyramide",2,2,2); out.push("  richtig: " + fenster() + " Schritt " + stand.neben.pyramide);' +
 'out.push("ROBOTER 1: " + sprich("neben_mira")); geh("schraube"); geh("akku"); geh("chip"); out.push("ROBOTER 2: " + sprich("neben_mira"));' +
 'out.push("Team/Lager: " + stand.team.concat(stand.lager).map(function(t){return art(t).name+" "+t.stufe}).join(", ") + " | Münzen " + stand.muenzen);' +
 'zeigeNebengeschichten(); out.push("Buch: " + fenster());' +
 'var nn=NPCS.filter(function(n){return n.id.indexOf("neben_")===0}); out.push("Plätze: " + nn.map(function(n){return n.id+"@"+n.tx+"/"+n.ty+" Gebiet "+regionBei(n.tx,n.ty)}).join(", "));' +
   '} catch(e) { out.push("FEHLER: " + e + " " + (e.line||"") + " " + (e.stack||"").split("\\n").slice(0,4).join(" < ")); } return out.join("\\n"); })();');
  ergebnis = 'OK ✔ ' + this.__test;
} catch(e) { ergebnis = 'FEHLER: ' + e + (e.line ? ' (Zeile ' + e.line + ')' : ''); }
ergebnis;
