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
   'stand.team=[neuesMonster(1,10)]; stand.partner=0; stand.techniken={}; out.push("ohne Glubschy: kann fliegen " + kann("fliegen"));' +
   'var g = neuesMonster(247,20); g.attacken=["Ultra Licht","Lichtzerstörung","Zerstörflug"]; stand.team.push(g); out.push("mit Glubschy: kann fliegen " + kann("fliegen"));' +
   'pausiert=false; wechsleFliegen(); out.push("fliegt: " + stand.fliegt); wechsleFliegen(); out.push("gelandet: " + !stand.fliegt);' +
   'zeigeTechniken(); var h=document.getElementById("fensterInhalt").innerHTML; out.push("Menü: Fliegen-Knopf " + /Abheben/.test(h) + ", Beibringen ohne Kristall " + (h.indexOf("zeigeTechnikLernen(\x27fliegen") >= 0) + ", Kann es: " + (h.match(/Kann es: <b>([^<]*)/)||[])[1]);' +
   'out.push("Glubschy Entwicklung: " + JSON.stringify(monsterMit(247).wird) + " | lernt " + JSON.stringify(lernliste(247).map(function(x){return x[0]+" "+x[1]})) + " | Karlsruh " + JSON.stringify(lernliste(248)));' +
   'out.push("Zerstörflug-Animation: " + attackenArt({name:"Zerstörflug"}));' +
   'return out.join("\\n"); })();');
  ergebnis = 'OK ✔ ' + this.__test;
} catch(e) { ergebnis = 'FEHLER: ' + e + (e.line ? ' (Zeile ' + e.line + ')' : ''); }
ergebnis;
