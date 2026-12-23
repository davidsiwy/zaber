"""Generates the SEO pages of reklo.cz (obory, návody, data). Run: python3 tools/pages.py"""
import json, os, html, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
SITE = 'https://reklo.cz'
APP = 'https://app.reklo.cz'
import datetime as _dt
TODAY_FIXED = '2026-12-10'          # date of the launch content
NOW = os.environ.get('REKLO_DATE') or _dt.datetime.now(_dt.timezone(_dt.timedelta(hours=1))).date().isoformat()  # build date, Prague (winter time is enough for a daily job)
TODAY = TODAY_FIXED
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
    'tasker-recenze': ('Tasker: customer review, before and after', 'A customer tells what changed and before and after shots prove it.'),
    'tasker-detaily': ('Tasker: 15 seconds of cleaning details', 'Close-ups of the work at a fast pace, no voice.'),
    'magu-julie': ('Magu: the product in hand', 'The Magu online store gets over 10,000 orders a month from ads. A person holds the product and talks about it.'),
    'magu-nikola': ('Magu: an evening without alcohol', 'A situation viewers know, with the product as the answer.'),
    'magu-tereza': ('Magu: pre-Christmas campaign', 'A seasonal offer told through a person, not a discount.'),
    'vecirek': ('Vista Resort: a party in the forest', 'Company party leads. Sells the experience and the place.'),
    'restaurace': ('Vista Resort: the restaurant just for your team', 'Company party leads. Sells privacy.'),
    'novorocni': ('Vista Resort: New Year parties', 'A specific occasion and open dates in January.'),
    'nabor': ('Vista Resort: hiring a hotel manager', 'A hiring ad that speaks to one specific person.'),
    'en-couples': ('Vista Resort: a gift for two', 'A spa day and a night in the forest, sold through the person who gets it.'),
    'en-me-time': ('Vista Resort: time for yourself', 'Aimed at one kind of person: someone who never takes a day off.'),
    'en-dinner': ('Vista Resort: dinner in the forest', 'Restaurant gift voucher. Food close up, then the place.'),
    'en-sport': ('Vista Resort: for the athlete', 'The same voucher pitched to people who play tennis and train.'),
    'en-value': ('Vista Resort: one voucher, their choice', 'Shows everything the voucher covers in 14 seconds.'),
}
L = {
    'cs': dict(hub='navody', hubName='Návody', videos='Ukázky z našich kampaní', vidIntro='Skutečné reklamy firem naší skupiny, natočené telefonem. Pusťte si je se zvukem.',
               trial='Udělat video zdarma', score='Ohodnotit reklamu, kterou už mám', webPh='www.vasefirma.cz', webL='Adresa vašeho webu', webQ='', webN='Stačí adresa webu, fotky si z něj vezmeme. Vlastní záběry přidáte v dalším kroku. Bez karty a bez vodoznaku.', scoreOnly='Ohodnotit reklamu zdarma', scoreNote='Stačí e-mail, bez karty.',
               boxH='Vyzkoušejte to na svých záběrech', boxP='Nahrajte pár záběrů z telefonu a za pár minut máte první reklamu zdarma, se skóre a scénářem, co natočit příště. Reklo stříhá podle toho, co nám v kampaních za přes 300 milionů korun skutečně prodávalo.',
               faq='Časté otázky', related='Mohlo by vás zajímat', updated='Reklo, aktualizováno', login='Přihlásit', free='Video zdarma', pricing='Ceník', terms='Obchodní podmínky', privacy='Ochrana osobních údajů',
               termsUrl='/podminky.html', privacyUrl='/ochrana-udaju.html', home='/', footer='Službu provozuje STRACTLY s.r.o., IČO 08314641, Nad Hliníkem 1202/2, 150 00 Praha 5.', crumbs='Drobečková navigace',
               locale='cs_CZ', switch=('/en/guides/', 'English', 'en'), q=''),
    'en': dict(hub='en/guides', hubName='Guides', videos='Examples from our campaigns', vidIntro='Real ads from our own companies: Vista Resort, the Tasker app and the Magu online store.',
               trial='Make my free video', score='Score an ad I already have', webPh='www.yourcompany.com', webL='Your website address', webQ='<input type="hidden" name="lang" value="en">', webN='Your website is enough, we take the photos from it. Add your own clips in the next step. No card, no watermark.', scoreOnly='Score my ad for free', scoreNote='Just an e-mail, no card.',
               boxH='Try it on your own footage', boxP='Upload a few clips from your phone and within minutes you get your first ad for free, with a score and a script for your next shoot. Reklo edits by what actually sold in our own campaigns, more than $13 million of ad spend.',
               faq='Frequently asked questions', related='You might also like', updated='Reklo, updated', login='Sign in', free='Free video', pricing='Pricing', terms='Terms of service', privacy='Privacy policy',
               termsUrl='/en/terms.html', privacyUrl='/en/privacy.html', home='/en/', footer='Reklo is run by STRACTLY s.r.o., company ID 08314641, Nad Hliníkem 1202/2, 150 00 Prague 5, Czech Republic.', crumbs='Breadcrumb',
               locale='en_US', switch=('/navody/', 'Čeština', 'cs'), q='?lang=en'),
}

