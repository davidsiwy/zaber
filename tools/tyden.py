"""Začátek úvodní stránky: nadpis s obrázky, týden v aplikaci a náhled profilu, česky i anglicky.
Všechny kusy, které se tu ukazují, udělalo Reklo samo (testovací účet, Vista Resort), skóre, popisky a časy jsou jeho.
Obrázky a videa: media/app/ (t- dlaždice, p- do telefonu, anglické začínají en-).
Spuštění: python3 tools/tyden.py (přepíše značky <!--h1-->, <!--tyden--> a <!--profil--> v index.html), potom python3 tools/build_en_home.py"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
I = {'plus': '<path d="M10 4v12M4 10h12"/>', 'home': '<path d="M3.5 8.6 10 3.2l6.5 5.4V16a1 1 0 0 1-1 1h-3.7v-4.4H8.2V17H4.5a1 1 0 0 1-1-1z"/>', 'film': '<rect x="4.6" y="2.6" width="10.8" height="14.8" rx="2.2"/><path d="m8.6 7.6 3.9 2.4-3.9 2.4z"/>',
     'clips': '<rect x="2.8" y="5.8" width="11.4" height="11.4" rx="2.2"/><path d="M6 3h8.6A2.4 2.4 0 0 1 17 5.4V14"/>', 'gauge': '<path d="M3.4 14.6a7.2 7.2 0 1 1 13.2 0"/><path d="m10 11.4 3.3-3.7"/>',
     'camera': '<rect x="3" y="3" width="14" height="14" rx="4.2"/><circle cx="10" cy="10" r="3.2"/><path d="M13.9 6.1h.01"/>', 'swatch': '<path d="M10 2.9c3.4 3.6 5.3 6.2 5.3 8.7a5.3 5.3 0 0 1-10.6 0c0-2.5 1.9-5.1 5.3-8.7z"/><path d="M10 14.5a2.9 2.9 0 0 1-2.9-2.9"/>',
     'cam': '<rect x="2.4" y="5.2" width="10.2" height="9.6" rx="2.2"/><path d="m12.6 9 5-2.6v7.2l-5-2.6z"/>'}
ico = lambda n: f'<svg viewBox="0 0 20 20" aria-hidden="true">{I[n]}</svg>'
im = lambda f, w=320, h=400, lz='src': f'<img {lz}="media/app/{f}.jpg" alt="" width="{w}" height="{h}">'
HEART = '<svg viewBox="0 0 24 24"><path d="M12 20.3 4.3 12.7a4.8 4.8 0 0 1 0-6.8 4.7 4.7 0 0 1 6.7 0l1 1 1-1a4.7 4.7 0 0 1 6.7 0 4.8 4.8 0 0 1 0 6.8z"/></svg>'
TALK = '<svg viewBox="0 0 24 24"><path d="M20.5 11.7a8.5 8.5 0 0 1-12.4 7.5L3.5 20.5l1.3-4.5a8.5 8.5 0 1 1 15.7-4.3z"/></svg>'
SEND = '<svg viewBox="0 0 24 24"><path d="M21 3 10.5 13.5M21 3l-6.5 18-4-7.5L3 9.5z"/></svg>'
SAVE = '<svg viewBox="0 0 24 24"><path d="M6 3.5h12v17l-6-5-6 5z"/></svg>'

D = {
 'cs': dict(
    h1=[('Reklamy,', 'pill', 'které prodávají.'), ('A posty', 'fan', 'na celý měsíc.')], fan=['t-kytka', 't-osm', 't-stul'],
    group='Ukázka: jeden týden v aplikaci Reklo', menu=['Vytvořit videa', 'Přehled', 'Hotové', 'Záběry', 'Hodnocení', 'Instagram', 'Značka'], head='4 nové kusy čekají na vás', week='Tento týden',
    tiles=[('ad', 'z-webu/reklama', 't-sumava', 64, 'Reklama', 'Není to Šumava'), ('reel', 'app/osm', 't-osm', 62, 'Reel', 'Osm minut od centra'), ('car', '', 't-kytka', 77, 'Karusel', 'Místo kytky les'), ('car', '', 't-babicka', 78, 'Karusel', 'Babička hlídá pět hodin')],
    days=[('po', 'Po', '19:30', 'Reel', 'reel', 't-osm', 'Pondělí 19:30, reel', 'Pondělí 19:30: reel Osm minut od centra'), ('ut', 'Út', 'Natočit', '5 záběrů', '', '', 'Úterý, co natočit', 'Úterý: co natočit příště'),
          ('st', 'St', '20:30', 'Karusel', 'car', 't-babicka', 'Středa 20:30, karusel', 'Středa 20:30: karusel Babička hlídá pět hodin'), ('ct', 'Čt', '18:30', 'Karusel', 'car', 't-stul', 'Čtvrtek 18:30, karusel', 'Čtvrtek 18:30: karusel Stůl počká'),
          ('pa', 'Pá', '19:00', 'Reel', 'reel', 't-setmi', 'Pátek 19:00, reel', 'Pátek 19:00: reel Než se setmí'), ('so', 'So', '19:00', 'Karusel', 'car', 't-rozpis', 'Sobota 19:00, karusel', 'Sobota 19:00: karusel Rozpis na čtyři hodiny'),
          ('ne', 'Ne', '19:00', 'Karusel', 'car', 't-kytka', 'Neděle 19:00, karusel', 'Neděle 19:00: karusel Místo kytky les')],
    ad=('Reklama Není to Šumava', 'na celý týden', 'Celý týden, reklama'), sponsored='Sponzorováno',
    todo=('Co natočit příště', 'Z centra do lesa s někým od vás', [('0–3 s', '„Z centra Prahy jste u nás za necelých osm minut.“'), ('3–8 s', '„Hodně lidí nečeká, že je tu takový les.“'), ('8–14 s', '„Máte tu čtyři hodiny. Tři sauny, páru, jacuzzi a biotop.“'), ('14–19 s', '„Běžně sem pouštíme nejvýš třináct lidí najednou.“')]),
    phone=[('reel', 'po', 'app/osm', 'osm', 'Wellness v lese na Praze 5: biotop, sauny, pára a jacuzzi.', ''), ('todo', 'ut'), ('ig', 'st', ['p-babicka1', 'p-babicka2'], 'Nejtěžší na odpočinku bez dětí je první půlhodina.'), ('ig', 'ct', ['p-stul1', 'p-stul2'], 'Prostřeno je ještě za světla. Ke stolu se dojde, až se za oknem setmí.'),
           ('reel', 'pa', 'app/setmi', 'setmi', 'Praha 5, podvečer v lese. Za oknem se stmívá a stůl už je prostřený.', ''), ('ig', 'so', ['p-rozpis1', 'p-rozpis2', 'p-rozpis3'], 'Jak dlouho být v sauně a jak dlouho potom odpočívat?'), ('ig', 'ne', ['p-kytka1', 'p-kytka2'], 'Kytka udělá radost, ale za pár dní je po ní.'),
           ('reel', 'ad', 'z-webu/reklama', 't-sumava', '', 'Rezervovat vstup')],
    follow='Sledovat', grid=[('t-osm', 1), ('t-kytka', 0), ('t-stul', 0), ('t-babicka', 0), ('t-setmi', 1), ('t-rozpis', 0), ('t-biotop', 0), ('t-streda', 0), ('t-sumava', 1)]),
}
try:
    from tyden_en import EN
    D['en'] = EN
except ImportError: pass

def h1(l):
    d = D[l]
    pill = '<span class="pill" aria-hidden="true"><video src="media/app/nadpis.mp4" poster="media/app/nadpis.jpg" muted loop playsinline autoplay preload="metadata" width="252" height="140"></video></span>'
    fan = f'<span class="fan" aria-hidden="true">{"".join(im(f) for f in d["fan"])}</span>'
    w = lambda t: ' '.join(f'<span class="w">{x}</span>' for x in t.split())
    return ' '.join(f'<span class="ln"><span class="nb">{w(a)} {pill if p == "pill" else fan}</span> <span class="nb">{w(b)}</span></span>' for a, p, b in d['h1'])

def ig(d, slides, cap):
    n = len(slides)
    return f'<div class="scr ig" data-s="{d}"><p class="ig-h"><i></i><b>vistaresort</b></p><div class="ig-m" style="--n:{n}"><div>{"".join(im(f, 560, 700, "data-lz") for f in slides)}</div></div><p class="ig-a"><span>{HEART}{TALK}{SEND}</span><u>{"<i></i>" * n}</u>{SAVE}</p><p class="ig-c"><b>vistaresort</b> {cap}</p></div>'

def reel(d, src, poster, cap, cta, sponsored, on):
    return (f'<div class="scr rl{" on" if on else ""}" data-s="{d}"><video data-day-src="media/{src}.mp4" {"" if on else "data-"}poster="media/app/{poster}.jpg" muted loop playsinline preload="none"></video><p class="rl-i">{HEART}{TALK}{SEND}{SAVE}</p>'
            f'<div class="rl-c"><p><i></i><b>vistaresort</b>{f"<small>{sponsored}</small>" if cta else ""}</p>{f"<p>{cap}</p>" if cap else ""}{f"<span>{cta}</span>" if cta else ""}</div></div>')

def nazev(say):   # „Pondělí 19:30: reel Osm minut od centra“ → čtečka obrazovky po „Po 19:30 Reel“ přečte i název kusu
    return f'<span class="sr">: {re.sub(r"^(reel|karusel|carousel) ", "", say.split(": ", 1)[1], flags=re.I)}</span>'

def day(l):
    d = D[l]; m = d['menu']
    tile = lambda k, v, p, s, kind, t: f'<li data-k="{k}"><span>' + (f'<video data-src="media/{v}.mp4" poster="media/app/{p}.jpg" muted loop playsinline preload="none"></video>' if v else im(p)) + f'<b>{s}</b><em>{kind}</em></span>{t}</li>'
    btn = lambda c, a, t, kind, k, p, lab, say: f'<li><button type="button" data-d="{c}"{f" data-k={chr(34)}{k}{chr(34)}" if k else ""} data-l="{lab}"><i>{a}</i> ' + (im(p) if p else f'<span class="wk-i">{ico("cam")}</span>') + f' <b>{t}</b> <em>{kind}</em>{nazev(say) if p else ""}</button></li>'
    todo = lambda c: f'<div class="scr todo" data-s="{c}"><p class="todo-h">{d["todo"][0]}</p><p class="todo-n">{d["todo"][1]}</p><ol>' + ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in d['todo'][2]) + '</ol></div>'
    scr = [reel(x[1], x[2], x[3], x[4], x[5], d['sponsored'], i == 0) if x[0] == 'reel' else todo(x[1]) if x[0] == 'todo' else ig(x[1], x[2], x[3]) for i, x in enumerate(d['phone'])]
    nl, first = '\n', d['days'][0]
    return f'''<div class="day" data-week role="group" aria-label="{d['group']}">
      <div class="app">
        <div class="app-s" aria-hidden="true">
          <svg class="app-logo" viewBox="0 0 3218 750"><use href="#zlogo"/></svg>
          <span class="app-new">{ico('plus')}{m[0]}</span>
          <span class="app-a on">{ico('home')}{m[1]}</span>
          <span class="app-a">{ico('film')}{m[2]}<b>4</b></span>
          <span class="app-a">{ico('clips')}{m[3]}</span>
          <span class="app-a">{ico('gauge')}{m[4]}</span>
          <span class="app-a">{ico('camera')}{m[5]}</span>
          <span class="app-a">{ico('swatch')}{m[6]}</span>
        </div>
        <div class="app-m">
          <div class="app-n" aria-hidden="true">
            <p class="app-h">{d['head']}</p>
            <ul class="app-t">
{nl.join('              ' + tile(*t) for t in d['tiles'])}
            </ul>
          </div>
          <p class="app-h2">{d['week']}</p>
          <ol class="wk">
{nl.join('            ' + btn(*x) for x in d['days'])}
          </ol>
          <button class="wk-ad" type="button" data-d="ad" data-k="ad" data-l="{d['ad'][2]}"><b>{d['ad'][0]}</b> <em>{d['ad'][1]}</em></button>
        </div>
      </div>

      <div class="tel" aria-hidden="true">
        <p class="tel-k" data-now data-k="{first[4]}">{first[6]}</p>
        <div class="tel-s">
{nl.join('          ' + x for x in scr)}
        </div>
      </div>
    </div>'''

def prof(l):
    d = D[l]
    return f'<div class="bo-v prof" aria-hidden="true"><p><i></i><b>vistaresort</b><span>{d["follow"]}</span></p><ul>' + ''.join(f'<li{" data-r" if r else ""}>{im(f).replace("<img ", "<img loading=" + chr(34) + "lazy" + chr(34) + " ")}</li>' for f, r in d['grid']) + '</ul></div>'

def apply(s, l, wrap=lambda block: block):
    for mark, new in (('h1', h1(l)), ('tyden', day(l)), ('profil', prof(l))):
        s, n = re.subn(rf'<!--{mark}-->.*?<!--/{mark}-->', lambda m: wrap(f'<!--{mark}-->{new}<!--/{mark}-->'), s, count=1, flags=re.S); assert n == 1, mark
    return s

if __name__ == '__main__':
    f = os.path.join(ROOT, 'index.html'); s = open(f, encoding='utf-8').read()
    open(f, 'w', encoding='utf-8').write(apply(s, 'cs')); print('týden: hotovo')
