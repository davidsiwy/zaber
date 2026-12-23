/* Měření webu Reklo: GA4 a Meta Pixel, spustí se až po souhlasu s cookies. */
(function () {
  var GA_ID = 'G-WHVMFFFCEC';
  var CLARITY_ID = 'zr490unx04'; // Microsoft Clarity
  var PIXEL_ID = '';  // 15místné číslo pixelu
  if (!GA_ID && !PIXEL_ID && !CLARITY_ID) { window.rkTrack = function () {}; return; }

  var KEY = 'reklo-consent';
  var store = { get: function () { try { return localStorage.getItem(KEY); } catch (e) { return null; } },
                set: function (v) { try { localStorage.setItem(KEY, v); } catch (e) {} } };
  var queue = [];
  var on = false;

  function load() {
    if (on) return; on = true;
    if (GA_ID) {
      var s = document.createElement('script'); s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID; document.head.appendChild(s);
      window.dataLayer = window.dataLayer || [];
      window.gtag = function () { dataLayer.push(arguments); };
      gtag('js', new Date()); gtag('config', GA_ID, { anonymize_ip: true });
    }
    if (CLARITY_ID) {
      (function (c, l, a, r, i, t, y) { c[a] = c[a] || function () { (c[a].q = c[a].q || []).push(arguments); };
        t = l.createElement(r); t.async = 1; t.src = 'https://www.clarity.ms/tag/' + i; y = l.getElementsByTagName(r)[0]; y.parentNode.insertBefore(t, y); })(window, document, 'clarity', 'script', CLARITY_ID);
    }
    if (PIXEL_ID) {
      !function (f, b, e, v, n, t, s) { if (f.fbq) return; n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); };
        if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = '2.0'; n.queue = []; t = b.createElement(e); t.async = !0; t.src = v;
        s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s); }(window, document, 'script', 'https://connect.facebook.net/en_US/fbevents.js');
      fbq('init', PIXEL_ID); fbq('track', 'PageView');
    }
    queue.forEach(function (a) { send(a[0], a[1]); }); queue = [];
  }

  // name: Lead (zkouška zdarma), InitiateCheckout (objednávka), Contact (hovor), ViewContent
  function send(name, data) {
    if (window.gtag) gtag('event', name, data || {});
    if (window.fbq) fbq('track', name, data || {});
  }
  window.rkTrack = function (name, data) { on ? send(name, data) : queue.push([name, data]); };

  var c = store.get();
  if (c === 'yes') { load(); return; }
  if (c === 'no') return;

  var css = '.ck-bar{position:fixed;left:12px;right:12px;bottom:12px;z-index:90;max-width:380px;padding:16px 18px;background:#101312;color:#fff;border:1px solid rgba(255,255,255,.12);border-radius:26px;font:400 .9375rem/1.5 "Instrument Sans",system-ui,sans-serif;box-shadow:0 10px 40px rgba(0,0,0,.5)}' +
    '.ck-bar p{margin:0 0 12px}.ck-bar a{color:#CFE0F0}.ck-row{display:flex;gap:8px;flex-wrap:wrap}' +
    '.ck-bar button{font:inherit;font-weight:600;padding:10px 16px;border-radius:999px;border:1px solid #fff;cursor:pointer}' +
    '.ck-yes{background:#fff;color:#000}.ck-no{background:transparent;color:#fff;border-color:#555!important}' +
    '.ck-bar button:focus-visible{outline:3px solid #CFE0F0;outline-offset:2px}' +
    '@media(max-width:520px){.ck-bar{left:10px;right:10px;bottom:10px;padding:14px 16px;border-radius:22px;font-size:.875rem;line-height:1.4}.ck-bar p{margin-bottom:10px}.ck-bar button{flex:1;padding:9px 12px}}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
  var bar = document.createElement('div');
  bar.className = 'ck-bar'; bar.setAttribute('role', 'dialog'); bar.setAttribute('aria-label', 'Souhlas s cookies');
  var en = /^en/.test(document.documentElement.lang || '');
  bar.innerHTML = en
    ? '<p>We use cookies to measure visits and ads. We only turn them on with your consent. <a href="/ochrana-udaju.html">Privacy</a></p>' +
      '<div class="ck-row"><button type="button" class="ck-yes">Allow</button><button type="button" class="ck-no">Essential only</button></div>'
    : '<p>Cookies na měření návštěvnosti a reklam spustíme, jen když nám to povolíte. <a href="/ochrana-udaju.html">Víc</a></p>' +
      '<div class="ck-row"><button type="button" class="ck-yes">Povolit</button><button type="button" class="ck-no">Jen nezbytné</button></div>';
  function done(v) { store.set(v); bar.remove(); if (v === 'yes') load(); }
  bar.querySelector('.ck-yes').onclick = function () { done('yes'); };
  bar.querySelector('.ck-no').onclick = function () { done('no'); };
  (document.body ? Promise.resolve() : new Promise(function (r) { document.addEventListener('DOMContentLoaded', r); })).then(function () { document.body.appendChild(bar); });
})();
