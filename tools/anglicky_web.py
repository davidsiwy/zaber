"""Web pro ostatní země na vlastní doméně: angličtina v kořeni, další jazyky ve složkách (/de/, /pl/ …). Čeština zůstává na reklo.cz.
Doména je v tools/data/domeny.json, dokud tam není, nic se nemění.

    python3 tools/anglicky_web.py slozit KAM       z hotových stránek v en/, de/ … složí samostatný web do složky KAM
    python3 tools/anglicky_web.py presmerovat      tady z en/ udělá přesměrování a odkazy na ostatní jazyky povede na novou doménu
    python3 tools/anglicky_web.py zpet             v index.html vrátí odkazy na en/, protože z něj vzniká anglický úvod

Celý postup má tools/vse.sh. Přesměrování jde spustit znovu, podruhé už nic nezmění."""
import json, os, re, shutil, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); CZ = 'https://reklo.cz'
CFG = os.path.join(ROOT, 'tools', 'data', 'domeny.json')
rd = lambda p: open(p, encoding='utf-8').read()


def wr(p, s):
    os.makedirs(os.path.dirname(p) or '.', exist_ok=True); open(p, 'w', encoding='utf-8').write(s)


def domena():
    return json.load(open(CFG, encoding='utf-8')).get('en', '').rstrip('/') if os.path.exists(CFG) else ''


def dalsi():
    """Jazyky vedle angličtiny, které jsou na webu (tools/data/jazyky.json, "web": true, nebo na zkoušku JAZYKY=de,pl)."""
    c = json.load(open(os.path.join(ROOT, 'tools', 'data', 'jazyky.json'), encoding='utf-8')); zkus = os.environ.get('JAZYKY', '').split(',')
    return [l for l in c if c[l].get('web') or l in zkus]


def stranky(l='en'):
    """Všechno, co je v en/ (nebo de/ …), jako cesty bez en/ (index.html, privacy.html, what-is-ugc/index.html, feed.xml)."""
    out = []
    for d, _, fs in os.walk(os.path.join(ROOT, l)):
        out += [os.path.relpath(os.path.join(d, f), os.path.join(ROOT, l)) for f in fs if f.endswith(('.html', '.xml'))]
    return sorted(out)


def venku(l):
    """Byl už jazyk na reklo.cz? Jen pak tam po něm musí zůstat přesměrování."""
    return bool(subprocess.run(['git', 'ls-files', l + '/'], cwd=ROOT, capture_output=True, text=True).stdout.strip())


STUB = '<!-- přestěhováno -->'


def cesky_odkaz(m):
    """Odkaz na českou stránku povede na reklo.cz. Česká je každá, která není ve složce jiného jazyka ani mezi společnými soubory."""
    a, v = m.group(1), m.group(2); prvni = v[1:].split('/')[0].split('?')[0].split('#')[0]
    if prvni in ('en', 'media', 'fonts', 't.js', 'n.js', *dalsi()): return m.group(0)
    return f'{a}="{CZ}{v}"'


def prepis(s, EN):
    s = re.sub(r'\b(href)="(/[^"/][^"]*|/)"', cesky_odkaz, s)             # /podminky.html, /
    s = s.replace(f'{CZ}/en/', f'{EN}/').replace('="/en/', '="/')          # vlastní stránky
    for l in dalsi(): s = s.replace(f'{CZ}/{l}/', f'{EN}/{l}/')
    s = s.replace(f'{CZ}/media/', f'{EN}/media/').replace('webcal://reklo.cz/', f'webcal://{EN.split("//")[1]}/').replace('webcal%3A%2F%2Freklo.cz%2F', f'webcal%3A%2F%2F{EN.split("//")[1]}%2F')
    s = s.replace(f'"url": "{CZ}/"', f'"url": "{EN}/"').replace(f'"url": "{CZ}"', f'"url": "{EN}/"')
    return s


E404 = '''<main><div class="hero nf"><div class="in"><h1>This page is not here</h1>
<p class="lead">It may have moved, or there is a typo in the address. This is what people usually look for:</p>
<ul class="jump"><li><a href="/en/">Home page</a></li><li><a href="/en/#cenik">Pricing</a></li><li><a href="/en/#ukazky">Examples</a></li><li><a href="/en/guides/">Guides</a></li><li><a href="/en/free-ad-score/">Free ad score</a></li></ul>
</div></div></main>
'''


