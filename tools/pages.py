"""Generates the SEO pages of reklo.cz (obory, návody, data). Run: python3 tools/pages.py"""
import hashlib, json, os, html, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
SITE = 'https://reklo.cz'
APP = 'https://app.reklo.cz'
import datetime as _dt
# Stránky bez vlastního data, které se 26. 12. 2026 opravdu přepsaly (texty a čísla po kontrole).
PREPSANO = {'free-ad-score', 'how-to-film-an-ad-on-your-phone', 'video-ads-for-ecommerce', 'video-ads-for-home-services', 'video-ads-for-restaurants', 'video-ads-for-salons',
            'hodnoceni-reklamy-zdarma', 'jak-natocit-reklamu-na-mobil', 'reklamni-videa-pro-e-shopy', 'reklamni-videa-pro-remeslniky', 'reklamni-videa-pro-restaurace', 'reklamni-videa-pro-salony'}
TODAY_FIXED = '2026-12-10'          # date of the launch content
NOW = os.environ.get('REKLO_DATE') or _dt.datetime.now(_dt.timezone(_dt.timedelta(hours=1))).date().isoformat()  # build date, Prague (winter time is enough for a daily job)
TODAY = TODAY_FIXED
CSS = open(os.path.join(ROOT, 'tools', 'page.css')).read()
CSS_N = open(os.path.join(ROOT, 'tools', 'nastroje.css')).read().strip()   # vzhled nástrojů (nastroje.js), jen na stránkách, které je mají

# Our own ads that are on the site. Captions say what each one sells.
VIDEOS = {
    'vouchery': ('vouchery.mp4', 'g-vouchery.jpg', 'Vista Resort: vánoční vouchery', 'Reklama na dárkové vouchery do wellness. Klidný začátek, mluvící člověk, nabídka až po situaci.'),
    'tasker-auto': ('g-tasker-basic1.mp4', 'g-tasker-basic1.jpg', 'Tasker: natočeno telefonem v autě', 'Reklama na instalaci aplikace. Jeden člověk, telefon, auto a jedna jasná věta.'),
    'tasker-recenze': ('g-tasker-recenze.mp4', 'g-tasker-recenze.jpg', 'Tasker: recenze zákaznice, před a po', 'Zákaznice vypráví, co se změnilo, a záběry před a po to dokazují.'),
    'tasker-detaily': ('g-tasker-detaily.mp4', 'g-tasker-detaily.jpg', 'Tasker: 15 vteřin detailů úklidu', 'Detaily práce zblízka v rychlém tempu, bez mluveného slova.'),
    'magu-julie': ('g-magu-julie.mp4', 'g-magu-julie.jpg', 'Magu: produkt v ruce', 'E-shop Magu dělá z reklam kolem 10 000 objednávek měsíčně. Člověk drží produkt a mluví o něm.'),
    'magu-nikola': ('g-magu-nikola.mp4', 'g-magu-nikola.jpg', 'Magu: večer bez alkoholu', 'Situace, kterou divák zná, a produkt jako řešení.'),
    'magu-tereza': ('g-magu-tereza.mp4', 'g-magu-tereza.jpg', 'Magu: předvánoční kampaň', 'Sezónní nabídka podaná přes člověka, ne přes slevu.'),
    'vecirek': ('g-vecirek.mp4', 'g-vecirek.jpg', 'Vista Resort: večírek uprostřed lesa', 'Poptávky firemních večírků. Prodává zážitek a místo.'),
    'restaurace': ('g-euphemia.mp4', 'g-euphemia.jpg', 'Vista Resort: restaurace jen pro váš tým', 'Poptávky firemních večírků. Prodává soukromí.'),
    'novorocni': ('g-novorocni.mp4', 'g-novorocni.jpg', 'Vista Resort: novoroční večírky', 'Konkrétní příležitost a volné termíny v lednu.'),
    'nabor': ('g-nabor.mp4', 'g-nabor.jpg', 'Vista Resort: nábor ředitele hotelu', 'Náborová reklama, která mluví ke konkrétnímu člověku.'),
    # English-captioned cuts for /en/ pages.
    'en-couples': ('en-vista-couples.mp4', 'en-vista-couples.jpg', '', ''),
    'en-me-time': ('en-vista-me-time.mp4', 'en-vista-me-time.jpg', '', ''),
    'en-dinner': ('en-vista-dinner.mp4', 'en-vista-dinner.jpg', '', ''),
    'en-sport': ('en-vista-sport.mp4', 'en-vista-sport.jpg', '', ''),
    'en-value': ('en-vista-value.mp4', 'en-vista-value.jpg', '', ''),
}
# English pages show only English-captioned ads: each Czech key maps to its closest English cut.
EN_SWAP = {'vouchery': 'en-value', 'vecirek': 'en-dinner', 'restaurace': 'en-dinner', 'novorocni': 'en-me-time', 'nabor': 'en-sport'}
EN_ORDER = ['en-value', 'en-couples', 'en-dinner', 'en-me-time', 'en-sport']

