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
  (0,eval)(mb + '\n' + code + '\n;this.__test=(function(){ var out=[]; var zaehl=function(a,r){ return a.filter(function(x){ return regionBei(x.tx,x.ty)===r; }).length; };' +
   'out.push("Karte " + KW + "x" + KH + ", Kasten4 " + JSON.stringify(REGION_KASTEN[4]) + ", Kasten5 " + JSON.stringify(REGION_KASTEN[5]) + ", Kasten1 " + JSON.stringify(REGION_KASTEN[1]));' +
   'out.push("Spieler jetzt ty=" + stand.ty + " Gebiet " + regionBei(stand.tx, stand.ty) + " Version " + stand.kartenVersion);' +
   'for (var r=4;r<=5;r++) out.push(REGIONEN[r].name + ": Stationen " + zaehl(STATIONEN,r) + " (Laden " + STATIONEN.filter(function(s){return s.laden && regionBei(s.tx,s.ty)===r}).length + "), Heil " + zaehl(HEILSTATIONEN,r) + ", Labore " + zaehl(LABORE,r) + ", Markt " + zaehl(MARKTSTAENDE,r) + ", NPCs " + NPCS.filter(function(n){return n.region===r}).length + " davon ohne Platz " + NPCS.filter(function(n){return n.region===r && n.tx==null}).length + ", wild " + wildeMonster(r).length);' +
   'out.push("NPCs im falschen Gebiet: " + NPCS.filter(function(n){ return n.tx!=null && regionBei(n.tx,n.ty)!==n.region; }).map(function(n){return n.id}).join(","));' +
   'out.push("Haltestelle Akademie: " + JSON.stringify(HALTESTELLEN.filter(function(h){return h.region===4})));' +
   'out.push("Fundplätze " + JSON.stringify(NEBEN_PLATZ) + ", Brunnen " + BRUNNEN.length + ", Schloss " + (SCHLOSS ? SCHLOSS.kacheln.size : "null (Test-Karte ohne Häuser)"));' +
   'zeigeRegionWahl(); out.push("Wahl zeigt Akademie? " + /Akademieviertel/.test(document.getElementById("fensterInhalt").innerHTML));' +
   'var fl = NPCS.find(function(n){return n.id==="flora"}); nebenGespraech(fl); out.push("samen " + stand.neben.samen);' +
   'SAMEN.forEach(function(id){ spieler.tx = NEBEN_PLATZ[id].tx; spieler.ty = NEBEN_PLATZ[id].ty; pruefeNebenFund(); }); out.push("nach Suche samen=" + stand.neben.samen + " Funde " + gefundeneSamen());' +
   'var vorher = stand.team.length; nebenGespraech(fl); out.push("Belohnung: samen=" + stand.neben.samen + ", Team " + vorher + "->" + stand.team.length + " " + monsterMit(stand.team[stand.team.length-1].art).name);' +
   'var mi = NPCS.find(function(n){return n.id==="mila"}); nebenGespraech(mi); nebenGespraech(mi); out.push("modell ohne Licht: " + stand.neben.modell);' +
   'stand.team = [neuesMonster(7,10), neuesMonster(8,10), neuesMonster(86,10)]; nebenGespraech(mi); nebenGespraech(mi); nebenGespraech(mi); out.push("modell: " + stand.neben.modell);' +
   'var er = NPCS.find(function(n){return n.id==="erna"}), gu = NPCS.find(function(n){return n.id==="theo"}); nebenGespraech(er); nebenGespraech(gu); nebenGespraech(er); out.push("brief: " + stand.neben.brief);' +
   'var em = NPCS.find(function(n){return n.id==="emil"}); nebenGespraech(em); out.push("leuchten sichtbar am Tag? " + nebenSichtbar("leuchten")); stand.neben.leuchten = 2; nebenGespraech(em); out.push("leuchten: " + stand.neben.leuchten);' +
   'var wa = NPCS.find(function(n){return n.id==="waage"}); nebenGespraech(wa); gerichtFrage(0,0); gerichtAntwort(0,1,0); gerichtAntwort(1,0,1); gerichtAntwort(2,1,2); out.push("gericht: " + stand.neben.gericht);' +
   'zeigeNebengeschichten(); out.push("Buch: " + (document.getElementById("fensterInhalt").innerHTML.match(/✅/g)||[]).length + " Häkchen");' +
   'stand.muenzen = 100; for (var i=0;i<5;i++){ stand.brunnen = {}; wuensche(0); } out.push("Brunnen ok, Münzen " + stand.muenzen);' +
   'zeichneNeben(0,0,48,1234,10,10); zeichneSchloss(0,0,48,1234,10,10,0,0,30,20); redeMit(NPCS.indexOf(gu)); zeichneMinikarte(1000); stand.neben = {}; zeichneMinikarte(2000); zeichne(3000); stand.uhr = 23*60; stand.neben.leuchten = 1; out.push("nachts: dunkel " + dunkelheit() + ", Leuchten sichtbar " + nebenSichtbar("leuchten")); spieler.tx = NEBEN_PLATZ.leuchten.tx; spieler.ty = NEBEN_PLATZ.leuchten.ty; zeichne(4000); zeichneSchloss(0,0,48,1234,SCHLOSS.mx,SCHLOSS.my,SCHLOSS.mx-20,SCHLOSS.my-15,SCHLOSS.mx+20,SCHLOSS.my+15); out.push("Kampf gestartet: " + pruefeNebenFund() + ", Gegner " + monsterMit(wild.art).name + " St. " + wild.stufe + ", leuchten=" + stand.neben.leuchten); speichernKnopf(); out.push("Speicherknopf: " + document.getElementById("fensterInhalt").innerHTML.match(/<h2>[^<]*/)[0]); ["gras","strasse"].forEach(function(){}); var hg=[]; [false,true].forEach(function(n){ hg.push(kampfHintergrund(n).boden.join("+")); }); stand.uhr=12*60; starteKampf([neuesMonster(5,5)], null, "x"); out.push("Hintergrund: " + JSON.stringify(kampfUmgebung()) + " " + hg.join(" | ")); var arten = {}; Object.keys(ATTACKEN).forEach(function(n){ var x = attackenArt({name:n}) || "typ"; arten[x]=(arten[x]||0)+1; }); out.push("Arten: " + JSON.stringify(arten)); var fehler=[]; Object.keys(ART_ANIMATION).forEach(function(k){ ART_ANIMATION[k].forEach(function(f,i){ try { f({x:10,y:10},{x:200,y:100},"p",attackenWerte(k+i),{name:k,typ:"Feuer"}); } catch(e){ fehler.push(k+i+":"+e); } }); }); out.push("Animationen-Fehler: " + (fehler.join(" ")||"keine")); [[234,30],[234,40],[234,35],[233,30],[197,12],[227,34]].forEach(function(x){ var t=neuesMonster(x[0],x[1]); out.push("ATT " + x[0] + " St." + x[1] + ": " + JSON.stringify(t.attacken)); }); out.push("Zeichnen ok");' +
   'for (var id=183;id<=246;id++) monsterBildURL(id); out.push("Neue Riesen: " + [4,66,79,81,108,159,148,198].map(function(id){ return entwicklungsKette(id).map(function(x){ return (x.name||monsterMit(x).name) + (x.wird ? "(" + x.wird.stufe + ")" : ""); }).join("→"); }).join(" / ") + " | riesig: " + MONSTER.filter(function(m){return m.riesig}).length); out.push("Riese-Bild: " + monsterBild(234,"gross") .slice(0,40) + " | mittel: " + monsterBild(234,"mittel").slice(0,30)); out.push("Ketten: " + [86,9,100,176,185,195].map(function(id){ return entwicklungsKette(id).map(function(x){ return (x.name||monsterMit(x).name) + (x.wird ? "(" + x.wird.stufe + ")" : ""); }).join("→"); }).join(" / ")); stand.team=[neuesMonster(1,30)]; stand.partner=0; starteKampf([neuesMonster(236,40)], null, "Test"); out.push("Kampf gegen Riesen: " + monsterMit(wild.art).name + " LP " + wild.lp + ", Fenster " + /arena/.test(document.getElementById("fensterInhalt").innerHTML)); out.push("Bilder ok, Monster " + MONSTER.length + ", wild Akademie " + wildeMonster(4).map(function(m){return m.name}).join("+") + ", wild Schloss " + wildeMonster(5).map(function(m){return m.name}).join("+")); [207,214,217,225].forEach(function(id){ out.push("Kette: " + entwicklungsKette(id).map(function(x){ return (typeof x==="object" ? JSON.stringify(x) : monsterMit(x).name); }).join(" → ")); }); var t = neuesMonster(207, 33); out.push("Drache St.33: " + monsterMit(t.art).name + " Attacken " + t.attacken.join("/"));' +
   'return out.join("\\n"); })();');
  ergebnis = 'OK ✔ ' + this.__test;
} catch(e) { ergebnis = 'FEHLER: ' + e + (e.line ? ' (Zeile ' + e.line + ')' : '') + (e.stack ? e.stack.slice(0,400) : ''); }
ergebnis;
