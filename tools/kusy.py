"""Kusy stránek s daty: teplotní mapa, sloupce, příklady, kalkulačky a texty ke zkopírování. Čísla jsou v tools/data/*.json."""
import html, json, math, os, re

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
_c = {}


def data(name):
    if name not in _c: _c[name] = json.load(open(os.path.join(DATA, name + '.json'), encoding='utf-8'))
    return _c[name]


def esc(s):
    return html.escape(str(s), quote=True)


def num(x, lang, d=0):
    """1234.5 -> „1 234,5" nebo „1,234.5"."""
    s = f'{x:,.{d}f}'
    return s.replace(',', '\u00a0').replace('.', ',') if lang == 'cs' else s


def pct(x, lang, d=0, plus=True):
    s = num(abs(x), lang, d)
    sign = '−' if x < 0 and float(f'{abs(x):.{d}f}') else ('+' if plus and float(f'{abs(x):.{d}f}') else '')
    return f'{sign}{s}\u00a0%' if lang == 'cs' else f'{sign}{s}%'


def big(x, lang):
    """Zhlédnutí jedním slovem: 88 mil., 1,7 mil., 383 tis."""
    if x >= 1e6:
        v = x / 1e6; t = num(v, lang, 0 if v >= 10 else 1)
        return f'{t}\u00a0mil.' if lang == 'cs' else f'{t}M'
    return f'{num(x / 1e3, lang)}\u00a0tis.' if lang == 'cs' else f'{num(x / 1e3, lang)}K'


DNY = {'cs': ['Pondělí', 'Úterý', 'Středa', 'Čtvrtek', 'Pátek', 'Sobota', 'Neděle'], 'en': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']}


DOBY = {'cs': ['v noci', '6 až 9', '9 až 12', '12 až 15', '15 až 18', '18 až 21', '21 až 24'], 'en': ['night', '6–9 AM', '9–noon', 'noon–3', '3–6 PM', '6–9 PM', '9–midnight']}


def heat(lang):
    """Den a tři hodiny: o kolik procent se liší zhlédnutí od obvyklého příspěvku téhož profilu. Co může být náhoda, je bledé."""
    C = data('casy'); h = C['blok']; dny = DNY[lang]
    def cell(d, t, v):
        a = min(1, abs(v) / 14) if abs(v) > C['chyba'] else 0
        col = 'transparent' if not a else f'rgba(19,122,96,{.08 + .82 * a:.2f})' if v >= 0 else f'rgba(214,120,72,{.06 + .62 * a:.2f})'
        return f'<td style="background:{col}" title="{dny[d]}, {DOBY[lang][t]}: {pct(v, lang)}">{pct(v, lang)}</td>'
    hd = ''.join(f'<th scope="col">{x}</th>' for x in DOBY[lang])
    rows = ''.join(f'<tr><th scope="row"><b>{dny[d]}</b><i>{dny[d][:2]}</i></th>{"".join(cell(d, t, h[d][t]) for t in range(7))}</tr>' for d in range(7))
    cap = 'Zhlédnutí podle dne a doby zveřejnění proti obvyklému příspěvku téhož profilu' if lang == 'cs' else 'Views by day and time of posting compared with the usual post of the same profile'
    note = f'Odchylka jednoho políčka je zhruba {num(C["chyba"], lang)} procenta. Barevná jsou jen ta, u kterých je rozdíl větší.' if lang == 'cs' else f'The margin of error for one cell is about {num(C["chyba"], lang)} percent. Only cells beyond it are colored.'
    return f'<div class="heat hb"><table class="hm"><caption>{cap}</caption><thead><tr><td></td>{hd}</tr></thead><tbody>{rows}</tbody></table></div><p class="src">{note}</p>'


def bars2(rows, lang, note=None, d=0):
    """Sloupce doleva a doprava od nuly. rows: (popisek, procenta, malý text[, odchylka]). Rozdíl menší než odchylka je šedý."""
    m = max(abs(r[1]) for r in rows) or 1
    out = ''
    for r in rows:
        w = abs(r[1]) / m * 100; k = 'nu' if (abs(r[1]) < .5 and d == 0) or (len(r) > 3 and abs(r[1]) <= r[3]) else 'up' if r[1] >= 0 else 'dn'
        out += f'<li class="{k}"><span>{r[0]}{f"<small>{r[2]}</small>" if len(r) > 2 and r[2] else ""}</span><i><u style="width:{w:.0f}%"></u></i><b>{pct(r[1], lang, d)}</b></li>'
    return f'<ul class="b2">{out}</ul>' + (f'<p class="src">{note}</p>' if note else '')


def tiles(rows):
    return '<div class="big">' + ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in rows) + '</div>'


FUNKCNI = 'you|the|a|an|to|and|of|your|my|our|all|modern|in|on|for|with|is|does|by|from|at'
VLASTNI = {'Say hello to our Valentine’s Day Specialty Shake': 'Say hello to our Valentine’s Day Specialty Shake', 'Joseph Elias said': 'Put it high, watch it fly! Put it low, it won’t go','Spanish Mediterranean Home': 'Spanish Mediterranean Home at its finest✨', 'Little Bro Tried': 'Little Bro Tried To Pull A Fast One 🤦‍♂️🤣', 'How to Counter Wrestling': 'How to Counter Wrestling with Brazilian Jiu-Jitsu 🥋🔥', 'BRAIDING HAIR INCLUDED': 'BRAIDING HAIR INCLUDED … $200 any size', '🎤🎶👉Sing & tap along': 'Sing & tap along to this iconic line'}


