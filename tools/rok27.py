"""Společné kusy stránek z kalendáře na rok 2027: nástroje (nastroje.js), odkud jsou čísla a data pro obsahový plán.
Stránky samotné jsou v rok27_*.py, každá se objeví sama v den, který má v publish (denní úloha na GitHubu)."""
import html, json

from kusy import num
from svatky_jaro import MERENO
import zdroje

NEJDE = {'cs': 'Nástroj potřebuje zapnutý JavaScript.', 'en': 'This tool needs JavaScript.'}
UKAZKY = {'cs': 'Skutečné příspěvky místních firem ze Spojených států. Číslo říká, kolikrát víc zhlédnutí měly, než je u nich obvyklé.', 'en': 'Real posts by local businesses. The number shows how many times more views they got than usual.'}


def nastroj(co, lang, x=None):
    """Místo pro nástroj z nastroje.js. x: data, která si nástroj vezme ze stránky."""
    d = f' data-x="{html.escape(json.dumps(x, ensure_ascii=False, separators=(",", ":")), quote=True)}"' if x else ''
    return f'<div class="calc" data-nastroj="{co}"{d}><noscript>{NEJDE[lang]}</noscript></div>'


def mer(lang, n, p):
    return MERENO[lang].format(n=num(n, lang), p=num(p, lang))


def A(u, t):
    return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'


def zdroj_jinak(slug, vzor, url):
    """Automatický odkaz na zdroj (zdroje.py) má na téhle stránce vést jinam."""
    zdroje.JINAK[(slug, vzor)] = url


def plan_data(lang):
    """Nápady pro obsahový plán: videa ze stránek oborů a společné nápady z přehledu 36 příspěvků."""
    from napady import PCS, PEN
    from obor_sablona import OBORY, VIDEA
    from hotely import VIDEA as HOTELY
    from obory_nazvy import OB
    V = {**VIDEA, 'hotely': HOTELY}; i = 0 if lang == 'cs' else 1; P = PCS if lang == 'cs' else PEN; f = lambda x: x[:1].upper() + x[1:].rstrip('.')
    o = {g: {'n': OB[g][i], 'u': f"/{'' if lang == 'cs' else 'en/'}{OBORY[g][i]}/", 'v': [[f(a), f(', '.join(x))] for a, *x in V[g][i]]} for g in V}
    o = dict(sorted(o.items(), key=lambda k: k[1]['n']))
    s = [[[f(a), f(b)] for a, b in g[2]] for g in P]
    return {'d': 'restaurace', 'o': o, 's': [s[0], [], s[1] + s[2] + s[4] + s[3], s[5]]}
