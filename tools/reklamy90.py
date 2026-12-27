"""Rozbor 90 video reklam Magu, Vista Resortu a Taskeru (prosinec 2026): korelace pořadí uvnitř značky. Jen to, co vyšlo stejným směrem u všech tří."""
TAB = [(('Příběh s posunem: já, problém, změna', 'A story with a turn: me, a problem, a change'), ('zastavení', 'stopping'), (0.39, 0.42, 0.54)),
       (('Příběh s posunem: já, problém, změna', 'A story with a turn: me, a problem, a change'), ('proklik', 'clicks'), (0.3, 0.59, 0.5)),
       (('Nevyleštěné video z telefonu', 'An unpolished phone video'), ('zastavení', 'stopping'), (0.54, 0.15, 0.37)),
       (('Produkt až později, ne v první vteřině', 'The product later, not in the first second'), ('zastavení', 'stopping'), (0.48, 0.13, 0.2)),
       (('Pouhé předvádění produktu', 'Simply demonstrating the product'), ('zastavení', 'stopping'), (-0.34, -0.31, -0.24)),
       (('Živý hlas, tišší i hlasitější místa', 'A lively voice, quieter and louder moments'), ('proklik', 'clicks'), (0.26, 0.37, 0.77)),
       (('Vlastní zkušenost: „já“, „u nás“', 'Own experience: "I", "at our place"'), ('proklik', 'clicks'), (0.3, 0.24, 0.19)),
       (('Tvrdý reklamní kontrast', 'Hard, ad-like contrast'), ('proklik', 'clicks'), (-0.31, -0.33, -0.15))]


def tabulka(l):
    i = 0 if l == 'cs' else 1
    c = lambda x: ('+' if x > 0 else '−') + f'{abs(x):.2f}'.replace('.', ',' if l == 'cs' else '.')
    h = ('Co ve videu je', 'Na co', 'Magu', 'Vista Resort', 'Tasker') if l == 'cs' else ('What is in the video', 'Affects', 'Magu', 'Vista Resort', 'Tasker')
    return '<div class="tw"><table><thead><tr>' + ''.join(f'<th>{x}</th>' for x in h) + '</tr></thead><tbody>' + ''.join(f'<tr><th>{a[i]}</th><td>{b[i]}</td>' + ''.join(f'<td>{c(x)}</td>' for x in r) + '</tr>' for a, b, r in TAB) + '</tbody></table></div>'
