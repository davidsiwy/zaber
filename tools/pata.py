"""Patička webu po sloupcích, stejná na úvodní stránce i u návodů. Odkazy vede tady, na jednom místě.
Úvodní stránka: python3 tools/pata.py vymění kus mezi <!--pata--> a <!--/pata--> v index.html, anglickou si bere build_en_home.py.
Odkaz na nejbližší svátek se mění podle data sám, i při denním sestavení na GitHubu (obnov)."""
import datetime, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP = 'https://app.reklo.cz'
NOW = os.environ.get('REKLO_DATE') or datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=1))).date().isoformat()  # jako v pages.py
# Do kterého dne se na co odkazuje. Stránky jsou psané na rok 2027, po posledním dni odkaz prostě zmizí.
SEZONA = [('2027-02-14', ('/valentyn-na-instagramu/', 'Nápady na Valentýna'), ('/en/valentines-day-marketing-ideas/', 'Valentine’s Day ideas')),
          ('2027-03-28', ('/velikonoce-na-instagramu/', 'Nápady na Velikonoce'), ('/en/easter-marketing-ideas/', 'Easter ideas')),
          ('2027-05-09', ('/den-matek-na-instagramu/', 'Nápady na Den matek'), ('/en/mothers-day-marketing-ideas/', 'Mother’s Day ideas')),
          ('2027-08-31', ('/marketingovy-kalendar-2027/', 'Marketingový kalendář 2027'), ('/en/social-media-calendar-2027/', 'Marketing calendar 2027')),
          ('2027-12-24', ('/vanocni-reklama-na-facebooku/', 'Vánoční reklama'), ('/en/christmas-marketing-ideas/', 'Christmas ideas'))]
sezona = lambda lang: next(([cs if lang == 'cs' else en] for do, cs, en in SEZONA if NOW <= do), [])
LOGO = '<svg viewBox="0 0 3218 750" aria-hidden="true"><use href="#zlogo"/></svg>'
S = {
    'cs': dict(home='/', label='Patička', slogan='Reklamy, které prodávají.', cta='Vytvořit zdarma', top='Reklo, zpět nahoru',
               co='Službu provozuje STRACTLY s.r.o., IČO 08314641, Nad Hliníkem 1202/2, 150 00 Praha 5, zapsaná u Městského soudu v Praze, oddíl C, vložka 316800. Nejsme plátci DPH.',
               cols=[('Reklo', [('/#jak', 'Jak to funguje'), ('/#ukazky', 'Ukázky'), ('/#cenik', 'Ceník'), ('/#dotazy', 'Časté dotazy'), ('/hodnoceni-reklamy-zdarma/', 'Hodnocení reklamy zdarma'), ('/#hovor', 'Zavolejte nám'), (APP + '/', 'Přihlásit se')]),
                     ('Podle oboru', [('/reklamni-videa-pro-restaurace/', 'Restaurace a kavárny'), ('/reklamni-videa-pro-salony/', 'Salony a wellness'), ('/reklamni-videa-pro-e-shopy/', 'E-shopy'), ('/reklamni-videa-pro-remeslniky/', 'Řemeslníci a služby'), ('/reklamni-videa-pro-hotely/', 'Hotely a penziony'), ('/reklamni-videa-pro-fitness/', 'Fitness a trenéři'), ('/navody/#obory', 'Všechny obory')]),
                     ('Návody a ceny', [('/jak-udelat-reklamu-na-facebooku/', 'Reklama na Facebooku'), ('/reklama-na-instagramu/', 'Reklama na Instagramu'), ('/jak-natocit-reels/', 'Jak natočit Reels'), ('/kolik-stoji-reklamni-video/', 'Kolik stojí reklamní video'), ('/kolik-stoji-reklama-na-facebooku/', 'Kolik stojí reklama na Facebooku'), ('/co-prodava-ve-video-reklamach/', 'Co prodává ve video reklamách'), ('/navody/', 'Všechny návody')]),
                     ('Firma', [('/podminky.html', 'Obchodní podmínky'), ('/ochrana-udaju.html', 'Ochrana osobních údajů'), ('mailto:info@reklo.cz', 'info@reklo.cz'), ('/en/', 'English')])]),
    'en': dict(home='/en/', label='Footer', slogan='Ads that sell.', cta='Create for free', top='Reklo, back to top',
               co='Reklo is run by STRACTLY s.r.o., company ID 08314641, Nad Hliníkem 1202/2, 150 00 Prague 5, Czech Republic, registered with the Municipal Court in Prague, section C, file 316800.',
               cols=[('Reklo', [('/en/#jak', 'How it works'), ('/en/#ukazky', 'Examples'), ('/en/#cenik', 'Pricing'), ('/en/#dotazy', 'FAQ'), ('/en/free-ad-score/', 'Free ad score'), ('/en/#hovor', 'Book a call'), (APP + '/?lang=en', 'Sign in')]),
                     ('By industry', [('/en/video-ads-for-restaurants/', 'Restaurants and cafes'), ('/en/video-ads-for-salons/', 'Salons and spas'), ('/en/video-ads-for-ecommerce/', 'Online stores'), ('/en/video-ads-for-home-services/', 'Home services'), ('/en/video-ads-for-hotels/', 'Hotels'), ('/en/video-ads-for-gyms/', 'Gyms and trainers'), ('/en/guides/#obory', 'All industries')]),
                     ('Guides and costs', [('/en/how-to-make-a-facebook-ad/', 'How to make a Facebook ad'), ('/en/how-to-make-reels-for-business/', 'Reels for business'), ('/en/how-much-does-a-video-ad-cost/', 'What a video ad costs'), ('/en/how-much-do-facebook-ads-cost/', 'What Facebook ads cost'), ('/en/what-sells-in-video-ads/', 'What sells in video ads'), ('/en/guides/', 'All guides')]),
                     ('Company', [('/en/terms.html', 'Terms of service'), ('/en/privacy.html', 'Privacy policy'), ('mailto:info@reklo.cz', 'info@reklo.cz'), ('/', 'Čeština')])]),
}


