ObjC.import('Cocoa'); ObjC.import('WebKit');
function run(argv) {
  var w = +argv[3] || 1200, h = +argv[4] || 860;
  var fenster = $.NSWindow.alloc.initWithContentRectStyleMaskBackingDefer($.NSMakeRect(-4000, -4000, w, h), $.NSWindowStyleMaskBorderless, $.NSBackingStoreBuffered, false);
  var wv = $.WebView.alloc.initWithFrameFrameNameGroupName($.NSMakeRect(0, 0, w, h), $("a"), $("b"));
  fenster.contentView = wv; fenster.orderBack(null);
  wv.mainFrame.loadRequest($.NSURLRequest.requestWithURL($.NSURL.fileURLWithPath(argv[0])));
  $.NSRunLoop.currentRunLoop.runUntilDate($.NSDate.dateWithTimeIntervalSinceNow(6));
  var antwort = wv.stringByEvaluatingJavaScriptFromString($.NSString.stringWithContentsOfFileEncodingError(argv[2], $.NSUTF8StringEncoding, null));
  $.NSRunLoop.currentRunLoop.runUntilDate($.NSDate.dateWithTimeIntervalSinceNow(3));
  var rep = wv.bitmapImageRepForCachingDisplayInRect(wv.bounds);
  wv.cacheDisplayInRectToBitmapImageRep(wv.bounds, rep);
  rep.representationUsingTypeProperties($.NSBitmapImageFileTypePNG, $({})).writeToFileAtomically(argv[1], true);
  return "ok " + ObjC.unwrap(antwort);
}