def quote(s, lang, n=13):
    """Začátek popisku, nejvýš pár slov, bez hashtagů a jmen. Když to jde, končí celou větou."""
    s = html.unescape(s)
    for k, v in VLASTNI.items():
        if s.startswith(k): s = v
    s = re.sub(r'^\s*Replying to @\S+\s*', '', s); s = re.sub(r'@\w+_\w+\s?', '', s)
    slovo = lambda m: m.group(1) + re.sub(r'(?<=[a-z])(?=[A-Z])', ' ', m.group(2))
    s = re.sub(r'(\b(?:' + FUNKCNI + r') )[#@]([\w.]+)', slovo, s, flags=re.I)      # hashtag nebo profil uprostřed věty je normální slovo
    s = re.sub(r'()#(\w+)(?=\s+[a-z])', slovo, s)
    s = re.sub(r'(?<=\S)\s*[#@].*$', '', s, flags=re.S) if not re.match(r'\s*[#@]', s) else ''
    s = re.sub(r'(?<=\d)["”]', '″', s); s = re.sub(r'^["“”]([^"“”]+)["“”]', r'\1', s); s = re.sub(r'["“”]([^"“”]*)["“”]', r'‘\1’', s); s = re.sub(r'["“”]', '', s)
    s = re.sub(r'\s+', ' ', s).strip(' .·•-_|'); w = s.split(' ')
    if len(w) > n:
        konec = [i for i in range(2, n) if re.search(r'[.!?…]+[’)]?$', w[i]) or not re.search(r'[\w&–—+=/|-]', w[i]) or re.search(r'\w[^\w\s.,!?’\'″%$&…:;()/-]+$', w[i])]
        s = ' '.join(w[:konec[-1] + 1]).rstrip(' .') if konec else ' '.join(w[:n]).rstrip(' ,;:') + '…'
    return f'„{esc(s)}“' if lang == 'cs' else f'“{esc(s)}”'


def examples(obor, idx, lang, text=None):
    """Skutečné příspěvky, které se rozjely: násobek obvyklého, profil, začátek popisku a odkaz."""
    t = data('trhaky')[obor]; out = ''
    for i in idx:
        pn, city, p, r, dur, d, url = t[i]
        q = quote(d, lang)
        m = f'{num(r, lang)}×'
        views = f'{big(p, lang)} {"zhlédnutí" if lang == "cs" else "views"}'
        out += f'<li><a href="{esc(url)}" target="_blank" rel="noopener nofollow"><b>{m}</b><span><strong>{esc(pn)}</strong>{q if len(q) > 6 else ""}<small>{views}, {dur}\u00a0s</small></span></a></li>'
    return f'<ul class="exs" lang="en">{out}</ul>'


def sablona(src, alt, text, w, h, popis=''):
    """Šablona ke stažení. Na výšku je obrázek malý a vedle něj popis."""
    return f'<figure class="sab{" v" if h > w else ""}"><img src="/media/ke-stazeni/{src}" alt="{esc(alt)}" width="{w}" height="{h}" loading="lazy"><figcaption>{popis}<a class="btn" href="/media/ke-stazeni/{src}" download>{text}</a></figcaption></figure>'


def script(title, steps, lang):
    """Scénář: časy a co se děje."""
    return f'<div class="scr"><b>{title}</b><ol>{"".join(f"<li data-t={chr(34)}{esc(t)}{chr(34)}>{x}</li>" for t, x in steps)}</ol></div>'


def copylist(items, lang):
    b = 'Kopírovat' if lang == 'cs' else 'Copy'
    return '<ul class="cp">' + ''.join(f'<li><span>{esc(x)}</span><button type="button" data-copy>{b}</button></li>' for x in items) + '</ul>'


def tab(head, rows):
    """Tabulka z řádků, první buňka je název řádku."""
    return '<div class="tw"><table><thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr></thead><tbody>' + ''.join('<tr>' + f'<th>{r[0]}</th>' + ''.join(f'<td>{c}</td>' for c in r[1:]) + '</tr>' for r in rows) + '</tbody></table></div>'


def calc(kind, lang, **kw):
    """Kalkulačka. Pole a výpočet jsou v /n.js, tady je jen místo a výchozí hodnoty."""
    extra = f" data-x='{json.dumps(kw, ensure_ascii=False)}'" if kw else ''
    no = 'Kalkulačka potřebuje zapnutý JavaScript.' if lang == 'cs' else 'The calculator needs JavaScript.'
    return f'<div class="calc" data-calc="{kind}"{extra}><noscript>{no}</noscript></div>'


def bench(lang):
    """Zapojení podle oboru pro kalkulačku i tabulku: 25., 50., 75. a 90. percentil v procentech ze zhlédnutí, jen z příspěvků s aspoň 5 000 zhlédnutími."""
    return {g: [*b['e5'], b['e5n'], b['e5f']] for g, b in data('obory').items() if g[0] != '_' and 'e5' in b}
