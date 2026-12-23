"""Podmínky, ochrana údajů, mazání dat a stránka 404 ve vzhledu webu: python3 tools/pravni.py
Texty jsou v tools/pravni/*.html a tenhle skript je nemění, dává jim jen hlavičku, písmo a patičku."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import pages, pata

STRANKY = [
    # výstup, text, jazyk, titulek, popis, táž stránka v druhém jazyce
    ('podminky.html', 'podminky', 'cs', 'Obchodní podmínky | Reklo', '', '/en/terms.html'),
    ('ochrana-udaju.html', 'ochrana-udaju', 'cs', 'Ochrana osobních údajů | Reklo', '', '/en/privacy.html'),
    ('smazani-udaju/index.html', 'smazani-udaju', 'cs', 'Jak smazat data | Reklo', 'Jak v Reklu odpojit Instagram, smazat záběry nebo celý účet.', '/en/delete-data/'),
    ('en/terms.html', 'terms', 'en', 'Terms of service | Reklo', '', '/podminky.html'),
    ('en/privacy.html', 'privacy', 'en', 'Privacy policy | Reklo', '', '/ochrana-udaju.html'),
    ('en/delete-data/index.html', 'delete-data', 'en', 'How to delete your data | Reklo', 'How to disconnect Instagram, delete footage or your whole Reklo account.', '/smazani-udaju/'),
]

CTYRISTACTYRI = '''<main><div class="hero nf"><div class="in"><h1>Tahle stránka tu není</h1>
<p class="lead">Možná se přestěhovala, nebo je v adrese překlep. Nejčastěji lidé hledají tohle:</p>
<ul class="jump"><li><a href="/">Úvodní stránka</a></li><li><a href="/#cenik">Ceník</a></li><li><a href="/#ukazky">Ukázky</a></li><li><a href="/navody/">Návody</a></li><li><a href="/hodnoceni-reklamy-zdarma/">Hodnocení reklamy zdarma</a></li></ul>
<h2 lang="en">This page is not here</h2>
<p class="lead" lang="en">It may have moved, or there is a typo in the address.</p>
<ul class="jump" lang="en"><li><a href="/en/">English home page</a></li><li><a href="/en/#cenik">Pricing</a></li><li><a href="/en/guides/">Guides</a></li><li><a href="/en/free-ad-score/">Free ad score</a></li></ul>
</div></div></main>
'''


def doc(lang, title, desc, body, switch):
    t = pages.L[lang]
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{title}</title>
{f'<meta name="description" content="{desc}">' + chr(10) if desc else ''}<meta name="theme-color" content="#000000">
<link rel="icon" href="/media/icon.svg?v=3" type="image/svg+xml">
<link rel="apple-touch-icon" href="/media/icon.png?v=3">
<style>{pages.CSS}</style>
</head>
<body>
{pages.SPRITE}
{pages.top(lang, "law")}{body}{pata.html(lang, 'in', switch, t['home'] + '#start')}
</body>
</html>
'''


def run():
    for out, src, lang, title, desc, switch in STRANKY:
        text = open(os.path.join(ROOT, 'tools', 'pravni', src + '.html'), encoding='utf-8').read().strip()
        # nadpis a řádek pod ním patří do tmavého úvodu, zbytek je text na světlém
        m = re.match(r'(<h1>.*?</h1>\s*(?:<p class="(?:meta|lead)">.*?</p>)?)\s*(.*)$', text, re.S)
        body = f'<main class="law"><div class="hero"><div class="in">{m.group(1)}</div></div><div class="lt"><div class="in body solo"><article class="txt">\n{m.group(2)}\n</article></div></div></main>\n'
        p = os.path.join(ROOT, out); os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, 'w', encoding='utf-8').write(doc(lang, title, desc, body, switch))
    open(os.path.join(ROOT, '404.html'), 'w', encoding='utf-8').write(doc('cs', 'Stránka nenalezena | Reklo', '', CTYRISTACTYRI, '/en/'))


if __name__ == '__main__':
    run()
    import csp
    print('CSP:', len(csp.run()), 'stránek upraveno')
