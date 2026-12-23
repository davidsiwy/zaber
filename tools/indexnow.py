"""Řekne vyhledávačům (Bing, Seznam, Naver, Yandex), které stránky se změnily. Spouští ji denní úloha na GitHubu:
    git diff --name-only A B | python3 tools/indexnow.py
Klíč je veřejný, leží v kořeni webu jako <klíč>.txt."""
import json, os, re, sys, time, urllib.request
ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # anglický web má vlastní složku a doménu
SITE = 'https://' + open(os.path.join(ROOT, 'CNAME')).read().strip()
key = next(f[:-4] for f in os.listdir(ROOT) if re.fullmatch(r'[0-9a-f]{32}\.txt', f))
mapa = open(os.path.join(ROOT, 'sitemap.xml'), encoding='utf-8').read()
urls = []
for f in sys.stdin.read().split():
    if not f.endswith('index.html'): continue
    u = f'{SITE}/{f[:-10]}'
    if f'<loc>{u}</loc>' in mapa and u not in urls: urls.append(u)   # jen stránky, které mají být ve vyhledávání
if not urls: print('IndexNow: nic nového'); sys.exit()
req = urllib.request.Request('https://api.indexnow.org/indexnow', json.dumps({'host': SITE[8:], 'key': key, 'keyLocation': f'{SITE}/{key}.txt', 'urlList': urls}).encode(), {'Content-Type': 'application/json; charset=utf-8'})
for pokus in range(3):   # 403 znamená, že si klíč ještě ověřují, za chvíli to projde
    try:
        with urllib.request.urlopen(req, timeout=30) as r: print('IndexNow:', r.status, len(urls), 'stránek'); break
    except Exception as e:
        print('IndexNow neprošlo:', e, getattr(e, 'read', lambda: b'')()[:300])   # web kvůli tomu nespadne
        if getattr(e, 'code', 0) not in (403, 429, 500, 502, 503): break
        time.sleep(90)