def slozit(kam, EN):
    sys.path.insert(0, os.path.join(ROOT, 'tools')); import pravni, csp
    kam = os.path.abspath(kam)
    for x in os.listdir(kam) if os.path.isdir(kam) else []:              # starý obsah pryč, git zůstane
        if x not in ('.git', '.github'): p = os.path.join(kam, x); shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    soubory = set(); jaz = dalsi()
    for l, f in [('en', f) for f in stranky()] + [(l, f) for l in jaz for f in stranky(l)]:
        s = rd(os.path.join(ROOT, l, f))
        if STUB in s: raise SystemExit(f'{l}/{f} už je jen přesměrování, nejdřív web znovu postavte: bash tools/vse.sh')
        s = prepis(s, EN); wr(os.path.join(kam, f if l == 'en' else os.path.join(l, f)), s)
        soubory |= set(re.findall(r'(?:"|\(|&quot;|\s)/?((?:media|fonts)/[\w./-]+\.\w+)', s)) | set(re.findall(re.escape(EN) + r'/((?:media)/[\w./-]+\.\w+)', s))
    import jazyky; nf = pravni.doc('en', 'Page not found | Reklo', '', E404, '/')
    nf = re.sub(r'(?:<li><a href="[^"]*" hreflang="\w+" lang="\w+">[^<]*</a></li>)+', lambda m: ''.join(f'<li><a href="{"/" if l == "cs" else f"/{l}/"}" hreflang="{l}" lang="{l}">{jazyky.JMENA[l]}</a></li>' for l in ['cs'] + jaz), nf, count=1)
    wr(os.path.join(kam, '404.html'), csp.secure(prepis(nf, EN)))
    for l in jaz: shutil.copy(os.path.join(ROOT, l, 'n.js'), os.path.join(kam, l, 'n.js'))   # kalkulačky v jazyce stránky
    for f in ('t.js', 'n.js'): shutil.copy(os.path.join(ROOT, f), os.path.join(kam, f))
    for f in sorted(soubory) + ['media/icon.svg', 'media/icon.png']:
        a = os.path.join(ROOT, f)
        if not os.path.exists(a): print('chybí soubor', f); continue
        os.makedirs(os.path.dirname(os.path.join(kam, f)), exist_ok=True); shutil.copy(a, os.path.join(kam, f))
        if f.endswith('.ics'):
            import kalendar_ics; t = kalendar_ics.prepsat(a, lambda s: prepis(s, EN))
            with open(os.path.join(kam, f), 'w', encoding='utf-8', newline='') as g: g.write(t)
    # mapa stránek, roboti, přehled pro AI, klíč pro Bing a Seznam
    sm = rd(os.path.join(ROOT, 'sitemap.xml')); hlava = sm[:sm.index('<url>')]
    moje = lambda x, z: any(f'{z}{CZ}/{l}/' in x for l in ['en'] + jaz)
    urls = [u for u in re.findall(r'<url>.*?</url>', sm, re.S) if moje(u, '<loc>')]
    wr(os.path.join(kam, 'sitemap.xml'), hlava + '\n'.join(prepis(u, EN) for u in urls) + '\n</urlset>\n')
    wr(os.path.join(kam, 'robots.txt'), f'User-agent: *\nAllow: /\nSitemap: {EN}/sitemap.xml\n')
    ll = rd(os.path.join(ROOT, 'llms.txt')).split('\n'); uvod = next(x for x in ll if x.startswith('> Reklo turns'))
    casti, hl = [], ''
    for x in ll:
        if x.startswith('## '): hl = x
        elif moje(x, '('): casti += ([] if hl in casti else ['', hl, '']) + [prepis(x, EN)]
    wr(os.path.join(kam, 'llms.txt'), '\n'.join(['# Reklo', '', uvod, f'> Czech version: {CZ}/'] + casti) + '\n')
    for f in os.listdir(ROOT):
        if re.fullmatch(r'[0-9a-f]{32}\.txt', f): shutil.copy(os.path.join(ROOT, f), os.path.join(kam, f))
    wr(os.path.join(kam, 'CNAME'), EN.split('//')[1] + '\n'); wr(os.path.join(kam, '.nojekyll'), '')
    wr(os.path.join(kam, 'README.md'), f'# {EN.split("//")[1]}\n\nStránky staví skripty z repozitáře davidsiwy/zaber (bash tools/vse.sh). Tady nic ručně neměňte, další stavba to přepíše.\n')
    denni = os.path.join(kam, '.github', 'workflows', 'publish.yml')
    if not os.path.exists(denni): wr(denni, rd(os.path.join(ROOT, 'tools', 'data', 'web-en.yml')))   # denní stavba, aby se objevily naplánované články
    print('složeno', len(urls), 'stránek k indexaci,', len(soubory), 'souborů do', kam)


