"""Část „Tohle vzniklo jen z adresy webu" a skutečná skóre na úvodní stránce, česky i anglicky.
Všechno, co se tu ukazuje, udělalo Reklo z adresy webu a čísla i věty jsou z jeho hodnocení, slovo od slova.
Data: tools/z_webu_cs.json a tools/z_webu_en.json, obrázky a videa: media/z-webu/ (anglické začínají en-).
Spuštění: python3 tools/z_webu.py  (upraví index.html), potom python3 tools/build_en_home.py"""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = {l: json.load(open(os.path.join(ROOT, 'tools', f'z_webu_{l}.json'), encoding='utf-8')) for l in ('cs', 'en') if os.path.exists(os.path.join(ROOT, 'tools', f'z_webu_{l}.json'))}
LOCK = '<svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><rect x="3.5" y="8" width="11" height="7.5" rx="1.6" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M6 8V5.8a3 3 0 016 0V8" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>'
ARW = lambda d: f'<svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="{d}" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
W = {
    'cs': dict(shots='Záběry, které si vybralo samo', brief='Zadání, které si samo napsalo', slides='Karusel, {n} obrázků, posouvejte do stran', prev='Předchozí obrázek', next='Další obrázek',
               eyes='Na každý kus se Reklo podívá ještě jednou, očima cizího člověka', cta='Zkusit to se svým webem', score='Skóre před spuštěním', real='Skutečné skóre karuselu, který vznikl jen z adresy webu.', look='Podívejte se na něj',
               sc='Skóre', tab='Skutečné hodnocení reklamy z adresy webu', card='Skutečné hodnocení reklamy', head='Reklama z adresy webu'),
    'en': dict(shots='Footage it picked by itself', brief='The brief it wrote by itself', slides='Carousel, {n} images, swipe sideways', prev='Previous image', next='Next image',
               eyes='Reklo looks at every piece once more, through a stranger\'s eyes', cta='Try it with your website', score='Score before launch', real='The real score of a carousel made from just a website address.', look='Take a look',
               sc='Score', tab='The real rating of an ad made from a website address', card='A real rating of an ad', head='Ad made from a website address'),
}
A = lambda s: s.replace('"', '&quot;')

def section(l):
    D, t, p = DATA[l], W[l], 'en-' if l == 'en' else ''
    own = D.get('soubory', {})
    pics = ''.join(f'<li><img src="media/z-webu/{own.get(str(i+1), f"z{i+1}")}.jpg" alt="" loading="lazy" width="160" height="160">{f"<b>{x}</b>" if x else ""}</li>' for i, x in enumerate(D['zdroje']))
    slides = ''.join(f'<img src="media/z-webu/{p}k{i+1}.jpg" alt="{A(a)}" width="720" height="900" loading="lazy">' for i, a in enumerate(D['karusel']['texty']))
    def vid(k):
        v = D[k]
        return f'''        <figure class="zw-vid">
          <div class="frame"><video data-src="media/z-webu/{p}{k}.mp4" data-poster="media/z-webu/{p}{k}.jpg" muted loop playsinline preload="none" aria-label="{A(v['popis'])}"></video></div>
          <figcaption><span>{v['druh']}<br><small>{v['nazev']}</small></span><b>{v['skore']}<small>/100</small></b></figcaption>
        </figure>
'''
    K, n = D['karusel'], len(D['karusel']['texty'])
    return f'''  <section class="sec" id="z-webu">
    <div class="wrap">
      <h2>{D['nadpis']}</h2>
      <p class="sub">{D['uvod']}</p>
      <div class="zw{'' if 'reel' in D else ' one'}">
        <div class="zw-in">
          <p class="zw-adr">{LOCK}www.vistaresort.cz</p>
          <ul class="zw-pics" aria-hidden="true">{pics}</ul>
          <h3>{t['shots']}</h3>
          <p>{D['zdrojeText']}</p>
          <h3>{t['brief']}</h3>
          <p>{D['zadani']}</p>
        </div>
{vid('reklama')}{vid('reel') if 'reel' in D else ''}        <figure class="zw-kar">
          <div class="zw-run" id="zw-run" tabindex="0" role="group" aria-label="{t['slides'].format(n=n)}">{slides}</div>
          <button type="button" data-run="-1" aria-controls="zw-run" aria-label="{t['prev']}">{ARW("M11 3L5 9l6 6")}</button>
          <button type="button" data-run="1" aria-controls="zw-run" aria-label="{t['next']}">{ARW("M7 3l6 6-6 6")}</button>
          <figcaption><span>{K['druh']}<br><small>{K['nazev']}</small></span><b>{K['skore']}<small>/100</small></b></figcaption>
        </figure>
      </div>
      <div class="zw-say">
        <div><h3>{t['eyes']}</h3></div>
        <dl>
          {''.join(f"<div><dt>{q}</dt><dd>{a}</dd></div>" for q, a in D['pohled'])}
        </dl>
      </div>
      <p class="mid-cta"><a class="btn" href="#top">{t['cta']}</a><span>{D['dovetek']}</span></p>
    </div>
  </section>
'''

