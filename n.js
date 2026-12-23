/* Návody: kalkulačky, kopírování textů a přepínače. Bez knihoven, nic nikam neposílá. */
(function () {
  var d = document, en = d.documentElement.lang === 'en', all = function (s, r) { return [].slice.call((r || d).querySelectorAll(s)); };
  var T = function (c, e) { return en ? e : c; };
  function nf(x, k) { if (!isFinite(x)) return '–'; return x.toLocaleString(en ? 'en-US' : 'cs-CZ', { minimumFractionDigits: 0, maximumFractionDigits: k == null ? 0 : k }); }
  function money(x, k) { return en ? '$' + nf(x, k) : nf(x, k) + '\u00a0Kč'; }
  function pc(x, k) { return nf(x, k == null ? 1 : k) + (en ? '%' : '\u00a0%'); }
  function val(s) { s = String(s).replace(/[\s\u00a0]/g, ''); s = en ? s.replace(/,/g, '') : s.replace(/\.(?=\d{3}(\D|$))/g, '').replace(',', '.'); var x = parseFloat(s); return isFinite(x) && x >= 0 ? x : NaN; }

  /* Pole: [klíč, popisek, výchozí hodnota]. Výpočet vrací [velké číslo, vysvětlení]. */
  var C = {
    roas: { f: [['s', T('Útrata za reklamu', 'Ad spend'), T(20000, 1000)], ['t', T('Tržby z reklamy', 'Revenue from ads'), T(90000, 4500)], ['m', T('Marže před reklamou v %', 'Margin before ads, %'), 40]],
      r: function (v) { var r = v.t / v.s, b = 100 / v.m, z = v.t * v.m / 100 - v.s;
        return ['ROAS ' + nf(r, 2), T('Každá koruna v reklamě přinesla ', 'Every dollar of ads brought back ') + money(r, 2) + T(' tržeb. S marží ', ' in revenue. With a ') + pc(v.m, 1) + T(' jste na nule při ROAS ', ' margin you break even at a ROAS of ') + nf(b, 2) + T(', po zaplacení reklamy vám tedy ', ', so after paying for the ads you ') + (z >= 0 ? T('zbylo ', 'kept ') : T('chybí ', 'are short ')) + money(Math.abs(z)) + '.']; } },
    cpm: { f: [['s', T('Útrata', 'Spend'), T(5000, 500)], ['i', T('Zobrazení', 'Impressions'), T(60000, 45000)]],
      r: function (v) { var c = v.s / v.i * 1000; return ['CPM ' + money(c, 2), T('Tisíc zobrazení vás stálo ', 'A thousand impressions cost you ') + money(c, 2) + T('. Za ', '. ') + money(10 * c) + T(' byste jich koupili deset tisíc.', ' would buy ten thousand of them.')]; } },
    cpmi: { f: [['s', T('Rozpočet', 'Budget'), T(10000, 1000)], ['c', T('Cena za tisíc zobrazení (CPM)', 'Cost per thousand (CPM)'), T(90, 12)]],
      r: function (v) { var i = v.s / v.c * 1000; return [nf(i) + T(' zobrazení', ' impressions'), T('Když každý reklamu uvidí v průměru dvakrát, zasáhnete kolem ', 'If each person sees the ad twice on average, you reach about ') + nf(i / 2) + T(' lidí.', ' people.')]; } },
    ctr: { f: [['c', T('Kliknutí', 'Clicks'), 180], ['i', T('Zobrazení', 'Impressions'), 12000]],
      r: function (v) { var c = v.c / v.i * 100; return ['CTR ' + pc(c, 2), T('Ze sta zobrazení klikne ', 'Out of a hundred impressions, ') + nf(c, 1) + T(' člověka. Na jedno kliknutí potřebujete ', ' become a click. You need ') + nf(v.i / v.c) + T(' zobrazení.', ' impressions for one click.')]; } },
    cpc: { f: [['s', T('Útrata', 'Spend'), T(3000, 300)], ['c', T('Kliknutí', 'Clicks'), 420], ['k', T('Kolik lidí z webu nakoupí v %', 'Share of visitors who buy, %'), 2]],
      r: function (v) { var c = v.s / v.c; return ['CPC ' + money(c, 2), T('Když z webu nakoupí ', 'If ') + pc(v.k, 1) + T(' lidí, vyjde jeden zákazník na ', ' of visitors buy, one customer costs ') + money(c / (v.k / 100)) + '.']; } },
    cpa: { f: [['s', T('Útrata', 'Spend'), T(15000, 1500)], ['k', T('Noví zákazníci', 'New customers'), 30], ['z', T('Zisk z jednoho nákupu', 'Profit from one purchase'), T(400, 40)], ['n', T('Kolikrát přijde za rok', 'Purchases per year'), 3]],
      r: function (v) { var c = v.s / v.k, h = v.z * v.n; return ['CPA ' + money(c, 0), T('Jeden zákazník vám za rok vydělá ', 'One customer earns you ') + money(h) + T('. ', ' a year. ') + (h >= c ? T('Reklama se vyplácí, po zaplacení reklamy zbude ', 'The ads pay off, after the cost you keep ') + money(h - c) + T(' na každém.', ' on each one.') : T('Zatím proděláváte ', 'For now you lose ') + money(c - h) + T(' na každém. Snižte cenu za zákazníka, nebo ho naučte vracet se.', ' on each one. Lower the cost per customer or bring them back more often.'))]; } },
    lead: { f: [['s', T('Útrata', 'Ad spend'), T(10000, 1000)], ['l', T('Počet poptávek', 'Leads'), 40], ['k', T('Kolik z nich nakoupí v %', 'Share that become customers, %'), 20], ['z', T('Zisk z jednoho zákazníka', 'Profit per customer'), T(2500, 250)]],
      r: function (v) { var c = v.s / v.l, k = c / (v.k / 100), m = v.z * v.k / 100;
        return [T('Poptávka za ', '') + money(c, en ? 2 : 0) + T('', ' per lead'), T('Jeden zákazník vás stojí ', 'One customer costs you ') + money(k) + T('. Na nule jste, když poptávka stojí ', '. You break even at ') + money(m, en ? 2 : 0) + (c <= m ? T(', takže máte rezervu ', ' per lead, so you have ') + money(m - c, en ? 2 : 0) + T('.', ' to spare.') : T(', teď tedy platíte o ', ' per lead, so right now you pay ') + money(c - m, en ? 2 : 0) + T(' víc.', ' too much.'))]; } },
    cr: { f: [['n', T('Návštěvy webu', 'Website visits'), 3000], ['o', T('Objednávky nebo poptávky', 'Orders or leads'), 45], ['z', T('Průměrná objednávka', 'Average order'), T(1200, 60)]],
      r: function (v) { var c = v.o / v.n * 100, x = v.n * (c + .5) / 100 - v.o; return [pc(c, 2), T('Kdyby konverzní poměr stoupl o půl procentního bodu, přibude při stejné návštěvnosti ', 'If the conversion rate rose by half a point, the same traffic would bring ') + nf(x) + T(' objednávek, tedy ', ' more orders, or ') + money(x * v.z) + '.']; } },
    ab: { f: [['n', T('A: kliknutí', 'Ad A: clicks'), 600], ['a', T('A: nákupy', 'Ad A: purchases'), 12], ['m', T('B: kliknutí', 'Ad B: clicks'), 620], ['b', T('B: nákupy', 'Ad B: purchases'), 17]],
      r: function (v) { var p = v.a / v.n, q = v.b / v.m, w = (v.a + v.b) / (v.n + v.m), se = Math.sqrt(w * (1 - w) * (1 / v.n + 1 / v.m)), z = se ? Math.abs(p - q) / se : 0, t = 1 / (1 + .2316419 * z), up = .3989423 * Math.exp(-z * z / 2) * t * (.3193815 + t * (-.3565638 + t * (1.781478 + t * (-1.821256 + t * 1.330274)))), c = (1 - 2 * up) * 100, win = q > p ? 'B' : 'A', lo = Math.min(p, q), rate = 'A ' + pc(p * 100, 2) + ', B ' + pc(q * 100, 2);
        if (p === q) return [T('Zatím remíza', 'A tie so far'), rate + '.'];
        var d = lo ? (Math.max(p, q) / lo - 1) * 100 : NaN, h = lo ? T(' Lepší je zatím ', ' So far ') + win + T(' o ', ' leads by ') + pc(d, 0) + '.' : '', need = Math.ceil(16 * w * (1 - w) / Math.pow(p - q, 2));
        return [c >= 95 ? win + T(' je lepší', ' is better') : c >= 80 ? win + T(' je asi lepší', ' is probably better') : T('Může to být náhoda', 'It may be luck'), T('Nakoupilo ', 'Purchase rate: ') + rate + '.' + h + T(' Jistota ', ' Confidence ') + pc(Math.min(c, 99.9), 0) + '.' + (c >= 95 ? T(' Podle toho už se dá rozhodnout.', ' That is enough to decide.') : T(' Na jasnou odpověď by každá reklama potřebovala zhruba ', ' For a clear answer each ad would need about ') + nf(Math.max(need, 100)) + T(' kliknutí.', ' clicks.'))]; } },
    er: { f: [['v', T('Zhlédnutí', 'Views'), 5000], ['l', T('Lajky', 'Likes'), 210], ['k', T('Komentáře', 'Comments'), 9], ['s', T('Sdílení', 'Shares'), 12], ['u', T('Uložení', 'Saves'), 15]], sel: 1,
      r: function (v, o, x) { var e = (v.l + v.k + v.s + v.u) / v.v * 100, b = x.b[o], n = x.n[o], w = e >= b[3] ? T('Patříte mezi nejlepších deset procent příspěvků oboru ', 'You are in the top ten percent of posts in ') : e >= b[2] ? T('Jste v nejlepší čtvrtině příspěvků oboru ', 'You are in the top quarter of posts in ') : e >= b[1] ? T('Jste v lepší polovině příspěvků oboru ', 'You are in the better half of posts in ') : e >= b[0] ? T('Jste ve slabší polovině příspěvků oboru ', 'You are in the weaker half of posts in ') : T('Jste ve spodní čtvrtině příspěvků oboru ', 'You are in the bottom quarter of posts in ');
        return [pc(e, 1), w + n + T('. Obvyklý příspěvek tu má zapojení ', '. The usual post there has an engagement rate of ') + pc(b[1], 1) + T(', nejlepší čtvrtina začíná na ', ', the top quarter starts at ') + pc(b[2], 1) + '.']; } },
    budget: { f: [['k', T('Kolik nových zákazníků chcete za měsíc', 'New customers you want per month'), 20], ['h', T('Zisk z jednoho zákazníka za rok', 'Yearly profit per customer'), T(1600, 160)], ['p', T('Kolik z něj dáte do reklamy v %', 'Share of it you put into ads, %'), 30]],
      r: function (v) { var c = v.h * v.p / 100; return [money(c * v.k) + T(' měsíčně', ' a month'), T('Za jednoho zákazníka můžete dát ', 'You can spend ') + money(c) + T(', to je ', ' per customer, which is ') + money(c * v.k / 30) + T(' denně. Jestli tolik zákazník opravdu stojí, ukáže první týden.', ' a day. The first week will show whether a customer really costs that much.')]; } }
  };
  all('[data-calc]').forEach(function (box, bi) {
    var c = C[box.getAttribute('data-calc')], x = JSON.parse(box.getAttribute('data-x') || '{}'); if (!c) return;
    var f = d.createElement('form'), fs = d.createElement('div'), out = d.createElement('output'), el = {}; fs.className = 'fs'; f.noValidate = true;
    function add(k, label, node) { var l = d.createElement('label'); node.id = 'c' + bi + k; l.htmlFor = node.id; l.appendChild(d.createTextNode(label)); l.appendChild(node); fs.appendChild(l); el[k] = node; }
    if (c.sel) { var s = d.createElement('select'); Object.keys(x.b).forEach(function (k) { var o = d.createElement('option'); o.value = k; o.textContent = x.n[k]; if (k === x.d) o.selected = true; s.appendChild(o); }); add('_', T('Obor', 'Industry'), s); }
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