VIDEOS_EN = {
    'vouchery': ('Vista Resort: Christmas vouchers', 'A spa gift voucher ad. Calm opening, a person talking, the offer after the situation.'),
    'tasker-auto': ('Tasker: filmed on a phone in a car', 'An app install ad. One person, a phone, a car and one clear line.'),
    'tasker-recenze': ('Tasker: customer review, before and after', 'A customer describes what changed, and before-and-after shots prove it.'),
    'tasker-detaily': ('Tasker: 15 seconds of cleaning details', 'Close-ups of the work at a fast pace, no voice.'),
    'magu-julie': ('Magu: the product in hand', 'The Magu online store gets about 10,000 orders a month from ads. A person holds the product and talks about it.'),
    'magu-nikola': ('Magu: an evening without alcohol', 'A situation viewers know, with the product as the answer.'),
    'magu-tereza': ('Magu: pre-Christmas campaign', 'A seasonal offer told through a person, not a discount.'),
    'vecirek': ('Vista Resort: a party in the forest', 'Company party leads. Sells the experience and the place.'),
    'restaurace': ('Vista Resort: the restaurant just for your team', 'Company party leads. Sells privacy.'),
    'novorocni': ('Vista Resort: New Year parties', 'A specific occasion and open dates in January.'),
    'nabor': ('Vista Resort: hiring a hotel manager', 'A hiring ad that speaks to one specific person.'),
    'en-couples': ('Vista Resort: a gift for two', 'A spa day and a night in the forest, seen through the eyes of the person who gets them.'),
    'en-me-time': ('Vista Resort: time for yourself', 'Aimed at one kind of person: someone who never takes a day off.'),
    'en-dinner': ('Vista Resort: dinner in the forest', 'Restaurant gift voucher. Food close up, then the place.'),
    'en-sport': ('Vista Resort: for the athlete', 'The same voucher pitched to people who play tennis and train.'),
    'en-value': ('Vista Resort: one voucher, their choice', 'Shows everything the voucher covers in 14 seconds.'),
}
L = {
    'cs': dict(hub='navody', hubName='Návody', videos='Ukázky z našich kampaní', vidIntro='Skutečné reklamy firem naší skupiny. Pusťte si je se zvukem.',
               trial='Vytvořit zdarma', score='Ohodnotit reklamu, kterou už mám', webPh='www.vasefirma.cz', webL='Adresa vašeho webu', webQ='', webN='Stačí adresa webu, fotky si z něj vezmeme. Vlastní záběry přidáte v dalším kroku. Bez karty a bez vodoznaku.', scoreOnly='Ohodnotit reklamu zdarma', scoreNote='Stačí e-mail, bez karty.',
               boxH='Vyzkoušejte to na svých záběrech', boxP='Nahrajte pár záběrů z telefonu a za pár minut máte první reklamu zdarma, se skóre a scénářem, co natočit příště. Reklo stříhá podle toho, co nám v kampaních za přes 300 milionů korun skutečně prodávalo.',
               faq='Časté otázky', related='Mohlo by vás zajímat', updated='Reklo, aktualizováno', login='Přihlásit', free='Vytvořit zdarma', pricing='Ceník', terms='Obchodní podmínky', privacy='Ochrana osobních údajů',
               termsUrl='/podminky.html', privacyUrl='/ochrana-udaju.html', home='/', footer='Službu provozuje STRACTLY s.r.o., IČO 08314641, Nad Hliníkem 1202/2, 150 00 Praha 5.', crumbs='Drobečková navigace',
               locale='cs_CZ', switch=('/en/guides/', 'English', 'en'), q=''),
    'en': dict(hub='en/guides', hubName='Guides', videos='Examples from our campaigns', vidIntro='Real ads from our own companies.',
               trial='Create for free', score='Score an ad I already have', webPh='www.yourcompany.com', webL='Your website address', webQ='<input type="hidden" name="lang" value="en">', webN='Your website is enough, we take the photos from it. Add your own clips in the next step. No card, no watermark.', scoreOnly='Score my ad for free', scoreNote='Just an email, no card.',
               boxH='Try it on your own footage', boxP='Upload a few clips from your phone and within minutes you get your first ad for free, with a score and a script for your next shoot. Reklo edits by what actually sold in our own campaigns, more than $13 million of ad spend.',
               faq='Frequently asked questions', related='You might also like', updated='Reklo, updated', login='Sign in', free='Create for free', pricing='Pricing', terms='Terms of service', privacy='Privacy policy',
               termsUrl='/en/terms.html', privacyUrl='/en/privacy.html', home='/en/', footer='Reklo is run by STRACTLY s.r.o., company ID 08314641, Nad Hliníkem 1202/2, 150 00 Prague 5, Czech Republic.', crumbs='Breadcrumb',
               locale='en_US', switch=('/navody/', 'Čeština', 'cs'), q='?lang=en'),
}

CISLA = {'cs': 'odkud-mame-cisla', 'en': 'en/where-our-numbers-come-from'}; L['cs']['cisla'] = 'Odkud máme čísla'; L['en']['cisla'] = 'Where our numbers come from'

# Every page in the hub, in the order the hub lists them. Filled by the content modules.
REGISTRY = []


def esc(s):
    return html.escape(s, quote=True)


def shown(keys, lang):
    if lang != 'en': return list(keys)
    out = []
    for k in keys:
        e = EN_SWAP.get(k, k)
        if e in out: e = next(x for x in EN_ORDER if x not in out)
        out.append(e)
    return out


DELKY = json.load(open(os.path.join(ROOT, 'tools', 'data', 'delky.json')))   # délka ukázek ve vteřinách


def video_block(keys, lang='cs'):
    t = L[lang]
    if not keys:
        return '', []
    figs, ld = [], []
    keys = shown(keys, lang)
    for k in keys:
        mp4, jpg, name, desc = VIDEOS[k]
        if lang == 'en': name, desc = VIDEOS_EN[k]
        figs.append(f'<figure class="vid"><video src="/media/{mp4}" poster="/media/{jpg}" controls muted playsinline preload="none" aria-label="{esc(name)}"></video><figcaption><b>{esc(name)}</b>{esc(desc)}</figcaption></figure>')
        ld.append({"@context": "https://schema.org", "@type": "VideoObject", "name": name, "description": desc,
                   "thumbnailUrl": f"{SITE}/media/{jpg}", "contentUrl": f"{SITE}/media/{mp4}", "uploadDate": "2026-12-07T09:00:00+01:00", "duration": f"PT{round(DELKY[mp4])}S"})
    cz = lang == 'en' and any(not VIDEOS[k][0].startswith('en-') for k in keys)
    return f'<h2>{esc(t["videos"])}</h2><p>{esc(t["vidIntro"])}{" The Tasker and Magu ads are in Czech or Slovak, so watch how they open and how they are shot." if cz else ""}</p><div class="vids">{"".join(figs)}</div>', ld


import unicodedata as _ud
import pata

TEXTY = {
    'cs': dict(nav=[('/#jak', 'Jak to funguje'), ('/#ukazky', 'Ukázky'), ('/#cenik', 'Ceník'), ('/navody/', 'Návody'), ('/#dotazy', 'Dotazy')], menu='Menu', short='Stručně', toc='Na této stránce', mini='První video a karusel vám uděláme zdarma', miniB='Vytvořit zdarma',
               endH='Stačí adresa webu. První video vám uděláme zdarma.', endP='Reklo si z vašeho webu vezme fotky, videa i to, co prodáváte, a za pár minut máte hotovou reklamu se skóre. Bez karty a bez závazku.', read='min čtení', all='Všechny návody'),
    'en': dict(nav=[('/en/#jak', 'How it works'), ('/en/#ukazky', 'Examples'), ('/en/#cenik', 'Pricing'), ('/en/guides/', 'Guides'), ('/en/#dotazy', 'FAQ')], menu='Menu', short='In short', toc='On this page', mini='Your first video and carousel are free', miniB='Create for free',
               endH='All we need is your website. The first video is on us.', endP='Reklo takes the photos, videos and what you sell from your website, and a few minutes later you have a finished ad with a score. No card, no commitment.', read='min read', all='All guides'),
}
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
SPRITE = open(os.path.join(ROOT, 'tools', 'logo.html'), encoding='utf-8').read().strip()


def slugify(x):
    x = _ud.normalize('NFKD', html.unescape(re.sub(r'<[^>]+>', '', x))).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', x).strip('-')[:60]


def day(iso, lang):
    y, m, d = iso.split('-')
    return f'{int(d)}. {int(m)}. {y}' if lang == 'cs' else f'{MONTHS[int(m) - 1]} {int(d)}, {y}'


def nbsp(x):
    """Čísla, jednotky a krátké předložky se na konci řádku neutrhnou. Jen v textu, ne ve značkách."""
    def f(m):
        t = m.group(0)
        t = re.sub(r'(?<=\d) × (?=\d)', '\u00a0×\u00a0', t)
        t = re.sub(r'^\d+ (?:až|to|bis|do|a|à) \d+ s$', lambda k: k.group(0).replace(' ', '\u00a0'), t)
        t = re.sub(r'(?<=\d) (?=\d{3}(?!\d))', '\u00a0', t)
        t = re.sub(r'(?<=\d) (?=(?:Kč|mil\.|milion|%|s |sekund|vteřin|minut|let |dn)(?!\w)?)', '\u00a0', t)
        return re.sub(r'(?<![\w\u00a0])([ksvzouaiKSVZOUAI]) (?=\w)', '\\1\u00a0', t)
    return re.sub(r'(?<=>)[^<>]+(?=<)', f, x)


