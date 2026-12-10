"""Generates the SEO pages of reklo.cz (obory, návody, data). Run: python3 tools/pages.py"""
import json, os, html, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
SITE = 'https://reklo.cz'
APP = 'https://app.reklo.cz'
TODAY = '2026-12-10'
CSS = open(os.path.join(ROOT, 'tools', 'page.css')).read()

# Our own ads that are on the site. Captions say what each one sells.
VIDEOS = {
    'vouchery': ('vouchery.mp4', 'g-vouchery.jpg', 'Vista Resort: vánoční vouchery', 'Reklama na dárkové vouchery do wellness. Klidný začátek, mluvící člověk, nabídka až po situaci.'),
    'tasker-auto': ('g-tasker-basic1.mp4', 'g-tasker-basic1.jpg', 'Tasker: natočeno telefonem v autě', 'Reklama na instalaci aplikace. Jeden člověk, telefon, auto a jedna jasná věta.'),
    'tasker-recenze': ('g-tasker-recenze.mp4', 'g-tasker-recenze.jpg', 'Tasker: recenze zákaznice, před a po', 'Zákaznice vypráví, co se změnilo, a záběry před a po to dokazují.'),
    'tasker-detaily': ('g-tasker-detaily.mp4', 'g-tasker-detaily.jpg', 'Tasker: 15 vteřin detailů úklidu', 'Detaily práce zblízka v rychlém tempu, bez mluveného slova.'),
    'magu-julie': ('g-magu-julie.mp4', 'g-magu-julie.jpg', 'Magu: produkt v ruce', 'E-shop Magu dělá z reklam přes 10 000 objednávek měsíčně. Člověk drží produkt a mluví o něm.'),
    'magu-nikola': ('g-magu-nikola.mp4', 'g-magu-nikola.jpg', 'Magu: večer bez alkoholu', 'Situace, kterou divák zná, a produkt jako řešení.'),
    'magu-tereza': ('g-magu-tereza.mp4', 'g-magu-tereza.jpg', 'Magu: předvánoční kampaň', 'Sezónní nabídka podaná přes člověka, ne přes slevu.'),
    'vecirek': ('g-vecirek.mp4', 'g-vecirek.jpg', 'Vista Resort: večírek uprostřed lesa', 'Poptávky firemních večírků. Prodává zážitek a místo.'),
    'restaurace': ('g-euphemia.mp4', 'g-euphemia.jpg', 'Vista Resort: restaurace jen pro váš tým', 'Poptávky firemních večírků. Prodává soukromí.'),
    'novorocni': ('g-novorocni.mp4', 'g-novorocni.jpg', 'Vista Resort: novoroční večírky', 'Konkrétní příležitost a volné termíny v lednu.'),
    'nabor': ('g-nabor.mp4', 'g-nabor.jpg', 'Vista Resort: nábor ředitele hotelu', 'Náborová reklama, která mluví ke konkrétnímu člověku.'),
}

# Every page in the hub, in the order the hub lists them. Filled by the content modules.
REGISTRY = []


def esc(s):
    return html.escape(s, quote=True)


def video_block(keys, title='Ukázky z našich kampaní'):
    if not keys:
        return '', []
    figs, ld = [], []
    for k in keys:
        mp4, jpg, name, desc = VIDEOS[k]
        figs.append(f'<figure class="vid"><video src="/media/{mp4}" poster="/media/{jpg}" controls muted playsinline preload="none" aria-label="{esc(name)}"></video><figcaption><b>{esc(name)}</b>{esc(desc)}</figcaption></figure>')
        ld.append({"@context": "https://schema.org", "@type": "VideoObject", "name": name, "description": desc,
                   "thumbnailUrl": f"{SITE}/media/{jpg}", "contentUrl": f"{SITE}/media/{mp4}", "uploadDate": "2026-12-07"})
    return f'<h2>{esc(title)}</h2><p>Skutečné reklamy firem naší skupiny, natočené telefonem. Pusťte si je se zvukem.</p><div class="vids">{"".join(figs)}</div>', ld


