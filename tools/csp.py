"""Zabezpečení stránek: Content-Security-Policy a referrer policy do každé HTML stránky webu.

Spouští se samo na konci tools/build.py a tools/build_en_home.py, takže běží i v denním GitHub jobu.
Ručně: python3 tools/csp.py          (doplní nebo aktualizuje všechny stránky)
       python3 tools/csp.py --check  (jen zkontroluje, při rozdílu skončí chybou)

Jak to funguje
- Web je na GitHub Pages, kde nejdou nastavit HTTP hlavičky. Politika je proto v <meta> hned za <meta charset>.
- Skripty smí běžet jen z vlastního webu a z měřicích služeb níže. Skript vložený přímo do stránky
  (<script>…</script>) je povolený jen přes otisk (sha256) svého přesného obsahu. Otisky se počítají tady,
  takže po úpravě skriptu ve stránce stačí znovu pustit build a politika se opraví sama.
- Cokoli, co do stránky někdo podstrčí za běhu (cizí skript, odeslání formuláře jinam, vložený rámec),
  prohlížeč zablokuje.

Když přibude nová služba třetí strany (jiné měření, chat, mapa, platební widget), přidejte její domény
do seznamů níže, jinak ji prohlížeč potichu zablokuje.
"""
import base64, hashlib, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = {'.git', '.github', 'tools', 'node_modules', '__pycache__'}

GOOGLE = ['https://www.google.com', 'https://www.google.cz', 'https://www.google.sk', 'https://www.google.de', 'https://www.google.at',
          'https://www.google.pl', 'https://www.google.co.uk', 'https://www.google.ie', 'https://www.google.fr', 'https://www.google.es',
          'https://www.google.it', 'https://www.google.nl', 'https://www.google.ca', 'https://www.google.com.au']
GA = ['https://www.googletagmanager.com', 'https://*.googletagmanager.com', 'https://www.google-analytics.com', 'https://*.google-analytics.com',
      'https://analytics.google.com', 'https://*.analytics.google.com', 'https://*.g.doubleclick.net']
CLARITY = ['https://*.clarity.ms', 'https://c.bing.com']
META = ['https://www.facebook.com']
API = ['https://europe-west3-zaber-1ae55.cloudfunctions.net']   # formulář „zavolejte mi"

POLICY = [
    ('default-src', ["'self'"]),
    # {hashes} = otisky skriptů vložených přímo ve stránce
    ('script-src', ["'self'", '{hashes}', 'https://www.googletagmanager.com', 'https://*.clarity.ms', 'https://connect.facebook.net']),
    ('style-src', ["'self'", "'unsafe-inline'"]),
    ('img-src', ["'self'", 'data:'] + GA + CLARITY + META + GOOGLE),
    ('media-src', ["'self'"]),
    ('font-src', ["'self'"]),
    ('connect-src', ["'self'"] + API + GA + CLARITY + META + GOOGLE),
    ('frame-src', ['https://app.reklo.cz', 'https://td.doubleclick.net', 'https://www.googletagmanager.com', 'https://www.facebook.com']),
    ('worker-src', ["'self'", 'blob:']),
    ('manifest-src', ["'self'"]),
    ('object-src', ["'none'"]),
    ('base-uri', ["'self'"]),
    ('form-action', ["'self'", 'https://app.reklo.cz']),
    ('upgrade-insecure-requests', []),
]

CHARSET = re.compile(r'<meta charset="utf-8">', re.I)
OLD = re.compile(r'\n?<meta http-equiv="Content-Security-Policy"[^>]*>|\n?<meta name="referrer"[^>]*>', re.I)
SCRIPT = re.compile(r'<script\b([^>]*)>(.*?)</script>', re.I | re.S)
JS_TYPES = ('', 'module', 'text/javascript', 'application/javascript')


def hashes(doc):
    out = []
    for attrs, body in SCRIPT.findall(doc):
        if re.search(r'\bsrc\s*=', attrs, re.I):
            continue
        t = re.search(r'\btype\s*=\s*["\']?([^"\'\s>]+)', attrs, re.I)
        if (t.group(1).lower() if t else '') not in JS_TYPES:
            continue                     # JSON-LD a jiná data se nespouští, otisk nepotřebují
        if not body.strip():
            continue
        digest = hashlib.sha256(body.replace('\r\n', '\n').encode('utf-8')).digest()
        h = "'sha256-" + base64.b64encode(digest).decode() + "'"
        if h not in out:
            out.append(h)
    return out


def policy(doc):
    hs = hashes(doc)
    parts = []
    for name, vals in POLICY:
        vals = [v for x in vals for v in (hs if x == '{hashes}' else [x])]
        parts.append((name + ' ' + ' '.join(vals)).strip())
    return '; '.join(parts)


def secure(doc):
    """Vrátí stránku s aktuální politikou. Stránku bez <meta charset> nechá být."""
    if not CHARSET.search(doc):
        return doc
    doc = OLD.sub('', doc)
    tags = ('\n<meta http-equiv="Content-Security-Policy" content="' + policy(doc) + '">'
            '\n<meta name="referrer" content="strict-origin-when-cross-origin">')
    return CHARSET.sub(lambda m: m.group(0) + tags, doc, count=1)


def files():
    for d, dirs, names in os.walk(ROOT):
        dirs[:] = sorted(x for x in dirs if x not in SKIP)
        for n in sorted(names):
            if n.endswith('.html'):
                yield os.path.join(d, n)


def run(check=False):
    changed = []
    for f in files():
        old = open(f, encoding='utf-8').read()
        if '<!-- přestěhováno -->' in old: continue   # jen přesměrování na anglickou doménu
        new = secure(old)
        if new != old:
            changed.append(os.path.relpath(f, ROOT))
            if not check:
                open(f, 'w', encoding='utf-8').write(new)
    return changed


if __name__ == '__main__':
    check = '--check' in sys.argv
    ch = run(check)
    if check and ch:
        print('Politika není aktuální v:', *ch, sep='\n  ')
        sys.exit(1)
    print(f'CSP: {"ke změně" if check else "upraveno"} {len(ch)} stránek')
