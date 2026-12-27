/* Nástroje v návodech: obsahový plán, losování, pravidla soutěže, slabá série, co je u vás virální, kdy přijde trefa.
   Bez knihoven, nic nikam neposílá. Texty jsou celé věty s místy {0}, {1}. */
(function () {
  var d = document, lang = (d.documentElement.lang || 'cs').slice(0, 2), cs = lang === 'cs', LOC = cs ? 'cs-CZ' : 'en-US', id = 0;
  function T(c, e) { var a = arguments; return (cs ? c : e).replace(/\{(\d)\}/g, function (m, i) { return a[+i + 2]; }); }
  function nf(x, k) { return x.toLocaleString(LOC, { maximumFractionDigits: k || 0 }); }
  function pc(x) { return nf(x) + (cs ? '\u00a0%' : '%'); }
  function E(t, c, x) { var n = d.createElement(t); if (c) n.className = c; if (x != null) n.textContent = x; return n; }
  function pole(popis, uzel, cl) { var l = E('label', cl); uzel.id = 'n' + (++id); l.htmlFor = uzel.id; l.appendChild(E('span', '', popis)); l.appendChild(uzel); return l; }
  function vstup(typ, h, dalsi) { var i = E('input'); i.type = typ; i.value = h; for (var k in dalsi || {}) i.setAttribute(k, dalsi[k]); return i; }
  function oblast(h, r) { var t = E('textarea'); t.value = h; t.rows = r; t.spellcheck = false; return t; }
  function vyber(xs, h) { var s = E('select'); xs.forEach(function (x) { var o = E('option', '', x[1]); o.value = x[0]; if (String(x[0]) === String(h)) o.selected = true; s.appendChild(o); }); return s; }
  function tlac(x, f) { var b = E('button', 'tl', x); b.type = 'button'; b.addEventListener('click', f); return b; }
  function kopie(b, t) { var w = b.textContent; navigator.clipboard.writeText(t).then(function () { b.textContent = T('Zkopírováno', 'Copied'); setTimeout(function () { b.textContent = w; }, 1500); }); }
  function rekni(o, v, t) { o.innerHTML = ''; o.appendChild(E('b', '', v)); o.appendChild(E('span', '', t)); }
  function forma(box) { var f = E('form'), p = E('div', 'fs'), o = E('output'); f.noValidate = true; f.addEventListener('submit', function (e) { e.preventDefault(); }); f.appendChild(p); f.appendChild(o); box.innerHTML = ''; box.appendChild(f); return [f, p, o]; }
  function isod(a) { return a.getFullYear() + '-' + ('0' + (a.getMonth() + 1)).slice(-2) + '-' + ('0' + a.getDate()).slice(-2); }
  /* události [Date, název, popis] do souboru .ics */
  function ics(R, soubor) {
    var e = function (s) { return s.replace(/([,;\\])/g, '\\$1'); }, c = function (a) { return isod(a).replace(/-/g, ''); }, L = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Reklo//plan//' + lang.toUpperCase()];
    R.forEach(function (r, i) { var z = new Date(r[0].getFullYear(), r[0].getMonth(), r[0].getDate() + 1); L.push('BEGIN:VEVENT', 'UID:' + c(r[0]) + '-' + i + '-' + soubor + '@reklo.cz', 'DTSTAMP:' + c(new Date()) + 'T000000Z', 'DTSTART;VALUE=DATE:' + c(r[0]), 'DTEND;VALUE=DATE:' + c(z), 'SUMMARY:' + e(r[1]), 'DESCRIPTION:' + e(r[2]), 'TRANSP:TRANSPARENT', 'END:VEVENT'); }); L.push('END:VCALENDAR');
    var l = E('a'); l.href = URL.createObjectURL(new Blob([L.join('\r\n')], { type: 'text/calendar' })); l.download = soubor + '.ics'; d.body.appendChild(l); l.click(); l.remove();
  }
  function nahoda(n) { var a = new Uint32Array(1), m = Math.floor(4294967296 / n) * n; do crypto.getRandomValues(a); while (a[0] >= m); return a[0] % n; }

  /* „12,5 tis.", „1.2K", „3 400" na číslo */
  function cislo(t) {
    var m = t.toLowerCase().replace(/[\s\u00a0]/g, '').match(/^(\d+(?:[.,]\d+)*)(tis|k|mil|m)?/); if (!m) return NaN;
    return m[2] ? parseFloat(m[1].replace(',', '.')) * (/^(tis|k)/.test(m[2]) ? 1e3 : 1e6) : parseFloat(m[1].replace(/[.,](?=\d{3}(\D|$))/g, '').replace(',', '.'));
  }
  function cisla(s) {
    var r = s.split('\n').filter(function (x) { return x.trim(); });
    if (r.length < 2) r = /[;,]\s/.test(s) ? s.split(/[;,]\s+/) : s.trim().split(/\s+/);
    return r.map(cislo).filter(function (x) { return isFinite(x); });
  }
  function median(a) { var b = a.slice().sort(function (x, y) { return x - y; }), h = b.length >> 1; return b.length % 2 ? b[h] : (b[h - 1] + b[h]) / 2; }

  /* hotový text s počtem znaků a tlačítkem na zkopírování */
  function text(kam, popis, t, max) {
    var k = E('div', 'kus'), r = E('div', 'kh'), n = t.length, b = tlac(T('Zkopírovat', 'Copy'), function () { kopie(b, t); }); r.appendChild(E('b', '', popis));
    if (max) r.appendChild(E('span', n > max ? 'moc' : '', n > max ? T('{0} znaků, o {1} víc, než se vejde', '{0} characters, {1} too many', n, n - max) : T('{0} ze {1} znaků', '{0} of {1} characters', n, max)));
    k.appendChild(r); k.appendChild(E('div', 'dok', t)); k.appendChild(b); kam.appendChild(k);
  }
  function velke(t) { return t.charAt(0).toUpperCase() + t.slice(1); }
  function bezTecky(t) { return t.trim().replace(/[.\s]+$/, ''); }
  function radky(x, P) { var z = {}; P.forEach(function (r) { z[r[0]] = r[3] ? vyber(r[3], r[2]) : vstup('text', r[2]); x[1].appendChild(pole(r[1], z[r[0]], r[4] || '')); }); return z; }

  var N = {
    /* Smůla, nebo problém: kolik slabých příspěvků za sebou a jak často se to stává (tools/data nejsou potřeba, čísla jsou ze studie) */
    serie: function (box) {
      var S = { 2: 98, 3: 83, 4: 57, 5: 35, 6: 21, 7: 13, 8: 8, 9: 6, 10: 4 }, x = forma(box), t = oblast(cs ? '310\n420\n280\n1 950\n1 100\n2 400\n900\n1 300\n5 200\n1 150\n1 700\n980' : '310\n420\n280\n1,950\n1,100\n2,400\n900\n1,300\n5,200\n1,150\n1,700\n980', 7);
      x[1].className = 'fs jeden'; x[1].appendChild(pole(T('Zhlédnutí posledních příspěvků, nejnovější nahoře, každé na nový řádek', 'Views of your latest posts, newest first, one per line'), t));
      function go() {
        var a = cisla(t.value); if (a.length < 8) return rekni(x[2], '–', T('Vložte aspoň osm příspěvků, ať je s čím porovnávat.', 'Paste at least eight posts so there is something to compare with.'));
        var m = median(a.length >= 12 ? a.slice(Math.floor(a.length / 3)) : a), r = 0; while (r < a.length && a[r] < m / 2) r++;
        var pul = nf(m / 2), uv = T('Obvyklý příspěvek má u vás {0} zhlédnutí. ', 'Your usual post gets {0} views. ', nf(m));
        if (!r) return rekni(x[2], T('Žádná slabá série', 'No losing streak'), uv + (a[0] < m ? T('Nejnovější má {0}. Je to míň, ale pod obvyklou hodnotu spadne z principu každý druhý příspěvek.', 'The latest one has {0}. That is lower, but by definition every second post falls below the usual number.', nf(a[0])) : T('Nejnovější má {0}, takže je všechno v pořádku.', 'The latest one has {0}, so everything is fine.', nf(a[0]))));
        if (r === 1) return rekni(x[2], T('Jeden slabý příspěvek', 'One weak post'), uv + T('Nejnovější je pod polovinou, tedy pod {0}. Tam spadne každý třetí příspěvek, nic to neznamená.', 'The latest one is below half of that, under {0}. One post in three lands there, so it means nothing.', pul));
        var p = S[Math.min(r, 10)], sd = T('{0} míň než polovinu, tedy pod {1}. Aspoň takhle dlouhou sérii má během padesáti příspěvků {2} profilů. ', 'Your last {0} posts are below half of that, under {1}. A streak at least this long happens to {2} of profiles within fifty posts. ', cs ? (r < 5 ? 'Poslední ' + r + ' příspěvky mají' : 'Posledních ' + r + ' příspěvků má') : r, pul, pc(p));
        if (r <= 4) return rekni(x[2], T('Nejspíš jen smůla', 'Probably just bad luck'), uv + sd + T('Přidávejte dál a nic nemažte.', 'Keep posting and do not delete anything.'));
        if (r <= 7) return rekni(x[2], T('Pořád to může být smůla', 'It may still be bad luck'), uv + sd + T('Pro jistotu se podívejte do stavu účtu a další video začněte úplně jinak.', 'To be safe, check your account status and open the next video in a completely different way.'));
        rekni(x[2], T('Tohle už náhoda většinou není', 'This is rarely just luck'), uv + sd + T('Zkontrolujte stav účtu. Když je čistý, lidé se přejedli téhož a pomůže jiné téma nebo jiný začátek.', 'Check your account status. If it is clean, people have had enough of the same thing, and a new topic or a new opening will help.'));
      }
      t.addEventListener('input', go); go();
    },
    /* Co je virální u vás */
    viral: function (box) {
      var x = forma(box), t = oblast(cs ? '1 200\n800\n1 500\n950\n11 000\n700\n1 100\n2 300\n1 050\n640' : '1,200\n800\n1,500\n950\n11,000\n700\n1,100\n2,300\n1,050\n640', 7);
      x[1].className = 'fs jeden'; x[1].appendChild(pole(T('Zhlédnutí posledních deseti až dvaceti příspěvků, každé na nový řádek', 'Views of your last ten to twenty posts, one per line'), t));
      function go() {
        var a = cisla(t.value); if (a.length < 5) return rekni(x[2], '–', T('Vložte aspoň pět příspěvků.', 'Paste at least five posts.'));
        var m = median(a), top = Math.max.apply(null, a) / m;
        rekni(x[2], T('Virální je u vás {0} zhlédnutí', 'For you, viral starts at {0} views', nf(10 * m)), T('Obvyklý příspěvek má {0}. Dobrý je od {1}, to je pětinásobek, který se povede zhruba každému šestému příspěvku. Desetinásobek vyjde jednomu z jedenácti a stonásobek jednomu ze 135. Váš nejlepší z vložených má {2}krát víc, než je obvyklé.', 'Your usual post gets {0}. A good one starts at {1}, five times that, and about one post in six gets there. One in eleven gets ten times the usual and one in 135 a hundred times. Your best one here has {2} times the usual.', nf(m), nf(5 * m), nf(top, 1)));
      }
      t.addEventListener('input', go); go();
    },
    /* Za jak dlouho přijde první trefa podle toho, jak často přidáváte */
    trefa: function (box) {
      var x = forma(box), i = vstup('text', '3', { inputmode: 'decimal' }); x[1].className = 'fs jeden'; x[1].appendChild(pole(T('Kolik příspěvků přidáte za týden', 'Posts per week'), i));
      function tyd(v) { return Math.max(1, Math.ceil(v)); }
      function sl(k) { return k === 1 ? 'týden' : k < 5 ? 'týdny' : 'týdnů'; }
      function go() {
        var t = parseFloat(String(i.value).replace(',', '.')); if (!(t > 0 && t < 200)) return rekni(x[2], '–', T('Napište číslo, třeba 3.', 'Enter a number, for example 3.'));
        var a = tyd(5 / t), b = tyd(20 / t);
        rekni(x[2], a === b ? T('První trefa do {0}', 'First hit within {0}', cs ? a + '\u00a0' + (a === 1 ? 'týdne' : 'týdnů') : a + (a === 1 ? ' week' : ' weeks')) : T('První trefa za {0} až {1} {2}', 'First hit in {0} to {1} weeks', a, b, sl(b)), T('Trefa je příspěvek s aspoň pětinásobkem vašich obvyklých zhlédnutí. Víc než polovina profilů ji má už mezi prvními pěti příspěvky, to je u vás {0} {1}. Mezi prvními dvaceti ji má 92 procent profilů, tedy do {2} {3}.', 'A hit is a post with at least five times your usual views. More than half of profiles get one within their first five posts, which for you is {0} {1}. Within the first twenty posts 92 percent of profiles get one, so within {2} {3}.', a, cs ? sl(a) : a === 1 ? 'week' : 'weeks', b, cs ? (b === 1 ? 'týdne' : 'týdnů') : b === 1 ? 'week' : 'weeks'));
      }
      i.addEventListener('input', go); go();
    },
    /* Losování výherce */
    los: function (box) {
      var x = forma(box), t = oblast('', 6), k = vstup('number', '1', { min: 1, max: 50 }), j = vstup('checkbox', '1'), l = pole(T('Každého jen jednou, i když komentoval víckrát', 'Count each person once, even with several comments'), j, 'zas'); j.checked = true;
      t.placeholder = T('@petra objednala bych si medovník\n@tomas_k větrník!\n@petra a ještě punčový', '@petra I would order the honey cake\n@tomas_k the one with cream!\n@petra and the punch one too');
      x[1].className = 'fs jeden'; x[1].appendChild(pole(T('Jména nebo komentáře, každý na nový řádek', 'Names or comments, one per line'), t)); x[1].appendChild(pole(T('Kolik výherců', 'Number of winners'), k)); x[1].appendChild(l);
      function lide() { var v = {}, o = []; t.value.split('\n').forEach(function (r) { r = r.trim(); if (!r) return; var m = r.match(/^@[\w.]+/), n = m ? m[0] : r, c = n.toLowerCase(); if (j.checked && v[c]) return; v[c] = 1; o.push(n); }); return o; }
      function stav() { var n = lide().length; rekni(x[2], T('V osudí: {0}', 'In the hat: {0}', nf(n)), n ? T('Až bude seznam kompletní, klikněte na Vylosovat.', 'When the list is complete, press Draw.') : T('Vložte seznam lidí, kteří se zapojili.', 'Paste the people who entered.')); }
      x[0].insertBefore(tlac(T('Vylosovat', 'Draw'), function () {
        var o = lide(), n = Math.min(o.length, Math.max(1, parseInt(k.value, 10) || 1)), z = o.length, v = []; if (!z) return stav();
        while (v.length < n) v.push(o.splice(nahoda(o.length), 1)[0]);
        var kdy = new Date().toLocaleString(LOC, { dateStyle: 'long', timeStyle: 'short' }); rekni(x[2], v.join(', '), T('Vylosováno {0} z {1} v osudí. Udělejte si snímek obrazovky, ať to můžete doložit.', 'Drawn on {0} from {1} in the hat. Take a screenshot so you can prove it.', kdy, nf(z)));
      }), x[2]);
      [t, k, j].forEach(function (e) { e.addEventListener('input', stav); }); stav();
    },
    /* Pravidla soutěže k doplnění */
    pravidla: function (box) {
      var x = forma(box), z = {}, den = function (p) { return isod(new Date(Date.now() + p * 864e5)); };
      function dd(v) { var a = v.split('-'); return a.length === 3 ? new Date(+a[0], a[1] - 1, +a[2]).toLocaleDateString(LOC, { day: 'numeric', month: 'long', year: 'numeric' }) : '…'; }
      [['f', T('Kdo soutěž pořádá', 'Who runs it'), 'text', T('Cukrárna U Mostu, Jana Nová, IČO 12345678', 'Bridge Street Bakery, 12 Bridge Street, Austin, TX')], ['v', T('Co se vyhrává', 'The prize'), 'text', T('dort podle vlastního přání v ceně 1 200 Kč', 'a custom cake worth $60')], ['j', T('Jak se zapojit', 'How to enter'), 'text', T('do komentáře pod soutěžním příspěvkem napište, jaký dort byste si objednali a proč', 'comment on the giveaway post with the cake you would order')],
        ['o', T('Od', 'Starts'), 'date', den(1)], ['d', T('Do', 'Ends'), 'date', den(8)], ['n', T('Kolik výherců', 'Number of winners'), 'number', '1']].forEach(function (r) { z[r[0]] = vstup(r[2], r[3], r[2] === 'number' ? { min: 1 } : {}); x[1].appendChild(pole(r[1], z[r[0]], r[2] === 'text' ? 'cely' : '')); });
      z.k = vyber([['l', T('losem', 'by random draw')], ['p', T('porota podle nápadu', 'by our judges, for the best idea')]], cs ? 'p' : 'l'); x[1].appendChild(pole(T('Jak vyberete výherce', 'How you pick the winner'), z.k));
      var pre = E('div', 'dok'); x[0].replaceChild(pre, x[2]);
      function go() {
        var v = {}; for (var k in z) v[k] = z[k].value.trim() || '…'; var los = z.k.value === 'l';
        pre.textContent = (cs ? ['Pravidla soutěže', '1. Soutěž pořádá ' + v.f + '.', '2. Trvá od ' + dd(v.o) + ' do ' + dd(v.d) + ', 23:59.', '3. Zapojit se může každý starší 18 let s doručovací adresou v České republice. Zaměstnanci pořadatele a jejich rodiny se zapojit nemůžou.', '4. Jak na to: ' + v.j + '. Nic se nemusí kupovat ani platit.', '5. Výhra: ' + v.v + '. Počet výherců: ' + v.n + '. Výhra se nedá vyměnit za peníze.',
          '6. ' + (los ? 'Výherce vylosujeme ze všech, kdo splnili podmínky.' : 'Výherce vybere porota pořadatele. Rozhoduje, jak je odpověď originální a vtipná.'), '7. Jméno výherce zveřejníme do tří dnů po skončení pod soutěžním příspěvkem a napíšeme mu zprávu. Nikdy po něm nebudeme chtít platbu ani číslo karty. Když se neozve do sedmi dnů, vybereme náhradníka.', '8. Kontaktní údaje výherce použijeme jen k předání výhry a do 30 dnů po něm je smažeme.', '9. Soutěž nesponzoruje, nepodporuje ani neorganizuje Instagram a není s ním nijak spojená. Kdo se zapojí, zbavuje Instagram veškeré odpovědnosti za ni.']
          : ['Official Rules', 'NO PURCHASE NECESSARY TO ENTER OR WIN.', '1. Sponsor: ' + v.f + '.', '2. The giveaway starts on ' + dd(v.o) + ' and ends on ' + dd(v.d) + ' at 11:59 p.m. local time.', '3. Open to legal residents of the United States who are 18 or older. Employees of the sponsor and their families cannot enter. Void where prohibited.', '4. How to enter: ' + v.j + '. One entry per person.', '5. Prize: ' + v.v + '. Number of winners: ' + v.n + '. The prize cannot be exchanged for cash.',
            '6. ' + (los ? 'We draw the winner at random from all eligible entries. The odds depend on the number of entries.' : 'Our judges pick the winner. They look at how original and how funny the entry is.'), '7. We announce the winner under the giveaway post within three days of the end date and send them a message. We will never ask for a payment or a card number. If the winner does not reply within seven days, we pick another one.', '8. We use the winner\u2019s contact details only to deliver the prize and delete them within 30 days.', '9. This promotion is in no way sponsored, endorsed or administered by, or associated with, Instagram. By entering, each participant gives Instagram a complete release.']).join('\n');
      }
      for (var k in z) z[k].addEventListener('input', go); go();
      var b = tlac(T('Zkopírovat pravidla', 'Copy the rules'), function () { kopie(b, pre.textContent); }); x[0].appendChild(b);
    },
    /* Co sleva opravdu stojí a jaké procento se smí napsat */
    sleva: function (box) {
      var x = forma(box), z = {}, CUR = cs ? 'CZK' : 'USD', cis = function (v) { return cislo(String(v).replace(/[^\d.,]/g, '')); };
      function kc(v) { return v.toLocaleString(LOC, { style: 'currency', currency: CUR, minimumFractionDigits: 0, maximumFractionDigits: v % 1 && v < 100 ? 2 : 0 }); }
      [['p', T('Běžná cena', 'Regular price'), cs ? '1 000' : '50']].concat(cs ? [['n', 'Nejnižší cena za posledních 30 dnů', '1 000']] : []).concat([['a', T('Cena ve slevě', 'Sale price'), cs ? '800' : '40'], ['m', T('Marže z běžné ceny v\u00a0%', 'Margin on the regular price, %'), '40']]).forEach(function (r) { z[r[0]] = vstup('text', r[2], { inputmode: 'decimal' }); x[1].appendChild(pole(r[1], z[r[0]])); });
      function go() {
        var p = cis(z.p.value), a = cis(z.a.value), m = cis(z.m.value), n = cs ? cis(z.n.value) : p; if (!(p > 0 && a > 0 && n > 0 && m > 0 && m < 100)) return rekni(x[2], '–', T('Vyplňte všechna pole.', 'Fill in every field.'));
        var zisk = p * m / 100, zbude = a - (p - zisk), pr = Math.round((1 - a / n) * 100), k = zisk / zbude;
        var pravo = !cs ? '' : a >= n ? ' Slevu ale napsat nemůžete, za posledních 30 dnů jste to měli za ' + kc(n) + ', tedy stejně nebo levněji.' : ' Napsat můžete slevu ' + pr + '\u00a0%, počítá se z nejnižší ceny za posledních 30 dnů.';
        if (a >= p) return rekni(x[2], T('To není sleva', 'That is not a sale'), T('Cena ve slevě má být nižší než běžná.', 'The sale price should be lower than the regular one.'));
        if (zbude <= 0) return rekni(x[2], T('Na každém kuse proděláte {0}', 'You lose {0} on each one', kc(-zbude)), T('Bez slevy vám z kusu zbude {0}, ve slevě nic. Víc prodaných kusů to nezachrání.', 'At the regular price you keep {0}, on sale nothing. Selling more will not fix that.', kc(zisk)) + pravo);
        rekni(x[2], T('Musíte prodat {0}krát tolik', 'You need to sell {0} times as many', nf(k, 1)), T('Bez slevy vám z kusu zbude {0}, ve slevě {1}. Teprve při {2} kusech místo deseti vyděláte stejně jako bez slevy.', 'At the regular price you keep {0}, on sale {1}. You need {2} sales instead of ten just to earn the same.', kc(zisk), kc(zbude), nf(Math.ceil(k * 10))) + pravo);
      }
      for (var q in z) z[q].addEventListener('input', go); go();
    },
    /* Kalendář na rok: řádky [datum, název, k čemu, 1 = velký den s připomínkami 6 a 3 týdny předem] */
    kalendar: function (box) {
      var X = JSON.parse(box.getAttribute('data-x')), ak = E('div', 'ak'), R = [], dat = function (s) { var a = s.split('-'); return new Date(+a[0], a[1] - 1, +a[2]); };
      X.r.forEach(function (r) { var a = dat(r[0]); R.push([a, r[1], r[2]]); if (r[3]) { R.push([new Date(a.getFullYear(), a.getMonth(), a.getDate() - 42), T('Za 6 týdnů: {0}', '6 weeks to go: {0}', r[1]), T('Vymyslete, co nabídnete, a natočte to.', 'Decide what you offer and film it.')]); R.push([new Date(a.getFullYear(), a.getMonth(), a.getDate() - 21), T('Za 3 týdny: {0}', '3 weeks to go: {0}', r[1]), T('Pusťte první reklamu, ať zbude čas ji vyměnit.', 'Start the first ad so there is time to replace it.')]); } });
      var bk = tlac(T('Zkopírovat do tabulky', 'Copy to a spreadsheet'), function () { kopie(bk, X.r.map(function (r) { return r.slice(0, 3).join('\t'); }).join('\n')); });
      box.innerHTML = ''; ak.appendChild(tlac(T('Stáhnout do telefonu', 'Download to my phone'), function () { ics(R, T('marketingovy-kalendar-', 'marketing-calendar-') + X.rok); })); ak.appendChild(bk); box.appendChild(ak);
      box.appendChild(E('p', 'pozn', T('V kalendáři najdete i připomínky šest a tři týdny před největšími dny.', 'The file also holds reminders six and three weeks before the biggest dates.')));
    },
    /* Bio na Instagram: tři varianty, jméno do profilu a název účtu */
    bio: function (box) {
      var x = forma(box), o = E('div'), z = radky(x, [['n', T('Jméno firmy', 'Business name'), T('Salon Lucie', 'Lucy\u2019s Hair Studio')], ['c', T('Co děláte', 'What you do'), T('Kadeřnictví', 'Hair salon')], ['k', T('Kde', 'Where'), T('Praha 4, Nusle', 'Austin, East Side')], ['j', T('Čím jste jiní, jedna věc', 'One thing that sets you apart'), T('Barvíme bez amoniaku', 'Ammonia-free color')], ['o', T('Kdy máte otevřeno', 'Opening hours'), T('Út až so 9 až 18', 'Tue to Sat, 9 to 6')],
        ['v', T('Co má člověk udělat', 'What people should do'), T('Objednání v odkazu \u2193', 'Book through the link \u2193'), (cs ? [['Objednání v odkazu \u2193', 'Objednat se'], ['Rezervace v odkazu \u2193', 'Rezervovat stůl nebo pokoj'], ['E-shop v odkazu \u2193', 'Koupit v e-shopu'], ['Nejrychlejší je zavolat \u2193', 'Zavolat'], ['Pište nám do zpráv', 'Napsat zprávu']] : [['Book through the link \u2193', 'Book an appointment'], ['Reserve through the link \u2193', 'Reserve a table or a room'], ['Shop through the link \u2193', 'Buy online'], ['Fastest way: call us \u2193', 'Call'], ['Send us a message', 'Send a message']])]]);
      x[0].replaceChild(o, x[2]);
      function s(t) { return t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]/g, ''); }
      function go() {
        var h = {}; for (var q in z) h[q] = bezTecky(z[q].value); var m = h.k.split(',')[0].trim(), u = s(h.n); o.innerHTML = '';
        text(o, T('Bio po řádcích', 'Bio in lines'), [[h.c, h.k].filter(Boolean).join(', '), h.j, h.o, h.v].filter(Boolean).join('\n'), 150);
        text(o, T('Nejdřív důvod', 'Reason first'), [h.j, [h.c, h.k].filter(Boolean).join(', '), h.v].filter(Boolean).join('\n'), 150);
        text(o, T('Jméno do profilu, podle něj vás lidé hledají', 'Name for your profile, people search by it'), [h.n, [h.n.toLowerCase().indexOf(h.c.toLowerCase()) < 0 ? h.c : '', m].filter(Boolean).join(' ')].filter(Boolean).join(' | '), 64);
        if (u) text(o, T('Název účtu, kdyby byl první obsazený, vezměte další', 'Username, take the next one if the first is gone'), [u, u + '.' + s(m), u + '_' + s(h.c)].filter(function (y, i, a) { return y.length < 31 && a.indexOf(y) === i && !/[._]$/.test(y); }).join('\n'));
      }
      for (var q in z) z[q].addEventListener('input', go); go();
    },
    /* Stejné video podruhé: co čekat podle toho, jak dopadlo poprvé (studie, dvojice s odstupem aspoň týdne) */
    znovu: function (box) {
      var x = forma(box), z = radky(x, [['a', T('Kolik zhlédnutí mělo poprvé', 'Views the first time'), T('4 000', '4,000')], ['m', T('Kolik jich míváte obvykle', 'Views you usually get'), T('1 500', '1,500')]]);
      function go() {
        var a = cislo(z.a.value), m = cislo(z.m.value); if (!(a > 0 && m > 0)) return rekni(x[2], '–', T('Vyplňte obě čísla.', 'Fill in both numbers.'));
        var r = a / m, g = r < .5 ? 0 : r < 1 ? 1 : r < 2 ? 2 : r < 5 ? 3 : 4, v = m * [.76, .85, 1, 1.09, 1.26][g], q = Math.pow(10, Math.max(0, Math.floor(Math.log(v) / Math.LN10) - 1)), s = pc([67, 49, 36, 25, 8][g]);
        rekni(x[2], T('Podruhé čekejte kolem {0}', 'Expect about {0} the second time', nf(Math.round(v / q) * q)), [
          T('Poprvé mělo míň než polovinu toho, co míváte. Druhý pokus ho v datech překonal v {0} případů, na běžný příspěvek ale většinou nedosáhl. Má to smysl, když změníte první dvě vteřiny.', 'The first try got less than half of what you usually get. In our data the second one beat it {0} of the time, but rarely reached a normal post. It makes sense if you change the first two seconds.', s),
          T('Poprvé bylo pod vaším průměrem. Druhý pokus ho překonal v {0} případů, je to tedy jako hod mincí. Dejte mu jiný začátek a jiný nadpis.', 'The first try was below your usual number. The second one beat it {0} of the time, so it is a coin toss. Give it a new opening and a new title.', s),
          T('Poprvé to byl dobrý příspěvek. Podruhé ho překonalo {0} videí a obvykle dopadla jako běžný příspěvek. Pro lidi, kteří ho neviděli, ho klidně pusťte znovu.', 'The first try was a good post. {0} of repeats beat it, and most landed like a normal post. Run it again for people who missed it.', s),
          T('Poprvé se povedlo. Překonalo ho jen {0} druhých pokusů, běžný příspěvek z něj ale nejspíš bude. Schovejte si ho na týden, kdy nebudete mít co přidat.', 'The first try did well. Only {0} of repeats beat it, but you will probably still get a normal post out of it. Save it for a week when you have nothing to post.', s),
          T('Byl to hit a hity se neopakují. Předběhlo ho jen {0} druhých pokusů. Místo kopie natočte druhý díl, ten mívá o 7 procent víc zhlédnutí než běžný příspěvek.', 'That was a hit, and hits do not repeat. Only {0} of second tries beat it. Film part two instead, those get 7 percent more views than a usual post.', s)][g]);
      }
      z.a.addEventListener('input', go); z.m.addEventListener('input', go); go();
    },
    /* Plán propagace akce, otevření nebo výročí podle data */
    akce: function (box) {
      var x = forma(box), D = new Date(), p = new Date(D.getFullYear(), D.getMonth(), D.getDate() + 42), tab = E('div', 'tw'), R = [], pop = E('p', 'pozn');
      var V = cs ? { koncert: ['Koncert nebo večírek', 'Dvacet vteřin zvuku a lidí z minula. Když je to poprvé, natočte zkoušku.'], deti: ['Akce pro děti', 'Co si děti vyzkouší nebo odnesou, zblízka a bez plakátu.'], kurz: ['Kurz nebo workshop', 'Hotový výsledek a hned potom první krok, který zvládne i začátečník.'], dvere: ['Den otevřených dveří', 'Dveře, za které se běžně nesmí. Ukažte kousek a nechte je zavřít.'], trh: ['Trh nebo prodejní akce', 'Pět věcí, které tam budou, každá dvě vteřiny a s cenou.'], otevreni: ['Otevření provozovny', 'Prázdný prostor a jedna věta, co v něm bude.'], vyroci: ['Výročí firmy', 'Fotka z prvního dne a stejné místo dnes.'] }
        : { koncert: ['Concert or party', 'Twenty seconds of sound and people from last time. If it is your first one, film the rehearsal.'], deti: ['Event for kids', 'What kids get to try or take home, up close and without a poster.'], kurz: ['Class or workshop', 'The finished result, then the first step that even a beginner can do.'], dvere: ['Open house', 'A door people are not allowed through. Show a bit and let it close.'], trh: ['Market or sale', 'Five things that will be there, two seconds each, with prices.'], otevreni: ['Grand opening', 'An empty space and one sentence about what will be in it.'], vyroci: ['Business anniversary', 'A photo from day one and the same spot today.'] };
      var typ = box.getAttribute('data-x') ? JSON.parse(box.getAttribute('data-x')).t : 'koncert', z = radky(x, [['t', T('Co chystáte', 'What you are planning'), typ, Object.keys(V).map(function (k) { return [k, V[k][0]]; }), 'cely'], ['n', T('Jak se to jmenuje', 'What it is called'), T('Letní grilování', 'Summer Cookout')], ['m', T('Kde', 'Where'), T('dvorek u hospody', 'the backyard')]]), od = vstup('date', isod(p)); x[1].className = 'fs dva'; x[1].appendChild(pole(T('Datum', 'Date'), od)); x[0].replaceChild(tab, x[2]); x[0].appendChild(pop);
      if (typ === 'otevreni') { z.n.value = T('Otevíráme kavárnu', 'Our cafe opens'); z.m.value = T('Husova 12', '12 Main Street'); } if (typ === 'vyroci') { z.n.value = T('Je nám deset let', 'We turn ten'); z.m.value = T('u nás v prodejně', 'at the shop'); }
      function go() {
        var a = od.value.split('-'), t = z.t.value, n = z.n.value.trim(), m = z.m.value.trim(), dnes = new Date(D.getFullYear(), D.getMonth(), D.getDate()), K = []; if (a.length < 3) return; var den = new Date(+a[0], a[1] - 1, +a[2]);
        K.push(t === 'otevreni' ? [-42, T('Mapa a profily', 'Map and profiles'), T('Založte firmu v Mapách Google a na Instagramu. Adresa, telefon, datum otevření.', 'Create your business on Google Maps and Instagram. Address, phone, opening date.')] : [-42, T('Událost na Facebooku', 'Facebook event'), T('Název, místo, čas a cena. Přidejte spolupořadatele, ať ji uvidí i jejich lidé.', 'Name, place, time and price. Add co-hosts so their followers see it too.')]);
        K.push([-28, T('První video', 'First video'), V[t][1]], [-21, T('Reklama na okolí', 'Ads for the area'), T('Nastavte okruh, odkud lidé opravdu přijedou, a rozpočet na tři týdny.', 'Set the radius people will really travel from and a budget for three weeks.')]);
        K.push({ kurz: [-14, T('Cena a co si odnesou', 'The price and what they take home'), T('Kolik to stojí, jak dlouho to trvá a co si člověk odnese domů.', 'What it costs, how long it takes and what people go home with.')], otevreni: [-14, T('Datum a první ceny', 'The date and first prices'), T('Datum na obrazovce a tři věci z nabídky i s cenou. Obojí v našich datech přidávalo zhlédnutí.', 'The date on the screen and three things you sell, with prices. Both added views in our data.')], vyroci: [-14, T('Proč přijít zrovna ten den', 'Why come on that day'), T('Ceny z prvního dne, otevřené dveře, hudba. Jedna věc, která jindy nebude.', 'Prices from day one, an open house, music. One thing that will not happen again.')] }[t] || [-14, T('Jídlo, děti a cena', 'Food, kids and the price'), T('Tyhle tři věci měly v našich datech nejvíc zhlédnutí. Natočte každou zvlášť.', 'These three got the most views in our data. Film each one on its own.')], [-7, T('Praktické věci', 'The practical stuff'), T('Parkování, psi, karta nebo hotovost, co když bude pršet.', 'Parking, dogs, card or cash, what happens if it rains.')]);
        if (t !== 'otevreni' && t !== 'vyroci') K.push([-3, T('Kolik zbývá míst', 'How many spots are left'), T('Jedno číslo na obrazovce. Když je vstup volný, kolik lidí čekáte.', 'One number on the screen. If entry is free, how many people you expect.')]); else K.push([-5, T('Zkouška nanečisto', 'A trial run'), T('Pozvěte pár známých a natočte, co si dají a co řeknou.', 'Invite a few friends and film what they order and say.')]);
        K.push([-1, T('Zítra', 'Tomorrow'), T('Vchod, čas a jedna věc, kterou si mají vzít s sebou.', 'The entrance, the time and one thing to bring.')], [0, n || V[t][0], T('Příběhy přímo z místa, první už ráno při přípravě.', 'Stories from the spot, the first one in the morning while you set up.')], [1, T('Poděkování', 'Thank you'), t === 'otevreni' ? T('Tři fotky a co se prodalo nejvíc. Plus otevírací doba.', 'Three photos and what sold best. Plus your opening hours.') : T('Tři fotky, jména těch, kdo pomohli, a datum příště.', 'Three photos, the names of people who helped and the next date.')]);
        R = K.map(function (r) { return [new Date(den.getFullYear(), den.getMonth(), den.getDate() + r[0]), r[1], r[2], r[0] === 0]; }).filter(function (r) { return r[0] >= dnes; });
        var tb = E('table', 'pl'), th = E('thead'), h = E('tr'), bd = E('tbody'); [T('Kdy', 'When'), T('Co', 'What'), T('Jak na to', 'How to do it')].forEach(function (y) { h.appendChild(E('th', '', y)); }); th.appendChild(h); tb.appendChild(th);
        R.forEach(function (r) { var tr = E('tr', r[3] ? 'sv' : ''); tr.appendChild(E('th', '', r[0].toLocaleDateString(LOC, { weekday: 'short', day: 'numeric', month: 'numeric' }))); tr.appendChild(E('td', '', r[1])); tr.appendChild(E('td', '', r[2] + (r[3] && m ? T(' Místo: {0}.', ' Place: {0}.', m) : ''))); bd.appendChild(tr); });
        tb.appendChild(bd); tab.innerHTML = ''; tab.appendChild(tb);
        pop.textContent = !R.length ? T('Tohle datum už bylo.', 'That date has passed.') : R.length < K.length ? T('Na první kroky už je pozdě, začněte tím, co v plánu zbylo. Reklamu pusťte hned.', 'It is too late for the first steps, so start with what is left. Run ads right away.') : '';
      }
      var ak = E('div', 'ak'), bk = tlac(T('Zkopírovat do tabulky', 'Copy to a spreadsheet'), function () { kopie(bk, R.map(function (r) { return [isod(r[0]), r[1], r[2]].join('\t'); }).join('\n')); });
      ak.appendChild(bk); ak.appendChild(tlac(T('Stáhnout do kalendáře', 'Download for my calendar'), function () { ics(R, T('plan-akce', 'event-plan')); })); x[0].insertBefore(ak, pop);
      for (var q in z) z[q].addEventListener('input', go); od.addEventListener('input', go); go();
    },
    /* Text náborového příspěvku */
    nabor: function (box) {
      var x = forma(box), o = E('div'), z = radky(x, [['k', T('Koho hledáte', 'Who you need'), T('kuchaře', 'a line cook')], ['m', T('Kam', 'Where'), T('do bistra v Nuslích', 'at our diner in East Austin')], ['p', T('Kolik platíte', 'What you pay'), T('42 000 Kč čistého', '$22 an hour plus tips')], ['s', T('Kdy se pracuje', 'Hours'), T('pondělí až pátek, 7 až 15', 'Monday to Friday, 7 to 3')], ['v', T('Jedna věc, kterou jinde nemají', 'One thing others do not offer'), T('víkendy máte volné', 'every weekend off')], ['c', T('Jak se ozvat', 'How to reach you'), T('napište sem do zpráv', 'message us here')]]);
      x[0].replaceChild(o, x[2]);
      function go() {
        var h = {}; for (var q in z) h[q] = bezTecky(z[q].value); o.innerHTML = ''; var kdo = T('Hledáme {0} {1}', 'We are hiring {0} {1}', h.k, h.m).trim(), V = function (t) { return t ? velke(t) + '.' : ''; }, J = function () { return [].slice.call(arguments).filter(Boolean).join(' '); };
        text(o, T('Nadpis do videa', 'Title on the video'), J(T('Hledáme {0}.', 'We need {0}.', h.k), V(h.p)));
        text(o, T('Popisek', 'Caption'), J(kdo + '.', V(h.s), V(h.p), V(h.v), V(h.c)));
        text(o, T('Pro stálé zákazníky do příběhu', 'For regulars, in a story'), J(T('Znáte někoho, koho by to bavilo?', 'Know someone who would love this?'), kdo + '.', V(h.p), T('Pošlete mu to. Kdo nám ho přivede, dostane od nás něco dobrého.', 'Send it to them. There is a small thank you in it for you.')));
      }
      for (var q in z) z[q].addEventListener('input', go); go();
    },
    /* Obsahový plán na čtyři nebo osm týdnů. Nápady jsou ve stránce (data-x), svátky se počítají, takže plán platí i za rok. */
    plan: function (box) {
      var X = JSON.parse(box.getAttribute('data-x')), x = forma(box), dny = { 1: [2], 2: [2, 5], 3: [1, 3, 6], 4: [1, 3, 5, 6], 5: [1, 2, 3, 4, 6] }, posun = 0;
      var o = vyber(Object.keys(X.o).map(function (k) { return [k, X.o[k].n]; }), X.d), k = vyber([1, 2, 3, 4, 5].map(function (i) { return [i, cs ? i + '× týdně' : i + ' a week']; }), 3), t = vyber([[4, T('4 týdny', '4 weeks')], [8, T('8 týdnů', '8 weeks')], [13, T('čtvrt roku', 'a quarter')]], 4);
      var dnes = new Date(), p = new Date(dnes.getFullYear(), dnes.getMonth(), dnes.getDate() + ((8 - dnes.getDay()) % 7 || 7)), od = vstup('date', isod(p));
      x[1].className = 'fs dva'; x[1].appendChild(pole(T('Obor', 'Business'), o, 'cely')); x[1].appendChild(pole(T('Jak často', 'How often'), k)); x[1].appendChild(pole(T('Na jak dlouho', 'How long'), t)); x[1].appendChild(pole(T('Od', 'Starting'), od));
      function nty(y, m, dn, n) { var a = new Date(y, m, 1); return new Date(y, m, 1 + (dn - a.getDay() + 7) % 7 + 7 * (n - 1)); }
      function velikonoce(y) { var a = y % 19, b = Math.floor(y / 100), c = y % 100, e = (19 * a + b - Math.floor(b / 4) - Math.floor((b - Math.floor((b + 8) / 25) + 1) / 3) + 15) % 30, f = (32 + 2 * (b % 4) + 2 * Math.floor(c / 4) - e - c % 4) % 7, g = e + f - 7 * Math.floor((a + 11 * e + 22 * f) / 451) + 114; return new Date(y, Math.floor(g / 31) - 1, g % 31 + 1); }
      function svatky(y) {
        var B = nty(y, 10, 4, 4), po = new Date(y, 4, 31), D = function (m, q) { return new Date(y, m - 1, q); }; po.setDate(31 - (po.getDay() + 6) % 7);
        return cs ? [[D(2, 14), 'Valentýn', 6], [velikonoce(y), 'Velikonoce', 4], [nty(y, 4, 0, 2), 'Den matek', 5], [nty(y, 5, 0, 3), 'Den otců', 4], [D(9, 1), 'Začátek školy', 6], [D(10, 31), 'Halloween', 8], [new Date(y, 10, B.getDate() + 1), 'Black Friday', 3], [D(12, 24), 'Vánoce', 9], [D(12, 31), 'Silvestr', 3]]
          : [[D(2, 14), 'Valentine\u2019s Day', 6], [velikonoce(y), 'Easter', 4], [nty(y, 4, 0, 2), 'Mother\u2019s Day', 5], [po, 'Memorial Day', 2], [nty(y, 5, 0, 3), 'Father\u2019s Day', 4], [D(7, 4), 'the 4th of July', 3], [D(8, 20), 'back to school', 6], [D(10, 31), 'Halloween', 8], [B, 'Thanksgiving', 4], [new Date(y, 10, B.getDate() + 1), 'Black Friday', 3], [D(12, 25), 'Christmas', 9], [D(12, 31), 'New Year\u2019s Eve', 3]];
      }
      var tab = E('div', 'tw'), R = [], pop = E('p', 'pozn'); x[0].replaceChild(tab, x[2]); x[0].appendChild(pop);
      function go() {
        var a = od.value.split('-'); if (a.length < 3) return; var z = new Date(+a[0], a[1] - 1, +a[2]), n = +k.value, W = +t.value, ob = X.o[o.value], q = [0, 0, 0, 0]; R = [];
        z.setDate(z.getDate() - (z.getDay() + 6) % 7);
        for (var w = 0; w < W; w++) dny[n].forEach(function (dn, i) {
          var den = new Date(z.getFullYear(), z.getMonth(), z.getDate() + 7 * w + dn - 1), g = [0, 1, 2, 1, 3][n === 1 ? w % 4 : (i + (n === 2 ? 2 * (w % 2) : 0)) % 5], L = g === 1 ? ob.v : X.s[g], r = L[(q[g]++ + posun * (g + 2)) % L.length]; R.push([den, r[0], r[1]]);
        });
        var kon = R[R.length - 1][0]; svatky(z.getFullYear()).concat(svatky(z.getFullYear() + 1)).forEach(function (s) {
          var zac = new Date(s[0].getFullYear(), s[0].getMonth(), s[0].getDate() - 7 * s[2]), i = 0; if (zac < R[0][0] || zac > kon) return; while (i < R.length - 1 && (R[i][0] < zac || R[i][3])) i++;
          R[i] = [R[i][0], T('{0}: první příspěvek', 'First post for {0}', s[1]), T('Svátek je {0}, lidé začínají vybírat. Ukažte jednu věc, kterou k němu máte.', 'It falls on {0} and people start choosing now. Show one thing you have for it.', s[0].toLocaleDateString(LOC, { day: 'numeric', month: 'long' })), 1];
        });
        var tb = E('table', 'pl'), h = E('tr'), th = E('thead'), bd = E('tbody'); [T('Kdy', 'When'), T('Co', 'What'), T('Jak na to', 'How to film it')].forEach(function (y) { h.appendChild(E('th', '', y)); }); th.appendChild(h); tb.appendChild(th);
        R.forEach(function (r) { var tr = E('tr', r[3] ? 'sv' : ''); tr.appendChild(E('th', '', r[0].toLocaleDateString(LOC, { weekday: 'short', day: 'numeric', month: 'numeric' }))); tr.appendChild(E('td', '', r[1])); tr.appendChild(E('td', '', r[2])); bd.appendChild(tr); });
        tb.appendChild(bd); tab.innerHTML = ''; tab.appendChild(tb); pop.innerHTML = '';
        if (ob.u) { var l = E('a', '', T('Víc nápadů a čísla pro tenhle obor', 'More ideas and numbers for this business')); l.href = ob.u; pop.appendChild(l); }
      }
      var ak = E('div', 'ak'), bk = tlac(T('Zkopírovat do tabulky', 'Copy to a spreadsheet'), function () { kopie(bk, R.map(function (r) { return [isod(r[0]), r[1], r[2]].join('\t'); }).join('\n')); });
      ak.appendChild(bk); ak.appendChild(tlac(T('Stáhnout do kalendáře', 'Download for my calendar'), function () { ics(R, T('obsahovy-plan', 'content-plan')); }));
      ak.appendChild(tlac(T('Jiné nápady', 'Other ideas'), function () { posun++; go(); })); x[0].insertBefore(ak, pop);
      [o, k, t, od].forEach(function (e) { e.addEventListener('input', go); }); go();
    }
  };
  [].forEach.call(d.querySelectorAll('[data-nastroj]'), function (b) { var f = N[b.getAttribute('data-nastroj')]; if (f) f(b); });
})();
