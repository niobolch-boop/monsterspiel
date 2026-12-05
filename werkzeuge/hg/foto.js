ObjC.import('Cocoa'); ObjC.import('WebKit');
function run(argv) {
  var html = $.NSString.stringWithContentsOfFileEncodingError(argv[0], $.NSUTF8StringEncoding, null);
  var w = 980, h = 640;
  var fenster = $.NSWindow.alloc.initWithContentRectStyleMaskBackingDefer($.NSMakeRect(-3000, -3000, w, h), $.NSWindowStyleMaskBorderless, $.NSBackingStoreBuffered, false);
  var wv = $.WebView.alloc.initWithFrameFrameNameGroupName($.NSMakeRect(0, 0, w, h), $("a"), $("b"));
  fenster.contentView = wv; fenster.orderBack(null);
  wv.mainFrame.loadHTMLStringBaseURL(html, $.NSURL.fileURLWithPath(argv[0]));
  $.NSRunLoop.currentRunLoop.runUntilDate($.NSDate.dateWithTimeIntervalSinceNow(4));
  var rep = wv.bitmapImageRepForCachingDisplayInRect(wv.bounds);
  wv.cacheDisplayInRectToBitmapImageRep(wv.bounds, rep);
  var daten = rep.representationUsingTypeProperties($.NSBitmapImageFileTypePNG, $({}));
  daten.writeToFileAtomically(argv[1], true);
  return "ok";
}
