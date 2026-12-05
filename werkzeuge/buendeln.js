ObjC.import('Foundation');
function lies(p){ return $.NSString.stringWithContentsOfFileEncodingError(p,$.NSUTF8StringEncoding,null).js; }
function schreib(p,t){ $.NSString.alloc.initWithUTF8String(t).writeToFileAtomicallyEncodingError(p,true,$.NSUTF8StringEncoding,null); }
var h = lies('index.html'), eingebaut = [];
['karte.js', 'orte.js', 'bahn.js', 'monsterbilder.js'].forEach(function(datei){
  var tag = '<script src="' + datei + '"></script>';
  if (h.split(tag).length !== 2) throw new Error(datei + ' nicht gefunden');
  var inhalt = lies(datei);
  if (/<\/script/i.test(inhalt)) throw new Error(datei + ' enthält </script>');
  h = h.replace(tag, function(){ return '<script>/* ' + datei + ' */\n' + inhalt + '\n</script>'; });
  eingebaut.push(datei);
});
if (/<script src=/.test(h)) throw new Error('Es gibt noch externe Skripte');
schreib('Monsterspiel.html', h);
'eingebaut: ' + eingebaut.join(', ');