# Every page in the hub, in the order the hub lists them. Filled by the content modules.
REGISTRY = []


def esc(s):
    return html.escape(s, quote=True)


def video_block(keys, lang='cs'):
    t = L[lang]
    if not keys:
        return '', []
    figs, ld = [], []
    if lang == 'en':
        out = []
        for k in keys:
            e = EN_SWAP.get(k, k)
            if e in out: e = next(x for x in EN_ORDER if x not in out)
            out.append(e)
        keys = out
    for k in keys:
        mp4, jpg, name, desc = VIDEOS[k]
        if lang == 'en': name, desc = VIDEOS_EN[k]
        figs.append(f'<figure class="vid"><video src="/media/{mp4}" poster="/media/{jpg}" controls muted playsinline preload="none" aria-label="{esc(name)}"></video><figcaption><b>{esc(name)}</b>{esc(desc)}</figcaption></figure>')
        ld.append({"@context": "https://schema.org", "@type": "VideoObject", "name": name, "description": desc,
                   "thumbnailUrl": f"{SITE}/media/{jpg}", "contentUrl": f"{SITE}/media/{mp4}", "uploadDate": "2026-12-07"})
    return f'<h2>{esc(t["videos"])}</h2><p>{esc(t["vidIntro"])}</p><div class="vids">{"".join(figs)}</div>', ld


