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
 'var fenster=function(){return document.getElementById("fensterInhalt").innerHTML.replace(/<[^>]*>/g," ").replace(/\\s+/g," ").slice(0,260)};' +
'var schnell=function(){return document.getElementById("schnell").innerHTML.replace(/<[^>]*>/g," ").replace(/\\s+/g," ").trim()};' +
'out.push("Frage sichtbar am Anfang: " + !document.getElementById("geraetWahl").hidden);' +
'setzeGeraet("handy"); out.push("gespeichert: " + localStorage.getItem("monsterspiel-geraet") + " | Frage weg: " + document.getElementById("geraetWahl").hidden);' +
'pausiert=false; drinnen=null; stand.fliegt=false; stand.aufRad=false; spieler.ziel=null;' +
'var x0=spieler.tx, y0=spieler.ty;' +
'joySetze(0.9,0.1); out.push("Joystick rechts außen: " + JSON.stringify(joy));' +
'bewege(0.01); out.push("Ziel nach bewege: " + JSON.stringify(spieler.ziel) + " (Start " + x0 + "/" + y0 + ") Richtung " + spieler.richtung);' +
'for (var i=0;i<30;i++) bewege(0.02);' +
'out.push("Nach 30 Schritten: " + spieler.tx + "/" + spieler.ty);' +
'rennenKnopf(true); out.push("Rennknopf gedrückt: " + JSON.stringify(joy)); rennenKnopf(false); out.push("losgelassen: " + JSON.stringify(joy));' +
'joySetze(0.1,0.05); out.push("Joystick Mitte: " + JSON.stringify(joy));' +
'joySetze(0,-0.5); out.push("Joystick oben halb: " + JSON.stringify(joy));' +
'joySetze(0,0);' +
'stand.team=[neuesMonster(1,20)]; stand.fahrrad=false; zeigeSchnellknoepfe(true); out.push("Schnell ohne Techniken: [" + schnell() + "]");' +
'stand.team[0].attacken.push("Fliegen"); stand.fahrrad=true; zeigeSchnellknoepfe(); out.push("Schnell mit Fliegen + Fahrrad: [" + schnell() + "]");' +
'var tm=neuesMonster(1,20); tm.attacken=["Teleport","Heilen","Tauchen"]; stand.team.push(tm); zeigeSchnellknoepfe(); out.push("Schnell alle: [" + schnell() + "]");' +
'zeigeHandyMenue(); out.push("MENÜ: " + fenster());' +
'schliesseFenster(); setzeGeraet("pc"); zeigeSchnellknoepfe(true); out.push("PC-Schnell: [" + schnell() + "]");' +
'wechsleFahrrad(); out.push("Fahrrad an: " + stand.aufRad + " | " + schnell());' +
'} catch(e) { out.push("FEHLER: " + e + " " + (e.line||"") + " " + (e.stack||"").split("\\n").slice(0,4).join(" < ")); } return out.join("\\n"); })();');
  ergebnis = 'OK ✔ ' + this.__test;
} catch(e) { ergebnis = 'FEHLER: ' + e + (e.line ? ' (Zeile ' + e.line + ')' : ''); }
ergebnis;
