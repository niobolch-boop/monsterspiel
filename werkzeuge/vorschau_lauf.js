ObjC.import('Foundation');
function lies(p){ return $.NSString.stringWithContentsOfFileEncodingError(p,$.NSUTF8StringEncoding,null).js; }
var document = { createElement: function(){ return {}; } };
var MONSTER = JSON.parse(lies('/Users/nio/dev/test/monsterspiel/werkzeuge/monsterliste.json'));
var TYPFARBE = { Feuer: "#ff7043", Wasser: "#42a5f5", Pflanze: "#66bb6a", Elektro: "#ffd54f", Flug: "#b3e5fc", Gestein: "#a1887f", Licht: "#fff59d", Geist: "#9575cd", Normal: "#ffffff", Eis: "#80deea", Gift: "#ab47bc", Kampf: "#e65100", Stahl: "#b0bec5", Psycho: "#f06292", Drache: "#5c6bc0" };
eval(lies('monsterbilder.js').replace('const MONSTER_BILDER', 'var MONSTER_BILDER'));
var ids = [1, 4, 22, 157, 247, 261, 262, 271], out = {};
ids.forEach(function(id){ out[id] = { neu: monsterRaster(id), alt: bildDaten(id) }; });
JSON.stringify(out);