def page(slug, title, desc, h1, lead, body, faq, videos=(), cta='trial', kind='navod', label=None, updated=None, lang='cs', alt=None, publish=None):
    """publish='YYYY-MM-DD': the page stays out of the site until that day (the daily GitHub job builds it then)."""
    if publish and publish > NOW:
        return None
    updated = updated or publish or TODAY_FIXED
    t = L[lang]
    if lang == 'en' and not slug.startswith('en/'): slug = 'en/' + slug
    url = f'{SITE}/{slug}/'
    REGISTRY.append({'slug': slug, 'h1': h1, 'kind': kind, 'label': label or h1, 'desc': desc, 'lang': lang, 'alt': alt, 'updated': updated})
    vids_html, vids_ld = video_block(list(videos), lang)
    if '<!--videa-->' in body:
        body = body.replace('<!--videa-->', vids_html)
        vids_html = ''
    words = len(re.sub(r'<[^>]+>', ' ', body).split())
    article = {"@context": "https://schema.org", "@type": "Article", "headline": h1, "description": desc,
               "inLanguage": lang, "mainEntityOfPage": url, "datePublished": "2026-12-08", "dateModified": updated,
               "wordCount": words, "image": f"{SITE}/media/og.png",
               "author": {"@type": "Organization", "name": "Reklo", "url": SITE + '/'},
               "publisher": {"@type": "Organization", "name": "Reklo", "url": SITE + '/', "logo": {"@type": "ImageObject", "url": f"{SITE}/media/icon.png"}}}
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Reklo", "item": SITE + t['home']},
        {"@type": "ListItem", "position": 2, "name": t['hubName'], "item": f"{SITE}/{t['hub']}/"},
        {"@type": "ListItem", "position": 3, "name": h1, "item": url}]}
    lds = [article, faq_ld, crumbs] + vids_ld
    if cta == 'score':
        cta_html = f'<a class="btn" href="{APP}/hodnoceni{t["q"]}">{t["scoreOnly"]}</a><span>{t["scoreNote"]}</span>'
    else:
        # The address goes straight to the app, which reads the website and makes the first video from it.
        cta_html = (f'<form class="webf" action="{APP}/prihlaseni" method="get"><input type="text" name="web" inputmode="url" autocomplete="url" autocapitalize="none" spellcheck="false" maxlength="200" placeholder="{t["webPh"]}" aria-label="{t["webL"]}">'
                    f'<input type="hidden" name="utm_source" value="navod"><input type="hidden" name="utm_campaign" value="{esc(slug.split("/")[-1])}">{t["webQ"]}<button class="btn" type="submit">{t["trial"]}</button></form>'
                    f'<p class="webn">{t["webN"]} <a href="{APP}/hodnoceni{t["q"]}">{t["score"]}</a></p>')
    faq_html = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faq)
    doc = f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<!--hreflang-->
