"""Výsledky studií jako CSV ke stažení: /media/ke-stazeni/*.csv. Volá je build.py před stránkami."""
import csv, os
from kusy import data
from obory_nazvy import OB
from temata import N

KAM = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'media', 'ke-stazeni')
DNY = [('pondělí', 'Monday'), ('úterý', 'Tuesday'), ('středa', 'Wednesday'), ('čtvrtek', 'Thursday'), ('pátek', 'Friday'), ('sobota', 'Saturday'), ('neděle', 'Sunday')]
SLOVA = {'odpoved': ('odpověď na komentář', 'reply to a comment'), 'dil1': ('první díl', 'part one'), 'dil2': ('druhý a další díl', 'part two and later'), 'cekejte': ('počkejte do konce', 'wait for it'), 'navod': ('návod', 'how to, tutorial'), 'tip': ('tip', 'tip'), 'cena': ('cena v popisku', 'price in the caption'),
         'otazka': ('otázka v popisku', 'question in the caption'), 'cislo': ('číslo v popisku', 'number in the caption'), 'sleva': ('sleva', 'discount'), 'soutez': ('soutěž o ceny', 'giveaway'), 'odkaz': ('odkaz v profilu', 'link in bio'), 'sledujte': ('sledujte nás', 'follow us'),
         'komentujte': ('komentujte, označte kamaráda', 'comment, tag a friend'), 'objednejte': ('objednejte, rezervujte', 'book now, order now'), 'promena': ('před a po', 'before and after'), 'zakulisi': ('zákulisí', 'behind the scenes'),
         'den': ('den se mnou', 'day in my life'), 'pribeh': ('příběh', 'story time'), 'recept': ('recept', 'recipe'), 'vtip': ('něco vtipného', 'funny'), 'love': ('miluju', 'love'), 'new': ('nové', 'new'), 'best': ('nejlepší', 'best'), 'viral': ('#viral', '#viral'), 'fyp': ('#fyp', '#fyp'), 'trending': ('#trending', '#trending'), 'capcut': ('#capcut', '#capcut'), 'pov': ('POV', 'POV')}


def zapis(jmeno, hlava, radky):
    os.makedirs(KAM, exist_ok=True)
    with open(os.path.join(KAM, jmeno), 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f); w.writerow(hlava); w.writerows(radky)


def run():
    T = data('temata'); n = lambda k: N.get(k, (k, k))
    zapis('co-funguje-mistnim-firmam.csv', ['obor', 'industry', 'téma', 'topic', 'příspěvků / posts', 'rozdíl ve zhlédnutí % / difference in views %', 'odchylka % / margin %'],
          [['všechny obory', 'all industries', *n(k), v[0], v[2], v[3]] for k, v in sorted(T['vse'].items(), key=lambda x: -x[1][2]) if k in N]
          + [[*OB[g], *n(k), c, p, ''] for g in OB for k, c, p in T['obory'].get(g, []) if c])
    from reklamy90 import TAB
    zapis('co-prodava.csv', ['co ve videu je', 'what is in the video', 'na co', 'affects', 'Magu (42)', 'Vista Resort (31)', 'Tasker (17)'], [[*a, *b, *r] for a, b, r in TAB])
    V = data('vlivy'); D = lambda b: b.split(' ', 1)[-1]
    S = data('slova'); r = [['v popisku', 'in the caption', *SLOVA.get(k, (k, k)), x['n'], x['r'], x['ci']] for k, x in sorted(S.items(), key=lambda x: -x[1]['r'])]
    r += [['zvuk', 'sound', 'vlastní zvuk místo knihovny', 'own sound instead of library', V['zvuk']['vse'][0], V['zvuk']['vse'][1], V['zvuk']['vse'][2]]]
    r += [['počet hashtagů', 'number of hashtags', '15+' if x['b'] == '15' else x['b'], '15+' if x['b'] == '15' else x['b'], x['n'], x['pct'], ''] for x in V['tags']]
    zapis('co-zvysuje-dosah.csv', ['skupina', 'group', 'hodnota', 'value', 'příspěvků / posts', 'rozdíl ve zhlédnutí % / difference in views %', 'odchylka % / margin %'], r)
    zapis('delka-videa.csv', ['délka v sekundách / length in seconds', 'všechny profily % / all profiles %', 'příspěvků / posts', 'profily nad 500 lajků % / profiles over 500 likes %', 'příspěvků / posts', 'profily pod 150 lajků % / profiles under 150 likes %', 'příspěvků / posts'], [[D(x['b']), x['pct'], x['n'], y['pct'], y['n'], z['pct'], z['n']] for x, y, z in zip(V['dur'], V['dur2'], V['dur3'])])
    C = data('casy'); from kusy import DOBY
    zapis('den-a-hodina.csv', ['den', 'day', 'doba', 'time', 'rozdíl ve zhlédnutí % / difference in views %', 'odchylka % / margin %'], [[*DNY[d], DOBY['cs'][t], DOBY['en'][t], C['blok'][d][t], C['chyba']] for d in range(7) for t in range(7)] + [[*DNY[d], 'celý den', 'whole day', C['den'][d], C['den_ci'][d]] for d in range(7)])
    from studie_svatky import JM, SL
    zapis('svatky.csv', ['svátek', 'holiday', 'kdy', 'when', 'příspěvků / posts', 'rozdíl ve zhlédnutí % / difference in views %', 'odchylka % / margin %'],
          [[*JM[k], SL[0][i], SL[1][i], v[2], v[0], v[1]] for k in data('svatky')['radky'] for i, v in enumerate(data('svatky')['radky'][k]) if v])


def soubor(jmeno, l):
    """Odkaz ke stažení pod studií."""
    if l == 'cs': return f'<p class="dl"><a class="btn btn-s" href="/media/ke-stazeni/{jmeno}" download>Stáhnout data (CSV)</a><span>Čísla můžete použít, stačí uvést odkaz na tuhle stránku.</span></p>'
    return f'<p class="dl"><a class="btn btn-s" href="/media/ke-stazeni/{jmeno}" download>Download the data (CSV)</a><span>You are free to use the numbers, just link to this page.</span></p>'
