/* Website analytics: GoatCounter (https://www.goatcounter.com), cookieless and aggregate.
   Why this one: free, sets no cookies, never stores IP addresses or user agents, and
   can count button taps as events (Cloudflare Web Analytics cannot).
   OFF until window.ASCEND_ANALYTICS.goatcounter (social.js) holds the site's count URL.
   Every App Store link is counted as the event "app-store-<ct>", where <ct> is the
   link's campaign token, so the dashboard shows which page and which button sent the tap. */
(function () {
  var endpoint = (window.ASCEND_ANALYTICS || {}).goatcounter;
  if (!endpoint) return;
  document.querySelectorAll('a[href*="apps.apple.com"]').forEach(function (a) {
    var ct = 'unknown';
    try { ct = new URL(a.href).searchParams.get('ct') || 'none'; } catch (e) {}
    a.setAttribute('data-goatcounter-click', 'app-store-' + ct);
    a.setAttribute('data-goatcounter-title', 'App Store tap (' + ct + ')');
  });
  var s = document.createElement('script');
  s.async = true;
  s.src = 'https://gc.zgo.at/count.js';
  s.setAttribute('data-goatcounter', endpoint);
  document.head.appendChild(s);
})();