def html(lang, wrap='wrap', switch=None, start='#start'):
    """`switch`: adresa téže stránky v druhém jazyce, když existuje."""
    t = S[lang]; other = 'en' if lang == 'cs' else 'cs'
    def a(href, name):
        if name in ('English', 'Čeština'): return f'<a href="{switch or href}" hreflang="{other}" lang="{other}">{name}</a>'
        return f'<a href="{href}">{name}</a>'
    cols = ''.join(f'<div><p class="foot-h">{h}</p><ul>' + ''.join(f'<li>{a(u, n)}</li>' for u, n in (ls[:-1] + sezona(lang) + ls[-1:] if i == 2 else ls)) + '</ul></div>' for i, (h, ls) in enumerate(t['cols']))
    return (f'<footer class="foot"><div class="{wrap} foot-in"><div class="foot-b"><a class="logo" href="{"#top" if start == "#start" else t["home"]}" aria-label="{t["top"] if start == "#start" else "Reklo"}">{LOGO}</a>'
            f'<p>{t["slogan"]}</p><a class="btn btn-s" href="{start}">{t["cta"]}</a></div><nav class="foot-cols" aria-label="{t["label"]}">{cols}</nav><p class="foot-co">{t["co"]}</p></div></footer>')


def apply(s, lang, wrap=lambda b: b):
    f = html(lang).replace('href="/en/#' if lang == 'en' else 'href="/#', 'href="#')
    s, n = re.subn(r'<!--pata-->.*?<!--/pata-->', lambda m: '<!--pata-->' + wrap(f) + '<!--/pata-->', s, flags=re.S); assert n == 1
    return s


def obnov():
    for f, l in (('index.html', 'cs'), ('en/index.html', 'en')):
        p = os.path.join(ROOT, f)
        if not os.path.exists(p): continue
        s = open(p, encoding='utf-8').read()
        if '<!--pata-->' not in s: continue  # po přestěhování angličtiny je tam jen přesměrování
        n = apply(s, l)
        if n != s: open(p, 'w', encoding='utf-8').write(n)


if __name__ == '__main__':
    obnov(); print('patička hotová')
