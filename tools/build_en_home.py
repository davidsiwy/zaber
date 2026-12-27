"""Builds /en/index.html from the Czech homepage. Run: python3 tools/build_en_home.py"""
import os, re, sys, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from home_en import T, A
import z_webu, pata, tyden
def stah(t):
    """Texts are written out in full in home_en.py; people read "don’t", not "do not"."""
    t = t.replace("'", '’')
    for a, b in (('do not', 'don’t'), ('does not', 'doesn’t'), ('did not', 'didn’t'), ('cannot', 'can’t'), ('is not', 'isn’t'), ('are not', 'aren’t'), ('there is no', 'there’s no'), ('there is nothing', 'there’s nothing'), ('that is', 'that’s'), ('i am', 'I’m'), ('you are done', 'you’re done'), ('we will call', 'we’ll call')):
        t = re.sub(r'\b' + a + r'\b', lambda m: b[0].upper() + b[1:] if m.group(0)[0].isupper() else b, t, flags=re.I)
    return re.sub(r'\b([Ii])t is (?!based|not\b)(?=\w)', lambda m: m.group(1) + 't’s ', t)
T = {k.replace('\u00a0', ' '): stah(v) for k, v in T.items()}

s = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
s = re.sub(r'\n<link rel="alternate" hreflang=[^>]*>', '', s)

def must(a, b):
    global s
    assert a in s, a[:90]
    s = s.replace(a, b)

# Caption demo, rewritten as a whole unit first.
must('<span>jen</span><span>ne</span><span>na</span><span>sebe?</span>', '<span>except</span><span>for</span><span>them</span><span>selves?</span>')

# Scripts and JSON-LD are handled separately: protect them.
blocks = []
def keep(m):
    blocks.append(m.group(0)); return f'\x00{len(blocks)-1}\x00'
s = re.sub(r'(?is)<(script|style)\b.*?</\1>', keep, s)

# The week in the app and what was made from a website address have their own English pieces, not a translation.
s = tyden.apply(s, 'en', lambda b: (blocks.append(b), f'\x00{len(blocks) - 1}\x00')[1])
s = z_webu.apply(s, 'en', lambda b: (blocks.append(b), f'\x00{len(blocks) - 1}\x00')[1])
s = pata.apply(s, 'en', lambda b: (blocks.append(b), f'\x00{len(blocks) - 1}\x00')[1])

missing = []
def node(m):
    raw = m.group(1); t = raw.strip().replace('\u00a0', ' ')
    if t in T:
        lead = raw[:len(raw) - len(raw.lstrip())]; trail = raw[len(raw.rstrip()):]
        return '>' + lead + T[t] + trail + '<'
    if re.search(r'[ěščřžýáíéůúňťďĚŠČŘŽÝÁÍÉŮÚ]', t): missing.append(t)
    return m.group(0)
s = re.sub(r'>([^<>\x00]+)<', node, s)
for cs, en in A.items():
    s = s.replace(f'"{cs}"', f'"{en}"')

s = re.sub(r'\x00(\d+)\x00', lambda m: blocks[int(m.group(1))], s)

# Head, links, assets
s = s.replace('<html lang="cs">', '<html lang="en">')
for a, b in (('Napište adresu webu a Reklo z ní udělá reklamy, Reels, karusely i popisky na celý měsíc. První video a karusel zdarma, bez karty. Od 1 990 Kč měsíčně.', 'Enter your website and Reklo turns it into ads, Reels, carousels and captions for a whole month. First video and carousel free, no card. From $89 a month.'),
             ('Reklamy, které prodávají. A posty na celý měsíc. | Reklo', 'Ads that sell. And posts for the whole month. | Reklo')):
    assert s.count(f'content="{a}"'), a[:40]; s = s.replace(f'content="{a}"', f'content="{b}"')
