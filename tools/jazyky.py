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
ATTR = ('alt', 'aria-label', 'placeholder', 'title', 'data-h', 'data-t')
STEJNE = {'Reklo', 'Instagram', 'TikTok', 'Facebook', 'info@reklo.cz', 'Reels', 'Reel', 'CPM', 'CPC', 'CTR', 'ROAS', 'UGC', 'KPI', 'Čeština', 'English', 'Magu', 'Tasker', 'Vista Resort'}  # v každém jazyce stejně
EN_DNY = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']


class Jazyk:
    def __init__(s, l):
        s.l, s.c = l, JAZYKY[l]; d = os.path.join(L10N, l)
        s.stranky = json.loads(rd(os.path.join(d, 'stranky.json'))); p = os.path.join(d, 'texty.json')
        s.t = json.loads(rd(p)) if os.path.exists(p) else {}
        s.plain = {re.sub(r'<[^>]+>', '', k): re.sub(r'<[^>]+>', '', v) for k, v in s.t.items() if not k.startswith('@')}
        s.chybi, s.page = {}, ''

    # --- čísla ---
    def cislo(s, x):
        c = s.c; m = re.fullmatch(r'([+−-]?)(\d[\d,]*)(\.\d+)?([KM])?(%)?', x)
        if not m: return x
        z, a, d, k, p = m.groups(); a = a.replace(',', c['tisic']); d = (c['desetin'] + d[1:]) if d else ''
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
        if not re.search(r'\w', re.sub(r'<[^>]+>', '', raw)): return s.odkazy(raw)
        a = len(raw) - len(raw.lstrip()); b = len(raw.rstrip()); pre, core, post = raw[:a], raw[a:b], raw[b:]
        while True:
            m = re.match(r'(<(b|a|em)\b[^>]*>)(.*)(</\2>)$', core, re.S)
            if not m or re.search(rf'<{m.group(2)}\b', m.group(3)): break
            pre += s.odkazy(m.group(1)); core = m.group(3); post = m.group(4) + post
        m = re.match(r'(<b>)([^<]+)(</b>)(\S.*)$', core, re.S)
        if m and re.match(r'[^\W\d]|<', m.group(4)): return pre + '<b>' + s.jednotka(m.group(2), exs) + '</b>' + s.jednotka(m.group(4), exs) + post
        if len(re.findall(r'<a\b', core)) > 1 and re.fullmatch(r'(?:\s*<a\b[^>]*>(?:(?!</a>).)*</a>\s*)+', core, re.S): return pre + ''.join(s.jednotka(x, exs) for x in re.findall(r'\s*<a\b[^>]*>(?:(?!</a>).)*</a>\s*', core, re.S)) + post
        tagy = []
        def ven(m): tagy.append(m.group(0)); return f'<a{len(tagy)}>'
        key = re.sub(r'<a\b[^>]*>', ven, core); n = [0]
        def konec(m): n[0] += 1; return f'</a{n[0]}>'
        key = re.sub(r'</a>', konec, key); key = re.sub(r'\s+', ' ', html.unescape(key.replace('&lt;', '‹').replace('&gt;', '›')))
        if exs:
            t = s.text(key) if re.fullmatch(r'[\d.,KM]+ views, \d+\s?s', key) else key
        else: t = s.text(key)
        if t is None: s.chybi.setdefault(key, s.page); return pre + s.odkazy(core) + post
        t = re.sub(r'&(?!#?\w+;)', '&amp;', t).replace('‹', '&lt;').replace('›', '&gt;')
        t = re.sub(r'<a(\d+)>', lambda m: s.odkazy(tagy[int(m.group(1)) - 1]), t); t = re.sub(r'</a\d+>', '</a>', t)
        return pre + t + post

    # --- adresy ---
    def cesta(s, u):
        """/en/slug/ -> /de/místní-slug/, None když stránka v jazyce není."""
        m = re.match(r'/en/([\w./-]*)(.*)$', u, re.S)
        if not m: return u
        p, z = m.groups(); p = p.strip('/')
        if p == '': return f'/{s.l}/{z}'
        if p in s.stranky: return f'/{s.l}/{s.stranky[p]}/{z}'
        if p.endswith('.html') or p == 'delete-data': return f'/{s.l}/{s.c["pravni"].get(p, p)}{z}' if p in s.c.get('pravni', {}) else u
        return None

    def odkazy(s, tag):
        def f(m):
            u = m.group(2); v = s.cesta(u) if u.startswith('/en/') else u
            if v is None: return m.group(1) + '"#"' + ' data-pryc=""'
            v = v.replace('?lang=en', f'?lang={s.l}'); return f'{m.group(1)}"{v}"'
        return re.sub(r'(\bhref=)"([^"]*)"', f, tag)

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
        og = f'/media/og/{s.l}-{(kam or "uvod").replace("/", "-")}.jpg'
        if os.path.exists(os.path.join(ROOT, og[1:])): h = re.sub(r'(<meta property="og:image" content=")[^"]*(")', rf'\g<1>{SITE}{og}\2', h)
        h = re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', lambda m: m.group(1) + json.dumps(s.ld(json.loads(m.group(2))), ensure_ascii=False) + m.group(3), h, flags=re.S)
        def den(m):
            t = s.c['meta']; d = f'{int(m.group(2))}'; return m.group(0) if not t else t.replace('{d}', d).replace('{m}', s.c['mesice'][EN_M.index(m.group(1))]).replace('{y}', m.group(3)).replace('{n}', m.group(4)).join(['<p class="meta">', '</p>'])
        b = re.sub(r'<p class="meta">Reklo, updated (\w+) (\d+), (\d{4}), (\d+) min read</p>', lambda m: '<!--m-->' + den(m) + '<!--/m-->', b)
        kusy = re.split(r'<!--m-->(.*?)<!--/m-->', b); b = ''.join(k if i % 2 else s.telo(k) for i, k in enumerate(kusy))
        # Odkazy na stránky, které v tomhle jazyce nejsou: položka seznamu zmizí celá, v textu zůstane jen text.
        b = re.sub(r'<li[^>]*>\s*<a [^>]*data-pryc=""[^>]*>(?:(?!</li>).)*</li>', '', b, flags=re.S); b = re.sub(r'<a [^>]*data-pryc=""[^>]*>(.*?)</a>', r'\1', b, flags=re.S)
        b = re.sub(r'<section class="more"><div class="in"><h2>[^<]*</h2><ul class="cards"></ul></div></section>', '', b)
        b = re.sub(r'<section id="[^"]*"><h2>[^<]*</h2><p class="sub">[^<]*</p><ul class="hub[^"]*"></ul></section>', '', b)
        wr(os.path.join(ROOT, s.l, kam, 'index.html') if kam else os.path.join(ROOT, s.l, 'index.html'), h + '</head>' + b)


EN_M = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']


def projdi(l):
    j = Jazyk(l)
    for en, kam in j.stranky.items(): j.stranka(en, kam)
    return j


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
        for l, c in JAZYKY.items():
            if c.get('web'): j = projdi(l); print(l, len(j.stranky), 'stránek, nepřeložených textů', len(j.chybi))
