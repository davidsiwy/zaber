/* Odkud člověk přišel a ze které stránky jde do aplikace: připíše se to do odkazu, až když na něj klikne, a uloží se k jeho účtu, když si ho založí.
   Na jeho zařízení se nic neukládá, jen když povolí měření: pak se zdroj drží i na dalších stránkách stejné návštěvy. */
(function () {
  var APP = 'https://app.reklo.cz', q = new URLSearchParams(location.search), ref = '', KEY = 'rk_odkud', o = {};
  var KDO = [[/^gemini\.google\./, 'gemini', 'ai'], [/(^|\.)google\./, 'google', 'organic'], [/(^|\.)seznam\.cz$/, 'seznam', 'organic'], [/(^|\.)bing\.com$/, 'bing', 'organic'], [/(^|\.)duckduckgo\.com$/, 'duckduckgo', 'organic'],
    [/(^|\.)yahoo\./, 'yahoo', 'organic'], [/(^|\.)ecosia\.org$/, 'ecosia', 'organic'], [/(^|\.)(chatgpt|openai)\.com$/, 'chatgpt', 'ai'], [/(^|\.)perplexity\.ai$/, 'perplexity', 'ai'], [/(^|\.)claude\.ai$/, 'claude', 'ai'], [/^copilot\./, 'copilot', 'ai']];
  try { ref = document.referrer ? new URL(document.referrer).hostname.replace(/^www\./, '') : ''; } catch (e) {}
  if (ref === location.hostname.replace(/^www\./, '') || /(^|\.)(reklo\.cz|getreklo\.com)$/.test(ref)) ref = '';
  var k = ref && KDO.filter(function (x) { return x[0].test(ref); })[0], tag = q.get('utm_source');
  o = { utm_source: tag || (k ? k[1] : ref), utm_medium: q.get('utm_medium') || (tag || !ref ? '' : k ? k[2] : 'referral'), utm_campaign: q.get('utm_campaign') || '', ref: q.get('ref') || '' };
  window.rkDrz = function () { try { if (o.utm_source || o.ref) sessionStorage.setItem(KEY, JSON.stringify(o)); else o = JSON.parse(sessionStorage.getItem(KEY) || 'null') || o; } catch (e) {} };
  // Bez kampaně z odkazu je kampaní stránka, ze které člověk do aplikace šel.
  window.rkOdkud = function () {
    var x = { utm_source: o.utm_source, utm_medium: o.utm_medium, utm_campaign: o.utm_campaign || location.pathname.replace(/index\.html$/, '').replace(/^\/|\/$/g, '') || 'uvod', ref: o.ref };
    return Object.keys(x).filter(function (n) { return x[n]; }).map(function (n) { return [n, String(x[n]).slice(0, 80)]; });
  };
  window.rkDotaz = function () { return rkOdkud().map(function (a) { return a[0] + '=' + encodeURIComponent(a[1]); }).join('&'); };
  function odkaz(e) { var a = e.target.closest && e.target.closest('a[href^="' + APP + '"]'); if (a && !/[?&]utm_/.test(a.search)) a.search += (a.search ? '&' : '?') + rkDotaz(); }
  document.addEventListener('click', odkaz, true); document.addEventListener('auxclick', odkaz, true);
  document.addEventListener('submit', function (e) {
    var f = e.target; if (String(f.action).indexOf(APP) !== 0) return;
    // Návody mají ve formuláři napsaný zdroj „navod“ a svou adresu: skutečný zdroj ho nahradí, když ho známe.
    rkOdkud().forEach(function (a) { var i = f.querySelector('input[name="' + a[0] + '"]'); if (!i) { i = document.createElement('input'); i.type = 'hidden'; i.name = a[0]; f.appendChild(i); } i.value = a[1]; });
    if (window.rkTrack) rkTrack('Lead', { content_name: 'video zdarma' });  // stejná událost jako z úvodní stránky, odejde jen se souhlasem
  }, true);
})();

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
    rkDrz();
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
  // Text lišty podle jazyka stránky: text, odkaz na soukromí, povolit, jen nezbytné, popis pro čtečky.
  var l = (document.documentElement.lang || 'cs').slice(0, 2), own = /(^|\.)getreklo\.com$/.test(location.hostname);
  var L = {
    cs: ['Cookies na měření návštěvnosti a reklam spustíme, jen když nám to povolíte.', 'Víc', 'Povolit', 'Jen nezbytné', 'Souhlas s cookies', '/ochrana-udaju.html'],
    en: ['We use cookies to measure visits and ads. We only turn them on with your consent.', 'Privacy', 'Allow', 'Essential only', 'Cookie consent', own ? '/privacy.html' : '/en/privacy.html'],
    de: ['Cookies zum Messen von Besuchen und Werbung setzen wir nur mit Ihrer Einwilligung.', 'Datenschutz', 'Erlauben', 'Nur notwendige', 'Einwilligung in Cookies', '/de/datenschutz.html']
  }[l] || null;
  if (!L) L = ['We use cookies to measure visits and ads. We only turn them on with your consent.', 'Privacy', 'Allow', 'Essential only', 'Cookie consent', own ? '/privacy.html' : '/en/privacy.html'];
  bar.className = 'ck-bar'; bar.setAttribute('role', 'dialog'); bar.setAttribute('aria-label', L[4]);
  bar.innerHTML = '<p>' + L[0] + ' <a href="' + L[5] + '">' + L[1] + '</a></p><div class="ck-row"><button type="button" class="ck-yes">' + L[2] + '</button><button type="button" class="ck-no">' + L[3] + '</button></div>';
  function done(v) { store.set(v); bar.remove(); if (v === 'yes') load(); }
  bar.querySelector('.ck-yes').onclick = function () { done('yes'); };
  bar.querySelector('.ck-no').onclick = function () { done('no'); };
  (document.body ? Promise.resolve() : new Promise(function (r) { document.addEventListener('DOMContentLoaded', r); })).then(function () { document.body.appendChild(bar); });
})();
