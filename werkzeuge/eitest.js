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
 'var fenster=function(){return document.getElementById("fensterInhalt").innerHTML.replace(/<[^>]*>/g," ").replace(/\\s+/g," ").slice(0,200)};' +
'var M=function(id,st){return neuesMonster(id,st)};' +
'stand.dex.push(247); stand.team=[M(1,30),M(4,25),M(87,28)]; stand.partner=0; stand.lager=[];' +
'out.push("OK ✔ Brutstation " + JSON.stringify((function(){var n=NPCS.find(function(x){return x.id==="brutstation"});return {tx:n.tx,ty:n.ty,r:regionBei(n.tx,n.ty)}})()));' +
'out.push("Nester: " + MONSTERNESTER.map(function(n){return n.id+"@"+(n.platz?n.platz.tx+"/"+n.platz.ty+" G"+regionBei(n.platz.tx,n.platz.ty):"FEHLT")}).join(" "));' +
'out.push("Pools: " + EI_ARTEN.map(function(e){return e.id+"="+eiMonsterListe(e.id).length}).join(" ") + " | mythisch: " + eiMonsterListe("mythisch").map(function(i){return monsterMit(i).name}).join("/"));' +
'var z={}; for (var i=0;i<20000;i++){ var e=zufallsEi(GRAS_EI_GEWICHTE); z[e]=(z[e]||0)+1; } out.push("Gras 20000: " + JSON.stringify(z));' +
'stand.eier=[]; stand.brut=[]; grasEier.length=0; grasEier.push({tx:spieler.tx+1, ty:spieler.ty, ei:"episch", geboren:Date.now()});' +
'spieler.tx+=1; out.push("Ei aufheben: " + pruefeEiFund() + " Tasche " + JSON.stringify(stand.eier) + " | " + fenster().slice(0,90));' +
'var n=MONSTERNESTER[0]; spieler.tx=n.platz.tx; spieler.ty=n.platz.ty; stand.nester={};' +
'out.push("Nest: " + pruefeEiFund() + " " + fenster().slice(0,120));' +
'nestKampf(n.id); out.push("Kampf gegen Mutter: " + (kampf && kampf.nest) + " " + art(wild).name + " St " + wild.stufe + " | Fangen-Knopf? " + (typeof document.getElementById("kKnoepfe")!=="undefined"));' +
'var txt=nestBesiegt(n.id); out.push("Sieg: Tasche " + JSON.stringify(stand.eier) + " Nest voll? " + nestVoll(n)); kampf=null;' +
'out.push("Nest leer: " + pruefeEiFund() + " " + fenster().slice(0,90));' +
'stand.eier=["normal","legendaer","mythisch","selten"]; zeigeBrut(); out.push("BRUT: " + fenster().slice(0,160));' +
'eiInBrut(1); eiInBrut(1); eiInBrut(0); eiInBrut(0); out.push("Brut " + stand.brut.map(function(b){return b.ei+":"+monsterMit(b.art).name}).join(",") + " | Tasche " + JSON.stringify(stand.eier));' +
'var team0=stand.team.length; brutAbholen(0); out.push("zu früh: brut " + stand.brut.length);' +
'stand.brut[0].fertig=Date.now()-1; brutAbholen(0); out.push("Geschlüpft: " + fenster().slice(0,140) + " | team " + team0 + "->" + stand.team.length + " lager " + stand.lager.length);' +
'zeigeEier(); out.push("EIER: " + fenster().slice(0,200));' +
'aktualisiereHud(); out.push("Knopf: " + document.getElementById("eierKnopf").textContent);' +
'} catch(e) { out.push("FEHLER: " + e + " " + (e.line||"") + " " + (e.stack||"").split("\\n").slice(0,4).join(" < ")); } return out.join("\\n"); })();');
  ergebnis = 'OK ✔ ' + this.__test;
} catch(e) { ergebnis = 'FEHLER: ' + e + (e.line ? ' (Zeile ' + e.line + ')' : ''); }
ergebnis;