must('<link rel="canonical" href="https://reklo.cz/">', '<link rel="canonical" href="https://reklo.cz/en/">\n<link rel="alternate" hreflang="cs" href="https://reklo.cz/">\n<link rel="alternate" hreflang="en" href="https://reklo.cz/en/">\n<link rel="alternate" hreflang="x-default" href="https://reklo.cz/en/">')
s = s.replace('content="cs_CZ"', 'content="en_US"').replace('content="https://reklo.cz/"', 'content="https://reklo.cz/en/"')
s = re.sub(r'(href|src|data-src|data-lz|data-day-src|data-poster|poster)="(media|fonts)/', r'\1="/\2/', s)
s = s.replace('href="podminky.html"', 'href="/en/terms.html"').replace('href="ochrana-udaju.html"', 'href="/en/privacy.html"')
s = s.replace('href="/navody/"', 'href="/en/guides/"')
LINKS = {'/reklamni-videa-pro-restaurace/': '/en/video-ads-for-restaurants/', '/reklamni-videa-pro-salony/': '/en/video-ads-for-salons/',
         '/reklamni-videa-pro-e-shopy/': '/en/video-ads-for-ecommerce/', '/reklamni-videa-pro-remeslniky/': '/en/video-ads-for-home-services/',
         '/reklamni-videa-pro-hotely/': '/en/video-ads-for-hotels/', '/fitness-na-instagramu/': '/en/gym-marketing-ideas/',
         '/jak-udelat-reklamu-na-facebooku/': '/en/how-to-make-a-facebook-ad/', '/co-prodava-ve-video-reklamach/': '/en/what-sells-in-video-ads/',
         '/kolik-stoji-reklamni-video/': '/en/how-much-does-a-video-ad-cost/', '/hodnoceni-reklamy-zdarma/': '/en/free-ad-score/'}
for a, b in LINKS.items(): s = s.replace(f'href="{a}"', f'href="{b}"')
s = s.replace('href="https://reklo.cz/"', 'href="https://reklo.cz/en/"')
s = s.replace('hreflang="cs" href="https://reklo.cz/en/"', 'hreflang="cs" href="https://reklo.cz/"')  # česká verze zůstává na kořeni
s = s.replace('href="https://app.reklo.cz/hodnoceni"', 'href="https://app.reklo.cz/hodnoceni?lang=en"').replace('href="https://app.reklo.cz/"', 'href="https://app.reklo.cz/?lang=en"')

# Script strings
for a, b in [
    ("var APP='https://app.reklo.cz';", "var APP='https://app.reklo.cz';var LQ='&lang=en';"),
    ("APP+'/prihlaseni?'+q+utm('&')", "APP+'/prihlaseni?'+q+LQ+utm('&')"),
    ("'Napište adresu webu, třeba www.vasefirma.cz.'", "'Enter a website address, for example www.yourcompany.com.'"),
    ("'Sociální sítě přečíst neumíme. Napište adresu webu, nebo níž vyberte vlastní záběry.'", "'We cannot read social networks. Enter your website, or choose your own clips below.'"),
    ("'Připravujeme vaše záběry…'", "'Preparing your clips…'"),
    ("fin.muted?'Zapnout zvuk':'Vypnout zvuk'", "fin.muted?'Turn sound on':'Turn sound off'"),
    ("a.href=APP+'/objednat?tarif='+p+utm('&');", "a.href=APP+'/objednat?tarif='+p+LQ+utm('&');"),
    ("var u=APP+'/objednat?tarif='+(r?r.value:'start')+utm('&');", "var u=APP+'/objednat?tarif='+(r?r.value:'start')+LQ+utm('&');"),
    ("currency:'CZK'", "currency:'USD'"),
    ("var PL={mini:['Mini',1990,6,12,120],start:['Start',3490,15,20,250],growth:['Growth',6490,40,30,550],scale:['Scale',12990,100,60,1300]};", "var PL={mini:['Mini',89,6,12,120],start:['Start',159,15,20,250],growth:['Growth',289,40,30,550],scale:['Scale',579,100,60,1300]};"),
    ("function kc(n){return String(n).replace(/\\B(?=(\\d{3})+(?!\\d))/g,'\\u00a0')+'\\u00a0Kč'}", "function kc(n){return '$'+String(n).replace(/\\B(?=(\\d{3})+(?!\\d))/g,',')}"),
    ("q[4].toLocaleString('cs-CZ')+' tokenů měsíčně, až '+q[2]+' reklam a '+q[3]+' postů'", "q[4].toLocaleString('en-US')+' tokens a month, up to '+q[2]+' ads and '+q[3]+' posts'"),
    ("v===0?'Jen organika':v>=300?'300 000 Kč a víc':kc(v*1000)", "v===0?'Organic only':v>=300?'$13,000 or more':kc(Math.round(v*44))"),
    ("kc(q[1])+' měsíčně'", "kc(q[1])+' a month'"),
    ("q[2]+' reklamních videí'", "q[2]+' ad videos'"),
    ("q[3]+' organických postů'", "q[3]+' organic posts'"),
    ("'Jedno video nebo post za '+Math.round(q[1]/(q[2]+q[3]))+' Kč'", "'One video or post for $'+(q[1]/(q[2]+q[3])).toFixed(2)"),
    ("b.textContent='Objednat '+q[0]", "b.textContent='Get '+q[0]"),
    ("'Doplňte jméno.'", "'Please add your name.'"),
    ("'Doplňte telefon, na který vám zavoláme.'", "'Please add a phone number we can call.'"),
    ("b.textContent='Odesílám…'", "b.textContent='Sending…'"),
    ("b.textContent='Odesláno';m.textContent='Máme to. Zavoláme vám do jednoho pracovního dne.'", "b.textContent='Sent';m.textContent='Got it. We will call you within one business day.'"),
    ("b.textContent='Domluvit hovor';m.textContent='Nepodařilo se to odeslat. Zkuste to prosím za chvíli znovu.'", "b.textContent='Book a call';m.textContent='That did not go through. Please try again in a moment.'"),
]:
    if a in s: s = s.replace(a, b)
    else: print('script miss:', a[:70])

