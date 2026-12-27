"""Odkazy na zdroje: první zmínka zdroje na stránce dostane odkaz na konkrétní stránku, kde to číslo je. Ověřeno 26. 12. 2026.
A angličtina, jak se píše: stažené tvary mimo uvozovky i v nich (don't, it's) a procenta místo zlomků."""
import re

ODKAZY = [  # (vzor v textu, adresa)
    (r'WordStream(?: by LocaliQ)?', 'https://www.wordstream.com/blog/facebook-ads-benchmarks-2026'),
    (r'WebFX', 'https://www.webfx.com/blog/social-media/meta-benchmarks/'),
    (r'Lebesgue', 'https://lebesgue.io/facebook-ads/facebook-cpm-by-country'),
    (r'Gupta Media', 'https://guptamedia.com/insights/instagram-ads-cost'),
    (r'Littledata', 'https://www.littledata.io/ecommerce-conversion-rate'),
    (r'Billo', 'https://billo.app/creative-insider/data-insights/hook-rate-benchmarks-h1-2026/'),
    (r'Adam Mosseri', 'https://www.socialmediatoday.com/news/instagram-shares-algorithm-insights-for-2025/738034/'),
    (r'Collabstr', 'https://collabstr.com/2026-influencer-marketing-report'),
    (r'Influee', 'https://influee.co/blog/ugc-price'),
    (r'Loudavým krokem', 'https://loudavymkrokem.cz/co-je-ugc-content/'),
    (r'DataReportal', 'https://datareportal.com/reports/digital-2026-czechia'),
    (r'průzkum AKA', 'https://www.mediaguru.cz/sazby-agentur-se-letos-zvysily-o-6-nejvic-u-specializovanych-a-digitalnich-pozic'),
    (r'TikTok-10M', 'https://huggingface.co/datasets/The-data-company/TikTok-10M'),
    (r'MediaGuru', 'https://www.mediaguru.cz/sazby-agentur-se-letos-zvysily-o-6-nejvic-u-specializovanych-a-digitalnich-pozic'),
]
JINAK = {('influencer', 'MediaGuru'): 'https://www.mediaguru.cz/clanky/2025/08/kolik-znacky-zaplati-za-mikro-a-makroinfluencery'}
BEZ = ('a', 'h1', 'h2', 'h3', 'summary', 'button', 'nav', 'aside', 'script', 'figcaption')


def _texty(x, f):
    """f(text) na každý kus textu mimo značky, které nemají dostat odkaz ani úpravu."""
    out, zasob = [], []
    for kus in re.split(r'(<[^>]+>)', x):
        if kus.startswith('<'):
            m = re.match(r'</?([a-z0-9]+)', kus)
            if m and m.group(1) in BEZ:
                if kus.startswith('</'):
                    if m.group(1) in zasob: zasob.remove(m.group(1))
                elif not kus.endswith('/>'): zasob.append(m.group(1))
            out.append(kus)
        else: out.append(f(kus, bool(zasob)))
    return ''.join(out)


def odkazy(x, slug):
    hotovo = set(re.findall(r'href="(https?://[^"]+)"', x))
    def f(t, zakaz):
        if zakaz: return t
        for vzor, url in ODKAZY:
            u = JINAK.get((slug, vzor), url)
            if u in hotovo: continue
            m = re.search(r'\b' + vzor + r'\b', t)
            if m and '\x00' not in t[max(0, m.start() - 1):m.end() + 1]:
                hotovo.add(u); t = t[:m.start()] + f'\x00{len(tahle)}\x01'.replace('\x01', '\x02') + t[m.end():]; tahle.append(f'<a href="{u}" target="_blank" rel="noopener">{m.group(0)}</a>')
        return t
    tahle = []; x = _texty(x, f)
    return re.sub('\x00(\\d+)\x02', lambda m: tahle[int(m.group(1))], x)


# ---- angličtina
NOT = {'do': "don't", 'does': "doesn't", 'did': "didn't", 'is': "isn't", 'are': "aren't", 'was': "wasn't", 'were': "weren't", 'could': "couldn't", 'should': "shouldn't", 'would': "wouldn't", 'will': "won't", 'have': "haven't", 'has': "hasn't", 'had': "hadn't"}
ZA = r"(?=(?:a|an|the|not|too|also|only|just|easy|hard|worth|better|best|about|because|why|how|where|what|like|enough|already|always|never|usually|often|more|less|still|free|fine|true|time|great|good|simple|clear|cheaper|probably|mostly|called|made|based|as|all|no|nothing|one|your|our|their|both|quiet|easier|harder|safer|faster|likely|possible|over|right|wrong|part|here|there|going|talking|looking|using|paying|selling|filming|choosing|trying|starting|new|busy|open|closed|small|short|long|big)\b)"
Z = {'tenth': 10, 'ninth': 11, 'eighth': 12, 'seventh': 14, 'sixth': 17, 'fifth': 20, 'quarter': 25, 'third': 33}


def anglicky(t):
    v = lambda a, b: b[0].upper() + b[1:] if a[:1].isupper() else b
    t = re.sub(r'\b[Cc]annot\b', lambda m: v(m.group(0), "can't"), t)
    t = re.sub(r'\b(' + '|'.join(NOT) + r') not\b(?! only\b)', lambda m: v(m.group(1), NOT[m.group(1).lower()]), t, flags=re.I)
    t = re.sub(r'\b([Ii]t|[Tt]hat|[Tt]here|[Hh]ere) is ' + ZA, lambda m: m.group(1) + "'s ", t) if True else t
    t = re.sub(r"\b([Yy]ou|[Ww]e|[Tt]hey) are " + ZA, lambda m: m.group(1) + "'re ", t)
    t = re.sub(r"\b([Yy]ou|[Ww]e|[Tt]hey) will (?!(?:on|if|when|and|or|but|as|than)\b)(?=[a-z])", lambda m: m.group(1) + "'ll ", t)
    # zlomky: „a fifth more" → „about 20% more"
    def zl(m):
        p = m.group('p') or ''; hod = f"{Z[m.group('z')]}%"; kolem = '' if p.strip() else 'about '
        return (p if p else '') + kolem + hod + m.group('k')
    t = re.sub(r"(?P<p>\b(?:about|around|nearly|almost|roughly|over) )?\b(?:a|an|one) (?P<z>" + '|'.join(Z) + r")(?P<k> (?:more|fewer|less|lower|higher|cheaper|longer|shorter|extra)\b| of (?:the |their |its |your )?(?:usual )?views\b)", zl, t)
    return t


def anglictina(x):
    """Do hotové stránky: jen text mimo nadpis h1 a mimo skripty."""
    out, skryt = [], 0
    for kus in re.split(r'(<[^>]+>)', x):
        if kus.startswith('<'):
            m = re.match(r'<(/?)(script|style|h1|title)\b', kus)
            if m: skryt += -1 if m.group(1) else 1
            out.append(kus)
        else: out.append(kus if skryt > 0 else anglicky(kus.replace('\u2019', "'").replace('&#x27;', "'")) if kus.strip() else kus)
    return ''.join(out)


if __name__ == '__main__':
    for a in ["It is a good idea, but it does not work. What it is and why. You will not see it.", "It is not a brochure. Do not worry, that is why we are here.", "Posts get a fifth more views and lose almost a quarter of views.", "This is not only about price. You are the one. There is no logo.", "They are what they are."]: print(anglicky(a))
    print(odkazy('<p class="src">Data: WordStream by LocaliQ, 2026. WordStream again.</p><h2>WebFX</h2><p>WebFX says</p>', 'x'))
