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
  (0,eval)(mb + '\n' + code + '\n;this.__test=(function(){ var out=[], fehler=[];' +
   'stand.team=[neuesMonster(13,25)]; stand.partner=0; betrete("schloss", 0);' +
   // 400 Schritte zufällig durch das ganze Schloss laufen, wie mit den Pfeiltasten; jede Begegnung sofort beenden
   'var richtungen=["arrowup","arrowleft","arrowright","arrowdown"], begegnungen=0, teppich=0, orte={};' +
   'Math.random = (function(){ var z=7; return function(){ z=(z*16807)%2147483647; return z/2147483647; }; })();' +
   'for (var i=0;i<4000;i++) { try {' +
   '  for (var k in tasten) tasten[k]=false; tasten[richtungen[Math.floor(i/7)%4 === 3 && i%3 ? 0 : (i*7+Math.floor(i/13))%4]] = true;' +
   '  pausiert=false; kampf=null; bewege(0.2); bewege(0.2); aktualisiereHud();' +
   '  var ch = raumZeichen(spieler.tx, spieler.ty); orte[ch]=(orte[ch]||0)+1; if (ch==="~") teppich++;' +
   '  if (wild && document.getElementById("arena")) { begegnungen++; wild=null; }' +
   '  if (!drinnen) { betrete("schloss", 0); }' +
   '} catch(e) { fehler.push(e + " bei " + spieler.tx + "," + spieler.ty + " (" + raumZeichen(spieler.tx, spieler.ty) + ")"); if (fehler.length>3) break; } }' +
   'function weg(zx, zy) { var start=spieler.tx+","+spieler.ty, von={}; von[start]=null; var q=[[spieler.tx,spieler.ty]];' +
   '  while (q.length) { var p=q.shift(); if (p[0]===zx && p[1]===zy) break; [[1,0,"arrowright"],[-1,0,"arrowleft"],[0,1,"arrowdown"],[0,-1,"arrowup"]].forEach(function(d){ var x=p[0]+d[0], y=p[1]+d[1], k=x+","+y; if (!(k in von) && begehbarInnen(x,y)) { von[k]=[p[0]+","+p[1], d[2]]; q.push([x,y]); } }); }' +
   '  var tasten2=[], k=zx+","+zy; if (!(k in von)) return "unerreichbar"; while (von[k]) { tasten2.unshift(von[k][1]); k=von[k][0]; } return tasten2; }' +
   'var ziele=[]; RAEUME.schloss.plan.forEach(function(z,y){ z.split("").forEach(function(ch,x){ if (ch==="~") ziele.push([x, y]); }); });' +
   'var gelaufen=0, kaempfe=0, felder={};' +
   'betrete("schloss",0); ziele.forEach(function(z){ if (!drinnen) betrete("schloss",0); var t=weg(z[0], z[1]); if (t==="unerreichbar") { fehler.push("Ziel unerreichbar " + z); return; }' +
   '  t.forEach(function(taste){ try { for (var k in tasten) tasten[k]=false; tasten[taste]=true; pausiert=false; kampf=null; wild=null;' +
   '    bewege(0.2); bewege(0.2); bewege(0.2); aktualisiereHud(); zeichneInnen(1000); gelaufen++; var ch=raumZeichen(spieler.tx,spieler.ty); felder[ch]=(felder[ch]||0)+1;' +
   '    if (wild) kaempfe++; } catch(e) { fehler.push(e + " bei " + spieler.tx + "," + spieler.ty + " (" + raumZeichen(spieler.tx, spieler.ty) + ")"); } }); });' +
   'out.push("Gezielt gelaufen: " + gelaufen + " Schritte, Felder " + JSON.stringify(felder) + ", Kämpfe " + kaempfe);' +
   'out.push("Schritte auf Feldern: " + JSON.stringify(orte) + " | Teppich " + teppich + " | Begegnungen " + begegnungen);' +
   'out.push("Fehler beim Laufen: " + (fehler.join(" || ") || "keine"));' +
   'var teppichFeld = null; RAEUME.schloss.plan.forEach(function(z,y){ var x=z.indexOf("~"); if (x>=0 && !teppichFeld) teppichFeld=[x,y]; });' +
   'spieler.tx=teppichFeld[0]; spieler.ty=teppichFeld[1]; aktualisiereHud(); out.push("Anzeige auf Teppich: " + document.getElementById("strasse").textContent);' +
   'starteBegegnung(); out.push("Begegnung: " + monsterMit(wild.art).name + " Umgebung " + JSON.stringify(kampfUmgebung()));' +
   'zeigeMonsterInfo(249); out.push("Info Rüstling: " + (document.getElementById("fensterInhalt").innerHTML.match(/roten Teppichen[^<]*/)||["?"])[0]);' +
   'zeigeGehegeInfo(); out.push("Exotenhaus-Info nennt Schloss: " + /Teppich im Schloss/.test(document.getElementById("fensterInhalt").innerHTML));' +
   'dexOeffnen(); out.push("Dex ok");' +
   'return out.join("\\n"); })();');
  ergebnis = 'OK ✔ ' + this.__test;
} catch(e) { ergebnis = 'FEHLER: ' + e + (e.line ? ' (Zeile ' + e.line + ')' : ''); }
ergebnis;
