"""Kontrola webu před zveřejněním: odkazy, kotvy, titulky, popisky, strukturovaná data. python3 tools/kontrola.py [složka jiného webu]"""
import collections, html, json, os, re, sys
ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SKIP = {'.git', '.github', 'tools', 'node_modules'}
P = {}
for d, ds, fs in os.walk(ROOT):
    ds[:] = [x for x in ds if x not in SKIP]
    for f in fs:
        if f.endswith('.html'): p = os.path.relpath(os.path.join(d, f), ROOT); P['/' + (p[:-10] if p.endswith('index.html') else p)] = open(os.path.join(d, f), encoding='utf-8').read()
P = {u: s for u, s in P.items() if '<!-- přestěhováno -->' not in s}   # přesměrování na anglickou doménu nejsou stránky
SL = {u: s for u, s in P.items() if '<!--slouceno-->' in s}; P = {u: s for u, s in P.items() if u not in SL}   # staré adresy sloučených stránek jen přesměrovávají
bad = []; T = collections.defaultdict(list); D = collections.defaultdict(list); inn = collections.Counter()
for u, s in P.items():
    ids = set(re.findall(r'\bid="([^"]+)"', s)); t = html.unescape(re.search(r'<title>(.*?)</title>', s, re.S).group(1)); de = re.search(r'<meta name="description" content="([^"]*)"', s); de = html.unescape(de.group(1)) if de else ''
    noindex = 'content="noindex' in s
    if not noindex:
        T[t].append(u); D[de].append(u)
        if len(t) > 68: bad.append(f'{u} titulek {len(t)}: {t}')
        if not 90 <= len(de) <= 165: bad.append(f'{u} popis {len(de)}: {de[:60]}')
        if s.count('<h1') != 1: bad.append(f'{u} h1: {s.count("<h1")}')
    for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        try: json.loads(x)
        except Exception as e: bad.append(f'{u} JSON-LD {e}')
    for h in set(re.findall(r'(?:href|src|poster)="(/[^"#?]*|#[^"]*|/[^"#?]*#[^"]*)"', s)):
        a, _, k = h.partition('#'); a = a or u
        if a in SL: bad.append(f'{u} odkaz na sloučenou stránku {h}')
        elif a in P:
            if a != u: inn[a] += 1
            if k and k not in set(re.findall(r'\bid="([^"]+)"', P[a])) and k not in ('top',): bad.append(f'{u} kotva {h}')
        elif not os.path.exists(os.path.join(ROOT, a.lstrip('/').split('?')[0])): bad.append(f'{u} chybí {h}')
for u, s in SL.items():
    a, _, k = re.search(r'http-equiv="refresh" content="0; url=([^"]+)"', s).group(1).partition('#')
    if a not in P: bad.append(f'{u} přesměruje na {a}, která neexistuje')
    elif k and f'id="{k}"' not in P[a]: bad.append(f'{u} přesměruje na oddíl, který na {a} není: {k}')
    elif 'content="noindex' in P[a]: bad.append(f'{u} přesměruje na stránku mimo vyhledávání: {a}')
mapa = os.path.join(ROOT, 'sitemap.xml')
if os.path.exists(mapa):
    M = {re.sub(r'^https://[^/]+', '', x) for x in re.findall(r'<loc>([^<]+)</loc>', open(mapa, encoding='utf-8').read())}
    for u in M & set(SL): bad.append(f'v mapě webu je sloučená stránka {u}')
    for u in M & set(P):
        if 'content="noindex' in P[u]: bad.append(f'v mapě webu je stránka mimo vyhledávání {u}')
# Jazykové verze: každá stránka musí uvést samu sebe a verze na sebe musí ukazovat navzájem.
SITE = next(m.group(1) for m in (re.search(r'<link rel="canonical" href="(https://[^/"]+)', s) for s in P.values()) if m); HL = {}
for u, s in P.items():
    x = dict(re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]*)">', s))
    if x: HL[u] = x
for u, x in HL.items():
    jazyk = re.search(r'<html lang="([^"]+)"', P[u]).group(1)
    if x.get(jazyk) != SITE + u: bad.append(f'{u} hreflang {jazyk} ukazuje na {x.get(jazyk)}')
    for l, h in x.items():
        if l == 'x-default' or not h.startswith(SITE): continue
        c = h[len(SITE):]
        if c not in P: bad.append(f'{u} hreflang {l} vede na chybějící {h}')
        elif HL.get(c, {}).get(jazyk) != SITE + u: bad.append(f'{u} hreflang {l}: {c} neukazuje zpátky')
for n, m in (('titulek', T), ('popis', D)):
    for k, v in m.items():
        if len(v) > 1: bad.append(f'{n} dvakrát: {k[:60]} {v}')
alone = [u for u in P if 'content="noindex' not in P[u] and inn[u] < 3 and not re.fullmatch(r'/(\w\w/)?', u)]
print('stránek', len(P), 'sloučených', len(SL), 'k indexaci', sum('content="noindex' not in s for s in P.values()), 'málo odkazů na:', alone); print('\n'.join(bad) or 'bez chyb'); sys.exit(1 if bad else 0)
