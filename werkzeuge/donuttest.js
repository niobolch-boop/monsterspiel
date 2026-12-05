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
  (0,eval)(mb + '\n' + code + '\n;this.__test=(function(){ var out=[];' +
   'out.push("Donuthaus: " + (DONUTHAUS ? JSON.stringify(DONUTHAUS) + " Gebiet " + regionBei(DONUTHAUS.tx, DONUTHAUS.ty) + ", Kacheln " + donutKachel.size + ", Eingang begehbar " + begehbar(DONUTHAUS.tx, DONUTHAUS.ty) + ", Mitte begehbar " + begehbar(DONUTHAUS.mx, DONUTHAUS.my) : "FEHLT"));' +
   'out.push("Freunde platziert: " + NPCS.filter(function(n){return n.donut && n.tx!=null}).length + "/" + DONUT_FREUNDE.length);' +
   'out.push("Heil-Kristall: " + (TECHNIK_ORTE.heilen ? (donutKachel.has(TECHNIK_ORTE.heilen.ty*KW+TECHNIK_ORTE.heilen.tx) ? "IM HAUS!" : "ok") : "fehlt"));' +
   'zeichneDonuthaus(DONUTHAUS.mx*48-300, DONUTHAUS.my*48-300, 48, 0, DONUTHAUS.tx, DONUTHAUS.ty);' +
   'spieler.tx = DONUTHAUS.tx; spieler.ty = DONUTHAUS.ty; betrete("donut", 0); zeichneInnen(0); out.push("drinnen: " + drinnen.art);' +
   'stand.muenzen = 100; donutGespraech("N"); out.push("Mail zu wenig Geld, Knopf gesperrt: " + (document.getElementById("fensterInhalt").innerHTML.indexOf("disabled") > 0));' +
   'donutGespraech("1"); out.push("Nel ohne Mitglied: " + (document.getElementById("fensterInhalt").innerHTML.indexOf("nur für Mitglieder") > 0));' +
   'stand.muenzen = 500; donutEintreten(); out.push("Mitglied " + stand.donut.mitglied + ", Münzen " + stand.muenzen);' +
   'donutGespraech("1"); out.push("Nel Laden: " + (document.getElementById("fensterInhalt").innerHTML.indexOf("Donut-Theke") > 0));' +
   'donutGespraech("2"); out.push("Oin Kapitel " + stand.donut.karl);' +
   'var f = NPCS.findIndex(function(n){return n.donut}); var vor = stand.tasche.traenke; redeMit(f); out.push("Freunde " + anzahlFreunde() + ", Tränke " + vor + "->" + stand.tasche.traenke); redeMit(f); out.push("2x reden Freunde " + anzahlFreunde());' +
   'for (var i=0;i<3;i++) bandeBesiegt({ id: "bande" }); out.push("Gang-Siege " + stand.donut.siege);' +
   'stand.dex = MONSTER.slice(0, 40).map(function(m){return m.id}); stand.team = [neuesMonster(1,5)]; var m0 = stand.muenzen; donutGespraech("N");' +
   'out.push("Auftrag: +" + (stand.muenzen - m0) + " Münzen, legendär " + stand.donut.legendaer + ", Team " + stand.team.map(function(t){return monsterMit(t.art).name + " St." + t.stufe + " " + t.attacken.join("/")}).join(", "));' +
   'stand.team = [1,2,3,4,5,6,7].map(function(i){return neuesMonster(i,5)}); stand.donut.freunde = {a:1,b:1,c:1,d:1,e:1,f:1}; stand.dex = MONSTER.slice(0,30).map(function(m){return m.id}); oinForscht(); out.push("Oin Kapitel jetzt " + stand.donut.karl);' +
   'out.push("Teleport-Ziel Donut: " + teleportZiele().some(function(z){return z.name.indexOf("Donut")>=0}));' +
   'out.push("Bild 157: " + (monsterBildURL(157) ? "ok" : "?"));' +
   'verlasse(); zeichneMinikarte && 0; return out.join(" | "); })();');
  ergebnis = 'OK ✔ ' + this.__test;
} catch(e) { ergebnis = 'FEHLER: ' + e + (e.line ? ' (Zeile ' + e.line + ')' : '') + (e.stack ? e.stack.slice(0,400) : ''); }
ergebnis;