<meta property="og:type" content="article">
<meta property="og:locale" content="{t['locale']}">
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
<script src="/t.js?v=2" defer></script>
<style>{CSS}</style>
{''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)}
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<linearGradient id="zcu" x1="0" y1="0" x2="750" y2="750" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#04241C"/><stop offset=".28" stop-color="#137A60"/><stop offset=".44" stop-color="#3FB592"/><stop offset=".5" stop-color="#7FD6BB"/><stop offset=".62" stop-color="#137A60"/><stop offset="1" stop-color="#04241C"/></linearGradient>
<radialGradient id="zdm" cx=".36" cy=".3" r=".8"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".4" stop-color="#DCE8F5"/><stop offset=".72" stop-color="#A9BED3"/><stop offset=".88" stop-color="#EEE6FF"/><stop offset="1" stop-color="#C9D9E9"/></radialGradient>
</defs><symbol id="zlogo" viewBox="0 0 3218 750"><path d="M0 0h210v56h-154v154h-56zM750 0h-210v56h154v154h56zM0 750h210v-56h-154v-154h-56zM750 750h-210v-56h154v-154h56z" fill="url(#zcu)"/><circle cx="375.0" cy="375.0" r="128" fill="url(#zdm)"/><polygon points="375.0,375.0 375.0,247.0 465.5,284.5" fill="#fff" fill-opacity="0.0"/><polygon points="375.0,375.0 465.5,284.5 503.0,375.0" fill="#E6F4FF" fill-opacity="0.55"/><polygon points="375.0,375.0 503.0,375.0 465.5,465.5" fill="#fff" fill-opacity="0.15"/><polygon points="375.0,375.0 465.5,465.5 375.0,503.0" fill="#F1E9FF" fill-opacity="0.6"/><polygon points="375.0,375.0 375.0,503.0 284.5,465.5" fill="#fff" fill-opacity="0.05"/><polygon points="375.0,375.0 284.5,465.5 247.0,375.0" fill="#E3FBF6" fill-opacity="0.4"/><polygon points="375.0,375.0 247.0,375.0 284.5,284.5" fill="#fff" fill-opacity="0.2"/><polygon points="375.0,375.0 284.5,284.5 375.0,247.0" fill="#EAF2FF" fill-opacity="0.65"/><circle cx="375.0" cy="375.0" r="125" fill="none" stroke="#7E93A8" stroke-opacity=".55" stroke-width="6"/><g transform="translate(1015 740)" fill="currentColor"><path d="M73.333740234375 0.0V-510.0H172.332275390625V-383.3331298828125H176.6656494140625V0.0ZM176.6656494140625 -266.0 163.6656494140625 -387.0Q181.6656494140625 -452.0 225.99908447265625 -486.0Q270.33251953125 -520.0 330.66583251953125 -520.0Q353.66595458984375 -520.0 362.66595458984375 -516.0V-418.00128173828125Q357.66595458984375 -420.00128173828125 348.66595458984375 -420.50128173828125Q339.66595458984375 -421.00128173828125 326.66595458984375 -421.00128173828125Q251.99920654296875 -421.00128173828125 214.33242797851562 -382.16754150390625Q176.6656494140625 -343.33380126953125 176.6656494140625 -266.0ZM649.6664428710938 10.0Q572.6666870117188 10.0 514.33349609375 -24.16668701171875Q456.00030517578125 -58.3333740234375 423.1670227050781 -118.3333740234375Q390.333740234375 -178.3333740234375 390.333740234375 -256.3333740234375Q390.333740234375 -334.66668701171875 422.83367919921875 -394.16668701171875Q455.3336181640625 -453.66668701171875 514.0001831054688 -486.8333435058594Q572.666748046875 -520.0 649.333251953125 -520.0Q722.999755859375 -520.0 777.3329772949219 -488.66668701171875Q831.6661987304688 -457.3333740234375 861.3327941894531 -401.00006103515625Q890.9993896484375 -344.666748046875 890.9993896484375 -268.33343505859375Q890.9993896484375 -256.33355712890625 890.3327331542969 -245.83364868164062Q889.6660766601562 -235.333740234375 887.6660766601562 -224.00042724609375H459.66650390625V-301.66644287109375H814.6675415039062L788.6675415039062 -270.9993896484375Q788.6675415039062 -353.0 751.833984375 -395.833740234375Q715.0004272460938 -438.66748046875 648.6666259765625 -438.66748046875Q578.3329467773438 -438.66748046875 536.4993286132812 -390.3338928222656Q494.66571044921875 -342.00030517578125 494.66571044921875 -256.0001220703125Q494.66571044921875 -169.33319091796875 536.4993286132812 -120.33285522460938Q578.3329467773438 -71.33251953125 651.9998779296875 -71.33251953125Q696.6668090820312 -71.33251953125 730.0003662109375 -89.66604614257812Q763.3339233398438 -107.99957275390625 779.0006713867188 -143.66650390625H876.666015625Q851.666015625 -72.333251953125 792.4993896484375 -31.1666259765625Q733.332763671875 10.0 649.6664428710938 10.0ZM971.333740234375 0.0V-733.333740234375H1074.6656494140625V0.0ZM1302.3338623046875 0.0 1050.9993286132812 -265.0 1294.0004272460938 -510.0H1424.9991455078125L1148.664794921875 -242.0L1154.3314208984375 -289.0L1434.9991455078125 0.0ZM1491.333740234375 0.0V-720.0H1594.6656494140625V0.0ZM1937.3331298828125 10.0Q1859.3333129882812 10.0 1800.1667785644531 -24.500030517578125Q1741.000244140625 -59.00006103515625 1708.1669921875 -119.50006103515625Q1675.333740234375 -180.00006103515625 1675.333740234375 -257.0Q1675.333740234375 -334.6666259765625 1708.5003356933594 -393.6666259765625Q1741.6669311523438 -452.6666259765625 1800.5001220703125 -486.33331298828125Q1859.3333129882812 -520.0 1937.3331298828125 -520.0Q2016.3329467773438 -520.0 2075.1661376953125 -486.33331298828125Q2133.9993286132812 -452.6666259765625 2166.6659240722656 -393.6666259765625Q2199.33251953125 -334.6666259765625 2199.33251953125 -257.0Q2199.33251953125 -180.00006103515625 2166.499267578125 -119.50006103515625Q2133.666015625 -59.00006103515625 2074.8328247070312 -24.500030517578125Q2015.9996337890625 10.0 1937.3331298828125 10.0ZM1937.3331298828125 -74.6656494140625Q1983.6668090820312 -74.6656494140625 2018.5003356933594 -97.66580200195312Q2053.3338623046875 -120.66595458984375 2073.0006103515625 -161.83285522460938Q2092.6673583984375 -202.999755859375 2092.6673583984375 -258.0Q2092.6673583984375 -339.66705322265625 2049.50048828125 -387.5007019042969Q2006.3336181640625 -435.3343505859375 1937.3331298828125 -435.3343505859375Q1868.9993286132812 -435.3343505859375 1825.4991149902344 -387.33404541015625Q1781.9989013671875 -339.333740234375 1781.9989013671875 -258.0Q1781.9989013671875 -202.999755859375 1801.6656494140625 -161.83285522460938Q1821.3323974609375 -120.66595458984375 1856.499267578125 -97.66580200195312Q1891.6661376953125 -74.6656494140625 1937.3331298828125 -74.6656494140625Z"/></g></symbol></svg>
<header class="top"><div class="in"><a class="logo" href="{t['home']}" aria-label="Reklo"><svg viewBox="0 0 3218 750" aria-hidden="true"><use href="#zlogo"/></svg></a><a class="login" href="/{t['hub']}/">{t['hubName']}</a><a class="login" href="{APP}/{t['q']}">{t['login']}</a><a class="btn btn-s" href="{SITE}{t['home']}#top">{t['free']}</a></div></header>
<main>
<article class="in">
<nav class="crumbs" aria-label="{t['crumbs']}"><a href="{t['home']}">Reklo</a> <span aria-hidden="true">/</span> <a href="/{t['hub']}/">{t['hubName']}</a> <span aria-hidden="true">/</span> <span>{esc(h1)}</span></nav>
<h1>{esc(h1)}</h1>
<p class="meta">{t['updated']} {f"{int(updated[8:])}. {int(updated[5:7])}. {updated[:4]}" if lang == 'cs' else f"{['January','February','March','April','May','June','July','August','September','October','November','December'][int(updated[5:7])-1]} {int(updated[8:])}, {updated[:4]}"}</p>
<p class="lead">{lead}</p>
<div class="cta">{cta_html}</div>
{body}
{vids_html}
<section class="box">
<h2>{t['boxH']}</h2>
<p>{t['boxP']}</p>
<div class="cta">{cta_html}</div>
</section>
<section class="faq">
<h2>{t['faq']}</h2>
{faq_html}
</section>
<!--related-->
</article>
</main>
<footer class="foot"><div class="in"><a href="{t['home']}">reklo.cz</a><a href="/{t['hub']}/">{t['hubName']}</a><a href="{t['home']}#cenik">{t['pricing']}</a><a href="{t['termsUrl']}">{t['terms']}</a><a href="{t['privacyUrl']}">{t['privacy']}</a><!--switch--><p>{t['footer']}</p></div></footer>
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


