ObjC.import('Cocoa'); ObjC.import('WebKit');
function run(argv) {
  var fenster = $.NSWindow.alloc.initWithContentRectStyleMaskBackingDefer($.NSMakeRect(-4000, -4000, 1200, 860), $.NSWindowStyleMaskBorderless, $.NSBackingStoreBuffered, false);
  var wv = $.WebView.alloc.initWithFrameFrameNameGroupName($.NSMakeRect(0, 0, 1200, 860), $("a"), $("b"));
  fenster.contentView = wv; fenster.orderBack(null);
  var js = function(s) { return ObjC.unwrap(wv.stringByEvaluatingJavaScriptFromString(s)); };
  var warteBereit = function(text) { var t0 = $.NSDate.date;
    for (var i = 0; i < 80; i++) { $.NSRunLoop.currentRunLoop.runUntilDate($.NSDate.dateWithTimeIntervalSinceNow(0.25));
      if (js("!window.__alt && typeof stand !== 'undefined' && typeof zeichne === 'function' ? 'ja' : 'nein'") === 'ja') return text + ' bereit nach ' + (-t0.timeIntervalSinceNow).toFixed(1) + ' s (Seite sagt: ' + js('Math.round(performance.now())') + ' ms seit Laden)'; }
    return text + ': NACH 20 s NICHT BEREIT'; };
  var out = [];
  wv.mainFrame.loadRequest($.NSURLRequest.requestWithURL($.NSURL.fileURLWithPath(argv[0])));
  out.push(warteBereit('1. Start'));
  out.push(js(argv[1])); // Spielstand anlegen
  js('window.__alt = 1; location.reload()');
  $.NSRunLoop.currentRunLoop.runUntilDate($.NSDate.dateWithTimeIntervalSinceNow(0.3));
  out.push(warteBereit('2. Start (neu laden)'));
  out.push(js("(function(){ try { return 'Stand: starter=' + stand.starter + ' heimat=' + stand.heimat + ' team=' + stand.team.length + ' pos=' + stand.tx + ',' + stand.ty + ' | Fenster: ' + (document.getElementById('fenster').hidden ? 'zu' : document.getElementById('fensterInhalt').innerText.slice(0,60)); } catch(e) { return 'FEHLER ' + e; } })()"));
  out.push(js("document.getElementById('fehlerbox') ? 'FEHLERBOX: ' + document.getElementById('fehlerbox').innerText.slice(0,400) : 'keine Fehlerbox'"));
  return out.join('\n');
}
