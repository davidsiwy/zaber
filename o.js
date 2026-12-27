/* Ořez fotek na rozměry sítí. Všechno běží v prohlížeči, fotka nikam neodchází. */
(function () {
  var d = document, lang = d.documentElement.lang || 'cs', cs = lang === 'cs';
  function T(c, e) { var a = arguments; return (cs ? c : e).replace(/\{(\d)\}/g, function (m, i) { return a[+i + 2]; }); }
  /* [klíč, popisek, šířka, výška, co zakryje aplikace: nahoře, dole, vlevo, vpravo (v pixelech), oříznutí na telefonu nebo v profilu: zbude šířka × výška] */
  var F = [
    ['reels', T('Reels, Stories a TikTok', 'Reels, Stories and TikTok'), 1080, 1920, [270, 670, 65, 65], [1080, 1440]],
    ['post', T('Příspěvek a karusel', 'Post and carousel'), 1080, 1350, null, [1012, 1350]],
    ['post34', T('Vyšší příspěvek 3:4', 'Taller post, 3:4'), 1080, 1440, null, null],
    ['square', T('Čtverec', 'Square'), 1080, 1080, null, [810, 1080]],
    ['cover', T('Titulní fotka na Facebooku', 'Facebook cover photo'), 1640, 624, null, [1109, 624]],
    ['event', T('Událost na Facebooku', 'Facebook event'), 1920, 1005, null, null],
    ['link', T('Obrázek u odkazu', 'Link preview image'), 1200, 630, null, null],
    ['yt', T('Náhled videa na YouTube', 'YouTube thumbnail'), 1280, 720, null, null]
  ];
  [].forEach.call(d.querySelectorAll('[data-orez]'), function (box, n) {
    var fotky = [], i = 0, pos = [], tah = null;
    function el(t, c, x) { var e = d.createElement(t); if (c) e.className = c; if (x) e.textContent = x; return e; }
    var pole = el('div', 'fs'), l1 = el('label', '', T('Fotky', 'Photos')), soub = el('input'), l2 = el('label', '', T('Kam půjdou', 'Where they go')), sel = el('select'), plat = el('canvas'), dole = el('div', 'odo'), pop = el('p', 'opo'), stah = el('button', 'btn', T('Stáhnout', 'Download')), nahr = el('div', 'one'), l3 = el('label', 'chk'), zak = el('input'), ctx = plat.getContext('2d');
    soub.type = 'file'; soub.accept = 'image/*'; soub.multiple = true; l1.appendChild(soub); F.forEach(function (f) { var o = el('option', '', f[1] + ', ' + f[2] + ' × ' + f[3]); o.value = f[0]; if (f[0] === box.getAttribute('data-orez')) o.selected = true; sel.appendChild(o); }); l2.appendChild(sel); pole.appendChild(l1); pole.appendChild(l2);
    zak.type = 'checkbox'; zak.checked = true; l3.appendChild(zak); l3.appendChild(d.createTextNode(T('Ukázat, co se zakryje nebo ořízne', 'Show what gets covered or cropped'))); stah.type = 'button'; plat.tabIndex = 0; plat.setAttribute('role', 'img');
    dole.appendChild(l3); dole.appendChild(stah); box.innerHTML = ''; [pole, plat, nahr, pop, dole].forEach(function (x) { box.appendChild(x); });
    function fmt() { return F.filter(function (f) { return f[0] === sel.value; })[0]; }
    function kresli(c, w, h, bmp, p) { var m = Math.max(w / bmp.width, h / bmp.height), sw = w / m, sh = h / m; c.fillStyle = '#111'; c.fillRect(0, 0, w, h); c.drawImage(bmp, (bmp.width - sw) * p[0], (bmp.height - sh) * p[1], sw, sh, 0, 0, w, h); }
    function ukaz() {
      var f = fmt(), w = f[2], h = f[3], b = fotky[i], k = Math.min(1, 900 / Math.max(w, h)); plat.width = Math.round(w * k); plat.height = Math.round(h * k); plat.style.aspectRatio = w + ' / ' + h; ctx.setTransform(k, 0, 0, k, 0, 0);
      if (b) kresli(ctx, w, h, b, pos[i]); else { ctx.fillStyle = '#1b1c1f'; ctx.fillRect(0, 0, w, h); }
      if (zak.checked) {
        ctx.fillStyle = 'rgba(214,72,60,.42)'; if (f[4]) { ctx.fillRect(0, 0, w, f[4][0]); ctx.fillRect(0, h - f[4][1], w, f[4][1]); ctx.fillRect(0, f[4][0], f[4][2], h - f[4][0] - f[4][1]); ctx.fillRect(w - f[4][3], f[4][0], f[4][3], h - f[4][0] - f[4][1]); }
        if (f[5]) { ctx.strokeStyle = '#fff'; ctx.lineWidth = Math.max(3, w / 300); ctx.setLineDash([w / 50, w / 70]); ctx.strokeRect((w - f[5][0]) / 2, (h - f[5][1]) / 2, f[5][0], f[5][1]); ctx.setLineDash([]); }
      }
      plat.setAttribute('aria-label', f[1] + ' ' + w + ' × ' + h);
      var v = []; if (f[4]) v.push(T('Červená místa zakryje popisek a tlačítka.', 'Red areas get covered by the caption and buttons.')); if (f[5]) v.push(f[0] === 'cover' ? T('Přerušovaná čára ukazuje, co zbude na telefonu.', 'The dashed line shows what is left on a phone.') : T('Přerušovaná čára ukazuje, co zbude v náhledu na profilu.', 'The dashed line shows what is left in the profile grid.'));
      pop.textContent = b ? T('Fotku posunete tažením.', 'Drag the photo to move it.') + (zak.checked && v.length ? ' ' + v.join(' ') : '') + (b.width < w * .75 || b.height < h * .75 ? ' ' + T('Pozor, fotka je malá, má jen {0} × {1} pixelů.', 'Careful, this photo is small, only {0} × {1} pixels.', b.width, b.height) : '') : T('Vyberte jednu nebo víc fotek. Zůstanou ve vašem zařízení, nikam se neposílají.', 'Pick one or more photos. They stay on your device and are not sent anywhere.') + (zak.checked && v.length ? ' ' + v.join(' ') : '');
      stah.disabled = !b; stah.textContent = fotky.length > 1 ? T('Stáhnout všech {0}', 'Download all {0}', fotky.length) : T('Stáhnout', 'Download');
      [].forEach.call(nahr.children, function (x, j) { x.setAttribute('aria-pressed', j === i); });
    }
    soub.addEventListener('change', function () {
      Promise.all([].slice.call(soub.files, 0, 20).map(function (f) { return createImageBitmap(f, { imageOrientation: 'from-image' }).catch(function () { return null; }); })).then(function (x) {
        fotky = x.filter(Boolean); pos = fotky.map(function () { return [.5, .5]; }); i = 0; nahr.innerHTML = '';
        if (fotky.length > 1) fotky.forEach(function (b, j) { var t = el('button'), c = el('canvas'); t.type = 'button'; c.width = c.height = 96; kresli(c.getContext('2d'), 96, 96, b, [.5, .5]); t.appendChild(c); t.setAttribute('aria-label', T('Fotka {0}', 'Photo {0}', j + 1)); t.addEventListener('click', function () { i = j; ukaz(); }); nahr.appendChild(t); });
        ukaz(); if (!fotky.length && soub.files.length) pop.textContent = T('Tenhle soubor neumíme otevřít. Zkuste JPG nebo PNG.', 'We cannot open this file. Try a JPG or PNG.');
      });
    });
    function posun(dx, dy) { var b = fotky[i], f = fmt(); if (!b) return; var m = Math.max(f[2] / b.width, f[3] / b.height), rx = b.width * m - f[2], ry = b.height * m - f[3], p = pos[i]; if (rx > .5) p[0] = Math.min(1, Math.max(0, p[0] - dx / rx)); if (ry > .5) p[1] = Math.min(1, Math.max(0, p[1] - dy / ry)); ukaz(); }
    plat.addEventListener('pointerdown', function (e) { if (!fotky[i]) return; tah = [e.clientX, e.clientY]; plat.setPointerCapture(e.pointerId); });
    plat.addEventListener('pointermove', function (e) { if (!tah) return; var k = fmt()[2] / plat.getBoundingClientRect().width; posun((e.clientX - tah[0]) * k, (e.clientY - tah[1]) * k); tah = [e.clientX, e.clientY]; });
    ['pointerup', 'pointercancel'].forEach(function (u) { plat.addEventListener(u, function () { tah = null; }); });
    plat.addEventListener('keydown', function (e) { var s = { ArrowLeft: [-30, 0], ArrowRight: [30, 0], ArrowUp: [0, -30], ArrowDown: [0, 30] }[e.key]; if (s && fotky[i]) { e.preventDefault(); posun(s[0], s[1]); } });
    sel.addEventListener('change', ukaz); zak.addEventListener('change', ukaz);
    stah.addEventListener('click', function () {
      var f = fmt(); fotky.reduce(function (r, b, j) { return r.then(function () { return new Promise(function (ok) { var c = el('canvas'); c.width = f[2]; c.height = f[3]; kresli(c.getContext('2d'), f[2], f[3], b, pos[j]); c.toBlob(function (o) { var a = el('a'); a.href = URL.createObjectURL(o); a.download = 'reklo-' + f[0] + '-' + f[2] + 'x' + f[3] + (fotky.length > 1 ? '-' + (j + 1) : '') + '.jpg'; a.click(); setTimeout(function () { URL.revokeObjectURL(a.href); ok(); }, 400); }, 'image/jpeg', .92); }); }); }, Promise.resolve());
    });
    ukaz();
  });
})();