HUB = {
    'cs': dict(groups=[('obor', 'Reklamní videa podle oboru'), ('navod', 'Návody'), ('data', 'Data a ceny')],
               title='Návody: reklamní videa a reklama na sociálních sítích | Reklo', h1='Návody na reklamní videa',
               desc='Návody, jak natočit a sestříhat reklamní video, které prodává, a kolik stojí reklama na Facebooku a Instagramu. Postavené na kampaních za přes 300 milionů korun.',
               lead='Co natočit, jak to sestříhat a kolik to stojí. Všechno vychází z kampaní Vista Resortu, Taskeru a e-shopu Magu, do kterých šlo přes 300 milionů korun.'),
    'en': dict(groups=[('obor', 'Video ads by industry'), ('navod', 'Guides'), ('data', 'Data and costs')],
               title='Guides: video ads and social media advertising | Reklo', h1='Guides to video ads that sell',
               desc='How to film and edit a video ad that sells, and what Facebook and Instagram ads cost. Built on more than $13 million in real ad spend.',
               lead='What to film, how to edit it and what it costs. Everything comes from the campaigns of Vista Resort, Tasker and the Magu online store, which have taken more than $13 million in ad spend.'),
}


def finish():
    """Related links, hreflang, language switch, the hub page per language and the sitemap."""
    by_slug = {p['slug']: p for p in REGISTRY}
    pairs = {}
    for p in REGISTRY:
        if p.get('alt') and p['alt'] in by_slug:
            pairs[p['slug']] = p['alt']; pairs[p['alt']] = p['slug']
    urls = [('', TODAY_FIXED), ('en/', TODAY_FIXED)]
    for lang in ('cs', 'en'):
        t, h = L[lang], HUB[lang]
        pages_l = [p for p in REGISTRY if p['lang'] == lang]
        if not pages_l: continue
        by = {g: [p for p in pages_l if p['kind'] == g] for g, _ in h['groups']}
        for p in pages_l:
            f = os.path.join(ROOT, p['slug'], 'index.html')
            s = open(f).read()
            same = [x for x in by[p['kind']] if x['slug'] != p['slug']]
            other = [x for x in pages_l if x['kind'] != p['kind']][:6]
            items = ''.join(f'<li><a href="/{x["slug"]}/">{esc(x["label"])}</a></li>' for x in same + other)
            s = s.replace('<!--related-->', f'<section class="more"><h2>{t["related"]}</h2><ul>{items}</ul></section>')
            other_lang = pairs.get(p['slug'])
            if other_lang:
                cs_url, en_url = (p['slug'], other_lang) if lang == 'cs' else (other_lang, p['slug'])
                s = s.replace('<!--hreflang-->', f'<link rel="alternate" hreflang="cs" href="{SITE}/{cs_url}/">\n<link rel="alternate" hreflang="en" href="{SITE}/{en_url}/">\n<link rel="alternate" hreflang="x-default" href="{SITE}/{en_url}/">')
                s = s.replace('<!--switch-->', f'<a href="/{other_lang}/" hreflang="{t["switch"][2]}" lang="{t["switch"][2]}">{t["switch"][1]}</a>')
            else:
                s = s.replace('<!--hreflang-->', '').replace('<!--switch-->', f'<a href="{t["switch"][0]}" hreflang="{t["switch"][2]}" lang="{t["switch"][2]}">{t["switch"][1]}</a>')
            open(f, 'w').write(s)
            urls.append((p['slug'] + '/', p['updated']))
        secs = ''
        for g, name in h['groups']:
            if not by[g]: continue
            cards = ''.join(f'<li><a href="/{x["slug"]}/"><b>{esc(x["h1"])}</b><span>{esc(x["desc"])}</span></a></li>' for x in by[g])
            secs += f'<h2>{name}</h2><ul class="hub">{cards}</ul>'
        hub_url = f"{SITE}/{t['hub']}/"
        hub_ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": h['h1'], "url": hub_url, "inLanguage": lang,
                  "hasPart": [{"@type": "Article", "headline": x['h1'], "url": f"{SITE}/{x['slug']}/"} for x in pages_l]}
        doc = open(os.path.join(ROOT, pages_l[0]['slug'], 'index.html')).read()
        head_end = doc.index('</head>')
        head = doc[:head_end]
        head = re.sub(r'<title>.*?</title>', f"<title>{esc(h['title'])}</title>", head)
        head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(h["desc"])}">', head)
        head = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{hub_url}">', head)
        head = re.sub(r'<link rel="alternate" hreflang=[^>]*>\n?', '', head)
        head = head.replace(f'<link rel="canonical" href="{hub_url}">', f'<link rel="canonical" href="{hub_url}">\n<link rel="alternate" hreflang="cs" href="{SITE}/navody/">\n<link rel="alternate" hreflang="en" href="{SITE}/en/guides/">\n<link rel="alternate" hreflang="x-default" href="{SITE}/en/guides/">')
        head = re.sub(r'<meta property="og:(title|description|url)" content="[^"]*">\n', '', head)
        head = re.sub(r'<meta property="article:modified_time" content="[^"]*">\n', '', head)
        head = re.sub(r'<script type="application/ld\+json">.*?</script>', '', head, flags=re.S)
        head += f'<script type="application/ld+json">{json.dumps(hub_ld, ensure_ascii=False)}</script>\n'
        body = doc[head_end:]
        body = re.sub(r'<article class="in">.*</article>', f'<article class="in"><nav class="crumbs" aria-label="{t["crumbs"]}"><a href="{t["home"]}">Reklo</a> <span aria-hidden="true">/</span> <span>{t["hubName"]}</span></nav><h1>{esc(h["h1"])}</h1><p class="lead">{esc(h["lead"])}</p>{secs}</article>', body, flags=re.S)
        body = re.sub(r'<a href="/[^"]*" hreflang="(cs|en)" lang="\1">[^<]*</a>', f'<a href="/{L["en" if lang == "cs" else "cs"]["hub"]}/" hreflang="{t["switch"][2]}" lang="{t["switch"][2]}">{t["switch"][1]}</a>', body)
        os.makedirs(os.path.join(ROOT, t['hub']), exist_ok=True)
        open(os.path.join(ROOT, t['hub'], 'index.html'), 'w').write(head + body)
        urls.append((t['hub'] + '/', max(p['updated'] for p in pages_l)))
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sm += ''.join(f'<url><loc>{SITE}/{u}</loc><lastmod>{d}</lastmod></url>\n' for u, d in urls) + '</urlset>\n'
    open(os.path.join(ROOT, 'sitemap.xml'), 'w').write(sm)
    return [SITE + '/' + u for u, _ in urls]


