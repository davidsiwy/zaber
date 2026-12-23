/* Návody: kalkulačky, kopírování textů a přepínače. Bez knihoven, nic nikam neposílá.
   Texty jsou vždy celé věty s místy {0}, {1}: další jazyky z nich skládá tools/jazyky.py do /de/n.js a podobně. */
(function () {
  var d = document, lang = d.documentElement.lang || 'cs', cs = lang === 'cs', all = function (s, r) { return [].slice.call((r || d).querySelectorAll(s)); };
  var LOC = { cs: 'cs-CZ', en: 'en-US' }[lang] || lang, CUR = { cs: 'CZK', en: 'USD', pl: 'PLN' }[lang] || 'EUR', K = cs ? 0 : 2;
  function D(c, e) { return cs ? c : e; }                                        // výchozí čísla do polí
  function T(c, e) { var a = arguments; return (cs ? c : e).replace(/\{(\d)\}/g, function (m, i) { return a[+i + 2]; }); }  // věta a hodnoty do ní
  function nf(x, k) { if (!isFinite(x)) return '–'; return x.toLocaleString(LOC, { minimumFractionDigits: 0, maximumFractionDigits: k || 0 }); }
  function money(x, k, c) { if (!isFinite(x)) return '–'; return x.toLocaleString(LOC, { style: 'currency', currency: c || CUR, minimumFractionDigits: 0, maximumFractionDigits: k || 0 }); }
  function pc(x, k) { return nf(x, k == null ? 1 : k) + (lang === 'en' || lang === 'pl' ? '%' : '\u00a0%'); }
  function val(s) { s = String(s).replace(/[\s\u00a0]/g, ''); s = lang === 'en' ? s.replace(/,/g, '') : s.replace(/\.(?=\d{3}(\D|$))/g, '').replace(',', '.'); var x = parseFloat(s); return isFinite(x) && x >= 0 ? x : NaN; }

  /* Pole: [klíč, popisek, výchozí hodnota]. Výpočet vrací [velké číslo, vysvětlení]. */
  var C = {
    roas: { f: [['s', T('Útrata za reklamu', 'Ad spend'), D(20000, 1000)], ['t', T('Tržby z reklamy', 'Revenue from ads'), D(90000, 4500)], ['m', T('Marže před reklamou v %', 'Margin before ads, %'), 40]],
      r: function (v) { var r = v.t / v.s, b = 100 / v.m, z = v.t * v.m / 100 - v.s, a = [money(r, 2), pc(v.m, 1), nf(b, 2), money(Math.abs(z))];
        return [T('ROAS {0}', 'ROAS {0}', nf(r, 2)), z >= 0 ? T('Každá koruna v reklamě přinesla {0} tržeb. S marží {1} jste na nule při ROAS {2}, po zaplacení reklamy vám tedy zbylo {3}.', 'Every dollar of ads brought back {0} in revenue. With a {1} margin you break even at a ROAS of {2}, so after paying for the ads you kept {3}.', a[0], a[1], a[2], a[3])
          : T('Každá koruna v reklamě přinesla {0} tržeb. S marží {1} jste na nule při ROAS {2}, po zaplacení reklamy vám tedy chybí {3}.', 'Every dollar of ads brought back {0} in revenue. With a {1} margin you break even at a ROAS of {2}, so after paying for the ads you are short {3}.', a[0], a[1], a[2], a[3])]; } },
    cpm: { f: [['s', T('Útrata', 'Spend'), D(5000, 500)], ['i', T('Zobrazení', 'Impressions'), D(60000, 45000)]],
      r: function (v) { var c = v.s / v.i * 1000; return [T('CPM {0}', 'CPM {0}', money(c, 2)), T('Tisíc zobrazení vás stálo {0}. Za {1} byste jich koupili deset tisíc.', 'A thousand impressions cost you {0}. {1} would buy ten thousand of them.', money(c, 2), money(10 * c))]; } },
    cpmi: { f: [['s', T('Rozpočet', 'Budget'), D(10000, 1000)], ['c', T('Cena za tisíc zobrazení (CPM)', 'Cost per thousand (CPM)'), D(90, 12)]],
      r: function (v) { var i = v.s / v.c * 1000; return [T('{0} zobrazení', '{0} impressions', nf(i)), T('Když každý reklamu uvidí v průměru dvakrát, zasáhnete kolem {0} lidí.', 'If each person sees the ad twice on average, you reach about {0} people.', nf(i / 2))]; } },
    ctr: { f: [['c', T('Kliknutí', 'Clicks'), 180], ['i', T('Zobrazení', 'Impressions'), 12000]],
      r: function (v) { var c = v.c / v.i * 100; return [T('CTR {0}', 'CTR {0}', pc(c, 2)), T('Ze sta zobrazení klikne {0} člověka. Na jedno kliknutí potřebujete {1} zobrazení.', 'Out of a hundred impressions, {0} become a click. You need {1} impressions for one click.', nf(c, 1), nf(v.i / v.c))]; } },
    cpc: { f: [['s', T('Útrata', 'Spend'), D(3000, 300)], ['c', T('Kliknutí', 'Clicks'), 420], ['k', T('Kolik lidí z webu nakoupí v %', 'Share of visitors who buy, %'), 2]],
      r: function (v) { var c = v.s / v.c; return [T('CPC {0}', 'CPC {0}', money(c, 2)), T('Když z webu nakoupí {0} lidí, vyjde jeden zákazník na {1}.', 'If {0} of visitors buy, one customer costs {1}.', pc(v.k, 1), money(c / (v.k / 100)))]; } },
    cpa: { f: [['s', T('Útrata', 'Spend'), D(15000, 1500)], ['k', T('Noví zákazníci', 'New customers'), 30], ['z', T('Zisk z jednoho nákupu', 'Profit from one purchase'), D(400, 40)], ['n', T('Kolikrát přijde za rok', 'Purchases per year'), 3]],
      r: function (v) { var c = v.s / v.k, h = v.z * v.n; return [T('CPA {0}', 'CPA {0}', money(c, 0)), h >= c ? T('Jeden zákazník vám za rok vydělá {0}. Reklama se vyplácí, po zaplacení reklamy zbude {1} na každém.', 'One customer earns you {0} a year. The ads pay off, after the cost you keep {1} on each one.', money(h), money(h - c))
          : T('Jeden zákazník vám za rok vydělá {0}. Zatím proděláváte {1} na každém. Snižte cenu za zákazníka, nebo ho naučte vracet se.', 'One customer earns you {0} a year. For now you lose {1} on each one. Lower the cost per customer or bring them back more often.', money(h), money(c - h))]; } },
    lead: { f: [['s', T('Útrata', 'Ad spend'), D(10000, 1000)], ['l', T('Počet poptávek', 'Leads'), 40], ['k', T('Kolik z nich nakoupí v %', 'Share that become customers, %'), 20], ['z', T('Zisk z jednoho zákazníka', 'Profit per customer'), D(2500, 250)]],
      r: function (v) { var c = v.s / v.l, k = c / (v.k / 100), m = v.z * v.k / 100;
        return [T('Poptávka za {0}', '{0} per lead', money(c, K)), c <= m ? T('Jeden zákazník vás stojí {0}. Na nule jste, když poptávka stojí {1}, takže máte rezervu {2}.', 'One customer costs you {0}. You break even at {1} per lead, so you have {2} to spare.', money(k), money(m, K), money(m - c, K))
          : T('Jeden zákazník vás stojí {0}. Na nule jste, když poptávka stojí {1}, teď tedy platíte o {2} víc.', 'One customer costs you {0}. You break even at {1} per lead, so right now you pay {2} too much.', money(k), money(m, K), money(c - m, K))]; } },
    cr: { f: [['n', T('Návštěvy webu', 'Website visits'), 3000], ['o', T('Objednávky nebo poptávky', 'Orders or leads'), 45], ['z', T('Průměrná objednávka', 'Average order'), D(1200, 60)]],
      r: function (v) { var c = v.o / v.n * 100, x = v.n * (c + .5) / 100 - v.o; return [pc(c, 2), T('Kdyby konverzní poměr stoupl o půl procentního bodu, přibude při stejné návštěvnosti {0} objednávek, tedy {1}.', 'If the conversion rate rose by half a point, the same traffic would bring {0} more orders, or {1}.', nf(x), money(x * v.z))]; } },
    ab: { f: [['n', T('A: kliknutí', 'Ad A: clicks'), 600], ['a', T('A: nákupy', 'Ad A: purchases'), 12], ['m', T('B: kliknutí', 'Ad B: clicks'), 620], ['b', T('B: nákupy', 'Ad B: purchases'), 17]],
      r: function (v) { var p = v.a / v.n, q = v.b / v.m, w = (v.a + v.b) / (v.n + v.m), se = Math.sqrt(w * (1 - w) * (1 / v.n + 1 / v.m)), z = se ? Math.abs(p - q) / se : 0, t = 1 / (1 + .2316419 * z), up = .3989423 * Math.exp(-z * z / 2) * t * (.3193815 + t * (-.3565638 + t * (1.781478 + t * (-1.821256 + t * 1.330274)))), c = (1 - 2 * up) * 100, win = q > p ? 'B' : 'A', lo = Math.min(p, q), rate = 'A ' + pc(p * 100, 2) + ', B ' + pc(q * 100, 2);
        if (p === q) return [T('Zatím remíza', 'A tie so far'), rate + '.'];
        var need = Math.ceil(16 * w * (1 - w) / Math.pow(p - q, 2)), say = [T('Nakoupilo {0}.', 'Purchase rate: {0}.', rate)];
        if (lo) say.push(T('Lepší je zatím {0} o {1}.', 'So far {0} leads by {1}.', win, pc((Math.max(p, q) / lo - 1) * 100, 0)));
        say.push(T('Jistota {0}.', 'Confidence {0}.', pc(Math.min(c, 99.9), 0)), c >= 95 ? T('Podle toho už se dá rozhodnout.', 'That is enough to decide.') : T('Na jasnou odpověď by každá reklama potřebovala zhruba {0} kliknutí.', 'For a clear answer each ad would need about {0} clicks.', nf(Math.max(need, 100))));
        return [c >= 95 ? T('{0} je lepší', '{0} is better', win) : c >= 80 ? T('{0} je asi lepší', '{0} is probably better', win) : T('Může to být náhoda', 'It may be luck'), say.join(' ')]; } },
    er: { f: [['v', T('Zhlédnutí', 'Views'), 5000], ['l', T('Lajky', 'Likes'), 210], ['k', T('Komentáře', 'Comments'), 9], ['s', T('Sdílení', 'Shares'), 12], ['u', T('Uložení', 'Saves'), 15]], sel: T('Obor', 'Industry'),
      r: function (v, o, x) { var e = (v.l + v.k + v.s + v.u) / v.v * 100, b = x.b[o], n = x.n[o];
        return [pc(e, 1), (e >= b[3] ? T('Patříte mezi nejlepších deset procent příspěvků oboru {0}.', 'You are in the top ten percent of posts in {0}.', n) : e >= b[2] ? T('Jste v nejlepší čtvrtině příspěvků oboru {0}.', 'You are in the top quarter of posts in {0}.', n) : e >= b[1] ? T('Jste v lepší polovině příspěvků oboru {0}.', 'You are in the better half of posts in {0}.', n)
          : e >= b[0] ? T('Jste ve slabší polovině příspěvků oboru {0}.', 'You are in the weaker half of posts in {0}.', n) : T('Jste ve spodní čtvrtině příspěvků oboru {0}.', 'You are in the bottom quarter of posts in {0}.', n)) + ' ' + T('Obvyklý příspěvek tu má zapojení {0}, nejlepší čtvrtina začíná na {1}.', 'The usual post there has an engagement rate of {0}, the top quarter starts at {1}.', pc(b[1], 1), pc(b[2], 1))]; } },
    budget: { f: [['k', T('Kolik nových zákazníků chcete za měsíc', 'New customers you want per month'), 20], ['h', T('Zisk z jednoho zákazníka za rok', 'Yearly profit per customer'), D(1600, 160)], ['p', T('Kolik z něj dáte do reklamy v %', 'Share of it you put into ads, %'), 30]],
      r: function (v) { var c = v.h * v.p / 100; return [T('{0} měsíčně', '{0} a month', money(c * v.k)), T('Za jednoho zákazníka můžete dát {0}, to je {1} denně. Jestli tolik zákazník opravdu stojí, ukáže první týden.', 'You can spend {0} per customer, which is {1} a day. The first week will show whether a customer really costs that much.', money(c), money(c * v.k / 30))]; } }
  };
  all('[data-calc]').forEach(function (box, bi) {
    var c = C[box.getAttribute('data-calc')], x = JSON.parse(box.getAttribute('data-x') || '{}'); if (!c) return;
    var f = d.createElement('form'), fs = d.createElement('div'), out = d.createElement('output'), el = {}; fs.className = 'fs'; f.noValidate = true;
    function add(k, label, node) { var l = d.createElement('label'); node.id = 'c' + bi + k; l.htmlFor = node.id; l.appendChild(d.createTextNode(label)); l.appendChild(node); fs.appendChild(l); el[k] = node; }
    if (c.sel) { var s = d.createElement('select'); Object.keys(x.b).forEach(function (k) { var o = d.createElement('option'); o.value = k; o.textContent = x.n[k]; if (k === x.d) o.selected = true; s.appendChild(o); }); add('_', c.sel, s); }
    c.f.forEach(function (q) { var i = d.createElement('input'); i.type = 'text'; i.inputMode = 'decimal'; i.autocomplete = 'off'; i.value = nf(q[2], 2); add(q[0], q[1], i); });
    function go() { var v = {}, bad = false; c.f.forEach(function (q) { v[q[0]] = val(el[q[0]].value); if (isNaN(v[q[0]])) bad = true; }); var r = bad ? null : c.r(v, el._ && el._.value, x);
      out.innerHTML = ''; var b = d.createElement('b'), t = d.createElement('span'); b.textContent = r && !/–|NaN/.test(r[0]) ? r[0] : '–'; t.textContent = b.textContent === '–' ? T('Vyplňte všechna pole čísly většími než nula.', 'Fill in every field with a number above zero.') : r[1]; out.appendChild(b); out.appendChild(t); }
    f.addEventListener('input', go); f.addEventListener('submit', function (e) { e.preventDefault(); go(); }); f.appendChild(fs); f.appendChild(out); box.innerHTML = ''; box.appendChild(f); go();
  });
  d.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('[data-copy],[data-copyall]'); if (!b) return;
    var t = b.hasAttribute('data-copyall') ? all(b.getAttribute('data-copyall')).filter(function (x) { return x.offsetParent; }).map(function (x) { return x.textContent; }).join(b.getAttribute('data-j') || '\n') : b.parentNode.firstChild.textContent, w = b.textContent;
    navigator.clipboard.writeText(t).then(function () { b.textContent = T('Zkopírováno', 'Copied'); b.classList.add('ok'); setTimeout(function () { b.textContent = w; b.classList.remove('ok'); }, 1500); });
  });
  all('.pick').forEach(function (p) {
    var bs = all('button', p), show = function (k) { bs.forEach(function (b) { b.setAttribute('aria-pressed', b.value === k); }); all('[data-in="' + p.id + '"]').forEach(function (x) { x.hidden = x.getAttribute('data-v') !== k; }); };
    p.addEventListener('click', function (e) { if (e.target.value) show(e.target.value); }); p.hidden = false; show(bs[0].value);
  });
})();
