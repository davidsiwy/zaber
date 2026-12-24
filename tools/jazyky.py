"""Web v dalších jazycích. Vychází z hotových anglických stránek (en/): text vymění za překlad, adresy, čísla a data převede.

    python3 tools/jazyky.py vypis de [kolik]     co ještě není přeložené, v pořadí stránek (číslované řádky)
    python3 tools/jazyky.py vloz de soubor.txt   překlady řádek po řádku ve stejném pořadí uloží do tools/l10n/de/texty.json
    python3 tools/jazyky.py                      postaví všechny jazyky, které mají v data/jazyky.json "web": true

tools/l10n/<jazyk>/stranky.json  anglická adresa -> místní adresa. Stránka, která tam není, v jazyce není a odkazy na ni zmizí.
tools/l10n/<jazyk>/texty.json    anglický text -> místní text. Odkazy v textu jsou <a1>…</a1>, čísla v krátkých textech #."""
import html, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SITE = 'https://reklo.cz'; L10N = os.path.join(ROOT, 'tools', 'l10n')
rd = lambda p: open(p, encoding='utf-8').read()


def wr(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf-8').write(s)


JAZYKY = json.loads(rd(os.path.join(ROOT, 'tools', 'data', 'jazyky.json')))
INLINE = {'b', 'a', 'em', 'br', 'sup', 'sub', 'code'}
NUM = re.compile(r'(?<![\w$#])[+−-]?\d[\d,]*(?:\.\d+)?(?:[KM](?!\w))?(?:%)?')
LET = re.compile(r'[^\W\d_]{2,}')
ATTR = ('alt', 'aria-label', 'placeholder', 'title', 'data-h', 'data-t', 'data-l')
STEJNE = {'Reklo', 'Instagram', 'TikTok', 'Facebook', 'info@reklo.cz', 'Reels', 'Reel', 'CPM', 'CPC', 'CTR', 'ROAS', 'UGC', 'KPI', 'Čeština', 'English', 'Deutsch', 'Polski', 'Español', 'Français', 'Italiano', 'Slovenčina', 'Magu', 'Tasker', 'Vista Resort'}  # v každém jazyce stejně
# Ceny Rekla v jiné měně. Zapíná se v data/jazyky.json u jazyka ("mena": {"zapnuto": true, …}), na zkoušku MENA=1 v prostředí. Stejná čísla má server (functions/index.js) a appka (src/lib/plans.ts).
CENY = {'EUR': {'89': '79', '159': '145', '289': '269', '579': '539', '45': '39', '110': '99', '310': '279'}, 'PLN': {'89': '339', '159': '619', '289': '1149', '579': '2290', '45': '169', '110': '419', '310': '1190'}}
CENA_EN = re.compile(r'\$(?:89|159|289|579|45|110|310)(?![\d.])'); ZNAK = {'EUR': '€', 'PLN': 'zł'}
# Anglické stránky jen pro jednu zemi (tools/kalendare.py): Google je bere jako verze stejné stránky, z ostatních jazyků se na ně odkazuje anglicky.
OBLASTI = {'en-GB': 'marketing-calendar-2027-uk', 'en-CA': 'marketing-calendar-2027-canada', 'en-AU': 'marketing-calendar-2027-australia'}; ZAKLAD = 'social-media-calendar-2027'
EN_DNY = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']


class Jazyk:
    def __init__(s, l):
        s.l, s.c = l, JAZYKY[l]; d = os.path.join(L10N, l)
        s.stranky = json.loads(rd(os.path.join(d, 'stranky.json'))); p = os.path.join(d, 'texty.json')
        s.t = json.loads(rd(p)) if os.path.exists(p) else {}
        m = s.c.get('mena') or {}; s.kod = m.get('kod') if m.get('zapnuto') or os.environ.get('MENA') else None
        if s.kod:
            for tx in [s.t] + [v for v in s.t.values() if isinstance(v, dict)]:
                for k, v in tx.items():
                    if isinstance(v, str) and CENA_EN.search(k): tx[k] = re.sub(r'(?<![\d.,])(89|159|289|579|45|110|310)([\s\xa0]?)\$', lambda x: CENY[s.kod][x.group(1)] + x.group(2) + ZNAK[s.kod], v)
                    if isinstance(v, str) and re.search('US dollars|USD', k): tx[k] = s.slova(tx[k])
        s.plain = {re.sub(r'<[^>]+>', '', k): re.sub(r'<[^>]+>', '', v) for k, v in s.t.items() if not k.startswith('@')}
        s.chybi, s.page = {}, ''; p = os.path.join(d, 'skript.json'); s.skript = json.loads(rd(p)) if os.path.exists(p) else []

    def slova(s, t):
        for a, b in (s.c['mena']['slova'] if s.kod else ()): t = re.sub(re.escape(a).replace('\\ ', r'[\s\xa0]'), b, t)
        return t

    # --- čísla ---
    def cislo(s, x):
        c = s.c; m = re.fullmatch(r'([+−-]?)(\d[\d,]*)(\.\d+)?([KM])?(%)?', x)
        if not m: return x
        z, a, d, k, p = m.groups(); a = a.replace(',', '' if s.l == 'pl' and len(a) == 5 else c['tisic'])   # polsky se čtyřmístná čísla píšou bez mezery
        d = (c['desetin'] + d[1:]) if d else ''
        return f'{"−" if z == "-" else z}{a}{d}' + (c[k] if k else '') + (c['procento'] if p else '')

    def cisla(s, x): return NUM.sub(lambda m: s.cislo(m.group(0)), x)

    # --- jeden text ---
    def text(s, key, kde=''):
        """Překlad textu, nebo None. kde: title, desc."""
        for d in (s.t.get('@' + s.page, {}), s.t):
            for k in ((kde + ':' + key, key) if kde else (key,)):
                if k in d: return d[k]
        if key in STEJNE: return key
        if not LET.search(re.sub(r'<[^>]+>', '', NUM.sub('', key))) and '$' not in key: return s.cisla(key)
        m = re.fullmatch(r'(\w+day) (\d+) (AM|PM): (\S+)', key)
        if m: return s.c['bunka'].format(d=s.c['dny'][EN_DNY.index(m.group(1))], h=int(m.group(2)) % 12 + (12 if m.group(3) == 'PM' else 0), p=s.cislo(m.group(4)))
        if len(re.sub(r'<[^>]+>', '', key).split()) <= 12:
            k = NUM.sub('#', key)
            if k != key:
                for d in (s.t.get('@' + s.page, {}), s.t):
                    if k in d:
                        n = iter(NUM.findall(key)); return re.sub('#', lambda m: s.cislo(next(n, '')), d[k])
        return None

    def jednotka(s, raw, exs=False):
        """Kus textu i s vloženými značkami."""
        if not re.search(r'\w', re.sub(r'<[^>]+>', '', raw)): return s.inl(raw)
        a = len(raw) - len(raw.lstrip()); b = len(raw.rstrip()); pre, core, post = raw[:a], raw[a:b], raw[b:]
        while True:
            m = re.match(r'(<(b|a|em)\b[^>]*>)(.*)(</\2>)$', core, re.S)
            if not m or re.search(rf'<{m.group(2)}\b', m.group(3)): break
            pre += s.inl(m.group(1)); core = m.group(3); post = m.group(4) + post
        m = re.match(r'(<b>)([^<]+)(</b>)(\S.*)$', core, re.S)
        if m and re.match(r'[^\W\d]|<', m.group(4)): return pre + '<b>' + s.jednotka(m.group(2), exs) + '</b>' + s.jednotka(m.group(4), exs) + post
        if len(re.findall(r'<a\b', core)) > 1 and re.fullmatch(r'(?:\s*<a\b[^>]*>(?:(?!</a>).)*</a>\s*)+', core, re.S): return pre + ''.join(s.jednotka(x, exs) for x in re.findall(r'\s*<a\b[^>]*>(?:(?!</a>).)*</a>\s*', core, re.S)) + post
        tagy = []
        def ven(m): tagy.append(m.group(0)); return f'<a{len(tagy)}>'
        key = re.sub(r'<a\b[^>]*>', ven, core); n = [0]
        def konec(m): n[0] += 1; return f'</a{n[0]}>'
        key = re.sub(r'</a>', konec, key); key = re.sub(r'\s+', ' ', html.unescape(key.replace('&lt;', '‹').replace('&gt;', '›')))
        if exs:
            t = s.text(key) if re.fullmatch(r'[\d.,KM]+ views, \d+\s?s', key) else re.sub(r'(?:(?<=>)|^)[\d.,]+×(?=<|$)', lambda m: s.cisla(m.group(0)), key)
        else: t = s.text(key)
        if t is None: s.chybi.setdefault(key, s.page); return pre + s.inl(core) + post
        t = re.sub(r'&(?!#?\w+;)', '&amp;', t).replace('‹', '&lt;').replace('›', '&gt;')
        t = re.sub(r'<a(\d+)>', lambda m: s.inl(tagy[int(m.group(1)) - 1]), t); t = re.sub(r'</a\d+>', '</a>', t)
        return pre + t + post

    # --- adresy ---
    def cesta(s, u):
        """/en/slug/ -> /de/místní-slug/, None když stránka v jazyce není."""
        m = re.match(r'/en/([\w./-]*)(.*)$', u, re.S)
        if not m: return u
        p, z = m.groups(); p = p.strip('/')
        if p == '': return f'/{s.l}/{z}'
        if p in s.stranky: return f'/{s.l}/{s.stranky[p]}/{z}'
        if p in OBLASTI.values(): return u
        if p.endswith('.html') or p == 'delete-data': return f'/{s.l}/{s.c["pravni"][p]}{z.lstrip("/") if p == "delete-data" else z}' if p in s.c.get('pravni', {}) else u
        return None

    def odkazy(s, tag):
        def f(m):
            u = m.group(2); v = s.cesta(u) if u.startswith('/en/') else u
            if v is None: return m.group(1) + '"#"' + ' data-pryc=""'
            v = v.replace('?lang=en', f'?lang={s.l}'); return f'{m.group(1)}"{v}"'
        return re.sub(r'(\bhref=)"([^"]*)"', f, tag)

    def inl(s, raw):
        """Odkazy uvnitř textu: adresa i popisky pro čtečky."""
        return re.sub(r'<a\b[^>]*>', lambda m: s.znacka(m.group(0)), raw)

    def znacka(s, tag):
        tag = s.odkazy(tag)
        def f(m):
            k = re.sub(r'\s+', ' ', html.unescape(m.group(2))).strip()
            if not re.search(r'\w', k): return m.group(0)
            t = s.text(k) or s.plain.get(k)
            if t is None: s.chybi.setdefault(k, s.page); return m.group(0)
            return f'{m.group(1)}="{html.escape(re.sub(r"<[^>]+>", "", t), quote=True)}"'
        tag = re.sub(r'(?<![\w-])(' + '|'.join(ATTR) + r')="([^"]*)"', f, tag)
        m = re.search(r"data-x='([^']*)'", tag)
        if m:
            x = json.loads(html.unescape(m.group(1)))
            if isinstance(x.get('n'), dict): x['n'] = {k: s.text(v) or s.chybi.setdefault(v, s.page) or v for k, v in x['n'].items()}
            tag = tag.replace(m.group(0), "data-x='" + json.dumps(x, ensure_ascii=False).replace("'", '&#x27;') + "'")
        return tag.replace('name="lang" value="en"', f'name="lang" value="{s.l}"')

    # --- celá stránka ---
    def telo(s, x):
        out, buf, exs = [], [], [0]
        def flush():
            if buf: out.append(s.jednotka(''.join(buf), bool(exs[0]))); buf.clear()
        for tok in re.split(r'(<!--.*?-->|<(?:script|style|svg)\b.*?</(?:script|style|svg)>|<[^>]+>)', x, flags=re.S):
            if not tok: continue
            m = re.match(r'</?([a-z0-9]+)', tok)
            if not tok.startswith('<') or (m and m.group(1) in INLINE and not re.match(r'<(?:script|style|svg)', tok)): buf.append(tok); continue
            flush()
            if re.match(r'<ul class="exs"', tok): exs[0] = 1
            elif exs[0] and tok == '</ul>': exs[0] = 0
            out.append(tok if tok.startswith(('<!--', '<script', '<style', '<svg')) else s.znacka(tok))
        flush(); return ''.join(out)

    def ld(s, x, klic=''):
        if isinstance(x, dict) and s.kod and x.get('priceCurrency') == 'USD': x = {**x, 'priceCurrency': s.kod, **{k: CENY[s.kod].get(x[k], x[k]) for k in ('price', 'lowPrice', 'highPrice') if k in x}}
        if isinstance(x, dict) and x.get('@type') == 'ItemList' and isinstance(x.get('itemListElement'), list):
            k = [e for e in x['itemListElement'] if not str(e.get('url', '')).startswith(SITE + '/en/') or str(e['url'])[len(SITE) + 4:].strip('/') in s.stranky]
            x = {**x, 'numberOfItems': len(k), 'itemListElement': [{**e, 'position': i + 1} for i, e in enumerate(k)]}
        if isinstance(x, dict): return {k: (s.l if k == 'inLanguage' else s.ld(v, k)) for k, v in x.items()}
        if isinstance(x, list): return [s.ld(v, klic) for v in x]
        if not isinstance(x, str): return x
        if x.startswith(SITE): v = s.cesta(x[len(SITE):]) if x[len(SITE):].startswith('/en/') else x[len(SITE):]; return SITE + (v if v is not None else '/en/')
        if klic in ('name', 'headline', 'description', 'text', 'variableMeasured', 'alternateName', 'slogan') and x not in ('Reklo', 'STRACTLY s.r.o.'):
            k = re.sub(r'\s+', ' ', html.unescape(x)).strip(); t = s.text(k, 'desc') or s.plain.get(k) or s.plain.get(k.replace("'", '’').replace('"', '”'))
            if t is None:
                if f'desc:{k}' not in s.chybi: s.chybi.setdefault(k, s.page)
                return x
            return re.sub(r'<[^>]+>', '', t)
        return x

    def stranka(s, en, kam):
        s.page = en; x = rd(os.path.join(ROOT, 'en', en, 'index.html') if en else os.path.join(ROOT, 'en', 'index.html'))
        if '<!-- přestěhováno -->' in x[:600]: raise SystemExit('en/ je jen přesměrování, nejdřív web znovu postavte: bash tools/vse.sh')
        h, b = x.split('</head>', 1); url = f'{SITE}/{s.l}/{kam}/' if kam else f'{SITE}/{s.l}/'
        b = re.sub(rf'<li[^>]*>\s*<a href="/en/(?:{"|".join(OBLASTI.values())})/"(?:(?!</li>).)*</li>', '', b, flags=re.S)   # karty stránek jen pro jednu zemi
        def meta(m, kde):
            k = re.sub(r'\s+', ' ', html.unescape(m.group(2))).strip(); t = s.text(k, kde)
            if t is None: s.chybi.setdefault(f'{kde}:{k}', s.page); return m.group(0)
            return m.group(1) + html.escape(t, quote=True) + m.group(3)
        h = h.replace('<html lang="en"', f'<html lang="{s.l}"').replace('content="en_US"', f'content="{s.c["locale"]}"')
        h = re.sub(r'(<title>)(.*?)(</title>)', lambda m: meta(m, 'title'), h, flags=re.S); h = re.sub(r'(<meta (?:property="og:title"|name="twitter:title") content=")([^"]*)(")', lambda m: meta(m, 'title'), h)
        h = re.sub(r'(<meta (?:name="description"|property="og:description"|name="twitter:description") content=")([^"]*)(")', lambda m: meta(m, 'desc'), h)
        h = re.sub(r'(<link rel="canonical" href=")[^"]*(")', rf'\g<1>{url}\2', h); h = re.sub(r'(<meta property="og:url" content=")[^"]*(")', rf'\g<1>{url}\2', h)
        h = re.sub(r'(?:<link rel="alternate" hreflang="[^"]*" href="[^"]*">\n?)+', '<!--hreflang-->\n', h); h = h.replace('href="/en/feed.xml"', f'href="/{s.l}/feed.xml"')
        h = re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>\n?', '', h)
        og = f'/media/og/{s.l}-{kam.replace("/", "-")}.jpg' if kam else f'/media/og/{s.l}.jpg'; m = re.search(r'/media/og/[\w.-]+\.jpg', h)   # obrázek pro sdílení dělá tools/og.mjs
        if m and os.path.exists(os.path.join(ROOT, og[1:])): h = h.replace(m.group(0), og)
        h = re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', lambda m: m.group(1) + json.dumps(s.ld(json.loads(m.group(2))), ensure_ascii=False) + m.group(3), h, flags=re.S)
        def den(m):
            t = s.c['meta']; d = f'{int(m.group(2))}'; return m.group(0) if not t else t.replace('{d}', d).replace('{m}', s.c['mesice'][EN_M.index(m.group(1))]).replace('{y}', m.group(3)).replace('{n}', m.group(4)).join(['<p class="meta">', '</p>'])
        b = re.sub(r'<p class="meta">Reklo, updated (\w+) (\d+), (\d{4}), (\d+) min read</p>', lambda m: '<!--m-->' + den(m) + '<!--/m-->', b)
        kal = os.path.join(L10N, s.l, 'kalendar.json')   # kalendář svátků má každá země vlastní: tools/l10n/<jazyk>/kalendar.json, 12 měsíců, řádek = kdy, co, k čemu
        if en.startswith('social-media-calendar') and os.path.exists(kal):
            hl = [html.escape(s.text(k), quote=True) for k in ('When', 'What', 'How to use it')]; mes = iter(json.loads(rd(kal)))
            bunky = lambda r: f'<tr><td data-h="{hl[0]}" class="k">{html.escape(r[0], quote=False)}</td><th data-h="{hl[1]}">{html.escape(r[1], quote=False)}</th><td data-h="{hl[2]}">{html.escape(r[2], quote=False)}</td></tr>'
            b = re.sub(r'<tbody>.*?</tbody>', lambda m: '<!--m--><tbody>' + ''.join(bunky(r) for r in next(mes)) + '</tbody><!--/m-->', b, flags=re.S)
            import kalendar_ics; kalendar_ics.soubor(s.l, s.l, [(a, z, r[1], r[2]) for m in json.loads(rd(kal)) for r in m for a, z in (r[3] if len(r) > 3 else [])], url)
            b = b.replace('reklo-us.ics', f'reklo-{s.l}.ics').replace(f'download="{ZAKLAD}.ics"', f'download="{kam}.ics"')
        kusy = re.split(r'<!--m-->(.*?)<!--/m-->', b); b = ''.join(k if i % 2 else s.telo(k) for i, k in enumerate(kusy))
        # Odkazy na stránky, které v tomhle jazyce nejsou: položka seznamu zmizí celá, v textu zůstane jen text.
        b = re.sub(r'<li[^>]*>\s*<a [^>]*data-pryc=""[^>]*>(?:(?!</li>).)*</li>', '', b, flags=re.S); b = re.sub(r'<a [^>]*data-pryc=""[^>]*>(.*?)</a>', r'\1', b, flags=re.S)
        b = re.sub(r'<section class="more"><div class="in"><h2>[^<]*</h2><ul class="cards"></ul></div></section>', '', b)
        b = re.sub(r'<section id="[^"]*"><h2>[^<]*</h2><p class="sub">[^<]*</p><ul class="hub[^"]*"></ul></section>', '', b)
        b = re.sub(r'(<nav class="jump"[^>]*>)(.*?)(</nav>)', lambda m: m.group(1) + re.sub(r'<a href="#([^"]*)">[^<]*</a>', lambda k: k.group(0) if f'id="{k.group(1)}"' in b else '', m.group(2)) + m.group(3), b, flags=re.S)  # odkaz na skupinu, která v jazyce není
        if s.c.get('css'): h = h.rstrip('\n') + f'\n<style>{s.c["css"]}</style>\n'   # delší slova v hlavičce
        b = b.replace('src="/n.js?', f'src="/{s.l}/n.js?')
        if not en:
            for x, y in s.skript: b = b.replace(x, y)
            for x, y in s.c.get('uvod', []): b = b.replace(x, y, 1)
            if s.kod:   # souhrn objednávky a kalkulačka ve skriptu stránky; posuvník útraty je v tisících korun
                z = ZNAK[s.kod]; za, strop = {'EUR': (40, '12'), 'PLN': (170, '50')}[s.kod]
                b, n = re.subn(r"(\['(?:Mini|Start|Growth|Scale)',)(\d+)", lambda x: x.group(1) + CENY[s.kod][x.group(2)], b); assert n == 4, n
                b, n = re.subn(r"(\\u00a0)\$'", lambda x: x.group(1) + z + "'", b); assert n == 2, n
                b, n = re.subn(r"'13(\\u00a0|\D)000(\\u00a0|\s)\$", lambda x: f"'{strop}{x.group(1)}000{x.group(2)}{z}", b); assert n == 1, n
                assert 'v*44' in b; b = b.replace('v*44', f'v*{za}')
        wr(os.path.join(ROOT, s.l, kam, 'index.html') if kam else os.path.join(ROOT, s.l, 'index.html'), h + '</head>' + b)

    # --- podmínky, ochrana údajů, impressum ---
    def zakony(s):
        for en, kam, soubor, titulek, popis in s.c.get('zakony', []):
            s.page = en; x = rd(os.path.join(ROOT, en)); h, b = x.split('</head>', 1)
            h = re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>\n?', '', h).replace('<html lang="en"', f'<html lang="{s.l}"')
            h = re.sub(r'<title>.*?</title>', f'<title>{html.escape(titulek, quote=False)}</title>', h, flags=re.S); h = re.sub(r'<meta name="description"[^>]*>\n?', '', h)
            if popis: h = h.replace('</title>', f'</title>\n<meta name="description" content="{html.escape(popis, quote=True)}">')
            t = s.slova(rd(os.path.join(L10N, s.l, 'pravni', soubor + '.html'))).strip(); m = re.match(r'(<h1>.*?</h1>\s*(?:<p class="(?:meta|lead)">.*?</p>)?)\s*(.*)$', t, re.S)
            main = f'<main class="law"><div class="hero"><div class="in">{m.group(1)}</div></div><div class="lt"><div class="in body solo"><article class="txt">\n{m.group(2)}\n</article></div></div></main>'
            if s.c.get('css'): h = h.rstrip('\n') + f'\n<style>{s.c["css"]}</style>\n'
            i, k = b.index('<main'), b.index('</main>') + 7; b = s.telo(b[:i]) + main + s.telo(b[k:])
            wr(os.path.join(ROOT, s.l, kam), h + '</head>' + b)

    # --- kalkulačky a kopírování: /de/n.js ---
    def nastroje(s):
        d = json.loads(rd(os.path.join(L10N, s.l, 'n.json'))); x = rd(os.path.join(ROOT, 'n.js')); chybi = []
        def f(m):
            if m.group(2) not in d: chybi.append(m.group(2)); return m.group(0)
            return f"T('{m.group(1)}', '" + d[m.group(2)].replace("\\", "\\\\").replace("'", "\\'") + "'"
        x = re.sub(r"\bT\('((?:[^'\\]|\\.)*)', '((?:[^'\\]|\\.)*)'", f, x)
        if chybi: raise SystemExit(f'{s.l}/n.json nezná: {chybi}')
        wr(os.path.join(ROOT, s.l, 'n.js'), x)


EN_M = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']


def projdi(l):
    j = Jazyk(l)
    for en, kam in j.stranky.items(): j.stranka(en, kam)
    j.zakony(); j.nastroje()
    return j


JMENA = {'cs': 'Čeština', 'en': 'English', 'de': 'Deutsch', 'pl': 'Polski', 'es': 'Español', 'fr': 'Français', 'it': 'Italiano', 'sk': 'Slovenčina'}
soubor = lambda u: os.path.join(ROOT, u.strip('/'), 'index.html') if not u.endswith('.html') else os.path.join(ROOT, u.strip('/'))


def zive():
    """Jazyky, které jsou na webu. JAZYKY=de,pl v prostředí přidá i ty, které se teprve zkoušejí."""
    zkus = set(filter(None, os.environ.get('JAZYKY', '').split(',')))
    return [l for l, c in JAZYKY.items() if c.get('web') or l in zkus]


def provazat(jaz):
    """Verze téže stránky v ostatních jazycích: pro Google (hreflang), v patičce, v mapě stránek, v kanálu novinek a v llms.txt."""
    sm = rd(os.path.join(ROOT, 'sitemap.xml')); sm = re.sub(r'<url><loc>' + re.escape(SITE) + r'/(?:' + '|'.join(k for k in JMENA if k not in ('cs', 'en')) + r')/.*?</url>\n?', '', sm)
    dny = dict(re.findall(r'<loc>' + re.escape(SITE) + r'/en/([^<]*)</loc><lastmod>([^<]*)</lastmod>', sm)); mapa, nove = {}, ''
    for en, den in dny.items():
        en = en.strip('/')
        if en in OBLASTI.values(): continue
        x = rd(soubor(f'/en/{en}/' if en else '/en/')); m = re.search(r'hreflang="cs" href="' + re.escape(SITE) + r'(/[^"]*)"', x)
        g = {'cs': m.group(1)} if m else {}; g['en'] = f'/en/{en}/' if en else '/en/'
        for l in jaz:
            if en in jaz[l].stranky: k = jaz[l].stranky[en]; g[l] = f'/{l}/{k}/' if k else f'/{l}/'; nove += f'<url><loc>{SITE}{g[l]}</loc><lastmod>{den}</lastmod></url>\n'
        for u in g.values(): mapa[u] = g
    if f'/en/{ZAKLAD}/' in mapa:
        for o, x in OBLASTI.items():
            if x + '/' in dny: mapa[f'/en/{ZAKLAD}/'][o] = f'/en/{x}/'; mapa[f'/en/{x}/'] = mapa[f'/en/{ZAKLAD}/']
    wr(os.path.join(ROOT, 'sitemap.xml'), sm.replace('</urlset>', nove + '</urlset>'))
    sys.path.insert(0, os.path.join(ROOT, 'tools')); import pravni
    zak = {}
    for out, _, lang, _, _, switch in pravni.STRANKY:
        if lang == 'en':
            u = '/' + out.replace('index.html', ''); g = {'en': u, 'cs': switch}
            for l in jaz:
                for e, kam, *_ in jaz[l].c.get('zakony', []):
                    if e == out and l not in g: g[l] = f'/{l}/{kam}'.replace('index.html', '')
            for v in g.values(): zak[v] = g
    rozc = {'cs': '/navody/', 'en': '/en/guides/', **{l: f'/{l}/{jaz[l].stranky["guides"]}/' for l in jaz}}
    for d, ds, fs in os.walk(ROOT):
        ds[:] = [x for x in ds if x not in ('.git', '.github', 'tools', 'node_modules', 'media', 'fonts')]
        for f in fs:
            if not f.endswith('.html'): continue
            p = os.path.join(d, f); u = '/' + os.path.relpath(p, ROOT).replace('index.html', ''); x = o = rd(p)
            if '<!-- přestěhováno -->' in x[:600]: continue
            lang = re.search(r'<html lang="(\w+)', x).group(1); g = mapa.get(u) or zak.get(u) or {}
            if u in mapa:
                rad = ''.join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{g[l]}">\n' for l in [*JMENA, *OBLASTI] if l in g) + f'<link rel="alternate" hreflang="x-default" href="{SITE}{g["en"]}">' if len(g) > 1 else ''
                x, n = re.subn(r'<!--hreflang-->|<link rel="alternate" hreflang="[^"]*" href="[^"]*">(?:\n<link rel="alternate" hreflang="[^"]*" href="[^"]*">)*', lambda m: rad, x, count=1)
                if not n and rad: x = re.sub(r'(<link rel="canonical"[^>]*>)', lambda m: m.group(1) + '\n' + rad, x, count=1)
            clanek = 'class="top"' in x and '<main class="law"' not in x and f != '404.html'   # článek bez dvojčete v jiném jazyce vede na tamní rozcestník návodů, ostatní na úvod
            polozky = ''.join(f'<li><a href="{g.get(l) or (rozc[l] if clanek else "/" if l == "cs" else f"/{l}/")}" hreflang="{l}" lang="{l}">{JMENA[l]}</a></li>' for l in ['cs', 'en'] + list(jaz) if l != lang)
            x, n = re.subn(r'(?:<li><a href="[^"]*" hreflang="\w+" lang="\w+">[^<]*</a></li>)+', lambda m: polozky, x, count=1)
            if lang in jaz and jaz[lang].c.get('pata') and '<!--p-->' not in x: x = x.replace(polozky, '<!--p-->' + ''.join(f'<li><a href="/{lang}/{a}">{b}</a></li>' for a, b in jaz[lang].c['pata']) + polozky, 1)
            if x != o: wr(p, x)
    esc = lambda t: html.escape(html.unescape(t), quote=False)
    ll = rd(os.path.join(ROOT, 'llms.txt')); ll = re.split(r'\n## (?:' + '|'.join(JMENA[k] for k in JMENA if k not in ('cs', 'en')) + r')\n', ll)[0].rstrip('\n') + '\n'
    for l in jaz:
        st = []
        for en, kam in jaz[l].stranky.items():
            x = rd(soubor(f'/{l}/{kam}/' if kam else f'/{l}/')); h1 = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', re.search(r'<h1[^>]*>(.*?)</h1>', x, re.S).group(1))).strip()
            st.append((dny.get(en + '/' if en else '', ''), h1, html.unescape(re.search(r'<meta name="description" content="([^"]*)"', x).group(1)), f'{SITE}/{l}/{kam}/' if kam else f'{SITE}/{l}/', en))
        ll += f'\n## {JMENA[l]}\n\n' + ''.join(f'- [{html.unescape(t)}]({u}): {p}\n' for _, t, p, u, en in st if en not in ('', 'guides'))
        import datetime
        rada = sorted([x for x in st if x[4] not in ('', 'guides')], key=lambda x: x[0], reverse=True)[:30]; den = lambda d: datetime.datetime.strptime(d, '%Y-%m-%d').strftime('%a, %d %b %Y 06:00:00 GMT')
        hub = next(x for x in st if x[4] == 'guides')
        wr(os.path.join(ROOT, l, 'feed.xml'), f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>Reklo</title><link>{hub[3]}</link><description>{esc(hub[2])}</description><language>{l}</language><atom:link href="{SITE}/{l}/feed.xml" rel="self" type="application/rss+xml"/>\n'
           + ''.join(f'<item><title>{esc(t)}</title><link>{u}</link><guid>{u}</guid><pubDate>{den(d)}</pubDate><description>{esc(p)}</description></item>\n' for d, t, p, u, _ in rada) + '</channel></rss>\n')
    wr(os.path.join(ROOT, 'llms.txt'), ll)


def vse():
    jaz = {l: projdi(l) for l in zive()}
    for l, j in jaz.items():
        print(l, len(j.stranky), 'stránek, nepřeložených textů', len(j.chybi))
        for k in list(j.chybi)[:20]: print('   ', j.chybi[k], '|', k[:120])
    for l in JAZYKY:   # soubor s kalendářem má jen jazyk, který je na webu
        p = os.path.join(ROOT, 'media', 'kalendar', f'reklo-{l}.ics')
        if l not in jaz and os.path.exists(p): os.remove(p)
    provazat(jaz)   # i bez dalších jazyků: po zkoušce uklidí odkazy na stránky, které na webu nejsou
    return jaz


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['vypis']:
        j = projdi(a[1]); ks = list(j.chybi)[:int(a[2]) if len(a) > 2 else None]; json.dump(ks, open(f'/tmp/jazyky-{a[1]}.json', 'w'), ensure_ascii=False)
        last = None
        for i, k in enumerate(ks):
            if j.chybi[k] != last: last = j.chybi[k]; print(f'== {last or "úvod"}')
            print(i, k)
        print('chybí celkem', len(j.chybi), 'slov', sum(len(k.split()) for k in j.chybi), file=sys.stderr)
    elif a[:1] == ['vloz']:
        ks = json.load(open(f'/tmp/jazyky-{a[1]}.json')); r = rd(a[2]).rstrip('\n').split('\n')
        if len(r) != len(ks): raise SystemExit(f'řádků {len(r)}, textů {len(ks)}')
        p = os.path.join(L10N, a[1], 'texty.json'); t = json.loads(rd(p)) if os.path.exists(p) else {}; zle = 0
        for k, v in zip(ks, r):
            v = v.strip(); za, zb = sorted(re.findall(r'</?(?:a\d+|b|em)>', k)), sorted(re.findall(r'</?(?:a\d+|b|em)>', v))
            if za != zb or k.count('#') != v.count('#') or not v: print('ZNAČKY', k, '→', v); zle += 1
            t[k] = v
        wr(p, json.dumps(t, ensure_ascii=False, indent=0) + '\n'); print('uloženo', len(r), 'celkem', len(t), 'potíží', zle)
    else:
        vse()