RULES_LIST = [
    '<b>Příběh s posunem.</b> Člověk, problém, změna. Ze všeho, co jsme měřili, to nejvíc rozhodovalo o tom, jestli se divák zastaví a klikne. Montáž hezkých záběrů bez příběhu prohrávala.',
    '<b>Člověk, který mluví živě a z vlastní zkušenosti.</b> „U nás…“ nebo „já jsem…“ zvedalo proklik u všech tří značek. Pomáhala i živá intonace, tišší a hlasitější místa.',
    '<b>Jeden konkrétní přínos.</b> Obecná věta o kvalitě ani řečnická otázka nefungovaly. Platí to i pro text nad videem: stejné video dostalo s konkrétním přínosem 73 % rozpočtu, s obecnou větou 14 %.',
    '<b>Téma, které právě teď řeší hodně lidí.</b> Čím víc lidí se pozná v první větě, tím víc peněz má do videa smysl pustit.',
    '<b>První vteřina v pohybu.</b> Začněte detailem (ruce, jídlo, nástroj) nebo člověkem uprostřed děje. Pouhé předvádění produktu zastavení snižovalo.',
    '<b>Nabídka až po problému.</b> Produkt nebo cenu ukažte zhruba ve třetině videa, ne hned na začátku.',
    '<b>Málo textu v obraze.</b> Krátké titulky dole stačí. Velké texty přes půl obrazovky, které visí dlouho, nákup prodražovaly.',
    '<b>Skutečné prostředí a měkké světlo.</b> Příliš vyleštěné video působí jako reklama a lidé ho rychleji odscrollují. Tvrdý kontrast proklik snižoval.',
    '<b>Tichý začátek.</b> Žádný hlasitý zvuk ani hudba naplno v první vteřině. Nástup přijde až potom.',
    '<b>Správná délka a jasný konec.</b> Reklama 12 až 25 vteřin a na konci jedna věta, co má divák udělat.',
]
RULES = ol(RULES_LIST)