def page(slug, title, desc, h1, lead, body, faq, videos=(), cta='trial', kind='navod', label=None, updated=TODAY):
    url = f'{SITE}/{slug}/'
    REGISTRY.append({'slug': slug, 'h1': h1, 'kind': kind, 'label': label or h1, 'desc': desc})
    vids_html, vids_ld = video_block(list(videos))
    if '<!--videa-->' in body:
        body = body.replace('<!--videa-->', vids_html)
        vids_html = ''
    words = len(re.sub(r'<[^>]+>', ' ', body).split())
    article = {"@context": "https://schema.org", "@type": "Article", "headline": h1, "description": desc,
               "inLanguage": "cs", "mainEntityOfPage": url, "datePublished": "2026-12-08", "dateModified": updated,
               "wordCount": words, "image": f"{SITE}/media/og.png",
               "author": {"@type": "Organization", "name": "Reklo", "url": SITE + '/'},
               "publisher": {"@type": "Organization", "name": "Reklo", "url": SITE + '/', "logo": {"@type": "ImageObject", "url": f"{SITE}/media/icon.png"}}}
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Reklo", "item": SITE + '/'},
        {"@type": "ListItem", "position": 2, "name": "Návody", "item": SITE + '/navody/'},
        {"@type": "ListItem", "position": 3, "name": h1, "item": url}]}
    lds = [article, faq_ld, crumbs] + vids_ld
    if cta == 'score':
        cta_html = f'<a class="btn" href="{APP}/hodnoceni">Ohodnotit reklamu zdarma</a><span>Stačí e-mail, bez karty.</span>'
    else:
        cta_html = f'<a class="btn" href="{SITE}/#top">Chci video zdarma</a><a class="btn btn-2" href="{APP}/hodnoceni">Ohodnotit reklamu, kterou už mám</a>'
    faq_html = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faq)
    doc = f'''<!doctype html>
<html lang="cs">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:locale" content="cs_CZ">
<meta property="og:site_name" content="Reklo">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/media/og.png?v=2">
<meta property="article:modified_time" content="{updated}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#000000">
<link rel="preload" href="/fonts/instrument-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="icon" href="/media/icon.svg?v=3" type="image/svg+xml">
<link rel="apple-touch-icon" href="/media/icon.png?v=3">
<script src="/t.js" defer></script>
<style>{CSS}</style>
{''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)}
</head>
<body>
<header class="top"><div class="in"><a class="logo" href="/">reklo<i></i></a><a class="login" href="/navody/">Návody</a><a class="login" href="{APP}/">Přihlásit</a><a class="btn btn-s" href="{SITE}/#top">Video zdarma</a></div></header>
<main>
<article class="in">
<nav class="crumbs" aria-label="Drobečková navigace"><a href="/">Reklo</a> <span aria-hidden="true">/</span> <a href="/navody/">Návody</a> <span aria-hidden="true">/</span> <span>{esc(h1)}</span></nav>
<h1>{esc(h1)}</h1>
<p class="meta">Reklo, aktualizováno {int(updated[8:])}. {int(updated[5:7])}. {updated[:4]}</p>
<p class="lead">{lead}</p>
<div class="cta">{cta_html}</div>
{body}
{vids_html}
<section class="box">
<h2>Vyzkoušejte to na svých záběrech</h2>
<p>Nahrajte pár záběrů z telefonu a za pár minut máte první reklamu zdarma, se skóre a scénářem, co natočit příště. Reklo stříhá podle toho, co nám v kampaních za přes 300 milionů korun skutečně prodávalo.</p>
<div class="cta">{cta_html}</div>
</section>
<section class="faq">
<h2>Časté otázky</h2>
{faq_html}
</section>
<!--related-->
</article>
</main>
<footer class="foot"><div class="in"><a href="/">reklo.cz</a><a href="/navody/">Návody</a><a href="/#cenik">Ceník</a><a href="/podminky.html">Obchodní podmínky</a><a href="/ochrana-udaju.html">Ochrana osobních údajů</a><p>Službu provozuje STRACTLY s.r.o., IČO 08314641, Nad Hliníkem 1202/2, 150 00 Praha 5.</p></div></footer>
<script>document.querySelectorAll('.vid video').forEach(function(v){{v.addEventListener('play',function(){{document.querySelectorAll('.vid video').forEach(function(o){{if(o!==v)o.pause();}});}});}});</script>
</body>
</html>
'''
    os.makedirs(os.path.join(ROOT, slug), exist_ok=True)
    open(os.path.join(ROOT, slug, 'index.html'), 'w').write(doc)
    return url


def ul(items):
    return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


def ol(items):
    return '<ol>' + ''.join(f'<li>{i}</li>' for i in items) + '</ol>'


def link(slug, text):
    return f'<a href="/{slug}/">{text}</a>'


