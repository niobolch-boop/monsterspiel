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
'out.push("Maschine: " + JSON.stringify({tx:NPCS.find(function(n){return n.kombi}).tx}) + " Kasten " + JSON.stringify(WERKZEUGKASTEN_PLATZ) + " Gebiet " + regionBei(WERKZEUGKASTEN_PLATZ.tx, WERKZEUGKASTEN_PLATZ.ty));' +
'out.push("Monster 293-314: " + [293,295,301,313,314].map(function(i){return monsterMit(i).name}).join(", ") + " | Anzahl " + MONSTER.length);' +
'zeigeKombi(); out.push("START: " + fenster());' +
'var a=stand.team[0], b=stand.team[2]; out.push("vorher: " + art(a).name + " LP " + maxLeben(a) + " Att " + a.attacken.join("/") + " | " + art(b).name + " Att " + b.attacken.join("/"));' +
'kombiVorschau("t0","t2"); out.push("VORSCHAU: " + fenster());' +
'kombiStart("t0","t2"); out.push("Team jetzt: " + stand.team.map(function(t){return art(t).name}).join(",") + " partner " + stand.partner);' +
'out.push("LAEUFT: " + fenster());' +
'kombiAbholen(); out.push("zu früh abholen -> noch in Maschine: " + !!stand.kombi);' +
'stand.kombi.fertig = Date.now() - 1; zeigeKombi(); out.push("FERTIG: " + fenster());' +
'kombiAbholen(); var n=stand.team[stand.team.length-1]; out.push("NEU: " + art(n).name + " St " + n.stufe + " stark " + n.stark + " LP " + maxLeben(n) + " Att " + n.attacken.join("/"));' +
'out.push("Teamkarte: " + teamKnopf(n, 0, "").replace(/<[^>]*>/g," ").replace(/\\s+/g," ").slice(0,160));' +
'stand.team=[M(1,30)]; stand.lager=[M(87,30)]; kombiStart("t0","l0"); out.push("letztes Team-Monster schützen -> läuft? " + !!stand.kombi);' +
'out.push("Kasten da? " + werkzeugkastenDa());' +
'spieler.tx=WERKZEUGKASTEN_PLATZ.tx; spieler.ty=WERKZEUGKASTEN_PLATZ.ty; pruefeWerkzeugkasten(); out.push("KASTEN: " + fenster() + " -> " + stand.werkzeugkasten);' +
'stand.lager=WERKZEUG_ENDEN.map(function(i){return M(i,46)}); stand.team=[M(1,30)].concat([M(295,50)]);' +
'out.push("ultra bereit? " + ultraBereit());' +
'zeigeKombi(); out.push("MIT ULTRA: " + fenster());' +
'ultraStart(); out.push("nach Ultra-Start: Team " + stand.team.map(function(t){return art(t).name}).join(",") + " Lager " + stand.lager.length + " Kasten " + stand.werkzeugkasten);' +
'stand.kombi.fertig=Date.now()-1; kombiAbholen(); out.push("ULTRA: " + fenster());' +
'out.push("Team: " + stand.team.map(function(t){return art(t).name+" "+t.stufe}).join(", ") + " | dex 314 " + stand.dex.includes(314) + " | Kasten noch da? " + werkzeugkastenDa());' +
'zeichneKombiMaschine(0,0,1000); zeichneWerkzeugkasten(0,0,48,1000,0,0); out.push("Zeichnen ok");' +
'out.push("--- PASSEN: Feuer+Drache " + kombiPasst(M(1,10),M(87,10)) + " | Feuer+Geist " + kombiPasst(M(1,10),M(22,10)) + " | gleiche Familie (Glutfuchs+Flammenwolf) " + kombiPasst(M(1,10),M(monsterMit(1).wird.id,10)) + " | Feuer passt zu " + passtZuTyp("Feuer").join("/"));' +
'stand.team=[M(1,30),M(22,30),M(87,30)]; stand.lager=[]; stand.kombi=null; kombiStart("t0","t1"); out.push("unpassend starten -> läuft? " + !!stand.kombi);' +
'var fehlt=Object.values(AUFWERTUNGEN).filter(function(a){return !NPCS.some(function(n){return n.id===a.von && n.team})}).map(function(a){return a.name}); out.push("--- AUFWERTUNGEN: " + Object.keys(AUFWERTUNGEN).length + " Stück, Trainer fehlt bei: [" + fehlt.join(",") + "]");' +
'var famFalsch=Object.values(AUFWERTUNGEN).filter(function(a){return familieWurzel(a.familie)!==a.familie}).map(function(a){return a.name}); out.push("Familie nicht erste Stufe: [" + famFalsch.join(",") + "]");' +
'stand.aufwertungen=[]; stand.besiegt.jonas=true; out.push("offen bei Jonas: " + aufwertungOffen("jonas"));' +
'out.push("Sieg-Text: " + gibAufwertung("jonas").replace(/<[^>]*>/g,"")); out.push("nochmal: [" + gibAufwertung("jonas") + "]");' +
'gibAufwertung("klara"); stand.team=[M(monsterMit(1).wird.id,30),M(4,30)]; var g=stand.team[0]; var lp0=maxLeben(g), att0=attackenVon(g).length;' +
'out.push("frei: " + freieAufwertungen().join(","));' +
'zeigeAufwertungen(); out.push("FENSTER: " + fenster());' +
'aufwertungAnbauen("flammenhelm","t0"); aufwertungAnbauen("glutklauen","t0"); aufwertungAnbauen("flammenhelm","t1");' +
'out.push("Flammenwolf trägt: " + (g.teile||[]).join(",") + " | Spatzflitz trägt: " + (stand.team[1].teile||[]).join(",") + " | frei: [" + freieAufwertungen().join(",") + "]");' +
'out.push("Rüstung " + teilSumme(g,"ruestung") + " Kraft " + teilSumme(g,"kraft"));' +
'stand.aufwertungen.push("taucherhelm","wellendreizack"); var f=M(2,30); stand.team.push(f); aufwertungAnbauen("taucherhelm","t2"); aufwertungAnbauen("wellendreizack","t2");' +
'out.push("Frosch LP " + maxLeben(M(2,30)) + " -> " + maxLeben(f) + " | Attacken: " + attackenVon(f).map(function(a){return a.name}).join("/"));' +
'out.push("Bild-URL eigenes: " + (monsterBildURLFuer(f) !== monsterBildURL(2)) + " | Kombi-Bild: " + (monsterBildURLFuer({art:1,mit:[87]}) !== monsterBildURL(1)));' +
'} catch(e) { out.push("FEHLER: " + e + " " + (e.line||"") + " " + (e.stack||"").split("\\n").slice(0,4).join(" < ")); } return out.join("\\n"); })();');
  ergebnis = 'OK ✔ ' + this.__test;
} catch(e) { ergebnis = 'FEHLER: ' + e + (e.line ? ' (Zeile ' + e.line + ')' : ''); }
ergebnis;
