"""Builds /en/index.html from the Czech homepage. Run: python3 tools/build_en_home.py"""
import os, re, sys, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from home_en import T, A

s = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
s = re.sub(r'\n<link rel="alternate" hreflang=[^>]*>', '', s)

def must(a, b):
    global s
    assert a in s, a[:90]
    s = s.replace(a, b)

# Word-split headline and caption demo, rewritten as whole units first.
must('<span class="nb"><span class="w">Reklamy,</span> <span class="w">které</span></span> <span class="w">prodávají.</span><br><span class="nb"><span class="w l2">Naučené</span> <span class="w l2">z</span></span> <span class="nb"><span class="w l2">300</span> <span class="w l2">milionů</span> <span class="w l2">korun</span></span> <span class="nb"><span class="w l2">utracených</span> <span class="w l2">za</span> <span class="w l2">reklamu.</span></span>',
     '<span class="nb"><span class="w">Ads</span> <span class="w">that</span></span> <span class="w">sell.</span><br><span class="nb"><span class="w l2">Learned</span> <span class="w l2">from</span></span> <span class="nb"><span class="w l2">$13</span> <span class="w l2">million</span></span> <span class="nb"><span class="w l2">in</span> <span class="w l2">ad</span> <span class="w l2">spend.</span></span>')
must('<span>jen</span><span>ne</span><span>na</span><span>sebe?</span>', '<span>except</span><span>for</span><span>them</span><span>selves?</span>')

# Scripts and JSON-LD are handled separately: protect them.
blocks = []
def keep(m):
    blocks.append(m.group(0)); return f'\x00{len(blocks)-1}\x00'
s = re.sub(r'(?is)<(script|style)\b.*?</\1>', keep, s)

missing = []
def node(m):
    raw = m.group(1); t = raw.strip()
    if t in T:
        lead = raw[:len(raw) - len(raw.lstrip())]; trail = raw[len(raw.rstrip()):]
        return '>' + lead + T[t] + trail + '<'
    if re.search(r'[ěščřžýáíéůúňťďĚŠČŘŽÝÁÍÉŮÚ]', t): missing.append(t)
    return m.group(0)
s = re.sub(r'>([^<>\x00]+)<', node, s)
for cs, en in A.items():
    s = s.replace(f'"{cs}"', f'"{en}"')

s = re.sub(r'\x00(\d+)\x00', lambda m: blocks[int(m.group(1))], s)

# Language switch in the footer
must('<a href="/en/" hreflang="en" lang="en">English</a></nav>', '<a href="/" hreflang="cs" lang="cs">Čeština</a></nav>')
# Head, links, assets
s = s.replace('<html lang="cs">', '<html lang="en">')
must('<link rel="canonical" href="https://reklo.cz/">', '<link rel="canonical" href="https://reklo.cz/en/">\n<link rel="alternate" hreflang="cs" href="https://reklo.cz/">\n<link rel="alternate" hreflang="en" href="https://reklo.cz/en/">\n<link rel="alternate" hreflang="x-default" href="https://reklo.cz/en/">')
s = s.replace('content="cs_CZ"', 'content="en_US"').replace('content="https://reklo.cz/"', 'content="https://reklo.cz/en/"')
s = re.sub(r'(href|src|data-src|poster)="(media|fonts)/', r'\1="/\2/', s)
s = s.replace('href="podminky.html"', 'href="/en/terms.html"').replace('href="ochrana-udaju.html"', 'href="/en/privacy.html"')
s = s.replace('href="/navody/"', 'href="/en/guides/"')
LINKS = {'/reklamni-videa-pro-restaurace/': '/en/video-ads-for-restaurants/', '/reklamni-videa-pro-salony/': '/en/video-ads-for-salons/',
         '/reklamni-videa-pro-e-shopy/': '/en/video-ads-for-ecommerce/', '/reklamni-videa-pro-remeslniky/': '/en/video-ads-for-home-services/',
         '/reklamni-videa-pro-hotely/': '/en/video-ads-for-hotels/', '/reklamni-videa-pro-fitness/': '/en/video-ads-for-gyms/',
         '/jak-udelat-reklamu-na-facebooku/': '/en/how-to-make-a-facebook-ad/', '/co-prodava-ve-video-reklamach/': '/en/what-sells-in-video-ads/',
         '/kolik-stoji-reklamni-video/': '/en/how-much-does-a-video-ad-cost/', '/hodnoceni-reklamy-zdarma/': '/en/free-ad-score/'}
for a, b in LINKS.items(): s = s.replace(f'href="{a}"', f'href="{b}"')
s = s.replace('href="https://reklo.cz/"', 'href="https://reklo.cz/en/"')
s = s.replace('href="https://app.reklo.cz/hodnoceni"', 'href="https://app.reklo.cz/hodnoceni?lang=en"').replace('href="https://app.reklo.cz/"', 'href="https://app.reklo.cz/?lang=en"')

# Script strings
for a, b in [
    ("var APP='https://app.reklo.cz';", "var APP='https://app.reklo.cz';var LQ='&lang=en';"),
    ("function plural(n){return n===1?'1 soubor vybraný':(n>=2&&n<=4?n+' soubory vybrané':n+' souborů vybraných')}", "function plural(n){return n===1?'1 file selected':n+' files selected'}"),
    ("cnt.textContent=n?plural(n):'Vybrat záběry'", "cnt.textContent=n?plural(n):'Choose clips'"),
    ("'Doplňte e-mail, kam vám videa pošleme.'", "'Enter the e-mail where we should send your videos.'"),
    ("APP+'/prihlaseni?email='+encodeURIComponent(mail.value)", "APP+'/prihlaseni?email='+encodeURIComponent(mail.value)+LQ"),
    ("'Nahrávání spouštíme brzy. Vaše soubory ani e-mail se zatím nikam neodeslaly.'", "'Uploads are opening soon. Nothing has been sent yet.'"),
    ("a.href=APP+'/objednat?tarif='+p;", "a.href=APP+'/objednat?tarif='+p+LQ;"),
    ("var u=APP+'/objednat?tarif='+(r?r.value:'start');", "var u=APP+'/objednat?tarif='+(r?r.value:'start')+LQ;"),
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

left = [x for x in re.findall(r'>([^<>]+)<', re.sub(r'(?is)<(script|style)\b.*?</\1>', '', s)) if re.search(r'[ěščřžýáíéůúňťď]', x)]
print('untranslated nodes:', missing[:20], left[:10])
open(os.path.join(ROOT, 'en', 'index.html'), 'w', encoding='utf-8').write(s)