def curly(x, us=True):
    """Anglické uvozovky a apostrofy v textu, ne ve značkách. V Americe patří čárka a tečka před uvozovku, v Británii a Austrálii za ni."""
    def f(m):
        t = re.sub(r'(?<=\d) × (?=\d)', '\u00a0×\u00a0', m.group(0)); t = re.sub(r'(^|[\s(\[\u2014])&quot;|(^|[\s(\[\u2014])"', lambda k: (k.group(1) or k.group(2) or '') + '\u201c', t); t = t.replace('&quot;', '\u201d').replace('"', '\u201d')
        t = re.sub(r"(?<=\w)(?:&#x27;|')(?=\w)|(?<=s)(?:&#x27;|')(?=\s)", '\u2019', t)
        return re.sub('(?<=[\\w%)])\u201d([.,])(?![\\w.])', '\\1\u201d', t) if us else t
    return re.sub(r'(?<=>)[^<>]+(?=<)', f, x)


# Stránky, které jsou na webu, ale vyhledávače je zatím mají vynechat: čekají, až je přečte člověk (tools/data/cekaji.json).
#   {"adresa": {"proc": "...", "precetl": "", "od": ""}}   do Googlu jde, až je vyplněné "precetl" (kdo ji četl) a nastal den "od" (nepovinný)
_c = os.path.join(ROOT, 'tools', 'data', 'cekaji.json'); CEKAJI = json.load(open(_c, encoding='utf-8')) if os.path.exists(_c) else {}


def ceka(slug):
    x = CEKAJI.get(slug); return bool(x) and not (x.get('precetl') and x.get('od', '') <= NOW)


# Sloučené stránky: obsah je na cílové stránce, stará adresa na ni hned přesměruje (tools/data/slouceno.json: stará adresa → nová).
_m = os.path.join(ROOT, 'tools', 'data', 'slouceno.json'); SLOUCENO = json.load(open(_m, encoding='utf-8')) if os.path.exists(_m) else {}


def cil(slug, kotva=False):
    """Kam dnes vede adresa sloučené stránky. S kotva=True i s oddílem („cpa#ctr-kolik-lidi-klikne“)."""
    k = ''
    while slug in SLOUCENO: slug, _, k = SLOUCENO[slug].partition('#')
    return slug + ('#' + k if kotva and k else '')


def presmeruj():
    """Okamžité přesměrování v hlavičce bere Google jako trvalé, GitHub Pages jiné neumí."""
    tit = {p['slug']: p['h1'] for p in REGISTRY}
    for a in SLOUCENO:
        c = cil(a); k = cil(a, True).partition('#')[2]; kam = f'/{c}/' + (f'#{k}' if k else ''); l = 'en' if a.startswith('en/') else 'cs'; t = tit.get(c)
        if not t: raise SystemExit(f'sloučená stránka {a} míří na {c}, která neexistuje')
        os.makedirs(os.path.join(ROOT, a), exist_ok=True)
        open(os.path.join(ROOT, a, 'index.html'), 'w', encoding='utf-8').write(f'<!doctype html>\n<html lang="{l}">\n<head>\n<meta charset="utf-8">\n<!--slouceno-->\n<title>{esc(t)}</title>\n<meta http-equiv="refresh" content="0; url={kam}">\n<link rel="canonical" href="{SITE}/{c}/">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n</head>\n<body><p><a href="{kam}">{esc(t)}</a></p></body>\n</html>\n')


def odkazy_na_cil(x):
    """Odkazy na sloučené stránky vedou rovnou na cíl, ne přes přesměrování."""
    def f(m):
        s, _, k = cil(m.group(2), True).partition('#'); return m.group(1) + s + (f'/#{k}"' if k and m.group(3) == '/"' else m.group(3))
    return re.sub(r'(href="(?:https://reklo\.cz)?/)((?:en/)?[a-z0-9-]+)(/["#])', f, x) if SLOUCENO else x