def score(l):
    D, t = DATA[l], W[l]
    return f'''<div class="score">
          <span>{t['score']}</span>
          <b>{D['karusel']['skore']}<small>/100</small></b>
          <em>{t['real']} <a href="#z-webu">{t['look']}</a></em>
        </div>'''

def tab(l):
    R, t, p = DATA[l]['reklama'], W[l], 'en-' if l == 'en' else ''
    return f'''<div class="pane">
          <img class="d-still" src="media/z-webu/{p}reklama.jpg" alt="" loading="lazy">
          <div class="d-bottom d-card">
            <div class="sc-top"><span>{t['sc']}</span><b>{R['skore']}<small>/100</small></b></div>
            <div class="sc-bar"><i style="width:{R['skore']}%"></i></div>
            <ul class="sc-why">
              {''.join(f'<li><span class="ck{"" if ok else " no"}"></span>{x}</li>' for ok, x in R['karta'])}
            </ul>
            <p class="d-note">{t['tab']}</p>
          </div>'''

def card(l):
    R, t = DATA[l]['reklama'], W[l]
    return f'''      <div class="sc-card" aria-label="{t['card']}">
        <div class="sc-top"><span>{t['head']}</span><b>{R['skore']}<small>/100</small></b></div>
        <ul class="sc-bars">
          {''.join(f'<li><span>{n}</span><span>{v}</span><i style="--v:{v}%"></i></li>' for n, v in R['dily'])}
        </ul>
        <p class="sc-why">{re.sub(r"(?<=[a-z])'(?=[a-z])", '\u2019', R['proc'])}</p>
        <p class="sc-note">{R['poznamka']}</p>
      </div>'''

def apply(s, l, wrap=lambda block: block):
    """Vymění v hotové stránce všechna čtyři místa za jazyk `l`. `wrap` dostane každý hotový kus, stavba anglické stránky si ho schová před překladem."""
    for pat, new in [(r'  <section class="sec" id="z-webu">.*?\n  </section>\n', section(l)), (r'<div class="score">.*?</div>', score(l)),
                     (r'<div class="pane">\s*(?:<img class="d-still"[^>]*>\s*)?<div class="d-bottom d-card">\s*<div class="sc-top">.*?<p class="d-note">[^<]*</p>\s*</div>', tab(l)),
                     (r'      <div class="sc-card".*?</p>\n      </div>', card(l))]:
        s, n = re.subn(pat, lambda m: wrap(new), s, count=1, flags=re.S); assert n == 1, pat
    return s

if __name__ == '__main__':
    f = os.path.join(ROOT, 'index.html'); s = open(f, encoding='utf-8').read()
    open(f, 'w', encoding='utf-8').write(apply(s, 'cs'))
    import csp
    csp.run(); print('hotovo')
