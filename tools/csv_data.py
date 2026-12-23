"""Výsledky studií jako CSV ke stažení: /media/ke-stazeni/*.csv. Volá je build.py před stránkami."""
import csv, os
from kusy import data
from obory_nazvy import OB
from temata import N

KAM = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'media', 'ke-stazeni')
DNY = [('pondělí', 'Monday'), ('úterý', 'Tuesday'), ('středa', 'Wednesday'), ('čtvrtek', 'Thursday'), ('pátek', 'Friday'), ('sobota', 'Saturday'), ('neděle', 'Sunday')]
SLOVA = {'reply / odpověď': ('odpověď na komentář', 'reply to a comment'), 'part 2 / díl': ('pokračování, 2. díl', 'part two'), 'wait / čekej': ('počkejte do konce', 'wait for it'), 'jak / how to': ('návod', 'how to'), 'tip / tips': ('tip', 'tip'), 'cena $': ('cena v popisku', 'price in the caption'),
         'otázka': ('otázka v popisku', 'question in the caption'), 'číslo v textu': ('číslo v popisku', 'number in the caption'), 'sleva / off / sale': ('sleva', 'discount'), 'giveaway': ('soutěž o ceny', 'giveaway'), 'link in bio': ('odkaz v profilu', 'link in bio'), 'follow': ('sledujte nás', 'follow us'),
         'comment / tag a friend': ('komentujte, označte kamaráda', 'comment, tag a friend'), 'book / order now': ('objednejte, rezervujte', 'book now, order now'), 'before and after': ('před a po', 'before and after'), 'behind the scenes': ('zákulisí', 'behind the scenes'),
         'day in the life': ('den se mnou', 'day in my life'), 'story time': ('příběh', 'story time'), 'recipe': ('recept', 'recipe'), 'funny': ('něco vtipného', 'funny'), 'love': ('miluju', 'love'), 'new': ('nové', 'new'), 'best': ('nejlepší', 'best')}


def zapis(jmeno, hlava, radky):
    os.makedirs(KAM, exist_ok=True)
    with open(os.path.join(KAM, jmeno), 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f); w.writerow(hlava); w.writerows(radky)


def run():
    T = data('temata'); n = lambda k: N.get(k, (k, k))
    zapis('co-funguje-mistnim-firmam.csv', ['obor', 'industry', 'téma', 'topic', 'příspěvků / posts', 'rozdíl ve zhlédnutí % / difference in views %', 'odchylka % / margin %'],
          [['všechny obory', 'all industries', *n(k), v[0], v[2], v[3]] for k, v in sorted(T['vse'].items(), key=lambda x: -x[1][2]) if k in N]
          + [[*OB[g], *n(k), c, p, ''] for g in OB for k, c, p in T['obory'].get(g, []) if c])
    V = data('vlivy'); D = lambda b: b.split(' ', 1)[-1]
    r = [['v popisku', 'in the caption', *SLOVA.get(x['name'], (x['name'], x['name'])), x['n'], x['r'], x['ci']] for x in sorted(data('slova'), key=lambda x: -x['r'])]
    for k, cs, en, f in (('tags', 'počet hashtagů', 'number of hashtags', lambda b: '15+' if b == '15' else b), ('len', 'délka popisku ve znacích', 'caption length in characters', lambda b: '0' if b.startswith('00') else D(b)), ('zvuk', 'zvuk', 'sound', lambda b: {'t': 'vlastní / original', 'f': 'cizí / library'}[b])):
        r += [[cs, en, f(x['b']), f(x['b']), x['n'], x['pct'], x['ci']] for x in V[k]]
    zapis('co-zvysuje-dosah.csv', ['skupina', 'group', 'hodnota', 'value', 'příspěvků / posts', 'rozdíl ve zhlédnutí % / difference in views %', 'odchylka % / margin %'], r)
    zapis('delka-videa.csv', ['délka v sekundách / length in seconds', 'příspěvků / posts', 'rozdíl ve zhlédnutí % / difference in views %', 'odchylka % / margin %'], [[D(x['b']), x['n'], x['pct'], x['ci']] for x in V['dur']])
    C = data('casy'); zapis('den-a-hodina.csv', ['den', 'day', 'hodina / hour', 'rozdíl ve zhlédnutí % / difference in views %'], [[*DNY[d], h, C['heat'][d][h]] for d in range(7) for h in range(24)])
    from studie_svatky import JM, SL
    zapis('svatky.csv', ['svátek', 'holiday', 'kdy', 'when', 'příspěvků / posts', 'rozdíl ve zhlédnutí % / difference in views %', 'odchylka % / margin %'],
          [[*JM[k], SL[0][i], SL[1][i], v[2], v[0], v[1]] for k in data('svatky')['radky'] for i, v in enumerate(data('svatky')['radky'][k]) if v])


def soubor(jmeno, l):
    """Odkaz ke stažení pod studií."""
    if l == 'cs': return f'<p class="dl"><a class="btn btn-s" href="/media/ke-stazeni/{jmeno}" download>Stáhnout data (CSV)</a><span>Čísla můžete použít, stačí uvést odkaz na tuhle stránku.</span></p>'
    return f'<p class="dl"><a class="btn btn-s" href="/media/ke-stazeni/{jmeno}" download>Download the data (CSV)</a><span>You are free to use the numbers, just link to this page.</span></p>'