# JSON-LD: keep Organization/WebSite, replace Service and FAQ with English versions.
def ld(m):
    j = json.loads(m.group(1))
    t = j.get('@type')
    if t == 'FAQPage':
        for q in j['mainEntity']:
            q['name'] = T.get(q['name'], q['name']); q['acceptedAnswer']['text'] = T.get(q['acceptedAnswer']['text'], q['acceptedAnswer']['text'])
    if t == 'Service':
        j['serviceType'] = 'Video ads and social media posts'
        j['description'] = 'Reklo edits phone footage into video ads and posts built on data from more than $13 million in ad spend, scores each one before launch and writes the script for your next shoot.'
        j['areaServed'] = 'Worldwide'
        USD = {'Mini': ('89', 6, 12), 'Start': ('159', 15, 20), 'Growth': ('289', 40, 30), 'Scale': ('579', 100, 60)}
        offers = j.get('offers') or j.get('hasOfferCatalog', {}).get('itemListElement') or []
        for o in offers if isinstance(offers, list) else []:
            n = o.get('name', '').replace('Plán ', '')
            if n in USD:
                o['name'] = f'{n} plan'; o['price'] = USD[n][0]; o['priceCurrency'] = 'USD'
                o['description'] = f'{USD[n][1]} ad videos and {USD[n][2]} organic posts a month'; o['url'] = 'https://reklo.cz/en/#cenik'
    if t == 'WebSite': j['inLanguage'] = 'en'; j['url'] = 'https://reklo.cz/en/'
    return '<script type="application/ld+json">' + json.dumps(j, ensure_ascii=False) + '</script>'
s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', ld, s, flags=re.S)

# English homepage shows only English-captioned ads (cut from the Vista voucher shoot).
EN_ADS = [('en-vista-value', 'Buy voucher', 'Gift voucher sales', 'One voucher, their choice'),
          ('en-vista-couples', 'Buy voucher', 'Gift voucher sales', 'A gift for two'),
          ('en-vista-dinner', 'Book a table', 'Restaurant vouchers', 'Dinner in the forest'),
          ('en-vista-me-time', 'Buy voucher', 'Gift voucher sales', 'Time for yourself'),
          ('en-vista-sport', 'Buy voucher', 'Gift voucher sales', 'For the athlete')]
ARROW = '<svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true"><path d="M5 2.5L9.5 7 5 11.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
must('<video data-src="/media/vouchery.mp4" data-poster="/media/g-vouchery.jpg" muted loop playsinline preload="none" aria-label="Finished Christmas voucher ad for Vista Resort">',
     '<video data-src="/media/en-vista-value.mp4" data-poster="/media/en-vista-value.jpg" muted loop playsinline preload="none" aria-label="Finished gift voucher ad for Vista Resort">')
# The three phones in the ads card: English pieces, and Magu, where nothing is written in the picture.
def mini(f, who): return f'<div class="mini"><video data-src="/media/{f}.mp4" data-poster="/media/{f}.jpg" muted loop playsinline preload="none"></video><p><i></i><span><b>{who}</b><small>Sponsored</small></span></p></div>'
s, n = re.subn(r'<div class="bo-v bo-3" aria-hidden="true">.*?</div></div>(?=\s*</div>)', lambda m: '<div class="bo-v bo-3" aria-hidden="true">' + mini('g-magu-julie', 'magu.co') + mini('en-vista-me-time', 'vistaresort') + mini('en-vista-couples', 'vistaresort') + '</div>', s, count=1, flags=re.S); assert n
def ph(f, cta, hidden=False):
    return (f'<figure class="ph"{" aria-hidden=\"true\"" if hidden else ""}><div class="ph-scr"><video data-src="/media/{f}.mp4" data-poster="/media/{f}.jpg" muted loop playsinline preload="none"></video>'
            f'<div class="ph-top"><span class="ph-av"></span><span><b>vistaresort</b><small>Sponsored</small></span></div><div class="ph-cta"><span>{cta}</span>{ARROW}</div></div></figure>')