def head(lang, title, desc, url, updated, lds, og, kind='article'):
    t = L[lang]
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
<link rel="canonical" href="{url}">
<!--hreflang-->
<meta property="og:type" content="{kind}">
<meta property="og:locale" content="{t['locale']}">
<meta property="og:site_name" content="Reklo">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
{f'<meta property="article:modified_time" content="{updated}">' if kind == 'article' else ''}
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#000000">
<link rel="preload" href="/fonts/instrument-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="alternate" type="application/rss+xml" title="Reklo" href="/{'en/' if lang == 'en' else ''}feed.xml">
<link rel="icon" href="/media/icon.svg?v=3" type="image/svg+xml">
<link rel="apple-touch-icon" href="/media/icon.png?v=3">
<script src="/t.js?v=6" defer></script>
<style>{CSS}</style>
{''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)}
</head>
<body>
{SPRITE}
"""


def top(lang, here=None):
    t, x = L[lang], TEXTY[lang]
    links = ''.join(f'<a href="{u}"{" class=" + chr(34) + "on" + chr(34) + (" aria-current=" + chr(34) + "page" + chr(34) if here == "hub" else "") if u.endswith("/" + t["hub"] + "/") and here != "law" else ""}>{n}</a>' for u, n in x['nav'])
    menu = ''.join(f'<a href="{u}">{n}</a>' for u, n in x['nav'])
    return (f'<header class="top"><div class="top-in"><a class="logo" href="{t["home"]}" aria-label="Reklo">{pata.LOGO}</a><nav aria-label="{x["menu"]}">{links}</nav>'
            f'<a class="login" href="{APP}/{t["q"]}">{t["login"]}</a><a class="btn btn-s" href="{t["home"]}#start">{t["free"]}</a>'
            f'<details class="mm"><summary aria-label="{x["menu"]}"><i></i><i></i><i></i></summary><div>{menu}<a href="{APP}/{t["q"]}">{t["login"]}</a></div></details></div></header>\n')


def og_image(slug):
    """Vlastní obrázek stránky pro sdílení, vyrábí ho tools/og.mjs. Dokud není, platí společný."""
    f = f'/media/og/{slug.replace("/", "-")}.jpg'
    return f if os.path.exists(os.path.join(ROOT, f[1:])) else '/media/og.png?v=2'


# Co je vidět vpravo nahoře: tři skutečné kusy, které Reklo udělalo jen z adresy webu (druh, obrázek, skóre, popisek).
HERO = {
    'cs': ([('ad', 't-sumava', 64, 'Reklama'), ('car', 't-babicka', 78, 'Karusel'), ('reel', 't-osm', 62, 'Reel')], 'Tohle Reklo udělalo jen z adresy webu.'),
    'en': ([('ad', 'en-t-ad', 63, 'Ad'), ('car', 'en-t-friend', 74, 'Carousel'), ('reel', 'en-t-forest', 58, 'Reel')], 'Reklo made these from a website address.'),
}


def hero_visual(lang):
    kusy, text = HERO[lang]
    return ('<div class="hv" aria-hidden="true"><div>' + ''.join(f'<span data-k="{k}"><img src="/media/app/{f}.jpg" alt="" width="320" height="400" loading="lazy" decoding="async"><b>{n}</b><i>{w}</i></span>' for k, f, n, w in kusy) + f'</div><p>{text}</p></div>')


def form(lang, slug, cta='trial'):
    t = L[lang]
    if cta == 'score':
        return f'<a class="btn" href="{APP}/hodnoceni{t["q"]}">{t["scoreOnly"]}</a><span>{t["scoreNote"]}</span>'
    # The address goes straight to the app, which reads the website and makes the first video from it.
    return (f'<form class="webf" action="{APP}/prihlaseni" method="get"><input type="text" name="web" inputmode="url" autocomplete="url" autocapitalize="none" spellcheck="false" maxlength="200" placeholder="{t["webPh"]}" aria-label="{t["webL"]}">'
            f'<input type="hidden" name="utm_source" value="navod"><input type="hidden" name="utm_campaign" value="{esc(slug.split("/")[-1])}">{t["webQ"]}<button class="btn" type="submit">{t["trial"]}</button></form>'
            f'<p class="webn">{t["webN"]} <a href="{APP}/hodnoceni{t["q"]}">{t["score"]}</a></p>')


def tables(x):
    """Wide tables turn into cards on a phone: each cell knows the name of its column."""
    def one(m):
        t = m.group(0); head = re.search(r'<thead><tr>(.*?)</tr></thead>', t, re.S)
        if not head: return t
        names = [re.sub(r'<[^>]+>', '', h) for h in re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>', head.group(1), re.S)]; rows = re.findall(r'<tr[^>]*>(.*?)</tr>', t[head.end():], re.S)
        cells = [[re.sub(r'<[^>]+>', '', c) for c in re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>', r, re.S)] for r in rows]; wide = sum(max((len(r[i]) for r in cells if i < len(r)), default=0) for i in range(len(names)))
        if wide <= 38 and len(names) <= 3: return t.replace('<table>', '<table class="sm">', 1)
        kratky = [len(names[i]) <= 22 and all(len(r[i]) <= 14 for r in cells if i < len(r)) for i in range(len(names))]  # celý sloupec krátký: název a hodnota na jednom řádku
        def row(r):
            k = iter(zip(names, kratky)); first = [True]
            def cell(c):
                n, kr = next(k, ('', False)); x = re.sub(r'<[^>]+>', '', c.group(2)); cl = 't' if first[0] and '<th' not in r.group(2) else 'n' if c.group(1) == 'th' and len(x) <= 18 and re.match(r'[\d<>≥≤]', x) else 'k' if c.group(1) == 'td' and kr else ''
                first[0] = False; return f'<{c.group(1)} data-h="{html.escape(n, quote=True)}"' + (f' class="{cl}"' if cl else '') + f'>{c.group(2)}</{c.group(1)}>'
            return r.group(1) + re.sub(r'<(t[hd])[^>]*>(.*?)</\1>', cell, r.group(2), flags=re.S) + '</tr>'
        return t[:head.end()].replace('<table>', '<table class="st">', 1) + re.sub(r'(<tr[^>]*>)(.*?)</tr>', row, t[head.end():], flags=re.S)
    return re.sub(r'<table>.*?</table>', one, x, flags=re.S)


def page(slug, title, desc, h1, lead, body, faq, videos=(), cta='trial', kind='navod', label=None, updated=None, lang='cs', alt=None, publish=None, short=None, rel=(), published=None, js=None, dataset=None, oblast=None):
    """publish='YYYY-MM-DD': the page stays out of the site until that day (the daily GitHub job builds it then).
    short: tři až pět vět „Stručně" nad textem. rel: adresy stránek, které s touhle souvisí nejvíc.
    dataset: soubor CSV s výsledky studie, přidá odkaz ke stažení a popis dat pro vyhledávače.
    oblast: 'en-GB' u anglické stránky jen pro jednu zemi. Verze pro jednotlivé země mezi sebou propojí jazyky.py (OBLASTI)."""
    if publish and publish > NOW:
        return None
    published = published or publish or '2026-12-08'
    if not updated and slug in PREPSANO: updated = '2026-12-26'
    updated = max(updated or publish or TODAY_FIXED, published)
    t, x = L[lang], TEXTY[lang]
    if lang == 'en' and not slug.startswith('en/'): slug = 'en/' + slug
    if slug in SLOUCENO: return None   # obsah je jinde, stará adresa přesměruje (presmeruj)
    primo = bool(alt) and alt not in SLOUCENO
    if alt: alt = cil(alt)
    url = f'{SITE}/{slug}/'
    if any(p['slug'] == slug for p in REGISTRY): raise SystemExit(f'adresa dvakrát: {slug}')
    REGISTRY.append({'slug': slug, 'h1': h1, 'kind': kind, 'label': label or h1, 'desc': desc, 'lang': lang, 'alt': alt, 'primo': primo, 'updated': updated, 'rel': [cil(('en/' if lang == 'en' and not r.startswith('en/') else '') + r) for r in rel], 'videos': list(videos), 'title': title, 'ceka': ceka(slug), 'plan': bool(publish)})
    import navic; body = navic.vloz(slug, body)   # vlastní čísla, kalkulačky a ořez fotek, které má stránka navíc
    vids_html, vids_ld = video_block(list(videos), lang)
    if '<!--videa-->' in body:
        body = body.replace('<!--videa-->', vids_html)
        vids_html = ''
    body += vids_html
    import zdroje; body = zdroje.odkazy(body, slug)   # cizí zdroje s odkazem na konkrétní stránku
    if dataset:
        from csv_data import soubor
        body += soubor(dataset, lang)
    # každý nadpis má svou adresu, z nich se skládá obsah stránky
    toc, seen = [], set()
    def anchor(m):
        i = slugify(m.group(1)) or 'cast'
        while i in seen: i += '-2'
        seen.add(i); toc.append((i, re.sub(r'<[^>]+>', '', m.group(1)))); return f'<h2 id="{i}">{m.group(1)}</h2>'
    body = re.sub(r'<h2>(.*?)</h2>', anchor, tables(body), flags=re.S)
    words = len(re.sub(r'<[^>]+>', ' ', body).split())
    og = og_image(slug)
    article = {"@context": "https://schema.org", "@type": "Article", "headline": h1, "description": desc,
               "inLanguage": lang, "mainEntityOfPage": url, "datePublished": published, "dateModified": updated,
               "wordCount": words, "image": SITE + og,
               "author": {"@type": "Organization", "name": "Reklo", "url": SITE + t['home'] + '#o-nas'},
               "publisher": {"@type": "Organization", "name": "Reklo", "url": SITE + '/', "logo": {"@type": "ImageObject", "url": f"{SITE}/media/icon.png"}}}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Reklo", "item": SITE + t['home']},
        {"@type": "ListItem", "position": 2, "name": t['hubName'], "item": f"{SITE}/{t['hub']}/"},
        {"@type": "ListItem", "position": 3, "name": h1, "item": url}]}
    faq_html = ''.join(f'<details><summary>{esc(q)}</summary><p>{a if "<a " in a else esc(a)}</p></details>' for q, a in faq)
    short_html = f'<div class="short"><b>{x["short"]}</b>{ul(short)}</div>' if short else ''
    k = re.search(r'(<div class="calc" data-calc=.*?</div>)', body, re.S)
    if short_html and k and body.find('<h2') < 5 and k.start() < 200:   # kalkulačka je hned první věc na stránce, shrnutí až pod ní
        body = body[:k.end()] + short_html + body[k.end():]; short_html = ''
    if k: vids_ld = vids_ld + [{"@context": "https://schema.org", "@type": "WebApplication", "name": h1, "url": url, "inLanguage": lang, "applicationCategory": "BusinessApplication", "operatingSystem": "Any", "browserRequirements": "Requires JavaScript", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "CZK" if lang == 'cs' else "USD"}}]
    if dataset: vids_ld = vids_ld + [{"@context": "https://schema.org", "@type": "Dataset", "name": h1, "description": desc, "url": url, "inLanguage": lang, "dateModified": updated, "isAccessibleForFree": True, "license": {"@type": "CreativeWork", "name": "Volné použití s odkazem na tuto stránku" if lang == 'cs' else "Free to use with a link to this page", "url": url}, "creator": {"@type": "Organization", "name": "Reklo", "url": SITE + '/'}, "variableMeasured": "Rozdíl ve zhlédnutí v procentech" if lang == 'cs' else "Difference in views in percent", "distribution": {"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": f"{SITE}/media/ke-stazeni/{dataset}"}}]
    items = toc + ([('dotazy' if lang == 'cs' else 'faq', t['faq'])] if faq else [])
    side = f'<aside class="side"><nav class="toc" aria-label="{x["toc"]}"><p>{x["toc"]}</p><ul>{"".join(f"<li><a href={chr(34)}#{i}{chr(34)}>{esc(html.unescape(n))}</a></li>" for i, n in items)}</ul></nav><div class="mini"><p>{x["mini"]}</p><a class="btn btn-s" href="{t["home"]}#start">{x["miniB"]}</a></div></aside>'
    main = f"""<main>
