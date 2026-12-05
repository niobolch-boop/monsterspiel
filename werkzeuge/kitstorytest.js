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
  (0,eval)(mb + '\n' + code + '\n;this.__test=(function(){ var out=[]; try {' + 'pausiert=false; drinnen=null; stand.fliegt=false; var team0=neuesMonster(1,20); stand.team=[team0]; stand.lager=[]; stand.dex=[1]; stand.lager=[]; stand.muenzen=0; stand.neben={}; stand.nebenFunde=[];' +
 'var fenster=function(){return document.getElementById("fensterInhalt").innerHTML.replace(/<[^>]*>/g," ").replace(/\\s+/g," ").slice(0,140)};' +
 'var fenster=function(){return document.getElementById("fensterInhalt").innerHTML.replace(/<[^>]*>/g," ").replace(/\\s+/g," ").slice(0,170)};' +
'var npc=function(id){return NPCS.find(function(x){return x.id===id})};' +
'var rede=function(id){ redeMit(NPCS.indexOf(npc(id))); return fenster(); };' +
'var buch=function(){ zeigeNebengeschichten(); var f=document.getElementById("fensterInhalt").innerHTML.replace(/<[^>]*>/g," ").replace(/\\s+/g," "); var i=f.indexOf("Supercomputer"); return i<0?"(nicht im Buch)":f.slice(i,i+130); };' +
'var sieg=function(id){ var n=npc(id); stand.besiegt[n.id]=true; return n.beiSieg?n.beiSieg().replace(/<[^>]*>/g,""):""; };' +
'out.push("Plätze: " + NPCS.filter(function(n){return n.id.indexOf("kitstory_")===0}).map(function(n){return n.id+"@"+n.tx+"/"+n.ty+" G"+regionBei(n.tx,n.ty)}).join(", "));' +
'out.push("Buch vor Schloss: " + buch());' +
'stand.dex.push(247);' +
'out.push("Buch: " + buch());' +
'out.push("Hacker vorher: " + rede("kitstory_byte"));' +
'out.push("Bereit vorher: " + kitKampfBereit(npc("kitstory_byte")));' +
'out.push("QUANTINA 1: " + rede("kit_prof_quantina"));' +
'out.push("Buch: " + buch());' +
'out.push("Hacker jetzt: " + rede("kitstory_byte"));' +
'out.push("Boss zu früh: " + rede("kitstory_kurzschluss"));' +
'out.push("Sieg 1: " + sieg("kitstory_byte"));' +
'out.push("Quantina Tipp: " + rede("kit_prof_quantina"));' +
'out.push("Sieg 2: " + sieg("kitstory_glitch"));' +
'out.push("Sieg 3: " + sieg("kitstory_pixel"));' +
'out.push("Buch: " + buch());' +
'out.push("Computron zu früh: " + rede("kitstory_computron"));' +
'out.push("Boss: " + rede("kitstory_kurzschluss"));' +
'var mk=stand.tasche.meisterkugeln; out.push("Sieg Boss: " + sieg("kitstory_kurzschluss") + " | Meisterkristalle +" + (stand.tasche.meisterkugeln-mk));' +
'out.push("Buch: " + buch());' +
'out.push("Computron: " + rede("kitstory_computron"));' +
'kaempfeGegenComputron(); out.push("Kampf gegen: " + art(wild).name + " St. " + wild.stufe);' +
'beendeKampf(); out.push("geflohen -> gefangen? " + computronGefangen());' +
'kaempfeGegenComputron(); stand.lager.push(wild); beendeKampf(); out.push("gefangen? " + computronGefangen());' +
'out.push("Buch: " + buch());' +
'var m0=stand.muenzen; out.push("QUANTINA Ende: " + rede("kit_prof_quantina") + " | Münzen +" + (stand.muenzen-m0));' +
'out.push("Buch: " + buch());' +
'out.push("Computron danach: " + rede("kitstory_computron"));' +
'out.push("Quantina danach (normal): " + rede("kit_prof_quantina"));' +
'var c=document.createElement("canvas"); zeichneKitStory(0,0,48,1000,0,0); zeichneComputron(0,0,1000); out.push("Zeichnen ok");' +
'} catch(e) { out.push("FEHLER: " + e + " " + (e.line||"") + " " + (e.stack||"").split("\\n").slice(0,4).join(" < ")); } return out.join("\\n"); })();');
  ergebnis = 'OK ✔ ' + this.__test;
} catch(e) { ergebnis = 'FEHLER: ' + e + (e.line ? ' (Zeile ' + e.line + ')' : ''); }
ergebnis;