def finish():
    """Related links on every page, the hub page and the sitemap."""
    groups = [('obor', 'Reklamní videa podle oboru'), ('navod', 'Návody'), ('data', 'Data a ceny')]
    by = {g: [p for p in REGISTRY if p['kind'] == g] for g, _ in groups}
    for p in REGISTRY:
        f = os.path.join(ROOT, p['slug'], 'index.html')
        s = open(f).read()
        same = [x for x in by[p['kind']] if x['slug'] != p['slug']]
        other = [x for x in REGISTRY if x['kind'] != p['kind']][:6]
        items = ''.join(f'<li><a href="/{x["slug"]}/">{esc(x["label"])}</a></li>' for x in same + other)
        s = s.replace('<!--related-->', f'<section class="more"><h2>Mohlo by vás zajímat</h2><ul>{items}</ul></section>')
        open(f, 'w').write(s)
    # Hub
    secs = ''
    for g, name in groups:
        cards = ''.join(f'<li><a href="/{x["slug"]}/"><b>{esc(x["h1"])}</b><span>{esc(x["desc"])}</span></a></li>' for x in by[g])
        secs += f'<h2>{name}</h2><ul class="hub">{cards}</ul>'
    hub_ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Návody na reklamní videa", "url": SITE + '/navody/',
              "hasPart": [{"@type": "Article", "headline": x['h1'], "url": f"{SITE}/{x['slug']}/"} for x in REGISTRY]}
    desc = 'Návody, jak natočit a sestříhat reklamní video, které prodává, a kolik stojí reklama na Facebooku a Instagramu. Postavené na kampaních za přes 300 milionů korun.'
    doc = open(os.path.join(ROOT, REGISTRY[0]['slug'], 'index.html')).read()
    head_end = doc.index('</head>')
    head = doc[:head_end]
    head = re.sub(r'<title>.*?</title>', '<title>Návody: reklamní videa a reklama na sociálních sítích | Reklo</title>', head)
    head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(desc)}">', head)
    head = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{SITE}/navody/">', head)
    head = re.sub(r'<meta property="og:(title|description|url)" content="[^"]*">\n', '', head)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>', '', head, flags=re.S)
    head += f'<script type="application/ld+json">{json.dumps(hub_ld, ensure_ascii=False)}</script>\n'
    body = doc[head_end:]
    body = re.sub(r'<article class="in">.*</article>', f'<article class="in"><nav class="crumbs" aria-label="Drobečková navigace"><a href="/">Reklo</a> <span aria-hidden="true">/</span> <span>Návody</span></nav><h1>Návody na reklamní videa</h1><p class="lead">Co natočit, jak to sestříhat a kolik to stojí. Všechno vychází z kampaní Vista Resortu, Taskeru a e-shopu Magu, do kterých šlo přes 300 milionů korun.</p>{secs}</article>', body, flags=re.S)
    os.makedirs(os.path.join(ROOT, 'navody'), exist_ok=True)
    open(os.path.join(ROOT, 'navody', 'index.html'), 'w').write(head + body)
    # Sitemap
    urls = [('', TODAY), ('navody/', TODAY)] + [(p['slug'] + '/', TODAY) for p in REGISTRY]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sm += ''.join(f'<url><loc>{SITE}/{u}</loc><lastmod>{d}</lastmod></url>\n' for u, d in urls) + '</urlset>\n'
    open(os.path.join(ROOT, 'sitemap.xml'), 'w').write(sm)
    return [SITE + '/' + u for u, _ in urls]


RULES_LIST = [
    '<b>Příběh s posunem.</b> Člověk, problém, změna. Ze všeho, co jsme měřili, to nejvíc rozhodovalo o tom, jestli se divák zastaví a klikne. Montáž hezkých záběrů bez příběhu prohrávala.',
    '<b>Člověk, který mluví živě a přirozeně.</b> Zvedal proklik u všech tří značek. Když mluví s proměnlivou intonací, ne jako hlasatel, klesá i cena za nákup.',
    '<b>Málo textu v obraze.</b> Krátké titulky dole stačí. Velké texty přes půl obrazovky, které visí dlouho, nákup prodražovaly.',
    '<b>První vteřina bez obličeje.</b> Začněte detailem v pohybu: ruce, produkt, jídlo, nástroj. Obličej až od druhé vteřiny. Pohyb v prvních třech vteřinách drží diváka.',
    '<b>Nabídka až po problému.</b> Produkt nebo cenu ukažte zhruba v šesté až osmé vteřině, ne hned na začátku.',
    '<b>Tichý začátek.</b> Žádný hlasitý zvuk ani hudba naplno v první vteřině. Nástup přijde až potom.',
    '<b>Skutečné prostředí.</b> Žádné reklamní studio. Příliš vyleštěné video působí jako reklama a lidé ho rychleji odscrollují.',
    '<b>Měkké teplé světlo.</b> Nízký kontrast a teplé světlo fungovaly lépe než tvrdé kontrastní záběry.',
    '<b>Interiér.</b> Záběry uvnitř měly v našich datech lepší cenu za nákup než záběry venku.',
    '<b>Správná délka a jasný konec.</b> Reklama 12 až 25 vteřin, organický post 7 až 15. Na konci jedna věta, co má divák udělat.',
]
RULES = ol(RULES_LIST)
