ObjC.import('Cocoa'); ObjC.import('WebKit');
function run(argv) {
  var fenster = $.NSWindow.alloc.initWithContentRectStyleMaskBackingDefer($.NSMakeRect(-4000, -4000, 1200, 860), $.NSWindowStyleMaskBorderless, $.NSBackingStoreBuffered, false);
  var wv = $.WebView.alloc.initWithFrameFrameNameGroupName($.NSMakeRect(0, 0, 1200, 860), $("a"), $("b"));
  fenster.contentView = wv; fenster.orderBack(null);
  var out = [];
  var t0 = $.NSDate.date;
  wv.mainFrame.loadRequest($.NSURLRequest.requestWithURL($.NSURL.fileURLWithPath(argv[0])));
  for (var i = 0; i < 120; i++) { // bis zu 60 Sekunden warten
    $.NSRunLoop.currentRunLoop.runUntilDate($.NSDate.dateWithTimeIntervalSinceNow(0.5));
    var fertig = ObjC.unwrap(wv.stringByEvaluatingJavaScriptFromString("typeof stand !== 'undefined' && typeof zeichne === 'function' ? 'ja' : 'nein'"));
    if (fertig === 'ja') { out.push('Spiel bereit nach ' + (-t0.timeIntervalSinceNow).toFixed(1) + ' s'); break; }
  }
  if (!out.length) out.push('NACH 60 s NICHT BEREIT');
  out.push(ObjC.unwrap(wv.stringByEvaluatingJavaScriptFromString(argv[1] || "''")));
  return out.join(' | ');
}