RULES_EN_LIST = [
    '<b>A story with a turn.</b> A person, a problem, a change. Of everything we measured, this decided most often whether people stopped and clicked. Montages of nice shots without a story lost.',
    '<b>A person talking, live and from their own experience.</b> Lines like "at our place" or "I did this" lifted click-through in all three brands. So did a lively voice with quieter and louder moments.',
    '<b>One concrete benefit.</b> Neither a general line about quality nor a rhetorical question worked. The same goes for the text above the video: with a concrete benefit the same video got 73% of the budget, with a general line 14%.',
    '<b>A topic many people care about right now.</b> The more people recognise themselves in the first sentence, the more money it makes sense to put behind the video.',
    '<b>The first second in motion.</b> Open with a detail (hands, food, a tool) or a person in the middle of doing something. Simply presenting the product made fewer people stop.',
    '<b>The offer after the problem.</b> Show the product or price about a third of the way in, not right at the start.',
    '<b>Little text on screen.</b> Short captions at the bottom are enough. Big blocks of text covering half the screen for a long time made purchases more expensive.',
    '<b>A real setting and soft light.</b> Videos that look too polished read as ads and get scrolled past faster. Hard contrast lowered click-through.',
    '<b>A quiet start.</b> No loud sound or full-volume music in the first second. Build up after that.',
    '<b>The right length and a clear ending.</b> Ads 12 to 25 seconds, ending with one line telling viewers what to do.',
]
RULES_EN = ol(RULES_EN_LIST)