CZ_ADS = [('g-tasker-basic1', 'Install now', 'tasker.cz', 'Tasker app installs', 'Filmed on a phone in a car'),
          ('g-magu-julie', 'Shop now', 'magu.co', 'Magu online store sales', 'Magu gets about 10,000 orders a month from ads'),
          ('g-tasker-recenze', 'Install now', 'tasker.cz', 'Tasker app installs', 'Customer review, before and after'),
          ('g-magu-nikola', 'Shop now', 'magu.co', 'Magu online store sales', 'An evening without alcohol'),
          ('g-tasker-detaily', 'Install now', 'tasker.cz', 'Tasker app installs', '15 s of cleaning details'),
          ('g-magu-tereza', 'Shop now', 'magu.co', 'Magu online store sales', 'Pre-Christmas campaign')]
MIX = []
for i in range(len(EN_ADS)):
    MIX.append((EN_ADS[i][0], EN_ADS[i][1], 'vistaresort', EN_ADS[i][2], EN_ADS[i][3]))
    if i < len(CZ_ADS): MIX.append(CZ_ADS[i])
MIX += CZ_ADS[len(EN_ADS):]
def ph2(f, cta, who, hidden=False):
    return ph(f, cta, hidden).replace('<b>vistaresort</b>', f'<b>{who}</b>')
feed = ''.join(ph2(f, c, w) for f, c, w, _, _ in MIX) + ''.join(ph2(f, c, w, True) for f, c, w, _, _ in MIX[:6])
s, n = re.subn(r'(<div class="feed-track">).*?(</div></div>\n)', lambda m: m.group(1) + feed + m.group(2), s, count=1, flags=re.S); assert n
must('All three came from the same footage of one company party.', 'All three came from the same footage of one gift voucher shoot.')
con = [('en-vista-couples', 'Concept 1: experience', 'A gift for two', 'Sells a day at the spa and a night in the forest.'),
       ('en-vista-value', 'Concept 2: choice', 'One voucher, their choice', 'Sells everything the voucher covers.'),
       ('en-vista-me-time', 'Concept 3: one person', 'Time for yourself', 'Speaks to someone who never takes a day off.')]
conh = ''.join(f'      <figure><div class="frame"><video data-src="/media/{f}.mp4" data-poster="/media/{f}.jpg" muted loop playsinline preload="none" aria-label="Ad: {b}"></video></div><figcaption><span class="con-k">{k}</span><b>{b}</b><span>{d}</span></figcaption></figure>\n' for f, k, b, d in con)
s, n = re.subn(r'(<div class="con">\n)(?:\s*<figure>.*?</figure>\n){3}', lambda m: m.group(1) + conh, s, count=1, flags=re.S); assert n
gal = ''.join(f'    <figure><div class="frame"><video src="/media/{f}.mp4" data-poster="/media/{f}.jpg" muted loop playsinline preload="none" aria-label="{w} ad: {t}"></video></div><figcaption>{g}<span>{t}</span></figcaption></figure>\n' for f, _, w, g, t in MIX)
s, n = re.subn(r'(<div class="gal" data-gallery[^>]*>\n)(?:\s*<figure>.*?</figure>\n)+', lambda m: m.group(1) + gal, s, count=1, flags=re.S); assert n

for a, b in [('<img src="/media/g-nabor.jpg"', '<img src="/media/en-vista-sport.jpg"'), ('<img src="/media/g-vouchery.jpg"', '<img src="/media/en-vista-value.jpg"'),
             ('<img src="/media/g-euphemia.jpg"', '<img src="/media/en-vista-dinner.jpg"')]:
    must(a, b)
s = s.replace('<img src="/media/g-vecirek.jpg"', '<img src="/media/en-vista-couples.jpg"')

left = [x for x in re.findall(r'>([^<>]+)<', re.sub(r'(?is)<(script|style)\b.*?</\1>', '', s)) if re.search(r'[ěščřžýáíéůúňťď]', x)]
print('untranslated nodes:', missing[:20], left[:10])
s = s.replace('/media/og/uvod.jpg', '/media/og/en.jpg').replace('href="/feed.xml"', 'href="/en/feed.xml"')
open(os.path.join(ROOT, 'en', 'index.html'), 'w', encoding='utf-8').write(s)
import csp  # bezpečnostní politika, viz tools/csp.py
csp.run()
