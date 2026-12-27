"""Build all SEO pages: python3 tools/build.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pages
import content_obory, content_navody, content_data, content_en, studie, slovnik, seznamy, napady, kalendare, pojmy, pojmy2, navody2, navody3, obory1, obory2, obory3, obory4, obory5, obory6, hotely, studie_mistni, studie_svatky, o_datech, svatky_stranky, svatky_jaro, rok27_1, rok27_2, rok27_3, rok27_4, rok27_5, rok27_6  # noqa: F401
for u in pages.finish():
    print(u)
_vse = {p['slug'].split('/')[-1] for p in pages.REGISTRY}
for p in pages.REGISTRY:
    ch = [r for r in p['rel'] if r.split('/')[-1] not in _vse]
    if ch: print('chybí rel:', p['slug'], ch)
import pata; pata.obnov()  # odkaz na nejbližší svátek v patičce úvodních stránek
import csv_data; csv_data.run()  # výsledky studií ke stažení
import pravni; pravni.run()  # podmínky, ochrana údajů, mazání dat, 404
import anglicky_web  # angličtina a další jazyky mají vlastní doménu: na GitHubu zůstávají v en/ jen přesměrování, celý web staví tools/vse.sh
if anglicky_web.domena() and anglicky_web.dalsi(): anglicky_web.zpet(anglicky_web.domena()); import build_en_home  # noqa: F401  další jazyky vycházejí z celé anglické úvodní stránky, ne z přesměrování
import jazyky; jazyky.vse()  # další jazyky z hotových anglických stránek a odkazy mezi verzemi
import csp  # bezpečnostní politika do všech stránek, viz tools/csp.py
print('CSP:', len(csp.run()), 'stránek upraveno')
if anglicky_web.domena() and os.environ.get('GITHUB_ACTIONS'): anglicky_web.presmerovat(anglicky_web.domena())