# What keeps people watching a short video. Not the rules for ads: see the guide on filming reels, which also says where the numbers come from.
REEL_RULES = ol([
    '<b>Je na co čekat.</b> Tohle rozhoduje nejvíc. Povede se to? Co je uvnitř? Jak to bude vypadat? Odpověď přijde až na konci. Když jdou záběry prohodit a nic se nestane, je to sestřih a ten lidé přejedou.',
    '<b>Víte, kdo to pošle komu.</b> Reels se šíří tím, že ho lidé posílají. Vyberte jednoho konkrétního člověka: „Tip pro ty, kteří plešatí“, „Pokud často jezdíte na rezervu“.',
    '<b>Nejsilnější obraz a jedna krátká věta.</b> Otázka, něco rozbitého nebo špinavého, začátek děje, nebo místo, u kterého se člověk zastaví. K tomu titulek do sedmi slov a zvuk, který hraje hned naplno. Ne pozdrav ani logo.',
    '<b>Hlas, když má co vyprávět.</b> Vy mluvíte a ruce, postup a detaily běží přes to. Když nemluvíte, nechte mluvit obraz: titulek a nejvýš tři krátké popisky.',
    '<b>Neprodáváte.</b> Žádná cena, žádné „objednejte“, žádné logo na konci. Službu ukažte nejvýš jako řešení.',
    '<b>Konec hned po pointě.</b> Žádné loučení. Video skončí odpovědí nebo hotovým výsledkem.',
])
REEL_RULES_EN = ol([
    '<b>There is something to wait for.</b> This matters most. Will it work? What is inside? How will it look? The answer comes at the end. If you can swap the shots and nothing happens, it is a montage, and people scroll past those.',
    '<b>You know who will send it to whom.</b> Reels spread because people send them. Pick one kind of person: "A tip for men who are losing hair", "If you often drive on an empty tank".',
    '<b>Your strongest picture and one short line.</b> A question, something broken or dirty, the start of the action, or a place that makes people stop. Add a title of up to seven words and sound that plays at full volume right away. Not a greeting or a logo.',
    '<b>A voice, when it has something to tell.</b> You talk while hands, steps and details run over it. If you do not talk, let the picture do it: a title and three short labels at most.',
    '<b>You are not selling.</b> No price, no "order now", no logo at the end. Show your service as the solution at most.',
    '<b>It ends right after the point.</b> No goodbyes. The video stops on the answer or the finished result.',
])