<div class="hero"><div class="in hero-in"><div>
<nav class="crumbs" aria-label="{t['crumbs']}"><a href="{t['home']}">Reklo</a> <span aria-hidden="true">/</span> <a href="/{t['hub']}/">{t['hubName']}</a> <span aria-hidden="true">/</span> <span>{esc(label or h1)}</span></nav>
<h1>{esc(h1)}</h1>
<p class="lead">{lead}</p>
<div class="cta">{form(lang, slug, cta)}</div>
<p class="meta">{t['updated']} {day(updated, lang)}, {max(2, round(words / 190))} {x['read']}{"" if slug == CISLA[lang] else f' <a href="/{CISLA[lang]}/">{L[lang]["cisla"]}</a>'}</p>
</div>{hero_visual(lang)}</div></div>
<div class="lt">
<div class="in body">
<article class="txt">
{short_html}{body}
{f'<section class="faqs"><h2 id="{"dotazy" if lang == "cs" else "faq"}">{t["faq"]}</h2><div class="faq">{faq_html}</div></section>' if faq else ''}
</article>
{side}
</div>
<!--related-->
</div>
<section class="end"><div class="in"><h2>{x['endH']}</h2><p>{x['endP']}</p><div class="cta">{form(lang, slug, cta)}</div></div></section>
</main>
"""
    script = """<script>(function(){var d=document,q=function(s){return [].slice.call(d.querySelectorAll(s))};q('.vid video').forEach(function(v){v.addEventListener('play',function(){q('.vid video').forEach(function(o){if(o!==v)o.pause()})})});
var l=q('.toc a');if(l.length&&'IntersectionObserver' in window){var o=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)l.forEach(function(a){a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id)})})},{rootMargin:'-15% 0px -70% 0px'});q('.txt h2[id]').forEach(function(h){o.observe(h)})}})()</script>"""
    if 'data-orez' in body: script += '\n<script src="/o.js?v=2" defer></script>'
    if 'data-nastroj' in body: script += '\n<script src="/nastroje.js?v=1" defer></script>'
    if js or 'data-calc' in body or 'data-copy' in body or 'class="pick"' in body: script += '\n<script src="/n.js?v=5" defer></script>'
    if lang == 'en': main = zdroje.anglictina(main)   # don't, it's, 20 % místo zlomků
    doc = head(lang, title, desc, url, updated, [article, crumbs] + vids_ld, og) + top(lang) + (nbsp(main) if lang == 'cs' else curly(main, oblast not in ('en-GB', 'en-AU'))) + '<!--foot-->\n' + script + '\n</body>\n</html>\n'
    if 'data-nastroj' in body: doc = doc.replace('</style>', '\n' + CSS_N + '</style>', 1)
    if ceka(slug): doc = doc.replace('content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1"', 'content="noindex,follow"', 1)
    if oblast: doc = doc.replace('<html lang="en">', f'<html lang="{oblast}">', 1).replace('content="en_US"', f'content="{oblast.replace("-", "_")}"', 1).replace('"inLanguage": "en"', f'"inLanguage": "{oblast}"')
    os.makedirs(os.path.join(ROOT, slug), exist_ok=True)
    open(os.path.join(ROOT, slug, 'index.html'), 'w', encoding='utf-8').write(doc)
    return url


def ul(items):
    return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


def ol(items):
    return '<ol>' + ''.join(f'<li>{i}</li>' for i in items) + '</ol>'


def link(slug, text):
    return f'<a href="/{slug}/">{text}</a>'


HUB = {
    'cs': dict(groups=[('studie', 'studie', 'Naše studie', 'Co jsme změřili na milionech skutečných příspěvků, i s postupem a daty ke stažení.'),
                       ('obordata', 'obory-data', 'Co funguje ve vašem oboru', 'Skutečné příspěvky firem ze stejného oboru, videa k natočení, popisky a běžná čísla. Pod jménem oboru je to, co tam zhlédnutí přidává nejvíc. Kde nic není, máme zatím málo dat.'),
                       ('obor', 'obory', 'Reklama podle oboru', 'Co natočit, na co reklamu pustit a kolik verzí mít, pro každý obor zvlášť.'),
                       ('navod', 'navody', 'Jak na to', 'Reklama, Reels, natáčení a střih krok za krokem.'),
                       ('seznam', 'seznamy', 'K okamžitému použití', 'Popisky, hashtagy, nápady a kalendář. Zkopírujete a máte hotovo.'),
                       ('delka', 'formaty', 'Formáty a délky', 'Rozměry, délky a co kam patří.'),
                       ('data', 'ceny', 'Ceny', 'Kolik co stojí a co jsme naměřili ve vlastních kampaních.'),
                       ('porovnani', 'porovnani', 'Porovnání', 'Co se vám vyplatí, když vybíráte.'),
                       ('slovnik', 'slovnik', 'Kalkulačky a slovník', 'Pojmy z reklamy jednou větou, s výpočtem a s hodnotami na porovnání.')],
               title='Návody: reklamní videa a reklama na sociálních sítích | Reklo', h1='Návody na reklamní videa a sociální sítě',
               desc='Jak natočit a sestříhat reklamní video, které prodává, a kolik stojí reklama na Facebooku a Instagramu. Z kampaní za víc než 300 milionů korun.',
               lead='Co natočit, jak to sestříhat a kolik to stojí. Většina vychází z kampaní Vista Resortu, Taskeru a e-shopu Magu, do kterých šlo přes 300 milionů korun, a z milionů příspěvků, které jsme změřili.',
               find='Hledejte v návodech, třeba kadeřnictví nebo cena', none='Nic takového tu zatím není. Zkuste kratší slovo.'),
    'en': dict(groups=[('studie', 'studie', 'Our studies', 'What we measured on millions of real posts, with the method and the data to download.'),
                       ('obordata', 'obory-data', 'What works in your industry', 'Real posts by businesses like yours, videos to film, captions and normal numbers. Below each name is what adds the most views there.'),
                       ('obor', 'obory', 'Ads by industry', 'What to film, what to promote and how many versions you need, for each business.'),
                       ('navod', 'navody', 'How to', 'Ads, Reels, filming and editing step by step.'),
                       ('seznam', 'seznamy', 'Ready to use', 'Captions, hashtags, ideas and a calendar. Copy and you are done.'),
                       ('delka', 'formaty', 'Formats and lengths', 'Sizes, lengths and what goes where.'),
                       ('data', 'ceny', 'Costs', 'What things cost and what we measured in our own campaigns.'),
                       ('porovnani', 'porovnani', 'Comparisons', 'What pays off when you are choosing.'),
                       ('slovnik', 'slovnik', 'Calculators and glossary', 'Advertising terms in one sentence, with a calculator and benchmarks.')],
               title='Guides: video ads and social media advertising | Reklo', h1='Guides to video ads and social media',
               desc='How to film and edit a video ad that sells, and what Facebook and Instagram ads cost. Built on more than $13 million in real ad spend.',
               lead='What to film, how to edit it and what it costs. Most of it comes from the campaigns of Vista Resort, Tasker and the Magu online store, which have taken more than $13 million in ad spend, and from millions of posts we measured.',
               find='Search the guides, for example salon or cost', none='Nothing like that yet. Try a shorter word.'),
}
HOME_UPDATED = '2026-12-23'          # poslední změna textu úvodní stránky, jde do mapy stránek


def kratke(p, lang):
    """Jméno a jedna věc na malou kartu v rozcestníku."""
    i = 0 if lang == 'cs' else 1
    if p['kind'] == 'obordata':
        from obor_sablona import OBORY; from obory_nazvy import OB; from temata import N; from kusy import data, pct
        g = next(k for k, v in OBORY.items() if v[i] == p['slug'].split('/')[-1]); r = [x for x in data('temata')['obory'][g] if x[1] and x[2] > 0]
        return OB[g][i], f'{N[r[0][0]][i]} {pct(r[0][2], lang)}' if r else ''
    a, _, b = p['h1'].partition(': ')
    return p['label'], (b[:1].upper() + b[1:]) if b else ''


def related(p, pages_l, by):
    """Nejdřív ručně vybrané, pak sousedé ze stejné skupiny (do kruhu, ať má každá stránka odkud přijít) a pár z ostatních skupin."""
    pick = [x for r in p['rel'] for x in pages_l if x['slug'].split('/')[-1] == r.split('/')[-1]]
    pick += [x for x in reversed(pages_l) if x['plan'] and p['slug'] in x['rel']][:3]   # stránky z kalendáře, které odkazují sem, dostanou odkaz zpátky
    same = by[p['kind']]; i = same.index(p)
    pick += [same[(i + k) % len(same)] for k in range(1, min(6, len(same)))]
    n = pages_l.index(p); rest = [x for x in pages_l if x['kind'] != p['kind']]
    if NOW >= '2027-01-05': pick += sorted(rest, key=lambda x: hashlib.md5(f"{p['slug']}|{x['slug']}".encode()).digest())[:8]   # od první stránky z kalendáře stálý výběr, ať nová stránka nezamíchá odkazy na všech ostatních
    else: pick += [rest[(n * 3 + k * 7) % len(rest)] for k in range(8)] if rest else []
    out = []
    for x in pick:
        if x is not p and x not in out and (p['ceka'] or not x['ceka']): out.append(x)   # ze stránek ve vyhledávání neodkazujeme na čekající
    return out[:9]


def finish():
    """Related links, hreflang, language switch, footer, the hub page per language, the sitemap and llms.txt."""
    by_slug = {p['slug']: p for p in REGISTRY}
    pairs = {}
    for p in sorted(REGISTRY, key=lambda p: not p['primo']):   # jazykové verze: každá stránka má nejvýš jednu protější, přednost mají ty, které se jmenují přímo (ne přes sloučenou stránku)
        a = p.get('alt')
        if a in by_slug and p['slug'] not in pairs and a not in pairs and not p['ceka'] and not by_slug[a]['ceka']:   # a propojí se, až jsou ve vyhledávání obě
            pairs[p['slug']] = a; pairs[a] = p['slug']
    naopak = {}
    for p in REGISTRY:
        if p.get('alt') in by_slug: naopak.setdefault(p['alt'], p['slug'])
    urls = [('', HOME_UPDATED, []), ('en/', HOME_UPDATED, [])]
    for lang in ('cs', 'en'):
        t, h = L[lang], HUB[lang]
        pages_l = [p for p in REGISTRY if p['lang'] == lang]
        if not pages_l: continue
        by = {g: [p for p in pages_l if p['kind'] == g] for g, *_ in h['groups']}
        for p in pages_l:
            f = os.path.join(ROOT, p['slug'], 'index.html')
            s = open(f, encoding='utf-8').read()
            items = ''.join(f'<li><a href="/{x["slug"]}/">{esc(x["label"])}</a></li>' for x in related(p, pages_l, by))
            s = s.replace('<!--related-->', f'<section class="more"><div class="in"><h2>{t["related"]}</h2><ul class="cards">{items}</ul></div></section>')
            other = pairs.get(p['slug'])
            if other:
                cs_url, en_url = (p['slug'], other) if lang == 'cs' else (other, p['slug'])
                s = s.replace('<!--hreflang-->', f'<link rel="alternate" hreflang="cs" href="{SITE}/{cs_url}/">\n<link rel="alternate" hreflang="en" href="{SITE}/{en_url}/">\n<link rel="alternate" hreflang="x-default" href="{SITE}/{en_url}/">')
            else:
                s = s.replace('<!--hreflang-->\n', '')
            jinde = other or (p['alt'] if p.get('alt') in by_slug else naopak.get(p['slug']))   # přepínač jazyka vede na nejbližší stránku, i když nejsou oficiální dvojice
            s = s.replace('<!--foot-->', pata.html(lang, 'in', f'/{jinde}/' if jinde else t['switch'][0], t['home'] + '#start'))
            open(f, 'w', encoding='utf-8').write(odkazy_na_cil(s))
            if not p['ceka']: urls.append((p['slug'] + '/', p['updated'], p['videos']))
        secs = ''; jump = ''
        for g, anchor, name, sub in h['groups']:
            if not by[g]: continue
            jump += f'<a href="#{anchor}">{name}</a>'
            mini = g in ('obordata', 'slovnik')  # dlouhé skupiny jako malé karty: jméno a jedna věc
            cards = ''.join(f'<li data-s="{esc(x["label"] + " " + x["desc"])}"><a href="/{x["slug"]}/"><b>{esc(kratke(x, lang)[0])}</b><span>{esc(kratke(x, lang)[1])}</span></a></li>' if mini else
                            f'<li><a href="/{x["slug"]}/"><b>{esc(x["label"])}</b><span>{esc(x["desc"])}</span></a></li>' for x in by[g])
            secs += f'<section id="{anchor}"><h2>{name}</h2><p class="sub">{sub}</p><ul class="hub{" husty" if mini else ""}">{cards}</ul></section>'
        hub_url = f"{SITE}/{t['hub']}/"; venku = [p for p in pages_l if not p['ceka']]
        hub_ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": h['h1'], "description": h['desc'], "url": hub_url, "inLanguage": lang,
                  "mainEntity": {"@type": "ItemList", "numberOfItems": len(venku), "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": x['h1'], "url": f"{SITE}/{x['slug']}/"} for i, x in enumerate(venku)]}}
        crumb_ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Reklo", "item": SITE + t['home']}, {"@type": "ListItem", "position": 2, "name": t['hubName'], "item": hub_url}]}
        last = max(p['updated'] for p in pages_l)
        doc = head(lang, h['title'], h['desc'], hub_url, last, [hub_ld, crumb_ld], og_image(t['hub']), 'website')
        doc = doc.replace('<!--hreflang-->', f'<link rel="alternate" hreflang="cs" href="{SITE}/navody/">\n<link rel="alternate" hreflang="en" href="{SITE}/en/guides/">\n<link rel="alternate" hreflang="x-default" href="{SITE}/en/guides/">')
        body = (f'<main>\n<div class="hero"><div class="in"><nav class="crumbs" aria-label="{t["crumbs"]}"><a href="{t["home"]}">Reklo</a> <span aria-hidden="true">/</span> <span>{t["hubName"]}</span></nav><h1>{esc(h["h1"])}</h1><p class="lead">{esc(h["lead"])}</p>'
                f'<label class="find" hidden><svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><circle cx="8" cy="8" r="5.2" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12 12l3.6 3.6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg><input type="search" placeholder="{h["find"]}" aria-label="{h["find"]}" autocomplete="off"></label>'
                f'<nav class="jump" aria-label="{t["hubName"]}">{jump}</nav></div></div>\n<div class="lt"><div class="in hubs">{secs}<p class="none" hidden>{h["none"]}</p></div></div>\n</main>\n')
        find = """<script>(function(){var d=document,b=d.querySelector('.find'),i=b.querySelector('input'),s=[].slice.call(d.querySelectorAll('.hubs section')),n=d.querySelector('.none'),
c=function(x){return x.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'')};b.hidden=false;
i.addEventListener('input',function(){var w=c(i.value).split(/\\s+/).filter(Boolean),any=false;s.forEach(function(e){var on=0;[].forEach.call(e.querySelectorAll('li'),function(l){var t=l.t||(l.t=c((l.dataset.s||'')+' '+l.textContent)),y=w.every(function(k){return t.indexOf(k)>-1});l.hidden=!y;if(y)on++});e.hidden=!on;if(on)any=true});n.hidden=any})})()</script>"""
        os.makedirs(os.path.join(ROOT, t['hub']), exist_ok=True)
        open(os.path.join(ROOT, t['hub'], 'index.html'), 'w', encoding='utf-8').write(doc + top(lang, 'hub') + (nbsp(body) if lang == 'cs' else curly(body)) + pata.html(lang, 'in', t['switch'][0], t['home'] + '#start') + '\n' + find + '\n</body>\n</html>\n')
        urls.append((t['hub'] + '/', last, []))
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">\n'
    for u, d, vids in urls:
        lang = 'en' if u.startswith('en/') else 'cs'; v = ''
        for k in shown(vids, lang):
            mp4, jpg, name, desc = VIDEOS[k]
            if lang == 'en': name, desc = VIDEOS_EN[k]
            v += f'<video:video><video:thumbnail_loc>{SITE}/media/{jpg}</video:thumbnail_loc><video:title>{esc(name)}</video:title><video:description>{esc(desc)}</video:description><video:content_loc>{SITE}/media/{mp4}</video:content_loc><video:duration>{round(DELKY[mp4])}</video:duration></video:video>'
        sm += f'<url><loc>{SITE}/{u}</loc><lastmod>{d}</lastmod>{v}</url>\n'
    open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(sm + '</urlset>\n')
    llms(); rss(); presmeruj()
    return [SITE + '/' + u for u, *_ in urls]


def rss():
    """feed.xml a en/feed.xml: posledních třicet stránek, ať je vyhledávače a čtečky najdou hned."""
    for lang, cesta in (('cs', 'feed.xml'), ('en', 'en/feed.xml')):
        h, t = HUB[lang], L[lang]; x = sorted([p for p in REGISTRY if p['lang'] == lang and not p['ceka']], key=lambda p: p['updated'], reverse=True)[:30]
        den = lambda d: _dt.datetime.strptime(d, '%Y-%m-%d').strftime('%a, %d %b %Y 06:00:00 GMT')
        o = f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>Reklo</title><link>{SITE}/{t["hub"]}/</link><description>{esc(h["desc"])}</description><language>{lang}</language><atom:link href="{SITE}/{cesta}" rel="self" type="application/rss+xml"/>\n'
        o += ''.join(f'<item><title>{esc(p["h1"])}</title><link>{SITE}/{p["slug"]}/</link><guid>{SITE}/{p["slug"]}/</guid><pubDate>{den(p["updated"])}</pubDate><description>{esc(p["desc"])}</description></item>\n' for p in x)
        open(os.path.join(ROOT, cesta), 'w', encoding='utf-8').write(o + '</channel></rss>\n')


def llms():
    """llms.txt: krátký přehled webu pro vyhledávače s umělou inteligencí."""
    o = ['# Reklo', '', '> Reklo (reklo.cz) dělá firmám reklamní videa, Reels a karusely z adresy webu nebo ze záběrů z telefonu. Každému kusu dá skóre před spuštěním a napíše, co natočit příště. Pravidla vycházejí z kampaní Vista Resortu, Taskeru a e-shopu Magu za přes 300 milionů korun a z proměřených videí. První video a karusel jsou zdarma, plány od 1 990 Kč měsíčně. Provozuje STRACTLY s.r.o., Praha.', '',
         '> Reklo turns a website address or phone footage into video ads, Reels and carousels, scores each one before launch and writes the script for the next shoot. Plans from $89 a month, the first video and carousel are free.', '']
    for lang in ('cs', 'en'):
        pages_l = [p for p in REGISTRY if p['lang'] == lang and not p['ceka']]
        for g, _, name, _ in HUB[lang]['groups']:
            x = [p for p in pages_l if p['kind'] == g]
            if x: o += [f'## {name}' + (' (English)' if lang == 'en' else ''), ''] + [f"- [{p['h1']}]({SITE}/{p['slug']}/): {p['desc']}" for p in x] + ['']
    open(os.path.join(ROOT, 'llms.txt'), 'w', encoding='utf-8').write('\n'.join(o))


RULES_LIST = [
    '<b>Příběh s posunem.</b> Člověk, problém, změna. Jako jediné ze všeho, co jsme měřili, to souviselo se zastavením i proklikem u všech tří značek. Montáž hezkých záběrů bez příběhu prohrávala.',
    '<b>Člověk, který mluví živě a z vlastní zkušenosti.</b> „U nás…“ nebo „já jsem…“ zvedalo proklik u všech tří značek. Pomáhala i živá intonace, tišší a hlasitější místa.',
    '<b>Jeden konkrétní přínos.</b> Pustili jsme stejné video s různými texty. S konkrétním přínosem mu Meta dala 73 % rozpočtu, s obecnou větou nejvýš 14 %.',
    '<b>Téma, které právě teď řeší hodně lidí.</b> Čím víc lidí se pozná v první větě, tím víc peněz má do videa smysl pustit.',
    '<b>Začátek uprostřed děje.</b> Detail (ruce, jídlo, nástroj) nebo člověk, který zrovna něco dělá. U pouhého předvádění produktu se zastavilo míň lidí.',
    '<b>Nabídka až po problému.</b> Produkt nebo cenu ukažte zhruba ve třetině videa, ne hned na začátku.',
    '<b>Málo textu v obraze.</b> Krátké titulky dole stačí. Text přes půl obrazovky zakryje to, kvůli čemu se lidé zastavili. To je zkušenost ze střihu, ne změřené číslo.',
    '<b>Skutečné prostředí a měkké světlo.</b> Příliš vyleštěné video působí jako reklama a lidé ho rychleji přejedou. Tvrdý kontrast proklik snižoval.',
    '<b>Tichý začátek.</b> V první vteřině žádná hudba naplno, nástup přijde až potom. Tohle je zkušenost ze střihu, ne změřené číslo.',
    '<b>Přiměřená délka a jasný konec.</b> Stříháme na 12 až 25 vteřin. Kratší nestihne příběh a co se nevejde, patří do další reklamy. Na konci řekněte jednou větou, co má divák udělat. I tohle je zkušenost, v našich číslech výzva na konci rozdíl neudělala.',
]
RULES = ol(RULES_LIST)

RULES_EN_LIST = [
    '<b>A story with a turn.</b> A person, a problem, a change. Of everything we measured, only this was linked to both stopping and clicking for all three brands. Montages of nice shots without a story lost.',
    '<b>A person talking, live and from their own experience.</b> Lines like "at our place" or "I did this" lifted click-through in all three brands. So did a lively voice with quieter and louder moments.',
    '<b>One concrete benefit.</b> We ran the same video with different texts. With a concrete benefit Meta gave it 73% of the budget, with a general line 14% at most.',
    '<b>A topic many people care about right now.</b> The more people recognize themselves in the first sentence, the more money it makes sense to put behind the video.',
    '<b>Open in the middle of the action.</b> A detail (hands, food, a tool) or a person who is just doing something. When a video simply demonstrated the product, fewer people stopped.',
    '<b>The offer after the problem.</b> Show the product or price about a third of the way in, not right at the start.',
    '<b>Little text on screen.</b> Short captions at the bottom are enough. A block of text covering half the screen hides what people stopped for. That is our editing experience, not a measured number.',
    '<b>A real setting and soft light.</b> Videos that look too polished read as ads and get scrolled past faster. Hard contrast lowered click-through.',
    '<b>A quiet start.</b> No full-volume music in the first second, build up after that. This comes from editing experience, not from a measured number.',
    '<b>A sensible length and a clear ending.</b> We cut ads to 12 to 25 seconds. Shorter ones have no room for a story, and what doesn’t fit goes into the next ad. End with one line telling viewers what to do, even though it made no measurable difference in our ads. This is experience too, we have not measured an exact limit.',
]
RULES_EN = ol(RULES_EN_LIST)


def vyber(lang, *ids, odkaz=True):
    """Jen ta pravidla z kampaní, která patří k tématu stránky. Všech deset je na jediném místě, ve studii, ať se stejný text po webu neopakuje."""
    x = (RULES_LIST if lang == 'cs' else RULES_EN_LIST)
    return ul([x[i] for i in ids]) + ('' if not odkaz else '<p>Všech deset pravidel i s tím, odkud jsou, najdete ve studii o tom, <a href="/co-prodava-ve-video-reklamach/">co prodává ve video reklamách</a>.</p>' if lang == 'cs' else
                                      '<p>All ten rules, and where they come from, are in our study of <a href="/en/what-sells-in-video-ads/">what sells in video ads</a>.</p>')

# What keeps people watching a short video. Not the rules for ads: see the guide on filming reels, which also says where the numbers come from.
REEL_RULES = ol([
    '<b>Je na co čekat.</b> Tohle rozhoduje nejvíc. Povede se to? Co je uvnitř? Jak to bude vypadat? Odpověď přijde až na konci. Když jdou záběry prohodit a nic se nestane, je to sestřih a ten lidé přejedou.',
    '<b>Víte, kdo to pošle komu.</b> Reels se šíří tím, že ho lidé posílají. Vyberte jednoho konkrétního člověka: „Tip pro ty, kteří plešatí“, „Pokud často jezdíte na rezervu“.',
    '<b>Nejsilnější obraz a jedna krátká věta.</b> Otázka, něco rozbitého nebo špinavého, začátek děje, nebo místo, u kterého se člověk zastaví. K tomu titulek do sedmi slov a zvuk, který hraje hned naplno. Ne pozdrav ani logo.',
    '<b>Hlas, když má co vyprávět.</b> Vy mluvíte a ruce, postup a detaily běží přes to. Když nemluvíte, nechte mluvit obraz: titulek a nejvýš tři krátké popisky.',
    '<b>Neprodáváte.</b> Žádné „objednejte“, žádná sleva, žádné logo na konci. Cenu řekněte, jen když se na ni lidé opravdu ptají. Službu ukažte nejvýš jako řešení.',
    '<b>Konec hned po pointě.</b> Žádné loučení. Video skončí odpovědí nebo hotovým výsledkem.',
])
REEL_RULES_EN = ol([
    '<b>There is something to wait for.</b> This matters most. Will it work? What is inside? How will it look? The answer comes at the end. If you can swap the shots and nothing happens, it is a montage, and people scroll past those.',
    '<b>You can picture who would send it, and to whom.</b> Reels spread because people send them. Pick one kind of person: "A tip for men who are losing hair", "If you often drive on an empty tank".',
    '<b>Your strongest picture and one short line.</b> A question, something broken or dirty, the start of the action, or a place that makes people stop. Add a title of up to seven words and sound that plays at full volume right away. Not a greeting or a logo.',
    '<b>A voice, when it has something to tell.</b> You talk while hands, steps and details run over it. If you do not talk, let the picture do it: a title and three short labels at most.',
    '<b>You are not selling.</b> No "order now", no discount and no logo at the end. Say a price only when people really ask about it. Show your service as the solution at most.',
    '<b>It ends right after the point.</b> No goodbyes. The video stops on the answer or the finished result.',
])
