ObjC.import('Foundation');
function lies(p){ return $.NSString.stringWithContentsOfFileEncodingError(p,$.NSUTF8StringEncoding,null).js; }
var document = { createElement: function(){ return {}; } };
eval(lies('monsterbilder.js').replace('const MONSTER_BILDER', 'var MONSTER_BILDER'));
var fehler=[];
Object.keys(MONSTER_BILDER).forEach(function(id){ var d=bildDaten(+id), f=Object.assign({e:1,w:1}, d.farben);
  var fehlt={}; d.bild.forEach(function(z){ z.split('').forEach(function(c){ if(c!=='.' && !f[c]) fehlt[c]=1; }); });
  if(Object.keys(fehlt).length) fehler.push(id+':'+Object.keys(fehlt).join('')); });
'Monster mit Bild: '+Object.keys(MONSTER_BILDER).length+' | fehlende Farben: '+(fehler.join(', ')||'keine');