def presmerovat(EN):
    n = m = 0; jaz = dalsi()
    for l in jaz:
        if not venku(l): shutil.rmtree(os.path.join(ROOT, l), ignore_errors=True)   # na reklo.cz nikdy nebyl, není co přesměrovat
    for l, f in [('en', f) for f in stranky()] + [(l, f) for l in jaz for f in stranky(l)]:
        p = os.path.join(ROOT, l, f)
        if f.endswith('.xml'): os.remove(p); continue
        cil = f'{EN}/{"" if l == "en" else l + "/"}{f[:-10] if f.endswith("index.html") else f}'; s = rd(p)
        if STUB in s: continue
        t = re.search(r'<title>(.*?)</title>', s, re.S).group(1)
        # okamžité přesměrování v hlavičce bere Google jako trvalé, GitHub Pages jiné neumí
        wr(p, f'<!doctype html>\n<html lang="{l}">\n<head>\n<meta charset="utf-8">\n{STUB}\n<title>{t}</title>\n<meta http-equiv="refresh" content="0; url={cil}">\n<link rel="canonical" href="{cil}">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n</head>\n<body><p><a href="{cil}">{t}</a></p></body>\n</html>\n'); n += 1
    for d, ds, fs in os.walk(ROOT):
        ds[:] = [x for x in ds if x not in ('en', '.git', 'tools', 'media', 'fonts', 'node_modules', *jaz)]
        for f in fs:
            if not f.endswith(('.html', '.xml', 'llms.txt')): continue
            p = os.path.join(d, f); s = o = rd(p)
            if f == 'sitemap.xml': s = re.sub(rf'<url><loc>{re.escape(CZ)}/(?:{"|".join(["en"] + jaz)})/.*?</url>\n?', '', s, flags=re.S)
            s = s.replace(f'{CZ}/en/', f'{EN}/').replace('="/en/', f'="{EN}/')
            for l in jaz: s = s.replace(f'{CZ}/{l}/', f'{EN}/{l}/').replace(f'="/{l}/', f'="{EN}/{l}/')
            if s != o: wr(p, s); m += 1
    print('přesměrování', n, 'upravených českých souborů', m)


def zpet(EN):
    p = os.path.join(ROOT, 'index.html'); s = o = rd(p)
    for l in json.load(open(os.path.join(ROOT, 'tools', 'data', 'jazyky.json'), encoding='utf-8')):
        s = re.sub(rf'(<link rel="alternate"[^>]*href="){re.escape(EN)}/{l}/', rf'\g<1>{CZ}/{l}/', s).replace(f'="{EN}/{l}/', f'="/{l}/').replace(f'{EN}/{l}/', f'{CZ}/{l}/')
    s = re.sub(rf'(<link rel="(?:alternate|canonical)"[^>]*href="){re.escape(EN)}/', rf'\g<1>{CZ}/en/', s)
    s = s.replace(f'="{EN}/', '="/en/').replace(f'{EN}/', f'{CZ}/en/')
    if s != o: wr(p, s)
    print('index.html', 'vrácen' if s != o else 'beze změny')


if __name__ == '__main__':
    EN = os.environ.get('EN') or domena()
    if not EN: print('Anglická doména není nastavená, nic neměním.'); sys.exit()
    EN = EN.rstrip('/')
    if sys.argv[1:2] == ['slozit']: slozit(sys.argv[2], EN)
    elif sys.argv[1:2] == ['presmerovat']: presmerovat(EN)
    elif sys.argv[1:2] == ['zpet']: zpet(EN)
    else: raise SystemExit(__doc__)
