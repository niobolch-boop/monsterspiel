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
'out.push("OK ✔ Items: " + Object.keys(ITEMS).length + " | Bilder fehlen: [" + Object.keys(ITEMS).filter(function(k){return !ITEM_BILDER[k]}).join(",") + "] | Sortiment unbekannt: [" + Object.values(SORTIMENT).flat().filter(function(k){return !ITEMS[k]}).join(",") + "]");' +
'out.push("Tasche hat alle: " + Object.keys(ITEMS).every(function(k){return typeof stand.tasche[k]==="number"}));' +
'var M=function(a,s){return neuesMonster(a,s)}; stand.team=[M(1,20),M(4,20),M(2,20)]; stand.team.forEach(function(t){t.lp=5}); stand.team[2].lp=0;' +
'stand.tasche.gruppentrank=1; benutzeItem("gruppentrank"); out.push("Gruppentrank: LP " + stand.team.map(function(t){return t.lp+"/"+maxLeben(t)}).join(" ") + " | übrig " + stand.tasche.gruppentrank);' +
'stand.tasche.superbeleber=1; itemFuer("superbeleber",2); out.push("Superbeleber: " + stand.team[2].lp + "/" + maxLeben(stand.team[2]));' +
'var st=stand.team[0].stufe; stand.tasche.sternenbonbon=1; itemFuer("sternenbonbon",0); out.push("Sternenbonbon: Stufe " + st + " -> " + stand.team[0].stufe);' +
'var ml=maxLeben(stand.team[1]); stand.tasche.kraftpulver=12; for (var i=0;i<12;i++) { if ((stand.team[1].pulver||0)<10) itemFuer("kraftpulver",1); } out.push("Kraftpulver: stark " + stand.team[1].stark + " pulver " + stand.team[1].pulver + " LP max " + ml + "->" + maxLeben(stand.team[1]) + " übrig " + stand.tasche.kraftpulver);' +
'stand.tasche.superschreck=1; benutzeItem("superschreck"); out.push("Super-Schreck: " + stand.schreck);' +
'wild=M(2,10); stand.uhr=720; out.push("extraFang Tauch/Wasser " + extraFang(ITEMS.tauchkristall) + " | Nacht am Tag " + extraFang(ITEMS.nachtkristall)); stand.uhr=23*60; out.push("Nacht nachts " + extraFang(ITEMS.nachtkristall) + " istNacht " + istNacht()); wild=null;' +
'} catch(e) { out.push("FEHLER: " + e + " " + (e.line||"") + " " + (e.stack||"").split("\\n").slice(0,4).join(" < ")); } return out.join("\\n"); })();');
  ergebnis = 'OK ✔ ' + this.__test;
} catch(e) { ergebnis = 'FEHLER: ' + e + (e.line ? ' (Zeile ' + e.line + ')' : ''); }
ergebnis;
