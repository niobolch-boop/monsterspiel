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
'out.push("OK ✔ NPCs " + ["gs_zoo_wiesel","gs_zoo_krallmann","gs_stadt_faecher","gs_stadt_elster","gs_akad_palette","gs_akad_pinselbart"].map(function(id){var n=NPCS.find(function(x){return x.id===id});return id+"@"+n.tx+"/"+n.ty+" G"+regionBei(n.tx,n.ty)}).join(" "));' +
'GEBIET_STORIES.forEach(function(g){ out.push(g.id + " Plätze: " + g.schritte.map(function(x){return x.platz? x.platz.tx+"/"+x.platz.ty+" G"+regionBei(x.platz.tx,x.platz.ty) : "FEHLT"}).join(", ")); });' +
'stand.gebiete=[0,1,2,3,4,5,6]; stand.eier=[];' +
'GEBIET_STORIES.forEach(function(g){' +
'  var geber=NPCS.find(function(n){return n.id===g.geber}), boss=NPCS.find(function(n){return n.id===g.boss}), gi=NPCS.indexOf(geber), bi=NPCS.indexOf(boss);' +
'  redeMit(bi); out.push("["+g.id+"] Boss vorher: " + fenster().slice(0,70));' +
'  redeMit(gi); out.push("  Start: " + fenster().slice(0,110));' +
'  redeMit(gi); out.push("  Tipp: " + fenster().slice(0,140));' +
'  g.schritte.forEach(function(x,i){ spieler.tx=x.platz.tx; spieler.ty=x.platz.ty; var r=pruefeGebietStory();' +
'    if (g.art==="wild") { gsAusreisserKampf(g.id,i); var ok=kampf.nest; var t=gsAusreisserBesiegt(); kampf=null; out.push("  Schritt "+i+": "+r+" Kampf "+ok+" "+t.replace(/<[^>]*>/g,"")); }' +
'    else out.push("  Schritt "+i+": "+r+" "+fenster().slice(0,60)); });' +
'  spieler.tx=0; spieler.ty=0;' +
'  redeMit(gi); out.push("  nach Schritten: " + fenster().slice(0,120));' +
'  redeMit(bi); out.push("  Boss: " + fenster().slice(0,90));' +
'  stand.besiegt[g.boss]=true; redeMit(gi); out.push("  Ende: " + fenster().slice(0,120) + " | Eier " + JSON.stringify(stand.eier));' +
'});' +
'zeigeNebengeschichten(); out.push("BUCH: " + fenster().slice(0,260));' +
'} catch(e) { out.push("FEHLER: " + e + " " + (e.line||"") + " " + (e.stack||"").split("\\n").slice(0,4).join(" < ")); } return out.join("\\n"); })();');
  ergebnis = 'OK ✔ ' + this.__test;
} catch(e) { ergebnis = 'FEHLER: ' + e + (e.line ? ' (Zeile ' + e.line + ')' : ''); }
ergebnis;
